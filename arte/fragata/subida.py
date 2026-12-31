"""Lo que hace falta para subir a la cofa por fuera de los obenques: un tojino en la amurada, los barrotes donde los flechastes ya no dan para dos
pies, el asidero de hierro de la boca y, en los barcos de un palo, la cofa pequeña. Lo usan los cuatro barcos; las cifras del camino que se
anda por ellos están en src/logica/jarcia.js, y tienen que ser las mismas."""
import math
import numpy as np
A=lambda v:np.asarray(v,float);PI=math.pi
BOCA=(.29,.66,-.34,.30)   # la boca de lobo: x de a, x a; z de a, z a, desde el eje del palo
def subida(P,g,sup,tope,flech,hechos,yP,zm,xt,zd,yd,media_d,ultimo=None):
    """sup(s), tope(s): obenques; flech: alturas de todos los escalones; hechos: los que ya tienen flechaste; yP: suelo de la cofa; xt: baos"""
    tubo,caja,aro,barre,redondo,curva,rot,torno=[g[k] for k in('tubo','caja','aro','barre','redondo','curva','rot','torno')]
    with P.grupo('obenques'):
        for s in(1,-1):
            S,T=A(sup(s)),A(tope(s));en=lambda i,y:S[i]+(T-S[i])*((y-S[i][1])/(T[1]-S[i][1]))
            for y in flech:
                q=A([en(i,y) for i in range(len(S))]);w=abs(q[0][2]-q[-1][2]);zc=(q[0][2]+q[-1][2])/2;x=q[:,0].mean()
                if y not in hechos and w>=.36:   # un flechaste más, como los otros
                    L=[]
                    for i in range(len(q)-1):
                        for m in(0,.5):L.append(q[i]*(1-m)+q[i+1]*m-A([0,.018 if m else 0,0]))
                    L.append(q[-1]);P(tubo(L,.0105,6),'cabo','alq',.04,soga=.0105)
                    for u in q:P(tubo([u-A([0,.022,0]),u+A([0,.022,0])],.031,7,(0,0,1)),'cabo','alq',soga=.011)
                elif w<.36:                       # barrote de madera, amarrado por fuera a los obenques
                    h=max(w/2+.07,.20);P(tubo([(x+s*.036,y,z) for z in(zc-h,zc-h+.02,zc,zc+h-.02,zc+h)],[.011,.0185,.021,.0185,.011],10,(0,1,0)),'roble','claro',.06,1.)
                    for u in(q[0],q[-1]):
                        for k in(-.013,.013):P(tubo(curva([(u[0]-s*.030,y+.004,u[2]+k),(u[0]+s*.010,y+.036,u[2]+k),(x+s*.056,y+.018,u[2]+k),(x+s*.060,y-.014,u[2]+k),(u[0]+s*.012,y-.034,u[2]+k),(u[0]-s*.030,y-.004,u[2]+k)],14),.0065,5),'cabo','alq',soga=.0065)
    with P.grupo('casco'):
        for s in(1,-1):
            h=.46;x=float(media_d(zd,h));x-=.13;P(caja((s*(x-.050),yd+h-.035,zd),(.14,.070,.36),b=.014),'roble','regala',.05)   # .13: por dentro del forro de la amurada
            for z in(-.11,.11):P(caja((s*(x-.030),yd+h-.115,zd+z),(.075,.10,.045),b=.012),'roble','oscura',.05)
    with P.grupo('palo'):
        for s in(1,-1):
            x=s*xt;z0,z1=zm-.20,zm+.20;y0=yP-.10;y1=yP+.80;P(tubo(curva([(x,y0,z0),(x,yP+.30,z0),(x,y1-.10,z0),(x,y1-.02,z0+.03),(x,y1,z0+.10),(x,y1,z1-.10),(x,y1-.02,z1-.03),(x,y1-.10,z1),(x,yP+.30,z1),(x,y0,z1)],40),.0135,10,(1,0,0)),'hierro','hierro')
            for z in(z0,z1):P(torno([(.034,0),(.034,.010),(.020,.024)],12).en((x,yP-.078,z)),'hierro','hierro')
def cofa_chica(P,g,zm,y,R,rt,zt,xb,atras=.36):
    """cofa de un barco de un palo: baos, crucetas, suelo en media luna abierto por detrás, para que el pico pase por debajo, y barandilla"""
    tubo,caja,aro,barre,redondo,curva,rot,torno,cose=[g[k] for k in('tubo','caja','aro','barre','redondo','curva','rot','torno','cose')]
    yb=y-.035
    for s in(1,-1):P(caja((s*xb,yb-.150,zm+.13),(.080,.14,1.22),b=.016),'roble','oscura')
    for z in(-atras-.055,.355,.66):
        l=math.sqrt(max(R*R-z*z,.05))-.02;P(caja((0,yb-.040,zm+z),(2*l,.080,.090),b=.018),'roble','oscura')
    n=12;w=2*(R-.02)/n
    for i in range(n):
        x=-R+.02+w*(i+.5);l=math.sqrt(max((R-.02)**2-x*x,.004));a=abs(x)
        tr=[(zt+rt+.03,l)] if a+w/2<BOCA[0]+.02 else [(BOCA[3],l)] if a-w/2<BOCA[1]-.02 else [(-min(atras+.015,l),l)]
        for q0,q1 in tr:
            if q1-q0>.06:P(caja((x,y-.0175,zm+(q0+q1)/2),(w-.006,.035,q1-q0),b=.006),'roble','claro',.09)
    a0=-math.asin(atras/R);T=np.linspace(a0,PI-a0,41);arc=lambda r,h:[(r*math.cos(t),h,zm+r*math.sin(t)) for t in T]
    P(barre(arc(R-.005,y+.002),redondo(.085,.085,.014),(0,1,0)),'roble','regala',.03)
    N=11
    for i in range(N):
        t=a0+.03+(PI-2*a0-.06)*i/(N-1);c,s_=math.cos(t),math.sin(t);p=lambda r,h:(r*c,y+h,zm+r*s_)
        P(tubo([p(R,.02),p(R+.02,.30),p(R+.055,.78)],[.0135,.012,.0125],9,(-s_,0,c)),'hierro','hierro');P(torno([(.030,0),(.030,.010),(.017,.022)],12).en(p(R,.044)),'hierro','hierro')
    P(barre(arc(R+.058,y+.80),redondo(.062,.044,.014),(0,1,0)),'pintada','ocre',.03)
    P(tubo(arc(R+.030,y+.42),.0125,7,(0,1,0)),'cabo','alq',.03,soga=.0125)
