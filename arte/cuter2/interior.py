"""Bajo cubierta: bodega, fogón, coyes y cámara. Los bultos grandes no se salen de las cajas de choque de src/logica/barco.js."""
from cubierta import *
ya=float(yc(0,-2.15))
def escala(P):
    N=9
    for i in range(1,N):
        y=ya-(ya-YS)*i/N;z=-2.15+.12+1.86*(i-.5)/(N-1);P(caja((0,y-.02,z),(.92,.045,.25),b=.012,n=2),'roble','claro',.06);P(caja((0,y+.0035,z-.095),(.80,.006,.030),b=.002),'hierro','hierro2') if False else None
    a=A([0,ya-.10,-2.13]);b=A([0,YS+.03,-.20])
    for s in(1,-1):P(barre([a+[s*.485,0,0],(a+b)/2+[s*.485,0,0],b+[s*.485,0,0]],redondo(.056,.27,.012),(1,0,0)),'roble','roble2',.03)
    for s in(1,-1):
        for i in range(1,N):y=ya-(ya-YS)*i/N;z=-2.15+.12+1.86*(i-.5)/(N-1);clavo(P,(s*.514,y-.02,z),(s,0,0),.012,.006)
def solado(P):
    r=np.random.default_rng(4);w=.205
    for c in np.arange(-12,13)*w:
        zs=np.linspace(-7.3,6.6,300);ok=A([piso(z)>abs(c)+.02 for z in zs])
        if ok.sum()<15:continue
        z0,z1=zs[ok][0],zs[ok][-1];x=[z0]
        while z1-x[-1]>4.2:x.append(x[-1]+r.uniform(2.,3.6))
        x.append(z1)
        for a,b in zip(x[:-1],x[1:]):
            R=[];h=w/2-.003
            for z in np.linspace(a+.003,b-.003,max(2,int((b-a)/.9)+1)):lim=piso(z)+.10;l=np.clip(c-h,-lim,lim-.02);q=np.clip(c+h,-lim+.02,lim);R.append([(l,YS-.05,z),(l,YS-.006,z),(l+.006,YS,z),(q-.006,YS,z),(q,YS-.006,z),(q,YS-.05,z)])
            P(cose(R),'roble','forro',.13)
            for z in(a+.06,b-.06):
                for d in(-.05,.05):
                    if abs(c+d)<piso(z):P(torno([(.009,-.002),(.009,.001),(.004,.0014)],6).en((c+d,YS,z)),'hierro','hierro')
    zz=np.linspace(-7.3,6.6,30);G=[[(-(piso(z)+.09),YS-.03,z),(0,YS-.03,z),(piso(z)+.09,YS-.03,z)] for z in zz];P(lamina(A(G),.01),'brea','brea',0)
def mamparo(P,zb,puerta=None,alto=None,col='roble'):
    top=lambda x:alto if alto else float(yc(x,zb))-.19
    w=media(zb,.8)-.19;an=.165
    for x in np.arange(-w+an/2,w,an):
        if puerta and puerta[0]-.02<x<puerta[1]+.02:y0=1.27
        else:
            y0=YS
            while media(zb,y0)-.20<abs(x)+.05 and y0<1.2:y0+=.03
        if top(x)-y0>.05:P(caja((x,(y0+top(x))/2,zb),(an-.004,top(x)-y0,.045),b=.009),'roble',col,.11)
    for y in(-.30,1.0):   # travesaños
        ww=media(zb,y)-.21
        for a,b in ([(-ww,puerta[0]-.08),(puerta[1]+.08,ww)] if puerta else [(-ww,ww)]):
            if alto and y>alto:continue
            if b-a>.1:
                for s in(1,-1):P(caja(((a+b)/2,y,zb+s*.036),(b-a,.10,.030),b=.008),'roble','roble2',.04)
    if puerta:
        a,b=puerta
        for x in(a-.03,b+.03):P(caja((x,(YS+1.29)/2,zb),(.095,1.29-YS,.12),b=.014),'roble','oscura')
        P(caja(((a+b)/2,1.27,zb),(b-a+.17,.10,.13),b=.014),'roble','oscura')
def cofre(P,x,y,z,t,ry=0.,col='roble2',arco=.10,cinchos='hierro'):
    a,h,b=t
    with P.en((x,y,z),ry=ry):
        n=max(2,int(h/.15))
        for i in range(n):
            hh=h/n;yy=hh*(i+.5)
            for s in(1,-1):P(caja((0,yy,s*(b/2-.012)),(a,hh-.003,.024),b=.005),'roble',col,.10);P(caja((s*(a/2-.012),yy,0),(.024,hh-.003,b-.05),b=.005),'roble',col,.10)
        P(caja((0,.02,0),(a-.03,.03,b-.03)),'roble',col)
        if arco:
            t_=np.linspace(0,PI,11)
            for i in range(10):
                q=(t_[i]+t_[i+1])/2;l=PI*b/2/10*(1.0);e=arco/(b/2);c=A([0,h+.012+math.sin(q)*arco,-math.cos(q)*(b/2-.004)]);d=nz(A([0,math.cos(q)*arco,math.sin(q)*b/2]));L=math.hypot(math.cos(q)*arco,math.sin(q)*b/2)*PI/10;R=np.stack([[1.,0,0],np.cross(d,[1.,0,0]),d],1);P(caja(c,(a+.02,.022,L+.002),R,.004),'roble',col,.10)
            for s in(1,-1):P(cose([[(s*(a/2-.012)+d,h+math.sin(q)*(arco-.008),-math.cos(q)*(b/2-.014)) for q in t_] for d in(-.010,.010)]),'roble',col)
        else:
            for k in range(3):P(caja((0,h+.013,(k-1)*b/3),(a+.02,.026,b/3-.003),b=.006),'roble',col,.10)
        for u in(-.32,.32):
            pts=[(u*a,.03,-b/2-.004),(u*a,h,-b/2-.004)]+([(u*a,h+.026+math.sin(q)*arco,-math.cos(q)*(b/2+.004)) for q in np.linspace(.12,PI-.12,11)] if arco else [(u*a,h+.030,-b/2+.01),(u*a,h+.030,b/2-.01)])+[(u*a,h,b/2+.004),(u*a,.03,b/2+.004)]
            P(barre(pts,redondo(.045,.006,.002),(1,0,0)),cinchos,cinchos)
        for s in(1,-1):P(tubo(curva([(s*(a/2+.012),h*.62,-.07),(s*(a/2+.030),h*.52,-.05),(s*(a/2+.034),h*.50,0),(s*(a/2+.030),h*.52,.05),(s*(a/2+.012),h*.62,.07)],12),.008,8,(1,0,0)),cinchos,cinchos)
        P(caja((0,h-.03,b/2+.006),(.075,.10,.012),b=.005),cinchos,cinchos)
