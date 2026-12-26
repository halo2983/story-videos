"""Score: written to the story's timing with real instrument samples"""
import mido,json,subprocess
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];END=F[-1]
def w(k,p,e=1,c=0):return [x for x in T['words'] if F[k]-.02<=x[1]<F[k+1] and x[0].lower().startswith(p)][c][e]
N=[];P={0:12,1:32,2:45,3:48,4:0,5:73,6:11,7:10,8:52,10:46,11:42,12:47,13:9,14:49}  # marimba bass pizz strings piano flute vibes musicbox choir harp cello timp glock slowstr
VOL={0:104,1:94,2:96,3:80,4:112,5:84,6:80,7:92,8:66,9:84,10:92,11:96,12:96,13:80,14:84};PAN={0:50,1:64,2:40,3:52,4:64,5:80,6:84,7:72,8:64,9:64,10:36,11:76,12:64,13:88,14:58}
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
k=bounce(0,w(2,'zero')-.02);n(0,9,49,70,1)
# shut down: tape-stop slide, dead air, a pigeon
t=w(2,'zero')+.06;[n(t+i*.07,0,67-i*3,96-i*7,.07) for i in range(8)];n(t,12,31,96,.5);n(w(2,'wherever')+.10,2,79,90,.1);n(w(2,'are',2)+.05,2,84,86,.1)
bounce(F[3],w(4,'she')-.05,k=0);t=w(4,'she');n(t,2,60,80,.1);n(t+.2,2,63,80,.1);n(t+.4,2,66,80,.1);n(w(4,'percent')+.05,13,96,100,.6);n(w(4,'percent')+.05,6,84,90,.6)
bounce(F[5],w(5,'cat')+.0,bpm=112,k=8,drum=False);t=w(5,'cat')+.08;[n(t+i*.13,11,[55,54,53,48][i],84,.13) for i in range(4)]
# me: morning, music box; then it thins out
c=[[60,64,67,72],[57,60,64,69],[53,57,60,65],[55,59,62,67]]
def arp(t0,t1,ch,ins=4,v=66,st=.19,pat=(0,1,2,3,2,1)):
    i=0;t=t0
    while t<t1-.03:n(t,ins,ch[pat[i%len(pat)]],v-(6 if i%3 else 0),st*2.4);i+=1;t+=st
bounce(F[6],F[7]-.02,bpm=126,v=80,drum=False);n(F[7],4,57,74,1.2);chord(F[7],4,[64,69,72],70,1.2);n(w(7,'ever'),4,76,72,.8)
for s,ch,mel in((8,c[1],[(0,76),(.5,74),(1.0,72),(1.5,69)]),(9,c[2],[(0,72),(.5,69),(.95,67)])):
    arp(F[s],F[s+1],ch,4,60);n(F[s],11,ch[0]-12,66,F[s+1]-F[s]);[n(F[s]+d,4,p,80,.6) for d,p in mel]
