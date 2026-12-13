const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/stories-v3.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
for(const i of [4,5,8]){await (await p.$('#s'+i)).screenshot({path:__dirname+'/story-'+i+'-v2.png'});}
await b.close()})();
