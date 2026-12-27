// Modèle de données d'une tenue, coupes de départ, génération automatique.
import './designs2.js';import './designs3.js';import './designs4.js';import './formes.js';import {rng,mix,PRESETS as ALL,byId,FAM} from './designs.js';import {DB,PS,norm} from './data.js';
export const uid=()=>Math.random().toString(36).slice(2,9);
export const clone=o=>JSON.parse(JSON.stringify(o));
const rgb=h=>{const n=parseInt(h.slice(1),16);return[n>>16,n>>8&255,n&255]};
export const lum=h=>{const c=rgb(h).map(v=>{v/=255;return v<=.03928?v/12.92:((v+.055)/1.055)**2.4});return .2126*c[0]+.7152*c[1]+.0722*c[2]};
export const contrast=(a,b)=>{const x=lum(a),y=lum(b);return(Math.max(x,y)+.05)/(Math.min(x,y)+.05)};
export const sat=h=>{const c=rgb(h),M=Math.max(...c),m=Math.min(...c);return M?(M-m)/M*(M/255)**.5:0};
export const dist=(a,b)=>{const A=rgb(a),B=rgb(b);return Math.hypot(...A.map((v,i)=>(v-B[i])*[.9,1.2,.8][i]))};
export const ink=(bg,...pref)=>{for(const p of pref)if(p&&contrast(bg,p)>=3.2)return p;return lum(bg)>.36?'#14171c':'#ffffff'};
const PRESETS=ALL.filter(p=>!['forme','libre','carte'].includes(p.fam));
function blank0(sport='foot'){const b=sport=='basket',r=sport=='rugby';return{v:1,id:uid(),name:'Nouvelle tenue',team:'',sport,garment:b?'tank':'short',c:['#1f3fae','#ffffff','#0f1a3d','#f2c14e'],
 design:{id:'uni/Uni',o:1},back:{mode:'motif',c:0},sleeves:{mode:'motif',c:1,cut:''},sides:{type:'non',c:1,c2:2,w:.035},shoulders:{type:'non',c:1,c2:2},piping:{on:false,c:1},cuffs:{type:b?'simple':'fin',c1:1,c2:2,c3:3},hem:{type:'non',c1:1,c2:2,c3:3},
 collar:{type:b?'bround':r?'mao':'rond',c1:1,c2:2,style:'uni',size:1,leaf:1,open:0},fabric:b?'mesh':'maille',shine:0,shorts:{c:0,c2:1,c3:2,side:'non',bands:'non',hem:'non'},socks:{c:0,c2:1,c3:2,type:'revers',h:b?.5:1},shoes:{c:'#17191d',c2:'#eceff1',c3:'#ffffff'},number:b?23:r?9:10,player:'Votre nom',look:{skin:'#c68a64',hair:'#1c1410',beard:.35,style:''},items:[],up:{}}}
export const blank=s=>fold(blank0(s));
// ---------- calques ----------
const OLD={'losange/Jacquard fin':'losange/Jacquard argyle'};
export const LAYER0={o:1};
// les anciennes tenues (motif 1, 2 et 3) deviennent une liste de calques, du fond vers le dessus
export function fold(kit){if(!kit)return kit;if(!kit.layers){const mo=kit.sleeves?.mode=='motif',B=kit.back?.mode,L=[];[kit.design,kit.design2,kit.design3].forEach((d,i)=>{if(!d||!d.src&&(!d.id||d.id=='uni/Uni'))return;const q={lid:uid(),o:1,...d,sl:i?!!(mo&&kit.sleeves.all):mo};if(OLD[q.id])q.id=OLD[q.id];if(B&&B!='motif')q.b=false;if(!i&&kit.shorts?.mode=='maillot')q.sh=true;if(!i&&kit.socks?.mode=='maillot')q.k=true;L.push(q)});kit.layers=L;if(B=='uni')kit.back.mode='motif';if(kit.shorts?.mode=='maillot'){kit.shorts.mode='';kit.shorts.c=0}if(kit.socks?.mode=='maillot')kit.socks.mode='';if(kit.sleeves)delete kit.sleeves.all}
 delete kit.design;delete kit.design2;delete kit.design3;for(const q of kit.layers)q.lid||=uid();return kit}
