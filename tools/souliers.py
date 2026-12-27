"""Chaussures : forme MakeHuman lissée, version crampons et version basket montante, photos séparées en 3 zones recolorables."""
from heads import *
from drape import get_pose
from scipy.spatial import cKDTree
def smooth(P,uv,w,T):                                                      # une subdivision courbe (tessellation de Phong)
    n=len(P); N=np.zeros((w.max()+1,3)); c=np.cross(P[T[:,1]]-P[T[:,0]],P[T[:,2]]-P[T[:,0]])
    for k in range(3): np.add.at(N,w[T[:,k]],c)
    N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-12); N=N[w]; E=np.sort(np.concatenate([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1); k=E[:,0]*n+E[:,1]; u,i=np.unique(k,return_inverse=True); a,b=u//n,u%n
    m=(P[a]+P[b])/2; pa=m-((m-P[a])*N[a]).sum(1,keepdims=True)*N[a]; pb=m-((m-P[b])*N[b]).sum(1,keepdims=True)*N[b]; m=m*.3+.7*(pa+pb)/2
    i=i.reshape(3,-1)+n; wa,wb=np.minimum(w[a],w[b]),np.maximum(w[a],w[b]); kw=wa*100000+wb; _,j=np.unique(kw,return_inverse=True); t=T
    return np.r_[P,m],np.r_[uv,(uv[a]+uv[b])/2],np.r_[w,w.max()+1+j],np.concatenate([np.c_[t[:,0],i[0],i[2]],np.c_[i[0],t[:,1],i[1]],np.c_[i[2],i[1],t[:,2]],np.c_[i[0],i[1],i[2]]])
ss=lambda x:(lambda t:t*t*(3-2*t))(np.clip(x,0,1))
def studs(P,uv,T,side):
    s=(uv[:,1]>.70)&(P[:,1]<.02); Q=P[s]; z0,z1=Q[:,2].min(),Q[:,2].max(); L=z1-z0; out=[];tri=[]
    for z,x in((.86,.30),(.86,.70),(.70,.14),(.70,.86),(.56,.20),(.56,.80),(.24,.22),(.24,.78),(.10,.28),(.10,.72)):
        zz=z0+z*L; b=Q[abs(Q[:,2]-zz)<.018]; x0,x1=b[:,0].min(),b[:,0].max(); xx=x0+(x1-x0)*(x if side>0 else 1-x); j=np.hypot(Q[:,0]-xx,Q[:,2]-zz).argsort()[:4]; y=Q[j,1].mean(); K=10; o=sum(len(a) for a in out)
        for r,h in((.0072,.004),(.0066,-.004),(.0048,-.011),(.0040,-.0125),(.0,-.0127)): t=np.arange(K)*2*np.pi/K; out.append(np.c_[xx+r*np.cos(t),np.full(K,y+h),zz+r*np.sin(t)])
        for q in range(4):
            for k in range(K): a=o+q*K+k; b_=o+q*K+(k+1)%K; tri+=[[a,b_,a+K],[b_,b_+K,a+K]]
    return np.concatenate(out),np.array(tri)
def cover():                                                              # zone utile de la texture et hauteur du point, depuis la géométrie
    from PIL import ImageDraw
    B=Body("male",height=H("male"),muscle=.75); p=f"{D}clothes/shoes06/shoes06"; w,uv,T=mesh(p); P=rest(B,fit(mhclo(p+".mhclo"),B.V),0)[w]; T=T[~((uv[T][:,:,0].mean(1)>.75)&(uv[T][:,:,1].mean(1)<.17))]; T=T[P[T][:,:,0].mean(1)>0]
    R=1024; cov=Image.new("L",(R,R),0); g=ImageDraw.Draw(cov); y=np.full((R,R),.1); uu=np.c_[uv[:,0]*R,(1-uv[:,1])*R]
    for t in T:
        g.polygon([tuple(uu[k]) for k in t],fill=255); a,b,c=uu[t]; x0,y0=np.maximum(np.minimum(np.minimum(a,b),c).astype(int)-1,0); x1,y1=np.minimum(np.maximum(np.maximum(a,b),c).astype(int)+2,R-1); d=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(d)<1e-9: continue
        gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5); u=((b[1]-c[1])*(gx-c[0])+(c[0]-b[0])*(gy-c[1]))/d; v=((c[1]-a[1])*(gx-c[0])+(a[0]-c[0])*(gy-c[1]))/d; m=(u>-.1)&(v>-.1)&(u+v<1.1); y[y0:y1+1,x0:x1+1][m]=(u*P[t[0],1]+v*P[t[1],1]+(1-u-v)*P[t[2],1])[m]
    v,u=np.mgrid[0:R,0:R]/R; sole=np.zeros((R,R),bool); im=Image.new("L",(R,R),0); g=ImageDraw.Draw(im)
    for t in T[uv[T][:,:,1].mean(1)>.735]: 
        if np.ptp(uv[t][:,1])<.2 and P[t][:,1].max()<.02: g.polygon([tuple(uu[k]) for k in t],fill=255)
    sole=np.asarray(im.filter(ImageFilter.MaxFilter(5)))>0
    return np.asarray(cov)>0,y,sole
def tex():
    cov,yy,sole=cover(); v,u=np.mgrid[0:1024,0:1024]/1024
    def save(k,W,L):
        W=np.stack(W,-1); W/=W.sum(-1,keepdims=True)+1e-9; d=np.zeros_like(L)
        for q in(W[...,0]*~sole,W[...,1]*~sole,W[...,2]*~sole,1.*sole):
            z=(q>.6)&cov
            if z.sum()>50: d+=q*(np.maximum(L,.012)/max(np.median(L[z]),.02))**.55
            else: d+=q
        if k!='vitesse': d=d*(1-LM)*np.where(LD<1,LD,1)+LM*LD
        Image.fromarray((W*255).astype(np.uint8)).save(f"{APP}/ch3_{k}.webp",quality=88,method=6); Image.fromarray((np.clip(d,.3,1.7)/1.7*255).astype(np.uint8)).save(f"{APP}/ch3_{k}_d.webp",quality=88,method=6)
    bl=lambda a,r:np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)),float)/255
    from PIL import ImageDraw
    lm=Image.new("L",(2048,2048),0); ld=Image.new("L",(2048,2048),128); g=ImageDraw.Draw(lm); gd=ImageDraw.Draw(ld)      # laçage dessiné : barres croisées, bord sombre et dessus clair
    N=6; ys=[1140+i*52 for i in range(N)]; hw=lambda y:118-(y-1140)*.10
    for i in range(N):
        y=ys[i]; w=hw(y); seg=[((1024-w,y),(1024+w,y+34))] if i%2 else [((1024+w,y),(1024-w,y+34))]
        for a_,b_ in seg+[((1024-w,y+4),(1024+w,y+4))][:1 if i in(0,N-1) else 0]:
            gd.line([a_,b_],fill=50,width=34); gd.line([a_,b_],fill=150,width=22); gd.line([(a_[0],a_[1]-3),(b_[0],b_[1]-3)],fill=185,width=8); g.line([a_,b_],fill=255,width=23)
            for q in(a_,b_): gd.ellipse([q[0]-15,q[1]-15,q[0]+15,q[1]+15],fill=40)
    LM=np.asarray(lm.resize((1024,1024),Image.LANCZOS),float)/255; LD=np.asarray(ld.filter(ImageFilter.GaussianBlur(1.5)).resize((1024,1024),Image.LANCZOS),float)/128
    for k,n in(("vitesse","shoes06"),("bandes","shoes05"),("cuir","shoes02")):
        a=np.asarray(Image.open(glob.glob(f"{D}clothes/{n}/*_diffuse.png")[0]).convert("RGB").resize((1024,1024),Image.LANCZOS),float)/255; L=a@[.3,.59,.11]; r,g,b=a[...,0],a[...,1],a[...,2]; lace=ss((.075-abs(u-.5))/.01)*ss((v-.49)/.01)*ss((.72-v)/.02)
        if k=="vitesse": w1=ss((np.minimum(r,g)-b*.75)/.10)*ss((L-.22)/.15); w2=lace*ss((L-bl(L,9)-.005)/.03); toe=ss((.05-abs(u-.485))/.01)*ss((.035-abs(v-.81))/.008); w1*=1-toe; L=L*(1-toe)+bl(L,14)*toe
        elif k=="bandes": w1=1-ss((L-.27)/.2); w2=np.zeros_like(L); mid_=ss((.075-abs(u-.5))/.008)*ss((v-.505)/.008)*ss((.735-v)/.01); w1*=1-mid_; L=np.where(mid_>.5,bl(L,12),L); L=L*(1-mid_)+mid_*np.maximum(L,.55)
        else: w1=ss((v*-1+.485)/.01)*ss((.115-abs(u-.5))/.01); w2=np.zeros_like(L); md_=ss((.066-abs(u-.5))/.006)*ss((v-.49)/.01)*ss((.72-v)/.01); L=L*(1-md_)+md_*(.6*np.median(L[v>.5])+.4*bl(L,16))
        if k!='vitesse': w2=LM.copy(); w1=w1*(1-w2)
        mid=1.*sole if k=="bandes" else np.maximum(sole,ss((.006-yy)/.0025)*(v>.2)); w1=np.maximum(w1,mid); w2=w2*(1-mid)*(1-w1*(k!="bandes")); w1=w1*(1-w2); w0=np.clip(1-w1-w2,0,1); save(k,(w0,w1,w2),L)
        if k=="bandes":                                                      # même chaussure sans les bandes
            box=(abs(u-.5)>.10)&(v>.52)&(v<.735)&(abs(u-.5)<.36); m=Image.fromarray((w1*box*255).astype(np.uint8)); f=np.asarray(Image.fromarray(((1-w1)*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(35)).filter(ImageFilter.MinFilter(35)),float)/255; w1=np.where(box,np.minimum(w1,1-f),w1); save("unie",(np.clip(1-w1-w2,0,1),w1,w2),np.where(box&(f>.5)&(L<.3),L*0+.62,L))
if __name__=="__main__":
    tex(); A={}; meta={"M":{}}
    for sex in("male","female"):
        B=Body(sex,height=H(sex),muscle=.75 if sex=="male" else .45); p=f"{D}clothes/shoes06/shoes06"; w,uv,T=mesh(p); P=rest(B,fit(mhclo(p+".mhclo"),B.V),0)[w]
        T=T[~((uv[T][:,:,0].mean(1)>.75)&(uv[T][:,:,1].mean(1)<.17))]      # chaussette du modèle retirée
        for i,sd in((0,"L"),(1,"R")):
            t=T[(P[T][:,:,0].mean(1)>0)==(i==0)]; us,j=np.unique(t,return_inverse=True); Q,U,W,TT=smooth(P[us],uv[us],np.unique(w[us],return_inverse=True)[1],j.reshape(-1,3))
            z0,z1=Q[:,2].min(),Q[:,2].max(); hi=Q[:,1].max(); print(sex,sd,len(Q),len(TT),Q.min(0).round(3),Q.max(0).round(3))
            S,ST=studs(Q,U,TT,1 if i==0 else -1); X={"boot":Q.copy()}
            K=Q.copy(); c=np.array([K[:,0].mean(),0,(z0+z1)/2]); back=ss((z0+.62*(z1-z0)-Q[:,2])/(.30*(z1-z0))); up=ss((Q[:,1]-.030)/(hi-.030)); K[:,1]+=back*up*.045
            ank=B.J0["foot."+sd]; f=back*up*.10; K[:,0]+=(ank[0]-K[:,0])*f; K[:,2]+=(ank[2]+.005-K[:,2])*f*.6
            lo=ss((.018-Q[:,1])/.022); K[:,[0,2]]+=(K[:,[0,2]]-c[[0,2]])*lo[:,None]*[[.075,.035]]; K[:,1]-=lo*.012; X["sneaker"]=K
            if sex=="male": A[f"T{i}"]=TT.astype(np.uint16); A[f"uv{i}"]=np.round(np.clip(U,0,1)*65535).astype(np.uint16); A[f"w{i}"]=W.astype(np.uint16); A[f"sT{i}"]=ST.astype(np.uint16)
            else: assert (A[f"T{i}"]==TT).all()
            o=1 if i==0 else -1; z=(U[:,1]<.72)&(Q[:,1]>.02)&(((Q[:,0]-Q[:,0].mean())*o)>0); pt=[None,.040,z0+.40*(z1-z0)]; e=np.where(z&(abs(Q[:,2]-pt[2])<.042)&(abs(Q[:,1]-pt[1])<.022))[0]; md=np.median(U[e,0])>.5; e=e[(U[e,0]>.5)==md]; M_=np.c_[(Q[e,2]-pt[2])*-o,Q[e,1]-pt[1],np.ones(len(e))]; sol=np.linalg.lstsq(M_,U[e],rcond=None)[0]; meta.setdefault("logo",{})[f"{sex}{i}"]=[round(float(x),5) for x in sol.ravel()]
            for k in X: V_=np.zeros((W.max()+1,3)); V_[W]=X[k]; A[f"{sex}.{k}{i}"]=qq(V_)
            A[f"{sex}.stud{i}"]=qq(S)
        for pn in(("stand","relax","hips","ball") if sex=="male" else("stand","hips")):
            _,_,M=B.at(get_pose(pn,B.J0)); m=[]
            for sd in "LR": h=M["foot."+sd]; R=h[:3,:3]; m.append([round(float(v),6) for v in np.c_[R,(R@[0,B.y0,0]+h[:3,3]-[0,B.y0,0])/10].ravel()])
            meta["M"][f"{sex}_{pn}"]=m
    write(f"{APP}/souliers.bin",A,meta)
