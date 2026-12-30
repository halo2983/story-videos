"""Episode 9: where every line, shot and word lies. Times inside the ElevenLabs recordings come from their word lists (rec.json)."""
import json,numpy as np,soundfile as sf
R=json.load(open('rec.json'));
for w in R['g1']:
    if w[0]=='Wait!':w[1]=4.74
for w in R['m2']:
    if w[0]=='Behind':w[1]=8.74;w[2]=9.02
REC=dict(m1=('M',R['m1']),m2=('M',R['m2']),g1=('G',R['g1']),y1=('Y',R['y1']))
KEY='year beat one nobody ever same ten failed question strongest tower loses back horn gone late every had out behind birthday forever nine purpose wait told done neither blew good eleven again small everybody together nobody alone'.split()
P=[(2.55,[('m1',.02,2.68,.05,1.08)]),     #0 the giant over the town
(1.60,[('m1',2.80,4.44,.03,1.08)]),       #1 tiny Milo in front of the face
(1.30,[('m1',4.72,6.02,.04,1.10)]),       #2 one flick, a hero flies away
(2.50,[('m1',6.33,9.02,.04,1.10)]),       #3 nine calendars
(2.35,[('m1',9.27,11.74,.05,1.10)]),      #4 the cake, nine hats, the horn
(2.30,[('m1',11.98,14.50,.04,1.12)]),     #5 Rex and nine F
(1.45,[('m1',14.80,16.22,.06,1.08)]),     #6 the question
(2.40,[('m1',16.56,19.12,.05,1.12)]),     #7 grandpa lifts a car
(2.50,[('m1',19.14,21.94,.04,1.13)]),     #8 the tower
(2.10,[('m1',22.05,24.34,.04,1.12)]),     #9 he falls
(1.70,[('m1',24.45,26.34,.04,1.14)]),     #10 the armchair
(1.95,[('g1',.90,2.90,.02,1.05)]),        #11 ow my back
(1.95,[('m1',26.38,28.32,.10,1.06)]),     #12 Milo on top with a horn
(2.40,[]),                                #13 the clock wakes up
(2.30,[('y1',.16,2.50,.06,1.06)]),        #14 WHO wants me GONE
(2.05,[('m2',.17,2.31,.02,1.06)]),        #15 nine years late
(2.45,[('y1',3.62,6.34,.02,1.12)]),       #16 I am every day
(1.20,[]),                                #17 the sword through the roofs
(2.30,[]),                                #18 the horn stops it
(1.40,[('m2',3.36,4.69,.05,1.02)]),       #19 breathing out
(3.50,[('m2',5.78,7.42,.05,1.0)]),        #20 breathing in, aura
(1.40,[]),                                #21 up the blade
(1.50,[]),                                #22 between the hands
(1.45,[]),                                #23 the paper roll goes round him
(2.40,[]),                                #24 the great blow
(2.50,[('y1',7.45,8.06,.25,1.0),('y1',9.09,10.20,1.14,1.0)]),  #25 he never told you
(2.55,[('m2',8.67,11.66,-.037,1.18)]),      #26 the little doors
(2.10,[('m2',12.20,13.98,.08,1.04)]),     #27 I wish it was today forever
(2.80,[('m2',14.64,17.70,.05,1.12)]),     #28 he steps back
(1.55,[('m2',18.06,18.98,.45,1.0)]),      #29 on purpose
(1.05,[('g1',4.62,5.40,.227,1.0)]),        #30 wait
(2.60,[('g1',6.36,8.70,.10,1.0)]),        #31 not done with this one
(1.30,[('m2',20.0,20.94,.15,1.0)]),       #32 me neither
(2.10,[('m2',21.22,22.98,.03,1.06)]),     #33 we blew it together
(2.70,[('y1',11.66,13.52,.35,1.0)]),      #34 it was a good one
(1.95,[('m2',23.30,24.66,.35,1.04)]),     #35 fireworks, eleven
(1.45,[('m2',24.98,26.38,.05,1.06)]),     #36 Rex failed again
(2.20,[('m2',26.66,28.89,.05,1.08)]),     #37 the new year is small
(2.35,[('m2',28.92,31.30,.05,1.08)]),     #38 everybody counts
(3.10,[('m2',31.40,33.44,.20,1.0)])]      #39 nobody alone
f=[0];words=[];L=[]
for i,(d,ls) in enumerate(P):
    t0=f[-1]/30
    for rec,a,b,s,k in ls:
        who,ws=REC[rec];L.append((rec,a,b,round(t0+s,3),k,1.0));q=[w for w in ws if w[1]>=a-.02 and w[2]<=b+.12]
        for x,p,r in q:words.append([x,round(t0+s+(p-a)/k,3),round(t0+s+(r-a)/k,3),x.lower().strip('.,!?') in KEY or (i==20 and x=='in.'),who,i])
        e=s+(b-a)/k;print(i,f'{t0:.2f}+{d:.2f}',f'{s:.2f}-{e:.2f}','LATE' if e>d-.0 else '',' '.join(w[0] for w in q))
    f.append(f[-1]+round(d*30))
json.dump(dict(frames=f,words=words),open('timing.json','w'));json.dump(dict(words=words),open('caps.json','w'));json.dump(L,open('lines.json','w'))
sr=24000;N=int((f[-1]/30+1)*sr);v=np.zeros(N)
for x,a,b,*_ in words:
    i,j=int(a*sr),int(max(b,a+.09)*sr);u=np.arange(j-i)/sr;v[i:j]+=.3*np.sin(2*np.pi*180*u)*np.sin(np.pi*np.linspace(0,1,j-i))**.5*(.7+.3*np.abs(np.sin(u*28)))
sf.write('voice.wav',v,sr);print('total',f[-1]/30,'frames',int(f[-1]/30*24))
