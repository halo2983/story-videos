import numpy as np,subprocess,soundfile as sf,pyloudnorm as pl,sys
from scipy.signal import butter,sosfilt,fftconvolve
sr=48000
D=[2.7333,1.0667,1.5333,1.5333,1.6,1.2667,1.9,1.3333,2.0,1.2667,2.2667,1.8667,2.3,1.7,1.9,2.7,1.7333,1.7333,1.5333,1.7333,1.1,2.2,3.4667,1.7,1.6,2.5,2.0333,1.8667,1.9,2.7333,2.4667,2.6,2.5,1.6,2.6,1.8,3.1,1.0,2.7333,2.5333,3.0]
F=[0]
for d in D:F.append(F[-1]+d)
F=[round(x*30)/30 for x in F];END=F[-1];N=int(END*sr);M=N+5*sr
W={'hello':2.7333+.46,'goodbye':5.3333+.82,'best6':9.7333+1.4}
# file, from, to, start in shot, shot, tempo
L=[('m1',.03,2.98,0,.05,1.10),('m1',3.68,4.74,1,-.018,1.06),('e1',.16,1.30,2,.10,1),('m1',5.06,6.66,3,.02,1.08),('e1',2.24,3.46,4,.08,1),('m1',6.98,8.28,5,.02,1.10),('m1',8.51,10.64,6,-.033,1.12),('e1',4.32,5.56,7,.06,1),('m1',10.84,13.06,8,-.079,1.10),('m1',13.28,14.40,9,-.027,1.04),('m1',14.60,16.92,10,.022,1.06),('m1',17.08,18.92,11,.003,1.06),('m1',18.87,20.84,13,-.06,1.13),('m1',20.83,22.90,14,-.025,1.12),('g1',.10,.60,15,.10,1),('m1',22.91,25.0,15,.674,1.08),('m1',25.0,26.68,16,.12,1.06),('m1',26.63,28.24,17,.031,1.02),('m2',.10,1.18,18,.25,1),('e1',6.16,7.16,19,.35,1),('m2',2.72,4.90,22,.05,1.02),('m2',5.84,6.62,26,.85,1),('e1',8.56,10.12,27,-.02,1),('m2',7.55,9.16,28,.10,1),('e2',.12,.90,29,1.51,1),('m2',9.70,12.40,30,-.229,1.04),('e2',2.50,4.84,31,.09,1),('m2',12.90,14.48,32,.272,1.02),('b1',2.18,3.76,33,-.14,1),('r1',.08,1.62,34,.03,1.05),('e2',6.48,7.62,34,1.404,1.04),('m2',15.03,16.78,35,-.027,1.03),('e2',8.68,11.72,36,.002,1.05),('m2',16.94,17.72,37,.06,1),('g1',2.76,4.08,38,.11,1),('m2',18.50,19.58,38,1.49,1),('m2',20.42,22.80,39,.03,1),('e2',14.28,15.76,40,.46,1)]
def dec(p):
    subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-ar',str(sr),'-ac','2','/tmp/x.wav'],check=True);return sf.read('/tmp/x.wav')[0]
