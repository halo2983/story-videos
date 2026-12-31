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

from scipy.signal import fftconvolve
import aura,aurabed
def shing(t,g=.16,f=2300,d=1.1,pan=0):
    k=q(d);x=sum(a_*np.sin(2*np.pi*f*r_*k*(1+.004*np.sin(k*40))+p_)*np.exp(-k*d_) for r_,a_,d_,p_ in((1,1,4,0),(1.51,.8,5,1),(2.27,.6,6,2),(3.13,.45,8,0),(4.41,.3,10,1)));x[:int(.05*sr)]*=np.linspace(0,1,int(.05*sr));put(t,x+nz(d,4000,12000)[:len(k)]*np.exp(-k*9)*1.2,g*.42,pan)
def clang(t,g=.3,f=620):
    k=q(1.9);put(t,sum(a_*np.sin(2*np.pi*f*r_*k+p_)*np.exp(-k*d_) for r_,a_,d_,p_ in((1,1,3,0),(2.76,.8,4,1),(5.40,.55,6,2),(8.93,.35,9,0),(1.48,.6,3.5,1))),g*.4);put(t,nz(.06,1500,11000)*np.exp(-q(.06)*70),g*2)
def slash(t,g=.3,pan=0):
    k=q(.32);u=k/.32;x=nz(.32,900,9000)[:len(k)]*np.sin(np.pi*u**.55)**2;put(t-.12,x,g*1.1,-pan);k=q(.25);f=2600*np.exp(-k*9)+160;put(t,np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-k*11),g*.8,pan);put(t,nz(.09,2500,12000)*np.exp(-q(.09)*45),g*1.6,pan);shing(t+.01,g*.5,3100,.9,pan)
def rocks(t,g=.3,n_=26,d=.9):
    for i in range(n_):e=d*(i/n_)**1.5+r.uniform(0,.03);z=r.uniform(.05,.14);put(t+e,nz(z,90,r.uniform(500,2200))*np.exp(-q(z)*r.uniform(25,50)),g*r.uniform(.4,1)*(1-.6*i/n_),r.uniform(-.7,.7))
def rumble(a,b,g0,g1):k=q(b-a);u=k/(b-a);x=nz(b-a+.01,24,130)[:len(k)]*(1+.4*np.sin(2*np.pi*7*k));put(a,x*(g0+(g1-g0)*u)*np.minimum(1,k/.08)*np.minimum(1,(k[-1]-k)/.12),1)
def hit(t,g=.6):
    k=q(1.6);f=150*np.exp(-k*16)+34;put(t,np.tanh(2.2*np.sin(2*np.pi*np.cumsum(f)/sr))*np.exp(-k*3),g);put(t,nz(.5,60,1200)*np.exp(-q(.5)*9),g*1.2);put(t,nz(.03,2000,12000)*np.exp(-q(.03)*150),g)
def shatter(t,g=.12):
    for i in range(34):clank(t+.7*(i/34)**1.7,g*r.uniform(.3,1),r.uniform(1400,4600))
def crackle(a,b,g=.05):
    for t in np.arange(a,b,.021):
        if r.random()<.6:z=.012;put(t+r.uniform(0,.02),nz(z,1200,7000)*np.exp(-q(z)*260),g*r.uniform(.3,1.4),r.uniform(-.4,.4))
def chuckle(a,b,n_=5,g=.05):
    """a laughing crowd: short voiced ha ha ha's"""
    for i in range(n_):
        f0=r.uniform(170,420);t=a+r.uniform(0,.12);pn=r.uniform(-.7,.7);st_=r.uniform(.13,.18)
        while t<b-.1:k=q(.10);f=f0*(1.15-.9*k);p_=np.cumsum(f)/sr;s_=2*(p_%1)-1;x=bp(s_,650,1050)+.7*bp(s_,1150,1500)+.25*bp(r.normal(size=len(k)),900,3000);put(t,x*np.sin(np.pi*k/.10)**.7,g*r.uniform(.6,1),pn);t+=st_;f0*=.992
