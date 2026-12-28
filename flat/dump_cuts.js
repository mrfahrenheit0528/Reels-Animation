// node dump_cuts.js > cuts.json : scene and line times for the sound mix
const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage();await p.goto('file://'+__dirname+'/anak.html');
console.log(JSON.stringify(await p.evaluate(()=>({end:END,pics:PICS,gmk:GMK,voice:CAP.map(c=>[c[0],c[1]]),cuts:CUT.map((c,i)=>({name:c[1].name,t:c[0],d:(CUT[i+1]?.[0]??END)-c[0],m:c[3],wipe:c[2]!='fade'}))}))));await b.close()})()
