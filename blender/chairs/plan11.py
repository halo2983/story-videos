"""Too Many Chairs, part 1: where every line, shot and word lies (rec.json = word times of the ElevenLabs recordings)."""
import json,numpy as np,soundfile as sf
R={k:[w for w in v if '[' not in w[0] and ']' not in w[0] and w[0] not in('paced','pause')] for k,v in json.load(open('rec.json')).items()}
for q in('man','smile'):
    for k in('g1','j1'):R[k]=[w for w in R[k] if w[0]!=q]
REC=dict(m1=('M',R['m1']),m2=('M',R['m2']),g1=('G',R['g1']),r1=('R',R['r1']),b1=('B',R['b1']),j1=('J',R['j1']))
KEY='missing chairs forty six hundred nine three two weird either other another scratched snores june month crying am awake midnight moons blinked outside run rex remembered forget sweater made back good won sleeve gold pretty coat cocoas morning whose milo snore '.split()
P=[(2.75,[('m1',.05,2.86,.04,1.08)]),   #0 nobody has ever gone missing
(1.95,[('m1',3.40,5.0,.05,1.0)]),       #1 too many chairs
(1.90,[('m1',5.47,7.33,.02,1.04)]),     #2 forty desks
(1.45,[('m1',7.33,8.60,.02,1.02)]),     #3 six of us
(2.35,[('m1',8.91,11.32,.02,1.05)]),    #4 two hundred loaves
(1.65,[('m1',11.33,12.66,.05,1.0)]),    #5 he sells nine
(2.60,[('m1',12.81,15.60,.02,1.09)]),   #6 three cocoas
(1.70,[('m1',15.82,16.95,.12,1.0)]),    #7 two of us
(1.50,[('m1',17.25,18.66,.03,1.02)]),   #8 nobody thinks that's weird
(1.30,[('m1',18.92,19.90,.10,1.0)]),    #9 I didn't either
(2.50,[('m1',20.13,22.68,.02,1.06)]),   #10 clothespin
(1.85,[('m1',23.00,24.0,.40,1.0)]),     #11 I have another bed
(2.70,[('m1',24.49,27.30,.02,1.07)]),   #12 scratched into the wood
(3.10,[('m1',27.34,30.28,.06,1.02)]),   #13 Milo snores. Love, June
(2.00,[('m1',30.48,32.43,.02,1.03)]),   #14 Grandpa, who's June
(2.45,[('g1',.62,3.14,.03,1.06)]),      #15 that's a month, kid
(1.50,[('m1',32.57,33.90,.08,1.0)]),    #16 why are you crying
(2.60,[('g1',4.13,4.84,.85,1.0)]),      #17 am I
(2.00,[('m2',.14,2.0,.06,1.0)]),        #18 I stayed awake
(2.45,[('m2',2.77,5.0,.08,1.0)]),       #19 two moons
(2.45,[('m2',5.26,6.38,.75,1.0)]),      #20 then they blinked
(3.10,[]),                              #21 the moth opens
(2.85,[('m2',6.67,9.80,.02,1.12)]),     #22 Rex is always outside
(1.60,[('m2',10.11,11.54,.05,1.0)]),    #23 Rex. Run.
(3.00,[('r1',.22,3.50,.02,1.12)]),      #24 I'm Rex
(1.50,[('b1',.12,1.56,.03,1.0)]),       #25 look out
(3.15,[('r1',3.66,5.50,.05,1.0)]),      #26 nobody could ever forget -
(1.75,[('b1',3.08,4.40,.32,1.0)]),      #27 who's Rex
(1.70,[('m2',11.80,12.80,.45,1.0)]),    #28 but I remembered him
(2.10,[('m2',13.45,15.54,.02,1.03)]),   #29 its dust
(1.80,[('m2',15.55,17.32,.02,1.02)]),   #30 didn't stick to my sweater
(2.10,[('m2',17.39,19.42,.02,1.0)]),    #31 who made my sweater
(2.10,[('m2',19.84,21.22,.50,1.0)]),    #32 sir, put him back
(2.20,[]),                              #33 the storm of wings
(2.10,[('m2',21.55,23.30,.20,1.0)]),    #34 oh good, chairs
(2.90,[]),                              #35 aura
(2.15,[]),                              #36 up the flying chairs
(1.90,[]),                              #37 the wing comes down
(1.60,[]),                              #38 up to the moon with a chair
(1.40,[]),                              #39 the hit
(2.60,[]),                              #40 the moth falls away, gold everywhere
(1.85,[('m2',23.33,24.40,.60,1.0)]),    #41 so I won
(1.75,[('m2',24.36,25.97,.06,1.0)]),    #42 a sleeve
(2.75,[('m2',26.10,29.06,.02,1.09)]),   #43 snow gold
(1.75,[('m2',29.10,30.54,.15,1.0)]),    #44 pretty
(2.00,[('m2',30.60,32.03,.22,1.0)]),    #45 a coat
(2.40,[('m2',32.06,34.46,.02,1.04)]),   #46 three cocoas
(1.20,[('m2',34.58,35.42,.12,1.0)]),    #47 morning, grandpa
(1.35,[('g1',5.58,6.44,.22,1.0)]),      #48 good morning
(2.50,[('g1',8.54,10.26,.45,1.0)]),     #49 whose little boy are you
(1.90,[]),                              #50 silence
(2.25,[('j1',.31,1.46,.80,1.0)]),       #51 hi, Milo
(4.30,[('j1',2.22,3.98,.40,1.0)])]      #52 you still snore, part 2
f=[0];words=[];L=[]
for i,(d,ls) in enumerate(P):
    t0=f[-1]/30
    for rec,a,b,s,k in ls:
        who,ws=REC[rec];L.append((rec,a,b,round(t0+s,3),k,1.0));q=[w for w in ws if w[1]>=a-.04 and w[1]<b-.02]
        for x,p,r in q:words.append([x.replace('...',''),round(t0+s+(p-a)/k,3),round(t0+s+(min(r,b)-a)/k,3),x.lower().strip('.,!?') in KEY,who,i])
        e=s+(b-a)/k;print(i,f'{t0:.2f}+{d:.2f}',f'{s:.2f}-{e:.2f}','LATE' if e>d+.02 else '',' '.join(w[0] for w in q))
    f.append(f[-1]+round(d*30))
json.dump(dict(frames=f,words=words),open('timing.json','w'));json.dump(dict(words=words),open('caps.json','w'));json.dump(L,open('lines.json','w'))
sr=24000;N=int((f[-1]/30+1)*sr);v=np.zeros(N)
for x,a,b,*_ in words:
    i,j=int(a*sr),int(max(b,a+.09)*sr);u=np.arange(j-i)/sr;v[i:j]+=.3*np.sin(2*np.pi*180*u)*np.sin(np.pi*np.linspace(0,1,j-i))**.5*(.7+.3*np.abs(np.sin(u*28)))
sf.write('voice.wav',v,sr);print('total',f[-1]/30,'frames',int(f[-1]/30*24))
