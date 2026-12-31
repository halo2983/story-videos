import json,sys,os,glob,math,subprocess,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
D=sys.argv[1];OUT=sys.argv[2];W=int(sys.argv[3]) if len(sys.argv)>3 else 1080;H=W*16//9;K=W/1080
T=json.load(open('timing.json'));F=[f/30 for f in T['frames']];FPS=24;N=int(F[-1]*FPS)
FT='/home/claude/kit/mont.ttf'
def font(z):f=ImageFont.truetype(FT,int(z));f.set_variation_by_axes([900]);return f
f0=font(70*K)
def groups():
    G=[];cur=[]
    for x in (json.load(open('caps.json'))['words'] if os.path.exists('caps.json') else T['words']):
        s=x[5] if len(x)>5 else next(i for i in range(len(F)-1) if x[1]<F[i+1]-.001)
        if cur and (cur[0]['s']!=s or len(cur)>=3 or cur[-1]['end'] or len(' '.join(c['t'] for c in cur)+x[0])>17 or cur[0]['who']!=x[4]):G.append(cur);cur=[]
        cur.append(dict(t=x[0].upper().strip('.'),a=x[1],b=x[2],key=x[3],who=x[4],s=s,end=x[0][-1] in '.,?!'))
    G.append(cur);return [dict(s=g[0]['s'],who=g[0]['who'],w=[(c['t'],c['a'],c['b'],c['key']) for c in g]) for g in G]
GR=groups();C={}
FS='/home/claude/kit/Cinzel.ttf'
def fserif(z):f=ImageFont.truetype(FS,int(z));f.set_variation_by_axes([900]);return f
METAL={'blood':((255,238,232),(255,92,78),(140,8,18),(255,160,146)),'ash':((255,255,255),(206,212,222),(92,100,118),(232,238,246)),'gold':((255,250,214),(255,205,92),(176,96,22),(255,226,140)),'ice':((255,255,255),(170,226,255),(52,120,214),(214,246,255)),'ember':((255,240,200),(255,140,52),(170,34,10),(255,190,110)),'rose':((255,250,250),(255,176,190),(190,40,80),(255,214,222)),'steel':((255,255,255),(214,222,238),(120,132,164),(240,246,255))}
def metal(mask,kind,y0,y1):
    """a brushed metal fill: light top, dark waist, bright foot"""
    a,b,c,d=[np.array(x,np.float32) for x in METAL[kind]];h,w=mask.shape;u=np.clip((np.arange(h)-y0)/max(1,y1-y0),0,1)[:,None]
    q=np.where(u<.46,a+(b-a)*(u/.46),np.where(u<.54,b+(c-b)*((u-.46)/.08),c+(d-c)*((u-.54)/.46)));return np.repeat(q[:,None,:],w,1)
def draw(lines,kinds,zs,h):
    """engraved metal letters; kinds per line per word, zs size per line"""
    im=np.zeros((int(h*K),W,4),np.float32);ys=[];tot=sum(z*1.10 for z in zs);y=(h-tot)/2
    for z in zs:ys.append((y+z*.55)*K);y+=z*1.10
    al=np.zeros(im.shape[:2],np.float32);rgb=np.zeros(im.shape[:2]+(3,),np.float32)
    lay=[]
    for l,kd,z,yy in zip(lines,kinds,zs,ys):
        f=fserif(z*K);wd=f.getlength(' '.join(l))
        if wd>W*.82:f=fserif(z*K*W*.82/wd)
        x=(W-f.getlength(' '.join(l)))/2
        for wd_,k_ in zip(l,kd):
            m=Image.new('L',(W,im.shape[0]),0);ImageDraw.Draw(m).text((x,yy),wd_,font=f,anchor='lm',fill=255);bb=f.getbbox(wd_,anchor='lm');lay.append((np.array(m),k_,yy+bb[1],yy+bb[3]));x+=f.getlength(wd_+' ')
    M=np.maximum.reduce([a for a,*_ in lay]);r=max(1,int(7*K));out=cv2.dilate(M,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)));out=cv2.GaussianBlur(out,(0,0),.7);sh=cv2.GaussianBlur(np.roll(out,int(7*K),0),(0,0),12*K).astype(np.float32)/255*1.0;o=out.astype(np.float32)/255
    al=np.maximum(sh,o);col=np.zeros_like(rgb)+np.array((10,8,20),np.float32)
    # bevel: light from the top left
    g=cv2.GaussianBlur(M,(0,0),2.2*K).astype(np.float32)/255;ex=(np.roll(g,-2,0)-np.roll(g,2,0))+(np.roll(g,-2,1)-np.roll(g,2,1))*.6
    for a,k_,y0,y1 in lay:q=(a.astype(np.float32)/255)[...,None];f_=np.clip(metal(a,k_,y0,y1)+(ex*150)[...,None],0,255);col=col*(1-q)+f_*q
    return cv2.cvtColor(np.dstack([col*1.0,al*255]).clip(0,255).astype(np.uint8),cv2.COLOR_RGBA2BGRA)
