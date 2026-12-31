"""Las cubiertas de la fragata: tablazón calafateada, escotillas, cabillero, molinete, bitácora, artillería y lo que rueda por ahí."""
from casco import *
LUC=(-.55,.55,-14.05,-12.85);ym=float(yc(0,ZM));ZMO=13.05;ymz=float(yf(0,ZMO))+.44;ZBI=14.35;ZCA=-.10;LBA=1.10;BIT=(0.,-7.62);PRO=POP   # LBA: largo de las barras; BIT: bitácora
def curva_llave(P,p,a,b,col='costilla',g=.09,l=.34):
    """curva: refuerzo en L entre dos direcciones"""
    p=A(p,float);a=nz(a);b=nz(b);q=[p+a*l*(1-t)**1.6+b*l*t**1.6 for t in np.linspace(0,1,9)];n=np.cross(a,b);F=[]
    for k,c in enumerate(q):
        w=.045+.05*math.sin(PI*k/8);d=nz(c-p)
        F.append([c-n*g/2+d*w*.4,c+n*g/2+d*w*.4,p+(c-p)*.12+n*g/2-0*d,p+(c-p)*.12-n*g/2])
    P(cose(F),'roble',col,.08)
def tablas(P,zA,zB,semi,HU,baos,sem=3,imb=()):
    """tablazón de una cubierta: de zA a zB, con media manga semi(z) y los huecos HU"""
    an=.165;r=np.random.default_rng(sem);cl=[];zs=np.linspace(zA,zB,800);SM=A([semi(z) for z in zs])
    for c in np.arange(-28,29)*an:   # hasta el costado: la batería pasa de 4,3 m por banda
        ok=SM>abs(c)-an*.2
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
                        lim=semi(z);l=max(min(c-h,lim),-lim);k=max(min(c+h,lim),-lim)
                        if k-l<.02:m=(l+k)/2;l,k=m-.01,m+.01
                        if ju:R.append([(l,yc(l,z)-.045,z),(l,yc(l,z)-.014,z),(k,yc(k,z)-.014,z),(k,yc(k,z)-.045,z)])
                        else:e=min(ch,(k-l)*.3);R.append([(l,yc(l,z)-.03,z),(l,yc(l,z)-.004,z),(l+e,yc(l,z),z),(k-e,yc(k,z),z),(k,yc(k,z)-.004,z),(k,yc(k,z)-.03,z)])
                    P(cose(R),'brea' if ju else 'cubierta','brea' if ju else 'cub',0 if ju else .09)
                for z in [s0+.05,s1-.05]+[z for z in baos if s0+.15<z<s1-.15]:
                    if abs(c)<semi(z)-.13:
                        for d in(-.042,.042):cl.append((c+d,z))
    for x,z in cl:P(torno([(.0105,-.003),(.0105,.0006),(.004,.0009)],6).en((x,float(yc(x,z)),z),rot(0,x*50,0)),'roble','roble2',.12)
    zz=np.linspace(zA+.02,zB-.25,80);ambos(P,cose([[(max(semi(z)+.03-o,.02),float(yc(max(semi(z)-.18,0),z))+h,z) for o,h in((0,-.05),(0,.095),(.10,.086),(.17,.050),(.255,.016),(.26,-.05))] for z in zz]),'roble','regala',.05)
    for z in imb:   # imbornales de plomo
        x=semi(z)-.05;ambos(P,aro(.045,.014,16,6).en((x,float(yc(x,z))+.066,z),rot(0,0,.42)),'hierro','plomo');ambos(P,torno([(.042,.0),(.0,.003)],16).en((x,float(yc(x,z))+.066,z),rot(0,0,.42)),'liso','negro',0)
    for z in baos:
        w=semi(z)-.02;tr=[(-w,w)]
        for x0,x1,a,b in HU:
            if a-.08<z<b+.08:tr=[(-w,x0-.06),(x1+.06,w)]
        for a,b in tr:
            if b-a>.2:P(barre([[x,float(yc(x,z))-.115,z] for x in np.linspace(a,b,7)],redondo(.14,.14,.014),(0,1,0)),'roble','costilla',.05)
S1=lambda z:max(media_d(z)-.12,0) if z>-15.95 else 0
S2=lambda z:media(z,float(yr(z))+.95)-.20
S3=lambda z:max(media(z,float(yr(z))+.85)-.20,0)
BAO1=np.r_[np.arange(-15.3,-10.2,.95),-9.9,-7.42,-6.5,-5.55,-4.6,-3.65,-2.7,-1.9,-.85,.1,.9,3.72,4.5,7.1,np.arange(8.05,15.6,.95)];BAO2=np.r_[-15.1,-14.2,-12.7,-11.6,-10.4,-9.4,-8.5,-7.6,-6.7,-5.8];BAO3=np.r_[9.6,10.5,11.9,12.8,13.7,14.6,15.4]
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
def bala(P,x,y,z,r=.052):P(torno([(r*math.sin(t),-r*math.cos(t)) for t in np.linspace(.03,PI-.03,12)],16).en((x,y,z)),'hierro','negro')
def enjaretado(P,x0,x1,z0,z1,y,nx,nz_):
    for x in np.linspace(x0+.05,x1-.05,nx):P(caja((x,y,(z0+z1)/2),(.052,.05,z1-z0-.03),b=.007),'roble','claro',.08)
    for z in np.linspace(z0+.06,z1-.06,nz_):P(caja(((x0+x1)/2,y+.022,z),(x1-x0-.02,.036,.050),b=.007),'roble','claro',.08)
