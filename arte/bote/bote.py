"""El bote: casco a tingladillo, bancos, toletes, remos sueltos y la escala del muelle. python3 bote.py -> rec/bote.glb, bote_medio.glb y src/logica/bote.json"""
import sys;AQUI=__import__('os').path.dirname(__import__('os').path.abspath(__file__));sys.path[:0]=[AQUI+'/../fragata']
import base as B_,cubierta as CU,importlib.util as iu,json,subprocess
from base import *
sp=iu.spec_from_file_location('forma_bote',AQUI+'/forma.py');F=iu.module_from_spec(sp);sp.loader.exec_module(F)
REMO=dict(dentro=.72,fuera=2.18)
def tablones(P):
    N=8;SS=np.r_[np.linspace(.0,.12,5)[:-1],np.linspace(.12,.86,22)[:-1],np.linspace(.86,.998,9)]
    for i in range(N):   # ocho tracas por banda, cada una montada sobre la de abajo
        a,b=i/N,min(1.,(i+1)/N+.022);co=('roble','roble2','roble','claro','claro','claro','claro','azul')[i];mt='pintada' if co in('azul','fondo') else 'roble'
        for sg in(1,-1):
            f=[]
            for s in SS:
                q0,q1=F.p(s,a),F.p(s,b);n=nz(A([q1[1]-q0[1],-(q1[0]-q0[0]),0]));o=.013 if i else .004;f.append([q0+n*.013,q0*.5+q1*.5+n*.0145*1.0+n*.004*(1 if .1<s<.9 else 0),q1+n*.001,q1-n*.013,q0*.5+q1*.5-n*.010,q0-n*.002])
            f=A(f);f[...,0]=np.maximum(f[...,0],.0015)*sg;P(cose(f if sg>0 else f[:,::-1]),mt,co,.05)
            if i:   # los clavos remachados que cosen una traca con otra
                for s in SS[2:-3:1]:
                    q=F.p(s,a+.011);d=F.p(s,min(1,a+.06))-q;n=nz(A([d[1],-d[0],0]));P(torno([(.0075,-.002),(.006,.0025),(.001,.004)],6).en((q+n*.0145)*A([sg,1,1]),marcoR(n*A([sg,1,1]))),'cobre','cobre',.05)
def marcoR(n):
    n=nz(n);u=nz(np.cross(n,[0,0,1.]) if abs(n[2])<.9 else np.cross(n,[1.,0,0]));return np.stack([u,n,np.cross(u,n)],1)
