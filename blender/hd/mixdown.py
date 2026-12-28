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
def splash(t,g=.3,d=1.6):
    k=q(d);x=nz(d,250,5200)*np.exp(-k*3.2)*np.minimum(1,k/.012)+nz(d,90,500)*np.exp(-k*4.5)*1.1;put(t,x,g)
    for i in range(int(26*d)):z=.05;put(t+.10+d*1.0*r.random()**1.4,np.sin(2*np.pi*(r.uniform(700,2600)*q(z)*(1+4*q(z))))*np.exp(-q(z)*70),g*.10,r.uniform(-.8,.8))
def plip(t,g=.10,f=640):k=q(.16);put(t,np.sin(2*np.pi*np.cumsum(f*(1+1.8*k/.16))/sr)*np.exp(-k*26),g)
def reel(a,b,g=.05,f0=22,f1=60):
    t=a
    while t<b:u=(t-a)/(b-a);z=.014;put(t,nz(z,1800,7000)*np.exp(-q(z)*260),g*r.uniform(.8,1.2),.2);t+=1/(f0+(f1-f0)*u)
def twang(t,g=.2,f=180):k=q(1.1);put(t,sum(np.sin(2*np.pi*f*m_*k*(1+.02*np.exp(-k*12)))*np.exp(-k*(3+2*m_))/m_ for m_ in range(1,7))*(1+.3*np.sin(2*np.pi*27*k)),g)
def zip_(t,d,g=.12,f0=300,f1=2600):k=q(d);u=k/d;f=f0*(f1/f0)**u;put(t,(np.sin(2*np.pi*np.cumsum(f)/sr)*.35+nz(d,600,6000)[:len(k)])*np.sin(np.pi*u**.6)**1.2,g)
def ski(a,b,g):k=q(b-a);x=nz(b-a+.01,900,8000)[:len(k)]*(1+.35*np.sin(2*np.pi*11*k)+.2*np.sin(2*np.pi*27*k));put(a,x*np.minimum(1,k/.05)*np.minimum(1,(k[-1]-k)/.05),g)
def frogs(a,b,g=.02):
    t=a+.2
    while t<b-.4:k=q(.22);put(t,np.sin(2*np.pi*190*k)*np.clip(np.sin(2*np.pi*42*k),0,1)*np.sin(np.pi*k/.22),g,r.uniform(-.8,.8));t+=r.uniform(.5,1.1)
