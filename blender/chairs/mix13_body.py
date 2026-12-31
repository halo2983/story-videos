S={f:dec(f'in/{f}.mp3') for f in 'mus_a mus_b mus_c m1 m2 g1 r1 b1 j1 wing chairs gone smash unfold mug shut wind impact whoosh cloth birds foot fire pillow inhale tick ding blast flop'.split()}
#FUN#
V=np.zeros((M,2))
for f,a,b,t0,k,_ in L:
    x=fades(S[f][int(a*sr):int(b*sr)],.006,.03).mean(1);x=rb(x,k);x=np.stack([x,x],1);x=hp(x,80);t=-17+{'j1':.6,'r1':.4,'b1':.2}.get(f,0);x=x*db(t-lufs(x));i=int(t0*sr);V[i:i+len(x)]+=x
#COMP#
V=comp(V+.20*bp(V,2800,6500)+.10*bp(V,150,300),-22,2.5)*db(3.5)
FX=np.zeros((M,2));ON={}
for n in 'wing gone smash mug shut impact whoosh cloth foot pillow tick ding blast flop'.split():
    e_=np.abs(S[n]).max(1);k=240;e_=np.array([e_[i:i+k].max() for i in range(0,len(e_),k)]);ON[n]=float(np.argmax(e_>.35*e_.max()))*k/sr
