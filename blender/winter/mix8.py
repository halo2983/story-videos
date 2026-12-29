import numpy as np,subprocess,soundfile as sf,pyloudnorm as pl
from scipy.signal import butter,sosfilt,fftconvolve
sr=48000;F=__F__;END=F[-1];N=int(END*sr);M=N+5*sr
L=__L__
def dec(p):
    o='/tmp/x.wav';subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-ar',str(sr),'-ac','2',o],check=True);return sf.read(o)[0]
S={f:dec(f'in/{f}.mp3') for f in 'mus_a mus_b mus_c wind blast ice dopen dslam impact whoosh cloth knot fire sip birds foot flop roar'.split()}
S.update(m1=dec('in/m1b.mp3'),m2=dec('in/m2b.mp3'),g1=dec('in/g1b.mp3'),w1=dec('in/w1b.mp3'))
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
    x=fades(S[f][int(a*sr):int(b*sr)],.006,.03).mean(1);x=rb(x,k,p);x=np.stack([x,x],1);w=f=='w1';soft=w and a>9;x=hp(x,38 if w else 80);hm=f=='g1' and 3.5<a<4.4;x=x*db((-22 if hm else -15.2 if w and not soft else -17.5 if w else -17)-lufs(x));i=int(s*sr);D=V if not w else(W2 if soft else W1);D[i:i+len(x)]+=x
