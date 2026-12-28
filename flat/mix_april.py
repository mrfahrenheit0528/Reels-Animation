"""python3 mix_april.py cuts.json outdir voice.wav [song.wav] -> music.wav, sfx.wav, mix.wav
Music is an original bed made here (no April Boy song). Effects reuse the instruments in mix_anak.py."""
import sys,os
cj,od,vf=sys.argv[1:4];SONG=sys.argv[4] if len(sys.argv)>4 else None;sys.argv=['x','-',cj,od,vf]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'mix_anak.py')).read().split('# --- placement')[0])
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
CC=C['cuts']
for a,b in zip(CC,CC[1:]):put(b['t']-.34,whoosh(.66 if a['wipe'] else .8),.24 if a['wipe'] else .07)
put(.1,ding(330,3),.09);put(at('wake',1),ding(523,1.6),.09);put(at('wake',2),ding(659,1.6),.09)
f=S['fame'];put(f['t'],clap(f['d'],700),.17);put(f['t'],cheer(f['d']),.13)
for i in range(5):put(f['t']+.5+i*.22,pop(450+i*60),.16)
r=S['riles'];put(r['t'],tr(3.6),.3,.1);put(r['t']+.3,horn()*.6,.1)
t=S['title2'];put(t['t']+.05,thump(75),.5);put(t['t']+.38,thump(110,.35),.4);put(t['t']+.38,ding(784,2),.12)
w=S['walo'];put(w['t'],birds(w['d'],8),.07);put(at('walo',1,.25),pop(),.26);put(at('walo',1,.42),ding(988,1),.12)
q=S['tinda'];put(q['t'],tr(3.4),.13);steps(q['t'],q['m'][1],7,.15)
for i in range(3):put(q['t']+C['cue'][i],pop(480+i*110),.26)
steps(at('tinda',2),.8,8,.12);chord([659,784,988],1.4,.06,at('tinda',2,1))
g=S['grade6'];put(g['t']+.2,scribble(.5),.1);put(g['t']+.95,scribble(.5),.12)
put(at('mikropono',1),thump(60,.9),.45);chord([523,659,784,1047],2.2,.08,at('mikropono',1,.05))
a=S['amateur'];put(a['t']+.1,clap(2.2,220),.14);put(a['t']+.45,pop(),.22);put(a['t']+3,clap(max(.6,a['d']-3.1),330),.15)
j=S['japan'];put(j['t'],nz(j['d'],150,700)*bell(j['d'],.7),.045);steps(j['t'],j['m'][1],6.5,.14);put(j['t']+1.2,pop(400),.25);put(j['t']+1.3,ding(587,1.6),.09);put(at('japan',1,.2),pop(620),.2)
u=S['sulat'];put(u['t'],nz(u['d'],300,900)*bell(u['d'],.6),.025)
for k in range(4):put(u['t']+k*.83,scribble(.7),.08,.15)
put(at('sulat',1),pop(),.2);chord([659,784,988],1.8,.07,at('sulat',1,.1))
put(at('sharon',0,.15),pop(350),.2);put(at('sharon',1),clap(S['sharon']['d']-S['sharon']['m'][1],420),.2);put(at('sharon',1),ding(1047,1.8),.15)
b=S['boys']
for i in range(3):put(b['t']+.2+i*.35,pop(420+i*110),.22)
put(at('boys',1),clap(1.9,700),.2);put(at('boys',1),cheer(1.9),.15)
for i in(1,2):put(at('solo',i),nz(.05,300,5000)*ad(.05,.001,2),.3);put(at('solo',i,.03),pop(500+i*80),.2)
put(at('solo',4),thump(62,.8),.55);put(at('solo',4),clap(2.2,900),.2);put(at('solo',4),cheer(2.2),.16)
x=S['juke'];put(x['t']+.1,nz(.05,300,4000)*ad(.05,.001,2),.25);put(x['t']+C['jk'][1]-.1,engine(1.6),.16);put(x['t']+C['jk'][1]+.25,horn(),.12)
c=S['caps'];put(c['t'],clap(c['d'],900),.13);put(c['t'],cheer(c['d']),.1)
for i in range(5):put(c['t']+.4+i*.8,whoosh(.4),.13,(-.4,.4)[i%2])
put(at('caps',1),pop(),.26);put(at('caps',1,.05),ding(1175,1.8),.14)
n=S['balita'];put(n['t'],rain(n['d']),.06);put(at('balita',1,-.1),thump(45,1.4),.6)
for i in range(3):put(at('balita',1,.7+i*.85),heart(),.3)
l=S['laban'];put(l['t'],rain(l['m'][1]+.7),.13);steps(l['t'],l['m'][1],5,.2);chord([523,659,784,1047],2.4,.08,at('laban',1,.2));put(at('laban',1,.3),birds(1.6,5),.07)
d=S['dilim'];put(d['t'],clap(at('dilim',1)-d['t']+.6,300),.09);put(at('dilim',1,.4),thump(42,1.6),.4);put(at('dilim',2,.2),thump(48,1),.5);put(at('dilim',3,.2),thump(42,1.3),.5)
for i in range(7):put(at('dilim',1,1.2+i*.95),heart(),.22)
put(at('lugmok',1,-.2),nz(1.6,100,500)*bell(1.6,.6),.05);put(at('lugmok',2),thump(40,1.6),.5)
put(at('liwanag',1),thump(60,1),.4);chord([392,523,659,784,1047],3,.08,at('liwanag',1,.05))
put(at('dasal',1),ding(784,2.4),.08);chord([523,659,784],2.6,.07,at('dasal',3,.2))
p=S['paalam'];put(p['t']+.1,ding(262,4),.12);put(p['t']+3.6,ding(392,4),.08)
put(at('jaket',0,.2),nz(.6,300,2500)*bell(.6,.25),.09);put(at('jaket',1,.5),nz(.12,150,900)*ad(.12,.004,2),.35);chord([523,784],3.5,.07,at('jaket',1,.7))
i_=S['rinig'];put(i_['t']+.4,engine(4.5),.09);put(at('sabihin',1,-.2),nz(.01,200,400),.0);steps(at('sabihin',1,-.2),1,7,.13)
chord([659,784,988],2.4,.07,at('sabihin',2,.7))
o=S['tanong']
for k in range(3):put(o['t']+.15+k*.16,pop(420+k*120),.22)
put(at('tanong',1),pop(760),.28);put(at('tanong',1,.05),ding(1568,1.4),.15)
fx*=1.9;fx=np.tanh(fx*.9)/.9*.8
# --- original music: plucked guitar, soft keys pad, bass, light drums in the famous years
M=np.zeros((N+4*sr,2));KEY=-3 if SONG else 0;hz=lambda m:440*2**((m+KEY-69)/12)   # bed moves to the song's key
def pluck(m,d=2.4):
    p=max(2,int(sr/hz(m)));n=int(sr*d);b=R.uniform(-1,1,p);b=(b+np.roll(b,1)+np.roll(b,2))/3;y=np.empty(n)
    for i in range(0,n,p):y[i:i+p]=b[:min(p,n-i)];b=.996*(.5*b+.5*np.roll(b,1))
    return y*np.linspace(1,0,n)**1.2
