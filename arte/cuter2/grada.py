"""El astillero de calafatear: el casco en la grada, su andamio y las herramientas. GRADA=1 python3 grada.py -> rec/calafate.glb"""
import os;os.environ['GRADA']='1'
from cubierta import *
TI=-2.80      # el suelo, en coordenadas del barco
XB=lambda z,y:media(z,y)
def picadero(P,z):
    r=P.r
    for k,(h,ax) in enumerate(((.24,0),(.22,2))):
        y=TI-.10+(.24*k)+h/2
        if ax==0:
            P(caja((r.uniform(-.04,.04),y,z+r.uniform(-.02,.02)),(1.15,h,.26),rot(0,r.uniform(-.05,.05),0),.018,n=2),'roble','oscura',.12)
        else:P(caja((0,y,z),(.62,h,.30),rot(0,r.uniform(-.06,.06),0),.018,n=2),'roble','roble2',.12)
    for s in(1,-1):P(cose([[(s*.05,TI+.36,z+d),(s*.33,TI+.36,z+d),(s*.33,TI+.395,z+d),(s*.05,TI+.47,z+d)] for d in(-.05,.05)]),'roble','claro',.08)
def puntal(P,z,sg,y=-.55):
    a=A([sg*(XB(z,y)+.02),y,z]);b=A([sg*(XB(z,y)+1.05),TI-.12,z+.10*(1 if z>0 else -1)]);d=nz(b-a)
    P(tubo([a+d*.06,a+d*.10,a+d*1.2,b],[.050,.062,.068,.074],12,(0,0,1)),'roble','costilla',.12);P(caja(a+A([sg*.03,-.02,0]),(.09,.30,.26),rot(0,0,sg*.55),.012),'roble','roble2',.08)
    P(caja(b+A([0,.10,0]),(.40,.07,.34),None,.014),'roble','oscura',.08)
YA=-1.06      # donde se pisa
def andamio(P):
    r=P.r
    for z in(-2.15,0.,2.15):
        xi=XB(z,YA)+.22;xo=xi+1.0
        for x,dx in((xi,-.0),(xo,.10)):
            for dz in(-.32,.32):P(barre([[x+dx,TI-.12,z+dz*1.25],[x+dx*.4,(TI+YA)/2,z+dz],[x,YA-.05,z+dz*.75]],redondo(.075,.075,.010),(1,0,0)),'roble','costilla',.10)
            P(caja((x+dx*.5,TI+.62,z),(.05,.09,.84),None,.010),'roble','roble2',.08)
        for dz in(-.24,.24):P(caja(((xi+xo)/2,YA-.095,z+dz),(1.22,.10,.07),None,.012),'roble','oscura',.08)
        P(barre([[xi,TI+.35,z+.30],[xo,YA-.30,z+.30]],redondo(.05,.08,.010),(0,0,1)),'roble','roble2',.08)
    x0=XB(0,YA)+.17
    for k in range(4):
        w=.245;o=.03*r.uniform(-1,1);P(caja((x0+w/2+k*(w+.012),YA-.022,o*2),(w,.044,5.3+o),rot(0,r.uniform(-.004,.004),0),.008,n=1),'roble',('claro','roble','forro','claro')[k],.10)
        for z in(-2.39,-1.91,0.,1.91,2.39):
            for d in(-.07,.07):clavo(P,(x0+w/2+k*(w+.012)+d,YA,z),(0,1,0),.010,.004)
YM=-.36       # la banqueta donde está todo a mano
def banqueta(P):
    x=XB(0,YM)+.24
    P(caja((x,YM-.02,0),(.34,.042,2.95),None,.008),'roble','claro',.05)
    for z in(-1.25,1.25):
        for dx in(-.11,.11):P(barre([[x+dx*1.25,YA,z],[x+dx,YM-.04,z]],redondo(.05,.05,.008),(0,0,1)),'roble','roble2',.08)
        P(caja((x,YA+.22,z),(.26,.06,.035),None,.008),'roble','roble2',.08)
    P(caja((x,YA+.22,0),(.035,.06,2.46),None,.008),'roble','roble2',.08)
