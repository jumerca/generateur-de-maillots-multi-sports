"""Patrons -> maillage -> simulation XPBD. Unités : mètres. UV = coordonnées du patron."""
import numpy as np, triangle, numba as nb
cr2=lambda a,b:a[...,0]*b[...,1]-a[...,1]*b[...,0]
from scipy.spatial import cKDTree
def bez(p0,p1,p2,p3,n=40):
    t=np.linspace(0,1,n)[:,None]; p0,p1,p2,p3=map(np.array,(p0,p1,p2,p3))
    return (1-t)**3*p0+3*(1-t)**2*t*p1+3*(1-t)*t**2*p2+t**3*p3
def resample(c,n):
    c=np.asarray(c,float); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(c,axis=0),axis=1))]
    t=np.linspace(0,s[-1],n+1); return np.c_[np.interp(t,s,c[:,0]),np.interp(t,s,c[:,1])]
def length(c): return np.linalg.norm(np.diff(np.asarray(c),axis=0),axis=1).sum()
class Panel:
    """edges: liste (nom, courbe) bout à bout dans le sens direct ; segs: nb de segments par bord."""
    def __init__(s,name,edges,segs,h):
        pts=[];s.edge={};k=0
        for (n,c) in edges:
            r=resample(c,segs[n]); s.edge[n]=np.arange(k,k+segs[n]+1); pts.append(r[:-1]); k+=segs[n]
        s.edge[edges[-1][0]][-1]=0; B=np.concatenate(pts); m=len(B)
        r=triangle.triangulate(dict(vertices=B,segments=np.c_[np.arange(m),np.r_[1:m,0]]),f"pYYq32a{h*h*.5:.9f}")
        s.uv=r["vertices"]; s.T=r["triangles"]; s.name=name; s.nb=m
        a=cr2(s.uv[s.T[:,1]]-s.uv[s.T[:,0]],s.uv[s.T[:,2]]-s.uv[s.T[:,0]]); s.T[a<0]=s.T[a<0][:,[0,2,1]]
