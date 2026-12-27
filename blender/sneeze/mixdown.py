import json,numpy as np,soundfile as sf,subprocess
from scipy.signal import butter,sosfilt
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];sr=44100;N=int(F[-1]*sr);v,_=sf.read('voice.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];m,_=sf.read('music.wav');m=np.pad(m,((0,max(0,N-len(m))),(0,0)))[:N];r=np.random.default_rng(3)
def w(k,p,e=1,c=0):return [x for x in T['words'] if F[k]-.02<=x[1]<F[k+1] and x[0].lower().startswith(p)][c][e]
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x);q=lambda d:np.arange(int(d*sr))/sr;fx=np.zeros((N+6*sr,2))
def put(t,x,g,pan=0):i=max(0,int(t*sr));x=np.asarray(x)[:len(fx)-i];fx[i:i+len(x),0]+=x*g*min(1,1-pan);fx[i:i+len(x),1]+=x*g*min(1,1+pan)
def nz(d,a,b):x=bp(r.normal(size=int(d*sr)),a,b);return x/(np.std(x)+1e-9)*.3
def pop(t,g=.25,f=420):k=q(.12);put(t,np.sin(2*np.pi*(f*k+f*.9*k*k*4))*np.exp(-k*38),g)
def thud(t,g=.3):k=q(.25);put(t,np.sin(2*np.pi*95*k)*np.exp(-k*24)+nz(.25,80,900)*np.exp(-k*40),g)
def charge(t0,t1,f0=380,f1=1150,g=.05,step=.075):
    t=t0
    while t<t1:u=(t-t0)/(t1-t0);f=f0*(f1/f0)**u;k=q(.09);put(t,np.sin(2*np.pi*f*k)*np.exp(-k*30),g);t+=step
def ding(t,g=.10,f=1320):k=q(1.0);put(t,(np.sin(2*np.pi*f*k)+.4*np.sin(2*np.pi*f*2.01*k))*np.exp(-k*5),g)
def bellfx(t,g=.17):
    k=q(2.2);x=sum(a*np.sin(2*np.pi*1180*r_*k+p)*np.exp(-k*d) for r_,a,d,p in((1,1,2.2,0),(2.01,.6,3.2,1),(2.74,.45,4.4,2),(4.07,.25,6.5,0),(.5,.35,1.8,1)));put(t,x,g*.42);put(t+.36,x,g*.20);put(t+.72,x,g*.10);put(t,nz(.02,3000,9000)*np.exp(-q(.02)*220),g)
def whoosh(t,d,g=.10):k=q(d);put(t,nz(d,400,2600)*np.sin(np.pi*k/d)**2,g)
def step(t,g=.05):thud(t,g)
tt=np.arange(N)/sr
def wind(a,b,g0,g1,lo=300,hi=1800,rise=1):
    k=q(b-a);u=k/(b-a);x=nz(b-a+.01,lo,hi)[:len(k)]*(g0+(g1-g0)*u)*np.minimum(1,k/.08)*np.minimum(1,(k[-1]-k)/.05)*(1+.25*np.sin(2*np.pi*5*k));put(a,x,1)
def tremblefx(a,b,g=.05,f=46):k=q(b-a);put(a,np.sign(np.sin(2*np.pi*f*k))*.4*np.sin(np.pi*np.minimum(1,k/(b-a)))+nz(b-a+.01,60,240)[:len(k)]*np.sin(2*np.pi*13*k),g)
def blast(t,g=.6,d=2.2):
    k=q(d);f=70*np.exp(-k*1.6)+26;x=np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-k*1.7);put(t,x,g);put(t,nz(d,60,900)*np.exp(-k*2.6),g*.9);put(t,nz(d,900,7000)*np.exp(-k*5),g*.6)
