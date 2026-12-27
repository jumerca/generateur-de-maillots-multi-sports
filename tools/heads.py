"""Têtes : visages, expressions, coiffures, sourcils, cils, yeux et peaux photo (ressources MakeHuman, domaine public)."""
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import numpy as np, json, os, sys, glob
from body import *; from bake import H,Body; from pack import write,bodytopo,APP; from PIL import Image,ImageFilter
D=ROOT+"/sources/src/deb/x/usr/share/makehuman/data/"
LR=lambda n,w:[(f"{n.split('/')[0]}/l-{n.split('/')[1]}",w),(f"{n.split('/')[0]}/r-{n.split('/')[1]}",w)]
# (african, asian, caucasian), réglages
FACES={"male":[
 ("Karim",(.35,.05,.60),[("head/head-oval",.30),("chin/chin-jaw-drop-incr",.20),("nose/nose-hump-incr",.25),("mouth/mouth-scale-vert-incr",.15)]+LR("cheek/cheek-bones-incr",.30)),
 ("Amadou",(.95,.0,.05),[("head/head-square",.20),("chin/chin-width-incr",.15)]+LR("cheek/cheek-bones-incr",.30)),
 ("Lucas",(.0,.05,.95),[("head/head-rectangular",.30),("chin/chin-prominent-incr",.25),("chin/chin-width-incr",.20),("nose/nose-width2-decr",.2)]+LR("cheek/cheek-inner-decr",.25)),
 ("Kenji",(.0,.92,.08),[("head/head-oval",.25),("chin/chin-width-decr",.15)]),
 ("Matteo",(.05,.10,.85),[("head/head-oval",.45),("nose/nose-greek-incr",.35),("nose/nose-scale-depth-incr",.25),("chin/chin-cleft-incr",.35),("forehead/forehead-temple-decr",.2)]+LR("cheek/cheek-bones-incr",.45)),
 ("Ousmane",(.78,.02,.20),[("head/head-oval",.45),("chin/chin-jaw-drop-incr",.25),("nose/nose-width3-decr",.35),("mouth/mouth-scale-vert-decr",.2)]+LR("cheek/cheek-bones-incr",.25))],
 "female":[
 ("Inès",(.30,.10,.60),[("head/head-oval",.35),("chin/chin-width-decr",.2)]+LR("cheek/cheek-bones-incr",.3)),
 ("Aminata",(.92,.0,.08),[("head/head-oval",.30)]+LR("cheek/cheek-bones-incr",.35)),
 ("Emma",(.0,.05,.95),[("head/head-oval",.30),("nose/nose-point-up",.25),("chin/chin-width-decr",.2)]),
 ("Yuki",(.0,.92,.08),[("head/head-round",.15),("chin/chin-width-decr",.25)]),
 ("Giulia",(.05,.08,.87),[("head/head-oval",.45),("nose/nose-greek-incr",.25)]+LR("cheek/cheek-bones-incr",.45)),
 ("Zoé",(.55,.10,.35),[("head/head-oval",.4),("nose/nose-width3-decr",.3)])]}
ASY=[("asym/asym-brown-1-l",.12),("asym/asym-mouth-1-r",.14),("asym/asym-eye-2-l",.10),("asym/asym-nose-1-r",.10),("asym/asym-jaw-1-l",.12),("asym/asym-ear-1-l",.2),("asym/asym-cheek-1-r",.12)]
U="expression/units/caucasian/"
EXPR=[("Neutre",[("mouth-corner-puller",.10)]),
 ("Sourire",[("mouth-corner-puller",.72),("mouth-retraction",.2),("eye-left-slit",.22),("eye-right-slit",.22),("eyebrows-left-up",.10),("eyebrows-right-up",.10)]),
 ("Déterminé",[("eyebrows-left-down",.55),("eyebrows-right-down",.55),("eye-left-slit",.30),("eye-right-slit",.30),("mouth-compression",.30)])]
