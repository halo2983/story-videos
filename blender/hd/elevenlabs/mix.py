import numpy as np,subprocess,soundfile as sf,pyloudnorm as pl,re,os,sys
from scipy.signal import butter,sosfilt,fftconvolve
sr=48000;END=61.21;N=int(END*sr);M=N+4*sr;tt=np.arange(M)/sr
def dec(p,af=''):
    o='/tmp/x.wav';subprocess.run(['ffmpeg','-y','-v','error','-i',p]+(['-af',af] if af else [])+['-ar',str(sr),'-ac','2',o],check=True);return sf.read(o)[0]
S={f:dec(f'in/{f}.mp3') for f in 'roar tear splash yank cast cable swing bark boom fallers star hook energy ski lake mus_a mus_b mus_c milo1 milo2 milo3 mon1 old1'.split()}
lp=lambda x,f:sosfilt(butter(2,f,'low',fs=sr,output='sos'),x,axis=0)
hp=lambda x,f:sosfilt(butter(2,f,'high',fs=sr,output='sos'),x,axis=0)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x,axis=0)
def lufs(x):
    y=x if len(x)>sr*.5 else np.concatenate([x]*int(np.ceil(sr*.5/len(x))));return pl.Meter(sr,block_size=.4).integrated_loudness(y)
db=lambda d:10**(d/20)
def fades(x,a=.005,b=.02):
    x=x.copy();i=int(a*sr);j=int(b*sr);x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
# ---------------- voices
L=[('milo1',.05,2.52,.06,1.15,1),('milo1',3.14,6.02,2.28,1.25,1),('milo1',6.56,8.50,4.84,1.22,1),('milo1',8.80,10.60,6.46,1.22,1),('milo1',11.10,13.07,7.97,1.30,1),('milo1',13.40,15.04,9.94,1.25,1),('milo1',15.36,17.25,11.92,1.30,1),('milo1',18.60,19.12,13.88,1.0,1),('milo1',19.56,19.92,14.47,1.0,1),('milo1',21.42,23.67,15.10,1.26,1),('old1',.07,2.25,16.98,1.35,1),('milo1',24.22,24.82,18.63,1.0,1),('milo1',25.70,27.50,19.44,1.19,1),('milo1',27.92,29.40,21.06,1.05,1),('milo1',30.05,30.87,22.56,1.0,1),('milo1',31.50,33.84,23.42,1.26,1),('mon1',.17,3.50,31.80,1.50,1),('milo2',.10,.95,34.10,1.0,1.18),('milo3',.02,1.16,43.46,1.0,1.06),('milo3',1.82,2.55,45.53,1.0,1.06),('milo3',3.10,3.72,46.74,1.0,1.06),('mon1',4.60,5.94,47.82,1.0,1),('milo3',4.14,4.81,49.32,1.0,1.06),('milo3',4.99,6.16,50.03,1.0,1.06),('milo3',6.72,8.97,54.52,1.22,1.06),('milo3',9.38,10.81,56.46,1.05,1.06),('milo3',11.27,11.72,58.45,1.0,1.06)]
V=np.zeros((M,2));MO=np.zeros((M,2))
for f,a,b,s,k,p in L:
    x=fades(S[f][int(a*sr):int(b*sr)],.004,.03).mean(1)
    if k!=1 or p!=1:
        sf.write('/tmp/i.wav',x,sr);subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/i.wav','-af',f'rubberband=tempo={k}:pitch={p}:transients=crisp:window=short:formant=preserved','/tmp/o.wav'],check=True);x=sf.read('/tmp/o.wav')[0];x=x if x.ndim==1 else x.mean(1)
    x=np.stack([x,x],1);x=hp(x,85 if f!='mon1' else 38);x=x*db((-17 if f!='mon1' else -15.5)-lufs(x));i=int(s*sr);(MO if f=='mon1' else V)[i:i+len(x)]+=x
