const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/overlays.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
for(let i=1;i<=11;i++){await (await p.$('#o'+i)).screenshot({path:__dirname+'/ov'+i+'.png',omitBackground:true});}
await b.close()})();
