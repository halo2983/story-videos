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
charge(F[1]+.55,w(1,'hug',2));ding(w(1,'hug',2)+.02,.07)
z=w(2,'zero')+.08;k=q(.55);put(z,np.sin(2*np.pi*np.cumsum(620*np.exp(-k*4.2)+40)/sr)*np.exp(-k*2.5),.13);pop(z+.42,.16,240)
t=w(2,'wherever')-.32
for i in range(5):put(t+i*.085,nz(.06,300,1800)*np.sin(np.pi*q(.06)/.06),.10,.4-.08*i)
charge(w(3,'hugs'),w(3,'town',2),g=.045);ding(w(4,'one')+.06,.06,990)
for x in range(3):thud(w(15,'three')+x*.16+.14,.22);pop(w(15,'three')+x*.16+.14,.10,700)
# clock ticks, door, footsteps
t=F[16]
while t<F[17]+.7:put(t,nz(.018,2500,6000)*np.exp(-q(.018)*200),.12);t+=.36
def creak(t,d,g):k=q(d);f=260+170*np.sin(np.pi*k/d);x=np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*(.5+.5*np.sin(2*np.pi*27*k))*np.sin(np.pi*k/d);put(t,bp(x,250,1900),g)
creak(w(17,'door'),.75,.030);thud(w(17,'door')-.05,.12)
for i in range(3):thud(F[20]+.15+i*.42,.10)
charge(F[22]+.05,F[23]-.1,300,900,.045);k=q(1.1);put(F[23]+.05,np.sin(2*np.pi*np.cumsum(520*np.exp(-k*.9))/sr)*np.minimum(1,k*8)*np.exp(-k*1.2),.030)
charge(F[24]+.05,F[25],300,900,.028);ding(F[28]-.0,0)
for i in range(2):put(w(27,'one')+.02+i*.36,np.sin(2*np.pi*880*q(.09))*np.minimum(1,(.09-q(.09))/.02),.05)
z=w(27,'zero')+.10;k=q(1.0);put(z,np.sin(2*np.pi*np.cumsum(440*np.exp(-k*3.2)+34)/sr)*np.exp(-k*1.9),.20);thud(z+.05,.35)
charge(w(31,'ten'),w(31,'hundred')+.38,280,1250,.06,.07);ding(w(31,'hundred')+.40,.10);ding(w(31,'hundred')+.48,.06,1980)
t=w(36,"she's")-.05;thud(t+.10,.4);[put(t+.7+i*.36,np.sin(2*np.pi*880*q(.09))*np.minimum(1,(.09-q(.09))/.02),.035) for i in range(2)]
# air: birds by day, crickets at night
tt=np.arange(N)/sr;cr=sum(np.sin(2*np.pi*f*tt)*np.clip(np.sin(2*np.pi*16*tt+p),0,1)*(np.sin(2*np.pi*.9*tt+p)>.35) for f,p in((4300,0),(4650,2)))*.0030;g=np.zeros(N);g[int(F[13]*sr):int(F[31]*sr)]=1;g[int(F[19]*sr):int(F[20]*sr)]=0;z0=w(27,'zero')+.1;g[int(z0*sr):int(F[29]*sr)]=0;fx[:N]+=(cr*g)[:,None]
for a,b in((0,F[4]),(F[7],F[9]),(F[31]+.5,F[-1])):
    t=a+.2
    while t<b-.3:
        f=r.uniform(2600,4200);pn=r.uniform(-.7,.7)
        for j in range(r.integers(2,5)):k=q(.07);put(t+j*.10,np.sin(2*np.pi*(f*k+r.uniform(-4000,6000)*k*k))*np.sin(np.pi*k/.07),.010,pn)
        t+=r.uniform(.8,1.6)
def comp(x,th=.22,ra=3):e=np.sqrt(sosfilt(butter(1,18,fs=sr,output='sos'),x**2).clip(1e-9));return x*np.where(e>th,(e/th)**(1/ra-1),1)
v=sosfilt(butter(2,80,'high',fs=sr,output='sos'),v);v=v+.22*bp(v,140,320)+.20*bp(v,2600,6500);v=comp(v)*1.5
e=np.sqrt(sosfilt(butter(1,5,fs=sr,output='sos'),v**2).clip(0));duck=1/(1+4.0*np.clip(e,0,.3)/.3*.42);m=m/np.sqrt((m**2).mean())*.088
g=np.ones(N)
for a,b,kk in((w(2,'zero')+.5,F[3],.7),(w(27,'zero')-.30,w(27,'zero')+.06,.06),(w(11,'do')+.35,F[12],.05)):g*=1-(1-kk)*np.clip(np.minimum((tt-a)/.06+.5,(b-tt)/.10+.5),0,1)
mus=m*(duck*g)[:,None];o=mus+np.stack([v,v],1)*.62+fx[:N]*.9;o=np.tanh(o*1.05)*.95;sf.write('mix.wav',o,sr)
subprocess.run('ffmpeg -y -loglevel error -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 final.wav',shell=True)
d=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);print('voice',d(v*.62),'music',d(mus),'fx',d(fx[:N]*.9));print('music per shot',[d(mus[int(a*sr):int(b*sr)]) for a,b in zip(F,F[1:])])
