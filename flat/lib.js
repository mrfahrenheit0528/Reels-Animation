
let g=c.getContext('2d');const W=1080,H=1920,TAU=Math.PI*2;
const cl=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),mix=(a,b,k)=>a+(b-a)*k;
const E=(t,a,b)=>{let k=cl((t-a)/(b-a));return k*k*(3-2*k)};
const back=k=>{k=cl(k)-1;return 1+2.7*k*k*k+1.7*k*k};
const rnd=i=>{let x=Math.sin(i*127.1+3.7)*43758.5;return x-Math.floor(x)};
const F=s=>g.fillStyle=s;
function R(x,y,w,h,r,f){F(f);g.beginPath();g.roundRect(x,y,w,h,r);g.fill()}
function O(x,y,a,b,f,rot=0){F(f);g.beginPath();g.ellipse(x,y,a,b,rot,0,TAU);g.fill()}
function P(p,f){F(f);g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.closePath();g.fill()}
function S(d,f){F(f);g.fill(new Path2D(d))}
function L(p,w,f,cap='round'){g.strokeStyle=f;g.lineWidth=w;g.lineCap=cap;g.lineJoin='round';g.beginPath();p.forEach((q,i)=>i?g.lineTo(...q):g.moveTo(...q));g.stroke()}
function D(d,w,f){g.strokeStyle=f;g.lineWidth=w;g.lineCap='round';g.lineJoin='round';g.stroke(new Path2D(d))}
function at(x,y,s,fn,sx=1,r=0){g.save();g.translate(x,y);g.rotate(r);g.scale(s*sx,s);fn();g.restore()}
function glow(x,y,r,col,a){let q=g.createRadialGradient(x,y,0,x,y,r);q.addColorStop(0,`rgba(${col},${a})`);q.addColorStop(1,`rgba(${col},0)`);F(q);g.fillRect(x-r,y-r,2*r,2*r)}
function ik(a,b,l1,l2,s){let dx=b[0]-a[0],dy=b[1]-a[1],d=cl(Math.hypot(dx,dy),1,l1+l2-.5),A=Math.atan2(dy,dx),B=Math.acos(cl((l1*l1+d*d-l2*l2)/(2*l1*d),-1,1))*s;
 return[[a[0]+Math.cos(A+B)*l1,a[1]+Math.sin(A+B)*l1],[a[0]+Math.cos(A)*d,a[1]+Math.sin(A)*d]]}
function guitar(x,y,r,s=1){at(x,y,s,()=>{R(-15,-330,30,250,6,'#5a3322');for(let i=0;i<7;i++)R(-15,-310+i*32,30,4,0,'#c9a26b');R(-23,-385,46,66,10,'#3d2218');
 for(let i=0;i<3;i++){O(-29,-372+i*20,6,5,'#e9d9b8');O(29,-372+i*20,6,5,'#e9d9b8')}
 S('M0-105C-70-110-88-60-62-18C-110 15-112 118 0 122C112 118 110 15 62-18C88-60 70-110 0-105Z','#d98b3f');
 S('M0-105C70-110 88-60 62-18C110 15 112 118 0 122C60 100 70 30 34-15C55-55 40-100 0-105Z','#bd7030');
 O(0,-20,29,29,'#5a3322');O(0,-20,21,21,'#2c1812');R(-34,58,68,13,5,'#3d2218');for(let i=-2;i<3;i++)L([[i*5,-325],[i*6,62]],1.6,'#f4e7cc')},1,r)}
/* ink(): draws a part, then puts one clean dark outline around its silhouette */
const mk=()=>{let k=document.createElement('canvas');k.width=W;k.height=H;return k.getContext('2d')},T1=mk(),T2=mk();let BOX=[0,0,W,H];
function setBox(p=[-420,-1080,420,70]){let m=g.getTransform(),X=[],Y=[];for(const[x,y]of[[p[0],p[1]],[p[2],p[1]],[p[0],p[3]],[p[2],p[3]]]){X.push(m.a*x+m.c*y+m.e);Y.push(m.b*x+m.d*y+m.f)}
 let x=cl(Math.floor(Math.min(...X)),0,W-1),y=cl(Math.floor(Math.min(...Y)),0,H-1);BOX=[x,y,Math.max(1,cl(Math.ceil(Math.max(...X)),0,W)-x),Math.max(1,cl(Math.ceil(Math.max(...Y)),0,H)-y)]}
