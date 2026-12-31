"""La forma de la fragata: 33,5 m de casco, 9,1 de ancho, 3,75 bajo el agua. Casco largo y fino, con la batería corrida de proa a popa, alcázar y
castillo encima, y dos pisos más por debajo: el entrepuente, donde se vive, y la bodega. x babor, y arriba (0 = agua), z proa."""
import numpy as np
A=np.asarray;I=np.interp
ZF,ZB=17.1,-16.4;YK=-3.75
ZA,ZP=-4.70,8.70                         # dónde acaba el alcázar y dónde empieza el castillo: entre medias, el combés, a cielo abierto
MESETA,MEC=2.10,2.12                     # lo que suben el alcázar y el castillo sobre la batería
YS=-2.55;YE=-.42                         # suelo de la bodega y del entrepuente
ZM,ZT,ZZ=-1.50,11.20,-10.90              # palos: mayor, trinquete y mesana
MAM=-11.45                               # mamparo de la cámara, en la batería
BM=4.55
MARCO=[0.,0.]                            # para usar en este casco piezas medidas en otro sitio: todo lo que mira la forma se corre (dy, dz)
class marco_en:
    def __init__(s,P,dy,dz):s.P=P;s.d=(dy,dz)
    def __enter__(s):MARCO[0]+=s.d[0];MARCO[1]+=s.d[1];s.c=s.P.en((0,s.d[0],s.d[1]));s.c.__enter__();return s.P
    def __exit__(s,*a):MARCO[0]-=s.d[0];MARCO[1]-=s.d[1];s.c.__exit__()
def _yd(z):return 1.80+.24*np.clip(-z/16,0,2)**2.0+.62*np.clip(z/16,0,2)**2.0
def yd(z):return _yd(A(z,float)+MARCO[1])-MARCO[0]
def yr(z):return yd(z)+1.15
def yc(x,z): return yd(z)+.09*(1-(A(x)/3.4)**2)          # batería, con su brusca
def yq(x,z): return yc(x,z)+MESETA                        # alcázar
def yf(x,z): return yc(x,z)+MEC                           # castillo
def zbo(v): return I(v,[0,.06,.14,.26,.42,.60,.80,1],[10.9,12.6,13.95,15.05,15.85,16.40,16.80,17.10])
def zst(v): return -14.75-1.65*A(v,float)
sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
def ancho(s,v):
    s=A(s,float);v=A(v,float)
    p=1.50+1.25*sm(v/.95);q=1.06-.44*sm(v/.95);bow=(1-np.clip((s-.50)/.50,0,1)**p)**q
    tr=I(v,[0,.2,.38,.52,.60,.68,.80,1],[.020,.024,.032,.075,.26,.46,.60,.64]);e=1.50+2.6*sm((v-.15)/.6);st=1-(1-tr)*np.clip((.50-s)/.50,0,1)**e
    vv=np.clip(v/.60,0,1);m=1-np.clip(abs(s-.52)/.48,0,1)**2.8
    llena=(1-(1-vv)**2.3)**.78;w=np.clip(v/.78,0,1);fina=1-(1-w**1.38)**1.75;f=m*llena+(1-m)*fina
    return .095+(BM-.095)*f*np.where(s>.51,bow,st)*(1-.085*sm((v-.60)/.42))
def punto(s,v):
    z=zst(v)+s*(zbo(v)-zst(v));y=YK+v*(yr(z)-YK);return np.stack([ancho(s,v),y,z],-1)
def media(z,y):
    """media manga exterior en (z,y). Por encima de la regala, las obras altas, que se cierran un poco"""
    z=z+MARCO[1];y=y+MARCO[0];t=float(_yd(z))+1.15;v=(y-YK)/(t-YK);so=max(0.,y-t);v=float(np.clip(v,0,1));q=(z-zst(v))/(zbo(v)-zst(v));return max(float(ancho(np.clip(q,0,1),v))-.085*so,0.) if 0<=q<=1 else 0.
def media_d(z,d=.0): return media(z,float(yd(z))+d)
CANON_Z=[-13.0,-10.45,-7.95,-5.60,-2.70,1.90,4.35,6.80,9.75,12.05];PORT=[(z,.36) for z in CANON_Z];GATE=(-.20,.50);HUECOS=sorted(PORT+[GATE])
CANON_A=[-10.20,-6.00];PORTA=[(z,.36) for z in CANON_A]     # los del alcázar
def s_de_z(z,v):return (z-zst(v))/(zbo(v)-zst(v))
def piso(z):return max(media(z,YS)-.20,.0)
def pisoe(z):return max(min(media(z,YE),media(z,YE+1.5))-.20,.0)
# huecos: en la batería, la escala grande, la boca de la bodega y la bajada de popa; en el entrepuente, la bodega y su escala
ESC_=(-.5,.5,4.60,6.95);BOD=(-1.1,1.1,1.05,3.55);POP=(-.5,.5,-9.75,-7.55);ESB=(-.5,.5,-6.95,-4.75)
SUBA=(1.12,1.92,-4.70,-2.70);SUBC=(1.12,1.92,8.70,6.75)     # subidas al alcázar y al castillo: x0, x1, z de arriba, z de abajo
if __name__=='__main__':
    print('manga',2*max(media(z,.2) for z in np.linspace(-14,14,90)),'batería',2*max(media_d(z) for z in np.linspace(-14,14,90)))
    for z in(-16,-15,-13,-11,-8,-4.7,0,4,8.7,11,13,14.5,16,16.8):print(z,round(float(yd(z)),2),[round(media(z,y),2) for y in(-3,-2.55,-1.5,-.42,0,.9,1.8,2.9,3.9,4.8)])
    import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
    f,a=plt.subplots(3,1,figsize=(16,20))
    for v in np.linspace(0,1,21):s=np.linspace(0,1,120);p=punto(s,v);a[0].plot(p[:,2],p[:,1],'k',lw=.6);a[1].plot(p[:,2],p[:,0],'b' if v<.56 else 'r',lw=.6)
    for z in np.linspace(-16,16.4,32):
        y=np.linspace(YK,float(yr(z))+1.7,60);w=[media(z,q) for q in y];a[2].plot((np.array(w) if z>0 else -np.array(w)),y,lw=.8)
    for z in CANON_Z:a[0].plot([z],[yd(z)+.55],'rs')
    zz=np.linspace(-15.5,16,60);a[0].plot(zz,yd(zz),'g');a[0].plot(zz[zz<ZA],yd(zz[zz<ZA])+MESETA,'g');a[0].plot(zz[zz>ZP],yd(zz[zz>ZP])+MEC,'g');a[0].axhline(YE);a[0].axhline(YS);a[0].axhline(0,color='c')
    [q.set_aspect('equal') for q in a];plt.tight_layout();plt.savefig('/tmp/forma.png',dpi=62)
