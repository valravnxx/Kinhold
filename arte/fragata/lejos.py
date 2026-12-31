"""La misma fragata para verlo a más de 500 m: mismas formas, muy pocas caras."""
from palo import *
P=Barco(5);P.g='lejos'
for a,b,m,c in((0,.532,'brea','fondo'),(.532,.576,'brea','brea'),(.576,.629,'roble','casco'),(.629,.711,'brea','cinta'),(.711,.791,'roble','casco'),(.791,.85,'pintada','amura'),(.85,.96,'pintada','ocre'),(.96,1.,'pintada','amura')):
    P(cose([[punto(k,a),punto(k,b),punto(k,b)*A([-1,1,1]),punto(k,a)*A([-1,1,1])] for k in np.r_[np.linspace(0,.85,14),.92,.97,1.]]),m,c,0)
def piso_(z0,z1,n,dy):
    R=[]
    for z in np.linspace(z0,z1,n):w=max(media_d(z)-.1,.05);y=float(yd(z))+dy;R.append([(-w,y,z),(w,y,z),(w,y-.1,z),(-w,y-.1,z)])
    P(cose(R),'cubierta','cub')
piso_(ZA,ZP,7,0);piso_(-15.9,ZA,5,MESETA);piso_(ZP,15.6,5,MEC)
def alto_(z0,z1,H,n):   # obras altas: banda ocre, azul encima
    for h0,h1,c in((0,.24,'ocre'),(.24,H,'azul')):
        R=[]
        for z in np.linspace(z0,z1,n):y=float(yr(z));a,b=media(z,y+h0),media(z,y+h1);R.append([(-a,y+h0,z),(a,y+h0,z),(b,y+h1,z),(-b,y+h1,z)] if h0 else [(-a,y+h0,z),(a,y+h0,z),(b,y+h1,z),(-b,y+h1,z)])
        for s in(1,-1):P(cose([[(s*q[1][0],q[1][1],q[1][2]),(s*q[2][0],q[2][1],q[2][2]),(s*(q[2][0]-.12),q[2][1],q[2][2]),(s*(q[1][0]-.12),q[1][1],q[1][2])] for q in R]),'pintada',c,0)
alto_(-16.3,ZA,HA,6);alto_(ZP,16.6,HC,7)
for y0,y1,c in((1.9,2.6,'azul'),(2.6,3.9,'ocre'),(3.9,5.3,'azul')):P(cose([[(-tw(y),y,tz(y)-.03),(tw(y),y,tz(y)-.03),(tw(y),y,tz(y)+.08),(-tw(y),y,tz(y)+.08)] for y in(y0,y1)]),'pintada',c,0)
for x in VX:P(caja((x,VY,tz(VY)-.04),(VA,VH,.05)),'liso','negro',0)
for z in CANON_Z:
    for s in(1,-1):P(caja((s*(media_d(z,.6)+.0),float(yd(z))+.62,z),(.10,.62,.66)),'liso','negro',0);P(torno([(.001,-.5),(.10,-.5),(.09,.5),(.001,.5)],6).en((s*(media_d(z,.6)+.3),float(yd(z))+.66,z),rot(0,0,PI/2)),'hierro','negro',0)
T=lambda p,r,n,c='palo',m='roble':P(tubo(p,r,n,(.3,.2,.9)),m,c)
for q in MA.values():z=q['z'];zt=z+q['r']+.1;T([[0,1.5,z],[0,q['alto'],z]],.22,6);T([[0,q['mt'][0],zt],[0,q['mt'][1],zt]],.10,5);q['tg'] and T([[0,q['tg'][0],zt+.155],[0,q['tg'][1],zt+.155]],.05,4);P(torno([(q['rc'],q['cof']),(q['rc']+.13,q['cof']+.78),(.1,q['cof']+.1)],10).en((0,0,z)),'roble','oscura')
T([b0,b1],.16,5);T([t0,t1],.07,4)
TH=.30
def pano(e,pz,n=7,dz=(math.sin(TH),0,math.cos(TH)),arco=0.):
    a,b,c,d=[A(x,float) for x in e];P(lamina(A([[(a*(1-q)+d*q)*(1-u)+(b*(1-q)+c*q)*u+A(dz)*pz*math.sin(PI*min((1-q)*.62+.02,1))*(1-(2*u-1)**2)**.6+A([0,arco*(1-q)*(1-(2*u-1)**2),0]) for u in np.linspace(0,1,n)] for q in np.linspace(0,1,n)]),.03),'lona','lona',0)
