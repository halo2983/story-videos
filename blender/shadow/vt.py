import sys;sys.path.insert(0,'/home/claude/asr');import tts,numpy as np,soundfile as sf
def f0(a,sr):
    P=[]
    for i in range(0,len(a)-2048,1024):
        x=a[i:i+2048];
        if np.abs(x).max()<.05:continue
        r=np.correlate(x,x,'full')[2047:];lo,hi=sr//400,sr//60;k=lo+np.argmax(r[lo:hi]);
        if r[k]>.4*r[0]:P.append(sr/k)
    return np.median(P) if P else 0
for s in range(10):
    a,sr=tts.say('Send me your strongest fighter! What is wrong with my feather?',s,1.0);a=np.asarray(a);print(s,round(f0(a,sr)),round(len(a)/sr,2));
for t in('Aah.','Ahh! Ahh!','Aaah.','Choo!','Achoo!','Ah, ah, ah.'):
    a,sr=tts.say(t,5,1.0);a=np.asarray(a);print(t,len(a)/sr,abs(a).max() if len(a) else 0);sf.write('/tmp/v_%s.wav'%t.strip('.!, ').replace(', ','_').replace('! ','_'),a,sr)