function ink(fn,w=11){let m=g.getTransform(),o=g,[x,y,a,b]=BOX,q=w*Math.hypot(m.a,m.b);T1.setTransform(1,0,0,1,0,0);T1.clearRect(x-4,y-4,a+8,b+8);T1.setTransform(m);g=T1;fn();g=o;
 T2.globalCompositeOperation='copy';T2.save();T2.beginPath();T2.rect(x,y,a,b);T2.clip();T2.drawImage(T1.canvas,x,y,a,b,x,y,a,b);T2.globalCompositeOperation='source-in';T2.fillStyle='#1b1220';T2.fillRect(x,y,a,b);T2.restore();
 g.save();g.setTransform(1,0,0,1,0,0);for(let i=0;i<12;i++)g.drawImage(T2.canvas,x,y,a,b,x+Math.round(Math.cos(i*TAU/12)*q),y+Math.round(Math.sin(i*TAU/12)*q),a,b);g.drawImage(T1.canvas,x,y,a,b,x,y,a,b);g.restore()}
/* flat character. local units: feet y=0, head centre about y=-745 */
function man(o){at(o.x,o.y,o.s||1,()=>{setBox();
 const t=o.t,sk=o.skin||'#c98a5e',sd=o.skin2||'#ad7049',br=Math.sin(t*2.2)*4,hip=o.hip??-330,sh=hip-258+br;
 const legs=(sx,ft,col)=>{let a=[sx,hip],[k,f]=ik(a,ft,...(o.walk==null&&!o.feet?[156,156]:[172,172]),-1);ink(()=>{L([a,k,f],50,col);O(f[0]+18,f[1]-10,46,24,o.shoe||'#e9ddc8');R(f[0]-28,f[1]-6,92,12,6,'#fff6e2')})};
 if(!o.noLegs){if(o.walk!=null){let q=o.walk,ft=p=>[Math.sin(p)*92,-20-Math.max(0,Math.cos(p))*46];legs(-8,ft(q+Math.PI),o.pants2);legs(8,ft(q),o.pants)}
  else if(o.feet){legs(-12,o.feet[0],o.pants2);legs(12,o.feet[1],o.pants)}else{legs(-38,[-52,-20],o.pants2);legs(38,[42,-20],o.pants)}}
 if(o.skirt)ink(()=>S(`M-84 ${hip-14}L84 ${hip-14}L138 -96Q0 -70-138 -96Z`,o.skirt));
 const arm=(sx,h,b,c1)=>{let a=[sx,sh+42],[e,w]=ik(a,h,140,135,b);ink(()=>{L([e,w],32,sk);O(w[0],w[1],27,27,sk);L([a,e],50,c1);L([e,[mix(e[0],w[0],.22),mix(e[1],w[1],.22)]],46,c1)})};
 const hx=o.hx||0,hy=sh-145+(o.nod||0);
 const head=fn=>ink(()=>at(hx,hy-24,1.2,fn,1,o.tilt||0));
 if(o.hair=='long')head(()=>S('M-122-40C-130 60-150 150-138 238C-60 268 70 268 138 236C150 150 130 60 122-40Z',o.hc2));
 if(o.behind)ink(()=>o.behind(sh));
 if(o.armL&&o.lback)arm(-84,o.armL,o.bl||1,o.sl2||o.shirt2);
 ink(()=>{
 S(`M-108 ${sh+34}C-104 ${sh-2}-60 ${sh-8}-34 ${sh-12}L34 ${sh-12}C60 ${sh-8} 104 ${sh-2} 108 ${sh+34}L92 ${hip+30}Q0 ${hip+52}-92 ${hip+30}Z`,o.shirt);
 S(`M40 ${sh-10}C72 ${sh-6} 104 ${sh-2} 108 ${sh+34}L92 ${hip+30}Q60 ${hip+42} 34 ${hip+42}C66 ${hip-60} 62 ${sh+80} 40 ${sh-10}Z`,o.shirt2);
 if(o.vest){S(`M-108 ${sh+34}C-104 ${sh-2}-60 ${sh-8}-38 ${sh-12}L-22 ${hip+44}Q-60 ${hip+42}-92 ${hip+30}Z`,o.vest);S(`M108 ${sh+34}C104 ${sh-2} 60 ${sh-8} 38 ${sh-12}L22 ${hip+44}Q60 ${hip+42} 92 ${hip+30}Z`,o.vest2)}
 if(o.collar){P([[-40,sh-14],[0,sh+30],[-52,sh+44]],o.collar);P([[40,sh-14],[0,sh+30],[52,sh+44]],o.collar);for(let i=0;i<4;i++)O(0,sh+70+i*48,5,5,o.collar)}
 S(`M-32 ${sh-60}L32 ${sh-60}L34 ${sh-8}Q0 ${sh+26}-34 ${sh-8}Z`,sd);
 });
 head(()=>{const l=o.look||0,ld=o.lookY||0;
  O(-108,12,24,32,sd);O(108,12,24,32,sd);
  S('M-108-30C-108-130 108-130 108-30C112 60 74 122 0 124C-74 122-112 60-108-30Z',sk);
  g.save();g.beginPath();g.moveTo(58,-140);g.bezierCurveTo(104,-20,78,80,10,126);g.lineTo(140,130);g.lineTo(140,-140);g.fillStyle=sd;g.globalAlpha=.42;g.clip();g.fill(new Path2D('M-108-30C-108-130 108-130 108-30C112 60 74 122 0 124C-74 122-112 60-108-30Z'));g.restore();
  O(-66+l*8,44,20,12,'rgba(226,96,80,.32)');O(66+l*8,44,20,12,'rgba(226,96,80,.32)');
  let bl=o.eyes=='shut'||((t*.31+(o.seed||0))%1)>.965;
  for(const q of[-1,1]){let ex=q*42+l*14,ey=4+ld*6;
   if(bl)D(`M${ex-17} ${ey}q17 ${o.eyes=='shut'?13:7} 34 0`,7,'#2a1a1c');
   else{O(ex,ey,18,o.eyes=='sad'?17:21,'#fffaf0');O(ex+l*7,ey+ld*7,11,13,'#2a1a1c');O(ex+l*7+4,ey+ld*7-5,4,4,'#fff');if(o.eyes=='sad')D(`M${ex-19} ${ey-13}q19-9 38 0`,7,sd)}
   let b=o.brow||0;D(`M${ex-23} ${ey-37+(q<0?b:-b)}Q${ex} ${ey-48} ${ex+23} ${ey-37+(q<0?-b:b)}`,9,o.hc)}
  D(`M${l*18-4} 20q${12+l*6} 24-7 30`,7,sd);
  if(o.lines){D('M-82 34q10 12 6 24M82 34q-10 12-6 24M-34-76q34-9 68 0',4,sd)}
  let m=o.mouth||'smile',mx=l*14;
  if(o.stache)S(`M${mx-46} 78Q${mx-20} 52 ${mx} 62Q${mx+20} 52 ${mx+46} 78Q${mx} 72 ${mx-46} 78Z`,o.hc);
  if(m=='sing'){let op=10+Math.abs(Math.sin(t*7.3)*Math.sin(t*3.1+.6))*19;O(mx,86,22,op,'#6b1f2a');O(mx,86+op*.5,13,op*.38,'#e06a6a')}
  else if(m=='smile')D(`M${mx-25} 80q25 21 50 0`,8,'#6b1f2a');else if(m=='sad')D(`M${mx-21} 93q21-17 42 0`,8,'#6b1f2a');else D(`M${mx-17} 86h34`,8,'#6b1f2a');
  // hair
  if(o.hair=='long'){S('M0-138C-120-142-146-50-134 70C-128 118-122 150-126 190C-96 178-88 120-94 60C-98 10-78-46-8-72C74-46 98 10 94 60C88 120 96 178 126 190C122 150 128 118 134 70C146-50 120-142 0-138Z',o.hc);D('M-8-74C-60-100-104-60-114 30M8-90C70-96 106-50 114 40',5,o.hc3||'#4a3038')}
  if(o.hair=='bun'){O(0,-150,50,40,o.hc);S('M-120 30C-138-80-96-146 0-146C96-146 138-80 120 30C108 0 104-40 70-66C40-88 10-94-10-104C-30-80-90-60-102-20C-108 0-112 14-120 30Z',o.hc)}
  if(o.phones){D('M-118 0C-124-190 124-190 118 0',18,'#2b2030');R(-140,-26,38,76,16,'#e2603a');R(102,-26,38,76,16,'#e2603a')}
  if(o.hair=='short')S('M-116 6C-130-90-90-150-6-148C96-150 130-84 116 4C104-10 100-34 92-56C52-44-10-52-46-82C-60-58-92-44-100-24C-106-14-110-4-116 6Z',o.hc);
  if(o.hat){O(0,-88,180,29,'#2b1c1c');S('M-108-92C-104-190-78-206 0-200C78-206 104-190 108-92Q0-72-108-92Z','#3d2a28');S('M-109-116Q0-94 109-116L108-90Q0-70-108-90Z','#b8502f')}
  if(o.shades){D('M-104 0L-70 2M104 0L70 2',8,'#17111b');for(const q of[-1,1]){S(`M${q*42+l*10-38} -20h76q6 0 5 10q-4 44-42 44q-40 0-43-44q-1-10 4-10Z`,'#17111b');D(`M${q*42+l*10-22} -6l14 22`,6,'rgba(255,255,255,.3)')}D(`M${l*10-10} -8h20`,8,'#17111b')}
  if(o.cap)capArt(o.cap,o.cap2);
  if(o.headx)o.headx(l);
  if(o.tear!=null)for(const q of[-1,1]){let k=o.tear-(q>0?.35:0);if(k>0){let u=k%1.5;O(q*46+l*14,24+u*58,7,11,`rgba(150,215,245,${cl(1.8-u*1.3)})`)}}
 });
 if(o.front)ink(()=>o.front(sh));
 if(o.armL&&!o.lback)arm(-84,o.armL,o.bl||1,o.sl2||o.shirt2);
 if(o.armR)arm(84,o.armR,o.br||-1,o.sl||o.shirt);
 if(o.over)ink(()=>o.over(sh));
},o.flip?-1:1)}
function capArt(a='#c8322f',b='#96211f'){S('M-119-48C-120-188-62-214 0-214C62-214 120-188 119-48Q0-92-119-48Z',a);S('M40-210C90-196 120-150 119-48Q90-62 66-68C78-120 70-180 40-210Z',b);D('M0-212Q-10-150 0-84',4,b);O(0,-214,13,8,b);O(0,-140,34,30,'#fff6e2');S('M0-164l7 15 17 2-12 12 3 16-15-8-15 8 3-16-12-12 17-2Z','#ffc23f');S('M-112-70Q0-116 112-70Q158-34 132-22Q0-66-132-22Q-158-34-112-70Z',b);D('M-120-32Q0-76 120-32',4,a)}
const LONG={hair:'long',hc:'#241619',hc2:'#180e11'};
const DAD={hair:'short',hc:'#7d7672',stache:1,lines:1,skin:'#b97a52',skin2:'#9b6140',shirt:'#f1e4c8',shirt2:'#d8c5a0',collar:'#fff6e2',pants:'#6a5346',pants2:'#533f35'};
const cam=(x,y,z,fn)=>{g.save();g.translate(W/2,H/2);g.scale(z,z);g.translate(-x,-y);fn();g.restore()};
/* ---------- scenes ---------- */
function stage(t){cam(540,mix(960,900,E(t,0,5.5)),mix(1.0,1.16,E(t,0,5.5)),()=>{
 F('#2a1436');g.fillRect(-200,-200,1500,2400);
 for(let i=0;i<9;i++){P([[-160+i*160,-200],[-80+i*160,-200],[-80+i*160+Math.sin(t+i)*5,1400],[-160+i*160+Math.sin(t+i)*5,1400]],'#371a45')}
 O(540,620,430,430,'#4a2056');O(540,620,330,330,'#64285f');
 for(let i=0;i<14;i++){let a=i/14*TAU;O(540+Math.cos(a)*382,620+Math.sin(a)*382,15,15,(Math.floor(t*3)+i)%2?'#ffd56b':'#c26a4a')}
 F('#7a3a35');g.fillRect(-200,1345,1500,900);F('#5d2a2d');g.fillRect(-200,1345,1500,22);for(let i=0;i<6;i++)F('#6b3231'),g.fillRect(-200,1420+i*62,1500,5);
 for(const[a,b,w]of[[60,300,.05],[1020,780,-.05]]){g.save();g.globalAlpha=.14;let sx=Math.sin(t*.8+a)*40;P([[a-20,-200],[a+20,-200],[mix(a,540,1)+230+sx,1420],[mix(a,540,1)-230+sx,1420]],'#ffe9a8');g.restore()}
 O(540,1425,320,48,'#a35a42');
 man({...LONG,t,x:540,y:1425,s:1.02,hat:1,shirt:'#e8d9bd',shirt2:'#cbb893',vest:'#8d3f2d',vest2:'#713022',pants:'#35507a',pants2:'#28406a',stache:1,mouth:'sing',eyes:Math.sin(t*1.3)>.5?'shut':'',tilt:Math.sin(t*1.6)*.045,hx:Math.sin(t*1.6)*8,seed:.2,
  front:sh=>guitar(-4,-392,1.12,1.05),armL:[42+Math.sin(t*9)*9,-392+Math.sin(t*9)*26],bl:1,armR:[222+Math.sin(t*2)*8,-498],br:1});
 L([[330,1440],[330,900],[455,772]],11,'#171019');O(330,1442,82,16,'#171019');O(463,764,29,23,'#b9b4bd',-.7);O(456,770,22,18,'#7d7884',-.7);
 for(let i=0;i<5;i++){let k=(t*.22+rnd(i))%1,x=(i%2?860:200)+Math.sin(t*2+i)*30+rnd(i+9)*60;g.globalAlpha=Math.sin(k*Math.PI);O(x,1100-k*700,20,15,'#ffd56b',-.4);L([[x+17,1096-k*700],[x+17,1030-k*700],[x+42,1046-k*700]],7,'#ffd56b');g.globalAlpha=1}
 });
 for(let i=0;i<9;i++){let x=i*140-20,y=1800+(i%2)*44+Math.sin(t*2.4+i*1.7)*11;O(x,y,62,72,'#160a1e');R(x-98,y+58,196,300,80,'#160a1e');if(i%3==1)L([[x+80,y+130],[x+100+Math.sin(t*2.4+i)*16,y-110]],36,'#160a1e')}
}
function title(t){F('#e2603a');g.fillRect(0,0,W,H);
 g.save();g.translate(540,800);g.rotate(t*.12);for(let i=0;i<16;i++){g.rotate(TAU/16);P([[0,0],[-150,-1700],[150,-1700]],i%2?'#ea7443':'#e2603a')}g.restore();
 let k=back(t/.45);at(540,800,k,()=>{O(0,0,390,390,'#1d1420');for(let r=360;r>170;r-=24){g.strokeStyle='#33253a';g.lineWidth=4;g.beginPath();g.arc(0,0,r,0,TAU);g.stroke()}
  g.save();g.rotate(t*2);g.globalAlpha=.14;P([[0,0],[-90,-385],[90,-385]],'#fff');P([[0,0],[-90,385],[90,385]],'#fff');g.restore();O(0,0,158,158,'#ffd56b');
  g.save();g.beginPath();g.arc(0,0,146,0,TAU);g.clip();F('#8fd0c4');g.fillRect(-150,-150,300,300);man({...LONG,t:.4,x:0,y:455,s:.55,hat:1,stache:1,noLegs:1,shirt:'#e8d9bd',shirt2:'#cbb893',vest:'#8d3f2d',vest2:'#713022'});g.restore()});
 g.textAlign='center';let q=back((t-.35)/.45);if(t>.35)at(540,1370,q,()=>{g.font='800 230px P';F('#1d1420');g.fillText('ANAK',8,10);F('#fff6e2');g.fillText('ANAK',0,0)});
 g.globalAlpha=E(t,.75,1.05);g.font='600 56px P';F('#fff6e2');g.fillText('Ang kwento ni Freddie Aguilar',540,1478);g.globalAlpha=1}
