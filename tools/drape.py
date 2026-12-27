"""Habille le corps : short puis maillot, dans une pose donnée."""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np, sys, pickle, time
from body import *; from patterns import *
from scipy.spatial import cKDTree
FLIP={"B","SL","SR","BL","BR"}
def rotab(a,b):
    a=np.array(a,float)/np.linalg.norm(a); b=np.array(b,float)/np.linalg.norm(b); c=np.cross(a,b); n=np.linalg.norm(c)
    return (np.array([1.,0,0]),0.) if n<1e-9 else (c/n,float(np.degrees(np.arctan2(n,a@b))))
RI=.070;SPREAD=5;TH=(-16,14,-6,-6)
def arm(J,sd,up,fo,twist=0,hand=(),curl=0):
    """Oriente bras/avant-bras vers des directions monde (x positif = vers l'extérieur)."""
    m=1 if sd=="L" else -1; f=lambda v:np.array(v,float)*[m,1,1]; S,E,W=(J[k+"."+sd] for k in("upperarm01","lowerarm01","wrist"))
    a1,d1=rotab(E-S,f(up)); R1=rot(a1,d1) if d1 else np.eye(3); a2,d2=rotab(W-E,R1.T@f(fo)); q={"upperarm01."+sd:[(a1,d1)],"lowerarm01."+sd:[(a2,d2)]}
    if twist: q["lowerarm02."+sd]=[((W-E),twist*m)]
    if hand: q["wrist."+sd]=[(np.array(ax)*[1,m,m],d) for ax,d in hand]
    if curl:
        fx=J["finger5-1."+sd]-J["finger2-1."+sd]; pal=np.cross(fx,J["finger3-1."+sd]-W)
        for i in range(2,6):
            c=curl*(.72+.16*(i-2))
            for j in(1,2,3): q[f"finger{i}-{j}.{sd}"]=[(fx,c*m*(.75,1.15,.75)[j-1])]+([(pal,m*SPREAD*(i-3.4))] if j==1 else [])
        q["finger1-1."+sd]=[(pal,m*TH[0]),(fx,-m*TH[1])]; q["finger1-2."+sd]=[(pal,m*TH[2])]; q["finger1-3."+sd]=[(pal,m*TH[3])]
    return q
def legs(J,L,R):
    q={}
    for sd,(dx,dz,knee,turn) in(("L",L),("R",R)):
        m=1 if sd=="L" else -1; H,K,A=(J[k+"."+sd] for k in("upperleg01","lowerleg01","foot")); a,d=rotab(K-H,(m*dx,-1,dz)); R1=rot(a,d) if d else np.eye(3); q["upperleg01."+sd]=[(a,d)]
        a2,d2=rotab(A-K,R1.T@np.array([m*dx*.8,-1,dz-knee])); q["lowerleg01."+sd]=[(a2,d2)]; R2=R1@(rot(a2,d2) if d2 else np.eye(3)); 
        import scipy.spatial.transform as st; rv=st.Rotation.from_matrix(R2.T@rot((0,1,0),turn*m)).as_rotvec(); n=np.linalg.norm(rv); q["foot."+sd]=[(rv/n if n else (1,0,0),np.degrees(n))]
    return q
def get_pose(n,J):
    P={}
    if n=="stand": P={**arm(J,"L",(.30,-1,-.02),(.16,-1,.16),curl=10),**arm(J,"R",(.30,-1,-.02),(.16,-1,.16),curl=10),**legs(J,(.07,0,.02,-4),(.07,0,.02,-4))}
    if n=="relax": P={**arm(J,"L",(.24,-1,-.08),(.10,-1,.34),curl=16),**arm(J,"R",(.28,-1,-.04),(.12,-1,.22),curl=14),**legs(J,(.13,.10,.10,14),(.05,-.02,.03,2)),"spine03":[((0,1,0),-6)],"neck01":[((0,1,0),9)],"head":[((0,1,0),7),((1,0,0),-2)]}
    if n=="hips": P={**arm(J,"L",(.66,-.80,-.28),(-.40,-.78,.30),twist=-20,curl=30),**arm(J,"R",(.66,-.80,-.28),(-.40,-.78,.30),twist=-20,curl=30),**legs(J,(.11,.02,.03,8),(.11,.02,.03,8)),"head":[((1,0,0),-3)]}
    if n=="ball": P={**arm(J,"L",(.42,-1,-.22),(.10,-.55,.80),twist=30,curl=14),**arm(J,"R",(.24,-1,-.04),(.10,-1,.24),curl=16),**legs(J,(.09,-.02,.03,6),(.13,.12,.10,16)),"neck01":[((0,1,0),-8)],"head":[((0,1,0),-6),((1,0,0),-2)]}
    return P
