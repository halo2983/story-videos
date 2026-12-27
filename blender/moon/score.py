"""Original score for episode 3: 85 BPM half-time, D minor. Orchestra (FluidSynth) + drums and bass made here."""
import mido,json,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];sr=44100;S=60/170/2;BAR=16*S
def w(k,p,e=1,c=0):return [x for x in T['words'] if F[k]-.02<=x[1]<F[k+1] and x[0].lower().startswith(p)][c][e]
N=[];P={0:45,1:48,2:52,3:61,4:91,5:10,6:58,7:0,8:11,10:116,11:43,12:47,13:14,14:49}   # pizz strings choir brass pad musicbox tuba piano vibes | taiko cbass timp bells slowstr
VOL={0:104,1:100,2:112,3:104,4:84,5:104,6:100,7:96,8:90,9:80,10:120,11:104,12:112,13:92,14:100};PAN={0:40,1:52,2:64,3:78,4:64,5:84,6:60,7:50,8:80,9:64,10:64,11:64,12:58,13:88,14:72}
n=lambda t,c,p,v,l:N.append((t,c,p,v,l))
def ch(t,c,ps,v,l):[n(t,c,p,v,l) for p in ps]
CH=[(40,[59,64,67]),(36,[60,64,67]),(43,[59,62,67]),(38,[57,62,66]),(33,[60,64,69]),(36,[60,64,67]),(35,[59,63,66]),(35,[57,63,66])]
CM=[(43,[59,62,67]),(38,[57,62,66]),(40,[59,64,67]),(36,[60,64,67])]
PAT=['r','f','o','t','f','o','t','F','r','f','o','t','o','t','f','o']
MEL=[(0,71,4),(4,76,4),(8,79,6),(14,78,2),(16,76,4),(20,72,4),(24,74,8),(32,71,4),(36,74,4),(40,79,6),(46,81,2),(48,78,8),(56,74,8),(64,76,4),(68,81,4),(72,84,6),(78,83,2),(80,79,4),(84,76,4),(88,79,8),(96,78,4),(100,75,4),(104,78,6),(110,81,2),(112,75,8),(120,71,8)]
MEM=[(0,74,4),(4,79,4),(8,83,6),(14,81,2),(16,78,4),(20,74,4),(24,81,8),(32,79,4),(36,76,4),(40,83,6),(46,81,2),(48,79,4),(52,76,4),(56,84,8)]
MEM=MEM+[(d+64,p,l) for d,p,l in MEM]
K=[];SN=[];HH=[];SB=[]                                                                       # own drums: kick, clap, hat, sub bass
def sec(a,b,lv,mel=(),org=None,drums=1,tr=0,maj=0,ost=1):
    """play the song between a and b; org = time where bar 1 starts"""
    org=a if org is None else org;i0=int(np.ceil((a-org)/S-1e-6));i=i0
    while org+i*S<b-.04:
        t=org+i*S;bar=(i//16)%8;q=i%16;r,c=CH[bar];L=min(16*S,b-t)
        if maj:r,c=CM[bar%4]
        if q==0 or i==i0:
            L=min((16-q)*S,b-t);ch(t,4,[x+tr for x in c],62+8*lv,L);ch(t,14,[c[0]-12+tr,c[1]+tr],50+12*lv,L)
            if lv>=2:ch(t,2,[x+tr for x in c]+[c[0]-12+tr],68+14*lv,L)
            if lv>=3:ch(t,3,[c[0]-12+tr,c[2]-12+tr,r+tr],104,L*.9);n(t,6,r+tr,108,L*.9);n(t,12,r+tr,112,.6);n(t,9,49,84,1)
            n(t,11,r+tr,84+8*lv,L*.9)
        rt=r+12 if r<41 else r
        th=12+min(((x-r)%12 for x in c if (x-r)%12 in(3,4)),default=4);o=dict(r=0,f=7,o=12,t=th,F=19)[PAT[q]]
        if ost:n(t,0 if lv<3 else 1,rt+12+o+tr,74+9*lv+(12 if q%4==0 else 0),S*.9)
        if ost and lv>=2:n(t,1,rt+o+tr,66+10*lv+(14 if q%4==0 else 0),S*.8)
        if drums:
            if q in(0,6,10) :K.append((t,1.0 if q==0 else .75));SB.append((t,r+tr,S*(5 if q==0 else 3.5),.9))
            if q in(4,12):SN.append((t,.9))
            if q%2==0 or (lv>=2 and q in(7,15)):HH.append((t,.5 if q%4 else .8))
            if lv>=3 and q in(0,3,6,8,11,14):n(t,10,40 if q%8==0 else 45,104,.3)
        i+=1
    for d,p,l in (MEM if maj else MEL):
        for rep in(0,128):
            t=org+(d+rep)*S
            if a-.02<=t<b-.08:
                p_=p
                for c_,o,v in mel:n(t,c_,p_+o+tr,v,min(l*S,b-t))
def boom(t,v=1.0):K.append((t,1.5*v));SB.append((t,28,2.2,1.5*v));n(t,10,36,127,1);n(t,12,40,120,1.2);n(t,9,49,int(110*v),2)
def riser(a,b,ps,v0,v1,c=1,st=.0588):
    t=a
    while t<b:u=(t-a)/(b-a);[n(t,c,int(p+u*12),int(v0+(v1-v0)*u),.06) for p in ps];t+=st
def roll(a,b,v0,v1):
    t=a
    while t<b:u=(t-a)/(b-a);n(t,10,43,int(v0+(v1-v0)*u),.1);t+=.15-.085*u
O=0.0
boom(0);sec(0,F[2]-.02,3,[(3,-12,108),(2,0,100),(5,12,96)],O)
sec(F[2],F[7]-.04,1,[(5,12,100),(8,0,84)],F[2],maj=1);n(F[6]-.18,6,43,96,.15);n(F[7]-.12,14,40,60,.1)
# Baron Snip: a pompous little march
O=F[7];boom(O,.9);sec(O,F[14]+.10,2,[(3,-12,100),(8,0,76)],O)
for t in np.arange(F[7],F[14]-.1,4*S):n(t,6,40-0*int((t-O)/(4*S))%2,92,.18);n(t+2*S,1,64,62,.1);n(t+2*S,1,59,62,.1)
roll(F[13]+.9,F[14]+.10,60,122);riser(F[13]+.8,F[14]+.10,[64,71],50,112)
# snip: everything stops
ts=F[14]+.27;n(ts+.05,14,83,44,F[16]-ts);n(ts+.05,14,84,26,F[16]-ts);n(ts+.01,1,40,118,.1)
for t in(F[15]+.42,F[16]+.30,F[16]+.62,F[16]+.92):K.append((t,.5));SB.append((t,28,.6,.45))
# she turns
to=w(19,'head')-.02;ch(F[17]+.05,14,[40,47,52],62,to-F[17]-.3);ch(F[17]+.4,2,[52,59],70,to-F[17]-.6)
for i,(t,p) in enumerate(zip(np.linspace(F[17]+.5,F[19]+.2,7),(71,76,79,78,76,72,74))):n(t,5,p+12,74+3*i,1.4)
riser(F[18]+.3,to-.10,[52,59],34,100);roll(F[18]+.8,to-.08,40,116)
boom(to,1.3);ch(to,2,[40,47,52,59,64,67],124,F[20]-to);ch(to,3,[40,47,52,55],112,1.3);ch(to,6,[28,40],114,1.2);ch(to,14,[52,59,64,67,71],92,F[20]-to)
for i,(d,p) in enumerate(((.55,71),(.80,76),(1.05,79),(1.45,78))):n(to+d,5,p+12,96,1.0)
# she comes down
O=F[20];boom(O,.9);sec(O,F[22]-.02,3,[(3,-12,116),(2,0,112),(14,0,100)],O)
ch(F[22],14,[40,47,55],60,F[24]-F[22]);ch(F[22],4,[52,59,67],70,F[24]-F[22])
for t in np.arange(F[22]+.1,F[24]-.2,.70):K.append((t,.6));K.append((t+.20,.4))
O=F[24];sec(O,F[26]-.02,2,[],O);[n(t,10,40,int(70+40*(t-O)/(F[26]-O)),.15) for t in np.arange(O,F[26]-.05,2*S)]
td=w(26,'color')-.10;riser(F[26],td-.08,[64,71],56,114);th=F[28]+w(28,'stopped')-F[28]-.02
O=td;boom(td,1.0);sec(td,th-.16,3,[(3,-12,118),(2,0,112),(13,0,76)],O);roll(F[27]+.4,th-.12,70,126)
boom(th,1.5);n(th,14,76,40,F[29]-th);n(th,14,83,30,F[29]-th)
# "I've got you": the lullaby, alone
for i,(d,p) in enumerate(((.75,71),(1.05,76),(1.35,79))):n(th+d,5,p+12,66,1.4)
t0=F[29];ch(t0,4,[43,55,62,67],62,F[30]-t0);ch(w(29,'got')-.05,14,[43,50,59,67],74,F[30]-w(29,'got'));[n(t0+.15+i*.29,5,p+12,82,1.4) for i,p in enumerate((74,79,83,81,78,79))]
# one baron
O=F[30];sec(O,F[34]-.04,1,[(5,12,100),(8,0,88)],O,maj=1);tb=w(31,'baron');n(tb,6,43,112,.2);n(tb+.20,6,38,112,.2);n(tb+.40,6,31,118,.6);n(tb+.40,10,36,100,.5)
# why
O=F[34];ch(O,14,[40,52,59,64],56,F[35]-O);ch(F[35],14,[36,48,55,64],56,F[36]-F[35]);ch(F[36],14,[33,45,57,64],58,1.1);ch(F[36]+1.1,14,[35,47,54,63],62,F[37]-F[36]-1.1);ch(O,4,[52,59,67],54,F[37]-O)
for i,p in enumerate((71,76,79,78,76,72,74,71,74,79,81,78)):n(O+.10+i*(F[37]-O-.2)/12,5,p+12,80-(i%2)*8,1.6)
t=F[37];ch(t,14,[38,50,57,66],56,1.0);so=w(37,'so')-.03
ch(so,2,[43,55,59,62,67,71],84,1.9);ch(so,14,[31,43,50,59,67,74],92,1.9);ch(so,4,[55,62,67,71],80,1.9);n(so,11,31,100,1.9);n(so,12,43,84,.6);K.append((so,.7));SB.append((so,31,1.6,.8));[n(so+i*.24,1,p+12,72,.3) for i,p in enumerate((67,71,74,79,83,86))]
for i,p in enumerate((74,79,83,81,78,74,79)):n(so+.02+i*.33,5,p+12,100-5*i,2.0)
n(so+.02,13,86,64,2.2)
m=mido.MidiFile(ticks_per_beat=960);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000));ev=[]
for c_,p in P.items():ev+=[(0,0,mido.Message('program_change',channel=c_,program=p))]
for c_ in VOL:ev+=[(0,0,mido.Message('control_change',channel=c_,control=7,value=VOL[c_])),(0,0,mido.Message('control_change',channel=c_,control=10,value=PAN[c_])),(0,0,mido.Message('control_change',channel=c_,control=91,value=70))]
for t,c_,p,v,l in N:
    k=int(max(0,t)*1920);ev.append((k+2,2,mido.Message('note_on',channel=c_,note=int(p),velocity=int(max(1,min(127,v))))));ev.append((int((max(0,t)+max(.03,l))*1920)+2,1,mido.Message('note_off',channel=c_,note=int(p))))