def cajon(P,x,y,z,t,ry=0.,col='forro',marca=None):
    a,h,b=t
    with P.en((x,y,z),ry=ry):
        n=max(3,round(h/.14));hh=h/n
        for i in range(n):
            for s in(1,-1):P(caja((0,hh*(i+.5),s*(b/2-.011)),(a,hh-.005,.022),b=.004),'roble',col,.12);P(caja((s*(a/2-.011),hh*(i+.5),0),(.022,hh-.005,b-.046),b=.004),'roble',col,.12)
        m=max(3,round(b/.14))
        for k in range(m):P(caja((0,h-.010,-b/2+(k+.5)*b/m),(a,.020,b/m-.005),b=.004),'roble',col,.12)
        P(caja((0,h*.5,0),(a-.05,h-.05,b-.05)),'brea','brea',0)
        for sx in(1,-1):
            for sz in(1,-1):
                P(caja((sx*(a/2-.035),h/2,sz*(b/2+.010)),(.070,h,.020),b=.005),'roble','roble2',.06)
                for yy in(.07,h-.07):clavo(P,(sx*(a/2-.035),yy,sz*(b/2+.020)),(0,0,sz),.009,.004)
        for s in(1,-1):
            q=math.atan2(h-.06,a-.16);P(caja((0,h/2,s*(b/2+.009)),(math.hypot(h-.10,a-.18),.065,.018),rot(0,0,q*s),.005),'roble','roble2',.06)
def saco(P,x,y,z,s,ry,tumbado=0.):
    n=22;pf=suave([(.02,.0),(.15,.004),(.215,.03),(.245,.10),(.250,.19),(.225,.30),(.155,.385),(.062,.425),(.046,.44),(.075,.475),(.090,.505),(.060,.508),(.010,.49)],3);t=np.arange(n)*2*PI/n;o=[]
    for i,(r,h) in enumerate(pf):
        ar=1+.05*np.sin(3*t+h*9+ry)+.10*np.sin(9*t+ry)*np.exp(-((h-.43)/.07)**2);o.append(np.stack([r*ar*np.cos(-t),np.full(n,h),r*ar*np.sin(-t)*.86],1))
    R=rot(tumbado,ry,.05);P(Malla(*(lambda m:(m.V*s,m.F,m.U))(cose(o))).en((x,y,z),R),'lona','lona',.05)
    P(aro(.050,.0085,18,6).en(A([0,.438,0])*s@R.T+A([x,y,z]),R),'cabo','cabo2',soga=.0085)
def fogon(P):
    """fogón de ladrillo con su caldero: el tiro sube por el tubo hasta la chimenea de cubierta"""
    x,z=-1.50,3.32;y=YS
    with P.en((x,y,z)):
        P(caja((0,.05,0),(1.16,.10,1.02),b=.02),'roble','oscura');P(caja((0,.115,0),(1.12,.04,.98),b=.01),'hierro','plomo')
        # cuerpo: base, dos muros y espalda; la boca mira a crujía (+x)
        P(caja((0,.26,0),(1.04,.25,.90),b=.012,eje=0),'ladrillo','teja',.0,)
        for s in(1,-1):P(caja((0,.62,s*.375),(1.04,.47,.15),b=.012,eje=0),'ladrillo','teja',.0)
        P(caja((-.45,.62,0),(.14,.47,.62),b=.008,eje=2),'ladrillo','teja',.0);P(caja((0,.885,0),(1.10,.06,.96),b=.012,eje=0),'hierro','negro')
        # brasas y leña
        r=np.random.default_rng(5)
        for i in range(26):P(torno([(.001,-.02),(.022,-.012),(.026,.004),(.014,.020),(.001,.024)],7).en((r.uniform(-.25,.34),.392+.012*r.random(),r.uniform(-.24,.24)),rot(r.random()*6,r.random()*6,0),r.uniform(.8,1.5)),'luz' if i%3 else 'liso','rojo' if i%3 else 'negro',.2)
        for a,b,g in(((-.28,.42,-.18),(.30,.44,.12),.034),((-.25,.43,.16),(.28,.47,-.10),.030),((-.1,.50,-.2),(.1,.49,.2),.028)):P(tubo([a,(A(a)+b)/2+A([0,.012,.01]),b],[g,g*1.1,g*.9],9),'roble','oscura')
        for k in range(5):h=.10+.05*r.random();p=(r.uniform(-.14,.18),.47,r.uniform(-.13,.13));P(torno(suave([(.001,0),(.026,.02),(.022,h*.5),(.001,h)]),8).en(p),'luz','cera',.1)
        for s in(1,-1):P(tubo([(.50,.62,-.30*s),(.50,.62,.0)],.009,7),'hierro','hierro')
        for k in range(7):P(tubo([(-.35,.60,-.27+.09*k),(.50,.60,-.27+.09*k)],.010,7),'hierro','hierro')
        # caldero de cobre y olla
        P(torno(suave([(.001,.0),(.13,.008),(.185,.05),(.195,.13),(.180,.20),(.200,.215),(.200,.225),(.172,.222),(.180,.13),(.17,.06),(.001,.03)],2),28).en((.12,.915,-.14)),'cobre','cobre');P(torno([(.172,.165),(.172,.166),(.001,.167)],24).en((.12,.915,-.14)),'liso','cuero',.0)
        for i in range(7):t=i*.9;P(torno([(.001,-.012),(.022,0),(.001,.013)],7).en((.12+.10*math.cos(t),.915+.168,-.14+.11*math.sin(t))),'liso','ocre' if i%2 else 'verde',.2)
        w=np.linspace(0,PI,15);P(tubo([(.12+.0*math.sin(q),.915+.20+.12*math.sin(q),-.14+.195*math.cos(q)) for q in w],.008,8,(1,0,0)),'hierro','hierro')
        P(torno(suave([(.001,0),(.09,.004),(.125,.05),(.118,.12),(.10,.14),(.108,.15),(.095,.152),(.001,.150)],2),22).en((.18,.915,.24)),'hierro','negro');P(torno(suave([(.012,.15),(.020,.17),(.010,.185),(.001,.188)]),10).en((.18,.915,.24)),'hierro','negro')
        P(tubo([(.18,1.03,.13),(.26,1.05,.0),(.31,1.05,-.0)],.009,7),'hierro','negro') if False else None
        # tubo de humos, con su codo, hasta la fogonadura
        ax,az=-.05,-.87;top=float(yc(-1.55,2.45))-YS-.02
        P(torno([(.13,.90),(.135,.93),(.10,.98),(.085,1.0)],22).en((-.33,.0,-.02)),'hierro','negro');P(tubo(curva([(-.33,.96,-.02),(-.32,1.16,-.05),(-.20,1.42,-.42),(ax,1.62,az+.08),(ax,1.80,az),(ax,top,az)],26),.082,18),'hierro','negro',.02)
        for q in((-.327,1.10,-.035),(ax,1.86,az)):P(aro(.084,.010,22,6).en(q),'hierro','hierro')
    # leñera al pie, y estante con la loza (dentro de su caja: hasta x=-.82, z 2.75..4.3)
    for i,(a,b,c) in enumerate(((0,0,.05),(.10,0,.052),(.20,0,.046),(.05,.085,.047),(.15,.088,.05),(.10,.17,.045))):P(tubo([(-1.35+a,YS+.055+b,3.95),(-1.35+a+.01,YS+.06+b,4.27)],[c*.96,c],9),'roble','oscura' if i%2 else 'costilla',.12)
