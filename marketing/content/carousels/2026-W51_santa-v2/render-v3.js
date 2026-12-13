const {chromium}=require('playwright');const {execSync}=require('child_process');(async()=>{const b=await chromium.launch();
const go=async(ids,w,h)=>{const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+__dirname+'/santa-v3.html');await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
for(const [id,o] of ids){await (await p.$('#'+id)).screenshot({path:__dirname+'/'+o+'.png'});execSync(`cd ${__dirname} && python3 -c "from PIL import Image;Image.open('${o}.png').convert('RGB').save('${o}.jpg',quality=92)" && rm ${o}.png`);}};
await go([['s1','slide-1-v3'],['s2','slide-2-v3'],['s3','slide-3-v3'],['s4','slide-4-v3']],1080,1350);
await go([['t2','story-2-v3'],['t3','story-3-v3']],1080,1920);await b.close()})();
