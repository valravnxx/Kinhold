"""Separar y salar: la mesa de faenar, el cajón donde se apila el pescado salado, la caja de la sal y el librador. Con el taller y los materiales de la balandra.
python3 sal.py -> ../../rec/sal_red.glb"""
from aparejo import *
from aparejo import _K
SAL='#f4f1ea'
MA,MF,MH=1.20,.76,.74   # mesa: ancho, fondo, alto
def clavo(P,x,y,z,R=None,r=.006): P(torno([(.0001,.0022),(r*.7,.0018),(r,.0002),(r,-.002),(.0001,-.002)],9).en((x,y,z),R),'hierro','hierro')
def tabla_(P,c,t,col,dx=0.,se=0,var=.10):
    """tabla gastada: cantos matados y la cara un poco hundida por el uso"""
    m=caja((0,0,0),t,None,.006,n=2,tr=.07); V=m.V.copy(); r=np.random.default_rng(se); f=r.uniform(0,6,4); up=V[:,1]>t[1]*.3; V[up,1]-=(.0012+.0012*np.sin(V[up,0]*17+f[0])*np.cos(V[up,2]*40+f[1])+.0010*np.sin(V[up,0]*61+f[2])); P(Malla(V,m.F,m.U).en(c),'roble',col,var)
def mesa(P):
    """mesa de faenar, de quita y pon. Origen: la cubierta"""
    n=6; w=MF/n
    for k in range(n): tabla_(P,(0,MH-.019,-MF/2+w*(k+.5)),(MA-.01*(k%2),.038,w-.0035),('#a5835c','#98774f','#ab8a63')[k%3],se=k)
    # el reborde de atrás y de los lados, para que no se vaya nada al agua
    P(caja((0,MH+.020,-MF/2-.011),(MA+.044,.088,.022),None,.005,n=2),'roble','#7c5b3b',.08)
    for s in(1,-1):
        P(caja((s*(MA/2+.011),MH+.012,-.02),(.022,.072,MF-.02),None,.005,n=2),'roble','#7c5b3b',.08)
        for z in(-.30,0,.30): clavo(P,s*(MA/2+.0225),MH-.004,z,rot(0,0,-s*PI/2))
        # las patas en aspa, con su travesaño y su amarra
        x=s*(MA/2-.13)
        for q in(1,-1): P(barre([[x+q*.022,0,q*(MF/2-.02)],[x+q*.022,MH-.04,-q*(MF/2-.10)]],redondo(.044,.062,.008,2),(1,0,0)),'roble','roble2',.07)
        P(caja((x,MH-.060,0),(.10,.045,MF-.06),None,.006,n=2),'roble','roble2',.08); P(torno([(.0001,.055),(.011,.054),(.012,.048),(.012,-.048),(.011,-.054),(.0001,-.055)],12).en((x,MH*.52,0),rot(0,0,PI/2)),'hierro','hierro')
    P(barre([[-MA/2+.06,.17,.235],[MA/2-.06,.17,.235]],redondo(.05,.036,.008,2),(0,1,0)),'roble','roble2',.07)
    for s in(1,-1):
        for k in range(4): P(aro(.036,.0055,22,6).en((s*(MA/2-.13)+(k-1.5)*.0112,.17,.235),rot(0,0,PI/2)),'cabo','cabo2',.06,soga=.0055)