print({k:round(v,2) for k,v in ON.items()})
#ADD#
f=F;TH=f[35]+1.02
# --- places
bed('wind',0,f[2],-37,.02,.05);bed('birds',0,f[2],-37,.1,.05);bed('wind',f[8],f[10],-36);bed('birds',f[8],f[10],-37,.05,.05);bed('fire',f[6],f[8],-36,.05,.05);bed('fire',f[14],f[18],-36,.05,.1)
bed('wind',f[18]+.8,f[21],-37,.5,.1);bed('wind',f[21],f[26],-32,.3,.1);bed('wind',f[27],f[33],-34,.4,.05);bed('wind',f[33]+.40,TH-.06,-23,.12,.004);bed('chairs',f[33]+.55,TH-.06,-25,.25,.004);bed('wind',TH,f[41],-25,.05,.3);bed('chairs',TH+.4,f[39]+.3,-27,.3,.05)
bed('wind',f[41]+.6,f[46],-39,.5,.2);bed('birds',f[46],f[53]-.1,-36,.3,.6);bed('fire',f[46],f[53]-.1,-39,.2,.6)
# --- the calm part
[put('pillow',f[4]+.05+.11*i,.14,1.8+.05*(i%4),.18,pan=.35*(-1)**i) for i in range(17)];put('pillow',f[5]+1.02,.34,1.2)
[put('mug',f[6]+a,.34,1+.06*i) for i,a in enumerate((.55,1.25,1.95))]
[put('tick',f[10]+a,b,1.25,.12) for a,b in((.22,.45),(.67,.32),(1.12,.20),(1.42,.10))]
put('whoosh',f[12]+.18,.18,1.4,.5);put('cloth',f[12]+.35,.16,1.1,.8);put('ding',TLOVE,.16,.75,2.2)
put('cloth',f[18]+.62,.14,.9,.8);put('impact',TBL+.10,.24,.55,1.6);put('impact',TBL+.66,.20,.60,1.6)
# --- the moth
put('unfold',f[21]-.35,.85,1.0,4.0,frm=.75,fi=.35);put('wing',f[21]+.95,.62,.62);put('impact',f[21]+1.0,.38,.6,2.4);put('gone',f[21]+1.2,.26,.8,1.6)
[put('chairs',f[22]+.33*i+.05,.13,1.3,.25,frm=2.3,fi=.02) for i in range(8)]
[put('wing',f[24]+a,g,.7) for a,g in((.5,.24),(1.75,.26),(2.7,.24))]
put('shut',f[25]+.10,.62);[put('wing',f[26]+a,.28,.68) for a in(.45,1.5)]
put('gone',T0,.80,.85,2.6);put('gone',T0+.10,.45,.62,2.8);put('impact',T0,.30,.7,1.5)
[put('wing',f[29]+a,.36,.62) for a in(.25,1.3)];put('gone',f[30]+.1,.20,1.3,1.6);put('gone',f[30]+.95,.16,1.45,1.6);put('wing',f[32]+.25,.32,.62)
TF=f[33]+.42;put('wing',TF+.10,1.0,.55);put('blast',TF+.12,.75,.9,2.0);put('impact',TF+.12,.55,.75,2.0);put('smash',TF+.38,.32,1.1,.8,pan=-.4);put('smash',TF+.95,.26,.95,.8,pan=.4);put('smash',f[34]+1.75,.20,1.05,.7,pan=-.5)
# --- the aura and the run
put('inhale',TH-1.0,.55,1.0,.94,frm=.35,fi=.25,fo=.02);put('impact',TH,.85,.8,2.6,fo=1.6);put('blast',TH+.01,.60,.85,2.0);put('smash',TH+.10,.24,.8,1.0)
[(put('foot',f[36]+a,.42,.9,.4),put('flop',f[36]+a,.30,1.2,.4),put('whoosh',f[36]+a+.10,.24,1.15,.35,pan=.4*(-1)**i)) for i,a in enumerate((.02,.32,.62,.90,1.18,1.46,1.76))]
W_=f[37]+.72;put('wing',W_-.05,.75,.75);put('smash',W_,.95,.9);put('impact',W_,.55,1.0,1.4);put('whoosh',W_+.25,.35,.9)
put('whoosh',f[38]+.35,.40,.75);put('wing',f[38]+.9,.26,.6)
H=f[39]+.34;put('whoosh',H-.12,.60,.9);put('smash',H,1.0,.82);put('smash',H+.02,.7,1.15);put('impact',H,1.0,.8,2.4);put('blast',H,.80,.8,2.2);put('gone',H+.12,.45,.8,2.4)
[put('wing',f[40]+a,g,.85) for a,g in((.20,.55),(1.05,.40),(1.95,.26))];put('cloth',f[40]+.15,.36,1.2,.9);put('cloth',f[40]+.95,.26,1.3,.9);put('gone',f[40]+.4,.28,.9,2.4)
put('flop',f[41]+.16,.46,1.1,.6);put('foot',f[41]+.16,.38,1.3,.3);put('pillow',f[41]+.50,.50,.8);put('flop',f[41]+.50,.28,.8,.6)
# --- gold snow, morning
put('gone',f[43]+.2,.20,1.15,2.4);put('gone',f[44]+.05,.24,1.35,1.8);put('ding',f[44]+1.35,.10,.9,1.2)
put('mug',f[46]+.75,.42);put('impact',f[49]+2.05,.16,.55,1.8);put('impact',f[52]+2.47,.60,.7,1.9,fo=1.4)
# --- music
def level(X,p=.45,ref=.05,f0=.8):e=np.sqrt(np.maximum(lp((X**2).mean(1),f0),1e-8));return X*np.clip((ref/e)**p,.4,4)[:,None]
A=level(S['mus_a'],.6);A=A+.8*hp(A,900);A=A*db(-19.5-lufs(A[2*sr:56*sr]));Cm=level(S['mus_c'],.5);Cm=Cm*db(-20.0-lufs(Cm[2*sr:30*sr]));Bq=S['mus_b'];Bq=Bq+.5*hp(Bq,1800)
x_=np.abs(Bq).mean(1);k=int(.005*sr);e_=np.array([x_[i:i+k*8].mean() for i in range(int(10.9*sr),int(11.6*sr),k)]);bd=10.9+np.argmax(np.diff(e_))*.005+.03;print('drop at',bd)
Bm=Bq*db(-12.6-lufs(Bq[int(bd*sr):int(22.8*sr)]));Bi=level(Bq[:int(bd*sr)],.4);Bi=Bi*db(-20.5-lufs(Bi[sr:]))
MU=np.zeros((M,2))
#LAY#
lay(A,.35,0,f[14]+.05,1.0,.01,.5);lay(Cm,9.6,f[14],f[18]+.4,.95,.5,.9);lay(A,29.0,f[18]+.3,TBL-.02,.72,.6,.05)
lay(A,45.2,f[21]+.95,T0-.02,1.15,.03,.02);lay(A,33.9,T0+1.4,f[30]+.1,.55,1.0,.5,lambda x:lp(x,1400))
Q0=f[30]+.1;lay(Bi,bd-(TH-.06-Q0),Q0,TH-.06,1.0,.8,.004);lay(Bm,bd,TH,f[41]+.14,1.0,.002,.05)
lay(Cm,1.0,f[41]+.9,f[51]+.30,1.05,.5,.7);lay(Cm,20.4,f[52]+.35,f[53]-.02,.95,.5,.5)
#DRONE#
drone(f[19]+.3,TBL,.10,36.7);drone(TBL+.8,f[21]+.95,.14,41.2);drone(f[32],TF,.09,36.7);drone(f[50]+.2,f[51]+.75,.045,55)
