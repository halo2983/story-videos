LV=[(S(1),Z(5),.95),(S(10),Z(11),.85),(S(19),Z(20),.85)]
LQ=[(-1,Z(0),1.0),(S(6),Z(8),.65),(S(12),Z(15),.6),(S(18),Z(18),.6),(S(27),Z(27),.85)]
LB=[(S(16),Z(17),1.05),(S(21),Z(21),.9),(S(23)+.8,Z(26),.85)]
CROWD=[]
#FX
chime(wt(0,'refund')-.1,.035)
for w in('pizza','haircut','tuesday'):pop(wt(1,w)-.05,.07)
bell(S(12)+.02,.06);boom(wt(7,'something')+.02,.06);wind(S(8),Z(8),.018);crickets(S(11)+.8,Z(11),.012);crickets(S(3)+2.2,Z(3),.012);pop(wt(17,'hat')-.05,.07)
k=q(.9);hit(wt(17,'fell')+.32,noise(len(k),300,5000)*np.exp(-k*4.5),.12)
steps(S(21),Z(21),.17,.03);chime(wt(24,'months',2),.03);k=q(1.8);hit(wt(25,'boat',2)+.1,noise(len(k),150,900)*(.6+.4*np.sin(2*np.pi*8*k))*np.sin(np.pi*k/1.8),.05)

pop(wt(4,'behind'),.06)
for i in range(9):hit(S(9)+.3+i*.17,noise(1500,800,5000)*np.exp(-np.arange(1500)/300),.04)
[pop(S(22)+.1+i*.16,.06) for i in range(3)]