CA,CF,CH=.74,.50,.36
def cajon(P):
    """el cajón de salar, calafateado, con un lecho de sal. Origen: la cubierta"""
    e=.026
    for s in(1,-1):
        for k in range(3): h=(CH-.03)/3; P(caja((0,.03+h*(k+.5),s*(CF/2-e/2)),(CA,h-.002,e),None,.004,n=2),'roble',('#8c6a45','#9a7750','#846340')[k],.08); P(caja((s*(CA/2-e/2),.03+h*(k+.5),0),(e,h-.002,CF-2*e-.001),None,.004,n=2),'roble',('#846340','#8f6d47','#98754e')[k],.08)
        for q in(1,-1):
            P(caja((q*(CA/2-.030),CH/2+.015,s*(CF/2+.009)),(.052,CH-.03,.020),None,.004,n=2),'roble','roble2',.08)
            for y in(.08,.19,.30): clavo(P,q*(CA/2-.030)+(.010 if y==.19 else -.010),y,s*(CF/2+.0195),rot(s*PI/2,0,0),.0055)
        # las asas de cabo
        soga(P,[(s*(CA/2+.004),.235,-.085),(s*(CA/2+.024),.232,-.078),(s*(CA/2+.036),.205,-.045),(s*(CA/2+.040),.192,0),(s*(CA/2+.036),.205,.045),(s*(CA/2+.024),.232,.078),(s*(CA/2+.004),.235,.085)],.0095,'cabo2',n=26)
        for z in(-.085,.085): P(aro(.0125,.0055,16,7).en((s*(CA/2+.003),.235,z),rot(0,0,PI/2)),'hierro','hierro')
        P(caja((s*(CA/2-.10),.015,0),(.05,.030,CF),None,.005),'roble','roble2',.08)
    P(caja((0,.040,0),(CA-2*e-.002,.020,CF-2*e-.002),None,.003),'roble','oscura',.08)
def bulto(P,a,b,h,y0,se,n=46,m=34,amp=1.,plano=False):
    """sal amontonada, cerrada por abajo; en planta, un rectángulo a×b"""
    r=np.random.default_rng(se); f=r.uniform(0,6.28,8); G=[]
    for i in range(n):
        x=(i/(n-1)-.5)*a; fi=[]
        for j in range(m):
            z=(j/(m-1)-.5)*b; u,v=2*x/a,2*z/b; q=(1-u*u)*(1-v*v); k=h*(.72+.28*q**.4 if plano else max(.10,q**.55)); k+=amp*(.0045*math.sin(x*31+f[0])*math.cos(z*37+f[1])+.0026*math.sin(x*83+f[2]+2*math.sin(z*40))*math.sin(z*71+f[3])+.0011*math.sin(x*190+f[4])*math.sin(z*170+f[5])); fi.append((x,y0+max(.006,k),z))
        G.append(fi)
    P(lamina_s(G,y0),'liso',SAL,.02)
def lamina_s(G,y0):
    G=A(G,float); n,m=G.shape[:2]; B=G.copy(); B[...,1]=y0; V=np.r_[G.reshape(-1,3),B.reshape(-1,3)]; k=n*m; F=[]; q=lambda i,j:i*m+j
    for i in range(n-1):
        for j in range(m-1): a,b,c,d=q(i,j),q(i,j+1),q(i+1,j+1),q(i+1,j); F+=[(a,b,c),(a,c,d),(k+a,k+c,k+b),(k+a,k+d,k+c)]
    bo=[q(0,j) for j in range(m)]+[q(i,m-1) for i in range(1,n)]+[q(n-1,j) for j in range(m-2,-1,-1)]+[q(i,0) for i in range(n-2,0,-1)]
    for a,b in zip(bo,bo[1:]+bo[:1]): F+=[(b,a,k+a),(b,k+a,k+b)]
    F=A(F); U=V[:,[0,2]]; return Malla(V,F,U[F])
def lecho(P): bulto(P,CA-.056,CF-.056,.030,.049,5,plano=True,amp=.8)
def salero(P):
    """la caja de la sal. Origen: su fondo"""
    a,b,h,e=.30,.235,.125,.014
    for s in(1,-1): P(caja((0,h/2,s*(b/2-e/2)),(a,h,e),None,.003,n=2),'roble','#8f6a44',.08); P(caja((s*(a/2-e/2),h/2,0),(e,h,b-2*e-.001),None,.003,n=2),'roble','#835f3c',.08); [clavo(P,q*(a/2-.007),y,s*(b/2+.0005),rot(s*PI/2,0,0),.0042) for q in(1,-1) for y in(.03,.095)]
    P(caja((0,.007,0),(a-2*e-.001,.014,b-2*e-.001),None,.002),'roble','oscura',.08); bulto(P,a-2*e-.002,b-2*e-.002,.128,.012,9,amp=.9)
