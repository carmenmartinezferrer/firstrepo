const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/anim.html');await p.evaluate(()=>document.fonts.load('30px Q').then(()=>document.fonts.load('30px S')));
await p.evaluate(()=>document.fonts.ready);
const names={1:'1-christmas-went-to-tech',2:'2-boxing-day-went-quiet',3:'3-kering-valentino',4:'4-meta-glasses-banned',5:'5-update-louis-vuitton'};
for(const n of [1,2,3,4,5]){fs.mkdirSync('f'+n,{recursive:true});
 for(let i=0;i<210;i++){const d=await p.evaluate(([n,t])=>window.draw(n,t),[n,i/30]);fs.writeFileSync(`f${n}/${String(i).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'));}
 execSync(`ffmpeg -y -loglevel error -framerate 30 -i f${n}/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 16 ${names[n]}.mp4`);
 fs.copyFileSync(`f${n}/0209.jpg`,`final-${n}.jpg`);}
await b.close()})();
