import numpy as np,subprocess,soundfile as sf,pyloudnorm as pl,sys
from scipy.signal import butter,sosfilt,fftconvolve
sr=48000
F=[0.0, 2.7333, 4.6667, 6.5667, 8.0333, 10.3667, 12.0333, 14.6333, 16.3333, 17.8333, 19.1333, 21.6333, 23.5, 26.2, 29.3, 31.3, 33.7667, 35.2667, 37.8667, 39.8667, 42.3333, 44.8, 47.9, 50.7667, 52.3667, 55.3667, 56.8667, 60.0, 61.7333, 63.4333, 65.5333, 67.3333, 69.4333, 71.5333, 73.7333, 75.8333, 78.7333, 80.8667, 82.7667, 84.3667, 85.7667, 88.3667, 90.2333, 91.9667, 94.7, 96.4333, 98.4333, 100.8333, 102.0333, 103.3667, 105.8667, 107.7667, 110.0333, 114.3333]
END=F[-1];N=int(END*sr);M=N+5*sr
TLOVE=27.691;TBL=43.373;T0=58.187
L=[["m1", 0.05, 2.86, 0.04, 1.08, 1.0], ["m1", 3.4, 5.0, 2.783, 1.0, 1.0], ["m1", 5.47, 7.33, 4.687, 1.04, 1.0], ["m1", 7.33, 8.6, 6.587, 1.02, 1.0], ["m1", 8.91, 11.32, 8.053, 1.05, 1.0], ["m1", 11.33, 12.66, 10.417, 1.0, 1.0], ["m1", 12.81, 15.6, 12.053, 1.09, 1.0], ["m1", 15.82, 16.95, 14.753, 1.0, 1.0], ["m1", 17.25, 18.66, 16.363, 1.02, 1.0], ["m1", 18.92, 19.9, 17.933, 1.0, 1.0], ["m1", 20.13, 22.68, 19.153, 1.06, 1.0], ["m1", 23.0, 24.0, 22.033, 1.0, 1.0], ["m1", 24.49, 27.3, 23.52, 1.07, 1.0], ["m1", 27.34, 30.28, 26.26, 1.02, 1.0], ["m1", 30.48, 32.43, 29.32, 1.03, 1.0], ["g1", 0.62, 3.14, 31.33, 1.06, 1.0], ["m1", 32.57, 33.9, 33.847, 1.0, 1.0], ["g1", 4.13, 4.84, 36.117, 1.0, 1.0], ["m2", 0.14, 2.0, 37.927, 1.0, 1.0], ["m2", 2.77, 5.0, 39.947, 1.0, 1.0], ["m2", 5.26, 6.38, 43.083, 1.0, 1.0], ["m2", 6.67, 9.8, 47.92, 1.12, 1.0], ["m2", 10.11, 11.54, 50.817, 1.0, 1.0], ["r1", 0.22, 3.5, 52.387, 1.12, 1.0], ["b1", 0.12, 1.56, 55.397, 1.0, 1.0], ["r1", 3.66, 5.5, 56.917, 1.0, 1.0], ["b1", 3.08, 4.4, 60.32, 1.0, 1.0], ["m2", 11.8, 12.8, 62.183, 1.0, 1.0], ["m2", 13.45, 15.54, 63.453, 1.03, 1.0], ["m2", 15.55, 17.32, 65.553, 1.02, 1.0], ["m2", 17.39, 19.42, 67.353, 1.0, 1.0], ["m2", 19.84, 21.22, 69.933, 1.0, 1.0], ["m2", 21.55, 23.3, 73.933, 1.0, 1.0], ["m2", 23.33, 24.4, 88.967, 1.0, 1.0], ["m2", 24.36, 25.97, 90.293, 1.0, 1.0], ["m2", 26.1, 29.06, 91.987, 1.09, 1.0], ["m2", 29.1, 30.54, 94.85, 1.0, 1.0], ["m2", 30.6, 32.03, 96.653, 1.0, 1.0], ["m2", 32.06, 34.46, 98.453, 1.04, 1.0], ["m2", 34.58, 35.42, 100.953, 1.0, 1.0], ["g1", 5.58, 6.44, 102.253, 1.0, 1.0], ["g1", 8.54, 10.26, 103.817, 1.0, 1.0], ["j1", 0.31, 1.46, 108.567, 1.0, 1.0], ["j1", 2.22, 3.98, 110.433, 1.0, 1.0]]
def dec(p):
    subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-ar',str(sr),'-ac','2','/tmp/x.wav'],check=True);return sf.read('/tmp/x.wav')[0]
