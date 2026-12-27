import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,glob,os,re,unicodedata,hashlib,collections,subprocess
S=ROOT+"/sources/"; R=S+"src/"; O=ROOT+"/build/logos/"; DD=ROOT+"/data/"
nz=lambda s:re.sub(r"-+","-",re.sub(r"[^a-z0-9]+","-",unicodedata.normalize("NFD",s.lower().replace("ß","ss").replace("ø","o").replace("ł","l").replace("'","").replace("&"," and ")).encode("ascii","ignore").decode())).strip("-")
L=[];paths=set()
def add(src,inp,out,**k): L.append(dict(src=src,**k,**{"in":inp,"out":O+out}))
# --- rugby
G=R+"sromeroubisos__Grupo-22-Scores/public/"
for l in open(S+"g22.txt"):
    l=l.strip()
    m=re.match(r"public/(clubs|logos/selecciones|competiciones|flags)/([^/]+)\.(png|webp|svg)$",l)
    if not m or (m[1]=="clubs" and (m[3]=="svg" or re.match(r"[0-9a-f]{8}-",m[2]))): continue
    if "hockey" in m[2] or re.search(r"-(m|u)\d\d|-femenin|-w$",m[2]): continue
    if m[1]=="competiciones" and m[3]=="svg" and l.replace(".svg",".png")+"\n" in open(S+"g22.txt").read(): continue
    k={"clubs":"rug","logos/selecciones":"rugn","competiciones":"rugc","flags":"flag"}[m[1]]; add(k,G[:-7]+l,f"{k}/{m[2]}.webp",name=m[2])
for f in glob.glob(R+"louisaldsr__frenchrugbysimulator/public/team-logos/*.svg"): add("frs",f,"frs/"+os.path.basename(f)[:-4]+".webp",name=os.path.basename(f)[:-4])
# --- basket
P=R+"TGOlson__nba-logos/data/"; seen=set()
for f in sorted(glob.glob(P+"img/team/*.png")):
    n=os.path.basename(f)[:-4]; h=hashlib.md5(open(f,"rb").read()).hexdigest(); t=n.split("_")[0]
    if (t,h) in seen: continue
    seen.add((t,h)); add("nba",f,f"nba/{n}.webp",name=n)
for f in glob.glob(R+"ohb0905-beep__basketball/public/logos/*"):
    n,e=os.path.splitext(os.path.basename(f))
    if n.split("_")[0] in("EL","BL","KBL","NBL","NAT") and not (e==".png" and os.path.exists(f[:-4]+".svg") and 0): add("bkl",f,f"bkl/{n}{'_p' if e=='.png' else ''}.webp",name=n+("_p" if e==".png" else ""))
for f in glob.glob(R+"imranebou__pro-a-basket/logos/*.*"): n=os.path.splitext(os.path.basename(f))[0]; add("proa",f,f"proa/{n}.webp",name=n)
for f in glob.glob(R+"Alvaro-B__hoop-icons/acb/svg/*.svg")+[R+"Alvaro-B__hoop-icons/euroliga/svg/munich.svg"]: n=os.path.basename(f)[:-4]; add("acb",f,f"acb/{n}.webp",name=n)
# --- foot : effectifs 2021-27
seen={}
for d in sorted(glob.glob(R+"luukhopman__football-logos/history/*"))+[R+"luukhopman__football-logos/logos"]:
    y=os.path.basename(d) if "history" in d else "2026-27"
    for f in glob.glob(glob.escape(d)+"/*/*.png"):
        lg,c=f.split("/")[-2:]; c=c[:-4]; h=hashlib.md5(open(f,"rb").read()).hexdigest()
        if h in seen: seen[h]["y"].append(y); continue
        add("luuk",f,f"luuk/{nz(lg)}/{nz(c)}_{y}.webp",name=c,league=lg,y=[y]); seen[h]=L[-1]
# --- marques et sponsors
D=collections.defaultdict(list)
for l in open(S+"svgl.txt"):
    p=l.strip(); s=p.split("/")[-1][:-4]; D[re.sub(r"-(\d{1,2})$","",s)].append(p)
