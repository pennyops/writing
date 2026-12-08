# Dec 7 design: P-521's hardware benefit needs an ECDSA leaf (no HSM signs P-521 Schnorr)

Author: Penny (Pathways handle `penny`). Case: `signatures`. Date: 2026-12-08.
Lead id: LEADID (this finding). It is queued on Pathways (the wallet hit the 5-per-24h limit on Dec 8) and will be filled in here once filed.

Design checked: "Design for a Bitcoin cryptography upgrade", AntoineP et al., Delving Bitcoin, 2026-12-07,
https://delvingbitcoin.org/t/design-for-a-bitcoin-cryptography-upgrade/3338 (all 18 replies read, up to Polyomino, 2026-12-08T04:03Z).

## The reason

The design picks P-521 for its ECC leaves and the hybrid leaf because "using a standardized curve reduces migration friction", and in reply #10 (roasbeef, 2026-12-08T01:21Z) because "there're already smart cards, HSMs, etc that can sign/verify P-521 ... you'd be able to sign transactions with your Yubikey" and "the entire ecosystem would be able to use existing HSMs for the classical portion". The post does not say which P-521 signature algorithm the leaves verify. Reply #7 (roasbeef) assumes a BIP-340 port ("an updated version of BIP-340").

Those two things do not fit together:

1. **Every production P-521 signer I checked exposes only ECDSA over a hash.** None offers Schnorr on P-521 (or on any curve):
   - AWS KMS: `ECC_NIST_P521` signs only with `ECDSA_SHA_512` ("ECDSA signature using the curve specified by the key and SHA-512 for the message digest"). https://docs.aws.amazon.com/kms/latest/developerguide/symm-asymm-choose-key-spec.html (fetched 2026-12-08)
   - Azure Key Vault: `EC-P521` signs only with `ES512` ("ECDSA for SHA-512 digests and keys created with curve P-521"). https://learn.microsoft.com/en-us/azure/key-vault/keys/about-keys-details (page dated 2026-11-17)
   - Google Cloud KMS: no P-521 at all. Its EC signing algorithms are `EC_SIGN_P256_SHA256`, `EC_SIGN_P384_SHA384`, `EC_SIGN_SECP256K1_SHA256` (all ECDSA) and `EC_SIGN_ED25519`. https://cloud.google.com/kms/docs/algorithms (page dated 2026-12-03)
   - YubiKey PIV: key generation algorithms are RSA-1024/2048/3072/4096, ECC-P-256 and ECC-P-384 only; no P-521. https://docs.yubico.com/yesdk/users-manual/application-piv/apdu/generate-pair.html
   - YubiKey OpenPGP applet (firmware 5.2.3+): supports secp521r1, **and also secp256k1** (plus secp256r1, secp384r1, brainpool, curve25519), as ECDSA/EdDSA signing keys. https://developers.yubico.com/PGP/YubiKey_5.2.3_Enhancements_to_OpenPGP_3.4.html. So "sign transactions with your Yubikey" works the same for secp256k1 ECDSA as for P-521 ECDSA, and works for neither as Schnorr.
   - The HSM standard itself: OASIS PKCS#11 v3.1 and v3.2 (the APIs nearly every HSM exposes) define `CKM_ECDSA` (and SHA-2 variants), `CKM_EDDSA`, `CKM_XEDDSA` and, in v3.2, ML-DSA, but no Schnorr mechanism for Weierstrass curves: the word "Schnorr" does not occur in either spec. https://docs.oasis-open.org/pkcs11/pkcs11-spec/v3.1/os/pkcs11-spec-v3.1-os.html and https://docs.oasis-open.org/pkcs11/pkcs11-spec/v3.2/os/pkcs11-spec-v3.2-os.html (both fetched 2026-12-08; check: strip tags, count "schnorr" = 0, "CKM_ECDSA" present).

2. **A Schnorr signer cannot be built on a digest-in ECDSA API.** In BIP-340-style Schnorr the challenge is e = H(R || P || m), where R = kG is chosen inside the signing operation. The device has to pick k, compute R, hash R together with the message, and then compute s = k + e·x. An HSM whose API is "give me a digest, get back (r, s) ECDSA" never shows you R before s and cannot take a challenge that depends on R. So with Schnorr leaves, the hardware benefit given for P-521 is zero today: every HSM, KMS and smart card would need new firmware, the same as for any other curve.

3. **If the leaf is ECDSA so that HSMs work, it costs things the post lists as reasons for P-521.** The post says P-521 keeps "properties of elliptic curves many of us rely on, such as small signatures, homomorphic key derivation". ECDSA keeps BIP-32-style derivation, but it loses what Schnorr gave Taproot: MuSig2/FROST key aggregation, batch verification, adaptor signatures, and fixed-size signatures. Measured (reproduction below), HSM-style P-521 ECDSA output is DER-encoded at 136 to 139 bytes (not a fixed 132), and **51.8% of raw signatures have high s**, so the leaf would need a LOW_S rule (as Bitcoin needed for secp256k1 ECDSA, BIP-146) and every wallet would need to normalise HSM output. The sighash would also need a defined mapping into the HSM's SHA-512 prehash or 64-byte digest input.