def loza(P):
    # repisa contra la banda de babor-estribor, encima del fogón
    z0,z1=3.75,4.95;y=.62;zz=np.linspace(z0,z1,6)
    for h in(0,.34):
        p=A([[-(media(z,y+h)-.36),y+h,z] for z in zz]);P(barre(p,redondo(.24,.028,.008),(0,1,0)),'roble','roble2');P(barre(p+A([.115,.030,0]),redondo(.018,.045,.006)),'roble','roble2')
        for z in(z0+.03,z1-.03):x=-(media(z,y+h)-.36);P(caja((x-.05,y+h-.06,z),(.20,.12,.030),b=.008),'roble','oscura')
    r=np.random.default_rng(6)
    for i,z in enumerate(np.linspace(z0+.12,z1-.12,7)):
        x=-(media(z,y)-.37);c=('loza','loza','cobre','verde','loza','roble','loza')[i];m='cobre' if c=='cobre' else 'liso'
        if i%2==0:
            for k in range(3):P(torno(suave([(.001,0),(.055,.002),(.085,.018),(.082,.022),(.055,.008),(.001,.006)],2),18).en((x,y+.016+k*.011,z)),'liso','loza',.05)
        else:P(torno(suave([(.001,0),(.045,.003),(.058,.05),(.040,.11),(.030,.14),(.036,.155),(.030,.156),(.001,.15)],2),16).en((x,y+.015,z)),m,c,.05)
        x=-(media(z,y+.34)-.37);P(torno(suave([(.001,0),(.036,.002),(.040,.07),(.043,.085),(.037,.085),(.034,.012),(.001,.010)],2),14).en((x,y+.355,z)),'liso' if i%3 else 'cobre','loza' if i%3 else 'cobre',.08);P(tubo(curva([(x+.040,y+.37,z),(x+.068,y+.385,z),(x+.068,y+.41,z),(x+.040,y+.425,z)],9),.0055,6,(0,0,1)),'liso' if i%3 else 'cobre','loza' if i%3 else 'cobre')
def coy(P,sx,z0,z1,y=.62,x=1.62):
    """coy de lona con la manta puesta, sus rabizas y su argolla en el bao"""
    n=33;z=np.linspace(z0,z1,n);k=np.linspace(-1,1,n);yy=y+.34*k**2;G=[]
    for i in range(n):a=.34*(1-abs(k[i])**5)+.025;G.append([[sx*x+a*q,yy[i]+.17*(q*q-1)*(1-k[i]**4)+.006*math.sin(q*9+i*.7),z[i]] for q in np.linspace(-1,1,13)])
    P(lamina(A(G),.010),'lona','lona',.02)
    M=[]
    for i in range(6,21):a=.31*(1-abs(k[i])**5);M.append([[sx*x+a*q,yy[i]+.17*(q*q-1)*(1-k[i]**4)+.052*(1-abs(q)**4)+.010*math.sin(i*1.1+q*4),z[i]] for q in np.linspace(-1,1,13)])
    P(lamina(A(M),.030),'lana','azul' if sx>0 else 'rojo',.03);i=26;P(barre([[sx*x+d,yy[i]-.05,z[i]] for d in np.linspace(-.17,.17,9)],[(.055*math.cos(t),.10*math.sin(t)) for t in np.arange(14)*2*PI/14],(0,1,0),[.45,.85,1,1.04,1.02,1.04,1,.85,.45]),'lona','blanco',.02)
    for e in(0,-1):
        s=-1 if e==0 else 1;yk=y+.34+.24;zk=z[e]+s*.34
        for q in np.linspace(-1,1,9):P(tubo(curva([(sx*x+.028*q*1.0,yy[e]+.0,z[e]),(sx*x+.035*q,(yy[e]+yk)/2-.01,(z[e]+zk)/2),(sx*x,yk,zk)],6),.0035,5),'cabo','cabo2')
        P(aro(.024,.006,16,6).en((sx*x,yk,zk),rot(0,0,PI/2)),'hierro','hierro');soga(P,[(sx*x,yk+.02,zk+s*.015),(sx*x,(yk+float(yc(x,zk)))/2,zk+s*.05),(sx*x,float(yc(x,zk))-.15,zk+s*.09)],.011,'cabo',8)
