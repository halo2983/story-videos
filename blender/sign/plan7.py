"""Episode 7: where every line, shot and word lies. Times inside the ElevenLabs recordings come from their word lists."""
import json,numpy as np,soundfile as sf
M1="""In .08 .16 this .24 .32 town, .4 .84 everything 1.04 1.44 stops 1.52 1.92 when 1.96 2.0 I 2.16 2.213 hold 2.267 2.32 up 2.4 2.48 this 2.56 2.64 sign. 2.72 3.36 Cars. 3.76 4.52 Grandmas. 4.86 5.5 Rain. 5.94 6.4 It's 7.088 7.16 my 7.2 7.28 job. 7.36 7.92 I 8.16 8.24 help 8.32 8.4 the 8.44 8.48 ducks 8.56 8.8 cross 8.92 9.04 the 9.12 9.16 road. 9.2 9.8 But 10.288 10.32 one 10.4 10.56 thing 10.64 11.04 has 11.16 11.28 never 11.36 11.6 stopped. 11.68 12.36 It's 12.704 12.8 been 12.88 12.96 running 13.04 13.28 since 13.36 13.52 before 13.6 14.0 there 14.08 14.16 were 14.24 14.32 roads. 14.56 15.04 And 15.408 15.44 tonight, 15.56 16.24 it 16.32 16.4 ran 16.52 16.64 here. 16.72 17.32 Everybody 17.68 18.16 ran. 18.24 18.76 Rex 19.04 19.28 ran 19.4 19.52 first. 19.6 20.28 I 20.688 20.72 couldn't. 20.8 21.52 The 21.6 21.68 ducks 21.72 21.92 were 22.0 22.08 still 22.16 22.24 crossing. 22.32 22.96"""
M2="""Sir. .32 .8 Stop. 1.44 2.0 He 2.608 2.64 splashed 2.72 3.12 the 3.2 3.24 ducks. 3.28 3.787 So 4.56 4.64 I 4.72 4.8 stopped 4.88 5.12 being 5.2 5.36 polite. 5.44 5.92 I 6.384 6.4 said, 6.48 6.84 stop. 6.96 7.44 Why 8.0 8.08 are 8.16 8.24 you 8.32 8.4 running? 8.48 9.16 So 9.52 9.6 he 9.68 9.76 sat 9.84 10.0 down. 10.08 10.64 First 10.88 11.12 time 11.2 11.44 in 11.52 11.68 nine 11.84 12.08 thousand 12.32 12.72 years. 12.8 13.28 Now 13.84 14.08 he 14.24 14.4 crosses 14.56 14.88 with 14.96 15.04 the 15.08 15.12 ducks. 15.2 15.8 Nobody 16.08 16.4 ever 16.48 16.72 asks 16.8 17.12 what 17.2 17.28 the 17.36 17.4 other 17.44 17.6 side 17.68 18.0 says. 18.2 18.64"""
M3=open('milo3.txt').read().replace('Go. 10.336 10.72','Go. 10.12 10.45');B2=open('mon2.txt').read().replace('Because... 4.0 4.4','Because... 3.54 4.12')
def W(s):
    q=s.split();return [(q[i],float(q[i+1]),float(q[i+2])) for i in range(0,len(q),3)]
REC=dict(milo1=('M',W(M1)),milo2=('M',W(M2)),milo3=('M',W(M3)),mon2=('deep',W(B2)))
KEY='stops sign rain ducks stopped running roads tonight here first still sir. stop splashed polite running? through! behind never around rule go didn\'t sign. wait job'.split()
# shot length, [(recording, from, to, start in the shot, tempo)]
P=[(3.15,[('milo1',.02,3.42,.05,1.18)]),
(1.05,[('milo1',3.70,4.55,.12,1.10)]),
(1.15,[('milo1',4.78,5.60,.12,1.0)]),
(2.05,[('milo1',5.86,6.56,.28,1.0)]),
(1.05,[('milo1',7.03,7.98,.08,1.10)]),
(1.65,[('milo1',8.04,9.86,.05,1.15)]),
(3.25,[('milo3',.02,3.70,.08,1.20)]),
(2.10,[('milo1',10.12,12.42,.10,1.14)]),
(2.45,[('milo1',12.64,15.10,.12,1.12)]),
(2.35,[('milo1',15.34,17.38,.10,1.08)]),
(1.35,[('milo1',17.62,18.82,.04,1.10)]),
(2.30,[('milo1',20.62,23.0,.08,1.10)]),
(2.50,[]),
(.95,[('milo2',.12,.86,.11,1.0)]),
(2.75,[('milo2',1.30,2.06,.0,1.0)]),
(2.35,[('mon2',.18,2.76,.06,1.15)]),
(1.30,[]),
(1.60,[('milo2',2.48,3.85,.09,1.0)]),
(3.35,[('milo2',4.44,5.98,.045,1.06)]),
(1.40,[]),
(1.60,[]),
(3.10,[]),
(2.55,[('milo2',6.32,7.50,.35,1.0)]),
(1.50,[]),
(1.75,[('milo2',7.88,9.22,.19,1.0)]),
(3.05,[('mon2',3.44,4.30,.08,1.0),('mon2',4.66,6.50,1.02,1.0)]),
(3.00,[]),
(1.60,[('milo3',4.44,5.56,.20,1.0)]),
(3.20,[('milo3',6.16,7.24,1.95,1.0)]),
(2.50,[('milo3',7.88,9.80,.0,1.08)]),
(2.60,[('milo3',10.04,10.62,.14,1.0)]),
(3.00,[]),
(2.90,[('milo3',11.02,12.54,.75,1.0)]),
(5.60,[('milo3',13.54,17.28,.80,1.0)])]
f=[0];words=[];L=[]
for i,(d,ls) in enumerate(P):
    t0=f[-1]/30
    for rec,a,b,s,k in ls:
        who,ws=REC[rec];L.append((rec,a,b,round(t0+s,3),k,1.0));q=[w for w in ws if w[1]>=a-.02 and w[2]<=b+.06]
        for x,p,r in q:words.append([x,round(t0+s+(p-a)/k,3),round(t0+s+(r-a)/k,3),x.lower().strip('.,!?') in [z.strip('.!') for z in KEY],who,i])
        e=s+(b-a)/k;print(i,f'{t0:.2f}+{d:.2f}',f'{s:.2f}-{e:.2f}','LATE' if e>d-.02 else '',' '.join(w[0] for w in q))
    f.append(f[-1]+round(d*30))
json.dump(dict(frames=f,words=words),open('timing.json','w'));json.dump(dict(words=words),open('caps.json','w'));json.dump(L,open('lines.json','w'))
sr=24000;N=int((f[-1]/30+1)*sr);v=np.zeros(N)
for x,a,b,*_ in words:
    i,j=int(a*sr),int(max(b,a+.09)*sr);u=np.arange(j-i)/sr;v[i:j]+=.3*np.sin(2*np.pi*180*u)*np.sin(np.pi*np.linspace(0,1,j-i))**.5*(.7+.3*np.abs(np.sin(u*28)))
sf.write('voice.wav',v,sr);print('total',f[-1]/30,'frames',int(f[-1]/30*24))
