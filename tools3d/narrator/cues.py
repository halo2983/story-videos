LV=[(S(1),Z(7),.95),(S(11),Z(15),1.0),(S(26),Z(26),1.05)]
LQ=[(-1,Z(0),1.0),(S(8),Z(10),.75),(S(16),Z(20),.65),(S(27),Z(27),.9)]
LB=[(S(21),Z(22),.7),(S(23),Z(25),1.05)]
CROWD=[]
#FX
hit(wt(2,'sandwich')+.7,np.sin(2*np.pi*150*q(.2))*np.exp(-q(.2)*24),.12)
pop(wt(5,'wig')-.15,.08);bell(S(7)+.1,.05);crickets(S(17)+1.0,Z(17),.008);wind(S(18),Z(19),.014);steps(S(21),Z(21),.22,.03);knock(S(22)+1.2);chime(S(23)+.35,.035);chime(wt(25,'sam'),.03)
hit(wt(26,'sandwich')+.55,np.sin(2*np.pi*150*q(.2))*np.exp(-q(.2)*24),.12);pop(S(15)+.02,.03);boom(S(24)+.02,.05)

boom(wt(6,'sneezed')+.15,.08);crickets(S(6)+2.4,Z(6),.01)
crickets(wt(12,'did'),Z(12),.012)
boom(wt(14,'homework')+.62,.05)
