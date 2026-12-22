const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/slides.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await (await p.$('#s0')).screenshot({path:__dirname+'/frost.png'});
const fs=require('fs');if(!fs.existsSync(__dirname+'/mix2.png'))return b.close();
for(const i of [1,2,3]) await (await p.$('#s'+i)).screenshot({path:__dirname+'/slide-'+i+'.png'});await b.close()})();