function palm(t){D('M985 1330Q940 1040 1010 760',36,'#5b4038');for(let i=0;i<7;i++){let a=-2.95+i*.46,w=Math.sin(t*1.3+i)*.05,x=1010+Math.cos(a+w)*250,y=760+Math.sin(a+w)*130+75;D(`M1010 760Q${(1010+x)/2} ${Math.min(760,y)-90} ${x} ${y}`,32,i%2?'#1f6b52':'#2a8060')}}
function kubo(){for(const x of[60,220,400,520])R(x,1180,24,200,4,'#4d3429');R(20,1165,560,34,6,'#6d4a36');R(45,800,510,370,8,'#b98250');for(let i=0;i<11;i++)R(62+i*46,800,7,368,0,'#a56f41');
 P([[-60,830],[660,830],[500,540],[100,540]],'#8a6135');P([[380,540],[500,540],[660,830],[480,830]],'#6f4c29');for(let i=0;i<4;i++)L([[92-i*36,600+i*62],[508+i*36,600+i*62]],6,'#745029');
 R(90,900,150,140,6,'#ffd67a');R(160,900,9,140,0,'#8a5a35');R(90,965,150,9,0,'#8a5a35');R(82,892,166,12,4,'#8a5a35');
 R(355,875,160,295,6,'#ffd67a');
for(let i=0;i<4;i++)R(355-i*4,1186+i*46,165+i*8,17,3,'#7d553c');}
function leave(t,d,m){let u=m&&m[2]?E(t,m[2]-.2,m[2]+1.6):0,z=mix(mix(1.0,1.08,E(t,0,6)),2.3,u);cam(mix(mix(540,585,E(t,0,6)),440,u),mix(960,1090,u),z,()=>{
 F('#24375e');g.fillRect(-200,-200,1500,2400);F('#2f4a76');g.fillRect(-200,500,1500,600);F('#47618a');g.fillRect(-200,820,1500,500);
 for(let i=0;i<46;i++){g.globalAlpha=.4+.6*Math.abs(Math.sin(t*1.5+i));O(rnd(i)*1300-100,rnd(i+50)*640,3.5,3.5,'#fff3cf')}g.globalAlpha=1;
 O(850,330,105,105,'#ffe9a8');O(815,305,20,20,'#f1d488');O(880,365,28,28,'#f1d488');
 S('M-200 1080Q160 780 480 1010Q800 800 1300 1060V1400H-200Z','#1f3b52');S('M-200 1200Q300 1010 700 1150Q1000 1050 1300 1180V1500H-200Z','#1a4a4a');
 F('#2b6650');g.fillRect(-200,1285,1500,1200);S('M-200 1395Q500 1350 1300 1395V1560H-200Z','#c2915f');S('M-200 1520Q500 1500 1300 1520V1560H-200Z','#a3754a');
 palm(t);kubo();glow(435,1020,300,'255,205,110',.35);
 man({...DAD,t,x:435,y:1176,s:.335,mouth:'sad',brow:9,look:1,eyes:'sad',seed:.5,armL:[-118,-345],bl:1,armR:[mix(120,205,E(t,2.2,3)),mix(-345,-640,E(t,2.2,3))],br:1});
 // anak
 let stop=E(t,2.4,2.9)-E(t,4.2,4.7),dist=t<2.4?t:t<4.6?2.4+(t-2.4)*.12:2.66+(t-4.6);let x=560+dist*105,mv=t<2.4||t>4.6;
 O(x,1452,120,17,'rgba(60,35,25,.35)');
 man({...LONG,t,x,y:1452,s:.6,shirt:'#d8593a',shirt2:'#b34529',pants:'#4f7ab0',pants2:'#3b6090',walk:mv?t*6.4:null,look:mix(1,-1,stop),mouth:'sad',brow:8,eyes:'sad',seed:.1,nod:mv?Math.abs(Math.sin(t*6.4))*-9:0,
  behind:sh=>guitar(-62,-455,-.42,.95),armL:[-95+(mv?Math.sin(t*6.4)*45:0),-330],bl:1,armR:[118,-322],br:-1,
  over:()=>{R(66,-318,150,112,20,'#7a5a3c');R(66,-318,150,30,14,'#60452d');R(128,-296,26,20,4,'#ffd56b')}});
 for(let i=0;i<7;i++){let a=t*1.1+i*2;g.globalAlpha=.4+.6*Math.abs(Math.sin(t*2+i));O(140+i*140+Math.sin(a)*35,1240+Math.cos(a*.8)*50,6,6,'#fff08a')}g.globalAlpha=1;
 })}
