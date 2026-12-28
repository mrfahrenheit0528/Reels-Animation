/* Scenes for the full "Anak" story. Each gets (t, d, m): local time, shot length, start time of each spoken line. */
const YOUNG={...LONG,shirt:'#d8593a',shirt2:'#b34529',pants:'#4f7ab0',pants2:'#3b6090'};
const FRED={...LONG,hat:1,stache:1,shirt:'#e8d9bd',shirt2:'#cbb893',vest:'#8d3f2d',vest2:'#713022',pants:'#35507a',pants2:'#28406a'};
const TEAL={...LONG,stache:1,shirt:'#5fa398',shirt2:'#47857b',pants:'#4f7ab0',pants2:'#3b6090'};
const MOM={hair:'bun',hc:'#4a3638',skin:'#c98a5e',skin2:'#ad7049',shirt:'#d0607a',shirt2:'#ab4763',skirt:'#6d4a86',pants:'#c98a5e',pants2:'#ad7049',shoe:'#7a4630'};
const KID={hair:'short',hc:'#21161a',shirt:'#ffc94d',shirt2:'#e0a52e',pants:'#4f7ab0',pants2:'#3b6090'};
const NOW={hair:'short',hc:'#21161a',phones:1,shirt:'#5b6bb5',shirt2:'#45539a',pants:'#2f3550',pants2:'#262b42'};
function pop(s,x,y,z,col,age,rot=0){if(age<0)return;at(x,y,back(age/.35),()=>{g.font=`800 ${z}px P`;g.textAlign='center';g.lineJoin='round';g.lineWidth=z*.28;g.strokeStyle='#1b1220';g.strokeText(s,0,4);F(col);g.fillText(s,0,0)},1,rot)}
function box(a,fn,w=9){setBox(a);ink(fn,w)}
function heart(x,y,s,c='#ff6b6b'){at(x,y,s,()=>S('M0 34C-60-8-44-52-18-48C-6-46 0-34 0-28C0-34 6-46 18-48C44-52 60-8 0 34Z',c))}
function note(x,y,s,c='#ffd56b'){at(x,y,s,()=>{O(0,0,20,15,c,-.4);L([[17,-4],[17,-70],[42,-54]],7,c)})}
function notes(t,x,y,n=5,h=500){for(let i=0;i<n;i++){let k=(t*.25+rnd(i+3))%1;g.globalAlpha=Math.sin(k*Math.PI);note(x+(rnd(i)-.5)*520+Math.sin(t*2+i)*26,y-k*h,1);g.globalAlpha=1}}
function bubble(x,y,tx,ty,age,fn){if(age<0)return;for(let i=0;i<3;i++)if(age>i*.09)O(mix(tx,x,.12+i*.17),mix(ty,y+150,.12+i*.2),13+i*8,11+i*7,'#fff8ea');
 at(x,y,back((age-.22)/.4),()=>{box([-270,-215,270,215],()=>{for(const[a,b,r]of[[-130,20,105],[130,20,105],[-60,-70,115],[70,-65,110],[0,60,125],[-150,-30,70],[155,-35,70]])O(a,b,r,r*.92,'#fff8ea')});fn()})}
function wall(c='#e9b872',d='#dfa95f',f='#b9764a',e='#94573a'){F(c);g.fillRect(-200,-200,1500,2400);for(let i=0;i<12;i++)R(-130+i*120,-200,8,1690,0,d);F(f);g.fillRect(-200,1490,1500,900);R(-200,1470,1500,28,0,e)}
function win(x,y,w,h,sky,hill){R(x-18,y-18,w+36,h+36,10,'#8a5a3a');R(x,y,w,h,4,sky);S(`M${x} ${y+h*.72}Q${x+w*.3} ${y+h*.5} ${x+w*.55} ${y+h*.7}T${x+w} ${y+h*.66}V${y+h}H${x}Z`,hill);R(x+w/2-6,y,12,h,0,'#8a5a3a')}
function crowd(t,y=1800,c='#160a1e'){for(let i=0;i<9;i++){let x=i*140-20,q=y+(i%2)*44+Math.sin(t*2.4+i*1.7)*11;O(x,q,62,72,c);R(x-98,q+58,196,400,80,c);if(i%3==1)L([[x+80,q+130],[x+100+Math.sin(t*2.4+i)*16,q-110]],36,c)}}
function beam(x,tx,y,w,a=.16){g.save();g.globalAlpha=a;P([[x-20,-200],[x+20,-200],[tx+w,y],[tx-w,y]],'#ffe9a8');g.restore();g.globalAlpha=a*2;O(tx,y,w,w*.16,'#ffe9a8');g.globalAlpha=1}
function jeep(x,y,s,t,f=1){at(x,y+Math.sin(t*14)*2,s,()=>{box([-440,-370,470,40],()=>{R(-400,-300,620,220,26,'#d8432f');S('M200-230L330-190Q400-180 410-120V-80H200Z','#e9ddc8');R(-420,-335,700,46,20,'#ffd23f');R(-400,-130,620,26,0,'#2f7fb0');R(-400,-100,620,18,0,'#ffd23f');for(let i=0;i<4;i++)R(-370+i*130,-270,104,96,12,'#8fd0c4');R(170,-272,60,110,8,'#bfe6e0');O(392,-128,24,24,'#fff3b0');for(const w of[-270,270]){O(w,-50,66,66,'#241a22');O(w,-50,30,30,'#c9c2bd');}});
 for(let i=0;i<4;i++)O(-318+i*130,-206,24,28,'#7a4a34');at(-90,-306,1,()=>{g.font='800 34px P';g.textAlign='center';F('#8d2f22');g.fillText('MAYNILA',0,0)},f)},f)}
