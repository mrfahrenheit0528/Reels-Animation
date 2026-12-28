"""python3 mix_francis.py cuts.json outdir voice.wav [song.wav] -> music.wav, sfx.wav, mix.wav"""
import sys,os
cj,od,vf=sys.argv[1:4];SONG=sys.argv[4] if len(sys.argv)>4 else None;sys.argv=['x','-',cj,od,vf];HERE=os.path.dirname(os.path.abspath(__file__))
exec(open(HERE+'/mix_anak.py').read().split('# --- placement')[0])
def at(n,k=0,o=0):return S[n]['t']+(S[n]['m'][k] if k is not None else 0)+o
def steps(t0,d,w,v=.16,pan=lambda u:0):
    u=np.pi/w/2
    while u<d:put(t0+u,step(),v*R.uniform(.8,1.1),pan(u/d));u+=np.pi/w
def tr(d):   # passing train
    t=T(d);y=nz(d,60,500)*.7
    for i in range(int(d/.19)):
        k=nz(.07,200,1600)*ad(.07,.002,3);j=int((i*.19+(.07 if i%2 else 0))*sr);k=k[:len(y)-j];y[j:j+len(k)]+=k*.8
    return y*np.sin(np.pi*t/d)**1.4
def heart():
    y=np.zeros(int(sr*.6));a=thump(52,.28);y[:len(a)]+=a;j=int(.2*sr);y[j:j+len(a)]+=a*.7;return y
def chord(fs,d=2,v=.07,t0=0):
    for i,f in enumerate(fs):put(t0+i*.07,ding(f,d),v)
CC=C['cuts'];X=lambda n:S[n]['t']
for a,b in zip(CC,CC[1:]):put(b['t']-.34,whoosh(.66 if a['wipe'] else .8),.24 if a['wipe'] else .07)
def snare(t0,n,v=.1):
    for i in range(n):put(t0+i*.115,nz(.09,300,5000)*ad(.09,.001,3),v*(1 if i%4 else 1.6))
put(X('libing'),birds(4.8,5),.05);put(X('libing')+.2,nz(4.6,100,500)*bell(4.6,1),.05);snare(X('libing')+.5,13,.07);snare(X('libing')+3.2,13,.07);put(at('libing',1),ding(392,3),.09)
for k in(0,1):put(at('sino',k),pop(400+k*90),.22);put(at('sino',k,.75),thump(70,.4),.45);put(at('sino',k,.75),nz(.05,300,5000)*ad(.05,.001,2),.25)
put(at('sino',2),thump(60,.9),.6);put(at('sino',2),cheer(2),.12);put(at('sino',2),clap(2,500),.15)
t=X('title3');put(t+.05,thump(75),.5);put(t+.38,thump(110,.35),.4);put(t+.38,ding(784,2),.1)
for i in range(6):put(at('pamilya',1,.1+i*.62),shutter(),.2,R.uniform(-.5,.5))
put(at('pamilya',1,.1),pop(),.2);put(at('pamilya',1,.4),pop(640),.2)
def beat(a,b,v=1):   # original boom-bap for the dance scene
    q=.33;n=int((b-a)/q)
    for i in range(n):
        put(a+i*q,(thump(55,.3) if i%2==0 else nz(.13,400,5000)*ad(.13,.002,3)),(.34 if i%2==0 else .17)*v);put(a+i*q+q/2,nz(.03,6000,12000)*ad(.03,.001,3),.07*v)