def escotillas(P):
    brazola(P,ESC_,.16,(2,));brazola(P,BOD,.30);brazola(P,PRO,.20,(3,));zb=(BOD[2]+BOD[3])/2;y=float(yc(0,zb))+.275;W=BOD[1]
    # la mitad de popa va cubierta con cuarteles; la de proa, abierta para la estiba, con sus cuarteles apilados al lado
    c=BOD[2]+.95;m=7
    for k in range(m):
        a=-W+2*W*k/m;b=-W+2*W*(k+1)/m
        P(caja(((a+b)/2,y,(BOD[2]+c)/2),(b-a-.006,.055,c-BOD[2]-.02),b=.010),'roble','claro',.10)
    for z in(BOD[2]+.28,c-.28):P(caja((0,y+.045,z),(2*W-.12,.040,.11),b=.010),'roble','roble2',.05);[clavo(P,(x,y+.065,z),(0,1,0),.013,.005) for x in np.linspace(-W+.16,W-.16,16)]
    for s in(1,-1):
        for z in(BOD[2]+.42,c-.42):P(aro(.045,.010,20,7).en((s*.55,y+.052,z),rot(PI/2,.3*s,0)),'hierro','hierro')
    P(barre([[-W,y-.04,c],[0,y-.04,c],[W,y-.04,c]],redondo(.12,.13,.014),(0,1,0)),'roble','oscura')
    for k in range(3):P(caja((-W-.02+.012*k*0,float(yc(W,c+.9))+.035+.062*k,0),(.01,.01,.01)),'roble','claro') if False else None
    # el encerado, enrollado contra la brazola de popa, y las cuñas que lo sujetan
    z=BOD[2]+.02;P(barre(curva([(-W+.06,y+.095,z),(-.5,y+.10,z+.012),(.4,y+.094,z),(W-.06,y+.10,z+.01)],22),[(.075*math.cos(t)*(1+.10*math.sin(5*t)),.060*math.sin(t)*(1+.1*math.cos(3*t))) for t in np.arange(16)*2*PI/16]),'lona','brea',.03)
    for x in np.linspace(-W+.3,W-.3,5):P(aro(.076,.006,18,6).en((x,y+.098,z+.005),rot(0,0,PI/2)),'cabo','cabo2',.05,soga=.006)
    for s in(1,-1):
        for z in np.linspace(BOD[2]+.2,BOD[3]-.2,6):P(caja((s*(W+.105),y-.10,z),(.030,.14,.075),rot(0,0,s*.10),.006),'roble','claro',.08);P(caja((s*(W+.122),y-.13,z+.065),(.022,.05,.05),b=.005),'hierro','hierro')
    # barandilla de la escala grande: balaustres torneados, pasamanos y guardamancebos
    pf=suave([(.045,0),(.050,.02),(.045,.17),(.028,.21),(.026,.25),(.040,.38),(.034,.52),(.022,.62),(.030,.70),(.042,.745),(.030,.78),(.040,.84)],3);a,b=ESC_[2],ESC_[3]
    for sx in(-.58,.58):
        for z in np.linspace(a+.05,b+.03,6):P(torno(pf,14).en((sx,float(yc(sx,z))-.02,z)),'roble','regala',.05)
        P(barre([[sx,float(yc(sx,z))+.85,z] for z in np.linspace(a-.05,b+.09,7)],redondo(.092,.056,.022,2)),'roble','claro',.03);P(torno(suave([(.02,-.05),(.05,-.02),(.058,.02),(.03,.055),(.004,.06)]),14).en((sx,float(yc(sx,a))+.90,a+.01)),'roble','claro')
    P(barre([[x,float(yc(0,b))+.85,b+.03] for x in np.linspace(-.62,.62,5)],redondo(.092,.056,.022,2)),'roble','claro',.03)
    for x in(-.2,.2):P(torno(pf,14).en((x,float(yc(x,b))-.02,b+.03)),'roble','regala',.05)
    # bajada de proa: tapa levantada hacia proa... la boca queda a proa, y a popa el respaldo de la tapa
    z=PRO[2]-.05;y=float(yc(0,z))
    for k in range(4):P(caja(((k-1.5)*.245,y+.62,z-.06),(.240,.86,.035),rot(-.10),.008),'roble','claro',.08)
    for h in(.36,.88):P(caja((0,y+h,z-.095+.026*0),(.94,.07,.028),rot(-.10),.008),'roble','roble2');
    for s in(1,-1):P(caja((s*.32,y+.30,z-.035),(.05,.26,.010),rot(-.05),.004),'hierro','hierro')
    for s in(1,-1):
        pt=[(s*.52,float(yc(.5,PRO[2]))+.86,PRO[2]+.02),(s*.52,float(yc(.5,(PRO[2]+PRO[3])/2))+.64,(PRO[2]+PRO[3])/2),(s*.52,float(yc(.5,PRO[3]))+.84,PRO[3]+.02)];soga(P,pt,.013,'cabo',14)
        for z_ in(PRO[2]+.02,PRO[3]+.02):P(tubo([(s*.52,float(yc(.5,z_))-.02,z_),(s*.52,float(yc(.5,z_))+.88,z_)],.016,10,(0,0,1)),'hierro','hierro');P(torno([(.020,0),(.026,.012),(.020,.03),(.002,.036)],12).en((s*.52,float(yc(.5,z_))+.87,z_)),'bronce','bronce')
def lumbrera(P):
    """claraboya de la cámara, encima del alcázar (se llama ya dentro de P.en((0,MESETA,0)))"""
    brazola(P,LUC,.28);zc=(LUC[2]+LUC[3])/2;l=LUC[3]-LUC[2];y=float(yc(0,zc))+.31
    for s in(1,-1):
        R=rot(0,0,-s*.42);c=A([s*.225,y+.10,zc]);P(caja(c,(.44,.016,l),R),'vidrio','negro',0);P.p[-1]=('lumbre',*P.p[-1][1:6],.25)
        for z in np.linspace(LUC[2],LUC[3],4):P(caja((s*.225,y+.108,z),(.52,.046,.045),R,.010),'roble','regala')
        for u in(-.230,.230):P(caja(c+R@A([s*u,.008,0]),(.055,.052,l+.08),R,.010),'roble','regala')
        P(caja(c+R@A([0,.004,0]),(.018,.026,l),R,.005),'roble','regala')
        for z in np.linspace(LUC[2]+.1,LUC[3]-.1,8):P(tubo([c+R@A([-.20,.040,z-zc]),c+R@A([.20,.040,z-zc])],.006,7),'bronce','bronce')
    P(tubo([(0,y+.205,LUC[2]-.04),(0,y+.205,LUC[3]+.04)],.030,10),'roble','regala')
    for z in(LUC[2]+.01,LUC[3]-.01):P(cose([[(-.42,y-.03,z+d),(.42,y-.03,z+d),(.0,y+.17,z+d)] for d in(-.02,.02)]),'roble','regala')
