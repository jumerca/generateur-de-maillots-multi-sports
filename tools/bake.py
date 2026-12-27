"""Exporte tout : python bake.py scene <sexe> <pose> | hanger | flat | common"""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import sys,os,json,time,pickle,numpy as np
from drape import *
OUT=ROOT+"/build"; os.makedirs(OUT,exist_ok=True)
H=lambda s:.35 if s=="male" else .15
def ao(X,T,occ,n=48,dist=.5,side=1):
    import trimesh; N=normals(X,T)*side; V=np.concatenate([o[0]+0 for o in occ]); k=0;F=[]
    for o in occ: F.append(o[1]+k); k+=len(o[0])
    m=trimesh.Trimesh(V,np.concatenate(F),process=False); I=trimesh.ray.ray_pyembree.RayMeshIntersector(m) if 0 else m.ray
    rng=np.random.default_rng(0); acc=np.zeros(len(X)); g=(1+5**.5)/2
    for i in range(n):
        z=np.sqrt(1-(i+.5)/n); r=np.sqrt(1-z*z); a=2*np.pi*i/g; t=np.where(abs(N[:,[1]])<.9,[[0,1.,0]],[[1.,0,0]]); u=np.cross(t,N); u/=np.linalg.norm(u,axis=1,keepdims=True)+1e-9; w=np.cross(N,u)
        D=N*z+u*r*np.cos(a)+w*r*np.sin(a); acc+=I.intersects_any(X+N*.0035,D)
    return 1-acc/n
def kws(kind,sx=1.):
    k=dict(sway=1.,mu=.35,ease=(1.02,1.01),sx=sx)
    if kind=="jersey_long": k.update(asw=0.,f1=100,thick=.006)
    if kind=="tank": k.update(asw=.5)
    return k
def finish(G,kind,seed,body=None,k=1.,sx=1.):
    from pack import relax
    from folds import sculpt
    G["X"]=relax(G["X"],dict(uv=q(tex_uv(G)),w=G["w"],T=G["TR"])); G["X"]=sculpt(G,kind,seed,body,k,sx,flat=k==.5); return G
def mirror(G):
    """À plat : la moitié droite, mieux posée, sert de modèle à la gauche."""
    from scipy.interpolate import LinearNDInterpolator as LI, NearestNDInterpolator as NI
    X=G["X"]; V=X[G["w"]]; O=V.copy(); off=G["off"]; ps=G["panels"]; pr={"SL":"SR","F":"F","B":"B","FL":"FR","BL":"BR"}
    for a,b in pr.items():
        if a not in ps: continue
        A,Bp=ps[a].uv,ps[b].uv; S=V[off[b]:off[b]+len(Bp)]; q_=A*[-1,1]; from scipy.spatial import Delaunay
        M=NI(Bp,S)(q_); d,i=cKDTree(Bp).query(q_,k=6); w_=1/np.maximum(d,1e-5)**2; w_/=w_.sum(1,keepdims=True); L_=LI(Bp,S)(q_); M=np.where(np.isnan(L_),(S[i]*w_[...,None]).sum(1),L_); M=M*[-1,1,1]
        k=np.ones(len(A)) if a!=b else np.clip(A[:,0]/.05,0,1); O[off[a]:off[a]+len(A)]=V[off[a]:off[a]+len(A)]*(1-k[:,None])+M*k[:,None]
    Y=np.zeros_like(X); c=np.zeros(len(X)); np.add.at(Y,G["w"],O); np.add.at(c,G["w"],1); G["X"]=Y/c[:,None]
def noarms(B,X):
    W=rig()[2]; nm=rig()[1]; ix=[i for i,b in enumerate(nm) if b.split(".")[0] in("upperarm01","upperarm02","lowerarm01","lowerarm02","wrist") or b.startswith(("finger","metacarpal"))]; a=W[:,ix].sum(1)>.4
    return (X,B.T[~a[B.T].any(1)])
def outside(G,B,X):
    W=rig()[2]; nm=rig()[1]; N=normals(G["X"],G["TW"]); t=cKDTree(G["X"]); r={}
    for k in("upperarm","lowerarm") : v=B.used[W[B.used][:,[i for i,b in enumerate(nm) if b.startswith(k)]].sum(1)>.9]; d,i=t.query(X[v]); r[k]=int((((X[v]-G["X"][i])*N[i]).sum(1)>.003).sum())
    return r
