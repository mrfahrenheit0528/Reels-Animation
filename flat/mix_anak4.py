"""python3 mix_anak4.py cuts.json outdir old_voice.wav old_sfx.wav song.wav -> mix.wav (with one short part of the song), mix_nosong.wav
New sampled-instrument music from band.py; the song plays once, on the radio, 6.3 s of pause was added there."""
import sys,json,numpy as np,soundfile as sf
from band import play
cj,od,vf,ff,sg=sys.argv[1:6];C=json.load(open(cj));END=C['end'];sr=44100;N=int(END*sr);A={c['name']:c['t'] for c in C['cuts']};D=6.3
def rd(p):
    x,r=sf.read(p,always_2d=True);assert r==sr;return x if x.shape[1]==2 else np.repeat(x,2,1)
def widen(x,t):                                          # put D seconds of silence at t, with short fades around it
    k=int(t*sr);f=int(.12*sr);x=x.copy();x[k-f:k]*=np.linspace(1,0,f)[:,None];y=np.vstack([x[:k],np.zeros((int(D*sr),2)),x[k:]]);y=y[:N];return np.vstack([y,np.zeros((N-len(y),2))])
vo=widen(rd(vf),132.15);fx=widen(rd(ff),132.15)
on=np.zeros(N)
for a,b in C['voice']:on[int(max(0,a-.15)*sr):int((b+.1)*sr)]=1
w=int(.4*sr);on=np.convolve(np.pad(on,(w//2,w)),np.ones(w)/w,'same')[w//2:w//2+N][:,None]
R0=128.15;R1=R0+10.25                                    # where the song sits
def bed(gap):
    s=[(0,A['title'],'piano'),(A['title'],A['dream'],'guitar'),(A['dream'],A['leave'],'guitar'),(A['leave'],A['street'],'strings'),(A['street'],A['alone'],'band'),(A['alone'],A['paper'],'piano'),(A['paper'],A['home'],'guitar'),(A['home'],A['read'],'hope'),(A['read'],A['contest'],'strings'),(A['contest'],A['walkoff']-.1,'band'),(A['walkoff'],R0-.5,'piano')]
    s+=[(R0-.5,A['world'],'rest')] if gap else [(R0+.1,A['world'],'hope')]
    s+=[(A['world'],A['tribute'],'hope'),(A['tribute'],A['listen'],'piano'),(A['listen'],END,'hope')]
    f=f'{od}/bed{int(gap)}.wav';play(s,END,0,f);x=rd(f)[:N];x=np.vstack([x,np.zeros((N-len(x),2))])
    if gap:t=np.arange(N)/sr;x*=(1-np.clip((t-R0+.45)/.45,0,1)*np.clip((A['world']-.02-t)/.02,0,1))[:,None]
    x=x*10**(-19.5/20)/np.sqrt((x**2).mean());k=int((END-1.2)*sr);x[k:]*=np.linspace(1,0,N-k)[:,None];return x
so=rd(sg);so=so*10**(-16/20)/np.sqrt((so[30*sr:60*sr]**2).mean());G=np.zeros((N,2));i,j=int(R0*sr),int(R1*sr);t=np.arange(j-i)/sr;p=int(24.98*sr)
G[i:j]=so[p:p+j-i]*(np.clip(t/.15,0,1)*np.clip((t[-1]-t)/.6,0,1))[:,None]
q=lambda x,a,b:20*np.log10(np.sqrt((x[int(a*sr):int(b*sr)]**2).mean())+1e-9)
for name,g in(('mix',1),('mix_nosong',0)):
    B=bed(bool(g));mu=B*10**(-6.5*on/20)+g*G*10**(-7*on/20);m=np.tanh((vo*.95+mu+fx*.8*10**(-3*on/20))*1.05);sf.write(f'{od}/{name}.wav',m,sr,subtype='PCM_16')
    print(name,'peak %.2f'%abs(m).max());print(' '.join(f"{c['name']}:{q(mu,c['t'],c['t']+c['d']):.0f}/{q(vo,c['t'],c['t']+c['d']):.0f}" for c in C['cuts']))
print('song part: 128.15-131.9 %.1f, singing alone %.1f'%(q(G,128.3,131.8),q(G,132.2,138)))
