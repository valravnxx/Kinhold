"""El mismo cúter para verlo a más de 400 m: mismas formas, muy pocas caras."""
from palo import *
P=Barco(5);P.g='lejos'
def rej(R):return cose(R)
for a,b,m,c in((0,.48,'brea','brea'),(.48,.60,'roble','casco'),(.60,.67,'brea','cinta'),*(((.67,.74,'roble','casco'),(.74,.80,'pintada','ocre')) if LISO else ((.67,.80,'pintada','ocre'),)),(.80,1.,'pintada','amura')):
    P(rej([[punto(k,a),punto(k,b),punto(k,b)*A([-1,1,1]),punto(k,a)*A([-1,1,1])] for k in np.linspace(0,1,13)]),m,c,0)
R=[]
for z in np.linspace(-8.3,8.2,9):w=max(media_d(z)-.1,.05);y=float(yd(z));R.append([(-w,y,z),(w,y,z),(w,y-.1,z),(-w,y-.1,z)])
P(rej(R),'cubierta','cub');T=lambda p,r,n,c='palo',m='roble':P(tubo(p,r,n,(.3,.2,.9)),m,c)
T([[0,.5,ZM],[0,11.6,ZM]],.17,6);T([[0,10.3,ZM+.27],[0,16.2,ZM+.27]],.09,5);T([b0,b1],.13,5)
R0=rot(0,-.75,0);w=lambda p:R0@A(p)+O_
T([w(bo0),w(bo1)],.11,5);T([w(pk0),w(pk1)],.09,5)
def pano(e,pz,n=7):
    a,b,c,d=[A(x,float) for x in e];P(lamina(A([[(a*(1-q)+d*q)*(1-u)+(b*(1-q)+c*q)*u+A([pz,0,0])*math.sin(PI*u**.75)*math.sin(PI*min(q*.9+.12,1)) for u in np.linspace(0,1,n)] for q in np.linspace(0,1,n)]),.03),'lona','lona',0)
pano([w(x) for x in(bo0,bo1,pk1,pk0)],.6);pano(((0,2.9,8.5),(.4,3.05,3.0),(0,9.55,2.55),(0,9.62,2.5)),.34,5);pano(((0,4.6,13.4),(.5,3.45,4.2),(0,12.35,2.75),(0,12.42,2.70)),.55,5)
P(caja((0,10.4,ZM+.28),(1.7,.09,1.25),b=.01),'roble','oscura')
for sg in(1,-1):
    for z in(1.4,-.2):T([[sg*2.75,2.2,z],[0,10.2,ZM]],.03,3,'alq','cabo')
    for z,_ in (PORT[:1] if not LISO else ()):P(caja((sg*(media_d(z,.4)+.1),float(yd(z))+.45,z),(.5,.2,.2),b=.03),'hierro','negro')
saca_barco(P,'cuter_lejos.glb',{},1.6,(),8)
import subprocess;subprocess.run(['gltfpack','-i','cuter_lejos.glb','-o','../../rec/cuter%s_lejos.glb'%('_liso' if LISO else ''),'-kn','-km','-kv','-vpf','-vtf','-cc'],check=True)
