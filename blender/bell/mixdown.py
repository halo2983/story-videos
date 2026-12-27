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
bellfx(w(0,'rings')-.02);bellfx(w(1,'tuna',2)+.04);bellfx(w(3,'joke',2)+.04);bellfx(w(5,'quiet',2)+.04);bellfx(w(7,'small')+.02,.11);bellfx(w(8,'story',2)+.02,.09);bellfx(w(13,'down')+.42,.22)
put(w(1,'bite')-.02,nz(.12,700,4000)*np.exp(-q(.12)*30),.20)
# crowd cheer
k=q(F[5]-F[4]);c=sum(bp(r.normal(size=len(k)),f,f*1.35)*(1+.5*np.sin(2*np.pi*(5+i)*k+i)) for i,f in enumerate((480,760,1150,1700)));put(F[4],c/abs(c).max()*np.minimum(1,k/.06)*np.minimum(1,(k[-1]-k)/.1),.16)
for i in range(26):put(F[4]+r.uniform(0,F[5]-F[4]-.05),nz(.018,1200,5000)*np.exp(-q(.018)*180),.10,r.uniform(-.6,.6))
whoosh(F[6]-.02,.24,.14);thud(F[6]+.22,.26)
k=q(F[7]-F[6]);put(F[6],nz(k[-1]+3/sr,200,1500)[:len(k)]*(.5+.5*np.sin(2*np.pi*.6*k)),.05)
thud(w(7,'small')-.02,.14);thud(w(8,'story')+.22,.16)
whoosh(w(11,'mean')-.08,.34,.13);whoosh(w(31,'mean')-.08,.34,.13);thud(w(13,'down')+.10,.20);thud(w(33,'down')+.12,.22)
for i in range(4):thud(F[16]+.1+i*.40,.09)
pop(w(17,'ten')+.12,.16,520)
for q_ in('stairs','soup','pigeons'):thud(w(18,q_)-.05,.30);pop(w(18,q_)-.05,.12,620)
t=w(18,'pigeons')+.12
for i in range(6):put(t+i*.075,nz(.06,300,1800)*np.sin(np.pi*q(.06)/.06),.10,.2+.08*i)

z0,z1=F[24],F[25];k=q(z1-z0);put(z0,nz(k[-1]+3/sr,900,6000)[:len(k)]*np.minimum(1,k/.1)*np.minimum(1,(k[-1]-k)/.1),.10)
for i in range(20):put(z0+r.uniform(0,z1-z0),np.sin(2*np.pi*r.uniform(900,1700)*q(.03))*np.exp(-q(.03)*160),.03,r.uniform(-.7,.7))
pop(w(28,'twenty')+.02,.22,360);whoosh(w(28,'twenty')-.18,.3,.12)
for i in range(3):thud(F[30]+.15+i*.42,.07)
# air: birds by day, crickets at night
tt=np.arange(N)/sr;cr=sum(np.sin(2*np.pi*f*tt)*np.clip(np.sin(2*np.pi*16*tt+p),0,1)*(np.sin(2*np.pi*.9*tt+p)>.35) for f,p in((4300,0),(4650,2)))*.0030;g=np.zeros(N);
for a,b in((F[8],F[10]),(F[17],F[18]),(F[27],F[28]),(F[34],F[36])):g[int(a*sr):int(b*sr)]=1
fx[:N]+=(cr*g)[:,None]
for a,b in((0,F[4]),(F[10],F[13]),(F[25],F[26]),(F[28],F[33])):
    t=a+.2
    while t<b-.3:
        f=r.uniform(2600,4200);pn=r.uniform(-.7,.7)
        for j in range(r.integers(2,5)):k=q(.07);put(t+j*.10,np.sin(2*np.pi*(f*k+r.uniform(-4000,6000)*k*k))*np.sin(np.pi*k/.07),.010,pn)
        t+=r.uniform(.8,1.6)
def comp(x,th=.22,ra=3):e=np.sqrt(sosfilt(butter(1,18,fs=sr,output='sos'),x**2).clip(1e-9));return x*np.where(e>th,(e/th)**(1/ra-1),1)
v=sosfilt(butter(2,80,'high',fs=sr,output='sos'),v);v=v+.22*bp(v,140,320)+.20*bp(v,2600,6500);v=comp(v)*1.5
e=np.sqrt(sosfilt(butter(1,5,fs=sr,output='sos'),v**2).clip(0));duck=1/(1+4.0*np.clip(e,0,.3)/.3*.42);m=m/np.sqrt((m**2).mean())*.088
g=np.ones(N)
for a,b,kk in((w(13,'down')+.44,F[14]-.05,.22),(w(33,'breath')+.25,F[34],.35),(F[28]-.40,F[28]-.02,.15)):g*=1-(1-kk)*np.clip(np.minimum((tt-a)/.06+.5,(b-tt)/.10+.5),0,1)
mus=m*(duck*g)[:,None];o=mus+np.stack([v,v],1)*.62+fx[:N]*.9;o=np.tanh(o*1.05)*.95;sf.write('mix.wav',o,sr)
subprocess.run('ffmpeg -y -loglevel error -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 final.wav',shell=True)
d=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);print('voice',d(v*.62),'music',d(mus),'fx',d(fx[:N]*.9));print('music per shot',[d(mus[int(a*sr):int(b*sr)]) for a,b in zip(F,F[1:])])
