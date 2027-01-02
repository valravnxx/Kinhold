"""El cañón que se carga a mano y todo lo que hace falta. Con los materiales del barco; sale a rec/canones.glb. python3 canones.py, desde esta carpeta.
Cañón: el tubo y la cureña, aparte, para apuntarlo; origen de los dos en cubierta, bajo los muñones (a 0,48 de alto y -0,02); la boca mira a +z. Astas: la punta en el origen y el palo hacia -z. Lo demás, origen abajo en el centro."""
import sys,subprocess;sys.path.insert(0,'../cuter2')
from cubierta import *
AN=.047                                  # radio del ánima: bala de seis libras
def canon_tubo(P):
    Rb=rot(PI/2);pf=[(.006,-.640),(.034,-.630),(.045,-.605),(.034,-.575),(.028,-.555),(.060,-.535),(.112,-.520),(.128,-.500),(.128,-.470),(.119,-.460),(.116,-.24),(.127,-.235),(.127,-.205),(.112,-.200),(.106,.0),(.103,.10),(.112,.105),(.112,.130),(.098,.135),(.082,.54),(.090,.55),(.090,.565),(.084,.575),(.098,.635),(.104,.675),(.096,.698),(.082,.705),(AN+.004,.705),(AN,.700),(AN,.40),(AN,-.05),(AN,-.40),(.030,-.418),(.001,-.420)]
    P(torno(pf,36).en((0,.50,0),Rb),'hierro','negro',.02);P(tubo([(-.215,.48,-.02),(-.205,.48,-.02),(.205,.48,-.02),(.215,.48,-.02)],[.028,.036,.036,.028],18),'hierro','negro')
    P(caja((0,.622,-.42),(.034,.014,.055),b=.005),'bronce','bronce');P(torno([(.0085,-.002),(.0085,.0025),(.001,.003)],12).en((0,.629,-.42)),'liso','negro',0)
    for s in(-1,1):   # delfines: por donde se ata para izarlo
        P(tubo(curva([(s*.040,.598,.045),(s*.044,.640,.030),(s*.044,.650,-.02),(s*.044,.640,-.075),(s*.040,.606,-.09)],16),.011,9),'hierro','negro')
def canon_cure(P):
    for s in(-1,1):
        L=[(-.46,.02),(-.46,.17),(-.30,.17),(-.30,.25),(-.15,.25),(-.15,.36),(.02,.36),(.08,.46),(.20,.46),(.26,.40),(.27,.08),(.22,.08),(.18,.14),(.10,.14),(.06,.05),(-.26,.05),(-.30,.10),(-.40,.10),(-.42,.02)];L=L[::-1]
        P(cose([[(s*.150+d,b,a) for a,b in L] for d in(-.036,-.030,.030,.036)]),'pintada','rojo',.03)
        P(tubo(curva([(s*.150,.468,.055),(s*.150,.510,.030),(s*.150,.522,-.02),(s*.150,.510,-.07),(s*.150,.40,-.10)],16),[.010]*16,8),'hierro','hierro');P(caja((s*.150,.522,-.02),(.076,.012,.11),b=.005),'hierro','hierro')
        for zz,r in((.17,.105),(-.36,.090)):
            P(torno([(r*.35,-.040),(r*.90,-.036),(r,-.028),(r,.028),(r*.90,.036),(r*.35,.040)],30).en((s*.235,r,zz),rot(0,0,PI/2)),'roble','oscura');P(aro(r*.985,.008,32,7).en((s*.235,r,zz),rot(0,0,PI/2),(1,1,1)),'hierro','hierro')
            P(torno([(.030,.0),(.030,.055),(.016,.062)],14).en((s*.235,r,zz),rot(0,0,-s*PI/2)),'roble','oscura');P(caja((s*.284,r,zz),(.010,.10,.012),b=.003),'hierro','hierro')
        for zz,yy in((-.38,.135),(-.22,.21),(-.2,.10),(.12,.25),(.20,.40)):clavo(P,(s*.186,yy,zz),(s,0,0),.014,.008)
        P(aro(.030,.007,18,7).en((s*.192,.30,.16),rot(0,0,PI/2)),'hierro','hierro');P(aro(.028,.007,18,7).en((s*.192,.14,-.40),rot(0,0,PI/2)),'hierro','hierro')
    for zz,r in((.17,.105),(-.36,.090)):P(caja((0,r,zz),(.42,.075,.095),b=.010),'roble','oscura')
    P(caja((0,.225,.10),(.27,.10,.06),b=.008),'roble','rojo' if 'rojo' in K else 'oscura');P(caja((0,.30,-.38),(.13,.055,.26),rot(.10),.010),'roble','claro');P(torno([(.012,-.06),(.018,.0),(.018,.03)],12).en((0,.31,-.53),rot(PI/2)),'roble','claro')
    P(aro(.030,.008,18,7).en((0,.17,-.475),rot(.2)),'hierro','hierro')
