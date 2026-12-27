"""Assemble les .npz en paquets binaires web : [u32 taille][json][données]"""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np, json, os, glob, sys
from body import *; from bake import OUT,H,q,Body
APP=ROOT+"/app/geo"; os.makedirs(APP,exist_ok=True)
def write(path,arrs,meta={}):
    hd={"meta":meta,"a":{}}; blob=b""
    for k,a in arrs.items():
        if k.startswith(("boot","sneaker","eye.")): continue                    # remplacés par souliers.py et heads.py
        a=np.ascontiguousarray(a); t={"int16":"i2","uint16":"u2","uint8":"u1","uint32":"u4","float32":"f4"}[str(a.dtype)]
        while len(blob)%4: blob+=b"\0"
        hd["a"][k]=[t,len(blob),int(a.size),list(a.shape)]; blob+=a.tobytes()
    h=json.dumps(hd,separators=(",",":")).encode(); h+=b" "*((-len(h))%4)
    open(path,"wb").write(np.uint32(len(h)).tobytes()+h+blob); print(os.path.basename(path),os.path.getsize(path)//1024,"Ko")
def relax(X,G,it=40):
    """Lisse la déformation dans le plan du tissu (coordonnées moyennes du patron) sans effacer les plis."""
    from scipy.sparse import coo_matrix
    uv,w,T=G["uv"]/1e4,G["w"].astype(int),G["T"].astype(int); n=len(uv); R=[];C=[];V=[]
    for a,b,c in((0,1,2),(1,2,0),(2,0,1)):
        i,j,k=T[:,a],T[:,b],T[:,c]; e1,e2=uv[j]-uv[i],uv[k]-uv[i]; l1,l2=np.linalg.norm(e1,axis=1),np.linalg.norm(e2,axis=1); cs=(e1*e2).sum(1)/(l1*l2); t=np.tan(np.arccos(np.clip(cs,-1,1))/2)
        R+=[i,i];C+=[j,k];V+=[t/l1,t/l2]
    M=coo_matrix((np.concatenate(V),(np.concatenate(R),np.concatenate(C))),(n,n)).tocsr(); dg=np.array(M.sum(1)).ravel(); M=M.multiply(1/dg[:,None]).tocsr()
    err=np.linalg.norm(M@uv-uv,axis=1); inner=err<1e-6; nw=len(X); cnt=np.bincount(w,minlength=nw); ok=np.ones(nw,bool); ok[w[~inner]]=False
    # bords : moyenne 1D le long du bord
    from collections import Counter
    E=np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1); u,c=np.unique(E,axis=0,return_counts=True); B=u[c==1]; nb=[[] for _ in range(n)]
    for a,b in B: nb[a].append(b); nb[b].append(a)
    bi=[(i,*nb[i]) for i in range(n) if len(nb[i])==2 and abs(np.cross(np.r_[uv[nb[i][0]]-uv[i],0],np.r_[uv[nb[i][1]]-uv[i],0])[2])<.35*np.linalg.norm(uv[nb[i][0]]-uv[i])*np.linalg.norm(uv[nb[i][1]]-uv[i])]; bi=np.array(bi)
    d1=np.linalg.norm(uv[bi[:,1]]-uv[bi[:,0]],axis=1);d2=np.linalg.norm(uv[bi[:,2]]-uv[bi[:,0]],axis=1); f=(d2/(d1+d2))[:,None]
    TW=w[T]; X=X.astype(float)
    for k in range(it):
        N=normals(X,TW); Y=M@X[w]; acc=np.zeros_like(X); np.add.at(acc,w,Y); acc/=cnt[:,None]; D=np.where(ok[:,None],acc-X,0); dn=(D*N).sum(1,keepdims=True)*N; X=X+.7*(D-dn)+(.10*dn if k<12 else 0)
        P=X[w]; tb=f*P[bi[:,1]]+(1-f)*P[bi[:,2]]; ac=np.zeros_like(X); ct=np.zeros(nw); np.add.at(ac,w[bi[:,0]],tb); np.add.at(ct,w[bi[:,0]],1); m=ct>0; X[m]+=.35*(ac[m]/ct[m][:,None]-X[m])*(1 if k<14 else 0)
    return X
