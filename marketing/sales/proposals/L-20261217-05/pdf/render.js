const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:816,height:1056}});
await p.goto('file://'+__dirname+'/plan.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const over=await p.evaluate(()=>[...document.querySelectorAll('.pg')].map((pg,i)=>{const pr=pg.getBoundingClientRect();const f=pg.querySelector('.foot');const fr=f?f.getBoundingClientRect().top:pr.bottom;return [...pg.querySelectorAll('.card,table,.tl,.polaroid,p')].filter(e=>!e.closest('.foot')&&e.getBoundingClientRect().bottom>fr-4).map(e=>i+1+':'+(e.className||e.tagName))}).flat());
console.log('overlap',over);
const n=await p.evaluate(()=>document.querySelectorAll('.pg').length);
for(let i=0;i<n;i++){await (await p.$$('.pg'))[i].screenshot({path:`prev-${i+1}.png`});}
await p.pdf({path:'Ismael-2027-Magic-Plan.pdf',width:'8.5in',height:'11in',printBackground:true,preferCSSPageSize:true});await b.close()})();