def padn(m,d):
    t=T(d);return sum(np.sin(2*np.pi*hz(m)*h*(1+e)*t)/h**2.2 for h in(1,2,3) for e in(-.0016,.0016))*bell(d,min(.7,d/3))*.3
def add(t,y,v,pan=0):
    i=int(t*sr)
    if 0<=i<N:M[i:i+len(y),0]+=y[:len(M)-i]*v*(1-max(0,pan));M[i:i+len(y),1]+=y[:len(M)-i]*v*(1+min(0,pan))
maj=[[50,57,62,66,69],[47,54,59,62,66],[43,55,59,62,67],[45,52,57,61,64]];mino=[[47,54,59,62,66],[43,50,59,62,67],[40,52,55,59,64],[42,49,54,57,61]]
X=lambda n:S[n]['t'];secs=[(0,X('fame'),mino,0),(X('fame'),X('riles'),maj,2),(X('riles'),X('title2'),mino,1),(X('title2'),X('mikropono'),maj,1),(X('mikropono'),at('mikropono',1),mino,0),(at('mikropono',1),X('japan'),maj,1),(X('japan'),X('sharon'),mino,1),(X('sharon'),X('boys'),maj,1),(X('boys'),X('balita'),maj,2),(X('balita'),at('laban',1),mino,0),(at('laban',1),at('dilim',1),maj,1),(at('dilim',1),at('liwanag',1),mino,0),(at('liwanag',1),X('paalam'),maj,1),(X('paalam'),X('rinig'),mino,0),(X('rinig'),END,maj,1)]
for a,b,ch,lv in secs:
    n=max(1,round((b-a)/(8*.29)));bar=(b-a)/n;st=bar/8    # whole bars, so every change lands on a scene
    for q in range(n):
        c=ch[q%4]
        for m in c[1:4]:add(a+q*bar,padn(m,bar+.5),[.05,.045,.05][lv])
        for k in range(8):
            if lv==0 and k%2:continue
            add(a+q*bar+k*st,pluck(c[[0,2,3,4,3,2,4,3][k]]),(.3 if k==0 else .19)*(1.0 if lv else .85),[-.2,.25][k%2])
        if lv:
            for k in((0,4) if lv==1 else(0,3,4,6)):y=T(st*1.8);add(a+q*bar+k*st,(np.sin(2*np.pi*hz(c[0]-12)*y)+.3*np.sin(4*np.pi*hz(c[0]-12)*y))*ad(st*1.8,.01,1.3),.17)
        if lv==2:
            for k in(0,4):add(a+q*bar+k*st,thump(52,.3),.3)
            for k in(2,6):add(a+q*bar+k*st,nz(.16,500,5000)*ad(.16,.002,3),.13)
            for k in range(8):add(a+q*bar+k*st,nz(.04,6000,12000)*ad(.04,.001,3),.045,.3)
