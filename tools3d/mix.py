"""Soft music and place sounds that fade between shots. Nothing ever hits on a cut."""
import json,numpy as np,soundfile as sf
from numpy.fft import rfft,irfft
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];v,sr=sf.read('voice.wav');n=int(T['total']/30*sr);v=np.pad(v,(0,max(0,n-len(v))))[:n];r=np.random.default_rng(4);t=np.arange(n)/sr
def band(lo,hi):
    x=rfft(r.normal(size=n));f=np.fft.rfftfreq(n,1/sr);x*=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4);y=irfft(x,n);return y/np.std(y)
def env(spans,fade=.6):
    e=np.zeros(n)
    for a,b,g in spans:e=np.maximum(e,g*np.clip(np.minimum((t-a)/fade+.5,(b-t)/fade+.5),0,1))
    return e
# which shots are where: edit for each story
HOME=[(F[1],F[2],1),(F[14],F[15]+1,1)];QUIET=[(F[2],F[4],1)];SEA=[(F[8],F[14],1)]
MUSIC=[(-1,F[1],.7),(F[1],F[2],.8),(F[2],F[4],.0),(F[4],F[5],.55),(F[5],F[7],.35),(F[7],F[10],.75),(F[10],F[14],1.15),(F[14],F[15]+1,1)]
o=np.zeros(n+3*sr)
def add(at,x,g=1):
    i=int(at*sr)
    if 0<=i<n:o[i:i+len(x)]+=x*g
def key(f,d=2.2):
    q=np.arange(int(d*sr))/sr;return sum(np.sin(2*np.pi*f*k*(1+.0004*k*k)*q)*a*np.exp(-q*(1.7+k*.9)) for k,a in[(1,1),(2,.42),(3,.17),(4,.08)])*np.minimum(1,q/.006)
ch=[[0,4,7,12],[-5,-1,2,7],[-3,0,4,9],[-7,-3,0,5]];b=60/88
for j in range(int(n/sr/b*2)):
    c=ch[(j//8)%4];p=[0,2,1,3,2,1,3,2][j%8];add(j*b/2+r.uniform(0,.012),key(261.63*2**(c[p]/12)),.05*(1.15 if j%8==0 else .85+r.uniform(-.1,.1)))
    if j%8==0:
        add(j*b/2,key(65.41*2**((c[0]%12)/12),3),.075)
        q=np.arange(int(b*4.6*sr))/sr;e=np.minimum(1,np.minimum(q/.9,(q[-1]-q)/.9));add(j*b/2,sum(np.sin(2*np.pi*130.8*2**(x/12)*q+np.sin(q*4.6)*.25)*e for x in c[:3]),.012)
m=o[:n]*env(MUSIC,1.1)
fire=band(80,500)*.010+np.where(r.random(n)>1-11/sr,r.uniform(.2,.9,n),0);cr=np.exp(-np.arange(int(.012*sr))/(.0022*sr))*r.normal(size=int(.012*sr));fire=fire*1.0+np.convolve(np.where(r.random(n)>1-9/sr,r.uniform(.03,.13,n),0),cr,'same')
fire-=np.where(abs(fire)>.19,fire-np.sign(fire)*.05,0)
sea=band(120,1500)*.017*(.55+.45*np.sin(2*np.pi*t/4.3-1))
amb=fire*env(HOME)+band(150,700)*.0045*env(QUIET,.9)+sea*env(SEA,1.2)
def gull(at,g):
    q=np.arange(int(.42*sr))/sr;f=1250-420*(q/.42)+180*np.sin(q*26);add2=np.sin(2*np.pi*np.cumsum(f)/sr)*np.sin(np.pi*q/.42)**.7
    i=int(at*sr);k=min(len(q),n-i);amb[i:i+k]+=add2[:k]*g
for a,g in[(F[8]+.7,.022),(F[8]+1.25,.016),(F[13]+1.6,.020),(F[13]+2.2,.013)]:gull(a,g)
# music ducks gently under speech
a=np.convolve(abs(v),np.ones(int(.25*sr))/int(.25*sr),'same');duck=1-.35*np.clip(a/.08,0,1)
x=m*duck*1.25+amb+v;sf.write('mix.wav',np.tanh(x*.98),sr)