const refold=kit=>{delete kit.layers;return fold(kit)};
export function newLayer(kit,id,o={}){const P=byId[id]?.p||{},q={lid:uid(),id,o:1,sl:kit.sleeves.mode=='motif'&&!/^(forme|libre|carte)/.test(id),...o};if(P._a&&o.a==null)q.a=P._a;if(P._y)q.y=P._y;if(!o.c&&((P.cols||0)>3||P.cols?.length>3))q.c=[0,1,2,3,'#8fc9ee','#0b7a3b'];return q}
export const layerName=q=>q.name||(q.src?'Image':q.id?.startsWith('libre/')?'Dessin libre':nom(byId[q.id]));
const nom=P=>!P?'Calque':FAM[P.fam].tag||['nat','clubs','marq','nba','rugb','anim','tis','effet','symb'].includes(P.fam)||P.name==FAM[P.fam].n?P.name:FAM[P.fam].n+', '+P.name[0].toLowerCase()+P.name.slice(1);
const topDesign=k=>k.layers?[...k.layers].reverse().find(q=>!q.hide&&q.b!==false&&(q.o??1)>.4):k.design;
// ---------- emplacements ----------
export const SPOTS={foot:{
 'Cœur':['F',.095,.545,.074],'Poitrine droite':['F',-.095,.545,.062],'Poitrine centre':['F',0,.545,.08],'Sous le col':['F',0,.60,.05],'Sponsor principal':['F',0,.42,.27],'Sponsor bas':['F',0,.30,.20],'Ventre':['F',0,.16,.18],
 'Manche droite':['SR',0,.13,.062],'Manche gauche':['SL',0,.13,.062],'Haut du dos':['B',0,.665,.10],'Dos, sous le numéro':['B',0,.20,.22],'Dos, au-dessus du nom':['B',0,.625,.16],'Bas du dos':['B',0,.09,.20],
 'Short gauche':['SF',.17,.12,.06],'Short droit':['SF',-.17,.12,.06],'Short dos':['SB',0,.30,.18],'Short dos, bas':['SB',.17,.12,.10],'Chaussettes':['K',.5,.36,.055]},
 basket:{'Cœur':['F',.082,.565,.046],'Poitrine droite':['F',-.082,.565,.046],'Nom d’équipe':['F',0,.485,.30],'Numéro devant':['F',0,.34,.19],'Ventre':['F',0,.16,.16],'Sponsor principal':['F',0,.21,.20],'Haut du dos':['B',0,.665,.06],'Dos, sous le numéro':['B',0,.22,.20],'Bas du dos':['B',0,.09,.18],'Short gauche':['SF',.17,.13,.065],'Short droit':['SF',-.17,.13,.065],'Short, ceinture':['SF',0,.47,.05],'Short dos':['SB',0,.32,.12],'Chaussettes':['K',.5,.20,.05]}};
