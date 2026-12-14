const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/xmas.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
for(const id of ['post','story']){const e=await p.$('#'+id);await e.scrollIntoViewIfNeeded();await e.screenshot({path:`${__dirname}/${id}.png`});}await b.close()})();
