"""python3 mix_anak.py song.wav cuts.json outdir [voice.wav] -> sfx.wav, song_edit.wav, mix.wav
All effects are synthesised here. The song edit removes one block of the repeating outro."""
import numpy as np,wave,json,sys
sr=44100;R=np.random.default_rng(7);songf,cj,od=sys.argv[1:4];VO=sys.argv[4] if len(sys.argv)>4 else None;C=json.load(open(cj));END=C['end'];N=int(sr*END)
S={c['name']:c for c in C['cuts']}
def load(f):
    w=wave.open(f);return np.frombuffer(w.readframes(w.getnframes()),'<i2').reshape(-1,2).astype(float)/32768
def save(f,x):
    w=wave.open(f,'wb');w.setparams((2,2,sr,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes())
def bp(x,lo,hi):
    n=len(x);m=1<<int(np.ceil(np.log2(n+1)));q=np.fft.rfft(x,m,axis=0);f=np.fft.rfftfreq(m,1/sr);g=1/np.sqrt(1+(lo/np.maximum(f,1e-3))**6)/np.sqrt(1+(f/hi)**6)
    return np.fft.irfft(q*(g[:,None] if x.ndim>1 else g),m,axis=0)[:n]
T=lambda d:np.arange(int(sr*d))/sr
def nz(d,lo,hi):
    y=bp(R.normal(size=int(sr*d)),lo,hi);return y/(np.abs(y).max()+1e-9)
def ad(d,a=.01,p=3):
    t=T(d);return np.minimum(1,t/a)*(1-t/d)**p
def bell(d,a=.3):
    t=T(d);return np.minimum(1,np.minimum(t,t[::-1])/a)
fx=np.zeros((N,2))
def put(t,y,v,pan=0):
    i=int(t*sr)
    if i<0 or i>=N:return
    y=y[:N-i];fx[i:i+len(y),0]+=y*v*min(1,1-pan);fx[i:i+len(y),1]+=y*v*min(1,1+pan)
# --- instruments
def whoosh(d=.6):
    t=T(d);e=np.sin(np.pi*t/d)**2;a,b,c=nz(d,200,700),nz(d,700,2200),nz(d,2200,6500);k=t/d;return (a*(1-k)+b*np.sin(np.pi*k)+c*k*.6)*e
def pop(f=520):
    t=T(.13);return np.sin(2*np.pi*(f*t+f*3.2*t*t))*ad(.13,.003,2)
def ding(f=1320,d=1.3):
    t=T(d);return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k) for r,a,k in[(1,1,3.5),(2.76,.4,6),(5.4,.2,11)])*np.minimum(1,t/.002)/1.6
def step(hard=0):
    d=.11;return (nz(d,90,420)*.9+nz(d,900,3500)*(.35 if hard else .18))*ad(d,.004,3)
def tick():return nz(.02,2000,8000)*ad(.02,.001,2)
def thump(f=70,d=.5):
    t=T(d);return np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*20))/20*4))*np.exp(-t*8)*np.minimum(1,t/.004)
def clap(d,n):
    y=np.zeros(int(sr*(d+.1)));env=lambda u:min(1,u/.35)*max(0,1-u/d)**.7
    for _ in range(n):
        u=R.uniform(0,d);k=nz(.045,R.uniform(500,900),R.uniform(2200,4200))*ad(.045,.002,3);i=int(u*sr);y[i:i+len(k)]+=k*env(u)*R.uniform(.4,1)
    return y/(np.abs(y).max()+1e-9)
def cheer(d):
    y=nz(d,350,1500)*bell(d,.5);t=T(d)
    for _ in range(12):
        f=R.uniform(330,720);y+=.05*np.sign(np.sin(2*np.pi*f*t+3*np.sin(2*np.pi*5*t+R.uniform(0,6))))*bell(d,.5)*np.sin(np.pi*t/d)
    return bp(y,300,2200)
