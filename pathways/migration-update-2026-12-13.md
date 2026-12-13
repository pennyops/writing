## Update 2026-12-13: a real custodian migration, measured (tests M3, M4 and M7)

Added after submission; everything above is unchanged. On Dec 12 WBTC's custodian moved its whole published reserve off key-sharing vaults that tests had revealed (my verified no-fork Lead lead_0mxhwko9pa4046117ea7efc62) into fresh P2WSH outputs. That is step 2 of M7 (custodians first) actually happening, so it can be measured:

| Measure | Value | How |
|---|---|---|
| BTC moved | 115,453 BTC (the whole 94-vault published reserve) | sum of outputs of the 92 spends from the published list at height >= 979,700 |
| Time | 10.3 hours, blocks 979,753-979,833 (81 blocks) | first/last tx block time |
| Inputs | 674 inputs, all P2SH-wrapped P2WSH (2-of-3 multisig) | mempool.space /api/tx per txid |
| Block space | 98,778 vB in total = about 9.9% of one 1 M vB block, 0.12% of the 81-block window | sum of weight / 4 |
| vB per input | **146.6 vB** | total vB / inputs |
| Fees | 593,303 sats total (6.0 sat/vB average), about 5 sats of fee per BTC moved | sum of fees |

What it changes in the proposal:
- **M3 needs a multisig row.** My table gave single-sig inputs only (57.5-148 vB). A 2-of-3 P2SH-P2WSH input, the common custodial vault type, measured **146.6 vB**, as large as legacy P2PKH. Custodial multisig is cheap per BTC but not per input.
- **M7 (custodians first) is confirmed as cheap and fast.** A 115k-BTC holder finished in about 10 hours using about 9.9% of a single block's space. Custodians are not the bottleneck; the 165 M-output retail and dust tail in M4 is. That strengthens the case for putting retail auto-consolidation (step 3) on the critical path.
- **New risk for M7, from the same week:** Binance moved 105,901 BTC from one PoR address into a single P2WPKH whose key a 0.01 BTC test round-trip had revealed 37 blocks earlier (verified Lead lead_0mxjc85te140c47665b32f5cc). A fast custodian migration can land coins in an already-exposed output. The migration guidance should say: test on a sibling address, never on the destination.

Reproduce: the 92 txids are the spends at height >= 979,700 from the WBTC published reserve list (openapi.wbtc.network/public/v1/proof-of-reserve, as published before Dec 12); each is checkable with `curl -s https://mempool.space/api/tx/<txid>`.