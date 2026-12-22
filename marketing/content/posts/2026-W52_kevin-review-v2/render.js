const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:1350}});
await p.goto('file://'+__dirname+'/review.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await (await p.$('#ig')).screenshot({path:__dirname+'/ig.png'});await (await p.$('#fb')).screenshot({path:__dirname+'/fb.png'});await b.close()})();