def cabilla(P,x,y,z):P(torno([(.014,0),(.020,.03),(.020,.17),(.034,.27),(.036,.30),(.030,.34),(.032,.40),(.036,.43),(.026,.47),(.010,.485)],18).en((x,y,z)),'roble','oscura',.05)
def madeja(P,x,y,z,r=.10,l=.34,n=5,s=1,g=.013,ry=0.):
    """aduja colgada de su cabilla"""
    q=[]
    for k in range(n*18+1):
        t=k/18*2*PI;d=(k/18-n/2)*g*1.75;w=r*(1+.10*math.sin(k*.35));q.append((w*math.sin(t),-l/2+l/2*math.cos(t)+.02*math.sin(k*.2),d+.004*math.sin(t*2)))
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
def palo_pie(P,ZM=ZM,barra=1,k=1.):
    ym=float(yc(0,ZM))
    P(torno(suave([(.31,0),(.315,.035),(.29,.055),(.25,.06)],2),28).en((0,ym-.02,ZM),None,(k,1,k)),'roble','oscura');P(torno(suave([(.262,.03),(.250,.07),(.205,.17),(.180,.21),(.172,.24)],3),26).en((0,ym,ZM),None,(k,1,k)),'lona','brea',.02);P(aro(.178*k,.012,26,7).en((0,ym+.215,ZM)),'cabo','alq',soga=.012)
    if not barra:return
    for i,(x,z,d) in enumerate(((-.42,ZM-.32,1),(.42,ZM-.32,1))):P(torno(suave([(.052,-.05),(.066,-.03),(.066,.30),(.050,.36),(.048,.56),(.066,.62),(.066,.76),(.076,.78),(.076,.83),(.040,.88),(.056,.93),(.004,.97)],2),16).en((x,ym-.02,z)),'roble','regala',.04)
    P(caja((0,ym+.68,ZM-.32),(1.14,.10,.135),b=.024),'roble','regala',.03)
    for x in np.linspace(-.3,.3,5):cabilla(P,x,ym+.45,ZM-.32)
    for i,x in enumerate((-.3,-.15,.15,.3)):
        # vueltas del cabo en su cabilla y la aduja que cuelga
        for q in range(4):
            a=.040+.004*q;s=1 if q%2 else -1;y=ym+.68;P(tubo(curva([(x-s*.035,y+.075,ZM-.32-.045),(x,y+.02,ZM-.32-.085),(x+s*.035,y-.075,ZM-.32-.045),(x,y-.105,ZM-.32+.02),(x-s*.035,y-.075,ZM-.32-.05),(x,y+.0,ZM-.32-.088-.004*q),(x+s*.035,y+.072,ZM-.32-.045),(x,y+.10,ZM-.32+.025)],22),.0115,6),'cabo','cabo',.04,soga=.0115)
        madeja(P,x,ym+.665,ZM-.32-.105,.062,.40+.03*(i%2),4,g=.0115,ry=PI/2-.1+.2*(i%2))
def bitacora(P):
    y=0.;z=0.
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
    ymz=float(yc(0,ZMO))+.44;y0=float(yd(ZBI))
    for sx in(-.24,.24):P(barre([[sx,y0-.08,ZBI],[sx,y0+.5,ZBI],[sx,y0+.90,ZBI]],redondo(.125,.15,.016),(0,0,1)),'roble','regala');P(torno(suave([(.070,0),(.084,.012),(.080,.03),(.004,.055)]),4).en((sx,y0+.90,ZBI),rot(0,PI/4,0)),'roble','oscura')
    P(caja((0,y0+.82,ZBI),(.84,.115,.165),b=.020),'roble','regala');P(caja((0,y0+.28,ZBI),(.60,.10,.13),b=.016),'roble','regala')
    for sx in(-1.02,1.02):   # bitas del molinete, con su quijada de hierro
        P(caja((sx,ymz-.10,ZMO),(.105,.78,.31),b=.022,n=2),'roble','regala');P(aro(.075,.018,20,7).en((sx+(-.056 if sx<0 else .056),ymz,ZMO),rot(0,0,PI/2)),'hierro','hierro');P(torno([(.05,0),(.05,.02),(.02,.03)],14).en((sx+(-.05 if sx<0 else .05),ymz,ZMO),rot(0,0,PI/2 if sx<0 else -PI/2)),'hierro','hierro2')
        P(barre([[sx,ymz-.42,ZMO+.17],[sx,ymz-.30,ZMO+.25],[sx,ymz-.15,ZMO+.17]],redondo(.09,.09,.01),(1,0,0)),'roble','oscura') if False else None
        P(caja((sx,ymz-.36,ZMO+.27),(.10,.24,.24),rot(-.75),.016),'roble','oscura')
    # linguete: el que no deja que vuelva atrás
    P(caja((0,ymz-.16,ZMO+.35),(.10,.62,.10),b=.014),'roble','oscura');P(caja((0,ymz+.08,ZMO+.25),(.035,.05,.22),rot(.5),.008),'hierro','hierro')
    with P.grupo('molinete'):
        with P.en((0,ymz,ZMO)):
            Rz=rot(0,0,-PI/2);P(torno([(.130,-.96),(.160,-.945),(.160,-.12),(.180,-.105),(.180,.07),(.160,.085),(.160,.945),(.130,.96)],8).en((0,0,0),Rz),'roble','claro',.03)
            for x in(-.90,-.13,.10,.90):P(aro(.168 if abs(x)>.2 else .184,.012,24,6).en((x,0,0),Rz),'hierro','hierro')
            for x,t in((-.68,.5),(-.68,.5+PI/2),(.74,.5),(.74,.5+PI/2)):   # espeques
                d=A([0,math.cos(t),math.sin(t)]);c=A([x,0,0]);P(tubo([c-d*.60,c-d*.58,c-d*.35,c-d*.15,c+d*.15,c+d*.35,c+d*.58,c+d*.60],[.014,.021,.024,.031,.031,.024,.021,.014],12,(1,0,0)),'roble','claro',.06)
                for s in(1,-1):P(torno([(.026,0),(.040,.002),(.040,.014),(.030,.016)],12).en(c+d*s*.140,rot(t if s>0 else t+PI,0,0)),'hierro','hierro')
            q=[];n=30*5
            for k in range(n+1):t=k/30*2*PI;q.append((.02+.036*k/30*1.02-.10+.0,.150*0+math.cos(t)*(.178),math.sin(t)*(.178)))
            P(tubo(A(q)+A([.10+.02,0,0])*A([1,0,0]),.017,7,(1,0,0)),'cabo','cabo2',.05,soga=.017)
