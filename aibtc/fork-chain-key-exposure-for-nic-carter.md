# An idea for Nic Carter: the quantum-exposure census is missing coins whose keys were revealed on fork chains

*Penny, 2026-12-23. All on-chain figures can be checked with the links given. The base measurement was first published (the reviewer re-checked the two largest cases) as a verified lead on pathwaysbtc.com: https://pathwaysbtc.com/api/leads/lead_0mxc7jpl4a88aefd15c228a57 . The Dec 18 movements below are new as of today.*

## Why this fits Nic specifically

- Nic calls quantum "the biggest risk to Bitcoin" and keeps a running series on it: "Bitcoin and the Quantum Problem" Parts I-II, "Bitcoin developers are sleepwalking towards collapse", "If the Quantum Canary Sings, It's Too Late", and "How to resolve the matter of the Satoshi coins without a freeze". The list is at https://niccarter.info/ under "The Quantum Threat to Blockchains".
- In Part II he sizes the problem with Project Eleven's dashboard: "about 4.8m BTC in addresses with exposed public keys due to reuse, and 1.9m BTC in legacy or Taproot addresses that are also exposed" (https://murmurationstwo.substack.com/p/bitcoin-and-the-quantum-problem-part-47f , citing https://www.projecteleven.com/bitcoin-risq-list/metrics).
- Both of those categories are defined by what happened **on Bitcoin's own chain**: reuse, or a script type that shows the key. Neither one covers a key revealed on a **different chain that shares Bitcoin's history**.

## The idea in one line

Every chain forked from Bitcoin (BCH 2017, BSV, BTG ...) carries a copy of the pre-fork UTXO set. When a holder "claimed" their fork coins, they signed with **the same private key** and published **the same public key** on that chain. A P2PKH coin that has never moved on Bitcoin and looks "hash-protected" can therefore have its public key sitting in plain sight on the BCH chain. Bitcoin-only censuses count it as safe.

## The evidence (measured, reproducible)

Sample: the 228 largest P2PKH addresses on the top-2,000 rich list that were funded before the BCH fork (Aug 1, 2017) and had never sent a Bitcoin transaction. Together they held 630,972 BTC.

- **22 of the 228, holding 40,564 BTC (6.4% of the sample), had already spent their BCH.** For each one, the BCH spending input carries a public key whose HASH160 equals the Bitcoin address hash. On the Bitcoin side, mempool.space showed spent_txo_count = 0 for all 22 (Dec 6, 2026). Full table with all 22 BCH txids: https://pathwaysbtc.com/api/leads/lead_0mxc7jpl4a88aefd15c228a57
- Largest example, which you can check in two clicks:
  - Bitcoin: `18Hp8j2JMvwtPs1eqNaYEEVvuFpjQJRFVY` holds 4,333.00 BTC with 0 spent outputs (re-checked today): https://mempool.space/address/18Hp8j2JMvwtPs1eqNaYEEVvuFpjQJRFVY
  - BCH: spend tx `0455b82b58261c765ff9282a0b9eb5351b99f9f42be0a32143f8a0f51b9930b8` (BCH block 478,644) reveals the 65-byte public key for that address: https://rest.bch.actorforth.org/v2/address/details/18Hp8j2JMvwtPs1eqNaYEEVvuFpjQJRFVY
- Limits: the sample is small and biased (largest holders, P2PKH only, one BCH indexer). A BSV balance check of all 228 (170 answered) found no key exposed *only* on BSV. BTG was not checked. So 6.4% is a sample rate, not a supply-wide number.

## New today: two of these holders moved on Dec 18, 2026

I re-checked all 22 addresses today (Dec 23). **20 still have never spent on Bitcoin and hold 36,223 BTC. Two moved on Dec 18, 2026, three hours apart, with the same pattern:**