def dentro(z,y):return max(F.ancho(z,y)-.020,.004)
def casco(P):
    with P.grupo('bote'):
        tablones(P);S=np.linspace(0,1,40)
        # quilla, roda y codaste de una pieza a la vista
        q=[[0,F.YK-.035,F.ZA-.02],[0,F.YK-.045,-1.2],[0,F.YK-.045,.6],[0,F.YK-.032,1.70]]+[[0,float(F.yy(1.,v))-(.02 if v<.1 else 0),float(F.zz(1.,v))+.012] for v in(.10,.25,.45,.7,1.)]+[[0,F.regala(2.6)+.12,float(F.zz(1.,1.))+.035]]
        P(barre(curva(q,30),redondo(.052,.085,.010),(1,0,0)),'roble','oscura',.03);P(barre([[0,float(F.yy(1.,v))+.01,float(F.zz(1.,v))-.035] for v in np.linspace(.08,.98,9)],redondo(.085,.075,.010),(1,0,0)),'roble','regala')
        P(caja((0,F.regala(2.6)+.115,float(F.zz(1.,1.))+.035),(.058,.016,.10),b=.005),'hierro','hierro')
        # espejo de popa: tablones a lo ancho, con su contorno
        V=np.linspace(.03,1,16);d=.036
        for k in range(4):
            v=np.linspace(max(.03,k/4+.004),(k+1)/4-.004,6);o=[(float(F.w(0,q)),float(F.yy(0,q)),float(F.zz(0,q))) for q in v];r=[(x+.004,y,z) for x,y,z in o]+[(-x-.004,y,z) for x,y,z in o[::-1]];P(cose([[(x,y,z-.012-h) for x,y,z in r] for h in(0,d)]),'pintada' if k==3 else 'roble',('claro','claro','claro','azul')[k],.05)
        P(barre([[x,F.regala(-2.6)+.012+.045*(1-(x/.62)**2),float(F.zz(0,1.))-.028] for x in np.linspace(-.62,.62,13)],redondo(.060,.046,.010),(0,1,0)),'roble','regala',.03)
        P(barre([[0,float(F.yy(0,v)),float(F.zz(0,v))+.035] for v in(.02,.3,.6,.9)],redondo(.09,.07,.010),(1,0,0)),'roble','regala')
        for sg in(1,-1):   # el marco del espejo por dentro, que cierra la junta con las tablas del costado
            P(barre([[sg*max(float(F.w(0,v))-.024,.012),float(F.yy(0,v))+.010*(1-v),float(F.zz(0,v))+.050*(1-.75*v)] for v in np.linspace(.0,.95,16)],redondo(.058,.120,.012),(0,0,1)),'roble','regala',.03)
        for sg in(1,-1):
            c=[F.p(s,1.)*A([sg,1,1])+A([sg*.006,.014,0]) for s in np.linspace(.0,.992,44)];P(barre(c,redondo(.072,.034,.011,2),(0,1,0)),'roble','regala',.03)           # regala
            c=[F.p(s,.86)*A([sg,1,1])+A([sg*.022,0,0]) for s in np.linspace(.006,.985,40)];P(barre(c,redondo(.026,.042,.011,2),(0,1,0)),'roble','oscura',.03)              # cintón
            for s in np.linspace(.045,.93,17):   # cuadernas dobladas al vapor
                l=[]
                for v in np.linspace(.0,.965,11):q=F.p(s,v);l.append([sg*max(q[0]-.030,.0),q[1]+.012*(1-v),q[2]])
                P(barre(l,redondo(.034,.022,.006),(0,0,1)),'roble','costilla',.06)
            z=np.linspace(-2.36,2.06,28);y=F.BANCO-.045;P(barre([[sg*(dentro(q,y)-.034),y,q] for q in z],redondo(.030,.062,.007),(0,1,0)),'roble','claro',.04)              # durmiente: donde apoyan los bancos
        P(caja((0,F.YK+.035,-.25),(.12,.05,3.3),b=.008),'roble','roble2')                                                                                               # sobrequilla
        for k,x in enumerate((-.264,-.132,0,.132,.264)):                                                                                                       # tablas del fondo
            zq=[z for z in np.linspace(-2.1,1.9,81) if F.ancho(z,F.SUELO-.024)>abs(x)+.080];za,zb=max(zq[0],-1.95),min(zq[-1],1.55);P(caja((x,F.SUELO-.011,(za+zb)/2),(.120,.020,zb-za),b=.005,tr=.5),'roble',('claro','forro')[k%2],.09)
        for z in(-1.6,-.85,.05,.95):
            P(caja((0,F.SUELO-.034,z),(2*(F.ancho(z,F.SUELO-.062)-.035),.024,.055),b=.004),'roble','roble2')
        # bancos: las dos bancadas, el de proa y el de popa, con sus respaldos y curvas
        for z,an in((F.REMAN[0],.25),(F.REMAN[1],.25),(F.PASAJE[1],.24)):banco(P,z,an)
        banco(P,F.PASAJE[0],.38);y=F.BANCO
        for sg in(1,-1):   # asientos corridos a los lados, a popa
            zz=np.linspace(F.PASAJE[0]+.20,-1.32,7);P(cose([[(sg*(dentro(z,y)-.018),y,z),(sg*(dentro(z,y)-.300),y,z),(sg*(dentro(z,y)-.300),y-.026,z),(sg*(dentro(z,y-.026)-.018),y-.026,z)][::sg] for z in zz]),'roble','claro',.05);P(caja((sg*.30,(y+F.SUELO)/2-.013,-1.36),(.05,y-F.SUELO-.03,.05),b=.006),'roble','regala')
        zr=F.ZA+.115;P(cose([[(x,F.BANCO+.02,z),(x*1.0,F.BANCO+.17,z-.025),(x*.94,F.BANCO+.255+.035*(1-(x/.55)**2),z-.04),(x*.94,F.BANCO+.255+.035*(1-(x/.55)**2),z-.062),(x,F.BANCO+.17,z-.047),(x,F.BANCO+.02,z-.022)] for x,z in((q,zr) for q in np.linspace(-.50,.50,11))]),'pintada','azul',.03)
        for z in F.REMAN:   # toletes en su chumacera, y el peldaño donde se apoyan los pies
            for sg in(1,-1):
                zt=z+F.TOLETE;x=F.ancho(zt,F.regala(zt)-.01)-.004;y=F.regala(zt)+.030;P(cose([[(x*sg-.036,y-.004,zt-.19),(x*sg+.036,y-.004,zt-.19),(x*sg+.036,y+.004,zt-.19),(x*sg-.036,y+.004,zt-.19)]]+[[(x*sg-.036,y-.004,zt+d),(x*sg+.036,y-.004,zt+d),(x*sg+.036,y+.036,zt+d),(x*sg-.036,y+.036,zt+d)] for d in(-.12,.12)]+[[(x*sg-.036,y-.004,zt+.19),(x*sg+.036,y-.004,zt+.19),(x*sg+.036,y+.004,zt+.19),(x*sg-.036,y+.004,zt+.19)]]),'roble','oscura',.04)
                for d in(-.052,.052):P(torno(suave([(.0125,-.02),(.0165,.036),(.0165,.05),(.0125,.09),(.0105,.145),(.004,.155)],2),10).en((x*sg,y,zt+d)),'roble','claro',.05)
                P(aro(.064,.0075,22,6).en((x*sg-.01*sg,y+.062,zt),rot(.0,0,PI/2*.0)+0,1.),'cabo','cabo2',soga=.0075)
            zp=z-.70;P(tubo([(-.40,F.SUELO+.055,zp),(.0,F.SUELO+.055,zp),(.40,F.SUELO+.055,zp)],[.024,.026,.024],10,(0,0,1)),'roble','claro')
            for sg in(1,-1):P(caja((sg*.385,F.SUELO+.045,zp),(.045,.075,.13),b=.010),'roble','oscura')
        for z in F.GANCHO:   # las argollas de donde cuelga, firmes en la sobrequilla
            P(tubo([(0,F.YK+.04,z),(0,-.05,z),(0,F.BANCO+.02,z),(0,F.BANCO+.07,z)],[.013,.013,.013,.012],9,(0,0,1)),'hierro','hierro');P(aro(.046,.0105,20,8).en((0,F.BANCO+.115,z),rot(PI/2,0,0)),'hierro','hierro')
        P(aro(.040,.0095,20,8).en((0,F.regala(2.4)-.12,float(F.zz(1.,.8))+.078),rot(0,0,PI/2)),'hierro','hierro')   # la argolla de la boza
        cosas(P)