function carabao(x,y,s,t){at(x,y,s,()=>{box([-330,-370,330,30],()=>{for(const l of[-150,-95,95,150])R(l-22,-130,44,130,12,'#4d4650');O(0,-190,215,112,'#655c68');L([[-205,-190],[-250,-90+Math.sin(t*3)*14]],12,'#4d4650');at(205,-225+Math.sin(t*1.5)*6,1,()=>{D('M-20-50C-90-120-150-70-150-20M30-55C70-130 140-110 150-50',22,'#d9ccb4');O(0,0,72,62,'#655c68');O(48,30,46,36,'#7c7280');O(62,24,5,7,'#2a1a1c');O(16,-14,8,10,'#1b1220');O(-62,-30,34,15,'#4d4650',.4)})})})}
function day(t,sky='#8fd3e8'){let q=g.createLinearGradient(0,0,0,1200);q.addColorStop(0,sky);q.addColorStop(1,'#ffe7b0');F(q);g.fillRect(-200,-200,1500,2400);O(850,330,170,170,'rgba(255,240,170,.45)');O(850,330,105,105,'#fff0a8');
 for(let i=0;i<3;i++){let x=(i*520+t*16)%1600-260,y=260+i*150;for(const[a,b,r]of[[0,0,70],[70,-26,84],[150,0,64],[75,20,80]])O(x+a,y+b,r,r*.6,'#fffaf0')}
 S('M-200 1080Q160 780 480 1010Q800 800 1300 1060V1400H-200Z','#5fae8c');S('M-200 1200Q300 1010 700 1150Q1000 1050 1300 1180V1500H-200Z','#6fbb6d')}
function player(x,y,s,rot,lab){at(x,y,s,()=>{box([-260,-150,260,130],()=>{R(-230,0,460,110,18,'#8f5539');S('M-200 0L-160-90H160L200 0Z','#b87547')});g.save();g.translate(0,-44);g.scale(1,.3);O(0,0,150,150,'#1d1420');for(let r=130;r>60;r-=18){g.strokeStyle='#3d2d44';g.lineWidth=4;g.beginPath();g.arc(0,0,r,0,TAU);g.stroke()}O(0,0,50,50,'#ffd23f');g.rotate(rot);P([[0,0],[-26,-148],[26,-148]],'rgba(255,255,255,.18)');g.restore();if(lab)at(0,70,1,()=>{g.font='800 46px P';g.textAlign='center';F('#ffe9c0');g.fillText(lab,0,0)})})}
/* 2 */
function field(t,d,m){cam(mix(500,580,E(t,0,d)),960,mix(1.12,1.02,E(t,0,d)),()=>{day(t);
 F('#7cc25a');g.fillRect(-200,1290,1500,1100);for(let i=0;i<7;i++){S(`M-200 ${1330+i*70}Q540 ${1290+i*74} 1300 ${1330+i*70}V${1362+i*70}Q540 ${1322+i*74}-200 ${1362+i*70}Z`,i%2?'#5fa94c':'#a9d96b');for(let j=0;j<17;j++)L([[-100+j*80+i*20,1352+i*70],[-104+j*80+i*20+Math.sin(t*2+j+i)*6,1322+i*70]],6,'#4b8f3f')}
 at(-60,470,.72,kubo);palm(t);carabao(740,1450,.95,t);
 let x=mix(170,470,E(t,0,2.6)),w=t<2.5;man({...KID,t,x,y:1470,s:.5,walk:w?t*8:null,mouth:'smile',look:.4,armR:w?[150,-420+Math.sin(t*8)*60]:[mix(150,170,.5),-760+Math.sin(t*9)*24],armL:[-130,-400-(w?Math.sin(t*8)*60:0)],br:-1,bl:1});
 pop('STO. TOMAS, ISABELA',540,250,64,'#fff',t-m[1]);pop('1953',540,410,170,'#ffd23f',t-m[1]-1.4,-.04)})}
function dream(t,d,m){cam(540,mix(960,940,E(t,0,d)),mix(1,1.06,E(t,0,d)),()=>{wall();win(420,760,240,300,'#a8dcd8','#5da36f');
 let b=t>m[1];man({...DAD,t,x:285,y:1590,s:.84,look:b?1:.6,mouth:b?'flat':'sing',brow:b?6:0,seed:.4,armL:[-125,-330],armR:b?[128,-330]:[170,-560+Math.sin(t*5)*22],br:b?-1:1});
 man({...YOUNG,t,x:800,y:1590,s:.8,flip:1,look:b?-.3:1,lookY:b?-.8:0,mouth:b?'smile':'flat',seed:.8,armL:[-130,-330],armR:b?[150,-640]:[128,-330],br:b?1:-1});
 bubble(280,360,300,690,t-m[0]-.5,()=>{at(0,-42,.84,()=>box([-170,-150,170,150],()=>{L([[0,-120],[0,80]],14,'#c08a2e');R(-70,76,140,20,8,'#c08a2e');let k=Math.sin(t*1.6)*.12;at(0,-104,1,()=>{L([[-110,0],[110,0]],12,'#c08a2e');for(const q of[-1,1]){L([[q*110,0],[q*140,86]],4,'#c08a2e');L([[q*110,0],[q*80,86]],4,'#c08a2e');S(`M${q*110-46} 84H${q*110+46}Q${q*110} 140 ${q*110-46} 84Z`,'#ffd23f')}},1,k)},6));at(0,118,1,()=>{g.font='800 44px P';g.textAlign='center';F('#1b1220');g.fillText('ABOGADO',0,0)})});
 bubble(800,360,800,700,t-m[1]-.4,()=>{at(0,25,.62,()=>box([-190,-420,190,160],()=>guitar(0,0,.35+Math.sin(t*3)*.05)));note(-130,-20,1.1,'#e2603a');note(110,60,1,'#5fa398')});
 if(m[2])['GITARA','MUSIKA','KALAYAAN'].forEach((w,i)=>pop(w,540,620+i*84,66,['#ffd23f','#ff9f6b','#8fe0c8'][i],t-(VO?GMK[i]:m[2]+i*.75),(i-1)*.03))})}