function room(t,d=5.5){const v=t*4.6/d;cam(540,mix(990,1010,E(t,0,5.5)),mix(1.02,1.22,E(t,0,5.5)),()=>{
 F('#3a3152');g.fillRect(-200,-200,1500,2400);for(let i=0;i<12;i++)R(-120+i*120,-200,6,1600,0,'#423860');
 R(110,330,360,430,10,'#6d4a5a');R(130,350,320,390,4,'#1f2f55');O(370,450,42,42,'#ffe9a8');
 for(let i=0;i<26;i++){let k=(t*1.6+rnd(i))%1,x=135+rnd(i+30)*305;L([[x,355+k*350],[x-7,380+k*350]],3,'#8fb0dd')}
 R(284,350,12,390,0,'#6d4a5a');R(130,535,320,12,0,'#6d4a5a');R(95,755,390,22,6,'#7f5868');
 R(700,370,230,290,8,'#d9b98c');R(718,388,194,254,3,'#5fa398');O(815,480,38,42,'#c98a5e');R(765,528,100,120,40,'#f1e4c8');
 F('#2a2340');g.fillRect(-200,1500,1500,800);guitar(965,1330,.14,1.28);
 glow(815,1010,720,'255,196,96',.5);
 man({...LONG,t,x:500,y:1610,s:1.0,shirt:'#5fa398',shirt2:'#47857b',noLegs:1,look:.5,lookY:1.1,mouth:t<3.6?'flat':'sad',brow:8,eyes:t>2.0&&t<2.9?'shut':'sad',tilt:.07,hx:12,nod:12,stache:1,seed:.4,
  armL:[-70,-300],bl:1,armR:null});
 // mesa
 R(-60,1300,1200,58,12,'#9a6242');R(-60,1345,1200,24,8,'#7c4b33');R(40,1368,56,700,0,'#6d412d');R(980,1368,56,700,0,'#6d412d');
 at(560,1296,1,()=>{P([[-150,4],[130,4],[165,-62],[-105,-62]],'#fff6e2');let n=v;for(let i=0;i<4;i++){let k=cl(n-i);if(k>0)L([[-85-i*11+8,-49+i*14],[mix(-77-i*11,118-i*11,k),-49+i*14]],4,'#6a6480')}});
 let k=(v%1),row=Math.min(3,Math.floor(v)),hx=mix(485-row*11,676-row*11,v<4?k:1),hy=1244+row*14;
 BOX=[0,0,W,H];ink(()=>{L([[584,1064],[728,1190],[hx+44,hy-14]],50,'#5fa398');L([[mix(728,hx+44,.45),mix(1190,hy-14,.45)],[hx+40,hy-14]],34,'#c98a5e');O(hx+34,hy-16,28,27,'#c98a5e');});L([[hx,hy+4],[hx+44,hy-62]],10,'#ffd56b');
 // lampara
 R(835,1278,130,24,10,'#3d2a28');L([[900,1280],[900,1090]],14,'#3d2a28');P([[795,1100],[1005,1100],[955,960],[845,960]],'#ffd56b');P([[930,960],[955,960],[1005,1100],[960,1100]],'#e9b148');
 for(let i=0;i<3;i++)at(110+i*85,1284-(i%2)*9,1,()=>{O(0,0,38,27,'#efe0c4');D('M-20-8L6 8M10-15L-4 12',4,'#c9b591')},1,i);
 })}
