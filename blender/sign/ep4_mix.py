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

def bark(t,g=.16,f=300):k=q(.16);put(t,np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.7*np.sin(np.pi*k/.16)))/sr))*.35*np.sin(np.pi*k/.16)**.6+nz(.16,500,2600)[:len(k)]*np.sin(np.pi*k/.16)*.9,g)
def scis(t,g=.12,f=2600):put(t,nz(.14,1800,9000)*np.linspace(.15,1,int(.14*sr)),g);clank(t+.13,g*.9,f)
def creak(t,d=.8,g=.07,f=130):k=q(d);put(t,bp(np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.5*k/d+.08*np.sin(2*np.pi*7*k)))/sr)),200,1800)*np.sin(np.pi*k/d),g)
def sparkle(t,g=.04,n_=9):
    for i in range(n_):ding(t+i*.055,g*(1-.06*i),1500+230*((i*5)%9))
def hum(t,d,g=.10,f0=196,f1=196):
    """the moon's soft voice"""
    k=q(d);f=f0+(f1-f0)*ss_(k/d)+4*np.sin(2*np.pi*4.5*k);p_=2*np.pi*np.cumsum(f)/sr;put(t,(np.sin(p_)+.35*np.sin(2*p_)+.12*np.sin(3*p_))*np.sin(np.pi*k/d)**.7,g)
ss_=lambda x:x*x*(3-2*x)
wind(0,F[2],.04,.05,150,900);hum(.02,1.3,.10,98,131);sparkle(.03,.035);creak(.50,.5,.05,240);thud(1.06,.22)
birds(F[2],F[7],.010)
for a in(F[2],F[3]):
    for i in range(int((F[3]-F[2])/.30)):thud(a+.08+i*.30,.10)
