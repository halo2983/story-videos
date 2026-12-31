"""Episode 11: where every line, shot and word lies (rec.json = word times of the ElevenLabs recordings)."""
import json,numpy as np,soundfile as sf
R=json.load(open('rec.json'))
REC=dict(m1=('M',R['m1']),m2=('M',R['m2']),g1=('G',R['g1']),o1=('E',R['o1']))
KEY='blinks first stone picks four sunglasses off taped bad tape statues pigeons bedtime blanket kid nine record up tired fine wind lightning onion move why blink?! dreams one step blinked did asleep here nine hundred told tucked sleeps closed show-off five minutes won\'t'.split()
P=[(3.00,[('m1',.03,3.12,.05,1.09)]),     #0 the owl over the roofs, Milo on the ridge
(1.95,[('m1',3.78,5.76,.04,1.08)]),       #1 the beams sweep over the town
(1.90,[('m1',6.27,8.22,.05,1.08)]),       #2 teacher in the beam
(0.95,[]),                                #3 blink: stone
(1.45,[('m1',8.88,10.38,.03,1.08)]),      #4 baker with sunglasses
(1.75,[('m1',10.99,11.93,.55,1.0)]),      #5 a claw as big as a door takes them off
(1.95,[('m1',12.43,14.52,.02,1.09)]),     #6 Rex, tape
(1.25,[('m1',14.80,15.64,.30,1.0)]),      #7 bad tape
(2.55,[('m1',16.0,18.68,.04,1.08)]),      #8 a square full of statues
(1.55,[('m1',18.72,20.22,.05,1.05)]),     #9 pigeons
(2.50,[('m1',20.75,23.40,.04,1.08)]),     #10 past my bedtime
(1.95,[('m1',23.44,25.36,.08,1.05)]),     #11 grandpa and the blanket
(2.35,[('g1',.18,2.32,.12,1.0)]),         #12 I've got this one
(1.75,[('m1',25.41,26.66,.60,1.12)]),     #13 the duel: nine seconds
(1.55,[('m1',26.74,27.66,.45,1.0)]),      #14 stone grandpa: the town record
(1.55,[('m1',28.40,29.70,.12,1.0)]),      #15 so I looked up
(3.15,[('o1',.36,3.36,.08,1.0)]),         #16 you look tired
(1.50,[('m2',.13,1.08,.25,1.0)]),         #17 I'm fine
(2.30,[('m2',1.64,3.18,.05,1.05)]),       #18 the wind
(1.55,[('m2',3.66,4.60,.05,1.0)]),        #19 lightning
(2.55,[('m2',5.09,6.55,.05,1.0)]),        #20 an onion
(1.60,[]),                                #21 she grabs the ground he stands on
(1.90,[]),                                #22 up through the clouds
(1.65,[('m2',6.84,7.82,.35,1.0)]),        #23 I didn't move
(2.85,[('o1',4.62,7.68,.05,1.10)]),       #24 why won't you blink
(1.30,[]),                                #25 she lets go
(1.55,[]),                                #26 she dives
(1.95,[]),                                #27 one centimetre
(3.70,[('m2',8.18,10.74,.05,1.06)]),      #28 aura
(1.95,[('m2',11.06,12.92,.05,1.04)]),     #29 one step
(1.80,[]),                                #30 bonk
(2.15,[]),                                #31 the eye, the tear
(1.50,[('m2',13.46,14.26,.50,1.0)]),      #32 she blinked
(2.20,[]),                                #33 the stone falls off, the sun comes
(1.75,[('m2',14.52,16.20,.05,1.03)]),     #34 everybody asked me
(1.55,[('m2',16.60,17.80,.10,1.0)]),      #35 I'd love to tell them
(2.15,[('m2',18.20,19.18,.35,1.0)]),      #36 I was asleep
(1.75,[('m2',19.44,20.86,.05,1.0)]),      #37 since about here
(2.80,[('m2',21.20,24.14,.04,1.08)]),     #38 nine hundred years
(1.65,[('m2',24.36,25.92,.03,1.03)]),     #39 nobody told her
(1.95,[('m2',26.12,27.62,.15,1.0)]),      #40 tucked her in
(2.80,[('o1',9.64,12.14,.12,1.0)]),       #41 five minutes
(3.25,[('m2',27.64,30.84,.05,1.02)]),     #42 with her eyes closed
(2.30,[('m2',30.92,31.80,.45,1.0)])]      #43 show-off
f=[0];words=[];L=[]
for i,(d,ls) in enumerate(P):
    t0=f[-1]/30
    for rec,a,b,s,k in ls:
        who,ws=REC[rec];L.append((rec,a,b,round(t0+s,3),k,1.0));q=[w for w in ws if w[1]>=a-.02 and w[1]<b]
        for x,p,r in q:words.append([x.replace('...',''),round(t0+s+(p-a)/k,3),round(t0+s+(min(r,b)-a)/k,3),x.lower().strip('.,') in KEY,who,i])
        e=s+(b-a)/k;print(i,f'{t0:.2f}+{d:.2f}',f'{s:.2f}-{e:.2f}','LATE' if e>d else '',' '.join(w[0] for w in q))
    f.append(f[-1]+round(d*30))
json.dump(dict(frames=f,words=words),open('timing.json','w'));json.dump(dict(words=words),open('caps.json','w'));json.dump(L,open('lines.json','w'))
json.dump([[r,a,b,next(i for i in range(len(P)) if f[i]/30<=t+1e-6<f[i+1]/30),0,k] for r,a,b,t,k,_ in L],open('/tmp/w/l.json','w'))
sr=24000;N=int((f[-1]/30+1)*sr);v=np.zeros(N)
for x,a,b,*_ in words:
    i,j=int(a*sr),int(max(b,a+.09)*sr);u=np.arange(j-i)/sr;v[i:j]+=.3*np.sin(2*np.pi*180*u)*np.sin(np.pi*np.linspace(0,1,j-i))**.5*(.7+.3*np.abs(np.sin(u*28)))
sf.write('voice.wav',v,sr);print('total',f[-1]/30,'frames',int(f[-1]/30*24))
