import json,sys,os,glob,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
D=sys.argv[1];OUT=sys.argv[2];W=int(sys.argv[3]) if len(sys.argv)>3 else 1080;H=W*16//9;K=W/1080
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];FPS=24;N=int(F[-1]*FPS)
FT='/home/claude/kit/mont.ttf'
def font(z):f=ImageFont.truetype(FT,int(z));f.set_variation_by_axes([900]);return f
f0=font(70*K)
def groups():
    G=[];cur=[]
    for x in T['words']:
        s=next(i for i in range(len(F)-1) if x[1]<F[i+1]-.001)
        if cur and (cur[0]['s']!=s or len(cur)>=3 or cur[-1]['end'] or len(' '.join(c['t'] for c in cur)+x[0])>17 or cur[0]['who']!=x[4]):G.append(cur);cur=[]
        cur.append(dict(t=x[0].upper().strip('.'),a=x[1],b=x[2],key=x[3],who=x[4],s=s,end=x[0][-1] in '.,?!'))
    G.append(cur);return [dict(s=g[0]['s'],who=g[0]['who'],w=[(c['t'],c['a'],c['b'],c['key']) for c in g]) for g in G]
GR=groups();C={}
HI={'M':(120,255,236),'kid':(255,214,64),'vane':(255,110,96)}
def draw(lines,cols,z,h):
    S=lambda v:max(1,int(v*K));f=font(z*K);wd=max(f.getlength(' '.join(l)) for l in lines)
    if wd>W*.86:f=font(z*K*W*.86/wd)
    im=Image.new('RGBA',(W,int(h*K)));d=ImageDraw.Draw(im);lh=f.size*1.12;y0=h*K/2-lh*(len(lines)-1)/2
    for ps in(0,1,2):
        for j,l in enumerate(lines):
            x=(W-f.getlength(' '.join(l)))/2
            for i,w in enumerate(l):
                y=y0+j*lh
                if ps==0:d.text((x,y+S(6)),w,font=f,anchor='lm',fill=(0,0,0,120),stroke_width=S(13),stroke_fill=(0,0,0,120))
                if ps==1:d.text((x,y),w,font=f,anchor='lm',fill=(8,8,14,255),stroke_width=S(10),stroke_fill=(8,8,14,255))
                if ps==2:d.text((x,y),w,font=f,anchor='lm',fill=cols[j][i])
                x+=f.getlength(w+' ')
    return cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA)
def card(g):
    q=id(g)
    if q not in C:
        ws=[x[0] for x in g['w']];who=g['who'];C[q]=draw([ws],[[HI[who] if (x[3] or who!='M') else (255,255,255) for x in g['w']]],72,200)
    return C[q]
TITLE=draw([['THE','SEA','OBEYS','ME']],[[(255,255,255)]*3+[(120,255,236)]],100,190)
def over(im,m,y):
    al=cv2.cvtColor(m[:,:,3],cv2.COLOR_GRAY2BGR);r=im[y:y+m.shape[0]];im[y:y+m.shape[0]]=cv2.add(cv2.multiply(r,255-al,scale=1/255),cv2.multiply(m[:,:,:3],al,scale=1/255))
x=np.arange(256)/255;c=np.clip(x*1.02,0,1);c=c+.05*(c-.5)*4*c*(1-c);LU=np.uint8(255*np.stack([np.clip(c*.985+.012*(1-x),0,1),np.clip(c,0,1),np.clip(c*1.02,0,1)],1)).reshape(1,256,3);SA=np.uint8(np.clip(np.arange(256)*1.03,0,255))
yy,xx=np.mgrid[0:H,0:W];VG=cv2.cvtColor(np.uint8(255*np.clip(1.04-.12*(((xx/W-.5)*1.5)**2+((yy/H-.47)*1.25)**2),0,1)),cv2.COLOR_GRAY2BGR)
def grade(im):
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(im,(0,0),1.6*K+.01);im=cv2.addWeighted(im,1.45,b,-.45,0);im=cv2.LUT(im,LU);h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);h[:,:,1]=cv2.LUT(h[:,:,1],SA);im=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
    s=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA);hot=cv2.subtract(s,(225,225,225,0));g=cv2.addWeighted(cv2.GaussianBlur(hot,(0,0),4),.45,cv2.GaussianBlur(hot,(0,0),18),.50,0);im=cv2.add(im,cv2.resize(g,(W,H)));return cv2.multiply(im,VG,scale=1/255)
CY={24:.735,38:.80,27:.76,33:.80}
def cap(im,t):
    if t<F[1]-.02:over(im,TITLE,int(H*.042))
    g=next((g for g in reversed(GR) if g['w'][0][1]<=t+.01),None)
    if not g or t>g['w'][-1][2]+.40 or t>=F[g['s']+1]:return
    m=card(g);q=min(1,(t-g['w'][0][1])/.08);s=.88+.12*q+.05*np.sin(q*np.pi)
    if q<1:m=cv2.warpAffine(m,cv2.getRotationMatrix2D((W/2,m.shape[0]/2),0,s),(W,m.shape[0]))
    over(im,m,int(H*CY.get(g['s'],.725))-m.shape[0]//2)
_g=grade
def shk(im,t):
    """camera shake on the hits and white water on the crash"""
    for t0,a,d in SH:
        e=t-t0
        if 0<=e<d*3:
            k=a*np.exp(-e/d)*K;im=cv2.warpAffine(im,np.float32([[1+k/420,0,k*np.sin(e*61)-k*W/840],[0,1+k/420,k*np.cos(e*53)-k*H/840]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    e=t-(F[30]+1.12)
    if 0<e:
        u=min(1,e/.28)*max(0,1-max(0,t-F[31])/.55)
        if u>0:im=cv2.addWeighted(im,1-u,np.full_like(im,(255,252,238)),u,0)
    return im
_w=lambda k,p:[x for x in T['words'] if F[k]-.02<=x[1]<F[k+1] and x[0].lower().startswith(p)][0][1]
SH=[(0,16,.25),(F[15],10,.12),(F[19]+.1,14,.7),(_w(22,'opened')-.15,34,.28),(F[25]+.42,12,.10),(_w(27,'color')-.10,7,.12),(46.05,38,.26),(F[37]+.35,10,.5)]
if __name__=='__main__':
    ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i - -i final.wav -map 0:v -map 1:a -c:v libx264 -crf 19 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart {OUT}'.split(),stdin=subprocess.PIPE);last=None
    for n in range(N):
        p=f'{D}/{n:05d}.jpg'
        if os.path.exists(p):last=grade(cv2.imread(p))
        elif last is None:last=np.zeros((H,W,3),np.uint8)
        im=shk(last.copy(),n/24);cap(im,n/24);ff.stdin.write(im.tobytes())
    ff.stdin.close();ff.wait();print(N,'frames')
