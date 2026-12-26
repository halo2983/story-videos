import json,numpy as np,soundfile as sf,subprocess,sys
sys.path.insert(0,'/home/claude/asr')
from scipy.signal import butter,sosfilt,fftconvolve
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];sr=44100;N=int(F[-1]*sr);v,_=sf.read('voice.wav');v=np.pad(v,(0,max(0,N-len(v))))[:N];m,_=sf.read('music.wav');m=np.pad(m,((0,max(0,N-len(m))),(0,0)))[:N];r=np.random.default_rng(3)
def w(k,p,e=1,c=0):return [x for x in T['words'] if F[k]-.02<=x[1]<F[k+1] and x[0].lower().startswith(p)][c][e]
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x);q=lambda d:np.arange(int(d*sr))/sr
fx=np.zeros((N+6*sr,2))
def put(t,x,g,pan=0):
    i=max(0,int(t*sr));x=np.asarray(x)[:len(fx)-i];fx[i:i+len(x),0]+=x*g*min(1,1-pan);fx[i:i+len(x),1]+=x*g*min(1,1+pan)
def nz(d,a,b):x=bp(r.normal(size=int(d*sr)),a,b);return x/(np.std(x)+1e-9)*.3
def boom(t,g=.5,f=46):
    k=q(1.1);put(t,np.sin(2*np.pi*(f*k+10*(1-np.exp(-k*18))/2))*np.exp(-k*4.2)+nz(1.1,30,220)*np.exp(-k*6)*.9,g)
def whoosh(t,d,g=.2,a=300,b=2500):k=q(d);put(t,nz(d,a,b)*np.sin(np.pi*(k/d)**1.5)**2,g)
def pop(t,g=.25,f=420):k=q(.12);put(t,np.sin(2*np.pi*(f*k+f*.9*k*k*4))*np.exp(-k*38),g)
def thud(t,g=.3):k=q(.25);put(t,np.sin(2*np.pi*95*k)*np.exp(-k*24)+nz(.25,80,900)*np.exp(-k*40),g)
import os
def say(txt,sid,sp,pitch,name):
    p=f'sfx_{name}.wav'
    if not os.path.exists(p):
        import tts
        for z in range(5):
            a,_=tts.say(txt,sid,sp);a=np.asarray(a,float)
            if len(a) and abs(a).max()>.05:break
        a=np.interp(np.arange(0,len(a)-1,pitch),np.arange(len(a)),a);k=np.where(abs(a)>.012)[0];a=a[max(0,k[0]-200):k[-1]+2000];sf.write(p,a/abs(a).max()*.8,sr)
    return sf.read(p)[0]
# the giant walks
for i in range(6):
    t=F[1]+.02+i*.526
    if t<F[2]:boom(t,.38,40)
whoosh(w(2,'takes')-.35,.5,.5,120,1200);whoosh(w(2,'takes')+.15,.7,.4,200,2600)
# panic: many people screaming
yl=[say('Aaaah!',s,1.0,p,f'y{s}{int(p*10)}') for s,p in((0,1.0),(2,1.25),(4,1.0),(6,1.1),(3,1.35),(8,1.05))]
for i in range(10):put(F[5]+.0+.09*i+.05*r.random(),yl[i%6],.13+.05*r.random(),(-1)**i*.6)
for i in range(18):thud(F[5]+i*.062,.05)
whoosh(w(6,'baker')+.05,.2,.18);whoosh(w(6,'his',c=1)-.05,.25,.2)
def creak(t,d,g):k=q(d);f=300+240*np.sin(np.pi*k/d);x=np.sign(np.sin(2*np.pi*np.cumsum(f)/sr))*(.5+.5*np.sin(2*np.pi*34*k))*np.sin(np.pi*k/d);put(t,bp(x,300,2400),g)
creak(F[7]+.25,.28,.07);thud(F[8]-.06,.45)
whoosh(w(9,'pointed')-.08,.18,.35)
whoosh(w(11,'put')+.15,.3,.14);thud(w(11,'put')+.50,.2)
for i in range(8):
    t=F[12]+i*.172
    if t<F[13]:thud(t,.22)
# midnight bell and the stomp
def bell(t,g,f=196):
    k=q(3.2);x=sum(a*np.sin(2*np.pi*f*h*k+h)*np.exp(-k*dd) for h,a,dd in((.5,.5,.9),(1,1,1.1),(1.19,.6,1.5),(1.5,.4,1.8),(2,.6,2.2),(2.74,.35,3),(3.76,.2,4.5),(5.4,.12,7)));put(t,x*np.minimum(1,k/.003),g)
