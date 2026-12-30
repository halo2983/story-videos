import numpy as np,subprocess,soundfile as sf,pyloudnorm as pl,os
from scipy.signal import butter,sosfilt,fftconvolve
sr=48000;END=77.95;N=int(END*sr);M=N+4*sr
TH,ST,RT,NV,RU=(36.861, 75.03699999999999, 5.813, 12.097, 63.09)
L=[['milo1', 0.02, 3.42, 0.05, 1.18, 1.0], ['milo1', 3.7, 4.55, 3.253, 1.1, 1.0], ['milo1', 4.78, 5.6, 4.32, 1.0, 1.0], ['milo1', 5.86, 6.56, 5.613, 1.0, 1.0], ['milo1', 7.03, 7.98, 7.447, 1.1, 1.0], ['milo1', 8.04, 9.86, 8.483, 1.15, 1.0], ['milo3', 0.02, 3.7, 10.18, 1.2, 1.0], ['milo1', 10.12, 12.42, 13.467, 1.14, 1.0], ['milo1', 12.64, 15.1, 15.587, 1.12, 1.0], ['milo1', 15.34, 17.38, 18.033, 1.08, 1.0], ['milo1', 17.62, 18.82, 20.307, 1.1, 1.0], ['milo1', 20.62, 23.0, 21.68, 1.1, 1.0], ['milo2', 0.12, 0.86, 26.51, 1.0, 1.0], ['milo2', 1.3, 2.06, 27.333, 1.0, 1.0], ['mon2', 0.18, 2.76, 30.127, 1.15, 1.0], ['milo2', 2.48, 3.85, 33.79, 1.0, 1.0], ['milo2', 4.44, 5.98, 35.345, 1.06, 1.0], ['milo2', 6.32, 7.5, 45.083, 1.0, 1.0], ['milo2', 7.88, 9.22, 48.957, 1.0, 1.0], ['mon2', 3.44, 4.3, 50.58, 1.0, 1.0], ['mon2', 4.66, 6.5, 51.52, 1.0, 1.0], ['milo3', 4.44, 5.56, 56.767, 1.0, 1.0], ['milo3', 6.16, 7.24, 60.117, 1.0, 1.0], ['milo3', 7.88, 9.8, 61.367, 1.08, 1.0], ['milo3', 10.04, 10.62, 64.007, 1.0, 1.0], ['milo3', 11.02, 12.54, 70.217, 1.0, 1.0], ['milo3', 13.54, 17.28, 73.167, 1.0, 1.0]]

def dec(p):
    o='/tmp/x.wav';subprocess.run(['ffmpeg','-y','-v','error','-i',p,'-ar',str(sr),'-ac','2',o],check=True);return sf.read(o)[0]
S={f:dec(f'in/{f}.mp3') for f in 'milo1 milo2 milo3 mon2 mus_a mus_b mus_c rain skid freeze step gallop roar brake stomp ducks crash roof tap clunk buzz creak crowd whimper neon swish'.split()}
bq=lambda x,f,k:sosfilt(butter(2,f,k,fs=sr,output='sos'),x,axis=0)
lp=lambda x,f:bq(x,f,'low');hp=lambda x,f:bq(x,f,'high');bp=lambda x,a,b:bq(x,[a,b],'band')
def lufs(x):y=x if len(x)>sr*.5 else np.concatenate([x]*int(np.ceil(sr*.5/len(x))));return pl.Meter(sr,block_size=.4).integrated_loudness(y)
db=lambda d:10**(d/20)
def fades(x,a=.005,b=.02):
    x=x.copy();i=max(1,int(a*sr));j=max(1,int(b*sr));x[:i]*=np.linspace(0,1,i)[:,None];x[-j:]*=np.linspace(1,0,j)[:,None];return x
def rb(x,k,p,form='preserved'):
    if k==1 and p==1:return x
    sf.write('/tmp/i.wav',x,sr);subprocess.run(['ffmpeg','-y','-v','error','-i','/tmp/i.wav','-af',f'rubberband=tempo={k}:pitch={p}:transients=crisp:window=short:formant={form}','/tmp/o.wav'],check=True);x=sf.read('/tmp/o.wav')[0];return x if x.ndim==1 else x.mean(1)
