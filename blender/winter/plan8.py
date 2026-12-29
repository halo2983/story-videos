"""Episode 8: where every line, shot and word lies. Times inside the ElevenLabs recordings come from their word lists."""
import json,numpy as np,soundfile as sf
M1="In .08 .16 this .24 .32 town, .4 .76 when .88 1.04 winter 1.12 1.36 knocks, 1.4 1.92 you 2.08 2.24 don't 2.32 2.48 open 2.56 2.72 the 2.8 2.88 door. 3.0 3.3 He 3.968 4.0 starts 4.12 4.24 at 4.28 4.32 the 4.4 4.48 top 4.6 4.72 of 4.76 4.8 the 4.88 4.96 hill, 5.1 5.40 and 5.493 5.52 he 5.6 5.68 tries 5.88 6.08 every 6.16 6.4 house. 6.48 6.9 The 7.568 7.6 baker 7.707 7.92 pretends 8.0 8.32 to 8.4 8.44 be 8.48 8.56 bread. 8.70 9.0 The 9.568 9.6 teacher 9.76 9.92 says 10.0 10.24 she 10.32 10.4 moved. 10.5 10.85 Last 11.36 11.6 year, 11.68 11.95 Rex 12.14 12.36 opened. 12.44 12.82 He 13.2 13.24 gets 13.28 13.44 out 13.48 13.52 on 13.6 13.68 Thursday. 13.74 14.15 My 14.76 14.8 grandma 14.88 15.2 just 15.28 15.44 knits. 15.52 15.95 One 16.32 16.48 scarf. 16.56 17.05 Nine 17.33 17.55 years. 17.62 18.10 She 18.48 18.56 won't 18.64 18.8 say 18.88 18.96 who 19.04 19.12 it's 19.16 19.28 for. 19.34 19.62 And 20.14 20.24 tonight, 20.30 20.64 he 21.12 21.2 knocked 21.24 21.44 on 21.52 21.6 ours. 21.72 22.05"
M2="Sir. .20 .56 You're .90 .98 letting 1.04 1.2 the 1.28 1.32 cold 1.36 1.52 in. 1.56 1.74 Wait 2.38 2.52 here. 2.58 2.78 Hold 3.42 3.58 still. 3.66 4.0 I 4.62 4.74 said, 4.82 5.28 hold 5.46 5.76 still. 5.86 6.32 Ten 7.02 7.2 thousand 7.40 7.80 winters. 7.9 8.48 And 8.98 9.1 nobody 9.18 9.42 ever 9.5 9.66 asked 9.74 9.9 if 9.96 10.04 he 10.08 10.14 was 10.2 10.28 cold. 10.34 10.7 Now 11.34 11.52 he's 11.56 11.72 warm 11.8 11.92 by 12.0 12.08 March. 12.14 12.5 So 12.85 12.96 he 13.0 13.04 goes 13.12 13.28 home. 13.32 13.6 We 14.14 14.24 call 14.3 14.4 it 14.46 14.54 spring. 14.6 15.0"
G1="Milo. .37 .90 Get 1.42 1.54 the 1.6 1.68 door. 1.75 2.12 Hm. 3.87 4.13 Bit 4.71 4.88 short. 4.95 5.44 Milo. 6.82 7.52 Get 8.12 8.32 the 8.38 8.48 door. 8.56 9.08"
B1="Ten .2 .72 thousand .95 1.68 doors. 1.85 2.78 And 3.39 3.65 you 3.75 4.10 open? 4.25 5.0 I 5.56 5.92 AM 6.1 6.48 the 6.58 6.72 cold! 6.78 7.46 What 8.30 8.42 is 8.48 8.62 that? 8.70 9.12 Oh. 10.94 11.44 It's 12.52 12.72 warm. 12.8 13.30"
def W(s):
    q=s.split();return [(q[i],float(q[i+1]),float(q[i+2])) for i in range(0,len(q),3)]
