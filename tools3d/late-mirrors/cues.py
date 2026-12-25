LV=[(S(1),Z(3),.95),(S(8),Z(12),1.0),(S(21),Z(23),1.0)]
LQ=[(-1,Z(0),1.0),(S(4),Z(6),.75),(S(13),Z(17),.7)]
LB=[(S(18),Z(20),1.0)]
CROWD=[]
#FX
for i in range(5):clang(S(2)+2.6+i*.17,.02) if False else pop(wt(2,'claps')-.1+i*.18,.05)
pop(wt(6,'ducked')-.05,.07);clang(S(8)+.85,.1);chime(wt(9,'early'),.03);pop(wt(3,'win')-.35,.07);boom(S(12)+1.35,.05)
wind(S(13),Z(16),.016)
for w in('one','two','three'):boom(wt(14,w),.05)
for w in('four','five'):boom(wt(16,w),.06)
bell(S(17)+.25,.07);bell(S(17)+.55,.07);bell(S(17)+.85,.07);chime(wt(18,'home'),.035);chime(S(21)+.2,.02);crickets(wt(22,'time',2),Z(22),.012);steps(S(19),S(19)+.9,.18,.03)