SPOTS.rugby={...SPOTS.foot,'Cœur':['F',.098,.55,.078],'Poitrine droite':['F',-.098,.55,.062],'Sponsor principal':['F',0,.425,.26],'Dos, sous le numéro':['B',0,.19,.24]};
export const place=(it,sport,spot)=>{const s=SPOTS[sport][spot];if(!s)return it;[it.zone,it.x,it.y]=s;it.spot=spot;it.r=0;return it};
// largeur choisie pour qu'un logo tienne dans une boîte raisonnable
export function fitLogo(l,kind,spot,sport){const s=SPOTS[sport][spot]||['F',0,.4,.1],r=l.w/l.h,box={crest:[s[3]*1.02,s[3]*1.16],brand:[s[3],s[3]*.62],sponsor:[s[3],spot.startsWith('Sponsor')?.085:s[3]*.7]}[kind]||[s[3],s[3]];let w=Math.min(box[0],box[1]*r);if(kind=='crest'&&r>1.5)w=Math.min(s[3]*1.35,box[1]*r);return+w.toFixed(4)}
export function logoItem(kit,l,kind,spot,extra={}){const it=place({id:uid(),kind,src:l.id,w:fitLogo(l,kind,spot,kit.sport)},kit.sport,spot);return Object.assign(it,extra)}
const single=l=>l.cols.length<=1||l.cols.every(c=>sat(c)<.12);
// monochrome lisible sur le tissu (marque, sponsor) quand le logo d'origine manque de contraste
export function autoTint(it,l,kit,bg,pref){if(it.kind=='crest'||l.full)return it;const best=Math.max(0,...l.cols.map(c=>contrast(bg,c)));if(it.kind=='brand'||single(l)||best<2.4||(l.cols[0]&&contrast(bg,l.cols[0])<1.7))it.tint=ink(bg,...pref);return it}
export function numberStyle(kit){const[c0,c1,c2]=kit.c,T=topDesign(kit),busy=T?.id&&T.id!='uni/Uni'&&kit.back.mode=='motif',fg=ink(c0,c1,c2);return busy?(contrast(c0,c1)>1.6?{c:ink(mix(c0,c1,.5),c2),oc:lum(mix(c0,c1,.5))>.36?'#ffffff':'#14171c',ow:.035}:{c:fg}):{c:fg}}
// nom porté devant au basket : le surnom de la franchise, sinon le nom court
const frontName=k=>{const w=(k.team||'Équipe').replace(/\(.*?\)/g,'').trim().split(/\s+/);return(k.usa||w.length>1&&/^(Trail Blazers)$/.test(w.slice(-2).join(' '))?w.slice(-2).join(' '):w.length>1?w.filter(x=>x.length>3).at(-1)||w.at(-1):w[0]).toUpperCase().slice(0,14)};
export function backItems(kit){const b=kit.sport=='basket',s=numberStyle(kit),f=b?'Graduate':kit.sport=='rugby'?'Anton':'Teko';const I=[{id:uid(),kind:'number',zone:'B',x:0,y:b?.405:.385,w:b?.29:.34,font:f,weight:700,...s},{id:uid(),kind:'name',zone:'B',x:0,y:b?.60:.585,w:b?.072:.082,font:f,weight:700,...s,sp:.02}];
 if(b)I.push({id:uid(),kind:'number',zone:'F',x:0,y:.335,w:.17,font:f,weight:700,...s},{id:uid(),kind:'text',text:frontName(kit),zone:'F',x:0,y:.485,w:.085,font:f,weight:700,...s,sp:.02});
 else I.push({id:uid(),kind:'number',zone:'SF',x:-.17,y:.12,w:.075,font:f,weight:700,c:ink(kit.c[kit.shorts.c]||kit.shorts.c,kit.c[1])});return I}
