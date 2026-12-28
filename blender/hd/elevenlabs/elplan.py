"""New voices (ElevenLabs) laid on the finished picture: where each line starts, how fast, and the caption times."""
import json,glob,shutil
R={}
for p in glob.glob('/tmp/claude-tool-results/*/toolu_*.txt'):
    try:d=json.load(open(p))
    except Exception:continue
    if not isinstance(d,dict):continue
    for m in d.get('media') or []:
        W=[];tag=0
        for w in m.get('words') or []:
            x=w['text']
            if x.startswith('['):tag=1
            if not tag:W.append((x,w['start'],w['end']))
            if x.endswith(']'):tag=0
        R[m['generation_id']]=W
ID=dict(milo1='bBGOiRWFNLoOWgdp3DZ9',milo2='e4OKCMzUJe8dZeCytKTY',milo3='Dpscgyw2oSiNFByKwUQD',mon1='1HpH9LUSNmEAsNQ6p41l',old1='spBhFHckrVzITSuYtZtM')
# shot(s), file, from, to, start on the picture, tempo, pitch
L=[((0,),'milo1',.05,2.52,.06,1.15,1),((1,),'milo1',3.14,6.02,2.28,1.25,1),((2,),'milo1',6.56,8.50,4.84,1.22,1),((3,),'milo1',8.80,10.60,6.46,1.22,1),((4,),'milo1',11.10,13.07,7.97,1.30,1),((5,),'milo1',13.40,15.04,9.94,1.25,1),((6,),'milo1',15.36,17.25,11.92,1.30,1),
((7,),'milo1',18.60,19.12,13.88,1.0,1),((7,),'milo1',19.56,19.92,14.47,1.0,1),((8,),'milo1',21.76,23.67,15.36,1.24,1),((9,),'old1',.07,2.25,16.98,1.35,1),((10,),'milo1',24.22,24.82,18.63,1.0,1),((11,),'milo1',26.00,27.50,19.60,1.10,1),((12,),'milo1',27.92,29.40,21.06,1.05,1),((13,),'milo1',30.05,30.87,22.56,1.0,1),((14,),'milo1',31.50,33.84,23.42,1.26,1),
((17,),'mon1',.17,3.50,31.80,1.50,1),((18,),'milo2',.10,.95,34.10,1.0,1.18),((22,),'milo3',.02,1.16,43.46,1.0,1.06),((23,),'milo3',1.82,2.55,45.53,1.0,1.06),((24,),'milo3',3.10,3.72,46.74,1.0,1.06),((25,),'mon1',4.60,5.94,47.82,1.0,1),((26,),'milo3',4.14,4.81,49.32,1.0,1.06),((26,),'milo3',4.99,6.16,50.03,1.0,1.06),((28,),'milo3',6.72,8.97,54.52,1.22,1.06),((29,),'milo3',9.38,10.81,56.46,1.05,1.06),((30,),'milo3',11.27,11.72,58.45,1.0,1.06)]
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];O={i:[w for w in T['words'] if F[i]-.02<=w[1]<F[i+1]-.001] for i in range(31)};use={i:0 for i in O};N=[]
for sh,f,a,b,s,k,_ in L:
    A=[w for w in R[ID[f]] if w[1]>=a-.25 and w[1]<b-.03];i=sh[0];o=O[i][use[i]:use[i]+len(A)];use[i]+=len(A);assert len(o)==len(A),(i,[w[0] for w in A],[w[0] for w in o])
    for w,q in zip(A,o):
        c=lambda z:s+(min(max(z,a),b)-a)/k
        N.append([q[0],round(c(w[1]),3),round(max(c(w[2]),c(w[1])+.08),3),q[3],q[4],i])
    print(i,f'{s:.2f}-{s+(b-a)/k:.2f}',' '.join(w[0] for w in A),'| shot',round(F[i],2),round(F[i+1],2))
assert all(use[i]==len(O[i]) for i in O),{i:(use[i],len(O[i])) for i in O if use[i]!=len(O[i])}
json.dump(dict(words=N),open('caps.json','w'));json.dump([l[1:] for l in L],open('lines.json','w'))
