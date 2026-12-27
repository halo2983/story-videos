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
# ---- intro
n(0,12,45,100,.5);n(0,9,49,70,1);sneak(0,F[1])
sneak(F[1],F[2]-.02,k=16);[n(F[2]-.5+i*.07,5,64+i,70+i*6,.09) for i in range(7)]
boom(F[2]);ch(F[2],4,[57,61,64,67],110,.5);[n(F[2]+.35+i*.12,2,x,88,.1) for i,x in enumerate((76,73,69,64,61,57))]
sneak(F[3],F[4]-.02,k=0,tr=2);[n(F[4]-.5+i*.07,5,66+i,70+i*6,.09) for i in range(7)]
boom(F[4],96);t=w(4,'mayor')-.06;[n(F[4]+.35+i*.2,14,x,92,.2) for i,x in enumerate((62,59))];ch(t,2,[47,54,59,62],108,.2);n(t,11,35,96,.5)
# ---- Milo
ch(F[5],8,[45,52,57,60],92,F[7]-F[5]-.35);ch(F[5],3,[33,45,52],78,F[7]-F[5]-.35);n(F[5],10,36,100,1);[n(F[5]+i*.09,15,x,92,.7) for i,x in enumerate((57,60,64,69,72,76))];t=w(6,'nine')-.03;n(t,10,36,96,1);ch(t,4,[57,60,64],84,.9);n(F[7]-.42,13,93,84,.8)
sneak(F[7],F[8]-.02,.118,k=0);T_=[w(8,'no')-.03,w(8,'no',c=1)-.03,w(8,'no',c=2)-.03]
for i,t in enumerate(T_):ch(t,2,[45+i*2,57+i*2,60+i*2,64+i*2],108,.15);n(t,12,33+i*2,96,.2);n(t,9,39,96,.1);ch(t,4,[57+i*2,60+i*2,64+i*2],84,.14)
[n(T_[2]+.25+i*.16,14,x,86,.12) for i,x in enumerate((64,60,57,52))]
# ---- giant
boom(F[9],124);march(F[9],F[12]-.03);ch(F[9],8,[50,57,62,65],100,F[10]-F[9]);n(F[9],4,38,112,1.2)
[n(F[12]+i*.13,2,x,92,.1) for i,x in enumerate((69,68,67,66,65,64))];t=w(12,'step')-.05;ch(t,2,[45,57,60],108,.12);n(t+.32,9,37,110,.1);n(t+.32,2,33,108,.2)
n(F[13]+.05,14,45,88,.35);n(F[13]+.45,14,44,80,.3)
march(F[14],w(14,'baby')-.08,k=8);t=w(14,'baby')-.05;[ch(t+i*.13,4,[62+i%2*3,65+i%2*2],104,.1) for i in range(5)];boom(t,100)
[n(F[15]+d,2,x,78,.15) for d,x in((.1,57),(.45,64),(.8,60),(1.15,64),(1.5,56),(1.8,64))];[n(F[15]+.2+i*.5,13,88+i,50,.4) for i in range(3)]
[n(F[16]+i*.26,3,x,88,.3) for i,x in enumerate((69,72,76,74,72,71,69,68))];ch(F[16],5,[45,52,57],60,F[17]-F[16]);[n(F[16]+i*.26,7,x+12,64,.3) for i,x in enumerate((69,72,76,74,72,71,69,68))]
t=F[17];i=0
while t<F[18]-.05:n(t,9,38,60+(i%4==0)*44,.06);(i%4==0) and (ch(t,2,[45,52,57],96,.1),n(t,12,45,84,.1));i+=1;t+=.083
sneak(F[18],F[19]-.02,.128,k=8)
# ---- the build: everything gets sucked in
def riser(a,b,p,v0,v1,c=5,st=.055):
    t=a;i=0
    while t<b:u=(t-a)/(b-a);n(t,c,int(p+u*12),int(v0+(v1-v0)*u),.07);i+=1;t+=st
riser(F[19]+.18,F[20],64,60,104);riser(F[19]+.18,F[20],52,50,96)
b=.11;t=F[20];i=0;OS=[45,45,46,48,50,52,53,56]
while t<F[25]-.12:
    s=next(j for j in range(20,25) if t<F[j+1]);u=(t-F[20])/(F[25]-F[20]);r=[33,34,36,38,40][s-20];v=int(78+44*u)
    n(t,3,[r+24,r+31,r+36,r+31,r+39,r+36,r+31,r+36][i%8],v,b*.9);n(t,3,r+12+(12 if i%2 else 0),v-6,b*.9)
    if i%4==0:n(t,10,40,v+4,.3);n(t,1,r,v,b*3.6);n(t,11,r,v-4,b*3.4);n(t,9,35,v,.1)
    if i%4==2:n(t,9,38,v-20,.1);n(t,10,45,v-14,.2)
    if i%8==0:ch(t,8,[r+24,r+31,r+36,r+39],v-4,b*8);ch(t,4,[r+24,r+31,r+36],v-10,b*7)
    n(t,9,42,int(40+50*u),.04);i+=1;t+=b
