import hd;hd.HQ.update(hair=.1,fuzz=.02,grass=.1)
from kit9 import *
camera(24);D=Beast(13)
for n,k in dict(stand={},bow=dict(bow=1),half=dict(bow=.5),sit=dict(sit=1),sit2=dict(sit=1,nx=.7),low=dict(low=1),g=dict(run=1,ph=.6)).items():
    D((0,0,0),0,0,**k);bpy.context.view_layer.update();print(n,'nose',[round(x,1) for x in D.P((0,-.39,-.035))],'eye',[round(x,1) for x in D.P((.15,-.13,.055))],'chin',[round(x,1) for x in D.P((0,-.28,-.14))],'back',[round(x,1) for x in D.P((0,0,.33),'hp')],'hoofs',[[round(x,1) for x in h.matrix_world@V((0,0,-.076))] for _,_,_,_,h in D.legs])