/* 3 */
function split(l,r,t){for(const[q,fn]of[[0,l],[1,r]]){g.save();g.beginPath();q?(g.moveTo(600,0),g.lineTo(W,0),g.lineTo(W,H),g.lineTo(480,H)):(g.moveTo(0,0),g.lineTo(600,0),g.lineTo(480,H),g.lineTo(0,H));g.clip();fn();g.restore()}L([[600,-10],[480,1930]],20,'#1b1220')}
function table(x,y,w){box([x-w/2-30,y-30,x+w/2+30,y+340],()=>{R(x-w/2,y,w,40,10,'#9a6242');R(x-w/2+30,y+36,30,270,6,'#7c4b33');R(x+w/2-60,y+36,30,270,6,'#7c4b33')})}
function apart(t,d,m){split(()=>{wall();win(90,480,200,260,'#e8a05a','#8a6a5a');R(140,900,0,0,0,'#000');
  man({...DAD,t,x:250,y:1560,s:.82,look:.7,lookY:.5,mouth:'sad',brow:10,eyes:'sad',tilt:.06,armL:[-60,-330],armR:[120,-420],br:1});table(270,1300,420);R(330,1262,50,42,8,'#fff6e2')},
 ()=>{let q=g.createLinearGradient(0,0,0,1300);q.addColorStop(0,'#2b2f63');q.addColorStop(1,'#e8805a');F(q);g.fillRect(0,0,W,H);O(860,1050,120,120,'#ffd58a');S('M400 1200Q700 1020 1100 1180V1500H400Z','#54395f');F('#3f4a4a');g.fillRect(400,1330,700,700);P([[760,1330],[830,1330],[1150,1920],[470,1920]],'#8d7466');
  man({...YOUNG,t,x:800,y:1570,s:.8,walk:t*6,nod:Math.abs(Math.sin(t*6))*-8,look:.3,mouth:'sad',brow:9,eyes:'sad',behind:()=>guitar(-62,-455,-.42,.95),armL:[-95+Math.sin(t*6)*45,-330],armR:[118,-322],br:-1,over:()=>{R(66,-318,150,112,20,'#7a5a3c');R(66,-318,150,30,14,'#60452d')}})},t)}
/* 4 */
function street(t,d,m){cam(mix(500,590,E(t,0,d)),960,1.08,()=>{F('#1c1b45');g.fillRect(-200,-200,1500,2400);for(let i=0;i<8;i++){let h=500+rnd(i)*420,x=-160+i*190;R(x,1400-h-250,180,h+260,0,i%2?'#2c2a63':'#34316f');for(let a=0;a<3;a++)for(let b=0;b<8;b++)if(rnd(i*31+a*7+b)>.45)R(x+22+a*52,1400-h-220+b*82,30,42,3,'#ffcf6a')}
 R(330,640,620,770,6,'#7a3b32');for(let y=0;y<10;y++)for(let x=0;x<6;x++)R(336+x*104+(y%2)*40-10,650+y*76,88,60,4,'#8b483b');R(350,760,580,160,20,'#1b1220');let fl=(t*7%5)<.25?.45:1;g.globalAlpha=fl;glow(640,840,460,'255,120,70',.45);g.font='800 66px P';g.textAlign='center';F('#ffd23f');g.fillText('HOBBIT HOUSE',640,864);g.globalAlpha=1;
 S('M540 1410V1130A100 100 0 0 1 740 1130V1410Z','#1b1220');S('M556 1410V1132A84 84 0 0 1 724 1132V1410Z','#ffc661');
 F('#3a3750');g.fillRect(-200,1400,1500,900);R(-200,1400,1500,34,0,'#5b5674');for(let i=0;i<6;i++)R(-150+i*260,1680,140,16,4,'#d9c98a');
 let x=mix(-120,265,cl(t/3.4)),w=t<3.4;man({...FRED,t,x,y:1530,s:.72,walk:w?t*7:null,mouth:'smile',look:.5,lookY:-.4,behind:()=>guitar(-62,-455,-.42,.95),armL:[-100+(w?Math.sin(t*7)*50:0),-330],armR:w?[115-Math.sin(t*7)*50,-330]:[120,-330],br:-1});
 jeep(mix(-700,1900,cl((t-.6)/5)),1850,1.05,t);pop('1973',540,420,190,'#ffd23f',t-.3,-.04)})}