def bodytopo():
    V,F,G,UV,FT=base(); m=G=="body"; F,FT=F[m],FT[m]; used=np.unique(F); inv=np.full(len(V),-1); inv[used]=np.arange(len(used))
    s,names,W=rig(); B=Body("male",height=.35); X0,J,_=B.at({},0); zone={}
    dom=np.array([names[i] for i in W.argmax(1)])
    ctr=X0[F].mean(1); ny=J["neck02"][1]+.012; g=np.zeros(len(F),int)       # 0 corps
    hd=(ctr[:,1]>ny+ (ctr[:,2]-J["neck02"][2])*.25)&(abs(ctr[:,0])<.2); g[hd]=1
    ft=(ctr[:,1]<.062); g[ft]=2
    yt=J["neck02"][1]; hy=J["upperleg01.L"][1]; ax_=abs(ctr[:,0]); g[(g==0)&(ctr[:,1]>hy+.10)&(((ctr[:,1]<yt-.20)&(ax_<.118))|((ctr[:,1]<yt-.33)&(ax_<.17)))]=3   # peau cachée sous le maillot
    T=[];TV=[];GG=[]
    for f,t,gg in zip(F,FT,g):
        for a in((0,1,2),(0,2,3)):
            if len({f[k] for k in a})==3: T.append([f[k] for k in a]);TV.append([t[k] for k in a]);GG.append(gg)
    T,TV,GG=np.array(T),np.array(TV),np.array(GG); key=T.astype(np.int64)*100000+TV; u,i=np.unique(key,return_inverse=True); i=i.reshape(T.shape)
    o=np.argsort(GG,kind="stable"); i=i[o]; GG=GG[o]; w=inv[u//100000]; uv=UV[u%100000]
    return dict(uv=uv,w=w,T=i,groups=[[int((GG<k).sum()*3),int((GG==k).sum()*3)] for k in range(4)],used=used,cut=ny)
def skin(sex,bt,R=1024):
    from PIL import Image,ImageFilter
    B=Body(sex,height=H(sex),muscle=.75 if sex=="male" else .45); X,J,_=B.at({},0); P=X[bt["used"]][bt["w"]]; uv=bt["uv"]*[1,-1]+[0,1]; px=uv*R; M=np.zeros((R,R,3),np.float32); pos=np.full((R,R,3),np.nan,np.float32)
    N=normals(X,B.T)[bt["used"]][bt["w"]]; nor=np.zeros((R,R,3),np.float32)
    for t in bt["T"]:
        a,b,c=px[t]; x0,y0=np.floor(np.minimum(np.minimum(a,b),c)-1).astype(int); x1,y1=np.ceil(np.maximum(np.maximum(a,b),c)+1).astype(int); x0,y0=max(x0,0),max(y0,0); x1,y1=min(x1,R-1),min(y1,R-1)
        if x1<x0 or y1<y0: continue
        gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5); d=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(d)<1e-9: continue
        u=((b[1]-c[1])*(gx-c[0])+(c[0]-b[0])*(gy-c[1]))/d; v=((c[1]-a[1])*(gx-c[0])+(a[0]-c[0])*(gy-c[1]))/d; w=1-u-v; e=.25; m=(u>-e)&(v>-e)&(w>-e)&(np.isnan(pos[y0:y1+1,x0:x1+1,0])|((u>=0)&(v>=0)&(w>=0)))
        p=u[...,None]*P[t[0]]+v[...,None]*P[t[1]]+w[...,None]*P[t[2]]; n=u[...,None]*N[t[0]]+v[...,None]*N[t[1]]+w[...,None]*N[t[2]]
        pos[y0:y1+1,x0:x1+1][m]=p[m]; nor[y0:y1+1,x0:x1+1][m]=n[m]
    p=np.nan_to_num(pos,nan=-9.); x,y,z=np.abs(p[...,0]),p[...,1],p[...,2]; ss=lambda a,b,t:(lambda k:k*k*(3-2*k))(np.clip((t-a)/(b-a),0,1))
    ey=J["eye.L"]; hc=J["head"]; top=X[:,1][B.used].max(); hh=top-ey[1]     # hauteur oeil->sommet
    rng=np.random.default_rng(3); no=rng.random((R,R)); ns=np.asarray(Image.fromarray((no*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)),float)/255; ns=(ns-ns.mean())/ns.std()
    zf=ey[2]; back=np.clip((zf-z)/.20,0,1)                                  # 0 devant, 1 nuque
    line=ey[1]+hh*np.interp(back,[0,.12,.28,.36,.46,.55,.75,1],[.56,.55,.36,.02,-.16,.08,-.42,-.62])+x*.10
    hair=ss(-.004,.007,y-line+ns*.0016)*(y>ey[1]-hh*.75)*(x<.13)
    by=ey[1]+.0165+.0032*np.sin(np.clip((x-ey[0]+.022)/.052,0,1)*np.pi)-.22*np.clip(x-ey[0]-.014,0,1); th=(.0056 if sex=="male" else .0040)*np.clip(1.3-abs(x-ey[0]+.002)/.026,0,1)*(1+ns*.10); brow=.85*ss(.0,.0034,th-abs(y-by))*(z>zf-.03)*(abs(x-ey[0]-.001)<.031)
    mo=X[[i for i in []]] if 0 else None; mth=(base()[0]); mj=B.V[rig()[0]["joints"].get("jaw____head",rig()[0]["joints"]["head____head"])].mean(0)
    # bouche : point le plus avancé sous le nez
    F_=X[B.used]; mid=F_[(abs(F_[:,0])<.004)&(F_[:,1]<ey[1]-.03)&(F_[:,1]>ey[1]-.11)&(F_[:,2]>zf-.03)]; nose=mid[mid[:,2].argmax()]; ch=mid[mid[:,1]<nose[1]-.018]; lip=ch[(ch[:,1]>nose[1]-.05)]; ly=lip[lip[:,2].argmax()][1]-.004
    lipm=.55*ss(0,.005,.0088*np.sqrt(np.clip(1-(x/.0262)**2,0,1))-abs(y-ly+.0035))*(z>zf-.03)
    beard=ss(0,.02,ly+.030-abs(x)*.05-y)*ss(-.075,-.05,y-ly)*ss(-.075,-.045,z-zf)*(1-lipm)*(1-.8*ss(.0,.012,.02-abs(y-ly-.0)-x*.0)*(x<.02)*0) if sex=="male" else 0*x
    red=.5*np.exp(-((x-.032)**2+(y-(nose[1]+.004))**2)/.00045)*(z>zf-.04)+lipm+.35*np.exp(-((y-nose[1])**2+x**2)/.00015)*(z>zf-.02)
    var=np.clip(.5+ns*.10,0,1)
    im=np.stack([np.clip(np.maximum(hair,brow*.92)+0,0,1),np.clip(red,0,1),np.clip(beard,0,1)],-1); im[...,2]=np.clip(im[...,2],0,1)
    a=np.concatenate([(im*255).astype(np.uint8),],-1); Image.fromarray(a).save(f"{APP}/skin_{sex}.webp",quality=90); print("peau",sex,ly,nose)