riser(F[23],F[25]-.12,69,80,122);riser(F[23],F[25]-.12,76,70,118);riser(F[23],F[25]-.12,60,90,122,c=4,st=.11)
for j in(20,21,22,23,24):boom(F[j],94+j)
n(F[25]+.12,13,86,60,.8);n(w(25,'alarm')+.25,2,57,84,.2);n(w(25,'alarm')+.40,2,45,84,.2)
march(F[26],F[27]-.03,k=0)
[n(F[27]+i*.24,2,x,84,.12) for i,x in enumerate((57,60,63,66,69,68,66,72))];ch(F[27],5,[45,51],52,F[28]-F[27])
ch(F[28],5,[33,45,46],64,F[30]-F[28]-.3);[n(F[28]+.05+i*.42,10,33,int(70+5*i),.2) or n(F[28]+.20+i*.42,10,33,int(56+5*i),.2) for i in range(int((F[30]-F[28]-.5)/.42))];n(F[29],5,88,46,F[30]-F[29]-.3)
# ---- ACHOO: nothing... then everything
tb=w(30,'achoo',2)-.02;t0=tb;boom(t0,127);boom(t0+.02,127);ch(t0,8,[50,57,62,66,69],122,F[31]-t0);ch(t0,4,[38,50,57,62,66],124,F[31]-t0);ch(t0,3,[62,66,69,74],118,F[31]-t0)
b=.128;t=F[31];i=0;pr=[(38,[0,4,7]),(45,[0,4,7]),(43,[0,4,7]),(45,[0,4,7]),(47,[0,3,7]),(43,[0,4,7])];TH=[(0,74,3),(3,78,1),(4,81,4),(8,83,2),(10,81,2),(12,78,4),(16,79,3),(19,81,1),(20,83,2),(22,86,2),(24,85,4),(28,81,4),(32,86,3),(35,85,1),(36,83,2),(38,81,2),(40,83,2),(42,85,2),(44,86,8)]
end=w(35,'moon')-.08
while t<end-.06:
    r,c=pr[(i//8)%6];q=i%8;v=112;n(t,3,r+24+[c[0],c[1],c[2],12,c[2],c[1],c[2],12][q],90,b)
    if q%4==0:n(t,10,40,118,.3);n(t,9,35,112,.1);n(t,1,r if r<43 else r-12,112,b*3.6);n(t,11,r,104,b*3.4)
    if q%4==2:n(t,9,38,108,.1);n(t,9,39,80,.1)
    if q in(3,7):n(t,10,47,92,.2)
    n(t,9,42,66,.04)
    if q==0:ch(t,8,[r+24+x for x in c],108,b*8);ch(t,4,[r+12+x for x in c],96,b*7.4);n(t,9,49,92,1)
    i+=1;t+=b
for d,p,l in TH:
    q=F[31]+d*b
    if q<end-.08:L=min(l*b*.96,end-q);n(q,4,p-12,122,L);n(q,3,p,116,L);n(q,3,p+12,92,L);n(q,13,p+12,72,L)
boom(end,120);ch(end,4,[38,45,50],116,.4)
# ---- moon lounge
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
lounge(F[36],F[38]-.03)
# ---- home
[n(F[38]+i*.21,7,x,92,.5) or n(F[38]+i*.21,15,x-12,80,.5) for i,x in enumerate((74,78,81,86,85,81,83,81,78,74)) if F[38]+i*.21<F[40]-.1];ch(F[38],3,[50,57,62,66],70,F[40]-F[38]-.1)
n(F[40]+.1,2,57,84,.2);n(F[40]+.45,2,54,84,.2);t=w(40,'nostril',2)+.10;boom(t,112);ch(t,4,[45,51,57,60],112,F[41]-t);ch(t,5,[69,75],96,F[41]-t)
riser(F[41],F[42]-.06,64,96,124);riser(F[41],F[42]-.06,52,96,124,c=4,st=.09);riser(F[41],F[42]-.06,76,90,122);[n(F[41]+i*.11,10,40,int(96+i*2.6),.2) for i in range(int((F[42]-F[41]-.08)/.11))]
m=mido.MidiFile(ticks_per_beat=960);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000));ev=[]
for c_,p in P.items():ev+=[(0,0,mido.Message('program_change',channel=c_,program=p))]
for c_ in VOL:ev+=[(0,0,mido.Message('control_change',channel=c_,control=7,value=VOL[c_])),(0,0,mido.Message('control_change',channel=c_,control=10,value=PAN[c_])),(0,0,mido.Message('control_change',channel=c_,control=91,value=62))]
for t,c_,p,v,l in N:
    k=int(max(0,t)*1920);ev.append((k+2,2,mido.Message('note_on',channel=c_,note=int(p),velocity=int(max(1,min(127,v))))));ev.append((int((max(0,t)+max(.03,l))*1920)+2,1,mido.Message('note_off',channel=c_,note=int(p))))
ev.sort(key=lambda e:(e[0],e[1]));k=0
for t,_,x in ev:x.time=t-k;k=t;tr.append(x)
m.save('score.mid');subprocess.run('fluidsynth -ni -g 0.42 -r 44100 -o synth.polyphony=512 -o synth.reverb.active=1 -o synth.reverb.room-size=0.70 -o synth.reverb.level=0.6 -o synth.reverb.damp=0.3 -F music.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 score.mid',shell=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);print(len(N),'notes')