function bar(t,d,m){cam(540,mix(970,900,E(t,0,d)),mix(1,1.14,E(t,0,d)),()=>{F('#5b2b2c');g.fillRect(-200,-200,1500,2400);for(let y=0;y<18;y++)for(let x=0;x<9;x++)R(-190+x*170+(y%2)*80,-190+y*92,154,78,6,(x*3+y)%4?'#6b3533':'#743b37');
 for(let i=0;i<9;i++){D(`M${-100+i*160} 210q80 70 160 0`,5,'#1b1220');O(-20+i*160,252,19,23,Math.floor(t*2+i)%3?'#ffd56b':'#ffb347');glow(-20+i*160,252,90,'255,200,100',.25)}
 F('#8a4d35');g.fillRect(-200,1420,1500,900);R(-200,1410,1500,30,0,'#5d2f26');beam(300,540,1450,300);
 box([400,1080,680,1470],()=>{R(440,1150,200,34,12,'#a5633f');L([[470,1180],[440,1440]],18,'#7c4b33');L([[610,1180],[640,1440]],18,'#7c4b33');L([[455,1330],[625,1330]],12,'#7c4b33')});
 notes(t,540,1100,6,700);man({...FRED,t,x:540,y:1450,s:1,hip:-300,feet:[[-30,-30],[80,-30]],mouth:'sing',eyes:Math.sin(t*1.1)>.3?'shut':'',tilt:Math.sin(t*1.5)*.045,seed:.2,front:()=>guitar(-4,-370,1.12,1.02),armL:[42+Math.sin(t*9)*9,-370+Math.sin(t*9)*24],bl:1,armR:[214,-470],br:1});
 [0,1,2,3].forEach(i=>{let x=80+i*310,y=1790+Math.sin(t*2+i)*9;O(x,y,82,90,['#3a2030','#42263a','#331c2c','#472a3c'][i]);R(x-120,y+72,240,300,90,'#26141f')});pop('₱500 / GIG',540,470,110,'#8fe07a',m[2]&&t<m[2]+.4?t-m[1]:-1,-.05)})}
function alone(t,d,m){cam(540,mix(960,985,E(t,0,d)),mix(1,1.1,E(t,0,d)),()=>{F('#2a2145');g.fillRect(-200,-200,1500,2400);for(let i=0;i<9;i++)P([[-160+i*160,-200],[-80+i*160,-200],[-80+i*160,1330],[-160+i*160,1330]],'#322850');F('#4a2f4e');g.fillRect(-200,1310,1500,900);F('#38223e');g.fillRect(-200,1400,1500,900);beam(200,420,1420,260,.12);
 for(const x of[880,1010])box([x-90,1090,x+90,1420],()=>{L([[x-50,1400],[x-50,1200]],14,'#6d4a5e');L([[x+50,1400],[x+50,1200]],14,'#6d4a5e');R(x-66,1190,132,26,8,'#7f586e');L([[x-40,1190],[x-40,1110]],12,'#6d4a5e');L([[x+40,1190],[x+40,1110]],12,'#6d4a5e')},7);
 box([640,960,840,1450],()=>guitar(730,1290,.12,1.0));
 man({...FRED,t,x:410,y:1610,s:.95,hip:-260,feet:[[-10,-20],[90,-20]],look:.4,lookY:t>m[1]?-.9:.9,mouth:'sad',brow:10,eyes:'sad',tilt:.04,armL:[-10,-330],armR:[60,-320],br:1,seed:.6});
 bubble(700,440,520,800,t-m[1],()=>{g.save();g.beginPath();g.ellipse(0,0,200,165,0,0,TAU);g.clip();F('#ffe3a8');g.fillRect(-300,-300,600,600);man({...MOM,t,x:-92,y:420,s:.52,mouth:'smile',noLegs:1});man({...DAD,t,x:92,y:430,s:.52,mouth:'smile',seed:.5,noLegs:1});g.restore();heart(0,-130,.8)})})}
/* 5 */
function paper(t,d,m){F('#6a4632');g.fillRect(0,0,W,H);for(let i=0;i<9;i++)R(0,i*220,W,8,0,'#5c3b2a');let z=mix(1,1.05,E(t,0,d));at(540,960,z,()=>{g.rotate(-.025);R(-428,-790,880,1500,14,'rgba(20,8,16,.35)');R(-440,-810,880,1500,14,'#fff3d8');for(let i=0;i<15;i++)R(-400,-690+i*92,800,4,0,'#e3d2ae');R(-350,-810,5,1500,0,'#eeb0a0');
  let a=m[1]??0,L1=(m[2]??d)-a,q=VO?PICS:[.36,.56,.78].map(k=>a+L1*k);
  const pic=(i,x,y,fn,lab,r)=>{let e=t-q[i];if(e<0)return;at(x,y,back(e/.4),()=>{box([-190,-190,190,230],()=>R(-165,-170,330,370,8,'#fffdf6'));g.save();g.beginPath();g.rect(-145,-150,290,270);g.clip();fn();g.restore();g.font='800 44px P';g.textAlign='center';F('#1b1220');g.fillText(lab,0,175)},1,r)};
  if(t<(m[2]??1e9)){pic(0,-185,-440,()=>{F('#ffd9a0');g.fillRect(-150,-150,300,300);man({...MOM,t,x:-62,y:365,s:.44,mouth:'smile',noLegs:1});man({...DAD,t,x:72,y:370,s:.44,mouth:'smile',noLegs:1,seed:.4});heart(4,-100,.8+Math.sin(t*6)*.08)},'MINAHAL',-.06);
  pic(1,190,-120,()=>{F('#3a3f78');g.fillRect(-150,-150,300,300);S('M-150 40Q0-10 150 40V150H-150Z','#2a5a4c');S('M-20 150Q0 60-120 10L-90 0Q20 40 24 60Q60 20 110-6L132 8Q50 60 50 150Z','#c2915f');man({...YOUNG,t,x:12,y:128,s:.2,mouth:'sad',eyes:'sad'})},'NALIGAW',.05);
  pic(2,-170,220,()=>{F('#5b6f9a');g.fillRect(-150,-150,300,300);man({...TEAL,t,x:0,y:470,s:.62,mouth:'sad',eyes:'shut',brow:10,tear:t-q[2],noLegs:1})},'NAGSISI',-.04)}
  else{let e=t-m[2];pop('“ANAK”',0,-80,185,'#e2603a',e-.3,-.05);let k=E(e,.8,1.4);if(k>0)D(`M-300 40Q0 ${40+30*k} ${mix(-300,300,k)} 20`,16,'#1b1220')}})}
