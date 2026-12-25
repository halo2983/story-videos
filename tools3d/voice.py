import json,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
st=json.load(open('story.json'));k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin');out=[];W=[];TK=[];F=[0];t=0;sr=24000
for sh in st['shots']:
    out.append(np.zeros(int(.08*sr)));t+=.08
    for who,text,pause in sh:
        if who=='SH':
            m=int(.8*sr);x=np.fft.rfft(np.random.default_rng(1).normal(size=m));f=np.fft.rfftfreq(m,1/sr);x*=1/(1+(1900/np.maximum(f,1))**6)/(1+(f/6500)**6);a=np.fft.irfft(x,m);a=a/abs(a).max()*.6*np.minimum(1,np.arange(m)/sr/.05)*np.minimum(1,(.8-np.arange(m)/sr)/.25);W.append(['SHHH',t,t+.8,True,who]);TK.append([who,t,t+.75]);out+=[a,np.zeros(int(pause*sr))];t+=.8+pause;continue
        v,sp,pt=st['voices'][who];P=re.findall(r'[^.!?]+[.!?]+',text)
        for j,s in enumerate(P):
            raw=s.split();a,_=k.create(s.replace('*','').strip(),voice=v,speed=sp,lang='en-gb' if v[0]=='b' else 'en-us')
            if pt!=1:a=np.interp(np.arange(0,len(a)-1,pt),np.arange(len(a)),a)
            nz=np.where(abs(a)>.012)[0];a=a[max(0,nz[0]-240):nz[-1]+1400];a=a/abs(a).max()*.85;d=len(a)/sr
            c=[len(x.strip('*'))+2+(4 if x[-1]==',' else 0) for x in raw];p=0
            for x,n in zip(raw,c):W.append([x.replace('*',''),t+d*p/sum(c),t+d*(p+n)/sum(c),'*' in x,who]);p+=n
            TK.append([who,t,t+d-.05]);out.append(a);t+=d;g=pause if j==len(P)-1 else .22;out.append(np.zeros(int(g*sr)));t+=g
    F.append(round(t*30))
json.dump(dict(frames=F,words=W,talk=TK,total=F[-1]),open('timing.json','w'));sf.write('voice.wav',np.concatenate(out),sr);print(F[-1]/30,[round((b-a)/30,1) for a,b in zip(F,F[1:])])
