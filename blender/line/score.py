"""Original score for episode 3: 85 BPM half-time, D minor. Orchestra (FluidSynth) + drums and bass made here."""
import mido,json,subprocess,numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];sr=44100;S=60/170/2;BAR=16*S
def w(k,p,e=1,c=0):return [x for x in T['words'] if F[k]-.02<=x[1]<F[k+1] and x[0].lower().startswith(p)][c][e]
N=[];P={0:45,1:48,2:52,3:61,4:91,5:10,6:58,7:0,8:11,10:116,11:43,12:47,13:14,14:49}   # pizz strings choir brass pad musicbox tuba piano vibes | taiko cbass timp bells slowstr
VOL={0:104,1:100,2:112,3:104,4:84,5:104,6:100,7:96,8:90,9:80,10:120,11:104,12:112,13:92,14:100};PAN={0:40,1:52,2:64,3:78,4:64,5:84,6:60,7:50,8:80,9:64,10:64,11:64,12:58,13:88,14:72}
n=lambda t,c,p,v,l:N.append((t,c,p,v,l))
def ch(t,c,ps,v,l):[n(t,c,p,v,l) for p in ps]
CH=[(38,[62,65,69]),(34,[58,62,65]),(43,[58,62,67]),(33,[57,61,64]), (38,[62,65,69]),(41,[60,65,69]),(43,[62,67,70]),(33,[57,61,67])]
OST=[0,7,12,7,15,12,7,12, 0,7,12,7,14,12,7,3]                                             # shape of the ostinato
MEL=[(0,74,3),(3,77,1),(4,76,2),(6,69,4),(10,72,2),(12,74,4), (16,70,3),(19,74,1),(20,77,4),(24,76,2),(26,74,2),(28,70,4), (32,79,3),(35,77,1),(36,74,2),(38,70,4),(42,74,2),(44,77,4), (48,76,6),(54,73,2),(56,69,8),
 (64,81,3),(67,77,1),(68,74,4),(72,77,2),(74,79,2),(76,81,4), (80,84,3),(83,81,1),(84,77,4),(88,79,2),(90,77,2),(92,72,4), (96,82,3),(99,79,1),(100,74,4),(104,79,2),(106,82,2),(108,86,4), (112,85,6),(118,81,2),(120,76,8)]