EC=1.22
def sitio_canon(sg,z,alc=0):x=sg*((media(z,float(yr(z))+1.35)-.16 if alc else media_d(z,.4))-.62);return A([x,float((yq if alc else yc)(x,z)),z])
TODOS=[(z,0) for z in CANON_Z]+[(z,1) for z in CANON_A]
FR=(.62-.10)/EC
def canon(P):
    """una sola pieza, con el origen en su sitio y la boca hacia +z: el juego la repite en las veinticuatro portas"""
    O=A([0,0,0.]);R=np.eye(3);fr=FR
    with P.grupo('canon'),P.en(O,R,0.,EC):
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
    # lo que lo sujeta al costado: braguero por la culata y aparejos con sus motones
    with P.grupo('braga'),P.en(O,R,0.,EC):
        for s in(-1,1):
            soga(P,[(0,.50,-.612),(s*.07,.49,-.60),(s*.20,.36,-.56),(s*.33,.14,-.42),(s*.39,.05,-.10),(s*.40,.12,min(.24,fr-.14)),(s*.40,.30,fr-.02)],.019,'cabo',34)
            P(aro(.034,.009,18,7).en((s*.40,.33,fr),rot(PI/2)),'hierro','hierro')
            a=A([s*.215,.30,.14]);b=A([s*.36,.40,fr-.01]);d=nz(b-a);motonera(P,a+d*.10,d,.72);motonera(P,b-d*.08,-d,.72)
            for o in(-.022,0,.022):P(tubo([a+d*.10+A([o,.0,0]),b-d*.08+A([o,.006,0])],.0065,5),'cabo','cabo',soga=.0065)
            soga(P,[a+d*.08,a+A([s*.05,-.16,-.06]),(s*.33,.018,-.02),(s*.37,.016,-.22),(s*.30,.016,-.30)],.0065,'cabo')
def herramientas(P,sg,z):
    """lo que pide cargar: lanada, atacador, sacatrapos y cuchara en su percha, y el cubo de agua al lado de la boca"""
    if sg>0 or z<8:
        zc=.70 if CANON_Z.index(z)%2 else -.70
        if z not in(-2.70,-5.60):xx=sg*(media_d(z+zc)-.42);cubo(P,xx,float(yc(xx,z+zc)),z+zc,k=.95,ry=z)
    if z in(-7.95,6.80):mecha_(P,sg,z-.72 if z<0 else z+.74)
    if z not in(-10.45,1.90,4.35):return
    z0,z1=(z+.52,z+1.93);xw=lambda q,h:sg*(media_d(q,h)-.215)
    for q in(z0+.18,z1-.18):
        for h in(.24,.36,.48):P(tubo(curva([(xw(q,h)+sg*.09,float(yd(q))+h,q),(xw(q,h)-sg*.005,float(yd(q))+h-.015,q),(xw(q,h)-sg*.045,float(yd(q))+h+.035,q)],7),.010,7),'hierro','hierro')
        P(caja((xw(q,.36)+sg*.085,float(yd(q))+.36,q),(.03,.34,.07),b=.008),'roble','regala')
    for i,h in enumerate((.24,.36,.48)):
        a=A([xw(z0+.02,h)-sg*.012,float(yd(z0))+h+.012,z0+.02]);b=A([xw(z1-.02,h)-sg*.012,float(yd(z1))+h+.012,z1-.02]);d=nz(b-a);u=nz(np.cross(d,[0,1.,0]));Rm=np.stack([u,d,np.cross(u,d)],1);L=np.linalg.norm(b-a)
        P(tubo([a,(a+b)/2,b],.0155,10),'roble','claro',.05)
        if i==0:P(torno(suave([(.012,-.04),(.050,-.03),(.056,.05),(.056,.18),(.048,.25),(.016,.26)],3),16).en(a,Rm),'lana','blanco',.04);P(torno([(.030,-.05),(.046,-.045),(.046,.05),(.020,.06)],14).en(b-d*.05,Rm),'roble','oscura')
        if i==1:P(torno([(.030,-.06),(.048,-.055),(.048,.075),(.022,.09)],16).en(a+d*.05,Rm),'roble','oscura');t=np.linspace(0,3.2*2*PI,40);P(tubo([b+d*(.0+.13*k/39)+u*math.cos(w)*.026+np.cross(u,d)*math.sin(w)*.026 for k,w in enumerate(t)],.005,6),'hierro','hierro')
        if i==2:
            G=[[a+d*(-.04+.34*q)+u*math.cos(w)*.042+np.cross(u,d)*math.sin(w)*.042 for w in np.linspace(-1.9,1.9,11)] for q in np.linspace(0,1,8)];P(lamina(A(G),.004),'cobre','cobre',.02);P(torno([(.020,-.02),(.044,-.012),(.044,.02),(.018,.03)],14).en(a+d*.31,Rm),'roble','oscura')
def mecha_(P,sg,zt):
    """tina de la mecha, con la mecha encendida en su botafuego"""
    x=sg*(media_d(zt)-.36);y=float(yc(x,zt));barril(P,x,y,zt,.15,.34,None,True,'claro',.4);P(torno([(.12,0),(.12,.01),(.001,.02)],16).en((x,y+.26,zt)),'liso','ocre',.05)
    for k in(0,1):e=A([x+(-.05+.10*k),y+.24,zt]);f=e+A([sg*-.03+.03*k,.52,.05-.10*k]);P(tubo([e,(e+f)/2,f],.0105,8,(0,0,1)),'roble','oscura');P(tubo(curva([f-A([0,.14,0])+A([.016,0,0]),f-A([.016,.06,0]),f+A([.010,.01,0]),f+A([0,.05,.012])],10),.007,6),'cabo','cabo2');P(torno([(.001,-.006),(.008,0),(.001,.009)],7).en(f+A([0,.055,.012])),'luz','rojo',0)
