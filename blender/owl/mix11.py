"""Episode 11: the whole mix (runs inside the ElevenLabs sandbox, in/ holds the recordings)"""
import numpy as np,subprocess,soundfile as sf,pyloudnorm as pl,sys
from scipy.signal import butter,sosfilt,fftconvolve
sr=48000
F=[0.0, 3.0, 4.9333, 6.8333, 7.7667, 9.2333, 10.9667, 12.9, 14.1667, 16.7, 18.2333, 20.7333, 22.6667, 25.0, 26.7333, 28.2667, 29.8, 32.9333, 34.4333, 36.7333, 38.2667, 40.8, 42.4, 44.3, 45.9667, 48.8333, 50.1333, 51.6667, 53.6, 57.3, 59.2333, 61.0333, 63.1667, 64.6667, 66.8667, 68.6, 70.1333, 72.2667, 74.0, 76.8, 78.4667, 80.4, 83.2, 86.4667, 88.7667]
END=F[-1];N=int(END*sr);M=N+5*sr;f=F
# file, from, to, shot, start in shot, tempo
L=[('m1', 0.03, 3.12, 0, 0.05, 1.09, 0, 3.84), ('m1', 3.78, 5.76, 1, 0.04, 1.08, 3.08, 6.32), ('m1', 6.27, 8.22, 2, 0.05, 1.08, 5.728, 8.92), ('m1', 8.88, 10.38, 4, 0.03, 1.08, 8.187, 11.04), ('m1', 10.99, 11.93, 5, 0.55, 1.0, 10.347, 12.48), ('m1', 12.43, 14.52, 6, 0.02, 1.09, 11.9, 14.832), ('m1', 14.8, 15.64, 7, 0.3, 1.0, 14.48, 16.048), ('m1', 16.0, 18.68, 8, 0.04, 1.08, 15.6, 18.773), ('m1', 18.72, 20.22, 9, 0.05, 1.05, 18.64, 20.8), ('m1', 20.75, 23.4, 10, 0.04, 1.08, 20.187, 23.493), ('m1', 23.44, 25.36, 11, 0.08, 1.05, 23.36, 25.44), ('g1', 0.18, 2.32, 12, 0.12, 1.0, 0, 99), ('m1', 25.41, 26.66, 13, 0.6, 1.12, 25.36, 26.773), ('m1', 26.74, 27.66, 14, 0.45, 1.0, 26.64, 28.44), ('m1', 28.4, 29.7, 15, 0.12, 1.0, 27.627, 99), ('o1', 0.36, 3.36, 16, 0.08, 1.0, 0, 4.64), ('m2', 0.13, 1.08, 17, 0.25, 1.0, 0, 1.68), ('m2', 1.64, 3.18, 18, 0.05, 1.05, 1.04, 3.696), ('m2', 3.66, 4.6, 19, 0.05, 1.0, 3.16, 5.12), ('m2', 5.09, 6.55, 20, 0.05, 1.0, 4.56, 6.864), ('m2', 6.84, 7.82, 23, 0.35, 1.0, 6.52, 8.208), ('o1', 4.62, 7.68, 24, 0.05, 1.1, 3.28, 9.68), ('m2', 8.18, 10.74, 28, 0.05, 1.06, 7.8, 11.088), ('m2', 11.06, 12.92, 29, 0.05, 1.04, 10.72, 13.488), ('m2', 13.46, 14.26, 32, 0.5, 1.0, 12.88, 14.56), ('m2', 14.52, 16.2, 34, 0.05, 1.03, 14.24, 16.64), ('m2', 16.6, 17.8, 35, 0.1, 1.0, 16.16, 18.24), ('m2', 18.2, 19.18, 36, 0.35, 1.0, 17.76, 19.488), ('m2', 19.44, 20.86, 37, 0.05, 1.0, 19.16, 21.248), ('m2', 21.2, 24.14, 38, 0.04, 1.08, 20.84, 24.4), ('m2', 24.36, 25.92, 39, 0.03, 1.03, 24.12, 26.16), ('m2', 26.12, 27.62, 40, 0.15, 1.0, 25.88, 27.68), ('o1', 9.64, 12.14, 41, 0.12, 1.0, 7.6, 99), ('m2', 27.64, 30.84, 42, 0.05, 1.02, 27.6, 30.96), ('m2', 30.92, 31.8, 43, 0.45, 1.0, 30.8, 99)]
TH=55.3160
VO=[46.035, 46.835, 47.562, 48.071]
def dec(p):
    subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-ar',str(sr),'-ac','2','/tmp/x.wav'],check=True);return sf.read('/tmp/x.wav')[0]
