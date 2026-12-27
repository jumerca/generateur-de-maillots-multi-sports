import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,os,re,collections,urllib.parse,urllib.request,concurrent.futures as cf,hashlib
S=ROOT+"/sources/"; R=S+"src/"; O=ROOT+"/build/logos/"; L=[];paths=set();kp=set()
from list2x import nz
D=collections.defaultdict(list)
for l in open(S+"svgl.txt"):
    p=l.strip(); s=p.split("/")[-1][:-4]; D[re.sub(r"-(\d{1,2}|\d{4,6})$","",s)].append(p)
K=set(open(S+"kul.txt").read().split("\n"))
def d(grp,key,slug,n=8,**k):
    for p in D.get(slug,[])[:n]: paths.add(p); b=os.path.basename(p)[:-4]; L.append(dict(src=grp,key=key,**k,**{"in":R+"detain__svg-logos/"+p,"out":O+f"{grp}/{b}.webp"}))
def kk(grp,key,slug,**k):
    if slug in K: kp.add("files/"+slug+".svg"); L.append(dict(src=grp,key=key,**k,**{"in":R+"kuleyu__site-logotypus/files/"+slug+".svg","out":O+f"{grp}/k_{slug}.webp"}))
for u in open(ROOT+"/data/ncaa.txt").read().split("\n"):
    if len(D.get(u,[]))+1>=1: kk("ncaa",u,u); d("ncaa",u,u)
for l in open(ROOT+"/data/basket.txt"):
    for t in re.findall(r"k:([a-z0-9-]+)",l): kk("bk",t,t); d("bk",t,t)
for f in json.load(open(R+"TGOlson__nba-logos/data/franchises.json")):
    for n in {t["name"] for t in f["teams"]}: d("nbad",f["id"],nz(n),8); kk("nbad",f["id"],nz(n))
U={"england":"england-rugby","new-zealand":"all-blacks new-zealand-rugby-football","australia":"australian-rugby","scotland":"scottish-rugby-union","ireland":"irfu","usa-b":"usa-basketball","canada-b":"canadian-basketball","russia-b":"russian-basketball-federation","netherlands-b":"nederlandse-basketball-bond"}
for k,v in U.items():
    for s in v.split(): d("union",k,s); kk("union",k,s)
for l in open(S+"g22c.txt"):
    n=re.sub(r"\.[a-z]+$","",l.strip())
    for s in{n,n+"-rugby"}:
        if s.count("-")>=1 or "rugby" in s: 
            if s not in("east-coast","blue-bulls","north-harbour"): d("rugd",n,s); kk("rugd",n,s)
for s in ["nba","wnba","ncaa-basketball","rugby-super-12","rugby-top-16","rugby-world-cup-2003","fiba","euroleague"]: d("misc",s,s); kk("misc",s,s)
C=json.load(open(S+"cs2.json")); NM={"lequipe":"L'Equipe","m6":"M6","lcl":"LCL","la-banque-postale":"La Banque Postale","gmf":"GMF","maif":"MAIF"}
B=json.load(open(ROOT+"/build/brandlist.json")); names={nz(x):(x,"sponsor") for v in B["sponsors"].values() for x in v}; names.update({nz(m["n"]):(m["n"],"maker") for m in B["makers"]}); names.update({"361":("361°","maker"),"oneills":("O'Neills","maker"),"blk":("BLK","maker"),"capelli":("Capelli Sport","maker"),"canterbury-of-new-zealand":("Canterbury","maker"),"meo":("MEO","sponsor"),"tab":("TAB","sponsor"),"accor-live-limitless":("Accor","sponsor")})
SKIP={"tab","mapei","blk","penalty","charal"}; J=[]
for q,h in C.items():
    if q in SKIP or nz(q) not in names or q in("all-blacks","england-rugby"): continue
    seen=set();n=0
    for r,p,ref in h:
        base=p.split("/")[-1].lower(); 
        if r in seen or r.startswith(("detain/","kuleyu/","glincker/")) or not re.match(re.escape(q)+r"([-_ .]?(logo|color|white|full))?\.(svg|png|webp)$",base) or "delta" in r.lower() or "adaptive" in r.lower() or "lawn" in r.lower(): continue
        seen.add(r); n+=1; e=base.rsplit(".",1)[1]; f=S+"csimg/"+hashlib.md5((r+p).encode()).hexdigest()+"."+e; J.append((f"https://raw.githubusercontent.com/{r}/{ref}/{urllib.parse.quote(p)}",f)); nn,kd=names[nz(q)]; L.append(dict(src="br",brand=nn,kind=kd,**{"in":f,"out":O+f"br/{nz(nn)}/c_{q}_{n}.webp"}))
        if n>=3: break
for f,n in{"cabrini":"Cabrini","cabrini-logo":"Cabrini","enkay":"Enkay","lowfields":"Lowfields","mills":"Mills","mizuno":"Mizuno","patrick":"Patrick","vandanel":"Vandanel","vandanel-logo":"Vandanel","xara":"Xara","umbro":"Umbro","fila":"Fila"}.items(): L.append(dict(src="br",brand=n,kind="maker",**{"in":R+"chrisowen491__tranmere-web/packages/site/public/builder/fragments/manufacturer/"+f+".svg","out":O+f"br/{nz(n)}/w_{f}.webp"}))
for q in D.get("ing-bank",[])+D.get("ing-group",[])+D.get("ing-groep-logo",[]): paths.add(q); L.append(dict(src="br",brand="ING",kind="sponsor",**{"in":R+"detain__svg-logos/"+q,"out":O+"br/ing/d_"+os.path.basename(q)[:-4]+".webp"}))
os.makedirs(S+"csimg",exist_ok=True)
def g(j):
    if os.path.exists(j[1]): return 1
    try: b=urllib.request.urlopen(urllib.request.Request(j[0],headers={"User-Agent":"kitstudio"}),timeout=20).read(); open(j[1],"wb").write(b); return 1
    except Exception as e: return 0
with cf.ThreadPoolExecutor(6) as ex: print("cs",len(J),sum(ex.map(g,J)))
open(S+"dp3.txt","w").write("\n".join(sorted(paths))); open(S+"kp3.txt","w").write("\n".join(sorted(kp)))
u={}; L=[u.setdefault(x["out"],x) for x in L if x["out"] not in u]; json.dump(L,open(ROOT+"/build/list3.json","w"),ensure_ascii=False); print(collections.Counter(x["src"] for x in L))