def canon_lejos(P):   # el mismo cañón con lo justo, para los barcos que se ven de lejos y para el móvil
    P(torno([(.02,-.64),(.05,-.60),(.128,-.50),(.118,-.24),(.104,.10),(.082,.54),(.100,.65),(.084,.705),(.047,.700),(.040,.55),(.001,.54)],12).en((0,.50,0),rot(PI/2)),'hierro','negro',.02)
    for s in(-1,1):
        L=[(-.46,.05),(-.46,.17),(-.15,.30),(.02,.36),(.10,.46),(.26,.40),(.27,.08)][::-1];P(cose([[(s*.150+d,b,a) for a,b in L] for d in(-.036,.036)]),'pintada','rojo',.03)
        for zz,r in((.17,.105),(-.36,.090)):P(torno([(.001,-.036),(r,-.036),(r,.036),(.001,.036)],12).en((s*.235,r,zz),rot(0,0,PI/2)),'roble','oscura')
    for zz,r in((.17,.105),(-.36,.090)):P(caja((0,r,zz),(.42,.075,.095)),'roble','oscura')
def asta(P,L,r=.0165,z0=0.):P(tubo([(0,0,-z0),(0,0,-z0-.02),(0,0,-L*.5),(0,0,-L+.03),(0,0,-L)],[r*.98,r,r,r*.96,r*.6],14,(1,0,0)),'roble','claro',.05)
def lanada(P):
    asta(P,1.52,z0=.06);P(torno(suave([(.012,-.235),(.034,-.225),(.040,-.18),(.041,-.10),(.040,-.04),(.030,-.008),(.004,0)],3),22).en((0,0,0),rot(PI/2)),'lana','#cfc3a4',.03)
    r=np.random.default_rng(4)
    for i in range(150):   # mechones de piel de cordero
        t=r.uniform(0,2*PI);z=-r.uniform(.012,.222);k=.0385 if z<-.03 else .026;d=A([math.cos(t),math.sin(t),0]);e=nz(d*.5+A([r.uniform(-.6,.6),r.uniform(-.6,.6),r.uniform(-1,.3)]));p=d*k+A([0,0,z]);P(tubo([p-d*.006,p+e*.008,p+e*.017+A([0,0,-.004])],[.0065,.006,.0022],6,(.3,.8,.5)),'lana','#d8cdb0',.10)
    P(aro(.0185,.004,16,6).en((0,0,-.245),rot(PI/2)),'cabo','cabo2')
def atacador(P):
    asta(P,1.52,z0=.05);P(torno(suave([(.001,0),(.036,.0),(.0415,.006),(.0415,.050),(.034,.066),(.024,.095),(.018,.12)],2),24).en((0,0,0),rot(-PI/2)),'roble','roble2');P(aro(.0412,.0028,28,6).en((0,0,-.028),rot(PI/2)),'cobre','cobre')
    for k in range(4):P(aro(.0168,.0022,16,5).en((0,0,-.30-.105*k),rot(PI/2)),'pintada','rojo',.02)   # marcas: cuánto entra
def sacatrapos(P):
    asta(P,1.52,z0=.13);P(torno([(.0175,-.19),(.022,-.185),(.022,-.115),(.013,-.105)],16).en((0,0,0),rot(PI/2)),'hierro','hierro')
    for f in(0,PI):
        q=[((.008+.020*min(1,t*1.8)*(1-.18*t))*math.cos(f+t*9.5),(.008+.020*min(1,t*1.8)*(1-.18*t))*math.sin(f+t*9.5),-.115+.115*t) for t in np.linspace(0,1,40)];P(tubo(q,[.0055]*34+list(np.linspace(.0052,.0012,6)),7,(.2,.3,.9)),'hierro','hierro',.02)