def caldero(P):
    """la brea al fuego: brasero de hierro sobre una losa, trébede y caldero. Origen: el centro del borde del caldero"""
    P(caja((0,-.335,0),(.33,.05,.33),None,.012,eje=0),'ladrillo','teja',.05)
    P(torno(suave([(.10,-.310),(.135,-.300),(.150,-.262),(.156,-.250),(.150,-.246),(.138,-.262),(.10,-.285),(.001,-.29)],2),22),'hierro','negro',.03)
    r=np.random.default_rng(3)
    for i in range(46):a=r.uniform(0,2*PI);q=.115*math.sqrt(r.random());P(torno([(.001,-.018),(.017,-.011),(.020,.003),(.011,.015),(.001,.018)],7).en((q*math.cos(a),-.268+.012*r.random()-(.010 if i%2 else 0),q*math.sin(a)),rot(r.random()*6,r.random()*6,0),(r.uniform(.45,.8) if i%2 else r.uniform(.8,1.25))),'luz' if i%2 else 'liso',('brasa' if i%4==1 else 'rojo') if i%2 else 'negro',.2)
    for k in range(3):
        a=k*2*PI/3+.5;c,s=math.cos(a),math.sin(a);P(tubo(curva([(.165*c,-.310,.165*s),(.150*c,-.22,.150*s),(.128*c,-.175,.128*s),(.09*c,-.165,.09*s)],8),.0075,7),'hierro','hierro')
    P(aro(.125,.007,24,6).en((0,-.170,0)),'hierro','hierro')
    P(torno(suave([(.001,-.160),(.075,-.155),(.115,-.120),(.128,-.06),(.120,-.012),(.132,.0),(.132,.006),(.122,.006),(.112,-.012),(.118,-.06),(.10,-.11),(.001,-.13)],3),30),'hierro','negro',.02)
    P(torno([(.1165,-.052),(.1165,-.050),(.001,-.049)],30),'brea','negro',0)
    w=np.linspace(0,PI,17);P(tubo([(.128*math.cos(q),.0+.13*math.sin(q)*.55,-.10*math.sin(q)-.02) for q in w],.0055,7),'hierro','hierro')
    for k in range(9):   # churretes de brea por fuera
        a=k*.71+.2;l=.03+.05*r.random();P(barre([(.131*math.cos(a),.004,.131*math.sin(a)),(.134*math.cos(a),-.004,.134*math.sin(a)),(.130*math.cos(a),-.02-l*.5,.130*math.sin(a)),(.133*math.cos(a),-.02-l,.133*math.sin(a))],[(.007*math.cos(t),.0035*math.sin(t)) for t in np.arange(8)*2*PI/8],(0,1,0),[.6,1.2,1,.7]),'brea','negro',0)