/* 6 */
function home(t,d,m){cam(mix(600,540,E(t,m[2],m[2]+2)),mix(960,1050,E(t,m[2],m[2]+2.4)),mix(1.03,1.26,E(t,m[2],m[2]+2.4)),()=>{day(t,'#f6b47a');F('#8dbb55');g.fillRect(-200,1285,1500,1200);S('M-200 1395Q500 1350 1300 1395V1560H-200Z','#d9ac72');palm(t);kubo();
 let a=cl(t/Math.max(1,m[1])),w=a<1,h=E(t,m[2],m[2]+1),x=mix(1180,790,a);
 man({...MOM,t,x:mix(255,470,h),y:1460,s:.58,walk:h>0&&h<1?t*8:null,look:1,mouth:h>.5?'smile':'flat',eyes:h>.8?'shut':'sad',brow:6,seed:.3,tear:h>.8?t-m[2]-1:null,armL:[-60,-380],armR:h>.8?[250,-520]:[70,-420],br:h>.8?1:1});
 man({...DAD,t,x:mix(430,625,h),y:1475,s:.6,walk:h>0&&h<1?t*8:null,look:1,mouth:h>.5?'smile':'flat',brow:6,eyes:h>.8?'shut':'',armL:[-125,-340],armR:h>.8?[235,-540]:[125,-340],br:h>.8?1:-1});
 man({...TEAL,t,x,y:1475,s:.6,flip:1,walk:w?t*6:null,look:.8,lookY:h>.5?0:.9,mouth:h>.8?'smile':'sad',eyes:t>m[1]?'shut':'sad',brow:10,tilt:t>m[1]&&h<.7?.14:.04,nod:t>m[1]&&h<.7?16:0,tear:t>m[1]?t-m[1]-.4:null,armL:h>.8?[180,-500]:[t>m[1]?20:-110,t>m[1]?-430:-330],bl:1,armR:h>.8?[215,-540]:[t>m[1]?40:110,t>m[1]?-425:-330],br:t>m[1]?1:-1});
 if(h>.9)for(let i=0;i<5;i++){let k=(t*.4+i*.2)%1;g.globalAlpha=1-k;heart(690+Math.sin(i*2+t)*120,820-k*240,.7+.3*rnd(i));g.globalAlpha=1}})}
function vigil(t,d,m){let gone=t>m[1],u=t-m[1];cam(540,960,gone?mix(1.12,1,E(u,0,d-m[1])):mix(1,1.05,E(t,0,m[1])),()=>{gone?wall('#c98f68','#bd8159','#8a5642','#6b4032'):wall();win(420,430,240,300,gone?'#f0a868':'#a8dcd8',gone?'#7a6a62':'#5da36f');
 if(gone){g.globalAlpha=.22;P([[420,430],[660,430],[760,1700],[180,1700]],'#ffe3a0');g.globalAlpha=1}O(540,1660,470,56,gone?'#744535':'#a3643d');
 const ch=x=>box([x-160,960,x+160,1670],()=>{R(x-130,1000,28,650,8,'#7a4630');R(x-130,1010,230,150,14,'#8f5539');R(x+72,1010,28,640,8,'#7a4630');R(x-140,1350,250,36,10,'#a56a48');R(x-120,1380,24,270,6,'#7a4630');R(x+70,1380,24,270,6,'#7a4630')});
 if(!gone){ch(320);ch(770);man({...DAD,t,x:320,y:1650,s:.86,hip:-310,feet:[[-60,-20],[80,-20]],look:.8,mouth:'smile',eyes:Math.sin(t*2)>.2?'shut':'',tilt:Math.sin(t*2)*.04,armL:[-60,-330],armR:[215,-560],br:1});
  man({...TEAL,t,x:760,y:1650,s:.86,hip:-310,feet:[[-60,-20],[80,-20]],look:-.6,mouth:'smile',tilt:Math.sin(t*2+1)*.04,front:()=>guitar(-4,-380,1.12,1),armL:[42,-380+Math.sin(t*8)*20],armR:[214,-480],br:1});notes(t,540,900,5,420)}
 else{ch(320);box([225,500,0,0],()=>{});R(250,1290,130,64,8,'#f1e4c8');R(268,1306,94,8,3,'#cbb893');table(775,1330,400);player(775,1230,.78,0,'ANAK');
  at(775,900,1,()=>{box([-130,-160,130,170],()=>R(-110,-140,220,280,10,'#5a3322'),8);R(-90,-120,180,240,4,'#f0d9ae');g.save();g.beginPath();g.rect(-90,-120,180,240);g.clip();man({...DAD,t:.4,x:0,y:350,s:.48,mouth:'smile',noLegs:1});g.restore()});
  R(925,1280,26,52,4,'#fff3d8');glow(938,1255,150,'255,200,90',.55);S(`M938 1236q${16+Math.sin(t*9)*4} 28 0 42q-16-14 0-42Z`,'#ffb347')}})
 let k=1-Math.abs(t-m[1])/.55;if(k>0){g.globalAlpha=E(k,0,1);F('#140c18');g.fillRect(0,0,W,H);g.globalAlpha=1}}
