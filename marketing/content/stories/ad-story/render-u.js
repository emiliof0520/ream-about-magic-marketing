const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/story-universal.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);
await (await p.$('#ad')).screenshot({path:__dirname+'/ad-story-universal.png'});await b.close();})();
