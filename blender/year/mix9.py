import numpy as np,subprocess,soundfile as sf,pyloudnorm as pl
from scipy.signal import butter,sosfilt,fftconvolve
sr=48000;F=__F__;END=F[-1];N=int(END*sr);M=N+5*sr
L=__L__;WD=__W__
def dec(p):
    o='/tmp/x.wav';subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-ar',str(sr),'-ac','2',o],check=True);return sf.read(o)[0]
S={f:dec(f'in/{f}.mp3') for f in 'mus_a mus_b mus_c toot bell gears slice clang fw ding paper pillow inhale bighorn tick impact whoosh cloth foot roar dopen dslam wind m1 m2 g1 y1'.split()}
bq=lambda x,f,k:sosfilt(butter(2,f,k,fs=sr,output='sos'),x,axis=0)
lp=lambda x,f:bq(x,f,'low');hp=lambda x,f:bq(x,f,'high');bp=lambda x,a,b:bq(x,[a,b],'band')
def lufs(x):y=x if len(x)>sr*.5 else np.concatenate([x]*int(np.ceil(sr*.5/len(x))));return pl.Meter(sr,block_size=.4).integrated_loudness(y)
db=lambda d:10**(d/20)
def fades(x,a=.005,b=.02):
    x=x.copy();i=max(1,min(len(x)//2,int(a*sr)));j=max(1,min(len(x)//2,int(b*sr)));x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
def rb(x,k,p,form='preserved'):
    if k==1 and p==1:return x
    sf.write('/tmp/i.wav',x,sr);subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/i.wav','-af',f'rubberband=tempo={k}:pitch={p}:transients=crisp:window=short:formant={form}','/tmp/o.wav'],check=True);x=sf.read('/tmp/o.wav')[0];return x if x.ndim==1 else x.mean(1)
r=np.random.default_rng(1);k_=np.arange(int(2.4*sr))/sr;ir=np.stack([hp(r.normal(size=len(k_)),140)*np.exp(-k_*3.0) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));hall=lambda x:np.stack([fftconvolve(x[:,c],ir[:,c])[:M] for c in(0,1)],1)
# ---------------- voices
V=np.zeros((M,2));W1=np.zeros((M,2));W2=np.zeros((M,2))
for f,a,b,s,k,p in L:
    x=fades(S[f][int(a*sr):int(b*sr)],.006,.03).mean(1);x=rb(x,k,p);x=np.stack([x,x],1);w=f=='y1';soft=w and a>7;x=hp(x,38 if w else 80);x=x*db((-16.0 if w and not soft else -17.2 if w else -17)-lufs(x));i=int(s*sr);D=V if not w else(W2 if soft else W1);D[i:i+len(x)]+=x
def comp(x,th,ra):e=np.sqrt(np.maximum(lp((x**2).mean(1),25),1e-10));g=np.where(e>db(th),(e/db(th))**(1/ra-1),1);return x*g[:,None]
V=comp(V+.20*bp(V,2800,6500)+.10*bp(V,150,300),-22,2.5)*db(3.5)
def under(X):
    low=np.zeros((M,2));g=int(.06*sr);m=X.mean(1)
    for j in range(0,M-2*g,g//2):
        if np.abs(m[j:j+g]).max()>.004:low[j:j+g]+=(np.interp(np.arange(g)*.5,np.arange(g),m[j:j+g])*np.hanning(g))[:,None]
    return low
W1=np.tanh(1.45*(W1+.45*under(W1)+.40*bp(W1,1500,5000)))*.95;W1=W1+hall(W1)*.22;W2=W2+.22*under(W2)+.35*bp(W2,2500,7000);W2=W2*1.2+hall(W2)*.18;W_=W1+W2
# ---------------- sounds
FX=np.zeros((M,2));ON=dict(dopen=.79,dslam=.15,impact=.28,whoosh=.07,foot=.43,cloth=.74,roar=.01,bell=.33,gears=.2,slice=.76,clang=0,ding=.09,pillow=.5,bighorn=.13,toot=0,fw=.2,paper=0)
def add(x,t,g=1.0):
    i=int(t*sr)
    if i<0:x=x[-i:];i=0
    x=x[:M-i];FX[i:i+len(x)]+=x*g
def put(n,t,g,pitch=1.0,cut=None,pan=0,frm=None,filt=None,fo=None,fi=.002):
    x=S[n]
    if frm is not None:x=x[int(frm*sr):]
    if pitch!=1:i=np.arange(0,len(x)-1,pitch);x=np.stack([np.interp(i,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    o=0 if frm is not None else ON.get(n,0)/pitch
    if cut:x=fades(x[:int((o+cut)*sr)],fi,min(fo or .4,cut*.8))
    if filt:x=filt(x)
    x=x*(g/(np.abs(x).max()+1e-9));x=x*np.array([min(1,1-pan),min(1,1+pan)]);add(x,t-o)
def boom(t,g,f0=62,dec_=6.5,wood=1.0,far=0):
    """one knock of a finger as thick as a tree"""
    n=int(1.1*sr);u=np.arange(n)/sr;s_=np.sin(2*np.pi*(f0*.62*u+f0*.42/18*(1-np.exp(-18*u))))*np.exp(-u*dec_);k=bp(np.random.default_rng(int(t*100)).normal(size=n),180,900)*np.exp(-u*38)*1.6+bp(np.random.default_rng(3).normal(size=n),900,3200)*np.exp(-u*90)*.9;x=np.tanh(1.7*s_)*.9+wood*k*.55;x=np.stack([x,x],1)
    if far:x=lp(x,650)
    add(fades(x,.001,.2),t,g);put('dslam',t,g*.55*wood,.62,.30,filt=(lambda q:lp(q,900)) if far else None)
F_=F
def bed(n,a,b,l,fi=.05,fo=.05,f=None,frm=0.0):
    x=S[n];x=np.concatenate([x[int(.3*sr):-int(.3*sr)]]*8);x=x*db(l-lufs(x[:6*sr]));x=x[int(frm*sr):int((frm+b-a)*sr)];x=f(x) if f else x;add(fades(x,fi,fo),a)
bed('paper',0,F_[2]+1.25,-31);bed('wind',0,F_[2]+1.25,-32);bed('tick',F_[3],F_[4],-36,.01,.01);bed('wind',F_[12],F_[13],-33);bed('paper',F_[13],F_[18]+.36,-28,.1,.02);bed('wind',F_[13],F_[18]+.36,-28,.1,.02)
bed('tick',F_[18]+.75,F_[20]+.3,-31,.02,.2);bed('wind',F_[18]+.6,F_[20]+1.0,-37,.3,.3);bed('paper',F_[20]+1.9,F_[24]+2.3,-30,.05,.1);bed('wind',F_[24]+1.2,F_[27],-34,.5,.3);bed('paper',F_[25],F_[26],-38,.1,.1);bed('wind',F_[28],F_[30],-34,.1,.1);bed('wind',F_[29],F_[30],-26,.1,.05,frm=3);bed('wind',F_[30],F_[33],-38,.1,.3)
# the rule
put('gears',.0,.20,.75,2.2,fo=.5);put('gears',F_[1],.16,.9,1.4);put('whoosh',F_[2]+.12,.20,.8);put('dslam',F_[2]+.42,.42,1.25,.4);put('whoosh',F_[2]+.44,.50,1.25);put('ding',F_[2]+1.08,.10,1.7,.4)
put('dslam',F_[3]+.95,.10,1.9,.2)
wt=lambda k,p,e=1:next(x[e] for x in WD if F_[k]-.02<=x[1]<F_[k+1] and x[0].lower().startswith(p))
put('toot',wt(4,'nine')+.02,.34,1.0,.75);[put('dslam',F_[5]+.12*i+.05,.085+.008*i,2.3,.10) for i in range(9)];put('dslam',F_[6]+.74,.34,1.4,.3)
put('gears',F_[7]+.05,.09,1.5,1.4);[put('foot',F_[8]+.05+.37*i,.10,2.0,.25) for i in range(7)]
put('whoosh',F_[9]+.22,.24,.6);put('cloth',F_[9]+.58,.34,.8,.6);put('dslam',F_[9]+.58,.30,.7,.4,filt=lambda q:lp(q,500));put('pillow',F_[9]+.70,.16,1.0,1.3)
put('dslam',F_[10]+.44,.16,2.6,.12);put('toot',wt(12,'horn')+.05,.24,1.18,.45)
# he wakes
put('bell',F_[13]+.42,.72,.82,3.6,fo=2.4);put('gears',F_[13]+.40,.50,.7,3.0);put('dslam',F_[13]+.95,.42,.6,.7);put('dslam',F_[13]+1.22,.55,.5,.8);put('impact',F_[13]+1.24,.30,.8,1.2);put('roar',F_[14]+.02,.24,.8,.5,fo=.1);put('gears',F_[14],.18,.8,2.0)
put('roar',F_[16]+.02,.30,.72,.6,fo=.1);put('clang',F_[16]+.45,.20,.7,1.0);put('gears',F_[16],.26,1.2,2.2);put('whoosh',F_[16]+.15,.4,.5)
put('slice',F_[17]+.26,.95,.95,1.0,fo=.3);put('whoosh',F_[17]+.12,.55,.5);put('whoosh',F_[18]+.10,.62,.5)
BL=F_[18]+.40;put('toot',BL-.10,.50,1.0,.8);put('clang',BL,.62,.8,2.2,fo=1.4);put('impact',BL,.85,1.0,1.9,fo=1.2);[put('clang',F_[19]+a,.045,1.8,.12) for a in(.12,.30,.47)]
TH=wt(20,'in',2)+.12;put('inhale',TH-.06-1.72,.62,1.0,1.70,fi=.05,fo=.01);put('impact',TH,.6,.8,2.2,fo=1.6);put('paper',TH+.05,.45,1.0,1.4,fo=.8)
# the fight
[put('foot',F_[21]+.06+.115*i,.15,2.4,.12) for i in range(12)];[put('clang',F_[21]+.06+.23*i,.05,2.2,.10) for i in range(6)];put('whoosh',F_[21]+.02,.42,.9);put('whoosh',F_[22]+.02,.40,1.1);put('whoosh',F_[22]+.42,.60,.6);put('clang',F_[22]+.74,.78,1.0,1.9,fo=1.2);put('impact',F_[22]+.74,.50,1.2,1.0)
put('toot',F_[23]+.0,.36,.72,.95);put('cloth',F_[23]+.10,.50,1.0,1.3,frm=.8);put('gears',F_[23]+1.02,.46,1.1,.6);put('dslam',F_[23]+1.02,.40,.8,.4)
BO=F_[24]+.86;put('whoosh',F_[24]+.05,.30,.7);put('inhale',BO-.20-.62,.34,2.2,.60,fi=.02,fo=.02);put('bighorn',BO-.06,.92,1.0,1.75,fo=.6);put('impact',BO,1.0,.9,2.6,fo=2.0);put('gears',BO+.45,.34,.8,1.6);put('paper',BO+.1,.55,1.1,2.0,fo=1.2)
# after it
put('gears',F_[25]+.02,.12,.6,2.0);put('dopen',F_[26]+.42,.34,1.1,.8);put('whoosh',F_[28]+1.72,.26,.8);put('clang',F_[28]+1.36,.07,1.5,.6);put('dopen',F_[30]+.12,.36,1.2,.4);put('dslam',F_[30]+.12,.32,1.1,.4);[put('foot',F_[30]+.18+.17*i,.14,2.2,.16) for i in range(4)]
TO=F_[33]+1.18;put('toot',TO,.40,1.0,.8);put('toot',TO+.02,.34,.80,.8);put('impact',TO,.22,1.3,1.6);put('paper',F_[34]+1.1,.40,1.0,1.6,fo=.5)
x=S['fw'];x=x*(.62/np.abs(x).max());add(fades(x[int(2.1*sr):int((2.1+1.95)*sr)],.02,.05),F_[35]);add(fades(x[int(4.2*sr):int((4.2+1.95)*sr)],.02,.05)*.9,F_[35]);put('dslam',wt(36,'failed')+.05,.34,1.4,.3);add(fades(x[int(4.3*sr):int(6.5*sr)],.05,.1)*.35,F_[37]);add(fades(x[int(4.2*sr):int(6.5*sr)],.02,.05),F_[38]);add(fades(x[int(6.3*sr):int(8.6*sr)],.02,.05)*.9,F_[38])
put('ding',F_[37]+1.05,.26,1.2,.8);put('ding',F_[39]+2.42,.34,1.1,1.0)
# ---------------- music
A=S['mus_a']*db(-19.0-lufs(S['mus_a'][12*sr:40*sr]));A2=S['mus_a']*db(-23-lufs(S['mus_a'][1*sr:10*sr]));B=S['mus_b']*db(-12.8-lufs(S['mus_b'][:22*sr]));C=S['mus_c']*db(-18.6-lufs(S['mus_c'][24*sr:40*sr]));MU=np.zeros((M,2))
def lay(X,o,a,b,g=1,fi=.004,fo=.03,f=None):
    x=X[int(o*sr):int((o+b-a)*sr)];x=f(x) if f else x;x=fades(x,fi,fo)*g;i=int(a*sr);MU[i:i+len(x)]+=x
A0=11.22;ST=F_[6]+.72
lay(A,A0,0,ST,1,.004,.02);lay(A,A0+ST+.55,ST+.55,F_[10]+.42,1,.02,.02);lay(A2,0.6,F_[10]+.75,F_[13]+.40,1.5,.10,.03)
bar=60/85*4;o2=A0+8*bar;lay(A,o2,F_[13]+1.24,F_[15],.95,.01,.05);lay(A,o2+F_[15]-F_[13]-1.24,F_[15],F_[16],.62,.05,.02,lambda x:lp(x,1000));lay(A,o2+F_[16]-F_[13]-1.24,F_[16],BL-.02,1.15,.02,.004)
lay(B,0,TH,BO-.05,.95,.002,.012);lay(B,BO-.05-TH,BO+.35,BO+1.3,.35,.05,.6,lambda x:lp(x,700))
C0=TO-23.3;lay(C,F_[25]+.1-C0,F_[25]+.1,TO,1.55,.5,.01);lay(C,23.3,TO,F_[36],1.0,.01,.02);lay(C,23.3+F_[36]-TO,F_[36],F_[37],.55,.02,.02);lay(C,23.3+F_[37]-TO,F_[37],F_[39]+2.38,1.0,.02,.05)
def drone(a,b,g,f0=36.7):t=np.arange(int((b-a)*sr))/sr;u=t/(b-a);x=np.sin(2*np.pi*f0*t+1.5*np.sin(2*np.pi*.31*t))*.7+np.sin(2*np.pi*f0*1.498*t)*.25+np.sin(2*np.pi*f0*2.06*t)*.35*u;x=np.tanh(1.6*x)*u**1.2;x=np.stack([x,np.roll(x,300)],1);i=int(a*sr);MU[i:i+len(x)]+=fades(x,.05,.012)*g
drone(F_[20]+.2,TH-.08,.12)
# ---------------- together
au=dec('in/aura.flac');au=np.concatenate([np.zeros((int((TH-1.0)*sr),2)),au]);au=au[:M] if len(au)>=M else np.pad(au,((0,M-len(au)),(0,0)))
v=V+W_;e=np.sqrt(np.maximum(lp((v**2).mean(1),6),0));e=np.minimum(1,e/.09);du=(1/(1+1.1*e))[:,None];df=(1/(1+.85*e))[:,None];mus=MU*du*.80;fx=FX*df*.80;aur=au*df*.55
gt=np.ones(M);i0,i1=int((TH-.06)*sr),int(TH*sr);gt[i0:i1]=0;mus*=gt[:,None];fx*=gt[:,None]
o=(v+mus+fx+aur)[:N];o[-int(.12*sr):]*=np.linspace(1,0,int(.12*sr))[:,None]
o=np.tanh(o*.95);sf.write('mix.wav',o,sr);G=0
for _ in range(4):
    subprocess.run(f'ffmpeg -y -v error -i mix.wav -af volume={G}dB,aresample=192000,alimiter=limit=0.80:attack=3:release=60:level=false,aresample=48000 -ar 48000 final.wav',shell=True,check=True);l=lufs(sf.read('final.wav')[0]);G+=-14-l
d=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-9)),1);act=e[:N]>.25;fo=sf.read('final.wav')[0]
print('gain',round(G,1),'LUFS',round(l,1),'peak',round(np.abs(fo).max(),2),'| while talking: voice',d(v[:N][act]),'music',d(mus[:N][act]),'fx',d((fx+aur)[:N][act]))
for n,(a,b_) in enumerate(zip(F_,F_[1:])):s_=slice(int(a*sr),int(b_*sr));print(n,f'{a:.2f}',d(fo[s_]),'| v',d(v[:N][s_]),'m',d(mus[:N][s_]),'fx',d((fx+aur)[:N][s_]))
