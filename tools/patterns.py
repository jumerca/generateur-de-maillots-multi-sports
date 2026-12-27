"""Patrons des vêtements. Origine UV de chaque pièce : milieu de l'ourlet (y vers le haut)."""
import numpy as np
from cloth import *
def torso(name,W,chest,arm_y,sh_y,sh_x,neck_x,neck_y,depth,mid_x,arm_in,H,waist=0,edges_n=None):
    side=bez((W,0),(W-waist,arm_y*.4),(chest-waist*.6,arm_y*.7),(chest,arm_y))
    arm=np.concatenate([bez((chest,arm_y),(mid_x+.012,arm_y+.012),(mid_x,arm_y+(sh_y-arm_y)*arm_in),(sh_x,sh_y))])
    sho=np.array([(sh_x,sh_y),(neck_x,neck_y)])
    neck=bez((neck_x,neck_y),(neck_x*.95,neck_y-depth*.75),(neck_x*.55,neck_y-depth),(0,neck_y-depth))
    fl=lambda c:(np.asarray(c)*[-1,1])[::-1]
    return [("hem",np.array([(-W,0),(W,0)])),("sideL",side),("armL",arm),("shoL",sho),("neck",np.concatenate([neck,fl(neck)[1:]])),("shoR",fl(sho)),("armR",fl(arm)),("sideR",fl(side))]
def seg(c,h): return max(3,int(round(length(c)/h)))
WC=.115
def jersey(kind="short",h=.0088,fit=1.0,sy=1.):
    W,C=.272*fit,.282*fit
    fe=torso("F",W,C,.47*sy,.70*sy,.225*fit,.088*fit,.742*sy,.075*sy,.198*fit,.55,h); be=torso("B",W,C,.47*sy,.70*sy,.225*fit,.088*fit,.742*sy,.028*sy,.206*fit,.55,h)
    segs={n:seg(c,h) for n,c in fe}; segs["hem"]=seg(fe[0][1],h)
    F=Panel("F",fe,segs,h); bs=dict(segs); bs["neck"]=seg(dict(be)["neck"],h); B=Panel("B",be,bs,h)
    af,ab=length(dict(fe)["armL"]),length(dict(be)["armL"])
    # manche : tête de manche ajustée à l'emmanchure
    L=.160*sy if kind=="short" else .475*(sy if fit>.9 else .81); wb=.195*fit; wc=.178*fit if kind=="short" else WC*fit
    def cap(hc,sgn): return bez((0,L+hc),(sgn*wb*.42,L+hc),(sgn*wb*.50,L+.006),(sgn*wb,L))
    lo,hi=.02,.25
    for _ in range(40):
        m=(lo+hi)/2
        if length(cap(m,1))<(af+ab)/2: lo=m
        else: hi=m
    hc=lo; SL=[]
    for n in("L","R"):
        # u>0 = devant pour la manche gauche (L), derrière pour la droite
        R=cap(hc,1)[::-1]; Lc=cap(hc,-1)
        und=np.array([(wc,0),(wb,L)]) if kind=="short" else bez((wc,0),(wc+.028,L*.35),(wb-.02,L*.7),(wb,L))
        ed=[("cuff",np.array([(-wc,0),(wc,0)])),("under1",und),("cap1",R),("cap2",Lc),("under2",(np.asarray(und)*[-1,1])[::-1])]
        sg=dict(cuff=seg(ed[0][1],h),under1=seg(und,h),under2=seg(und,h),cap1=segs["armL"],cap2=segs["armL"]); SL.append(Panel("S"+n,ed,sg,h))
    ps=[F,B]+SL
    seams=[("F","sideL","B","sideL",False),("F","sideR","B","sideR",False),("F","shoL","B","shoL",False),("F","shoR","B","shoR",False)]
    # manche gauche du porteur (x>0) : cap1 (u>0) cousu devant, cap2 derrière ; miroir pour la droite
    seams+=[("F","armL","SL","cap1",False),("B","armL","SL","cap2",True),("SL","under1","SL","under2",True)]
    seams+=[("F","armR","SR","cap2",False),("B","armR","SR","cap1",True),("SR","under1","SR","under2",True)]
    return ps,seams,dict(L=L,hc=hc,wb=wb,wc=wc,ny=.742*sy)
def tank(h=.0088,sx=1.):
    sy=(1+sx)/2
    def ed(depth,mx): return torso("F",.285*sx,.290*sx,.44*sy,.725*sy,.150*sx,.098*sx,.742*sy,depth*sy,mx*sx,.55,h)
    fe=ed(.12,.142); be=ed(.045,.150); segs={n:seg(c,h) for n,c in fe}; bs=dict(segs); bs["neck"]=seg(dict(be)["neck"],h)
    return [Panel("F",fe,segs,h),Panel("B",be,bs,h)],[("F","sideL","B","sideL",False),("F","sideR","B","sideR",False),("F","shoL","B","shoL",False),("F","shoR","B","shoR",False)],dict(ny=.742*sy)
def shorts(L=.40,wh=.335,ww=.245,rise=.27,h=.0094):
    """Jambe complète (devant u<0→? ) : 2 pièces par jambe : FL,FR,BL,BR. x>0 = gauche du porteur."""
    ps=[];y1=L-rise*.98
    def half(cx,ext):  # contour jambe côté x>0 ; couture milieu à x=0
        cr=bez((ext,y1),(ext*.35,y1+.004),(0,y1+.03),(0,y1+.09)); mid=np.concatenate([cr,[(0,L)]])
        ins=np.array([(ext*.80,0),(ext,y1)]); wai=np.array([(0,L),(cx,L)]); out=bez((cx,L),(cx+.03,L*.75),(wh-.055,L*.4),(wh-.05,0)); hem=np.array([(wh-.05,0),(ext*.80,0)])
        return [("hem",hem),("in",ins),("mid",mid),("waist",wai),("out",out)]
    f=half(ww,-.055); b=half(ww,-.085); segs={n:seg(c,h) for n,c in f}
    for nm,e,s in(("FL",f,1),("FR",f,-1),("BL",b,1),("BR",b,-1)):
        if s>0: ee=e; 
        else: ee=[(n,(np.asarray(c)*[-1,1])[::-1]) for n,c in e][::-1]
        ps.append(Panel(nm,ee,segs,h))
    sm=[("FL","mid","FR","mid",True),("BL","mid","BR","mid",True)]
    for s in "LR": sm+=[("F"+s,"in","B"+s,"in",False),("F"+s,"out","B"+s,"out",False)]
    return ps,sm,{}