bell(F[13]+.03,.13);t=w(13,'ground')+.10;boom(t,1.0,36);boom(t+.06,.5,52);put(t+.05,nz(1.2,60,500)*np.exp(-q(1.2)*3),.5)
for i in range(7):put(t+.15+i*.07,nz(.08,1800,6000)*np.exp(-q(.08)*50),.10,(-1)**i*.5)
for x in('one','two','three'):pop(w(14,x)+.0,.30,330);thud(w(14,x),.22)
for x in('baker','brother','fridge'):pop(w(15,x)+.05,.26,330);thud(w(15,x)+.05,.25)
creak(w(15,'cheese')-.24,.22,.07)
# writing
for a,b in((F[17]+.05,F[17]+1.2),(F[27]+.2,w(27,'fixed')+.05)):
    t=a
    while t<b:put(t,nz(.07,2500,7000)*np.sin(np.pi*q(.07)/.07),.045);t+=.085
for i in range(3):boom(F[18]+.35+i*.55,.12,40)
sn=say('Achoo!',2,1.15,1.75,'sneeze');put(w(19,'sneezed')-.10,sn,.55,.2)
boom(F[20]+.0,.5,34);whoosh(F[22]+.1,1.4,.28,60,500)
k=q(.5);put(F[22]+.5,nz(.5,150,700)*np.exp(-k*5),.18)
def gig(t,g,s=1.9):x=say('Ha ha ha!',2,1.25,s,'giggle');put(t,x,g,.15)
gig(w(23,'grabbed')+.35,.30);gig(F[28]+.75,.20);gig(F[29]+.75,.24)
for i in range(4):k=q(.16);put(w(24,'started')+.35+i*.28,np.sin(2*np.pi*(900*k-1400*k*k))*np.exp(-k*26),.05)
pop(w(27,'fixed')+.12,.35,520);k=q(.5);t=w(28,'two')+.10;put(t,nz(.5,900,7000)*np.exp(-k*9),.30)
for i in range(14):put(t+.1+r.random()*.8,nz(.03,3000,9000)*np.exp(-q(.03)*120),.08,r.uniform(-.8,.8))
i=0;t=F[29]
while t<F[30]:creak(t+.1,.22,.018);t+=.6
creak(w(30,'is')-.45,.35,.09);whoosh(w(30,'is')-.1,.6,.10,1500,7000);thud(F[-1]-.42,.6)
# night air
air=nz(N/sr,120,700)[:N]*.018;tt=np.arange(N)/sr;out=np.ones(N)
for a,b in((F[3],F[4]),(F[7],F[8]),(F[10],F[12]),(F[25],F[26]),(F[29],F[-1])):out[int(a*sr):int(b*sr)]*=.15
cr=sum(np.sin(2*np.pi*f*tt)*np.clip(np.sin(2*np.pi*16*tt+p),0,1)*(np.sin(2*np.pi*.9*tt+p)>.35) for f,p in((4300,0),(4650,2)))*.0035
fx[:N,0]+=(air+cr)*out;fx[:N,1]+=(np.roll(air,3000)+cr*.8)*out
# voices: warmth, light compression ; music ducks under them
def comp(x,th=.22,ra=3):
    e=np.sqrt(sosfilt(butter(1,18,fs=sr,output='sos'),x**2).clip(1e-9));g=np.where(e>th,(e/th)**(1/ra-1),1);return x*g
v=sosfilt(butter(2,80,'high',fs=sr,output='sos'),v);v=v+.22*bp(v,140,320)+.20*bp(v,2600,6500);v=comp(v)*1.5
for who,a,b in T['talk']:
    if who=='cnt':
        i,j=int(a*sr),int((b+.05)*sr);x=v[i:j].copy();lo=np.interp(np.arange(len(x))*.5,np.arange(len(x)),x);v[i:j]=x*.9+.25*np.sin(2*np.pi*48*np.arange(len(x))/sr)*np.sqrt(sosfilt(butter(1,12,fs=sr,output='sos'),x**2).clip(0))*2
        ir=r.normal(size=int(1.1*sr))*np.exp(-q(1.1)*5.5);ir/=np.sqrt((ir**2).sum());wet=fftconvolve(x,ir)[:N-i]*.33;v[i:i+len(wet)]+=wet
e=np.sqrt(sosfilt(butter(1,5,fs=sr,output='sos'),v**2).clip(0));duck=1/(1+5.0*np.clip(e,0,.3)/.3*.42)
m=m/np.sqrt((m**2).mean())*.085
def env(L):
    g=np.ones(N)
    for a,b,k in L:g*=1-(1-k)*np.clip(np.minimum((tt-a)/.06+.5,(b-tt)/.10+.5),0,1)
    return g
s=w(19,'sneezed');g=env([(F[19]+0,s-.05,.5),(s-.05,F[20],.0),(w(13,'ground')-.45,w(13,'ground')+.06,.12),(F[23],w(23,'grabbed')+.06,.12),(F[4]+0,F[4]+.02,1)])
mus=m*(duck*g)[:,None]
o=mus+np.stack([v,v],1)*.62+fx[:N]*.9;o=np.tanh(o*1.05)*.95;sf.write('mix.wav',o,sr)
subprocess.run('ffmpeg -y -loglevel error -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 final.wav',shell=True)
print('voice',20*np.log10(np.sqrt((v**2).mean())*.62),'music',20*np.log10(np.sqrt((mus**2).mean())),'fx',20*np.log10(np.sqrt((fx[:N]**2).mean())*.9))