r=np.random.default_rng(1);k_=np.arange(int(2.4*sr))/sr;ir=np.stack([hp(r.normal(size=len(k_)),140)*np.exp(-k_*3.0) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));hall=lambda x:np.stack([fftconvolve(x[:,c],ir[:,c])[:M] for c in(0,1)],1)
# ---------------- voices
V=np.zeros((M,2));MO=np.zeros((M,2));IT=np.zeros((M,2))
for n,(f,a,b,s,k,p) in enumerate(L):
    x=fades(S[f][int(a*sr):int(b*sr)],.006,.03).mean(1);last=n==len(L)-1
    if last:
        y=rb(x,1,.86);z=rb(x,1,.50,'shifted');m=min(len(y),len(z));g=np.linspace(.15,1,m);q=y[:m]*1.0+z[:m]*.55*g;q=np.stack([q,np.roll(q,int(.011*sr))],1);q=hp(q,60);q*=db(-17.5-lufs(q));i=int(s*sr);IT[i:i+len(q)]+=q;continue
    x=rb(x,k,p);x=np.stack([x,x],1);mo=f=='mon2';soft=mo and a>3;x=hp(x,38 if mo else 85);x=x*db((-15.5 if mo and not soft else -18 if mo else -17)-lufs(x));i=int(s*sr);(MO if mo else V)[i:i+len(x)]+=x