def botafuego(P):
    asta(P,.62,.0125,.02);P(tubo(curva([(0,0,-.03),(.016,.010,.02),(.020,.016,.055),(.008,.022,.082)],14),[.0085]*10+[.007,.006,.005,.004],8),'hierro','hierro')
    q=[((.0165+.0002*k)*math.cos(k*.62),(.0165+.0002*k)*math.sin(k*.62),-.05-.0034*k) for k in range(60)];P(tubo(q,.0044,7,(.2,.3,.9)),'cabo','cabo2',soga=.0044);P(tubo(curva([(.012,.012,-.045),(.022,.020,.01),(.020,.030,.06),(.010,.034,.098)],14),.0046,7),'cabo','cabo',soga=.0046)
def cuerno(P):
    q=curva([(0,.0,0),(.004,.012,.045),(.004,.034,.10),(.0,.070,.150),(-.004,.112,.182)],22);P(tubo(q,suave([(.031,0),(.030,1),(.025,2),(.017,3),(.0085,4)],1)[:,0].repeat(5)[:22] if False else np.interp(np.linspace(0,1,22),[0,.25,.5,.75,1],[.031,.029,.023,.015,.0075]),16),'liso','#8d7a58',.04)
    P(torno([(.001,-.006),(.031,-.005),(.0325,.0),(.0325,.010),(.030,.012)],18).en((0,0,0),rot(PI/2)),'roble','roble2');P(tubo([q[-1],q[-1]+A([-.001,.012,.006]),q[-1]+A([-.002,.022,.011])],[.0082,.0065,.004],9),'bronce','bronce')
def saquito(P):
    """cartucho de una libra: franela cosida, con su atadura"""
    pf=suave([(.004,0),(.028,.002),(.0395,.012),(.0425,.040),(.0415,.068),(.033,.084),(.016,.092),(.0135,.096),(.019,.106),(.024,.114),(.016,.113),(.002,.104)],3);m=len(pf);n=40
    def fila(k,a):q,y=pf[k];s=1 if y>.080 else 0;g=1+.020*math.sin(3*a+y*60)+.014*math.sin(7*a-y*90)+(.10*math.sin(9*a) if y>.074 else 0)*min(1,(y-.074)/.02 if y>.074 else 0);return(q*g*math.cos(a),y,q*g*math.sin(a))
    P(cose([[fila(k,a) for a in -np.arange(n)*2*PI/n] for k in range(m)]),'lana','#d9cfb6',.05,.7)
    for h in(.0945,.0985):P(aro(.0155,.0022,20,6).en((0,h,0),rot(.06,0,.05)),'cabo','cabo2')
    P(tubo(curva([(.0425,.012,.004),(.0437,.030,.0045),(.0436,.055,.004),(.036,.080,.003)],12),.0013,5),'cabo','cabo2')
def bala_(P,r=.0445):P(torno([(r*math.sin(t),r-r*math.cos(t)) for t in np.linspace(.03,PI-.03,20)],28),'liso','alq',.05)
def taco(P):
    """taco de filástica: cabo viejo deshecho y vuelto a liar"""
    P(torno(suave([(.002,.004),(.030,.002),(.041,.012),(.043,.028),(.039,.044),(.026,.052),(.002,.050)],3),22),'cabo','#8f7148',.04);r=np.random.default_rng(9)
    for i in range(16):
        q=[];t0=r.uniform(0,6.28);w=r.uniform(-1,1);h0=r.uniform(.012,.042)
        for t in np.linspace(0,r.uniform(2.,5.),20):y=np.clip(h0+.010*w*math.sin(t*1.3+i),.004,.050);k=.0425*(1-((y-.028)/.034)**4)+.0015;q.append((k*math.cos(t0+t),y,k*math.sin(t0+t)))
        P(tubo(q,.0034,6),'cabo','#a5855a' if i%2 else '#7f6440',.08,soga=.0034)
    for i in range(7):
        t0=r.uniform(0,6.28);P(tubo([(.036*math.cos(t0+t)*(1-t*.12),.050+.003*math.sin(t*2+i),.036*math.sin(t0+t)*(1-t*.12)) for t in np.linspace(0,4.5,18)],.0032,6),'cabo','#9a7b50',.08,soga=.0032)
