"""Episode 10: where every line, shot and word lies (rec.json = word times of the ElevenLabs recordings)."""
import json,numpy as np,soundfile as sf
R=json.load(open('rec.json'))
REC=dict(m1=('M',R['m1']),m2=('M',R['m2']),g1=('G',R['g1']),e1=('E',R['e1']),e2=('E',R['e2']),r1=('R',R['r1']),b1=('B',R['b1']))
KEY='echo last word hello goodbye postcards best nine second words ours morning everything night every asleep mine silence how you asking me shouted lonely back about day tuesday goat milo grandpa kid the_ '.split()
P=[(2.75,[('m1',.03,2.98,.05,1.10)]),     #0 HELLO over tiny Milo
(1.05,[('m1',3.72,4.74,.02,1.06)]),       #1 the baker at the edge
(1.55,[('e1',.16,1.30,.10,1.0)]),         #2 HELLO comes back
(1.55,[('m1',5.06,6.66,.02,1.08)]),       #3 the teacher
(1.60,[('e1',2.24,3.46,.08,1.0)]),        #4 GOODBYE carries her off
(1.25,[('m1',6.98,8.28,.02,1.10)]),       #5 postcard
(1.90,[('m1',8.58,10.64,.03,1.12)]),      #6 Rex shouts
(1.35,[('e1',4.32,5.56,.06,1.0)]),        #7 THE BEST
(2.00,[('m1',10.96,13.06,.03,1.10)]),     #8 nine hours
(1.25,[('m1',13.36,14.40,.05,1.04)]),     #9 second place
(2.25,[('m1',14.64,16.92,.06,1.06)]),     #10 it ran out of words
(1.85,[('m1',17.14,18.92,.06,1.06)]),     #11 it climbs out over the town
(2.30,[]),                                #12 it breathes in, words fly out of the windows
(1.70,[('m1',18.96,20.84,.02,1.13)]),     #13 the baker's good morning
(1.90,[('m1',20.88,22.90,.02,1.12)]),     #14 everything Rex had
(2.70,[('g1',.10,.60,.10,1.0),('m1',22.96,25.0,.72,1.08)]),  #15 grandpa's good night
(1.75,[('m1',25.0,26.68,.12,1.06)]),      #16 he says it every night
(1.75,[('m1',26.68,28.24,.08,1.02)]),     #17 even when I'm asleep
(1.55,[('m2',.10,1.18,.25,1.0)]),         #18 that one's mine
(1.75,[('e1',6.36,7.16,.55,1.0)]),        #19 MINE
(1.10,[]),                                #20 M I N E on their way
(2.20,[]),                                #21 the pillow stops the M
(3.45,[('m2',2.72,4.88,.05,1.02)]),       #22 the color of silence, aura
(1.70,[]),                                #23 he runs up the letters
(1.60,[]),                                #24 the pillow breaks an O
(2.50,[]),                                #25 pillow high, the echo hides behind its ears
(2.05,[('m2',5.84,6.62,.85,1.0)]),        #26 how are you
(1.85,[('e1',8.64,10.24,.06,1.0)]),       #27 HOW ARE YOU
(1.90,[('m2',7.60,9.16,.15,1.0)]),        #28 no, I'm asking
(2.75,[('e2',.16,.86,1.55,1.0)]),         #29 me?
(2.45,[('m2',9.98,12.40,.04,1.04)]),      #30 they just shouted and left
(2.60,[('e2',2.56,4.84,.15,1.0)]),        #31 a bit lonely
(2.50,[('m2',12.98,14.48,.35,1.02)]),     #32 it gave everything back
(1.60,[('b1',2.44,3.76,.12,1.0)]),        #33 good morning (at midnight)
(2.60,[("r1",.10,1.60,.05,1.05),("e2",6.58,7.62,1.50,1.04)]), #34
(1.80,[('m2',15.14,16.78,.08,1.03)]),     #35 now it tells me about its day
(3.10,[('e2',8.72,11.70,.04,1.05)]),      #36 on Tuesday a goat fell in
(1.00,[('m2',16.98,17.72,.10,1.0)]),      #37 every day
(2.75,[('g1',2.80,4.08,.15,1.0),('m2',18.63,19.58,1.62,1.0)]), #38 good night kid, good night grandpa
(2.55,[('m2',20.49,22.80,.10,1.0)]),      #39 the last word
(3.00,[('e2',14.32,15.76,.50,1.0)])]      #40 good night Milo
f=[0];words=[];L=[]
for i,(d,ls) in enumerate(P):
    t0=f[-1]/30
    for rec,a,b,s,k in ls:
        who,ws=REC[rec];L.append((rec,a,b,round(t0+s,3),k,1.0));q=[w for w in ws if w[1]>=a-.02 and w[1]<b]
        for x,p,r in q:words.append([x.replace('...',''),round(t0+s+(p-a)/k,3),round(t0+s+(min(r,b)-a)/k,3),x.lower().strip('.,!?') in KEY,who,i])
        e=s+(b-a)/k;print(i,f'{t0:.2f}+{d:.2f}',f'{s:.2f}-{e:.2f}','LATE' if e>d else '',' '.join(w[0] for w in q))
    f.append(f[-1]+round(d*30))
json.dump(dict(frames=f,words=words),open('timing.json','w'));json.dump(dict(words=words),open('caps.json','w'));json.dump(L,open('lines.json','w'))
sr=24000;N=int((f[-1]/30+1)*sr);v=np.zeros(N)
for x,a,b,*_ in words:
    i,j=int(a*sr),int(max(b,a+.09)*sr);u=np.arange(j-i)/sr;v[i:j]+=.3*np.sin(2*np.pi*180*u)*np.sin(np.pi*np.linspace(0,1,j-i))**.5*(.7+.3*np.abs(np.sin(u*28)))
sf.write('voice.wav',v,sr);print('total',f[-1]/30,'frames',int(f[-1]/30*24))
