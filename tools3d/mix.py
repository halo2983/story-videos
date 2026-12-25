"""Upbeat score that follows the story. Nothing on cuts: only the clink, the falls and the crowd make sounds."""
import json,numpy as np,soundfile as sf
from numpy.fft import rfft,irfft
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];v,sr=sf.read('voice.wav');n=int(T['total']/30*sr);v=np.pad(v,(0,max(0,n-len(v))))[:n];r=np.random.default_rng(4);t=np.arange(n)/sr
def noise(m,lo,hi):
    x=rfft(r.normal(size=m));f=np.fft.rfftfreq(m,1/sr);x*=1/(1+(lo/np.maximum(f,1))**6)/(1+(f/hi)**6);y=irfft(x,m);return y/np.std(y)
def env(S,fade):
    e=np.zeros(n)
    for a,b,g in S:e=np.maximum(e,g*np.clip(np.minimum((t-a)/fade+.5,(b-t)/fade+.5),0,1))
    return e
CL=next(w[1] for w in T['words'] if w[0].startswith('clink'))
# music level for each stretch: edit for every story
LV=[(-1,F[3],.9),(F[3],F[4],0),(F[4],F[8],1),(F[8],F[9],.0),(F[9],F[16],1.15),(F[16],F[17],.35),(F[17],F[18],.5),(F[18],F[19]+1,1.25)]
CROWD=[(-1,F[3],.8),(F[3],F[4],.1),(F[4],F[5],1.5),(F[5],F[8],1),(F[8],F[9],.12),(F[9],F[16],1.1),(F[16],F[18],.12),(F[18],F[19]+1,1.2)]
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
k=q(2.2);ping=sum(np.sin(2*np.pi*f*k)*g*np.exp(-k*d) for f,g,d in[(2093,1,2.6),(3520,.6,3.4),(5274,.4,5),(6645,.25,7)])
fx=np.zeros(n+4*sr)
def hit(at,x,g):i=int(at*sr);fx[i:i+len(x)]+=x*g
hit(CL+.02,ping,.16)
# armour pieces dropping in shot 11
for i,d in enumerate([.30,.52,.66,.95]):
    k2=q(.5);hit(F[11]+d,sum(np.sin(2*np.pi*f*(1+i*.13)*k2)*np.exp(-k2*z) for f,z in[(620,11),(1130,15),(1870,20)])+noise(len(k2),700,5000)*.3*np.exp(-k2*40),.045)
# crickets while he looks at the spoon
for at in np.arange(CR:=F[3]+1.0,F[4]-.25,.42):
    k3=q(.2);hit(at,np.sin(2*np.pi*4300*k3)*(np.sin(2*np.pi*28*k3)>0)*np.sin(np.pi*k3/.2),.035)
a=np.convolve(abs(v),np.ones(int(.2*sr))/int(.2*sr),'same');duck=1-.45*np.clip(a/.08,0,1)
sf.write('mix.wav',np.tanh((m*duck*.8+cr*duck+fx[:n]+v)*.98),sr)