S={f:dec(f'in/{f}.mp3') for f in 'mus_a mus_b mus_c m1 m2 o1 g1 slam whoosh smash rumble pillow chimes night wind impact pop foot gust hoot hoot2 flap flap2 stone stone2 thunder thunder2 chop chop2 snore snore2 pigeon tape breath crowd dive dive2'.split()}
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
V=np.zeros((M,2));SO=np.zeros((M,2))
def edges(n,a,b,lo,hi):
    """begin just before the sound really starts and stop after it really ends"""
    x=S[n].mean(1);h=int(.01*sr);e=lambda t:np.sqrt((x[max(0,int(t*sr)):max(0,int(t*sr))+h]**2).mean()+1e-12);k=max(e(t) for t in np.arange(a,b,.02))*.035;p=a
    while p>max(a-.22,(a+2*lo)/3) and e(p-.01)>k:p-=.01
    q=b
    while q<min(b+.22,hi-.045) and e(q)>k:q+=.01
    return max(0,p-.015),min(q+.02,hi-.03)
for n,a,b,sh,s,k,lo,hi in L:
    a2,b2=edges(n,a,b,lo,hi);x=fades(S[n][int(a2*sr):int(b2*sr)],.006,.03).mean(1);x=rb(x,k,.86 if n=='o1' else 1);x=np.stack([x,x],1);x=hp(x,45 if n=='o1' else 80);t={'o1':-15.6}.get(n,-17)+(-2.0 if sh==41 else 0);x=x*db(t-lufs(x));i=int((F[sh]+s-(a-a2)/k)*sr);print(sh,n,round(a-a2,2),round(b2-b,2),'ends',round((i+len(x))/sr-F[sh],2),'of',round(F[sh+1]-F[sh],2));i=max(0,i);q=SO if n=='o1' else V;q[i:i+len(x)]+=x
