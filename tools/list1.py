import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,glob,os,re
S=ROOT+"/sources/src/"; O=ROOT+"/build/logos/"
L=[]
for f in glob.glob(S+"JoseArroyave__football-logos/logos/*/*.svg"):
    c=f.split("/")[-2]; n=os.path.basename(f)[:-4]; L.append(dict(src="jose",country=c,name=n.replace("_"," "),**{"in":f,"out":O+f"jose/{c}/{n}.webp"}))
for f in glob.glob(S+"FCLOGO__fclogo.top/src/data/logos/*/*/*/**/svg/*.svg",recursive=True):
    n=os.path.basename(f)[:-4]
    if "mono" in n: continue
    p=f.split("/logos/")[1].split("/"); m=re.match(r"(.*?)-v(\d{4})(.*)",n); L.append(dict(src="fclogo",fa=p[0],kind=p[1],club=f.split("/svg/")[0].split("/")[-1],name=(m[1] if m else n).replace("-"," "),year=int(m[2]) if m else None,extra=m[3] if m else "",**{"in":f,"out":O+f"fclogo/{p[0]}/{n}.webp"}))
print(len(L)); json.dump(L,open(ROOT+"/build/list1.json","w"),ensure_ascii=False)
for i in range(3): json.dump(L[i::3],open(ROOT+f"/build/list1_{i}.json","w"))
