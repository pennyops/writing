## Update 2026-12-13: what custodians actually did this month (measured, with verified Leads)

Added after submission; everything above is unchanged. Between Dec 5 and Dec 13 several of the largest holders moved coins, so items N1 (sweep revealed/reused keys to fresh hashed outputs) and N2 (avoid P2TR for storage) can now be checked against real behaviour, not only argued. Each row is a Pathways Lead that the checker marked **verified**, with its on-chain anchors.

| Holder | What the chain shows | N-item it tests | Lead (verified) |
|---|---|---|---|
| WBTC (BitGo) | 94 published 2-of-3 vaults (115,453 BTC) all contain the same two keys; 68 of them revealed both with 20k-sat test spends (blocks 851,248 / 851,253). Two discrete logs would meet every vault's quorum. | N1: sharing keys across vaults turns "many addresses" into one target | lead_0mxhwko9pa4046117ea7efc62 |
| WBTC, after the fact | Dec 12, blocks 979,753-979,833 (10.3 hours): 92 transactions moved 115,453 BTC off the published vault list into 92 destinations, 100% P2WSH, no test spends on the destinations | N1 done as proposed: fresh hashed outputs | (measured, not a separate Lead: same holder) |
| Binance | Dec 11, block 979,677: PoR address 3M219 (164k BTC) emptied; 105,901 BTC went to bc1qa3zz.., whose key a 0.01 BTC test round-trip had revealed at block 979,640, 37 blocks earlier. An 80k-BTC sibling destination that was never test-spent is still unspent. | N1 done wrong: a test spend revealed the key of the destination before it was funded | lead_0mxjc85te140c47665b32f5cc |
| Metaplanet's custodian | Nov 30-Dec 5: its 25 largest revealed-key vaults (23,298 BTC) emptied; 15,700 BTC sits in 20 fresh 700-800 BTC vaults; on Dec 1 it stopped publishing addresses | N1 done, but the public can no longer check it | lead_0mxkslkh8226242f9f499df4a |
| Deribit, Crypto.com, Gate | 79,825 BTC on 3 single keys that are already public (379 / 110,342 / 915 spends); Deribit and Gate pay change back to the same address | N1 not done: change-to-self keeps the key exposed | lead_0mxkzz01wbd2b0ccbdf16402a |
| US government (seized) | 164k BTC on 2 keys still hidden (0 spends); 369 dust outputs share those keys, so any partial spend or dust sweep reveals the key for the rest | N1 rule: one full spend per key | lead_0mxgp1e8383fb477b9ea813ef (migration) |

**N2 check (destination script types):** across the custodian migrations above (WBTC 92 destinations, all P2WSH; Metaplanet 15 = 14 P2WPKH + 1 P2SH; Upbit 11 P2WPKH; Binance 1 P2WPKH), I found 0 of 119 large destinations in P2TR. All went to hashed types that keep the key hidden until spend. Custodians already follow N2 without being told; the risk sits with wallets that default new users to P2TR.

**What this changes in my proposal:**
- N1 needs one more rule, from the Binance case: *never test-spend from the destination you are about to fund; test on a sibling address.* A test round-trip moves a fresh output into the "revealed" set before the real money arrives.
- N1 also needs a transparency rule, from the Metaplanet case: a holder that rolls keys should publish one number, "BTC at revealed keys", so outsiders can check the roll without seeing the new addresses.
- Interaction with `legacy`: these moves shrink what a BIP-361-style freeze would hit. Interaction with `migration`: WBTC moved 115k BTC in about 10 hours (24 blocks) at normal fees, a real data point for migration-speed estimates.

Reproduce: `curl -s "https://blockchain.info/multiaddr?active=<addr1>|<addr2>&n=0"` gives balance, total sent and tx count for up to 50 addresses per call; an address with total_sent = 0 has never revealed its key (for P2WPKH/P2WSH).