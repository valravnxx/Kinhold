"""La misma balandra para verla a más de 400 m: mismas formas, muy pocas caras."""
from palo import *
P=Barco(5);P.g='lejos'
for a,b,m,c in((0,.46,'brea','brea'),(.46,.637,'roble','casco'),(.637,.69,'brea','cinta'),(.69,.774,'roble','casco'),(.774,.82,'pintada','ocre'),(.82,1.,'pintada','amura')):
    P(cose([[punto(k,a),punto(k,b),punto(k,b)*A([-1,1,1]),punto(k,a)*A([-1,1,1])] for k in np.linspace(0,1,15)]),m,c,0)
def piso_(z0,z1,n,dy):
    R=[]
    for z in np.linspace(z0,z1,n):w=max(media_d(z)-.1,.05);y=float(yd(z))+dy;R.append([(-w,y,z),(w,y,z),(w,y-.1,z),(-w,y-.1,z)])
    P(cose(R),'cubierta','cub')
piso_(ZA,10.4,8,0);piso_(-10.6,ZA,4,1.)
R=[]
for z in np.linspace(-10.9,ZA,4):w=media(z,float(yr(z)));y=float(yr(z));R.append([(-w,y-.02,z),(w,y-.02,z),(w-.06,y+.52,z),(-w+.06,y+.52,z)])
P(cose(R),'pintada','amura')
T=lambda p,r,n,c='palo',m='roble':P(tubo(p,r,n,(.3,.2,.9)),m,c)
T([[0,.5,ZM],[0,15.6,ZM]],.19,6);T([[0,13.9,ZM+.31],[0,21.2,ZM+.31]],.09,5);T([b0,b1],.15,5);P(caja((0,14.2,ZM+.12),(1.2,.10,.9),b=.01),'roble','oscura')
R0=rot(0,-.75,0);w=lambda p:R0@A(p)+O_
T([w(bo0),w(bo1)],.13,5);T([w(pk0),w(pk1)],.10,5)
def pano(e,pz,n=7):
    a,b,c,d=[A(x,float) for x in e];P(lamina(A([[(a*(1-q)+d*q)*(1-u)+(b*(1-q)+c*q)*u+A([pz,0,0])*math.sin(PI*u**.75)*math.sin(PI*min(q*.9+.12,1)) for u in np.linspace(0,1,n)] for q in np.linspace(0,1,n)]),.03),'lona','lona',0)
pano([w(x) for x in(bo0,bo1,pk1,pk0)],.95);pano(((0,4.26,10.84),(.5,4.15,4.3),(0,13.0,4.18),(0,13.08,4.24)),.45,5);pano(((0,6.26,17.13),(.6,4.9,6.9),(0,16.1,4.98),(0,16.24,4.92)),.7,5)
for sg in(1,-1):
    for z in(2.3,.4):T([[sg*3.5,2.75,z],[0,14.1,ZM]],.035,3,'alq','cabo')
    for z in CANON_Z:P(caja((sg*(media_d(z,.5)+.05),float(yd(z))+.50,z),(.6,.20,.20),b=.03),'hierro','negro')
print('abiertas',P.malas)
saca_barco(P,'balandra_lejos.glb',{},1.6,(),8)
import subprocess;subprocess.run(['gltfpack','-i','balandra_lejos.glb','-o','../../rec/balandra_lejos.glb','-kn','-km','-kv','-vpf','-vtf','-cc'],check=True)
