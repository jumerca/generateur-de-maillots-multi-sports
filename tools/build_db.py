import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
import json,os,re,collections,struct,difflib,glob,numpy as np,hashlib
from list2x import nz
import pycountry; from babel import Locale
B=ROOT+"/build/"; DD=ROOT+"/data/"; OUT=ROOT+"/app/data/"; os.makedirs(OUT,exist_ok=True)
CL=json.load(open(B+"clean.json")); fr=Locale("fr").territories
L=json.load(open(B+"list1.json"))+json.load(open(B+"list2.json"))+(json.load(open(B+"list3.json")) if os.path.exists(B+"list3.json") else [])
BAD=set("d_champion-2 d_champion-3 d_champion-4 d_champion-6 d_champion-7 d_champion-8 d_peak-1 d_peak d_starter d_admiral-16 d_admiral-6 d_admiral d_craft-60 d_craft d_craft-1 k_craft d_hudson-logo d_zeus-3 d_select d_patrick-4 d_fila-1 d_lanix d_macgregor d_tempo-3 d_austral-1 d_mikasa-3 d_lotto-6 d_avia-5 d_jordan t_oxen_default d_adidas-12 rio-tinto-2 rio-tinto crucero-del-norte hong-kong d_zeus d_canterbury d_warrior d_pony-2 macon langon barton-bulldogs".split())
def ok(x): b=os.path.basename(x["out"])[:-5]; return CL.get(x["out"]) and b not in BAD
L=[x for x in L if ok(x)]; by=collections.defaultdict(list)
for x in L: by[x["src"]].append(x)
# ---------- pays
SP={"england":("Angleterre","Europe"),"scotland":("Écosse","Europe"),"wales":("Pays de Galles","Europe"),"northern-ireland":("Irlande du Nord","Europe"),"republic-of-ireland":("Irlande","Europe"),"ireland":("Irlande","Europe"),"usa":("États-Unis","Amérique du Nord"),"uae":("Émirats arabes unis","Asie"),"turkey":("Turquie","Europe"),"russia":("Russie","Europe"),"south-korea":("Corée du Sud","Asie"),"north-korea":("Corée du Nord","Asie"),"kosovo":("Kosovo","Europe"),"tournaments":("Compétitions","Monde"),"cabo-verde":("Cap-Vert","Afrique"),"cote-d-ivoire":("Côte d’Ivoire","Afrique"),"dr-congo":("RD Congo","Afrique"),"congo-dr":("RD Congo","Afrique"),"democratic-republic-of-congo":("RD Congo","Afrique"),"congo":("Congo","Afrique"),"republic-of-the-congo":("Congo","Afrique"),"palestine":("Palestine","Asie"),"tahiti":("Tahiti","Océanie"),"zanzibar":("Zanzibar","Afrique"),"vatican-city":("Vatican","Europe"),"macau":("Macao","Asie"),"hong-kong":("Hong Kong","Asie"),"taiwan":("Taïwan","Asie"),"timor-leste":("Timor oriental","Asie"),"iran":("Iran","Asie"),"syria":("Syrie","Asie"),"laos":("Laos","Asie"),"brunei":("Brunei","Asie"),"us-virgin-islands":("Îles Vierges des États-Unis","Amérique du Nord"),"british-virgin-islands":("Îles Vierges britanniques","Amérique du Nord"),"curacao":("Curaçao","Amérique du Nord"),"north-macedonia":("Macédoine du Nord","Europe"),"czech-republic":("Tchéquie","Europe"),"czechia":("Tchéquie","Europe"),"moldova":("Moldavie","Europe"),"tanzania":("Tanzanie","Afrique"),"bolivia":("Bolivie","Amérique du Sud"),"venezuela":("Venezuela","Amérique du Sud"),"cape-verde":("Cap-Vert","Afrique"),"gambia":("Gambie","Afrique"),"the-gambia":("Gambie","Afrique"),"reunion":("La Réunion","Afrique"),"vietnam":("Viêt Nam","Asie"),"sint-maarten":("Sint Maarten","Amérique du Nord"),"saint-martin":("Saint-Martin","Amérique du Nord"),"cyprus":("Chypre","Europe"),"georgia":("Géorgie","Europe"),"armenia":("Arménie","Europe"),"azerbaijan":("Azerbaïdjan","Europe"),"israel":("Israël","Europe"),"kazakhstan":("Kazakhstan","Europe"),"bosnia-herzegovina":("Bosnie-Herzégovine","Europe"),"serbia":("Serbie","Europe"),"montenegro":("Monténégro","Europe"),"saint-vincent":("Saint-Vincent","Amérique du Nord"),"turks-and-caicos":("Îles Turques-et-Caïques","Amérique du Nord")}
import pycountry_convert as pc
CT={"EU":"Europe","SA":"Amérique du Sud","NA":"Amérique du Nord","AF":"Afrique","AS":"Asie","OC":"Océanie"}; miss=set()
def country(s):
    if s in SP: return SP[s]
    try:
        a=pycountry.countries.search_fuzzy(s.replace("-"," "))[0].alpha_2; return fr.get(a,s),CT.get(pc.country_alpha2_to_continent_code(a),"Autres")
    except Exception: miss.add(s); return s.replace("-"," ").title(),"Autres"