M=M[:N];M*=np.minimum(1,(END-np.arange(N)/sr)/1.4)[:,None];M/=np.sqrt((M**2).mean());M*=10**(-19/20)
if SONG:   # (video start, video end, song time at start, fade in, fade out); the bed fills the gaps
    so=load(SONG);act=np.sqrt((so[20*sr:270*sr]**2).mean());so=so*10**(-18.5/20)/act;G=np.zeros((N,2));gate=np.zeros(N)
    ti=X('title2')+.04;bo=X('boys')+.27;sw=ti+2.51;segs=[(X('fame')-.1,sw,30.51-(ti-X('fame')+.1),.25,.12),(sw,X('balita')+2.4,127.85-(bo-sw),.12,2.2),(at('liwanag',1),X('paalam')+1,184.88,.5,2.2),(X('rinig')-.2,END,272.3-(END-X('rinig')+.2),.7,.3)]
    for a,b,p,fi,fo in segs:
        i,j=int(a*sr),min(N,int(b*sr));q=so[int(p*sr):int(p*sr)+j-i];q=np.vstack([q,np.zeros((j-i-len(q),2))]);t=np.arange(j-i)/sr;e=np.sqrt(np.clip(t/fi,0,1)*np.clip((t[-1]-t)/fo,0,1))
        G[i:j]+=q*e[:,None];gate[i:j]=np.maximum(gate[i:j],e**2);print(f'song {p:.1f}-{p+b-a:.1f}s -> video {a:.1f}-{b:.1f}s')
    k=int((X('balita')-.2)*sr);m=min(N,k+int(2.7*sr));w_=np.clip(np.arange(m-k)/sr/.9,0,1)[:,None];G[k:m]=G[k:m]*(1-w_)+bp(G,40,480)[k:m]*w_*1.2   # sinks underwater when the news comes
    M=M*np.sqrt(1-gate)[:,None]+G
vo=load(VO)[:N];vo=np.vstack([vo,np.zeros((N-len(vo),2))]);on=np.zeros(N)
for a,b in C['voice']:on[int(max(0,a-.12)*sr):int(b*sr)]=1
n=int(.4*sr);on=np.convolve(np.pad(on,(n//2,n)),np.ones(n)/n,'same')[n//2:n//2+N][:,None]
mu=M*10**(-9*on/20) if not SONG else (M*(1-on)+(M*.5+bp(M,30,330)*.5)*on)*10**(-8.5*on/20);mix=np.tanh((vo*.95+mu+fx*10**(-3*on/20))*1.05)
save(od+'/music.wav',mu);save(od+'/sfx.wav',fx);save(od+'/mix.wav',mix);print('peaks music %.2f sfx %.2f mix %.2f'%(abs(mu).max(),abs(fx).max(),abs(mix).max()))
for c in CC:
    a,b=int(c['t']*sr),int((c['t']+c['d'])*sr);f=lambda x:20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-9);print(f"{c['t']:6.1f} {c['name']:9} music {f(mu):6.1f} sfx {f(fx):6.1f} voice {f(vo*.95):6.1f}")