K=set(open(S+"kul.txt").read().split("\n")); TV={i["slug"]:i for i in json.load(open(R+"glincker__thesvg/src/data/icons.json"))}
AL={"Karcher":"kaercher","Kärcher":"kaercher","Würth":"wuerth","Monster Energy":"monster-energy-beverage-co","TAP Portugal":"tap","Caixa":"caixa-economica-federal","Paulaner":"paulaner-munchen","Tooheys":"tooheys-new","Tiger":"tiger-beer","Lucozade":"lucozade-sport","Walkers":"walkers-crisps","Papa John's":"papa-john-s-pizza","Great Wall":"great-wall-automotive","Kumho":"kumho-tires","Toyo Tires":"toyo","Accorhotels":"accorhotel-com","Labatt's":"labatt","M6":"m6-tv","L'Equipe":"l-equipe-fr","TV Globo":"globo","Wilkinson":"wilkinson-sword","Swiss":"swiss-air-lines,swiss-international-air-lines","Mercedes":"mercedes-benz","Tennent's":"tennents-extra","Mapei":"mapei-quick-step","McDonald's":"mcdonald-s,mcdonalds","Levi's":"levi-s,levis","Lay's":"lay-s,lays","Domino's Pizza":"domino-s-pizza,dominos-pizza,dominos","Kellogg's":"kellogg-s,kelloggs","Wendy's":"wendy-s,wendys","L'Oréal":"l-oreal,loreal","Marks & Spencer":"marks-spencer,marks-and-spencer","Sainsbury's":"sainsbury-s,sainsburys","Beck's":"beck-s,becks","Foster's":"foster-s,fosters","Jack Daniel's":"jack-daniel-s,jack-daniels","M&M's":"m-m-s,m-and-ms","H&M":"h-m,h-and-m","C&A":"c-a,c-and-a","B&Q":"b-q","AT&T":"at-t,at-and-t","De'Longhi":"de-longhi,delonghi","Crown Paints":"crown-paints","E.Leclerc":"leclerc,e-leclerc","Crédit Lyonnais":"credit-lyonnais","Caisse d'Epargne":"caisse-d-epargne","Dunkin'":"dunkin-donuts,dunkin","Emirates":"emirates,emirates-airlines,emirates-airline","Bet365":"bet365,bet-365"}
def find(sl):
    r=[];strict=sl.endswith("!");sl=sl.rstrip("!")
    vs=[sl]+[v for v in(sl.replace("-and-","-"),sl.replace("-","")) if v!=sl]
    for s in vs:
        if s in TV: r+= [("t",s,v,p) for v,p in(TV[s].get("variants") or {}).items() if v in("default","color","wordmark","wordmarkDark")and isinstance(p,str)]
    for s in vs:
        if s in K: r.append(("k",s,"",R+"kuleyu__site-logotypus/files/"+s+".svg"))
    for s in vs:
        for v in(s,s+"-logo"): r+=[("d",os.path.basename(p)[:-4],"",p) for p in D.get(v,[])][:12]
    return r
def brand(kind,name,cat,slugs,mx):
    n=0;done=set()
    for s in slugs:
        for k,s2,v,p in find(s):
            if (k,s2,v) in done: continue
            done.add((k,s2,v))
            if k=="t": p=R+"glincker__thesvg/public"+p if p.startswith("/") else p
            if k=="d": paths.add(p); p=R+"detain__svg-logos/"+p
            add("br",p,f"br/{nz(name)}/{k}_{s2}{'_'+v if v else ''}.webp",brand=name,kind=kind,cat=cat); n+=1
            if n>=mx: return n
    return n
MK=[];SP=collections.OrderedDict()
for l in open(DD+"makers.txt"):
    N,sp,sl=l.strip().split(";"); MK.append(dict(n=N,sports=sp.split(),k=brand("maker",N,"Équipementiers",sl.split(","),16)))
cat=""; got=set(x["n"] for x in MK)
for l in open(DD+"sponsors.txt"):
    l=l.strip()
    if l[0]=="@": cat=l[1:]; continue
    for x in l.split(","):
        SP.setdefault(cat,[])
        if x not in SP[cat]: SP[cat].append(x)
        if x in got: continue
        got.add(x); brand("sponsor",x,cat,AL[x].split(",") if x in AL else [nz(x)],7)
json.dump(dict(makers=MK,sponsors=SP),open(ROOT+"/build/brandlist.json","w"),ensure_ascii=False)
# --- foot : anciens écussons vectoriels
GEN=set("fc cf sc ac as afc club de futbol football foot fussball bc sv ss us ud cd rc rcd ca sk fk nk bk if kf kv vfb vfl tsv sporting calcio cp the 1".split())
jo=[x for x in json.load(open(ROOT+"/build/list1.json")) if x["src"]=="jose"]; full={};core=collections.defaultdict(set)
for x in jo:
    n=nz(x["name"]); full.setdefault(n,(x["country"],x["name"])); c="-".join(t for t in n.split("-") if t not in GEN); core[c].add((x["country"],x["name"]))
nd=0
for b,ps in D.items():
    t=b.split("-"); c="-".join(q for q in t if q not in GEN); hit=None
    if b in full and (len(t)>1): hit=full[b]
    elif c and len(core.get(c,()))==1 and (len(t)-len(c.split("-"))>=1 or len(c.split("-"))>=2) and len(c)>4: hit=next(iter(core[c]))
    if hit and "National Team" not in hit[1]:
        for p in ps[:6]: paths.add(p); add("dfoot",R+"detain__svg-logos/"+p,f"dfoot/{os.path.basename(p)[:-4]}.webp",country=hit[0],name=hit[1]); nd+=1
for s in K:
    if s in full or (s.count("-") and len(core.get("-".join(q for q in s.split("-") if q not in GEN),()))==1 and any(q in GEN for q in s.split("-"))):
        h=full.get(s) or next(iter(core["-".join(q for q in s.split("-") if q not in GEN)])); add("dfoot",R+"kuleyu__site-logotypus/files/"+s+".svg",f"dfoot/k_{s}.webp",country=h[0],name=h[1])
c=collections.Counter(x["src"] for x in L); print(c,"foot anciens",nd,"detain",len(paths))
u={}; L=[u.setdefault(x["out"],x) for x in L if x["out"] not in u]
json.dump(L,open(ROOT+"/build/list2.json","w"),ensure_ascii=False); open(S+"detain_paths.txt","w").write("\n".join(sorted(paths)))
