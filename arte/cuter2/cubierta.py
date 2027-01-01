"""Cubierta: tablazón calafateada, escotillas, cabillero, molinete, bitácora, artillería y lo que rueda por ahí."""
from casco import *
ESC_=(-.52,.52,-2.15,-.15);BOD=(-.45,.45,3.2,4.5);LUC=(-.42,.42,-5.1,-4.55);HU=[ESC_,BOD,LUC];ym=float(yc(0,ZM));ymz=float(yc(0,5.25))+.44
def curva_llave(P,p,a,b,col='costilla',g=.09,l=.34):
    """curva: refuerzo en L entre dos direcciones"""
    p=A(p,float);a=nz(a);b=nz(b);q=[p+a*l*(1-t)**1.6+b*l*t**1.6 for t in np.linspace(0,1,9)];n=np.cross(a,b);F=[]
    for k,c in enumerate(q):
        w=.045+.05*math.sin(PI*k/8);d=nz(c-p)
        F.append([c-n*g/2+d*w*.4,c+n*g/2+d*w*.4,p+(c-p)*.12+n*g/2-0*d,p+(c-p)*.12-n*g/2])
    P(cose(F),'roble',col,.08)
def tablas(P):
    an=.165;r=np.random.default_rng(3);cl=[]
    zz=np.linspace(-8.3,8.1,60)
    for c in np.arange(-16,17)*an:
        zs=np.linspace(-8.35,8.2,600);ok=A([media_d(z)-.12>abs(c)-an*.2 for z in zs])
        if ok.sum()<20:continue
        z0,z1=zs[ok][0],zs[ok][-1];tr=[(z0,z1)]
        for x0,x1,a,b in HU:
            if c+an/2>x0+.02 and c-an/2<x1-.02:tr=[q for s0,s1 in tr for q in((s0,min(s1,a)),(max(s0,b),s1)) if q[1]-q[0]>.1]
        for a,b in tr:
            x=[a]
            while b-x[-1]>4.8:x.append(x[-1]+r.uniform(2.0,4.0))
            x.append(b)
            for s0,s1 in zip(x[:-1],x[1:]):
                for ju in(1,0):
                    q=np.linspace(s0+(0 if ju else .0025),s1-(0 if ju else .0025),max(2,int((s1-s0)/.8)+1));h=an/2+(.004 if ju else -.0035);ch=.006;R=[]
                    for z in q:
                        lim=media_d(z)-.12;l=max(min(c-h,lim),-lim);k=max(min(c+h,lim),-lim)
                        if k-l<.02:m=(l+k)/2;l,k=m-.01,m+.01
                        if ju:R.append([(l,yc(l,z)-.040,z),(l,yc(l,z)-.0045,z),(k,yc(k,z)-.0045,z),(k,yc(k,z)-.040,z)])
                        else:e=min(ch,(k-l)*.3);R.append([(l,yc(l,z)-.03,z),(l,yc(l,z)-.004,z),(l+e,yc(l,z),z),(k-e,yc(k,z),z),(k,yc(k,z)-.004,z),(k,yc(k,z)-.03,z)])
                    P(cose(R),'brea' if ju else 'cubierta','brea' if ju else 'cub',0 if ju else .09)
                for z in [s0+.05,s1-.05]+[z for z in np.arange(-7.4,7.3,.95) if s0+.15<z<s1-.15]:
                    if abs(c)<media_d(z)-.25:
                        for d in(-.042,.042):cl.append((c+d,z))
    for x,z in cl:P(torno([(.0105,-.003),(.0105,.0006),(.004,.0009)],6).en((x,float(yc(x,z)),z),rot(0,x*50,0)),'roble','roble2',.12)
    # trancanil con sus imbornales de plomo
    zz=np.linspace(-8.1,7.9,60);ambos(P,cose([[(max(media_d(z,.05)-.09-o,.02),float(yc(max(media_d(z)-.3,0),z))+h,z) for o,h in((0,-.05),(0,.095),(.10,.086),(.17,.050),(.255,.016),(.26,-.05))] for z in zz]),'roble','regala',.05)
    for z in(-6.7,-4.8,-.9,1.1,3.0,5.2):
        x=media_d(z)-.17;ambos(P,aro(.045,.014,16,6).en((x,float(yc(x,z))+.066,z),rot(0,0,.42)),'hierro','plomo');ambos(P,torno([(.042,.0),(.0,.003)],16).en((x,float(yc(x,z))+.066,z),rot(0,0,.42)),'liso','negro',0)
    for z in np.arange(-7.4,7.3,.95):   # baos con sus curvas
        w=media_d(z,-.15)-.14;tr=[(-w,w)]
        for x0,x1,a,b in HU:
            if a-.08<z<b+.08:tr=[(-w,x0-.06),(x1+.06,w)]
        for a,b in tr:
            if b-a>.2:P(barre([[x,float(yc(x,z))-.115,z] for x in np.linspace(a,b,7)],redondo(.14,.14,.014),(0,1,0)),'roble','costilla',.05)
