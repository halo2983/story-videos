LV=[(S(1),Z(4),.95),(S(5),Z(6),1.0),(S(20),Z(22),1.05)]
LQ=[(-1,Z(0),1.0),(S(8),Z(14),.7),(S(23),Z(23),.75)]
LB=[(S(15)+.4,Z(19),.95)]
CROWD=[]
#FX
wind(S(0),Z(0),.016)
for i in range(3):pop(wt(0,'pay')+i*.1,.06)
pop(wt(5,'table')-.15,.08);chime(wt(5,'table')-.1,.02);pop(wt(7,'light')-.05,.09);wind(S(10),Z(12),.018);boom(S(9)+.05,.06)
for i in range(4):pop(wt(16,'and')+.6+i*.18,.05)
chime(S(17)+.3,.03);boom(wt(19,'paid'),.09);boom(S(21)+1.1,.1);growl(S(21),1.1,.035,60);crickets(S(22)+1.2,Z(22),.012);pop(wt(23,'light',2)+.35,.09)
for i in range(6):pop(S(21)+1.25+i*.09,.04)