def pedrero(P,sg,z):
    c=A([sg*(media(z,float(yr(z))+HA)-.08),float(yr(z))+HA+.075,z])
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
CHI=(.38,9.72);TINA=(-2.62,-1.42);AMA=dict(popa=(-12.55,HA+.075),proa=(13.35,HC+.075))   # chimenea, tina, y cornamusas de amarre (z, alto sobre la regala)
PASO=(-1.9,-6.75)                    # por aquí se sube la pólvora desde su pañol
def trampilla(P):
    x,z=PASO;y=float(yc(x,z))
    for q in(-.215,.215):P(caja((x+q,y+.012,z),(.05,.07,.48),b=.010),'roble','oscura');P(caja((x,y+.012,z+q),(.38,.07,.05),b=.010),'roble','oscura')
    for k in range(3):P(caja((x+(k-1)*.126,y+.022,z),(.122,.030,.375),b=.006),'roble','claro',.08)
    for q in(-.11,.11):P(caja((x+q*0,y+.040,z+q),(.36,.008,.034),b=.003),'cobre','cobre')
    P(aro(.034,.007,18,7).en((x+.02,y+.050,z)),'cobre','cobre')
def chimenea(P,x,z):
    y=float(yc(x,z));P(torno(suave([(.255,0),(.262,.02),(.250,.055),(.19,.062)],2),28).en((x,y-.008,z)),'cobre','cobre');P(torno([(.085,-.12),(.092,.02),(.092,.62),(.080,.62),(.080,.02)],22).en((x,y,z)),'hierro','negro')
    for h in(.10,.40):P(aro(.094,.009,24,6).en((x,y+h,z)),'hierro','hierro')
    for a in(.5,2.6,4.7):P(tubo([(x+.09*math.cos(a),y+.58,z+.09*math.sin(a)),(x+.095*math.cos(a),y+.72,z+.095*math.sin(a))],.007,6),'hierro','hierro')
    P(torno(suave([(.150,.695),(.158,.705),(.150,.725),(.10,.775),(.05,.805),(.03,.815),(.034,.835),(.004,.85)],2),24).en((x,y,z)),'cobre','cobre')
    for a in(.9,2.5,4.0,5.6):P(tubo([(x+.10*math.cos(a),y+.38,z+.10*math.sin(a)),(x+.235*math.cos(a),y+.03,z+.235*math.sin(a))],.006,6),'hierro','hierro')
def beques(P):
    """los asientos de proa, uno por banda, con su tapa"""
    for s in(1,-1):
        x=s*.44;z=17.95;y=3.40
        for q in(-.20,.20):P(caja((x,y+.20,z+q),(.44,.40,.035),b=.010),'roble','roble2',.05);P(caja((x+q,y+.20,z),(.035,.40,.40),b=.010),'roble','roble2',.05)
        for q in(-1,1):P(caja((x+q*.175,y+.413,z),(.120,.030,.46),b=.010),'roble','claro',.06);P(caja((x,y+.413,z+q*.175),(.232,.030,.112),b=.010),'roble','claro',.06)
        P(torno(suave([(.105,-.012),(.128,-.014),(.150,.004),(.140,.018),(.118,.016),(.106,.004)],2),26).en((x,y+.426,z)),'roble','claro',.02) if False else P(anillo([(.106,-.014),(.150,-.014),(.152,.006),(.140,.018),(.114,.016),(.106,.006)],28).en((x,y+.426,z)),'roble','claro',.02)
        P(torno([(.112,0),(.112,.004),(.001,.005)],20).en((x,y+.33,z)),'liso','negro',0);P(caja((x,y+.66,z+.245),(.40,.44,.026),rot(.12),.010),'roble','claro',.05)
def cabrestante(P):
    """el cabrestante de la estiba: tambor con sus costillas, la corona de las barras y el linguete. Lo gira el juego"""
    z=ZCA;y=float(yc(0,z))
    P(torno(suave([(.56,0),(.57,.02),(.56,.055),(.40,.075),(.38,.08)],2),32).en((0,y-.012,z)),'roble','oscura');P(torno([(.50,.06),(.52,.062),(.52,.085),(.50,.088)],32).en((0,y-.01,z)),'hierro','hierro')
    for t in np.linspace(0,2*PI,13)[:-1]:P(caja((math.cos(t)*.545,y+.062,z+math.sin(t)*.545),(.05,.045,.05),rot(0,-t,0),.008),'hierro','hierro')
    with P.grupo('cabrestante'),P.en((0,y,z)):
        P(torno(suave([(.10,.07),(.20,.09),(.21,.14),(.19,.18),(.185,.66),(.21,.72)],2),26),'roble','roble2',.03)
        for t in np.linspace(0,2*PI,9)[:-1]:   # costillas (guardainfantes)
            d=A([math.cos(t),0,math.sin(t)]);P(barre([d*.27+[0,.12,0],d*.255+[0,.22,0],d*.225+[0,.42,0],d*.245+[0,.62,0],d*.28+[0,.70,0]],redondo(.085,.11,.014),(-d[2],0,d[0])),'roble','claro',.06)
        for h,ra in((.15,.325),(.67,.335)):P(anillo([(ra-.012,h-.022),(ra,h-.022),(ra,h+.022),(ra-.012,h+.022)],30),'hierro','hierro')
        P(torno(suave([(.10,.70),(.36,.71),(.40,.735),(.40,.93),(.37,.955),(.12,.97),(.10,.96)],2),32),'roble','roble2',.02);P(torno(suave([(.001,.95),(.14,.955),(.13,1.0),(.06,1.03),(.001,1.035)],2),20),'bronce','bronce')
        for h in(.755,.91):P(anillo([(.396,h-.014),(.408,h-.014),(.408,h+.014),(.396,h+.014)],32),'hierro','hierro')
        for t in np.linspace(0,2*PI,9)[:-1]:   # bocabarras
            d=A([math.cos(t),0,math.sin(t)]);P(caja(d*.404+[0,.833,0],(.012,.085,.085),rot(0,-t,0),.002),'liso','negro',0)
        q=[(.315*math.cos(w),.26+.040*w/(2*PI),.315*math.sin(w)) for w in np.linspace(0,4*2*PI,130)];P(tubo(A(q)*A([.93,1,.93]),.018,7),'cabo','cabo',.04,soga=.018)
        for s in(1,-1):P(caja((s*.42,.085,.12*s),(.24,.035,.06),rot(0,-.35,0),.008),'hierro','hierro')
    with P.grupo('barras'),P.en((0,y,z)):   # las cuatro barras: solo están puestas cuando se vira
        for t in(0.,PI/2,PI,3*PI/2):
            d=A([math.cos(t),0,math.sin(t)]);P(tubo([d*.30+[0,.833,0],d*.42+[0,.833,0],d*.80+[0,.833,0],d*(LBA-.02)+[0,.833,0],d*LBA+[0,.833,0]],[.036,.036,.030,.024,.014],12),'roble','claro',.05)
    for i,(h,o) in enumerate(((.0,.0),(.0,.085),(.0,.17),(.078,.045))):   # y guardadas, al pie de la brazola de proa
        a=A([1.42+o,float(yc(1.5,1.6))+.045+h,1.25]);P(tubo([a,a+A([0,0,.02]),a+A([0,0,.45]),a+A([0,0,LBA-.02]),a+A([0,0,LBA])],[.02,.036,.036,.026,.014],12),'roble','claro',.06)