CW,CH,CD=.36,.17,.25
def caja_(P):
    """caja de cartuchos: de roble, con esquinas de cobre (nada de hierro: no da chispa) y asas de cabo. Dentro caben ocho"""
    w,h,d=CW,CH,CD
    for s in(-1,1):P(caja((0,h/2,s*(d/2-.007)),(w,h,.014),b=.003,eje=0),'roble','claro',.05);P(caja((s*(w/2-.007),h/2,0),(.014,h,d-.029),b=.003,eje=2),'roble','claro',.05)
    P(caja((0,.008,0),(w-.029,.014,d-.029),b=.002),'roble','roble')
    for i in(-1,0,1):P(caja((i*.083,.070,0),(.006,.108,d-.030),b=.0015),'roble','roble2')
    P(caja((0,.069,0),(w-.030,.106,.006),b=.0015),'roble','roble2')
    for sx in(-1,1):
        for sz in(-1,1):
            for y in(.022,h-.024):P(caja((sx*(w/2-.020),y,sz*(d/2+.0008)),(.044,.034,.0035),b=.001),'cobre','cobre');P(caja((sx*(w/2+.0008),y,sz*(d/2-.020)),(.0035,.034,.044),b=.001),'cobre','cobre')
        soga(P,[(sx*(w/2-.002),h*.70,-.052),(sx*(w/2+.020),h*.66,-.046),(sx*(w/2+.034),h*.52,-.022),(sx*(w/2+.036),h*.50,0),(sx*(w/2+.034),h*.52,.022),(sx*(w/2+.020),h*.66,.046),(sx*(w/2-.002),h*.70,.052)],.0085)
def tapa(P):
    w,d=CW+.012,CD+.012
    P(caja((0,.008,0),(w,.016,d),b=.004),'roble','claro',.04)
    for s in(-1,1):P(caja((0,-.013,s*(d/2-.0035)),(w,.030,.007),b=.002),'roble','roble');P(caja((s*(w/2-.0035),-.013,0),(.007,.030,d-.0145),b=.002),'roble','roble')
    P(caja((0,.021,0),(.13,.012,.026),b=.004),'roble','roble2')
def chillera(P):
    P(caja((0,.045,0),(.20,.09,.82),b=.012),'roble','regala')
    for i in range(6):P(aro(.040,.006,22,7).en((0,.090,-.315+.126*i)),'hierro','hierro')
def cesto(P):
    n=26
    for k in range(9):
        r=.128+.004*k;q=[((r+.007*(-1)**(i+k))*math.cos(i*2*PI/n),.012+.0185*k,(r+.007*(-1)**(i+k))*math.sin(i*2*PI/n)) for i in range(n+1)];P(cose([[(p[0]*(1+c*.010/r),p[1]+s_*.0105,p[2]*(1+c*.010/r)) for c,s_ in((1,0),(.5,.87),(-.5,.87),(-1,0),(-.5,-.87),(.5,-.87))] for p in q[:-1]],True),'cabo','#a88a58',.10)
    for i in range(n):a=i*2*PI/n;P(tubo([(.126*math.cos(a),.004,.126*math.sin(a)),(.145*math.cos(a),.09,.145*math.sin(a)),(.162*math.cos(a),.176,.162*math.sin(a))],.0052,6),'cabo','#8f7244',.08)
    P(aro(.163,.012,36,8).en((0,.178,0)),'cabo','#a88a58');P(torno([(.126,.002),(.128,.012),(.001,.013)],26),'cabo','#8f7244')
def ganchos(P):
    """tres pares de ganchos en la amurada: el asta corre por z; origen en el centro, la amurada queda hacia +x"""
    for k in range(3):
        y=.17*k
        for z in(-.48,.48):P(caja((.045,y-.004,z),(.018,.075,.034),b=.004),'roble','roble2');P(tubo(curva([(.040,y-.020,z),(.004,y-.026,z),(-.024,y-.018,z),(-.028,y+.012,z)],14),[.0075]*11+[.007,.006,.004],8,(0,0,1)),'hierro','hierro')
