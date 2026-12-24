import json,numpy as np,soundfile as sf
from numpy.fft import rfft,irfft
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];v,sr=sf.read('voice.wav');n=int(T['total']/30*sr);v=np.pad(v,(0,max(0,n-len(v))))[:n];o=np.zeros(n+4*sr);r=np.random.default_rng(4)
def add(t,x,g=1):i=int(t*sr);o[i:i+len(x)]+=x*g
def tt(d):return np.arange(int(d*sr))/sr
def noise(d,lo,hi):
    x=rfft(r.normal(size=int(d*sr)));f=np.linspace(0,sr/2,len(x));x[(f<lo)|(f>hi)]=0;y=irfft(x,int(d*sr));return y/abs(y).max()
def boom(d=1.3):t=tt(d);return np.sin(2*np.pi*(38*t+9*(1-np.exp(-t*14))/1.4))*np.exp(-t*3.2)+.5*noise(d,40,900)*np.exp(-t*7)
def kick():t=tt(.28);return np.sin(2*np.pi*(48*t+5.5*(1-np.exp(-t*30))/1.5))*np.exp(-t*13)
def pluck(f):t=tt(.5);return (np.sin(2*np.pi*f*t)+.45*np.sin(4*np.pi*f*t+.4)+.2*np.sin(8*np.pi*f*t))*np.exp(-t*8)
def whoosh():t=tt(.26);return noise(.26,900,6500)*np.sin(np.pi*t/.26)**2
def bell(f):t=tt(1.4);return sum(np.sin(2*np.pi*f*k*t)*g*np.exp(-t*(3+k)) for k,g in[(1,1),(2.01,.5),(3.02,.3)])
b=60/132;ch=[[0,3,7],[-4,0,3],[3,7,10],[-2,2,5]];quiet=(F[21],F[24])
for j in range(int(n/sr/b*2)):
    t=j*b/2
    if quiet[0]<=t<quiet[1]:continue
    c=ch[(j//16)%4]
    if j%2==0:add(t,kick(),.30)
    if j%4==2:add(t,noise(.12,1500,8000)*np.exp(-tt(.12)*32),.09)
    add(t,pluck(220*2**(c[j%3]/12)),.05)
    if j%8==0:add(t,pluck(55*2**(c[0]/12)),.17)
for a in F[1:-1]:add(max(0,a-.1),whoosh(),.10)
for s,g in[(3,.35),(8,.3),(13,.75),(15,.5),(16,.5),(17,.4),(24,.6)]:add(F[s],boom(),g)
add(F[21]+(F[22]-F[21])*.42,boom(1.8),1.0)
for i,q in enumerate([523,659,784,1047]):add(F[24]+i*.07,bell(q),.10)
for s in(1,9,25,26):add(F[s]+.1,bell(880 if s!=9 else 392),.09)
m=o[:n]+v/abs(v).max()*.9;sf.write('mix.wav',np.tanh(m*.95),sr)
