"""La forma de la urca: 28 m de casco, 8,7 de ancho junto al agua y 6,6 en cubierta, 2,9 bajo el agua. Proa y popa redondas, fondo plano y
costados que se cierran hacia arriba, como los mercantes de origen holandés. x babor, y arriba (0 = agua), z proa."""
import numpy as np
A=np.asarray;I=np.interp
ZF,ZB=14.1,-13.75;YK=-2.90
MESETA=1.15;ZA=-6.6                     # alcázar: cuánto sube y dónde empieza
YS=-1.35;YCAM=.80;YR=-.35;ZR=4.6        # suelo de la bodega, de la cámara y del rancho, y dónde empieza el rancho
ZM,ZT,ZE=-.9,8.95,-9.0                  # palos: mayor, trinquete y mesana
BM=4.36
# marco: para usar en este casco piezas medidas en otro sitio, todo lo que mira la forma se corre (dy, dz)
MARCO=[0.,0.]
class marco_en:
    def __init__(s,P,dy,dz):s.P=P;s.d=(dy,dz)
    def __enter__(s):MARCO[0]+=s.d[0];MARCO[1]+=s.d[1];s.c=s.P.en((0,s.d[0],s.d[1]));s.c.__enter__();return s.P
    def __exit__(s,*a):MARCO[0]-=s.d[0];MARCO[1]-=s.d[1];s.c.__exit__()
def _yd(z):return 2.10+.62*np.clip(-z/14,0,2)**2.1+.95*np.clip(z/14,0,2)**2.1
def yd(z):return _yd(A(z,float)+MARCO[1])-MARCO[0]
def yr(z):return yd(z)+1.0
def yc(x,z): return yd(z)+.09*(1-(A(x)/3.4)**2)          # cubierta, con su brusca
def yq(x,z): return yc(x,z)+MESETA                        # alcázar
def zbo(v): return I(v,[0,.08,.18,.32,.5,.7,.85,1],[9.6,11.0,12.05,12.85,13.45,13.85,14.02,14.10])
def zst(v): return I(v,[0,.3,.5,1],[-12.75,-12.98,-13.16,-13.75])
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def ancho(s,v):
    s=A(s,float);v=A(v,float)
    p=1.75+1.75*sm(v/.75);q=.90-.42*sm(v/.8);bow=(1-np.clip((s-.60)/.40,0,1)**p)**q
    tr=I(v,[0,.2,.38,.52,.64,.74,.84,1],[.022,.028,.045,.10,.24,.40,.45,.43]);e=1.8+2.9*sm((v-.1)/.6);st=1-(1-tr)*np.clip((.46-s)/.46,0,1)**e
    m=1-np.clip(abs(s-.51)/.49,0,1)**3.4
    vv=np.clip(v/.46,0,1);llena=(1-(1-vv)**3.0)**(1/2.0);w=np.clip(v/.66,0,1);fina=1-(1-w**1.25)**1.9;f=m*llena+(1-m)*fina
    return .085+(BM-.085)*f*np.where(s>.52,bow,st)*(1-.265*sm((v-.50)/.52))
def punto(s,v):
    z=zst(v)+s*(zbo(v)-zst(v));y=YK+v*(yr(z)-YK);return np.stack([ancho(s,v),y,z],-1)
def media(z,y):
    """media manga exterior en (z,y)"""
    z=z+MARCO[1];y=y+MARCO[0];v=(y-YK)/(float(_yd(z))+1.0-YK);v=float(np.clip(v,0,1));q=(z-zst(v))/(zbo(v)-zst(v));return float(ancho(np.clip(q,0,1),v)) if 0<=q<=1 else 0.
def media_d(z,d=.0): return media(z,float(yd(z))+d)
CANON_Z=[-4.35,4.55];PORT=[(z,.33) for z in CANON_Z];GATE=(-2.35,.50);HUECOS=sorted(PORT+[GATE])
def s_de_z(z,v):return (z-zst(v))/(zbo(v)-zst(v))
def piso(z):return max(media(z,YS)-.20,.0)
def pisoc(z):return max(media(z,YCAM)-.20,.0)
def pisor(z):return max(media(z,YR)-.20,.0)
# huecos de cubierta (x0,x1,z0,z1)
ESC_=(-.5,.5,-5.15,-2.75);BOD=(-1.30,1.30,.25,3.55);PRO=(-.45,.45,6.95,7.85);TAM=(-.45,.45,-7.90,ZA)
ALC=[(1.55,2.35),(-2.35,-1.55)]         # subidas al alcázar, de z=ZA+1.1 a ZA
if __name__=='__main__':
    print('manga',2*max(media(z,.2) for z in np.linspace(-11,11,90)),'cubierta',2*max(media_d(z) for z in np.linspace(-11,11,90)))
    for z in(-13.3,-12,-10,-8,-6.6,-3,0,3,6,9,11,12.5,13.5):print(z,round(float(yd(z)),2),[round(media(z,y),2) for y in(-2.5,-1.35,-.35,0,.8,1.6,2.4,3.1)])
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
    f,a=plt.subplots(3,1,figsize=(16,20))
    for v in np.linspace(0,1,21):s=np.linspace(0,1,120);p=punto(s,v);a[0].plot(p[:,2],p[:,1],'k',lw=.6);a[1].plot(p[:,2],p[:,0],'b' if v<.48 else 'r',lw=.6)
    for z in np.linspace(-13.4,13.6,28):
        y=np.linspace(YK,float(yr(z)),50);w=[media(z,q) for q in y];a[2].plot((np.array(w) if z>0 else -np.array(w)),y,lw=.8)
    [q.set_aspect('equal') for q in a];plt.tight_layout();plt.savefig('/tmp/forma.png',dpi=60)