def clank(t,g=.10,f=700):k=q(.5);put(t,sum(a_*np.sin(2*np.pi*f*r_*k)*np.exp(-k*d_) for r_,a_,d_ in((1,1,12),(2.32,.7,16),(3.9,.5,22),(5.6,.3,28)))+nz(.5,2000,8000)*np.exp(-k*60),g)
def fly(t,d,g=.16):k=q(d);f=900-500*k/d;put(t,nz(d,250,3200)*np.sin(np.pi*k/d)**1.5,g);put(t,np.sin(2*np.pi*np.cumsum(f)/sr)*np.sin(np.pi*k/d)**2,g*.10)
tremblefx(F[0]+.1,F[1],.05);tremblefx(F[1],F[2]-.05,.10);blast(F[2],.34,1.0);wind(F[2],F[3],.12,.02,500,3000);tremblefx(F[3],F[4]-.05,.12,52);blast(F[4],.30,.9);thud(w(4,'mayor')-.06,.2);pop(w(4,'mayor')-.06,.10,300)
wind(F[5],F[7],.02,.03,200,900)
for i in range(9):put(F[7]+i*.15,nz(.09,1500,6000)*np.sin(np.pi*q(.09)/.09),.05,(-.4,.4)[i%2])
for c_ in range(3):thud(w(8,'no',c=c_)-.03,.34);pop(w(8,'no',c=c_)-.03,.10,600)
for i in range(5):thud(F[9]+.30*i*2.0+.0,.55)
for i in range(3):blast(F[9]+.02+.60*i,.20,.5)
thud(w(12,'step')+.30,.36);whoosh(w(12,'step')-.05,.35,.12)
for i,ti in enumerate([w(17,'put')-.05+.07*((j*3)%7) for j in range(7)]):clank(ti,.075,[620,760,540,820,700,900,580][i])
clank(w(17,'put')+.55,.07,1050)
wind(F[19]+.18,F[20],.03,.10);wind(F[20],F[25]-.06,.10,.34,300,2400);k=q(F[25]-.06-F[19]-.18);put(F[19]+.18,np.sin(2*np.pi*np.cumsum(120+260*(k/k[-1])**2)/sr)*(k/k[-1])**1.5*np.minimum(1,(k[-1]-k)/.03),.10)
for i in range(16):put(F[21]+i*.085,nz(.06,200,1400)*np.exp(-q(.06)*30),.10,r.uniform(-.5,.5))
for i in range(9):put(F[22]+.1+i*.13,nz(.05,500,3000)*np.exp(-q(.05)*50),.12,r.uniform(-.5,.5))
wind(F[22],F[23],.14,.05,120,700)
pop(w(27,'thing')-.10,.20,500);k=q(.35);put(F[28]+.05,np.sin(2*np.pi*(300*k+500*k*k))*np.exp(-k*9),.08)
tb=w(30,'achoo',2)-.02;blast(tb,.85,2.6);wind(tb+.05,F[31]+.3,.30,.12,200,2500)
fly(F[31],1.05,.26);fly(F[32]+.05,1.0,.24);fly(w(33,'wedding')-.75,1.0,.24);wind(F[34],F[35],.16,.20,300,2600)
for i in range(10):put(F[31]+.15+i*.07,nz(.04,700,4000)*np.exp(-q(.04)*60),.09,-.6+.12*i)
tm=w(35,'moon')-.08;blast(tm,.55,1.4)
for i in range(10):thud(tm+.5+r.uniform(0,.8),.05)
clank(w(36,'first')-.12,.035,1900)
wind(F[38],F[40],.03,.012,200,900);clank(F[38]+.5,.045,640)
put(w(40,'nostril',2)+.28,nz(.10,900,5000)*np.sin(np.pi*q(.10)/.10),.12);put(w(40,'nostril',2)+.50,nz(.14,900,5000)*np.sin(np.pi*q(.14)/.14),.16)
wind(F[41],F[42]-.03,.12,.42,300,2600)
def comp(x,th=.22,ra=3):e=np.sqrt(sosfilt(butter(1,18,fs=sr,output='sos'),x**2).clip(1e-9));return x*np.where(e>th,(e/th)**(1/ra-1),1)
v=sosfilt(butter(2,80,'high',fs=sr,output='sos'),v);v=v+.22*bp(v,140,320)+.20*bp(v,2600,6500);v=comp(v)*1.5
e=np.sqrt(sosfilt(butter(1,5,fs=sr,output='sos'),v**2).clip(0));duck=1/(1+8.5*np.clip(e,0,.3)/.3*.42);m=m/np.sqrt((m**2).mean())*.084
g=np.ones(N)
for a,b,kk in((F[25]-.05,F[26]-.03,.45),(w(30,'achoo')-.05,tb-.03,.05),(F[30]-.25,w(30,'achoo'),.12)):g*=1-(1-kk)*np.clip(np.minimum((tt-a)/.05+.5,(b-tt)/.03+.5),0,1)
g*=1+.38*np.clip(np.minimum((tt-tb)/.02,(tm+.2-tt)/.2),0,1)
for a_ in(F[42]-.03,):fx[int(a_*sr):]*=0;g[int(a_*sr):]=0
mus=m*(duck*g)[:,None];o=mus+np.stack([v,v],1)*.70+fx[:N]*.9*(duck**.6)[:,None];o=np.tanh(o*1.05)*.95;sf.write('mix.wav',o,sr)
subprocess.run('ffmpeg -y -loglevel error -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 final.wav',shell=True)
d=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);print('voice',d(v*.62),'music',d(mus),'fx',d(fx[:N]*.9));print('music per shot',[d(mus[int(a*sr):int(b*sr)]) for a,b in zip(F,F[1:])])