HAIRS={"court":"short02","degrade":"short04","meche":"short01","raie":"short03","afro":"afro01","queue":"ponytail01","tresse":"braid01","carre":"bob01","carre2":"bob02","long":"long01"}
BROW={"male":"eyebrow008","female":"eyebrow001"}
def mhclo(path):
    V=[];sc={};on=False
    for l in open(path):
        p=l.split()
        if not p or p[0][0]=="#": continue
        if p[0].endswith("_scale"): sc["xyz".index(p[0][0])]=(int(p[1]),int(p[2]),float(p[3])); continue
        if p[0]=="verts": on=True; continue
        if p[0].startswith("delete"): on=False; continue
        if on:
            if not p[0].lstrip("-").isdigit(): continue
            if len(p)==1: V.append([int(p[0])]*3+[1,0,0,0,0,0])
            else: V.append([int(x) for x in p[:3]]+[float(x) for x in p[3:9]])
    V=np.array(V,float); return V[:,:3].astype(int),V[:,3:6],V[:,6:9],sc
def fit(c,X):
    i,w,d,sc=c; S=np.array([abs(X[sc[k][0]][k]-X[sc[k][1]][k])/sc[k][2] if k in sc else 1. for k in range(3)])
    return (X[i]*w[...,None]).sum(1)+d*S
def mesh(path):
    z=np.load(path+".npz"); f=z["fvert"].astype(int); u=z["fuvs"].astype(int); T=[];TV=[]
    for a,b in zip(f,u):
        for k in((0,1,2),(0,2,3)):
            t=[a[j] for j in k]
            if len(set(t))==3: T.append(t); TV.append([b[j] for j in k])
    T=np.array(T);TV=np.array(TV); key=T*200000+TV; un,inv=np.unique(key,return_inverse=True); return un//200000,z["texco"][un%200000],inv.reshape(T.shape)
qq=lambda a:np.clip(np.round(a*20000),-32767,32767).astype(np.int16)      # 0,05 mm
def load(sex):
    base()                                                                 # maillage commun
    B=Body(sex,height=H(sex),muscle=.75 if sex=="male" else .45); X0=B.V.copy(); s=rig()[0]; J=lambda b:X0[s["joints"][s["bones"][b]["head"]]].mean(0); nk=J("neck02")
    dz=np.clip((X0[:,2]-nk[2]-.55)/.45,0,1); p=X0[:,1]-(nk[1]+.05)-(X0[:,2]-nk[2])*.25+.6*dz*dz*(3-2*dz); fade=np.clip((p+.15)/.65,0,1); fade=fade*fade*(3-2*fade); band=np.unique(B.T); band=band[(abs(p[band])<.25)&(abs(X0[band][:,0])<1.)]
    out=[]
    for n,(a,s_,c),ex in FACES[sex]:
        X=X0.copy()
        for r,w in(("african",a),("asian",s_),("caucasian",c)): X+=(w-1/3)*tgt(f"macrodetails/{r}-{sex}-young")
        for t,w in ex+ASY: X+=w*tgt(t)
        t=(X-X0)[band].mean(0); out.append(X0+fade[:,None]*(X-X0-t))
    E=[sum(w*tgt(U+t) for t,w in e)*fade[:,None] for _,e in EXPR]
    return B,X0,out,E
def rest(B,X,o=1.5): return (X-[0,B.y0,0])/10-[0,o,0]          # origine à 1,5 m (entiers 16 bits)
def pos_map(B,bt,R):
    X=rest(B,B.V,0); P=X[bt["used"]][bt["w"]]; px=(bt["uv"]*[1,-1]+[0,1])*R; pos=np.full((R,R,3),np.nan,np.float32); g=np.zeros((R,R),np.uint8)
    for k,t in enumerate(bt["T"]):
        a,b,c=px[t]; x0,y0=np.maximum(np.floor(np.minimum(np.minimum(a,b),c)-1).astype(int),0); x1,y1=np.minimum(np.ceil(np.maximum(np.maximum(a,b),c)+1).astype(int),R-1)
        d=(b[1]-c[1])*(a[0]-c[0])+(c[0]-b[0])*(a[1]-c[1])
        if abs(d)<1e-9 or x1<x0 or y1<y0: continue
        gx,gy=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5); u=((b[1]-c[1])*(gx-c[0])+(c[0]-b[0])*(gy-c[1]))/d; v=((c[1]-a[1])*(gx-c[0])+(a[0]-c[0])*(gy-c[1]))/d; w=1-u-v; m=(u>-.3)&(v>-.3)&(w>-.3)
        pos[y0:y1+1,x0:x1+1][m]=(u[...,None]*P[t[0]]+v[...,None]*P[t[1]]+w[...,None]*P[t[2]])[m]
    return pos
