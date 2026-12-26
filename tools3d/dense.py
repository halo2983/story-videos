"""dense.py: rebuild a video with a faster narrator and more content.
Reads dense.json {speed:{voice:x}, lines:{"3":[[who,text,pause],...]}, new:[{after:3, lines:[...], code:"(sc,c)=>{...}", cue:"..."}]} from the current folder.
In new code and cues, @ stands for the shot's own number."""
import json,re,shutil,os
D=json.load(open('dense.json'))
for f in('story.json','shots.js','cues.py'):
    b='slow_'+f
    if not os.path.exists(b):shutil.copy(f,b)
s=json.load(open('slow_story.json'));js=open('slow_shots.js').read();cu=open('slow_cues.py').read()
n=len(s['shots']);aft={};order=[]
for k,x in enumerate(D.get('new',[])):aft.setdefault(x['after'],[]).append(k)
for i in range(-1,n):
    if i>=0:order.append(('o',i))
    for k in aft.get(i,[]):order.append(('n',k))
new={v:i for i,v in enumerate(order)};m={i:new[('o',i)] for i in range(n)}
a=js.index('export const S=[');head=js[:a];body=js[a+len('export const S=['):];z=body.rindex('\n];');tail=body[z+3:];body=body[:z]
P=re.split(r'\n(?=// ?\d+\b)',body);P=[p for p in P if p.strip()]
# lines that begin with ...[ (several shots made by one map) are not supported here
assert len(P)==n,(len(P),n)
ren=lambda t:re.sub(r'\bat\((\d+),',lambda q:f'at({m[int(q[1])]},',t)
out=[]
for typ,i in order:
    if typ=='o':t=ren(P[i]).rstrip();t=t if t.endswith(',') else t+','
    else:t=f"// {new[('n',i)]} new\n"+D['new'][i]['code'].replace('@',str(new[('n',i)])).strip().rstrip(',')+','
    out.append(re.sub(r'^// ?\d+',f'// {new[(typ,i)]}',t))
open('shots.js','w').write(head+(D.get('head','')+'\n')+'export const S=[\n'+'\n'.join(out)+'\n];'+tail)
ps=D.get('pause',.5)
sh=[]
for typ,i in order:
    L=D['lines'].get(str(i),s['shots'][i]) if typ=='o' else D['new'][i]['lines']
    sh.append([[w,x,round(max(.1,p*ps),3) if len(L[0])>2 else .2] for w,x,p in L])
s['shots']=sh;s['deep']=[m[i] for i in s.get('deep',[])];s['gap']=D.get('gap',.1)
for v,x in s['voices'].items():x[1]=round(x[1]*D.get('speed',{}).get(v,D.get('all',1.2)),3)
json.dump(s,open('story.json','w'),indent=0)
cu=re.sub(r'\b(S|Z)\((\d+)\)',lambda q:f'{q[1]}({m[int(q[2])]})',cu);cu=re.sub(r'\bwt\((\d+),',lambda q:f'wt({m[int(q[1])]},',cu)
for i,x in enumerate(D.get('new',[])):
    if x.get('cue'):cu+='\n'+x['cue'].replace('@',str(new[('n',i)]))
open('cues.py','w').write(cu+'\n');print('shots',len(order))