def banco(P,z,an):
    y=F.BANCO;f=[];X=dentro(z,y)-.012;n=9
    for x in np.linspace(-1,1,n):
        r=redondo(.028,an,.008,2);f.append([(x*(dentro(z+b,y)-.014),y-.014+a,z+b) for a,b in r])
    P(cose(f),'roble','claro',.05)
    if an<.3:P(caja((0,(y+F.SUELO)/2-.02,z),(.055,y-F.SUELO-.036,.055),b=.010),'roble','regala',.03)
    for sg in(1,-1):   # curva que sujeta el banco al costado
        for d in(-an/2+.035,an/2-.035):
            q=[(dentro(z+d,y+h)-.022,y+h) for h in(.0,.08,.16,.22)];P(cose([[(sg*(X-.20),y+.001,z+d+e),(sg*q[0][0],y+.001,z+d+e),(sg*q[1][0],q[1][1],z+d+e),(sg*q[3][0],min(q[3][1],F.regala(z+d)-.02),z+d+e),(sg*(q[3][0]-.030),min(q[3][1],F.regala(z+d)-.02),z+d+e),(sg*(q[1][0]-.055),y+.075,z+d+e),(sg*(X-.20),y+.022,z+d+e)][::sg] for e in(-.014,.014)]),'roble','regala',.04)