tb=_w=None
broke=w(13,'broke',2)-.02;te=w(10,'mountain');HT=F[19]+.72;off=w(20,'off',2)-.06;TH=w(21,'blade',2)+.10;LC=F[27]+1.05;DN=w(28,'down',2)+.05;FD=w(29,'found',2)+.02;AS=w(34,'asleep')-.10;T3=(F[26]-F[25])/3
birds(0,F[4],.008);[thud(i*.345+.05,.10) for i in range(int(F[1]/.345))];shing(.25,.07,2600)
shing(F[1]+.42,.20,2100);rocks(F[1]+.42,.12,12,.4);[shing(F[2]+.15+.36*i,.09+.02*i,3000-430*i,.8) for i in range(4)]
crackle(F[3],F[4],.07);wind(F[3],F[4],.05,.05,200,1400);whoosh(F[4]+.15,.4,.12);clang(F[4]+.38,.22,300);thud(F[4]+.40,.5)
[thud(F[5]+.10+.3*i,.09) for i in range(2)];creak(F[5]+.75,.6,.05,170);pop(F[6]-.10,.16,300);ding(F[6]+.35,.045,1900);creak(F[6]+.1,.3,.03,320)
chuckle(F[7],F[8]-.02,8,.075);chuckle(w(8,'toothpick',2)-.1,F[8+1]-.02,2,.05);chuckle(F[10],te+.05,6,.055)
rumble(te,F[11],.10,.34);rocks(te+.1,.10,10,.6);roar(te+.02,.8,.10,55)
rumble(F[11],F[12],.42,.30);rocks(F[11],.40,40,1.6);roar(F[11]+.75,1.1,.34,62);hit(F[11]+1.3,.5)
[shing(F[12]+.10+.07*i,.13,2100+190*i,.8,(-1)**i*.5) for i in range(7)];rumble(F[12],F[13],.12,.14)
whoosh(broke-.30,.34,.22);clang(broke,.40,420);hit(broke,.5);shatter(broke+.01,.20);shatter(broke+.12,.10)
rumble(F[14],F[15],.04,.05);[pop(F[15]+.10+.09*k_,.15,360+30*k_) for k_ in range(6)];rumble(F[17],F[18],.15,.15);[thud(F[18]+.2+.11*i,.05) for i in range(6)]
wind(F[19],HT,.05,.42,90,1500);rumble(F[19],HT,.1,.3);clang(HT,.62,880);clang(HT+.01,.35,1310);hit(HT,.95);rocks(HT+.02,.34,34,1.1);k_=q(1.0);put(HT+.05,np.sin(2*np.pi*2640*k_)*np.exp(-k_*3.2)*(1+.4*np.sin(2*np.pi*30*k_)),.05)
rumble(F[20],off,.05,.12);[put(F[20]+.1+i*.075,nz(.03,2500,9000)*np.exp(-q(.03)*160),.10) for i in range(int((off-F[20]-.1)/.075))];shatter(off,.07);shing(off,.26,2900,1.3);chime(off,.06,587)
AU,pre=aura.cue(1.0,root=38);fxa=np.zeros((N+6*sr,2));i0=int((TH-pre)*sr);fxa[i0:i0+len(AU)]+=AU[:len(fxa)-i0];rocks(TH+.02,.22,22,.8)
for i in range(14):z=.05;put(TH+.25+r.uniform(0,F[23]-TH-.3),nz(z,1500,10000)*np.exp(-q(z)*60),.10,r.uniform(-.8,.8))
blast(F[22],.45,1.5);wind(F[22],F[23],.22,.10,200,3000);[put(F[22],np.sin(2*np.pi*f_*q(1.6))*np.exp(-q(1.6)*1.1)*np.minimum(1,q(1.6)/.1),.05) for f_ in(293.7,440,587.3)]
rumble(F[23],F[24],.12,.12);powup(F[24],F[25]-F[24],.22,70,330);wind(F[24],F[25],.12,.46,250,5000);rumble(F[24],F[25],.1,.2)
for i in range(3):t_=F[25]+i*T3+.34;slash(t_,.46,(-.4,.4,-.3)[i]);hit(t_,.60);rocks(t_+.03,.34,26,.5);roar(t_+.05,.42,.16,(70,60,85)[i])
wind(F[26],F[27],.03,.03,300,1500);tremblefx(F[26],F[27],.022,30)
powup(F[27],1.0,.26,50,420);wind(F[27],LC-.10,.05,.40,300,6000);slash(LC,.75);hit(LC,1.0);blast(LC+.06,.60,2.0);shing(LC+.02,.35,1700,2.0);roar(LC+.35,.9,.12,45)
rumble(F[28],DN,.10,.42);thud(F[28]+.42,.5);wind(F[28],DN,.08,.30,80,900);hit(DN,1.0);blast(DN,.55,1.8);rocks(DN+.05,.34,34,1.2)
birds(F[29],F[34],.012);clank(FD,.22,1500);thud(FD,.35);ding(FD+.03,.06,1174);[thud(F[30]+.1+.345*i,.08) for i in range(5)];cry(F[30]+.6,.014)
[thud(F[33]+.1+.33*i,.07) for i in range(4)];birds(F[34],F[35],.012);pop(F[34]+.02,.12,240);pop(AS,.20,170);thud(AS+.02,.35)
def snore(t,g=.20):
    k=q(.62);x=np.sign(np.sin(2*np.pi*np.cumsum(52+16*np.sin(np.pi*k/.62))/sr))*.5+nz(.62,120,700)[:len(k)];x=bp(x,60,900)*(.6+.4*np.sign(np.sin(2*np.pi*24*k)));put(t,x*np.sin(np.pi*k/.62),g);k=q(.42);put(t+.80,(np.sin(2*np.pi*np.cumsum(1250-900*k)/sr)+nz(.42,900,2600)[:len(k)]*.5)*np.sin(np.pi*k/.42)**1.5,g*.16)