Rt=rot(0,TH,0)
for bj,al,ju,cae in(('v_mayor','v_gavia','v_juam',6.1),('v_trin','v_vela','v_juat',5.15)):
    q,g,j=VER[bj],VER[al],VER[ju];O=A([0,0,q['z']]);w=lambda n,x,y:Rt@A([x,y,VER[n]['dz']])+O
    for n in(bj,al,ju):T([w(n,-VER[n]['l'],VER[n]['y']),w(n,VER[n]['l'],VER[n]['y'])],VER[n]['r']*.8,5)
    l=q['l']*.92;y=q['y']-q['r'];pano((w(bj,-l,y-cae),w(bj,l,y-cae),w(bj,l,y),w(bj,-l,y)),1.4,arco=.75);k=g['l']*.92;yg=g['y']-g['r'];pano((w(bj,-l,y+.25),w(bj,l,y+.25),w(al,k,yg),w(al,-k,yg)),1.2,arco=1.7);m=j['l']*.92;pano((w(al,-k,yg+.2),w(al,k,yg+.2),w(ju,m,j['y']-j['r']),w(ju,-m,j['y']-j['r'])),.7,6,arco=.6)
q,g=VER['v_seca'],VER['v_sobre'];O=A([0,0,q['z']]);w=lambda n,x,y:Rt@A([x,y,VER[n]['dz']])+O
for n in('v_seca','v_sobre'):T([w(n,-VER[n]['l'],VER[n]['y']),w(n,VER[n]['l'],VER[n]['y'])],VER[n]['r']*.8,5)
l=q['l']*.92;k=g['l']*.92;pano((w('v_seca',-l,q['y']+.2),w('v_seca',l,q['y']+.2),w('v_sobre',k,g['y']-.1),w('v_sobre',-k,g['y']-.1)),.9,arco=1.4)
def giro(p,a,y0):return rot(0,a,0)@A([0,p[0]-y0,p[1]-ZZ])+A([0,y0,ZZ])
yb_,zb_,Lb,sb=CAN_['bot'];yp_,zp_,Lp,sp=CAN_['pico'];db=nz(A([0,sb,-1.]));dp=nz(A([0,sp,-1.]));B0=giro((yb_,zb_),-.35,yb_);B1=giro((yb_+db[1]*Lb,zb_+db[2]*Lb),-.35,yb_);G0=giro((yp_,zp_),-.4,yp_);G1=giro((yp_+dp[1]*Lp,zp_+dp[2]*Lp),-.4,yp_)
T([B0,B1],.10,5);T([G0,G1],.07,5);pano((B0+A([0,.15,0]),B1+A([0,.1,0]),G1,G0),.7,6,(.94,0,.34))
for a,b,c in((A([0,float(bq(22)[1])+.5,22]),A([.8,6.75,15.9]),A([0,16.3,15.45])),(A([0,float(bt(26.5)[1])+.2,26.5]),A([1.,7.9,19.0]),A([0,20.5,17.1]))):pano((a,b,c+(b-c)*.02,c),.4,6,(1,0,0))
for k in PALOS:
    for sg in(1,-1):
        p,s_,t=pies(k,sg)
        for q in(p[0],p[-1]):T([q,t],.035,3,'alq','cabo')
print('abiertas',P.malas,sum(len(p[3]) for p in P.p))
saca_barco(P,'fragata_lejos.glb',{},1.6,(),8)
import subprocess;subprocess.run(['gltfpack','-i','fragata_lejos.glb','-o','../../rec/fragata_lejos.glb','-kn','-km','-kv','-vpf','-vtf','-cc'],check=True)
