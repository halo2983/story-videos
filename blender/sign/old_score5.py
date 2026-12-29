"""Orchestra layer for the sword episode, D minor, on the grid of aurabed (170 beats a minute). Own notes."""
import mido,json,subprocess,numpy as np,soundfile as sf
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];sr=44100;B=60/170
def w(k,p,e=1,c=0):return [x for x in T['words'] if F[k]-.02<=x[1]<F[k+1] and x[0].lower().startswith(p)][c][e]
N=[];P={0:45,1:48,2:52,3:61,4:91,5:10,6:58,8:46,10:116,11:43,12:47,13:14,14:49};VOL={0:104,1:104,2:112,3:112,4:84,5:104,6:104,8:96,10:122,11:108,12:114,13:92,14:100}
n=lambda t,c,p,v,l:N.append((t,c,p,v,l))
def ch(t,c,ps,v,l):[n(t,c,p,v,l) for p in ps]
CH=[(38,[62,65,69]),(34,[58,62,65]),(36,[60,64,67]),(33,[57,61,64])]             # Dm Bb C A
MEL=[(0,74,3),(3,77,1),(4,81,4),(8,79,3),(11,77,1),(12,74,4),(16,76,3),(19,79,1),(20,84,4),(24,81,2),(26,79,2),(28,76,4)]
def fight(a,b,lv=1,mel=1):
    i=0
    while a+i*B<b-.05:
        t=a+i*B;r,c=CH[(i//8)%4];L=min(8*B,b-t)
        if i%8==0:ch(t,2,c+[c[0]-12],96+8*lv,L);ch(t,3,[r+12,r+19,r],112,L*.55);n(t,6,r,112,L*.6);n(t,12,r,118,.6);n(t,11,r,100,L*.9)
        for h in(0,.5):n(t+h*B,1,c[(2*i+int(h*2))%3]+(12 if i%2 else 0),88+10*lv+(14 if h==0 else 0),B*.42);n(t+h*B,11,r+12,86,B*.4)
        if i%8 in(0,3,6):n(t,10,38,122,.3)
        if i%8 in(4,7):n(t,10,46,108,.3)
        i+=1
    if mel:
        for k in range(4):
            for d,p,l in MEL:
                t=a+(d+32*k)*B
                if t<b-.1:n(t,3,p-12,118,min(l*B,b-t)*.95);n(t,2,p,112,min(l*B,b-t))
def march(a,b,v=88):
    i=0
    while a+i*B<b-.05:
        t=a+i*B;r,c=CH[(i//8)%4]
        if i%2==0:n(t,0,r+12,v,B);n(t,0,c[1],v-8,B*.6)
        else:ch(t,0,[c[0],c[2]],v-12,B*.6)
        i+=1
def riser(a,b,ps,v0,v1,c=1,st=.0588):
    t=a
    while t<b:u=(t-a)/(b-a);[n(t,c,int(p+u*12),int(v0+(v1-v0)*u),.06) for p in ps];t+=st
def roll(a,b,v0,v1):
    t=a
    while t<b:u=(t-a)/(b-a);n(t,10,43,int(v0+(v1-v0)*u),.1);t+=.15-.085*u
def boom(t,v=1.):n(t,10,36,127,1);n(t,12,38,120,1.5);n(t,6,26,int(112*v),1.4);ch(t,3,[38,45,50,57],int(118*v),1.1)
march(0,F[5]-.05);[n(F[k]+.02,8,p,96,.8) for k,p in((1,74),(2,77),(3,81))];ch(F[4]+.38,3,[50,57,62,66],112,1.0);ch(F[4]+.38,2,[62,66,69],110,1.0)
riser(F[5]+.2,F[6],[62,69],40,96);ch(F[5],14,[50,57,62],66,F[6]-F[5])
th=w(6,'this',2)
[n(th+.08+i*.17,6,p,104,.16+.3*(i==2)) for i,p in enumerate((50,49,44))]                          # three sad tuba notes
march(F[7],F[10]-.05,96);te=w(10,'mountain');ch(F[10],14,[38,50],70,te-F[10]);n(te,11,26,118,F[11]-te);ch(te,2,[50,51],96,F[11]-te)
riser(te+.2,F[11],[50,57],50,118);roll(te+.3,F[11],50,120);boom(F[11]);fight(F[11],F[12],1,1);fight(F[12],w(13,'broke',2)-.16,1.2,0);boom(w(13,'broke',2)-.02)
ch(F[14],11,[26,38],104,F[15]-F[14]);ch(F[14],2,[38,45],96,F[15]-F[14]);n(F[14],6,26,108,1.2);[n(F[15]+.10+.09*k,0,62+k*2,104,.1) for k in range(6)]
ch(F[17],11,[26,38],108,F[18]-F[17]);ch(F[17],2,[38,45,50],100,1.8);ch(F[17]+1.8,2,[34,46,53],100,F[18]-F[17]-1.8);riser(F[17]+1.6,F[18],[50,57],40,90);ch(F[18],14,[50,51],70,F[19]-F[18])
h=F[19]+.72;riser(F[19],h-.05,[50,57,62],60,124);roll(F[19],h-.05,60,126);boom(h);n(h,13,86,90,2.5);ch(h+.05,14,[74,81],44,F[20]-h)
TH=w(21,'blade',2)+.10;ch(F[20],14,[50,57,64],64,F[21]-F[20]);riser(F[20]+.2,w(20,'off',2)-.06,[74,81],36,84);ch(F[21],14,[38,50,57],60,TH-1-F[21])
boom(TH,1.0);ch(TH,2,[50,57,62,65,69,74],124,F[22]-TH);ch(TH,3,[50,57,62],118,2.0);fight(F[22],F[23]-.02,1.4,1);ch(F[23],2,[62,63],84,F[24]-F[23]);n(F[23],11,38,96,F[24]-F[23])
fight(F[24],F[26]-.04,1.5,1);T3=(F[26]-F[25])/3;[ (n(F[25]+i*T3+.34,12,38,124,.5),ch(F[25]+i*T3+.34,3,[50+i*3,57+i*3,62+i*3],122,.4)) for i in range(3)]
ch(F[26],14,[50,57,64],62,F[27]-F[26]);n(F[26]+.3,5,86,80,1.4);n(F[26]+.6,5,81,76,1.4)
tl=F[27]+1.05;riser(F[27],tl-.08,[50,57,62,69],60,126);roll(F[27],tl-.08,60,126);boom(tl,1.1);ch(tl,2,[38,50,57,62,66,69,74],124,F[28]-tl);ch(tl,14,[62,66,69,74],92,F[28]-tl)
td=w(28,'down',2)+.05;ch(F[28],14,[43,50,59],66,td-F[28]);boom(td,.9);ch(td,14,[38,50,57,62],58,F[29]-td)
def lull(a,b):
    M=[(0,74),(1,78),(2,81),(4,83),(5,81),(6,78),(8,76),(9,79),(10,83),(12,81),(13,78),(14,74),(16,71),(17,74),(18,78),(20,76),(21,73),(22,69)];CC=[(38,[62,66,69]),(43,[59,62,67]),(45,[57,61,64]),(43,[59,62,67]),(47,[59,62,66]),(45,[57,61,64])]
    for i in range(0,64,4):
        t=a+i*B
        if t<b-.2:r,c=CC[(i//4)%6];ch(t,14,[r]+c,56,min(4*B,b-t));n(t,0,r+12,84,B);[n(t+j*B,0,c[j-1],70,B*.6) for j in(1,2,3) if t+j*B<b-.1]
    for d,p in M:
        t=a+d*B
        if t<b-.15:n(t,5,p+12,92,1.2);n(t,8,p,70,.9)
lull(F[29],F[33]-.05);lull(F[33],w(34,'asleep')-.12);ta=w(34,'asleep')-.10
[n(F[-1]-1.05+i*.16,0,p,104,.2) for i,p in enumerate((69,71,73))];ch(F[-1]-.55,0,[50,62,66,74],116,.4);n(F[-1]-.55,13,86,90,1.5);n(F[-1]-.55,6,38,104,.3)
m=mido.MidiFile(ticks_per_beat=960);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000));ev=[]
for c_,p in P.items():ev+=[(0,0,mido.Message('program_change',channel=c_,program=p)),(0,0,mido.Message('control_change',channel=c_,control=7,value=VOL[c_])),(0,0,mido.Message('control_change',channel=c_,control=91,value=70))]
for t,c_,p,v,l in N:
    k=int(max(0,t)*1920);ev.append((k+2,2,mido.Message('note_on',channel=c_,note=int(p),velocity=int(max(1,min(127,v))))));ev.append((int((max(0,t)+max(.03,l))*1920)+2,1,mido.Message('note_off',channel=c_,note=int(p))))
ev.sort(key=lambda e:(e[0],e[1]));k=0
for t,_,x in ev:x.time=t-k;k=t;tr.append(x)
m.save('score.mid');subprocess.run('fluidsynth -ni -g 0.42 -r 44100 -o synth.polyphony=512 -o synth.reverb.active=1 -o synth.reverb.room-size=0.75 -o synth.reverb.level=0.6 -o synth.reverb.damp=0.3 -F orch.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 score.mid',shell=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
o,_=sf.read('orch.wav');L=int((F[-1]+1)*sr);o=np.pad(o,((0,max(0,L-len(o))),(0,0)))[:L];sf.write('music.wav',np.tanh(o/np.sqrt((o**2).mean())*.10)*.9,sr);print(len(N),'notes')
