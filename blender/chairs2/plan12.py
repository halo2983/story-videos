"""Too Many Chairs, part 2"""
import json,numpy as np,soundfile as sf
R=json.load(open('rec.json'));R={k:[w for w in v if '[' not in w[0] and ']' not in w[0] and w[0] not in('paced','pause')] for k,v in R.items()}
REC=dict(n1=('M',R['n1']),n2=('M',R['n2']),j2=('J',R['j2']),r2=('R',R['r2']),g2=('G',R['g2']))
KEY="missing them moth forget flake boy enough you sister sweater bed nine years school breakfast cocoa rex well hear name look hands hundred forty three hands don't threads tied wool one thread grandpa hungry chairs finally lamps ran sleeve short two third anyway sweet her see come gold hat june best disappear nobody us".split()
P=[(2.30,[('n1',.07,2.12,.05,1.03)]),            #0 nobody goes missing
(2.10,[('n1',2.60,3.55,.10,1.0)]),               #1 you just can't see them (WOW: every chair is taken)
(3.05,[('n1',4.20,7.43,.03,1.08)]),              #2 last night a giant moth
(1.45,[('n1',8.06,9.32,.08,1.0)]),               #3 one flake
(2.25,[('n1',9.87,12.08,.04,1.02)]),             #4 my own grandpa
(1.65,[('j2',.03,1.45,.15,1.0)]),                #5 took you long enough
(1.00,[('n1',12.65,13.48,.10,1.0)]),             #6 who are you
(2.65,[('j2',2.01,4.60,.03,1.0)]),               #7 your sister, I made that sweater
(1.35,[('n1',14.02,15.11,.12,1.0)]),             #8 I don't have a sister
(2.45,[('j2',5.13,7.55,.03,1.0)]),               #9 a whole other bed
(2.60,[('n1',15.63,18.30,.02,1.05)]),            #10 nine years (snoring)
(1.10,[('n1',18.71,19.40,.22,1.0)]),             #11 at school
(1.55,[('n1',19.86,20.70,.18,1.0)]),             #12 at breakfast
(2.40,[('j2',7.99,10.32,.03,1.0)]),              #13 who was drinking the cocoa
(2.60,[('r2',.04,2.58,.04,1.0)]),                #14 hello, it's me, Rex
(1.00,[('r2',2.86,3.74,.05,1.0)]),               #15 REX
(1.60,[('n1',21.26,22.47,.25,1.0)]),             #16 taking it well
(1.35,[('n1',23.06,24.25,.08,1.0)]),             #17 why can't they hear us
(1.90,[('j2',10.84,12.70,.02,1.0)]),             #18 first they forget your name
(1.70,[('j2',13.18,14.68,.06,1.0)]),             #19 then they forget to look
(1.45,[('j2',15.31,16.63,.08,1.0)]),             #20 but watch their hands
(1.95,[('n1',24.69,26.49,.05,1.0)]),             #21 the baker still bakes
(1.90,[('n1',26.81,28.62,.04,1.0)]),             #22 counts to forty
(2.30,[('n1',28.98,31.23,.04,1.0)]),             #23 three cocoas
(2.25,[('j2',17.24,19.28,.08,1.0)]),             #24 heads forget, hands don't
(1.80,[('n2',.07,1.53,.06,1.0)]),                #25 she showed me the threads
(3.00,[('j2',19.85,22.66,.08,1.0)]),             #26 tied to them (WOW: threads)
(1.95,[('j2',23.18,24.89,.10,1.0)]),             #27 moths eat wool
(2.85,[('n2',2.03,4.86,.04,1.03)]),              #28 only one thread left
(1.30,[('n2',5.37,6.34,.10,1.0)]),               #29 my grandpa
(2.60,[('n2',6.90,8.97,.20,1.0)]),               #30 the moth was still hungry
(1.75,[('j2',25.35,26.86,.08,1.0)]),             #31 Rex! chairs!
(1.05,[('r2',4.33,5.28,.05,1.0)]),               #32 finally
(1.70,[]),                                       #33 chairs fly at the moth
(1.60,[]),                                       #34 one flap: all of them come back
(2.50,[]),                                       #35 aura
(2.05,[('j2',27.20,29.02,.12,1.0)]),             #36 it's a MOTH
(1.40,[]),                                       #37 its head turns; two lamps in its eyes
(2.25,[('n2',9.51,11.43,.12,1.0)]),              #38 right. moths like lamps
(1.20,[('n2',11.95,12.72,.18,1.0)]),             #39 so I ran
(2.20,[]),                                       #40 on the thread, from the side
(2.10,[]),                                       #41 from the front, the moth behind him
(1.50,[]),                                       #42 the thread bends, breaks
(1.50,[]),                                       #43 he dives for the end
(2.25,[('n2',13.21,15.01,.25,1.0)]),             #44 one sleeve too short
(2.55,[('n2',15.56,17.97,.04,1.0)]),             #45 two cocoas
(2.55,[('g2',.15,2.28,.12,1.0)]),                #46 no. one more
(2.00,[('n2',18.39,20.27,.03,1.0)]),             #47 his hands made the third one
(1.85,[('g2',3.35,5.03,.06,1.0)]),               #48 I don't know who you are
(1.90,[('g2',5.83,7.51,.08,1.0)]),               #49 you like it sweet
(1.45,[('n2',20.72,21.93,.10,1.0)]),             #50 he looked right at her
(1.45,[('n2',22.36,23.23,.18,1.0)]),             #51 he couldn't see her
(2.10,[('g2',9.27,10.95,.25,1.0)]),              #52 fine. then I'll come to you
(2.75,[('n2',23.61,26.24,.04,1.0)]),             #53 out into the gold, without his hat
(2.30,[]),                                       #54 he smiles and turns to gold
(2.20,[('g2',11.70,13.35,.35,1.0)]),             #55 there you are, June bug
(2.50,[('n2',26.66,28.76,.20,1.0)]),             #56 the best moment of my life
(2.10,[('n2',29.16,30.97,.10,1.0)]),             #57 the chairs started to disappear
(5.20,[('n2',31.27,34.36,.10,1.0)])]             #58 nobody left; PART 3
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