REC=dict(m1=('M',W(M1)),m2=('M',W(M2)),g1=('G',W(G1)),w1=('W',W(B1)))
KEY='winter knocks open hill every bread moved rex opened thursday scarf nine who ours door doors cold wait still said warm short winters asked march home spring'.split()
# shot length, [(recording, from, to, start in the shot, tempo)]
P=[(3.30,[('m1',.02,3.32,.05,1.06)]),
(1.55,[('m1',3.84,5.44,.05,1.08)]),
(1.55,[('m1',5.44,6.96,.03,1.08)]),
(1.60,[('m1',7.45,9.05,.06,1.06)]),
(1.50,[('m1',9.48,10.92,.06,1.04)]),
(1.65,[('m1',11.27,12.88,.05,1.03)]),
(1.35,[('m1',13.12,14.22,.08,1.0)]),
(2.45,[('m1',14.68,17.12,.05,1.05)]),
(2.40,[('m1',17.26,19.70,.05,1.06)]),
(2.95,[('m1',20.08,22.12,.05,1.06)]),
(2.05,[('g1',.30,2.20,.08,1.0)]),
(2.30,[]),
(2.50,[('w1',.12,2.86,.08,1.15)]),
(1.65,[('w1',3.32,5.10,.05,1.14)]),
(1.80,[('m2',.12,1.82,.08,1.0)]),
(2.15,[('w1',5.46,7.60,.0,1.04)]),
(2.30,[]),
(1.75,[]),
(1.45,[('m2',2.30,2.86,.22,1.0)]),
(1.50,[]),
(1.75,[('m2',3.32,4.08,.80,1.0)]),
(1.10,[('w1',8.22,9.22,.06,1.0)]),
(1.10,[]),
(2.00,[]),
(3.15,[('m2',4.54,6.40,.05,1.0)]),
(1.45,[]),
(1.15,[]),
(1.35,[]),
(2.40,[]),
(1.95,[]),
(2.20,[('w1',10.86,11.54,1.30,1.0)]),
(1.80,[('w1',12.44,13.42,.40,1.0)]),
(2.00,[('g1',3.80,4.20,.10,1.0),('g1',4.62,5.52,.85,1.0)]),
(1.60,[('m2',6.94,8.54,.05,1.06)]),
(1.90,[('m2',8.90,10.76,.06,1.05)]),
(2.40,[('m2',11.27,13.66,.06,1.04)]),
(1.90,[('m2',14.07,15.06,.35,1.0)]),
(3.90,[('g1',6.74,9.16,1.05,1.0)])]
f=[0];words=[];L=[]
for i,(d,ls) in enumerate(P):
    t0=f[-1]/30
    for rec,a,b,s,k in ls:
        who,ws=REC[rec];L.append((rec,a,b,round(t0+s,3),k,1.0));q=[w for w in ws if w[1]>=a-.02 and w[2]<=b+.06]
        for x,p,r in q:words.append([x,round(t0+s+(p-a)/k,3),round(t0+s+(r-a)/k,3),x.lower().strip('.,!?') in KEY,who,i])
        e=s+(b-a)/k;print(i,f'{t0:.2f}+{d:.2f}',f'{s:.2f}-{e:.2f}','LATE' if e>d-.02 else '',' '.join(w[0] for w in q))
    f.append(f[-1]+round(d*30))
json.dump(dict(frames=f,words=words),open('timing.json','w'));json.dump(dict(words=words),open('caps.json','w'));json.dump(L,open('lines.json','w'))
sr=24000;N=int((f[-1]/30+1)*sr);v=np.zeros(N)
for x,a,b,*_ in words:
    i,j=int(a*sr),int(max(b,a+.09)*sr);u=np.arange(j-i)/sr;v[i:j]+=.3*np.sin(2*np.pi*180*u)*np.sin(np.pi*np.linspace(0,1,j-i))**.5*(.7+.3*np.abs(np.sin(u*28)))
sf.write('voice.wav',v,sr);print('total',f[-1]/30,'frames',int(f[-1]/30*24))