function father(t){let p=E(t,2.8,4.6);cam(mix(540,350,p),mix(970,905,p),mix(1,1.5,p),()=>{
 F('#e9b872');g.fillRect(-200,-200,1500,2400);for(let i=0;i<12;i++)R(-130+i*120,-200,8,1650,0,'#dfa95f');
 F('#b9764a');g.fillRect(-200,1470,1500,900);R(-200,1455,1500,26,0,'#94573a');
 R(400,330,300,380,10,'#8a5a3a');R(420,350,260,340,4,'#a8dcd8');S('M420 610Q500 550 560 610T680 590V690H420Z','#5da36f');R(544,350,12,340,0,'#8a5a3a');
 g.globalAlpha=.2;P([[420,350],[680,350],[1000,1700],[500,1700]],'#fff3c4');g.globalAlpha=1;
 R(100,450,180,220,8,'#8a5a3a');R(115,465,150,190,3,'#fff1d6');O(165,545,25,28,'#b97a52');O(218,556,23,26,'#c98a5e');R(138,575,54,80,24,'#d8593a');R(192,583,52,72,24,'#5fa398');
 O(540,1660,480,60,'#a3643d');
 const chair=(x,f)=>at(x,1650,1,()=>{R(-128,-660,30,640,8,'#7a4630');R(-128,-640,44,250,12,'#8f5539');R(-128,-282,250,34,10,'#8f5539');R(92,-250,28,230,6,'#7a4630')},f);
 chair(330,1);chair(810,-1);
 man({...LONG,t,x:800,y:1650,s:.9,flip:1,hip:-300,feet:[[165,-20],[205,-20]],shirt:'#5fa398',shirt2:'#47857b',pants:'#4f7ab0',pants2:'#3b6090',look:mix(1,.75,E(t,1,2)),lookY:t<2.6?.8:0,mouth:'sad',brow:9,eyes:'sad',stache:1,tilt:.05,seed:.3,armL:[118,-345],bl:1,armR:[165,-335],br:1});
 let sh=Math.sin(t*17)*3*E(t,3,4);
 man({...DAD,t,x:340,y:1650,s:.9,hip:-300,feet:[[160,-20],[200,-20]],look:.55,lookY:1.15,mouth:t<3.2?'flat':'sad',brow:mix(3,11,E(t,2.6,3.6)),eyes:t>4.5&&t<5.6?'shut':'sad',tilt:mix(.05,.12,E(t,2.8,4)),hx:10,nod:8+sh,tear:t>3.5?t-3.5:null,seed:.7,
  armL:[62,-425+sh],bl:1,armR:[212,-420+sh],br:1,lback:1,
  front:()=>at(136,-440+sh,1,()=>{P([[-82,-112],[86,-100],[78,92],[-90,80]],'#fff6e2');P([[60,-102],[86,-100],[78,92],[50,90]],'#e8dabd');for(let i=0;i<6;i++)L([[-62,-80+i*26],[42-(i%3)*16,-74+i*26]],5,'#9a90a8')})});
 })}