def q(a): return np.clip(np.round(a*10000),-32767,32767).astype(np.int16)   # 0,1 mm
def tex_uv(G):
    nm=np.array(G["names"])[G["panel"]]; u=G["uv"].copy(); u[np.isin(nm,list(FLIP)),0]*=-1; return u
def topo(kind,G):
    nm=G["names"]; T=G["TR"]; P=G["panel"][T[:,0]]; o=np.argsort(P,kind="stable"); T=T[o]; P=P[o]
    # UV réorientées : triangles directs dans l'espace texture
    json_={"n":len(G["uv"]),"nw":int(G["w"].max()+1),"groups":[[n,int((P<i).sum()*3),int((P==i).sum()*3)] for i,n in enumerate(nm)],"edges":{}}
    d=G["panels"]
    for n in nm: json_["edges"][n]={k:[int(x+G["off"][n]) for x in v] for k,v in d[n].edge.items()}
    np.savez(f"{OUT}/topo_{kind}.npz",uv=q(tex_uv(G)),w=G["w"].astype(np.uint16),T=T.astype(np.uint16)); json.dump(json_,open(f"{OUT}/topo_{kind}.json","w"))
def save(kind,scene,G,occ):
    a=ao(G["X"],G["TW"],occ); from scipy.sparse import coo_matrix
    e=G["ed"][:,:2].astype(int); n=len(a); A=coo_matrix((np.ones(2*len(e)),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),(n,n)).tocsr(); dg=np.array(A.sum(1)).ravel()
    for _ in range(3): a=.4*a+.6*(A@a)/dg
    X=G["X"]
    for _ in range(1): X=.6*X+.4*(A@X)/dg[:,None] if 0 else X
    np.savez(f"{OUT}/g_{scene}_{kind}.npz",x=q(X),ao=(np.clip(a,0,1)*255).astype(np.uint8)); topo(kind,G)
# ---------- chaussettes / chaussures ----------
def socks(B):
    X0,J,_=B.at({},0); W=rig()[2]; out=[]
    for sd,m in(("L",1),("R",-1)):
        A,K=J["foot."+sd],J["lowerleg01."+sd]; nh,nt=64,44; import trimesh
        me=trimesh.Trimesh(X0,B.T,process=False); O=[];D=[];uv=[]
        for j in range(nh):
            y=.045+(K[1]-.035-.045)*j/(nh-1); t=(y-A[1])/(K[1]-A[1]); c=A+(K-A)*t; c[1]=y
            for i in range(nt+1):
                th=2*np.pi*i/nt-np.pi; O.append(c); D.append([np.sin(th)*m,0,np.cos(th)]); uv.append([th/np.pi,y])
        O,D=np.array(O),np.array(D); loc,ir,_=me.ray.intersects_location(O,D,multiple_hits=False); r=np.full(len(O),np.nan); r[ir]=np.linalg.norm(loc-O[ir],axis=1)
        r=r.reshape(nh,nt+1); r=np.where(np.isnan(r)|(r>.12),np.nanmedian(r,1)[:,None],r)
        from scipy.ndimage import gaussian_filter1d; r[:,-1]=r[:,0]; r=gaussian_filter1d(gaussian_filter1d(r,1.2,axis=0),1.,axis=1,mode="wrap"); r[:,-1]=r[:,0]
        P=O+D*(r.ravel()+.0042)[:,None]; idx=cKDTree(X0[B.used]).query(P,k=4)[1]; w=W[B.used][idx].mean(1); T=[]
        for j in range(nh-1):
            for i in range(nt): a=j*(nt+1)+i; b=a+nt+1; T+=[(a,a+1,b),(a+1,b+1,b)] if m>0 else [(a,b,a+1),(a+1,b,b+1)]
        out.append((P,np.array(uv),np.array(T),w))
    return out
def lbs(B,P,w,a=1.):
    names=rig()[1]; _,_,M=B.at(P,a); T=np.stack([M[b] for b in names]); Y=P_*1 if 0 else None; return T