def brazola(P,h,al=.2,quitar=()):
    x0,x1,a,b=h
    for k,(c0,t) in enumerate((((x0-.045,0,(a+b)/2),(.09,al+.2,b-a+.18)),((x1+.045,0,(a+b)/2),(.09,al+.2,b-a+.18)),((0,0,a-.045),(x1-x0,al+.2,.09)),((0,0,b+.045),(x1-x0,al+.2,.09)))):
        if k in quitar:t=(t[0],.24,t[2]);yy=float(yc(0,c0[2]))-.105
        else:yy=float(yc(0,c0[2]))+al/2-.1
        P(caja((c0[0],yy,c0[2]),t,b=.014),'roble','regala',.05)
        if k not in quitar:
            for e in(-1,1):
                if k<2:clavo(P,(c0[0]+(-1 if k==0 else 1)*.045,yy+.05,c0[2]+e*(t[2]/2-.06)),[(-1 if k==0 else 1),0,0],.013,.006)
    for sx in(x0-.045,x1+.045):   # cantoneras de hierro
        for z in(a-.045,b+.045):
            if not(z<a and 2 in quitar):P(caja((sx,float(yc(0,z))+al*.62,z),(.104,.05,.104),b=.006),'hierro','hierro')
def escotillas(P):
    brazola(P,ESC_,.16,(2,));brazola(P,BOD,.26);brazola(P,LUC,.30);y=float(yc(0,3.85))+.235
    for x in np.linspace(-.38,.38,8):P(caja((x,y,3.85),(.052,.05,1.27),b=.007),'roble','claro',.08)
    for z in np.linspace(3.28,4.42,11):P(caja((0,y+.022,z),(.88,.036,.050),b=.007),'roble','claro',.08)
    for s in(1,-1):
        for z in(3.45,4.25):P(aro(.036,.008,18,7).en((s*.505,y-.05,z),rot(0,0,PI/2)),'hierro','hierro')
    # encerado recogido y trincado sobre la brazola de proa
    LISO or P(barre(curva([(-.46,y+.075,4.545),(-.2,y+.083,4.55),(.1,y+.078,4.545),(.46,y+.082,4.55)],16),[(.055*math.cos(t)*(1+.12*math.sin(5*t)),.043*math.sin(t)*(1+.1*math.cos(3*t))) for t in np.arange(14)*2*PI/14]),'lona','lona2',.03)
    for x in(-.3,.02,.32) if not LISO else ():P(aro(.058,.006,18,6).en((x,y+.079,4.548),rot(0,0,PI/2),(1,1,1)),'cabo','cabo2',.05,soga=.006)
    # lumbrera: vidrios emplomados con barrotes de bronce
    kl=(LUC[3]-LUC[2])/.90;zl=(LUC[2]+LUC[3])/2;y=float(yc(0,zl))+.33   # más corta que antes: al recular el cañón queda paso entre los dos
    for s in(1,-1):
        R=rot(0,0,-s*.42);c=A([s*.235,y+.10,zl]);P(caja(c,(.46,.016,.90*kl),R),'vidrio','negro',0);P.p[-1]=('lumbre',*P.p[-1][1:6],.25)
        for z in np.linspace(zl-.45*kl,zl+.45*kl,3):P(caja((s*.235,y+.108,z),(.54,.046,.045),R,.010),'roble','regala')
        for u in(-.240,.240):P(caja(c+R@A([s*u,.008,0]),(.055,.052,.90*kl+.08),R,.010),'roble','regala')
        P(caja(c+R@A([0,.004,0]),(.018,.026,.90*kl),R,.005),'roble','regala')
        for z in np.linspace(zl-.35*kl,zl+.35*kl,5):P(tubo([c+R@A([-.21,.040,z-zl]),c+R@A([.21,.040,z-zl])],.006,7),'bronce','bronce')
    P(tubo([(0,y+.215,zl-.45*kl-.04),(0,y+.215,zl+.45*kl+.04)],.030,10),'roble','regala')
    for z in(zl-.45*kl+.01,zl+.45*kl-.01):P(cose([[(-.44,y-.03,z+d),(.44,y-.03,z+d),(.0,y+.18,z+d)] for d in(-.02,.02)]),'roble','regala')
    # barandilla de la escala: balaustres torneados, pasamanos y guardamancebos
    pf=suave([(.045,0),(.050,.02),(.045,.17),(.028,.21),(.026,.25),(.040,.38),(.034,.52),(.022,.62),(.030,.70),(.042,.745),(.030,.78),(.040,.84)],3)
    for sx in(-.60,.60):
        for z in(-2.1,-1.60,-1.1,-.61,-.12):P(torno(pf,14).en((sx,float(yc(sx,z))-.02,z)),'roble','regala',.05)
        P(barre([[sx,float(yc(sx,-1.1))+.85,z] for z in np.linspace(-2.20,-.06,7)],redondo(.092,.056,.022,2)),'roble','claro',.03);P(torno(suave([(.02,-.05),(.05,-.02),(.058,.02),(.03,.055),(.004,.06)]),14).en((sx,float(yc(sx,-1.1))+.90,-2.14)),'roble','claro')
    P(barre([[x,float(yc(0,-.12))+.85,-.12] for x in np.linspace(-.64,.64,5)],redondo(.092,.056,.022,2)),'roble','claro',.03)
    for x in(-.2,.2):P(torno(pf,14).en((x,float(yc(x,-.12))-.02,-.12)),'roble','regala',.05)
