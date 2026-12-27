"""Plis sculptés par-dessus la simulation : chaque pli est une courbe dans le patron (m), avec un profil crête/creux."""
import numpy as np
def noise(uv,f,rng):
    """bruit lisse 2D"""
    G=rng.normal(size=(64,64)); p=uv*f+rng.uniform(5,40,2); i=np.floor(p).astype(int); t=p-i; t=t*t*(3-2*t); g=lambda a,b:G[(i[:,0]+a)%64,(i[:,1]+b)%64]
    return (g(0,0)*(1-t[:,0])+g(1,0)*t[:,0])*(1-t[:,1])+(g(0,1)*(1-t[:,0])+g(1,1)*t[:,0])*t[:,1]
def fold(uv,p,ang,L,w,a,bend,rng):
    """p départ, ang degrés, L longueur, w demi-largeur, a amplitude, bend courbure"""
    n=24; t=np.linspace(0,1,n); th=np.radians(ang)+bend*(t-.3)+.12*np.cumsum(rng.normal(size=n))/np.sqrt(n); c=np.array(p)+np.c_[np.cumsum(np.cos(th)),np.cumsum(np.sin(th))]*L/n
    d=uv[:,None]-c[None]; D=(d**2).sum(-1); k=D.argmin(1); tt=t[k]; tg=np.c_[np.cos(th),np.sin(th)][k]; dd=d[np.arange(len(uv)),k]; s=dd[:,0]*-tg[:,1]+dd[:,1]*tg[:,0]; along=(dd*tg).sum(1); q=np.where(abs(along)>1e-9,along,0)
    env=np.where(tt<.18,.55+.45*np.sin(np.clip(tt/.18,0,1)*np.pi/2),np.cos(np.clip((tt-.18)/.82,0,1)*np.pi/2)**.8)*np.exp(-(q/(w*.9))**2); W=w*(.75+.7*tt)
    x=s/W; asy=np.where(x>0,x*.8,x*1.35)                      # crête asymétrique : un flanc raide, un flanc doux
    return a*env*(np.exp(-asy**2)-.62*np.exp(-((x+1.75)/1.0)**2)-.25*np.exp(-((x-2.1)/1.3)**2))