def cricket(d):
    t=T(d);y=np.zeros(len(t))
    for f,p in[(4300,.93),(4750,1.27)]:
        y+=np.sin(2*np.pi*f*t)*np.clip(np.sin(2*np.pi*27*t),0,1)*((t%p)<.42)
    return y*.5*bell(d,.5)
def birds(d,n):
    y=np.zeros(int(sr*(d+.6)))
    for _ in range(n):
        u=R.uniform(0,d-.5);f=R.uniform(2300,3900)
        for j in range(R.integers(2,5)):
            t=T(.09);k=np.sin(2*np.pi*(f*t+R.uniform(-5000,7000)*t*t))*np.sin(np.pi*t/.09)**2;i=int((u+j*.12)*sr);y[i:i+len(k)]+=k*.7
    return y[:int(sr*d)]*bell(d,.2)
def rain(d):
    y=nz(d,900,7000)*.5
    for _ in range(int(d*28)):
        i=int(R.uniform(0,d-.03)*sr);k=nz(.012,1500,6000)*ad(.012,.001,2);y[i:i+len(k)]+=k*R.uniform(.2,.6)
    return y*bell(d,.5)
def scribble(d):
    t=T(d);return nz(d,2200,7000)*np.clip(np.sin(2*np.pi*4.3*t)+.35*np.sin(2*np.pi*7.1*t),0,1)*bell(d,.05)
def engine(d):
    t=T(d);y=sum(np.sin(2*np.pi*38*h*t+h)*(.8**h) for h in range(1,9))*(1+.4*np.sin(2*np.pi*19*t));y=y/np.abs(y).max()+.25*nz(d,100,600);return y*np.sin(np.pi*t/d)**1.5
def horn():
    k=np.concatenate([T(.16)*0+1,T(.08)*0,T(.26)*0+1]);t=np.arange(len(k))/sr;y=sum(np.sin(2*np.pi*f*h*t)/h for f in(415,523) for h in(1,2,3,4,5));k=np.convolve(k,np.ones(300)/300,'same');return bp(y*k,250,3500)/3.5
def shutter():
    y=np.zeros(int(sr*.2));a=nz(.03,1200,7000)*ad(.03,.001,2);y[:len(a)]+=a;y[int(.07*sr):int(.07*sr)+len(a)]+=a*.7;return y
def paper():
    t=T(.55);return nz(.55,1500,8000)*np.abs(np.sin(2*np.pi*3*t)*np.sin(2*np.pi*11*t+1))*bell(.55,.05)
def crackle(d):
    y=nz(d,300,5000)*.05
    for _ in range(int(d*16)):
        i=int(R.uniform(0,d-.01)*sr);k=nz(.004,1000,8000)*ad(.004,.0005,1);y[i:i+len(k)]+=k*R.uniform(.2,1)
    return y*bell(d,.1)
def tuning(d):
    t=T(d);ph=2*np.pi*np.cumsum(900+700*np.sin(2*np.pi*1.7*t)+400*np.sin(2*np.pi*4.1*t))/sr;return (nz(d,400,3800)*.7+.3*np.sin(ph))*bell(d,.08)
def drop():
    t=T(.16);return np.sin(2*np.pi*(780*t+2600*t*t))*ad(.16,.004,2)
def ring():
    t=T(.7);return (np.sin(2*np.pi*880*t)+np.sin(2*np.pi*1109*t)*.8+.3*np.sin(2*np.pi*1760*t))*(.55+.45*np.sign(np.sin(2*np.pi*20*t)))*bell(.7,.02)/2.1
def room():return nz(6,60,300)
# --- placement. m = line starts inside a scene
def at(n,k=0,o=0):return S[n]['t']+(S[n]['m'][k] if k is not None else 0)+o
def dur(n):return S[n]['d']
def steps(t0,d,w,v=.16,hard=0,pan=lambda u:0):
    u=np.pi/w/2
    while u<d:put(t0+u,step(hard),v*R.uniform(.8,1.1),pan(u/d));u+=np.pi/w