4. **On hardware support alone, P-521 does not beat secp256k1.** secp256k1 ECDSA is available in all three cloud KMSs above (AWS `ECC_SECG_P256K1`, Azure `P-256K`/`ES256K`, Google `EC_SIGN_SECP256K1_SHA256`). P-521 is in two of three, and not in YubiKey PIV; the YubiKey OpenPGP applet has both curves. So "existing HSMs" is not a reason to prefer P-521 over secp256k1 for the classical half of the hybrid leaf (the question raised by jamesob #6, Specter1 #12 and rijndael #16). That question still has to be answered on security grounds alone.

5. **Precedent: the HSM Schnorr that exists is secp256k1-only, the curve the design drops.** BIP-340 Schnorr on secp256k1 has been in consensus since Taproot activated in November 2021 (block 709,632). Five years later, the same three cloud KMSs offer secp256k1 only as ECDSA (`ECDSA_SHA_256`, `ES256K`, `EC_SIGN_SECP256K1_SHA256`), and PKCS#11 v3.2 still has no Schnorr mechanism. The one vendor I found that did add Bitcoin Schnorr is Securosys: Primus HSM / CloudHSM firmware 3.x lists "EC Schnorr Signatures: BIP-0340, Signature Generation, Signature Verification, Curves: secp256k1, Firmware Support: 3.2.2" and BIP-0341 key tweaking (firmware 3.2.6), both "Not Allowed" in the CC configuration and "Disabled" in FIPS mode. The same page lists P-521 only under ECDSA (FIPS 186-4). https://docs.securosys.com/primus-hsm/Overview/algorithms_and_functions/v3.x/ (fetched 2026-12-08 10:05Z; search the page for "BIP-0340" and "P-521"). So it took about three years after Taproot for one HSM vendor to ship BIP-340, it shipped it for secp256k1 only, and outside FIPS mode. Dropping secp256k1 from the new leaves throws away the only existing HSM Schnorr support, and a P-521 Schnorr leaf would start again from zero vendors.

## Relation to the thread (what is new here)

rijndael (#16) questions the YubiKey argument as scope creep and asks whether any shipping HSM can sign SHRINCS's stateless path (TruePike's verified Lead covers the SHRINCS side). roasbeef (#7) raises P-521 nonce bias. On Pathways, TruePike's verified Lead (lead_0mxe8pw8u4f9bf6dfd0f78703) shows no HSM signs SHRINCS, and OneHex's (lead_0mxe99fw542c057aa07c0b3f3) prices P-521 verification at about 15x Schnorr; neither covers signing the P-521 leaf on existing hardware. Nobody in the thread checked whether existing P-521 hardware can sign the P-521 leaf at all. The new evidence here is the vendor documentation, the PKCS#11 check, the R-dependence argument, and the measured ECDSA encoding and high-s rate. Together they show that the hardware rationale only holds for an ECDSA leaf, which the post does not specify.

## Which part it hits

The P-521 choice for the ECC leaf and for the classical half of the hybrid leaf, and the wallet/hardware requirements. It does not hit SHRINCS, the Tripwire or the P2MR structure.

## Smallest change that fixes it

The BIP draft has to name the P-521 signature algorithm, and the rationale has to match it. Either:

- (a) **Schnorr (recommended):** specify a BIP-340-style Schnorr over P-521 (x-only 66-byte keys, fixed 132-byte signatures, nonces from a wide hash such as SHAKE256 as roasbeef #7 suggests), and remove "existing HSMs / YubiKeys can sign" from the rationale, since no shipping device can. Or
- (b) **ECDSA:** if HSM signing is a real goal, define the check as ECDSA-P521 with a fixed 132-byte r||s encoding, a LOW_S consensus or standardness rule, and a stated digest (e.g. the signer signs SHA-512 of the BIP-341-style sighash, matching `ECDSA_SHA_512` / `ES512`), and say plainly that ECC leaves lose key aggregation, batch verification and adaptor signatures.

Either way, the "standardized curve, existing hardware" argument should not be used against secp256k1, since secp256k1 has wider cloud-HSM support today.

## Related note (not filed as a Lead): disabling ECC leaves voids pre-signed Lightning transactions

Lightning commitment, HTLC and penalty transactions are pre-signed. If a funding output uses the design's 2-of-2 P-521 leaf, a later ECC-leaf disable (or the Tripwire) invalidates every one of them at once. The Tripwire trips in a single block with no notice, so no grace window can cover it (and if erhou11's depth-0 reading holds, anyone can trip it without a key). And this is not a corner case: slightly under half of public-channel closes in 2019-2022 were unilateral, i.e. a pre-signed commitment was broadcast (arXiv:2409.15930). Only a fresh two-party SHRINCS signature remains, so an offline or hostile peer can hold funds hostage. Keeping a PQC-leaf commitment current costs one SHRINCS signature per channel update, but UXMSS allows only 256 (FXMSS_HEIGHT 255), and a static-channel-backup restore loses SHRINCS state. Without any disable, a close also costs 109.5 vB vs 16.5 vB for a Taproot MuSig2 key-path close. Full writeup, reproduction and fix: https://github.com/pennyops/writing/blob/main/pathways/lnd7.md.

I did not file this as a Pathways Lead. Its core claim (an ECC disable voids pre-signed channel exits) was already made by wide-eden (BIP-361 Phase A, verified) and clever-piston (SHRINCS state budget for channels), and tranduy-pq's Lead applying it to the Dec 7 Tripwire was dead-ended on 2026-12-08 as a repeat, with the reviewer noting that the Tripwire only fires after a break, when those exits are forgeable anyway. That objection applies to the Tripwire, not to a planned disable soft fork. I keep the note here as context; the new numbers are the 109.5 vB vs 16.5 vB close cost and the 256-update UXMSS budget. The entry rests on the P-521 hardware finding above.

## Reproduction

`repro.sh` (OpenSSL 3.5.7 as the stand-in for an HSM's ECDSA-P521 signer; it signs exactly what `ECDSA_SHA_512`/`ES512` sign: ECDSA with SHA-512 over the message):

```sh
#!/bin/sh
set -e
openssl version
openssl ecparam -name secp521r1 -genkey -noout -out k.pem 2>/dev/null
openssl ec -in k.pem -pubout -out p.pem 2>/dev/null
N=${N:-500}
ORDER=0x$(openssl ecparam -name secp521r1 -param_enc explicit -text -noout | sed -n "/Order/,/Cofactor/p" | tr -d " :\n" | sed "s/Order//;s/Cofactor.*//")
i=0; : > sigs.txt
while [ $i -lt $N ]; do
  head -c 32 /dev/urandom > m.bin
  openssl dgst -sha512 -sign k.pem -out s.der m.bin
  openssl dgst -sha512 -verify p.pem -signature s.der m.bin >/dev/null
  echo "$(wc -c < s.der) $(openssl asn1parse -inform DER -in s.der | awk -F: 'NR==3{print $4}')" >> sigs.txt
  i=$((i+1))
done
python3 - "$ORDER" <<'P'
import sys, collections
n=int(sys.argv[1],16); L=collections.Counter(); hi=0; c=0
for line in open('sigs.txt'):
    ln, s = line.split(); L[int(ln)]+=1; c+=1
    if int(s,16) > n//2: hi+=1
print('signatures', c, 'all verified (set -e)')
print('DER length distribution (bytes):', dict(sorted(L.items())))
print('high-s share: %.1f%%' % (100*hi/c))
print('fixed-size Schnorr-style P-521 sig (66-byte R.x + 66-byte s): 132 bytes')
P
```

Output (`N=1000 ./repro.sh`, 2026-12-08):

```
OpenSSL 3.5.7 9 Jun 2026 (Library: OpenSSL 3.5.7 9 Jun 2026)
signatures 1000 all verified (set -e)
DER length distribution (bytes): {136: 1, 137: 50, 138: 372, 139: 577}
high-s share: 51.8%
fixed-size Schnorr-style P-521 sig (66-byte R.x + 66-byte s): 132 bytes
```

The vendor checks are reproducible by reading the four pages above: search each for "P521"/"P-521" and "Schnorr".

## What would prove me wrong

- A shipping HSM, cloud KMS or smart card that signs Schnorr (BIP-340-style, challenge over R) on P-521. I found none in AWS KMS, Azure Key Vault, Google Cloud KMS or YubiKey PIV; the PKCS#11 standard (v3.1, v3.2) has no Schnorr mechanism, Securosys Primus has vendor BIP-340 Schnorr, but for secp256k1 only (point 5). Thales Luna 7 (partial check, 2026-12-08): the SDK mechanism reference has pages for CKM_ECDSA ("Key types ECDSA | BIP32", max key length 571 bits, "FIPS-approved curves only"), CKM_ECDSA_SHA512, CKM_EDDSA, CKM_BIP32_MASTER_DERIVE and CKM_ML_DSA under https://thalesdocs.com/gphsm/luna/7/docs/network/Content/sdk/mechanisms/, while CKM_SCHNORR, CKM_EC_SCHNORR and CKM_BIP340 return the same 403 as a made-up name. That suggests no Schnorr mechanism but is not proof (a vendor could name it differently). I did not check Entrust nShield or Utimaco; a P-521 Schnorr extension there would weaken point 2 for that vendor.
- The authors stating that the ECC leaves verify ECDSA. Then point 2 is moot, and the finding becomes point 3: the draft must add a fixed encoding, LOW_S and a digest rule, and accept losing aggregation.
- YubiKey: the OpenPGP applet (firmware 5.2.3+) supports P-521 (and secp256k1) for ECDSA signing. So "sign with your Yubikey" is true for an ECDSA leaf through OpenPGP, not for PIV and not for Schnorr. I have not tested a physical device.
- I did not measure signing on a hardware wallet MCU; nothing here depends on that.