def cabilla(P,x,y,z):P(torno([(.014,0),(.020,.03),(.020,.17),(.034,.27),(.036,.30),(.030,.34),(.032,.40),(.036,.43),(.026,.47),(.010,.485)],18).en((x,y,z)),'roble','oscura',.05)
def madeja(P,x,y,z,r=.10,l=.34,n=5,s=1,g=.013,ry=0.):
    """aduja colgada de su cabilla"""
    q=[]
    for k in range(n*18+1):
        t=k/18*2*PI;d=(k/18-n/2)*g*1.75;w=r*(1+.10*math.sin(k*.35));q.append((w*math.sin(t),-l/2+l/2*math.cos(t)+.02*math.sin(k*.2),d+.004*math.sin(t*2)))
    q=[(.01,-l*.62,-.004),(.035,-l*.30,-.002)]+q[3:-3]+[(-.035,-l*.30,.002),(-.01,-l*.62,.004)]
    P(tubo(A(q),g,6).en((x,y,z),rot(0,ry,0)),'cabo','cabo',.05,soga=g)
    P(tubo([(-.02,-l*.42,-.05),(0,-l*.40,.07),(.02,-l*.42,-.05)],g,6).en((x,y,z),rot(0,ry,0)),'cabo','cabo',.05,soga=g) if False else None
