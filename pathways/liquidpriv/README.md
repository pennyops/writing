# Liquid CT privacy census (Dec 10, 2026)

liquid_nonce.py parses raw Liquid transactions (Elements TxOut: asset 33 B, amount 1/9/33 B, nonce 1/33 B, script) from an esplora API
and counts non-fee outputs whose ConfidentialNonce is a 33-byte EC point (sender's ECDH key) and whose amount is blinded.

Usage: python3 liquid_nonce.py <number of blocks back from tip>   (env LAPI overrides the esplora base URL)

nonce_s869.json: full 150-block run, blocks 4,182,232-4,182,381 (liquid.bullbitcoin.com/api, Dec 10 2026 ~09:22 EST):
1,265 of 1,266 non-fee outputs carry a 33-byte nonce point, 1,264 a blinded amount; 544 outputs went to 102 scripts that received more than once (max 61).
