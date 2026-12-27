// Formes de base réglables et dessin libre. Chaque forme déclare ses réglages ; le calque garde seulement ce qui a été modifié (d.p).
import {addFam,mix,R,line,lin,rgba} from './designs.js';import {F,S,quad,ring,ngon,starN} from './designs2.js';import {ICO} from './designs4.js';
const PI=Math.PI,T=2*PI,L=1.3,cm=v=>(v*100).toFixed(1)+' cm',pc=v=>Math.round(v*100)+' %',nb=v=>v;
export const REG={w:['Largeur',.004,.8,.002,cm],h:['Hauteur',.004,.9,.002,cm],r:['Arrondi',0,1,.01,pc],R:['Rayon',.005,.5,.002,cm],b:['Liseré',0,.05,.001,cm],g:['Écart',0,.2,.001,cm],n:['Nombre',0,30,1,v=>v||'sans fin'],N:['Côtés ou branches',3,16,1,nb],k:['Creux',.1,.95,.01,pc],e:['Espacement',.015,.35,.001,cm],t:['Taille',.1,1.6,.01,pc],l:['Épaisseur',.002,.12,.001,cm],m:['Amplitude',-.3,.3,.002,cm],q:['Répartition',.05,.95,.01,pc],d:['Départ',-.5,.5,.005,cm],f:['Arrivée',-.5,.5,.005,cm],sep:['Filet',.001,.03,.0005,cm],z:['Répétitions',1,14,1,nb],v:['Variation',-1,1,.02,pc]};
export const TOG={ev:'Contour seul',dec:'En quinconce',alt:'Alterner deux couleurs',mir:'Symétrique',net:'Bords nets'};
const SH={'Carré':q=>q.rect(-.8,-.8,1.6,1.6),'Rond':q=>ring(q,0,0,.85),'Triangle':q=>quad(q,[-.9,-.7],[.9,-.7],[0,.85]),'Losange':q=>quad(q,[-.7,0],[0,1],[.7,0],[0,-1]),'Étoile':q=>starN(q,0,0,1,.42,5),'Étincelle':q=>starN(q,0,0,1,.3,4),'Hexagone':q=>ngon(q,0,0,.92,6,PI/6),'Plus':q=>{q.rect(-.25,-.85,.5,1.7);q.rect(-.85,-.25,1.7,.5)},'Tiret':q=>q.rect(-.9,-.18,1.8,.36),'Bâton':q=>q.rect(-.18,-.9,.36,1.8),'Cœur':q=>{q.moveTo(0,-.85);q.bezierCurveTo(-1.5,.1,-.8,1.15,0,.5);q.bezierCurveTo(.8,1.15,1.5,.1,0,-.85)},'Goutte':q=>{q.moveTo(0,.95);q.quadraticCurveTo(.62,.05,.5,-.4);q.arc(0,-.4,.5,0,PI,true);q.quadraticCurveTo(-.62,.05,0,.95)}};
export const FORMES=[...Object.keys(SH),...Object.keys(ICO)];
const one=(g,n,c,c0,c2)=>SH[n]?F(g,c,SH[n]):ICO[n]?.(g,c,c0,c2);
const shp=(g,c,p,f)=>{if(p.ev){S(g,c[1],p.l||.008,f,'butt');return}if(p.b)S(g,c[2],2*p.b,f,'butt');F(g,c[1],f)};
// rayures verticales : f(x) au bord gauche de chaque période
const per=(P,n,f,cen=0)=>{if(n)for(let i=0;i<n;i++)f((i-n/2)*P+cen,i);else{const k=Math.ceil(.95/P);for(let i=-k;i<=k;i++)f(i*P+cen,i+k)}};
const seq=(g,c,w,g0,p,cols)=>{const P=cols.length*(w+g0);per(P,p.n,x=>cols.forEach((k,i)=>R(g,c[k],x+i*(w+g0)+g0/2,-L,w,2*L)),p.n?0:-(w+g0)/2)};
const wave=(g,c,w,f)=>S(g,c,w,q=>{for(let y=-.75;y<=.75;y+=.008)q[y==-.75?'moveTo':'lineTo'](f(y),y)},'butt');
const grad=(g,p,st)=>{g.fillStyle=lin(g,0,p.d,0,p.f,...st);g.fillRect(-L,-L,2*L,2*L)};
const D={
rect:(g,c,p)=>shp(g,c,p,q=>q.roundRect(-p.w/2,-p.h/2,p.w,p.h,p.r*Math.min(p.w,p.h)/2)),
tri:(g,c,p)=>shp(g,c,p,q=>quad(q,[-p.w/2,-p.h/2],[p.w/2,-p.h/2],[p.v*p.w/2,p.h/2])),
cer:(g,c,p)=>shp(g,c,p,q=>{q.moveTo(p.w/2,0);q.ellipse(0,0,p.w/2,p.h/2,0,0,7);q.closePath()}),
ann:(g,c,p)=>{for(let i=0;i<p.z;i++){const r=p.R-i*(p.l+p.g);if(r>.002)S(g,c[p.alt&&i&1?2:1],p.l,q=>ring(q,0,0,r))}},
poly:(g,c,p)=>shp(g,c,p,q=>ngon(q,0,0,p.R,p.N,PI/2)),
eto:(g,c,p)=>shp(g,c,p,q=>starN(q,0,0,p.R,p.k,p.N)),
los:(g,c,p)=>shp(g,c,p,q=>quad(q,[-p.w/2,0],[0,p.h/2],[p.w/2,0],[0,-p.h/2])),
ico:(g,c,p)=>{g.save();g.scale(p.R,p.R);one(g,p.sh,c[1],c[0],c[2]);g.restore()},
mot:(g,c,p)=>{const e=p.e,n=Math.ceil(.85/e);for(let j=-n;j<=n;j++)for(let i=-n;i<=n;i++){g.save();g.translate((i+(p.dec&&j&1?.5:0))*e,j*e*(p.dec?.866:1));g.scale(e*p.t/2,e*p.t/2);one(g,p.sh,c[p.alt&&(i+j)&1?2:1],c[0],c[2]);g.restore()}},
ban:(g,c,p)=>{const n=p.cols,w=p.w/n;if(p.b){R(g,c[n+1]||c[2],-p.w/2-p.g-p.b,-L,p.b,2*L);R(g,c[n+1]||c[2],p.w/2+p.g,-L,p.b,2*L)}for(let i=0;i<n;i++)R(g,c[p.mir&&i>=n/2?n-i:i+1]||c[1],-p.w/2+i*w,-L,w*1.002,2*L)},
ray:(g,c,p)=>seq(g,c,p.w,p.g,p,p.cols),
sep:(g,c,p)=>{const P=p.w+p.g;per(P,p.n,x=>{const a=x+p.g/2;R(g,c[1],a,-L,p.w,2*L);const s=Math.min(p.sep,p.g/2);if(p.m0){R(g,c[2],a-p.g/2-s/2,-L,s,2*L)}else{R(g,c[2],a-s,-L,s,2*L);R(g,c[2],a+p.w,-L,s,2*L)}},p.n?0:-P/2)},
var:(g,c,p)=>{const n=p.z;for(let i=0;i<n;i++){const u=n>1?i/(n-1):0,w=p.e*(p.v>0?1-u*p.v:1+(1-u)*p.v)*.8;if(w<.0006)continue;for(const s of p.mir?[-1,1]:[1]){const x=s*(i+.5)*p.e;R(g,c[1],x-w/2,-L,w,2*L)}}},
deg:(g,c,p)=>grad(g,p,p.net?[[0,c[1]],[.33,c[1]],[.331,mix(c[1],c[0],.33)],[.66,mix(c[1],c[0],.33)],[.661,mix(c[1],c[0],.66)],[.999,mix(c[1],c[0],.66)],[1,rgba(c[1],0)]]:[[0,c[1]],[1,rgba(c[1],0)]]),
dgm:(g,c,p)=>grad(g,p,p.cols.map((k,i)=>[i/(p.cols.length-1),c[k]])),
dgr:(g,c,p)=>{const q=g.createRadialGradient(0,0,0,0,0,p.R);q.addColorStop(0,p.inv?rgba(c[1],0):c[1]);q.addColorStop(p.q,p.inv?rgba(c[1],0):c[1]);q.addColorStop(1,p.inv?c[1]:rgba(c[1],0));g.fillStyle=q;g.fillRect(-L,-L,2*L,2*L)},
dgb:(g,c,p)=>per(p.w+p.g,p.n,x=>{const a=x+p.g/2;g.fillStyle=lin(g,a,0,a+p.w,0,[0,p.mir?rgba(c[1],0):c[1]],[.5,p.mir?c[1]:rgba(c[1],.5)],[1,rgba(c[1],0)]);g.fillRect(a,-L,p.w,2*L)},p.n?0:-(p.w+p.g)/2),
dam:(g,c,p)=>{const n=Math.ceil(.85/Math.min(p.w,p.h));for(let j=-n;j<=n;j++)for(let i=-n;i<=n;i++)if((i+j)&1)R(g,c[1],(i-.5)*p.w,(j-.5)*p.h,p.w*1.002,p.h*1.002)},
zig:(g,c,p)=>{const P=p.l+p.g;per(P,p.n,(x,i)=>line(g,c[p.alt&&i&1?2:1],p.l,Array.from({length:Math.ceil(1.6/p.e)+1},(_,j)=>[x+P/2+(j&1?.5:-.5)*p.m,-.8+j*p.e])),p.n?0:-P/2)},
vag:(g,c,p)=>{const P=p.l+p.g;per(P,p.n,(x,i)=>wave(g,c[p.alt&&i&1?2:1],p.l,y=>x+P/2+p.m/2*Math.sin(y*PI/p.e)),p.n?0:-P/2)},
che:(g,c,p)=>{const P=p.l+p.g;per(P,p.n,(y,i)=>F(g,c[p.alt&&i&1?2:1],q=>quad(q,[-.7,y+p.g/2+p.m*2.8],[0,y+p.g/2],[.7,y+p.g/2+p.m*2.8],[.7,y+p.g/2+p.l+p.m*2.8],[0,y+p.g/2+p.l],[-.7,y+p.g/2+p.l+p.m*2.8])),p.n?0:-P/2)},
croix:(g,c,p)=>{const H=p.h/2;if(p.b){R(g,c[2],-p.w/2-p.b,-H,p.w+2*p.b,2*H);R(g,c[2],-H,-p.w/2-p.b,2*H,p.w+2*p.b)}R(g,c[1],-p.w/2,-H,p.w,2*H);R(g,c[1],-H,-p.w/2,2*H,p.w)},
moi:(g,c,p)=>{R(g,c[1],0,-L,L,2*L);if(p.b)R(g,c[2],-p.b/2,-L,p.b,2*L)},
qua:(g,c,p)=>{R(g,c[1],0,0,L,L);R(g,c[1],-L,-L,L,L);if(p.b){R(g,c[2],-p.b/2,-L,p.b,2*L);R(g,c[2],-L,-p.b/2,2*L,p.b)}},
soleil:(g,c,p)=>{for(let i=0;i<p.N;i++)F(g,c[p.alt&&i&1?2:1],q=>{const a=i*T/p.N;q.moveTo(0,0);q.arc(0,0,1.4,a-PI/p.N*p.q,a+PI/p.N*p.q);q.closePath()})},
yoke:(g,c,p)=>{const f=q=>{q.moveTo(-.8,.8);q.lineTo(-.8,p.m*2);q.bezierCurveTo(-.25,p.m*1.2,-.12,0,0,0);q.bezierCurveTo(.12,0,.25,p.m*1.2,.8,p.m*2);q.lineTo(.8,.8)};if(p.b)S(g,c[2],2*p.b,f,'butt');F(g,c[1],f)},
flan:(g,c,p)=>{for(const s of[-1,1]){const f=q=>{q.moveTo(s*.6,-.8);q.lineTo(s*(.27-p.w),-.8);q.lineTo(s*(.27-p.w),-.42);q.quadraticCurveTo(s*(.27-p.w-p.m),-.05,s*(.27-p.w*p.q),.36);q.lineTo(s*.6,.36);q.closePath()};if(p.b)S(g,c[2],2*p.b,f,'butt');F(g,c[1],f)}},
arcb:(g,c,p)=>{for(let i=0;i<p.z;i++)S(g,c[p.alt&&i&1?2:1],p.l,q=>{const y=-i*(p.l+p.g);q.moveTo(-.8,y+p.m*2.6);q.quadraticCurveTo(0,y-p.m*2.6,.8,y+p.m*2.6)},'butt')}};
// [nom, forme, réglages par défaut, rotation de départ, décalage vertical de départ]
const LST=[
['Rectangle','rect',{w:.26,h:.12,r:0,b:0,ev:false,l:.008}],['Rectangle arrondi','rect',{w:.26,h:.12,r:.5,b:0,ev:false,l:.008}],['Triangle','tri',{w:.36,h:.34,v:0,b:0,ev:false,l:.008}],['Triangle rectangle','tri',{w:.7,h:.8,v:1,b:0,ev:false,l:.008}],['Cercle','cer',{w:.26,h:.26,b:0,ev:false,l:.008}],['Anneaux','ann',{R:.2,l:.016,g:.016,z:4,alt:false}],['Losange','los',{w:.3,h:.44,b:0,ev:false,l:.008}],['Polygone','poly',{R:.16,N:6,b:0,ev:false,l:.008}],['Étoile','eto',{R:.18,N:5,k:.42,b:0,ev:false,l:.008}],['Icône','ico',{sh:'Têtes de loup',R:.15}],
['Motif de formes','mot',{sh:'Étoile',e:.09,t:.6,dec:true,alt:false}],['Motif de losanges','mot',{sh:'Losange',e:.08,t:.9,dec:false,alt:true}],
['Bande simple','ban',{cols:1,w:.14,b:0,g:0}],['Bande avec liseré','ban',{cols:1,w:.14,b:.014,g:0}],['Bande et filets détachés','ban',{cols:1,w:.12,b:.008,g:.014}],['Bande deux couleurs','ban',{cols:2,w:.16,b:0,g:0}],['Bande trois couleurs','ban',{cols:3,w:.18,b:0,g:0}],['Bande quatre couleurs','ban',{cols:4,w:.2,b:0,g:0}],['Bande cinq couleurs','ban',{cols:5,w:.22,b:0,g:0}],
['Bande horizontale','ban',{cols:1,w:.13,b:0,g:0},90],['Bande horizontale lisérée','ban',{cols:1,w:.13,b:.012,g:0},90],['Bande horizontale trois couleurs','ban',{cols:3,w:.15,b:0,g:0},90],['Écharpe','ban',{cols:1,w:.11,b:0,g:0},45],['Écharpe lisérée','ban',{cols:1,w:.11,b:.012,g:0},45],['Écharpe trois couleurs','ban',{cols:3,w:.15,b:0,g:0},45],
['Rayures','ray',{cols:[1],w:.08,g:.08,n:0}],['Rayures deux couleurs','ray',{cols:[1,2],w:.05,g:.03,n:0}],['Rayures trois couleurs','ray',{cols:[1,2,3],w:.04,g:.02,n:0}],['Rayures avec séparateur','sep',{w:.07,g:.07,sep:.006,n:0}],['Rayures et filet central','sep',{w:.06,g:.08,sep:.005,n:0,m0:1}],['Trois rayures','ray',{cols:[1],w:.05,g:.05,n:3}],['Rayures fines','ray',{cols:[1],w:.004,g:.03,n:0}],['Rayures à largeur variable','var',{e:.04,z:8,v:.9,mir:true}],
['Cerceaux','ray',{cols:[1],w:.07,g:.07,n:0},90],['Cerceaux fins','ray',{cols:[1],w:.012,g:.022,n:0},90],['Cerceaux larges','ray',{cols:[1],w:.12,g:.12,n:0},90],['Cerceaux deux couleurs','ray',{cols:[1,2],w:.045,g:.03,n:0},90],['Cerceaux avec séparateur','sep',{w:.07,g:.07,sep:.007,n:0},90],['Diagonales','ray',{cols:[1],w:.05,g:.05,n:0},45],
['Dégradé','deg',{d:-.42,f:.3,net:false}],['Dégradé vertical','deg',{d:-.26,f:.26,net:false},90],['Dégradé multicolore','dgm',{cols:[1,2,3],d:-.42,f:.34}],['Dégradé deux couleurs','dgm',{cols:[1,2],d:-.42,f:.34}],['Dégradé rond','dgr',{R:.32,q:.1,inv:0}],['Dégradé rond inversé','dgr',{R:.42,q:.2,inv:1}],['Rayures dégradées','dgb',{w:.08,g:.06,n:0,mir:true}],['Rayures dégradées d’un côté','dgb',{w:.1,g:.01,n:0,mir:false}],
['Damier','dam',{w:.09,h:.09}],['Zigzag vertical','zig',{l:.03,g:.05,e:.06,m:.05,n:0,alt:false}],['Zigzag horizontal','zig',{l:.03,g:.05,e:.06,m:.05,n:0,alt:false},90],['Vagues verticales','vag',{l:.03,g:.05,e:.12,m:.04,n:0,alt:false}],['Vagues horizontales','vag',{l:.03,g:.05,e:.12,m:.04,n:0,alt:false},90],['Chevron','che',{l:.10,g:.05,m:.05,n:1,alt:false}],['Chevrons','che',{l:.05,g:.05,m:.05,n:0,alt:false}],
['Croix','croix',{w:.10,h:2,b:0}],['Croix lisérée','croix',{w:.08,h:2,b:.014}],['Moitié','moi',{b:0}],['Quartiers','qua',{b:0}],['Soleil','soleil',{N:14,q:.5,alt:false}],
['Empiècement courbe','yoke',{m:-.05,b:0},0,.17],['Empiècement en V','yoke',{m:.09,b:0},0,.07],['Flancs courbes','flan',{w:.06,m:.04,q:.5,b:0}],['Bande courbe','arcb',{l:.07,g:.03,m:.05,z:1,alt:false}],['Arcs parallèles','arcb',{l:.02,g:.02,m:.05,z:5,alt:true}]];
addFam({forme:{n:'Formes de base',tag:'form',d:(g,c,p)=>D[p.f0]?.(g,c,p),v:Object.fromEntries(LST.map(([n,f0,p,a=0,y=0])=>[n,{f0,...p,_a:a,_y:y}]))},
libre:{n:'Dessin libre',tag:'form',d(g,c,p){if(!(p.pts?.length>1))return;for(const s of p.mir?[1,-1]:[1]){const P=p.pts.map(([x,y])=>[s*x,y]),f=q=>{const n=P.length;if(!p.rond||n<3){P.forEach((a,i)=>i?q.lineTo(...a):q.moveTo(...a));if(p.fill)q.closePath();return}const M=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2];if(p.fill){q.moveTo(...M(P[n-1],P[0]));P.forEach((a,i)=>q.quadraticCurveTo(...a,...M(a,P[(i+1)%n])));q.closePath()}else{q.moveTo(...P[0]);for(let i=1;i<n-1;i++)q.quadraticCurveTo(...P[i],...(i==n-2?P[n-1]:M(P[i],P[i+1])))}};if(p.b)S(g,c[2],(p.fill?0:p.l||.02)+2*p.b,f);p.fill?F(g,c[1],f):S(g,c[1],p.l||.02,f)}},v:{'Dessin':{fill:true,rond:false,mir:false,b:0,l:.02}}}});