# ---------- équipes
T=[]; IX={}
def team(s,c,n,k="club"):
    key=(s,c,nz(n),k)
    if key not in IX: IX[key]=len(T); T.append(dict(n=n,s=s,c=c,k=k,L=[]))
    return T[IX[key]]
def put(t,x,lab,yr=0):
    v=CL[x["out"]]; a=np.array(v["t"],float)
    for y in t["L"]:
        if abs(y["v"]["w"]/y["v"]["h"]-v["w"]/v["h"])<.16 and np.abs(np.array(y["v"]["t"])-a).mean()<9:
            if yr and not y["yr"]: y["yr"]=yr;y["lab"]=lab
            elif yr and y["yr"] and yr<y["yr"] and x["src"]=="fclogo": y["yr"]=yr;y["lab"]=lab
            return
    t["L"].append(dict(p=x["out"],v=v,lab=lab,yr=yr))
CW=re.compile(r"\b(liga|ligue|league|division|división|divisão|cup|copa|coppa|coupe|serie [a-e]|primera|segunda|premiership|championship|federation|supercup|super cup|supercopa|shield|bundesliga|eredivisie|allsvenskan|ekstraklasa|mls|primavera [12]|j[123] league|1\. lig|1st lig|2\. lig|super lig|botola|serie [abcd]|national 1|mtn8|eliteserien|pokal|trophy|tournament|association|championnat|federación|nacional [bc]|categoria|tercera|metropolitana)\b",re.I)
KEEP=re.compile(r"Juventus|Racing|Nacional$|Libertad|Association Sportive|Guimar",re.I)
FRN={"Marseille":"Olympique de Marseille","Lille":"LOSC Lille","PSG":"Paris Saint-Germain","Paris Saint-Germain (PSG)":"Paris Saint-Germain","Nice":"OGC Nice","Rennes":"Stade Rennais","Nantes":"FC Nantes","Bordeaux":"Girondins de Bordeaux","Toulouse":"Toulouse FC","Montpellier":"Montpellier HSC","Brest":"Stade Brestois 29","Angers":"Angers SCO","Auxerre":"AJ Auxerre","Troyes":"ESTAC Troyes","Annecy":"FC Annecy","Boulogne":"US Boulogne","Dunkerque":"USL Dunkerque","Lorient FC":"FC Lorient","Nancy Lorraine":"AS Nancy-Lorraine","Barcelona":"FC Barcelone","Milan":"AC Milan","Inter":"Inter Milan","Napoli":"SSC Naples","Argeninos Juniors":"Argentinos Juniors","Roma":"AS Roma","Monza":"AC Monza","Union":"Unión de Santa Fe"}
JO={}
for x in by["jose"]:
    n=x["name"]; c=x["country"]
    if n.endswith("National Team") or n in("Portuguese Football Federation",): t=team("f",c,country(c)[0],"nat")
    elif c=="tournaments" or (CW.search(n) and not KEEP.search(n)): t=team("f",c,n,"comp")
    else: t=team("f",c,FRN.get(n,n)); 
    JO.setdefault(c,{})[n]=t; put(t,x,"Actuel",9999)
