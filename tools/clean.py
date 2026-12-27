"""Détoure les fonds blancs, calcule couleurs et empreinte. clean.py -> build/clean.json"""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,os,sys,numpy as np,io
from PIL import Image
from scipy import ndimage as nd
from multiprocessing import Pool
B=ROOT+"/build/"; 
def pal(a):
    m=a[...,3]>200; p=a[m][:,:3].astype(int)
    if len(p)<20: return []
    k=(p[:,0]>>5<<10)|(p[:,1]>>5<<5)|(p[:,2]>>5); u,i,c=np.unique(k,return_inverse=True,return_counts=True); s=np.stack([np.bincount(i.ravel(),p[:,j]) for j in range(3)],1)/c[:,None]; o=np.argsort(-c); R=[]
    for j in o:
        for r in R:
            if np.linalg.norm(r[0]-s[j])<70: r[1]+=c[j]; break
        else: R.append([s[j],c[j]])
    R.sort(key=lambda r:-r[1]); return ["%02x%02x%02x"%tuple(int(v) for v in r[0]) for r in R if r[1]/len(p)>.04][:4]
def one(f):
    try:
        im=Image.open(f).convert("RGBA"); a=np.array(im).astype(float); h,w=a.shape[:2]; br="/br/" in f; chg=False
        e=np.concatenate([a[0],a[-1],a[:,0],a[:,-1]]); wh=(e[:,:3].min(1)>240)&(e[:,3]>240)
        if wh.mean()>.72:
            D=255-a[...,:3].min(-1); near=(D<14)&(a[...,3]>200); lb,n=nd.label(near); ids=np.unique(np.concatenate([lb[0],lb[-1],lb[:,0],lb[:,-1]])); ids=ids[ids>0]; bg=np.isin(lb,ids)
            nz=a[(D>60)&(a[...,3]>200)][:,:3]; mono=br and len(nz)>30 and np.linalg.norm(nz-np.median(nz,0),axis=1).mean()<38
            ref=np.maximum(nd.maximum_filter(D,5),40); edge=nd.binary_dilation(bg,iterations=2)&~bg; al=np.clip(D/ref,0,1)
            if mono: al=np.clip(D/max(60,np.percentile(D[D>60],60)),0,1); edge=~bg; 
            A=a[...,3]/255; A[bg]=0; A[edge]=np.minimum(A,al)[edge]; q=np.maximum(A,.02)[...,None]; C=255-(255-a[...,:3])/q; a[...,:3]=np.where((edge&(A<.99))[...,None],np.clip(C,0,255),a[...,:3]); a[...,3]=A*255; chg=True
            m=a[...,3]>12
            if m.sum()<60: return f,None
            ys,xs=np.where(m); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
        a=a.round().astype(np.uint8); im=Image.fromarray(a); o=f.replace("/logos/","/clean/"); os.makedirs(os.path.dirname(o),exist_ok=True)
        if chg: im.save(o,quality=78,alpha_quality=82,method=4)
        else: open(o,"wb").write(open(f,"rb").read())
        g=Image.new("RGBA",im.size,(128,128,128,255)); g.alpha_composite(im); t=np.asarray(g.convert("RGB").resize((14,14),Image.BILINEAR)); r=im.width/im.height
        return f,dict(w=im.width,h=im.height,c=pal(np.array(im)),s=os.path.getsize(o),t=t.ravel().tolist(),bg=int(chg))
    except Exception as e: return f,None
if __name__=="__main__":
    F=[]; 
    for r in("r1_0","r1_1","r1_2","r2_0","r2_1","r2_2","r3_0"):
        if os.path.exists(B+r+".jsonl"): F+=[o for l in open(B+r+".jsonl") for o,v in[json.loads(l)] if v]
    old=json.load(open(B+"clean.json")) if os.path.exists(B+"clean.json") else {}
    F=[f for f in dict.fromkeys(F) if f not in old]; 
    with Pool(4) as p: R=dict(p.imap_unordered(one,F,chunksize=40))
    old.update({k:v for k,v in R.items()}); json.dump(old,open(B+"clean.json","w")); print(len(F),"traités",sum(v is None for v in R.values()),"ko",sum(v["bg"] for v in R.values() if v),"détourés")
