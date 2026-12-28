"""python3 split_vocals.py model.onnx song.wav instrumental.wav  (44.1 kHz stereo; vocals = song - instrumental)
Model: UVR-MDX-NET-Inst_HQ_3 from github.com/TRvlvr/model_repo releases."""
import sys,numpy as np,librosa,soundfile as sf,onnxruntime as ort
m,a,b=sys.argv[1:4];x,sr=sf.read(a,dtype='float32');assert sr==44100;x=x.T
NF,HOP,F,TT=6144,1024,3072,256;ch=HOP*(TT-1);tr=NF//2;step=(ch-2*tr)//2*1
s=ort.InferenceSession(m);n=x.shape[1];X=np.pad(x,((0,0),(ch,ch)));out=np.zeros_like(X);w=np.zeros(X.shape[1]);win=np.zeros(ch);win[tr:-tr]=np.hanning(ch-2*tr+2)[1:-1]
for p in range(0,X.shape[1]-ch,step):
    z=np.stack([librosa.stft(c,n_fft=NF,hop_length=HOP,center=True,pad_mode='reflect') for c in X[:,p:p+ch]])[:,:F]
    i=np.empty((1,4,F,TT),'float32');i[0,0::2]=z.real;i[0,1::2]=z.imag;i[:,:,:3]=0
    o=s.run(None,{'input':i})[0][0];c=np.pad(o[0::2]+1j*o[1::2],((0,0),(0,1),(0,0)))
    y=np.stack([librosa.istft(q,hop_length=HOP,n_fft=NF,center=True,length=ch) for q in c]);out[:,p:p+ch]+=y*win*1.022;w[p:p+ch]+=win
y=(out/np.maximum(w,1e-3))[:,ch:ch+n];sf.write(b,y.T,sr,subtype='PCM_16')
v=x-y;db=lambda q:20*np.log10(np.sqrt((q**2).mean())+1e-9);print('song %.1f inst %.1f vocal %.1f dB'%(db(x),db(y),db(v)))