GEN=set("fc cf sc ac as afc club de futbol football foot fussball bc sv ss us ud cd rc rcd ca sk fk nk bk if kf kv vfb vfl tsv calcio cp the 1 spvgg ssc osc losc ogc aj ff cfc fsv tsg fcm hsc sco stade og oh kvc krc kaa rsc united-".split())
def core(n): return [q for q in nz(n).split("-") if q not in GEN and not re.fullmatch(r"\d{4}|\d\d",q)]
AL={"france":{"olympique-lyon":"Olympique Lyonnais","losc-lille":"Lille","paris-saint-germain":"PSG","ogc-nice":"Nice","stade-brestois-29":"Brest","racing-club-de-lens":"RC Lens","as-nancy-lorraine":"Nancy Lorraine","stade-rennais-fc":"Rennes","girondins-de-bordeaux":"Bordeaux","le-havre":"Le Havre AC","as-saint-etienne":"AS Saint-Étienne","ajaccio":"AC Ajaccio"},"germany":{"fc-koln":"1. FC Köln","1-fc-koln":"1. FC Köln","koln":"1. FC Köln"},"netherlands":{"ajax":"Ajax","ajax-amsterdam":"Ajax","afc-ajax":"Ajax"},"greece":{"aek-athens":"AEK"},"denmark":{"fc-copenhagen":"FC København"},"portugal":{"sporting-cp":"Sporting","sl-benfica":"Benfica","fc-porto":"Porto","sc-braga":"Braga"},"italy":{"inter-milan":"Inter","ac-milan":"Milan","ssc-napoli":"Napoli","as-roma":"AS Roma","atalanta-bc":"Atalanta"},"spain":{"athletic-bilbao":"Athletic Club Bilbao","fc-barcelona":"Barcelona","rcd-espanyol-barcelona":"Espanyol","deportivo-de-la-coruna":"Deportivo La Coruña"},"england":{"newcastle-united":"Newcastle United","manchester-city":"Manchester City"},"argentina":{},"japan":{}}
low=[]
def match(c,n,cut=.72):
    P=JO.get(c,{}); z=nz(n); a=AL.get(c,{}).get(z)
    if a and a in P: return P[a]
    cn=core(n) or nz(n).split("-"); best=(0,None)
    for m,t in P.items():
        if t["k"]!="club": continue
        if nz(m)==z: return t
        cm=core(m) or nz(m).split("-"); A,Bs=set(cn),set(cm); i=0
        for q in A: i+=max((1. if q==r else (.8 if min(len(q),len(r))>3 and (q.startswith(r[:5]) or r.startswith(q[:5])) else 0) for r in Bs),default=0)
        s=i/max(1,min(len(A),len(Bs)))*.75+i/max(len(A),len(Bs))*.25; s=.8*s+.2*difflib.SequenceMatcher(None," ".join(cn)," ".join(cm)).ratio()
        if s>best[0]: best=(s,t,m)
    if best[0]>=cut: return best[1]
    low.append((c,n,round(best[0],2),best[2] if best[1] else None)); return None
def vm(c,x):
    v=CL[x["out"]]; a=np.array(v["t"],float); b=(16.,None)
    for t in {id(t):t for t in JO.get(c,{}).values()}.values():
        if t["k"]!="club": continue
        for y in t["L"][:2]:
            if abs(y["v"]["w"]/y["v"]["h"]-v["w"]/v["h"])<.2:
                e=np.abs(np.array(y["v"]["t"])-a).mean()
                if e<b[0]: b=(e,t)
    if b[1]: low.pop() if low else 0
    return b[1]
CO={"Türkiye":"turkey","Czech Republic":"czech-republic"}
LG=[]; lgname={"Belgium":"Pro League","Czech Republic":"Chance Liga"}
rost=collections.defaultdict(list)
JO["germany"]["1. FC Köln"]=team("f","germany","1. FC Köln")
for x in by["luuk"]:
    c,l=x["league"].split(" - ",1); cs=CO.get(c,nz(c)); t=match(cs,x["name"]) or vm(cs,x) or team("f",cs,x["name"]); JO.setdefault(cs,{}).setdefault(x["name"],t); y=sorted(set(x["y"])); cur="2026-27" in y
    put(t,x,"2026-27" if cur else (y[0] if len(y)==1 else y[0][:4]+"-"+y[-1][-2:]),0 if cur else int(y[-1][:4]))
    if cur: rost[(cs,l)].append(t)
order="france england spain italy germany portugal netherlands belgium scotland turkey switzerland austria greece".split()
for (c,l),ts in sorted(rost.items(),key=lambda k:(order.index(k[0][0]) if k[0][0] in order else 99,k[0][0])):
    u=[];[u.append(t) for t in ts if t not in u]; LG.append(dict(s="f",n=l,c=c,t=u,y="2026-27"))
for l in open(DD+"leagues.txt"):
    s,n,c,ts=l.rstrip("\n").split("|"); P=JO.get(c,{}); u=[]
    if ts=="*": u=[t for t in P.values() if t["k"]=="club"]; u=list({id(t):t for t in u}.values()) 
    else:
        for q in ts.split(";"):
            q=q.split("=")[-1]; q,_,c2=q.partition("@"); t=(JO.get(c2,{}) if c2 else P).get(q)
            if t is None: t=match(c2 or c,q)
            if t is None: low.append(("LIGUE",n,q)); continue
            if t not in u: u.append(t)
    if n=="2. Bundesliga":
        D2=["1. FC Magdeburg","FC Kaiserslautern","Hannover 96","VfL Bochum","Arminia Bielefeld","Eintracht Braunschweig","Preußen Münster","FC Nürnberg","SV Darmstadt 98","SpVgg Greuther Fürth","Dynamo Dresden","Karlsruher SC","Holstein Kiel","Fortuna Düsseldorf","Hertha BSC","Paderborn","SC Paderborn 07","Elversberg","SV Elversberg","Schalke 04","FC Schalke 04"]; bl={id(t) for g in LG if g["c"]=="germany" for t in g["t"]}; u=[t for t in u if t["n"] in D2 and id(t) not in bl]
    LG.append(dict(s="f",n=n,c=c,t=u[:36]))
