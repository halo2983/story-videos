"""MILO'S AURA BACKGROUND: our own dark pulsing bass track, 170 beats a minute, made from nothing (no samples).
bed(N, sections, root) ; sections = [(start, end, level)] in seconds. level: 0 nothing, .4 hush, 1 normal, 2 = the drop (after his eyes flare).
Every section starts its own bar, so a drop always lands exactly on its first frame."""
import numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from aura import voices,hall,st,nrm,hz,sr,bp,lp,hp
q=lambda d:np.arange(int(d*sr))/sr
B=60/170
RIFF=[0,0,0,0, 0,0,-2,1, 0,0,0,0, 3,3,1,-2]                          # our own riff, one bass pulse a beat
BELL=[(0,24),(3,31),(6,27),(16+2,25),(16+5,24),(16+8,19)]             # our own lonely bell, over 32 beats
R=np.random.default_rng(21)
def pulse(p,L,lv):
    """one wom: opens, growls, shuts"""
    k=q(L);u=k/L;f=hz(p);ph=2*np.pi*f*k
    sub=np.sin(ph+.6*np.exp(-k*40));gr=np.zeros(len(k))
    for d in(-9,7,0):x=(f*2*2**(d/1200)*k+d*.13)%1;gr+=2*x-1
    a=lp(gr,190);b=lp(gr,620 if lv<1.6 else 1100);w=np.exp(-((u-.22)/.24)**2);gr=a*(1-w)+b*w
    e=np.minimum(1,k/.012)*(1-u**2.2)*(.55+.45*np.exp(-((u-.25)/.3)**2))
    x=np.tanh((1.5+.9*lv)*(sub*.95+gr*(.22+.10*lv)))*e;return x+bp(np.tanh(5*x),260,1500)*(.30+.16*lv)
def kick(lv):
    k=q(.5);x=np.sin(2*np.pi*np.cumsum(44+190*np.exp(-k*38))/sr)*np.exp(-k*7.5);return np.tanh((1.5+lv)*x)+.22*R.normal(size=len(k))*np.exp(-k*240)
def clap():
    k=q(.5);return bp(R.normal(size=len(k)),700,4200)*(np.exp(-k*15)+sum(np.exp(-np.abs(k-x)*450) for x in(0,.012,.025)))
def bed(N,sections,root=40):
    lowr=root-12 if root-12>=26 else root;o=np.zeros((N+4*sr,2));KS=[]
    def put(t,x,g):
        i=int(round(t*sr));x=x if x.ndim==2 else st(x);x=x[:max(0,len(o)-i)];o[i:i+len(x)]+=x*g
    CL=hall(st(clap()),1.6,.4);K1=kick(1);K2=kick(2)
    for a,b,lv in sections:
        if lv<=0:continue
        n=int(np.ceil((b-a)/B-.05));drop=lv>=1.6;hush=lv<.7
        for i in range(n):
            t=a+i*B;L=min(B*.97,b-t)
            if L<.05:break
            p=lowr+RIFF[i%16];put(t,pulse(p,L,lv),(.17 if hush else .24)*(1.55 if drop else 1))
            if not hush:
                if i%4==0 or i%16 in(6,11):put(t,K2 if drop else K1,.30*min(1.5,lv));KS.append(t)
                if i%4==2:put(t,CL,.17*min(1.8,lv))
                if drop and i%2:k=q(.06);put(t+B/2,st(hp(R.normal(size=len(k)),7000)*np.exp(-k*80),.4*(-1)**(i//2)),.10)
        L=b-a;k=q(L);env=np.minimum(1,k/(.02 if drop else .5))*np.minimum(1,(L-k)/.06)
        c=voices([root,root+7,root+12]+([root+15,root+24] if drop else []),L+.01,((330,1),(700,.4)))[:len(k)]*env[:,None];put(a,hall(c,2.0,.4)[:len(k)+sr//4],.10*lv if not drop else .24)
        for j in range(0,n,32):
            for d,s in BELL:
                t=a+(j+d)*B
                if t<b-.3:k=q(1.8);f=hz(root+s);x=(np.sin(2*np.pi*f*k)+.4*np.sin(2*np.pi*f*2.01*k)+.15*np.sin(2*np.pi*f*3.9*k)*np.exp(-k*8))*np.exp(-k*2.8);put(t,hall(st(x,.3*(-1)**d),2.0,.5),.045 if not drop else .085)
    d=np.ones(len(o))
    # silence means silence
    for a,b,lv in sections:
        if lv==0:i,j=int(a*sr),int(b*sr);m=int(.012*sr);d[i:j]=0;d[max(0,i-m):i]=np.minimum(d[max(0,i-m):i],np.linspace(1,0,m)[-(i-max(0,i-m)):] if i else 1)
    o=o*d[:,None];return np.tanh(o[:N]*1.25)*.85
if __name__=='__main__':
    import soundfile as sf,aura
    T=26*B;H=T+.45+1.0;E=H+44*B;N=int((E+1.2)*sr)
    x=bed(N,[(0,T,1),(T,H,0),(H,E,2)],38);A,p=aura.cue(1.0,38);i=int((H-p)*sr);A=A[:N-i];x[i:i+len(A)]+=A*.8
    k=int(.9*sr);x[-k:]*=np.linspace(1,0,k)[:,None]**2;sf.write('/home/claude/ref2/demo.wav',nrm(x)*.89,sr)