class Body:
    def __init__(s,sex="male",**k):
        s.V=morph(sex,**k); s.F,_=part(["body"]); s.T=tris(s.F); s.y0=s.V[np.unique(s.T)][:,1].min()
        s.used=np.unique(s.T); s.J0=s.at({},0)[1]
    def at(s,P,a=1.):
        Q={b:[(ax,d*a) for ax,d in L] for b,L in P.items()}; X,J,M=pose(s.V,Q)
        return (X-[0,s.y0,0])/10,{b:(j-[0,s.y0,0])/10 for b,j in J.items()},M
    def samples(s,X):
        N=normals(X,s.T); c=X[s.F].mean(1); cn=np.cross(X[s.F[:,2]]-X[s.F[:,0]],X[s.F[:,3]]-X[s.F[:,1]]); cn/=np.maximum(np.linalg.norm(cn,axis=1,keepdims=True),1e-12)
        return np.r_[X[s.used],c],np.r_[N[s.used],cn]
def tri_out(G):
    T=G["T"].copy(); fl=np.isin(np.array(G["names"])[G["panel"][T[:,0]]],list(FLIP)); T[fl]=T[fl][:,[0,2,1]]; return T
def edgedist(p,names):
    B=np.concatenate([p.uv[p.edge[n]] for n in names]); return cKDTree(B).query(p.uv)[0]
def init_torso(ps,y0,zf,zb,zc):
    I={}
    for p in ps:
        if p.name in "FB":
            d=edgedist(p,["sideL","sideR","shoL","shoR","armL","armR"]); r=np.sqrt(1-(1-np.minimum(d/.16,1))**2)
            I[p.name]=np.c_[p.uv[:,0],p.uv[:,1]+y0,zc+(zf-zc if p.name=="F" else zb-zc)*r]
    return I
def init_sleeves(ps,I,J,info):
    for p in ps:
        if p.name[0]!="S": continue
        sd="L" if p.name=="SL" else "R"; a=J["upperarm01."+sd]; b=J["lowerarm01."+sd]; c=J["wrist."+sd]
        L,hc=info["L"],info["hc"]; ax=(b-a)/np.linalg.norm(b-a); la=np.linalg.norm(b-a); ax2=(c-b)/np.linalg.norm(c-b)
        top=L+hc; v=p.uv[:,1]; s_=top-v-.02; wv=np.maximum(np.interp(v,[0,L,top],[info["wc"],info["wb"],info["wb"]]),1e-3)
        th=p.uv[:,0]/wv*np.pi*(1 if sd=="L" else -1); r=wv/np.pi if info['L']<.3 else np.maximum(wv/np.pi,RI)
        def frame(ax): up=np.array([0,1.,0])-ax[1]*ax; up/=np.linalg.norm(up); fr=np.array([0,0,1.])-ax[2]*ax; fr-=fr@up*up; return up,fr/np.linalg.norm(fr)
        u1,f1=frame(ax);u2,f2=frame(ax2); t=np.clip((s_-la+.06)/.12,0,1)[:,None]
        ctr=np.where((s_<=la)[:,None],a+np.outer(s_,ax),b+np.outer(s_-la,ax2)); up=u1*(1-t)+u2*t; fr=f1*(1-t)+f2*t
        I[p.name]=ctr+(np.cos(th)*r)[:,None]*up+(np.sin(th)*r)[:,None]*fr
    return I
