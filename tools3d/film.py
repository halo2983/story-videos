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
def word(x,key=0):
    x=x.strip('.,');z=150;f=font(z)
    while f.getlength(x)>900:z-=8;f=font(z)
    im=Image.new('RGBA',(W,260));d=ImageDraw.Draw(im);d.text((W/2,138),x,font=f,anchor='mm',fill=(20,8,24,255),stroke_width=17,stroke_fill=(20,8,24,255));d.text((W/2,130),x,font=f,anchor='mm',fill=(255,214,64) if key else 'white',stroke_width=9,stroke_fill=(20,8,24,255))
    m=np.array(im);return cv2.cvtColor(m,cv2.COLOR_RGBA2BGRA)
Wd=[(a,b,word(x,q)) for x,a,b,q,_ in T['words']]
EL=np.uint8(np.clip((np.arange(256)-14)*9,0,235));AL=np.uint8(np.clip((np.arange(256)-20)*1.35,0,255));DW,DH=270,480;DEEP={0,2,4,8,13}
V=None
def grade(im,t,d,fx,deep):
    global V
    if im.shape[1]!=W:im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
    # smooth jagged edges
    y=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);e=cv2.LUT(cv2.dilate(cv2.convertScaleAbs(cv2.Laplacian(y,cv2.CV_16S,ksize=1)),None),EL);e=cv2.cvtColor(e,cv2.COLOR_GRAY2BGR);im=cv2.add(cv2.multiply(im,255-e,scale=1/255),cv2.multiply(cv2.GaussianBlur(im,(3,3),.85),e,scale=1/255))
    # soft contact shadows from depth
    ld=np.log(d);hd=cv2.GaussianBlur(ld,(0,0),7);a1=ld-hd;a2=ld-cv2.GaussianBlur(ld,(0,0),2.2);ao=np.clip(a1*2,0,.24)*np.clip(1.6-a1*7,0,1)+np.clip(a2*4,0,.35)*np.clip(1.6-a2*9,0,1);ao=ao*np.clip((42-d)/12,0,1);ao=cv2.GaussianBlur(np.float32(ao),(0,0),1.0)
    A=cv2.resize(np.uint8(255*(1-np.clip(ao,0,.6))),(W,H),interpolation=cv2.INTER_LINEAR);im=cv2.multiply(im,cv2.cvtColor(A,cv2.COLOR_GRAY2BGR),scale=1/255)
    # focus on what is in the middle, blur what is far behind or very close
    z=float(np.percentile(d[150:330,80:190],22));co=np.clip(np.abs(1-z/d)*1.25-.22,0,1)*(.22 if deep else .5);co=cv2.GaussianBlur(np.float32(co),(0,0),2.5)
    h2=cv2.resize(im,(W//2,H//2),interpolation=cv2.INTER_AREA);bl=cv2.resize(cv2.GaussianBlur(cv2.GaussianBlur(h2,(0,0),3),(0,0),4),(W,H));m8=cv2.cvtColor(cv2.resize(np.uint8(co*255),(W,H)),cv2.COLOR_GRAY2BGR)
    im=cv2.add(cv2.multiply(im,255-m8,scale=1/255),cv2.multiply(bl,m8,scale=1/255))
    s=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA);hot=cv2.subtract(s,(178,178,178,0));g=cv2.addWeighted(cv2.GaussianBlur(hot,(0,0),3.5),0.6,cv2.GaussianBlur(hot,(0,0),16),.55,0);im=cv2.add(im,cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR))
    if fx is not None:
        fx=fx if fx.shape[1]==W else cv2.resize(fx,(W,H));f8=cv2.resize(cv2.GaussianBlur(cv2.resize(fx,(270,480),interpolation=cv2.INTER_AREA),(0,0),9),(W,H));im=cv2.addWeighted(im,1,f8,.28,0);al=cv2.cvtColor(cv2.LUT(fx.max(2),AL),cv2.COLOR_GRAY2BGR);im=cv2.add(cv2.multiply(im,255-al,scale=1/255),fx)
    if V is None:
        y,x=np.mgrid[0:H,0:W];V=cv2.cvtColor(np.uint8(255*np.clip(1.05-.2*(((x/W-.5)*1.5)**2+((y/H-.47)*1.25)**2),0,1)),cv2.COLOR_GRAY2BGR)
    im=cv2.multiply(im,V,scale=1/255);im=cv2.LUT(im,LU)
    k=next((i for i,(a,_,_) in reversed(list(enumerate(Wd))) if a<=t+1e-6),0);a,_,m=Wd[k];q=min(1,(t-a)/.1);sc=.8+.2*q+.1*np.sin(q*np.pi)
    M=cv2.getRotationMatrix2D((W/2,130),0,sc);m=cv2.warpAffine(m,M,(W,260));y=1240;al=cv2.cvtColor(m[:,:,3],cv2.COLOR_GRAY2BGR);r=im[y:y+260];im[y:y+260]=cv2.add(cv2.multiply(r,255-al,scale=1/255),cv2.multiply(m[:,:,:3],al,scale=1/255));return im
_x=np.arange(256)/255;_c=np.clip(_x+.06*(_x-.5)*4*_x*(1-_x)*1.6,0,1);LU=np.uint8(255*np.stack([np.clip(_c*.98+.022*(1-_x),0,1),_c,np.clip(_c*1.02,0,1)],1)).reshape(1,256,3)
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
            ff=None if still else subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p v/tmp.mp4'.split(),stdin=subprocess.PIPE)
            for k in ([x0+int((x1-x0-1)*q) for q in pts] if still else range(x0,x1)):
                d=await pg.evaluate(f'frame({i},{k/30},{k/max(1,L-1)},{v})');q=np.frombuffer(base64.b64decode(await pg.evaluate(f'depth({DW},{DH})')),np.uint8).reshape(DH,DW,2).astype(np.float32)[::-1];q=q[:,:,0]/255+q[:,:,1]/65025;im=grade(cv2.imdecode(np.frombuffer(base64.b64decode(d),np.uint8),1),(F[i]+k)/30,np.maximum(.1,(1/np.maximum(1e-4,1-q)-1)/.08).astype(np.float32),(lambda b:cv2.imdecode(np.frombuffer(base64.b64decode(b),np.uint8),1) if b else None)(await pg.evaluate('fx()')),i in DEEP)
                if still:I.append(cv2.resize(im,(300,533),interpolation=cv2.INTER_AREA))
                else:ff.stdin.write(im.tobytes())
            if ff:ff.stdin.close();assert ff.wait()==0;os.rename('v/tmp.mp4',o);print(i,v,x1-x0,round(time.time()-t0),flush=True)
        if still:
            I+=[I[0]*0]*(-len(I)%10);cv2.imwrite('sheet.jpg',cv2.vconcat([cv2.hconcat(I[j:j+10]) for j in range(0,len(I),10)]));print('stills',round(time.time()-t0))
        else:
            t1=time.time()
        await b.close()
asyncio.run(go())