def skins(sex,bt):
    B=Body(sex,height=H(sex),muscle=.75 if sex=="male" else .45); R=2048; pm=pos_map(B,bt,512); J=B.J0; hip=J["upperleg01.L"][1]; nk=J["neck02"][1]
    y=np.nan_to_num(pm[...,1],nan=-9); x=abs(np.nan_to_num(pm[...,0],nan=0)); hid=(y<-1)|((y>hip-.16)&(y<nk-.115)&(x<.185)); hid=Image.fromarray((hid*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(3)).resize((R,R),Image.BICUBIC); m=np.asarray(hid,float)[...,None]/255
    z=np.nan_to_num(pm[...,2],nan=-9); ey=J["eye.L"]; fr=z>ey[2]-.02; face=(fr&(y>ey[1]+.035)&(y<ey[1]+.065)&(x<.04))|(fr&(y>ey[1]-.055)&(y<ey[1]-.03)&(x>.03)&(x<.06))   # front et pommettes
    face=np.asarray(Image.fromarray((face*255).astype(np.uint8)).resize((R,R)))>128; res=[]
    for i,n in enumerate(["darkskinned_%s_diffuse","lightskinned_%s_diffuse","lightskinned_%s_diffuse3"]):
        im=np.asarray(Image.open(f"{D}skins/textures/young_{n%sex}.png").convert("RGB").resize((R,R),Image.LANCZOS),float); c=np.median(im[face],0); im=im*(1-m)+c*m
        Image.fromarray(im.astype(np.uint8)).save(f"{APP}/peau_{sex}_{i}.webp",quality=93,method=6); res.append([round(float(v)) for v in c])
    return res
def tex():
    for k,n in HAIRS.items():
        f=glob.glob(f"{D}hair/{n}/*_diffuse.png")[0]; a=np.asarray(Image.open(f).convert("RGBA").resize((1024,1024),Image.LANCZOS),float); al=a[...,3]/255; g=a[...,:3]@[.3,.55,.15]; s=al>.6; lo,md,hi=np.percentile(g[s],[1,50,99]); g=np.clip(.5+(g-md)/max(hi-lo,1)*.80,.20,1)
        w=Image.fromarray((g*al*255).astype(np.uint8)); bl=np.asarray(w.filter(ImageFilter.GaussianBlur(6)),float); ba=np.asarray(Image.fromarray((al*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(6)),float); g=np.where(al>.3,g,np.where(ba>1,bl/np.maximum(ba,1),.5)); G=(np.clip(g,0,1)*255).astype(np.uint8)
        Image.merge("RGBA",[Image.fromarray(G)]*3+[Image.fromarray((al*255).astype(np.uint8))]).save(f"{APP}/ch_{k}.webp",quality=82,method=6,alpha_quality=88,exact=True)
    for k,n in(("brun","brown"),("noisette","brownlight"),("bleu","blue"),("vert","green"),("gris","grey")):
        im=np.asarray(Image.open(f"{D}eyes/materials/{n}_eye.png").convert("RGB").resize((512,512),Image.LANCZOS),float)
        if k=="brun": s_=im.max(-1)-im.min(-1); w=np.clip((s_-25)/30,0,1)[...,None]; L_=im@[.3,.59,.11]; im=im*(1-w)+w*np.clip(L_[...,None]*[1.75,1.05,.62],0,255)   # brun chaud au lieu de rouge
        Image.fromarray(im.astype(np.uint8)).save(f"{APP}/oeil_{k}.webp",quality=86,method=6)
    im=Image.new("L",(1024,1024),0)                                        # atlas poils : cils + sourcils (alpha seul)
    for i,f in enumerate(["eyelashes/eyelashes01/eyelashes01","eyebrows/eyebrow008/eyebrow008","eyebrows/eyebrow001/eyebrow001"]): im.paste(Image.open(D+f+".png").convert("RGBA").split()[3].resize((512,512)),(i%2*512,i//2*512))
    w=Image.new("L",(1024,1024),255); Image.merge("RGBA",[w,w,w,im]).save(f"{APP}/poils.webp",quality=80,alpha_quality=90,exact=True)
if __name__=="__main__":
    from drape import get_pose
    bt=bodytopo(); used=bt["used"]
    if "tex" in sys.argv: tex()
    for sex in("male","female"):
        B,X0,F,E=load(sex); A={}; meta={"faces":[f[0] for f in FACES[sex]],"expr":[e[0] for e in EXPR],"hair":list(HAIRS)}
        if "tex" in sys.argv: meta["peau"]=skins(sex,bt); json.dump(meta["peau"],open(ROOT+f"/build/peau_{sex}.json","w"))
        else: meta["peau"]=json.load(open(ROOT+f"/build/peau_{sex}.json"))
        hi=np.where(max([np.abs((Y-X0)[used]).max(1) for Y in F+[X0+e for e in E]],key=lambda a:0) >1e9)[0] if 0 else np.where(np.max([np.abs((Y-X0)[used]).max(1) for Y in F]+[np.abs(e[used]).max(1) for e in E],0)>2e-4)[0]; A["i"]=hi.astype(np.uint16)
        for k,Y in enumerate(F): A[f"f{k}"]=qq((Y-X0)[used][hi]/10)
        for k,e in enumerate(E): A[f"e{k}"]=qq(e[used][hi]/10)
        for k,n in HAIRS.items():
            c=mhclo(f"{D}hair/{n}/{n}.mhclo"); w,uv,T=mesh(f"{D}hair/{n}/{n}"); A[k+".w"]=w.astype(np.uint16); A[k+".uv"]=np.round(np.clip(uv,0,1)*65535).astype(np.uint16); A[k+".T"]=T.astype(np.uint16)
            for j,Y in enumerate(F): A[f"{k}.x{j}"]=qq(rest(B,fit(c,Y)))
        # poils et yeux : visage x expression
        P=[("eyelashes/eyelashes01/eyelashes01",(0,.5)),(f"eyebrows/{BROW[sex]}/{BROW[sex]}",(.5,.5) if sex=="male" else (0,0))]; W=[];UVs=[];TT=[];cl=[];o=0;ov=0
        for f,(u0,v0) in P:
            w,uv,T=mesh(D+f); cl.append(mhclo(D+f+".mhclo")); W.append(w+ov); UVs.append(uv*.5+[u0,v0]); TT.append(T+o); o+=len(w); ov+=len(cl[-1][0])
        A["poil.w"]=np.concatenate(W).astype(np.uint16); A["poil.uv"]=np.round(np.concatenate(UVs)*65535).astype(np.uint16); A["poil.T"]=np.concatenate(TT).astype(np.uint16)
        f="eyes/high-poly/high-poly"; w,uv,T=mesh(D+f); ce=mhclo(D+f+".mhclo"); A["oeil.w"]=w.astype(np.uint16); A["oeil.uv"]=np.round(np.clip(uv,0,1)*65535).astype(np.uint16); al=np.asarray(Image.open(f"{D}eyes/materials/brown_eye.png").split()[3]); m=uv[T].mean(1); a_=al[np.clip(((1-m[:,1])*1024).astype(int),0,1023),np.clip((m[:,0]*1024).astype(int),0,1023)]>128; A["oeil.T"]=np.r_[T[a_],T[~a_]].astype(np.uint16); meta["oeil"]=int(a_.sum()*3); meta["cils"]=int(len(TT[0])*3)
        for j,Y in enumerate(F):
            for k,e in enumerate(E): A[f"poil.x{j}{k}"]=qq(rest(B,np.concatenate([fit(c,Y+e) for c in cl])))
            A[f"oeil.x{j}"]=qq(rest(B,fit(ce,Y)))
        meta["M"]={}
        for pn in(("stand","relax","hips","ball") if sex=="male" else("stand","hips")):
            _,_,M=B.at(get_pose(pn,B.J0)); h=M["head"]; R=h[:3,:3]; t=(R@[0,B.y0,0]+h[:3,3]-[0,B.y0,0])/10+R@[0,1.5,0]; meta["M"][f"{sex}_{pn}"]=[round(float(v),6) for v in np.c_[R,t].ravel()]
        write(f"{APP}/tete_{sex}.bin",A,meta)