def bomba(P):
    bx,bz=.62,1.95
    with P.en((bx,YS,bz)):
        P(caja((0,.02,0),(.34,.04,.34),b=.012),'roble','oscura');P(torno(suave([(.135,.03),(.140,.05),(.105,.09),(.100,.40),(.098,.80),(.120,.84),(.122,.90),(.098,.915),(.080,.915),(.078,.80)],2),20).en((0,0,0)),'roble','roble',.02)
        for y in(.13,.40,.70):P(torno([(.096,y-.018),(.1105,y-.018),(.1105,y+.018),(.096,y+.018)],26),'hierro','hierro')
        P(tubo(curva([(.06,.70,0),(.19,.70,0),(.27,.68,0),(.33,.60,0)],14),[.040]*11+[.042,.050,.052],14),'cobre','cobre')
        P(tubo([(0,.80,0),(0,1.12,0)],.014,10,(0,0,1)),'hierro','hierro2')
        for s in(-1,1):P(barre([[s*.052,.78,-.10],[s*.052,.95,-.15],[s*.052,1.12,-.17],[s*.052,1.165,-.17]],redondo(.020,.070,.007),(1,0,0)),'hierro','hierro')
        P(tubo([(-.080,1.12,-.17),(.080,1.12,-.17)],.016,12),'hierro','hierro2');P(caja((0,.80,-.105),(.135,.10,.045),b=.008),'hierro','hierro')
        # canal de madera que lleva el agua a la banda
        P(cose([[(.30+.0,.30,z),(.36,.30,z),(.36,.32,z),(.30,.32,z)] for z in(-.05,.05)]),'roble','roble') if False else None
    LISO or cubo(P,bx+.36,YS+.0,bz+.02,k=.92,ry=.8)
    with P.grupo('palanca'):
        with P.en((bx,YS+1.12,bz-.17)):P(tubo([(0,.0,.20),(0,.006,.17),(0,.012,0),(0,.02,-.40),(0,.0,-.72),(0,0,-.745)],[.014,.022,.030,.027,.022,.012],14),'roble','claro',.03);P(torno([(.030,-.028),(.036,-.022),(.036,.022),(.030,.028)],14).en((0,.012,0),rot(0,0,PI/2)),'hierro','hierro');P(tubo([(-.205,0,-.72),(-.195,0,-.72),(-.10,0,-.72),(0,0,-.72),(.10,0,-.72),(.195,0,-.72),(.205,0,-.72)],[.010,.018,.021,.024,.021,.018,.010],14),'roble','oscura')
def camara_lisa(P):
    """la cámara como sale del astillero: la mesa donde se marca el rumbo, la repisa de popa y la puerta"""
    y=YS+.76
    for k in range(4):P(caja((0,y,-4.85-.30+.2*k),(1.06,.045,.197),b=.006),'roble','forro',.07)
    for sz in(-.31,.31):P(caja((0,y-.075,-4.85+sz),(.90,.10,.036),b=.006),'roble','forro',.05)
    for sx in(-.44,.44):
        P(caja((sx,y-.075,-4.85),(.036,.10,.60),b=.006),'roble','forro',.05);P(caja((sx,YS+.16,-4.85),(.045,.06,.56),b=.006),'roble','forro',.05)
        for sz in(-.31,.31):P(caja((sx,(YS+y-.022)/2,-4.85+sz),(.070,y-.022-YS,.070),b=.008),'roble','forro',.05)
    P(caja((0,.25,-7.35),(2*(media(-7.35,.3)-.12),.045,.92),b=.012),'roble','forro',.04);P(caja((0,.25,-7.93),(2*(media(-8.05,.3)-.10),.045,.30),b=.012),'roble','forro',.04)
    P(caja((0,YS+.045,-6.885),(2*(media(-6.88,YS+.06)-.19),.11,.05),b=.010),'roble','costilla',.04)   # rodapié
    for s in(1,-1):   # el listón que remata el mamparo bajo contra el costado
        q=np.linspace(-.60,.21,9);P(barre([[s*(media(-6.88,v)-.235),v,-6.885] for v in q],redondo(.11,.07,.012),(0,0,1)),'roble','costilla',.04)
def puerta(P):
    # sus goznes, en (1.36, -3.30): girada -1,25 queda abierta contra la banda; a -pi, cerrada
    with P.grupo('puerta'):
        with P.en(A([1.36,0,-3.30]),rot(0,-1.25,0)):
            for i in range(5):P(caja((.08+.156*i,(YS+1.2)/2+.03,-.02),(.152,1.2-YS-.05,.036),b=.008),'roble','forro',.10)
            for y in(-.2,.85):P(caja((.39,y,-.052),(.74,.11,.028),b=.008),'roble','costilla');P(caja((.33,y,-.070),(.62,.045,.008),b=.003),'hierro','hierro')
            for z,s in((-.040,-1),(-.002,1)):P(caja((.70,.40,z),(.070,.15,.008),b=.003),'hierro','hierro');P(aro(.036,.007,18,7).en((.70,.36,z+s*.014),rot(PI/2)),'hierro','hierro')