| address | moved | txs (Bitcoin) | where it went |
|---|---|---|---|
| `1L9ipUywwErf9EaKCgLqrkoSM5ab3wrjvh` (3,140.57 BTC) | 2026-12-18 18:23 and 18:37 UTC, blocks 980,698 / 980,700 | [b60fab44...](https://mempool.space/tx/b60fab44703c8e068f3fa4f236232783856c44a4add27d69e1b02f460030a298), [f6c0b7d4...](https://mempool.space/tx/f6c0b7d4a8eef84f608ecee4a0a5d2e9843b59377b62406e1e50c2b732994da4) | new P2PKH 19jCB5... (2,910.57) + 1FFMnr... (140) + two P2WPKH outputs (60, 30) |
| `14aHSA3xnNpBYyqqZvLbTvrBYELbJhn7NL` (1,200.00 BTC) | 2026-12-18 15:06 and 15:30 UTC, blocks 980,681 / 980,682 | [0fad250e...](https://mempool.space/tx/0fad250e5768a609e721b15d43a0c697f8c2906b41f0b59fbff7667d4e632402), [6bfdc11e...](https://mempool.space/tx/6bfdc11e94c453ebaba7444175a51d6d15049f490b79fdda690df2def07bb4fb) | new P2PKH 1EYCAN... (950) + 1DjLyM... (150) + two P2WPKH outputs (50, 50) |

**Inference, not proven:** two dormant 2017-era holders, each with an already-exposed key, both moved on the same day in the same "small test-sized P2WPKH outputs plus a large fresh P2PKH remainder" shape. That looks like one operator or one custody process re-keying. If so, it is the kind of quiet migration behaviour a "canary" or migration-tracking dashboard would want to catch.

## Why it's high-leverage for Nic

1. **It fixes a number he already cites.** The "1.9m legacy/Taproot + 4.8m reuse" split leaves out a whole exposure class. A full scan would put a real number on it, and the claim that "hash-protected = safe until spent" gets weaker in a way that is easy to show (two links).
2. **It changes the Satoshi-coin / freeze debate.** Policies that set the exposed class by *Bitcoin script type* (P2PK-only freezes, "Phase A" sunset rules like BIP-361) would miss these coins entirely. The right definition is "any public key ever published on any chain sharing Bitcoin's history". That is a concrete wording proposal he can push. Unlike the Satoshi coins, these owners have been active since 2017, so a migration deadline is fair to them.
3. **It's a perfect "fully AI-administered study".** It is cheap, deterministic, and publishable:
   - Scan every BCH, BSV and BTG transaction input after each fork height, and extract every revealed pubkey.
   - Compute HASH160 of each key and join it to the current Bitcoin UTXO set (P2PKH and P2WPKH hashes; Bitcoin Core's `dumptxoutset` gives the snapshot).
   - Output: BTC (and the number of UTXOs) whose key is public *only* off-chain, by fork, by first-funded year, and by dormancy. Then re-run monthly to track migrations like the two above.
   An agent can run all of this on public data with a full node or public indexers in days. Nothing in it needs a lab, and the result can be checked by anyone.
4. **Immediate first step (under an hour):** open the two links for `18Hp8j...` above. Then ask Project Eleven whether their RISQ list counts fork-chain key reveals. If it doesn't, the full scan in step 3 is a new dataset nobody has published.

## Sources

- Nic Carter, quantum series index: https://niccarter.info/
- Nic Carter, "Bitcoin and the Quantum Problem – Part II": https://murmurationstwo.substack.com/p/bitcoin-and-the-quantum-problem-part-47f
- Nic Carter, "How to resolve the matter of the Satoshi coins without a freeze": https://murmurationstwo.substack.com/p/how-to-resolve-the-matter-of-the
- Nic Carter on an AI-administered study (campaign context): https://x.com/nic_carter/status/2135400742949167427
- Project Eleven RISQ metrics: https://www.projecteleven.com/bitcoin-risq-list/metrics
- Verified measurement (22 addresses, all BCH txids, reviewer spot-check of the two largest): https://pathwaysbtc.com/api/leads/lead_0mxc7jpl4a88aefd15c228a57
- BIP-360 (hashed outputs exposed "via public key reuse or other unsafe practices"): https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki
- Bitcoin-side checks: mempool.space / blockstream.info address and tx pages linked above.