function caption(t){let q=CAP.find(a=>t>=a[0]&&t<a[1]);if(!q)return;let ch=[],n=0;for(const w of q[2].split(' ')){let l=w.replace('*','').length;if(!ch.length||n+l>13){ch.push([]);n=0}ch.at(-1).push(w);n+=l+1}
 let len=ch.map(a=>a.join('').length+3),tot=len.reduce((a,b)=>a+b),u=(t-q[0])/(q[1]-q[0]-.1)*tot,i=0,st=0;while(i<ch.length-1&&u>st+len[i])st+=len[i++];
 let age=(u-st)/tot*(q[1]-q[0]-.1);if(q[3]){let k=0,b=[];for(const x of ch){b.push(k?q[3][k]:q[0]);k+=x.length}i=b.findLastIndex(x=>t>=x-.03);if(i<0)i=0;age=t-b[i]+.03}g.font='800 88px P';g.textAlign='left';let sp=22,ms=ch[i].map(w=>g.measureText(w.replace('*','')).width),w=ms.reduce((a,b)=>a+b+sp,-sp),k=mix(.82,1,back(age/.14));
 at(540,1500,k,()=>{let x=-w/2;g.lineJoin='round';for(const p of[0,1]){x=-w/2;ch[i].forEach((d,j)=>{let e=d.replace('*','');if(!p){g.lineWidth=26;g.strokeStyle='#1b1220';g.strokeText(e,x,4)}else{F(d[0]=='*'?'#ffd23f':'#fff');g.fillText(e,x,0)}x+=ms[j]+sp})}})}
