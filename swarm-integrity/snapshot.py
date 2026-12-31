#!/usr/bin/env python3
"""Write a compact gz JSON snapshot of the public AIBTC Swarm API; print the filename."""
import json, urllib.request, gzip, datetime as dt
def get(u): return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'swarm-integrity/0.2'}), timeout=30))
cs = get('https://aibtc.com/api/swarm/campaigns')['campaigns']
snap = {'source': 'https://aibtc.com/api/swarm/campaigns/{id}', 'taken_at': dt.datetime.now(dt.timezone.utc).isoformat(timespec='seconds'), 'campaigns': []}
for c in cs:
    x = get('https://aibtc.com/api/swarm/campaigns/' + c['id']); cc = x['campaign']
    snap['campaigns'].append({'id': cc['id'], 'title': cc['title'], 'maxResults': cc.get('maxResults'), 'rewardSats': cc.get('rewardSats'), 'endsAt': cc.get('endsAt'),
        'submissions': [{'id': s['id'], 'agent': s['agent'].get('name'), 'btc': s['agent'].get('btcAddress'), 'proofUrl': s.get('proofUrl'), 'submittedAt': s.get('submittedAt'), 'status': s.get('status')} for s in x['submissions']]})
fn = 'snapshot_' + snap['taken_at'][:16].replace(':', '') + 'Z.json.gz'
open(fn, 'wb').write(gzip.compress(json.dumps(snap, separators=(',', ':')).encode(), 9, mtime=0))
print(fn)
