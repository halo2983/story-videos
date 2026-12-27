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
HI={'M':(255,222,92),'kid':(132,226,255),'snip':(255,190,214)}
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
TITLE=draw([['THE','MOON','IS'],['ON','A','STRING']],[[(255,255,255)]*3,[(255,222,92)]*3],98,330)
def over(im,m,y):
    al=cv2.cvtColor(m[:,:,3],cv2.COLOR_GRAY2BGR);r=im[y:y+m.shape[0]];im[y:y+m.shape[0]]=cv2.add(cv2.multiply(r,255-al,scale=1/255),cv2.multiply(m[:,:,:3],al,scale=1/255))
x=np.arange(256)/255;c=np.clip(x*1.02,0,1);c=c+.05*(c-.5)*4*c*(1-c);LU=np.uint8(255*np.stack([np.clip(c*.985+.012*(1-x),0,1),np.clip(c,0,1),np.clip(c*1.02,0,1)],1)).reshape(1,256,3);SA=np.uint8(np.clip(np.arange(256)*1.03,0,255))
yy,xx=np.mgrid[0:H,0:W];VG=cv2.cvtColor(np.uint8(255*np.clip(1.04-.12*(((xx/W-.5)*1.5)**2+((yy/H-.47)*1.25)**2),0,1)),cv2.COLOR_GRAY2BGR)
def grade(im):
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(im,(0,0),1.6*K+.01);im=cv2.addWeighted(im,1.45,b,-.45,0);im=cv2.LUT(im,LU);h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);h[:,:,1]=cv2.LUT(h[:,:,1],SA);im=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
    s=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA);hot=cv2.subtract(s,(225,225,225,0));g=cv2.addWeighted(cv2.GaussianBlur(hot,(0,0),4),.45,cv2.GaussianBlur(hot,(0,0),18),.50,0);im=cv2.add(im,cv2.resize(g,(W,H)));return cv2.multiply(im,VG,scale=1/255)
CY={10:.90,22:.92,23:.84,12:.84,0:.86,1:.80,2:.84,3:.86,4:.86,5:.84,6:.84,7:.82,8:.80,9:.80,11:.86,13:.86,14:.80,15:.86,16:.82,17:.86,18:.80,19:.80,20:.86,21:.86,24:.86,25:.84,26:.80,27:.86,28:.86,29:.84,30:.86,31:.80,32:.54,33:.82,34:.56,35:.80,36:.82,37:.86}
def cap(im,t):
    if t<F[1]-.02:over(im,TITLE,int(H*.045))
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
    e=t-(F[14]+.27)
    if 0<=e<.17:im=cv2.addWeighted(im,1-(.75*(1-e/.17)),np.full_like(im,(255,252,244)),.75*(1-e/.17),0)
    q=(F[-1]-.02-t)/.40
    if q<1:im=cv2.convertScaleAbs(im,alpha=max(0,q)*.75+.25)
    return im
_w=lambda k,p:[x for x in T['words'] if F[k]-.02<=x[1]<F[k+1] and x[0].lower().startswith(p)][0][1]
SH=[(0,16,.25),(F[7],12,.15),(F[9],12,.15),(F[14]+.27,34,.16),(_w(19,'head')-.02,26,.28),(F[20],12,.5),(_w(26,'color')-.10,22,.2),(_w(28,'stopped')-.02,46,.30),(_w(31,'baron')-.02,12,.12)]
if __name__=='__main__':
    ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i - -i final.wav -map 0:v -map 1:a -c:v libx264 -crf 19 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart {OUT}'.split(),stdin=subprocess.PIPE);last=None
    for n in range(N):
        p=f'{D}/{n:05d}.jpg'
        if os.path.exists(p):last=grade(cv2.convertScaleAbs(cv2.imread(p),alpha=1.38 if F[35]<=n/24<F[36] else 1.12 if F[36]<=n/24<F[37] else 1))
        elif last is None:last=np.zeros((H,W,3),np.uint8)
        im=shk(last.copy(),n/24);cap(im,n/24);ff.stdin.write(im.tobytes())
    ff.stdin.close();ff.wait();print(N,'frames')
