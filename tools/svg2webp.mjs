// node svg2webp.mjs liste.json : [{in,out}] -> webp 320px détouré + couleurs dominantes
import {createRequire} from 'module'; const require=createRequire(new URL('../node/',import.meta.url)); const {Resvg}=require('@resvg/resvg-js'); const sharp=require('sharp'); import fs from 'fs'; import path from 'path';
const [,,file,outj]=process.argv; const L=JSON.parse(fs.readFileSync(file)); const R={}; const done=new Set(); if(fs.existsSync(outj)) for(const l of fs.readFileSync(outj,'utf8').split('\n')) if(l) done.add(JSON.parse(l)[0]); const cur=outj+'.cur'; if(fs.existsSync(cur)){ const b=fs.readFileSync(cur,'utf8'); if(b&&!done.has(b)){ fs.appendFileSync(outj,JSON.stringify([b,null])+'\n'); done.add(b);} } let ko=0; const S=256; sharp.concurrency(1);
for(const {in:i,out:o,mono} of L){ if(done.has(o)) continue; fs.writeFileSync(cur,o); try{ if(!fs.existsSync(i)) throw 'absent';
  let b=fs.readFileSync(i); if(i.toLowerCase().endsWith('.svg')){ const r=new Resvg(b,{fitTo:{mode:'width',value:512},font:{loadSystemFonts:false}}); const w=r.width,h=r.height; b=(h>w*1.05?new Resvg(b,{fitTo:{mode:'height',value:512},font:{loadSystemFonts:false}}):r).render().asPng(); }
  let im=sharp(b,{limitInputPixels:false}).ensureAlpha(); 
  try{ im=sharp(await im.trim({threshold:4}).png().toBuffer()); }catch(e){ im=sharp(b).ensureAlpha(); }
  im=im.resize(S,S,{fit:'inside',withoutEnlargement:true}); const {data,info}=await im.clone().raw().toBuffer({resolveWithObject:true});
  const H={}; let n=0,op=0; for(let k=0;k<data.length;k+=4){ if(data[k+3]<200) continue; op++; const key=(data[k]>>5<<10)|(data[k+1]>>5<<5)|(data[k+2]>>5); const h=H[key]||(H[key]=[0,0,0,0]); h[0]++;h[1]+=data[k];h[2]+=data[k+1];h[3]+=data[k+2]; }
  if(!op) throw 'vide';
  let c=Object.values(H).map(h=>[h[0]/op,h[1]/h[0],h[2]/h[0],h[3]/h[0]]).sort((a,b)=>b[0]-a[0]); const pal=[]; for(const x of c){ const p=pal.find(p=>Math.hypot(p[1]-x[1],p[2]-x[2],p[3]-x[3])<70); if(p) p[0]+=x[0]; else pal.push([...x]); }
  pal.sort((a,b)=>b[0]-a[0]); const hex=p=>[1,2,3].map(k=>Math.round(p[k]).toString(16).padStart(2,'0')).join('');
  fs.mkdirSync(path.dirname(o),{recursive:true}); await im.webp({quality:76,alphaQuality:80,effort:4}).toFile(o);
  fs.appendFileSync(outj,JSON.stringify([o,{w:info.width,h:info.height,op:+(op/(info.width*info.height)).toFixed(2),c:pal.filter(p=>p[0]>.045).slice(0,4).map(hex),s:fs.statSync(o).size}])+'\n'); }catch(e){ ko++; fs.appendFileSync(outj,JSON.stringify([o,null])+'\n'); if(ko<4) console.log('KO',i,String(e).slice(0,80)); } }
fs.writeFileSync(cur,''); console.log('FINI',ko);
