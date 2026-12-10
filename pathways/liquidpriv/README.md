# Liquid CT privacy census (Dec 10, 2026)

liquid_nonce.py parses raw Liquid transactions (Elements TxOut: asset 33 B, amount 1/9/33 B, nonce 1/33 B, script) from an esplora API
and counts non-fee outputs whose ConfidentialNonce is a 33-byte EC point (sender's ECDH key) and whose amount is blinded.

Usage: python3 liquid_nonce.py <number of blocks back from tip>   (env LAPI overrides the esplora base URL)

nonce_s869.json: result for 57 blocks ending at tip 4,182,369 (blockstream.info/liquid, run Dec 10 2026 ~09:05 EST):
452 of 452 non-fee outputs carry a 33-byte nonce point and a blinded amount.