def comp(x,th,ra):e=np.sqrt(np.maximum(lp((x**2).mean(1),25),1e-10));g=np.where(e>db(th),(e/db(th))**(1/ra-1),1);return x*g[:,None]
V=comp(V+.22*bp(V,2800,6500)+.10*bp(V,150,300),-22,2.5)*db(3.5)
low=np.zeros((M,2));g=int(.06*sr);m=MO.mean(1)
for j in range(0,M-2*g,g//2):
    if np.abs(m[j:j+g]).max()>.004:low[j:j+g]+=(np.interp(np.arange(g)*.5,np.arange(g),m[j:j+g])*np.hanning(g))[:,None]
i=int(50*sr);A_=MO.copy();A_[i:]=0;B_=MO.copy();B_[:i]=0;A_=np.tanh(1.5*(A_+.5*low*(np.arange(M)<i)[:,None]+.35*bp(A_,1500,5000)))*.95;A_+=hall(A_)*.20;B_=B_+.25*low*(np.arange(M)>=i)[:,None]+.35*bp(B_,2500,7000);B_=B_*1.25+hall(B_)*.16;MO=A_+B_
IT=IT+hall(IT)*.30
# ---------------- sounds
F_=np.zeros((M,2));ON=dict(freeze=1.52,skid=.62,step=.08,brake=.16,roar=1.05,swish=.33,stomp=0,crash=0,roof=0,tap=0,clunk=0,neon=.12,whimper=.7)
def put(n,t,g,pitch=1.0,cut=None,pan=0,frm=None,filt=None,fo=None):
    x=S[n]
    if frm is not None:x=x[int(frm*sr):]
    if pitch!=1:i=np.arange(0,len(x)-1,pitch);x=np.stack([np.interp(i,np.arange(len(x)),x[:,c]) for c in(0,1)],1)
    o=0 if frm is not None else ON.get(n,0)/pitch
    if cut:x=fades(x[:int((o+cut)*sr)],.002,min(fo or .4,cut*.8))
    if filt:x=filt(x)
    x=x*(g/(np.abs(x).max()+1e-9));x=x*np.array([min(1,1-pan),min(1,1+pan)]);i=int((t-o)*sr)
    if i<0:x=x[-i:];i=0
    x=x[:M-i];F_[i:i+len(x)]+=x
RA=np.concatenate([S['rain']]*8);RA=hp(RA,120)*db(-31-lufs(RA[:12*sr]))
def rain(a,b,g=1.0,fi=.05,fo=.05,f=None):
    x=fades(RA[int(1.3*a%5*sr):][:int((b-a)*sr)],fi,fo);x=f(x) if f else x;i=int(a*sr);F_[i:i+len(x)]+=x*g
FZ=RT+.10;rain(0,3.43);rain(3.43,4.2,.5);rain(4.2,4.54);rain(4.54,5.33,.5);rain(5.33,FZ,1.5,.02,.03);rain(7.37,26.4,1,.05,.03);rain(26.4,27.34,.6,.02,.02,lambda x:lp(x,600));rain(27.34,28.04,1.2,.02,.02);rain(38.63,40.42,1.2,.02,.02);rain(50.5,53.55,.35,.8,.05);rain(53.57,57.36,1.0,.05,.03);rain(64.2,66.45,1.0,.5,.02);rain(66.47,68.82,1.1,.02,.01);rain(72.37,ST+.12,1.0,.05,.03)
put('skid',1.02,.42,1.0,1.1);put('skid',3.34,.34,1.18,.7,.2);put('skid',3.38,.26,.95,.7,-.4);put('swish',4.48,.22);put('freeze',FZ+.02,.34);put('freeze',4.56,.10,1.4)
put('buzz',NV+.2,.05,1.0);put('creak',NV+.15,.05,.9,1.0,frm=.9)
for i,(t,g) in enumerate(((13.707,.34),(14.347,.50),(14.967,.70))):put('step',t,g,.86,1.2)
put('gallop',15.0,.30,.85,filt=lambda x:lp(x,500),cut=2.4,frm=.2);put('creak',17.15,.10,.8,.75,frm=1.4)
put('gallop',17.95,.42,.92,frm=.9,cut=2.3,filt=lambda x:lp(x,1400));put('crowd',20.25,.40,1,1.4);put('crowd',20.45,.22,1.2,1.1,.4);put('ducks',22.75,.10,1.05,.9,frm=2.2);put('gallop',21.6,.26,.92,frm=.9,cut=2.2,filt=lambda x:lp(x,500))
put('gallop',23.75,.85,1.0,frm=.75,cut=2.65,fo=.05);put('step',24.4,.5,.8,.8);put('step',24.97,.55,.8,.8);put('step',25.54,.65,.8,.8);put('step',26.05,.7,.8,.5);put('crash',24.75,.22,1.1,.6,.4);put('crash',25.5,.26,.95,.6,-.4);put('roar',25.7,.40,.85)
put('brake',27.42,.62,1.0,1.4,fo=.8);put('step',28.03,.75,.62,1.6);put('freeze',28.06,.26)
put('roar',30.35,.30,.8,1.2);put('roar',31.55,.34,.75,1.0);put('stomp',32.87,.80,.9);put('step',32.87,.6,.8,.7);put('ducks',33.3,.12,1.1,.5,frm=2.25);put('ducks',34.75,.10,1.15,.5,frm=2.25)
put('step',TH,.8,.55,1.8);put('roar',38.75,.30,.8,.9);put('crash',39.05,.62,.9);put('swish',39.25,.3,.7);put('freeze',40.46,.42);put('crash',40.2,.2,1.2,.25)
for j in range(8):t=41.633+.26+.33*j;put('roof',t,.34,.95+.05*j,.5,(-.35)**(j%2) if 0 else (.3 if j%2 else -.3));put('swish',t+.17,.13,1.1+.05*j,pan=(-.3 if j%2 else .3))
put('swish',44.36,.32,.7);put('tap',46.39,.92,.92);put('freeze',46.33,.10,1.3)
for t in(47.567,47.69):put('buzz',t,.05,1.3,.2,frm=.4)
put('clunk',47.82,.20,.7,.6);put('whimper',48.05,.13,.62,1.3);put('whimper',50.9,.14,.6,2.6);put('whimper',53.0,.12,.7,.6)
CL=[.42,.78,1.10,1.40,1.67,1.92,2.14,2.34]
for i,t in enumerate(CL):put('clunk',53.567+t,.16+.085*i,.78+.02*i,pan=(-.4 if i%2 else .4)*(1-i/9))
put('swish',57.22,.22,.9);put('freeze',57.37,.26);put('whimper',56.7,.09,.6,1.2)
for a,b,g in((.20,.68,.10),(1.02,1.50,.15),(1.88,3.12,.22)):put('buzz',58.167+a,g,.9,b-a,frm=.35);put('clunk',58.167+a,g*1.2,1.2,.25);put('clunk',58.167+b,g*2.2,.72)
put('creak',60.25,.26,.72,1.1,frm=1.2)
put('neon',RU+.12,.50,.9);put('step',RU+.14,.35,.6)
put('gallop',64.47,.60,.95,frm=1.05,cut=2.0,fo=1.8);put('step',64.45,.6,.8,.8);put('ducks',65.3,.05,1.1,.4,frm=2.25)
for t in(67.49,68.09,68.57):put('buzz',t,.12,1.0,.14,frm=.45)
put('creak',67.0,.20,.62,1.7,frm=.9);put('creak',68.0,.24,.8,.8,frm=1.6);put('clunk',68.827,.75,.60)
for t,p,g in((69.95,1.0,.13),(71.35,1.08,.10)):put('ducks',t,g,p,.5,frm=2.25)
put('freeze',ST+.10,.36);put('creak',ST+.55,.26,.60,1.35,frm=.9)
# ---------------- music. When the sign stops the world, the music stops too
A=S['mus_a']*db(-19.5-lufs(S['mus_a'][11*sr:34*sr]));B=S['mus_b']*db(-13.5-lufs(S['mus_b']));C=S['mus_c']*db(-21-lufs(S['mus_c'][6*sr:30*sr]));MU=np.zeros((M,2));A0=10.63
def lay(X,o,a,b,g=1,fi=.004,fo=.03,f=None):
    x=X[int(o*sr):int((o+b-a)*sr)];x=f(x) if f else x;x=fades(x,fi,fo)*g;i=int(a*sr);MU[i:i+len(x)]+=x
for a,b,g in((0,1.60,1),(1.95,3.44,1),(4.20,4.55,1),(5.33,FZ,1),(7.37,23.88,1.05),(23.88,26.38,1.25)):lay(A,A0+a,a,b,g)
lay(B,0,30.07,32.42,.42,.01,.03,lambda x:lp(x,300))
Bo=TH;b=lambda t:t-Bo
lay(B,0,TH,40.43,.92);lay(B,b(40.43),40.43,41.62,.30,.01,.02,lambda x:lp(x,420));lay(B,b(41.633),41.633,44.72,1.05);lay(B,b(44.733),44.733,46.27,.34,.01,.02,lambda x:lp(x,380))
lay(C,6.0,47.0,68.82,.85,1.5,.012);g=fades(C[int(8*sr):int(16.6*sr)],2.5,.02);
lay(C,24.0,69.6,ST+.10,.80,1.2,.05);dr=np.arange(M)/sr
def drone(a,b,g,f0=36.7):t=np.arange(int((b-a)*sr))/sr;u=t/(b-a);x=np.sin(2*np.pi*f0*t+1.5*np.sin(2*np.pi*.31*t))*.7+np.sin(2*np.pi*f0*1.498*t)*.25+np.sin(2*np.pi*f0*2.06*t)*.35*u;x=np.tanh(1.6*x)*u**1.4;x=np.stack([x,np.roll(x,300)],1);i=int(a*sr);MU[i:i+len(x)]+=fades(x,.05,.012)*g
drone(53.6,61.3,.16);drone(66.47,68.82,.24,41.2);drone(ST+.1,76.985,.22,38.9)
# ---------------- together
au=dec('in/aura.flac');au=np.concatenate([np.zeros((int((TH-1.0)*sr),2)),au])
v=V+MO+IT;e=np.sqrt(np.maximum(lp((v**2).mean(1),6),0));e=np.minimum(1,e/.09);du=(1/(1+1.15*e))[:,None];df=(1/(1+.9*e))[:,None]
mus=MU*du*.80;fx=F_*df*.80;aur=au[:M] if len(au)>=M else np.pad(au,((0,M-len(au)),(0,0)));aur=aur*df*.55
o=(v+mus+fx+aur)[:N];CUT=int(76.985*sr);o[CUT-240:CUT]*=np.linspace(1,0,240)[:,None];o[CUT:]=0
q=int(68.95*sr);tail=np.minimum(1,np.maximum(0,1-(np.arange(N)-q)/(.45*sr)));zz=(np.arange(N)>q)&(np.arange(N)<int(69.5*sr));o[zz]*=tail[zz][:,None]
o=np.tanh(o*.95);sf.write('mix.wav',o,sr);G=0
for _ in range(4):
    subprocess.run(f'ffmpeg -y -v error -i mix.wav -af volume={G}dB,aresample=192000,alimiter=limit=0.80:attack=3:release=60:level=false,aresample=48000 -ar 48000 final.wav',shell=True,check=True);l=lufs(sf.read('final.wav')[0]);G+=-14-l
d=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-9)),1);act=e[:N]>.25;fo=sf.read('final.wav')[0]
print('gain',round(G,1),'LUFS',round(l,1),'peak',round(np.abs(fo).max(),2),'| while talking: voice',d(v[:N][act]),'music',d(mus[:N][act]),'fx',d((fx+aur)[:N][act]))
FR=[0,3.13,4.2,5.33,7.37,8.43,10.1,13.37,15.47,17.93,20.27,21.6,23.9,26.4,27.33,30.07,32.43,33.7,35.3,TH,38.63,40.03,41.63,44.73,47.27,48.77,50.5,53.57,56.57,58.17,61.37,63.87,66.47,69.47,72.37,ST,76.98,77.95]
for a,b_ in zip(FR,FR[1:]):s_=slice(int(a*sr),int(b_*sr));print(f'{a:.2f}',d(fo[s_]),'| v',d(v[:N][s_]),'m',d(mus[:N][s_]),'fx',d((fx+aur)[:N][s_]))
sf.write('voice_only.wav',v[:N]*.7,sr)