CK=w(4,'cake',2)+.22;OF=w(5,'off',2)+.20;DG=w(6,'dog',2)+.12;TH=w(14,'water',2)+.42;CA=F[15]+.62;TA=F[15]+1.22;TE=F[16]+.85;FA=F[16]+2.05;DI=F[20]+.95;LI=F[21]+.55;SL=F[21]+2.02;TR=F[27]+1.62;ST=F[27]+2.57;CT=w(22,'out',2)+.42;GO=w(26,'go',2)-.05
surf(0,F[4],.016);crick(0,F[14],.005);frogs(0,F[4],.022);plip(.35,.09);plip(1.5,.07,520);wind(F[1],F[2],.015,.02,200,900)
reel(F[1]+.35,F[1]+1.1,.02);bk=w(1,'back')+.05;splash(bk,.13,.8);plip(bk+.25,.12,420);creak(bk+.2,.7,.035,240)
[(whoosh(F[2]+x,.35,.12),clank(F[2]+x+.30,.035,900+150*i),creak(F[2]+x+.35,.4,.02,300+30*i)) for i,x in enumerate((.0,.14,.30,.46,.66))]
[(whoosh(F[3]+.02+.08*i,.25,.08),clank(F[3]+.22+.10*i,.03,1500)) for i in range(3)];sparkle(F[3]+.35,.022,7)
for f_,t_ in((F[4],CK),(F[5],OF),(F[6],DG)):whoosh(f_,.30,.10);clank(f_+.22,.05,800);twang(t_-.10,.10,130);zip_(t_-.02,.75,.24);thud(t_,.35);whoosh(t_+.02,.5,.20)
[pop(F[4]+.15+.22*i,.07,500) for i in range(4)];[thud(F[5]+.75+.06*i,.16) for i in range(3)];bark(F[6]+.12,.10);bark(F[6]+.34,.10);bark(DG-.32,.14,360);bark(DG+.18,.10,420);bark(DG+.36,.05,460);[thud(DG+.28+.09*i,.10) for i in range(6)]
wind(F[7],F[8],.02,.05,200,1300);tg=w(8,'rod')-.55;[creak(F[8]+.05+.3*i,.25,.03,210) for i in range(2)];whoosh(tg,.25,.20);reel(tg+.1,F[9]-.05,.05,50,18);clank(tg+.45,.05,1700);thud(F[9]+.02,.12)
[thud(F[10]+.12+.31*i,.13) for i in range(3)];creak(F[10]+.25,.4,.03,150);whoosh(F[11]+.05,.5,.18);splash(F[11]+.60,.05,.5);creak(F[11]+.55,.7,.06,170);clank(F[11]+.50,.08,520)
[ding(F[12]+.15+.42*i,.035,1750-120*i) for i in range(3)];creak(F[12]+.1,.9,.035,190);tremblefx(w(13,'idea'),F[14],.05,38);wind(F[13],F[14],.02,.08,200,1600)
wind(F[14],TH-.08,.04,.20,200,2400);rumble(F[14]+.3,TH-.08,.04,.20);reel(F[14]+.4,TH-.1,.02,6,40)
AU,pre=aura.cue(1.0,root=40);fxa=np.zeros((N+6*sr,2));i0=int((TH-pre)*sr);fxa[i0:i0+len(AU)]+=AU[:len(fxa)-i0];splash(TH+.02,.22,1.8)
for i in range(14):z=.05;put(TH+.25+r.uniform(0,F[15]-TH-.3),nz(z,1500,10000)*np.exp(-q(z)*60),.10,r.uniform(-.8,.8))
whoosh(F[15]+.10,.35,.14);slash(CA+.02,.26);zip_(CA+.05,.55,.22,2400,700);reel(CA+.05,TA,.07,90,50);twang(TA,.42,92);hit(TA,.55);creak(TA+.08,.6,.16,120);reel(TA+.1,F[16],.06,20,60)
rumble(F[16],TE,.10,.42);creak(F[16]+.05,.8,.16,90);wind(F[16],TE,.10,.35,120,1500);blast(TE,.55,1.8);[put(TE+.03*i,nz(.10,300,5000)*np.exp(-q(.10)*30),.35*(1-i/12)) for i in range(12)];roar(TE+.12,1.05,.42,58);wind(TE,FA,.25,.45,150,3200);hit(FA,1.0);splash(FA,.72,2.4);blast(FA,.5,2.0);splash(FA+.35,.34,2.0)
rumble(F[17],F[18],.18,.12);splash(F[17],.26,1.4);surf(F[17],F[19],.05);whale(F[17]+.02,.5,.05,60,80)
ski(F[19],F[19]+1.15,.20);ski(F[19]+1.70,F[20],.20);whoosh(F[19]+1.10,.62,.28);splash(F[19]+1.70,.26,.7);reel(F[19],F[20],.05,34,40);wind(F[19],F[20],.12,.22,300,4000);rumble(F[19],F[20],.16,.18);[splash(F[19]+.35+.7*i,.12,.7) for i in range(4)];roar(F[19]+.5,.7,.12,70);roar(F[19]+2.1,.7,.12,64)
ski(F[20],DI,.36);creak(F[20]+.2,DI-F[20]-.2,.12,110);reel(F[20],DI,.08,80,30);roar(F[20]+.2,.6,.14,66);hit(DI,.75);twang(DI,.34,74);splash(DI,.30,1.2);roar(DI+.12,.7,.24,82)
creak(F[21],.5,.14,85);rumble(F[21],LI,.1,.3);splash(LI,.42,1.6);whoosh(LI-.05,.5,.40);roar(LI+.1,1.2,.36,60);wind(LI,SL-.06,.15,.5,120,2600);zip_(LI+.3,1.0,.10,900,240);hit(SL,1.1);blast(SL,.7,2.4);splash(SL,.85,2.8);splash(SL+.3,.4,2.2);rumble(SL,F[22],.4,.15)
[(zip_(F[22]+x,.45,.05,1500,500),splash(F[22]+x+.58,.20,.8)) for x in(.12,.32,.02,.45,.62)];bark(CT-.55,.06,420);bark(CT-.25,.10,380);thud(CT,.30);bark(CT+.28,.13,320);sparkle(CT+.05,.025,6)
rumble(F[23],F[24],.07,.07);clank(F[23]+.25,.05,1900);surf(F[22],F[27],.02);[plip(F[23]+.4+.45*i,.05,380) for i in range(2)];pop(w(24,'small')+.30,.12,260);rumble(F[25],F[26],.10,.08);whale(w(25,'what')+.35,.35,.04,90,60)
twang(GO+.10,.20,150);creak(GO+.15,.35,.08,140)
for a_ in(.12,.52,.84,1.10,1.32,1.50):fly(F[27]+a_-.14,.34,.34);splash(F[27]+a_,.10,.4)
rumble(F[27],TR,.12,.40);roar(F[27]+.1,1.4,.20,72);wind(F[27],TR,.12,.40,200,4000);hit(TR,1.0);blast(TR,.5,1.6);splash(TR,.34,1.4);zip_(TR+.02,.95,.30,2600,360);whale(TR+.10,.8,.05,700,260);ding(ST,.12,2349);ding(ST+.02,.08,3520);sparkle(ST+.05,.03,7)
surf(F[28],F[31],.016);crick(F[28],F[31],.004);frogs(F[28],F[30],.02);[(whoosh(F[28]+.1+.25*i,.4,.07),creak(F[28]+.45+.25*i,.4,.02,280)) for i in range(3)];whoosh(F[29]+.15,.45,.12);clank(F[29]+.62,.05,900);creak(F[29]+.7,.5,.03,230);ding(w(29,'sorry')+.02,.05,1568)
td=w(30,"don't",2)+.05;bark(F[30]+.10,.05,430);creak(F[30]+.2,.4,.03,260);pop(td+.75,.10,300);[put(td+1.35+.16*i,nz(.05,300,1800)*np.exp(-q(.05)*70),.16) for i in range(3)];bark(td+1.9,.08,400)
def comp(x,th=.22,ra=3):e=np.sqrt(sosfilt(butter(1,18,fs=sr,output='sos'),x**2).clip(1e-9));return x*np.where(e>th,(e/th)**(1/ra-1),1)
v=sosfilt(butter(2,80,'high',fs=sr,output='sos'),v)
# the mountain speaks from inside a cave: an octave below him and a hall
cr=np.zeros(N)
for who,a,b in T['talk']:
    if who=='deep':cr+=np.clip(np.minimum((tt-a+.03)/.02,(b+.12-tt)/.06),0,1)