# mad
i=0;t=F[10]
while t<F[12]-.25:n(t,3,45 if i%4 else 46,84+min(30,i*2),.10);n(t,1,33,96,.1);(n(t,9,36,104,.1),n(t,12,33,86,.1)) if i%4==0 else None;i+=1;t+=.115
chord(w(11,'you')-.02,3,[57,60,64,69],110,.35);n(w(11,'you')-.02,12,33,112,.6);chord(w(11,'do')+.12,3,[56,59,62,68],100,.18)
# four percent
chord(w(12,'four')-.15,14,[53,57,60,64],60,2.0);[n(w(12,'four')-.1+d,4,p,76,.8) for d,p in((0,76),(.45,72),(.9,69))];[n(w(12,'sorry')+d,4,p,72,.8) for d,p in((0,74),(.45,72))]
chord(F[13],14,[50,57,60,65],58,F[14]-F[13]);[n(F[13]+d,11,p,80,.6) for d,p in((0,65),(.4,64),(.8,62))]
# the plan: sneaky
i=0;t=F[14];b=.17
while t<F[17]-.1:
    rt=[45,45,41,43][(i//8)%4];q=i%8
    if q%4==0:n(t,2,rt,92,.1);n(t,1,rt-12,84,.2)
    if q%4==2:chord(t,2,[rt+15,rt+19],70,.1)
    m=[69,None,72,71,69,None,64,None][q]
    if m:n(t,0,m,82,.12);n(t,11,m-24,56,.15)
    n(t,9,42,44,.05);i+=1;t+=b
for x in('three',):
    for j in range(3):n(w(15,x)+j*.16+.12,13,84+j*3,92,.25)
n(w(16,'midnight'),7,76,80,.4);n(w(16,'three'),7,76,80,.4)
# the door
chord(F[17],3,[45,52],52,F[18]-F[17]);n(w(17,'door'),12,33,66,1.2);chord(w(17,'door')+.25,8,[57,60,64],64,1.6)
# TH: mum's theme (piano), then with strings
TH=[(0,67),(.33,72),(.66,76),(1.32,74),(1.65,72),(1.98,71),(2.31,72),(2.97,69),(3.63,67),(3.96,72),(4.29,77),(4.95,76),(5.28,74),(5.61,72),(6.27,74)]
def theme(t0,t1,v=78,strs=0,tr=0,ins=4,sp=1.0,arpv=52):
    pr=[[48,55,60,64],[45,52,60,64],[41,53,57,60],[43,50,59,62]];i=0;t=t0
    while t<t1-.1:
        ch=[x+tr for x in pr[i%4]];L=min(1.98*sp,t1-t);arp(t,t+L,[ch[0]+12,ch[1]+12,ch[2]+12,ch[3]+12],4,arpv,.165*sp);n(t,4,ch[0],v-14,L)
        if strs:chord(t,14,[x+12 for x in ch[1:]],strs,L);n(t,11,ch[0],strs+6,L);n(t,1,ch[0]-12,strs-4,L)
        i+=1;t+=1.98*sp
    for d,p in TH*2:
        q=t0+d*sp
        if q<t1-.08:n(q,ins,p+tr,v+8,.7*sp);strs>62 and n(q,3,p+12+tr,strs+6,.7*sp)
theme(F[18],F[19]-.02,74);bounce(F[19],F[20]-.03,bpm=132,v=92,k=0);theme(F[20],F[22],76)
theme(F[22],F[24],80,58);theme(F[24],F[26],82,66,5);
# everything she had left: only piano, slower, falling
chord(F[26],14,[53,57,60,64],62,F[27]-F[26]);[n(F[26]+d,4,p,80,.9) for d,p in((0,76),(.45,74),(.9,72),(1.35,69))]
chord(F[27],14,[52,56,59],54,w(27,'zero')-F[27]);t=w(27,'zero')+.10;n(t,4,28,92,2.4);n(t,12,28,108,1.6);n(t,4,33,70,2.2)
# mum? : heartbeat and one held note
chord(F[28],3,[57,58],46,F[29]-F[28]-.1);[n(F[28]+i*.42,12,33,70+i*6,.1) for i in range(3)]
[n(F[29]+d,4,p,72,1.0) for d,p in((.1,69),(.6,68),(w(29,'nothing')-F[29],64))]
# like I'd never let go
for t,ch in((F[30],[45,52,57,60]),(F[30]+.8,[41,53,57,60]),(F[30]+1.6,[48,55,60,64]),(F[30]+2.4,[43,55,59,62])):n(t,4,ch[0],64,.8);chord(t,4,ch[1:],56,.8);chord(t,14,[x+0 for x in ch[1:]],54,.8)
[n(F[30]+d,4,p,86,.6) for d,p in((0,72),(.4,74),(.8,77),(1.2,76),(1.6,72),(2.0,74),(2.4,79))]
t=w(31,'ten');[n(t+i*(w(31,'hundred')+.35-t)/12,10,55+[0,4,7,9,12,16,19,21,24,28,31,36][i],80+i*3,.5) for i in range(12)];chord(t,3,[55,59,62,67],78,w(31,'hundred')+.35-t);t=w(31,'hundred')+.36
n(t,9,49,92,1);n(t,12,36,104,1);n(t,13,96,96,.8)
theme(t,F[35]-.05,88,82);chord(t,8,[60,64,67],66,3.2)
k=bounce(F[35],w(36,"she's")-.05,v=98);t=w(36,'four')+.02;n(t,2,72,90,.1);n(t+.2,2,68,90,.1);t=w(36,'percent',2);n(t,12,36,96,.4);chord(t,2,[48,60,64,67],100,.2);n(t,13,96,96,.4)
m=mido.MidiFile(ticks_per_beat=960);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000));ev=[]
for c_,p in P.items():ev+=[(0,0,mido.Message('program_change',channel=c_,program=p))]
for c_ in VOL:ev+=[(0,0,mido.Message('control_change',channel=c_,control=7,value=VOL[c_])),(0,0,mido.Message('control_change',channel=c_,control=10,value=PAN[c_])),(0,0,mido.Message('control_change',channel=c_,control=91,value=58))]
for t,c_,p,v,l in N:
    k=int(max(0,t)*1920);ev.append((k+2,2,mido.Message('note_on',channel=c_,note=int(p),velocity=int(max(1,min(127,v))))));ev.append((int((max(0,t)+l)*1920)+2,1,mido.Message('note_off',channel=c_,note=int(p))))
ev.sort(key=lambda e:(e[0],e[1]));k=0
for t,_,x in ev:x.time=t-k;k=t;tr.append(x)
m.save('score.mid');subprocess.run('fluidsynth -ni -g 0.55 -r 44100 -o synth.reverb.active=1 -o synth.reverb.room-size=0.62 -o synth.reverb.level=0.55 -o synth.reverb.damp=0.3 -F music.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 score.mid',shell=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL);print(len(N),'notes')
