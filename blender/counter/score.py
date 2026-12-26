"""Score for the film: real instrument samples (FluidR3), written to the story's timing"""
import mido,json,subprocess
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];END=F[-1]
def w(k,p,e=1,c=0):return [x for x in T['words'] if F[k]-.02<=x[1]<F[k+1] and x[0].lower().startswith(p)][c][e]
N=[]  # (time, channel, note, velocity, length)
P={0:45,1:32,2:57,3:48,4:10,5:71,6:11,7:58,8:52,10:46,11:70,12:47,13:8,14:49,15:60}   # pizz, bass, trombone, strings, music box, clarinet, vibes, tuba, choir, drums, harp, bassoon, timpani, celesta, slow strings, horn
VOL={0:100,1:92,2:80,3:78,4:96,5:86,6:84,7:92,8:72,9:88,10:92,11:92,12:104,13:92,14:84,15:86}
PAN={0:44,1:64,2:84,3:52,4:70,5:40,6:80,7:90,8:64,9:64,10:36,11:78,12:66,13:76,14:58,15:46}
n=lambda t,c,p,v,l:N.append((t,c,p,v,l))
def chord(t,c,ps,v,l):[n(t,c,p,v,l) for p in ps]
# ---- A: sneaky waltz-march, the rule (0 -> baby)
def sneaky(t0,t1,bpm,root=43,mel=True,drum=False,vel=84):
    b=60/bpm;prog=[(0,[0,3,7]),(0,[0,3,7]),(-2,[0,4,7]),(-4,[0,4,7]),(-5,[0,3,7]),(-4,[0,4,7]),(-5,[0,4,7]),(-5,[0,4,10])];m=[[12,None,15,14,12,None,7,None],[8,None,12,11,8,None,7,None],[10,None,14,12,10,None,5,None],[8,7,8,12,15,None,14,None],[7,None,10,9,7,None,3,None],[8,None,12,None,15,14,12,8],[11,None,14,None,17,None,14,11],[7,8,11,14,19,None,None,None]]
    i=0;t=t0
    while t<t1-.05:
        bar=(i//8)%8;q=i%8;r,ch=prog[bar]
        if q%4==0:n(t,1,root+r-12+(0 if q==0 else 7 if r>-5 else 5),vel+8,b*.45);n(t,11,root+r,vel-14,b*.35)
        if q%2==0 and q%4==2:chord(t,0,[root+24+r+x for x in ch],vel-12,.25)
        if mel and m[bar][q] is not None:n(t,5 if bar<4 else 0,root+24+m[bar][q]+(0),vel,b*.42);n(t,13,root+36+m[bar][q],vel-26,b*.4)
        if drum:
            if q%4==0:n(t,9,36,96,.1)
            if q%4==2:n(t,9,38,78,.1)
            n(t,9,42,58 if q%2 else 70,.05)
        i+=1;t+=b/2
    return
sneaky(0,F[1],152,43)
n(0,12,31,70,.8);n(0,13,79,70,.4)
# Counter comes: low brass steps, choir
for k,x in enumerate([F[1]+.02+i*.526 for i in range(6)]):
    if x<F[2]:n(x,7,31 if k%2==0 else 30,108,.4);n(x,12,31 if k%2==0 else 30,112,.5);n(x,2,43 if k%2==0 else 42,92,.35)
chord(F[1],8,[55,58,62],70,F[2]-F[1]);chord(F[1]+1.4,8,[56,60,63],82,F[3]-F[1]-1.7)
t=w(2,'takes');chord(t,3,[67,68,73,74],96,.5);n(t,12,36,118,.6);chord(t+.12,0,[79],90,.1);[n(t+.15+i*.045,10,60+i*4,86,.3) for i in range(8)]
# baby: music box, then the drop
t=F[3];mb=[72,76,79,84,83,79,76,74]
for i,p in enumerate(mb):n(t+i*.17,4,p,92,.4)
chord(t,14,[60,64,67],54,1.5);t=w(3,'baby')+.18;chord(t,3,[59,60,65,66],108,.55);n(t,12,29,110,.7);n(t,7,29,100,.6)
# ---- B: panic galop
def galop(t0,t1,bpm=178,root=45,vel=96):
    b=60/bpm;i=0;t=t0;pr=[0,0,5,7,0,-2,-4,7];sc=[0,2,3,5,7,8,11,12]
    while t<t1-.04:
        bar=(i//4)%8;q=i%4;r=pr[bar]
        if q%2==0:n(t,1,root-12+r+(0 if q==0 else 7),vel,b*.4);n(t,7,root-12+r,vel-18,b*.3);n(t,9,36,104,.1)
        else:chord(t,3,[root+12+r,root+15+r if r in(0,5) else root+16+r,root+19+r],vel-22,b*.25);n(t,9,38,92,.1);n(t,9,42,70,.05)
        run=[7,8,11,12,14,12,11,8] if bar%2==0 else [15,14,12,11,8,7,5,3]
        for z in(0,1):n(t+z*b/2,13 if bar%4>1 else 5,root+24+run[(q*2+z)%8]+(r if r in(5,) else 0),vel-8,b*.3);n(t+z*b/2,0,root+24+run[(q*2+z)%8],vel-20,.1)
        i+=1;t+=b
n(F[4],15,57,112,.3);n(F[4]+.16,15,57,104,.15);n(F[4]+.3,15,64,116,.5);n(F[4],2,45,108,.7)
galop(F[5],w(7,"i'm")-.12)
t=w(7,"i'm");n(t+.02,0,72,90,.1);t=w(7,'cheese');n(t,13,84,96,.2);n(t+.10,13,88,92,.3);n(t+.42,11,43,104,.18);n(t+.60,11,38,108,.35)
# vote: pompous march, then everyone points
b=.30;t=F[8]
for i in range(6):
    if t+i*b<F[9]:n(t+i*b,7,[36,43][i%2],96,.2);chord(t+i*b+b/2,15,[60,64,67],70,.12);n(t+i*b,9,38,60,.05)
for i,p in enumerate([67,67,72,76]):n(t+[0,.22,.3,.6][i],15,p,92,.25)
t=w(9,'pointed');chord(t,3,[50,56,59,65],118,.35);n(t,12,38,120,.6);chord(t,15,[62,68],110,.3)
# baby theme, soft
TH=[(0,76),(.42,79),(.63,84),(1.05,83),(1.26,79),(1.47,81),(1.9,79)]
t=w(9,'my')-.05;chord(t,14,[57,60,64],60,2.0);
for d,p in TH:n(F[10]+d,4,p,96,.6);n(F[10]+d,6,p-12,54,.5)
chord(F[10],14,[53,57,60,64],62,1.25);chord(F[10]+1.25,14,[55,59,62],62,1.1)
# backpack: heist
sneaky(F[11],F[12],168,45,vel=90,drum=True)
def chase(t0,t1,root=45,bpm=184,v=104):
    b=60/bpm/2;i=0;t=t0
    while t<t1-.03:
        q=i%8;n(t,3,root+12+[0,0,3,0,5,0,3,2][q],v-10,b*.8);n(t,1,root-12,v-6,b*.7)
        if q%4==0:n(t,9,36,116,.1);n(t,12,root-12,96,.2)
        if q%4==2:n(t,9,38,104,.1)
        n(t,9,42,74,.05);i+=1;t+=b
    chord(t0,15,[57,64],100,.5);chord(t0+.65,15,[60,67],108,.55)
chase(F[12],F[13]-.03)
# midnight: bell, silence, boom
t=F[13];n(t,14,0+31,60,1.9);P[4]=10
for x in(t+.02,):chord(x,8,[43,50],70,1.9)
t=w(13,'ground')+.10;n(t,12,29,127,1.2);n(t,7,29,116,.8);n(t,2,41,110,.7);n(t+.55,12,29,90,.6)
# counting: a note for each finger tap
for k,x in((14,'one'),(14,'two'),(14,'three')):
    t=w(k,x);j=('one','two','three').index(x);n(t,0,62+j*2,112,.1);n(t,7,38+j*2,104,.2);n(t,12,38+j*2,96,.2)
i=0;t=F[15]
while t<w(15,'fridge')+.1:
    n(t,11,[45,52,44,51][i%4],92,.14);n(t+.14,0,[69,72,68,71][i%4],78,.1);i+=1;t+=.29
for k in('baker','brother','fridge'):n(w(15,k)+.05,13,81+('baker','brother','fridge').index(k)*2,104,.2)
t=w(15,'cheese');n(t,13,84,100,.2);n(t+.1,13,88,96,.3);n(t+.38,11,43,104,.2)
# tower: heartbeat, tremolo
chord(F[16],3,[62,63],48,F[17]-F[16]);i=0;t=F[16]
while t<F[17]:n(t,12,33,82,.12);n(t+.16,12,33,62,.12);t+=.52
for k,x in((17,'ninety-eight'),(17,'ninety-nine'),(17,'one')):
    j=('ninety-eight','ninety-nine','one').index(x);t=w(k,x);n(t,7,40+j,96,.25);n(t,0,64+j,100,.12)
chord(w(17,'hundred'),14,[52,59,64,67],72,1.0);n(w(17,'hundred'),6,88,80,.8)
chord(F[18],14,[53,57,60,64],66,1.5);[n(F[18]+.1+i*.11,10,p,74,.6) for i,p in enumerate([60,65,69,72,76])]
# sneeze: everything stops. eye.
t=F[20]+.0;chord(t,8,[46,52,53],96,F[21]-t);n(t,12,28,112,1.0);n(t,7,28,108,.9);chord(w(20,'one'),2,[40,46],112,.6);n(w(20,'one'),12,28,124,.8)
# plea and the hand: strings
chord(F[21],14,[57,60,64],70,1.2);chord(F[21]+1.2,14,[56,59,62,64],74,1.25);n(F[21]+.1,3,76,66,1.0);n(F[21]+1.2,3,74,68,1.1)
chord(F[22],3,[50,57,62],76,.9);chord(F[22]+.85,3,[52,58,64],88,.95);n(F[22],12,38,70,1.6);n(F[22],8,62,70,1.7)
# the finger: silence, then the theme for real
g=w(23,'grabbed')+.12;th=[(0,76),(.5,79),(.75,84),(1.25,83),(1.5,79),(1.75,81),(2.25,79),(2.75,76),(3.0,79),(3.25,88),(3.9,86),(4.4,84),(4.9,83),(5.4,79),(5.9,81),(6.4,84),(6.9,83),(7.5,79),(8.1,76),(8.6,79),(8.85,84),(9.4,86)]
e=F[26]+1.9
for d,p in th:
    if g+d<e:n(g+d,4,p,100,.8);n(g+d,3 if d>2.4 else 6,p-12,62 if d>2.4 else 60,.6)
hp=[[53,57,60,64],[55,59,62,67],[52,55,59,64],[57,60,64,69],[53,57,60,65],[55,59,62,65],[48,55,60,64]]
i=0;t=g
while t<e+.2:
    c=hp[i%7];chord(t,14,c,66+min(18,i*4),1.42);n(t,1,c[0]-12,70,1.3);[n(t+j*.17,10,c[j%4]+12,60,.5) for j in range(8)];i+=1;t+=1.4
# the sign, one hundred and two: up and away
def joy(t0,t1,bpm=150,v=104):
    b=60/bpm;pr=[[48,52,55],[53,57,60],[55,59,62],[48,52,55]];mel=[79,84,88,86,84,86,88,91,89,88,86,83,84,None,84,None];i=0;t=t0
    while t<t1-.05:
        c=pr[(i//4)%4];q=i%4
        if q%2==0:n(t,1,c[0]-12,v-6,b*.5);n(t,7,c[0]-12,v-20,b*.3);n(t,9,36,108,.1)
        else:chord(t,15,[x+12 for x in c],v-30,b*.25);n(t,9,38,96,.1)
        chord(t,0,[x+12 for x in c],v-24,.15);n(t,9,42,70,.05);n(t+b/2,9,42,58,.05)
        p=mel[i%16]
        if p:n(t,13,p,v,b*.7);n(t,3,p-12,v-22,b*.8);n(t,6,p,v-30,b*.5)
        i+=1;t+=b
t=F[27];[n(t+i*.13,0,p,92+i,.1) for i,p in enumerate([55,59,62,65,67,71,74,77,79,83,86,89]) if t+i*.13<w(27,'fixed')+.1]
t=w(27,'fixed')+.12;chord(t,3,[60,64,67,72],110,.4);n(t,9,49,104,1);n(t,12,36,110,.5)
joy(F[28],F[30]-.15)
t=F[30];n(t,11,43,96,.2);n(t+.25,11,47,92,.2);n(t+.5,0,67,88,.1);n(t+.75,0,71,88,.1)
t=END-.42;n(t,12,31,118,.4);n(t+.02,11,31,110,.3);n(t+.02,0,55,104,.2)
# write
m=mido.MidiFile(ticks_per_beat=960);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000));ev=[]
for c,p in P.items():
    ev+=[(0,0,mido.Message('program_change',channel=c,program=p)),(0,0,mido.Message('control_change',channel=c,control=7,value=VOL[c])),(0,0,mido.Message('control_change',channel=c,control=10,value=PAN[c])),(0,0,mido.Message('control_change',channel=c,control=91,value=55))]
for t,c,p,v,l in N:
    k=int(max(0,t)*1920);ev.append((k+2,2,mido.Message('note_on',channel=c,note=int(p),velocity=int(min(127,v)))));ev.append((int((max(0,t)+l)*1920)+2,1,mido.Message('note_off',channel=c,note=int(p))))
ev.sort(key=lambda e:(e[0],e[1]));k=0
for t,_,x in ev:x.time=t-k;k=t;tr.append(x)
m.save('score.mid');subprocess.run('fluidsynth -ni -g 0.55 -r 44100 -o synth.reverb.active=1 -o synth.reverb.room-size=0.62 -o synth.reverb.level=0.55 -o synth.reverb.damp=0.3 -F music.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 score.mid',shell=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
print(len(N),'notes')
