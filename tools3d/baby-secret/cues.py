LV=[(S(1),Z(9),.92),(S(22),Z(23),1.0)]
LQ=[(-1,Z(0),1.0),(S(10),Z(11),.6),(S(14),Z(16),.6),(S(24),Z(24),.85)]
LB=[(S(12),Z(13),1.05),(S(17)+.5,Z(21),.95)]
CROWD=[]
#FX
chime(wt(0,'secret'),.025)
def gg(a,n=6,g=.03):
    for i in range(n):
        k=q(.1);f=620+90*(i%3);hit(a+i*.13,np.sin(2*np.pi*(f*k+600*k*k))*np.sin(np.pi*k/.1),g)
gg(S(2)+.5,8);gg(wt(3,'she')+.1,8,.022);gg(S(6)+1.45,7,.022);gg(wt(24,'your')+.4,7,.022)
for i in range(6):clang(wt(3,'she')+.45+i*.14,.018)
pop(wt(5,'first'),.07);pop(wt(6,'mia')-.05,.07);crickets(S(10)+.6,Z(10),.012);growl(S(11)+.5,1.0,.02,80);chime(S(17)+.45,.035);boom(S(13)+.05,.06);boom(S(23)+.05,.05)
for i in range(12):pop(S(7)+.1+i*.12,.022)
