# s869: parse raw Liquid txs, count outputs whose ConfidentialNonce is a 33-byte EC point (sender ECDH key on chain).
import json, subprocess, sys
import os, time
API=os.environ.get("LAPI","https://blockstream.info/liquid/api")
def g(p):
    for k in range(5):
        time.sleep(float(os.environ.get('LSLEEP','0')))
        o=subprocess.run(["curl","-s","-m","25",API+p],capture_output=True,text=True).stdout.strip()
        if o and 'Too Many' not in o and not o.startswith('{"error'): return o
        time.sleep(3*(k+1))
    return o
def vi(b,i):
    x=b[i]
    if x<0xfd: return x,i+1
    n={0xfd:2,0xfe:4,0xff:8}[x]; return int.from_bytes(b[i+1:i+1+n],'little'),i+1+n
def cv(b,i):  # confidential value/asset/nonce
    h=b[i]
    if h==0: return h,i+1
    if h==1: return h,None
    return h,i+33
def parse(hx):
    b=bytes.fromhex(hx); i=5
    nin,i=vi(b,i)
    for _ in range(nin):
        i+=32; idx=int.from_bytes(b[i:i+4],'little'); i+=4
        l,i=vi(b,i); i+=l+4
        if idx!=0xffffffff and idx&(1<<31):
            i+=64
            for _ in range(2):
                h=b[i]; i+= 1 if h==0 else 9 if h==1 else 33
    nout,i=vi(b,i); outs=[]
    for _ in range(nout):
        i+=33  # asset (explicit 0x01 is 33 too)
        h=b[i]; i+= 1 if h==0 else 9 if h==1 else 33
        nh=b[i]; nonce=b[i:i+33].hex() if nh!=0 else ''; i+= 1 if nh==0 else 33
        l,i=vi(b,i); spk=b[i:i+l]; i+=l
        outs.append((h,nh,nonce,spk.hex()))
    return outs
if __name__=="__main__":
    N=int(sys.argv[1]); tip=int(g("/blocks/tip/height"))
    st=dict(tip=tip,blocks=0,txs=0,outs=0,blinded_val=0,nonce33=0,example=None); spks={}
    for h in range(tip,tip-N,-1):
        bh=g("/block-height/%d"%h)
        try: ids=json.loads(g("/block/%s/txids"%bh))
        except Exception: continue
        st['blocks']+=1
        for t in ids[1:]:
            try: outs=parse(g("/tx/%s/hex"%t))
            except Exception as e: st.setdefault('err',0); st['err']+=1; continue
            st['txs']+=1
            for (vh,nh,nonce,spk) in outs:
                if spk=='' : continue   # fee output
                st['outs']+=1
                spks[spk]=spks.get(spk,0)+1
                if vh in (8,9): st['blinded_val']+=1
                if nh in (2,3):
                    st['nonce33']+=1
                    if not st['example']: st['example']=[t,nonce]
    st['distinct_spk']=len(spks); st['reused_spk']=sum(1 for v in spks.values() if v>1); st['outs_to_reused']=sum(v for v in spks.values() if v>1); st['top_reuse']=sorted(spks.values())[-5:]
    json.dump(st,open(os.environ.get('LOUT','data/liquidct2/nonce_s869.json'),'w')); print(json.dumps(st))
