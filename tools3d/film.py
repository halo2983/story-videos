import asyncio,base64,json,sys,time,os,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from playwright.async_api import async_playwright
T=json.load(open('timing.json'));F=T['frames'];N=len(F)-1;W,H=1080,1920;still='--still' in sys.argv;only=[int(x) for a in sys.argv if a.startswith('only=') for x in a[5:].split(',')] or range(N)
RW,RH=(1080,1920)
fp='fredoka.ttf'
def font(z):
    f=ImageFont.truetype(fp,z)
    try:f.set_variation_by_axes([700,100] if len(f.get_variation_axes())>1 else [700])
    except Exception:pass
    return f
PINK=(255,70,150)
def word(x,key=0):
    x=x.upper().rstrip(',.!');z=150;ft=lambda z:ImageFont.truetype('fredoka.ttf',z);f=ft(z)
    while f.getlength(x)>900:z-=4;f=ft(z)
    im=Image.new('RGBA',(W,240));d=ImageDraw.Draw(im);d.text((W/2,126),x,font=f,anchor='mm',fill=(8,6,10,255),stroke_width=20,stroke_fill=(8,6,10,255));d.text((W/2,118),x,font=f,anchor='mm',fill='white',stroke_width=17,stroke_fill=(8,6,10,255));d.text((W/2,118),x,font=f,anchor='mm',fill='white',stroke_width=4,stroke_fill='white');return cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA)
def mfont(z):
    f=ImageFont.truetype(MF,z)
    try:f.set_variation_by_axes([900])
    except Exception:pass
    return f
MF='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
Wd=[(a,b,word(x,q)) for x,a,b,q,_ in T['words']]
def tag(x):
    im=Image.new('RGBA',(W,90));d=ImageDraw.Draw(im);d.text((W/2,45),x,font=mfont(40),anchor='mm',fill=PINK,stroke_width=6,stroke_fill=(16,10,14,255));return cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA)
CFG=json.load(open('overlay.json'));TAG={i:tag(t) for k,t in CFG['tags'].items() for i in ([int(k)] if '-' not in k else range(int(k.split('-')[0]),int(k.split('-')[1])+1))}
def meter(m,t):
    im=Image.new('RGBA',(W*2,560),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((200,60,W*2-200,500),70,fill=(255,255,255,250),outline=PINK,width=8);d.text((W,175),m['text'],font=mfont(104),anchor='mm',fill=PINK)
    p=float(np.interp(t,[q[0] for q in m['keys']],[q[1] for q in m['keys']]));d.rounded_rectangle((300,300,1560,400),50,fill=(255,214,230));
    if p>1:d.rounded_rectangle((300,300,300+max(100,1260*p/100),400),50,fill=PINK)
    d.text((1720,350),f'{round(p)}%',font=mfont(92),anchor='mm',fill=(20,14,18));q=min(1,t/.22);s=.6+.4*(1-(1-q)**3)+.06*np.sin(q*np.pi)
    im=cv2.cvtColor(np.array(im.resize((W,280),Image.LANCZOS)),cv2.COLOR_RGBA2BGRA);return cv2.warpAffine(im,cv2.getRotationMatrix2D((W/2,140),0,s),(W,280))
def over(im,m,y):
    al=cv2.cvtColor(m[:,:,3],cv2.COLOR_GRAY2BGR);r=im[y:y+m.shape[0]];im[y:y+m.shape[0]]=cv2.add(cv2.multiply(r,255-al,scale=1/255),cv2.multiply(m[:,:,:3],al,scale=1/255))
SA=np.uint8(np.clip(np.arange(256)*1.05,0,255));EL=np.uint8(np.clip((np.arange(256)-14)*9,0,235));AL=np.uint8(np.clip((np.arange(256)-20)*1.35,0,255));DW,DH=270,480;DEEP={0,1,5,7,10,14,15,16,17,18,19,24,25,26,27,29}
V=None
def grade(im,t,d,fx,deep,si=0,st=0):
    global V
    if im.shape[1]!=W:im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
    # smooth jagged edges
    y=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);e=cv2.LUT(cv2.dilate(cv2.convertScaleAbs(cv2.Laplacian(y,cv2.CV_16S,ksize=1)),None),EL);e=cv2.cvtColor(e,cv2.COLOR_GRAY2BGR);im=cv2.add(cv2.multiply(im,255-e,scale=1/255),cv2.multiply(cv2.GaussianBlur(im,(3,3),.85),e,scale=1/255))
    # soft contact shadows from depth
    ld=np.log(d);hd=cv2.GaussianBlur(ld,(0,0),7);a1=ld-hd;a2=ld-cv2.GaussianBlur(ld,(0,0),2.2);ao=np.clip(a1*2,0,.2)*np.clip(1.6-a1*7,0,1)+np.clip(a2*2.2,0,.16)*np.clip(1.6-a2*9,0,1);ao=ao*np.clip((42-d)/12,0,1);ao=cv2.GaussianBlur(np.float32(ao),(0,0),1.0)
    A=cv2.resize(np.uint8(255*(1-np.clip(ao,0,.6))),(W,H),interpolation=cv2.INTER_LINEAR);im=cv2.multiply(im,cv2.cvtColor(A,cv2.COLOR_GRAY2BGR),scale=1/255)
    # focus on what is in the middle, blur what is far behind or very close
    z=float(np.percentile(d[150:330,80:190],22));co=np.clip(np.abs(1-z/d)*1.25-.22,0,1)*(.12 if deep else .7);co=cv2.GaussianBlur(np.float32(co),(0,0),2.5)
    h2=cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA);bl=cv2.resize(cv2.GaussianBlur(cv2.GaussianBlur(h2,(0,0),3),(0,0),4),(W,H));m8=cv2.cvtColor(cv2.resize(np.uint8(co*255),(W,H)),cv2.COLOR_GRAY2BGR)
    im=cv2.add(cv2.multiply(im,255-m8,scale=1/255),cv2.multiply(bl,m8,scale=1/255))
    s=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA);hot=cv2.subtract(s,(205,205,205,0));g=cv2.addWeighted(cv2.GaussianBlur(hot,(0,0),3.5),0.6,cv2.GaussianBlur(hot,(0,0),16),.55,0);im=cv2.add(im,cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR))
    if fx is not None:
        fx=fx if fx.shape[1]==W else cv2.resize(fx,(W,H));f8=cv2.resize(cv2.GaussianBlur(cv2.resize(fx,(270,480),interpolation=cv2.INTER_AREA),(0,0),9),(W,H));im=cv2.addWeighted(im,1,f8,.28,0);al=cv2.cvtColor(cv2.LUT(fx.max(2),AL),cv2.COLOR_GRAY2BGR);im=cv2.add(cv2.multiply(im,255-al,scale=1/255),fx)
    if V is None:
        y,x=np.mgrid[0:H,0:W];V=cv2.cvtColor(np.uint8(255*np.clip(1.06-.16*(((x/W-.5)*1.5)**2+((y/H-.47)*1.25)**2),0,1)),cv2.COLOR_GRAY2BGR)
    im=cv2.multiply(im,V,scale=1/255);im=cv2.LUT(im,LU);hs=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);hs[:,:,1]=cv2.LUT(hs[:,:,1],SA);im=cv2.cvtColor(hs,cv2.COLOR_HSV2BGR)
    if si in CFG['sepia']:
        g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);s=cv2.merge([cv2.LUT(g,np.uint8(np.arange(256)*.70+8)),cv2.LUT(g,np.uint8(np.arange(256)*.86+8)),cv2.LUT(g,np.uint8(np.arange(256)*.94+8))]);im=cv2.addWeighted(im,.34,s,.66,0)
    if si in TAG:over(im,TAG[si],96)
    if str(si) in CFG['meters']:over(im,meter(CFG['meters'][str(si)],st),250)
    k=next((i for i,(a,_,_) in reversed(list(enumerate(Wd))) if a<=t+1e-6),0);a,e,m=Wd[k]
    if t<=e+.45 and a>=F[si]/30-.01:
        q=min(1,(t-a)/.09);M=cv2.getRotationMatrix2D((W/2,118),0,.86+.14*q+.05*np.sin(q*np.pi));over(im,cv2.warpAffine(m,M,(W,240)),1290)
    return im