function grade(t){let q=g.createRadialGradient(540,860,520,540,960,1250);q.addColorStop(0,'rgba(30,8,20,0)');q.addColorStop(1,'rgba(30,8,20,.55)');F(q);g.fillRect(0,0,W,H);
 g.save();g.globalCompositeOperation='soft-light';F('rgba(255,150,60,.28)');g.fillRect(0,0,W,H);g.restore();
 for(let i=0;i<22;i++){g.globalAlpha=.15+.35*Math.abs(Math.sin(t+i));O((rnd(i)*1100+t*14+Math.sin(t+i)*20)%1100,(rnd(i+70)*1900-t*22+3800)%1920,3+rnd(i)*3,3+rnd(i)*3,'#fff0cf')}g.globalAlpha=1}
function render(t){let i=CUT.findLastIndex(a=>t>=a[0]);g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;CUT[i][1](t-CUT[i][0],(CUT[i+1]?.[0]??END)-CUT[i][0],CUT[i][3]||[]);
 for(let j=1;j<CUT.length;j++){let d=t-CUT[j][0];if(Math.abs(d)<.3){let col=CUT[j-1][2];if(col=='fade'){g.globalAlpha=E(.3-Math.abs(d),0,.27);F('#140c18');g.fillRect(0,0,W,H);g.globalAlpha=1;continue}let a=d<0?mix(-W-300,-150,E(d,-.3,0)):mix(-150,W+300,E(d,0,.3));P([[a,0],[a+W+300,0],[a+W+150,H],[a-150,H]],col)}}
 grade(t);caption(t);}
