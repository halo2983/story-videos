"""Orchestra layer for the fishing episode, E minor / G major, on the grid of aurabed (170 beats a minute). Own notes."""
import mido,json,subprocess,numpy as np,soundfile as sf
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];sr=44100;B=60/170
def w(k,p,e=1,c=0):return [x for x in T['words'] if F[k]-.02<=x[1]<F[k+1] and x[0].lower().startswith(p)][c][e]
N=[];P={0:45,1:48,2:52,3:61,4:91,5:10,6:58,8:46,10:116,11:43,12:47,13:14,14:49};VOL={0:104,1:104,2:112,3:112,4:84,5:104,6:104,8:96,10:122,11:108,12:114,13:92,14:100}
n=lambda t,c,p,v,l:N.append((t,c,p,v,l))
def ch(t,c,ps,v,l):[n(t,c,p,v,l) for p in ps]
CH=[(40,[64,67,71]),(36,[60,64,67]),(38,[62,66,69]),(35,[59,63,66])]             # Em C D B
MEL=[(0,76,2),(2,79,1),(3,83,3),(6,81,1),(7,79,1),(8,79,3),(11,76,1),(12,84,4),(16,81,2),(18,78,2),(20,86,4),(24,83,2),(26,81,1),(27,78,1),(28,75,4)]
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
def boom(t,v=1.):n(t,10,36,127,1);n(t,12,38,120,1.5);n(t,6,28,int(112*v),1.4);ch(t,3,[40,47,52,59],int(118*v),1.1)
H_=dict(cake=w(4,'cake',2)+.22,off=w(5,'off',2)+.20,dog=w(6,'dog',2)+.12,taut=F[15]+1.22,tear=F[16]+.85,fall=F[16]+2.05,dig=F[20]+.95,lift=F[21]+.55,slam=F[21]+2.02,throw=F[27]+1.62,star=F[27]+2.57);TH=w(14,'water',2)+.42
# the lake at sunset: harp and glass
for i,p in enumerate((64,71,76,79,83,79,76,71)*3):
    t=.05+i*B*.75
    if t<F[2]-.2:n(t,8,p,78,.9);n(t,5,p+12,46,.7)
ch(0,14,[52,59,64,67],58,F[1]);ch(F[1],14,[48,55,64,67],60,F[2]-F[1]);tb_=w(1,'back',2);[n(tb_+.02+i*.13,8,p,96,.8) for i,p in enumerate((83,78,75))];n(tb_,6,35,84,1.0)
riser(F[2]-.35,F[2],[64,71],40,84);ch(F[2],1,[40,52,59,64,67],104,F[3]-F[2]);[n(F[2]+.06+i*.10,8,88-3*i,90,.5) for i in range(8)];n(F[2],12,40,104,1)
march(F[3],F[4]-.05,92);[n(F[3]+.1+i*.22,5,p,88,.6) for i,p in enumerate((88,91,95,91,88))]
def slip(t):[n(t+i*.028,8,64+2*i,60+3*i,.12) for i in range(16)];ch(t-.02,0,[64,67,71],112,.2);n(t,12,40,110,.5)
march(F[4],H_['cake']-.25,96);[n(F[4]+.12+i*B/2,5,p,84,.4) for i,p in enumerate((79,83,86,83))];slip(H_['cake'])
march(F[5],H_['off']-.25,96);[n(F[5]+.12+i*B/2,5,p,84,.4) for i,p in enumerate((81,84,88,84))];slip(H_['off'])
march(F[6],H_['dog']-.30,96);slip(H_['dog']);[n(H_['dog']+.42+i*.19,6,p,102,.17+.3*(i==2)) for i,p in enumerate((52,51,47))]
march(F[8],F[13]-.05,100);[n(F[k]+.02,3,p,96,.5) for k,p in((8,64),(9,67),(10,71),(11,72))];ch(F[11]+.42,11,[28,40],104,F[12]-F[11]-.42);ch(F[12],14,[52,55,59],70,F[13]-F[12]);roll(F[12]+.5,F[13],40,92)
n(F[13],12,40,112,1);ch(F[13],2,[52,59],84,F[14]-F[13]);ch(F[14],14,[40,52,59],60,TH-1-F[14])
boom(TH,1.);ch(TH,2,[52,59,64,67,71,76],124,F[15]-TH);ch(TH,3,[52,59,64],118,2.0);fight(TH+.0,F[15]-.02,1.2,0)
riser(F[15],H_['taut'],[64,71,76],70,122);roll(F[15]+.2,H_['taut'],50,118);n(H_['taut'],12,40,124,1);ch(H_['taut'],3,[52,59,64],120,.6);ch(H_['taut'],1,[40,52,59],112,F[16]-H_['taut'])
riser(F[16],H_['tear'],[52,59],60,116,c=2);boom(H_['tear'],.8);ch(H_['tear'],3,[51,57,63],118,1.1);riser(H_['tear']+.1,H_['fall'],[76,83],120,70,c=1,st=.05);roll(H_['tear']+.2,H_['fall'],70,124);boom(H_['fall'],1.);ch(H_['fall'],2,[40,52,55,59,64],120,F[17]-H_['fall'])
ch(F[17],11,[28,40],112,F[18]-F[17]);ch(F[17],2,[40,46,52],92,F[18]-F[17]);n(F[17],6,28,112,1.4);n(F[18]+.1,8,64,70,.6)
fight(F[19],F[21]+.50,1.5,1);riser(F[20]+.05,H_['dig'],[64,71,76],70,120);boom(H_['dig'],.9);boom(H_['lift'],.8);riser(H_['lift']+.1,H_['slam']-.08,[52,59,64,71],70,126);roll(H_['lift']+.1,H_['slam']-.08,60,126);boom(H_['slam'],1.1);ch(H_['slam'],2,[40,52,59,64,68,71,76],124,F[22]-H_['slam']);ch(H_['slam'],3,[52,59,64,68],120,1.0)
[(ch(F[22]+i*.42,14,c,80,.45),n(F[22]+i*.42,8,c[-1]+12,92,.5)) for i,c in enumerate(([43,55,59,62,67],[48,55,60,64,72],[50,57,62,66,74],[50,57,62,66,74]))];ch(F[23]-.42,14,[43,55,59,62,67,71,79],92,.6)
def sneak(a,b):
    i=0
    while a+i*B<b-.05:t=a+i*B;n(t,0,(52,59,55,59)[i%4],104,B*.5);n(t+B/2,0,(64,67)[i%2],80,B*.3);i+=1
