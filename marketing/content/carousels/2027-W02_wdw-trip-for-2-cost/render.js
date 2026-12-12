const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
await p.goto('file://'+__dirname+'/cost.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const ids=['s1','s2','s3g','s3','s4','s5','s6'];for(let i=0;i<ids.length;i++){await (await p.$('#'+ids[i])).screenshot({path:__dirname+'/slide-'+(i+1)+'.png'});}
await b.close()})();
