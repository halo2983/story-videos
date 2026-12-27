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

def roar(t,d=.9,g=.16,f=85):k=q(d);x=np.sign(np.sin(2*np.pi*np.cumsum(f*(1-.35*k/d)+6*np.sin(2*np.pi*23*k))/sr))*.5+nz(d,120,900)[:len(k)]*1.2;x=bp(x,70,1100);put(t,x*np.sin(np.pi*np.minimum(1,k/d))**.7,g)
def cluck(t,g=.10):
    for d,f in((0,900),(.10,980),(.20,920),(.33,1350)):k=q(.09 if d<.3 else .22);put(t+d,np.sin(2*np.pi*np.cumsum(f*(1+.35*np.exp(-k*30)))/sr)*np.exp(-k*(26 if d<.3 else 11))*(1+.4*np.sign(np.sin(2*np.pi*70*k))),g)
def chime(t,g=.08,f=440):k=q(2.6);put(t,sum(a_*np.sin(2*np.pi*f*r_*k)*np.exp(-k*d_) for r_,a_,d_ in((1,1,1.3),(2,.5,2),(2.4,.45,2.2),(3,.25,3),(4.5,.2,4))),g)
def birds(a,b,g=.02):
    t=a
    while t<b-.2:
        f=r.uniform(2600,4400);pn=r.uniform(-.8,.8)
        for j in range(r.integers(2,6)):k=q(.07);put(t+j*.09,np.sin(2*np.pi*(f*k+r.uniform(-5000,7000)*k*k))*np.sin(np.pi*k/.07),g,pn)
        t+=r.uniform(.12,.45)