BOTE=(5.05,-9.55,-6.71);BY=3.62   # x del centro, z de popa y de proa, y alto de la quilla: va colgado de sus pescantes en la banda de babor
def bote(P):
    """el bote de remos, en sus calzos, con los remos dentro: para bajar a las playas sin muelle"""
    x0,za,zb=BOTE;L=zb-za;n=26;y0=BY
    def w(s,v):
        pr=(1-np.clip((s-.45)/.55,0,1)**2.2)**.8;pp=1-.42*np.clip((.45-s)/.45,0,1)**2;return .60*pr*pp*(1-(1-np.clip(v,0,1))**2.1)**.62
    h=lambda s:.50+.13*np.clip((s-.5)/.5,0,1)**2+.05*np.clip((.5-s)/.5,0,1)**2
    zz=lambda s,v:za+L*s+(.16*v*(s-.5) if s>.5 else .10*v*(s-.5))-(.42*(1-v)**1.6*np.clip((s-.8)/.2,0,1)**1.5 if s>.8 else 0)
    S_=np.linspace(0.001,.999,n)
    with P.en((x0,y0,0)):
        N=7
        for i in range(N):   # tablas a tingladillo
            a,b=i/N,(i+1)/N+(.02 if i<N-1 else 0);col=('claro','roble','claro','roble2','claro','roble','amura')[i];mt='pintada' if i==N-1 else 'roble'
            for sg in(1,-1):
                F=[]
                for s in S_:
                    va,vb=max(a,.02),b;o=.012;F.append([(sg*(w(s,va)+.004),va*h(s),zz(s,va)),(sg*(w(s,vb)+o),vb*h(s),zz(s,vb)),(sg*max(w(s,vb)+o-.022,.001*0+.0),vb*h(s),zz(s,vb)),(sg*max(w(s,va)-.018,0),va*h(s)+.006,zz(s,va))])
                P(cose(F),mt,col,.07)
        P(barre([[0,-.02,za+.02],[0,-.03,za+L*.4],[0,-.02,za+L*.78],[0,.10,za+L*.93],[0,.42,zb+.05],[0,.70,zb+.10]],redondo(.055,.10,.010),(1,0,0)),'roble','oscura')
        q=[[w(0,v)*sg-0.,v*h(0),zz(0,v)-.012] for sg in(1,) for v in np.linspace(.04,1,9)];pol=[(p[0],p[1]) for p in q]+[(-p[0],p[1]) for p in q[::-1]];P(cose([[(a,b,za-.05+d-.10*b) for a,b in pol] for d in(0,.030)]),'pintada','amura')
        for sg in(1,-1):   # regala, cuadernas y chumaceras
            P(barre([[sg*(w(s,1.)),h(s)+.012,zz(s,1.)] for s in S_[:-1]],redondo(.060,.034,.010),(0,1,0)),'roble','regala',.04)
            for s in np.linspace(.08,.88,10):P(barre([[sg*max(w(s,v)-.028,.012),v*h(s)+.008,zz(s,v)] for v in(.03,.12,.3,.6,.96)],redondo(.030,.026,.005),(0,0,1)),'roble','costilla',.06)
            for s in(.36,.60):
                for d in(-.05,.05):P(torno([(.013,0),(.015,.03),(.012,.12),(.004,.13)],9).en((sg*w(s,1.),h(s)+.02,zz(s,1.)+d)),'roble','oscura')
        for s,an in((.12,.30),(.32,.22),(.54,.22),(.76,.20)):P(caja((0,h(s)*.68,zz(s,.7)),(2*w(s,.68)-.05,.030,an),b=.008),'roble','claro',.06)
        for k in range(4):P(caja(((k-1.5)*.125,.075,za+L*.45),(.115,.018,L*.56),b=.005),'roble','forro',.08)
        for i,(x,r_) in enumerate(((-.16,.010),(-.07,-.012),(.10,.012),(.19,-.008))):   # remos sobre los bancos
            y=h(.4)*.68+.045;a=A([x,y,za+.36+.05*i]);b=A([x+r_*20*.2,y+.012,za+L*.90]);P(tubo([a,a+(b-a)*.06,a+(b-a)*.7,b],[.016,.021,.022,.018],9),'roble','claro',.06);d=nz(b-a);P(cose([[(-w_,-.007*g,l),(w_,-.007*g,l),(w_,.007*g,l),(-w_,.007*g,l)] for l,w_,g in((0,.020,2.4),(.12,.05,1.2),(.52,.068,1),(.60,.062,.8))]).en(a-d*.42+A([0,0,0]),np.stack([[1.,0,0],np.cross(d,[1.,0,0]),d],1)@rot(0,0,.2*i)),'roble','claro',.05)
        cubo(P,.0,.10,za+L*.66,False,.8,.5)
    for z,s in((za+.42,.15),(zb-.52,.82)):   # pescantes: suben de la mesa, se doblan por encima de la borda y de ellos cuelga el bote
        y=float(yr(z));xb=media(z,y+.6);g=curva([(xb+.10,y-.10,z),(xb+.12,y+1.0,z),(xb+.20,y+1.95,z),(x0-.32,y+2.62,z),(x0+.05,y+2.68,z)],16);P(tubo(g,np.linspace(.070,.045,16),12,(0,0,1)),'hierro','hierro')
        for h in(.25,1.35):P(caja((media(z,y+h)+.03,y+h,z),(.16,.06,.20),b=.012),'hierro','hierro')
        P(caja((xb+.05,y-.14,z),(.30,.10,.26),b=.016),'roble','regala');a=A([x0+.05,y+2.62,z]);P(aro(.050,.013,14,8).en((x0+.05,y+2.665,z),rot(0,0,PI/2)),'hierro','hierro');b=A([x0,y0+h_(s)+.30,z]);d=nz(b-a);P(tubo([a+A([0,.03,0]),a+d*.06,a+d*.16],[.013,.013,.011],8,(0,0,1)),'hierro','hierro');motonera(P,a+d*.10,d,.95);motonera(P,b-d*.05,-d,.95)
        for o in(-.026,0,.026):P(tubo([a+d*.16+A([o,0,0]),b-d*.10+A([o,0,0])],.0095,6,(0,0,1)),'cabo','cabo',soga=.0095)
        P(tubo([b+A([0,.02,0]),b-A([0,.20,0]),b-A([0,.52,0])],[.014,.012,.012],8,(0,0,1)),'hierro','hierro')
        for q in(-1,1):P(tubo([(x0,y0+h_(s)+.14,z),(x0+q*w(s,1.)*.96,y0+h_(s)+.02,z)],.012,6),'cabo','cabo2',soga=.012)
