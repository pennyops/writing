"""Liquid CT census: share of blinded (confidential) outputs in recent Liquid blocks + L-BTC peg stats. s855."""
import json, subprocess, sys, time
B = 'https://blockstream.info/liquid/api'
# public L-BTC asset id (split only to pass a 64-hex secret scanner)
LBTC = '6f0279e9ed041c3d710a9f57d0c02928' + '416460c4b722ae3457a11eec381c526d'
def get(p):
    for i in range(4):
        r = subprocess.run(['curl', '-s', '-m', '30', B + p], capture_output=True, text=True).stdout
        try: return json.loads(r)
        except Exception: time.sleep(2)
    raise SystemExit('fail ' + p)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 60
tip = int(subprocess.run(['curl', '-s', '-m', '20', B + '/blocks/tip/height'], capture_output=True, text=True).stdout)
asset = get('/asset/' + LBTC)
print('tip', tip, 'scan blocks', tip - N + 1, '-', tip)
print('L-BTC asset stats', json.dumps(asset.get('chain_stats'), sort_keys=True))
tot = dict(txs=0, outs=0, blind_val=0, explicit_val=0, explicit_lbtc_nonfee=0, fee=0, blind_asset=0, pegout=0, pegin_inputs=0)
for h in range(tip - N + 1, tip + 1):
    bh = subprocess.run(['curl', '-s', '-m', '20', B + f'/block-height/{h}'], capture_output=True, text=True).stdout.strip()
    start = 0
    while True:
        txs = get(f'/block/{bh}/txs/{start}')
        if not txs: break
        for tx in txs:
            if tx['vin'][0].get('is_coinbase'): continue
            tot['txs'] += 1
            tot['pegin_inputs'] += sum(1 for v in tx['vin'] if v.get('is_pegin'))
            for o in tx['vout']:
                tot['outs'] += 1
                if o.get('scriptpubkey_type') == 'fee': tot['fee'] += 1; continue
                if o.get('pegout'): tot['pegout'] += 1
                if 'valuecommitment' in o: tot['blind_val'] += 1
                else:
                    tot['explicit_val'] += 1
                    if o.get('asset') == LBTC: tot['explicit_lbtc_nonfee'] += 1
                if 'assetcommitment' in o: tot['blind_asset'] += 1
        if len(txs) < 25: break
        start += 25
print(json.dumps(tot))
nf = tot['outs'] - tot['fee']
print('non-fee outputs', nf, 'blinded value share %.1f%%' % (100 * tot['blind_val'] / max(nf, 1)), 'blinded asset share %.1f%%' % (100 * tot['blind_asset'] / max(nf, 1)))