// ---------- modèles de base ----------
const M=(n,s,o)=>({n,s,o});
export const BASES=[
 M('Classique uni','frb',{design:{id:'uni/Uni'}}),
 M('Rayé','f',{design:{id:'rayV/Classiques'},collar:{type:'v'},cuffs:{type:'simple'}}),
 M('Rayé retro à col','f',{design:{id:'rayV/Moyennes'},collar:{type:'poloV',style:'bord'},cuffs:{type:'cote'},fabric:'coton'}),
 M('Cerceaux','fr',{design:{id:'hoops/Classiques'},collar:{type:'rond'},cuffs:{type:'simple'}}),
 M('Bande centrale','f',{design:{id:'centre/Lisérée'},collar:{type:'rondfin'}}),
 M('Écharpe','frb',{design:{id:'echarpe/Classique'},collar:{type:'rond'},cuffs:{type:'simple'}}),
 M('Moitié-moitié','frb',{design:{id:'moitie/Moitié-moitié'},sleeves:{mode:'alt'},collar:{type:'v'}}),
 M('Quartiers','fr',{design:{id:'quart/Quartiers'},sleeves:{mode:'alt'},collar:{type:'polo'}}),
 M('Bande poitrine','frb',{design:{id:'poitrine/Large'},collar:{type:'v'}}),
 M('Chevron','fr',{design:{id:'chevron/V simple'},collar:{type:'vfin'}}),
 M('Manches contrastées','f',{sleeves:{mode:'uni',c:1,cut:''},collar:{type:'rondlarge'},cuffs:{type:'simple',c1:0}}),
 M('Raglan','frb',{sleeves:{mode:'uni',c:1,cut:'raglan'},collar:{type:'rond'},piping:{on:true,c:2}}),
 M('Épaules contrastées','fr',{sleeves:{mode:'uni',c:1,cut:'epaule'},collar:{type:'vfin'}}),
 M('Trois bandes 80','f',{shoulders:{type:'b3'},collar:{type:'v'},cuffs:{type:'simple'},fabric:'satin',design:{id:'pins/Fines 3 cm',o:.5}}),
 M('Galon 90','f',{shoulders:{type:'galon'},collar:{type:'retro',style:'bord'},design:{id:'losange/Jacquard argyle',o:.18},fabric:'satin',cuffs:{type:'double'}}),
 M('Géométrie 90','frb',{design:{id:'geo90/Éclats triangulaires',o:.75},collar:{type:'polo'},fabric:'satin',cuffs:{type:'simple'}}),
 M('Épaule rayée 90','f',{design:{id:'geo90/Épaule rayée'},collar:{type:'poloV'},fabric:'satin'}),
 M('Tartan','fr',{design:{id:'tartan/Tartan',o:.8},collar:{type:'mao'}}),
 M('Dégradé moderne','frb',{design:{id:'degrade/Du bas'},collar:{type:'rondfin'},sides:{type:'courbe'}}),
 M('Trame de points','frb',{design:{id:'trame/Du bas'},collar:{type:'vfin'}}),
 M('Camouflage','frb',{design:{id:'camo/Classique',o:.35},collar:{type:'rondfin'}}),
 M('Pinceau','frb',{design:{id:'rayPinceau/Pinceau sec'},collar:{type:'ycol'}}),
 M('Marbre','frb',{design:{id:'marbre/Veines de marbre',o:.8},collar:{type:'rondfin'}}),
 M('Topographie','frb',{design:{id:'topo/Courbes de niveau',o:.5},collar:{type:'maobt'}}),
 M('Azulejo','frb',{design:{id:'azulejo/Azulejo',o:.45},collar:{type:'polo'}}),
 M('Foudre','fb',{design:{id:'eclair/Grand éclair'},collar:{type:'v'}}),
 M('Damier','frb',{design:{id:'damier/Grands carreaux'},collar:{type:'rond'}}),
 M('Empiècement haut','fr',{design:{id:'jougs/Droit liseré'},sleeves:{mode:'uni',c:1},collar:{type:'mao'}}),
 M('Arlequin','r',{design:{id:'quart/Arlequin 4 couleurs'},collar:{type:'rugby'},fabric:'coton',sleeves:{mode:'alt'}}),
 M('Rugby coton rétro','r',{garment:'long',design:{id:'hoops/Larges'},collar:{type:'rugby',c1:'#ffffff'},fabric:'coton',cuffs:{type:'large'}}),
 M('Rugby moderne','r',{design:{id:'triangles/Facettes du bas',o:.7},collar:{type:'mao'},sides:{type:'courbe'}}),
 M('Manches longues 70','f',{garment:'long',collar:{type:'retro'},cuffs:{type:'cote'},fabric:'coton'}),
 M('Basket liseré','b',{collar:{type:'bround',style:'filet'},cuffs:{type:'double'},sides:{type:'droit'},shorts:{side:'droit',hem:'double'}}),
 M('Basket années 80','b',{collar:{type:'bv',style:'bicolore'},cuffs:{type:'bicolore'},fabric:'satin',shorts:{hem:'bicolore'}}),
 M('Basket années 90','b',{design:{id:'pins/Fines 5 cm'},collar:{type:'bv'},sides:{type:'pointe',edge:true},shorts:{side:'pointe',edge:true}}),
 M('Basket panneaux','b',{sides:{type:'vague',edge:true,w:.045},collar:{type:'bvins'},shorts:{side:'vague',edge:true}}),
 M('Basket épuré','b',{collar:{type:'bfin'},cuffs:{type:'fin'}})];