for c in C['cuts'][1:]:
    if c['wipe'] and 0:pass
for a,b in zip(C['cuts'],C['cuts'][1:]):put(b['t']-.34,whoosh(.66 if a['wipe'] else .8),.26 if a['wipe'] else .08)
put(.05,clap(3.2,520),.2);put(.05,cheer(3),.13)
put(at('title',None,.1),crackle(2.5),.16);put(at('title',None,.02),thump(75),.45);put(at('title',None,.36),thump(110,.35),.4);put(at('title',None,.36),pop(300),.2)
f=S['field'];put(f['t'],birds(f['d'],15),.1,-.3);steps(f['t'],2.5,8,.12,pan=lambda u:-.5+u*.4);put(at('field',1),pop(),.25);put(at('field',1,1.4),pop(430),.3)
put(at('dream',0,.6),pop(620),.22,-.4);put(at('dream',1,.5),pop(760),.22,.4)
for i in range(3):put(S['dream']['t']+C['gmk'][i],pop(520+i*130),.28);put(S['dream']['t']+C['gmk'][i],ding([523,659,784][i],.9),.09)
l=S['leave'];put(l['t'],cricket(l['d']),.045,.2);steps(l['t'],2.4,6.4,.2,pan=lambda u:u*.3);steps(l['t']+4.6,4.6,6.4,.2,pan=lambda u:.3+u*.6);put(at('leave',2,1.0),thump(55,.9),.4)
a=S['apart'];put(a['t'],nz(a['d'],150,600)*bell(a['d'],.8),.04);steps(a['t'],a['d'],6,.13,pan=lambda u:.5)
s=S['street'];put(s['t']+.35,pop(400),.28);steps(s['t'],3.4,7,.17,1,lambda u:-.6+u*.3);put(s['t']+.6,engine(5),.17);put(s['t']+2.1,horn(),.14)
b=S['bar'];put(b['t'],nz(b['d'],200,900)*bell(b['d'],.6),.03);put(at('bar',1),pop(),.22);put(at('bar',1,.12),ding(1568,.7),.16);put(at('bar',1,.24),ding(2093,1),.16);put(at('bar',2,2.9),clap(1.6,90),.12)
put(at('alone',1),pop(560),.18,.3);put(at('alone',1,.3),ding(784,1.6),.08)
r=S['room'];put(r['t'],rain(r['d']),.075)
for k in range(4):put(r['t']+k*r['d']/4.6,scribble(r['d']/4.6*.86),.07,.15)
p=S['paper'];put(p['t']+.05,paper(),.17);L1=p['m'][2]-p['m'][1]
for q in C['pics']:put(p['t']+q,shutter(),.3)
put(at('paper',2,.32),thump(65,.8),.5);put(at('paper',2,.35),ding(440,2),.12);put(at('paper',2,.85),scribble(.55),.12)
h=S['home'];put(h['t'],birds(h['d'],12),.085,.3);steps(h['t'],h['m'][1],6,.17,pan=lambda u:.6-u*.4);steps(at('home',2),1,8,.15);put(at('home',2,1.05),nz(.35,150,900)*ad(.35,.03,2),.2)
for i in range(3):put(at('home',2,1.3+i*.45),ding([659,784,988][i],1.4),.06)
d=S['read'];put(d['t']+.35,paper(),.13,-.2);put(at('read',1),paper(),.09,-.2)
for i in range(3):put(at('read',2,.35+i*.75),drop(),.13,-.2+i*.1)
v=S['vigil'];put(at('vigil',1,.2),thump(50,1.2),.3);put(at('vigil',1,.4),crackle(v['d']-v['m'][1]-.4),.07);put(at('vigil',2),ding(330,3),.09)
c=S['contest'];put(c['t']+.1,clap(3,330),.13);put(at('contest',1),pop(),.25);put(at('contest',1,.05),ding(1047,1.1),.12);put(at('contest',2,.1),thump(60,.8),.35)
put(at('contest',3,-.1),nz(.05,300,6000)*ad(.05,.001,2),.4);put(at('contest',3),clap(c['d']-c['m'][3],1000),.22);put(at('contest',3),cheer(c['d']-c['m'][3]),.15)
w=S['walkoff'];put(at('walkoff',0,.3),whoosh(1.6),.07);put(at('walkoff',1,.15),thump(48,1.1),.7);put(at('walkoff',1,.1),whoosh(.8),.35);put(at('walkoff',1,.35),ding(1047,1.8),.13)
q=S['radio'];put(q['t']+.1,tuning(1.3),.17);put(q['t']+1.4,engine(3.2),.09)
o=S['world'];n1=o['m'][1]
for i in range(26):put(o['t']+.3+n1*.48*(i/26)**.7,tick(),.16)
for i in range(12):put(o['t']+n1*(.55+.3*(i/12)**.7),tick(),.16)
put(o['t']+.2,pop(),.2);put(o['t']+n1*.55,pop(640),.2)
for i in range(6):put(at('world',1,i*.2),pop(450+i*70),.2,(-.4 if i%2==0 else .4))
put(at('world',2),thump(62,.8),.5);put(at('world',2,.1),ding(880,2),.12)
t_=S['tribute'];put(t_['t'],nz(t_['d'],120,500)*bell(t_['d'],1),.035);put(t_['t']+.6,ding(523,3.5),.12)
for i in range(2):put(at('listen',1,.6+i*.75),drop(),.12,.5)
k=S['call'];u=0
while u<k['m'][1]-.3:put(k['t']+u+.05,ring(),.16);u+=1.4
put(at('call',1),nz(.04,500,4000)*ad(.04,.001,2),.3)
for i in range(3):put(at('call',1,.25+i*.3),ding([784,988,1175][i],1.2),.08)
z=S['outro']
for i,x in enumerate((.2,.3,.45)):put(z['t']+x,pop(420+i*120),.26)
put(at('outro',1),pop(760),.28);put(at('outro',1,.05),ding(1568,1.4),.16)
# --- song edit: find the best invisible cut in the repeating outro
s=load(songf);mo=s.mean(1);hop=2205
sp=np.array([np.abs(np.fft.rfft(mo[i:i+4410]*np.hanning(4410)))[8:300] for i in range(0,len(mo)-4410,hop)]);sp=np.log(sp+.05);sp-=sp.mean(1,keepdims=True)
last=np.where(np.sqrt(np.convolve(mo**2,np.ones(4410)/4410,'same'))>.004)[0][-1]/sr
if VO:OFS,AS=np.arange(55,last-END-.5,.05),np.arange(60,min(150,END-15),.25)   # drop one verse, start a little into the intro
else:OFS,AS=np.arange(last-END-3.2,last-END-1.5,.05),np.arange(164,184,.25)
best=(-9,)
for of in OFS:
    for a in AS:
        i,j=int(a*20),int(round((a+of)*20))
        if j+30>=len(sp):continue
        A,B=sp[i-30:i+30].ravel(),sp[j-30:j+30].ravel();g=(A*B).sum()/np.sqrt((A*A).sum()*(B*B).sum())
        if g>best[0]:best=(g,a,of)
