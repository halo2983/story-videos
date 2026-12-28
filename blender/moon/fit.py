import json,numpy as np,soundfile as sf
a=json.load(open('t0.json'));b=json.load(open('timing.json'));v,sr=sf.read('voice.wav');Fa=[x/30 for x in a['frames']];Fb=[x/30 for x in b['frames']];o=np.zeros(int(Fa[-1]*sr)+sr)
for k in range(len(Fa)-1):
    wa=[x for x in a['words'] if Fa[k]-.02<=x[1]<Fa[k+1]];wb=[x for x in b['words'] if Fb[k]-.02<=x[1]<Fb[k+1]]
    if not wb:continue
    s=max(Fb[k],wb[0][1]-.05);e=Fb[k+1];t=wa[0][1]-(wb[0][1]-s);n=int((e-s)*sr);seg=v[int(s*sr):int(s*sr)+n];i=int(t*sr);o[i:i+len(seg)]+=seg
    d=max(abs((x[1]-wa[0][1])-(y[1]-wb[0][1])) for x,y in zip(wa,wb))
    if d>.12:print('drift',k,round(d,2),len(wa),len(wb))
CUT=40.75;i=int(CUT*sr);print('at cut',abs(o[i-500:i+500]).max());o=np.concatenate([o[:i],np.zeros(sr),o[i:]]);sf.write('voice.wav',o,sr)
a['frames']=[f+30 if j>=27 else f for j,f in enumerate(a['frames'])];a['total']+=30
for w in a['words']:
    if w[1]>CUT:w[1]+=1;w[2]+=1
json.dump(a,open('timing.json','w'))
s=open('score.py').read();q="td=w(26,'color')-.10;riser(F[26],td-.08,[64,71],56,114)";assert q in s;s=s.replace(q,"td=40.62;riser(F[25],F[26],[64,71],56,84)").replace("O=td;boom(td,1.0)","O=td;boom(td,.8)");open('score.py','w').write(s)
s=open('mixdown.py').read()
for x,y in (("powup(w(26,'color')-.10,.7,.16,120,520);sparkle(w(26,'color')-.05,.06)","import aura;TH=40.62;AU,pre=aura.cue(TH-w(26,'color')+.10,root=40);fxa=np.zeros((N+6*sr,2));i0=int((TH-pre)*sr);fxa[i0:i0+len(AU)]+=AU[:len(fxa)-i0]"),("(F[26]+.6,th,1.12)","(TH+1,th,1.12)"),("g=np.convolve(g","g*=1-.93*np.clip(np.minimum((tt-(F[26]-.05))/.30,(TH-tt)/.004),0,1)\ng*=1-.45*np.clip(np.minimum((tt-TH)/.004,(TH+1.1-tt)/.5),0,1)\ng=np.convolve(g"),("fx[:N]*.9*(duck**.6)[:,None];","fx[:N]*.9*(duck**.6)[:,None]+fxa[:N]*1.15*(duck**.35)[:,None];")):
    assert s.count(x)==1,x;s=s.replace(x,y)
s=s.replace("wind(F[26],F[27],.10,.16,100,2000)","wind(TH+.4,F[27],.04,.16,100,2000)");open('mixdown.py','w').write(s)
