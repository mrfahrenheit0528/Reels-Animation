// node render.js stills 1,6,10   |   node render.js part out.mp4 0/4   (frames split in 4, run in parallel)
const{chromium}=require('playwright'),{spawn}=require('child_process'),fs=require('fs');
(async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/'+(process.env.PAGE||'scene.html'));await p.evaluate(()=>Promise.all([document.fonts.load('800 70px P'),document.fonts.load('600 56px P')]));
const f=t=>p.evaluate(t=>{render(t);return c.toDataURL('image/jpeg',.95)},t).then(s=>Buffer.from(s.split(',')[1],'base64'));
const[m,a,w]=process.argv.slice(2);
if(m=='stills'){for(const t of a.split(','))fs.writeFileSync(`${w}/s_${t.padStart(5,'0')}.jpg`,await f(+t))}
else{const N=Math.round(await p.evaluate(()=>END)*30),[k,n]=w.split('/').map(Number),x=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','veryfast','-crf','17','-pix_fmt','yuv420p',a],{stdio:['pipe',1,2]}),done=new Promise(r=>x.on('close',r));
for(let i=Math.round(N*k/n);i<Math.round(N*(k+1)/n);i++)if(!x.stdin.write(await f(i/30)))await new Promise(r=>x.stdin.once('drain',r));x.stdin.end();await done}
await b.close()})()