def camara(P):
    # mesa de cartas, atornillada al piso, con su reborde para que nada se caiga con la mar
    y=YS+.76
    for k in range(4):P(caja((0,y,-4.85-.30+.2*k),(1.06,.045,.197),b=.008),'roble','roble2',.05)
    for s in(1,-1):P(caja((s*.535,y+.018,-4.85),(.026,.075,.86),b=.008),'roble','oscura');P(caja((0,y+.018,-4.85+s*.415),(1.06,.075,.026),b=.008),'roble','oscura');P(caja((0,y-.085,-4.85+s*.33),(.88,.11,.026),b=.006),'roble','oscura')
    P(caja((.12,y-.085,-4.504),(.36,.075,.012),b=.005),'roble','roble');P(torno([(.010,0),(.015,.012),(.001,.018)],12).en((.12,y-.085,-4.498),rot(PI/2)),'bronce','bronce')
    pf=suave([(.036,0),(.050,.02),(.050,.05),(.026,.09),(.034,.16),(.052,.30),(.040,.46),(.026,.54),(.044,.58),(.044,.61)],3)
    for sx in(-.44,.44):
        for sz in(-.31,.31):P(torno(pf,16).en((sx,YS,-4.85+sz)),'roble','oscura',.04);P(caja((sx,y-.085,-4.85+sz),(.075,.13,.075),b=.010),'roble','oscura')
    t=y+.024   # sobre la mesa (la carta de verdad la pone el juego)
    P(torno([(.046,0),(.050,.006),(.046,.030),(.050,.036),(.018,.040),(.014,.055),(.020,.058),(.001,.05)],16).en((-.42,t,-5.14)),'liso','loza');P(tubo([(-.42,t+.045,-5.14),(-.38,t+.14,-5.20),(-.335,t+.22,-5.27)],[.003,.002,.001],6),'lana','blanco')
    # compás de puntas, regla, catalejo, libro de a bordo, reloj de arena, sextante
    for s in(1,-1):P(tubo([(.06,t+.012,-4.70),(.06+s*.028,t+.010,-4.78),(.06+s*.042,t+.006,-4.86)],[.0055,.0045,.001],8),'bronce','bronce')
    P(torno([(.011,-.007),(.011,.007)],12).en((.06,t+.012,-4.70)),'bronce','bronce');P(caja((-.10,t+.010,-4.66),(.34,.007,.034),rot(0,-.22,0),.002),'roble','claro')
    a=A([.44,t+.034,-5.12]);d=nz(A([-.30,0,.95]));P(torno([(.030,-.21),(.034,-.205),(.034,-.03),(.031,-.025),(.031,.10),(.027,.105),(.027,.20),(.032,.205),(.032,.225),(.001,.226)],20).en(a,np.stack([nz(np.cross(d,[0,1.,0])),d,nz(np.cross(np.cross(d,[0,1.,0]),d))],1)),'bronce','bronce');P(torno([(.0355,-.17),(.0355,-.05)],20).en(a,np.stack([nz(np.cross(d,[0,1.,0])),d,nz(np.cross(np.cross(d,[0,1.,0]),d))],1)),'lona','cuero')
    with P.en((.36,t,-4.62),ry=.25):P(caja((0,.022,0),(.19,.036,.25),b=.004),'liso','papel',.02);P(caja((-.004,.0425,0),(.204,.007,.264),b=.003),'liso','cuero');P(caja((-.004,.0035,0),(.204,.007,.264),b=.003),'liso','cuero');P(caja((-.102,.022,0),(.010,.040,.264),b=.004),'liso','cuero');P(caja((.045,.047,.0),(.012,.003,.27),b=.001),'lona','rojo')
    with P.en((-.44,t,-4.60)):
        for h in(0,.135):P(torno([(.036,h),(.040,h+.004),(.040,h+.010),(.036,h+.014)],16),'roble','oscura')
        P(torno(suave([(.024,.014),(.026,.035),(.004,.072),(.026,.112),(.024,.136)],3),14),'vidrio','negro');P.p[-1]=(*P.p[-1][:6],.25);P(torno([(.020,.016),(.018,.034),(.002,.052)],12),'liso','ocre')
        for q in range(3):P(tubo([(.034*math.cos(q*2.1),.012,.034*math.sin(q*2.1)),(.034*math.cos(q*2.1),.138,.034*math.sin(q*2.1))],.0035,6),'roble','oscura')
    P(torno([(.055,0),(.058,.006),(.050,.012),(.014,.016),(.014,.045),(.020,.05),(.020,.075),(.014,.076)],18).en((-.22,t,-5.17)),'bronce','bronce');P(torno([(.013,.05),(.013,.17),(.008,.175)],12).en((-.22,t,-5.17)),'liso','cera');P(torno(suave([(.001,.178),(.011,.195),(.007,.215),(.001,.245)]),10).en((-.22,t,-5.17)),'luz','cera',0)
    # taburete
    with P.en((-.05,YS,-4.05),ry=.1):
        P(torno(suave([(.001,.405),(.17,.410),(.195,.425),(.195,.445),(.185,.455),(.05,.445),(.001,.443)],2),26),'roble','roble');
        for q in range(4):a=q*PI/2+PI/4;P(tubo([(.12*math.cos(a),.42,.12*math.sin(a)),(.145*math.cos(a),.22,.145*math.sin(a)),(.17*math.cos(a),.0,.17*math.sin(a))],[.016,.024,.015],10),'roble','oscura')
    # banco de popa con su cojín capitoné y cajonera
    w=media(-6.5,-.2)-.24;P(caja((0,YS+.42,-6.55),(2*w,.045,.64),b=.014),'roble','roble2',.04)
    m=6
    for i in range(m):
        x=(-1+(2*i+1)/m)*(w-.06);l=2*(w-.06)/m;P(caja((x,YS+.205,-6.265),(l-.012,.39,.030),b=.008),'roble','roble',.05);P(caja((x,YS+.205,-6.246),(l-.13,.26,.020),b=.010),'roble','roble2',.04);P(torno([(.010,0),(.016,.012),(.001,.02)],12).en((x,YS+.30,-6.236),rot(PI/2)),'bronce','bronce')
    def cojin(x0,x1,y,z,d,h,col,nx=0,nz_=3):
        nx=nx or max(2,int((x1-x0)/.2));U=np.linspace(0,1,nx*6+1);W=np.linspace(0,1,nz_*6+1);G=[]
        for q in U:
            f=[]
            for k in W:b=min(1.,min(q*nx*1.,(1-q)*nx*1.,k*nz_,(1-k)*nz_)*2.2)**.5;pu=abs(math.sin(PI*q*nx)*math.sin(PI*k*nz_))**.45;f.append((x0+(x1-x0)*q,y+h*(.35+.35*b+.30*pu*b),z-d/2+d*k))
            G.append(f)
        G=A(G);B=G.copy();B[...,1]=y;n,l=G.shape[:2];F=[];ring=lambda i:[(i,j) for j in range(l)];V=np.r_[G.reshape(-1,3),B.reshape(-1,3)];M=lamina(G,.01);k=n*l;M.V[k:]=B.reshape(-1,3);P(M,'lana',col,.02)
        for i in range(1,nx):
            for j in range(1,nz_):P(torno([(.012,0),(.013,.006),(.001,.011)],10).en((x0+(x1-x0)*i/nx,y+h*.70,z-d/2+d*j/nz_)),'lana',col,.1)
    cojin(-w+.06,w-.06,YS+.443,-6.56,.54,.115,'rojo')
    P(caja((0,.25,-7.35),(2*(media(-7.35,.3)-.12),.045,.92),b=.012),'roble','roble2',.04);P(caja((0,.25,-7.93),(2*(media(-8.05,.3)-.10),.045,.30),b=.012),'roble','roble2',.04)
    # en la repisa de popa, bajo las ventanas: globo, botella, libros, cartas enrolladas
    y=.273
    P(torno(suave([(.075,0),(.085,.01),(.03,.025),(.018,.06),(.03,.075)],2),18).en((0,y,-7.35)),'roble','oscura');P(torno([(.115*math.sin(q),.195-.115*math.cos(q)) for q in np.linspace(.02,PI-.02,16)],28).en((0,y,-7.35),rot(0,.4,.35)),'liso','papel',.02);P(aro(.130,.007,32,7).en((0,y+.195,-7.35),rot(0,0,1.25)),'bronce','bronce')
    for i,(x,h,g,c) in enumerate(((-.62,.24,.045,'cuero'),(-.57,.21,.04,'verde'),(-.525,.25,.05,'rojo'),(-.475,.20,.035,'azul'),(-.432,.23,.045,'cuero'))):P(caja((x,y+h/2,-7.30),(g-.003,h,.17),b=.006),'liso',c,.05);P(caja((x,y+h/2+.004,-7.296),(g-.014,h-.008,.170),b=.003),'liso','papel',.03);[P(caja((x,y+h*q,-7.215),(g+.001,.006,.004),b=.001),'bronce','bronce') for q in(.2,.8)]
    for i,(x,z,rr) in enumerate(((.48,-7.25,.15),(.55,-7.30,.05),(.515,-7.27,-.1))):R=rot(0,rr,PI/2);P(torno([(.024,-.24),(.027,-.24),(.027,.24),(.024,.24)],14).en((x,y+.03+(.045 if i==2 else 0),z),R@rot(0,0,0)),'liso','papel',.06);P(aro(.028,.004,14,5).en((x,y+.03+(.045 if i==2 else 0),z),R),'lona','rojo')
    P(torno(suave([(.001,0),(.055,.003),(.060,.04),(.050,.10),(.018,.15),(.016,.21),(.020,.215),(.014,.225),(.001,.225)],2),18).en((.80,y,-7.30)),'liso','verde');P(torno(suave([(.001,0),(.028,.003),(.006,.012),(.005,.05),(.028,.075),(.030,.115),(.026,.115),(.001,.07)],2),14).en((.90,y,-7.22)),'bronce','plomo')
    # litera
    P(caja((-1.44,YS+.40,-4.75),(.74,.045,1.96),b=.012),'roble','roble2');P(caja((-1.085,YS+.31,-4.75),(.036,.60,1.98),b=.012),'roble','oscura')
    for i in range(3):z=-4.75+(i-1)*.64;P(caja((-1.062,YS+.22,z),(.020,.30,.56),b=.010),'roble','roble2',.04);P(torno([(.010,0),(.016,.012),(.001,.02)],12).en((-1.050,YS+.30,z),rot(0,0,-PI/2)),'bronce','bronce')
    for z in(-5.73,-3.77):P(caja((-1.43,YS+.38,z),(.74,.76,.036),b=.014),'roble','oscura')
    def colcha(x0,x1,z0,z1,y,h,mat,col,ar=.012):
        G=[]
        for q in np.linspace(0,1,30):
            f=[]
            for k in np.linspace(0,1,14):b=min(1.,min(q,1-q)*9,min(k,1-k)*7)**.5;f.append((x0+(x1-x0)*k,y+h*b+ar*math.sin(q*17+k*3)*b*math.sin(k*5+1),z0+(z1-z0)*q))
            G.append(f)
        G=A(G);M=lamina(G,.01);M.V[G.shape[0]*G.shape[1]:]=np.stack([G[...,0],np.full(G.shape[:2],y-.005),G[...,2]],-1).reshape(-1,3);P(M,mat,col,.02)
    colcha(-1.78,-1.11,-5.70,-3.80,YS+.425,.13,'lona','blanco',.003);colcha(-1.785,-1.105,-5.68,-4.42,YS+.53,.055,'lana','azul',.012);colcha(-1.78,-1.11,-4.50,-4.34,YS+.55,.055,'lona','blanco',.006);colcha(-1.70,-1.18,-4.16,-3.84,YS+.54,.12,'lona','blanco',.008)
    cofre(P,1.42,YS,-4.55,(.52,.40,.80),0,'roble2',.12,'bronce')
    P(caja((1.42,YS+.535,-4.60),(.26,.02,.17),rot(0,.4,.0),.006),'liso','cuero') if False else None
    # estante de libros en la banda de estribor, encima de la litera
    z0,z1=-5.45,-4.05;zz=np.linspace(z0,z1,6);y=.62;p=A([[-(media(z,y)-.34),y,z] for z in zz]);P(barre(p,redondo(.22,.028,.008)),'roble','roble2');P(barre(p+A([.105,.10,0]),redondo(.014,.022,.005)),'bronce','bronce')
    for z in(z0,-4.75,z1):x=-(media(z,y)-.34);P(caja((x,y+.13,z),(.22,.26,.026),b=.008),'roble','oscura');P(tubo([(x+.105,y,z),(x+.105,y+.10,z)],.006,6),'bronce','bronce') if False else None
    r=np.random.default_rng(12);z=z0+.05;cs=('cuero','verde','rojo','azul','ocre','cuero','roble2','negro')
    while z<z1-.08:
        g=r.uniform(.028,.055);h=r.uniform(.15,.215)
        if abs(z+g/2+4.75)>.045:x=-(media(z,y)-.355);P(caja((x,y+.014+h/2,z+g/2),(.145,h,g-.003),b=.005),'liso',cs[r.integers(8)],.08);P(caja((x+.004,y+.014+h/2+.003,z+g/2),(.140,h-.006,g-.013),b=.002),'liso','papel',.03)
        z+=g
        if r.random()<.08:z+=.09
    # percha con casaca y tricornio junto a la puerta, y cuadro con la carta de la costa
    P(caja((-.75,1.02,-3.292),(.62,.07,.022),b=.007),'roble','oscura')
    for x in(-.95,-.75,-.55):P(tubo(curva([(x,1.02,-3.30),(x,1.03,-3.36),(x,1.07,-3.375)],7),[.012,.012,.011,.010,.010,.011,.013],9),'roble','claro')
    G=[]
    for q in np.linspace(0,1,18):
        f=[];h=1.03-.92*q;an=.10+.16*min(1,q*3.)**.6+.05*q
        for k in np.linspace(-1,1,17):f.append((-.75+an*k,h-.02*abs(k)*(q<.2),-3.355-.055*(1-k*k)*(.6+.5*min(q*4,1))-.012*math.sin(k*11+q*2)*q*1.8))
        G.append(f)
    M=lamina(A(G),.02);M.V[18*17:]=M.V[:18*17]*A([1,1,0])+A([0,0,-3.318]);P(M,'lana','azul',.02)
    for i in range(6):q=.12+.11*i;P(torno([(.010,0),(.011,.004),(.001,.007)],10).en((-.765,1.03-.92*q,-3.355-.058*(.6+.5*min(q*4,1))-.004),rot(-PI/2)),'bronce','bronce')
    for s in(1,-1):P(tubo(curva([(-.75+s*.20,.86,-3.36),(-.75+s*.265,.66,-3.375),(-.75+s*.27,.42,-3.385),(-.75+s*.25,.30,-3.39)],12),[.040,.045,.045,.044,.043,.042,.041,.041,.042,.046,.050,.050],12),'lana','azul',.02);P(torno([(.050,-.03),(.055,-.028),(.055,.028),(.050,.03)],14).en((-.75+s*.25,.315,-3.39)),'lana','rojo')
    # puerta abierta contra la banda
    R=rot(0,-1.25,0);o=A([1.36,0,-3.30])
    with P.en(o,R):
        for i in range(5):P(caja((.08+.156*i,(YS+1.2)/2+.03,-.02),(.152,1.2-YS-.05,.036),b=.008),'roble','roble2',.10)
        for y in(-.2,.85):P(caja((.39,y,-.052),(.74,.11,.028),b=.008),'roble','oscura');P(caja((.33,y,-.070),(.62,.045,.008),b=.003),'hierro','hierro')
        P(aro(.036,.007,18,7).en((.70,.38,-.075),rot(PI/2)),'hierro','hierro')
