import cv2,numpy as np,subprocess
src=cv2.VideoCapture('/tmp/moon.mp4');F=[]
W,H=1080,1920;p=subprocess.Popen('ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 24 -i - -i final.wav -map 0:v -map 1:a -c:v libx264 -crf 19 -preset veryfast -maxrate 11M -bufsize 22M -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart -shortest /home/claude/Milo_Ep4_The_Moon.mp4',shell=True,stdin=subprocess.PIPE)
A,B=969,981;TH=40.62;hold=[];out=[0]
yy,xx=np.mgrid[0:H:4,0:W:4];rad=np.clip(1-np.hypot((xx-W/2)/W,(yy-H*.45)/H*1.4),0,1)**1.5;rad=cv2.resize((rad*255).astype(np.uint8),(W,H));glow=cv2.merge([(rad*.55).astype(np.uint8),(rad*.90).astype(np.uint8),rad])
def w(im):
    t=out[0]/24;e=t-TH
    if 0<=e<1.3:
        k=40*np.exp(-e/.24);im=cv2.warpAffine(im,np.float32([[1+k/420,0,k*np.sin(e*61)-k*W/840],[0,1+k/420,k*np.cos(e*53)-k*H/840]]),(W,H),borderMode=cv2.BORDER_REFLECT);g=.75*np.exp(-e*4)+.16*(1.3-e)*(1+.4*np.sin(e*17.8));im=cv2.addWeighted(im,1,glow,float(min(1,g)),0)
    p.stdin.write(im.tobytes());out[0]+=1
n=0
while 1:
    ok,im=src.read()
    if not ok:break
    if A<=n<=B:hold.append(im)
    if n==B:
        m=B-A+24
        for j in range(m+1):
            u=j/m*(B-A);a=int(u);b=min(a+1,B-A);w(cv2.addWeighted(hold[a],1-(u-a),hold[b],u-a,0))
        hold=[]
    elif not A<=n<=B:w(im)
    n+=1
p.stdin.close();p.wait();print(n,out[0])
