"""Story video maker. python3 make.py story.json out.mp4 [--still]
story.json: {title, voice, speed, scenes:[{text, zoom:[from,to], rain:0-1, flash:[seconds], layers:[{svg, depth, mode:"normal|add", anim:"none|pulse|blink|flicker|bob"}]}]}
Each svg is the inside of a 1080x1920 drawing; art should run past the edges (-120..1200, -200..2120)."""
import sys,json,os,subprocess,math,re
import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ProcessPoolExecutor
W,H,FPS,PAD=1080,1920,30,110
FONT=next(p for p in ['/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf','/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'] if os.path.exists(p))
def svg(inner,name,defs=''):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{-PAD} {-PAD} {W+2*PAD} {H+2*PAD}" width="{W+2*PAD}" height="{H+2*PAD}"><defs>{defs}</defs>{inner}</svg>'
    open(name+'.svg','w').write(s);subprocess.run(['rsvg-convert',name+'.svg','-o',name+'.png'],check=True)
    im=cv2.imread(name+'.png',cv2.IMREAD_UNCHANGED)
    if im.shape[2]==3:im=cv2.cvtColor(im,cv2.COLOR_BGR2BGRA)
    a=cv2.cvtColor(im[:,:,3],cv2.COLOR_GRAY2BGR);return cv2.multiply(im[:,:,:3],a,scale=1/255),255-a
def speech(st):
    """One narration for the whole story; each shot starts on its first word."""
    from kokoro_onnx import Kokoro
    k=Kokoro('kokoro-v1.0.int8.onnx','voices-v1.0.bin');out=[];sr=24000;t=0;W_=[];gap=st.get('gap',.09)
    for s in re.findall(r'[^.!?]+[.!?]+',' '.join(x['text'] for x in st['scenes'])):
        a,sr=k.create(s.strip(),voice=st.get('voice','am_michael'),speed=st.get('speed',1.3),lang='en-us')
        nz=np.where(abs(a)>.01)[0];a=a[max(0,nz[0]-200):nz[-1]+700]
        w=s.split();c=[len(x)+2+(4 if x[-1] in ',;:' else 0) for x in w];d=len(a)/sr;p=0
        for x,n in zip(w,c):W_.append((x,t+d*p/sum(c),t+d*(p+n)/sum(c)));p+=n
        out+=[a,np.zeros(int(sr*gap))];t+=d+gap
    out.append(np.zeros(int(sr*.6)));t+=.6;starts=[];n=0
    for x in st['scenes']:starts.append(n);n+=len(x['text'].split())
    assert n==len(W_),(n,len(W_))
    f=[0]+[round(W_[i][1]*FPS) for i in starts[1:]]+[round(t*FPS)]
    ch=[(f[i+1]-f[i],[(x,p-f[i]/FPS,q-f[i]/FPS) for x,p,q in W_[starts[i]:(starts+[n])[i+1]]]) for i in range(len(starts))]
    return np.concatenate(out),sr,ch
def bed(n,sr,cuts):
    """dry plucked bass line plus a soft tick on every cut"""
    o=np.zeros(n+sr);b=60/126/2;pat=[0,None,7,None,3,None,7,10,-2,None,5,None,2,None,5,8]
    for j in range(int(n/sr/b)):
        q=pat[j%16]
        if q is None:continue
        f=110*2**(q/12);tt=np.arange(int(sr*.32))/sr;v=(np.sin(2*np.pi*f*tt)+.5*np.sin(4*np.pi*f*tt)+.25*np.sin(6*np.pi*f*tt))*np.exp(-tt*13)*.085;i=int(j*b*sr);o[i:i+len(v)]+=v
    r=np.random.default_rng(2);tt=np.arange(int(sr*.05))/sr
    for c in cuts[1:]:i=int(c*sr);o[i:i+len(tt)]+=r.normal(size=len(tt))*np.exp(-tt*110)*.05
    return o[:n]
def caption(words):
    """groups of up to 3 words; one image per active word"""
    f=ImageFont.truetype(FONT,92);G=[];g=[]
    for w in words:
        g.append(w)
        if len(g)==3 or w[0][-1] in '.!?,':G.append(g);g=[]
    if g:G.append(g)
    res=[]
    for gi,g in enumerate(G):
        for i,(x,a,b) in enumerate(g):
            im=Image.new('RGBA',(W,300));d=ImageDraw.Draw(im);tx=[y[0] for y in g];sp=24
            L=[d.textlength(y,font=f) for y in tx];lines=[[]];cw=0
            for j,l in enumerate(L):
                if lines[-1] and cw+sp+l>930:lines.append([]);cw=0
                lines[-1].append(j);cw+=l+sp
            for li,ln in enumerate(lines):
                X=(W-sum(L[j] for j in ln)-sp*(len(ln)-1))/2
                for j in ln:d.text((X,20+li*112),tx[j],font=f,fill=(255,214,64) if j==i else (255,255,255),stroke_width=9,stroke_fill=(10,10,18));X+=L[j]+sp
            m=np.array(im);al=cv2.cvtColor(m[:,:,3],cv2.COLOR_GRAY2BGR)
            end=g[i+1][1] if i+1<len(g) else (G[gi+1][0][1] if gi+1<len(G) else b+.4)
            res.append((a,end,cv2.multiply(cv2.cvtColor(m[:,:,:3],cv2.COLOR_RGB2BGR),al,scale=1/255),255-al))
    return res