FA={"FFF":"france","CFA":"china","JFA":"japan","USSF":"usa","RFEF":"spain","FIGC":"italy","DFB":"germany","FCRF":"costa-rica","AFA":"argentina","theFA":"england","KFA":"south-korea","SAFF":"saudi-arabia","FA":"australia","HKFA":"hong-kong","CBF":"brazil","FMF":"mexico","FRMF":"morocco","OEFB":"austria","SAFA":"south-africa","NZF":"new-zealand","EFA":"egypt","FPF":"portugal","UAE":"uae","TFF":"turkey","FAT":"thailand","FAM":"malaysia"}
if any(re.search("Lazio|Milan|Roma",x["club"]) for x in by["fclogo"] if x["fa"]=="FCRF"): FA["FCRF"]="russia"
nf=0
for x in by["fclogo"]:
    if x["kind"]!="clubs": continue
    c=FA.get(x["fa"]); 
    if not c: continue
    cl=re.sub(r"^\d+_","",x["club"]); t=match(c,x["name"],.80) or match(c,cl,.78) or vm(c,x) or team("f",c,x["name"] or cl); JO.setdefault(c,{}).setdefault(x["name"] or cl,t); nf+=1; put(t,x,str(x["year"]) if x["year"] else "Variante",x["year"] or 0)
for x in by["dfoot"]:
    t=JO.get(x["country"],{}).get(x["name"]); 
    if t and t["k"]!="comp": put(t,x,"Ancienne version",1)
# ---------- rugby
G=ROOT+"/sources/src/sromeroubisos__Grupo-22-Scores/public/clubs/_manifest.json"; MF=json.load(open(G)); RG={x["name"]:x for x in by["rug"]}; FR={x["name"]:x for x in by["frs"]}; RD=collections.defaultdict(list)
for x in by["rugd"]: RD[x["key"]].append(x)
RN={"top14":("Top 14","france"),"prod2":("Pro D2","france"),"nationale":("Nationale","france"),"prem":("Premiership","england"),"championship":("Championship","england"),"urc":("United Rugby Championship","ireland"),"super-rugby":("Super Rugby Pacific","new-zealand"),"npc":("NPC","new-zealand"),"currie-premier":("Currie Cup Premier","south-africa"),"currie-first":("Currie Cup First Division","south-africa"),"super-cup":("Rugby Europe Super Cup","tournaments"),"sra":("Super Rugby Americas","tournaments"),"esp-dh":("División de Honor","spain"),"esp-dhelite":("DH Élite","spain"),"esp-dhb":("División de Honor B","spain"),"jpn-d1":("League One D1","japan"),"jpn-d2":("League One D2","japan"),"jpn-d3":("League One D3","japan"),"nz-heartland":("Heartland","new-zealand"),"fr-federale1":("Fédérale 1","france"),"fr-federale2":("Fédérale 2","france"),"eng-national1":("National League 1","england"),"eng-national2":("National League 2","england"),"us-mlr":("Major League Rugby","usa"),"us-d1a":("College D1A","usa"),"us-ncr-d1":("Ivy et NCR","usa"),"pt-honra":("Divisão de Honra","portugal"),"ita-serie-a-elite":("Serie A Élite","italy"),"ita-serie-a":("Serie A","italy"),"br-super12":("Super 12","brazil"),"sa-uy":("Primera División","uruguay"),"sa-cl":("Top 8 et clubs","chile"),"za-community":("Community Cup","south-africa"),"jpn-regional":("Régional","japan")}
F2={"su-agen":"agen","soyaux-angouleme-xv":"angouleme","stade-aurillacois":"aurillac","aviron-bayonnais":"bayonne","as-beziers":"beziers","biarritz-olympique":"biarritz","ca-brive":"brive","carcassonne":"carcassonne","us-dax":"dax","stade-montois":"mont-de-marsan","us-montauban":"montauban","rc-narbonnais":"narbonne","uson-nevers":"nevers","oyonnax":"oyonnax","valence-romans":"valence-romans"}
RT={}; rl=collections.OrderedDict()
def rug(idn,name,c):
    if idn in RT: return RT[idn]
    if idn not in RG and idn not in FR and F2.get(idn) not in FR and idn not in RD: return None
    t=team("r",c,name)
    if idn in RG: put(t,RG[idn],"Actuel",9999)
    f=FR.get(F2.get(idn,idn))
    if f: put(t,f,"Actuel",9998)
    for x in RD.get(idn,[]): put(t,x,"Ancienne version",1)
    RT[idn]=t; return t