def aduja(P,x,z,r=.22,n=4,g=.021,y=None):
    """cabo adujado en plano, en una sola vuelta continua"""
    q=[];m=26;y0=float(yc(x,z)) if y is None else y
    for k in range(n*3*m):
        t=k/m*2*PI;c=k/m;ca=int(c//3);f=c%3;rr=r-(f if ca%2==0 else 3-f)*g*1.9;q.append((x+rr*math.cos(t),y0+g*.95+ca*g*1.75,z+rr*math.sin(t)))
    e=q[-1];q+=[(e[0]*.7+x*.3,e[1]+g*.6,e[2]*.7+z*.3)];P(tubo(A(q),g,7),'cabo','cabo',.06,soga=g)
def motonera(P,c,d,s=1.,g=None,col='roble2'):
    """motón: quijada, roldana y gaza de cabo. d: hacia dónde cuelga"""
    d=nz(d);u=nz(np.cross(d,[.31,.0,.95]));R=np.stack([np.cross(d,u),d,u],1)@A([[1,0,0],[0,1,0],[0,0,1]])
    if np.linalg.det(R)<0:R[:,0]*=-1
    m=[torno(suave([(.004,-.075),(.034,-.060),(.052,-.02),(.052,.02),(.034,.060),(.004,.075)],3),16,.62)]
    P(Malla(m[0].V*s,m[0].F,m[0].U).en(c,R),'roble',col,.05);a=aro(.050,.0085,22,6);V=a.V@rot(PI/2,0,0).T;V=V*A([1,1.55,1]);P(Malla(V*s,a.F,a.U).en(c,R),'cabo','alq',.03,soga=.0085)
    P(torno([(.012,-.040),(.016,-.038),(.016,.038),(.012,.040)],10).en((0,0,0),rot(PI/2)).en(A(c),R,s),'hierro','hierro')
def palo_pie(P):
    P(torno(suave([(.31,0),(.315,.035),(.29,.055),(.25,.06)],2),28).en((0,ym-.02,ZM)),'roble','oscura');P(torno(suave([(.262,.03),(.250,.07),(.205,.17),(.180,.21),(.172,.24)],3),26).en((0,ym,ZM)),'lona','brea',.02);P(aro(.178,.012,26,7).en((0,ym+.215,ZM)),'cabo','alq',soga=.012)
    for i,(x,z,d) in enumerate(((-.42,ZM-.32,1),(.42,ZM-.32,1))):P(torno(suave([(.052,-.05),(.066,-.03),(.066,.30),(.050,.36),(.048,.56),(.066,.62),(.066,.76),(.076,.78),(.076,.83),(.040,.88),(.056,.93),(.004,.97)],2),16).en((x,ym-.02,z)),'roble','regala',.04)
    P(caja((0,ym+.68,ZM-.32),(1.14,.10,.135),b=.024),'roble','regala',.03)
    for x in np.linspace(-.3,.3,5):cabilla(P,x,ym+.45,ZM-.32)
    for i,x in enumerate((-.3,-.15,.15,.3)):
        # vueltas del cabo en su cabilla y la aduja que cuelga
        for q in range(4):
            a=.040+.004*q;s=1 if q%2 else -1;y=ym+.68;P(tubo(curva([(x-s*.035,y+.075,ZM-.32-.045),(x,y+.02,ZM-.32-.085),(x+s*.035,y-.075,ZM-.32-.045),(x,y-.105,ZM-.32+.02),(x-s*.035,y-.075,ZM-.32-.05),(x,y+.0,ZM-.32-.088-.004*q),(x+s*.035,y+.072,ZM-.32-.045),(x,y+.10,ZM-.32+.025)],22),.0115,6),'cabo','cabo',.04,soga=.0115)
        madeja(P,x,ym+.665,ZM-.32-.105,.062,.40+.03*(i%2),4,g=.0115,ry=PI/2-.1+.2*(i%2))
def bitacora(P):
    y=float(yc(0,-5.55));z=-5.55
    P(caja((0,y+.03,z),(.64,.06,.42),b=.016),'roble','oscura')
    for sz in(-.145,.145):   # frentes de tablero con su cuarterón
        P(caja((0,y+.43,z+sz),(.44,.70,.024)),'roble','roble2',.02)
        for sx in(-.115,.115):P(caja((sx,y+.44,z+sz*1.10),(.165,.50,.022),b=.010),'roble','roble',.03)
        for sx in(-.115,.115):P(torno([(.013,0),(.017,.008),(.012,.018),(.002,.021)],12).en((sx*.35,y+.44,z+sz*1.10+(.011 if sz>0 else -.011)),rot(PI/2 if sz>0 else -PI/2)),'bronce','bronce')
    for sx in(-.235,.235):P(caja((sx,y+.43,z),(.024,.70,.28)),'roble','roble2',.02)
    for sx in(-.245,.245):
        for sz in(-.150,.150):P(torno(suave([(.030,0),(.034,.03),(.026,.06),(.030,.36),(.026,.66),(.034,.69),(.030,.72)],3),14).en((sx,y+.06,z+sz)),'roble','oscura')
    P(caja((0,y+.795,z),(.62,.045,.42),b=.018),'roble','oscura');moldura_c=None
    P(torno(suave([(.150,0),(.176,.012),(.172,.055),(.182,.085),(.178,.105),(.158,.112),(.146,.100),(.140,.055),(.140,.03)],2),40).en((0,y+.815,z)),'bronce','bronce',.02);P(torno([(.140,.0),(.140,.020),(.001,.021)],36).en((0,y+.825,z)),'liso','negro',0)
    for a in range(32):   # graduación en el aro
        t=a*PI/16;l=.012 if a%4 else .020;P(caja((math.sin(t)*.166,y+.9275,z+math.cos(t)*.166),(.004,.003,l),rot(0,t,0),.001),'liso','negro',0)
    P(caja((0,y+.915,z+.140),(.006,.03,.014),b=.002),'bronce','rojo')
    for s in(1,-1):   # lámparas de los lados
        P(caja((s*.335,y+.60,z),(.10,.030,.14),b=.008),'bronce','bronce');farol(P,s*.345,y+.625,z,.46,True);P(tubo(curva([(s*.27,y+.70,z),(s*.31,y+.82,z),(s*.345,y+.805,z)],8),.007,7),'bronce','bronce')
    with P.grupo('rosa'):   # la rosa de los vientos, que se mueve sola
        P(torno([(.001,0),(.128,.0),(.128,.004),(.001,.0045)],40).en((0,y+.862,z)),'liso','papel',0)
        for k in range(16):
            t=k*PI/8;l,w,c=((.115,.020,'rojo' if k==0 else 'azul') if k%4==0 else (.088,.015,'azul') if k%4==2 else (.060,.009,'ocre'));h=.8672+.0006*(3-(0 if k%4==0 else 1 if k%4==2 else 2))
            for s in(1,-1):P(cose([[(0,h_,l),(s*w,h_,.030),(0,h_,0)] for h_ in(0,.0008)]).en((0,y+h,z),rot(0,t,0)),'liso',c if s>0 or c=='ocre' else 'papel',0)
        P(aro(.122,.0015,40,5).en((0,y+.8665,z)),'liso','negro',0);P(torno(suave([(.010,0),(.010,.006),(.004,.012),(.001,.02)]),12).en((0,y+.866,z)),'bronce','bronce')
        f=[(0,.118),(.010,.103),(.004,.103),(.004,.094),(-.004,.094),(-.004,.103),(-.010,.103)];P(cose([[(a,q,b) for a,b in f] for q in(0,.0012)]).en((0,y+.8692,z)),'liso','negro',0)
def cornamusa(P,x,y,z,R=None,k=1.,mat='roble',col='claro'):
    R=np.eye(3) if R is None else R;c=A([x,y,z]);P(caja(c+R@A([0,.022*k,0]),(.075*k,.044*k,.19*k),R,.012*k),'roble','oscura')
    P(tubo([c+R@A(q)*k for q in([0,.071,-.172],[0,.078,-.165],[0,.083,-.12],[0,.080,-.06],[0,.075,0],[0,.080,.06],[0,.083,.12],[0,.078,.165],[0,.071,.172])],A([.007,.013,.020,.027,.031,.027,.020,.013,.007])*k,14),mat,col,.03)
    for s in(1,-1):clavo(P,c+R@A([0,.044,.075*s])*k,R@A([0,1.,0]),.010*k,.004*k)
def proa(P):
    y0=float(yd(6.05))
    for sx in(-.24,.24):P(barre([[sx,y0-.08,6.05],[sx,y0+.5,6.05],[sx,y0+.90,6.05]],redondo(.125,.15,.016),(0,0,1)),'roble','regala');P(torno(suave([(.070,0),(.084,.012),(.080,.03),(.004,.055)]),4).en((sx,y0+.90,6.05),rot(0,PI/4,0)),'roble','oscura')
    P(caja((0,y0+.82,6.05),(.84,.115,.165),b=.020),'roble','regala');P(caja((0,y0+.28,6.05),(.60,.10,.13),b=.016),'roble','regala')
    for sx in(-.72,.72):   # bitas del molinete, con su quijada de hierro
        P(caja((sx,ymz-.10,5.25),(.105,.78,.31),b=.022,n=2),'roble','regala');P(aro(.075,.018,20,7).en((sx+(-.056 if sx<0 else .056),ymz,5.25),rot(0,0,PI/2)),'hierro','hierro');P(torno([(.05,0),(.05,.02),(.02,.03)],14).en((sx+(-.05 if sx<0 else .05),ymz,5.25),rot(0,0,PI/2 if sx<0 else -PI/2)),'hierro','hierro2')
        P(barre([[sx,ymz-.42,5.42],[sx,ymz-.30,5.50],[sx,ymz-.15,5.42]],redondo(.09,.09,.01),(1,0,0)),'roble','oscura') if False else None
        P(caja((sx,ymz-.36,5.52),(.10,.24,.24),rot(-.75),.016),'roble','oscura')
    # linguete: el que no deja que vuelva atrás
    P(caja((0,ymz-.16,5.60),(.10,.62,.10),b=.014),'roble','oscura');P(caja((0,ymz+.08,5.50),(.035,.05,.22),rot(.5),.008),'hierro','hierro')
    with P.grupo('molinete'):
        with P.en((0,ymz,5.25)):
            Rz=rot(0,0,-PI/2);P(torno([(.125,-.66),(.150,-.645),(.150,-.12),(.168,-.105),(.168,.07),(.150,.085),(.150,.645),(.125,.66)],8).en((0,0,0),Rz),'roble','claro',.03)
            for x in(-.61,-.13,.10,.61):P(aro(.158 if abs(x)>.2 else .172,.012,24,6).en((x,0,0),Rz),'hierro','hierro')
            for x,t in((-.34,.5),(-.34,.5+PI/2),(.46,.5),(.46,.5+PI/2)):   # espeques
                d=A([0,math.cos(t),math.sin(t)]);c=A([x,0,0]);P(tubo([c-d*.60,c-d*.58,c-d*.35,c-d*.15,c+d*.15,c+d*.35,c+d*.58,c+d*.60],[.014,.021,.024,.031,.031,.024,.021,.014],12,(1,0,0)),'roble','claro',.06)
                for s in(1,-1):P(torno([(.026,0),(.040,.002),(.040,.014),(.030,.016)],12).en(c+d*s*.140,rot(t if s>0 else t+PI,0,0)),'hierro','hierro')
            q=[];n=30*5
            for k in range(n+1):t=k/30*2*PI;q.append((.02+.036*k/30*1.02-.10+.0,.150*0+math.cos(t)*(.168),math.sin(t)*(.168)))
            P(tubo(A(q)+A([.10+.02,0,0])*A([1,0,0]),.017,7,(1,0,0)),'cabo','cabo2',.05,soga=.017)
def canon(P,sg,z):
    x=sg*(media_d(z,.4)-.72);y=float(yc(x,z));R=rot(0,sg*PI/2,0);O=A([x,y,z]);pt=lambda a:O+R@A(a)
    with P.en(O,R):
        Rb=rot(PI/2);pf=[(.006,-.640),(.034,-.630),(.045,-.605),(.034,-.575),(.028,-.555),(.060,-.535),(.112,-.520),(.128,-.500),(.128,-.470),(.119,-.460),(.116,-.24),(.127,-.235),(.127,-.205),(.112,-.200),(.106,.0),(.103,.10),(.112,.105),(.112,.130),(.098,.135),(.080,.54),(.090,.55),(.090,.565),(.082,.575),(.098,.635),(.104,.675),(.094,.700),(.050,.705),(.044,.60),(.042,.45),(.001,.44)]
        P(torno(pf,26).en((0,.50,0),Rb),'hierro','negro',.02);P(tubo([(-.215,.48,-.02),(-.205,.48,-.02),(.205,.48,-.02),(.215,.48,-.02)],[.028,.036,.036,.028],14),'hierro','negro')
        P(caja((0,.618,-.42),(.030,.016,.05),b=.005),'bronce','bronce')   # oído
        for s in(-1,1):
            L=[(-.46,.02),(-.46,.17),(-.30,.17),(-.30,.25),(-.15,.25),(-.15,.36),(.02,.36),(.08,.46),(.20,.46),(.26,.40),(.27,.08),(.22,.08),(.18,.14),(.10,.14),(.06,.05),(-.26,.05),(-.30,.10),(-.40,.10),(-.42,.02)];L=L[::-1]
            P(cose([[(s*.150+d,b,a) for a,b in L] for d in(-.036,-.030,.030,.036)]),'pintada','rojo',.03)
            P(caja((s*.150,.515-.018,-.02),(.076,.020,.15),b=.006),'hierro','hierro')
            for zz,r in((.17,.105),(-.36,.090)):
                P(torno([(r*.35,-.040),(r*.90,-.036),(r,-.028),(r,.028),(r*.90,.036),(r*.35,.040)],22).en((s*.235,r,zz),rot(0,0,PI/2)),'roble','oscura');P(aro(r*.985,.008,24,6).en((s*.235,r,zz),rot(0,0,PI/2),(1,1,1)),'hierro','hierro')
                P(torno([(.030,.0),(.030,.055),(.016,.062)],12).en((s*.235,r,zz),rot(0,0,-s*PI/2)),'roble','oscura');P(caja((s*.284,r,zz),(.010,.10,.012),b=.003),'hierro','hierro')
            for zz,yy in((-.2,.15),(.12,.25)):clavo(P,(s*.186,yy,zz),(s,0,0),.016,.010)
            P(aro(.030,.007,16,6).en((s*.192,.30,.16),rot(0,0,PI/2)),'hierro','hierro')
        for zz,r in((.17,.105),(-.36,.090)):P(caja((0,r,zz),(.42,.075,.095),b=.010),'roble','oscura')
        P(caja((0,.30,-.38),(.13,.055,.26),rot(.10),.010),'roble','claro');P(torno([(.012,-.06),(.018,.0),(.018,.03)],10).en((0,.31,-.53),rot(PI/2)),'roble','claro')
        # braguero por la culata y aparejos a la amurada, con sus motones
        for s in(-1,1):
            soga(P,[(0,.50,-.612),(s*.07,.49,-.60),(s*.20,.36,-.56),(s*.33,.14,-.42),(s*.39,.05,-.10),(s*.41,.12,.26),(s*.41,.30,.56)],.019,'cabo',34)
            P(aro(.034,.009,18,7).en((s*.41,.33,.575),rot(PI/2)),'hierro','hierro')
            a=A([s*.215,.30,.14]);b=A([s*.36,.40,.56]);d=nz(b-a);motonera(P,a+d*.10,d,.72);motonera(P,b-d*.08,-d,.72)
            for o in(-.022,0,.022):P(tubo([a+d*.10+A([o,.0,0]),b-d*.08+A([o,.006,0])],.0065,5),'cabo','cabo',soga=.0065)
            soga(P,[a+d*.08,a+A([s*.05,-.16,-.06]),(s*.33,.018,-.02),(s*.37,.016,-.22),(s*.30,.016,-.30)],.0065,'cabo')
    # chillera con las balas
    xx=sg*(media_d(z)-.30);yy=float(yc(2.0,z));P(caja((xx,yy+.045,z+.75),(.20,.09,.44),b=.012),'roble','regala')
    for i in range(3):P(torno([(.047*math.sin(t),-.047*math.cos(t)) for t in np.linspace(.03,PI-.03,12)],16).en((xx,yy+.115,z+.75+(i-1)*.125)),'hierro','negro')
def pedrero(P,sg,z):
    c=A([sg*(media(z,float(yr(z))-.02)-.06),float(yr(z))+.076,z])
    with P.en(c,rot(0,sg*PI/2,0)):
        P(torno(suave([(.080,0),(.080,.014),(.050,.026),(.034,.05),(.028,.10),(.034,.115)],2),18).en((0,0,0)),'hierro','hierro')
        for s in(1,-1):P(tubo(curva([(0,.10,0),(s*.055,.13,0),(s*.062,.20,0),(s*.062,.262,0)],10),[.020]*3+[.016]*7,9),'hierro','hierro')
        P(tubo([(-.080,.262,0),(.080,.262,0)],.014,10),'bronce','bronce')
        P(torno([(.006,-.575),(.012,-.57),(.018,-.555),(.012,-.535),(.014,-.36),(.022,-.345),(.022,-.325),(.034,-.32),(.046,-.31),(.058,-.29),(.058,-.265),(.050,-.255),(.050,-.12),(.056,-.115),(.056,-.095),(.047,-.09),(.038,.24),(.045,.245),(.045,.262),(.039,.27),(.056,.385),(.056,.405),(.030,.408),(.026,.30),(.001,.29)],24).en((0,.262,0),rot(PI/2-.10)),'bronce','bronce',.02)
def cubo(P,x,y,z,agua=True,k=1.,ry=.3):
    n=14
    with P.en((x,y,z),ry=ry):
        for i in range(n):
            t=i*2*PI/n;P(cose([[(r*math.cos(t+d),h,r*math.sin(t+d)) for r,d in((a,-PI/n+.012),(a,PI/n-.012),(a-.016*k,PI/n-.012),(a-.016*k,-PI/n+.012))] for h,a in((0,.105*k),(.25*k,.138*k))]),'roble','claro',.10)
        P(torno([(.098*k,.012*k),(.100*k,.026*k),(.001,.027*k)],n).en((0,0,0)),'roble','roble')
        for h,a in((.055,.1145),(.195,.133)):P(anillo([(a*k-.006,(h-.012)*k),(a*k+.003,(h-.012)*k),(a*k+.006,(h+.012)*k),(a*k-.003,(h+.012)*k)],n*2),'hierro','hierro')
        w=np.linspace(0,PI,17);soga(P,[(.138*k*math.cos(q),.225*k+.155*k*math.sin(q)*.62,.10*k*math.sin(q)*1.05) for q in w],.0085,'cabo',22)
def barril(P,x,y,z,r=.28,h=.72,R=None,abierto=False,col='roble',ry=0.):
    """barril de duelas, con su tapa hundida, el tapón y seis aros"""
    n=18;R=rot(0,ry,0) if R is None else R;f=lambda k:r*(.82+.18*math.sin(PI*(.06+.88*k)));K=np.linspace(0,1,9)
    with P.en((x,y,z),R):
        for i in range(n):
            t=i*2*PI/n;g=PI/n-.010;F=[]
            for k in K:a=f(k);F.append([(a*math.cos(t-g),h*k,a*math.sin(t-g)),(a*1.004*math.cos(t),h*k,a*1.004*math.sin(t)),(a*math.cos(t+g),h*k,a*math.sin(t+g)),((a-.022)*math.cos(t+g),h*k,(a-.022)*math.sin(t+g)),((a-.022)*math.cos(t-g),h*k,(a-.022)*math.sin(t-g))])
            P(cose(F),'roble',col,.13)
        P(torno([(f(k)-.012,h*k) for k in np.linspace(.09,.78 if abierto else .90,7)],n),'brea','brea',0)
        for hy,s in((h-.030,1),(.030,-1)):
            if abierto and s>0:continue
            for i in range(4):
                a=-1+.5*i;x0,x1=a*(f(1)-.02),(a+.5)*(f(1)-.02);rr=f(1)-.018;w=np.linspace(x0+.0015,x1-.0015,6);S=[(q,math.sqrt(max(rr*rr-q*q,1e-5))) for q in w];pol=S+[(q,-b) for q,b in S[::-1]];P(cose([[(q,hy+d,b) for q,b in pol] for d in(-.009,.009)]),'roble','forro' if col!='claro' else 'claro',.09)
        for k in(.045,.13,.30,.70,.87,.955):
            w=.017 if k in(.045,.955) else .015;P(anillo([(f(k-w)-.008,h*(k-w)),(f(k-w)+.0055,h*(k-w)),(f(k+w)+.0055,h*(k+w)),(f(k+w)-.008,h*(k+w))],30),'hierro','hierro',.05)
        P(torno(suave([(.024,-.01),(.026,.008),(.020,.016),(.002,.018)]),12).en((0,h/2,f(.5)),rot(PI/2)),'roble','claro')
def cubierta(P):
    with P.grupo('cubierta'):
        tablas(P);escotillas(P);palo_pie(P);bitacora(P);proa(P)
        # dos cañones, uno por banda, y van sueltos: se cargan a mano (arte/canones). Las portas de proa, cerradas (valravnx, 1 ene 2027)
        if LISO:
            for z,_ in PORT:
                for sg in(1,-1):argollas(P,sg,z)
        for sx in(-1,1):cornamusa(P,sx*1.55,float(yc(1.55,-6.95)),-6.95,None,1.25)
        # barra de la escota mayor, de banda a banda
        y=float(yr(-7.6))-.12;P(tubo(curva([(-1.45,y-.42,-7.75),(-1.42,y-.06,-7.75),(-1.30,y+.02,-7.75),(0,y+.035,-7.75),(1.30,y+.02,-7.75),(1.42,y-.06,-7.75),(1.45,y-.42,-7.75)],44),.026,12,(0,0,1)),'hierro','hierro')
        for s in(1,-1):P(torno([(.07,0),(.07,.012),(.04,.03)],16).en((s*1.45,float(yc(1.45,-7.75))-.0,-7.75)),'hierro','hierro');P(tubo([(s*1.45,float(yc(1.45,-7.75)),-7.75),(s*1.45,y-.41,-7.75)],.026,12,(0,0,1)),'hierro','hierro')
        # chimenea del fogón, donde estaba el barril: hierro, sombrerete de cobre
        if not LISO:enseres(P)
        cabilleros(P)
    with P.grupo('casco'):
        for sg in(1,-1):
            for z in(-6.4,6.0) if not LISO else ():pedrero(P,sg,z)
            for z in(-7.5,7.1):cornamusa(P,sg*(media(z,float(yr(z))-.02)-.06),float(yr(z))+.075,z,None,1.75)
def enseres(P):
    """lo que pone quien vive a bordo: chimenea, agua, cubos y cabos adujados"""
    x,z=-1.55,2.45;y=float(yc(x,z));P(torno(suave([(.255,0),(.262,.02),(.250,.055),(.19,.062)],2),28).en((x,y-.008,z)),'cobre','cobre');P(torno([(.085,-.12),(.092,.02),(.092,.52),(.080,.52),(.080,.02)],22).en((x,y,z)),'hierro','negro')
    for h in(.10,.34):P(aro(.094,.009,24,6).en((x,y+h,z)),'hierro','hierro')
    for a in(.5,2.6,4.7):P(tubo([(x+.09*math.cos(a),y+.48,z+.09*math.sin(a)),(x+.095*math.cos(a),y+.62,z+.095*math.sin(a))],.007,6),'hierro','hierro')
    P(torno(suave([(.150,.595),(.158,.605),(.150,.625),(.10,.675),(.05,.705),(.03,.715),(.034,.735),(.004,.75)],2),24).en((x,y,z)),'cobre','cobre')
    for a in(.9,2.5,4.0,5.6):P(tubo([(x+.10*math.cos(a),y+.33,z+.10*math.sin(a)),(x+.235*math.cos(a),y+.03,z+.235*math.sin(a))],.006,6),'hierro','hierro')
    # tina del agua con su cazo, y cubos
    barril(P,1.40,float(yc(1.4,2.45)),2.45,.25,.52,None,True,'claro',.4);P(torno([(.205,.0),(.205,.01),(.001,.011)],24).en((1.40,float(yc(1.4,2.45))+.43,2.45)),'vidrio','azul',0);P.p[-1]=(*P.p[-1][:6],.25)
    P(torno([(.050,0),(.055,.004),(.060,.055),(.056,.055),(.050,.010),(.001,.009)],16).en((1.30,float(yc(1.4,2.45))+.515,2.60),rot(.2,0,.25)),'cobre','cobre');P(tubo([(1.33,float(yc(1.4,2.45))+.55,2.64),(1.52,float(yc(1.4,2.45))+.60,2.42),(1.62,float(yc(1.4,2.45))+.585,2.30)],[.010,.009,.012],8),'roble','claro')
    cubo(P,1.72,float(yc(1.72,1.98)),1.98);cubo(P,1.98,float(yc(1.98,2.28)),2.24,k=.92,ry=1.4)
    for a in((-1.85,1.40,.24,4),(1.95,-.35,.20,3),(-1.2,6.75,.18,2),(1.22,-7.0,.23,3),(-1.92,-.9,.19,2),(1.1,6.75,.17,2)):aduja(P,*a)
    # palanquetas de respeto: bichero, remos y un botalón trincados junto a la amurada de babor
    for k,(o,z0,z1,r_) in enumerate(((.47,-1.55,2.55,.026),(.40,-1.75,2.35,.022))):
        pass
def cabilleros(P):
    # cabilleros de la amurada con sus cabos
    for z0,z1 in((-.15,1.75),):
        for s in(1,-1):
            q=np.linspace(z0,z1,8);p=A([[s*(media_d(z,.55)-.165),float(yd(z))+.55,z] for z in q]);P(barre(p,redondo(.13,.055,.014)),'roble','regala',.03)
            for i,z in enumerate((.10,.45,.80,1.15,1.50)):
                x=s*(media_d(z,.55)-.185);yb=float(yd(z))+.55;cabilla(P,x,yb-.23,z)
                if i!=2:madeja(P,x-s*.075,yb-.03,z,.058,.36+.04*(i%2),4,g=.011,ry=PI/2*0+s*.06*i);P(tubo(curva([(x-s*.03,yb+.05,z-.03),(x-s*.045,yb-.0,z),(x-s*.03,yb-.06,z+.03),(x+s*.02,yb-.08,z),(x-s*.03,yb-.06,z-.03),(x-s*.05,yb+.0,z+.004),(x-s*.03,yb+.05,z+.03),(x+s*.02,yb+.08,z)],22),.011,6),'cabo','cabo',soga=.011)
    # cáncamos: caña atada, escotas y brandales
    for x,z,h in((1.98,-6.42,2.56),(-1.98,-6.42,2.56)):P(aro(.030,.008,18,7).en((x+.02*np.sign(x),h,z),rot(0,0,PI/2)),'hierro','hierro');P(torno([(.030,0),(.030,.008),(.012,.012)],12).en((x+.065*np.sign(x),h-.0,z),rot(0,0,PI/2*np.sign(x))),'hierro','hierro')
def argollas(P,sg,z):
    """donde irá un cañón: los cuatro cáncamos del costado, donde se hacen firmes el braguero y los aparejos"""
    for e in(-.52,.52):
        for h,r in((.33,.036),(.52,.030)):
            n=A([-sg,0,0]);p=A([sg*(media_d(z+e,h)-.106),float(yd(z+e))+h,z+e]);P(caja(p+n*.004,(.014,.105,.105),None,.004),'hierro','hierro');P(torno([(.016,0),(.016,.030),(.006,.036)],10).en(p,rot(0,0,sg*PI/2)),'hierro','hierro2');P(aro(r,.0085,20,8).en(p+n*.034-A([0,r*.86,0]),rot(0,0,PI/2)),'hierro','hierro')