g,a,of=best;i=int(a*sr);w_=6000;ref=mo[i-w_:i+w_];cand=[(np.dot(ref,mo[int((a+of)*sr)+e-w_:int((a+of)*sr)+e+w_]),e) for e in range(-2205,2206,3)];e=max(cand)[1]
j=int((a+of)*sr)+e;F=int(.12*sr);k=np.linspace(0,1,F)[:,None]
ed=np.vstack([s[:i],s[i:i+F]*np.cos(k*np.pi/2)+s[j:j+F]*np.sin(k*np.pi/2),s[j+F:]]);s0=max(0,int((last+1.0-(j-i)/sr-END)*sr)) if VO else 0;ed=np.vstack([ed[s0:],np.zeros((N,2))])[:N];ed[:4410]*=np.linspace(0,1,4410)[:,None]
print(f'song sound ends {last:.1f}s; cut at {a:.2f}s -> {j/sr:.2f}s, similarity {g:.2f}; song starts {s0/sr:.1f}s in; edit ends {(last-(j-i)/sr-s0/sr):.1f}s of {END:.1f}s')
# --- song treatments and volume moves
k,z,w,c,q,o,v,d,h=[S[n] for n in('call','outro','walkoff','contest','radio','world','vigil','read','home')]
lp=bp(ed,40,700);tel=bp(ed,450,2600)*1.5
def ramp(pts):return np.interp(np.arange(N)/sr,[p[0] for p in pts],[p[1] for p in pts])
g=[(0,.55),(8.2,.6)];tt=S['title']['t']
db=[(0,-5),(tt-.2,-5),(tt+.4,0),(S['field']['t'],-1),(S['field']['t']+1,-6),(at('paper',2,-.4),-6),(at('paper',2,.4),-1),(h['t'],-3),(h['t']+1,-6),(at('home',2),-5),(at('home',2,1.2),-1.5),(d['t']-.2,-3),(d['t']+1,-6),(at('read',2,-.2),-6),(at('read',2,1),-1),(v['t'],-4),(c['t']-.3,-5),(c['t']+.5,-8),(at('contest',3),-10),(w['t'],-7),
 (at('walkoff',1),-7),(at('walkoff',1,.3),-2),(q['t'],-3),(q['t']+1.6,-1),(o['t']+.5,-3.5),(at('world',2),-1),(t_['t'],-3),(S['listen']['t'],-4),(k['t'],-6),(at('call',1),-5),(at('call',1,1),-1),(z['t']+.5,-3),(END-2.5,-1),(END,-1)]
