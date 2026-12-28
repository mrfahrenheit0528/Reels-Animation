"""Shared music and final mix for the reels. A mix_*.py script sets secs, segs, SINK, LIFT and KEY, then runs this file."""
# --- original music: plucked guitar, soft keys pad, bass, light drums in the famous years
M=np.zeros((N+4*sr,2));hz=lambda m:440*2**((m+KEY-69)/12)   # bed moves to the song's key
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
for a,b,ch,lv in secs:
    ch={'maj':maj,'mino':mino}[ch]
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
    for a,b,p,fi,fo in segs:
        i,j=int(a*sr),min(N,int(b*sr));q=so[int(p*sr):int(p*sr)+j-i];q=np.vstack([q,np.zeros((j-i-len(q),2))]);t=np.arange(j-i)/sr;e=np.sqrt(np.clip(t/fi,0,1)*np.clip((t[-1]-t)/fo,0,1))
        G[i:j]+=q*e[:,None];gate[i:j]=np.maximum(gate[i:j],e**2);print(f'song {p:.1f}-{p+b-a:.1f}s -> video {a:.1f}-{b:.1f}s')
    for t0,t1 in SINK:   # song sinks underwater from t0, clear again at t1
        k,m=int(t0*sr),min(N,int(t1*sr));t=np.arange(m-k)/sr;w_=np.minimum(np.clip(t/.8,0,1),np.clip((t[-1]-t)/.3,0,1) if t1<END-1 and (t0,t1) in LIFT else 1)[:,None];G[k:m]=G[k:m]*(1-w_)+bp(G,40,480)[k:m]*w_*1.2
    M=M*np.sqrt(1-gate)[:,None]+G
vo=load(VO)[:N];vo=np.vstack([vo,np.zeros((N-len(vo),2))]);on=np.zeros(N)
for a,b in C['voice']:on[int(max(0,a-.12)*sr):int(b*sr)]=1
n=int(.4*sr);on=np.convolve(np.pad(on,(n//2,n)),np.ones(n)/n,'same')[n//2:n//2+N][:,None]
mu=M*10**(-9*on/20) if not SONG else (M*(1-on)+(M*.5+bp(M,30,330)*.5)*on)*10**(-8.5*on/20);mix=np.tanh((vo*.95+mu+fx*10**(-3*on/20))*1.05)
save(od+'/music.wav',mu);save(od+'/sfx.wav',fx);save(od+'/mix.wav',mix);print('peaks music %.2f sfx %.2f mix %.2f'%(abs(mu).max(),abs(fx).max(),abs(mix).max()))
for c in CC:
    a,b=int(c['t']*sr),int((c['t']+c['d'])*sr);f=lambda x:20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-9);print(f"{c['t']:6.1f} {c['name']:9} music {f(mu):6.1f} sfx {f(fx):6.1f} voice {f(vo*.95):6.1f}")
