LV=[(S(1),Z(5),.95),(S(6),Z(9),.95),(S(26),Z(27),.95)]
LQ=[(-1,Z(0),1.0),(S(11),Z(15),.65),(S(17),Z(18),.6)]
LB=[(S(16),Z(16),.9),(S(19),Z(21),.7),(S(22),Z(24),1.0)]
CROWD=[]
#FX
for i in range(5):pop(wt(0,'letters')-.2+i*.14,.05)
pop(wt(5,'gerald')-.05,.08);boom(S(6)+.05,.05);wind(S(11),Z(14),.016);steps(S(16),Z(16),.15,.035);chime(S(18)+.75,.03)
def th(a,g):
    k=q(1.3);hit(a,noise(len(k),40,260)*np.exp(-k*2.6)*(1+.5*np.sin(2*np.pi*7*k)),g)
th(S(20)+.55,.22);th(S(20)+2.1,.16);th(wt(22,'clapping')-.05,.16);th(wt(22,'clapping')+.7,.1);chime(wt(24,'great'),.03);chime(S(26)+.1,.02)

pop(S(8)+.1,.06)
th(S(25)+.75,.12)
