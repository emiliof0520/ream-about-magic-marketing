const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/overlays.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await (await p.$('#hook')).screenshot({path:__dirname+'/hook.png',omitBackground:true});
await (await p.$('#end')).screenshot({path:__dirname+'/endcard.png'});await b.close()})();