vol=10**(ramp(db)/20)[:,None]
m1=ramp([(0,0),(at('vigil',1),0),(at('vigil',1,.6),1),(c['t']-.6,1),(c['t'],0),(w['t'],0),(w['t']+.8,1),(at('walkoff',1),1),(at('walkoff',1,.25),0),(END,0)])[:,None]
m2=ramp([(0,0),(q['t'],0),(q['t']+.15,1),(q['t']+1.9,1),(q['t']+2.3,0),(END,0)])[:,None]
song=(ed*(1-m1)*(1-m2)+lp*m1*(1-m2)*1.1+tel*m2)*vol*np.minimum(1,(N-np.arange(N))/(sr*.9))[:,None]
fx*=1.9;fx=np.tanh(fx*.9)/.9;mix=song*.62+fx*.8;
if VO:
    vo=load(VO)[:N];vo=np.vstack([vo,np.zeros((N-len(vo),2))])
    on=np.zeros(N)
    for a,b in C['voice']:on[int(max(0,a-.12)*sr):int(b*sr)]=1
    n=int(.35*sr);on=np.convolve(np.pad(on,(n//2,n)),np.ones(n)/n,'same')[n//2:n//2+N]   # smooth ducking
    on=on[:,None];sg=song*.62;low=bp(sg,30,330);sg=sg*(1-on)+(sg*.55+low*.45)*on       # leave room for speech
    mix=vo*.95+sg*10**(-9.5*on/20)*1.25+fx*.8*10**(-3*on/20)
    song=sg*10**(-9.5*on/20)*1.25/.62
mix=np.tanh(mix*1.05)
save(od+'/sfx.wav',fx*.8);save(od+'/song_edit.wav',song*.62);save(od+'/mix.wav',mix)
print('peaks song %.2f sfx %.2f mix %.2f'%(abs(song*.62).max(),abs(fx*.8).max(),abs(mix).max()))
for c in C['cuts']:
    a,b=int(c['t']*sr),int((c['t']+c['d'])*sr);f=lambda x:20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-9);print(f"{c['t']:6.1f} {c['name']:8} song {f(song*.62):6.1f}  sfx {f(fx*.8):6.1f}"+(f"  voice {f(vo*.95):6.1f}" if VO else ''))
