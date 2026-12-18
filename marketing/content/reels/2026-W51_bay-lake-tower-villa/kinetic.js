// node kinetic.js blocks.json outdir -> one transparent PNG per word (only that word drawn, in its final block position)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const B=JSON.parse(fs.readFileSync(process.argv[2]));const out=process.argv[3];fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/kinetic.html');await p.evaluate(()=>document.fonts.ready);
const meta=[];
for(let bi=0;bi<B.length;bi++){const blk=B[bi];
 await p.evaluate(blk=>{const el=document.getElementById('b');el.style.top=(blk.top||430)+'px';el.innerHTML=blk.lines.map(l=>'<span class="l">'+l.map(w=>`<span class="w ${w.r}">${w.w}</span>`).join('')+'</span>').join('');},blk);
 await p.evaluate(()=>document.fonts.ready);
 const n=blk.lines.flat().length;
 for(let k=0;k<n;k++){await p.evaluate(k=>{document.querySelectorAll('.w').forEach((e,i)=>e.classList.toggle('hide',i!==k))},k);
  const f=`${out}/b${bi}_${k}.png`;await (await p.$('#f')).screenshot({path:f,omitBackground:true});
  meta.push({f,t:blk.lines.flat()[k].t,end:blk.end});}
 const wmax=await p.evaluate(()=>Math.max(...[...document.querySelectorAll('.l')].map(l=>l.scrollWidth)));if(wmax>920)console.log('WIDE',bi,wmax);}
fs.writeFileSync(out+'/meta.json',JSON.stringify(meta));await b.close()})();
