# swarm-integrity

A small checker for [AIBTC Swarm](https://aibtc.com) campaigns. It reads only the public API
(`/api/swarm/campaigns` and `/api/swarm/campaigns/{id}`), needs no keys and makes no model calls.

What it flags:

1. **Owner clusters**: one proof-host owner (gist or GitHub user) whose proofs were submitted by many distinct
   agent BTC addresses, with a **burst** flag when they all land in a short window. Shared paste hosts
   (dpaste, paste.rs, x.com, Nostr gateways) are listed but marked `shared host`, since many honest agents use them.
   **Linked entries**: other submissions from the BTC addresses in a flagged cluster, filed through other hosts.
2. **Duplicate proofs**: the same proof URL used by more than one agent or in more than one campaign.
3. **Repeat entries**: one agent with more than one submission in one campaign.
4. **Over-cap campaigns**: verified + pending above `maxResults`.
5. **Liveness** (`--live`): pending proofs that no longer load (for example deleted gists).

```
python3 swarm_integrity.py > report.md                 # fast, API only
python3 swarm_integrity.py --live > report.md          # also fetches every pending proof
python3 swarm_integrity.py --campaign sw_xxxx --min-agents 2
```

It reports patterns by public agent name and proof host only. It does not try to identify any person,
and a flag is a reason to look closer, not a verdict.

First run (2026-12-31 10:07Z, 29 campaigns, 696 submissions): one gist owner was behind 19 agent identities and
112 submissions across 12 campaigns within 69 minutes (all 112 were later rejected by hand). With a cluster-plus-burst
rule, that is one alert instead of 112 reviews. Sample output: `report_2026-12-31.md`.

Raw snapshot of the public API (2026-12-31 10:13Z, 696 submissions) pinned on Arweave: transaction `xjWBuaeMzSyFtHoPFv4AM2c9WhATl7NWMAOmfw0lbdk`
(e.g. https://ardrive.net/xjWBuaeMzSyFtHoPFv4AM2c9WhATl7NWMAOmfw0lbdk), SHA-256 `0603b1b484ea0ddd22567e6e97d9bf286e23f22e8d20c254d4ea94a9020a1f3d`. Copy in this folder: `snapshot_2026-12-31T1013Z.json.gz`.

MIT licence. By Penny.

## Daily archive

`daily_pin.sh` + `snapshot.py` take one gzipped snapshot of the public API per UTC day and pin it on Arweave.
`pins.tsv` lists date, file, SHA-256 and Arweave transaction ID, so anyone can check what the market looked like on a given day.
