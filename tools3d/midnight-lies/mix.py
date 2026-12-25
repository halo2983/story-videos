"""Upbeat score that follows the story. Nothing on cuts: only bells, bites, the dragon and the crowd make sounds."""
import json,numpy as np,soundfile as sf
from numpy.fft import rfft,irfft
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];v,sr=sf.read('voice.wav');n=int(T['total']/30*sr);v=np.pad(v,(0,max(0,n-len(v))))[:n];r=np.random.default_rng(4);t=np.arange(n)/sr
def noise(m,lo,hi):
    x=rfft(r.normal(size=m));f=np.fft.rfftfreq(m,1/sr);x*=1/(1+(lo/np.maximum(f,1))**6)/(1+(f/hi)**6);y=irfft(x,m);return y/np.std(y)
def env(S,fade):
    e=np.zeros(n)
    for a,b,g in S:e=np.maximum(e,g*np.clip(np.minimum((t-a)/fade+.5,(b-t)/fade+.5),0,1))
    return e
ID=T['id'];S=lambda k:F[ID[k]];Z=lambda k:F[ID[k]+1]
def wt(k,p,e=1,c=0):return [w for w in T['words'] if w[-1]==k and w[0].lower().startswith(p)][c][e]
BONG=[.02,wt('a4','midnight',2)+.12,wt('a13','hamster',2)+.22,wt('a19','it?',2)+.25]
G0,G1=BONG[2],BONG[3];MB=S('b1')+.02
# music level for each stretch: edit for every story
LV=[(-1,S('a4'),.95),(S('a4'),Z('a4'),.12),(S('a5'),S('b4'),1.05),(S('b4'),wt('b5','snored',2),.4),(wt('b5','snored',2),Z('b6'),1.05),(S('b7'),Z('b7'),.15),(S('a10'),Z('a10'),1.15),(S('a11'),G0-1.0,1.3),(S('a15'),Z('b8'),1.15),(S('b9'),Z('b9'),.3),(S('a16'),Z('a16'),1.1),(S('b10'),Z('b11'),.6),(S('b12'),Z('b12'),.12),(S('a17'),Z('a17'),.18),(S('a18'),Z('a18'),.1),(G1+.75,n/sr+1,1.0)]
CROWD=[(wt('a0','true')-.1,F[1],1.0),(S('a11'),Z('a11'),1.3),(S('a15'),Z('a15'),1.7)]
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
m=o[:n]*env(LV,.22)
cr=noise(n,350,2600)*(.75+.25*np.sin(2*np.pi*t*.7)+.2*np.sin(2*np.pi*t*2.3))*.0125*env(CROWD,.4)
fx=np.zeros(n+8*sr)
def hit(at,x,g):i=max(0,int(at*sr));fx[i:i+len(x)]+=x*g
k=q(3.2);bell=sum(np.sin(2*np.pi*f*k+p)*g*np.exp(-k*d) for f,g,d,p in [(110,.8,1.1,0),(220,1,1.3,1),(261.6,.7,1.7,2),(330,.45,2.2,0),(440,.5,2.6,1),(587,.25,4,2),(880,.16,6,0)])*np.minimum(1,k/.004)
for at,g in zip(BONG,[.05,.10,.11,.12]):hit(at,bell,g)
# coins
rr=np.random.default_rng(2);c0=wt('a0','true')
for i in range(26):
    kk=q(.35);f=rr.uniform(2600,4600);hit(c0+.1+i*.045+rr.uniform(0,.03),(np.sin(2*np.pi*f*kk)+.6*np.sin(2*np.pi*f*1.51*kk))*np.exp(-kk*16),.014)
def crunch(d,g):
    kk=q(.32);x=noise(len(kk),300,4200)*(np.abs(np.sin(2*np.pi*17*kk))**.6)*np.exp(-kk*8)+np.sin(2*np.pi*70*kk)*np.exp(-kk*16)*1.6;hit(d,x,g)
for w,g in [('homework',.05),('desk',.075),('school',.11)]:crunch(wt('a5',w)+.16,g)
crunch(wt('b3','forest')+.12,.1);crunch(wt('b3','forest')+.38,.05);crunch(wt('b3','forest')+.58,.04)
def growl(at,d,g,f0=52):
    kk=q(d);ph=2*np.pi*np.cumsum(f0*(1+.18*np.sin(2*np.pi*3*kk)))/sr;x=np.tanh(3*(np.sin(ph)+.6*np.sin(2*ph)+.3*np.sin(3.02*ph)))*(.6+.4*np.sin(2*np.pi*23*kk))+noise(len(kk),90,900)*.35;hit(at,x*np.sin(np.pi*kk/d)**.7,g)
growl(BONG[1]+.35,.7,.03);growl(wt('a10','hungry')-.02,.95,.055);growl(S('a11')+.55,1.25,.07,46);growl(wt('b5','snored',2)+.02,1.15,.075,40)
kk=q(1.2);hit(wt('b5','snored',2)+.1,noise(len(kk),150,1600)*np.sin(np.pi*kk/1.2)**2,.04)
for w in('growing','hungry'):
    kk=q(.4);hit(wt('a10',w),np.sin(2*np.pi*(90*kk+260*kk**2))*np.sin(np.pi*kk/.4),.06)
kk=q(.42);hit(G0+.02,np.sin(2*np.pi*(1500*kk-1500*kk**2))*np.exp(-kk*5),.05)
for at in(G0,G1+.02):
    kk=q(.5);hit(at,noise(len(kk),200,2600)*np.exp(-kk*11),.05)
[hit(G1+.05+i*.06,np.sin(2*np.pi*f*q(.9))*np.exp(-q(.9)*5),.02) for i,f in enumerate([1568,1976,2349,3136,2637,3951])]
for i in range(6):crunch(wt('a16','ate')+i*.15,.018)
tk=q(.05);[hit(at,np.sin(2*np.pi*(1900 if i%2 else 1500)*tk)*np.exp(-tk*110),.09) for i,at in enumerate(np.arange(S('a17')+.1,G1-.2,.5))]
a=np.convolve(abs(v),np.ones(int(.2*sr))/int(.2*sr),'same');duck=1-.45*np.clip(a/.08,0,1)
sf.write('mix.wav',np.tanh((m*duck*.8+cr*duck+fx[:n]+v)*.98),sr)
