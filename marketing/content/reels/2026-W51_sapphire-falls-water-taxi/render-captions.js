// renders one transparent 1080x1920 PNG per caption chunk: node render-captions.js caps.json outdir
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const caps=JSON.parse(fs.readFileSync(process.argv[2]));const out=process.argv[3];fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/captions.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
for(let i=0;i<caps.length;i++){await p.evaluate(([t,y])=>{document.getElementById('t').textContent=t;document.getElementById('c').style.top=y+'px'},[caps[i].text,caps[i].y]);
 await (await p.$('#f')).screenshot({path:`${out}/cap${String(i).padStart(2,'0')}.png`,omitBackground:true});}
await b.close()})();
