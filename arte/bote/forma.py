"""La forma del bote de la fragata: 5,2 m, dos bancadas de remo y popa llana. x babor, y arriba (0 = el agua, con tres personas dentro), z proa."""
import numpy as np
A=np.asarray;PI=np.pi;cl=lambda x:np.clip(x,0,1);sm=lambda x:cl(x)**2*(3-2*cl(x))
ZA,ZF=-2.52,2.40;YK=-.27
SUELO=-.140                                  # las tablas del fondo
BANCO=.175                                   # alto de los bancos
REMAN=(-.72,.50);PASAJE=(-2.02,1.86)         # z de las dos bancadas; el banco de popa y el de proa
TOLETE=-.33                                  # de la bancada a los toletes, hacia popa
ESTIBA=[(-.29,1.12,0),(.29,1.12,0),(-.29,1.12,1),(.29,1.12,1)]
GANCHO=(1.45,-1.45)                          # argollas de los aparejos, proa y popa
def W(s):s=A(s,float);return .865*(1-cl((s-.46)/.54)**2.35)**.82*(1-.30*cl((.46-s)/.46)**2.1)
def yg(s):s=A(s,float);return .435+.185*cl((s-.45)/.55)**2+.075*cl((.5-s)/.5)**2       # la regala
def yq(s):s=A(s,float);return YK+.05*cl((s-.72)/.28)**2                                # el alefriz, donde nace la primera tabla
def g(v,s):
    v=cl(v);s=A(s,float);m=(1-(1-v)**2.5)**.60;pr=v**.95*(1-.16*(1-v));pp=(.16*v+.84*v**2*(3-2*v))**.80;a=cl((s-.62)/.38)**1.3;b=cl((.34-s)/.34)**1.3*.8;return m*(1-a-b)+pr*a+pp*b
def w(s,v):return W(s)*g(v,s)+.012
def zz(s,v):s=A(s,float);v=A(v,float);return ZA+(ZF-ZA)*s+.27*v**.8*cl((s-.5)/.5)**1.4-.20*(1-v)**2.0*cl((s-.8)/.2)**1.6-.10*v*cl((.4-s)/.4)**1.2
def yy(s,v):return yq(s)+v*(yg(s)-yq(s))
def p(s,v):return np.stack(np.broadcast_arrays(w(s,v),yy(s,v),zz(s,v)),-1)
_S=np.linspace(0,1,260);_V=np.linspace(0,1,90);_G=p(_S[:,None],_V[None])
def ancho(z,y):
    """media manga por fuera a esa altura y ese largo; 0 si ahí no hay casco"""
    r=[]
    for j in range(0,90):
        c=_G[:,j]
        if c[0,2]<=z<=c[-1,2]:r.append((np.interp(z,c[:,2],c[:,1]),np.interp(z,c[:,2],c[:,0])))
    if not r:return 0.
    r=A(r)
    return float(np.interp(y,r[:,0],r[:,1],left=0,right=r[-1,1]))
def regala(z):return float(np.interp(z,_G[:,-1,2],_G[:,-1,1]))
