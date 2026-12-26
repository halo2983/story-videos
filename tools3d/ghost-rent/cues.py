LV=[(S(1),Z(5),.95),(S(6),Z(7),1.0),(S(23),Z(25),1.05)]
LQ=[(-1,Z(0),1.0),(S(9),Z(16),.7),(S(26),Z(26),.75)]
LB=[(S(17)+.4,Z(22),.95)]
CROWD=[]
#FX
wind(S(0),Z(0),.016)
for i in range(3):pop(wt(0,'pay')+i*.1,.06)
pop(wt(6,'table')-.15,.08);chime(wt(6,'table')-.1,.02);pop(wt(8,'light')-.05,.09);wind(S(12),Z(14),.018);boom(S(11)+.05,.06)
for i in range(4):pop(wt(18,'and')+.6+i*.18,.05)
chime(S(19)+.3,.03);boom(wt(22,'paid'),.09);boom(S(24)+1.1,.1);growl(S(24),1.1,.035,60);crickets(S(25)+1.2,Z(25),.012);pop(wt(26,'light',2)+.35,.09)
for i in range(6):pop(S(24)+1.25+i*.09,.04)

boom(S(3)+.5,.05)
pop(wt(10,'cat')-.35,.06)
crickets(S(21)+.2,Z(21),.01)