_x=np.arange(256)/255;_c=np.clip(_x+.09*(_x-.5)*4*_x*(1-_x)*1.6,0,1);LU=np.uint8(255*np.stack([np.clip(_c*.98+.022*(1-_x),0,1),_c,np.clip(_c*1.02,0,1)],1)).reshape(1,256,3)
async def go():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files'])
        pg=await b.new_page();pg.on('pageerror',lambda e:print('ERR',e));await pg.goto('file://'+os.path.abspath('p.html'));n=await pg.evaluate(f'init({RW},{RH})');assert n==N,(n,N)
        os.makedirs('v',exist_ok=True);I=[];t0=time.time()
        SG=[[i,0,F[i+1]-F[i],0] for i in range(N)];ALT=0;await pg.evaluate('a=>{window.TM=a}',T);pts=[float(x) for a in sys.argv if a.startswith('at=') for x in a[3:].split(',')] or [.6]
        await pg.evaluate('a=>{window.ANG=a[0];window.TZ=a[1]}',json.load(open('angles.json')) if os.path.exists('angles.json') else [{},{}])
        for i,x0,x1,v in SG:
            if i not in only or (ALT and not v):continue
            L=F[i+1]-F[i];o=f'v/{i:02d}_{v}.mp4'
            if not still and os.path.exists(o):continue
            ff=None if still else subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p v/tmp{os.getpid()}.mp4'.split(),stdin=subprocess.PIPE)
            for k in ([x0+int((x1-x0-1)*q) for q in pts] if still else range(x0,x1)):
                d=await pg.evaluate(f'frame({i},{k/30},{k/max(1,L-1)},{v})');q=np.frombuffer(base64.b64decode(await pg.evaluate(f'depth({DW},{DH})')),np.uint8).reshape(DH,DW,2).astype(np.float32)[::-1];q=q[:,:,0]/255+q[:,:,1]/65025;im=grade(cv2.imdecode(np.frombuffer(base64.b64decode(d),np.uint8),1),(F[i]+k)/30,np.maximum(.1,(1/np.maximum(1e-4,1-q)-1)/.08).astype(np.float32),(lambda b:cv2.imdecode(np.frombuffer(base64.b64decode(b),np.uint8),1) if b else None)(await pg.evaluate('fx()')),i in DEEP,i,k/30)
                if still:I.append(cv2.resize(im,(300,533),interpolation=cv2.INTER_AREA))
                else:ff.stdin.write(im.tobytes())
            if ff:ff.stdin.close();assert ff.wait()==0;os.rename(f'v/tmp{os.getpid()}.mp4',o);print(i,v,x1-x0,round(time.time()-t0),flush=True)
        if still:
            I+=[I[0]*0]*(-len(I)%10);cv2.imwrite('sheet.jpg',cv2.vconcat([cv2.hconcat(I[j:j+10]) for j in range(0,len(I),10)]));print('stills',round(time.time()-t0))
        else:
            t1=time.time()
        await b.close()
asyncio.run(go())