def scene(job):
    cv2.setNumThreads(1);i,sc,n,words,defs,still=job
    L=[(*svg(l['svg'],f'w/s{i}_{j}',defs),l) for j,l in enumerate(sc['layers'])];cap=caption(words)
    z0,z1=sc.get('zoom',[1.0,1.07]);rain=sc.get('rain',0);tile=None
    if rain:
        r=np.random.default_rng(i);tile=np.zeros((H,W,3),np.uint8)
        for _ in range(int(420*rain)):
            x,y,l=r.integers(0,W),r.integers(0,H),r.integers(40,110);c=int(r.integers(40,110))
            for dy in(0,-H):cv2.line(tile,(int(x),int(y+dy)),(int(x-l*.18),int(y+dy+l)),(c,c,int(c*.85)),2,cv2.LINE_AA)
    p=None;out=f'w/s{i}.mp4'
    if not still:p=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -crf 20 -preset veryfast -pix_fmt yuv420p w/t{i}.mp4'.split(),stdin=subprocess.PIPE)
    for k in ([int(n*.6)] if still else range(n)):
        t=k/FPS;u=k/max(1,n-1);e=1-(1-u)**3;F=np.zeros((H,W,3),np.uint8)
        for c,a,l in L:
            d=l.get('depth',.5);z=1+(z0+(z1-z0)*e-1)*(.4+1.2*d);dy=(9*math.sin(t*1.6)*d if l.get('anim')=='bob' else 0);dx=(e-.5)*50*d*(1 if i%2 else -1)
            M=np.float32([[z,0,W/2-z*(W/2+PAD)+dx],[0,z,H*.5-z*(H*.5+PAD)+dy]]);c2=cv2.warpAffine(c,M,(W,H),flags=cv2.INTER_LINEAR)
            if l.get('mode')=='add':
                g={'pulse':.75+.25*math.sin(t*2.6),'blink':1.0 if (t%1.6)<.28 or .5<(t%1.6)<.78 else .12,'flicker':.8+.12*math.sin(t*17)+.08*math.sin(t*29)}.get(l.get('anim'),1)
                F=cv2.addWeighted(F,1,c2,g,0)
            else:F=cv2.add(cv2.multiply(F,cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=(255,)*3),scale=1/255),c2)
        if rain:F=cv2.add(F,np.roll(tile,(int(t*2100)%H),0))
        for q in sc.get('flash',[]):
            if 0<=t-q<.45:F=cv2.add(F,(np.full_like(F,int(130*(1-(t-q)/.45)*(1 if (t-q)<.1 or (t-q)>.16 else .2)))))
        for a,b,c,al in cap:
            if a<=t<b:F[1230:1530]=cv2.add(cv2.multiply(F[1230:1530],al,scale=1/255),c)
        if still:cv2.imwrite(f'w/still{i}.jpg',cv2.resize(F,(360,640),interpolation=cv2.INTER_AREA))
        else:p.stdin.write(F.tobytes())
    if p:
        p.stdin.close()
        if p.wait():raise SystemExit('encode failed')
        os.rename(f'w/t{i}.mp4',out)
    return i
if __name__=='__main__':
    import soundfile as sf,pickle
    st=json.load(open(sys.argv[1]));still='--still' in sys.argv;os.makedirs('w',exist_ok=True)
    sig=json.dumps([st.get('voice'),st.get('speed'),[s['text'] for s in st['scenes']]])
    if os.path.exists('w/voice.pkl') and pickle.load(open('w/voice.pkl','rb'))[0]==sig:_,au,sr,ch=pickle.load(open('w/voice.pkl','rb'))
    else:au,sr,ch=speech(st);pickle.dump((sig,au,sr,ch),open('w/voice.pkl','wb'))
    total=sum(c[0] for c in ch)/FPS;print('seconds',total,'shots',len(ch),'average',round(total/len(ch),2),'longest',max(c[0] for c in ch)/FPS)
    with ProcessPoolExecutor(2) as ex:list(ex.map(scene,[(i,s,ch[i][0],ch[i][1],st.get('defs',''),still) for i,s in enumerate(st['scenes'])]))
    if still:I=[cv2.resize(cv2.imread(f'w/still{i}.jpg'),(225,400)) for i in range(len(ch))];I+=[I[0]*0]*(-len(I)%10);cv2.imwrite('w/sheet.jpg',cv2.vconcat([cv2.hconcat(I[i:i+10]) for i in range(0,len(I),10)]));sys.exit()
    m=au/abs(au).max()*.85+bed(len(au),sr,np.cumsum([0]+[c[0] for c in ch])/FPS);sf.write('w/a.wav',np.clip(m,-1,1),sr)
    open('w/l.txt','w').write(''.join(f"file 's{i}.mp4'\n" for i in range(len(ch))))
    subprocess.run(f'ffmpeg -y -loglevel error -f concat -i w/l.txt -i w/a.wav -map 0:v -map 1:a -c:v copy -af loudnorm=I=-15:TP=-1.5 -ar 44100 -c:a aac -b:a 160k -shortest -movflags +faststart {sys.argv[2]}'.split(),check=True)
