import json,sys,os,glob,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
D=sys.argv[1];OUT=sys.argv[2];W=int(sys.argv[3]) if len(sys.argv)>3 else 1080;H=W*16//9;K=W/1080
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];FPS=24;N=int(F[-1]*FPS)
f0=ImageFont.truetype('/home/claude/kit/fredoka.ttf',int(104*K))
def groups():
    o=[]
    for x,a,b,_,who in T['words']:
        s=next(i for i in range(len(F)-1) if a<F[i+1]-.001);p=o[-1] if o else None
        if p and p['s']==s and p['who']==who and len(p['w'])<3 and sum(len(q[0]) for q in p['w'])+len(x)<15 and p['w'][-1][0][-1] not in '.!?,':p['w'].append((x,a,b))
        else:o.append(dict(s=s,who=who,w=[(x,a,b)]))
    return o
GR=groups();C={}
HI={'cnt':(255,196,60),'gran':(255,150,210),'may':(130,200,255),'kid':(255,216,70)}
def card(g,k):
    q=(id(g),k)
    if q in C:return C[q]
    ws=[x[0].upper().strip('.,!') if x[0][-1]!='?' else x[0].upper() for x in g['w']];f=f0;sp=f.getlength(' ')*1.15;L=[f.getlength(x) for x in ws];tw=sum(L)+sp*(len(ws)-1);z=1
    if tw>W*.88:z=W*.88/tw;f=ImageFont.truetype('/home/claude/kit/fredoka.ttf',int(104*K*z));sp=f.getlength(' ')*1.15;L=[f.getlength(x) for x in ws];tw=sum(L)+sp*(len(ws)-1)
    h=int(230*K);im=Image.new('RGBA',(W,h));d=ImageDraw.Draw(im);S=lambda v:max(1,int(v*K))
    for ps in(0,1,2):
        x=(W-tw)/2
        for i,w in enumerate(ws):
            c=HI.get(g['who'],(255,216,70)) if i==k else (255,255,255)
            if ps==0:d.text((x,h/2+S(8)),w,font=f,anchor='lm',fill=(10,8,20,255),stroke_width=S(17),stroke_fill=(10,8,20,255))
            if ps==1:d.text((x,h/2),w,font=f,anchor='lm',fill=(10,8,20,255),stroke_width=S(15),stroke_fill=(10,8,20,255))
            if ps==2:d.text((x,h/2),w,font=f,anchor='lm',fill=c,stroke_width=S(2.5),stroke_fill=c)
            x+=L[i]+sp
    a=np.array(im);C[q]=cv2.cvtColor(a,cv2.COLOR_RGBA2BGRA);return C[q]
def over(im,m,y):
    al=cv2.cvtColor(m[:,:,3],cv2.COLOR_GRAY2BGR);r=im[y:y+m.shape[0]];im[y:y+m.shape[0]]=cv2.add(cv2.multiply(r,255-al,scale=1/255),cv2.multiply(m[:,:,:3],al,scale=1/255))
x=np.arange(256)/255;c=np.clip(x*1.03,0,1);c=c+.10*(c-.5)*4*c*(1-c);LU=np.uint8(255*np.stack([np.clip(c*.985+.012*(1-x),0,1),np.clip(c,0,1),np.clip(c*1.02,0,1)],1)).reshape(1,256,3);SA=np.uint8(np.clip(np.arange(256)*1.03,0,255))
yy,xx=np.mgrid[0:H,0:W];VG=cv2.cvtColor(np.uint8(255*np.clip(1.05-.20*(((xx/W-.5)*1.5)**2+((yy/H-.47)*1.25)**2),0,1)),cv2.COLOR_GRAY2BGR)
def grade(im):
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(im,(0,0),1.6*K+.01);im=cv2.addWeighted(im,1.45,b,-.45,0);im=cv2.LUT(im,LU);h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);h[:,:,1]=cv2.LUT(h[:,:,1],SA);im=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
    s=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA);hot=cv2.subtract(s,(205,205,205,0));g=cv2.addWeighted(cv2.GaussianBlur(hot,(0,0),4),.45,cv2.GaussianBlur(hot,(0,0),18),.50,0);im=cv2.add(im,cv2.resize(g,(W,H)));return cv2.multiply(im,VG,scale=1/255)
def cap(im,t):
    g=next((g for g in reversed(GR) if g['w'][0][1]<=t+.01),None)
    if not g or t>g['w'][-1][2]+.30 or t>=F[g['s']+1]:return
    k=max(i for i,q in enumerate(g['w']) if q[1]<=t+.01 or i==0);m=card(g,k);q=min(1,(t-g['w'][0][1])/.10);s=.80+.20*q+.07*np.sin(q*np.pi)
    if q<1:m=cv2.warpAffine(m,cv2.getRotationMatrix2D((W/2,m.shape[0]/2),0,s),(W,m.shape[0]))
    over(im,m,int(1375*K))
if __name__=='__main__':
    ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i - -i final.wav -map 0:v -map 1:a -c:v libx264 -crf 17 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart {OUT}'.split(),stdin=subprocess.PIPE);last=None
    for n in range(N):
        p=f'{D}/{n:05d}.jpg'
        if os.path.exists(p):last=grade(cv2.imread(p))
        elif last is None:last=np.zeros((H,W,3),np.uint8)
        im=last.copy();cap(im,n/24);ff.stdin.write(im.tobytes())
    ff.stdin.close();ff.wait();print(N,'frames')