whoosh(F[4]+.2,.7,.07);pop(F[5]+.35,.14,520);pop(F[5]+.95,.12,640);creak(F[6]+.05,.9,.08,90);put(F[6]+.7,np.sin(2*np.pi*(700*q(.18)+900*q(.18)**2))*np.sin(np.pi*q(.18)/.18),.05)
for i in range(4):thud(F[7]+.05+i*.37,.28)
scis(F[7]+.55,.05);scis(F[8]+.30,.14);[put(F[8]+.6+r.uniform(0,.6),nz(.03,900,5000)*np.exp(-q(.03)*90),.10,r.uniform(-.6,.6)) for _ in range(34)]
thud(F[9]+.02,.45);creak(F[9]+.10,.8,.11,80);[thud(F[9]+.2+i*.13,.12) for i in range(5)]
for i in range(3):scis(F[10]+.12+i*.35,.045)
whoosh(F[11]+.15,.5,.10)
for i in range(5):thud(F[13]+.35+i*.24,.16)
creak(F[13]+.25,1.3,.12,70);put(F[13]+1.1,nz(.6,1500,8000)*np.linspace(.1,1,int(.6*sr))**2,.07)
ts=F[14]+.27;put(ts-.15,nz(.15,2000,10000)*np.linspace(.2,1,int(.15*sr)),.24);clank(ts,.30,1500);clank(ts+.01,.20,2700);k=q(1.0);put(ts+.02,np.sin(2*np.pi*np.cumsum(330*np.exp(-k*1.2)+18*np.sin(2*np.pi*22*k))/sr)*np.exp(-k*5),.20)
for d_,p_,f_ in((.03,0,300),(.10,-.6,380),(.20,0,310),(.25,.6,430),(.33,0,305)):bark(F[15]+d_,.20 if p_==0 else .10,f_)
[pop(F[16]+.14+i*.085,.13-.006*i,300-14*i) for i in range(11)];powup(F[16]+.25,.95,.10,240,50)
to=w(19,'head')-.02;powup(F[17]+.25,to-F[17]-.4,.14,36,62);creak(F[17]+.4,2.2,.035,48);wind(F[17],to,.02,.09,120,900)
blast(to,.45,2.0);hum(to+.12,1.5,.13,110,147);sparkle(to+.05,.05)
wind(F[20],F[22],.10,.26,80,1600);powup(F[20],F[22]-F[20],.20,30,58);wind(F[22],F[24],.10,.12,100,1500);[thud(F[20]+.3+i*.31,.2) for i in range(8)]
[thud(F[24]+.04+i*.085,.17) for i in range(9)];wind(F[24],F[26],.14,.13,100,1700);whoosh(F[25]+.05,.35,.16)
import aura;TH=40.62;AU,pre=aura.cue(TH-w(26,'color')+.10,root=40);fxa=np.zeros((N+6*sr,2));i0=int((TH-pre)*sr);fxa[i0:i0+len(AU)]+=AU[:len(fxa)-i0]
th=w(28,'stopped')-.02;wind(TH+.4,F[27],.04,.16,100,2000);wind(F[27],th+.02,.16,.42,70,2600);powup(F[27],th-F[27],.24,28,70);blast(th,.80,2.4);thud(th,.6);put(th,nz(1.6,3000,11000)*np.exp(-q(1.6)*3.2),.06)
hum(F[29]+.05,.8,.07,175,147);hum(w(29,'got'),1.0,.10,147,220);sparkle(w(29,'got')+.2,.035)
[pop(F[30]+.10+i*.37,.12,300) for i in range(3)];pop(F[30]+1.12,.2,240);birds(F[31],F[34],.012);pop(F[31]+.02,.25,200);creak(F[31]+.2,1.2,.05,180);cry(F[31]+.9,.03);creak(F[33]+.2,1.4,.04,210);pop(F[33]+.8,.13,560)
crick(F[34],F[37],.004);wind(F[35],F[36],.02,.03,150,700);creak(F[35]+.5,.7,.035,75);sparkle(w(36,'string')-.2,.05);hum(F[37]+.10,.8,.05,165,147);hum(w(37,'so'),1.3,.11,147,196);sparkle(w(37,'she')+.15,.035);hum(F[38]-1.15,1.05,.06,147,98);crick(F[37],F[38],.004)
def comp(x,th=.22,ra=3):e=np.sqrt(sosfilt(butter(1,18,fs=sr,output='sos'),x**2).clip(1e-9));return x*np.where(e>th,(e/th)**(1/ra-1),1)
v=sosfilt(butter(2,80,'high',fs=sr,output='sos'),v);v=v+.22*bp(v,140,320)+.20*bp(v,2600,6500);v=comp(v)*1.5
e=np.sqrt(sosfilt(butter(1,5,fs=sr,output='sos'),v**2).clip(0));duck=1/(1+8.5*np.clip(e,0,.3)/.3*.42);m=m/np.sqrt((m**2).mean())*.105;duck2=1/(1+3.2*np.clip(e,0,.3)/.3*.42)
g=np.ones(N)
for a,b,kk in((F[2],F[7],1.30),(F[17],to,1.5),(F[22],F[24],1.5),(F[28]+1.0,F[30],2.0),(F[30],F[34],1.25),(F[34],F[37],2.0),(F[37],F[38],1.7),(F[20],F[22],1.12),(TH+1,th,1.12)):g*=1+(kk-1)*np.clip(np.minimum((tt-a)/.05,(b-tt)/.1),0,1)
g*=1-.93*np.clip(np.minimum((tt-(F[26]-.05))/.30,(TH-tt)/.004),0,1)
g*=1-.45*np.clip(np.minimum((tt-TH)/.004,(TH+1.1-tt)/.5),0,1)
g=np.convolve(g,np.ones(800)/800,'same')
# MILO'S AURA BACKGROUND plays under everything; the old score only stays in the tender moments
import aurabed;tq=F[26]-.10
SEC=[(0,F[7],1),(F[7],ts,1.15),(ts,F[17],0),(F[17],to-.35,.4),(to-.35,to,0),(to,F[22],1.6),(F[22],F[24],.4),(F[24],tq,1.15),(tq,TH,0),(TH,th,2),(th,F[30],0),(F[30],F[34],1),(F[34],w(37,'so')-.03,.4)]
BD=aurabed.bed(N,SEC,40);BD=BD/np.sqrt((BD**2).mean())*.125
keep=np.zeros(N)
for a,b in((ts,to),(th,F[30]),(F[34],F[38])):keep=np.maximum(keep,np.clip(np.minimum((tt-a)/.05,(b-tt)/.05),0,1))
mus=m*(duck*g*keep)[:,None]+BD*duck2[:,None];o=mus+np.stack([v,v],1)*.70+fx[:N]*.9*(duck**.6)[:,None]+fxa[:N]*1.15*(duck**.35)[:,None];o=np.tanh(o*1.05)*.95;sf.write('mix.wav',o,sr)
import re
# keep the quiet moments quiet: one steady gain and a limiter instead of loudnorm
G=0
for _ in range(3):
    subprocess.run(f'ffmpeg -y -loglevel error -i mix.wav -af volume={G}dB,aresample=192000,alimiter=limit=0.80:attack=3:release=60:level=false,aresample=48000 -ar 48000 final.wav',shell=True)
    L_=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run('ffmpeg -hide_banner -i final.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr)[-1]);G+=-14.2-L_
print('gain',round(G,1),'last loudness',L_)
d=lambda x:round(20*np.log10(np.sqrt((x**2).mean())+1e-9),1);print('voice',d(v*.62),'music',d(mus),'fx',d(fx[:N]*.9));print('music per shot',[d(mus[int(a*sr):int(b*sr)]) for a,b in zip(F,F[1:])])