def comp(x,th,ra):e=np.sqrt(np.maximum(lp((x**2).mean(1),25),1e-10));g=np.where(e>db(th),(e/db(th))**(1/ra-1),1);return x*g[:,None]
V=comp(V+.20*bp(V,2800,6500)+.10*bp(V,150,300),-22,2.5)*db(3.5)
def under(X):
    low=np.zeros((M,2));g=int(.06*sr);m=X.mean(1)
    for j in range(0,M-2*g,g//2):
        if np.abs(m[j:j+g]).max()>.004:low[j:j+g]+=(np.interp(np.arange(g)*.5,np.arange(g),m[j:j+g])*np.hanning(g))[:,None]
    return low
SO=np.tanh(1.3*(SO+.34*under(SO)+.34*bp(SO,2200,6500)));SO=SO+hall(SO)*.20;WV=SO
# ---- sounds
FX=np.zeros((M,2));ON=dict(slam=.33,whoosh=.64,smash=0,pillow=.21,impact=0,pop=.114,foot=.005,gust=.53,hoot=.70,hoot2=1.2,flap=1.13,flap2=.94,stone=.05,stone2=.12,thunder=.14,thunder2=0,chop=.80,chop2=.80,snore=.33,snore2=.30,tape=.42,dive=1.52,dive2=1.55)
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

def flaps(t0,t1,per,g,p=1.0):
    t=t0
    while t<t1:put('flap2',t,g,p,.9);t+=per
bed('wind',0,f[2],-33);bed('night',f[2],f[8],-38);bed('night',f[10],f[13],-37,.1,.1);bed('wind',f[13],f[18],-35,.3,.1);bed('wind',f[18],f[21]+.6,-25,.1,.2);bed('wind',f[21]+.6,f[27]+.68,-27,.2,.01);bed('wind',f[30]+.6,f[32]+.2,-37,.2,.05);bed('night',f[37],f[38],-36,.02,.02);bed('night',f[42],f[44]-.05,-35,.15,.3)
# the rule
put('flap2',.36,.62,.8,1.0);put('hoot',f[0]+.75,.24,.8,2.0);put('impact',.36,.26,1.2,1.0);flaps(f[1]+.10,f[2]-.2,.62,.42,.9);put('whoosh',f[1]+1.55,.42,.7)
put('stone',f[3]+.30,.62,1.0);put('impact',f[3]+.46,.30,1.3,.8)
put('whoosh',f[5]+.42,.34,1.3);put('pop',f[5]+.76,.24,1.3);put('whoosh',f[5]+1.10,.26,1.0)
put('tape',f[6]+.30,.20,1.1);[put('tape',f[7]+a,.34,1.0+.12*i) for i,a in enumerate((.10,.26,.38,.50))];put('stone',f[7]+.68,.66,.94);put('impact',f[7]+.84,.32,1.2,.8)
[put('foot',f[8]+.18+.37*i,.13,1.0+.05*(i%2)) for i in range(6)];x_=S['pigeon'];put('pigeon',f[8]+.9,.12,1.1,1.4,frm=.0,fi=.1);put('pigeon',f[9]+.05,.34,1.0,1.45,frm=.0,fi=.03);put('flap',f[9]+.42,.10,2.4,.4)
# grandpa
[put('foot',f[11]+.12+.31*i,.12,.85) for i in range(4)];put('impact',f[12]+.10,.42,1.1,1.4);put('flap2',f[12]+.06,.36,.85);put('rumble',f[13]+.05,.20,.8,1.5,frm=1.9,fi=.3)
put('stone',f[14]-.16,.60,.90);put('impact',f[14]+.0,.34,1.0,1.5);put('whoosh',f[15]+.64,.20,1.1);put('impact',f[15]+.64,.20,1.2,.8)
put('hoot',f[16]+2.85,.10,.8,1.4)
# the duel
put('gust',f[18]+.10,.60,.9,1.8);put('gust',f[18]+1.10,.60,.8,1.6);flaps(f[18]+.15,f[19]-.3,.75,.40,.8);[put('whoosh',f[18]+a,.26,1.0+.15*i,pan=.5*(-1)**i) for i,a in enumerate((.55,1.05,1.5,1.9))];put('slam',f[18]+1.75,.20,1.3,.6)
[put(n,f[19]+a,g,p,1.2) for n,a,g,p in(('thunder2',.12,.72,1.1),('thunder',.42,.72,1.0),('thunder2',.80,.92,.9))];put('rumble',f[19]+.8,.24,.8,1.3,frm=2.3)
put('whoosh',f[20]+.30,.42,.7);put('pillow',f[20]+.40,.40,.6);put('slam',f[20]+.40,.40,1.1,.8);put('whoosh',f[20]+1.0,.52,1.1);put('chop',f[20]+1.05,.95,.8);put('chop2',f[20]+1.07,.60,.6);put('impact',f[20]+1.05,.40,1.1,1.2)
put('whoosh',f[21]+.28,.50,.7);put('slam',f[21]+.36,.70,.9);put('smash',f[21]+.62,.72,.8,1.4);put('rumble',f[21]+.36,.42,1.0,1.2,frm=2.3);flaps(f[21]+.72,f[22]+1.7,.66,.60,.75)
put('whoosh',f[22]+1.05,.50,.7);put('gust',f[22]+.10,.30,1.0,1.4);flaps(f[23]+.1,f[24],.75,.22,.8);flaps(f[24]+.3,f[25],.8,.24,.8);[put('gust',t,.42,.9,.8) for t in VO]
put('pop',f[25]+.26,.30,.6);put('whoosh',f[25]+.55,.42,.7);D_=S['dive'];put('dive2',f[27]+.24,.50,.62,.1,fo=.05);put('dive',f[27]+.70,.85,.75,.10,fo=.06)
put('slam',f[27]+.26,.95,.8);put('impact',f[27]+.26,.62,1.0,1.4,fo=.8);put('smash',f[27]+.28,.45,.9,.4,fo=.3);put('flap2',f[27]+.70,.70,.7,.7)
# the aura
put('impact',TH,.62,.8,2.8,fo=1.8);put('gust',TH+.02,.36,.8,1.4)
B=f[29]+1.18;put('foot',B,.30,.7);put('slam',B,.62,.8);put('impact',B,.40,1.0,1.6)
K=f[30]+.55;put('whoosh',K-.08,.30,1.4);put('pillow',K,.85,.75);put('slam',K,.62,1.1);put('impact',K,.80,.9,2.4,fo=1.6);put('flap2',K+.25,.30,.8)
[put('pillow',f[31]+a,.10+.02*i,1.3) for i,a in enumerate((.60,.85,1.10,1.33,1.55))];put('chimes',f[31]+.9,.10,1.6,1.1,frm=1.9,fi=.1);put('pop',f[31]+1.95,.12,.7)
put('pillow',f[32]+.24,.95,.45);put('impact',f[32]+.26,.55,.8,1.2)
[ (put('smash',f[33]+t,g,1.25+.1*i,1.0),put('stone2',f[33]+t-.1,g*.4,1.2)) for i,(t,g) in enumerate(((.42,.60),(.75,.36),(.95,.34),(1.12,.34)))];put('chimes',f[33]+.3,.26,1.0,2.6,frm=.55);bed('crowd',f[33]+1.0,f[35],-27,.3,.35)
[put('whoosh',f[35]+.20+.21*i,.07,2.2,.3) for i in range(6)]
put('snore',f[36]+1.02,.42,1.0,2.0,frm=.32,fi=.04,fo=.3);put('pop',f[36]+1.72,.34,1.2)
put('hoot',f[37]+.1,.10,.9,1.2);put('snore',f[37]+.10,.34,1.0,1.6,frm=.32,fi=.04,fo=.3)
put('breath',f[38]+.25,.24,1.15,2.4,frm=.75,fi=.2,fo=.4);[put('pillow',f[39]+.20+.74/2*i,.12,1.2) for i in range(4)]
put('whoosh',f[40]+.55,.40,.8);put('pillow',f[40]+.66,.55,.5);put('chimes',f[40]+.60,.18,1.0,1.5,frm=.8);bed('crowd',f[40],f[41]+.2,-32,.1,.4)
put('breath',f[42]+.10,.30,.9,3.1,frm=.7,fi=.2,fo=.4);put('snore',f[43]+1.30,.30,1.05,1.0,frm=.32,fi=.04,fo=.3)
# ---- music
A=S['mus_a']*db(-18.5-lufs(S['mus_a'][5*sr:45*sr]));Bm=S['mus_b']*db(-13.0-lufs(S['mus_b'][15*sr:28*sr]));Cm=S['mus_c'];MU=np.zeros((M,2))
e=np.sqrt(np.maximum(lp((Cm**2).mean(1),.8),1e-8));Cm=Cm*np.clip((.05/e)**.45,.5,3)[:,None];Cm=Cm*db(-19.5-lufs(Cm[2*sr:32*sr]))
def lay(X,o,a,b,g=1,fi=.004,fo=.03,f=None):
    x=X[int(o*sr):int((o+b-a)*sr)];x=f(x) if f else x;x=fades(x,fi,fo)*g;i=int(a*sr);MU[i:i+len(x)]+=x
def hit(n,a,b):
    """the strongest attack between a and b (to start on a beat)"""
    x=lp(S[n].mean(1)[int(a*sr):int(b*sr)],150);h=480;e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);d=np.diff(e,prepend=e[0]);return a+max(0,np.argmax(d)-1)*h/sr
