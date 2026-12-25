import json,numpy as np,soundfile as sf
A=json.load(open('../s8/timing.json'));B=json.load(open('../s8b/timing.json'));va,sr=sf.read('../s8/voice.wav');vb,_=sf.read('../s8b/voice.wav')
O=[('a',0),('a',1),('a',2),('b',0),('b',1)]+[('a',i) for i in range(3,10)]+[('b',i) for i in range(2,8)]+[('a',i) for i in range(10,16)]+[('b',8),('b',9),('a',16),('b',10),('b',11),('b',12)]+[('a',i) for i in range(17,20)]
F=[0];W=[];V=[];L='';ID={}
for n,(s,i) in enumerate(O):
    T,v,d=(A,va,'s8') if s=='a' else (B,vb,'s8b');f0,f1=T['frames'][i],T['frames'][i+1];a,b=int(f0/30*sr),int(f1/30*sr);x=v[a:b];V.append(np.pad(x,(0,b-a-len(x))));ID[s+str(i)]=n
    for w in T['words']:
        if f0/30-.02<=w[1]<f1/30-.02:W.append([w[0],w[1]-f0/30+F[-1]/30,w[2]-f0/30+F[-1]/30]+w[3:]+[s+str(i)])
    F.append(F[-1]+f1-f0);L+=f"file '../{d}/v/{i:02d}_0.mp4'\n"
sf.write('voice.wav',np.concatenate(V),sr);open('l.txt','w').write(L)
json.dump(dict(frames=F,words=W,total=F[-1],id=ID),open('timing.json','w'));print(F[-1]/30,len(W))