sneak(F[23],F[24]-.05);n(F[24]+.05,6,40,96,.3);n(w(24,'small')+.02,6,35,100,.6);ch(F[25],2,[51,52],84,.5);n(w(25,'what')+.02,6,34,112,1.0);sneak(F[26],w(26,'small',2));riser(w(26,'go'),F[27],[64,71],50,110)
riser(F[27],H_['throw']-.06,[52,59,64,71],80,127);roll(F[27],H_['throw']-.06,70,127);fight(F[27],H_['throw']-.10,1.4,0);boom(H_['throw'],1.1);ch(H_['throw'],2,[40,52,59,64,68,71,76],124,1.3);[n(H_['throw']+.12+i*.045,8,100-2*i,92-2*i,.2) for i in range(18)];[n(H_['star'],5,p,110,1.5) for p in(95,100,103)]
def lull(a,b):
    M=[(0,79),(1,83),(2,86),(4,88),(5,86),(6,83),(8,81),(9,84),(10,88),(12,86),(13,83),(14,79),(16,76),(17,79),(18,83),(20,81),(21,78),(22,74)];CC=[(43,[62,67,71]),(48,[60,64,67]),(50,[62,66,69]),(48,[60,64,67]),(52,[59,64,67]),(50,[62,66,69])]
    for i in range(0,64,4):
        t=a+i*B
        if t<b-.2:r,c=CC[(i//4)%6];ch(t,14,[r]+c,56,min(4*B,b-t));n(t,0,r+12,84,B);[n(t+j*B,0,c[j-1],70,B*.6) for j in(1,2,3) if t+j*B<b-.1]
    for d,p in M:
        t=a+d*B
        if t<b-.15:n(t,5,p+12,92,1.2);n(t,8,p,70,.9)
td=w(30,"don't",2)+.05;lull(F[28],F[30]-.02);ch(F[30],0,[67,71],80,.2);n(td+.02,0,55,112,.2);n(td+.02,6,43,96,.3)
E_=F[-1];[n(td+1.05+i*.17,0,p,92,.18) for i,p in enumerate((62,64,66)) if td+1.05+i*.17<E_-.6];ch(E_-.55,0,[55,62,67,71,79],116,.4);n(E_-.55,13,79,90,1.5);n(E_-.55,6,43,104,.3)
m=mido.MidiFile(ticks_per_beat=960);tr=mido.MidiTrack();m.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000));ev=[]
for c_,p in P.items():ev+=[(0,0,mido.Message('program_change',channel=c_,program=p)),(0,0,mido.Message('control_change',channel=c_,control=7,value=VOL[c_])),(0,0,mido.Message('control_change',channel=c_,control=91,value=70))]
for t,c_,p,v,l in N:
    k=int(max(0,t)*1920);ev.append((k+2,2,mido.Message('note_on',channel=c_,note=int(p),velocity=int(max(1,min(127,v))))));ev.append((int((max(0,t)+max(.03,l))*1920)+2,1,mido.Message('note_off',channel=c_,note=int(p))))
ev.sort(key=lambda e:(e[0],e[1]));k=0
for t,_,x in ev:x.time=t-k;k=t;tr.append(x)
m.save('score.mid');subprocess.run('fluidsynth -ni -g 0.42 -r 44100 -o synth.polyphony=512 -o synth.reverb.active=1 -o synth.reverb.room-size=0.75 -o synth.reverb.level=0.6 -o synth.reverb.damp=0.3 -F orch.wav /usr/share/sounds/sf2/FluidR3_GM.sf2 score.mid',shell=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
o,_=sf.read('orch.wav');L=int((F[-1]+1)*sr);o=np.pad(o,((0,max(0,L-len(o))),(0,0)))[:L];sf.write('music.wav',np.tanh(o/np.sqrt((o**2).mean())*.10)*.9,sr);print(len(N),'notes')
