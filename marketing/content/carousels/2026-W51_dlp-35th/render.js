const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+__dirname+'/carousel.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
for(let i=1;i<=7;i++){await (await p.$('#c'+i)).screenshot({path:__dirname+'/slide-'+i+'.png'});}
await b.close();})();