def ventanas_dentro(P):
    z=float(zst((.6-YK)/(yr(-8.5)-YK)))+.055
    for sx in(-.67,.67):
        for dx in(-.10,.10):P(caja((sx+dx,.615,z),(.024,.60,.026),b=.006),'pintada','crema')
        for dy in(-.16,.0,.16):P(caja((sx,.615+dy,z),(.60,.022,.024),b=.006),'pintada','crema')
        for d in(-.335,.335):P(caja((sx+d,.615,z+.01),(.09,.76,.07),b=.014),'roble','roble2')
        for dy in(-.335,.335):P(caja((sx,.615+dy,z+.01),(.76,.08,.08),b=.014),'roble','roble2')
        for s in(1,-1) if not LISO else ():   # cortinillas recogidas
            G=[[(sx+s*(.30-.10*k*(.35+.65*abs(2*q-1)**1.3)),.94-.62*q,z+.055+.014*math.sin(k*19)) for k in np.linspace(0,1,15)] for q in np.linspace(0,1,14)];P(lamina(A(G),.006),'lana','rojo',.02)
        LISO or P(tubo([(sx-.38,.955,z+.055),(sx+.38,.955,z+.055)],.010,9),'bronce','bronce')
    P(caja((0,.62,z-.012),(.50,.72,.03)),'roble','roble2',.03)
