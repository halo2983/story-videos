"""Drawing kit for 'In this town' stories. People stand on (x,y); a person is about 600 tall at s=1."""
import math
def grad(i,*c):return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1">'+''.join(f'<stop offset="{k/(len(c)-1)}" stop-color="{v}"/>' for k,v in enumerate(c))+'</linearGradient>'
defs=grad('eve','#2b2358','#a2466e','#f79a5b')+grad('night','#0c1033','#2c3673')+grad('day','#5cb6d9','#d8f0e6')+grad('road','#4a3f63','#231d3a')+'<radialGradient id="g"><stop offset="0" stop-color="#fff3c0" stop-opacity=".95"/><stop offset="1" stop-color="#ffb84a" stop-opacity="0"/></radialGradient>'
R=lambda x,y,w,h,c,r=0,e='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}" {e}/>'
C=lambda x,y,r,c,e='':f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {e}/>'
T=lambda x,y,t,z,c,e='':f'<text x="{x}" y="{y}" font-family="Poppins" font-weight="700" font-size="{z}" fill="{c}" text-anchor="middle" {e}>{t}</text>'
G=lambda s,x=0,y=0,k=1,r=0:f'<g transform="translate({x} {y}) scale({k}) rotate({r})">{s}</g>'
glow=lambda x,y,r:C(x,y,r,'url(#g)')
bg=lambda g:R(-120,-120,1320,2160,f'url(#{g})')
def wall(c,c2,floor=1120,f='#5a3a3a'):return R(-120,-120,1320,2160,c)+''.join(R(x,-120,60,2160,c2) for x in range(-90,1200,180))+R(-120,floor,1320,1000,f)+R(-120,floor-22,1320,24,'#00000033')
def person(x,y,s=1,coat='#d9473f',skin='#e9b48f',hair='#4a2a22',L=20,Rt=20,face='flat',shadow=0,step=0,legs='#2b2a45',flip=1,extra=''):
    """L and Rt: arm angles, 0 hangs down, 90 straight out, 170 up. shadow=1 is a living shadow."""
    if shadow:coat=skin=hair=legs='#100c1c'
    arm=lambda sd,a:f'<g transform="translate({sd*66} -395) rotate({-sd*a})"><path d="M0 0V165" stroke="{coat}" stroke-width="46" stroke-linecap="round"/><circle cx="0" cy="180" r="25" fill="{skin}"/></g>'
    leg=lambda sd:f'<path d="M{sd*36} -190L{sd*(36+step)} -18" stroke="{legs}" stroke-width="52" stroke-linecap="round"/><path d="M{sd*(36+step)-22} -4h62" stroke="{"#100c1c" if shadow else "#1b1626"}" stroke-width="26" stroke-linecap="round"/>'
    ew='#ffffff' if shadow else '#1b1626'
    eyes=f'<ellipse cx="-20" cy="-505" rx="{11 if shadow else 8}" ry="{13 if shadow else 9}" fill="{ew}"/><ellipse cx="30" cy="-505" rx="{11 if shadow else 8}" ry="{13 if shadow else 9}" fill="{ew}"/>'
    mouth={'flat':f'<path d="M-12 -466H24"','smile':f'<path d="M-18 -474Q6 -446 32 -474"','o':'<path d="M0 -462a8 10 0 1 0 .1 0"'}[face]+f' stroke="{ew}" stroke-width="7" fill="none" stroke-linecap="round"/>'
    h='' if shadow else f'<path d="M-76 -505Q-86 -606 4 -606Q92 -604 78 -505Q66 -556 20 -560Q-40 -562 -76 -505Z" fill="{hair}"/>'
    return f'<g transform="translate({x} {y}) scale({s*flip} {s})">{leg(-1)}{leg(1)}{arm(-1,L)}<path d="M-84 -180L-70 -395Q-66 -430 -30 -432H30Q66 -430 70 -395L84 -180Z" fill="{coat}"/>{arm(1,Rt)}<circle cx="0" cy="-510" r="76" fill="{skin}"/>{h}{eyes}{mouth}{extra}</g>'
def cast(x,y,s=1,o=.55,sk=-38):return f'<g transform="translate({x} {y}) skewX({sk}) scale({s} {-s*.45})" fill="#100c1c" opacity="{o}"><path d="M-84 -180L-70 -432H70L84 -180L60 0H-60Z"/><circle cx="0" cy="-510" r="76"/></g>'
def house(x,y,s=1,c='#e8c06a',roof='#7a3148',lit=1,door='#3e6b6f'):
    w='#ffe08a' if lit else '#38355c'
    return G(R(-230,-420,460,420,c)+f'<path d="M-280 -410L0 -640L280 -410Z" fill="{roof}"/>'+R(110,-620,60,140,roof)+R(-55,-210,110,210,door,8)+C(34,-100,8,'#ffe08a')+R(-190,-340,100,110,w,6)+R(90,-340,100,110,w,6)+f'<path d="M-140 -340v110M-190 -285h100M140 -340v110M90 -285h100" stroke="#5b2b3c" stroke-width="8"/>'+R(-90,0,180,24,'#8d7b9a',4)+R(100,-420,130,420,'#00000022'),x,y,s)
