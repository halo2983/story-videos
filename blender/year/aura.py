"""MILO'S AURA: his own power-up sound, made from nothing (no samples). Reuse in every episode.
aura(hit, ignite) -> list of (time, stereo) ; everything before `hit` rises, 60 ms of nothing, then the drop."""
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
sr=44100;R=np.random.default_rng(8);q=lambda d:np.arange(int(d*sr))/sr
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=sr,output='sos'),x)
lp=lambda x,a:sosfilt(butter(2,a,'low',fs=sr,output='sos'),x)
hp=lambda x,a:sosfilt(butter(2,a,'high',fs=sr,output='sos'),x)
nrm=lambda x:x/(np.abs(x).max()+1e-9)
hz=lambda p:440*2**((p-69)/12)
def hall(x,d=2.6,wet=.35,lo=250):
    k=q(d);ir=np.stack([hp(R.normal(size=len(k)),lo)*np.exp(-k*3.0) for _ in(0,1)],1);ir/=np.sqrt((ir**2).sum(0));y=np.zeros((len(x)+len(k)-1,2));y[:len(x)]=x*(1-wet*.4)
    return y+wet*np.stack([fftconvolve(x[:,c],ir[:,c]) for c in(0,1)],1)
def st(x,p=0):return np.stack([x*min(1,1-p),x*min(1,1+p)],1)
def voices(ps,d,vow=((520,1.0),(900,.55),(2500,.28)),n=5):
    """a choir: detuned saws through vowel filters"""
    k=q(d);o=np.zeros((len(k),2))
    for p in ps:
        for i in range(n):
            f=hz(p)*2**(R.normal(0,7)/1200);ph=np.cumsum(f*(1+.004*np.sin(2*np.pi*(4.6+.5*i)*k+i)))/sr+R.random();s=2*(ph%1)-1;s=sum(g*bp(s,c*.86,c*1.16) for c,g in vow);o+=st(s,(i/(n-1)-.5)*1.4)
    return o/np.abs(o).max()
def cue(pre=1.0,root=38,tail=3.2,ignite=1):
    """returns (stereo array, seconds before the hit)"""
    N=int((pre+tail+3)*sr);o=np.zeros((N,2));H=pre
    def put(t,x,g):
        i=int(t*sr);x=x if x.ndim==2 else st(x);x=x[:N-i];o[i:i+len(x)]+=x*g
    # 1 ignite: a spark in each eye, left then right, a fifth apart
    if ignite:
        for j,(dt,p,pan) in enumerate(((.0,root+48,-.7),(.09,root+55,.7))):
            k=q(1.1);f=hz(p);x=sum(a*np.sin(2*np.pi*f*r*k) for r,a in((1,1),(2.76,.45),(5.4,.22)))*np.exp(-k*5.5)+.35*hp(R.normal(size=len(k)),6000)*np.exp(-k*45);put(dt,hall(st(nrm(x),pan),1.6,.5),.085)
    # 2 the air is sucked in: backwards swell, ends 60 ms before the hit
    L=pre-.06-.10;k=q(L);u=k/L;w=R.normal(size=(len(k),2));y=np.stack([bp(w[:,c],300,1500)*(1-u)+bp(w[:,c],1500,9000)*u for c in(0,1)],1)*(u**3.2)[:,None];put(.10,nrm(y),.30)
    c=voices([root+24,root+31,root+36],L)*(u**2.6)[:,None];put(.10,c,.26);f=hz(root)*2**(u*2);put(.10,np.sin(2*np.pi*np.cumsum(f)/sr)*u**2,.16)
    # 3 the hit: click, punch, falling sub, brass-like growl
    k=q(.03);put(H,R.normal(size=len(k))*np.exp(-k*300),.16)
    k=q(2.4);f=hz(root-12)+150*np.exp(-k*20)+22*np.exp(-k*3);x=np.tanh(2.4*np.sin(2*np.pi*np.cumsum(f)/sr))*np.minimum(1,(2.4-k)/.4)*np.exp(-k*.85);put(H,x,.44)
    k=q(1.9);s=np.zeros((len(k),2))
    for i,(p,dt) in enumerate(((root,-9),(root,8),(root+7,-6),(root+12,7),(root+12,-11),(root-12,0))):ph=np.cumsum(np.full(len(k),hz(p)*2**(dt/1200)))/sr+i*.37;s+=st(2*(ph%1)-1,(-1)**i*.6)
    a=lp(s[:,0],420);b=lp(s[:,0],2600);a2=lp(s[:,1],420);b2=lp(s[:,1],2600);m=np.exp(-k*4.2)[:,None];s=np.stack([a,a2],1)*(1-m)+np.stack([b,b2],1)*m;s=np.tanh(1.8*nrm(s))*(np.minimum(1,k/.012)*np.exp(-k*1.35)*np.minimum(1,(1.9-k)/.3))[:,None];put(H,hall(s,2.2,.28),.25)
    # 4 the bloom: choir on an open chord with the ninth, and glass falling upwards
    k=q(2.6);c=voices([root+24,root+31,root+36,root+40-0 if 0 else root+38,root+43],2.6)*(np.minimum(1,k/.05)*np.exp(-k*.95)*np.minimum(1,(2.6-k)/.6))[:,None];put(H+.02,hall(c,2.6,.45),.27)
    for i,dg in enumerate((36,43,48,50,55,60,62,67)):
        k=q(1.5);f=hz(root+dg);x=(np.sin(2*np.pi*f*k)+.35*np.sin(2*np.pi*f*2.76*k)*np.exp(-k*9))*np.exp(-k*(3.2+.25*i));put(H+.10+i*.062,hall(st(x,(-1)**i*.65),1.8,.55),.050*(1-.05*i))
    k=q(2.2);w=np.stack([hp(R.normal(size=len(k)),5200) for _ in(0,1)],1)*(np.exp(-k*2.2)*np.minimum(1,k/.03))[:,None];put(H,w,.040)
    # 5 the hum that stays round him: slow wom, wom, wom
    k=q(tail);wob=.5-.5*np.cos(2*np.pi*2.834*k);env=np.minimum(1,k/.5)*np.minimum(1,(tail-k)/1.0)
    for c,(d1,ph) in enumerate(((-.35,0),(.35,.9))):
        x=np.tanh(1.6*(np.sin(2*np.pi*(hz(root)+d1)*k)+.6*np.sin(2*np.pi*(hz(root+7)+d1)*k+ph)+.35*np.sin(2*np.pi*(hz(root+12)-d1)*k)))*(.35+.65*wob)*env;i=int(H*sr);n=min(len(x),N-i);o[i:i+n,c]+=.095*x[:n];y=bp(R.normal(size=len(k)),500,1900)*wob**2*env;o[i:i+n,c]+=.030*y[:n]
    return o,pre
if __name__=='__main__':
    import soundfile as sf;o,p=cue(1.0);sf.write('/home/claude/Milo_Aura_Sound.wav',nrm(o)*.85,sr);print(np.abs(o).max())
