const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:5400,height:1350}});
await p.goto('file://'+__dirname+'/pano.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>{const t=document.getElementById('t'),ii=document.getElementById('ii');let n=22;ii.textContent='i'.repeat(n);while(t.getBoundingClientRect().right>4230&&n>5){n--;ii.textContent='i'.repeat(n)}while(t.getBoundingClientRect().right<4050){n++;ii.textContent='i'.repeat(n)}});
await p.waitForTimeout(300);console.log(await p.evaluate(()=>document.getElementById('ii').textContent.length));
await (await p.$('#p')).screenshot({path:__dirname+'/pano.png'});await b.close()})();
