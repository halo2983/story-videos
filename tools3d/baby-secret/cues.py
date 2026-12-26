LV=[(S(1),Z(10),.92),(S(25),Z(26),1.0)]
LQ=[(-1,Z(0),1.0),(S(12),Z(13),.6),(S(17),Z(19),.6),(S(27),Z(27),.85)]
LB=[(S(15),Z(16),1.05),(S(20)+.5,Z(24),.95)]
CROWD=[]
#FX
chime(wt(0,'secret'),.025)
def gg(a,n=6,g=.03):
    for i in range(n):
        k=q(.1);f=620+90*(i%3);hit(a+i*.13,np.sin(2*np.pi*(f*k+600*k*k))*np.sin(np.pi*k/.1),g)
gg(S(2)+.5,8);gg(wt(4,'she')+.1,8,.022);gg(S(7)+1.45,7,.022);gg(wt(27,'your')+.4,7,.022)
for i in range(6):clang(wt(4,'she')+.45+i*.14,.018)
pop(wt(6,'first'),.07);pop(wt(7,'mia')-.05,.07);crickets(S(12)+.6,Z(12),.012);growl(S(13)+.5,1.0,.02,80);chime(S(20)+.45,.035);boom(S(16)+.05,.06);boom(S(26)+.05,.05)
for i in range(12):pop(S(8)+.1+i*.12,.022)

