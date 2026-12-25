"""Upbeat score that follows the story. Nothing on cuts: only snores, the giant, the duck, the spoon and the drum make sounds."""
import json,numpy as np,soundfile as sf
from numpy.fft import rfft,irfft
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];v,sr=sf.read('voice.wav');n=int(T['total']/30*sr);v=np.pad(v,(0,max(0,n-len(v))))[:n];r=np.random.default_rng(4);t=np.arange(n)/sr
def noise(m,lo,hi):
    x=rfft(r.normal(size=m));f=np.fft.rfftfreq(m,1/sr);x*=1/(1+(lo/np.maximum(f,1))**6)/(1+(f/hi)**6);y=irfft(x,m);return y/np.std(y)
def env(S,fade):
    e=np.zeros(n)
    for a,b,g in S:e=np.maximum(e,g*np.clip(np.minimum((t-a)/fade+.5,(b-t)/fade+.5),0,1))
    return e
S=lambda k:F[k];Z=lambda k:F[k+1]
def wt(k,p,e=1,c=0):return [w for w in T['words'] if S(k)-.02<=w[1]<Z(k) and w[0].lower().startswith(p)][c][e]
C={};CUE=open('cues.py').read().split('#FX')
exec(CUE[0])
for w in T['words']:
    if w[-1]=='SH':v[int(w[1]*sr):int((w[2]+.02)*sr)]*=.62
o=np.zeros(n+4*sr)
def add(at,x,g):
    i=int(at*sr)
    if 0<=i<n:o[i:i+len(x)]+=x*g
q=lambda d:np.arange(int(d*sr))/sr
def brass(f,d):
    k=q(d);return sum(np.sin(2*np.pi*f*h*k+.3*h)/h**1.15 for h in range(1,8))*np.minimum(1,k/.025)*np.minimum(1,(d-k)/.06)
