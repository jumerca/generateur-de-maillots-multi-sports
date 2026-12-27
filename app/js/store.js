// Sauvegarde : base privée de l'artefact quand elle existe, sinon le navigateur.
import {clone} from './kit.js';
const K='atelier-kits',D='atelier-brouillon';let db=null;const wait=(p,ms)=>Promise.race([p,new Promise(r=>setTimeout(()=>r(null),ms))]);
const local=()=>{try{return JSON.parse(localStorage.getItem(K))||{}}catch{return{}}},put=o=>{try{localStorage.setItem(K,JSON.stringify(o));return true}catch{return false}};
export const dbReady=(async()=>{try{db=await(window.claude?.use?.('db')??null)}catch{db=null}return db})();
export async function list(){const o=local();if(!db)await wait(dbReady,2500);if(db)try{const s=await wait(db.collection('kits').get(),10000);for(const d of s?.docs||[]){const v=d.data();if(v?.kit&&(!o[d.id]||(v.t||0)>=(o[d.id].t||0)))o[d.id]={t:v.t,kit:JSON.parse(v.kit)}}}catch{}return Object.entries(o).map(([id,v])=>({id,...v})).sort((a,b)=>b.t-a.t)}
export async function save(kit){const o=local(),t=Date.now();o[kit.id]={t,kit:clone(kit)};let ok=put(o);if(db)try{await db.doc('kits/'+kit.id).set({t,name:kit.name,kit:JSON.stringify(kit)});ok=true}catch{}return ok}
export async function remove(id){const o=local();delete o[id];put(o);if(db)try{await db.doc('kits/'+id).delete()}catch{}}
export const draft={get(){try{return JSON.parse(localStorage.getItem(D))}catch{return null}},set(s){try{localStorage.setItem(D,JSON.stringify(s))}catch{}}};
// ---------- fichiers ----------
const dl=(async()=>{try{return await(window.claude?.use?.('downloads')??null)}catch{return null}})();
export async function saveFile(name,blob){const d=await wait(dl,window.claude?20000:10);if(d){try{await d.save({filename:name,data:blob});return'ok'}catch(e){return/declin|cancel|abort|denied/i.test(String(e?.code||e?.message||e))?'refus':'echec'}}
 const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(a.href),6e4);return'ok'}
