LV=[(S(1),Z(4),.95),(S(8),Z(9),.85),(S(17),Z(18),.85)]
LQ=[(-1,Z(0),1.0),(S(5),Z(7),.65),(S(10),Z(13),.6),(S(16),Z(16),.6),(S(24),Z(24),.85)]
LB=[(S(14),Z(15),1.05),(S(19),Z(19),.9),(S(20)+.8,Z(23),.85)]
CROWD=[]
#FX
chime(wt(0,'refund')-.1,.035)
for w in('pizza','haircut','tuesday'):pop(wt(1,w)-.05,.07)
bell(S(10)+.02,.06);boom(wt(6,'something')+.02,.06);wind(S(7),Z(7),.018);crickets(S(9)+.8,Z(9),.012);crickets(S(3)+2.2,Z(3),.012);pop(wt(15,'hat')-.05,.07)
k=q(.9);hit(wt(15,'fell')+.32,noise(len(k),300,5000)*np.exp(-k*4.5),.12)
steps(S(19),Z(19),.17,.03);chime(wt(21,'months',2),.03);k=q(1.8);hit(wt(22,'boat',2)+.1,noise(len(k),150,900)*(.6+.4*np.sin(2*np.pi*8*k))*np.sin(np.pi*k/1.8),.05)