def librador(P,lleno=False):
    """librador de madera, de una pieza. Origen: el labio, por donde cae la sal; el mango, hacia +y y hacia +z; boca arriba, +z"""
    n=17; L=.115; G=[]; I=[]
    for k in np.linspace(0,1,13):
        w=.0395*(.84+.16*math.sin(PI*min(1,k*.8+.2)))*(1 if k<.86 else math.sqrt(max(.10,1-((k-.86)/.155)**2))); dp=.030*(.35+.65*min(1,k/.45)); y=L*k; G.append([(-w*math.cos(t),y,-dp*math.sin(t)**.8 if 0<t<PI else 0.) for t in np.linspace(0,PI,n)])
    if not lleno:
        m=lamina(G,.0042); P(m,'roble','#a47a4c',.04,e=.5); P(barre(curva([(0,L-.006,-.014),(0,L+.016,-.011),(0,L+.05,.004),(0,L+.10,.018),(0,L+.135,.022)],15),redondo(.020,.016,.007,3),(0,0,1),[1.15,1.05,.95,.9,.88,.88,.9,.94,1,1.05,1.1,1.14,1.1,.9,.45]),'roble','#a47a4c',.04,e=.5)
    else:
        V=[]; g=A(G); mm=9; T=[]
        for i in range(1,13):
            w=abs(g[i][0][0])*.93; y=g[i][0][1]; T.append([(-w+2*w*j/(mm-1),y,-.0055+.0165*(1-(2*j/(mm-1)-1)**2)*math.sin(PI*min(1,(i-.4)/12))**.7+.0016*math.sin(i*2.3+j*1.9)) for j in range(mm)])
        T=A(T); n_,m_=T.shape[:2]; B=T.copy()
        for i in range(n_):
            dp=.030*(.35+.65*min(1,((i+1)/12)/.45))
            for j in range(m_): B[i,j,2]=-dp*.86*math.sqrt(max(0,1-(2*j/(m_-1)-1)**2))-.0004
        V=np.r_[T.reshape(-1,3),B.reshape(-1,3)]; k=n_*m_; F=[]; q=lambda i,j:i*m_+j
        for i in range(n_-1):
            for j in range(m_-1): a,b,c,d=q(i,j),q(i,j+1),q(i+1,j+1),q(i+1,j); F+=[(a,b,c),(a,c,d),(k+a,k+c,k+b),(k+a,k+d,k+c)]
        bo=[q(0,j) for j in range(m_)]+[q(i,m_-1) for i in range(1,n_)]+[q(n_-1,j) for j in range(m_-2,-1,-1)]+[q(i,0) for i in range(n_-2,0,-1)]
        for a,b in zip(bo,bo[1:]+bo[:1]): F+=[(b,a,k+a),(b,k+a,k+b)]
        F=A(F); P(Malla(V,F,V[:,[0,1]][F]),'liso',SAL,.02)
def grano(P):
    """un grano de sal gorda: un cubo con las esquinas matadas"""
    P(caja((0,0,0),(1,.9,.95),rot(.5,.3,.2),.22),'liso',SAL,.0)
TODO=(('mesa_sal',mesa),('cajon_sal',cajon),('lecho_sal',lecho),('salero',salero),('librador',librador),('librador_sal',lambda P:librador(P,True)),('grano',grano))
if __name__=='__main__':
    P=Barco(1711)
    for g,f in TODO:
        with P.grupo(g): f(P)
    import collections; c=collections.Counter()
    for p in P.p: c[p[0]]+=len(p[3])
    print(dict(c),'abiertas',P.malas[:9]); t=P.p
    for i,g in enumerate(c):
        for p_ in range(len(t)):
            if t[p_][0]==g: q=list(t[p_]); q[2]=q[2]+np.array([i*3.,0,0]); t[p_]=tuple(q)
    saca_barco(P,'sal_b.glb',{g:(i*3.,0,0) for i,g in enumerate(c)},.3,('grano',),36)
    import subprocess; subprocess.run([os.environ.get('GLTFPACK','gltfpack'),'-i','sal_b.glb','-o','../../rec/sal_red.glb','-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'],check=True)