def lamp(x,y,s=1):return G(R(-9,-760,18,760,'#1c1833')+f'<path d="M0 -755Q0 -820 90 -820" stroke="#1c1833" stroke-width="18" fill="none"/>'+f'<path d="M50 -830h90l22 40H28Z" fill="#1c1833"/>'+R(40,-792,108,16,'#ffe9a0',8),x,y,s)
def street(sky='eve',y=1120,houses=1):
    h=''.join(house(a,y-60,b,c,d) for a,b,c,d in[(60,.8,'#c98a6b','#4b2550'),(520,.95,'#e8c06a','#7a3148'),(980,.85,'#7fa79b','#3a3560')]) if houses else ''
    return bg(sky)+(''.join(C((i*397)%1300-110,(i*i*61+i*113)%560-90,2.4,'#fff') for i in range(45)) if sky=='night' else '')+h+R(-120,y-62,1320,70,'#8a6a86')+R(-120,y,1320,1000,'url(#road)')+''.join(R(a,y+330,170,16,'#e8c06a',8) for a in range(-60,1200,300))
def clock(x,y,r,hh,mm):
    a=math.radians(mm*6);b=math.radians((hh%12+mm/60)*30)
    return C(x,y,r*1.12,'#2a2044')+C(x,y,r,'#f7efd9')+''.join(f'<path d="M{x+r*.82*math.sin(q)} {y-r*.82*math.cos(q)}L{x+r*.93*math.sin(q)} {y-r*.93*math.cos(q)}" stroke="#2a2044" stroke-width="{r*.05}"/>' for q in[k*math.pi/6 for k in range(12)])+f'<path d="M{x} {y}L{x+r*.5*math.sin(b)} {y-r*.5*math.cos(b)}" stroke="#2a2044" stroke-width="{r*.09}" stroke-linecap="round"/><path d="M{x} {y}L{x+r*.75*math.sin(a)} {y-r*.75*math.cos(a)}" stroke="#d9473f" stroke-width="{r*.06}" stroke-linecap="round"/>'+C(x,y,r*.07,'#2a2044')
def car(x,y,s=1,c='#d9473f',driver=''):return G(f'<path d="M-190 -170Q-170 -300 -60 -305H90Q170 -300 215 -170Z" fill="{c}"/><path d="M-155 -175Q-135 -275 -55 -278H10V-175Z M30 -278H85Q145 -275 180 -175H30Z" fill="#bfe3e6"/>{driver}'+R(-300,-180,600,130,c,46)+R(-300,-100,600,20,'#00000030')+C(-175,-45,62,'#1b1626')+C(-175,-45,28,'#b9b4c8')+C(175,-45,62,'#1b1626')+C(175,-45,28,'#b9b4c8')+R(262,-150,38,36,'#ffe9a0',10),x,y,s)
def case(x,y,s=1):return G('<path d="M-40 -150v-40h80v40" stroke="#5b2b1c" stroke-width="16" fill="none"/>'+R(-105,-155,210,155,'#b5713c',16)+R(-70,-155,18,155,'#7c4522')+R(52,-155,18,155,'#7c4522'),x,y,s)
def sign(x,y,lines,w=620,z=74,c='#2f6b57'):
    h=70+len(lines)*z*1.25;return R(x-w/2+60,y,24,1300,'#3b3350')+R(x+w/2-84,y,24,1300,'#3b3350')+R(x-w/2,y,w,h,'#f7efd9',26)+R(x-w/2+14,y+14,w-28,h-28,c,18)+''.join(T(x,y+40+z*(1.25*i+.85),t,z,'#f7efd9') for i,t in enumerate(lines))
def porch(sky='night',opened=0):return bg(sky)+R(-120,-120,1320,1260,'#5f7f93')+''.join(R(-120,k,1320,8,'#4a6679') for k in range(-60,1130,95))+R(300,300,480,830,'#efe2c2',6)+(R(340,340,400,790,'#ffd98a')+f'<path d="M340 340L180 400V1190L340 1130Z" fill="#a83b45"/>' if opened else R(340,340,400,790,'#a83b45')+R(385,400,130,270,'#8b2b38',8)+R(565,400,130,270,'#8b2b38',8)+R(385,730,310,330,'#8b2b38',8)+C(700,760,20,'#ffd98a'))+R(-120,1130,1320,60,'#a98868')+R(-120,1190,1320,1000,'#6b5146')+''.join(R(-120,k,1320,7,'#54403a') for k in range(1290,2000,110))+R(880,430,70,120,'#2a2044',14)+R(893,450,44,80,'#ffe9a0',8)
N=lambda s,d=.5,a='none':dict(svg=s,depth=d,anim=a)
A=lambda s,d=.5,a='pulse':dict(svg=s,depth=d,anim=a,mode='add')