/* 7 */
function contest(t,d,m){let win_=m[3]??1e9,lose=t>m[2],k=E(t,m[2],m[2]+1);cam(mix(540,mix(500,600,E(t,win_,win_+1)),k),960,mix(1,1.07,E(t,0,d)),()=>{F('#17305a');g.fillRect(-200,-200,1500,2400);for(let i=0;i<10;i++)P([[-160+i*150,-200],[-85+i*150,-200],[-85+i*150,1420],[-160+i*150,1420]],'#1d3b6d');
 for(let r=0;r<4;r++)for(let i=0;i<13;i++)O(20+i*88,640+r*70,11,11,(Math.floor(t*4)+i+r)%3?'#ffd56b':'#6a5a7a');
 box([60,220,1020,560],()=>R(110,260,860,250,24,'#c23b3b'));g.textAlign='center';g.font='800 62px P';F('#fff6e2');g.fillText('METRO MANILA POPULAR',540,355,800);g.fillText('MUSIC FESTIVAL',540,425);g.font='800 58px P';F('#ffd23f');g.fillText('1978',540,490);
 F('#8a4d35');g.fillRect(-200,1410,1500,900);R(-200,1400,1500,30,0,'#5d2f26');
 let sx=mix(300,790,E(t,win_-.3,win_+.6));beam(540,sx,1500,230,.2);
 man({...FRED,t,x:300,y:1500,s:.78,look:lose?.8:0,mouth:t>win_?'flat':'smile',brow:t>win_?7:0,seed:.2,eyes:t>win_?'sad':'',front:()=>guitar(-4,-392,1.12,1.05),armL:[42,-392+(t<m[2]?Math.sin(t*9)*22:0)],armR:[222,-498],br:1});
 man({hair:'short',hc:'#21161a',t,x:790,y:1500,s:.78,shirt:'#fff6e2',shirt2:'#dccfb4',collar:'#c23b3b',pants:'#fff6e2',pants2:'#dccfb4',mouth:t>win_?'sing':'smile',eyes:t>win_+1?'shut':'',seed:.7,armL:[-120,-340],armR:t>win_?[130,-800+Math.sin(t*6)*18]:[120,-340],br:t>win_?1:-1,over:t>win_?()=>at(135,-850+Math.sin(t*6)*18,1,()=>{S('M-60-120H60Q60-10 0 0Q-60-10-60-120Z','#ffd23f');R(-10,-4,20,40,0,'#e0a52e');R(-42,30,84,26,6,'#8a5a35');D('M-60-104q-50 10-16 60M60-104q50 10 16 60',10,'#ffd23f')}):null});
 if(t>win_)for(let i=0;i<46;i++){let q=(t-win_)*(170+rnd(i)*160)-rnd(i+9)*500;if(q>0)at(rnd(i+40)*1080+Math.sin(t*3+i)*30,q%1500,1,()=>R(-9,-14,18,28,4,['#ffd23f','#ff7b6b','#8fe0c8','#fff'][i%4]),1,t*3+i)}
 pop('FINALIST',300,640,82,'#8fe0c8',t<win_?t-m[1]:-1,-.06)});crowd(t)}
function walkoff(t,d,m){let s=t>m[1],z=t-m[1];F('#0f0a16');g.fillRect(0,0,W,H);let r=s?mix(230,1500,E(z,.25,.9)):mix(620,230,E(t,.2,m[1]));g.save();g.beginPath();g.arc(540,900,r,0,TAU);g.clip();if(s){F('#ffb347');g.fillRect(0,0,W,H);g.translate(540,900);for(let i=0;i<14;i++){g.rotate(TAU/14);P([[0,0],[-130,-1700],[130,-1700]],'#ffc661')}g.setTransform(1,0,0,1,0,0)}else{F('#2a2145');g.fillRect(0,0,W,H);F('#4a2f4e');g.fillRect(0,1330,W,700)}
 man({...FRED,t,x:540,y:1390,s:.88,mouth:s?'smile':'sad',eyes:s?'':'sad',brow:s?-3:10,lookY:s?-.6:.9,tilt:s?0:.06,nod:s?0:10,front:null,behind:()=>guitar(-62,-455,-.42,.95),armL:[-110,-330],armR:[112,-330],br:-1});g.restore()}