def make(kind,sx=1.):
    if kind=="tank": return tank(sx=sx)
    if kind.startswith("jersey"):
        k,f={"jersey_short":("short",1.),"jersey_long":("long",1.),"jersey_rugby":("short",.93)}[kind]; ps,s,i=jersey(k,fit=f*sx,sy=(1+sx)/2 if sx<1 else 1.); i["wc"]=.178*f*sx if k=="short" else i['wc']; return ps,s,i
    return {"shorts_foot":lambda:shorts(.42*(1+sx)/2,wh=.335*sx+.01*(sx<1),ww=.245*sx),"shorts_rugby":lambda:shorts(.355*(1+sx)/2,wh=.325*sx+.01*(sx<1),ww=.245*sx),"shorts_basket":lambda:shorts(.55*(1+sx)/2,wh=.355*sx,ww=.245*sx,rise=.28)}[kind]()
def drape(kind,B,P,f0=80,f1=80,f2=100,under=None,log=0,record=False,sx=1.,ease=None,sway=0.,asw=1.,**kw):
    ps,seams,info=make(kind,sx); X0,J,_=B.at(P,0); Sx=X0[B.used]
    if kind.startswith("shorts"):
        wy=J["upperleg01.L"][1]+.10; L=max(p.uv[:,1].max() for p in ps); band=Sx[(abs(Sx[:,1]-(wy-.12))<.08)&(abs(Sx[:,0])<.25)]; zf,zb=band[:,2].max()+.03,band[:,2].min()-.03; I={}
        leg=lambda y,s:np.interp(y,[J["lowerleg01.L"][1],J["upperleg01.L"][1]],[J["lowerleg01.L"][s],J["upperleg01.L"][s]])
        for p in ps:
            d=edgedist(p,["out","in"]); r=np.sqrt(1-(1-np.minimum(d/.12,1))**2); y=p.uv[:,1]+wy-L; sg=1 if p.name[1]=="L" else -1
            low=np.clip((L-.27-p.uv[:,1])/.05,0,1); x=p.uv[:,0]+sg*low*(leg(y,0)-.115); I[p.name]=np.c_[x,y,(zf if p.name[0]=="F" else zb)*r+(1-r)*(-.01)]
        G=assemble(ps,seams,I,ease); 
        wv=set(); 
        for p in ps: wv|=set(G["w"][p.edge["waist"]+G["off"][p.name]])
        pts=Sx[(abs(Sx[:,1]-wy)<.015)&(abs(Sx[:,0])<.26)][:,[0,2]]; from scipy.spatial import ConvexHull
        H=pts[ConvexHull(pts).vertices]; c=H.mean(0); th=np.arctan2(H[:,0]-c[0],H[:,1]-c[1]); r=np.linalg.norm(H-c,axis=1)+.006; o=np.argsort(th); th,r=th[o],r[o]
        tg=np.linspace(0,np.pi,200); rr=np.interp(tg,np.r_[th-2*np.pi,th,th+2*np.pi],np.tile(r,3)); C=np.c_[np.sin(tg)*rr,np.cos(tg)*rr]+c; al=np.r_[0,np.cumsum(np.linalg.norm(np.diff(C,axis=0),axis=1))]; print("tour de taille",round(2*al[-1],3))
        for p in ps:
            e=p.edge["waist"]; u=abs(p.uv[e,0]); u=u/u.max()*al[-1]/2; u=u if p.name[0]=="F" else al[-1]-u; sg=1 if p.name[1]=="L" else -1
            G["x"][G["w"][e+G["off"][p.name]]]=np.c_[sg*np.interp(u,al,C[:,0]),np.full(len(e),wy),np.interp(u,al,C[:,1])]
        kw["pin"]=np.array(sorted(wv))
        kw={"mu":.9,**kw}
    else:
        neck=J["neck01"]; y0=neck[1]-info["ny"]+kw.pop("lift",.035); tb=Sx[(abs(Sx[:,0])<.2)&(Sx[:,1]>J["upperleg01.L"][1])&(Sx[:,1]<neck[1]-.05)]
        I=init_torso(ps,y0,tb[:,2].max()+.03,tb[:,2].min()-.03,J["upperarm01.L"][2]); I=init_sleeves(ps,I,J,info); G=assemble(ps,seams,I,ease)
    cache={}; hist=[]; T=tri_out(G)
    def body(f):
        a=np.clip((f-f0)/f1,0,1); a=a*a*(3-2*a); k=round(float(a),4)
        t=(f-f0-f1)/70
        if sway and 0<t<1:   # mouvement après la pose : torsion du buste et bras, amorti, pour froisser le tissu
            s_=np.sin(t*4*np.pi)*(1-t)*sway; u_=np.sin(t*np.pi)*sway; Q=dict(P)
            Q["spine03"]=[((0,1,0),14*s_),((0,0,1),5*s_)]+list(P.get("spine03",[])); Q["spine02"]=[((0,1,0),6*s_),((1,0,0),7*u_)]
            for sd,m in(("L",1),("R",-1)): Q["clavicle."+sd]=[((0,0,1),m*7*u_*asw)]; Q["upperarm01."+sd]=list(P.get("upperarm01."+sd,[]))+[((0,0,1),m*30*u_*asw),((1,0,0),14*s_*m*asw)]
            p,n=B.samples(B.at(Q,1.)[0])
        else:
            if k not in cache: cache.clear(); cache[k]=B.samples(B.at(P,a)[0])
            p,n=cache[k]
        if under is not None: h=under["hist"][min(f,len(under["hist"])-1)]; nn=normals(h,under["TW"]); p=np.r_[p,h+nn*.002]; n=np.r_[n,nn]
        return p,n
    if record:
        fr=body
        def body2(f): return fr(f)
    g=lambda f:0 if f<25 else 9.8
    x=G["x"]
    # simulation (avec historique si demandé)
    if record:
        import cloth; H=[]; orig=cloth.solve
        def rec(x,*a): orig(x,*a); H.append(x.copy())
        cloth.solve=rec; x=simulate(G,body,f0+f1+f2,g=g,log=log,**kw); cloth.solve=orig; G["hist"]=H
    else: x=simulate(G,body,f0+f1+f2,g=g,log=log,**kw)
    G["X"]=x; G["TW"]=G["w"][T]; G["TR"]=T; G["info"]=info; return G
