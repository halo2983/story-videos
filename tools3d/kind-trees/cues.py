LV=[(S(3),Z(5),.9),(S(8),Z(8),1.0),(S(23),Z(23),.9)]
LQ=[(-1,Z(2),1.0),(S(6),Z(7),.6),(S(9),Z(9),.9),(S(21),wt(22,'my')-.1,1.0)]
LB=[(S(12)+.6,Z(18)-.2,.8),(S(20),Z(20),.9),(wt(22,'grew'),Z(22),1.0),(S(24),Z(24),1.05)]
CROWD=[]
#FX
for i in(0,1,2):pop(wt(i,'tree',1,0)-.06,.07);chime(wt(i,'tree',1,0),.014)
pop(wt(4,'bush')-.05,.05);k=q(.3);hit(wt(5,'plastic',2)+.48,np.sin(2*np.pi*240*k)*np.exp(-k*20)+noise(len(k),300,3000)*np.exp(-k*25)*.4,.09)
growl(S(6)+.1,1.0,.03,55);boom(S(8)+.02,.07);wind(S(7),Z(7),.02);wind(S(10),Z(19),.012);crickets(S(10)+.3,Z(13),.005);steps(S(11),Z(11),.33,.02)
k=q(Z(12)-S(12));hit(S(12),noise(len(k),1800,6500)*(.7+.3*np.sin(2*np.pi*9*k))*np.minimum(1,np.minimum(k/.3,(k[-1]-k)/.3)),.011)
pad(S(17),Z(18),.03);chime(wt(17,'thousands'),.02);pop(wt(22,'grew')-.12,.08);chime(wt(22,'grew'),.03)
