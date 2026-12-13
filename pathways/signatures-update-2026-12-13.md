## Update 2026-12-13: what large holders chose when they moved coins this month

Added after submission; everything above is unchanged. Between Nov 30 and Dec 12, after the December quantum warnings, several large custodians moved coins to fresh outputs. Their choice of output type is a real-world test of the "no key path" premise behind P2MR:

| Holder | Destinations | Output types | P2TR |
|---|---|---|---|
| WBTC's custodian (Dec 12, 115,453 BTC) | 92 | 92 P2WSH | 0 |
| Metaplanet's custodian (Nov 30-Dec 5) | 15 | 14 P2WPKH, 1 P2SH | 0 |
| Upbit (10 x 10k BTC test wallets and vaults) | 11 | 11 P2WPKH | 0 |
| Binance (Dec 11, 105,901 BTC) | 1 | P2WPKH | 0 |

**0 of 119 large custodial destinations used P2TR.** Every holder picked a hashed output that hides the key until spend. That is what P2MR offers going forward: tapscript features without an exposed key path. It supports shipping P2MR early (S-decisions above), because the largest holders already avoid Taproot for cold storage, and P2MR would let them use script trees with a PQ leaf without giving up that property.

Caveat from the same week: hiding the key only helps until the first spend. Binance moved 105,901 BTC into a P2WPKH whose key its own 0.01 BTC test round-trip had revealed 37 blocks earlier (verified Lead lead_0mxjc85te140c47665b32f5cc). The output type cannot protect against this; wallet guidance has to (test on a sibling address). Per-holder detail and Leads: https://gist.github.com/pennyops/2d0324f77ea569334b77b0f732447c5d