def cesta(P):
    """la estopa, en su cesta. Origen: el fondo"""
    n=26
    for i in range(n):
        a=i*2*PI/n;P(barre([[q*math.cos(a),h,q*math.sin(a)] for q,h in((.105,.0),(.125,.05),(.140,.11),(.145,.155))],redondo(.012,.006,.002),(0,1,0)),'cabo','cabo2',.12)
    P(torno([(.112,-.002),(.115,.008),(.001,.010)],n),'cabo','cabo2')
    for k in range(9):
        h=.012+k*.0165;q=np.interp(h,[0,.05,.11,.155],[.105,.125,.140,.145]);t=np.linspace(0,2*PI,n*2+1)[:-1];P(cose([[( (q+.0065*(1 if (i+k)%2 else -1)*(1 if i%2==0 else 1)+.0045*math.cos(b))*math.cos(t[i]),h+.0075*math.sin(b),(q+.0065*(1 if (i//2+k)%2 else -1)+.0045*math.cos(b))*math.sin(t[i])) for b in np.arange(6)*2*PI/6] for i in range(len(t))],True),'cabo','cabo',.10)
    P(aro(.146,.010,30,8).en((0,.158,0)),'cabo','cabo2',soga=.010)
    r=np.random.default_rng(8)
    for k in range(7):
        q=[];a0=r.uniform(0,6);R=r.uniform(.045,.095);cx,cz=r.uniform(-.035,.035,2);y0=.115+.012*k
        for i in range(40):t=a0+i*.33;q.append((cx+R*math.cos(t)*(1+.2*math.sin(i*.7+k)),y0+.010*math.sin(i*.9+k)+.0004*i,cz+R*math.sin(t)*(1+.2*math.cos(i*.5))))
        P(tubo(q,.0125+.002*np.sin(np.arange(40)*1.3+k),7),'cabo','cabo',.10,soga=.0125)
def hierro(P):
    """hierro de calafate. Origen: el filo; +y hacia fuera"""
    S=[];W=[.054,.054,.050,.040,.028,.021,.020];T=[.0032,.0045,.0075,.0115,.016,.020,.020]
    for y,w,t in zip([0,.004,.03,.06,.085,.105,.150],W,T):S.append([(a,y,b) for a,b in redondo(w,t,min(w,t)*.32,1)])
    P(cose(S),'hierro','hierro2',.03);P(torno(suave([(.0145,.146),(.0175,.152),(.0185,.160),(.0150,.167),(.001,.169)],2),14),'hierro','hierro2',.03)
def mazo(P):
    """mazo de calafate, con sus ranuras y sus cinchos. Origen: la cara que pega; +y, hacia atrás"""
    pf=suave([(.029,.0),(.0315,.004),(.0315,.045),(.034,.085),(.038,.135),(.040,.165),(.038,.195),(.034,.245),(.0315,.285),(.0315,.326),(.029,.330)],2);P(torno(pf,20),'roble','oscura',.03)
    for y0 in(.012,.300):P(anillo([(.0305,y0-.010),(.0345,y0-.010),(.0345,y0+.012),(.0305,y0+.012)],24),'hierro','hierro')
    RA=[(.0,.029),(.004,.0315),(.045,.0315),(.085,.034),(.135,.038),(.165,.040),(.195,.038),(.245,.034),(.285,.0315),(.33,.029)]
    for s in(1,-1):
        for y0 in(.085,.245):P(barre([[s*(float(np.interp(y,[q[0] for q in RA],[q[1] for q in RA]))-.0017),y,0] for y in np.linspace(y0-.036,y0+.036,7)],redondo(.004,.0052,.0012),(0,0,1)),'liso','negro',0)
    P(barre([[0,.165,.045],[0,.165,.02],[0,.165,-.05],[0,.165,-.20],[0,.165,-.33],[0,.165,-.385]],redondo(.026,.034,.011,2),(0,1,0),[.8,.95,.95,.85,1.,.9]),'roble','claro',.03)
def escopero(P):
    """escopero: la brocha de lana de la brea. Origen: el centro de la lana"""
    r=np.random.default_rng(4)
    P(torno(suave([(.001,-.062),(.030,-.055),(.044,-.030),(.046,.0),(.040,.030),(.022,.050),(.016,.055)],2),16),'lana','negro',.05)
    for i in range(110):
        a=r.uniform(0,2*PI);y=r.uniform(-.055,.040);q=.046*math.sqrt(max(.05,1-(y/.064)**2));d=nz(A([math.cos(a),-.5+.3*r.random(),math.sin(a)]));p=A([q*math.cos(a)*.86,y,q*math.sin(a)*.86]);L=r.uniform(.018,.036)
        P(tubo([p,p+d*L*.55+A([0,-L*.15,0]),p+d*L*.8+A([0,-L*.55,0])],[.0050,.0042,.0016],5),'lana','negro',.10)
    for y in(.040,.047,.054):P(aro(.020,.0035,16,6).en((0,y,0)),'cabo','alq',soga=.0035)
    P(tubo([(0,.03,0),(0,.10,0),(0,.45,0),(0,.80,0),(0,.82,0)],[.012,.013,.0145,.015,.010],10,(1,0,0)),'roble','claro',.03)
def todo():
    P=Barco(77);casco(P)
    with P.grupo('casco'):
        for z in(-6.6,-5.,-3.4,-1.7,0.,1.7,3.4,4.9):picadero(P,z)
        for z in(-6.2,-4.2,3.3,5.2):puntal(P,z,1)
        for z in(-6.0,-3.8,-1.4,1.2,3.3,5.2):puntal(P,z,-1)
        andamio(P);banqueta(P)
    for g,f in(('caldero',caldero),('cesta',cesta),('hierro_c',hierro),('mazo',mazo),('escopero',escopero)):
        with P.grupo(g):f(P)
    return P
if __name__=='__main__':
    P=todo();import collections;c=collections.Counter()
    for p in P.p:c[p[0]]+=len(p[3])
    print(c);saca_barco(P,'calafate_b.glb',{},1.6,('caldero','cesta','hierro_c','mazo','escopero'),28)
    import subprocess;subprocess.run(['gltfpack','-i','calafate_b.glb','-o','../../rec/calafate.glb','-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'],check=True)
    print('medidas',dict(S0=float(S0),S1=float(S1),YA=YA,YM=YM,xm=XB(0,YM)+.24,TI=TI))