def cosas(P):
    CU.aduja(P,.18,2.02,.115,3,.010,F.SUELO+.13) if False else None
    q=[];
    for k in range(3*22):t=k/22*2*PI;q.append((.0+.115*math.cos(t),F.BANCO+.012+.0165*(k/22),1.90+.085*math.sin(t)))
    P(tubo(A(q),.0095,7),'cabo','cabo',.05,soga=.0095)                                             # la boza, adujada en el banco de proa
    # el achicador, tallado de un taco, y un barrilito de agua, los dos debajo de los bancos
    with P.en((.13,F.SUELO+.004,-1.72),rot(0,.12,0)):
        P(cose([[(.055*c,.0,z),(.075*c,.055*c2,z)] if False else [(x*k,h*k2,z) for x,h in((-.055,0),(.055,0),(.072,.075),(.060,.075),(.046,.012),(-.046,.012),(-.060,.075),(-.072,.075))] for z,k,k2 in((-.11,1,1),(-.03,1,1),(.06,.98,.7),(.10,.95,.35))]),'roble','claro',.03);P(caja((0,.036,-.105),(.118,.070,.016),b=.004),'roble','claro');P(tubo([(0,.070,-.11),(0,.085,-.16),(0,.088,-.23),(0,.084,-.245)],[.014,.013,.015,.008],9),'roble','roble')
    with P.en((-.09,F.SUELO+.125,-2.0),rot(PI/2,0,0)):CU.barril(P,0,-.17,0,.105,.34,None,False,'roble',.3)
    with P.en((0,0,0)):
        for z in(-2.09,-1.89):P(caja((-.09,F.SUELO+.012,z),(.17,.026,.04),b=.006),'roble','oscura')
def remo(P):
    """origen en el tolete; la caña sale por fuera hacia +x, el puño queda dentro. La pala, tumbada en x-z"""
    with P.grupo('remo'):
        a,b=REMO['dentro'],REMO['fuera'];X=[-a,-a+.012,-a+.03,-a+.135,-a+.150,-a+.19,-.16,.16,.9,b-.72,b-.62];R=[.006,.017,.0185,.0185,.023,.0285,.0300,.0285,.0255,.0220,.0205]
        P(tubo([(x,0,0) for x in X],R,14,(0,0,1)),'roble','claro',.03);P(torno([(.0295,-.125),(.0335,-.120),(.0335,.120),(.0295,.125)],16).en((0,0,0),rot(0,0,PI/2)),'pintada','negro',0)
        P(torno([(.031,-.012),(.045,-.010),(.045,.010),(.031,.012)],18).en((-.115,0,0),rot(0,0,PI/2)),'pintada','negro',0)
        f=[]
        for u in np.linspace(0,1,13):
            x=b-.66+.66*u;h=.021+.052*sm(min(1,u/.42)) if u<.97 else .062;g=.017*(1-u)**1.2+.0062;f.append([(x,g*c,h*s_) for c,s_ in((0,1),(.75,.72),(1,.25),(1.15,0),(1,-.25),(.75,-.72),(0,-1),(-.75,-.72),(-1,-.25),(-1.15,0),(-1,.25),(-.75,.72))])
        P(cose(f),'roble','claro',.03);P(caja((b-.012,0,0),(.022,.016,.128),b=.003),'cobre','cobre',.02)
