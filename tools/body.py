"""Corps humain à partir de MakeHuman (CC0) : morphologie + pose + échantillonnage de collision."""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np, json, os, functools
MH=os.environ.get("MH",ROOT+"/sources/src/mh/makehuman/data")
@functools.lru_cache
def base():
    V=[];F=[];G=[];UV=[];FT=[];g=None
    for l in open(MH+"/3dobjs/base.obj"):
        p=l.split()
        if not p: continue
        if p[0]=="v": V.append([float(x) for x in p[1:4]])
        elif p[0]=="vt": UV.append([float(x) for x in p[1:3]])
        elif p[0]=="g": g=p[1]
        elif p[0]=="f":
            q=[tuple(int(k) if k else 0 for k in (x.split("/")+["0"])[:2]) for x in p[1:]]
            F.append([a-1 for a,_ in q]+([q[2][0]-1] if len(q)==3 else [])); FT.append([b-1 for _,b in q]+([q[2][1]-1] if len(q)==3 else [])); G.append(g)
    return np.array(V),np.array(F),np.array(G),np.array(UV),np.array(FT)
def tgt(name):
    d=np.zeros_like(base()[0])
    for l in open(f"{MH}/targets/{name}.target"):
        if l[0]=="#" or not l.strip(): continue
        i,x,y,z=l.split()[:4]; d[int(i)]=[float(x),float(y),float(z)]
    return d
def morph(sex="male",muscle=.75,weight=.0,height=.35,extra=()):
    V=base()[0].copy()
    for r in("african","asian","caucasian"): V+=tgt(f"macrodetails/{r}-{sex}-young")/3
    ms={"max":max(0,muscle),"average":1-abs(muscle),"min":max(0,-muscle)}; ws={"max":max(0,weight),"average":1-abs(weight),"min":max(0,-weight)}
    for m,a in ms.items():
        for w,b in ws.items():
            if a*b>0:
                k=f"{sex}-young-{m}muscle-{w}weight"
                V+=a*b*tgt("macrodetails/universal-"+k)
                if height: V+=a*b*abs(height)*tgt(f"macrodetails/height/{k}-{'max' if height>0 else 'min'}height")
                V+=a*b*.7*tgt(f"macrodetails/proportions/{k}-idealproportions")
    for n,w in extra: V+=w*tgt(n)
    return V
@functools.lru_cache
def rig():
    s=json.load(open(MH+"/rigs/default.mhskel")); w=json.load(open(MH+"/rigs/default_weights.mhw"))["weights"]
    n=len(base()[0]); names=list(s["bones"]); W=np.zeros((n,len(names)))
    for k,b in enumerate(names):
        for i,x in w.get(b,[]): W[i,k]=x
    W/=np.maximum(W.sum(1,keepdims=True),1e-9); return s,names,W
def rot(axis,deg):
    a=np.radians(deg); x,y,z=np.array(axis,float)/np.linalg.norm(axis); c,s=np.cos(a),np.sin(a)
    K=np.array([[0,-z,y],[z,0,-x],[-y,x,0]]); return np.eye(3)*c+s*K+(1-c)*np.outer([x,y,z],[x,y,z])
def pose(V,P,extra_pts=None):
    """P: {os: [(axe, degrés), ...]} rotations monde appliquées autour de la tête de l'os. V en dm."""
    s,names,W=rig(); J=s["joints"]
    head={b:V[J[s["bones"][b]["head"]]].mean(0) for b in names}
    M={}
    def mat(b):
        if b in M: return M[b]
        p=s["bones"][b]["parent"]; A=mat(p) if p else np.eye(4)
        R=np.eye(3)
        for ax,d in P.get(b,[]): R=rot(ax,d)@R
        L=np.eye(4); L[:3,:3]=R; L[:3,3]=head[b]-R@head[b]
        M[b]=A@L; return M[b]
    T=np.stack([mat(b) for b in names]); VT=np.einsum("vb,bij->vij",W,T)
    out=np.einsum("vij,vj->vi",VT[:,:3,:3],V)+VT[:,:3,3]
    un=W.sum(1)<.5; out[un]=V[un]
    return out,{b:(M[b]@np.r_[head[b],1])[:3] for b in names},M
def part(names):
    V,F,G,UV,FT=base(); m=np.isin(G,names); return F[m],FT[m]
def tris(F): return np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]])[lambda t:(t[:,0]!=t[:,1])&(t[:,1]!=t[:,2])&(t[:,0]!=t[:,2])] if 0 else np.array([t for q in F for t in([q[0],q[1],q[2]],[q[0],q[2],q[3]]) if len(set(t))==3])
def normals(V,T):
    n=np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]); N=np.zeros_like(V)
    for k in range(3): np.add.at(N,T[:,k],n)
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12)