for m in MF:
    k=m["competition"]; n,c=RN.get(k,(None,None))
    if k.startswith("ar-"): n,c="Argentine, "+{"urba":"Buenos Aires (URBA)","centro":"Centre","nea":"Nord-Est","noa":"Nord-Ouest","oeste":"Ouest","litoral":"Littoral","pampeana":"Pampa","patagonia":"Patagonie"}.get(k.split("-")[1],"autres"),"argentina"
    if n is None: n,c=k,"tournaments"
    cc=c
    if k=="urc": cc={"leinster":"ireland","munster":"ireland","ulster":"ireland","connacht":"ireland","glasgow-warriors":"scotland","edinburgh-rugby":"scotland","ospreys":"wales","scarlets":"wales","cardiff-rugby":"wales","dragons":"wales","benetton-treviso":"italy","zebre-parma":"italy"}.get(m["id"],"south-africa")
    if k=="super-rugby": cc="australia" if m["id"] in("reds","brumbies","western-force","waratahs") else "fiji" if "drua" in m["id"] else cc
    t=rug(m["id"],m["name"],cc)
    if t: rl.setdefault((n,c),[]).append(t)
EX=[("Écosse, clubs","scotland","liga-team-sru-"),("Pays de Galles, clubs","wales","liga-team-wru-"),("Italie, autres clubs","italy","liga-team-fir-"),("France, autres clubs","france","liga-team-ffr-"),("XIII, Super XIII","france","liga-team-ffr13-"),("Géorgie, Didi 10","georgia","liga-team-gru-"),("Roumanie, Liga","romania","liga-team-frr-"),("Belgique, Élite","belgium","liga-team-be-"),("Pays-Bas, Ereklasse","netherlands","liga-team-nl-"),("Pologne, Ekstraliga","poland","liga-team-pzr-"),("Allemagne, Bundesliga","germany","liga-team-drv-"),("Tchéquie, Extraliga","czech-republic","liga-team-cz-")]
def title(s): return " ".join(w.upper() if len(w)<=3 and w not in("de","la","le","du","st","van","les","et","san","ur") else w.capitalize() for w in s.split("-"))
IE="ballynahinch clontarf cork-constitution dublin-university lansdowne terenure-college st-mary-s-college young-munster garryowen shannon old-belvedere old-wesley ucd nenagh-ormond".split()
for n,c,p in EX:
    for i in sorted(RG):
        if i.startswith(p) and not (p=="liga-team-ffr-" and i.startswith("liga-team-ffr13")):
            t=rug(i,title(i[len(p):]),c); rl.setdefault((n,c),[]).append(t) if t not in rl.get((n,c),[]) else 0
for i in IE:
    t=rug(i,title(i),"ireland")
    if t: rl.setdefault(("Irlande, All-Ireland League","ireland"),[]).append(t)
for i in sorted(RG):
    if i not in RT and not re.match(r"(wr-team|us-|liga-|_)",i) and len(i)>3 and CL[RG[i]["out"]]["s"]>1500:
        if re.search(r"hockey|-b$|jsw|hyderabad|ranchi|vedanta|tamil|delhi|kalinga|soorma|pipers",i): continue
        c="argentina" if re.match(r"(sb|ar)-",i) else "tournaments"; t=rug(i,title(re.sub(r"^(sb|ar)-","",i)),c)
for (n,c),ts in rl.items():
    u=[];[u.append(t) for t in ts if t not in u]; LG.append(dict(s="r",n=n,c=c,t=u))
# sélections rugby et basket
FE={"france":"fed-ffr","italy":"fed-fir","wales":"fed-wru","scotland":"fed-scottish-rugby","poland":"fed-pzr","netherlands":"fed-rugby-nederland","spain":"es-fer","brazil":"br-cbru"}; RC={x["name"]:x for x in by["rugc"]}; UN=collections.defaultdict(list)
for x in by["union"]: UN[x["key"]].append(x)
FLN={"czechia":"czech-republic","south-korea":"south-korea","united-arab-emirates":"uae","united-states":"usa"}
for x in sorted(by["rugn"],key=lambda x:x["name"]):
    c=FLN.get(x["name"],x["name"]); t=team("r",c,country(c)[0],"nat")
    if c in FE and FE[c] in RC: put(t,RC[FE[c]],"Fédération",9999)
    for u in UN.get(c,[]): put(t,u,"Fédération" if not t["L"] else "Autre version",9998)
    put(t,x,"Drapeau",0)
    b=team("b",c,country(c)[0],"nat")
    for u in UN.get(c+"-b",[]): put(b,u,"Fédération" if not b["L"] else "Autre version",9998)
    put(b,x,"Drapeau",0)
