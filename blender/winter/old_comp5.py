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
FS='/home/claude/kit/Cinzel.ttf'
def fserif(z):f=ImageFont.truetype(FS,int(z));f.set_variation_by_axes([900]);return f
METAL={'gold':((255,250,214),(255,205,92),(176,96,22),(255,226,140)),'ice':((255,255,255),(170,226,255),(52,120,214),(214,246,255)),'ember':((255,240,200),(255,140,52),(170,34,10),(255,190,110)),'rose':((255,250,250),(255,176,190),(190,40,80),(255,214,222)),'steel':((255,255,255),(214,222,238),(120,132,164),(240,246,255))}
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
KD={'M':'steel','kid':'ice','crag':'ember','rex':'rose'}
def card(g):
    q=id(g)
    if q not in C:
        who=g['who'];ws=g['w'];b=[x for x in ws if x[3]];a=[x for x in ws if not x[3]];base=KD[who];hot='gold' if who=='M' else base
        if b and a and ws[-1][3]:C[q]=draw([[x[0] for x in a],[x[0] for x in b]],[[base]*len(a),[hot]*len(b)],[74,128],300)
        else:C[q]=draw([[x[0] for x in ws]],[[hot if x[3] else base for x in ws]],[122 if b else 88],300)
    return C[q]
TITLE=draw([['THE'],['WEAKEST'],['SWORD']],[['steel'],['gold'],['steel']],[70,150,120],420)
def over(im,m,y):
    y=int(y);a0=max(0,-y);m=m[a0:];y=max(0,y);m=m[:H-y];al=cv2.cvtColor(m[:,:,3],cv2.COLOR_GRAY2BGR);r=im[y:y+m.shape[0]];im[y:y+m.shape[0]]=cv2.add(cv2.multiply(r,255-al,scale=1/255),cv2.multiply(m[:,:,:3],al,scale=1/255))
x=np.arange(256)/255;c=np.clip(x*1.02,0,1);c=c+.05*(c-.5)*4*c*(1-c);LU=np.uint8(255*np.stack([np.clip(c*.985+.012*(1-x),0,1),np.clip(c,0,1),np.clip(c*1.02,0,1)],1)).reshape(1,256,3);SA=np.uint8(np.clip(np.arange(256)*1.03,0,255))
yy,xx=np.mgrid[0:H,0:W];VG=cv2.cvtColor(np.uint8(255*np.clip(1.04-.12*(((xx/W-.5)*1.5)**2+((yy/H-.47)*1.25)**2),0,1)),cv2.COLOR_GRAY2BGR)
def grade(im):
    im=cv2.resize(im,(W,H),interpolation=cv2.INTER_LANCZOS4);b=cv2.GaussianBlur(im,(0,0),1.6*K+.01);im=cv2.addWeighted(im,1.45,b,-.45,0);im=cv2.LUT(im,LU);h=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);h[:,:,1]=cv2.LUT(h[:,:,1],SA);im=cv2.cvtColor(h,cv2.COLOR_HSV2BGR)
    s=cv2.resize(im,(270,480),interpolation=cv2.INTER_AREA);hot=cv2.subtract(s,(225,225,225,0));g=cv2.addWeighted(cv2.GaussianBlur(hot,(0,0),4),.45,cv2.GaussianBlur(hot,(0,0),18),.50,0);im=cv2.add(im,cv2.resize(g,(W,H)));return cv2.multiply(im,VG,scale=1/255)
CY={0:.80,6:.90,9:.90,14:.86,16:.86,17:.80,20:.86,21:.88,23:.86,25:.86,26:.88,28:.86,31:.88,32:.86,33:.32,34:.86,29:.86,5:.86,10:.86,11:.80}
def cap(im,t):
    if t<F[1]-.02:over(im,TITLE,int(H*.05))
    g=next((g for g in reversed(GR) if g['w'][0][1]<=t+.01),None)
    if not g or t>g['w'][-1][2]+.40 or t>=F[g['s']+1]:return
    m=card(g);q=min(1,(t-g['w'][0][1])/.09);s=1.14-.14*(1-(1-q)**3)
    if q<1:m=cv2.warpAffine(m,cv2.getRotationMatrix2D((W/2,m.shape[0]/2),0,s),(W,m.shape[0]))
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
    g=np.random.default_rng(seed)
    for _ in range(n):a=g.uniform(0,2*np.pi);q0=R0*g.uniform(.6,1.3);q1=q0+R1*g.uniform(.2,1);d=np.array((np.cos(a),np.sin(a)));p=np.array(c);tw=d[::-1]*np.array((-1,1))*g.uniform(1,3.2)*K*2;cv2.fillConvexPoly(l,np.int32([p+d*q0+tw,p+d*q0-tw,p+d*q1]),col,cv2.LINE_AA)