def vivienda(P):
    """lo que hay bajo cubierta en los barcos de los demás: víveres, fogón, coyes, herramienta y la cámara puesta"""
    for x,z,t in((-1.55,.33,.2),(-1.52,1.04,1.1),(-1.10,.70,2.)):barril(P,x,YS,z,ry=t)
    P(caja((-1.42,YS+.735,.66),(.62,.03,.30),rot(0,.5,0),.006),'roble','forro');barril(P,-1.42,YS+.75+.20,.66-.27,.20,.52,rot(PI/2,0,0)@rot(0,.3,0));
    for d in(-.17,.17):P(caja((-1.42+d,YS+.775,.66),(.06,.055,.26),b=.01),'roble','oscura')
    soga(P,[(-.98,YS+.02,.18),(-1.06,YS+.50,.30),(-1.30,YS+.78,.45),(-1.62,YS+.74,.86),(-1.86,YS+.56,1.28),(-1.98,YS+.50,1.36)],.016,'cabo',30)
    cajon(P,1.34,YS,2.79,(.78,.52,.62),.05);cajon(P,1.28,YS+.525,2.80,(.52,.38,.44),-.22,'claro');cofre(P,1.93,YS+.18,2.80,(.40,.34,.46),1.5,'roble',.0) if False else None
    fogon(P);loza(P)
    for a in((.55,YS,4.78,1.05,.3),(1.02,YS,4.62,1.,1.4),(.80,YS,5.22,1.,2.2),(1.32,YS+.04,5.05,.9,.6),(-.42,YS,5.22,1.05,.8),(-.86,YS,5.25,.9,2.6)):saco(P,*a)
    saco(P,.72,YS+.40,4.98,.86,1.1,.22);aduja(P,-.30,5.62,.0,1) if False else None
    # cable del ancla adujado a proa, en su pañol
    aduja(P,-.95,5.32,.30,1,.030,YS) if False else None
    coy(P,1,1.35,4.25,.64,1.66)
    # estribor: coyes enrollados y trincados contra la banda
    for i,(z0,y) in enumerate(((-2.75,.50),(-1.55,.50),(-2.15,.74))):
        zz=np.linspace(z0,z0+1.05,15);x=lambda z:-(media(z,y)-.36);P(barre([[x(z),y,z] for z in zz],[(.105*math.cos(t)*(1+.05*math.sin(5*t)),.095*math.sin(t)*(1+.05*math.cos(4*t))) for t in np.arange(18)*2*PI/18],(0,1,0),[.35,.75,.95,1,1.02,1,.98,1,1.02,1,.98,1,.95,.75,.35]),'lona','lona' if i%2 else 'lona2',.02)
        for q in np.linspace(z0+.13,z0+.92,6):P(aro(.108,.007,22,6).en((x(q),y,q),rot(PI/2)),'cabo','cabo2',soga=.007)
    zz=np.linspace(-2.85,-.42,9)
    P(barre([[-(media(z,.38)-.36),.385,z] for z in zz],redondo(.24,.032,.008)),'roble','roble2')
    for z in(-2.8,-1.62,-.47):P(caja((-(media(z,.38)-.32),.32,z),(.18,.11,.035),b=.010),'roble','oscura')
    # herramientas y cabos colgados a babor
    for i,z in enumerate((-2.6,-2.1,-1.6,-1.1)):
        x=media(z,.72)-.32;P(torno([(.012,-.09),(.015,0),(.011,.012)],9).en((x,.74,z),rot(0,0,PI/2-.3)),'roble','claro');madeja(P,x-.05,.72,z,.085+.01*(i%2),.42+.05*(i%3),5,g=.013,ry=0.)
    bomba(P);camara(P);ventanas_dentro(P)