def tube(a,b,r,n=40,m=14,flat=1.):
    a,b=np.array(a,float),np.array(b,float); ax=(b-a)/np.linalg.norm(b-a); u=np.cross(ax,[0,0,1.]); u/=np.linalg.norm(u); w=np.array([0,0,1.]); P=[];N=[]
    for t in np.linspace(0,1,n):
        for q in np.linspace(0,2*np.pi,m,endpoint=False):
            d=np.cos(q)*u+np.sin(q)*w; P.append(a+(b-a)*t+np.cos(q)*u*r+np.sin(q)*w*r*flat); N.append(d)
    return np.array(P),np.array(N)
def hanger_drape(kind,log=0,frames=260):
    ps,seams,info=make(kind); J={}; sh=.150 if kind=="tank" else .205; Y=1.60
    for sd,m in(("L",1),("R",-1)): J["upperarm01."+sd]=np.array([m*.21,Y-.02,0]); J["lowerarm01."+sd]=np.array([m*.36,Y-.24,0]); J["wrist."+sd]=np.array([m*.46,Y-.50,.0])
    I=init_torso(ps,Y-.70,.045,-.045,0.); I=init_sleeves(ps,I,J,info); G=assemble(ps,seams,I)
    A=[tube((0.03*m,Y+.012,0),(sh*m,Y-.055,0),.011,50,14,1.5) for m in(1,-1)]+[tube((.055*m,Y+.004,0),(sh*m*.98,Y-.066,0),.012,50,14,1.6) for m in(1,-1)]
    cp=np.concatenate([a[0] for a in A]); cn=np.concatenate([a[1] for a in A])
    x=simulate(G,lambda f:(cp,cn),frames,g=lambda f:0 if f<20 else 9.8,log=log,mu=.8,damp=3.); T=tri_out(G); G.update(X=x,TW=G["w"][T],TR=T,info=info); return G