S={f:dec(f'in/{f}.mp3') for f in 'mus_a mus_b mus_c m1 m2 g1 r1 b1 j1 wing chairs gone smash unfold mug shut wind impact whoosh cloth birds foot fire pillow inhale tick ding blast flop'.split()}
bq=lambda x,f,k:sosfilt(butter(2,f,k,fs=sr,output='sos'),x,axis=0)
lp=lambda x,f:bq(x,f,'low');hp=lambda x,f:bq(x,f,'high');bp=lambda x,a,b:bq(x,[a,b],'band');db=lambda d:10**(d/20)
def lufs(x):y=x if len(x)>sr*.5 else np.concatenate([x]*int(np.ceil(sr*.5/len(x))));return pl.Meter(sr,block_size=.4).integrated_loudness(y)
def fades(x,a=.005,b=.02):
    x=x.copy();i=max(1,min(len(x)//2,int(a*sr)));j=max(1,min(len(x)//2,int(b*sr)));x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
def rb(x,k,p=1):
    if k==1 and p==1:return x
    sf.write('/tmp/i.wav',x,sr);subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/i.wav','-af',f'rubberband=tempo={k}:pitch={p}:transients=crisp:window=short:formant=preserved','/tmp/o.wav'],check=True);x=sf.read('/tmp/o.wav')[0];return x if x.ndim==1 else x.mean(1)
r=np.random.default_rng(1);k_=np.arange(int(2.6*sr))/sr;ir=np.stack([hp(r.normal(size=len(k_)),140)*np.exp(-k_*2.6) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));hall=lambda x:np.stack([fftconvolve(x[:,c],ir[:,c])[:M] for c in(0,1)],1)
V=np.zeros((M,2))
for f,a,b,t0,k,_ in L:
    x=fades(S[f][int(a*sr):int(b*sr)],.006,.03).mean(1);x=rb(x,k);x=np.stack([x,x],1);x=hp(x,80);t=-17+{'j1':.6,'r1':.4,'b1':.2}.get(f,0);x=x*db(t-lufs(x));i=int(t0*sr);V[i:i+len(x)]+=x
def comp(x,th,ra):e=np.sqrt(np.maximum(lp((x**2).mean(1),25),1e-10));g=np.where(e>db(th),(e/db(th))**(1/ra-1),1);return x*g[:,None]
V=comp(V+.20*bp(V,2800,6500)+.10*bp(V,150,300),-22,2.5)*db(3.5)
FX=np.zeros((M,2));ON={}
for n in 'wing gone smash mug shut impact whoosh cloth foot pillow tick ding blast flop'.split():
    e_=np.abs(S[n]).max(1);k=240;e_=np.array([e_[i:i+k].max() for i in range(0,len(e_),k)]);ON[n]=float(np.argmax(e_>.35*e_.max()))*k/sr
print({k:round(v,2) for k,v in ON.items()})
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
f=F;TH=f[35]+1.02
# --- places
bed('wind',0,f[2],-37,.02,.05);bed('birds',0,f[2],-37,.1,.05);bed('wind',f[8],f[10],-36);bed('birds',f[8],f[10],-37,.05,.05);bed('fire',f[6],f[8],-36,.05,.05);bed('fire',f[14],f[18],-36,.05,.1)
bed('wind',f[18]+.8,f[21],-37,.5,.1);bed('wind',f[21],f[26],-32,.3,.1);bed('wind',f[27],f[33],-34,.4,.05);bed('wind',f[33]+.40,TH-.06,-23,.12,.004);bed('chairs',f[33]+.55,TH-.06,-25,.25,.004);bed('wind',TH,f[41],-25,.05,.3);bed('chairs',TH+.4,f[39]+.3,-27,.3,.05)
bed('wind',f[41]+.6,f[46],-39,.5,.2);bed('birds',f[46],f[53]-.1,-36,.3,.6);bed('fire',f[46],f[53]-.1,-39,.2,.6)
# --- the calm part
[put('pillow',f[4]+.05+.11*i,.14,1.8+.05*(i%4),.18,pan=.35*(-1)**i) for i in range(17)];put('pillow',f[5]+1.02,.34,1.2)
[put('mug',f[6]+a,.34,1+.06*i) for i,a in enumerate((.55,1.25,1.95))]
[put('tick',f[10]+a,b,1.25,.12) for a,b in((.22,.45),(.67,.32),(1.12,.20),(1.42,.10))]
put('whoosh',f[12]+.18,.18,1.4,.5);put('cloth',f[12]+.35,.16,1.1,.8);put('ding',TLOVE,.16,.75,2.2)
put('cloth',f[18]+.62,.14,.9,.8);put('impact',TBL+.10,.24,.55,1.6);put('impact',TBL+.66,.20,.60,1.6)
# --- the moth
put('unfold',f[21]-.35,.85,1.0,4.0,frm=.75,fi=.35);put('wing',f[21]+.95,.62,.62);put('impact',f[21]+1.0,.38,.6,2.4);put('gone',f[21]+1.2,.26,.8,1.6)
[put('chairs',f[22]+.33*i+.05,.13,1.3,.25,frm=2.3,fi=.02) for i in range(8)]
[put('wing',f[24]+a,g,.7) for a,g in((.5,.24),(1.75,.26),(2.7,.24))]
put('shut',f[25]+.10,.62);[put('wing',f[26]+a,.28,.68) for a in(.45,1.5)]
put('gone',T0,.80,.85,2.6);put('gone',T0+.10,.45,.62,2.8);put('impact',T0,.30,.7,1.5)
[put('wing',f[29]+a,.36,.62) for a in(.25,1.3)];put('gone',f[30]+.1,.20,1.3,1.6);put('gone',f[30]+.95,.16,1.45,1.6);put('wing',f[32]+.25,.32,.62)
TF=f[33]+.42;put('wing',TF+.10,1.0,.55);put('blast',TF+.12,.75,.9,2.0);put('impact',TF+.12,.55,.75,2.0);put('smash',TF+.38,.32,1.1,.8,pan=-.4);put('smash',TF+.95,.26,.95,.8,pan=.4);put('smash',f[34]+1.75,.20,1.05,.7,pan=-.5)
# --- the aura and the run
put('inhale',TH-1.0,.55,1.0,.94,frm=.35,fi=.25,fo=.02);put('impact',TH,.85,.8,2.6,fo=1.6);put('blast',TH+.01,.60,.85,2.0);put('smash',TH+.10,.24,.8,1.0)
[(put('foot',f[36]+a,.42,.9,.4),put('flop',f[36]+a,.30,1.2,.4),put('whoosh',f[36]+a+.10,.24,1.15,.35,pan=.4*(-1)**i)) for i,a in enumerate((.02,.32,.62,.90,1.18,1.46,1.76))]
W_=f[37]+.72;put('wing',W_-.05,.75,.75);put('smash',W_,.95,.9);put('impact',W_,.55,1.0,1.4);put('whoosh',W_+.25,.35,.9)
put('whoosh',f[38]+.35,.40,.75);put('wing',f[38]+.9,.26,.6)
H=f[39]+.34;put('whoosh',H-.12,.60,.9);put('smash',H,1.0,.82);put('smash',H+.02,.7,1.15);put('impact',H,1.0,.8,2.4);put('blast',H,.80,.8,2.2);put('gone',H+.12,.45,.8,2.4)
[put('wing',f[40]+a,g,.85) for a,g in((.20,.55),(1.05,.40),(1.95,.26))];put('cloth',f[40]+.15,.36,1.2,.9);put('cloth',f[40]+.95,.26,1.3,.9);put('gone',f[40]+.4,.28,.9,2.4)
put('flop',f[41]+.16,.46,1.1,.6);put('foot',f[41]+.16,.38,1.3,.3);put('pillow',f[41]+.50,.50,.8);put('flop',f[41]+.50,.28,.8,.6)
# --- gold snow, morning
put('gone',f[43]+.2,.20,1.15,2.4);put('gone',f[44]+.05,.24,1.35,1.8);put('ding',f[44]+1.35,.10,.9,1.2)
put('mug',f[46]+.75,.42);put('impact',f[49]+2.05,.16,.55,1.8);put('impact',f[52]+2.47,.60,.7,1.9,fo=1.4)
# --- music
def level(X,p=.45,ref=.05,f0=.8):e=np.sqrt(np.maximum(lp((X**2).mean(1),f0),1e-8));return X*np.clip((ref/e)**p,.4,4)[:,None]
A=level(S['mus_a'],.6);A=A+.8*hp(A,900);A=A*db(-19.5-lufs(A[2*sr:56*sr]));Cm=level(S['mus_c'],.5);Cm=Cm*db(-20.0-lufs(Cm[2*sr:30*sr]));Bq=S['mus_b'];Bq=Bq+.5*hp(Bq,1800)
x_=np.abs(Bq).mean(1);k=int(.005*sr);e_=np.array([x_[i:i+k*8].mean() for i in range(int(10.9*sr),int(11.6*sr),k)]);bd=10.9+np.argmax(np.diff(e_))*.005+.03;print('drop at',bd)
Bm=Bq*db(-12.6-lufs(Bq[int(bd*sr):int(22.8*sr)]));Bi=level(Bq[:int(bd*sr)],.4);Bi=Bi*db(-20.5-lufs(Bi[sr:]))
MU=np.zeros((M,2))
def lay(X,o,a,b,g=1,fi=.004,fo=.03,f=None):
    x=X[int(o*sr):int((o+b-a)*sr)];x=f(x) if f else x;x=fades(x,fi,fo)*g;i=int(a*sr);MU[i:i+len(x)]+=x
lay(A,.35,0,f[14]+.05,1.0,.01,.5);lay(Cm,9.6,f[14],f[18]+.4,.95,.5,.9);lay(A,29.0,f[18]+.3,TBL-.02,.72,.6,.05)
lay(A,45.2,f[21]+.95,T0-.02,1.15,.03,.02);lay(A,33.9,T0+1.4,f[30]+.1,.55,1.0,.5,lambda x:lp(x,1400))
Q0=f[30]+.1;lay(Bi,bd-(TH-.06-Q0),Q0,TH-.06,1.0,.8,.004);lay(Bm,bd,TH,f[41]+.14,1.0,.002,.05)
lay(Cm,1.0,f[41]+.9,f[51]+.30,1.05,.5,.7);lay(Cm,20.4,f[52]+.35,f[53]-.02,.95,.5,.5)
def drone(a,b,g,f0=41.2):t=np.arange(int((b-a)*sr))/sr;u=t/(b-a);x=np.sin(2*np.pi*f0*t+1.5*np.sin(2*np.pi*.31*t))*.7+np.sin(2*np.pi*f0*1.498*t)*.25+np.sin(2*np.pi*f0*2.06*t)*.35*u;x=np.tanh(1.6*x)*u**1.2;x=np.stack([x,np.roll(x,300)],1);i=int(a*sr);MU[i:i+len(x)]+=fades(x,.05,.012)*g
drone(f[19]+.3,TBL,.10,36.7);drone(TBL+.8,f[21]+.95,.14,41.2);drone(f[32],TF,.09,36.7);drone(f[50]+.2,f[51]+.75,.045,55)

# ---- together
au=dec('in/aura.flac');au=np.concatenate([np.zeros((int((TH-1.0)*sr),2)),au]);au=au[:M] if len(au)>=M else np.pad(au,((0,M-len(au)),(0,0)))
v=V;e=np.sqrt(np.maximum(lp((v**2).mean(1),6),0));e=np.minimum(1,e/.09);mus=MU*(1/(1+1.1*e))[:,None]*.84;fx=FX*(1/(1+.85*e))[:,None]*.80;aur=au*(1/(1+.85*e))[:,None]*.55
gt=np.ones(M);gt[int((TH-.06)*sr):int(TH*sr)]=0;mus*=gt[:,None];fx*=gt[:,None]
o=(v+mus+fx+aur)[:N];o[-int(.15*sr):]*=np.linspace(1,0,int(.15*sr))[:,None];o=np.tanh(o*.95);sf.write('mix.wav',o,sr);G=0
for _ in range(4):
    subprocess.run(f'ffmpeg -y -v error -i mix.wav -af volume={G}dB,aresample=192000,alimiter=limit=0.80:attack=3:release=60:level=false,aresample=48000 -ar 48000 final.wav',shell=True,check=True);l=lufs(sf.read('final.wav')[0]);G+=-14-l
dd=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-9)),1);act=e[:N]>.25;fo=sf.read('final.wav')[0]
print('gain',round(G,1),'LUFS',round(l,1),'peak',round(np.abs(fo).max(),2),'len',len(fo)/sr,'| talking: voice',dd(v[:N][act]),'music',dd(mus[:N][act]),'fx',dd((fx+aur)[:N][act]))
for n,(a,b_) in enumerate(zip(F,F[1:])):s_=slice(int(a*sr),int(b_*sr));print(n,f'{a:.2f}',dd(fo[s_]),'v',dd(v[:N][s_]),'m',dd(mus[:N][s_]),'fx',dd((fx+aur)[:N][s_]))
