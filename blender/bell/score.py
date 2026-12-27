"""Score: written to the story's timing with real instrument samples"""
import mido,json,subprocess
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];END=F[-1]
def w(k,p,e=1,c=0):return [x for x in T['words'] if F[k]-.02<=x[1]<F[k+1] and x[0].lower().startswith(p)][c][e]
N=[];P={0:12,1:32,2:45,3:48,4:0,5:78,6:11,7:10,8:52,10:46,11:42,12:47,13:9,14:49}  # marimba bass pizz strings piano flute vibes musicbox choir harp cello timp glock slowstr
VOL={0:104,1:94,2:96,3:80,4:112,5:74,6:80,7:92,8:66,9:84,10:92,11:96,12:96,13:80,14:84};PAN={0:50,1:64,2:40,3:52,4:64,5:80,6:84,7:72,8:64,9:64,10:36,11:76,12:64,13:88,14:58}
n=lambda t,c,p,v,l:N.append((t,c,p,v,l))
def chord(t,c,ps,v,l):[n(t,c,p,v,l) for p in ps]
def bounce(t0,t1,bpm=132,v=92,drum=True,mel=True,k=0):
    b=60/bpm/2;pr=[(0,[0,4,7]),(9,[0,3,7]),(5,[0,4,7]),(7,[0,4,7])];m=[79,None,76,79,84,None,83,79, 81,None,76,81,84,None,88,None, 86,84,81,None,77,None,81,84, 83,None,79,83,86,None,91,None];i=k;t=t0
    while t<t1-.04:
        r,c=pr[(i//8)%4];q=i%8;rt=36+r-(12 if r>7 else 0)
        if q in(0,3,6):n(t,1,rt,v+4,b*.9)
        if q in(2,6):chord(t,2,[rt+24+x for x in c],v-14,.15)
        if q in(4,):chord(t,0,[rt+24+x for x in c],v-18,.15)
        if mel and m[i%32]:n(t,0,m[i%32],v,b);n(t,13,m[i%32]+12,v-34,b);n(t,5,m[i%32],v-34,b*.8)
        if drum:
            if q in(0,5):n(t,9,36,102,.1)
            if q==4:n(t,9,39,84,.1);n(t,9,38,60,.1)
            n(t,9,42,62 if q%2==0 else 40,.05)
            if q%2==1:n(t,9,70,44,.05)
        i+=1;t+=b
    return i

# grandpa's walking song: the same tune, silly at first, then slow, then silly again
SONG=[(0,67,1),(1,67,.5),(1.5,69,.5),(2,71,1),(3,74,1),(4,76,1.5),(5.5,74,.5),(6,71,2),(8,69,1),(9,69,.5),(9.5,71,.5),(10,72,1),(11,69,1),(12,67,3)]
CH=[(43,[55,59,62]),(40,[55,59,64]),(45,[57,60,64]),(38,[54,57,62])]
def song(t0,t1,b,ins,v=84,bass=1,drum=0,tr=0,det=0,harm=60,strs=0,loop=1):
    for r in range(loop):
        T0=t0+r*16*b
        for d,p,l in SONG:
            q=T0+d*b
            if q<t1-.05:
                for k_ in ins:n(q,k_,p+tr+(12 if k_ in(5,13) else 0),v,min(l*b*.92,t1-q))
        for i in range(16):
            q=T0+i*b
            if q>=t1-.05:break
            r_,c=CH[(i//4)%4]
            if bass and i%2==0:n(q,1,r_+tr-(0 if i%4==0 else 5),v-4,b*.8)
            if harm and i%2==1:chord(q,2 if drum else 4,[x+tr for x in c],harm,b*.6)
            if strs and i%4==0:chord(q,14,[x+tr for x in c],strs,min(4*b,t1-q));n(q,11,r_+tr,strs+6,min(4*b,t1-q))
            if drum:
                n(q,9,36 if i%2==0 else 38,92 if i%2==0 else 62,.1);n(q+b/2,9,70,44,.05)
def gong(t,v=100):n(t,13,96,v,.8);n(t,6,84,v-8,.9);n(t,12,43,v-20,.3)
R=w(0,'rings')-.02;bounce(0,R-.05);gong(R);bounce(R+.62,F[1]-.02,mel=False)
def scene(a,t0,b=None):
    bounce(F[a],t0-.04,k=(a*8)%32);gong(t0)
scene(1,w(1,'tuna',2)+.04)
i=0;t=F[2]
while t<F[3]-.05:n(t,2,[60,63,66,69,72,69,66,63][i%8]+12,92,.08);n(t,1,36+(i%2)*3,92,.08);n(t,9,42,60,.05);i+=1;t+=.085
scene(3,w(3,'joke',2)+.04)
for q,ps in((F[4],[60,64,67,72]),(F[4]+.17,[60,64,67,72]),(F[4]+.34,[65,69,72,77]),(F[4]+.62,[67,71,74,79])):chord(q,3,ps,112,.16);n(q,9,49,84,.6);n(q,12,36,100,.2);chord(q,0,ps,92,.15)
i=0;t=F[5]
while t<w(5,'quiet',2):n(t,3,48+(i//2),84+i*2,.09);n(t,1,36,90,.09);i+=1;t+=.10
gong(w(5,'quiet',2)+.04)
for i,(d,p) in enumerate([(0,67),(.16,71),(.32,74),(.48,79),(.72,76),(.88,79),(1.04,83)]):n(F[6]+d,0,p,96,.15);n(F[6]+d,5,p+12,70,.15)
[chord(F[6]+d,2,[55,59,62],84,.12) for d in(.08,.40,.72,1.04)];[n(F[6]+d,1,p,94,.15) for d,p in((0,43),(.32,50),(.64,43),(.96,50))]
# small things: music box over soft strings
def tender(a,b,ch,mel,v=72):
    chord(F[a],14,ch,54,F[b]-F[a]);n(F[a],11,ch[0]-12,58,F[b]-F[a]);[n(F[a]+d,7,p,v+14,.7) for d,p in mel];[n(F[a]+d,4,p-12,v-8,.7) for d,p in mel]
tender(7,8,[52,55,59,64],[(0,76),(.3,79),(.6,83),(1.0,81)]);n(w(7,'small')+.02,13,96,80,.6)
tender(8,9,[48,55,60,64],[(0,79),(.35,76),(.7,72),(1.05,74),(1.4,76)]);n(w(8,'story',2)+.02,13,91,70,.8)
tender(9,10,[45,52,57,60],[(0,72),(.4,71),(.8,69)])
bounce(F[10],F[11],bpm=126,v=88,k=0);t=w(11,'mean')-.05
bounce(F[11],t,bpm=126,v=84,mel=False);[n(t+i*.05,10,55+[0,4,7,12,16,19,24][i],96,.5) for i in range(7)];chord(t+.3,3,[59,62,67,71],96,F[12]-t-.35);chord(t+.3,0,[67,71,74,79],96,.3);n(t+.3,9,49,88,.8);n(t+.3,12,43,104,.4)
song(F[12],F[13]-.02,.185,[5],98,drum=1,harm=70)
# sunset: put down... then the bell and nothing else
tb=w(13,'down')+.10+.32
chord(F[13],14,[43,55,59,62],58,tb-F[13]-.1);[n(F[13]+d,4,p,78,.7) for d,p in((0,74),(.45,71),(.9,69),(1.3,67))];gong(tb,112);n(tb+.04,12,31,96,1.2)
chord(F[14],3,[45,52],46,F[15]-F[14]);[n(F[14]+.1+i*.45,12,33,62,.1) for i in range(2)]
chord(F[15],14,[45,52,57,60],62,F[16]-F[15]);[n(F[15]+d,4,p,84,.8) for d,p in((0,72),(.4,71),(.8,69),(1.2,64))]
# operation: keep grandpa alive (sneaky march)
def sneak(t0,t1):
    i=0;t=t0;b=.155
    while t<t1-.05:
        rt=[45,45,41,40][(i//8)%4];q=i%8
        if q%4==0:n(t,2,rt,96,.1);n(t,1,rt-12+12,88,.2)
        if q%4==2:chord(t,2,[rt+15,rt+19],74,.1)
        m=[69,None,72,71,69,None,64,68][q]
        if m:n(t,0,m,88,.12);n(t,2,m+12,64,.1);n(t,11,m-24,60,.14)
        n(t,9,42,46,.05);(q==4) and n(t,9,38,54,.08);i+=1;t+=b
sneak(F[16],F[17]);[n(F[17]+d,7,p,66,.5) for d,p in((0,84),(.35,79),(.7,76))];n(w(17,'ten')+.12,3,84,100,.12);chord(w(17,'ten')+.12,3,[60,66,72],100,.15)
sneak(F[18],F[19]-.02)
for q in('stairs','soup','pigeons'):t=w(18,q)-.05;n(t,12,36,104,.2);n(t,9,39,84,.1);chord(t,3,[57,60,64],96,.12)
[n(F[19]+d,11,p,72,.4) for d,p in((0,57),(.4,55),(.8,53),(1.2,52))]
chord(F[20],14,[45,52,57,60],64,F[21]-F[20]);t=w(20,'bell');chord(t,3,[57,60,64,69],100,.6);n(t,12,33,100,.8)
t=w(21,'laughing')-.25;[n(t+i*.09,0,[72,76,79,76,72,76,79,84][i],78,.1) for i in range(8)]
# the truth: song, slow, on the piano
def slow(t0,t1,b,v=78,strs=0,start=0,tr=0,ins=4):
    for d,p,l in SONG:
        q=t0+(d-start)*b
        if d>=start and q<t1-.08:n(q,ins,p+tr,v+8,l*b*1.05);strs>64 and n(q,3,p+tr+12,strs+4,l*b)
    i=0
    while t0+i*4*b<t1-.1:
        r_,c=CH[(i+int(start//4))%4];q=t0+i*4*b;L=min(4*b,t1-q)
        for j in range(8):
            z=q+j*b/2
            if z<t1-.06:n(z,4,[r_+tr,c[0]+tr,c[1]+tr,c[2]+tr,c[1]+tr+12,c[2]+tr,c[1]+tr,c[0]+tr][j],v-24,b)
        if strs:chord(q,14,[x+tr for x in c],strs,L);n(q,11,r_+tr,strs+6,L)
        i+=1
slow(F[22],F[24]-.05,.30,74,46)
slow(F[24],F[27]-.03,.275,84,70)
# nobody ever tells you
slow(F[27],F[28]-.45,.335,70,52,start=8)
# twenty years: a sparkle and the engine starts again
t=w(28,'twenty')+.02;[n(F[28]+i*(t-F[28])/6,10,55+[0,4,7,12,16,19][i],84+i*4,.5) for i in range(6)];gongless=t;chord(t,0,[67,71,74,79],96,.3);n(t,9,49,84,.8);bounce(t+.02,F[29],bpm=126,v=86)
bounce(F[29],w(29,'really')-.05,bpm=112,v=78,drum=False,k=8);t=w(29,'really')-.02;[n(t+i*.10,11,[55,52,48][i],92,.1) for i in range(3)];n(t,12,36,84,.2)
bounce(F[30],F[31],bpm=126,v=88,k=0);t=w(31,'mean')-.05
bounce(F[31],t,bpm=126,v=84,mel=False);[n(t+i*.05,10,55+[0,4,7,12,16,19,24][i],100,.5) for i in range(7)];chord(t+.3,3,[59,62,67,71],104,F[32]-t-.35);chord(t+.3,0,[67,71,74,79],100,.3);n(t+.3,9,49,92,.8);n(t+.3,12,43,108,.4)
song(F[32],F[33]-.02,.185,[5,0],100,drum=1,harm=74)
# hold my breath
t1=w(33,'down')+.12;chord(F[33],14,[43,55,59,62],58,t1-F[33]);[n(F[33]+d,4,p,78,.7) for d,p in((0,74),(.45,71),(.9,69))];h=w(33,'breath');chord(t1+.1,3,[69,71],36,h-t1+.1)
[n(h+.42+i*.40,12,31,58,.1) for i in range(2)]
slow(F[34],F[36]-.02,.30,90,78);chord(F[34],8,[59,62,67],60,3)
t=F[36]-.75;chord(t,4,[43,55,59,62,67],72,1.2)
m=mido.MidiFile(ticks_per_beat=960);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000));ev=[]
for c_,p in P.items():ev+=[(0,0,mido.Message('program_change',channel=c_,program=p))]
for c_ in VOL:ev+=[(0,0,mido.Message('control_change',channel=c_,control=7,value=VOL[c_])),(0,0,mido.Message('control_change',channel=c_,control=10,value=PAN[c_])),(0,0,mido.Message('control_change',channel=c_,control=91,value=58))]
for t,c_,p,v,l in N:
    k=int(max(0,t)*1920);ev.append((k+2,2,mido.Message('note_on',channel=c_,note=int(p),velocity=int(max(1,min(127,v))))));ev.append((int((max(0,t)+l)*1920)+2,1,mido.Message('note_off',channel=c_,note=int(p))))
ev.sort(key=lambda e:(e[0],e[1]));k=0
for t,_,x in ev:x.time=t-k;k=t;tr.append(x)
m.save('score.mid');subprocess.run('fluidsynth -ni -g 0.55 -r 44100 -o synth.reverb.active=1 -o synth.reverb.room-size=0.62 -o synth.reverb.level=0.55 -o synth.reverb.damp=0.3 -F music.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 score.mid',shell=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);print(len(N),'notes')