def crick(a,b,g=.004):k=q(b-a);put(a,sum(np.sin(2*np.pi*f*k)*np.clip(np.sin(2*np.pi*16*k+p),0,1)*(np.sin(2*np.pi*.9*k+p)>.2) for f,p in((4300,0),(4650,2)))*np.minimum(1,k/.1)*np.minimum(1,(k[-1]-k)/.1),g)
def powup(t,d=.5,g=.12,f0=60,f1=240):k=q(d);put(t,np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**(k/d))/sr)*np.sin(np.pi*k/d),g)
roar(0,1.1,.16,70);roar(w(1,'bear')-.05,.9,.15,90);td=w(2,'dragon')-.05;roar(td,1.0,.17,120);put(td+.1,nz(.9,500,5000)*np.sin(np.pi*q(.9)/.9),.12);crick(F[3],F[4],.003)
tc=w(4,'chicken')-.10;pop(tc,.18,360);cluck(tc+.12,.11);cluck(F[5]+.75,.06)
crick(F[6],F[9],.004);thud(w(7,'times')-.15,.10);crick(F[9],F[11],.004);chime(F[9]+.02,.09);chime(F[9]+.62,.06)
fly(F[11],1.4,.22);powup(F[11]+.2,1.1,.10,300,90);blast(F[12]+.32,.45,.8);k=q(.5);put(F[12]+.9,np.sin(2*np.pi*390*k)*np.minimum(1,k/.02)*np.exp(-k*5)+np.sin(2*np.pi*490*k)*np.exp(-k*5),.05)
t=w(13,'shadows')-.10;powup(t-.02,.6,.22,40,130);roar(t,1.2,.20,60);blast(t,.35,1.0)
tp=w(14,'first')-.02;roar(F[14]+.1,.6,.12,100);whoosh(tp-.16,.2,.18);blast(tp,.55,.8);roar(tp+.1,.5,.10,140)
tp=w(15,'dragon')+.10;put(F[15],nz(.8,400,6000)*np.sin(np.pi*q(.8)/.8),.18);whoosh(tp-.12,.2,.16);blast(tp,.40,.7);roar(tp,.6,.12,160)
tc=w(16,'chicken')-.05;[put(F[16]+.2+i*.075,nz(.02,1200,5000)*np.exp(-q(.02)*200),.10,.6-.05*i) for i in range(9)];cluck(tc+.06,.12)
te=w(17,'ate')-.18;wind(te,te+.75,.06,.30,200,2200);thud(te+.80,.55);roar(te+1.0,.5,.12,55)
crick(F[19],F[21],.003);crick(F[21],F[22],.005);crick(F[23],F[24],.005);chime(w(23,'afternoon',2)+.12,.10);chime(w(23,'afternoon',2)+.62,.07)
to=w(24,'opened')-.10;powup(F[24],to-F[24],.10,30,55);blast(to,.65,2.4);powup(to+.2,1.6,.26,34,62);roar(to+.45,1.4,.10,38)
wind(F[26],F[28],.05,.07,120,700);powup(F[26],1.4,.16,40,70)
ts=w(27,'shook')-.05;[put(ts+i*.115,nz(.10,300,1800)*np.sin(np.pi*q(.10)/.10),.13,(-.5,.5)[i%2]) for i in range(int((F[28]-ts)/.115))]
for i in range(3):t=w(27,"everybody's")-.10+.22*i;pop(t,.18,[260,340,520][i])
cluck(w(27,"everybody's")+.40,.07)
for a_,b_ in((F[28],F[29]),(F[29],F[30])):[put(a_+i*.10,nz(.04,150,900)*np.exp(-q(.04)*70),.14,-.5+i*.07) for i in range(int((b_-a_)/.10))]
crick(F[30],F[32],.004);b0=w(32,'bent')-.05;powup(b0,1.0,.14,60,38);wind(b0,F[34],.03,.09,150,900)
birds(F[33]+.7,F[34],.012);birds(F[34]+.25,F[36],.022);birds(F[37],w(38,'sunday')+.65,.016);whoosh(F[34]-.25,.6,.14)
t=F[36]+.13;whoosh(t,.4,.20);powup(t,.5,.16,110,40);crick(t+.4,F[37],.004)
wk=w(38,'sunday')+.70;powup(wk,.7,.18,36,60)
def comp(x,th=.22,ra=3):e=np.sqrt(sosfilt(butter(1,18,fs=sr,output='sos'),x**2).clip(1e-9));return x*np.where(e>th,(e/th)**(1/ra-1),1)
v=sosfilt(butter(2,80,'high',fs=sr,output='sos'),v);v=v+.22*bp(v,140,320)+.20*bp(v,2600,6500);v=comp(v)*1.5
e=np.sqrt(sosfilt(butter(1,5,fs=sr,output='sos'),v**2).clip(0));duck=1/(1+8.5*np.clip(e,0,.3)/.3*.42);m=m/np.sqrt((m**2).mean())*.084
g=np.ones(N)
for a,b,kk in((to-.55,to-.02,.10),(F[25]+.02,F[26]-.02,.8)):g*=1-(1-kk)*np.clip(np.minimum((tt-a)/.05+.5,(b-tt)/.02+.5),0,1)
g*=1+.30*np.clip(np.minimum((tt-to)/.02,(F[25]-tt)/.1),0,1)+.30*np.clip(np.minimum((tt-F[34])/.02,(F[35]-tt)/.15),0,1)
for j_ in(5,6,7,8,9,10,11,19,20,21,23,30,31,32,35,36):g[int(F[j_]*sr):int(F[j_+1]*sr)]*=1.55
g=np.convolve(g,np.ones(800)/800,'same')
mus=m*(duck*g)[:,None];o=mus+np.stack([v,v],1)*.70+fx[:N]*.9*(duck**.6)[:,None];o=np.tanh(o*1.05)*.95;sf.write('mix.wav',o,sr)
subprocess.run('ffmpeg -y -loglevel error -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 final.wav',shell=True)
d=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);print('voice',d(v*.62),'music',d(mus),'fx',d(fx[:N]*.9));print('music per shot',[d(mus[int(a*sr):int(b*sr)]) for a,b in zip(F,F[1:])])
