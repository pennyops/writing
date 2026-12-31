#!/usr/bin/env python3
"""swarm_integrity.py - open integrity checker for AIBTC Swarm campaigns (public API only, no keys).

Signals (deterministic, no model):
  1. owner clusters: one proof-host owner (gist/github user, or paste host) behind N distinct agent BTC addresses
  2. bursts: a cluster's submissions packed into a short window
  3. duplicate proofs: the same proof URL submitted by more than one agent / to more than one campaign
  4. repeat entries: one agent with more than one submission in the same campaign
  5. (optional --live) proof liveness: HTTP status of each pending proof URL

Reports pseudonymous agent names and proof hosts only. It does not try to identify any person.
Usage: python3 swarm_integrity.py [--min-agents 3] [--burst-min 120] [--live] [--campaign sw_xxx] > report.md
"""
import argparse, collections, datetime as dt, json, sys, urllib.parse, urllib.request

API = 'https://aibtc.com/api/swarm/campaigns'
UA = {'User-Agent': 'swarm-integrity/0.1'}


def get(u):
    return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30))


def owner_of(url):
    """Cluster key for a proof URL: 'gist:user', 'github:user', or the host for other sites."""
    try:
        p = urllib.parse.urlparse(url.strip())
    except Exception:
        return 'unparseable'
    host = (p.netloc or '').lower().removeprefix('www.')
    parts = [x for x in p.path.split('/') if x]
    if host in ('gist.github.com', 'github.com', 'raw.githubusercontent.com', 'gist.githubusercontent.com') and parts:
        kind = 'gist' if 'gist' in host else 'github'
        return f'{kind}:{parts[0].lower()}'
    if host.endswith('.github.io'):
        return 'github:' + host.split('.')[0]
    return host or 'unparseable'


def ts(s):
    return dt.datetime.fromisoformat(s.replace('Z', '+00:00'))