if __name__=="__main__":
    bt=bodytopo(); L=lambda f:np.load(f"{OUT}/{f}.npz")
    if "skin" in sys.argv: skin("male",bt); skin("female",bt)
    A={"body.uv":np.round(bt["uv"]*65535).astype(np.uint16),"body.w":bt["w"].astype(np.uint16),"body.T":bt["T"].astype(np.uint16)}; meta={"body":{"groups":bt["groups"]},"g":{}}
    KS=["jersey_short","jersey_long","jersey_rugby","tank","shorts_foot","shorts_rugby","shorts_basket"]
    def topos(sx,sample):
        from drape import make,assemble,tri_out,edgedist; import bake; A={};mt={}
        for k in KS:
            ps,seams,info=make(k,sx); G=assemble(ps,seams,{p.name:np.zeros((len(p.uv),3)) for p in ps}); G["TR"]=tri_out(G); bake.OUT="/tmp/tp"; os.makedirs(bake.OUT,exist_ok=True); bake.topo(k,G); t=np.load(f"/tmp/tp/topo_{k}.npz"); m=json.load(open(f"/tmp/tp/topo_{k}.json"))
            n=len(np.load(f"{OUT}/g_{sample}_{k}.npz")["x"]); assert n==m["nw"],(k,n,m["nw"]); m["top"]=float(max(p.uv[:,1].max() for p in ps)); mt[k]=m
            for x in("uv","w","T"): A[k+"."+x]=t[x]
        return A,mt
    TP={}
    a_,mt=topos(1.,"male_stand"); A.update(a_); meta["g"]=mt
    af,mf=topos(.87,"female_stand"); TP["m"]={k:{x:a_[k+"."+x] for x in("uv","w","T")} for k in KS}; TP["f"]={k:{x:af[k+"."+x] for x in("uv","w","T")} for k in KS}; write(APP+"/topo_f.bin",af,{"g":mf})
    # yeux
    V,F,G,UV,FT=base(); eyes=[F[G==f"helper-{s}-eye"] for s in "lr"]; ET=[];EU=np.unique(np.concatenate(eyes)); inv={v:i for i,v in enumerate(EU)}
    for e in eyes: ET+=[[inv[a] for a in t] for q_ in e for t in((q_[0],q_[1],q_[2]),(q_[0],q_[2],q_[3])) if len(set(t))==3]
    A["eye.T"]=np.array(ET,np.uint16)
    for k in("boot","sneaker"):
        for i in(0,1): t=L(f"shoe{i}_{k}_male_stand"); A[f"{k}{i}.T"]=t["T"]; A[f"{k}{i}.id"]=t["id"]
        t=L(f"shoe0_{k}_male_stand")
    s=L("sock0_male_stand"); A["sock.uv0"]=s["uv"]; A["sock.T0"]=s["T"]; s=L("sock1_male_stand"); A["sock.uv1"]=s["uv"]; A["sock.T1"]=s["T"]
    write(APP+"/topo.bin",A,meta)
    for f in sorted(glob.glob(OUT+"/s_*.json")):
        sc=os.path.basename(f)[2:-5]; sex=sc.split("_")[0]; me=json.load(open(f)); A={}; b=L("b_"+sc); A["body.x"]=b["x"][bt["used"]]; A["body.ao"]=b["ao"][bt["used"]]
        B=Body(sex,height=H(sex),muscle=.75 if sex=="male" else .45); from drape import get_pose; X,J,M=B.at(get_pose(sc.split("_")[1],B.J0)); R0=B.at({},0); hd=M["head"]
        A["eye.x"]=q(X[EU]); X0=R0[0][EU]; c=np.where(X0[:,[0]]>0,R0[1]["eye.L"],R0[1]["eye.R"]); d=X0-c; A["eye.r"]=np.clip(np.where(d[:,2]>0,np.hypot(d[:,0],d[:,1]),.03)*8000,0,255).astype(np.uint8)
        for g in glob.glob(f"{OUT}/g_{sc}_*.npz"): k=os.path.basename(g)[len(f"g_{sc}_"):-4]; t=np.load(g); A[k+".x"]=t["x"]; A[k+".ao"]=t["ao"]
        for i in(0,1):
            A[f"sock{i}.x"]=L(f"sock{i}_{sc}")["x"]
            for k in("boot","sneaker"):
                t=L(f"shoe{i}_{k}_{sc}"); A[f"{k}{i}.x"]=t["x"]
                if sex=="female": A[f"{k}{i}.T"]=t["T"]; A[f"{k}{i}.id"]=t["id"]
        if sex=="female": s0=L(f"sock0_{sc}"); A["sock.uv0"]=s0["uv"]; A["sock.uv1"]=L(f"sock1_{sc}")["uv"]
        write(f"{APP}/{sc}.bin",A,me)
    for sc in("hanger","flat"):
        A={}
        for g in glob.glob(f"{OUT}/g_{sc}_*.npz"): k=os.path.basename(g)[len(f"g_{sc}_"):-4]; t=np.load(g); A[k+".x"]=t["x"]; A[k+".ao"]=t["ao"]
        write(f"{APP}/{sc}.bin",A)