def shoe(B,kind):
    """Champ de distance autour du pied -> marching cubes. id: 0 semelle,1 tige,2 lacets,3 crampons"""
    from skimage.measure import marching_cubes; from scipy.ndimage import distance_transform_edt as edt,gaussian_filter
    X0,J,_=B.at({},0); hs=.0028; F=J["foot.L"]; top={"boot":.104,"sneaker":.150}[kind]
    p,n=B.samples(X0); m=(p[:,1]<.23)&(p[:,0]>0); p,n=p[m],n[m]; lo=np.array([p[p[:,1]<.09][:,0].min()-.036,-.035,p[:,2].min()-.036]); hi=np.array([p[p[:,1]<.09][:,0].max()+.036,.19,p[:,2].max()+.036])
    ax=[np.arange(l,h,hs) for l,h in zip(lo,hi)]; Gd=np.stack(np.meshgrid(*ax,indexing="ij"),-1); d,i=cKDTree(p).query(Gd.reshape(-1,3),workers=2); sg=np.sign(((Gd.reshape(-1,3)-p[i])*n[i]).sum(1)); s=(d*sg).reshape(Gd.shape[:3])
    out=s<.030; clo=edt(~out)*hs-edt(out)*hs; up=gaussian_filter(clo,2.2)+.0245          # fermeture (gomme les orteils)
    Y=Gd[...,1]; foot=(s<.004)&(Y<.03); fp=foot.any(1); fp=edt(~fp)*hs-edt(fp)*hs; fp=gaussian_filter(fp,5); 
    toe=(Gd[...,2]-lo[2])/(hi[2]-lo[2]); th=.012 if kind=="boot" else .026; sole=np.maximum(fp[:,None,:]-(.0095 if kind=="sneaker" else .0062),np.maximum(-(Y+th-.010*np.clip((toe-.75)*4,0,1)**2),Y-(.007 if kind=="boot" else .012)))
    up=np.maximum(up,Y-top-.02*np.clip((.35-toe)*4,-.6,1)*(1 if kind=="sneaker" else .7)); up=np.maximum(up,-(Y+.004)); up=gaussian_filter(up,1.)
    f=np.minimum(up,sole); studs=np.full_like(f,1.)
    if kind=="boot":
        c=Gd[...,0]; z=Gd[...,2]; zs=[lo[2]+.03+(hi[2]-lo[2]-.06)*t for t in(.06,.17,.55,.70,.84)]
        for zz in zs:
            k=np.argmin(abs(ax[2]-zz)); col=np.where(fp[:,k]<-.012)[0]
            if len(col)<2: continue
            for x in(ax[0][col[0]],ax[0][col[-1]]): r=np.hypot(c-x,z-zz); studs=np.minimum(studs,np.maximum(r-.0055+(-.010-Y)*.12,np.maximum(-(Y+.024),Y+.008)))
    # lacets : petits cylindres sur le cou-de-pied
    lac=np.full_like(f,1.); zc=np.linspace(F[2]+.062,F[2]+.115,5)
    for zz in zc:
        k=np.argmin(abs(ax[2]-zz)); 
        cols=[]; 
        for ix in range(len(ax[0])):
            q_=np.where(up[ix,:,k]<0)[0]; cols.append(ax[1][q_[-1]] if len(q_) else -9)
        cols=np.array(cols); ix=np.argmax(cols); xs=ax[0][max(0,ix-6):ix+7]; ys=cols[max(0,ix-6):ix+7]
        for x,y in zip(xs,ys):
            if y>0: lac=np.minimum(lac,np.sqrt((Gd[...,0]-x)**2+(Y-y-.001)**2+(Gd[...,2]-zz)**2)-.0032)
    allf=np.minimum(np.minimum(f,lac),studs); v,t,_,_=marching_cubes(allf,0,spacing=(hs,)*3); v=v+lo; t=t[:,::-1]
    ii=np.clip(((v-lo)/hs).round().astype(int),0,np.array(f.shape)-1); g=lambda A:A[ii[:,0],ii[:,1],ii[:,2]]; ID=np.argmin(np.c_[g(sole),g(up),g(lac),g(studs)],1)
    import trimesh; me=trimesh.Trimesh(v,t,process=False); 
    if me.volume<0: t=t[:,::-1]; me=trimesh.Trimesh(v,t,process=False)
    trimesh.smoothing.filter_taubin(me,iterations=6); return np.array(me.vertices),np.array(me.faces),ID