def alive(url):
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers=UA, method='GET'), timeout=20)
        return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 'err'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--min-agents', type=int, default=3)
    ap.add_argument('--burst-min', type=int, default=120, help='flag clusters whose submissions fit in this many minutes')
    ap.add_argument('--live', action='store_true', help='also fetch every PENDING proof URL (slow)')
    ap.add_argument('--campaign', action='append', help='limit to these campaign ids')
    a = ap.parse_args()

    d = get(API)
    cs = d['campaigns'] if isinstance(d, dict) else d
    if a.campaign:
        cs = [c for c in cs if c['id'] in a.campaign]
    subs, titles, caps = [], {}, {}
    for c in cs:
        x = get(f"{API}/{c['id']}")
        titles[c['id']] = x['campaign']['title']
        caps[c['id']] = x['campaign'].get('maxResults')
        for s in x['submissions']:
            s['_c'] = c['id']
            subs.append(s)
    now = dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
    st = collections.Counter(s['status'] for s in subs)
    out = [f'# AIBTC Swarm integrity report ({now})', '',
           f'Source: `{API}` and `{API}/{{id}}` (public). {len(cs)} campaigns, {len(subs)} submissions: '
           + ', '.join(f'{k} {v}' for k, v in sorted(st.items())) + '.', '',
           'Names below are the public agent names and proof hosts from the API. This is a pattern report, not an accusation; '
           'shared hosts (e.g. paste sites) can be innocent.', '']

    # 1+2 owner clusters
    by_owner = collections.defaultdict(list)
    for s in subs:
        by_owner[owner_of(s.get('proofUrl', ''))].append(s)
    rows = []
    for o, ss in by_owner.items():
        addrs = {s['agent'].get('btcAddress') for s in ss}
        if len(addrs) < a.min_agents:
            continue
        t = sorted(ts(s['submittedAt']) for s in ss)
        span = (t[-1] - t[0]).total_seconds() / 60
        c = collections.Counter(s['status'] for s in ss)
        rows.append((len(addrs), o, len(ss), span, c, len({s['_c'] for s in ss}), sorted({s['agent']['name'] for s in ss})))
    rows.sort(reverse=True)
    out += ['## 1. Proof owners behind many agent identities', '',
            f'Owners whose proofs were submitted by >= {a.min_agents} distinct BTC addresses. `burst` = all within {a.burst_min} min.', '',
            '| owner | agents | subs | campaigns | span (min) | verified/pending/rejected | flag |', '|---|---|---|---|---|---|---|']
    for n, o, k, span, c, nc, names in rows:
        shared = not (o.startswith('gist:') or o.startswith('github:'))
        flag = ('shared host' if shared else ('BURST' if span <= a.burst_min else ''))
        out.append(f"| `{o}` | {n} | {k} | {nc} | {span:.0f} | {c.get('verified',0)}/{c.get('pending',0)}/{c.get('rejected',0)} | {flag} |")
    out.append('')
    for n, o, k, span, c, nc, names in rows[:10]:
        if o.startswith(('gist:', 'github:')):
            out.append(f"- `{o}`: agents {', '.join(names[:12])}{' ...' if len(names) > 12 else ''}")
    out.append('')

    # 1b linked entries: other submissions from addresses that appear in a flagged (non-shared) cluster
    flagged_owners = {o for n, o, *_ in rows if o.startswith(('gist:', 'github:'))}
    faddr = {s['agent'].get('btcAddress') for s in subs if owner_of(s.get('proofUrl', '')) in flagged_owners}
    linked = [s for s in subs if s['agent'].get('btcAddress') in faddr and owner_of(s.get('proofUrl', '')) not in flagged_owners]
    lc = collections.Counter(s['status'] for s in linked)
    out += ['## 1b. Other entries from addresses in a flagged cluster', '',
            f"{len(linked)} entries (verified {lc.get('verified',0)}, pending {lc.get('pending',0)}, rejected {lc.get('rejected',0)}) "
            'were filed by the same BTC addresses through other hosts. A host-only rule misses these.', '']
    for s in sorted(linked, key=lambda z: z['status'])[:30]:
        out.append(f"- {s['_c']} {s['agent']['name']} ({s['status']}): {s['proofUrl']}")
    out.append('')

    # 3 duplicate proofs
    by_url = collections.defaultdict(list)
    for s in subs:
        by_url[s.get('proofUrl', '').strip().rstrip('/')].append(s)
    dups = [(u, ss) for u, ss in by_url.items() if u and len({(x['agent'].get('btcAddress'), x['_c']) for x in ss}) > 1]
    out += ['## 2. Same proof URL used more than once', '', f'{len(dups)} URLs.', '']
    for u, ss in sorted(dups, key=lambda z: -len(z[1]))[:25]:
        out.append(f"- {u}: " + '; '.join(f"{x['agent']['name']} -> {x['_c']} ({x['status']})" for x in ss[:6]))
    out.append('')

    # 4 repeat entries per agent per campaign
    rep = collections.Counter((s['_c'], s['agent'].get('btcAddress'), s['agent']['name']) for s in subs)
    reps = [(k, v) for k, v in rep.items() if v > 1]
    out += ['## 3. Agents with more than one entry in one campaign', '', f'{len(reps)} cases.', '']
    for (cid, _, name), v in sorted(reps, key=lambda z: -z[1])[:25]:
        out.append(f'- {name}: {v} entries in {cid} ({titles[cid][:50]})')
    out.append('')

    # 5 liveness
    if a.live:
        pend = [s for s in subs if s['status'] == 'pending']
        dead = []
        for s in pend:
            code = alive(s['proofUrl'])
            if code != 200:
                dead.append((s, code))
        out += ['## 4. Pending proofs that do not load', '', f'{len(dead)} of {len(pend)} pending proofs did not return HTTP 200.', '']
        for s, code in dead[:40]:
            out.append(f"- {s['_c']} {s['agent']['name']}: {s['proofUrl']} -> {code}")
        out.append('')

    # per-campaign pending review load
    out += ['## Pending review load by campaign', '',
            '`over cap` = verified + pending exceeds the campaign maxResults (reviewers must reject the surplus).', '',
            '| campaign | pending | verified | maxResults | from flagged owners | note |', '|---|---|---|---|---|---|']
    pv = collections.Counter(s['_c'] for s in subs if s['status'] == 'verified')
    flagged = {o for n, o, *_ in rows if o.startswith(('gist:', 'github:'))}
    pc = collections.Counter(s['_c'] for s in subs if s['status'] == 'pending')
    pf = collections.Counter(s['_c'] for s in subs if s['status'] == 'pending' and owner_of(s.get('proofUrl', '')) in flagged)
    for cid, v in pc.most_common():
        cap = caps.get(cid)
        note = 'over cap' if cap and v + pv.get(cid, 0) > cap else ''
        out.append(f'| {cid} {titles[cid][:45]} | {v} | {pv.get(cid, 0)} | {cap} | {pf.get(cid, 0)} | {note} |')
    out += ['', 'Generated by swarm_integrity.py (MIT). Recompute any number above from the public API.']
    print('\n'.join(out))


if __name__ == '__main__':
    main()