def arcon(P):
    """arcón de la pólvora: forrado de cobre por dentro, abierto, con los saquitos en filas (los pone el juego)"""
    w,h,d=.40,.36,.78
    for s in(-1,1):
        for k in range(2):P(caja((s*(w/2-.011),h*(k+.5)/2+.03,0),(.022,h/2-.003,d),b=.004,eje=2),'roble','roble2',.08);P(caja((0,h*(k+.5)/2+.03,s*(d/2-.011)),(w-.045,h/2-.003,.022),b=.004,eje=0),'roble','roble2',.08)
        P(caja((s*(w/2-.0245),h/2+.03,0),(.004,h-.012,d-.05),b=.001),'cobre','cobre',.03);P(caja((0,h/2+.03,s*(d/2-.0245)),(w-.054,h-.012,.004),b=.001),'cobre','cobre',.03)
        P(caja((0,.018,s*(d/2-.09)),(w+.02,.036,.05),b=.006),'roble','oscura')
    P(caja((0,.045,0),(w-.05,.024,d-.05),b=.003),'roble','roble');P(caja((0,.0595,0),(w-.052,.004,d-.052),b=.001),'cobre','cobre',.03)
    P(caja((w/2+.012,h+.03+.20,0),(.024,.40,d+.02),rot(0,0,-.10),.006,2),'roble','roble2',.05)   # la tapa, abierta contra el costado
    for z in(-.26,.26):P(caja((w/2+.004,h+.035,z),(.032,.07,.04),b=.004),'cobre','cobre')
def balsa(P):
    """blanco de tiro: cuatro barriles bajo unas tablas y un palo con su lona"""
    for sx in(-1,1):
        for z in(-1.5,0,1.5):barril(P,sx*.62,-.05,z-.36,.30,.72,rot(PI/2),col='roble')
    for k in range(9):P(caja((0,.33,-1.9+.475*k),(2.05,.045,.20),rot(0,.02*(-1)**k,0),.006),'roble','claro',.14)
    for sx in(-1,1):P(caja((sx*.62,.375,0),(.10,.06,4.1),b=.01),'roble','oscura')
    P(tubo([(0,.30,0),(0,1.8,0),(0,3.3,0)],[.055,.048,.036],12),'roble','claro')
    for z in(-1.,1.):P(tubo([(0,2.0,0),(0,.36,z*1.6)],.012,6),'cabo','cabo',soga=.012)
    P(barre([(0,3.05,z) for z in np.linspace(-1.1,1.1,9)],redondo(.05,.05,.012)),'roble','claro')
    G=[[(.10*math.sin(PI*(i/12))*math.sin(PI*j/8)+.03,3.02-1.55*j/8,-1.02+2.04*i/12) for i in range(13)] for j in range(9)];P(lamina(G,.006),'lona','#d8ccb0',.03);c=[(.135,2.25+.36*math.sin(t),.36*math.cos(t)) for t in np.linspace(0,2*PI,33)[:-1]]
    P(cose([[(.135+.012*math.cos(b),2.25+(.36+.05*math.sin(b))*math.sin(t),(.36+.05*math.sin(b))*math.cos(t)) for b in np.linspace(0,2*PI,7)[:-1]] for t in np.linspace(0,2*PI,37)[:-1]],True),'pintada','rojo',.02)
def moton_(P):motonera(P,A([0,0,0]),A([0,0,1.]),.72)
def argollas(P):
    """en la amurada, a cada lado de la porta: argolla del braguero (abajo) y del aparejo. Origen: x a lo largo, z hacia fuera"""
    for s in(-1,1):
        for y,x,r in((.33,.41,.034),(.40,.37,.026)):P(aro(r,.0085,20,8).en((s*x,y,-.030),rot(.35)),'hierro','hierro');P(torno([(.030,0),(.030,.007),(.012,.010),(.010,.034)],14).en((s*x,y+r*.55,.0),rot(-PI/2)),'hierro','hierro')
TODO=dict(canon_tubo=canon_tubo,canon_cure=canon_cure,canon_lejos=canon_lejos,lanada=lanada,atacador=atacador,sacatrapos=sacatrapos,botafuego=botafuego,cuerno=cuerno,saquito=saquito,bala=bala_,taco=taco,caja_polvora=caja_,tapa=tapa,chillera=chillera,cesto=cesto,ganchos=ganchos,arcon=arcon,balsa=balsa,moton_=moton_,argollas=argollas,cubo=lambda P:cubo(P,0,0,0,k=1.05))
if __name__=='__main__':
    P=Barco(1713);O={k:(8.*i,0,0) for i,k in enumerate(TODO)}
    for k,f in TODO.items():
        with P.grupo(k),P.en(O[k]):f(P)
    print('abiertas',P.malas);saca_barco(P,'/tmp/canones.glb',O,.5,(),26)
    subprocess.run([sys.argv[1] if len(sys.argv)>1 else 'gltfpack','-i','/tmp/canones.glb','-o','../../rec/canones.glb','-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'],check=True)
