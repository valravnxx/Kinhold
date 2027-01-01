"""La forma del casco del cúter: las mismas fórmulas de siempre, así que choques, puestos y flotación no cambian."""
import os
import numpy as np
GRADA=bool(os.environ.get("GRADA"))   # el casco a medio hacer, en la grada: madera cruda y un trozo de tres tracas que pone el juego
LISO=GRADA or bool(os.environ.get("LISO"))   # LISO=1: el cúter que compra un jugador, solo con lo que hace falta para navegar
A=np.asarray
# ---------- formas
YK=-2.05; ZF,ZB=8.7,-8.5
def yr(z): z=A(z,float);return 2.28+.38*np.clip(-z/8.5,0,2)**2+.85*np.clip(z/8.6,0,2)**2      # regala
def yd(z): return yr(z)-.88                                                                    # cubierta en la banda
def yc(x,z): return yd(z)+.07*(1-(A(x)/2.7)**2)                                                # cubierta con su brusca
I=np.interp
def zbo(v): return I(v,[0,.12,.3,.5,.75,1],[5.6,6.5,7.35,7.95,8.4,8.72])
def zst(v): return I(v,[0,.3,.5,1],[-7.7,-7.95,-8.1,-8.5])
def ancho(s,v):
    s=A(s,float);v=A(v,float);p=1.95+.7*v;q=.92-.30*v;tr=I(v,[0,.15,.3,.45,.6,1],[.03,.16,.46,.66,.74,.70])
    bow=(1-np.clip((s-.56)/.44,0,1)**p)**q;st=1-(1-tr)*np.clip((.56-s)/.56,0,1)**2.1
    m=1-np.clip(abs(s-.53)/.47,0,1)**2.6
    vv=np.clip(v/.60,0,1);llena=(1-(1-vv)**2.7)**(1/1.75);fina=vv**1.05*(.35+.65*vv**.4);f=m*llena+(1-m)*fina
    return .075+(2.72*f*np.where(s>.56,bow,st))*(1-.05*np.clip((v-.6)/.4,0,1)**1.6)
def punto(s,v):
    z=zst(v)+s*(zbo(v)-zst(v));y=YK+v*(yr(z)-YK);return np.stack([ancho(s,v),y,z],-1)
_ss=np.r_[np.linspace(0,.6,70),.6+.4*np.sin(np.linspace(0,np.pi/2,70))[1:]]
def media(z,y):
    """media manga exterior en (z,y)"""
    v=(y-YK)/(float(yr(z))-YK);v=float(np.clip(v,0,1));q=(z-zst(v))/(zbo(v)-zst(v));return float(ancho(np.clip(q,0,1),v)) if 0<=q<=1 else 0.
def media_d(z,d=.0): return media(z,float(yd(z))+d)

PORT=[(-3.7,.30),(4.1,.30)];GATE=(-2.55,.46);HUECOS=sorted(PORT+[GATE]);YS=-.62;ZM=1.9
def s_de_z(z,v):return (z-zst(v))/(zbo(v)-zst(v))
S0,S1=s_de_z(-1.62,.5),s_de_z(1.52,.5)   # el trozo que se calafatea, en la banda de babor
def piso(z):return max(media(z,YS)-.20,.0)
