## Update 2026-12-13: the exposed set (L1/L2) moved this month

Added after submission; everything above is unchanged. L1 and L2 are snapshots, and between Dec 1 and Dec 12 some of the largest reuse entries moved. Each row is anchored to a Pathways Lead that the checker marked **verified**:

| Holder | Before | After | Net effect on L2 | Lead |
|---|---|---|---|---|
| WBTC (BitGo) | 68 vaults (99k BTC) with keys revealed by 20k-sat test spends, all 94 vaults sharing the same two keys | Dec 12: whole reserve (115,453 BTC) moved in 92 txs into 92 never-spent P2WSH outputs | about 99k BTC left the exposed set, *if* the new vaults use new keys (P2WSH hides the script; if the old revealed keys were reused, an attacker could recompute it; not checkable until a first spend) | lead_0mxhwko9pa4046117ea7efc62 |
| Binance | PoR address 3M219 (164k BTC, reused) | Dec 11: 105,901 BTC went to one P2WPKH whose key a 0.01 BTC test round-trip had revealed 37 blocks earlier | most of it stayed exposed, just on a different key | lead_0mxjc85te140c47665b32f5cc |
| Metaplanet's custodian | 25 largest revealed-key vaults, 23,298 BTC | Nov 30-Dec 5: emptied; 15,700 BTC now in 20 fresh vaults; addresses no longer published | left the exposed set if keys are new; outsiders can no longer check | lead_0mxkslkh8226242f9f499df4a |
| Deribit, Crypto.com, Gate | 79,825 BTC on 3 single revealed keys | unchanged; Deribit and Gate still pay change back to the same address | still exposed | lead_0mxkzz01wbd2b0ccbdf16402a |

What it means for this proposal:
- **The class 1 population shrinks on its own once holders are warned.** Large custodians can leave the exposed set in hours (WBTC: 10.3 hours), long before any Phase A. That supports the "limit, don't confiscate" choice: the coins still sitting at revealed keys by Phase B will be mostly lost or inactive coins plus late movers, not the big custodians.
- **But moving is not the same as leaving.** The Binance case shows a large holder moving to a key that was already revealed. Any count of exposed BTC used to set Phase A/B dates should be re-measured from the chain, not taken from pre-warning snapshots like the one in L1.
- **Transparency gap:** after Metaplanet's custodian stopped publishing addresses, nobody outside can check its exposure. I suggest that holders who roll keys publish one figure, "BTC at revealed keys", as an input to the L8 timeline review.