def specs(kind,nm,info,rng,k):
    """liste de plis (x>0) en coordonnées du patron ; k = intensité"""
    u=rng.uniform; o=[]
    if nm in "FB":
        W,A,Sh=(.272,.47,.70) if kind!="tank" else (.285,.44,.725); W*=k["sx"]; b=nm=="B"
        for s in(1,-1):
            f=lambda x,y,an,*r:o.append((s*x,y,an if s>0 else 180-an,*r[:-1],r[-1]*s))
            for i,an in enumerate((172,192,212,232,250)):      # tirants depuis l'aisselle
                f(W*u(.90,1.0),A-.012-.020*i*u(.8,1.2),an+u(-7,7),u(.10,.21)*(1.1 if i in(1,2) else .85),u(.0085,.0125),u(.0026,.0050)*(1 if kind!="tank" else .7),u(-.5,.5))
            for i in range(4):                                  # tassement à la taille, côtés
                f(W*u(.93,1.0),.08+.075*i+u(-.02,.02),u(150,208),u(.09,.19),u(.009,.014),u(.0028,.0054),u(-.8,.8))
            for i in range(2):                                  # grands plis tombants
                f(u(.05,.19)*k["sx"],u(.26,.36),u(262,280),u(.20,.32),u(.013,.019),u(.0022,.0042),u(-.35,.35))
            f(u(.10,.13)*k["sx"],Sh-.045,u(200,225) if not b else u(195,212),u(.07,.12),.011,u(.0014,.0026),u(-.4,.4))
        if b:
            for i in range(3): o.append((u(-.10,.10),u(.12,.24),u(-14,14)+180*(i%2),u(.12,.20),u(.010,.015),u(.0030,.0050),u(-.5,.5)))   # creux des reins
        else:
            for i in range(2): o.append((u(-.12,.12),u(.05,.16),u(-22,22)+180*(i%2),u(.10,.16),u(.010,.014),u(.0020,.0034),u(-.6,.6)))
    elif nm[0]=="S":
        L,wb=info["L"],info["wb"]; long=kind=="jersey_long"; e=1 if not long else .85
        for s in(1,-1):
            for i in range(3): o.append((s*wb*u(.80,.97),L-.005-.030*i,90+s*u(38,86),u(.09,.17),u(.008,.0115),u(.0028,.0050)*e,s*u(-.5,.5)))
        if not long: o.append((u(-.06,.06),L*.75,u(-20,20)+90*rng.integers(0,2),.10,.011,u(.0018,.0030),u(-.5,.5)))
        else:
            for i in range(9): y=L+info['hc']-.32*(L+info['hc'])/.63+u(-.075,.085); s=1 if i%2 else -1; o.append((s*u(.01,.10),y,90+s*u(55,115),u(.09,.16),u(.0075,.0105),u(.0030,.0054),s*u(-.6,.6)))   # coude
            for i in range(6): s=1 if i%2 else -1; o.append((s*u(.0,.07),.055+.026*i+u(-.006,.006),90+s*u(65,110),u(.07,.12),u(.0065,.0085),u(.0026,.0042),s*u(-.5,.5)))  # tassement au poignet
    else:   # short
        L=info["top"]; s=1 if nm[1]=="L" else -1; y1=L-info["rise"]
        f=lambda x,y,an,*r:o.append((s*x,y,an if s>0 else 180-an,*r[:-1],r[-1]*s))
        for i,an in enumerate((62,38,14,-14,-42)): f(.0-.02*(i>2),y1+.06-.022*i,an+u(-6,6),u(.12,.22),u(.009,.013),u(.0030,.0054),u(-.5,.5))    # entrejambe
        for i in range(8): f(.02+.028*i+u(-.004,.004),L-.022,-90+u(-6,6),u(.05,.13),u(.0060,.0078),u(.0020,.0034),u(-.3,.3))     # fronces de la ceinture
        for i in range(3): f(u(.05,.22),u(.14,.22)*L/.4,u(-104,-76),u(.12,.18),u(.011,.017),u(.0026,.0048),u(-.4,.4))
    return o
def sculpt(G,kind,seed,body=None,k=1.,sx=1.,thick=.0032,flat=False):
    """Déplace les sommets le long de la normale puis repousse hors du corps."""
    from body import normals
    from scipy.spatial import cKDTree
    X=G["X"].astype(float); w=G["w"]; h=np.zeros(len(w)); rng=np.random.default_rng(seed)
    for p in G["panels"].values():
        info=dict(G["info"]); info["top"]=p.uv[:,1].max(); info["rise"]=.265
        warp=np.c_[noise(p.uv,16,rng),noise(p.uv,16,rng)]*.0045; uv=p.uv+warp; H=np.zeros(len(uv))
        for x,y,an,L,wd,a,bd in specs(kind,p.name,info,rng,dict(sx=sx)): H+=fold(uv,(x,y),an,L,wd,a,bd,rng)
        H=.0085*np.tanh(H/.0085); H+=.0009*noise(p.uv,28,rng)+.0011*noise(p.uv,11,rng); i0=G["off"][p.name]; h[i0:i0+len(uv)]=H*k
    n=len(X); acc=np.zeros(n);c=np.zeros(n); np.add.at(acc,w,h); np.add.at(c,w,1); h=acc/c; N=normals(X,G["TW"]); Y=X+N*(h+.0012*k)[:,None] if not flat else X+N*(np.clip((N[:,2]-.1)*3,0,1)*(np.maximum(h,-.0012)+.0016))[:,None]
    if body is not None:
        P,Q=body; t=cKDTree(P); 
        for _ in range(3):
            d,i=t.query(Y,distance_upper_bound=.05); m=np.isfinite(d); s=((Y[m]-P[i[m]])*Q[i[m]]).sum(1); e=np.clip(thick-s,0,.02)*(s>-.03); Y[m]+=Q[i[m]]*e[:,None]
    return Y