def interior(P):
    with P.grupo('interior'):
        solado(P);escala(P);mamparo(P,-3.25,(.50,1.32));mamparo(P,6.0);mamparo(P,-6.92,None,.235)
        P(caja((0,float(yc(0,-3.5))-.235,-3.83),(.08,.08,1.18),b=.012),'roble','oscura')
        for z in(.68,4.62):w=media(z,.95)-.22;P(caja((0,float(yc(1.6,z))-.215,z),(2*w,.085,.095),b=.014),'roble','oscura')
        if LISO:bomba(P);camara_lisa(P);puerta(P);ventanas_dentro(P)
        else:vivienda(P)
    with P.grupo('mecha'):   # el resto del palo, bajo cubierta. Aparte: se quita de en medio al darle a la bomba
        P(tubo([[0,YS-.05,ZM],[0,.1,ZM],[0,.758,ZM],[0,.770,ZM]],[.17,.17,.17,.160],24,(0,0,1)),'roble','palo',0,.8);[P(torno([(r-.0035,.7695),(r,.7712),(r+.0035,.7695)],26).en((0,0,ZM)),'roble','roble2',0) for r in(.028,.055,.082,.108,.132,.150)]
        P(torno(suave([(.30,0),(.30,.10),(.24,.14),(.19,.145)],2),24).en((0,YS,ZM)),'roble','oscura');
        for y in(-.1,.52):P(torno([(.168,-.03),(.184,-.028),(.184,.028),(.168,.03)],26).en((0,y,ZM)),'hierro','hierro')
    # faroles que cuelgan y se mecen: el origen es el gancho
    for g,o in FAROLES.items():
        with P.grupo(g):
            y0=o[1];P(tubo(curva([(o[0],y0+.012,o[2]),(o[0]+.016,y0-.004,o[2]),(o[0],y0-.020,o[2])],7),.005,6),'hierro','hierro');P(tubo([(o[0],y0-.012,o[2]),(o[0],y0-.16,o[2])],.0045,6,(0,0,1)),'hierro','hierro');farol(P,o[0],y0-.16-.42,o[2],1.,True)
    with P.grupo('interior'):
        for g,o in FAROLES.items():P(torno([(.020,0),(.024,.006),(.010,.014)],10).en((o[0],o[1]+.008,o[2]),rot(PI)),'hierro','hierro')
FAROLES_=dict(farolA=(0.,float(yc(0,-3.7))-.285,-4.30),farolB=(1.52,float(yc(1.6,.68))-.265,.68),farolC=(-1.25,float(yc(1.6,4.62))-.265,4.62))
FAROLES={k:v for k,v in FAROLES_.items() if not(LISO and k=='farolC')}   # el tercero alumbra el fogón
