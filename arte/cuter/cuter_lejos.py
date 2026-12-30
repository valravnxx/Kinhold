"""El mismo cúter para verlo a más de 400 m: mismas formas, muy pocas caras."""
import cuter as K
from cuter import *
T2=Taller();P=T2.pon;K.P=P;g='lejos'
for a,b,c in((0,.48,C['brea']),(.48,.60,C['casco']),(.60,.67,C['cinta']),(.67,.80,C['ocre']),(.80,1.,C['amura'])):
    s=np.linspace(0,1,13);R=[];
    for k in s:p,q=punto(k,a),punto(k,b);R.append([p,q,q*A([-1,1,1]),p*A([-1,1,1])])
    V,F=rejilla(R);P(g,V,F,c)
R=[]
for z in np.linspace(-8.3,8.2,9):w=max(media_d(z)-.1,.05);y=float(yd(z));R.append([(-w,y,z),(w,y,z),(w,y-.1,z),(-w,y-.1,z)])
V,F=rejilla(R);P(g,V,F,C['cub'])
P(g,*tubo([[0,.5,ZM],[0,11.6,ZM]],.17,6),C['palo']);P(g,*tubo([[0,10.3,ZM+.27],[0,16.2,ZM+.27]],.09,5),C['palo']);P(g,*tubo([b0,b1],.13,5),C['palo'])
R0=rot(0,-.75,0);w=lambda p:R0@A(p)+O
P(g,*tubo([w(bo0),w(bo1)],.11,5),C['palo']);P(g,*tubo([w(pk0),w(pk1)],.09,5),C['palo'])
def paño(e,pz,n=7):
    a,b,c,d=[A(x,float) for x in e];G=np.array([[(a*(1-q)+d*q)*(1-u)+(b*(1-q)+c*q)*u+A([pz,0,0])*np.sin(np.pi*u**.75)*np.sin(np.pi*min(q*.9+.12,1)) for u in np.linspace(0,1,n)] for q in np.linspace(0,1,n)]);V,F=lamina(G,A([1.,0,0]),.03);P(g,V,F,C['vela'])
paño([w(x) for x in(bo0,bo1,pk1,pk0)],.6);paño(tr,.34,5);paño(fq,.55,5)
for sg in(1,-1):
    for z in(1.4,-.2):P(g,*tubo([[sg*2.75,2.2,z],[0,10.2,ZM]],.03,3),C['alq'])
for z,_ in PORT:
    for sg in(1,-1):P(g,*caja((sg*(media_d(z,.4)+.1),float(yd(z))+.45,z),(.5,.2,.2),ch=.03),C['negro'])
guarda(T2,'cuter_lejos.glb',sueltos=('lejos',))
