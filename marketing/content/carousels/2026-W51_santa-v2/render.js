const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const go=async(ids,w,h)=>{const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+__dirname+'/santa-v2.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
for(const [id,o] of ids){await (await p.$('#'+id)).screenshot({path:__dirname+'/'+o});}};
await go([['s1','slide-1.png'],['s2','slide-2.png'],['s3','slide-3.png'],['s4','slide-4.png']],1080,1350);
const {execSync}=require('child_process');execSync('cd '+__dirname+' && for i in 1 2 3 4; do python3 -c "from PIL import Image;Image.open(\'slide-$i.png\').convert(\'RGB\').save(\'slide-$i.jpg\',quality=92)"; done');
await go([['t2','story-2.png'],['t3','story-3.png']],1080,1920);await b.close()})();