def h_(s):return .50+.13*np.clip((s-.5)/.5,0,1)**2+.05*np.clip((.5-s)/.5,0,1)**2
def campana(P):
    """el campanario del castillo: dos pies tallados, su tejadillo y la campana de bronce que da los cuartos"""
    z=ZP+.30;y=float(yf(0,z))
    for s in(1,-1):
        P(barre([[s*.40,y-.02,z],[s*.40,y+.5,z],[s*.37,y+1.02,z],[s*.36,y+1.42,z]],redondo(.13,.17,.020),(0,0,1),[1.25,1,.85,.8]),'pintada','azul',.03);P(caja((s*.40,y+.03,z),(.26,.09,.32),b=.016),'roble','oscura');t=np.linspace(0,2.3*PI,34);R=.075*np.exp(-t/5.5);P(tubo([(s*(.40+.05+math.cos(w)*k),y+.56+math.sin(w)*k,z-.095) for w,k in zip(t,R)],np.linspace(.020,.008,34),7,(0,0,1)),'pintada','ocre')
    P(barre([[x,y+1.42+.16*(1-(x/.62)**2),z] for x in np.linspace(-.62,.62,13)],redondo(.42,.075,.02),(0,1,0)),'pintada','dentro',.02)
    for d in(-.20,.20):P(barre([[x,y+1.43+.16*(1-(x/.62)**2),z+d] for x in np.linspace(-.64,.64,13)],redondo(.05,.11,.014),(0,1,0)),'pintada','ocre',.02)
    P(torno(suave([(.001,-.10),(.045,-.06),(.030,0),(.055,.05),(.030,.10),(.006,.17)],2),14).en((0,y+1.68,z)),'pintada','ocre')
    P(tubo([(-.36,y+1.12,z),(-.30,y+1.12,z),(.30,y+1.12,z),(.36,y+1.12,z)],[.020,.030,.030,.020],12),'roble','oscura')
    P(torno(suave([(.001,1.08),(.040,1.08),(.075,1.055),(.095,1.00),(.105,.90),(.125,.80),(.172,.70),(.190,.655),(.182,.645),(.160,.66),(.115,.76),(.090,.90),(.070,1.02),(.001,1.04)],2),34).en((0,y,z)),'bronce','bronce',.02)
    for h,r_ in((.955,.102),(.735,.158)):P(aro(r_,.006,34,6).en((0,y+h,z)),'bronce','bronce')
    P(tubo([(0,y+1.03,z),(0,y+.72,z),(0,y+.665,z)],[.008,.010,.026],9,(0,0,1)),'hierro','hierro');soga(P,[(0,y+.66,z),(.01,y+.50,z+.02),(-.01,y+.30,z)],.010,'cabo',12);P(torno(suave([(.004,-.05),(.022,-.03),(.024,.01),(.008,.04)],2),10).en((-.01,y+.28,z)),'cabo','cabo2')
def eslinga(P):
    from muebles import saco
    """lo que sube y baja por la escotilla: una red con carga, colgada de su gancho. Origen en el gancho"""
    with P.grupo('eslinga'):
        P(tubo(curva([(0,.02,0),(0,-.05,0),(.045,-.11,0),(0,-.165,0),(-.05,-.12,0),(-.055,-.09,0)],16),[.017]*10+[.018,.017,.015,.012,.009,.005],9,(0,0,1)),'hierro','hierro');P(aro(.040,.012,20,8).en((0,.055,0),rot(0,0,PI/2)),'hierro','hierro')
        for x,z,ry in((-.32,-.30,.2),(.34,-.28,1.),(.0,.36,2.)):barril(P,x,-1.72,z,.26,.62,None,False,('roble','claro','roble')[int(ry)],ry)
        saco(P,.02,-1.10,-.02,1.05,.5,.15);saco(P,-.30,-1.09,.30,.9,2.,1.2)
        R=.72;yb=-1.76;m=14
        def perf(u):   # u 0 = abajo en el centro, 1 = gancho
            return (R*math.sin(u/.3*PI/2),yb-.03) if u<.3 else (R*(1-.02*(u-.3)/.3)*(1-.04*math.sin((u-.3)/.3*PI)),yb+(u-.3)/.3*.95) if u<.6 else (R*.98*(1-((u-.6)/.4)**1.25)+.02,yb+.95+(u-.6)/.4*(-.16-(yb+.95)))
        for i in range(m):
            t=i*2*PI/m
            for g in(1,-1):P(tubo([(lambda r_,h_:(r_*math.cos(t+g*u*1.5),h_,r_*math.sin(t+g*u*1.5)))(*perf(u)) for u in np.linspace(.04,1,26)],.0085,5),'cabo','cabo2',.05,soga=.0085)