for n in RC:
    if CL[RC[n]["out"]] and RC[n]["in"].endswith((".png",".webp",".jpg")) and not n.startswith(("ar-","fed-","craa","seven","urtdf","torneo","dakar")): put(team("r","tournaments",title(n),"comp"),RC[n],"Actuel",9999)
def pick(s,names,c0=None):
    P={(t["c"],t["n"]):t for t in T if t["s"]==s}; return [P[k] for k in names if k in P]
SX="france england ireland scotland wales italy".split(); RCH="new-zealand south-africa australia argentina".split()
def nats(s,cs): return [T[IX[(s,c,nz(country(c)[0]),"nat")]] for c in cs if (s,c,nz(country(c)[0]),"nat") in IX]
LG+= [dict(s="r",n="Tournoi des Six Nations",c="tournaments",t=nats("r",SX)),dict(s="r",n="Rugby Championship",c="tournaments",t=nats("r",RCH)),dict(s="r",n="Coupe du monde 2027",c="tournaments",t=nats("r",SX+RCH+"fiji japan georgia samoa tonga usa canada uruguay chile portugal spain romania namibia zimbabwe hong-kong".split()))]
UE="albania andorra armenia austria azerbaijan belarus belgium bosnia-herzegovina bulgaria croatia cyprus czech-republic denmark england estonia faroe-islands finland france georgia germany gibraltar greece hungary iceland israel italy kazakhstan kosovo latvia liechtenstein lithuania luxembourg malta moldova montenegro netherlands north-macedonia northern-ireland norway poland portugal republic-of-ireland romania russia san-marino scotland serbia slovakia slovenia spain sweden switzerland turkey ukraine wales".split()
LG+= [dict(s="f",n="Sélections, Europe",c="tournaments",t=nats("f",UE))]
for cont,nm in(("Amérique du Sud","Sélections, Amérique du Sud"),("Amérique du Nord","Sélections, Amérique du Nord et centrale"),("Afrique","Sélections, Afrique"),("Asie","Sélections, Asie"),("Océanie","Sélections, Océanie")):
    LG.append(dict(s="f",n=nm,c="tournaments",t=sorted([t for t in T if t["s"]=="f" and t["k"]=="nat" and country(t["c"])[1]==cont],key=lambda t:t["n"])))
# ---------- basket
FRA=json.load(open(ROOT+"/sources/src/TGOlson__nba-logos/data/franchises.json")); code=collections.defaultdict(list); ND=collections.defaultdict(list)
for x in by["nba"]: code[x["name"]].append(x)
for x in by["nbad"]: ND[x["key"]].append(x)
act=[];anc=[]
for f in FRA:
    t=team("b","usa" if f["id"]!="TOR" else "canada",f["name"]); ls=[]
    for s in f["teams"]:
        for x in code.get(s["id"],[]): ls.append((s["year"],x,s))
    ls.sort(key=lambda z:-z[0])
    for y,x,s in ls: put(t,x,"Actuel" if y>=2023 and f["active"] else f"Dès {y}"+("" if s["name"]==f["name"] else " · "+s["name"]),9999 if y>=2023 and f["active"] else y)
    if f["active"] and t["L"] and not any(l["yr"]==9999 for l in t["L"]): t["L"].sort(key=lambda l:-l["yr"]); t["L"][0]["lab"]="Actuel"; t["L"][0]["yr"]=9999
    for x in ND.get(f["id"],[]): put(t,x,"Version vectorielle",1)
    (act if f["active"] else anc).append(t)