def flat_drape(kind,log=0,frames=170):
    ps,seams,info=make(kind); J={}
    if kind.startswith("shorts"):
        I={}
        for p in ps: d=edgedist(p,["out","in"]); z=np.minimum(d,.03)*.5+.012; sg=1 if p.name[1]=="L" else -1; L=p.uv[:,1].max(); I[p.name]=np.c_[p.uv[:,0]+sg*.02*(L-p.uv[:,1])/L+sg*np.clip((L-.2-p.uv[:,1])/.1,0,1)*.045,p.uv[:,1],z if p.name[0]=="F" else -z]
    else:
        for sd,m in(("L",1),("R",-1)): J["upperarm01."+sd]=np.array([m*.215,.685,0]); J["lowerarm01."+sd]=np.array([m*.40,.50,0]); J["wrist."+sd]=np.array([m*.55,.30,0])
        I=init_torso(ps,0,.02,-.02,0.); I=init_sleeves(ps,I,J,info)
        for k in I:
            if k[0]=="S": I[k][:,2]*=.3
    G=assemble(ps,seams,I); x=G["x"]; G["x"]=np.c_[x[:,0],x[:,2]+.035,-x[:,1]]
    g=np.arange(-.9,.9,.02); X,Z=np.meshgrid(g,g); cp=np.c_[X.ravel(),0*X.ravel(),Z.ravel()-.35]; cn=np.tile([0,1.,0],(len(cp),1))
    nm=np.array(G["names"])[G["panel"]]; u=G["uv"][:,0]; fr=np.isin(nm,["F","FL","FR"])|((nm=="SL")&(u>0))|((nm=="SR")&(u<0)); cnt=np.zeros((len(G["x"]),2)); np.add.at(cnt,(G["w"],fr.astype(int)),1)
    top=(cnt[:,0]==0); bot=(cnt[:,1]==0)
    def post(x,f): x[top,1]=np.maximum(x[top,1],.0085); x[bot,1]=np.minimum(x[bot,1],.0065)
    x=simulate(G,lambda f:(cp,cn),frames,g=lambda f:1. if f<30 else 9.8,log=log,mu=.6,damp=4.,thick=.002,post=post); T=tri_out(G); G.update(X=np.c_[x[:,0],-x[:,2],x[:,1]],TW=G["w"][T],TR=T,info=info); return G
if __name__=="__main__":
    sys.path.insert(0,ROOT+"/sources"); from viewt import raster; O=ROOT+"/sources/"
    w=sys.argv[1]; t=time.time()
    if w=="hanger": G=hanger_drape("jersey_short"); raster([(G["X"],G["TW"],(200,40,50))],O+"v_hanger.png",w=700,h=800,yr=(.75,1.7),views=(0,50))
    elif w=="flat": G=flat_drape("jersey_long"); raster([(G["X"],G["TW"],(200,40,50))],O+"v_flat.png",w=900,h=800,yr=(-.1,.85),views=(0,))
    else:
        B=Body(height=.35); P=get_pose(w,B.J0); S=drape("shorts_foot",B,P,record=True); M=drape("jersey_short",B,P,under=S); X=B.at(P)[0]
        pickle.dump((X,B.T,S["X"],S["TW"],M["X"],M["TW"]),open(O+f"d_{w}.pkl","wb")); raster([(X,B.T,(225,175,150)),(S["X"],S["TW"],(240,240,245)),(M["X"],M["TW"],(200,40,50))],O+f"v_{w}.png",w=650,h=1100,yr=(0,1.95),views=(0,50))
    print(w,time.time()-t)
