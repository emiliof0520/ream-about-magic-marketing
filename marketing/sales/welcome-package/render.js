// node render.js -> base.pdf, fields.json, page PNGs (preview)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:816,height:1056}});
await p.goto('file://'+__dirname+'/welcome.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
const F=await p.evaluate(()=>{const out=[];const pages=[...document.querySelectorAll('.pg')];
 pages.forEach((pg,pi)=>{const pr=pg.getBoundingClientRect();
  pg.querySelectorAll('[data-f],[data-c]').forEach(e=>{const r=e.getBoundingClientRect();
   out.push({page:pi,name:e.dataset.f||e.dataset.c,kind:e.dataset.f?'text':'check',multi:!!e.dataset.multi,light:!!e.dataset.light,x:r.left-pr.left,y:r.top-pr.top,w:r.width,h:r.height});});
  const over=[...pg.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect();return r.bottom>pr.bottom+1&&!e.closest('.cover')});
  if(over.length)console.log('OVERFLOW page',pi+1,over.slice(0,3).map(e=>e.className||e.tagName));});
 return out;});
fs.writeFileSync('fields.json',JSON.stringify(F,null,1));
const n=await p.evaluate(()=>document.querySelectorAll('.pg').length);
for(let i=0;i<n;i++){await (await p.$$('.pg'))[i].screenshot({path:`prev-${i+1}.png`});}
await p.pdf({path:'base.pdf',width:'8.5in',height:'11in',printBackground:true,preferCSSPageSize:true});
await b.close();console.log('fields',F.length)})();