def comp(x,th,ra):e=np.sqrt(np.maximum(lp((x**2).mean(1),25),1e-10));g=np.where(e>db(th),(e/db(th))**(1/ra-1),1);return x*g[:,None]
V=comp(V+.22*bp(V,2800,6500)+.10*bp(V,150,300),-22,2.5)*db(3.5)
r=np.random.default_rng(1);k=np.arange(int(2.0*sr))/sr;ir=np.stack([hp(r.normal(size=len(k)),120)*np.exp(-k*3.6) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));hall=lambda x:np.stack([fftconvolve(x[:,c],ir[:,c])[:M] for c in(0,1)],1)
low=np.zeros((M,2))                                      # an octave below, grain by grain
g=int(.06*sr);m=MO.mean(1)
for j in range(0,M-2*g,g//2):
    if np.abs(m[j:j+g]).max()>.004:low[j:j+g]+=(np.interp(np.arange(g)*.5,np.arange(g),m[j:j+g])*np.hanning(g))[:,None]
MO=np.tanh(1.5*(MO+.5*low+.35*bp(MO,1500,5000)))*.95;MO=MO+hall(MO)*.20
# ---------------- sounds
F_=np.zeros((M,2));ON=dict(roar=.62,tear=0,splash=.2,yank=.5,cast=.8,cable=.5,swing=.34,bark=.88,boom=0,fallers=0,star=.12,hook=1.38,energy=.2)
def put(n,t,g,pitch=1.0,cut=None,pan=0,late=0):
    x=S[n]
    if pitch!=1:i=np.arange(0,len(x)-1,pitch);x=np.stack([np.interp(i,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    o=ON.get(n,0)/pitch
    if cut:x=fades(x[:int((o+cut)*sr)],.002,min(.4,cut*.5))
    x=x*(g/(np.abs(S[n]).max()+1e-9));x=x*np.array([min(1,1-pan),min(1,1+pan)]);i=int((t-o)*sr)
    if i<0:x=x[-i:];i=0
    x=x[:M-i];F_[i:i+len(x)]+=x
CK,OF,DG=9.15,11.105,12.88;TH=25.337;CA,TA=27.89,28.49;TE,FA=29.98,31.18;DI=39.18;LI,SL=40.75,42.22;CT=44.78;TR,ST=53.02,53.97
la=S['lake']*db(-37-lufs(S['lake']));la=hp(la,150);
def amb(a,b,g):x=fades(la[int(.5*sr):int((.5+b-a)*sr)],.4,.4);i=int(a*sr);F_[i:i+len(x)]+=x*g
amb(0,21.4,1.0);amb(54.3,61.2,1.0)
put('swing',3.15,.16);put('splash',3.70,.20,1.35,1.0);put('hook',4.2,.10)
for i,t in enumerate((4.85,5.05,5.28,5.5)):put('swing',t,.18,1.15+.1*i,pan=(-.4,.4,-.2,.3)[i])
put('hook',5.75,.14);put('hook',6.75,.10,1.2)
for t in(CK,OF,DG):put('yank',t,.55);put('swing',t+.12,.45)
put('bark',12.02,.30);put('bark',DG+.45,.12,1.12);put('swing',15.99,.32);put('hook',16.5,.10,1.3);put('swing',19.95,.35,.85);put('hook',20.35,.20,.9)
put('energy',TH,.50);put('boom',TH,.40,1.0,1.6)
put('cast',CA+.05,.60);put('swing',CA,.30);put('cable',TA,.75);put('boom',TA,.35,1.2,.8)
put('tear',TE,.85);put('roar',30.55,.70,.85,1.9);put('splash',FA,.95,.80);put('boom',FA,.45,1.0,1.4)
def loop(n,a,b,g,o=.4):x=fades(S[n][int(o*sr):int((o+b-a)*sr)],.05,.08);x=x*(g/(np.abs(S[n]).max()));i=int(a*sr);F_[i:i+len(x)]+=x
loop('ski',35.13,36.28,.75,2.1);loop('ski',36.83,39.18,.85,2.0);put('swing',36.36,.40);put('splash',36.84,.42,1.2,1.0);put('roar',35.75,.36,.95,1.6);put('roar',38.7,.34,1.05,1.0)
put('cable',DI,.60,.9);put('boom',DI,.50,1.1,1.2);put('splash',DI,.50,1.1,1.2);put('splash',LI,.55,1.0,1.3);put('swing',LI+.18,.70,.7);put('swing',41.55,.55,.8);put('roar',41.25,.62,.9,1.0)
put('boom',SL,.58,1.0,1.8);put('splash',SL,.95,.72);put('tear',SL,.40,.9,1.2);put('splash',SL+.42,.45,.9)
put('fallers',43.40,.30);put('bark',CT+.30,.26);put('hook',45.75,.08,1.4);put('cable',50.78,.30,1.2)
for i,x in enumerate((.12,.52,.84,1.10,1.32,1.50)):put('swing',51.4+x,.42+.05*i,.75+.07*i,pan=(-.35)**(i%2) if i%2 else .35)
put('boom',TR,.55,1.0,1.5);put('swing',TR+.10,.70,.6);put('splash',TR,.35,1.2,.9);put('roar',TR+.35,.22,1.7,.7);put('star',ST,.34);put('hook',55.0,.12);put('swing',56.45,.16);put('hook',57.05,.14,1.1);put('bark',60.72,.24,1.05)
au=dec('in/aura.flac')
# ---------------- music
A=S['mus_a'][int(.35*sr):]*db(-19-lufs(S['mus_a']));B=S['mus_b']*db(-13.5-lufs(S['mus_b']));C=S['mus_c']*db(-20-lufs(S['mus_c']));MU=np.zeros((M,2))
def lay(X,o,a,b,g=1,fi=.004,fo=.03):x=fades(X[int(o*sr):int((o+b-a)*sr)],fi,fo)*g;i=int(a*sr);MU[i:i+len(x)]+=x
lay(A,0,0,CK-.03);lay(A,9.87,9.87,OF-.03);lay(A,11.87,11.87,DG-.03);lay(A,1.5,15.30,24.35,1.15,.02,.9)
lay(B,0,TH,CA-.02,.86);lay(B,CA-TH,CA,TA-.03,.22);lay(B,TA-TH,TA,TE-.10,.85);lay(B,TE-TH,TE,FA-.14,.70);lay(B,FA-TH,FA,32.0,1.0,.004,.3)
q=B[int((31.75-TH)*sr):int((35.10-TH)*sr)];q=fades(lp(q,320),.3,.05)*.55;i=int(31.75*sr);MU[i:i+len(q)]+=q
b0=35.13-TH;lay(B,b0,35.13,DI-.05,1.10);lay(B,b0+DI-35.13,DI,SL-.16,1.10);lay(B,b0+SL-35.13,SL,43.55,.90,.004,.7)
lay(A,3.0,43.6,51.36,.95,.3);lay(B,4.80,51.40,TR-.10,.95);lay(C,0,54.35,61.2,1.25,.05,.3)
# ---------------- together
v=V+MO;e=np.sqrt(np.maximum(lp((v**2).mean(1),6),0));e=np.minimum(1,e/.09);du=(1/(1+1.15*e))[:,None];df=(1/(1+.9*e))[:,None]
mus=MU*du*.80;fx=F_*df*.80;aur=au[:M] if len(au)>=M else np.pad(au,((0,M-len(au)),(0,0)));aur=aur*df*.55
o=(v+mus+fx+aur)[:N];z=int(.10*sr);o[-z:]*=np.linspace(1,0,z)[:,None];o=np.tanh(o*.95);sf.write('mix.wav',o,sr)
G=0
for _ in range(4):
    subprocess.run(f'ffmpeg -y -v error -i mix.wav -af volume={G}dB,aresample=192000,alimiter=limit=0.80:attack=3:release=60:level=false,aresample=48000 -ar 48000 final.wav',shell=True,check=True);l=lufs(sf.read('final.wav')[0]);G+=-14-l
d=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-9)),1)
act=e[:N]>.25;print('gain',round(G,1),'LUFS',round(l,1),'| while talking: voice',d(v[:N][act]),'music',d(mus[:N][act]),'fx',d((fx+aur)[:N][act]));fo=sf.read('final.wav')[0]
FR=[0,2.2,4.77,6.3,7.9,9.87,11.87,13.8,15.3,16.93,18.57,19.53,21,22.53,23.57,TH,27.27,29.13,32.13,34.03,35.13,38.23,40.2,43.4,45.47,46.67,47.73,49.27,51.4,54.47,56.27,58.37,61.2];print([(a,d(fo[int(a*sr):int(b*sr)])) for a,b in zip(FR,FR[1:])])
sf.write('voice_only.wav',v[:N]*.7,sr)
