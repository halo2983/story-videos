"""The film look: from linear light (EXR) to a graded picture. haze by distance, sun bloom, soft film curve, warm lights and cool shadows, vignette."""
import cv2,numpy as np,OpenEXR
def read(p):
    f=OpenEXR.File(p,separate_channels=False);im=z=None
    for q in f.parts:
        for k,c in q.channels.items():
            if 'Combined' in k and im is None:im=c.pixels[...,:3].astype(np.float32)
            elif 'Depth' in k:z=c.pixels.astype(np.float32);z=z if z.ndim==2 else z[...,0]
    return im,(np.full(im.shape[:2],1e4,np.float32) if z is None else z)
DEF=dict(ev=0.75,haze=(.95,.74,.62),hd=0,hs=8,hmax=.85,bloom=.10,thr=1.0,warm=1.0,sat=1.08,con=1.0,vig=.30,tint=(1,1,1))
def curve(x):                                               # filmic: soft shoulder, slight toe
    a,b,c,d,e=2.51,.03,2.43,.59,.14;x=x*.62;return np.clip((x*(a*x+b))/(x*(c*x+d)+e),0,1)
def look(im,z,**k):
    k={**DEF,**k};h,w=z.shape;im=np.nan_to_num(np.clip(im,0,60))*2**k['ev']*np.float32(k['tint'])
    if k['hd']>0:q=(1-np.exp(-np.clip(z-k['hs'],0,None)/k['hd']))*k['hmax'];q=np.where(z>5e3,0,q).astype(np.float32);q=cv2.medianBlur((np.clip(q,0,1)*255).astype(np.uint8),5).astype(np.float32)/255;q=cv2.GaussianBlur(q,(0,0),max(.6,w/500))[...,None];im=im*(1-q)+np.float32(k['haze'])*q
    if k['bloom']>0:
        b=np.clip(im-k['thr'],0,12);s=cv2.resize(b,(w//2,h//2),interpolation=cv2.INTER_AREA);o=np.zeros_like(s);g=s
        for i,a in enumerate((1.0,.9,.75,.6,.5,.4)):g=cv2.GaussianBlur(g,(0,0),2.2);o+=cv2.resize(g,(w//2,h//2),interpolation=cv2.INTER_LINEAR)*a;g=cv2.resize(g,(max(8,g.shape[1]//2),max(8,g.shape[0]//2)),interpolation=cv2.INTER_AREA)
        soft=cv2.resize(cv2.GaussianBlur(cv2.resize(im,(w//4,h//4),interpolation=cv2.INTER_AREA),(0,0),7),(w,h));im=im*.93+np.clip(soft,0,3)*.07+cv2.resize(o,(w,h))*k['bloom']
    l=im.max(2,keepdims=True)+1e-6;a=curve(im);b=im/l*curve(l);im=a*.65+b*.35
    im=np.power(im,1/2.2);y=im@np.float32((.3,.59,.11));y=y[...,None];im=y+(im-y)*k['sat'];im+=k['warm']*(np.float32((.020,.004,-.022))*np.clip(y*1.5-.5,0,1)+np.float32((-.010,.000,.022))*np.clip(.55-y,0,1));im=(im-.5)*k['con']+.5
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);r=((xx/w-.5)**2*1.1+(yy/h-.5)**2)*2;im*=(1-k['vig']*np.clip(r-.12,0,1))[...,None];return (np.clip(im,0,1)*255+.5).astype(np.uint8)[...,::-1]
def full(p,wh=None,**k):
    im,z=read(p)
    if wh:im=cv2.resize(im,wh,interpolation=cv2.INTER_CUBIC);z=cv2.resize(z,wh,interpolation=cv2.INTER_LINEAR)
    return look(im,z,**k)