def escala(P):
    """la escala del muelle: origen en la cara de los peldaños, a ras de agua; +x hacia el bote. El suelo del muelle queda a YM"""
    YM=1.62
    with P.grupo('escala'):
        for sg in(1,-1):
            z=sg*.29;P(barre([[0,-1.5,z],[0,0,z],[0,1.3,z],[0,YM+.92,z],[0,YM+1.0,z]],redondo(.085,.085,.014),(0,0,1),[1,1,1,1,.86]),'roble','oscura',.05);P(torno(suave([(.045,0),(.052,.015),(.040,.035),(.052,.06),(.045,.10),(.010,.12)],2),14).en((0,YM+.99,z)),'roble','oscura')
            P(barre([[-.02,YM+.90,z],[-.10,YM+.90,z],[-.24,YM+.80,z],[-.30,YM+.45,z],[-.30,YM-.02,z]],redondo(.05,.05,.010),(0,0,1)),'hierro','hierro')
            for y in(.25,1.15):P(caja((-.02,y,z),(.17,.05,.11),b=.006),'hierro','hierro')
            for y in(.25,1.15):P(caja((-.11,y,z),(.14,.10,.10),b=.012),'roble','oscura')
        for k in range(8):P(barre([[0,ESC(k),x] for x in(-.31,0,.31)],redondo(.105,.044,.012),(0,1,0)),'roble','roble2' if ESC(k)<.4 else 'claro',.07)
def peldano(P):
    """un peldaño de la escala de cabo que se echa por el costado: barrote torneado con sus dos ligadas; el centro, en el origen, a lo largo de z"""
    with P.grupo('peldano'):
        P(barre([[0,0,z] for z in(-.335,-.27,-.12,0,.12,.27,.335)],redondo(.050,.034,.012),(0,1,0),[.86,1.,1.04,1.05,1.04,1.,.86]),'roble','claro',.06)
        for z in(-.27,.27):
            for k in(-1,0,1):
                P(barre(curva([(.030*np.cos(a),.024*np.sin(a),z+k*.0125) for a in np.linspace(0,2*np.pi*.985,14)],16),redondo(.011,.011,.004),(0,0,1)),'cabo','cabo',.05)
def moton(P):
    """el motón de abajo de cada aparejo, con su gancho: origen en la punta del gancho; cuelga hacia arriba"""
    with P.grupo('moton'):
        CU.motonera(P,A([0,.155,0]),A([0,1.,0]),1.0);P(tubo(curva([(0,.085,0),(0,.055,0),(.030,.030,0),(.026,-.004,0),(0,-.018,0),(-.026,-.006,0),(-.030,.016,0)],16),[.0095]*11+[.009,.008,.0065,.005,.003],9,(0,0,1)),'hierro','hierro')
def ESC(k):return -.55+.295*k
if __name__=='__main__':
    P=Barco(1812);casco(P);remo(P);escala(P);moton(P);peldano(P);ORI={};b=P
    saca_barco(P,'bote_nuevo.glb',ORI,.7,('remo','escala','moton','peldano'),36)
    f=['-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'];R=AQUI+'/../../rec/'
    subprocess.run(['gltfpack','-i','bote_nuevo.glb','-o',R+'bote.glb',*f],check=True)
    P.p=[p for p in P.p if np.linalg.norm(p[2].max(0)-p[2].min(0))>.05];saca_barco(P,'bote_medio.glb',ORI,.7,('remo','escala','moton','peldano'),16);subprocess.run(['gltfpack','-i','bote_medio.glb','-o',R+'bote_medio.glb','-si','0.3','-se','0.0008',*f],check=True)
    r=lambda x,n=3:round(float(x),n);Y=np.linspace(-.34,.62,12);Z=np.linspace(-2.7,2.8,112);yM=1.62
    # 0 en la primera fila que toca el fondo no recorta el agua; por encima de la regala, lo mismo que en ella
    json.dump(dict(z0=r(Z[0]),z1=r(Z[-1]),nz=len(Z),y0=r(Y[0]),y1=r(Y[-1]),ny=len(Y),manga=[[r(F.ancho(z,y)) for z in Z] for y in Y],suelo=F.SUELO,banco=F.BANCO,reman=F.REMAN,pasaje=F.PASAJE,tolete=[[r(F.ancho(z+F.TOLETE,F.regala(z+F.TOLETE)-.01)-.004),r(F.regala(z+F.TOLETE)+.030+.066),r(z+F.TOLETE)] for z in F.REMAN],pie=-.70,estiba=F.ESTIBA,gancho=[[0,r(F.BANCO+.16),z] for z in F.GANCHO],remo=REMO,medio=.90,proa=2.6,popa=-2.6,escala=[r(ESC(k)) for k in range(8)]),open(AQUI+'/../../src/logica/bote.json','w'))
