"""python3 mix_april3.py cuts.json outdir voice.wav song.wav instrumental.wav -> mix.wav
Version 3: only the real song, start to end (no made-up music). Instruments under the voice; the singer comes in between the lines."""
import sys,os
cj,od,vf,sg,ins=sys.argv[1:6];HERE=os.path.dirname(os.path.abspath(__file__));sys.argv=['x',cj,od,vf]
exec(open(HERE+'/mix_april.py').read().split('# --- original music')[0])
import librosa
so=load(sg);no=load(ins);n=min(len(so),len(no));so,no=so[:n],no[:n];vx=so-no
g=10**(-17/20)/np.sqrt((so[20*sr:270*sr]**2).mean());no=no*g;vx=vx*g
bt=librosa.beat.beat_track(y=librosa.resample(so.mean(1).astype('float32'),orig_sr=sr,target_sr=22050),sr=22050,units='time')[1]
near=lambda t:bt[np.argmin(abs(bt-t))]
X=lambda n:S[n]['t'];ti=X('title2')+.04;bo=X('boys')+.27
o1=30.51-ti;o2=127.85-bo;o3=272.3-END                  # song time minus video time in each part
def join(t,a,b):                                       # move the cut so it sits on a beat, and nudge the next part onto that beat
    s=near(t+a);t=s-a;return t,near(t+b)-t
c1,o2=join(ti+2.51,o1,o2);c2,o3=join(X('balita')+.05,o2,o3)
I=np.zeros((N,2));Vv=np.zeros((N,2))
for a,b,o,fi,fo in[(0,c1,o1,1.2,.03),(c1,c2,o2,.03,.03),(c2,END,o3,.03,.4)]:
    i,j=int(max(0,a-fi/2 if a else 0)*sr),min(N,int((b+(fo/2 if b<END else 0))*sr));p=int((i/sr+o)*sr);t=np.arange(j-i)/sr;e=np.sqrt(np.clip(t/fi,0,1)*np.clip((t[-1]-t)/fo,0,1))[:,None]
    I[i:j]+=no[p:p+j-i]*e;Vv[i:j]+=vx[p:p+j-i]*e;print(f'song {i/sr+o:.1f}-{j/sr+o:.1f}s -> video {i/sr:.1f}-{j/sr:.1f}s')
def curve(pts):
    t=np.arange(N)/sr;return 10**(np.interp(t,[p[0] for p in pts],[p[1] for p in pts])/20)[:,None]
pa=X('paalam');rn=X('rinig');sad=curve([(0,0),(X('balita')-.1,0),(X('balita')+2,-3),(at('liwanag',1)-1,-3),(at('liwanag',1),0),(pa-.6,-1),(pa+1.5,-6),(rn-1,-5),(rn+1.5,0),(END,0)])
vo=load(vf)[:N];vo=np.vstack([vo,np.zeros((N-len(vo),2))]);on=np.zeros(N)
for a,b in C['voice']:on[int(max(0,a-.15)*sr):int((b+.1)*sr)]=1
sm=lambda x,d:np.convolve(np.pad(x,(int(d*sr)//2,int(d*sr))),np.ones(int(d*sr))/int(d*sr),'same')[int(d*sr)//2:int(d*sr)//2+N]
on=sm(on,.4)[:,None];sing=np.zeros(N)                   # singer only at the title and the very end, so words never cut in and out
for a,b in[(C['voice'][0][0]*0+ti-.35,X('walo')-.1)]:sing[int(a*sr):int(b*sr)]=1
sing=sm(sing,.25)[:,None]
mu=(I*sad)*10**(-6.5*on/20)+Vv*sing*(1-on)
mix=np.tanh((vo*.95+mu+fx*.85*10**(-3*on/20))*1.05);save(od+'/mix.wav',mix);save(od+'/music.wav',mu)
q=lambda x,a,b:20*np.log10(np.sqrt((x[int(a*sr):int(b*sr)]**2).mean())+1e-9)
print('joins',round(c1,2),round(c2,2),'peak',abs(mix).max())
for c in CC:print(f"{c['t']:6.1f} {c['name']:9} music {q(mu,c['t'],c['t']+c['d']):6.1f} voice {q(vo,c['t'],c['t']+c['d']):6.1f}")