def comp(x,th,ra):e=np.sqrt(np.maximum(lp((x**2).mean(1),25),1e-10));g=np.where(e>db(th),(e/db(th))**(1/ra-1),1);return x*g[:,None]
V=comp(V+.20*bp(V,2800,6500)+.10*bp(V,150,300),-22,2.5)*db(3.5)
def under(X):
    low=np.zeros((M,2));g=int(.06*sr);m=X.mean(1)
    for j in range(0,M-2*g,g//2):
        if np.abs(m[j:j+g]).max()>.004:low[j:j+g]+=(np.interp(np.arange(g)*.5,np.arange(g),m[j:j+g])*np.hanning(g))[:,None]
    return low
W1=np.tanh(1.45*(W1+.45*under(W1)+.40*bp(W1,1500,5000)))*.95;W1=W1+hall(W1)*.22;W2=W2+.22*under(W2)+.35*bp(W2,2500,7000);W2=W2*1.2+hall(W2)*.18;W_=W1+W2
# ---------------- sounds
FX=np.zeros((M,2));ON=dict(ice=.32,dopen=.79,dslam=.15,impact=.27,whoosh=.20,foot=.42,flop=.33,sip=.84,cloth=.72)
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
F_=F;KN=[F_[0]+a for a in(1.42,1.68,1.94)]
def bed(n,a,b,l,fi=.05,fo=.05,f=None,frm=0.0):
    x=S[n];x=np.concatenate([x[int(.4*sr):-int(.4*sr)]]*6);x=x*db(l-lufs(x[:6*sr]));x=x[int(frm*sr):int((frm+b-a)*sr)];x=f(x) if f else x;add(fades(x,fi,fo),a)
bed('wind',0,F_[3],-31);bed('wind',F_[4],F_[7],-33);bed('fire',F_[3],F_[4],-40);bed('fire',F_[7],F_[11]+1.0,-31,.05,.04);bed('wind',F_[11]+1.02,F_[17],-25,.03,.05,frm=3);bed('wind',F_[17],F_[20],-32,.05,.05,frm=1);bed('wind',F_[20],F_[23]+.3,-29,.05,.02);bed('wind',F_[23]+.6,F_[24]+1.9,-36,.4,.05);bed('wind',F_[30],F_[35],-37,.8,.3);bed('birds',F_[35],F_[37],-27,.25,.03);bed('fire',F_[37],F_[37]+3.74,-32,.03,.01)
for i,t in enumerate(KN):boom(t,.62+.06*i)
put('whoosh',.62,.20,.7);put('foot',F_[1]+.10,.40,.8,1.6);[boom(F_[1]+a,.26,far=1) for a in(.55,.85,1.15)]
boom(F_[2]+.42,.44);boom(F_[2]+1.10,.50);put('dslam',F_[4]+1.13,.12,1.4,.2);put('ice',F_[5]+.05,.10,1.2,.8);put('ice',F_[6]+.55,.05,1.7,.3)
for i,a in enumerate((2.02,2.30,2.58)):boom(F_[9]+a,.72+.08*i)
put('foot',F_[11]+.15,.05,2.2,.2);[put('foot',F_[11]+.12+.21*i,.07,2.4,.18) for i in range(4)];put('dopen',F_[11]+1.02,.50,1.0,.5);put('blast',F_[11]+1.04,.42,1.0,1.26,fo=.2)
put('foot',F_[12]-.02,.42,.7,1.5);put('foot',F_[12]+1.2,.30,.65,1.2)
put('roar',F_[15]+.02,.30,.85,.5,fo=.1);put('roar',F_[15]+.75,.42,.72,1.4);put('blast',F_[15]+.5,.30,1.0,1.7)
put('blast',F_[16]+.0,.72,1.0,1.2);put('blast',F_[16]+.75,.62,.85,1.25,fo=.25);[put('ice',F_[16]+a,g,p,1.0,pan=q) for a,g,p,q in((.36,.34,1.0,-.4),(.55,.36,.85,.4),(.80,.36,1.15,-.2),(1.05,.38,.95,.3),(1.42,.46,.8,0))]
put('sip',F_[17]+.72,.26,1.0,.5);boom(F_[18]+1.10,.30,95,14);put('dslam',F_[18]+1.10,.62,.95,.5)
put('dopen',F_[20]+.16,.42,1.1,.4);boom(F_[20]+.17,.26,90,12);put('cloth',F_[20]+.30,.16,1.0,1.1,frm=.8)
put('whoosh',F_[21]+.05,.30,.6);put('whoosh',F_[22]+.12,.26,.6);put('whoosh',F_[22]+.98,.62,.55);put('roar',F_[22]+.30,.36,.75,.95,fo=.1)
H=F_[23]+.30;put('impact',H,.95,.95,2.2,fo=1.6);boom(H,.8,50,3.5,.6)
TH=__TH__;boom(TH,.55,44,2.8,.2);put('blast',TH+.02,.22,1.2,.9)
put('whoosh',F_[25]+.20,.40,.9);put('impact',F_[25]+.22,.42,1.3,.7);put('cloth',F_[25]+.30,.30,1.05,1.2,frm=.8);put('cloth',F_[26],.32,1.15,1.15,frm=.9);[put('foot',F_[26]+.03+.11*i,.16,2.3,.14) for i in range(10)];put('cloth',F_[27],.34,.95,1.35,frm=.75);put('cloth',F_[28],.26,1.1,1.5,frm=.8);put('cloth',F_[28]+1.3,.28,1.2,1.1,frm=.8)
[put('whoosh',F_[28]+a,g,p,pan=q) for a,g,p,q in((.10,.34,1.0,-.5),(.80,.36,1.05,.5),(1.50,.38,1.1,-.5),(2.10,.42,1.2,.5))]
Y=F_[29]+.62;x=S['knot'][int(1.3*sr):int(3.2*sr)];i=np.arange(0,len(x)-1,3.1);x=np.stack([np.interp(i,np.arange(len(x)),x[:,c]) for c in(0,1)],1);x=fades(x[:int(.6*sr)],.02,.01);add(x*(.30/np.abs(x).max()),Y-.60);put('impact',Y,1.0,1.0,2.6,fo=2.0);boom(Y,.85,46,2.6,.4);put('whoosh',Y+.02,.4,.5)
put('foot',F_[30]+.35,.06,1.6,.3)
[put('foot',F_[35]+a,g,.8,1.0) for a,g in((.02,.30),(.76,.26),(1.50,.22))];put('flop',F_[36]+1.62,.46,1.0,1.0)
for i,a in enumerate((.22,.48,.74)):boom(F_[37]+a,.36+.05*i,84,11)
# ---------------- music
A=S['mus_a']*db(-19.0-lufs(S['mus_a'][11*sr:40*sr]));A2=S['mus_a']*db(-24-lufs(S['mus_a'][1*sr:10*sr]));B=S['mus_b']*db(-12.8-lufs(S['mus_b'][:22*sr]));C=S['mus_c']*db(-19.5-lufs(S['mus_c'][15*sr:27*sr]));MU=np.zeros((M,2));bar=60/85
def lay(X,o,a,b,g=1,fi=.004,fo=.03,f=None):
    x=X[int(o*sr):int((o+b-a)*sr)];x=f(x) if f else x;x=fades(x,fi,fo)*g;i=int(a*sr);MU[i:i+len(x)]+=x
A0=11.29;K1=F_[9]+2.0
lay(A,A0,0,K1,1,.004,.02);lay(A2,.0,F_[10],F_[11]+1.0,1.15,.15,.02);lay(A,A0+22.6,F_[12],F_[15],.75,.4,.05,lambda x:lp(x,900));lay(A,A0+22.6+F_[15]-F_[12],F_[15],F_[16]+1.42,1.1,.02,.03)
o=A0;lay(A,o,F_[20]+.17,F_[22],.95,.004,.03);lay(A,o+F_[22]-F_[20]-.17,F_[22],H,1.15,.01,.004)
lay(B,0,TH,Y-.02,.95,.002,.012)
lay(C,13-(F_[35]-F_[31])+ (22-13) if 0 else max(0,22-(F_[35]-(Y+1.0))),Y+1.0,F_[37]+.18,1.0,1.4,.02);lay(A2,0,F_[37]+.95,F_[37]+3.74,1.25,.05,.008)
def drone(a,b,g,f0=36.7):t=np.arange(int((b-a)*sr))/sr;u=t/(b-a);x=np.sin(2*np.pi*f0*t+1.5*np.sin(2*np.pi*.31*t))*.7+np.sin(2*np.pi*f0*1.498*t)*.25+np.sin(2*np.pi*f0*2.06*t)*.35*u;x=np.tanh(1.6*x)*u**1.2;x=np.stack([x,np.roll(x,300)],1);i=int(a*sr);MU[i:i+len(x)]+=fades(x,.05,.012)*g
drone(F_[11]+1.05,F_[14],.13);drone(F_[23]+.9,TH-.35,.10)
# ---------------- together
au=dec('in/aura.flac');au=np.concatenate([np.zeros((int((TH-1.0)*sr),2)),au]);au=au[:M] if len(au)>=M else np.pad(au,((0,M-len(au)),(0,0)))
v=V+W_;e=np.sqrt(np.maximum(lp((v**2).mean(1),6),0));e=np.minimum(1,e/.09);du=(1/(1+1.1*e))[:,None];df=(1/(1+.85*e))[:,None];mus=MU*du*.80;fx=FX*df*.80;aur=au*df*.55
gt=np.ones(M);i0,i1=int((TH-.06)*sr),int(TH*sr);gt[i0:i1]=0;mus*=gt[:,None];fx*=gt[:,None]
o=(v+mus+fx+aur)[:N];CUT=int((F_[37]+3.74)*sr);o[CUT-240:CUT]*=np.linspace(1,0,240)[:,None];o[CUT:]=0
o=np.tanh(o*.95);sf.write('mix.wav',o,sr);G=0
for _ in range(4):
    subprocess.run(f'ffmpeg -y -v error -i mix.wav -af volume={G}dB,aresample=192000,alimiter=limit=0.80:attack=3:release=60:level=false,aresample=48000 -ar 48000 final.wav',shell=True,check=True);l=lufs(sf.read('final.wav')[0]);G+=-14-l
d=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-9)),1);act=e[:N]>.25;fo=sf.read('final.wav')[0]
print('gain',round(G,1),'LUFS',round(l,1),'peak',round(np.abs(fo).max(),2),'| while talking: voice',d(v[:N][act]),'music',d(mus[:N][act]),'fx',d((fx+aur)[:N][act]))
for n,(a,b_) in enumerate(zip(F_,F_[1:])):s_=slice(int(a*sr),int(b_*sr));print(n,f'{a:.2f}',d(fo[s_]),'| v',d(v[:N][s_]),'m',d(mus[:N][s_]),'fx',d((fx+aur)[:N][s_]))
