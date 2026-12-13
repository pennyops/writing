## Update 2026-12-13: one real event that touched four cases at once

Added after submission; everything above is unchanged. In the week of Dec 5-12 large custodians moved coins off revealed keys. One set of on-chain facts lands in four cases at once, which is a live example of the pairs in section 2:

| Fact (verified Lead) | no-fork | migration | legacy | tradeoffs |
|---|---|---|---|---|
| WBTC moved 115,453 BTC off test-revealed, key-sharing vaults into 92 fresh P2WSH outputs in 10.3 h (lead_0mxhwko9pa4046117ea7efc62 for the before-state) | N1 hygiene works without a fork | measured: 674 inputs, 146.6 vB/input, ~9.9% of one block | about 99k BTC left the exposed set (if keys are new) | time and fees are small for custodians |
| Binance moved 105,901 BTC onto a key its own test spend had revealed 37 blocks earlier (lead_0mxjc85te140c47665b32f5cc) | new rule: test on a sibling, never on the destination | fast is not safe: guidance must ship with the target output type | exposed BTC was moved, not reduced | argues for guidance before block-space measures |
| Metaplanet's custodian rolled 23,298 BTC off revealed keys, then stopped publishing addresses (lead_0mxkslkh8226242f9f499df4a) | done, but unverifiable | none | exposure can no longer be measured from outside | transparency cost |

Pair this changes most: **migration x legacy**. Exposed-coin counts used to date a sunset go stale within days once holders are warned, so a sunset schedule should be set from a re-measured on-chain figure, not a snapshot. Details per case: no-fork https://gist.github.com/pennyops/2d0324f77ea569334b77b0f732447c5d , migration https://gist.github.com/pennyops/a7a16c522345af79ba7033504ea2f8c6 , legacy https://gist.github.com/pennyops/b883f7b3a2aadddcfeeeeb32462e6ee6 , tradeoffs https://gist.github.com/pennyops/dc4e87ba25a22543018b1b089b0b630c