METAL['abyss']=((236,255,250),(120,240,214),(12,104,130),(196,255,240));KD={'M':'ash','E':'ember','G':'gold','B':'gold','R':'gold'}
def card(g):
    q=id(g)
    if q not in C:
        who=g['who'];ws=g['w'];b=[x for x in ws if x[3]];a=[x for x in ws if not x[3]];base=KD[who];hot='gold' if who=='M' else 'blood' if who=='E' else base
        if b and a and all(x[3] for x in ws[len(a):]):C[q]=draw([[x[0] for x in a],[x[0] for x in b]],[[base]*len(a),[hot]*len(b)],[74,128],300)
        else:C[q]=draw([[x[0] for x in ws]],[[hot if x[3] else base for x in ws]],[122 if b else 88],300)
    return C[q]
TITLE=draw([["DON'T"],['BLINK']],[['ash'],['gold']],[150,232],470)
def over(im,m,y):
    y=int(y);a0=max(0,-y);m=m[a0:];y=max(0,y);m=m[:H-y];al=cv2.cvtColor(m[:,:,3],cv2.COLOR_GRAY2BGR);r=im[y:y+m.shape[0]];im[y:y+m.shape[0]]=cv2.add(cv2.multiply(r,255-al,scale=1/255),cv2.multiply(m[:,:,:3],al,scale=1/255))
