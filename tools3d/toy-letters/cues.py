LV=[(S(1),Z(4),.95),(S(5),Z(7),.95),(S(22),Z(23),.95)]
LQ=[(-1,Z(0),1.0),(S(9),Z(12),.65),(S(14),Z(15),.6)]
LB=[(S(13),Z(13),.9),(S(16),Z(18),.7),(S(19),Z(21),1.0)]
CROWD=[]
#FX
for i in range(5):pop(wt(0,'letters')-.2+i*.14,.05)
pop(wt(4,'gerald')-.05,.08);boom(S(5)+.05,.05);wind(S(9),Z(11),.016);steps(S(13),Z(13),.15,.035);chime(S(15)+.75,.03)
def th(a,g):
    k=q(1.3);hit(a,noise(len(k),40,260)*np.exp(-k*2.6)*(1+.5*np.sin(2*np.pi*7*k)),g)
th(S(17)+.55,.22);th(S(17)+2.1,.16);th(wt(19,'clapping')-.05,.16);th(wt(19,'clapping')+.7,.1);chime(wt(21,'great'),.03);chime(S(22)+.1,.02)