S={f:dec(f'in/{f}.mp3') for f in 'mus_a mus_b mus_c m1 m2 e1 e2 g1 r1 b1 slam whoosh inhale smash rumble pillow chimes night wind impact pop step foot gust goat click'.split()}
bq=lambda x,f,k:sosfilt(butter(2,f,k,fs=sr,output='sos'),x,axis=0)
lp=lambda x,f:bq(x,f,'low');hp=lambda x,f:bq(x,f,'high');bp=lambda x,a,b:bq(x,[a,b],'band');db=lambda d:10**(d/20)
def lufs(x):y=x if len(x)>sr*.5 else np.concatenate([x]*int(np.ceil(sr*.5/len(x))));return pl.Meter(sr,block_size=.4).integrated_loudness(y)
def fades(x,a=.005,b=.02):
    x=x.copy();i=max(1,min(len(x)//2,int(a*sr)));j=max(1,min(len(x)//2,int(b*sr)));x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
def rb(x,k,p=1):
    if k==1 and p==1:return x
    sf.write('/tmp/i.wav',x,sr);subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/i.wav','-af',f'rubberband=tempo={k}:pitch={p}:transients=crisp:window=short:formant=preserved','/tmp/o.wav'],check=True);x=sf.read('/tmp/o.wav')[0];return x if x.ndim==1 else x.mean(1)
r=np.random.default_rng(1);k_=np.arange(int(2.6*sr))/sr;ir=np.stack([hp(r.normal(size=len(k_)),140)*np.exp(-k_*2.6) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));hall=lambda x:np.stack([fftconvolve(x[:,c],ir[:,c])[:M] for c in(0,1)],1)
def taps(x,dt=.34,n=4,g=.42,f=2600):
    """a canyon: the words come back, softer and duller, from left and right"""
    o=np.zeros_like(x);y=x
    for i in range(1,n+1):y=lp(y,f/(1+.35*(i-1)));k=int(dt*i*sr);z=y*g**i;p=.35*(-1)**i;o[k:]+=(z*np.array([1-p,1+p]))[:-k]
    return o
# ---- voices
V=np.zeros((M,2));SH=np.zeros((M,2));SO=np.zeros((M,2));TA=np.zeros((M,2))
for f,a,b,sh,s,k in L:
    x=fades(S[f][int(a*sr):int(b*sr)],.006,.03).mean(1);x=rb(x,k,.90 if f=='e1' else .94 if f=='e2' and sh in(29,31) else 1);x=np.stack([x,x],1);x=hp(x,38 if f[0]=='e' else 80);t={'e1':-15.5,'e2':-16.6}.get(f,-17)+(.5 if sh==40 else 0);x=x*db(t-lufs(x));i=int((F[sh]+s)*sr);q=SH if f=='e1' else SO if f=='e2' else V;q[i:i+len(x)]+=x
    if sh in(1,3,34) and f!='e2':TA[i:i+len(x)]+=x
def comp(x,th,ra):e=np.sqrt(np.maximum(lp((x**2).mean(1),25),1e-10));g=np.where(e>db(th),(e/db(th))**(1/ra-1),1);return x*g[:,None]
V=comp(V+.20*bp(V,2800,6500)+.10*bp(V,150,300),-22,2.5)*db(3.5)
def under(X):
    low=np.zeros((M,2));g=int(.06*sr);m=X.mean(1)
    for j in range(0,M-2*g,g//2):
        if np.abs(m[j:j+g]).max()>.004:low[j:j+g]+=(np.interp(np.arange(g)*.5,np.arange(g),m[j:j+g])*np.hanning(g))[:,None]
    return low
SH=np.tanh(1.5*(SH+.42*under(SH)+.40*bp(SH,1500,5000)))*.95;SH=SH+hall(SH)*.20+taps(SH)*.75;SO=(SO+.20*under(SO)+.32*bp(SO,2500,7000))*1.2;SO=SO+hall(SO)*.14;V=V+taps(TA,.30,2,.30)*.5;WV=SH+SO
# ---- sounds
FX=np.zeros((M,2));ON=dict(slam=.34,whoosh=.66,smash=0,pillow=.206,impact=0,pop=.114,step=.03,foot=.005,gust=.53)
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
    x=x*(g/(np.abs(x).max()+1e-9));add(x*np.array([min(1,1-pan),min(1,1+pan)]),t-o)
def bed(n,a,b,l,fi=.05,fo=.05,f=None,frm=0.0):
    x=S[n];x=x[int(.5*sr):-int(1.0*sr)];c=int(.4*sr);y=x
    while len(y)<(frm+b-a+1)*sr:y=np.concatenate([y[:-c],y[-c:]*np.linspace(1,0,c)[:,None]+x[:c]*np.linspace(0,1,c)[:,None],x[c:]])
    y=y*db(l-lufs(y[:6*sr]));y=y[int(frm*sr):int((frm+b-a)*sr)];y=f(y) if f else y;add(fades(y,fi,fo),a)
f=F
bed('wind',0,f[5],-34);bed('wind',f[6],f[13],-34);bed('rumble',f[0],f[1],-30,.02,.2);bed('night',f[15],f[19],-38,.2,.2);bed('wind',f[18]+1.0,f[21]+.40,-31,.3,.02);bed('wind',f[25]+.6,f[32],-34,.4,.4);bed('wind',f[34],f[38],-37,.2,.1);bed('night',f[37],f[38],-36,.05,.05);bed('night',f[38],f[41]-.05,-37,.1,.3)
put('gust',.06,.30,.8,1.8);put('whoosh',f[0]+2.45,.42,.7);[put('pop',f[k]+t,.26,1.1) for k,t in((1,.42),(3,.80),(6,1.45))]
SL=lambda t,g,p=1.0:(put('slam',t,g,p),put('impact',t,g*.42,1.1,1.2))
TL=f[2]+.46;SL(TL,.85);put('whoosh',TL-.10,.5,.8);[put('slam',TL+a,.34,1.2+.1*i,.6,pan=(-.4,.4,-.2,.5)[i]) for i,a in enumerate((.045,.09,.135,.18))];put('smash',TL+.03,.30,.8,1.2);put('pillow',f[2]+1.35,.25,.7)
TL=f[4]+.34;put('whoosh',TL-.05,.55,.75);put('slam',TL,.40,1.2,.6);put('whoosh',f[4]+1.0,.45,.6);put('gust',f[4]+.55,.24,.9,1.2);put('pillow',f[5]+.26,.16,1.8)
put('whoosh',f[6]+1.40,.34,1.1);put('foot',f[6]+1.62,.30,.8);put('slam',f[6]+1.62,.14,1.7,.3)
SL(f[7]+.40,.80,1.05);put('whoosh',f[7]+.32,.45,.8);put('slam',f[7]+.62,.62,1.2,1.0);[put('slam',f[8]+.10+.145*i,.15+.008*i,1.75,.30,pan=.45*(-1)**(i+1)) for i in range(12)]
put('rumble',f[10]+.0,.30,.9,1.5,frm=.7,fi=.2);put('slam',f[10]+.72,.18,.6,.8);put('pop',f[10]+1.12,.34,.75);[put('pop',f[10]+1.55+.13*i,.12,1.8+.2*i) for i in range(3)]
put('rumble',f[11]+.0,.42,.8,1.9,frm=.7,fi=.1);put('step',f[11]+.52,.85,.75);put('step',f[11]+.72,.75,.8);put('slam',f[11]+.52,.40,.7,1.0)
put('inhale',f[12]+.02,.62,1.0,2.2,frm=.45,fi=.15,fo=.1);put('gust',f[12]+1.2,.30,.7,1.0);put('chimes',f[12]+.2,.22,1.1,2.0,frm=.6);[put('pop',f[12]+.15+.13*i,.09,1.4+.05*(i%5),pan=.5*(-1)**i) for i in range(13)]
[put('pop',f[13]+.30+.045*i,.13,1.2+.05*i) for i in range(11)];put('whoosh',f[13]+1.15,.18,1.3);put('pop',f[14]+.62,.42,.9);put('whoosh',f[14]+1.55,.16,1.4)
[put('pop',f[15]+.12+.055*i,.10,1.3+.04*i) for i in range(9)];put('chimes',f[15]+.3,.26,1.0,2.2,frm=.55);put('whoosh',f[15]+1.75,.12,1.2);put('pillow',f[18]+1.16,.34,1.0)
MI=f[19]+.60;put('gust',MI-.02,.85,.8,1.6);put('impact',MI,.55,.9,1.6);put('rumble',MI,.40,.8,1.1,frm=.8);put('whoosh',f[20]+.30,.45,.55);put('whoosh',f[20]+.95,.55,.6);put('rumble',f[20],.40,1.1,1.5,frm=1.8)
B=f[21]+.42;put('whoosh',B-.07,.65,.7);SL(B,.95,.9);put('pillow',B,.75,.85);[SL(B+a,g,1.1) for a,g in((.30,.45),(.52,.38),(.74,.32))]
TH=f[22]+2.0416+.12;put('impact',TH,.62,.8,2.8,fo=1.8);put('gust',TH+.02,.40,.8,1.4)
ST=[.02,.27,.54,.81,1.08,1.35];[(put('foot',f[23]+a,.30,1.0),put('slam',f[23]+a,.22,1.6,.35),put('whoosh',f[23]+a+.14,.20,1.2,pan=.4*(-1)**i)) for i,a in enumerate(ST)];put('gust',f[23]+.1,.30,.9,1.5)
C=f[24]+.62;put('whoosh',C-.10,.62,.95);put('smash',C,.95,.9);put('pillow',C,.70,.8);put('impact',C,.60,1.0,2.0);put('whoosh',f[25]+.20,.40,.9);put('pillow',f[25]+1.02,.40,.45);put('slam',f[25]+1.0,.14,.6,.6);put('pillow',f[26]+.42,.26,.8)
[put('gust',f[27]+a,g,.85,.9) for a,g in((.02,.55),(.60,.5),(1.0,.70))];put('impact',f[27]+1.0,.32,1.0,1.2);put('pop',f[29]+1.60,.20,1.0)
put('gust',f[32]+.18,.45,.7,1.8);put('chimes',f[32]+.3,.46,1.0,3.9,frm=.55);[put('pop',f[32]+.3+.085*i,.10,1.1+.06*(i%7),pan=.6*(-1)**i) for i in range(20)];put('chimes',f[33]+.4,.30,1.2,1.4,frm=1.2)
put('goat',f[36]+2.62,.40,1.0);put('click',f[39]+.42,.35,1.0);put('rumble',f[39]+.95,.14,.8,1.2,frm=.7,fi=.3);put('chimes',f[40]+.45,.22,1.1,2.3,frm=.6)
put('pillow',f[25]+1.12,.18,.6);put('pop',f[37]+.02,.10,.8)
x=rb(S['e2'][int(11.68*sr):int(13.30*sr)].mean(1),1.05);x=np.stack([x,x],1);add(lp(x,1300)*db(-30-lufs(x)),f[35]+.10);x=rb(S['e2'][int(8.7*sr):int(10.4*sr)].mean(1),1.5);x=np.stack([x,x],1);add(lp(x,1500)*db(-28-lufs(x)),f[37]+.02)
# ---- music
A=S['mus_a']*db(-18.5-lufs(S['mus_a'][12*sr:40*sr]));A2=S['mus_a']*db(-21.5-lufs(S['mus_a'][0:10*sr]));Bm=S['mus_b']*db(-13.0-lufs(S['mus_b'][:21*sr]));Cm=S['mus_c'];MU=np.zeros((M,2))
e=np.sqrt(np.maximum(lp((Cm**2).mean(1),.8),1e-8));Cm=Cm*np.clip((.05/e)**.45,.5,3)[:,None];Cm=Cm*db(-19.5-lufs(Cm[2*sr:34*sr]))
def lay(X,o,a,b,g=1,fi=.004,fo=.03,f=None):
    x=X[int(o*sr):int((o+b-a)*sr)];x=f(x) if f else x;x=fades(x,fi,fo)*g;i=int(a*sr);MU[i:i+len(x)]+=x
bar=60/85*4;d_=S['mus_a'].mean(1)[int(10*sr):int(12.5*sr)];q=np.array([np.sqrt((d_[i:i+480]**2).mean()) for i in range(0,len(d_),480)]);A0=10+(np.argmax(q>.45*q.max())*480)/sr;print('music starts to push at',A0)
lay(A,A0,0,f[2]+.44,1,.004,.02);lay(A,A0+f[2]+.75,f[2]+.75,f[9]+1.1,1,.05,.10);lay(A2,.4,f[10]+.0,f[13],1.35,.10,.02);lay(A,A0+6*bar,f[13],f[15]+.02,.92,.01,.10)
lay(Cm,0.0,f[15]+.15,f[18]+.1,1.15,.2,.25);lay(A2,.4,f[18]+1.12,f[19]+.55,1.4,.02,.02);lay(A,A0+7*bar,f[19]+.60,B-.01,1.05,.01,.004)
lay(Bm,0,TH,f[25]+.95,.95,.002,.25);lay(Bm,f[25]+.95-TH,f[25]+.95,f[26]+.4,.40,.1,.6,lambda x:lp(x,600))
C0=8.4;lay(Cm,C0,f[29]+.35,f[41]-.02,1.12,.6,.5)
def drone(a,b,g,f0=41.2):t=np.arange(int((b-a)*sr))/sr;u=t/(b-a);x=np.sin(2*np.pi*f0*t+1.5*np.sin(2*np.pi*.31*t))*.7+np.sin(2*np.pi*f0*1.498*t)*.25+np.sin(2*np.pi*f0*2.06*t)*.35*u;x=np.tanh(1.6*x)*u**1.2;x=np.stack([x,np.roll(x,300)],1);i=int(a*sr);MU[i:i+len(x)]+=fades(x,.05,.012)*g
drone(B+1.0,TH-.08,.12);drone(f[11],f[12]+2.2,.07,36.7)
# ---- together
au=dec('in/aura.flac');au=np.concatenate([np.zeros((int((TH-1.0)*sr),2)),au]);au=au[:M] if len(au)>=M else np.pad(au,((0,M-len(au)),(0,0)))
v=V+WV;e=np.sqrt(np.maximum(lp((v**2).mean(1),6),0));e=np.minimum(1,e/.09);mus=MU*(1/(1+1.1*e))[:,None]*.80;fx=FX*(1/(1+.85*e))[:,None]*.80;aur=au*(1/(1+.85*e))[:,None]*.55
gt=np.ones(M);gt[int((TH-.06)*sr):int(TH*sr)]=0;mus*=gt[:,None];fx*=gt[:,None]
o=(v+mus+fx+aur)[:N];o[-int(.15*sr):]*=np.linspace(1,0,int(.15*sr))[:,None];o=np.tanh(o*.95);sf.write('mix.wav',o,sr);G=0
for _ in range(4):
    subprocess.run(f'ffmpeg -y -v error -i mix.wav -af volume={G}dB,aresample=192000,alimiter=limit=0.80:attack=3:release=60:level=false,aresample=48000 -ar 48000 final.wav',shell=True,check=True);l=lufs(sf.read('final.wav')[0]);G+=-14-l
dd=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-9)),1);act=e[:N]>.25;fo=sf.read('final.wav')[0]
print('gain',round(G,1),'LUFS',round(l,1),'peak',round(np.abs(fo).max(),2),'len',len(fo)/sr,'| talking: voice',dd(v[:N][act]),'music',dd(mus[:N][act]),'fx',dd((fx+aur)[:N][act]))
for n,(a,b_) in enumerate(zip(F,F[1:])):s_=slice(int(a*sr),int(b_*sr));print(n,f'{a:.2f}',dd(fo[s_]),'v',dd(v[:N][s_]),'m',dd(mus[:N][s_]),'fx',dd((fx+aur)[:N][s_]))
