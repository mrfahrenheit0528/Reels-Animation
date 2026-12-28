# original soft guitar bed (not "Anak"): python3 music.py out.wav seconds
import numpy as np,sys,wave
sr=44100;T=float(sys.argv[2]);o=np.zeros(int(sr*(T+3)));rng=np.random.default_rng(3)
def pluck(m,d=2.2,v=.3):
    f=440*2**((m-69)/12);p=int(sr/f);n=int(sr*d);b=rng.uniform(-1,1,p);b=(b+np.roll(b,1)+np.roll(b,2))/3;y=np.empty(n);
    for i in range(0,n,p):
        y[i:i+p]=b[:min(p,n-i)];b=.996*(.5*b+.5*np.roll(b,1))
    return y*v*np.linspace(1,0,n)**1.2
ch=[[48,55,60,64,67],[43,55,59,62,67],[45,52,57,60,64],[41,53,57,60,65]]
sad=[[45,52,57,60,64],[41,53,57,60,65],[48,55,60,64,67],[43,55,59,62,67]]
low=[(43,97),(104,125),(140,144),(162,177)] if T>60 else []
st=.273
for k in range(int(T/st)):
    q=any(a<=k*st<b for a,b in low);c=(sad if q else ch)[(k//8)%4];n=[0,2,3,4,3,2,4,3][k%8];
    if q and k%2 and k%8!=7: continue
    y=pluck(c[n],v=.34 if n==0 else .22);i=int(k*st*sr);o[i:i+len(y)]+=y[:len(o)-i]
o=o[:int(sr*T)];o[-int(sr*1.2):]*=np.linspace(1,0,int(sr*1.2));o*=.45/abs(o).max()
w=wave.open(sys.argv[1],'wb');w.setparams((1,2,sr,0,'NONE',''));w.writeframes((o*32767).astype('<i2').tobytes())
