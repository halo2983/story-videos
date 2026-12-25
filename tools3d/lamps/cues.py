LV=[(S(1),Z(4),.95),(S(9),Z(11),.95),(S(19),Z(21),1.05)]
LQ=[(-1,Z(0),1.0),(S(5),Z(8),.7),(S(12),Z(14),.75),(S(24),Z(24),.8)]
LB=[(S(16)+.2,Z(18),1.0),(S(23),Z(23),.9)]
CROWD=[]
#FX
for t in(wt(0,'on'),wt(16,'click'),wt(23,'tuesdays')+.25):pop(t,.09);chime(t+.03,.025)
for i in range(3):pop(wt(1,'click',1,i),.09)
boom(wt(16,'click')+.02,.09);chime(S(18)+.2,.02)
wind(S(5),Z(5),.02);crickets(S(4),Z(5),.006);crickets(S(13),Z(13),.005);knock(S(12)+.02)
crickets(S(11)+.8,Z(11),.012);crickets(S(22)+.4,Z(22),.014)
