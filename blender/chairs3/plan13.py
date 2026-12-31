"""Too Many Chairs, part 3"""
import json,numpy as np,soundfile as sf
R=json.load(open('rec.json'));R={k:[w for w in v if '[' not in w[0] and ']' not in w[0] and w[0] not in('paced','pause')] for k,v in R.items()}
REC=dict(k1=('M',R['k1']),k2=('M',R['k2']),k3=('M',R['k3']),j3=('J',[w for w in R['j3'] if w[0]!='laughing']),r3=('R',R['r3']),g3=('G',R['g3']))
KEY="nobody chair disappears you moth every thread left us long sun rex duck tell saw remember three hundred name net worked well dinner moths lamps run now pull stronger sleeve loose know big closet it morning sold loaves forty there cocoas milo june bug us match love snore chairs one everybody whose case table yours home".split()
P=[(2.30,[('k1',.10,2.32,.03,1.0)]),            #0 when nobody remembers you
(1.65,[('k1',2.66,4.18,.05,1.0)]),               #1 even your chair disappears
(1.95,[('k1',4.73,6.24,.25,1.0)]),               #2 and then so do you
(2.30,[('k1',6.90,9.19,.03,1.02)]),              #3 the moth had eaten every thread
(2.00,[('k1',9.70,11.59,.08,1.0)]),              #4 nobody left to remember us
(1.75,[('j3',.09,1.72,.06,1.0)]),                #5 how long do we have
(1.80,[('g3',.16,1.78,.10,1.0)]),                #6 until the sun comes up
(0.95,[('k1',12.14,12.73,.20,1.0)]),             #7 Rex
(2.95,[('k1',13.06,16.08,.03,1.04)]),            #8 a duck looked at you
(1.90,[('r3',.06,1.85,.05,1.0)]),                #9 you said you'd never tell
(2.10,[('k1',16.67,18.03,.62,1.0)]),             #10 and then I saw it: a thread
(2.55,[('k1',18.53,21.14,.03,1.05)]),            #11 all waiting
(1.85,[('k1',21.57,23.27,.08,1.0)]),             #12 three hundred of us
(1.75,[('k1',23.60,25.19,.08,1.0)]),             #13 everybody! say a name!
(2.40,[]),                                       #14 WOW: names, threads everywhere
(1.40,[('j3',2.24,3.56,.05,1.0)]),               #15 that's not a thread
(1.40,[('j3',4.07,5.12,.10,1.0)]),               #16 that's a net
(2.10,[('k1',25.68,26.35,.05,1.0),('k1',26.82,27.92,.95,1.0)]), #17 it worked, a little too well
(2.75,[('k1',28.33,31.03,.03,1.02)]),            #18 smelled like dinner
(2.35,[('k2',.10,.63,.05,1.0),('k2',1.23,2.43,.95,1.0)]), #19 June, what do moths like
(1.00,[('j3',5.57,6.49,.05,1.0)]),               #20 lamps
(2.10,[('k2',3.43,5.37,.10,1.0)]),               #21 this time I didn't run
(2.60,[]),                                       #22 aura
(1.70,[]),                                       #23 the moth dives
(1.45,[('j3',6.80,8.12,.08,1.0)]),               #24 now! pull!
(2.00,[]),                                       #25 the net closes
(2.00,[('k2',6.26,8.07,.10,1.0)]),               #26 stronger than all of us
(1.80,[]),                                       #27 it lifts them off the ground
(1.75,[('k2',8.90,10.37,.18,1.0)]),              #28 then I saw my sleeve
(2.60,[('j3',8.65,11.11,.08,1.0)]),              #29 never pull a loose thread
(1.05,[('k2',11.23,11.73,.35,1.0)]),             #30 I know
(1.20,[]),                                       #31 he pulls
(3.20,[]),                                       #32 the moth unravels
(1.80,[]),                                       #33 gold wool everywhere
(2.75,[('k2',12.52,14.99,.20,1.0)]),             #34 it was this big
(1.35,[('r3',2.42,3.58,.12,1.0)]),               #35 that's it?!
(2.35,[('k2',15.69,16.37,.05,1.0),('k2',17.09,18.26,1.05,1.0)]), #36 Rex's closet
(2.40,[]),                                       #37 the threads fly home, sunrise
(3.35,[('k2',18.99,22.62,.03,1.10)]),            #38 two hundred loaves
(2.30,[('k2',23.20,25.50,.03,1.04)]),            #39 forty. and got there
(2.15,[('k2',26.02,28.05,.06,1.0)]),             #40 three cocoas
(1.55,[('g3',2.57,3.98,.08,1.0)]),               #41 good morning, Milo
(1.70,[('g3',4.73,6.17,.12,1.0)]),               #42 good morning, June bug
(1.45,[('k2',28.57,29.61,.22,1.0)]),             #43 three of us
(1.75,[('k3',.16,1.74,.08,1.0)]),                #44 a new sleeve
(1.25,[('k3',2.65,3.66,.10,1.0)]),               #45 it doesn't match
(1.25,[('k3',4.41,5.33,.12,1.0)]),               #46 I love it
(1.90,[('j3',11.63,13.25,.12,1.0)]),             #47 you still snore
(2.80,[('k3',6.16,9.00,.03,1.04)]),              #48 not too many chairs anymore
(1.35,[('k3',9.81,10.43,.45,1.0)]),              #49 just one
(1.30,[('k3',11.33,12.47,.08,1.0)]),             #50 we asked everybody
(1.55,[('k3',13.31,14.69,.10,1.0)]),             #51 nobody knows whose it is
(2.35,[('g3',6.90,8.94,.18,1.0)]),               #52 leave it there. just in case
(2.60,[('k3',15.53,17.98,.10,1.0)]),             #53 we set the table every night
(1.60,[('k3',18.87,19.96,.30,1.0)]),             #54 and if it's yours
(5.20,[('k3',20.81,21.38,.35,1.0)])]             #55 come home. THE END
f=[0];words=[];L=[]
for i,(d,ls) in enumerate(P):
    t0=f[-1]/30
    for rec,a,b,s,k in ls:
        who,ws=REC[rec];L.append((rec,a,b,round(t0+s,3),k,1.0));q=[w for w in ws if w[1]>=a-.06 and w[1]<b-.02]
        for x,p,r in q:words.append([x.replace('...',''),round(t0+s+(p-a)/k,3),round(t0+s+(min(r,b)-a)/k,3),x.lower().strip('.,!?') in KEY,who,i])
        e=s+(b-a)/k;print(i,f'{t0:.2f}+{d:.2f}',f'{s:.2f}-{e:.2f}','LATE' if e>d+.02 else '',' '.join(w[0] for w in q))
    f.append(f[-1]+round(d*30))
json.dump(dict(frames=f,words=words),open('timing.json','w'));json.dump(dict(words=words),open('caps.json','w'));json.dump(L,open('lines.json','w'))
sr=24000;N=int((f[-1]/30+1)*sr);v=np.zeros(N)
for x,a,b,*_ in words:
    i,j=int(a*sr),int(max(b,a+.09)*sr);u=np.arange(j-i)/sr;v[i:j]+=.3*np.sin(2*np.pi*180*u)*np.sin(np.pi*np.linspace(0,1,j-i))**.5*(.7+.3*np.abs(np.sin(u*28)))
sf.write('voice.wav',v,sr);print('total',f[-1]/30,'frames',int(f[-1]/30*24))
