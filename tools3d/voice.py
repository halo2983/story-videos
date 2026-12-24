import json,re,sys,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
st=json.load(open('story.json'));k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');out=[];W=[];t=0
for s in re.findall(r'[^.!?]+[.!?]+',' '.join(st['shots'])):
    a,sr=k.create(s.strip(),voice=st['voice'],speed=st['speed'],lang='en-us')
    nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-200):nz[-1]+900];d=len(a)/sr;w=s.split();c=[len(x)+2+(4 if x[-1] in ',' else 0) for x in w];p=0
    for x,n in zip(w,c):W.append([x,t+d*p/sum(c),t+d*(p+n)/sum(c)]);p+=n
    out+=[a,np.zeros(int(sr*st['gap']))];t+=d+st['gap']
out.append(np.zeros(int(sr*.7)));t+=.7;i=0;S=[]
for x in st['shots']:S.append(W[i][1]);i+=len(x.split())
S[0]=0;f=[round(s*30) for s in S]+[round(t*30)]
json.dump(dict(frames=f,words=W,total=f[-1]),open('timing.json','w'));sf.write('voice.wav',np.concatenate(out),sr)
print(f[-1]/30,'s avg',round(f[-1]/30/len(S),2),'max',max(b-a for a,b in zip(f,f[1:]))/30)