cv=v*np.clip(cr,0,1)*1.0;v=v*(1-np.clip(cr,0,1));dry_=cv.copy();ix=np.arange(N);low=np.zeros(N);g_=int(.06*sr)
for j in range(0,N-2*g_,g_//2):                              # simple octave-down by overlapping grains read at half speed
    if np.abs(cv[j:j+g_]).max()>.01:gr=np.interp(np.arange(g_)*.5,np.arange(g_),cv[j:j+g_])*np.hanning(g_);low[j:j+g_]+=gr
cv=np.tanh(1.5*(cv*1.0+low*.28+.35*bp(cv,1500,5000)));k_=q(1.6);ir=r.normal(size=(len(k_),2))*np.exp(-k_*4.2)[:,None];ir/=np.sqrt((ir**2).sum(0));hallc=np.stack([fftconvolve(cv,ir[:,c])[:N] for c in(0,1)],1)*.20
v=v+.22*bp(v,140,320)+.20*bp(v,2600,6500);wn=((tt>F[25]-.05)&(tt<F[26])).astype(float);v=comp(v)*1.5+comp(cv)*(1.55-.35*wn)+comp(dry_)*1.25*wn
e=np.sqrt(sosfilt(butter(1,5,fs=sr,output='sos'),v**2).clip(0));duck=1/(1+8.5*np.clip(e,0,.3)/.3*.42);duck2=1/(1+3.2*np.clip(e,0,.3)/.3*.42)
SEC=[(0,CK-.12,1),(CK-.12,F[5],0),(F[5],OF-.12,1),(OF-.12,F[6],0),(F[6],DG-.12,1),(DG-.12,F[8],0),(F[8],F[13],1),(F[13],F[14],.4),(F[14],TH-1.0,.4),(TH-1.0,TH,0),(TH,CA-.05,2),(CA-.05,TA,0),(TA,TE-.05,1.3),(TE-.05,FA,0),(FA,F[17],2),(F[17],F[18],.4),(F[18],F[19],0),(F[19],DI-.06,2),(DI-.06,DI,0),(DI,LI,2),(LI,SL-.06,1.3),(SL-.06,SL,0),(SL,F[22],2),(F[22],F[23],.4),(F[23],GO,1),(GO,F[27],1.3),(F[27],TR-.06,2),(TR-.06,F[28],0),(F[28],td-.05,1),(td-.05,F[31],0)]
BD=aurabed.bed(N,SEC,40);BD=BD/np.sqrt((BD**2).mean())*.105
o_=np.ones(N)*.85
for a,b,kk in((TH-1.0,TH-.02,.05),(CK-.05,F[5],1.1),(F[14],TH-1,.5),(F[17],F[18],.8),(TH,F[15],1.1),(F[19],F[22],1.25),(F[28],F[31],1.15)):o_*=1+(kk-1)*np.clip(np.minimum((tt-a)/.05,(b-tt)/.02),0,1)
mus=m*(duck*o_)[:,None]*1.05+BD*duck2[:,None]
o=mus+np.stack([v,v],1)*.70+hallc*.6+fx[:N]*.82*(duck**.6)[:,None]+fxa[:N]*1.15*(duck**.35)[:,None];z=int(.12*sr);o[-z:]*=np.linspace(1,0,z)[:,None];o=np.tanh(o*1.05)*.95;sf.write('mix.wav',o,sr)
import re
G=0
for _ in range(3):
    subprocess.run(f'ffmpeg -y -loglevel error -i mix.wav -af volume={G}dB,aresample=192000,alimiter=limit=0.70:attack=3:release=60:level=false,aresample=48000 -ar 48000 final.wav',shell=True)
    L_=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run('ffmpeg -hide_banner -i final.wav -af ebur128 -f null -',shell=True,capture_output=True,text=True).stderr)[-1]);G+=-14.0-L_
d=lambda x:round(float(20*np.log10(np.sqrt((x**2).mean())+1e-9)),1);print('gain',round(G,1),'LUFS',L_,'voice',d(v*.7),'music',d(mus),'fx',d(fx[:N]*.82));fo,_=sf.read('final.wav');print('per shot',[(i,d(fo[int(a*48000):int(b*48000)])) for i,(a,b) in enumerate(zip(F,F[1:]))])