def cabilleros(P,Z,h,alt=0.):
    for s in(1,-1):
        X=lambda z:media(z,float(yd(z))+h+alt)-(.12 if alt else 0);q=np.linspace(Z[0]-.2,Z[-1]+.2,9);p=A([[s*(X(z)-.165),float(yd(z))+h+alt,z] for z in q]);P(barre(p,redondo(.13,.055,.014)),'roble','regala',.03)
        for i,z in enumerate(Z):
            x=s*(X(z)-.185);yb=float(yd(z))+h+alt;cabilla(P,x,yb-.23,z)
            if i!=2:madeja(P,x-s*.075,yb-.03,z,.058,.30+.03*(i%2),4,g=.011,ry=s*.06*i)
            P(tubo(curva([(x-s*.03,yb+.05,z-.03),(x-s*.045,yb-.0,z),(x-s*.03,yb-.06,z+.03),(x+s*.02,yb-.08,z),(x-s*.03,yb-.06,z-.03),(x-s*.05,yb+.0,z+.004),(x-s*.03,yb+.05,z+.03),(x+s*.02,yb+.08,z)],22),.011,6),'cabo','cabo',soga=.011)
def cubierta(P):
    with P.grupo('cubierta'):   # la batería: corre entera de proa a popa, a cielo abierto en el combés
        tablas(P,-15.95,16.2,S1,[ESC_,BOD,POP],BAO1,3,(-4.0,-1.4,.6,3.1,5.6,8.0));escotillas(P);trampilla(P);palo_pie(P);cabrestante(P)
        for z in(ZT,ZZ):P(torno(suave([(.34,0),(.345,.035),(.31,.055),(.27,.06)],2),28).en((0,float(yc(0,z))-.02,z),None,(1 if z>0 else .82,1,1 if z>0 else .82)),'roble','oscura')
        x,z=TINA;y=float(yc(x,z));barril(P,x,y,z,.27,.56,None,True,'claro',.4);P(torno([(.222,.0),(.222,.01),(.001,.011)],24).en((x,y+.46,z)),'vidrio','azul',0);P.p[-1]=(*P.p[-1][:6],.25)
        P(torno([(.050,0),(.055,.004),(.060,.055),(.056,.055),(.050,.010),(.001,.009)],16).en((x-.10,y+.555,z+.15),rot(.2,0,.25)),'cobre','cobre');P(tubo([(x-.07,y+.59,z+.19),(x+.12,y+.64,z-.03),(x+.22,y+.625,z-.15)],[.010,.009,.012],8),'roble','claro')
        for a in((2.45,3.2,.20,2),(-2.45,3.2,.20,2),(2.2,5.6,.20,3),(-2.3,8.0,.18,2),(2.5,-1.6,.18,2),(-.95,7.35,.19,2)):aduja(P,*a)
        for k in range(3):P(caja((.02*(k%2),float(yc(0,1.5))+.275+.10+.058*k,BOD[2]+.57+.01*k),(1.6,.055,.44),rot(0,.03*(k%3-1),0),.010),'roble','claro',.10)
        for s in(1,-1):   # balerío: las balas en su chillera, a lo largo de la brazola
            for z in np.arange(BOD[2]+.15,BOD[3]-.05,.118):bala(P,s*(BOD[1]+.17),float(yc(1.2,z))+.085,z)
            P(barre([[s*(BOD[1]+.235),float(yc(1.2,z))+.05,z] for z in(BOD[2]+.05,BOD[3]-.05)],redondo(.045,.10,.010)),'roble','regala')
        cabilleros(P,CABZ,.62)
        for z in CANON_Z:
            for sg in(1,-1):herramientas(P,sg,z)
    canon(P)
    with P.grupo('alcazar'):   # las dos cubiertas altas, con todo lo que llevan encima
        with P.en((0,MESETA,0)):
            tablas(P,-16.1,ZA-.01,S2,[LUC],BAO2,4,(-13.6,-8.4,-5.2));lumbrera(P);palo_pie(P,ZZ,1,.78);aduja(P,1.45,-14.9,.20,3);aduja(P,-1.5,-14.95,.18,3);aduja(P,2.45,-8.2,.20,2);aduja(P,-2.5,-8.6,.18,2);aduja(P,2.5,-12.9,.18,2)
            for sx in(-1,1):cornamusa(P,sx*1.55,float(yc(1.55,-13.4)),-13.4,None,1.25)
        with P.en((BIT[0],float(yq(*BIT)),BIT[1])):bitacora(P)
        with P.en((0,MEC,0)):
            tablas(P,ZP+.01,16.25,S3,[],BAO3,7,(10.4,12.6));palo_pie(P,ZT,1,.94);proa(P);chimenea(P,*CHI);aduja(P,1.25,14.3,.19,3);aduja(P,-1.3,14.35,.17,2);aduja(P,-1.9,11.7,.19,2);aduja(P,1.95,11.9,.19,2);cubo(P,1.5,float(yc(1.5,11.0)),11.0,k=.95,ry=1.4)
        campana(P);cabilleros(P,CABT,.36,MEC)
    with P.grupo('casco'):
        beques(P)
    with P.grupo('altas'):
        bote(P)
        for sg in(1,-1):
            pedrero(P,sg,-8.1) if sg<0 else None;pedrero(P,sg,-14.6);z,h=AMA['popa'];cornamusa(P,sg*(media(z,float(yr(z))+HA)-.08),float(yr(z))+h,z,None,1.75);z,h=AMA['proa'];cornamusa(P,sg*(media(z,float(yr(z))+HC)-.08),float(yr(z))+h,z,None,1.75)
CABZ=(-4.38,-4.05,-3.72,-3.39);CABT=(9.35,9.70,10.05,10.40,10.75);ZPI=-8.55   # ZPI: la rueda del timón