K=[];SN=[];HH=[];SB=[]                                                                       # own drums: kick, clap, hat, sub bass
def sec(a,b,lv,mel=(),org=None,drums=1,tr=0,maj=0,ost=1):
    """play the song between a and b; org = time where bar 1 starts"""
    org=a if org is None else org;i0=int(np.ceil((a-org)/S-1e-6));i=i0
    while org+i*S<b-.04:
        t=org+i*S;bar=(i//16)%8;q=i%16;r,c=CH[bar];L=min(16*S,b-t)
        if maj:r,c=[(38,[62,66,69]),(43,[59,62,67]),(35,[59,62,66]),(45,[57,61,64])][bar%4]
        if q==0 or i==i0:
            L=min((16-q)*S,b-t);ch(t,4,[x+tr for x in c],62+8*lv,L);ch(t,14,[c[0]-12+tr,c[1]+tr],50+12*lv,L)
            if lv>=2:ch(t,2,[x+tr for x in c]+[c[0]-12+tr],68+14*lv,L)
            if lv>=3:ch(t,3,[c[0]-12+tr,c[2]-12+tr,r+tr],104,L*.9);n(t,6,r+tr,108,L*.9);n(t,12,r+tr,112,.6);n(t,9,49,84,1)
            n(t,11,r+tr,84+8*lv,L*.9)
        rt=r+12 if r<41 else r
        o=OST[q];o=o if not(maj and o==15) else 16
        if ost:n(t,0 if lv<3 else 1,rt+12+o+tr,74+9*lv+(12 if q%4==0 else 0),S*.9)
        if ost and lv>=2:n(t,1,rt+o+tr,66+10*lv+(14 if q%4==0 else 0),S*.8)
        if drums:
            if q in(0,6,10) :K.append((t,1.0 if q==0 else .75));SB.append((t,r+tr,S*(5 if q==0 else 3.5),.9))
            if q in(4,12):SN.append((t,.9))
            if q%2==0 or (lv>=2 and q in(7,15)):HH.append((t,.5 if q%4 else .8))
            if lv>=3 and q in(0,3,6,8,11,14):n(t,10,40 if q%8==0 else 45,104,.3)
        i+=1
    for d,p,l in MEL:
        for rep in(0,128):
            t=org+(d+rep)*S
            if a-.02<=t<b-.08:
                p_=p if not maj else {77:78,72:73,70:71}.get(p,p)
                for c_,o,v in mel:n(t,c_,p_+o+tr,v,min(l*S,b-t))
def boom(t,v=1.0):K.append((t,1.5*v));SB.append((t,26,2.2,1.5*v));n(t,10,36,127,1);n(t,12,33,120,1.2);n(t,9,49,int(110*v),2)
def riser(a,b,ps,v0,v1,c=1,st=.0588):
    t=a
    while t<b:u=(t-a)/(b-a);[n(t,c,int(p+u*12),int(v0+(v1-v0)*u),.06) for p in ps];t+=st
def roll(a,b,v0,v1):
    t=a
    while t<b:u=(t-a)/(b-a);n(t,10,43,int(v0+(v1-v0)*u),.1);t+=.15-.085*u
O=0.0
boom(0);sec(0,F[1]-.02,3,[(3,-12,112),(2,0,96)],O)
sec(F[1],F[6]-.02,1,[(5,12,96),(8,0,72)],O);sec(F[6],w(14,'wiped')-.02 if 0 else F[14]+.30,2,[(1,0,92),(5,12,84)],O)
boom(F[6],.8)
# he wipes it away: everything stops
n(F[14]+.32,14,38,70,F[15]-F[14]-.2);boom(F[15]-.03,.7)
n(F[15]+.1,14,81,46,F[17]-F[15]-.15);n(F[15]+.1,14,82,30,F[17]-F[15]-.15)
for t in(F[15]+.5,F[15]+.72,F[16]+.35,F[16]+.57):K.append((t,.55))
ch(F[17],2,[38,45,50],80,F[19]-F[17]);riser(F[17],F[19]-.05,[50,57],48,118);roll(F[17]+.3,F[19]-.05,50,120)
# it stands up
O=F[19];boom(O);sec(O,w(22,'opened')-.75,3,[(3,-12,118),(2,0,112),(14,0,100)],O)
to=w(22,'opened')-.15;n(to-.70,14,38,50,.6);boom(to,1.25);ch(to,2,[38,45,50,53,57,61],127,F[23]-to+.2);ch(to,3,[38,45,50,53,61],118,1.6);ch(to,6,[26,38],118,1.4)
ch(F[23],14,[38,45,53],58,F[27]-F[23]);ch(F[23],4,[50,57,65],70,F[27]-F[23]);sec(F[23]+.02,F[26],1,[],O,drums=0)
for t in np.arange(F[23]+.2,F[27]-.2,.72):K.append((t,.6));K.append((t+.20,.4))
td=w(27,'color')-.10;riser(F[26],td-.12,[62,69],50,112)
O=td;boom(td,1.1);sec(td,F[30]+.75,3,[(3,-12,118),(2,0,108),(13,0,72)],O);k_=F[30]+.75;roll(F[30],k_,70,124);boom(F[30]+1.35,1.3)
ch(F[30]+1.35,2,[38,50,57,62],96,F[31]-F[30]-1.4)
# sunshine
O=F[31];sec(O,F[35]-.02,1,[(5,12,100),(8,0,86)],O,maj=1);n(w(32,'admiral')-.02,6,38,104,.25);n(w(32,'admiral')+.22,6,33,104,.4)
# the truth
O=F[35];sec(O,F[37]-.02,1,[(5,12,92),(7,0,70)],O,drums=0,ost=0);roll(F[36]+.4,F[37],40,90)
O=F[37];boom(O,.9);sec(O,F[38]-.02,3,[(3,-12,108),(2,0,112),(14,0,104)],O)
t=F[38];ch(t,2,[50,57,62,66,69],96,F[39]-t);ch(t,14,[38,50,57,66,74],96,F[39]-t);n(t,11,26+12,96,F[39]-t);K.append((t,1));SB.append((t,38,1.6,1));[n(t+i*.13,5,x,96-3*i,1.2) for i,x in enumerate((74,78,81,86,90,93))];n(t+.95,13,86,80,1.5)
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
