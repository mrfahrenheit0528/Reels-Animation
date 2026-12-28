/* Spoken lines in order: [scene, text, pause after]. * marks a yellow keyword. francis_timing.js (from the voiceover) sets the times. */
const VO=typeof VOT=='undefined'?null:VOT;
const LINES=[
[libing,'Nang ihatid siya sa *huling *hantungan, may sumaludo sa kanya na mga *sundalo.',.5],[libing,'At iniabot sa asawa niya… ang *bandila ng Pilipinas.',.7],
[sino,'Pero hindi siya *presidente.',.3],[sino,'Hindi siya *heneral.',.6],[sino,'Isa siyang *rapper.',.8],
[title3,'',2.6],
[pamilya,'Siya si *Francis *Magalona.',.3],[pamilya,'Anak ng dalawang *artista sa pelikula, sina Pancho Magalona at Tita Duran.',.5],
[sayaw,'Pero bago siya humawak ng mikropono, *sumasayaw muna siya.',.3],[sayaw,'*Breakdancer!',1],
[yo,'1990. Inilabas niya ang album na *“Yo!”',.4],[yo,'Ang *unang Filipino rap album na nabili sa mga tindahan.',.5],
[kababayan,'At may isang kantang *tumatak sa lahat.',.3],[kababayan,'*“Mga *Kababayan.”',.8],[kababayan,'Hindi ito tungkol sa *pera.',.3],[kababayan,'Hindi ito tungkol sa *yabang.',.4],[kababayan,'Tungkol ito sa pagiging *Pilipino.',1],
[kaleido,'1995. *“Three *Stars *and *a *Sun.”',.3],[kaleido,'*“Kaleidoscope *World.”',1.4],[kaleido,'Iba-ibang *kulay ng tao, sa *iisang mundo.',.9],
[damit,'Isinuot pa niya ang *pagmamahal niya sa bayan.',.3],[damit,'Gumawa siya ng sariling mga *damit, na may *tatlong *bituin at isang *araw.',.7],
[tanghali,'At araw-araw, kasama natin siya sa *tanghalian.',.3],[tanghali,'Sa *Eat *Bulaga.',.8],
[teks,'Pero noong August 2008, may *ibinalita siya sa mga kasama niya.',.6],[teks,'May *leukemia siya.',1.2],
[dugo,'Humingi siya ng *tulong.',.4],[dugo,'*Dugo.',.6],[dugo,'At *tumugon ang mga tao.',.9],
[wala,'Mahigit *walumpung *araw siyang nawala sa telebisyon.',1],
[balik,'Hanggang isang tanghali ng *Oktubre… bumukas ang entablado.',.5],[balik,'At *nandoon siya!',.7],[balik,'Kasama si *Ely *Buendia, kumanta siya *ulit.',.3],[balik,'Nagtayuan ang mga tao.',.3],[balik,'*Nagpalakpakan.',1.3],
[album,'Pero hindi pa tapos ang *laban.',.5],[album,'Habang nagke-chemotherapy siya, gumagawa pa siya ng *album kasama si Ely.',.6],[album,'Mahina ang *katawan.',.5],[album,'Pero ang *musika, hindi tumigil.',1.1],
[paalam3,'March 6, 2009. Pumanaw si *Francis *Magalona sa edad na apatnapu’t apat.',1.3],
[elyb,'Hindi na niya narinig na lumabas ang album.',.6],[elyb,'Si *Ely ang tumapos nito para sa kanya.',1],
[medalya,'Binigyan siya ng *medalya ng Pangulo.',.4],[medalya,'Dahil *minahal niya ang bayan…',.4],[medalya,'gamit ang *musika.',1],
[bayani,'Hindi mo kailangang maging *sundalo para maging *bayani.',.6],[bayani,'Minsan, sapat na ang isang *mikropono…',.5],[bayani,'at *pusong *Pilipino.',1.6],
[tanong3,'Ano ang *paborito mong kanta ni Francis M?',.4],[tanong3,'*I-comment mo.',1.7]];
const COL=new Map([[libing,'fade'],[sino,'#fcd116'],[title3,'#1f3f9a'],[pamilya,'#e2603a'],[sayaw,'#ffd23f'],[yo,'#ce3a3a'],[kababayan,'#1f3f9a'],[kaleido,'#ffb347'],[damit,'#5fa398'],[balik,'fade'],[elyb,'#1f3f9a'],[medalya,'fade'],[bayani,'#ce3a3a']]);
const CUT=[],CAP=[];let END=.25;
LINES.forEach(([fn,tx,gap],i)=>{const n=tx.replace(/\*/g,''),s=VO?VO.start[i]:END,e=VO?VO.end[i]:s+(tx?Math.max(.9,n.length/14.2+(n.match(/[.,:?]/g)||[]).length*.16):0);
 let c=CUT.at(-1);if(!c||c[1]!=fn){c=[i?s-.12:0,fn,COL.get(fn)||'fade',[]];CUT.push(c)}c[3].push(s-c[0]);if(tx)CAP.push([s,e+(VO?.12:Math.min(gap,.45)),tx,VO&&VO.words[i]]);END=e+gap});
if(VO)END=VO.total;
/* time of the word that starts with p, in the caption line that starts with l */
function wt(l,p){const c=CAP.find(c=>c[2].replace(/\*/g,'').startsWith(l));return c&&c[3]?c[3][c[2].split(' ').findIndex(w=>w.replace('*','').startsWith(p))]:null}
const sc=n=>CUT.find(c=>c[1].name==n)[0];