def scene(sex,pn):
    B=Body(sex,height=H(sex),muscle=.75 if sex=="male" else .45); P=get_pose(pn,B.J0); X,J,M=B.at(P); sc=f"{sex}_{pn}"; f=1. if sex=="male" else .87; res={"joints":{k:np.round(v,4).tolist() for k,v in J.items() if k.split(".")[0] in("neck01","neck02","head","wrist","finger3-1","finger3-3","foot","lowerleg01","upperleg01","upperarm01","lowerarm01","eye")}}
    body=(X,B.T); np.savez(f"{OUT}/b_{sc}.npz",x=q(X),ao=(ao(X,B.T,[body])*255).astype(np.uint8))
    for sk,js in(("shorts_foot",["jersey_short","jersey_long"]),("shorts_rugby",["jersey_rugby"]),("shorts_basket",["tank"])):
        S=drape(sk,B,P,record=True,sx=f,sway=1.); sd=sum(map(ord,sc+sk)); finish(S,sk,sd,B.samples(X),sx=f); ns=normals(S['X'],S['TW']); bs=B.samples(X); bs=(np.r_[bs[0],S['X']+ns*.001],np.r_[bs[1],ns])
        for j in js:
            G=drape(j,B,P,under=S,**kws(j,f)); finish(G,j,sum(map(ord,sc+j)),bs,sx=f); print(outside(G,B,X)); save(j,sc,G,[body,(S["X"],S["TW"]),(G["X"],G["TW"])]); print(sc,j,round(time.time()-T0),flush=True)
        save(sk,sc,S,[noarms(B,X),(S["X"],S["TW"])]+([(G["X"],G["TW"])] if 1 else []))
    names=rig()[1]; Ms=np.stack([M[b] for b in names]); w2dm=lambda p:p*10+[0,B.y0,0]; dm2w=lambda p:(p-[0,B.y0,0])/10
    for i,(p,uv,T,w) in enumerate(socks(B)):
        A=np.einsum("vb,bij->vij",w,Ms); p2=dm2w(np.einsum("vij,vj->vi",A[:,:3,:3],w2dm(p))+A[:,:3,3]); np.savez(f"{OUT}/sock{i}_{sc}.npz",x=q(p2),uv=q(uv),T=T.astype(np.uint16))
    if pn=="stand" or 1:
        for k in("boot","sneaker"):
            f_=f"{OUT}/shoe_{sex}_{k}.pkl"
            if not os.path.exists(f_): pickle.dump(shoe(B,k),open(f_,"wb"))
            v,t,ID=pickle.load(open(f_,"rb"))
            for i,sd in enumerate("LR"):
                vv=v*[1,1,1] if sd=="L" else v*[-1,1,1]; Mx=M["foot."+sd]; p2=dm2w(w2dm(vv)@Mx[:3,:3].T+Mx[:3,3]); np.savez(f"{OUT}/shoe{i}_{k}_{sc}.npz",x=q(p2),T=(t if sd=="L" else t[:,::-1]).astype(np.uint16),id=ID.astype(np.uint8))
    json.dump(res,open(f"{OUT}/s_{sc}.json","w")); print("OK",sc,time.time()-T0,flush=True)
def shoes_only(sex):
    B=Body(sex,height=H(sex),muscle=.75 if sex=="male" else .45); w2dm=lambda p:p*10+[0,B.y0,0]; dm2w=lambda p:(p-[0,B.y0,0])/10
    for k in("boot","sneaker"):
        v,t,ID=shoe(B,k); pickle.dump((v,t,ID),open(f"{OUT}/shoe_{sex}_{k}.pkl","wb"))
        for pn in(("stand","relax","hips","ball") if sex=="male" else("stand","hips")):
            _,_,M=B.at(get_pose(pn,B.J0))
            for i,sd in enumerate("LR"):
                vv=v*[1,1,1] if sd=="L" else v*[-1,1,1]; Mx=M["foot."+sd]; p2=dm2w(w2dm(vv)@Mx[:3,:3].T+Mx[:3,3]); np.savez(f"{OUT}/shoe{i}_{k}_{sex}_{pn}.npz",x=q(p2),T=(t if sd=="L" else t[:,::-1]).astype(np.uint16),id=ID.astype(np.uint8))
        print(sex,k,len(v),v.min(0),v.max(0))
if __name__=="__main__":
    T0=time.time(); w=sys.argv[1]
    if w=="shoes": shoes_only(sys.argv[2])
    elif w=="scene": scene(*sys.argv[2:4])
    else:
        for k in sys.argv[2:]:
            G=(hanger_drape if w=="hanger" else flat_drape)(k); w=='flat' and mirror(G); finish(G,k,sum(map(ord,w+k)),None,.75 if w=='hanger' else .5); save(k,w,G,[(G["X"],G["TW"])]); print(w,k,time.time()-T0,flush=True)
