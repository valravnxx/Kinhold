"""La forma de la balandra. Sale del plano aprobado (31 dic 2026): 22 m de casco, 7 de ancho, 2,6 bajo el agua. x babor, y arriba (0 = agua), z proa."""
import numpy as np
A=np.asarray;I=np.interp
ZF,ZB=11.05,-10.95;YK=-2.60;KZ=ZF/8.72;KX=3.68/2.795
MESETA=1.0;ZA=-5.4                      # alcázar: cuánto sube y dónde empieza
YS=-.70;YCAM=.36                        # suelo de la bodega y suelo de la cámara
ZM=3.1                                  # palo
def yd(z): z=A(z,float);return 1.72+.26*np.clip(-z/11,0,2)**2+.72*np.clip(z/11,0,2)**2
def yr(z): return yd(z)+.95
def yc(x,z): return yd(z)+.09*(1-(A(x)/3.4)**2)          # cubierta, con su brusca
def yq(x,z): return yc(x,z)+MESETA                        # alcázar
def zbo(v): return I(v,[0,.12,.3,.5,.75,1],[5.6,6.5,7.35,7.95,8.4,8.72])*KZ
def zst(v): return I(v,[0,.3,.5,1],[-7.7,-7.95,-8.1,-8.5])*KZ*1.0165
def ancho(s,v):
    s=A(s,float);v=A(v,float);p=1.95+.7*v;q=.92-.30*v;tr=I(v,[0,.15,.3,.45,.6,1],[.03,.16,.46,.66,.74,.70])
    bow=(1-np.clip((s-.56)/.44,0,1)**p)**q;st=1-(1-tr)*np.clip((.56-s)/.56,0,1)**2.1
    m=1-np.clip(abs(s-.53)/.47,0,1)**2.6
    vv=np.clip(v/.60,0,1);llena=(1-(1-vv)**2.7)**(1/1.75);fina=vv**1.05*(.35+.65*vv**.4);f=m*llena+(1-m)*fina
    return (.075+(2.72*f*np.where(s>.56,bow,st))*(1-.05*np.clip((v-.6)/.4,0,1)**1.6))*KX
def punto(s,v):
    z=zst(v)+s*(zbo(v)-zst(v));y=YK+v*(yr(z)-YK);return np.stack([ancho(s,v),y,z],-1)
def media(z,y):
    """media manga exterior en (z,y)"""
    v=(y-YK)/(float(yr(z))-YK);v=float(np.clip(v,0,1));q=(z-zst(v))/(zbo(v)-zst(v));return float(ancho(np.clip(q,0,1),v)) if 0<=q<=1 else 0.
def media_d(z,d=.0): return media(z,float(yd(z))+d)
CANON_Z=[-2.95,-.3,3.9];PORT=[(z,.33) for z in CANON_Z];GATE=(-1.62,.46);HUECOS=sorted(PORT+[GATE])
def s_de_z(z,v):return (z-zst(v))/(zbo(v)-zst(v))
def piso(z):return max(media(z,YS)-.20,.0)
def pisoc(z):return max(media(z,YCAM)-.20,.0)
# huecos de cubierta (x0,x1,z0,z1)
ESC_=(-.5,.5,-3.9,-1.9);BOD=(-.65,.65,-.9,1.3);PRO=(-.45,.45,4.95,5.85);TAM=(-.45,.45,-6.70,ZA)
ALC=[(1.6,2.4),(-2.4,-1.6)]             # subidas al alcázar, de z=-4.3 a ZA
if __name__=='__main__':
    print('manga',2*max(media(z,float(yr(z))) for z in np.linspace(-9,9,90)),zst(0),zst(1),zbo(1))
    for z in(-10.5,-8,-5.4,0,5,8,10):print(z,float(yd(z)),float(yr(z)),[round(media(z,y),2) for y in(-2,-.7,0,.36,1.7,2.6)])
