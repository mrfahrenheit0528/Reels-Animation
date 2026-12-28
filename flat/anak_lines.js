/* Spoken lines in order: [scene, text, pause after]. * marks a yellow keyword.
   Until the voiceover exists, times are estimated from text length. anak_timing.js (from the voiceover) overrides that. */
const VO=typeof VOT=='undefined'?null:VOT;
const LINES=[
[stage,'Kilala sa *maraming *bansa ang kanta niya.',.3],[stage,'Pero alam mo bang isinulat niya ito…',.25],[stage,'para humingi ng *TAWAD?',.6],
[title,'',2.6],
[field,'Siya si Ferdinand Pascual Aguilar.',.3],[field,'Ipinanganak sa Santo Tomas, *Isabela, noong *1953.',.3],[field,'Mas kilala natin siya bilang *Freddie *Aguilar.',.5],
[dream,'May malinaw na pangarap ang tatay niya para sa kanya: maging *abogado.',.4],[dream,'Pero iba ang gusto ni Freddie.',.3],[dream,'*Gitara. *Musika. *Kalayaan.',.8],
[leave,'*Labing-walong taong gulang siya nang *umalis siya sa kanila.',.4],[leave,'Hindi niya tinapos ang pag-aaral.',.3],[leave,'At ang tatay niya? *Nadismaya.',.6],
[apart,"Isipin mo 'yon.",.4],[apart,'Isang amang may *pangarap para sa anak niya…',.3],[apart,'at isang anak na piniling *lumayo.',.8],
[street,'Noong 1973, nag-audition siya sa *Hobbit *House sa Maynila.',.5],
[bar,'Natanggap siya bilang *folk *singer.',.3],[bar,'*Limandaang *piso kada gig.',.5],[bar,'Gabi-gabi, kumakanta siya para sa mga taong hindi niya kilala.',.2],
[alone,'Pero may *dalawang *taong hindi pa niya nakakausap nang totoo.',.4],[alone,'Ang *nanay at *tatay niya.',.9],
[room,'Makalipas ang mga *limang *taon mula nang umalis siya, bumigat na ang *pagsisisi.',.4],[room,'Kaya kumuha siya ng papel, at isinulat ang hindi niya masabi nang harapan.',.5],
[paper,'Hindi ito love song.',.3],[paper,'Kwento ito ng isang anak na *minahal, *naligaw, at *nagsisi.',.5],[paper,'Ang pamagat: *“Anak.”',1],
[home,'Umuwi siya.',.7],[home,'Humingi siya ng *tawad.',.7],[home,'At *tinanggap siya ng mga magulang niya.',1.2],
[read,'Pagkatapos, ipinabasa niya sa tatay niya ang lyrics.',.4],[read,'Binasa ito ng tatay niya…',.5],[read,'at *NAPALUHA.',1.6],
[vigil,'*Nagkaayos silang mag-ama.',.9],[vigil,'Pero hindi na nagtagal ang tatay niya.',.6],[vigil,'*Pumanaw ito bago pa niya marinig ang “Anak” sa plaka.',1.5],
[contest,'1978. Unang Metro Manila Popular Music Festival.',.3],[contest,'*Finalist ang “Anak.”',.4],[contest,'Pero hindi ito ang *nanalo.',.4],[contest,'Ang nagwagi: *“Kay *Ganda *ng *Ating *Musika” ni Ryan Cayabyab, na inawit ni Hajji Alejandro.',.6],
[walkoff,'Doon na sana matatapos ang kwento.',.8],[walkoff,'*Pero *hindi.',.8],
[radio,'Pinatugtog ang “Anak” sa *radyo, at hindi na ito *napigilan.',.6],
[world,'Umabot ito sa mahigit *limampung *bansa, at isinalin sa mahigit *dalawampung *wika.',.5],[world,'Iba-iba ang salita.',.6],[world,'*Iisa ang mensahe.',1.2],
[tribute,'Mayo 27, 2025. Pumanaw si *Freddie *Aguilar sa edad na pitumpu’t dalawa.',1.2],
[listen,'Pero tuwing tumutugtog ang “Anak,” may isang *anak na napapaisip.',.4],[listen,'At may isang *magulang na naiiyak.',1],
[call,'Kaya kung may magulang ka pang matatawagan…',.7],[call,'*tawagan mo na *ngayon.',1.4],
[outro,'Sino ang gusto mong isunod naming *alamat?',.4],[outro,'*I-comment mo.',1.6]];
const COL=new Map([[stage,'#e2603a'],[title,'#24375e'],[field,'#ffb347'],[dream,'#24375e'],[leave,'fade'],[apart,'fade'],[street,'#7a3b32'],[bar,'fade'],[alone,'fade'],[room,'#fff3d8'],[paper,'#f6b47a'],[home,'#e9b872'],[read,'fade'],[vigil,'#17305a'],[contest,'fade'],[walkoff,'#ffb347'],[radio,'#1b2a5c'],[world,'fade'],[tribute,'fade'],[listen,'#5fa398'],[call,'#e2603a']]);
const CUT=[],CAP=[];let END=.25;
LINES.forEach(([fn,tx,gap],i)=>{const n=tx.replace(/\*/g,''),s=VO?VO.start[i]:END,e=VO?VO.end[i]:s+(tx?Math.max(.9,n.length/14.2+(n.match(/[.,:?]/g)||[]).length*.16):0);
 let c=CUT.at(-1);if(!c||c[1]!=fn){c=[i?s-.12:0,fn,COL.get(fn)||'fade',[]];CUT.push(c)}c[3].push(s-c[0]);if(tx)CAP.push([s,e+(VO?.12:Math.min(gap,.45)),tx,VO&&VO.words[i]]);END=e+gap});
if(VO)END=VO.total;
/* time of the word that starts with p, in the caption line that starts with l */
function wt(l,p){const c=CAP.find(c=>c[2].replace(/\*/g,'').startsWith(l));return c&&c[3]?c[3][c[2].split(' ').findIndex(w=>w.replace('*','').startsWith(p))]:null}
const sc=n=>CUT.find(c=>c[1].name==n)[0];
const PICS=['minahal','naligaw','nagsisi'].map(w=>wt('Kwento ito',w)-sc('paper')),GMK=['Gitara','Musika','Kalayaan'].map(w=>wt('Gitara',w)-sc('dream'));