nbl=[dict(s="b",n="NBA",c="usa",t=sorted([t for t in act if t["L"]],key=lambda t:t["n"]))]
BK={x["name"]:x for x in by["bkl"]}; PA={x["name"]:x for x in by["proa"]}; AC={x["name"]:x for x in by["acb"]}; KK=collections.defaultdict(list)
for x in by["bk"]: KK[x["key"]].append(x)
cc={"EuroLeague":"tournaments","Betclic Élite et Élite 2":"france","Liga ACB":"spain","Super Lig de Turquie":"turkey","Basket League de Grèce":"greece","Autres clubs européens":"tournaments","NBL (Australie)":"australia","KBL (Corée du Sud)":"south-korea","B.League (Japon)":"japan","WNBA":"usa"}
HOME={"ASVEL":"france","FC Barcelone":"spain","Baskonia":"spain","Bayern Munich":"germany","Dubai BC":"uae","Anadolu Efes":"turkey","Fenerbahçe":"turkey","Hapoël Tel-Aviv":"israel","Maccabi Tel-Aviv":"israel","Olimpia Milan":"italy","AS Monaco":"france","Olympiakos":"greece","Panathinaïkos":"greece","Paris Basketball":"france","Valence Basket":"spain","Virtus Bologne":"italy","Žalgiris Kaunas":"lithuania","Étoile rouge de Belgrade":"serbia","Real Madrid":"spain","Partizan Belgrade":"serbia","Alba Berlin":"germany","EWE Baskets Oldenburg":"germany","Arka Gdynia":"poland","CSKA Moscou":"russia","Zénith Saint-Pétersbourg":"russia","Benfica":"portugal","FC Porto":"portugal","Sporting CP":"portugal","New Zealand Breakers":"new-zealand","BC Andorra":"andorra"}
for l in open(DD+"basket.txt"):
    n,ts=l.rstrip("\n")[1:].split("|"); u=[]
    for q in ts.split(";"):
        m=re.match(r"f:([a-z-]+)/(.+)$",q); xs=[]
        if m:
            w=m[2].split(" "); h=len(w)//2 if len(w)%2==0 and w[:len(w)//2]==w[len(w)//2:] else None; src=None
            for i in range(len(w),0,-1):
                a=" ".join(w[:i])
                if a in JO.get(m[1],{}) and w[i:]: src=JO[m[1]][a]; nm=" ".join(w[i:]); break
            if not src: src=match(m[1],w[0]); nm=" ".join(w[1:]) or w[0]
            if not src: low.append(("BASKET",q)); continue
            t=team("b",HOME.get(nm,m[1]),nm)
            if not t["L"]: t["L"]=[dict(y) for y in src["L"]]
        else:
            r,nm=q.split(" ",1); t=team("b",HOME.get(nm,cc[n]),nm)
            xs=KK[r[2:]] if r[:2]=="k:" else [PA.get(r[2:])] if r[:2]=="p:" else [AC.get(r[2:])] if r[:2]=="a:" else [BK.get(r+"_p") or BK.get(r)]
            for x in xs:
                if x: put(t,x,"Actuel" if not t["L"] else "Autre version",9999 if not t["L"] else 1)
        if t["L"] and t not in u: u.append(t)
        elif not t["L"]: low.append(("BASKET VIDE",q))
    nbl.append(dict(s="b",n=n,c=cc[n],t=u))
NC=collections.defaultdict(list)
for x in by["ncaa"]: NC[x["key"]].append(x)
pros=re.compile(r"baltic|boland|border|bristol|brock|carolina-hurr|charlotte-kn|cleveland|cornish|doosan|ghost|hanshin|hershey|hfu|ice-tig|kassel|kia|la-wild|leicester|lethbridge|london|medicine|munich|new-zealand|nottingham|providence-bru|red-deer|rouyn|scl|silver|solar|swift|vegas|western-bull|barton|hamilton|golden-gaels|ryerson|charlotte-k|pacific-tigers|bloomfield")
u=[]
for k,xs in sorted(NC.items()):
    if pros.search(k): continue
    t=team("b","usa",title(k).replace("Uconn","UConn"))
    for x in xs: put(t,x,"Actuel" if not t["L"] else "Autre version",9999 if not t["L"] else 1)
    u.append(t)
nbl.insert(3,dict(s="b",n="NCAA (universités)",c="usa",t=u)); nbl.append(dict(s="b",n="NBA et ABA, franchises disparues",c="usa",t=[t for t in anc if t["L"]]))
nbl.append(dict(s="b",n="Sélections, Coupe du monde",c="tournaments",t=nats("b","usa spain france serbia argentina greece lithuania slovenia australia canada germany italy turkey latvia croatia montenegro brazil dominican-republic puerto-rico japan south-korea china philippines new-zealand nigeria senegal angola egypt cote-d-ivoire cameroon south-sudan lebanon jordan iran georgia finland poland czech-republic israel ukraine belgium netherlands sweden great-britain mexico venezuela uruguay colombia".split())))
LG+=nbl
for x in by["misc"]: put(team("r" if "rugby" in x["key"] else "b","tournaments",title(x["key"]),"comp"),x,"Actuel",1)
# ---------- marques
BL=json.load(open(B+"brandlist.json")); BR=[]; BB=collections.defaultdict(list)
for x in by["br"]: BB[x["brand"]].append(x)
def blogos(n):
    t=dict(L=[])
    for x in BB.get(n,[]): put(t,x,"",0)
    return t["L"]