def arc(l,p0,p1,e,bow,w,col=(255,240,200)):
    """a crescent of light left by the blade: grows, thins, fades"""
    a=1 if e<.10 else max(0,1-(e-.10)/.38);g0=max(0,(e-.12)/.5);g1=min(1,e/.09)
    if a<=0:return
    p0,p1=np.array(p0,float),np.array(p1,float);d=p1-p0;nn=np.array((-d[1],d[0]))*bow;u=np.linspace(g0,g1,40)[:,None];mid=p0+d*u+nn*4*u*(1-u);th=np.sin(np.pi*np.linspace(0,1,40))[:,None]*w*a;n2=nn/(np.linalg.norm(nn)+1e-6);cv2.fillPoly(l,[np.int32(np.vstack([mid+n2*th,(mid-n2*th*.35)[::-1]]))],tuple(int(x*a) for x in col),cv2.LINE_AA)
def fx(im,n):
    """everything that is light and not an object"""
    t=n/24;s=next(i for i in range(len(F)-1) if t<F[i+1]-1e-6);tl=t-F[s];pj=f'{D}/{n:05d}.json';d=json.load(open(pj)) if os.path.exists(pj) else {};P_={k:np.array((v[0]*hw,v[1]*hh)) for k,v in d.get('pts',{}).items()};Z_={k:v[2] for k,v in d.get('pts',{}).items()};l=np.zeros((hh,hw,3),np.uint8);r=np.random.default_rng(n);k=K*.5
    if os.path.exists(pj[:-5]+'.png') and d.get('au',0)>.02:im=aura(im,cv2.imread(pj[:-5]+'.png',0),min(1,d['au']),n,t)
    th=d.get('th');e=tl-th if th is not None else -1
    if s==6 and .30<tl<.62:                                    # a sad little twinkle on the rusty sword
        pass
    if s==10:
        te=_w(10,'mountain')-F[10];e=tl-te
        if 0<=e<.6:c=P_['eyes'];a=np.exp(-e*5);cv2.line(l,(int(c[0]-240*k*(1+e*3)),int(c[1])),(int(c[0]+240*k*(1+e*3)),int(c[1])),(int(40*a),int(150*a),int(255*a)),max(1,int(7*k*a)),cv2.LINE_AA)
    if s==13 and 0<=e<.5:
        c=P_['hit'];a=1-e/.5
        if e<.22:burst(l,c,r,16,40*k,300*k,(int(200*a),int(230*a),255),7)
        ring(l,c,(60+900*e)*k,10*k*a,(int(190*a),int(215*a),int(255*a)),.8)
    if s==19 and e>=0:
        c=P_['hit'];a=max(0,1-e/.75)
        if e<.25:burst(l,c,r,22,30*k,460*k,(255,236,200),3)
        for j,dl in enumerate((0,.08,.18)):
            q=e-dl
            if 0<q<.6:ring(l,c,1300*q*k,(16-4*j)*k*(1-q/.6),tuple(int(x*(1-q/.6)) for x in((255,226,150),(255,170,170),(90,170,255))[j]),.42)
        f=.55+.45*np.sin(t*60);cv2.circle(l,tuple(np.int32(c)),int((9+8*f)*k),(255,250,235),-1,cv2.LINE_AA);[bolt(l,c,c+np.array((np.cos(q),np.sin(q)))*r.uniform(60,200)*k,r,(255,230,170),max(1,int(3*k)),.3) for q in r.uniform(0,6.28,2+int(4*a))]
    if s==20:
        c=P_['hit']
        if 0<=e<.45:a=1-e/.45;burst(l,c,r,18,60*k,420*k,tuple(int(x*a) for x in(255,236,190)),9);ring(l,c,1000*e*k,12*k*a,tuple(int(x*a) for x in(255,220,150)),1.0)
        elif e<0 and tl>.3 and n%4<2:bolt(l,c,c+r.normal(size=2)*110*k,r,(255,236,190),max(1,int(3*k)),.3)
    if s==21 and e>=0:
        c=P_['hit'];
        for j,dl in enumerate((0,.07,.16)):
            q=e-dl
            if 0<q<.7:ring(l,P_['hit']+np.array((0,130*k)),1700*q*k,(20-5*j)*k*(1-q/.7),tuple(int(x*(1-q/.7)) for x in((255,240,190),(255,150,160),(255,214,96))[j]),.26)
        if e<.35:burst(l,c,r,18,300*k,900*k,tuple(int(x*(1-e/.35)) for x in(255,240,200)),4)
        for _ in range(2 if e>.5 else 5):
            if r.random()<.8:x=r.uniform(-1,1);bolt(l,(c[0]+x*420*k,-10),(c[0]+x*300*k,c[1]+260*k),r,(255,236,200) if r.random()<.6 else (255,190,220),max(1,int(3.4*k)),.16)
        q=np.random.default_rng(3)
        for _ in range(46):x=c[0]+q.normal()*300*k;y=(c[1]+500*k-(q.random()*1100+e*q.uniform(260,760))*k)%(hh*1.0);L_=q.uniform(8,34)*k;cv2.line(l,(int(x),int(y)),(int(x),int(y+L_)),(255,225,150),max(1,int(2.4*k)),cv2.LINE_AA)
    if s==22 and 'b' in P_:
        b,tp=P_['b'],P_['top'];a=min(1,tl/.12);[bolt(l,b+(tp-b)*r.uniform(.05,.5),b+(tp-b)*r.uniform(.3,.95)+np.array((r.normal()*90*k,0)),r,(255,230,180),max(1,int(3*k)),.22) for _ in range(5)]
        for j in range(4):
            q=(tl-.10*j)/.95
            if 0<q<1:c=b+(tp-b)*(.72);ring(l,c,1500*q*k,14*k*(1-q),tuple(int(x*(1-q)) for x in(255,205,130)),.16)
        q=tl/.8
        if q<1:ring(l,b,1200*q*k,20*k*(1-q),tuple(int(x*(1-q)) for x in(255,226,160)),.14)
        if tl<.3:burst(l,b,r,20,40*k,700*k,tuple(int(x*(1-tl/.3)) for x in(255,240,200)),5)
    if s==24:
        c=np.array((hw*.5,hh*.36));g=np.random.default_rng(n)
        for _ in range(34):a=g.uniform(0,6.283);dv=np.array((np.cos(a),np.sin(a)*1.5));q0=g.uniform(.62,1.0)*hw*.95;p=c+dv*q0;p2=c+dv*(q0+g.uniform(.2,.7)*hw);cv2.line(l,tuple(np.int32(p)),tuple(np.int32(p2)),(150,120,80),max(1,int(g.uniform(1,3.4)*k)),cv2.LINE_AA)
    if s==25 and d:
        i=d['cut'];q=d['e']-d['th'];p0,p1,h_=P_['p0'],P_['p1'],P_['hit']
        if d['e']<d['th'] and d['e']>.05:u=(d['e']/d['th'])**1.6*.5;m_=P_['m'];cv2.line(l,tuple(np.int32(p0+(p1-p0)*max(0,u-.28))),tuple(np.int32(m_)),(210,150,90),max(1,int(12*k)),cv2.LINE_AA)
        if q>=-.02:
            q=max(0,q);dv=(p1-p0);dv/=np.linalg.norm(dv)+1e-6;arc(l,h_-dv*hw*.75,h_+dv*hw*.75,q,(.07,-.07,.05)[i],50*k)
            if q<.2:burst(l,h_,r,18,30*k,560*k,tuple(int(x*(1-q/.2)) for x in(255,240,205)),20+i)
            if q<.45:ring(l,h_,1300*q*k,14*k*(1-q/.45),tuple(int(x*(1-q/.45)) for x in(255,190,150)),.9)
    if s==27 and d and e>=0:
        x=P_['face'][0];a=1 if e<.25 else max(0,1-(e-.25)/.85);w_=(34*np.exp(-e*9)+7)*k*a
        cv2.fillConvexPoly(l,np.int32([(x-w_*.2,-5),(x+w_*.2,-5),(x+w_,hh*.5),(x+w_*.2,hh+5),(x-w_*.2,hh+5),(x-w_,hh*.5)]),tuple(int(v*a) for v in(255,246,222)),cv2.LINE_AA)
        if e<.6:[bolt(l,(x,r.uniform(0,hh)),(x+r.normal()*260*k,r.uniform(0,hh)),r,(255,226,180),max(1,int(3*k)),.25) for _ in range(5)]
        if .1<e<.8:ring(l,P_['face'],1700*(e-.1)*k,18*k*(1-(e-.1)/.7),tuple(int(v*(1-(e-.1)/.7)) for v in(255,200,150)),.7)
    if s==28 and 'hit' in P_ and 0<=e<.8:q=e/.8;ring(l,P_['hit'],1500*q*k,20*k*(1-q),tuple(int(x*(1-q)) for x in(170,150,190)),.12)
    if l.any():im=add(im,glowup(l))
    return im,s,tl,e,d