/* 8 */
function radio(t,d,m){cam(540,mix(960,880,E(t,3.4,d)),mix(1,1.13,E(t,3.4,d))+Math.sin(t*6)*.006,()=>{F('#ffb347');g.fillRect(-200,-200,1500,2400);g.lineWidth=46;for(let i=0;i<8;i++){let r=((t*260+i*190)%1520);g.globalAlpha=.5*(1-r/1520);g.strokeStyle='#fff3c4';g.beginPath();g.arc(540,720,r,0,TAU);g.stroke()}g.globalAlpha=1;
 F('#4a7f72');g.fillRect(-200,1330,1500,1000);jeep(mix(-600,1700,cl(t/Math.max(5,d))),1400,.72,t);
 at(540,760,1+Math.max(0,Math.sin(t*6))*.03,()=>{box([-380,-330,380,270],()=>{D('M-230-190Q0-330 230-190',24,'#5a3322');R(-340,-190,680,420,50,'#c2482f');L([[250,-190],[330,-310]],10,'#d9ccb4')},12);O(-170,30,136,136,'#5a3322');for(let r=116;r>20;r-=22)O(-170,30,r,r,r%44<22?'#3d2218':'#6d4030');R(20,-140,280,110,14,'#ffe9b0');for(let i=0;i<9;i++)R(44+i*29,-116,5,i%2?26:44,0,'#5a3322');R(60+(Math.sin(t*.9)+1)*100,-134,8,98,2,'#e2603a');O(90,90,50,50,'#ffd23f');O(230,90,50,50,'#ffd23f');R(86,46,8,40,2,'#5a3322');R(226,46,8,40,2,'#5a3322')});
 [[{...MOM},170],[{...KID},540],[{...DAD},910]].forEach(([p,x],i)=>man({...p,t,x,y:(i==1?2190:2310)+Math.abs(Math.sin(t*3+i))*-22,s:i==1?.66:.8,mouth:i==1?'sing':'smile',eyes:i!=1&&Math.sin(t+i)>0?'shut':'',tilt:Math.sin(t*3+i)*.07,seed:i*.3,noLegs:1}));notes(t,540,900,7,800)})}
function world(t,d,m){F('#1b2a5c');g.fillRect(0,0,W,H);for(let i=0;i<60;i++){g.globalAlpha=.3+.6*Math.abs(Math.sin(t+i));O(rnd(i)*W,rnd(i+90)*H,3.5,3.5,'#fff3cf')}g.globalAlpha=1;let X=540,Y=900,Rr=370;glow(X,Y,640,'120,210,255',.4);O(X,Y,Rr+12,Rr+12,'#1b1220');O(X,Y,Rr,Rr,'#4fb3d9');g.save();g.beginPath();g.arc(X,Y,Rr,0,TAU);g.clip();
 for(let i=0;i<17;i++){let lo=(rnd(i)*TAU+t*.45)%TAU,la=(rnd(i+20)-.5)*2;let c_=Math.cos(lo);if(c_>-.1){let x=X+Math.sin(lo)*Math.cos(la)*Rr,y=Y+Math.sin(la)*Rr;for(let k=0;k<4;k++)O(x+(rnd(i*5+k)-.5)*120*Math.max(.2,c_),y+(rnd(i*7+k)-.5)*110,(50+rnd(i+k)*50)*Math.max(.12,c_),44+rnd(k+i)*36,'#7cc25a')}}
 g.globalAlpha=.22;S(`M${X+90} ${Y-Rr}A${Rr} ${Rr} 0 0 1 ${X+90} ${Y+Rr}A${Rr*1.4} ${Rr*1.4} 0 0 0 ${X+90} ${Y-Rr}Z`,'#0b1840');g.restore();g.globalAlpha=1;
 at(X+Math.cos(t*.9)*470,Y+Math.sin(t*.9)*150-60,.85,()=>{O(0,0,86,86,'#1b1220');O(0,0,74,74,'#2e2238');O(0,0,30,30,'#ffd23f')},1,t*2);
 let w1=(m[1]??1e9),len=w1;if(t<w1){pop(Math.round(mix(1,50,E(t,.2,len*.5)))+'+ BANSA',540,300,140,'#ffd23f',t-.2,-.03);pop(Math.round(mix(1,20,E(t,len*.55,len*.85)))+'+ WIKA',540,440,110,'#8fe0c8',t-len*.55,.03)}
 else['CHILD','HIJO','ENFANT','KIND','FIGLIO','BARN'].forEach((s,i)=>{let e=t-w1-i*.2;if(e>0&&(m[2]==null||t<m[2]))pop(s,[230,840,190,870,320,760][i],[330,300,660,640,1290,1250][i]+Math.sin(t*2+i)*10,78,['#fff','#ffd23f','#8fe0c8','#ff9f8b','#fff','#ffd23f'][i],e,(i%2?1:-1)*.06)});
 if(m[2]!=null&&t>m[2]){let e=t-m[2];at(540,900,back(e/.45)*(1+Math.sin(t*6)*.04),()=>{box([-330,-310,330,260],()=>heart(0,40,5.2),14);g.font='800 130px P';g.textAlign='center';F('#fff6e2');g.fillText('ANAK',0,50)})}}
/* 9 */
function tribute(t,d,m){cam(540,960,mix(1,1.08,E(t,0,d)),()=>{F('#1f1838');g.fillRect(-200,-200,1500,2400);for(let i=0;i<9;i++)P([[-160+i*160,-200],[-80+i*160,-200],[-80+i*160,1400],[-160+i*160,1400]],'#271e45');F('#4a2f4e');g.fillRect(-200,1390,1500,900);beam(540,540,1470,310,.2);glow(540,1000,620,'255,210,130',.3);
 box([360,1040,720,1500],()=>{R(420,1130,240,38,12,'#a5633f');L([[455,1165],[420,1460]],20,'#7c4b33');L([[625,1165],[660,1460]],20,'#7c4b33');L([[438,1330],[642,1330]],14,'#7c4b33')});
 box([600,800,980,1500],()=>guitar(745,1340,.17,1.15));
 at(540,1210,1.15,()=>box([-210,-240,210,20],()=>{O(0,-88,180,29,'#4a302c');S('M-108-92C-104-190-78-206 0-200C78-206 104-190 108-92Q0-72-108-92Z','#5d3d38');S('M-109-116Q0-94 109-116L108-90Q0-70-108-90Z','#b8502f')}));
 for(let i=0;i<16;i++){let k=(t*.09+rnd(i))%1;at(rnd(i+5)*1080+Math.sin(t+i)*50,k*1700-60,1,()=>O(0,0,15,9,'#fff3d8'),1,t+i)}
 g.globalAlpha=E(t,.6,1.6);g.textAlign='center';g.font='800 92px P';F('#fff6e2');g.fillText('FREDDIE AGUILAR',540,430);g.font='600 78px P';F('#ffd23f');g.fillText('1953 – 2025',540,540);g.globalAlpha=1})}