snore(AS+.28);snore(AS+1.55,.15) if AS+2.2<F[35] else None
def comp(x,th=.22,ra=3):e=np.sqrt(sosfilt(butter(1,18,fs=sr,output='sos'),x**2).clip(1e-9));return x*np.where(e>th,(e/th)**(1/ra-1),1)
v=sosfilt(butter(2,80,'high',fs=sr,output='sos'),v)
# the mountain speaks from inside a cave: an octave below him and a hall
cr=np.zeros(N)
for who,a,b in T['talk']:
    if who=='crag':cr+=np.clip(np.minimum((tt-a+.03)/.02,(b+.12-tt)/.06),0,1)
cv=v*np.clip(cr,0,1)*(1+.55*((tt>F[14])&(tt<F[15])));v=v*(1-np.clip(cr,0,1));ix=np.arange(N);low=np.zeros(N);g_=int(.06*sr)
for j in range(0,N-2*g_,g_//2):                              # simple octave-down by overlapping grains read at half speed
    if np.abs(cv[j:j+g_]).max()>.01:gr=np.interp(np.arange(g_)*.5,np.arange(g_),cv[j:j+g_])*np.hanning(g_);low[j:j+g_]+=gr
cv=np.tanh(1.5*(cv*1.0+low*.28+.35*bp(cv,1500,5000)));k_=q(1.6);ir=r.normal(size=(len(k_),2))*np.exp(-k_*4.2)[:,None];ir/=np.sqrt((ir**2).sum(0));hallc=np.stack([fftconvolve(cv,ir[:,c])[:N] for c in(0,1)],1)*.20
v=v+.22*bp(v,140,320)+.20*bp(v,2600,6500);v=comp(v)*1.5+comp(cv)*1.55
e=np.sqrt(sosfilt(butter(1,5,fs=sr,output='sos'),v**2).clip(0));duck=1/(1+8.5*np.clip(e,0,.3)/.3*.42);duck2=1/(1+3.2*np.clip(e,0,.3)/.3*.42)
S6=w(6,'this',2)+.02
SEC=[(0,F[5],1),(F[5],F[6],.4),(F[6],F[7],0),(F[7],F[10],1),(F[10],te,.4),(te,F[11],0),(F[11],broke,1.6),(broke,F[14],0),(F[14],F[15],.4),(F[15],F[17],.4),(F[17],F[18],1.15),(F[18],F[19],.4),(F[19],HT-.08,1.15),(HT-.08,F[20],0),(F[20],off,.4),(off,TH,0),(TH,F[23],2),(F[23],F[24],.4),(F[24],F[26],2),(F[26],F[27],0),(F[27],LC-.08,1.3),(LC-.08,F[28],0),(F[28],DN,1.15),(DN,F[35],0)]
BD=aurabed.bed(N,SEC,38);BD=BD/np.sqrt((BD**2).mean())*.110
o_=np.ones(N)*.85
for a,b,kk in((TH-1.0,TH-.02,.05),(F[14],F[15],.25),(F[17],F[18],.7),(F[22],F[23],1.25),(F[24],F[26],1.25),(F[11],F[13],1.2),(F[29],F[35],1.15)):o_*=1+(kk-1)*np.clip(np.minimum((tt-a)/.05,(b-tt)/.02),0,1)
mus=m*(duck*o_)[:,None]*1.05+BD*duck2[:,None]
o=mus+np.stack([v,v],1)*.70+hallc*.6+fx[:N]*.82*(duck**.6)[:,None]+fxa[:N]*1.15*(duck**.35)[:,None];z=int(.12*sr);o[-z:]*=np.linspace(1,0,z)[:,None];o=np.tanh(o*1.05)*.95;sf.write('mix.wav',o,sr)
import re
G=0
for _ in range(3):
    subprocess.run(f'ffmpeg -y -loglevel error -i mix.wav -af volume={G}dB,aresample=192000,alimiter=limit=0.70:attack=3:release=60:level=false,aresample=48000 -ar 48000 final.wav',shell=True)
    L_=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run('ffmpeg -hide_banner -i final.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr)[-1]);G+=-14.0-L_
d=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-9)),1);print('gain',round(G,1),'LUFS',L_,'voice',d(v*.7),'music',d(mus),'fx',d(fx[:N]*.82));fo,_=sf.read('final.wav');print('per shot',[(i,d(fo[int(a*48000):int(b*48000)])) for i,(a,b) in enumerate(zip(F,F[1:]))])
