"""Score for the sneeze: sneaky comedy -> giant's brass march -> suction build -> silence -> epic flight -> moon lounge"""
import mido,json,subprocess
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']]
def w(k,p,e=1,c=0):return [x for x in T['words'] if F[k]-.02<=x[1]<F[k+1] and x[0].lower().startswith(p)][c][e]
N=[];P={0:12,1:43,2:45,3:48,4:61,5:44,6:11,7:10,8:52,10:116,11:58,12:47,13:9,14:70,15:46}  # marimba cbass pizz strings brass tremolo vibes musicbox choir taiko tuba timp glock bassoon harp
VOL={0:98,1:100,2:102,3:98,4:100,5:88,6:86,7:92,8:96,9:88,10:118,11:98,12:108,13:82,14:92,15:92};PAN={0:46,1:64,2:38,3:50,4:78,5:56,6:84,7:72,8:64,9:64,10:64,11:80,12:58,13:88,14:44,15:34}
n=lambda t,c,p,v,l:N.append((t,c,p,v,l))
def ch(t,c,ps,v,l):[n(t,c,p,v,l) for p in ps]
def boom(t,v=118):n(t,10,40,v,.8);n(t,10,33,v,1);n(t,12,33,v,1.2);n(t,9,35,v,.3);n(t,9,49,min(120,v-8),1.5)
def sneak(t0,t1,b=.128,k=0,tr=0,v=92,drum=1):
    rt=[45,45,41,40];m=[69,None,72,None,76,75,72,None, 69,None,68,None,64,None,None,None, 65,None,69,None,72,71,69,None, 68,None,71,None,76,None,None,None];i=k;t=t0
    while t<t1-.05:
        r=rt[(i//8)%4]+tr;q=i%8
        if q in(0,3,6):n(t,2,r,v,.12);n(t,1,r-12+(12 if r<41 else 0),v-8,.15)
        if q in(2,6):ch(t,2,[r+15,r+19+(1 if (i//8)%4==3 else 0)],v-20,.1)
        x=m[i%32]
        if x:n(t,14,x-12+tr,v,.12);n(t,0,x+tr,v-4,.12);n(t,2,x+tr,v-22,.1)
        if drum:
            n(t,9,42,58 if q%2==0 else 34,.05)
            if q==0:n(t,9,36,96,.1)
            if q==4:n(t,9,39,80,.1);n(t,9,37,70,.1)
        i+=1;t+=b
def march(t0,t1,b=.165,k=0,v=104):
    ro=[38,38,34,36];m=[62,None,62,65,64,None,57,None, 62,None,65,69,67,None,64,None, 70,None,69,67,65,None,62,None, 64,None,67,64,61,None,57,None];i=k;t=t0
    while t<t1-.05:
        r=ro[(i//8)%4];q=i%8;c=[[0,7,12,15],[0,7,12,15],[0,7,12,16],[0,7,12,16]][(i//8)%4]
        if q%4==0:n(t,10,38,v+10,.3);n(t,11,r,v,b*2.4);n(t,1,r,v,b*2.4);n(t,12,r,v-10,.3);n(t,9,35,100,.1)
        if q%4==2:ch(t,4,[r+x+12 for x in c[1:]],v-22,b*.8);n(t,9,38,84,.1)
        if q%2==1:n(t,5 if 0 else 3,r+24,v-26,b*.5)
        x=m[i%32]
        if x:n(t,4,x-0,v,b*1.6);n(t,3,x+12,v-18,b*1.6)
        i+=1;t+=b
def riser(a,b,p,v0,v1,c=5,st=.055):
    t=a;i=0
    while t<b:u=(t-a)/(b-a);n(t,c,int(p+u*12),int(v0+(v1-v0)*u),.07);i+=1;t+=st
def lounge(t0,t1,b=.21,v=80):
    C=[[53,57,60,64],[52,55,59,62],[50,53,57,60],[43,53,57,59]];M=[(0,76),(1.5,72),(3,69),(4,74),(5.5,71),(7,67),(8,72),(9.5,69),(11,65),(12,69),(13.5,71)]
    i=0;t=t0
    while t<t1-.05:
        c=C[(i//4)%4]
        if i%4==0:n(t,1,c[0]-12,96,b*2)
        if i%4 in(1,3):ch(t,6,c,v-10,b*.8);n(t,9,42,40,.05)
        if i%4==2:n(t,1,c[0]-5,84,b*1.4);n(t,9,37,48,.05)
        i+=1;t+=b
    for d,p in M:
        if t0+d*b<t1-.1:n(t0+d*b,6,p+12,v+18,b*1.4);n(t0+d*b,13,p+12,v-16,b)

def sting(t,ps,v=104,l=.35):ch(t,4,ps,v,l);ch(t,3,[p+12 for p in ps],v-8,l);n(t,12,33,v,.4);n(t,10,38,v,.3)
def hero(t0,t1,b=.150,k=0,v=108,key=0):
    """boss fight: driving strings, taiko and brass"""
    pr=[(38,[0,3,7]),(34,[0,4,7]),(41,[0,4,7]),(36,[0,4,7])];m=[62,None,None,65,None,69,67,None, 65,None,None,62,None,None,70,69, 72,None,None,69,None,65,69,None, 67,None,64,None,67,None,None,None];i=k;t=t0
    while t<t1-.05:
        r,c=pr[(i//8)%4];r+=key;q=i%8;n(t,3,r+24+[c[0],c[1],c[2],12][q%4],92,b*.8);n(t,3,r+12,88,b*.7)
        if q%4==0:n(t,10,40,118,.3);n(t,9,35,110,.1);n(t,11,r,104,b*3);n(t,1,r-12 if r>40 else r,104,b*3)
        if q%4==2:n(t,9,38,104,.1)
        if q in(3,6,7):n(t,10,47,90,.2)
        if q==0:ch(t,4,[r+12+x for x in c],92,b*6);ch(t,8,[r+24+x for x in c],84,b*8)
        x=m[i%32]
        if x:n(t,4,x+key,v+8,b*1.8);n(t,3,x+12+key,v,b*1.8)
        n(t,9,42,60,.04);i+=1;t+=b
    return i
# hook: a low roar and a sneaky march
boom(0,118);ch(0,8,[45,52,57,60],96,1.6);sneak(.30,F[1]-.02,.128,k=0)
sneak(F[1],F[2]-.02,k=8);t=w(1,'bear')-.05;sting(t,[45,52,57,60],108)
sneak(F[2],F[3]-.02,k=16);t=w(2,'dragon')-.03;sting(t,[41,53,57,60],114,.6);[n(t+i*.05,15,57+[0,3,7,12,15,19,24][i],96,.4) for i in range(7)]
sneak(F[3],F[4]-.02,k=24)
i=0;t=F[4];tc=w(4,'chicken')-.10
while t<tc-.02:n(t,4,[50,50,57,62][i%4],96,.12);n(t,10,38,92,.2);i+=1;t+=.15
for d,x in((0,76),(.09,76),(.18,76),(.30,83)):n(tc+.06+d,14,x,108,.07);n(tc+.06+d,0,x,104,.08)
[n(F[5]+i*.2,2,x,84,.14) for i,x in enumerate((64,60,57,56,57))]
# Milo's theme (music box)
MT=[(0,69),(.42,72),(.84,76),(1.26,74),(1.68,72),(2.1,71)]
def milo_(t0,t1,v=84,low=1):
    for d,p in MT:
        if t0+d<t1-.15:n(t0+d,7,p,v,.7);n(t0+d,15,p-12,v-18,.6)
    if low:ch(t0,3,[45,52,57],58,t1-t0-.05)
milo_(F[6],F[8]-.05);n(F[8]+.05,2,57,84,.2);n(w(8,'fine')+.02,2,52,84,.2);n(w(8,'fine')+.02,7,81,70,.8)
ch(F[9],8,[45,52,57,60],84,F[11]-F[9]-.1);ch(F[9],14 if 0 else 3,[33,45,52],62,F[11]-F[9]-.1);[n(F[9]+i*.32,7,x,78,.8) for i,x in enumerate((81,79,76,72,76,74,72,71)) if F[9]+i*.32<F[11]-.2];n(F[9]+.02,13,93,90,1.2);n(F[9]+.62,13,93,74,1.2)
# bus from the moon
riser(F[11],F[12]-.05,52,60,104);riser(F[11]+.4,F[12]-.05,64,66,108);boom(F[12]+.32,118);[n(F[12]+.55+i*.10,2,x,92,.1) for i,x in enumerate((69,68,67,66))]
march(F[13],w(13,'shadows')-.12);t=w(13,'shadows')-.08;boom(t,127);ch(t,4,[38,50,57,60,66],122,.9);ch(t,8,[50,57,60,66],112,1.2);riser(t+.35,F[14]-.02,57,80,112)
# fight
k=hero(F[14],F[15]-.01);k=hero(F[15],F[16]-.01,k=k);tc=w(16,'chicken')-.05;hero(F[16],tc-.42,k=k);n(tc-.30,13,88,60,.5)
for d,x in((0,76),(.09,76),(.18,76),(.30,83)):n(tc+.05+d,14,x,108,.07);n(tc+.05+d,0,x,104,.08)
for q in(w(14,'first')-.02,w(15,'dragon')+.10):boom(q,122)
te=w(17,'ate')-.18;[n(F[17]+i*.07,3,64-i,96,.08) for i in range(max(1,int((te-F[17])/.07)))];riser(te,te+.62,45,80,120);riser(te,te+.62,57,70,116,c=4,st=.08);boom(te+.80,127);n(te+1.05,14,33,104,.3)
march(F[18],F[19]-.03,k=0)
# the question
ch(F[19],5,[33,45,46],66,F[21]-F[19]-.1);[n(F[19]+.1+i*.5,10,33,82,.3) for i in range(int((F[21]-F[19])/.5))];[n(F[20]+.2+i*.36,2,x,78,.14) for i,x in enumerate((57,60,63,62,57,56))]
n(F[21]+.05,7,69,74,1);n(w(21,'standing')-.03,7,72,78,1);n(w(21,'it',2)+.10,7,64,82,1.4);n(w(21,'it',2)+.10,10,33,96,1);n(w(21,'it',2)+.10,8,45,70,.6)
sneak(F[22],F[23]-.10,.14,k=0,drum=0)
n(F[23]+.05,7,69,74,1);n(w(23,'two')-.03,7,76,80,1);t=w(23,'afternoon',2);n(t+.12,13,93,96,1.4);n(t+.12,12,45,70,.5);n(t+.55,13,93,80,1.0)
# the night opens its eyes
to=w(24,'opened')-.10
ch(F[24],5,[33,45],54,to-F[24]-.05);boom(to,127);ch(to,8,[33,45,52,57,60,64],124,F[25]-to+.9);ch(to+.45,4,[33,45,52,57,60],118,F[25]-to-.45);ch(to+.45,3,[57,60,64,69,72],104,F[25]-to-.45);n(to+.45,12,33,127,1.5);n(to+.45,9,49,110,1.5)
n(F[25]+.1,2,57,60,.2);n(F[25]+.40,5,81,60,F[26]-F[25]-.45)
# he is picked up: giant hymn
for i,(r,c) in enumerate([(33,[0,7,12,15,19]),(29,[0,7,12,16,19])]):q=F[26]+i*(F[27]-F[26])/2;L=(F[27]-F[26])/2;ch(q,8,[r+12+x for x in c],120,L);ch(q,4,[r+12+x for x in c[:4]],112,L);n(q,11,r,112,L);n(q,1,r,112,L);boom(q,120)
[n(F[26]+d,4,p,122,l) for d,p,l in((0,69,.7),(.75,72,.3),(1.05,76,.9))]
ts=w(27,'shook')-.05;i=0;t=ts
while t<F[28]-.1:n(t,0,[69,72,76,81,84,81,76,72][i%8],100,.08);n(t,2,[57,60,64,69][i%4],92,.08);n(t,9,70,70,.04);i%2==0 and n(t,10,45,92,.15);i+=1;t+=.0925
for i in range(3):n(w(27,"everybody's")-.10+.22*i,13,[84,88,91][i],92,.5);n(w(27,"everybody's")-.10+.22*i,6,[72,76,79][i],96,.5)
# running away: silly gallop
def gallop(t0,t1,b=.098,v=100):
    i=0;t=t0
    while t<t1-.04:
        r=[45,45,40,40][(i//6)%4];q=i%3
        if q==0:n(t,2,r,v,.1);n(t,11,r-12,v-8,.12);n(t,9,36,90,.05)
        else:ch(t,2,[r+12,r+16,r+19],v-24,.07)
        m=[69,71,72,76,None,76, 74,76,74,72,None,71][i%12]
        if m:n(t,14,m,v,.09);n(t,0,m+12,v-8,.08)
        n(t,9,76 if i%2 else 77,60,.04);i+=1;t+=b
gallop(F[28],F[30]-.05)
milo_(F[30]+.1,F[31]-.05,72);n(F[31]+.05,7,69,80,.8);n(w(31,'asked')-.02,7,76,84,1.2);n(w(31,'asked',2)+.08,2,45,84,.2)
# bending down: the light grows
b0=w(32,'bent')-.05;ch(F[32],3,[45,52,57],60,b0-F[32]);ch(b0,5,[45,52,57,60,64],78,F[33]-b0);[n(b0+i*.09,15,x,78+i*2,.6) for i,x in enumerate((57,60,64,67,69,72,76,79,81,84)) if b0+i*.09<F[33]]
L=F[34]-F[33];ch(F[33],3,[43,50,55,59,62],86,L);ch(F[33],8,[55,59,62,67],80,L);[n(F[33]+i*.10,15,x,80+i*2,.6) for i,x in enumerate((55,59,62,67,71,74,79,83,86,91,95)) if F[33]+i*.10<F[34]-.25];riser(F[34]-.6,F[34]-.02,62,66,108);n(F[34]-.5,9,49,60,.5)
# SUN
S0=F[34];boom(S0,122);b=.27;TH=[(0,79,1.5),(1.5,83,.5),(2,86,2),(4,84,1),(5,83,1),(6,81,1),(7,83,1),(8,79,3)]
for i,(r,c) in enumerate([(43,[0,4,7,12]),(40,[0,3,7,12]),(36,[0,4,7,12]),(38,[0,4,7,12])]):
    q=S0+i*2*b;L=min(2*b,F[35]-q)
    if L<=.05:break
    ch(q,8,[r+12+x for x in c],120,L);ch(q,3,[r+12+x for x in c]+[r+28 if c[1]==4 else r+27],108,L);ch(q,4,[r+x for x in c],100,L);n(q,11,r,108,L);n(q,1,r,108,L);n(q,10,40,112,.4);n(q,9,49,90,1)
    for j in range(8):n(q+j*L/8,15,r+24+c[j%4],88,.4);n(q+j*L/8,6,r+24+c[(j+1)%4],72,.3)
for d,p,l in TH:
    q=S0+d*b
    if q<F[35]-.05:LL=min(l*b,F[35]-q);n(q,4,p-12,120,LL);n(q,3,p,120,LL);n(q,13,p+12,84,LL);n(q,6,p,92,LL)
[n(F[35]+.05+i*.24,2,x,86,.14) for i,x in enumerate((67,71,74,79,74,71)) if F[35]+.05+i*.24<F[36]-.1];ch(F[35],3,[43,50,59],62,F[36]-F[35]-.1)
t=F[36]+.13;n(t,2,57,92,.2);[n(t+i*.05,3,81-i*3,84,.06) for i in range(9)];n(t+.45,10,33,84,.8);n(w(36,'sorry')+.02,7,69,78,.8)
# Sunday: a lazy waltz with Milo's tune in major
def lazy(t0,t1,b=.235):
    C=[(43,[59,62,67]),(48,[60,64,67]),(50,[57,62,66]),(43,[59,62,67])];M=[(0,79),(2,83),(3,81),(5,78),(6,81),(8,86),(9,83)];i=0;t=t0
    while t<t1-.04:
        r,c=C[(i//3)%4]
        if i%3==0:n(t,1,r-12 if r>45 else r,92,b*2.4);n(t,2,r,84,.2)
        else:ch(t,2,c,70,.12);ch(t,6,c,54,b*.8)
        i+=1;t+=b
    for d,p in M:
        if t0+d*b<t1-.1:n(t0+d*b,7,p,96,1);n(t0+d*b,6,p,92,b*1.8);n(t0+d*b,3,p-12,60,b*1.8)
ts=w(38,'sunday');wk=ts-.05+.75
lazy(F[37],wk-.02);n(wk+.02,10,33,104,1.2);n(wk+.02,8,45,96,F[39]-wk);n(wk+.02,8,51,86,F[39]-wk);n(wk+.10,7,81,84,1);n(wk+.10,7,87,70,1)
m=mido.MidiFile(ticks_per_beat=960);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000));ev=[]
for c_,p in P.items():ev+=[(0,0,mido.Message('program_change',channel=c_,program=p))]
for c_ in VOL:ev+=[(0,0,mido.Message('control_change',channel=c_,control=7,value=VOL[c_])),(0,0,mido.Message('control_change',channel=c_,control=10,value=PAN[c_])),(0,0,mido.Message('control_change',channel=c_,control=91,value=62))]
for t,c_,p,v,l in N:
    k=int(max(0,t)*1920);ev.append((k+2,2,mido.Message('note_on',channel=c_,note=int(p),velocity=int(max(1,min(127,v))))));ev.append((int((max(0,t)+max(.03,l))*1920)+2,1,mido.Message('note_off',channel=c_,note=int(p))))
ev.sort(key=lambda e:(e[0],e[1]));k=0
for t,_,x in ev:x.time=t-k;k=t;tr.append(x)
m.save('score.mid');subprocess.run('fluidsynth -ni -g 0.42 -r 44100 -o synth.polyphony=512 -o synth.reverb.active=1 -o synth.reverb.room-size=0.70 -o synth.reverb.level=0.6 -o synth.reverb.damp=0.3 -F music.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 score.mid',shell=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);print(len(N),'notes')
