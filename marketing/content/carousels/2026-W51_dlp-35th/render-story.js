const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/story.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
await (await p.$('#st')).screenshot({path:__dirname+'/story-tue.png'});await b.close();})();