y=S['sayaw'];beat(y['t']+.1,y['t']+y['d']-.2,.75)
for i in range(4):put(at('sayaw',1,.05+i*.42),whoosh(.4),.2,(-.4,.4)[i%2])
put(at('sayaw',1),cheer(1.8),.12)
put(X('yo')+.1,pop(400),.25);put(X('yo')+.3,thump(70),.4);put(at('yo',1,.2),pop(),.24);put(at('yo',1,.7),pop(660),.2);put(at('yo',1,.75),ding(1047,1.4),.1)
b=S['kababayan'];put(b['t'],clap(4.6,900),.12);put(at('kababayan',1),cheer(1.9),.16);put(at('kababayan',1),thump(62,.8),.5)
for k in(2,3):put(at('kababayan',k),pop(430),.2);put(at('kababayan',k,.75),thump(70,.4),.4);put(at('kababayan',k,.75),nz(.05,300,5000)*ad(.05,.001,2),.22)
put(at('kababayan',4),nz(2.5,150,900)*bell(2.5,.8),.05);chord([392,494,587,784],2.6,.08,at('kababayan',4,.1))
k_=S['kaleido']
for i in range(3):put(k_['t']+.9+i*.18,ding([784,988,1175][i],1.2),.09)
put(at('kaleido',1),thump(60,1),.5);put(at('kaleido',1),whoosh(.9),.2)
for i in range(8):put(at('kaleido',1,.1+i*.09),ding([784,880,988,1175,1319,1568,1760,1976][i],.9),.045,-.7+i*.2)
for i in range(6):put(at('kaleido',2,i*.12),pop(420+i*70),.17,-.5+i*.2)
put(X('damit')+.05,pop(),.2)
for i in range(3):put(at('damit',1,i*.3),pop(440+i*90),.2)
put(at('damit',1,2.1),shutter(),.25);chord([784,988,1175],1.2,.06,at('damit',1,2.6))
h_=S['tanghali'];put(h_['t'],tuning(.5),.1);put(h_['t']+.4,clap(h_['d']-.6,260),.07)
for i in range(6):put(h_['t']+.6+i*.77,nz(.03,2500,7000)*ad(.03,.001,2)+0,.05,R.uniform(-.5,.5))
put(at('tanghali',1),cheer(1.6),.13);put(at('tanghali',1),clap(1.6,420),.13)
q=S['teks']
for i in range(20):put(q['t']+1.6+i*.118,tick(),.12)
put(q['t']+4.05,ding(1175,.7),.12);put(at('teks',1,-.1),thump(45,1.4),.6);put(at('teks',1,-.1),rain(q['t']+q['d']-at('teks',1)+.1),.06)
for i in range(4):put(at('dugo',0,.1+i*.8),heart(),.28)
put(at('dugo',1),thump(52,.8),.45)
for i in range(3):put(at('dugo',1,.25+i*.28),drop(),.1)
for i in range(6):put(at('dugo',2,.1+i*.1),step(),.2,-.5+i*.2)
chord([523,659,784],2,.07,at('dugo',2,.4))
w=S['wala'];put(w['t'],nz(w['d'],1500,6000)*bell(w['d'],.3),.02)
for i in range(24):put(w['t']+.3+w['d']*.6*(i/24)**.8,tick(),.13)
B=S['balik'];put(B['t']+1.9,nz(2.4,150,900)*bell(2.4,.5),.12);snare(at('balik',1,-1.5),13,.1)
put(at('balik',1),thump(60,1),.6);put(at('balik',1),cheer(2.4),.2);put(at('balik',1),clap(3,1200),.22);put(at('balik',2),pop(),.15);put(at('balik',3),cheer(2.2),.18);put(at('balik',3),clap(B['t']+B['d']-at('balik',3),2600),.3)
put(at('album',2),thump(42,1.4),.4);put(at('album',2,.8),heart(),.25);put(at('album',3),thump(58,.9),.35);chord([392,494,587,784],2.6,.08,at('album',3,.05))
p=X('paalam3');put(p+.1,ding(262,4),.12);put(p+3.2,ding(392,4),.08)
put(at('elyb',0,.3),nz(.03,500,4000)*ad(.03,.001,2),.2);put(at('elyb',1,.2),pop(),.18);chord([523,659,784],2.4,.07,at('elyb',1,.3))
put(X('medalya')+.05,ding(1568,2),.12);put(X('medalya')+.1,clap(2.3,420),.14);put(at('medalya',1),heart(),.35);put(at('medalya',1,.8),heart(),.3);chord([392,587,784],2.4,.08,at('medalya',2))
put(X('bayani')+.2,step(1),.3);put(at('bayani',1),thump(58,.9),.35);put(at('bayani',2),thump(62,.9),.45);chord([392,494,587,784,988],3,.08,at('bayani',2));put(at('bayani',2,.4),cheer(2.2),.1);put(at('bayani',2,.4),clap(2.4,600),.12)
o=S['tanong3']
for k in range(3):put(o['t']+.15+k*.16,pop(420+k*120),.22)
put(at('tanong3',1),pop(760),.28);put(at('tanong3',1,.05),ding(1568,1.4),.15)
fx*=1.9;fx=np.tanh(fx*.9)/.9*.8
# maj/mino are the chord sets in music_bed.py
KEY=5 if SONG else 0;r2=at('sino',2)
secs=[(0,X('sino'),'mino',0),(X('sino'),r2,'mino',0),(r2,X('pamilya'),'maj',2),(X('pamilya'),X('kababayan'),'maj',1),(X('kababayan'),X('kaleido'),'maj',2),(X('kaleido'),X('teks'),'maj',2),(X('teks'),at('dugo',2),'mino',0),(at('dugo',2),X('wala'),'maj',0),(X('wala'),at('balik',1),'mino',0),(at('balik',1),X('album'),'maj',2),(X('album'),at('album',3),'mino',0),(at('album',3),X('paalam3'),'maj',1),(X('paalam3'),X('medalya'),'mino',0),(X('medalya'),END,'maj',1)]
ti=X('title3')+.04;sw=ti+2.52;k1=at('kaleido',1);b1=at('balik',1)
segs=[(r2-.05,sw,67.2-(ti-r2+.05),.1,.12),(sw,X('teks')+2.4,148.8-(k1-sw),.12,2),(b1-.05,X('paalam3')+.3,67.15,.05,1.6),(X('medalya')-.2,END,247-(END-X('medalya')+.2),.7,.9)]
SINK=[(X('teks')-.2,X('teks')+2.4),(X('album')+.2,at('album',3))];LIFT=[SINK[1]]
exec(open(HERE+'/music_bed.py').read())