export function applyBase(kit,b){const z=blank0(kit.sport);for(const k of['design','sleeves','sides','shoulders','piping','cuffs','hem','collar','back'])kit[k]=clone(z[k]);kit.garment=z.garment;kit.fabric=z.fabric;Object.assign(kit.shorts,{side:'non',bands:'non',hem:'non',edge:false});const o=clone(b.o);for(const[k,v]of Object.entries(o))if(v===undefined)continue;else if(v&&typeof v=='object')kit[k]={...kit[k],...v};else kit[k]=v;if(kit.sport=='basket'&&!kit.collar.type.startsWith('b'))kit.collar.type=/v/i.test(kit.collar.type)?'bv':'bround';kit.design.o??=1;return refold(kit)}
// ---------- modèles par décennie ----------
// certains fichiers de logos portent le même nom qu'une marque de sport : on choisit celui de l'époque
const ERA={Adidas:y=>y<1991?8:y<2006?1:0,Reebok:y=>y<2006?5:1,'Le Coq Sportif':()=>3,Diadora:()=>1,Asics:()=>2,Patrick:()=>3,Mizuno:()=>2,Lotto:y=>y<2010?0:2};
export const brandLogo=(b,y=2026)=>b.logos[ERA[b.name]?.(y)??0]||b.logos[0];
export function applyModel(kit,m,{cols=true,maker=true}={}){applyBase(kit,{o:{...m.o,shorts:undefined,socks:undefined}});Object.assign(kit.shorts,{c:0,c2:1,mode:'',design:null},m.o.shorts||{});Object.assign(kit.socks,{c:0,c2:1,mode:'',design:null,type:m.dec<1970?'revers':m.dec<2000?'b3':'uni'},m.o.socks||{});
 kit.layers=m.L.map(l=>newLayer(kit,l.id,{...clone(l),...(m.bu?{b:false}:{})}));
 if(cols){const c=[...m.c];while(c.length<4)c.push(c.length==2?mix(c[0],'#0b0d12',.5):c[1]);kit.c=c}
 if(maker){const B=m.b&&DB.brands.find(b=>b.key==norm(m.b)),old=kit.items.find(i=>i.brandTpl)||kit.items.find(i=>i.kind=='brand'&&i.zone=='F');kit.items=kit.items.filter(i=>i!==old);if(B?.logos?.length){const l=brandLogo(B,m.y),it=logoItem(kit,l,'brand',m.mc?'Poitrine centre':'Poitrine droite',{label:B.name});kit.items.push(it)}else if(m.b)kit.items.push({...place({id:uid(),kind:'text',text:m.b,font:'Archivo Black',weight:400,w:.016,label:m.b,brandTpl:1},kit.sport,'Poitrine droite'),c:ink(kit.c[0],kit.c[1])})}
 const s=numberStyle(kit);if(kit.sport=='basket'&&/skyline|arc-en-ciel|montagne|canyon|golden gate/i.test(m.L.map(l=>l.id).join()))Object.assign(s,{oc:lum(kit.c[1])>.4?'#14171c':'#ffffff',c:kit.c[1],ow:.075});for(const i of kit.items){if(i.kind=='number'||i.kind=='name'){if(i.zone=='SF')i.c=ink(kit.c[kit.shorts.c]||kit.shorts.c,kit.c[1]);else{delete i.oc;delete i.ow;Object.assign(i,s)}}else if(i.src&&(i.kind=='brand'||i.kind=='sponsor')){const l=DB.byId.get(i.src);if(l&&(cols||i.kind=='brand')){delete i.tint;autoTint(i,l,kit,i.zone=='SF'||i.zone=='SB'?kit.c[kit.shorts.c]||kit.c[0]:kit.c[0],[kit.c[1],kit.c[2]])}}else if(i.kind=='text'&&kit.sport=='basket'&&i.zone=='F'&&!i.brandTpl)Object.assign(i,s)}
 return kit}