def kick():k=q(.3);return np.sin(2*np.pi*(46*k+6*(1-np.exp(-k*28))/1.4))*np.exp(-k*11)
def snare():k=q(.2);return (noise(len(k),900,7000)*.35+np.sin(2*np.pi*185*k)*.5)*np.exp(-k*22)
def hat():k=q(.06);return noise(len(k),6000,11000)*np.exp(-k*80)*.3
def pl(f):k=q(.42);return (np.sin(2*np.pi*f*k)+.5*np.sin(4*np.pi*f*k)+.22*np.sin(6*np.pi*f*k))*np.exp(-k*9)
b=60/134;ch=[[0,3,7],[-4,0,3],[-2,2,5],[3,7,10]]
for j in range(int(n/sr/b*4)):
    a=j*b/4;c=ch[(j//32)%4]
    if j%8==0 or j%16==10:add(a,kick(),.34)
    if j%8==4:add(a,snare(),.16)
    if j%2==0:add(a,hat(),.05);add(a,pl(293.66*2**(c[[0,1,2,1,2,0,1,2][(j//2)%8]]/12)*(2 if (j//2)%8==4 else 1)),.05)
    if j%16 in(0,6,12):add(a,brass(73.42*2**(c[0]/12),b*.9),.055)
    if j%32 in(0,12):[add(a,brass(146.83*2**(x/12),b*1.3),.017) for x in c]
m=o[:n]*env(LV,.16)
# quiet score: plucked bass and pizzicato on tiptoe
o[:]=0
for j in range(int(n/sr/b*2)):
    a=j*b/2;c=ch[(j//16)%4]
    if j%2==0:add(a,pl(146.83*2**(c[(j//2)%3]/12)),.075)
    if j%8 in(1,3,6):add(a,pl(587.33*2**(c[[0,2,1][[1,3,6].index(j%8)]]/12)),.03)
    if j%4==2:add(a,hat(),.03)
m+=o[:n]*env(LQ,.16)
# music box
o[:]=0;tune=[12,7,8,7,3,7,5,3,2,3,5,7,8,7,5,2]
def bx(f):k=q(1.4);return (np.sin(2*np.pi*f*k)+.4*np.sin(2*np.pi*f*3.01*k)*np.exp(-k*6)+.2*np.sin(2*np.pi*f*5.4*k)*np.exp(-k*14))*np.exp(-k*3.4)
for s0,s1,_ in LB:
    j=0
    while s0+j*.27<s1:add(s0+j*.27,bx(587.33*2**(tune[j%16]/12)),.042);j+=1
m+=o[:n]*env(LB,.3)
cr=noise(n,350,2600)*(.75+.25*np.sin(2*np.pi*t*.7))*.011*env(CROWD,.3)
fx=np.zeros(n+8*sr)
def hit(at,x,g):i=max(0,int(at*sr));x=x[:len(fx)-i];fx[i:i+len(x)]+=x*g
def snore(at,d,g,f0=70):
    k=q(d);h=k/d;s=1+.12*np.sin(2*np.pi*5*k);ph=2*np.pi*np.cumsum(f0*s)/sr;fl=(.5+.5*np.sin(2*np.pi*26*k))**1.6
    x=(np.tanh(2.5*(np.sin(ph)+.7*np.sin(2*ph)+.4*np.sin(3*ph)))*.7+noise(len(k),120,1500)*.5)*(.25+.75*fl);hit(at,x*np.sin(np.pi*h)**.6,g)
    k=q(.55);hit(at+d+.02,np.sin(2*np.pi*np.cumsum(1250-900*k)/sr)*np.sin(np.pi*k/.55)*.5+noise(len(k),900,3500)*np.sin(np.pi*k/.55)*.25,g*.55)
def rumble(at,d,g):
    k=q(d);hit(at,(noise(len(k),25,110)+.6*np.sin(2*np.pi*41*k))*np.sin(np.pi*k/d)**.5,g)
def boom(at,g):
    k=q(1.5);hit(at,np.sin(2*np.pi*(38*k+9*(1-np.exp(-k*14))))*np.exp(-k*3.2)*1.5+noise(len(k),40,500)*np.exp(-k*9)*.5,g)
def pop(at,g):k=q(.22);hit(at,np.sin(2*np.pi*(500*k+900*k*k))*np.exp(-k*18),g)
def clang(at,g):k=q(.9);hit(at,sum(np.sin(2*np.pi*f*k)*np.exp(-k*d) for f,d in [(1870,7),(2930,9),(4410,12),(1240,6)]),g)

def knock(at,g=.16):
    for i in range(3):k=q(.25);hit(at+i*.3,(np.sin(2*np.pi*165*k)*np.exp(-k*28)+np.sin(2*np.pi*310*k)*np.exp(-k*40)*.5+noise(len(k),200,1600)*np.exp(-k*70)*.3),g)
def bell(at,g=.1):
    k=q(3.2);hit(at,sum(np.sin(2*np.pi*f*k+p)*gg*np.exp(-k*d) for f,gg,d,p in [(110,.8,1.1,0),(220,1,1.3,1),(261.6,.7,1.7,2),(330,.45,2.2,0),(440,.5,2.6,1),(587,.25,4,2)])*np.minimum(1,k/.004),g)
def steps(a,b,every=.17,g=.025):
    x=a
    while x<b:k=q(.1);hit(x,noise(len(k),250,1400)*np.exp(-k*55),g);x+=every
def chime(at,g=.03):[hit(at+i*.07,np.sin(2*np.pi*f*q(.9))*np.exp(-q(.9)*5),g) for i,f in enumerate([1047,1319,1568,2093])]
def growl(at,d,g,f0=60):
    k=q(d);ph=2*np.pi*np.cumsum(f0*(1+.15*np.sin(2*np.pi*3*k)))/sr;hit(at,(np.tanh(3*(np.sin(ph)+.6*np.sin(2*ph)))+noise(len(k),90,900)*.4)*np.sin(np.pi*k/d)**.6,g)
def wind(a,b,g=.012):
    k=q(b-a);hit(a,noise(len(k),150,900)*(.6+.4*np.sin(2*np.pi*.35*k))*np.minimum(1,np.minimum(k/.4,(b-a-k)/.4)),g)
def crickets(a,b,g=.006):
    x=a
    while x<b:hit(x,np.sin(2*np.pi*4300*q(.3))*(np.sin(2*np.pi*28*q(.3))>0)*np.sin(np.pi*q(.3)/.3),g);x+=.62
def pad(a,b,g=.03,notes=(146.83,220,293.66,369.99)):
    k=q(b-a);hit(a,sum(np.sin(2*np.pi*f*k+i)+.3*np.sin(4*np.pi*f*k) for i,f in enumerate(notes))*np.minimum(1,np.minimum(k/.8,(b-a-k)/.8)),g/2)
exec(CUE[1])
a=np.convolve(abs(v),np.ones(int(.2*sr))/int(.2*sr),'same');duck=1-.45*np.clip(a/.08,0,1)
sf.write('mix.wav',np.tanh((m*duck*.8+cr*duck+fx[:n]+v)*.98),sr)