ev.sort(key=lambda e:(e[0],e[1]));k=0
for t,_,x in ev:x.time=t-k;k=t;tr.append(x)
m.save('score.mid');subprocess.run('fluidsynth -ni -g 0.42 -r 44100 -o synth.polyphony=512 -o synth.reverb.active=1 -o synth.reverb.room-size=0.78 -o synth.reverb.level=0.7 -o synth.reverb.damp=0.3 -F orch.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 score.mid',shell=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
o,_=sf.read('orch.wav');L=int((F[-1]+1)*sr);o=np.pad(o,((0,max(0,L-len(o))),(0,0)))[:L];o/=np.sqrt((o**2).mean())/.09
d=np.zeros((L+3*sr,2));r=np.random.default_rng(1);q=lambda s_:np.arange(int(s_*sr))/sr
def put(t,x,g,p=0):i=max(0,int(t*sr));x=x[:max(0,len(d)-i)];d[i:i+len(x),0]+=x*g*min(1,1-p);d[i:i+len(x),1]+=x*g*min(1,1+p)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),x)
k=q(.45);kick=np.sin(2*np.pi*np.cumsum(48+130*np.exp(-k*34))/sr)*np.exp(-k*8)+.25*r.normal(size=len(k))*np.exp(-k*260)
k=q(.35);cl=bp(r.normal(size=len(k)),900,5200);clap=cl*(np.exp(-k*17)+sum(np.exp(-np.abs(k-x)*500) for x in(.0,.011,.022))*.8)
k=q(.07);hat=bp(r.normal(size=len(k)),7000,15000)*np.exp(-k*75)
for t,v in K:put(t,kick,.42*v)
for t,v in SN:put(t,clap,.23*v)
for i,(t,v) in enumerate(HH):put(t,hat,.20*v,.35*(-1)**i)
for t,p,l,v in SB:
    k=q(l);f=440*2**((p-69)/12);f=f*2 if f<32 else f;x=np.tanh(1.9*np.sin(2*np.pi*f*k+1.5*np.exp(-k*30)))*np.minimum(1,k/.006)*np.minimum(1,(l-k)/.05)*np.exp(-k*.9);put(t,x,.17*v)
d=d[:L];e=np.zeros(L)
for t,v in K:i=int(t*sr);m_=min(L-i,int(.22*sr));e[i:i+m_]=np.maximum(e[i:i+m_],min(1,v)*(1-np.arange(m_)/m_))
o*=(1-.38*e)[:,None];x=np.tanh((o+d)*1.25)*.8;sf.write('music.wav',x,sr);print(len(N),'notes',len(K),'kicks')