function listen(t,d,m){split(()=>{F('#37407a');g.fillRect(0,0,W,H);win(70,420,250,330,'#1f2f55','#1a4a4a');F('#2a2f5c');g.fillRect(0,1500,700,500);man({...NOW,t,x:255,y:1640,s:.92,look:0,lookY:.5,mouth:'flat',eyes:t>1.6?'shut':'sad',brow:9,tilt:Math.sin(t*1.5)*.04,armL:[-120,-330],armR:[120,-330],br:-1});notes(t,270,900,4,420)},
 ()=>{F('#e9b872');g.fillRect(0,0,W,H);F('#b9764a');g.fillRect(400,1500,700,500);R(700,520,220,270,10,'#8a5a3a');R(716,536,188,238,4,'#fff1d6');O(810,640,38,42,'#c98a5e');R(764,690,92,84,30,'#5b6bb5');
  man({...MOM,hc:'#8d8480',lines:1,t,x:800,y:1640,s:.92,look:-.2,mouth:t>m[1]?'sad':'flat',eyes:t>m[1]?'shut':'sad',brow:10,tear:t>m[1]?t-m[1]-.4:null,seed:.5,armL:[10,-480],armR:[30,-470],br:1})},t)}
function call(t,d,m){let u=t-(m[1]??0),on=u>0;F('#5fa398');g.fillRect(0,0,W,H);g.lineWidth=26;for(let i=0;i<6;i++){let r=(t*300+i*230)%1380;g.globalAlpha=.4*(1-r/1380);g.strokeStyle='#d9fff2';g.beginPath();g.arc(540,800,r,0,TAU);g.stroke()}g.globalAlpha=1;
 at(540,820,back(t/.5),()=>{box([-330,-620,330,620],()=>R(-300,-590,600,1180,70,'#2b2030'),14);R(-272,-556,544,1112,46,on?'#ffe3a8':'#2f3a6a');g.save();g.beginPath();g.roundRect(-272,-556,544,1112,46);g.clip();
  O(0,-130,190,190,'#ffd9a0');g.save();if(!on){g.beginPath();g.arc(0,-130,182,0,TAU);g.clip()}man({...MOM,hc:'#8d8480',lines:1,t,x:0,y:on?760:330,s:on?1.02:.6,mouth:on?'sing':'smile',eyes:on&&Math.sin(t*2)>.1?'shut':'',noLegs:!on,armL:[-110,-340],armR:on?[150,-780+Math.sin(t*9)*26]:[110,-340],br:on?1:-1});g.restore();g.restore();
  g.textAlign='center';g.font='800 84px P';F(on?'#1b1220':'#fff');g.fillText('NANAY',0,-420);g.font='600 44px P';F(on?'#7a4630':'#c9d4ff');g.fillText(on?'00:0'+Math.min(9,Math.floor(u)):'Tumatawag'+'.'.repeat(1+Math.floor(t*3)%3),0,-352);
  if(!on){O(-130,400,68,68,'#e2503a');O(130,400,68,68,'#4cc06a');D('M104 390q26 40 52 14',16,'#fff');D('M-156 408q26-26 52 0',16,'#fff')}},1,on?0:Math.sin(t*34)*.012*(t%1.4<.7));if(on)for(let i=0;i<6;i++){let k=(u*.4+i/6)%1;g.globalAlpha=1-k;heart(120+i*170,1250-k*900,1.1);g.globalAlpha=1}}
function outro(t,d,m){F('#e2603a');g.fillRect(0,0,W,H);g.save();g.translate(540,820);g.rotate(t*.12);for(let i=0;i<16;i++){g.rotate(TAU/16);P([[0,0],[-150,-1700],[150,-1700]],i%2?'#ea7443':'#e2603a')}g.restore();
 [[230,900,.62],[850,900,.62],[540,800,.92]].forEach(([x,y,s],i)=>{let e=t-.15-(2-i)*.14;if(e>0)at(x,y,s*back(e/.4),()=>{O(0,0,312,312,'#1b1220');O(0,0,300,300,'#241a2c');for(let r=270;r>150;r-=26){g.strokeStyle='#3d2d44';g.lineWidth=4;g.beginPath();g.arc(0,0,r,0,TAU);g.stroke()}O(0,0,130,130,['#8fe0c8','#ff9f8b','#ffd23f'][i]);g.font='800 190px P';g.textAlign='center';F('#1b1220');g.fillText('?',0,66)},1,Math.sin(t*2+i)*.08)});
 pop('SINO ANG',540,300,120,'#fff',t-.2,-.03);pop('SUSUNOD?',540,440,150,'#ffd23f',t-.45,-.03);if(m[1]!=null)pop('I-COMMENT MO!',540,1290,96,'#8fe0c8',t-m[1],.03)}

function read(t,d,m){father(t<m[2]?t*3.4/m[2]:3.4+t-m[2])}
