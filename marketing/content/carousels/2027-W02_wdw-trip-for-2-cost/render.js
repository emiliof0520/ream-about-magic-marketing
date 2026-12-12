const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
await p.goto('file://'+__dirname+'/cost.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
for(const i of [1,2,3,4,5,6]){await (await p.$('#s'+i)).screenshot({path:__dirname+'/slide-'+i+'.png'});}
await b.close()})();