SH=[(F[4]+.38,14,.14),(_w(10,'mountain'),10,.12),(F[11],16,.7),(F[11]+1.3,18,.25),(_w(13,'broke',2)-.02,30,.16),(F[19]+.72,52,.20),(_w(20,'off',2)-.06,22,.14),(_w(21,'blade',2)+.10,50,.30),(F[22],30,.40),(F[25]+.34,40,.14),(F[25]+.34+(F[26]-F[25])/3,40,.14),(F[25]+.34+2*(F[26]-F[25])/3,40,.14),(F[27]+1.05,56,.26),(_w(28,'down',2)+.05,44,.30),(_w(29,'found',2)+.02,10,.10)]
PK=[(F[19]+.72,(.5,.42)),(_w(21,'blade',2)+.10,(.5,.55)),(F[25]+.34,(.5,.4)),(F[25]+.34+(F[26]-F[25])/3,(.5,.45)),(F[25]+.34+2*(F[26]-F[25])/3,(.5,.4)),(F[27]+1.05,(.5,.45)),(_w(13,'broke',2)-.02,(.5,.5))]
def shk(im,t):
    """hits: one white frame, one ink frame, then zoom blur and shake"""
    for j,(t0,c) in enumerate(PK):
        i=int(round((t-t0)*24-.001)) if t>=t0-1e-3 else -1
        last=j==5
        if 0<=i<(4 if last else 2):
            g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);g=cv2.GaussianBlur(g,(0,0),1.5*K);b=cv2.threshold(g,62 if last else 78,255,cv2.THRESH_BINARY)[1]
            if i%2==1:b=255-b
            tint=np.float32((255,236,214) if i%2==0 else (255,214,150));im=(b[...,None].astype(np.float32)/255*tint).astype(np.uint8)
        elif 0<=i<9:im=cv2.addWeighted(im,1-.62*(1-i/9),radial(im,c,.16*(1-i/9)),.62*(1-i/9),0)
    for t0,a,d in SH:
        e=t-t0
        if 0<=e<d*4:
            k=a*np.exp(-e/d)*K;im=cv2.warpAffine(im,np.float32([[1+k/420,0,k*np.sin(e*61)-k*W/840],[0,1+k/420,k*np.cos(e*53)-k*H/840]]),(W,H),borderMode=cv2.BORDER_REFLECT)
            if k>8*K:q=int(k*.22);b,g,r=cv2.split(im);im=cv2.merge([np.roll(b,q,1),g,np.roll(r,-q,1)])
    q=(F[-1]-.02-t)/.30
    if q<1:im=cv2.convertScaleAbs(im,alpha=max(0,q)*.85+.15)
    return im
def frame(n,last=None):
    p=f'{D}/{n:05d}.jpg'
    if not os.path.exists(p):return None
    im=grade(cv2.imread(p));im=fx(im,n)[0];return im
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
        im=shk(last.copy(),n/24);cap(im,n/24);ff.stdin.write(cv2.cvtColor(im,cv2.COLOR_BGR2RGB).tobytes())
    ff.stdin.close();ff.wait();print(a1-a0,'frames')