// ---------- génération ----------
const TASTE=['uni/Uni','uni/Uni','uni/Uni','rayV/Classiques','rayV/Larges','rayFondu/Bords doux','hoops/Classiques','centre/Lisérée','echarpe/Classique','moitie/Moitié-moitié','poitrine/Large','degrade/Du bas','degrade/Des deux côtés','trame/Du bas','trame/Des côtés','triangles/Facettes','topo/Courbes de niveau','marbre/Fumée','vagV/Ondes','zigV/Éclairs','geo90/Éclats triangulaires','pins/Fines 3 cm','chevron/Répétés fins','rayPinceau/Pinceau sec','pixel/Des côtés','hexa/Pleins fondus','diag/Fines','arcs/Seigaiha','voronoi/Fissures','quart/Quartiers','jougs/En V','lateral/Courbes'].filter(id=>PRESETS.some(p=>p.id==id));
const SOFT=new Set(['triangles/Facettes','topo/Courbes de niveau','marbre/Fumée','geo90/Éclats triangulaires','arcs/Seigaiha','voronoi/Fissures','chevron/Répétés fins','zigV/Éclairs','hexa/Pleins fondus','vagV/Ondes','diag/Fines']);
const THIRD=[['#111417','#c9a227','#ffffff'],['#bfe6d4','#12333a','#ffffff'],['#e9dcc3','#2a2622','#a8442a'],['#c9b6e4','#2a1f4a','#ffffff'],['#f26a4f','#1d1a2b','#ffe9d6'],['#0f4c5c','#e9d8a6','#ee6c4d'],['#f3b7c6','#2b1b2f','#ffffff'],['#3b4148','#9fe870','#ffffff'],['#7a1f3d','#f0c9a4','#ffffff'],['#f4d35e','#20262e','#ee964b']];
export function crestColors(l){const C=l?.cols?.length?[...l.cols]:['#1f3fae','#ffffff'];const S=C.map((c,i)=>({c,s:(1-i*.18)*(.35+sat(c))*(lum(c)>.85?.45:1)*(lum(c)<.012?.55:1)})).sort((a,b)=>b.s-a.s).map(x=>x.c);const c0=S[0];let r=S.slice(1).filter(c=>dist(c,c0)>70).sort((a,b)=>contrast(c0,b)-contrast(c0,a));const c1=r[0]&&contrast(c0,r[0])>1.7?r[0]:lum(c0)>.4?'#14171c':'#ffffff';const c2=r.find(c=>dist(c,c1)>70)||(lum(c0)>.4||lum(c1)<.2?'#ffffff':mix(c0,'#0b0d12',.55));return[c0,c1,c2,r[2]||mix(c0,'#0b0d12',.5)]}
export const STY=new Map();
export function parseFamous(txt){for(const l of txt.split('\n')){const p=l.trim().split('|');if(p.length<4)continue;const[s,n,home,des,sh,aw,th,mk,sp]=p;STY.set(s+':'+norm(n),{home:home.split(' '),des,sh:(sh||'').split(' '),aw:aw?aw.split(' '):null,th:th?th.split(' '):null,mk,sp})}}
const hash=s=>{let h=7;for(const c of s)h=Math.imul(h,31)+c.charCodeAt(0)|0;return h>>>0};
const brandBy=n=>n&&DB.brands.find(b=>b.key==norm(n)&&b.logos.length);
const MK={foot:['Nike','Adidas','Puma','Umbro','Kappa','Macron','Hummel','Joma','New Balance','Castore','Erreà','Le Coq Sportif','Lotto','Kelme','Mizuno','Jako'],rugby:['Adidas','Nike','Macron','Umbro','Castore','Kappa','Le Coq Sportif','Puma','Mizuno','Under Armour',"O'Neills",'Gilbert','Asics','New Balance'],basket:['Nike','Adidas','Jordan','Under Armour','Puma','Spalding','Peak','Champion','Li-Ning','Macron','Joma','Kappa','Anta']};
export function makeKit(team,variant='home',o={}){const sport={f:'foot',r:'rugby',b:'basket'}[team.sport],kit=blank0(sport),R=rng(hash(team.name+team.sport+variant+(o.seed||0))),pick=a=>a[Math.floor(R()*a.length)],F=STY.get(team.sport+':'+team.key),l=team.logos[o.logo||0];
 kit.team=team.name;kit.teamRef=l?.id;const VN={home:'domicile',away:'extérieur',third:'third'}[variant];kit.name=team.name+', '+VN;kit.variant=variant;
 let c=F?[...F.home]:crestColors(l),fam=F&&variant=='home';while(c.length<4)c.push(c.length==2?mix(c[0],'#0b0d12',.6):c[1]);
 if(variant=='away'){if(F?.aw){c=[...F.aw]}else{const w=lum(c[0])>.55?(lum(c[1])<.3?c[1]:'#14171c'):'#ffffff';c=[w,lum(w)>.5?(lum(c[0])<.5?c[0]:c[1]):c[0],lum(w)>.5?c[1]:'#ffffff',c[2]]}}
 if(variant=='third'){c=F?.th?[...F.th]:[...pick(THIRD)]}while(c.length<4)c.push(c.length==2?mix(c[0],'#0b0d12',.5):c[1]);if(contrast(c[0],c[1])<1.45&&!fam)c[1]=ink(c[0]);kit.c=c.slice(0,4);
 const b=sport=='basket';
 if(fam&&F.des){const[id,o1]=F.des.split('@');kit.design={id,o:+(o1||1)}}else{const id=b?pick(['uni/Uni','uni/Uni','pins/Fines 5 cm','degrade/Des deux côtés','trame/Des côtés','echarpe/Classique','poitrine/Lisérée','rayFondu/Bords doux','lateral/Courbes']):sport=='rugby'&&R()<.45?pick(['hoops/Classiques','hoops/Larges','hoopsR/Rugby alternés','hoops/Espacés','uni/Uni','triangles/Facettes du bas','degrade/Du bas']):pick(TASTE);kit.design={id:PRESETS.some(p=>p.id==id)?id:'uni/Uni',o:SOFT.has(id)?.3+.3*R():1};if(SOFT.has(id)&&R()<.6)kit.design.fade=pick(['bas','haut','non','centre'])}
 const uni=kit.design.id=='uni/Uni';if(b){kit.collar.type=pick(['bround','bv','bvlarge','bfin','bvins','bcar']);kit.collar.style=pick(['uni','bicolore','filet','bord']);kit.cuffs.type=pick(['simple','double','bicolore','lisere','fin']);kit.sides={...kit.sides,type:pick(['non','droit','courbe','pointe','vague']),edge:R()<.5};kit.shorts.side=kit.sides.type;kit.shorts.edge=kit.sides.edge;kit.shorts.hem=pick(['non','fin','double'])}
 else{kit.collar.type=sport=='rugby'?pick(['mao','mao','rugby','rond','maoV','vfin']):pick(['rond','rondfin','v','vfin','polo','poloV','mao','ycol','rondlarge','vcroise','maobt']);kit.collar.style=pick(['uni','uni','bord','bicolore','filet']);kit.cuffs.type=pick(['fin','simple','double','bicolore','non','lisere']);if(uni){const k=R();if(k<.22)kit.sleeves={mode:'uni',c:1,cut:pick(['','raglan','epaule'])};else if(k<.45)kit.sides={...kit.sides,type:pick(['droit','courbe','pointe']),edge:R()<.4};else if(k<.62)kit.shoulders={type:pick(['b1f','galon','b2']),c:1,c2:2}}else if(['quart','moitie'].includes(kit.design.id.split('/')[0]))kit.sleeves.mode='alt';else if(/^(rayV|rayBord)/.test(kit.design.id)&&R()<.5)kit.sleeves={mode:'uni',c:R()<.6?0:1,cut:''}}
 kit.fabric=b?pick(['mesh','satin','mesh']):pick(['maille','maille','mesh','pique','losange','vague']);
 const S=F?.sh&&fam?F.sh:[];kit.shorts.c=S[0]!==undefined&&S[0]!==''?+S[0]:variant=='home'?(R()<.5?0:1):pick([0,0,1]);if(b)kit.shorts.c=0;kit.shorts.c2=kit.shorts.c==1?0:1;kit.socks.c=S[1]!==undefined&&S[1]!==''?+S[1]:pick([0,0,1]);kit.socks.c2=kit.socks.c==1?0:1;kit.socks.type=pick(['uni','revers','b2','b3','reversf','lis']);if(b)kit.socks.type='b2';
 if(l)kit.items.push(logoItem(kit,l,'crest',b?'Cœur':'Cœur'));
 if(o.maker!==false){const m=brandBy(typeof o.maker=='string'?o.maker:F?.mk)||brandBy(pick(MK[sport]))||brandBy('Adidas');if(m){const ml=brandLogo(m);kit.items.push(autoTint(logoItem(kit,ml,'brand','Poitrine droite'),ml,kit,kit.c[0],[kit.c[1],kit.c[2]]))}}
 if(o.sponsor&&!b){const s=brandBy(F?.sp)||(()=>{const P=DB.brands.filter(b=>!b.maker&&b.logos.length&&b.cat!='Rétro maillots cultes'&&b.logos[0].w/b.logos[0].h>1.4);return P[Math.floor(R()*P.length)]})();if(s){const sl=s.logos.find(l=>l.w/l.h>1.6)||s.logos[0],busy=!uni&&!SOFT.has(kit.design.id),bg=busy?mix(kit.c[0],kit.c[1],.5):kit.c[0],it=logoItem(kit,sl,'sponsor','Sponsor principal');it.tint=ink(bg,kit.c[2],kit.c[1]);if(busy){it.oc=lum(bg)>.36?'#ffffff':'#14171c';it.ow=.004;it.tint=ink(bg)}kit.items.push(it)}}
 kit.items.push(...backItems(kit));return refold(kit)}
export function surprise(kit){const R=Math.random,pk=a=>a[R()*a.length|0],id=pk(PRESETS).id;kit.design={id,o:pk([1,1,.8,.6]),s:pk([1,1,1,.8,1.3]),fade:pk(['non','non','non','bas','haut','centre'])};kit.c=kit.c.map(c=>c);if(kit.sport=='basket'){kit.collar.type=pk(['bround','bv','bvlarge','bfin','bcar','bvins'])}else kit.collar.type=pk(['rond','rondfin','v','vfin','polo','poloV','mao','ycol','retro','maoV','henley','montant']);kit.collar.style=pk(['uni','bord','bicolore','filet']);kit.cuffs.type=pk(['non','simple','fin','double','bicolore','lisere','cote']);kit.sides.type=pk(['non','non','droit','courbe','pointe','vague']);kit.shoulders.type=pk(['non','non','b3','b1f','galon','b2']);kit.fabric=pk(['maille','mesh','pique','lisse','satin','losange','vague']);return refold(kit)}
