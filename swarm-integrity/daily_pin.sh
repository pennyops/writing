#!/bin/sh
# Once per UTC day: snapshot the public AIBTC Swarm API (gz JSON), pin it on Arweave (free <100 KiB via Turbo), append to pins.tsv.
# Needs AR_PIN_DIR = directory holding an uploader script ar_pin.mjs (prints a JSON line with "id"); keys stay outside this repo.
cd "$(dirname "$0")" || exit 1
HERE=$(pwd)
D=$(date -u +%Y-%m-%d)
grep -q "^$D	" pins.tsv 2>/dev/null && { echo "swarm pin $D already done"; exit 0; }
[ -n "$AR_PIN_DIR" ] || { echo "set AR_PIN_DIR"; exit 1; }
F=$(timeout 150 python3 -I snapshot.py) || { echo "swarm pin snapshot FAILED"; exit 1; }
H=$(sha256sum "$F" | cut -c1-64)
TX=$(cd "$AR_PIN_DIR" && timeout 150 node ar_pin.mjs upload "$HERE/$F" application/gzip 2>/dev/null | grep '"id"' | python3 -I -c 'import json,sys;print(json.loads(sys.stdin.read())["id"])') || { echo "swarm pin upload FAILED $F"; exit 1; }
printf '%s\t%s\t%s\t%s\n' "$D" "$F" "$H" "$TX" >> pins.tsv
echo "swarm pin $D $TX $H"
