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
SN,EV=wt(9,'snores',2)+.02,wt(24,'everything',2)+.02
# LV = full score, LQ = quiet tiptoe score, LB = music box lullaby
LV=[(S(4),Z(4),.75),(SN,Z(10),1.0),(S(16),wt(17,'shhh')-.05,1.25),(S(21),Z(22),1.2),(S(23),EV-.05,1.0),(EV,Z(24),1.25),(S(27),Z(27),1.15)]
LQ=[(-1,S(4),1.0),(S(5),wt(5,'spoon',2)-.1,1.0),(wt(5,'we',1,1),wt(6,'one')-.02,1.0),(S(8),wt(9,'snores',2),.9),(S(11),Z(11),.8),(S(20),Z(20),1.0),(S(26),Z(26),1.0),(S(28),wt(28,'baby'),.9)]
LB=[(S(12),Z(13),1.0),(S(19),Z(19),1.0),(S(25),Z(26),1.0)]
CROWD=[(S(10),Z(10),1.0),(S(16)+.4,Z(16),1.4)]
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
# the giant breathes in his sleep under the first shot
snore(S(0)+.4,1.3,.012,38);rumble(S(0),2.8,.012)
[ (lambda k:hit(S(1)+i*.27,noise(len(k),200,900)*np.exp(-k*45),.02))(q(.12)) for i in range(6)]
[ (lambda k:hit(S(4)+.15+i*.143,noise(len(k),80,700)*np.exp(-k*22),.05))(q(.2)) for i in range(11)]
e5=wt(5,'spoon',2)-.12+.42
for i,g in enumerate([.07,.04,.02]):clang(e5+[0,.24,.42][i],g)
pop(wt(5,'we',1,1)-.05,.06)
k=q(.38);hit(wt(6,'one')-.02,np.tanh(3*np.sin(2*np.pi*np.cumsum(780+520*np.sin(np.pi*k/.38))/sr))*np.sin(np.pi*k/.38)**.5,.07)
snore(SN,1.15,.085);rumble(SN+.1,1.2,.05);rumble(S(10),Z(10)-S(10),.07)
for i in range(6):boom(S(10)+i*.27,.05)
k=q(.75)
for i in range(3):hit(S(14)+1.2+i*.6,np.sin(2*np.pi*4300*q(.3))*(np.sin(2*np.pi*28*q(.3))>0)*np.sin(np.pi*q(.3)/.3),.008)
OP=wt(15,'silent',2)+.12;boom(OP,.2);rumble(OP,.9,.08);rumble(S(16),Z(16)-S(16),.13);boom(S(16)+.1,.14)
GR=S(16)+.85
k=q(1.0);ph=2*np.pi*np.cumsum(60*(1+.15*np.sin(2*np.pi*3*k)))/sr;hit(GR,(np.tanh(3*(np.sin(ph)+.6*np.sin(2*ph)))+noise(len(k),90,900)*.4)*np.sin(np.pi*k/1.0)**.6,.075)
pop(wt(20,'it'),.05);[ (lambda k:hit(S(21)+i*.17,noise(len(k),120,700)*np.exp(-k*40),.045))(q(.12)) for i in range(9)]
boom(S(23)+.02,.1);snore(EV,1.3,.13,62);rumble(EV,1.4,.12)
for i in range(3):snore(S(26)+.1+i*.75,.42,.03,[85,110,70][i])
for i,f in enumerate([523,659,784,1047]):hit(S(27)+.05+i*.09,brass(f/2,.5),.03)
DR=wt(28,'baby',2)+.3
for i in range(int((Z(28)-DR)/.09)+0):k=q(.3);hit(DR+i*.09,np.sin(2*np.pi*(120*k+8*(1-np.exp(-k*30))))*np.exp(-k*14)+noise(len(k),500,5000)*np.exp(-k*30)*.4,.12)
boom(S(29)+.1,.24);rumble(S(29)+.1,1.0,.1)
a=np.convolve(abs(v),np.ones(int(.2*sr))/int(.2*sr),'same');duck=1-.45*np.clip(a/.08,0,1)
sf.write('mix.wav',np.tanh((m*duck*.8+cr*duck+fx[:n]+v)*.98),sr)
