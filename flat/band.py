"""Original background music played by sampled instruments (FluidR3 GM soundfont, MIT licence; no real song in it).
play(sections, end, key, out.wav): sections = [(start, end, mood)], mood = piano | guitar | band | hope | strings | rest"""
import subprocess,random,mido
CH={'pno':(0,0),'gtr':(1,24),'bas':(2,32),'str':(3,48),'cel':(4,42),'flt':(5,73),'stl':(6,25)}
MIN=[[45,57,60,64],[41,57,60,65],[48,55,60,64],[43,55,59,62]]        # Am F C G, in C; moved by key
SAD=[[45,57,60,64],[40,55,59,64],[41,57,60,65],[43,57,60,62]]        # Am Em F Gsus
MAJ=[[48,55,60,64],[47,55,59,62],[45,57,60,64],[41,57,60,65]]        # C G/B Am F
LIFT=[[41,57,60,65],[43,55,59,62],[48,55,60,64],[45,57,60,64]]       # F G C Am
TUNE=[[(0,67,1.5),(1.5,69,.5),(2,72,2)],[(0,71,1.5),(1.5,69,.5),(2,67,2)],[(0,64,1),(1,67,1),(2,69,2)],[(0,69,1),(1,67,1),(2,65,2)]]
def play(secs,end,key,out,seed=4):
    r=random.Random(seed);E=[];up_=0
    def n(i,t,d,m,v):
        v+=up_
        c=CH[i][0] if i!='drm' else 9;m=m+(key if c!=9 else 0);t=max(0,t+r.uniform(-.008,.008));v=max(1,min(120,int(v+r.uniform(-5,5))));E.append((t,1,c,m,v));E.append((t+d,0,c,m,0))
    for a,b,mood in secs:
        up_=26 if mood=='piano' else 0     # sparse parts need firmer playing
        if mood=='rest':continue
        bars=max(1,round((b-a)/3.05));B=(b-a)/bars;q=B/4;last=b>=end-.1
        ch={'piano':MIN,'strings':SAD,'guitar':MAJ,'band':MAJ,'hope':LIFT}[mood]
        for k in range(bars):
            t=a+k*B;c=ch[k%4];root=c[0];up=c[1:]
            if last and k==bars-1:                                  # closing chord, rung out
                for j,m in enumerate([36,48,55,60,64,67]):n('gtr',t+j*.05,4,m,62-j*2);n('pno',t+j*.05,4,m,50)
                for m in(48,55,64):n('str',t,3.4,m,46)
                continue
            if mood in('piano','strings'):
                n('pno',t,B*.98,root,50);seq=[up[0],up[1],up[2],up[1]+12 if mood=='piano' else up[1]]
                for j,m in enumerate(seq):n('pno',t+j*q+(q/2 if j==0 else 0),B-j*q,m,44-3*(j%2))
                if mood=='piano' and k%2:n('pno',t+3.5*q,q*1.5,up[2]+12,38)
                for m in up:n('str',t,B*1.03,m,34 if mood=='piano' else 48)
                if mood=='strings':n('cel',t,B*.98,[57,55,53,55][k%4],58)
            else:
                pat=[root,up[1],up[2],up[1],up[0],up[2],up[1],up[2]]
                for j,m in enumerate(pat):n('gtr',t+j*q/2,q*1.9,m+(0 if m!=root else 0),(66 if j==0 else 50+(4 if j%4==0 else 0)))
                for m in up:n('str',t,B*1.03,m,{'guitar':26,'band':34,'hope':48}[mood])
                n('bas',t,q*1.8,root-12,62);n('bas',t+2*q,q*1.7,(root-12)+(7 if k%2 else 0),54)
                if mood!='guitar':
                    for j in range(8):n('drm',t+j*q/2,.1,42 if mood=='band' else 70,(40 if j%2==0 else 28))
                    for j in((0,2.5) if mood=='band' else(0,)):n('drm',t+j*q,.2,36,58)
                    for j in(1,3):n('drm',t+j*q,.2,37 if mood=='band' else 39+1,44 if mood=='band' else 26)
                if mood=='band':
                    for j in(.5,1.5,2.5,3.5):
                        for x,m in enumerate(up):n('stl',t+j*q+x*.012,q*.4,m+12,34)
                if mood=='hope' or(mood=='guitar' and k%4>1):
                    for o,m,d in TUNE[(k+(3 if mood=='hope' else 0))%4]:n('flt' if mood=='guitar' else 'pno',t+o*q,d*q*.95,m+(0 if mood=='guitar' else 12),44 if mood=='guitar' else 48)
                if mood=='hope':n('cel',t,B*.98,up[0],54)
    mid=mido.MidiFile(ticks_per_beat=480);tr=mido.MidiTrack();mid.tracks.append(tr);pan={'gtr':44,'pno':76,'str':64,'stl':92,'flt':58,'cel':80,'bas':64}
    for i,(c,p) in CH.items():
        tr.append(mido.Message('program_change',channel=c,program=p))
        for cc,v in((7,100),(10,pan[i]),(91,62 if i!='bas' else 20)):tr.append(mido.Message('control_change',channel=c,control=cc,value=v))
    p=0
    for t,on,c,m,v in sorted(E,key=lambda e:(e[0],e[1])):
        k=int(t*960);tr.append(mido.Message('note_on' if on else 'note_off',channel=c,note=m,velocity=v,time=k-p));p=k
    mid.save(out+'.mid');subprocess.run(['fluidsynth','-ni','-q','-g','.7','-r','44100','-F',out,'/usr/share/sounds/sf2/FluidR3_GM.sf2',out+'.mid'],check=True)