EASE=(1.,1.)
def assemble(panels,seams,init,ease=None):
    """seams: (pA,bordA,pB,bordB,inversé). init[p]=positions 3D. Retour: sommets rendu + particules soudées."""
    off={};k=0
    for p in panels: off[p.name]=k; k+=len(p.uv)
    uv0=np.concatenate([p.uv for p in panels]); uv=np.concatenate([p.uv*np.array(ease.get(p.name,ease['']) if isinstance(ease,dict) else ease or (1.,1.)) for p in panels]); X=np.concatenate([init[p.name] for p in panels]); T=np.concatenate([p.T+off[p.name] for p in panels]); P=np.concatenate([np.full(len(p.uv),i) for i,p in enumerate(panels)])
    par=np.arange(k)
    def f(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    d={p.name:p for p in panels}
    for a,ea,b,eb,inv in seams:
        A=d[a].edge[ea]+off[a]; B=d[b].edge[eb]+off[b]; B=B[::-1] if inv else B
        assert len(A)==len(B),(a,ea,len(A),b,eb,len(B))
        for i,j in zip(A,B): par[f(j)]=f(i)
    root=np.array([f(i) for i in range(k)]); u,w=np.unique(root,return_inverse=True)
    XW=np.zeros((len(u),3)); c=np.zeros(len(u)); np.add.at(XW,w,X); np.add.at(c,w,1); XW/=c[:,None]
    # contraintes : longueurs de repos dans le patron
    E={}
    for t in T:
        for a,b,o in((t[0],t[1],t[2]),(t[1],t[2],t[0]),(t[2],t[0],t[1])):
            E.setdefault((min(w[a],w[b]),max(w[a],w[b])),[]).append((np.linalg.norm(uv[a]-uv[b]),w[o],a,b,o))
    ed=[];bd=[]
    for (a,b),L in E.items():
        if a==b: continue
        ed.append((a,b,np.mean([l[0] for l in L])))
        if len(L)==2:
            (l,o1,a1,b1,p1),(l2,o2,a2,b2,p2)=L; e=(l+l2)/2
            h=lambda a,b,o:abs(cr2(uv[b]-uv[a],uv[o]-uv[a]))/max(np.linalg.norm(uv[b]-uv[a]),1e-9)
            def foot(a,b,o,ref):
                v=(uv[b]-uv[a])/max(np.linalg.norm(uv[b]-uv[a]),1e-9); x=(uv[o]-uv[a])@v
                return x if w[a]==ref else e-x
            hh=h(a1,b1,p1)+h(a2,b2,p2); dx=foot(a1,b1,p1,a)-foot(a2,b2,p2,a)
            if o1!=o2: bd.append((o1,o2,np.hypot(hh,dx)))
    m=np.zeros(len(u)); ar=.5*abs(cr2(uv[T[:,1]]-uv[T[:,0]],uv[T[:,2]]-uv[T[:,0]]))
    for j in range(3): np.add.at(m,w[T[:,j]],ar/3)
    return dict(uv=uv0,panel=P,T=T,w=w,x=XW,ed=np.array(ed),bd=np.array(bd),m=m,names=[p.name for p in panels],off=off,panels=d)
@nb.njit(cache=True,fastmath=True)
def solve(x,v,w,ea,eb,el,ka,ca,cb,cl,kb,dt,sub,g,cp,cn,ci,thick,mu,damp,pairs,sr):
    n=len(x); h=dt/sub; p=x.copy(); ae=ka/(h*h); ab=kb/(h*h)
    for s in range(sub):
        for i in range(n):
            if w[i]==0: continue
            for k in range(3): v[i,k]=v[i,k]*(1-damp*h); 
            v[i,1]-=g*h
            sp=np.sqrt(v[i,0]**2+v[i,1]**2+v[i,2]**2)
            if sp>4: 
                for k in range(3): v[i,k]*=4/sp
            for k in range(3): p[i,k]=x[i,k]; x[i,k]+=v[i,k]*h
        for A,B,L,al in((ea,eb,el,ae),(ca,cb,cl,ab)):
            for q in range(len(A)):
                i=A[q];j=B[q]; dx=x[i,0]-x[j,0];dy=x[i,1]-x[j,1];dz=x[i,2]-x[j,2]; d=np.sqrt(dx*dx+dy*dy+dz*dz)+1e-12
                ws=w[i]+w[j]
                if ws==0: continue
                c=d-L[q]
                l=-c/(ws+al)/d; a=l*w[i]; b=l*w[j]
                x[i,0]+=a*dx;x[i,1]+=a*dy;x[i,2]+=a*dz;x[j,0]-=b*dx;x[j,1]-=b*dy;x[j,2]-=b*dz
        for q in range(len(pairs)):
            i=pairs[q,0];j=pairs[q,1]; dx=x[i,0]-x[j,0];dy=x[i,1]-x[j,1];dz=x[i,2]-x[j,2]; d2=dx*dx+dy*dy+dz*dz
            if d2<sr*sr and d2>1e-14:
                d=np.sqrt(d2); ws=w[i]+w[j]
                if ws==0: continue
                l=(sr-d)/ws/d*.5; a=l*w[i];b=l*w[j]
                x[i,0]+=a*dx;x[i,1]+=a*dy;x[i,2]+=a*dz;x[j,0]-=b*dx;x[j,1]-=b*dy;x[j,2]-=b*dz
        for i in range(n):
            if w[i]==0 or ci[i,0]<0: continue
            for q in range(ci.shape[1]):
                c=ci[i,q]
                if c<0: break
                d=(x[i,0]-cp[c,0])*cn[c,0]+(x[i,1]-cp[c,1])*cn[c,1]+(x[i,2]-cp[c,2])*cn[c,2]
                if d<thick:
                    if d<-.06: continue
                    u=thick-d
                    for k in range(3): x[i,k]+=u*cn[c,k]
                    tx=x[i,0]-p[i,0];ty=x[i,1]-p[i,1];tz=x[i,2]-p[i,2]; dn=tx*cn[c,0]+ty*cn[c,1]+tz*cn[c,2]
                    tx-=dn*cn[c,0];ty-=dn*cn[c,1];tz-=dn*cn[c,2]; tl=np.sqrt(tx*tx+ty*ty+tz*tz)+1e-12
                    f=min(1.,mu*u/tl)
                    x[i,0]-=f*tx;x[i,1]-=f*ty;x[i,2]-=f*tz
                    break
        for i in range(n):
            for k in range(3): v[i,k]=(x[i,k]-p[i,k])/h
def color_shuffle(a,rng): return a[rng.permutation(len(a))]
def simulate(G,body,frames,g=9.8,thick=.004,mu=.5,sub=18,stretch=2e-7,bend=8e-4,density=.15,selfr=.0055,pin=None,damp=1.5,log=None,x=None,selfon=True,post=None):
    """body(frame)->(points,normales) échantillons de collision."""
    rng=np.random.default_rng(1); x=(G["x"] if x is None else x).copy(); v=np.zeros_like(x); w=1/(G["m"]*density*1.0+1e-7)
    if pin is not None: w[pin]=0
    e=color_shuffle(G["ed"],rng); b=color_shuffle(G["bd"],rng)
    ea,eb,el=e[:,0].astype(np.int64),e[:,1].astype(np.int64),e[:,2]; ca,cb,cl=b[:,0].astype(np.int64),b[:,1].astype(np.int64),b[:,2]
    nbr=set(); 
    import collections; adj=collections.defaultdict(set)
    for i,j in zip(ea,eb): adj[i].add(j);adj[j].add(i)
    ex=np.unique(np.concatenate([np.array([(min(i,k),max(i,k)) for j in adj[i] for k in adj[j]|{j}]) for i in list(adj)])@np.array([1<<32,1]))
    for f in range(frames):
        cp,cn=body(f); d,ci=cKDTree(cp).query(x,k=1,distance_upper_bound=.09); ci=np.where(np.isfinite(d),ci,-1)[:,None].astype(np.int64)
        if selfon and f>frames*.25:
            pr=cKDTree(x).query_pairs(selfr*1.8,output_type="ndarray").astype(np.int64)
            if len(pr): pr=np.sort(pr,1); pr=pr[~np.isin(pr@np.array([1<<32,1]),ex)]
        else: pr=np.zeros((0,2),np.int64)
        gg=g(f) if callable(g) else g
        solve(x,v,w,ea,eb,el,stretch,ca,cb,cl,bend,1/60,sub,gg,cp,cn,ci,thick,mu,damp,pr.reshape(-1,2),selfr)
        if post is not None: post(x,f)
        if f<12: v*=.3
        if f>frames-30: v*=.9
        if log and f%log==0: print(f,"vmax",round(float(np.linalg.norm(v,axis=1).max()),2),"ymin",round(float(x[:,1].min()),3),"pairs",len(pr),flush=True)
    return x
