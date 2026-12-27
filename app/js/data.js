// Base de logos : index léger, images regroupées en paquets chargés à la demande.
const unB64=s=>{if(Uint8Array.fromBase64)return Uint8Array.fromBase64(s);const t=atob(s),u=new Uint8Array(t.length);for(let i=0;i<u.length;i++)u[i]=t.charCodeAt(i);return u};
const base=new URL('../data/',import.meta.url);
export const DB={teams:[],leagues:[],brands:[],countries:[],byId:new Map(),ready:false};
export const SP={f:'foot',r:'rugby',b:'basket'},PS={foot:'f',rugby:'r',basket:'b'};
export const norm=s=>String(s).normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase().replace(/ß/g,'ss').replace(/ø/g,'o').replace(/ł/g,'l').replace(/[^a-z0-9]+/g,' ').trim();
const logo=(a)=>{const l={pack:a[0],i:a[1],w:a[2],h:a[3],label:a[4],cols:(a[5].match(/.{6}/g)||[]).map(c=>'#'+c),id:a[6],full:!!a[7]};DB.byId.set(l.id,l);return l};
export async function loadIndex(){
 const r=await fetch(new URL('index.json',base));if(!r.ok)throw Error('index '+r.status);const J=await r.json();
 DB.packs=J.packs;DB.countries=J.countries.map(([slug,name,cont])=>({slug,name,cont}));
 DB.teams=J.teams.map(([name,sport,c,k,L],i)=>({i,name,sport,country:DB.countries[c],kind:k,logos:L.map(logo),key:norm(name)}));
 DB.leagues=J.leagues.map(([sport,name,c,T,y],i)=>({i,sport,name,country:DB.countries[c],teams:T.map(t=>DB.teams[t]),season:y}));
 for(const l of DB.leagues)for(const t of l.teams)(t.leagues||=[]).push(l);
 DB.brands=J.brands.map(([name,k,sports,cat,L])=>({name,maker:k=='m',sports,cat,logos:L.map(logo),key:norm(name)}));
 // homonymes sans rapport avec le sport (loteries, assurance)
 for(const[n,x]of[['Lotto',[0,4,8,9]],['Admiral',[0]]]){const b=DB.brands.find(b=>b.name==n&&b.maker);if(b)b.logos=b.logos.filter((l,i)=>!x.includes(i))}
 DB.ready=true}
const mem=new Map();
function getPack(n){let p=mem.get(n);if(p){mem.delete(n);mem.set(n,p);return p}
 p=fetch(new URL(DB.packs[n].replace('.bin','.json'),base)).then(r=>{if(!r.ok)throw Error('paquet '+r.status);return r.json()});
 p.catch(()=>mem.delete(n));mem.set(n,p);if(mem.size>16)mem.delete(mem.keys().next().value);return p}
const urls=new Map();
export async function logoURL(id){if(urls.has(id))return urls.get(id);const l=DB.byId.get(id);if(!l)throw Error('logo inconnu');const p=await getPack(l.pack),u=URL.createObjectURL(new Blob([unB64(p[l.i])],{type:'image/webp'}));if(urls.has(id)){URL.revokeObjectURL(u);return urls.get(id)}urls.set(id,u);return u}
// images prêtes à peindre
const imgs=new Map(),wait=new Map();export const onImage=new Set();
const loadImg=u=>new Promise((ok,ko)=>{const i=new Image;i.onload=()=>ok(i);i.onerror=()=>ko(Error('image'));i.src=u});
export function image(src,uploads){if(imgs.has(src))return Promise.resolve(imgs.get(src));if(wait.has(src))return wait.get(src);
 const p=(src.startsWith('u:')?loadImg(uploads?.[src.slice(2)]||''):logoURL(src).then(loadImg)).then(i=>{imgs.set(src,i);wait.delete(src);for(const f of onImage)f(src);return i});p.catch(()=>wait.delete(src));wait.set(src,p);return p}
export const assetsFor=kit=>it=>{const i=imgs.get(it.src);if(!i&&it.src)image(it.src,kit().up).catch(()=>{});return i||null};
export const preload=kit=>Promise.all([...kit.items,...(kit.layers||[])].filter(i=>i.src).map(i=>image(i.src,kit.up).catch(()=>null)));
// recherche
export function search(list,q,f=()=>true,max=400){const n=norm(q).split(' ').filter(Boolean),R=[];for(const t of list){if(!f(t))continue;const k=t._k||=' '+t.key+' '+norm(t.country?.name||t.cat||'');let s=0;for(const w of n){const a=k.indexOf(' '+w);if(a==0)s+=4;else if(a>0)s+=a<t.key.length+1?3:1;else if(k.includes(w))s+=.5;else{s=-1;break}}if(s<0)continue;if(n.length&&t.key==n.join(' '))s+=6;R.push([s+Math.min(.9,(t.leagues?.length||0)*.3+(t.logos.length>1?.2:0)),t])}R.sort((a,b)=>b[0]-a[0]);return R.slice(0,max).map(r=>r[1])}
