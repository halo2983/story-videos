import json,re,numpy as np,soundfile as sf
import sys;sys.path.insert(0,'/home/claude/asr');import tts
import subprocess
def stretch(a,k):
    sf.write('/tmp/s.wav',a,44100);subprocess.run(['ffmpeg','-y','-loglevel','error','-i','/tmp/s.wav','-af',f'rubberband=tempo={k}:transients=crisp:detector=percussive:window=short','/tmp/s2.wav'],check=False) ;return sf.read('/tmp/s2.wav')[0]
st=json.load(open('story.json'));k=None;out=[];W=[];TK=[];F=[0];t=0;sr=44100
for sh in st['shots']:
    out.append(np.zeros(int(.08*sr)));t+=.08
    for who,text,pause in sh:
        if who is None:out.append(np.zeros(int(pause*sr)));t+=pause;continue
        if who=='SH':
            m=int(.8*sr);x=np.fft.rfft(np.random.default_rng(1).normal(size=m));f=np.fft.rfftfreq(m,1/sr);x*=1/(1+(1900/np.maximum(f,1))**6)/(1+(f/6500)**6);a=np.fft.irfft(x,m);a=a/abs(a).max()*.6*np.minimum(1,np.arange(m)/sr/.05)*np.minimum(1,(.8-np.arange(m)/sr)/.25);W.append(['SHHH',t,t+.8,True,who]);TK.append([who,t,t+.75]);out+=[a,np.zeros(int(pause*sr))];t+=.8+pause;continue
        v,sp,pt=st['voices'][who];P=re.findall(r'[^.!?]+[.!?]+',text)
        for j,s in enumerate(P):
            raw=s.split();q=s.replace('*','').strip()
            for z in range(6):
                a,_=tts.say(q if z%2==0 else q.rstrip('.!')+'!',v,min(sp,1.08)*(1-.04*z));a=np.asarray(a,dtype=float)
                if len(a) and abs(a).max()>.05 and (abs(a)>.03).mean()>.15:break
                print('retry',q)
            if sp>1.08:a=stretch(a,sp/1.08)
            if pt!=1:a=np.interp(np.arange(0,len(a)-1,pt),np.arange(len(a)),a)
            nz=np.where(abs(a)>.012)[0];a=a[max(0,nz[0]-int(.01*sr)):nz[-1]+int(.06*sr)];a=a/abs(a).max()*.85;d=len(a)/sr
            c=[len(x.strip('*'))+2+(4 if x[-1]==',' else 0) for x in raw];p=0
            for x,n in zip(raw,c):W.append([x.replace('*',''),t+d*p/sum(c),t+d*(p+n)/sum(c),'*' in x,who]);p+=n
            TK.append([who,t,t+d-.05]);out.append(a);t+=d;g=pause if j==len(P)-1 else st.get('gap',.22);out.append(np.zeros(int(g*sr)));t+=g
    F.append(round(t*30))
json.dump(dict(frames=F,words=W,talk=TK,total=F[-1]),open('timing.json','w'));sf.write('voice.wav',np.concatenate(out),sr);print(F[-1]/30,[round((b-a)/30,1) for a,b in zip(F,F[1:])])
