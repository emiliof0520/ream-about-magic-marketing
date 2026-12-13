const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/paris.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
for(let i=1;i<=8;i++){await (await p.$('#s'+i)).screenshot({path:__dirname+'/slide-'+i+'.png'});}await b.close()})();