x=np.arange(256)/255;c=np.clip(x*1.02,0,1);c=c+.05*(c-.5)*4*c*(1-c);LU=np.uint8(255*np.stack([np.clip(c*.985+.012*(1-x),0,1),np.clip(c,0,1),np.clip(c*1.02,0,1)],1)).reshape(1,256,3);SA=np.uint8(np.clip(np.arange(256)*1.03,0,255))
yy,xx=np.mgrid[0:H,0:W];VG=cv2.cvtColor(np.uint8(255*np.clip(1.04-.12*(((xx/W-.5)*1.5)**2+((yy/H-.47)*1.25)**2),0,1)),cv2.COLOR_GRAY2BGR)
def grade(im):
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(im,(0,0),1.9*K+.01);return cv2.addWeighted(im,1.55,b,-.55,0)
CY={0:.91,1:.86,2:.89,4:.92,5:.92,6:.92,7:.90,8:.90,9:.92,10:.90,11:.92,12:.92,13:.93,14:.92,15:.92,16:.93,17:.90,18:.91,19:.93,20:.93,23:.91,24:.90,28:.91,29:.90,32:.50,34:.92,35:.92,36:.90,37:.91,38:.93,39:.92,40:.91,41:.91,42:.93,43:.93}
def cap(im,t):
    if t<F[1]-.001:over(im,TITLE,int(H*.02))
    g=next((g for g in reversed(GR) if g['w'][0][1]<=t+.01),None)
    if not g or t>g['w'][-1][2]+.40 or t>=F[g['s']+1]:return
    m=card(g);q=min(1,(t-g['w'][0][1])/.09);s=1.14-.14*(1-(1-q)**3)
    if q<1:m=cv2.warpAffine(m,cv2.getRotationMatrix2D((W/2,m.shape[0]/2),0,s),(W,m.shape[0]))
    if g['who']=='E' and g['s']==24:r=np.random.default_rng(int(t*24));k_=7;m=np.roll(m,(int(r.integers(-k_,k_+1)*K),int(r.integers(-k_,k_+1)*K)),(0,1))
    over(im,m,int(H*CY.get(g['s'],.82))-m.shape[0]//2)
_w=lambda k,p,e=1,c=0:[x for x in T['words'] if F[k]-.02<=x[1]<F[k+1] and x[0].lower().startswith(p)][c][e]
hw,hh=W//2,H//2                                              # glow layers are drawn at half size
gx,gy=np.meshgrid(np.arange(hw,dtype=np.float32),np.arange(hh,dtype=np.float32))
_n=np.random.default_rng(5);NZ=cv2.GaussianBlur(cv2.resize(_n.random((60,34)).astype(np.float32),(hw,hh*2),interpolation=cv2.INTER_CUBIC),(0,0),2);NZ=(NZ-NZ.min())/(NZ.max()-NZ.min());NZ=np.vstack([NZ,NZ])
AC=((255,214,96),(255,120,150));                             # aura colours, BGR: cyan and violet
def bolt(im,a,b,r,c,w,j=.18,dep=0):
    a,b=np.array(a,float),np.array(b,float);L=np.linalg.norm(b-a);n=max(4,int(L/16));P_=a+(b-a)*np.linspace(0,1,n)[:,None];d=(b-a)/(L+1e-6);nn=np.array([-d[1],d[0]]);o=np.cumsum(r.normal(size=n));o-=np.linspace(o[0],o[-1],n);P_+=nn*(o*L*j/max(3,np.abs(o).max()*2.2))[:,None]
    cv2.polylines(im,[np.int32(P_*8)],False,c,w,cv2.LINE_AA,3)
    if dep<2 and n>5:
        for _ in range(2):i=r.integers(1,n-1);bolt(im,P_[i],P_[i]+(d*r.uniform(.3,.9)+nn*r.uniform(-.8,.8))*L*.32,r,c,max(1,w-1),j,dep+1)
def add(im,l,k=1.0):
    l=cv2.resize(l,(W,H),interpolation=cv2.INTER_LINEAR);return cv2.add(im,l if k==1 else cv2.convertScaleAbs(l,alpha=k))
def glowup(l,a=1.0,s1=5,s2=22):
    q=cv2.resize(l,(hw//3,hh//3),interpolation=cv2.INTER_AREA);g=cv2.addWeighted(cv2.GaussianBlur(q,(0,0),s1/3*K*1.0+.6),1.2*a,cv2.GaussianBlur(q,(0,0),s2/3*K+.8),1.5*a,0);return cv2.add(l,cv2.resize(g,(hw,hh)))
def aura(im,mk,u,n,t):
    """light round Milo: a hot rim, flames that lick upwards, small bolts. Drawn behind him."""
    m=cv2.resize(mk,(hw,hh),interpolation=cv2.INTER_LINEAR);ys,xs=np.where(m>90)
    if len(ys)<30:return im
    sz=max(24,np.sqrt(len(ys))*1.0);x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();r=np.random.default_rng(n//2)
    k1=max(1.2,sz*.030);rim=cv2.GaussianBlur(cv2.dilate(m,np.ones((3,3),np.uint8),iterations=max(1,int(sz*.018))),(0,0),k1).astype(np.float32)/255
    fl=np.zeros_like(rim);off=(t*1.5*hh)%hh;nm=NZ[int(off):int(off)+hh]
    for i,(d,a) in enumerate(((.10,.8),(.24,.62),(.42,.46),(.64,.32),(.90,.20))):
        mx=gx+(nm-.5)*sz*(.25+.9*d);my=gy+sz*d*(1.25*nm+.35);fl=np.maximum(fl,cv2.remap(rim,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_LINEAR)*a)
    wd=cv2.GaussianBlur(cv2.resize(m,(hw//4,hh//4)),(0,0),sz*.10+1);wd=cv2.resize(wd,(hw,hh)).astype(np.float32)/255
    A_=np.array(AC[0],np.float32);B_=np.array(AC[1],np.float32);wh=np.array((255,250,236),np.float32)
    L_=(np.clip(rim,0,1)**1.5)[...,None]*wh*.95+(np.clip(fl,0,1)**1.35)[...,None]*A_*1.05+(np.clip(fl*(1-rim),0,1)**.9)[...,None]*B_*.42+wd[...,None]*(A_*.42+B_*.34);L_=np.clip(L_*u,0,255).astype(np.uint8)
    bl=np.zeros((hh,hw,3),np.uint8)
    for _ in range(int(3*u+.5)):
        cx=r.uniform(x0,x1);sx=1 if cx>(x0+x1)/2 else -1;p=(cx+sx*sz*.15,r.uniform(y0,y1));q=(p[0]+sx*sz*r.uniform(.25,.9),p[1]-sz*r.uniform(-.2,.9));bolt(bl,p,q,r,(255,244,220),max(1,int(sz/110)),.30)
    L_=cv2.add(L_,glowup(bl,.8));keep=np.clip(1-m.astype(np.float32)/255*1.0,0,1);inn=np.clip(m.astype(np.float32)/255-cv2.GaussianBlur(cv2.erode(m,np.ones((3,3),np.uint8),iterations=max(1,int(sz*.012))),(0,0),k1*.8).astype(np.float32)/255,0,1)
    L_=(L_*keep[...,None]+inn[...,None]*A_*.75*u).clip(0,255).astype(np.uint8);return add(im,L_)
def ring(l,c,r,w,col,sq=.35):cv2.ellipse(l,(int(c[0]*8),int(c[1]*8)),(int(r*8),int(r*sq*8)),0,0,360,col,max(1,int(w)),cv2.LINE_AA,3)
def radial(im,c,k,n=7):
    """zoom blur away from the hit"""
    s=cv2.resize(im,(hw,hh),interpolation=cv2.INTER_AREA);a=s.astype(np.float32)
    for i in range(1,n):z=1+k*i/n;a+=cv2.warpAffine(s,np.float32([[z,0,c[0]*hw*(1-z)],[0,z,c[1]*hh*(1-z)]]),(hw,hh),borderMode=cv2.BORDER_REFLECT)
    b=cv2.resize((a/n).clip(0,255).astype(np.uint8),(W,H));return b
def burst(l,c,r,n,R0,R1,col,seed):
    if max(col)<150:return                                     # a flash lives two or three frames
    n=int(n*.8);R1*=.72
    g=np.random.default_rng(seed)
    for _ in range(n):a=g.uniform(0,2*np.pi);q0=R0*g.uniform(.6,1.3);q1=q0+R1*g.uniform(.2,1);d=np.array((np.cos(a),np.sin(a)));p=np.array(c);tw=d[::-1]*np.array((-1,1))*g.uniform(.5,1.9)*K*2;cv2.fillConvexPoly(l,np.int32([p+d*q0+tw,p+d*q0-tw,p+d*q1]),col,cv2.LINE_AA)
def arc(l,p0,p1,e,bow,w,col=(255,240,200)):
    """a crescent of light left by the blade: grows, thins, fades"""
    a=1 if e<.10 else max(0,1-(e-.10)/.38);g0=max(0,(e-.12)/.5);g1=min(1,e/.09)
    if a<=0:return
    p0,p1=np.array(p0,float),np.array(p1,float);d=p1-p0;nn=np.array((-d[1],d[0]))*bow;u=np.linspace(g0,g1,40)[:,None];mid=p0+d*u+nn*4*u*(1-u);th=np.sin(np.pi*np.linspace(0,1,40))[:,None]*w*a;n2=nn/(np.linalg.norm(nn)+1e-6);cv2.fillPoly(l,[np.int32(np.vstack([mid+n2*th,(mid-n2*th*.35)[::-1]]))],tuple(int(x*a) for x in col),cv2.LINE_AA)
def pulse_(t,a,b):return math.sin(math.pi*min(1,max(0,(t-a)/(b-a))))
def fx(im,n):
    """everything that is light and not an object"""
    t=n/24;s=next(i for i in range(len(F)-1) if t<F[i+1]-1e-6);tl=t-F[s];pj=f'{D}/{n:05d}.json';d=json.load(open(pj)) if os.path.exists(pj) else {};P_={k:np.array((v[0]*hw,v[1]*hh)) for k,v in d.get('pts',{}).items()};Z_={k:v[2] for k,v in d.get('pts',{}).items()};l=np.zeros((hh,hw,3),np.uint8);r=np.random.default_rng(n);k=K*.5
    if os.path.exists(pj[:-5]+'.png') and d.get('au',0)>.02:im=aura(im,cv2.imread(pj[:-5]+'.png',0),min(1,d['au'])*(.8 if s==29 else 1),n,t)
    th=d.get('th');e=tl-th if th is not None else -1;col=lambda c,a:tuple(int(max(0,x*a)) for x in c)
    def rays(c,m,q0,L0,c_=(170,140,90),sd=n):                  # speed lines that run out from a point
        g=np.random.default_rng(sd)
        for _ in range(m):a=g.uniform(0,6.283);dv=np.array((np.cos(a),np.sin(a)*1.5));r0=g.uniform(q0,1.1)*hw;p=c+dv*r0;p2=c+dv*(r0+g.uniform(.2,.7)*hw*L0);cv2.line(l,tuple(np.int32(p)),tuple(np.int32(p2)),c_,max(1,int(g.uniform(1,3.2)*k)),cv2.LINE_AA)
    if s==28 and e>=0:                                         # the aura opens
        c=P_['hit']
        for j,dl in enumerate((0,.07,.16,.55,1.05)):
            q=e-dl
            if 0<q<.7:ring(l,c+np.array((0,190*k)),1500*q*k,(22-4*j)*k*(1-q/.7),col(((255,240,190),(255,150,160),(255,214,96),(255,200,120),(255,190,120))[j],1-q/.7),.24)
        if e<.30:burst(l,c,r,20,240*k,900*k,col((255,240,200),1-e/.30),4)
        a=1 if e<.2 else max(0,1-(e-.2)/.9);w_=(26*np.exp(-e*7)+8)*k*a
        if a>0:cv2.fillConvexPoly(l,np.int32([(c[0]-w_*.3,-5),(c[0]+w_*.3,-5),(c[0]+w_,c[1]+160*k),(c[0]-w_,c[1]+160*k)]),col((255,236,200),a),cv2.LINE_AA)
        for _ in range(2 if e>.5 else 5):
            if r.random()<.75:x=r.uniform(-1,1);bolt(l,(c[0]+x*430*k,-10),(c[0]+x*300*k,c[1]+240*k),r,(255,236,200) if r.random()<.6 else (255,190,220),max(1,int(3.2*k)),.16)
        q=np.random.default_rng(3)
        for _ in range(60):x=c[0]+q.normal()*330*k;y=(c[1]+420*k-(q.random()*1100+e*q.uniform(260,760))*k)%(hh*1.0);L_=q.uniform(8,34)*k;cv2.line(l,(int(x),int(y)),(int(x),int(y+L_)),(255,225,150),max(1,int(2.4*k)),cv2.LINE_AA)
    def rings(c,L,v,w0,life,sq,cols):
        for j_,dl in enumerate(L):
            q=e-dl
            if .01<q<life:ring(l,c,v*q**.85*k,(w0-4*j_)*k*(1-q/life),col(cols[j_%len(cols)],1-q/life),sq)
    def eyes(a):
        for q in('e0','e1'):
            if q not in P_ or Z_[q]<=.2:continue
            c=P_[q]
            if not(-60<c[0]<hw+60 and -60<c[1]<hh+60):continue
            z=max(1.0,min(9,22/Z_[q]));w_=26*k*z**.7;L_=np.zeros((hh,hw),np.float32);r2=((gx-c[0])**2+(gy-c[1])**2);L_=np.exp(-r2/(2*(w_*1.1)**2))*.34+np.exp(-(((gx-c[0])/(w_*7.0))**2+((gy-c[1])/(w_*.16))**2))*.42;l[:]=cv2.add(l,(L_[...,None]*np.float32((90,190,255))*a*.42).clip(0,255).astype(np.uint8))
    if d.get('eye',0)>.05:eyes(d['eye']*(1 if s else (.55+.9*math.exp(-abs(tl-.34)*6))))
    G2=((190,226,255),(120,180,240));W2=((230,244,255),(150,206,255))
    if s in(3,7) and 0<=e<.6:rings(P_['gr'],(0,.08),900,8,.5,.24,W2)
    if s==19:
        for i_,t0 in enumerate(d.get('ti',())):
            q=tl-t0
            if 0<=q<.30 and 'b%d'%i_ in P_:
                rr=np.random.default_rng(int(t0*100)+int(q*24)//2);tp=(P_['top'][0]+(P_['b%d'%i_][0]-P_['top'][0])*.6,-20);a_=1 if q<.10 else (1-(q-.10)/.20)
                for _ in range(2):bolt(l,tp,P_['b%d'%i_],rr,col((255,244,225),a_),max(1,int(5*k*a_+1)),.20)
                ring(l,P_['b%d'%i_],900*(q+.02)*k,8*k*(1-q/.3),col(W2[0],a_),.25)
                if q<.09:burst(l,P_['b%d'%i_],rr,12,20*k,360*k,(255,240,220),3)
    if s==20 and 0<=e<.8:
        c=P_['hit'];rings(c,(0,.08),1500,16,.5,.95,((226,240,255),(200,190,255)))
        if e<.26:burst(l,c,r,22,40*k,700*k,col((226,238,255),1-e/.26),8)
        if e<.45:arc(l,(c[0]+30*k,c[1]-760*k),(c[0]-10*k,c[1]+420*k),e,.05,22*k)
    if s==21:
        for q,g_ in((tl-d.get('th2',[9])[0],700),(e,1700)):
            if .01<q<.6:ring(l,P_['gr'],g_*q**.8*k,11*k*(1-q/.6),col(G2[0],1-q/.6),.22)
        if e>0:rays(P_['gr'],8,.6,.7,(96,86,66))
    if s in(22,25,26) and d.get('speed',0)>.1:rays(P_['m'],int(15*d['speed']),.55,.8,(120,100,84))
    if s==18:rays(np.array((hw*.5,hh*.42)),13,.62,.7,(110,96,76))
    if s==24 and d.get('v',0)>.25:
        for j_ in range(4):q=((tl*1.9+j_*.25)%1.0);ring(l,P_['m'],(60+900*q**1.3)*k,(8+10*q)*k*(1-q),col((120,196,255),.6*d['v']*(1-q)*min(1,q*6)),1.0)
    if s==27:
        q=tl-d['th2'][0]
        if .01<q<.6:rings_=[ring(l,P_['gr'],v*q**.8*k,(13-4*i)*k*(1-q/.6),col(G2[i],1-q/.6),.24) for i,v in enumerate((2100,1400))]
        if 0<=e<.7:rings(P_['hit'],(0,.07,.16),1700,16,.6,1.0,((240,244,255),(255,220,180),(230,236,255)))
    if s==29 and 0<=e<.75:
        rings(P_['gr'],(0,.08,.2),1700,13,.6,.22,((255,244,210),(255,214,96),(255,190,150)))
        for _ in range(4):bolt(l,P_['gr'],P_['gr']+np.array((r.uniform(-1,1)*520*k,r.uniform(-.10,.22)*520*k)),r,col((255,240,200),1-e/.75),max(1,int(3*k)),.22)
    if s==30 and 0<=e<.9:
        c=P_['hit'];rings(c,(0,.06,.15),2100,22,.6,1.0,((255,250,235),(255,220,130),(200,236,255)))
        if e<.28:burst(l,c,r,24,30*k,760*k,col((240,244,255),1-e/.28),8)
    if s==33 and 0<=e<.6:
        c=P_['hit'];rings(c,(0,),1200,12,.5,.9,((200,236,255),))
        if e<.2:burst(l,c,r,14,60*k,520*k,col((190,230,255),1-e/.2),4)
    if s==36 and 0<=e<.2:burst(l,P_['hit'],r,9,14*k,90*k,(255,244,226),2)
    if l.any():
        mp_=pj[:-5]+'.png'
        if s==28 and e>.12 and os.path.exists(mp_):   # light passes behind him, not over his face
            q=cv2.GaussianBlur(cv2.resize(cv2.imread(mp_,0),(hw,hh)),(0,0),1.2);l=cv2.multiply(l,cv2.cvtColor(255-q,cv2.COLOR_GRAY2BGR),scale=1/255)
        im=add(im,glowup(l))
    return im,s,tl,e,d
def mist(im,c,e,R_,life,g=.5):
    """a cloud of fine water that swells and thins"""
    if not 0<=e<life:return im
    q=e/life;rr=R_*(.35+1.1*q**.5);cy=c[1]-R_*.35*q**.5;m=np.exp(-(((gx-c[0])/rr)**2+((gy-cy)/(rr*.55))**2));o=int(q*hh*.35);nm=NZ[o:o+hh];m=m*np.clip(nm*2.2-.55,0,1)*g*(1-q)**1.2*min(1,q*12)
    M=cv2.resize(m.astype(np.float32),(W,H))[...,None];return (im*(1-M)+np.float32((250,232,214))*M).clip(0,255).astype(np.uint8)
TH=_w(28,'dreams')+.10
H=H;HIT=dict(eye=F[0]+.36,tilt=F[0]+1.46,st1=F[3]+.46,st2=F[7]+.84,beam=F[12]+.10,look=F[15]+.66,l1=F[19]+.12,l2=F[19]+.42,l3=F[19]+.80,on=F[20]+.40,cut=F[20]+1.05,grab=F[21]+.36,lift=F[21]+.62,go=F[25]+.26,land=F[27]+.26,stop=F[27]+.70,step=F[29]+1.18,bonk=F[30]+.55,blink=F[32]+.24,b1=F[33]+.42,b2=F[33]+.75,b3=F[33]+.95,b4=F[33]+1.12)
SH=[(HIT['eye'],12,.10),(HIT['st1'],16,.10),(HIT['st2'],18,.10),(HIT['beam'],10,.08),(HIT['l1'],34,.12),(HIT['l2'],34,.12),(HIT['l3'],46,.16),(HIT['on'],20,.12),(HIT['cut'],40,.18),(HIT['grab'],26,.12),(HIT['lift'],36,.20),(HIT['go'],12,.10),(HIT['land'],54,.22),(HIT['stop'],26,.16),(TH,46,.28),(HIT['step'],26,.18),(HIT['bonk'],56,.28),(HIT['blink'],20,.10),(HIT['b1'],16,.10),(HIT['b2'],9,.08),(HIT['b3'],9,.08),(HIT['b4'],9,.08)]+[(F[24]+x,20,.16) for x in(.06,.86,1.60,2.10)]
PK=[(HIT['l3'],(.45,.8),1),(HIT['land'],(.45,.7),1),(TH,(.5,.55),1),(HIT['bonk'],(.42,.55),1)]
GN=np.random.default_rng(9).normal(0,1,(H//2+64,W//2+64)).astype(np.float32)
def chill(im,t):
    """when the sign stops the world: a quick breath of cold light"""
    return im
def shk(im,t):
    """hits: one white frame, one ink frame, then zoom blur and shake"""
    for j,(t0,c,ink) in enumerate(PK):
        i=int(round((t-t0)*24-.001)) if t>=t0-1e-3 else -1
        if ink and 0<=i<2:
            g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);g=cv2.GaussianBlur(g,(0,0),1.5*K);b=cv2.threshold(g,float(np.percentile(g[::4,::4],62)),255,cv2.THRESH_BINARY)[1]
            if i%2==1:b=255-b
            tint=np.float32((255,236,214) if i%2==0 else (255,214,150));im=(b[...,None].astype(np.float32)/255*tint).astype(np.uint8)
        elif 0<=i<9:im=cv2.addWeighted(im,1-.62*(1-i/9),radial(im,c,.16*(1-i/9)),.62*(1-i/9),0)
    for t0,a,d in SH:
        e=t-t0
        if 0<=e<d*4:
            k=a*np.exp(-e/d)*K;im=cv2.warpAffine(im,np.float32([[1+k/420,0,k*np.sin(e*61)-k*W/840],[0,1+k/420,k*np.cos(e*53)-k*H/840]]),(W,H),borderMode=cv2.BORDER_REFLECT)
            if k>8*K:q=int(k*.22);b,g,r=cv2.split(im);im=cv2.merge([np.roll(b,q,1),g,np.roll(r,-q,1)])
    return im
def fin(im,n):
    t=n/24;s=next((i for i in range(len(F)-1) if t<F[i+1]-1e-6),len(F)-2);im=chill(shk(im,t),t);tl=t-F[s]
    o=0
    if s==32:
        q=min(1,max(0,(tl-.24)/.10));im=(im.astype(np.float32)*(1-q)).astype(np.uint8)
    if s==33 and tl<.22:im=(im.astype(np.float32)*(tl/.22)**.7).astype(np.uint8)
    if s==43 and tl>2.0:im=(im.astype(np.float32)*(1-min(1,(tl-2.0)/.27))).astype(np.uint8)
    if o>0:im=cv2.addWeighted(im,1-o,np.full_like(im,(206,240,255)),o,0)
    cap(im,t);return im
import look
def frame(n,last=None):
    p=f'{D}/{n:05d}.exr'
    if not os.path.exists(p):return None
    lk=json.load(open(p[:-4]+'.json')).get('look',{});im=np.ascontiguousarray(look.full(p,**lk));im=grade(im);return fx(im,n)[0]
if __name__=='__main__':
    if OUT.endswith('.jpg'):                                   # test pictures: comp.py fr out.jpg 540 n n n
        L=[]
        for n in map(int,sys.argv[4:]):
            im=frame(n);im=np.zeros((H,W,3),np.uint8) if im is None else shk(im,n/24);cap(im,n/24);L.append(im)
        while len(L)%6:L.append(np.zeros((H,W,3),np.uint8))
        cv2.imwrite(OUT,cv2.vconcat([cv2.hconcat(L[i:i+6]) for i in range(0,len(L),6)]));sys.exit()
    a0,a1=(int(sys.argv[4]),int(sys.argv[5])) if len(sys.argv)>5 else (0,N)
    ff=subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 24 -i - -c:v libx264 -crf 19 -preset medium -pix_fmt yuv420p {OUT}'.split(),stdin=subprocess.PIPE);last=np.zeros((H,W,3),np.uint8)
    for n in range(a0,a1):
        im=frame(n)
        if im is not None:last=im
        im=fin(last.copy(),n);ff.stdin.write(cv2.cvtColor(im,cv2.COLOR_BGR2RGB).tobytes())
    ff.stdin.close();ff.wait();print(a1-a0,'frames')