for m in BL["makers"]: BR.append(dict(n=m["n"],k="m",sp="".join({"foot":"f","rugby":"r","basket":"b"}[q] for q in m["sports"]),cat="",L=blogos(m["n"])))
mk={m["n"] for m in BL["makers"]}
for cat,v in BL["sponsors"].items():
    for n in v: BR.append(dict(n=n,k="s",sp="",cat=cat,L=blogos(n)))
# ---------- paquets
T=[t for t in T if t["L"]]
for t in T: t["L"].sort(key=lambda l:-l["yr"] if l["yr"]>1 else 1e6-l["yr"])
packs=[];ref={}
def pack(items,name):
    cur=[];sz=0
    def flush():
        nonlocal cur,sz
        if not cur: return
        i=len(packs); fn=f"p{i:03d}.bin"; off=[0]; d=b""
        for p in cur: b=open(p.replace("/logos/","/clean/"),"rb").read(); d+=b; off.append(len(d))
        open(OUT+fn,"wb").write(struct.pack("<I",len(cur))+struct.pack(f"<{len(off)}I",*off)+d); packs.append(fn)
        for j,p in enumerate(cur): ref[p]=(i,j)
        cur=[];sz=0
    for p in items:
        if p in ref or p in cur: continue
        s=CL[p]["s"]
        if sz+s>MAX: flush()
        cur.append(p); sz+=s
    flush()
for f in glob.glob(OUT+"p*.bin"): os.remove(f)
from PIL import Image
def plein(p):
    im=Image.open(p.replace("/logos/","/clean/")).convert("RGBA").resize((40,40)).getchannel("A").histogram(); return sum(im[200:])/1600
from concurrent.futures import ThreadPoolExecutor
_bp=list({l["p"] for b in BR for l in b["L"]})
with ThreadPoolExecutor(4) as ex: PL=dict(zip(_bp,ex.map(plein,_bp)))
for b in BR: b["L"].sort(key=lambda l:PL[l["p"]]>.93)
seen=set(); C1=[];C2=[]
def feed(ts):
    for t in ts:
        if id(t) in seen: continue
        seen.add(id(t)); C1.append(t["L"][0]["p"]); C2.extend(l["p"] for l in t["L"][1:])
for g in LG: feed(g["t"])
for t in sorted(T,key=lambda t:(t["s"],country(t["c"])[1],t["c"],t["k"],t["n"])): feed([t])
MAX=1.7e6; pack(C1,"a"); MAX=2.2e6; pack(C2,"b"); MAX=1.7e6
pack([l["p"] for b in BR for l in b["L"][:1]],"c"); pack([l["p"] for b in BR for l in b["L"][1:]],"d")
HS={}
def hid(p):
    k=hashlib.md5(p.split("/logos/")[1].encode()).hexdigest()[:8]; assert HS.setdefault(k,p)==p; return k
def lo(l): v=l["v"]; r=ref[l["p"]]; return [r[0],r[1],v["w"],v["h"],l["lab"],"".join(v["c"]),hid(l["p"])]+([1] if PL.get(l["p"],0)>.93 else [])
ti={id(t):i for i,t in enumerate(T)}; cs=sorted({t["c"] for t in T}|{g["c"] for g in LG}); ci={c:i for i,c in enumerate(cs)}
J=dict(packs=packs,countries=[[c,*country(c)] for c in cs],teams=[[t["n"],t["s"],ci[t["c"]],{"comp":"x"}.get(t["k"],t["k"][0]),[lo(l) for l in t["L"]]] for t in T],leagues=[[g["s"],g["n"],ci[g["c"]],[ti[id(t)] for t in g["t"] if id(t) in ti],g.get("y","")] for g in LG if g["t"]],brands=[[b["n"],b["k"],b["sp"],b["cat"],[lo(l) for l in b["L"]]] for b in BR])
json.dump(J,open(OUT+"index.json","w"),ensure_ascii=False,separators=(",",":"))
tot=sum(os.path.getsize(OUT+p) for p in packs); print("équipes",len(T),{s:sum(t["s"]==s for t in T) for s in "frb"},"logos",len(ref),"paquets",len(packs),round(tot/1e6,1),"Mo index",os.path.getsize(OUT+"index.json")//1024,"Ko ligues",len(J["leagues"]),"marques",len(BR),"avec logo",sum(bool(b["L"]) for b in BR))
json.dump([low,sorted(miss)],open(B+"low.json","w"),ensure_ascii=False)
rc=collections.Counter(min(8,len(t["L"])) for t in T if t["k"]=="club"); print("nb logos par club",sorted(rc.items()))
for g in LG[:200]: print(g["s"],g["n"],len(g["t"]),end=" | ")
