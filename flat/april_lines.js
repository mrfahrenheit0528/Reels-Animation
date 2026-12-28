/* Spoken lines in order: [scene, text, pause after]. * marks a yellow keyword. april_timing.js (from the voiceover) sets the times. */
const VO=typeof VOT=='undefined'?null:VOT;
const LINES=[
[wake,'Sa *burol niya, hindi siya *nakabarong.',.4],[wake,'Naka-*cap siya.',.2],[wake,'At naka-*jacket.',.5],
[fame,'Dahil ganoon siya nakilala ng *buong *Pilipinas.',.3],
[riles,'Pero bago siya naging *idol…',.4],[riles,'isa muna siyang *batang *nagtitinda sa tabi ng riles.',.7],
[title2,'',2.6],
[walo,'Siya si *April *Boy *Regino.',.3],[walo,'*Pang-apat sa walong magkakapatid.',.5],
[tinda,'Lumaki siya sa *barong-barong, sa tabi ng riles sa *Caloocan.',.3],[tinda,'*Banana *cue. *Kamote *cue. *Bibingka.',.3],[tinda,'Iyon ang itinitinda niya para *makatulong sa pamilya.',.6],
[grade6,'Hanggang *Grade *6 lang ang natapos niya.',.5],
[mikropono,'Pero may isang bagay na hindi kayang kunin ng *kahirapan.',.5],[mikropono,'Ang *boses niya.',.9],
[amateur,'*Sampung taong gulang pa lang, sumasali na siya sa mga amateur *singing *contest.',.7],
[japan,'Nang magbinata, nagpunta siya sa *Japan para kumanta.',.4],[japan,'*Malayo sa pamilya.',.4],[japan,'Malayo sa *sariling *bayan.',.7],
[sulat,'Doon niya isinulat ang isang kanta tungkol sa *pangungulila.',.4],[sulat,'*“Sana’y *Laging *Magkapiling.”',.6],
[sharon,'At ang umawit nito?',.4],[sharon,'Si *Sharon *Cuneta.',.9],
[boys,'1993. Bumuo siya ng grupo kasama ang mga *kapatid niyang sina Vingo at Jimmy.',.3],[boys,'Ang *April *Boys.',.7],
[solo,'Makalipas ang dalawang taon, nag-*solo siya.',.3],[solo,'*“Umiiyak *ang *Puso.”',.2],[solo,'*“Paano *ang *Puso *Ko.”',.2],[solo,'At ang kantang alam ng lahat:',.2],[solo,'*“Di *Ko *Kayang *Tanggapin.”',.7],
[juke,'Sa mga *jukebox, sa *jeep, sa mga *kanto, siya ang maririnig mo.',.5],
[caps,'At sa bawat show, may *ipinamimigay siya sa mga tao.',.4],[caps,'Ang *cap niya.',1],
[balita,'Pero noong *2009, dumating ang balitang walang gustong marinig.',.6],[balita,'May *prostate *cancer siya.',1],
[laban,'*Lumaban siya.',.6],[laban,'At *nalampasan niya ito.',.9],
[dilim,'Akala niya, tapos na ang laban.',.4],[dilim,'Pero dahil sa *diabetes, unti-unting *nagdilim ang mundo niya.',.5],[dilim,'Nabulag ang *kaliwang *mata niya.',.4],[dilim,'Lumabo pati ang *kanan.',.8],
[lugmok,'Ang lalaking pinapanood ng *libu-libo…',.4],[lugmok,'halos wala nang *makita.',.9],[lugmok,'*Nalugmok siya.',.5],[lugmok,'Pakiramdam niya, wala na siyang *patutunguhan.',1.2],
[liwanag,'Pero may isang bagay na hindi kayang kunin ng *dilim.',.6],[liwanag,'Ang *boses niya.',1.1],
[dasal,'Kumapit siya sa *Diyos.',.6],[dasal,'At *muli siyang kumanta.',.5],[dasal,'Hindi na tungkol sa pusong sawi.',.3],[dasal,'Mga awit na ng *pananampalataya.',1.1],
[paalam,'November 29, 2020. Pumanaw si *April *Boy *Regino sa edad na limampu’t siyam.',1.1],
[jaket,'At sa huling pagkakataon, isinuot sa kanya ang *jacket…',.6],[jaket,'at ang *cap.',1.4],
[rinig,'Kasi ang *tunay *na *idol, hindi nawawala.',.5],[rinig,'*Naririnig mo pa rin siya.',1],
[sabihin,'Kaya kung may *idol ka sa buhay…',.4],[sabihin,'*sabihin mo na sa kanya,',.3],[sabihin,'habang *naririnig ka pa niya.',1.3],
[tanong,'Ano ang *paborito mong kanta ni April Boy?',.4],[tanong,'*I-comment mo.',1.6]];
const COL=new Map([[fame,'#17120f'],[riles,'#e0453a'],[title2,'#ffb347'],[tinda,'#2f5a46'],[amateur,'#24305e'],[japan,'fade'],[sharon,'#e2603a'],[boys,'fade'],[solo,'#ffb347'],[juke,'#e0453a'],[jaket,'fade'],[rinig,'#ffb347'],[sabihin,'#e0453a']]);
const CUT=[],CAP=[];let END=.25;
LINES.forEach(([fn,tx,gap],i)=>{const n=tx.replace(/\*/g,''),s=VO?VO.start[i]:END,e=VO?VO.end[i]:s+(tx?Math.max(.9,n.length/14.2+(n.match(/[.,:?]/g)||[]).length*.16):0);
 let c=CUT.at(-1);if(!c||c[1]!=fn){c=[i?s-.12:0,fn,COL.get(fn)||'fade',[]];CUT.push(c)}c[3].push(s-c[0]);if(tx)CAP.push([s,e+(VO?.12:Math.min(gap,.45)),tx,VO&&VO.words[i]]);END=e+gap});
if(VO)END=VO.total;
/* time of the word that starts with p, in the caption line that starts with l */
function wt(l,p){const c=CAP.find(c=>c[2].replace(/\*/g,'').startsWith(l));return c&&c[3]?c[3][c[2].split(' ').findIndex(w=>w.replace('*','').startsWith(p))]:null}
const sc=n=>CUT.find(c=>c[1].name==n)[0];
const CUE=['Banana','Kamote','Bibingka'].map(w=>wt('Banana',w)-sc('tinda')),JK=['jukebox','jeep','kanto'].map(w=>wt('Sa mga',w)-sc('juke'));
