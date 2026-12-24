import asyncio,base64,json,sys,time,os,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
from playwright.async_api import async_playwright
T=json.load(open('timing.json'));F=T['frames'];N=len(F)-1;W,H=1080,1920;still='--still' in sys.argv;only=[int(x) for a in sys.argv if a.startswith('only=') for x in a[5:].split(',')] or range(N)
RW,RH=(360,640) if still else (810,1440)
fp='fredoka.ttf'
def font(z):
    f=ImageFont.truetype(fp,z)
    try:f.set_variation_by_axes([700,100] if len(f.get_variation_axes())>1 else [700])
    except Exception:pass
    return f
def word(x):
    x=x.strip('.,');z=150;f=font(z)
    while f.getlength(x)>900:z-=8;f=font(z)
    im=Image.new('RGBA',(W,260));d=ImageDraw.Draw(im);d.text((W/2,138),x,font=f,anchor='mm',fill=(20,8,24,255),stroke_width=17,stroke_fill=(20,8,24,255));d.text((W/2,130),x,font=f,anchor='mm',fill='white',stroke_width=9,stroke_fill=(20,8,24,255))
    m=np.array(im);return cv2.cvtColor(m,cv2.COLOR_RGBA2BGRA)
Wd=[(a,b,word(x)) for x,a,b in T['words']]
def grade(im,t):
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC);s=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA)
    hot=cv2.subtract(s,(188,188,188,0));g=cv2.addWeighted(cv2.GaussianBlur(hot,(0,0),4),.9,cv2.GaussianBlur(hot,(0,0),15),.95,0)
    im=cv2.add(im,cv2.resize(g,(W,H),interpolation=cv2.INTER_LINEAR));b=cv2.GaussianBlur(cv2.resize(im,(540,960)),(0,0),1);im=cv2.addWeighted(im,1.35,cv2.resize(b,(W,H)),-.35,-4)
    k=next((i for i,(a,_,_) in reversed(list(enumerate(Wd))) if a<=t+1e-6),0);a,_,m=Wd[k];q=min(1,(t-a)/.1);sc=.8+.2*q+.1*np.sin(q*np.pi)
    M=cv2.getRotationMatrix2D((W/2,130),0,sc);m=cv2.warpAffine(m,M,(W,260));y=1240;al=cv2.cvtColor(m[:,:,3],cv2.COLOR_GRAY2BGR);r=im[y:y+260];im[y:y+260]=cv2.add(cv2.multiply(r,255-al,scale=1/255),cv2.multiply(m[:,:,:3],al,scale=1/255));return im
async def go():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files'])
        pg=await b.new_page();pg.on('pageerror',lambda e:print('ERR',e));await pg.goto('file://'+os.path.abspath('p.html'));n=await pg.evaluate(f'init({RW},{RH})');assert n==N,(n,N)
        os.makedirs('v',exist_ok=True);I=[];t0=time.time()
        for i in only:
            L=F[i+1]-F[i];o=f'v/{i:02d}.mp4'
            if not still and os.path.exists(o):continue
            ff=None if still else subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p v/tmp.mp4'.split(),stdin=subprocess.PIPE)
            for k in ([int(L*.72)] if still else range(L)):
                d=await pg.evaluate(f'frame({i},{k/30},{k/max(1,L-1)})');im=grade(cv2.imdecode(np.frombuffer(base64.b64decode(d),np.uint8),1),(F[i]+k)/30)
                if still:I.append(cv2.resize(im,(252,448),interpolation=cv2.INTER_AREA))
                else:ff.stdin.write(im.tobytes())
            if ff:ff.stdin.close();assert ff.wait()==0;os.rename('v/tmp.mp4',o);print(i,L,round(time.time()-t0),flush=True)
        if still:
            I+=[I[0]*0]*(-len(I)%10);cv2.imwrite('sheet.jpg',cv2.vconcat([cv2.hconcat(I[j:j+10]) for j in range(0,len(I),10)]));print('stills',round(time.time()-t0))
        else:
            t1=time.time()
        await b.close()
asyncio.run(go())