b0=hit('mus_a',33.5,36.5);b1=hit('mus_b',16.6,18.4);print('beats',b0,b1)
lay(A,0,0,f[3]+.26,1,.004,.02);lay(A,f[3]+.70,f[3]+.70,f[7]+.60,1,.03,.02);lay(A,f[8],f[8],f[12]+.08,.92,.02,.03)
lay(A,f[12]+.1,f[12]+.1,f[14]-.10,.42,.3,.02,lambda x:lp(x,420));lay(A,b0,f[18],f[25]+.24,1.06,.004,.03)
lay(Bm,b1,TH,f[31]+.10,.95,.002,.30);lay(Bm,b1+f[31]+.1-TH,f[31]+.1,f[32]+.2,.26,.1,.05,lambda x:lp(x,500))
C0=.85;lay(Cm,C0,f[33]+.50,f[35]+1.35,1.1,.3,.04);lay(A,b0+4,f[37],f[38]-.02,.62,.01,.03,lambda x:lp(x,900));lay(Cm,C0+f[38]-f[33]-2.6,f[38]+.05,f[44]-.02,1.15,.4,.7)
def drone(a,b,g,f0=36.7):t=np.arange(int((b-a)*sr))/sr;u=t/(b-a);x=np.sin(2*np.pi*f0*t+1.5*np.sin(2*np.pi*.31*t))*.7+np.sin(2*np.pi*f0*1.498*t)*.25+np.sin(2*np.pi*f0*2.06*t)*.35*u;x=np.tanh(1.6*x)*u**1.2;x=np.stack([x,np.roll(x,300)],1);i=int(a*sr);MU[i:i+len(x)]+=fades(x,.05,.012)*g
drone(f[14]+.6,f[17]+.1,.10);drone(f[25]+.3,f[27]+.68,.16,41.2);drone(f[27]+1.0,TH-.08,.10)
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
