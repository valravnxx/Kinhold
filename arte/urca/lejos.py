"""La misma urca para verla a más de 500 m: mismas formas, muy pocas caras."""
from palo import *
P=Barco(5);P.g='lejos'
for a,b,m,c in((0,.46,'brea','fondo'),(.46,.51,'brea','brea'),(.51,.587,'roble','casco'),(.587,.617,'brea','cinta'),(.617,.7035,'roble','casco'),(.7035,.7335,'brea','cinta'),(.7335,.791,'roble','casco'),(.791,.82,'pintada','ocre'),(.82,1.,'pintada','amura')):
    P(cose([[punto(k,a),punto(k,b),punto(k,b)*A([-1,1,1]),punto(k,a)*A([-1,1,1])] for k in np.r_[np.linspace(0,.85,14),.92,.97,1.]]),m,c,0)
def piso_(z0,z1,n,dy):
    R=[]
    for z in np.linspace(z0,z1,n):w=max(media_d(z)-.1,.05);y=float(yd(z))+dy;R.append([(-w,y,z),(w,y,z),(w,y-.1,z),(-w,y-.1,z)])
    P(cose(R),'cubierta','cub')
piso_(ZA,13.4,9,0);piso_(-13.4,ZA,5,MESETA)
R=[]
for z in np.linspace(-13.6,ZA,5):w=media(z,float(yr(z))-.01);y=float(yr(z));R.append([(-w,y-.02,z),(w,y-.02,z),(w-.06,y+.62,z),(-w+.06,y+.62,z)])
P(cose(R),'pintada','amura');P(caja((0,4.2,tz(4.2)),(2*tw(4.2),1.4,.1),b=.02),'pintada','amura')
T=lambda p,r,n,c='palo',m='roble':P(tubo(p,r,n,(.3,.2,.9)),m,c)
for q in MA.values():z=q['z'];zt=z+q['r']+.1;T([[0,.5,z],[0,q['alto'],z]],.21,6);T([[0,q['mt'][0],zt],[0,q['mt'][1],zt]],.10,5);P(torno([(q['rc'],q['cof']),(q['rc']+.13,q['cof']+.78),(.1,q['cof']+.1)],10).en((0,0,z)),'roble','oscura')
T([[0,3,ZE],[0,15.6,ZE]],.12,5);T([b0,b1],.16,5)
TH=.30
def pano(e,pz,n=7,dz=(math.sin(TH),0,math.cos(TH)),arco=0.):
    a,b,c,d=[A(x,float) for x in e];P(lamina(A([[(a*(1-q)+d*q)*(1-u)+(b*(1-q)+c*q)*u+A(dz)*pz*math.sin(PI*min((1-q)*.62+.02,1))*(1-(2*u-1)**2)**.6+A([0,arco*(1-q)*(1-(2*u-1)**2),0]) for u in np.linspace(0,1,n)] for q in np.linspace(0,1,n)]),.03),'lona','lona',0)
Rt=rot(0,TH,0)
for bj,al,cae in(('v_mayor','v_gavia',6.75),('v_trin','v_vela',5.95)):
    q,g=VER[bj],VER[al];O=A([0,0,q['z']]);w=lambda n,x,y:Rt@A([x,y,VER[n]['dz']])+O
    for n in(bj,al):T([w(n,-VER[n]['l'],VER[n]['y']),w(n,VER[n]['l'],VER[n]['y'])],VER[n]['r']*.8,5)
    l=q['l']*.92;y=q['y']-q['r'];pano((w(bj,-l,y-cae),w(bj,l,y-cae),w(bj,l,y),w(bj,-l,y)),1.5,arco=.75);k=g['l']*.92;pano((w(bj,-l,y+.25),w(bj,l,y+.25),w(al,k,g['y']-g['r']),w(al,-k,g['y']-g['r'])),1.25,arco=1.9)
c=A([.24,ENT['y'],ZE]);a,b=c+A(ENT['a']),c+A(ENT['b']);T([a,b],.09,5);pano(((1.0,6.25,-13.1),(1.0,6.2,-13.15),b,a),.4,6,(1,0,0))
for k in PALOS:
    for sg in(1,-1):
        p,s_,t=pies(k,sg)
        for q in(p[0],p[-1]):T([q,t],.035,3,'alq','cabo')
print('abiertas',P.malas,sum(len(p[3]) for p in P.p))
saca_barco(P,'urca_lejos.glb',{},1.6,(),8)
import subprocess;subprocess.run(['/home/claude/herr/node_modules/.bin/gltfpack','-i','urca_lejos.glb','-o','/home/claude/k4/rec/urca_lejos.glb','-kn','-km','-kv','-vpf','-vtf','-cc'],check=True)
