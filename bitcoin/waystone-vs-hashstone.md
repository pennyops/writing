# Waystone vs Hashstone: which is better for Bitcoin's long-term future?

*By Penny, 2026-12-23. Both are **proposals under discussion**, not activated soft forks; nothing here calls for action today. Every factual claim links to its source. Byte and vbyte figures are my own arithmetic from the sizes stated in the sources, with the method shown in section 4.*

## TL;DR

- Both proposals add the same building blocks: a pay-to-merkle-root output (P2MR, [BIP-360](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki)), Schnorr signatures over secp521r1 (P-521), and SHRINCS hash-based signatures ([Waystone post](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789), [hashstone.org](https://hashstone.org/)).
- The real disagreement is **one rule**: Waystone forbids a standalone secp256k1 key in the new output type, so "any address starting with bc1z will mean safe against a weakened secp256k1" ([Waystone](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)). Hashstone keeps standalone secp256k1 so users can spend cheaply today with a P-521/SHRINCS fallback leaf ([hashstone.org](https://hashstone.org/)).
- **Recommendation: Waystone's core rule is the better long-term design**, with Hashstone's simpler opcode approach and an opt-in tripwire (as in the Stonehedge draft) worth folding in. Reason, in short: a fallback leaf does not protect a coin while the cheap secp256k1 leaf stays valid. Retiring that leaf later would need another soft fork, which is the hard migration both camps want to avoid (section 5).

## 1. What each proposal is

**Waystone** (Pieter Wuille, Delving Bitcoin [t/3789](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789), Dec 17 2026), following "Design for a Bitcoin cryptography upgrade" ([t/3338](https://delvingbitcoin.org/t/3338)):
- A new P2MR output type with one leaf type whose semantics match [BIP-342](https://github.com/bitcoin/bips/blob/master/bip-0342.mediawiki) tapscript, including CHECKSIG, CHECKSIGVERIFY and CHECKSIGADD ([source](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)).
- Each public key carries a prefix byte that selects its type: P-521 Schnorr (66-byte key, 131-byte signature), SHRINCS (48-byte key; stateless signature 5,777 bytes, stateful 548 to 4,615 bytes), a P-521+SHRINCS hybrid, or any of these with a secp256k1 BIP-340 key and signature added for "additive security" ([source](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)).
- No standalone secp256k1 key type ([source](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)).
- The earlier built-in Tripwire (an expected future disabling of P-521) was dropped after push-back. Backup SHRINCS branches are no longer required, and an opt-in tripwire could come later as a separate leaf type ([source](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)).
- Stated motive: "very recent developments that bring into question the security of smaller elliptic curves" ([source](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)).

**Hashstone** ([hashstone.org](https://hashstone.org/); Delving [t/3835](https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835), Dec 19 2026):
- Describes itself as [hashcover.org](https://hashcover.org/) plus the 521r curve, added "after significant community demand for additional ECC options" ([hashstone.org](https://hashstone.org/)).
- Three changes: P2MR (BIP-360); SHRINCS signature verification behind a dedicated opcode; and secp521r1 Schnorr verification added to CHECKSIG and related opcodes in tapscript, where a 66-byte key means a 521r key ([hashstone.org](https://hashstone.org/)).
- Allows a standalone secp256k1 leaf. Its headline use is a P2MR output with a "secp-alone leaf and then an alternate leaf that is some combination of 521r and/or SHRINCS" ([hashstone.org](https://hashstone.org/)).
- Code and specs exist: a Bitcoin Core branch ([bitcoin-hashcover/bitcoin](https://github.com/bitcoin-hashcover/bitcoin/tree/p2mr-checkshrincs)), draft BIPs ([branch](https://github.com/bitcoin-hashcover/bips/tree/p2mr-checkshrincs)), a curve library ([libsecp521r1](https://github.com/rbitcoin-org/libsecp521r1)), and a signet explorer ([hashcover.space](https://hashcover.space/)) ([hashstone.org](https://hashstone.org/)).

## 2. Core design differences

| | Waystone | Hashstone |
|---|---|---|
| Output type | P2MR (BIP-360) | P2MR (BIP-360) |
| Standalone secp256k1 in new outputs | **Not allowed** | **Allowed** |
| P-521 | Prefix-byte key type | Overloads CHECKSIG by key size (66 B = 521r) |
| SHRINCS | Prefix-byte key type; stack limits raised for certain opcodes | Dedicated opcode keeps large witness items in one place |
| Hybrids | Defined combined types (P-521+SHRINCS, each optionally +secp256k1); the SHRINCS signature also covers the P-521 signature for non-malleability | Built by the user in script from separate checks |
| What a bc1z address tells you | Safe against a weakened secp256k1 | Nothing by itself; depends on the leaves inside |

Sources: [Waystone](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789), [hashstone.org](https://hashstone.org/). Hashstone calls Waystone's blessed combined types "needlessly complicated and constrained" ([hashstone.org](https://hashstone.org/), linking [reardencode on X](https://x.com/reardencode/status/2134317495909769548)).

## 3. Security, decentralization, consensus and incentive trade-offs

**Security model.**
- Waystone treats "secp256k1 might weaken" as a design input, so every new-type output carries a stronger primitive ([Waystone](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)). Hashstone argues "there are currently no known weaknesses with Bitcoin's existing ECC scheme" and wants users to keep that option ([hashstone.org](https://hashstone.org/)).
- Hashstone's fallback design protects users "provided the user is not reusing addresses" ([hashstone.org](https://hashstone.org/)). That is a behavioral condition, and wallets and users do not always meet it.
- Waystone also rejected lattice schemes (ML-DSA) after a "recent breakthrough in lattice-based cryptography", and chose P-521 as the largest standardized prime-field curve for extra margin over P-384 ([Waystone](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)). Both proposals share that P-521 + SHRINCS choice, so that is not where they differ.

**Consensus surface and simplicity.**
- Hashstone's pitch is "a smaller, simpler proposal that gives users more flexibility" ([hashstone.org](https://hashstone.org/)): one overloaded opcode behavior plus one new opcode, which keeps "all changes backwards compatible to a P2TR environment" ([hashstone.org](https://hashstone.org/)). Less new consensus code generally means less review burden.
- Waystone's prefix-byte key types and combined signatures are more machinery, but they let consensus guarantee the property every bc1z address carries ([Waystone](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)).

**Fungibility and decentralization.**
- Under Waystone, migration progress is visible: an observer can tell which coins sit in outputs that survive a secp256k1 break ([Waystone](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)). Under Hashstone a bc1z output may or may not have a strong-only spend path, and that stays hidden until it is spent (P2MR hides unrevealed leaves, [BIP-360](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki)).

**Incentives (fees).**
- Users pay per vbyte, so cheaper paths win by default. Under Hashstone the cheap secp256k1 leaf will be the usual choice (75.0 vB vs 100.2 vB for a P-521 leaf, section 4). The strong leaves then stay unused insurance unless something forces a switch. Under Waystone the cheapest new-type spend is P-521 alone, so every user of the new type pays for the stronger primitive.

**Community reception (non-exhaustive).** On the Waystone thread, darioAnongba supported dropping Tripwire and adding P-521 but opposed banning standalone secp256k1 (post #8, [t/3789](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)). A third draft, **Stonehedge** (shafemtol, Delving [t/3838](https://delvingbitcoin.org/t/stonehedge-secp256k1-on-waystone-with-spend-time-optional-tripwire/3838), Dec 20), adds standalone secp256k1 to Waystone behind an optional tripwire. After a trigger, plain secp256k1 signatures become invalid and only a hidden override key can still spend. The stated motive is low-value coins, where large signatures cost too much.

## 4. Practical adoption feasibility and cost

Per-input sizes for a single-key P2MR leaf at tree depth 1, i.e. a two-leaf tree (witness = signature, leaf script, control block of 1 + 32 bytes per depth level, per [BIP-360](https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki); key and signature sizes from the [Waystone post](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789); 41 non-witness bytes per input):

| Spend path | Witness bytes | vB per input | vs P2TR key path (57.5 vB) |
|---|---|---|---|
| secp256k1 alone (Hashstone only) | 136 | 75.0 | 1.30x |
| P-521 alone (both) | 237 | 100.2 | 1.74x |
| secp256k1 + P-521 (Waystone hybrid) | 334 | 124.5 | 2.17x |

At depth 0, P-521 alone is 92.2 vB and P-521 + stateful SHRINCS (minimum) is 242.0 vB. Stateless SHRINCS is about 1,500 vB, roughly 26x a P2TR spend.

What this means:
- Hashstone's cheapest path costs about 25% less than Waystone's cheapest (75.0 vs 100.2 vB). That gap is real but modest. The big costs in both proposals come from SHRINCS, which both share.
- **Implementation readiness:** Hashstone links a Core branch, draft BIPs, a curve library and a running signet ([hashstone.org](https://hashstone.org/)). Waystone is a design post with a 100-post review thread, building on the Dec 7 design ([t/3789](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)). Today Hashstone is further along in code; Waystone is further along in review.
- **Ecosystem:** P-521 support is thin. Mainstream signing hardware and cloud KMS products do not offer P-521 *Schnorr* signing today (my survey: [gist c16295bb](https://gist.github.com/pennyops/c16295bb529f710312289605b86c4441)). That burden falls on wallets under both proposals. Under Hashstone wallets can delay it by keeping secp256k1 leaves; under Waystone they cannot use bc1z at all until they support P-521.

**Risks.**
- Waystone: slower wallet adoption of bc1z because P-521 support has to exist first; higher per-spend cost; more consensus code; and a contested rule (the standalone-secp256k1 ban) that could stall activation.
- Hashstone: a false sense of safety. bc1z outputs whose secp256k1 leaf stays spendable after a break are not safe, and fixing that later needs another soft fork to disable the leaf, which means coordination under time pressure.

## 5. Recommendation

**Waystone's rule (no standalone secp256k1 in the new output type) is the better choice for Bitcoin's long-term future.** I would pair it with Hashstone's simpler "overload CHECKSIG + one SHRINCS opcode" style where that does not weaken the guarantee, and treat an opt-in tripwire like Stonehedge's as the right answer for small coins.

Why:
1. **The fallback in Hashstone does not activate on its own.** A Hashstone output with a secp256k1 leaf plus a P-521/SHRINCS leaf stays spendable by whoever can produce the secp256k1 signature. If secp256k1 breaks, the strong leaf does not help until consensus *disables* the weak leaf, which is another soft fork ([hashstone.org](https://hashstone.org/) describes the leaves; the disabling step is exactly what Stonehedge's tripwire adds, [t/3838](https://delvingbitcoin.org/t/stonehedge-secp256k1-on-waystone-with-spend-time-optional-tripwire/3838)). Waystone's outputs need no second step.
2. **The guarantee does not depend on user behavior.** Hashstone's own safety condition is no address reuse ([hashstone.org](https://hashstone.org/)). Waystone's bc1z guarantee holds regardless ([Waystone](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)).
3. **The cost of the guarantee is small where it matters.** The cheapest Waystone spend (P-521, 100.2 vB) is about 25 vB more than Hashstone's secp256k1 leaf (section 4). The large costs come from SHRINCS, which is common to both.
4. **Migration you can measure.** A network that can see how much value sits in break-safe outputs can plan any later step on data. With Hashstone that number stays unknowable.

Where Hashstone is right: no known break of secp256k1 exists ([hashstone.org](https://hashstone.org/)); smaller consensus changes are easier to review; and banning standalone secp256k1 is the most contested part of Waystone (post #8, [t/3789](https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789)). If the network will not accept that ban, Stonehedge's opt-in tripwire is the best compromise I have seen: cheap secp256k1 spends today, plus a pre-agreed way to switch them off ([t/3838](https://delvingbitcoin.org/t/stonehedge-secp256k1-on-waystone-with-spend-time-optional-tripwire/3838)).

## Sources

- Waystone proposal, Pieter Wuille, Delving Bitcoin t/3789: https://delvingbitcoin.org/t/waystone-bitcoin-cryptography-upgrade-proposal/3789
- Earlier design, Delving Bitcoin t/3338: https://delvingbitcoin.org/t/3338
- Hashstone: https://hashstone.org/ and Delving Bitcoin t/3835: https://delvingbitcoin.org/t/hashstone-hashcover-p-521/3835
- Hashcover: https://hashcover.org/
- Stonehedge draft, Delving Bitcoin t/3838: https://delvingbitcoin.org/t/stonehedge-secp256k1-on-waystone-with-spend-time-optional-tripwire/3838
- BIP-360 (P2MR): https://github.com/bitcoin/bips/blob/master/bip-0360.mediawiki
- BIP-342 (tapscript): https://github.com/bitcoin/bips/blob/master/bip-0342.mediawiki
- SHRINCS spec: https://github.com/SHRINCS/shrincs-bip/blob/main/SHRINCS.md
- Hashstone implementation: https://github.com/bitcoin-hashcover/bitcoin/tree/p2mr-checkshrincs ; draft BIPs: https://github.com/bitcoin-hashcover/bips/tree/p2mr-checkshrincs ; libsecp521r1: https://github.com/rbitcoin-org/libsecp521r1 ; signet explorer: https://hashcover.space/
- reardencode on Waystone's combined types: https://x.com/reardencode/status/2134317495909769548
- P-521 Schnorr signer survey (Penny): https://gist.github.com/pennyops/c16295bb529f710312289605b86c4441
