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

def surf(a,b,g=.03):
    k=q(b-a);x=nz(b-a+.01,250,2600)[:len(k)];put(a,x*(.55+.45*np.sin(2*np.pi*.33*k+1)**2)*np.minimum(1,k/.15)*np.minimum(1,(k[-1]-k)/.12),g)
def cry(t,g=.05):
    for j in range(3):k=q(.22);f=1500+700*np.sin(np.pi*k/.22);put(t+j*.27,np.sin(2*np.pi*np.cumsum(f)/sr+2*np.sin(2*np.pi*60*k))*np.sin(np.pi*k/.22),g*(1-.2*j),.5)
def whale(t,d=1.2,g=.14,f0=150,f1=260):k=q(d);f=f0+(f1-f0)*np.sin(np.pi*k/d)**2+6*np.sin(2*np.pi*5*k);p_=2*np.pi*np.cumsum(f)/sr;put(t,(np.sin(p_)+.5*np.sin(2*p_)+.25*np.sin(3*p_))*np.sin(np.pi*k/d)**.8,g)
wind(0,F[1],.05,.07,150,900);whale(0,1.6,.10,70,110)
surf(F[1],F[14]+.4,.035);cry(F[1]+.2,.03);cry(F[6]+.2,.035);cry(F[9]+.1,.02)
for i in range(int((F[8]-F[7])/.37)):thud(F[7]+.05+i*.37,.22)
for i in range(6):thud(F[11]+.8+i*.12,.12)
whoosh(F[14]+.30,.75,.26);put(F[14]+.35,nz(.7,700,6500)*np.sin(np.pi*q(.7)/.7),.22);cry(F[15]-.0,.04)
wind(F[17],F[19],.05,.30,120,2400);[thud(F[18]+.15+i*.13,.25) for i in range(5)]
wind(F[19],F[22],.16,.20,60,900);powup(F[19],2.6,.26,28,58);blast(F[19],.35,2)
chime(w(21,'green')-.1,.10)
to=w(22,'opened')-.15;blast(to,.55,2.0);whale(to+.1,1.9,.20,60,105)
th=F[25]+.42;clank(th,.14,520);thud(th,.3)
for i in range(int((F[27]-F[23])/.72)):pass
import aura;TH=46.05;AU,pre=aura.cue(1.03);fxa=np.zeros((N+6*sr,2));i0=int((TH-pre)*sr);fxa[i0:i0+len(AU)]+=AU[:len(fxa)-i0]
wind(F[28],F[30],.05,.06,200,1200);put(F[29],nz(F[30]-F[29],900,5000)*.5,.07);powup(F[29],F[30]-F[29],.07,200,420)
wind(F[30],F[30]+1.35,.10,.42,80,2600);blast(F[30]+1.35,.75,2.2);wind(F[30]+1.35,F[31]+.5,.34,.02,200,5000)
birds(F[31]+.3,F[32],.016);surf(F[32],F[35],.04);cry(F[33]+.6,.035);cry(F[34]+.8,.03);surf(F[35],F[39],.035)
whale(F[37]+.35,1.9,.16,90,190);wind(F[37]+.3,F[38],.08,.05,150,1500);whale(F[38]+.75,1.0,.13,190,300)
def comp(x,th=.22,ra=3):e=np.sqrt(sosfilt(butter(1,18,fs=sr,output='sos'),x**2).clip(1e-9));return x*np.where(e>th,(e/th)**(1/ra-1),1)
v=sosfilt(butter(2,80,'high',fs=sr,output='sos'),v);v=v+.22*bp(v,140,320)+.20*bp(v,2600,6500);v=comp(v)*1.5
e=np.sqrt(sosfilt(butter(1,5,fs=sr,output='sos'),v**2).clip(0));duck=1/(1+8.5*np.clip(e,0,.3)/.3*.42);m=m/np.sqrt((m**2).mean())*.105
g=np.ones(N)
for a,b,kk in((F[1],F[6],1.45),(F[23],F[27],1.6),(F[35],F[37],1.9),(F[34],F[35],1.35),(TH+.9,F[30]+1.3,1.18),(F[19],F[22],1.15),(F[37]+.2,F[38],1.15)):g*=1+(kk-1)*np.clip(np.minimum((tt-a)/.05,(b-tt)/.1),0,1)
g*=1-.93*np.clip(np.minimum((tt-(F[27]-.05))/.30,(TH-tt)/.004),0,1)
g*=1-.45*np.clip(np.minimum((tt-TH)/.004,(TH+1.1-tt)/.5),0,1)
g=np.convolve(g,np.ones(800)/800,'same')
AG=1.15;mus=m*(duck*g)[:,None];o=mus+np.stack([v,v],1)*.70+fx[:N]*.9*(duck**.6)[:,None]+fxa[:N]*AG*(duck**.35)[:,None];o=np.tanh(o*1.05)*.95;sf.write('mix.wav',o,sr)
subprocess.run('ffmpeg -y -loglevel error -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 final.wav',shell=True)
d=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);print('voice',d(v*.62),'music',d(mus),'fx',d(fx[:N]*.9));print('music per shot',[d(mus[int(a*sr):int(b*sr)]) for a,b in zip(F,F[1:])])
