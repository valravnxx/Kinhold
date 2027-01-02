"""Casco: tracas, cintón, amurada, regala, portalón, portas, popa, proa, mesas de guarnición."""
from base import *
VT=np.r_[np.linspace(0,.50,9),np.linspace(.50,.80,6)[1:],[.865,.93,1.]]
def curva_s(s0,s1,n):return np.linspace(s0,s1,n) if s1<.9 else s0+(s1-s0)*np.sin(np.linspace(0,PI/2,n))
def fila(s,v,o):
    p=punto(s,v);T=np.gradient(p,axis=0);n=nz(np.stack([T[:,2],0*s,-T[:,0]],-1));n[n[:,0]<0]*=-1;q=p+n*o;q[:,0]=np.maximum(q[:,0],.035);return q
def ambos(P,m,mat,col,var=.05,**k):
    """la misma pieza en las dos bandas, cada una con su madera"""
    for s in(1,-1):P(mir(m,s),mat,col,var,**k)
def traca(P,v0,v1,s0,s1,n,mat,col,out=0.,e=.075,var=.05):
    s=curva_s(s0,s1,n);ch=.011;dv=ch/4.3;u=.0016
    ambos(P,cose(np.stack([fila(s,v0+dv+u,out),fila(s,(v0+v1)/2,out+.003),fila(s,v1-dv-u,out),fila(s,v1-u,out-ch),fila(s,v1-u,-e),fila(s,v0+u,-e),fila(s,v0+u,out-ch)],1)),mat,col,var)
def moldura(P,z0,z1,n,fy,r=.03,saca=.0,col='ocre',mat='pintada',achata=1.):
    """listón de media caña que sigue la banda"""
    zz=np.linspace(z0,z1,n);p=A([[media(z,fy(z))+saca,fy(z),z] for z in zz]);t=np.arange(10)*2*PI/10
    ambos(P,barre(p,np.stack([np.cos(t)*r*achata,np.sin(t)*r],1),(0,1,0)),mat,col,.02)
def clavo(P,p,n,r=.014,h=.006,col='hierro',mat='hierro',k=7):
    n=nz(n);u=nz(np.cross(n,[0.,1,.01]));R=np.stack([u,n,np.cross(u,n)],1);P(torno([(r,-.004),(r,h*.5),(r*.55,h)],k).en(p,R),mat,col,.08)
def casco(P):
    r=np.random.default_rng(8)
    with P.grupo('casco'):
        # base oscura detrás de las juntas: se ve la brea del calafateo, nunca el hueco
        for a,b in((0.004,.795),):
            s=curva_s(.002,.998,70);G=[fila(s,v,-.050) for v in np.linspace(a,b,26)];ambos(P,lamina(np.stack(G),.02),'brea','brea',.0)
        c=[0.002]+[s_de_z(z+d,.9) for z,w in HUECOS for d in(-w,w)]+[.985]
        for k in range(0,len(c),2):s=curva_s(c[k],c[k+1],30);ambos(P,lamina(np.stack([fila(s,v,-.071) for v in np.linspace(.79,.985,5)]),.003),'brea','brea',0)
        for i,(a,b) in enumerate(zip(VT[:-1],VT[1:])):
            m=(a+b)/2;mat,col,out=('brea','fondo',0) if b<=.46 else ('brea','brea',.004) if b<=.51 else ('brea','cinta',.055) if .60<m<.67 else ('pintada','ocre',.022) if .74<m<.80 else ('roble','casco',0) if m<.8 else ('pintada','amura',0)
            if GRADA:
                mat,col,out=('roble','casco',0) if m<.8 else ('roble','casco',0)
                if 6<i<10:
                    for x in([0.,.17,S0],[S1,.80,1.]):
                        for a0,b0 in zip(x[:-1],x[1:]):traca(P,a,b,a0+(.0007 if a0 else 0),b0,30,mat,col,out,.075,.09)
                    q=curva_s(S0,S1,20);am=ambos.__globals__;viejo=am['ambos'];am['ambos']=lambda P,m_,mt,cl,var=.05,**k:P(mir(m_,-1),mt,cl,var,**k);traca(P,a,b,S0,S1,20,mat,col,out,.075,.09);am['ambos']=viejo;continue
            if m>.80:
                c=[0.]+[s_de_z(z+d,m) for z,w in (HUECOS if i<len(VT)-2 else [GATE]) for d in(-w,w)]+[1.]
                for k in range(0,len(c),2):
                    n=26 if c[k+1]-c[k]>.2 else 12
                    if c[k+1]-c[k]>.3:q=c[k]+(c[k+1]-c[k])*(.42+.2*(i%2));traca(P,a,b,c[k],q-.0006,n,mat,col,out,.07,.03);traca(P,a,b,q+.0006,c[k+1],n,mat,col,out,.07,.03)
                    else:traca(P,a,b,c[k],c[k+1],n,mat,col,out,.07,.03)
            else:
                x=[0.]+sorted(r.uniform(.2,.8,2 if i%2 else 3).tolist())+[1.]
                for k in range(1,len(x)-1):x[k]=max(x[k],x[k-1]+.16)
                x=[q for q in x if q<.86]+[1.]
                for a0,b0 in zip(x[:-1],x[1:]):traca(P,a,b,a0+(0 if a0==0 else .0007),b0,max(14,int(64*(b0-a0))),mat,col,out,.075,.05 if col!='casco' else .09)
                if i>=6:   # clavos en los topes
                    for q in x[1:-1]:
                        for e in(-.0045,.0045):
                            for v in(a+(b-a)*.28,a+(b-a)*.72):
                                p=fila(np.array([q+e-.002,q+e,q+e+.002]),v,out)[1];n=fila(np.array([q+e-.002,q+e,q+e+.002]),v,out+1)[1]-p
                                for sg in(1,-1):clavo(P,p*A([sg,1,1]),n*A([sg,1,1]),.011,.005,'hierro2' if mat!='roble' else 'oscura','hierro' if mat!='roble' else 'roble',12 if GRADA else 6)
        f=lambda v,d=0.:lambda z:YK+v*(float(yr(z))-YK)+d
        if not GRADA:moldura(P,float(zst(.665))+.012,8.02,70,f(.665,.012),.022,.040,'cinta','brea');moldura(P,float(zst(.598))+.012,7.98,70,f(.598,-.004),.022,.036,'cinta','brea')
        for a,b in((-8.38,GATE[0]-GATE[1]-.1),(GATE[0]+GATE[1]+.1,8.18)) if not LISO else ():moldura(P,a,b,34,f(.803,.0),.026,.012,'ocre')
        # forro de dentro (palmejares)
        for a,b in[(.17,.30),(.30,.42),(.42,.53),(.53,.64),(.64,.75)]:
            for h,(aa,bb) in enumerate(((a,(a+b)/2),((a+b)/2,b))):
                q=.45+.12*((h+int(a*20))%3)
                for s0,s1 in((.012,q-.001),(q+.001,.93)):s=np.linspace(s0,s1,28);ambos(P,cose(np.stack([fila(s,aa+.002,-.162),fila(s,bb-.002,-.162),fila(s,bb-.002,-.20),fila(s,bb-.0045,-.205),fila(s,aa+.0045,-.205),fila(s,aa+.002,-.20)],1)),'roble','forro',.10)
        s=curva_s(.012,.93,40);ambos(P,lamina(np.stack([fila(s,v,-.150) for v in np.linspace(.18,.745,16)]),.008),'brea','oscura',0)
        # cuadernas, y curvas donde asientan los baos
        for z in np.arange(-6.6,7.2,.85):
            y=np.linspace(-.9,float(yd(z))-.08,10);p=A([[max(media(z,q)-.25,.04),q,z] for q in y])
            if p[:,0].max()<.35:continue
            ambos(P,barre(p,redondo(.115,.12,.012),(0,0,1)),'roble','costilla',.09)
        for z in np.arange(-7.6,7.6,.85):
            if any(abs(z-a)<w+.12 for a,w in HUECOS):continue
            p=A([[media_d(z,d)-.135,float(yd(z))+d,z] for d in(.02,.25,.5,.755)]);ambos(P,barre(p,redondo(.105,.115,.012),(0,0,1),[1.08,1.02,.96,.92]),'pintada','dentro',.05)
        # amurada por dentro: tres tablas con su canto y un cabillero corrido
        for d0,d1 in((.05,.27),(.28,.50),(.51,.725)):
            zc=[-8.0]+[z+d for z,w in HUECOS for d in(-w-.02,w+.02)]+[8.0]
            for k in range(0,len(zc),2):
                zz=np.linspace(zc[k],zc[k+1],24);x=lambda z,d,o:max(media_d(z,d)-.076-o,.025)
                ambos(P,cose([[(x(z,d0,0),float(yd(z))+d0,z),(x(z,d1,0),float(yd(z))+d1,z),(x(z,d1,.024),float(yd(z))+d1,z),(x(z,d1-.008,.032),float(yd(z))+d1-.008,z),(x(z,d0+.008,.032),float(yd(z))+d0+.008,z),(x(z,d0,.024),float(yd(z))+d0,z)] for z in zz]),'pintada','dentro',.05)
        if LISO:   # la tabla que cierra la rendija de debajo de la regala
            for a,b in((-8.0,GATE[0]-GATE[1]-.02),(GATE[0]+GATE[1]+.02,8.0)):zz=np.linspace(a,b,40);x=lambda z,d,o:max(media_d(z,d)-.076-o,.025);ambos(P,cose([[(x(z,.728,0),float(yd(z))+.728,z),(x(z,.85,0),float(yd(z))+.85,z),(x(z,.85,.028),float(yd(z))+.85,z),(x(z,.736,.028),float(yd(z))+.736,z),(x(z,.728,.020),float(yd(z))+.728,z)] for z in zz]),'pintada','dentro',.05)
        # regala: tabla ancha con el canto redondeado, en tramos con su junta, y el batayol debajo
        pf=A([(-.155,-.045),(.155,-.045),(.176,-.024),(.180,.004),(.168,.028),(.138,.044),(-.138,.044),(-.168,.028),(-.180,.004),(-.176,-.024)])
        for a,b in((-8.42,-5.6),(-5.594,GATE[0]-GATE[1]),(GATE[0]+GATE[1],.9),(.906,4.4),(4.406,None)):
            zz=np.linspace(a,b,18) if b is not None else np.r_[np.linspace(a,6.5,12),6.5+2.1*np.sin(np.linspace(0,PI/2,18))[1:]]
            p=A([[max(media(z,float(yr(z))-.01)-.05,.03),float(yr(z))+.035,z] for z in zz]);ambos(P,barre(p,pf),'roble','regala',.07)
            for z in np.linspace(zz[0]+.12,min(zz[-1],7.4)-.12,max(2,int((zz[-1]-zz[0])/.8))):
                for o in(-.09,.09):
                    for sg in(1,-1):clavo(P,A([sg*(media(z,float(yr(z))-.01)-.05+o),float(yr(z))+.079,z]),[0,1,0],.013,.003,'claro','roble',7)
        for a,b in((-8.36,GATE[0]-GATE[1]-.02),(GATE[0]+GATE[1]+.02,7.9)):moldura(P,a,b,30,lambda z:float(yr(z))-.035,.024,.026,'regala','roble')
        for sg in(1,-1):   # portalón
            for e in(-1,1):
                z=GATE[0]+e*(GATE[1]+.05);y0=float(yd(z))-.12;y1=float(yr(z))+.10;xa,xb=media(z,y0)-.05,media(z,y1-.1)-.05
                P(barre([[sg*xa,y0,z],[sg*(xa+xb)/2,(y0+y1)/2,z],[sg*xb,y1,z]],redondo(.13,.20,.014),(0,0,1)),'roble','regala',.04);P(torno(suave([(.05,-.02),(.085,0),(.088,.03),(.05,.05),(.066,.10),(.045,.145),(.012,.155)]),18).en((sg*xb,y1,z)),'roble','oscura')
                for y in(1.92,2.32):c=A([sg*2.52,y,z-e*.055]);P(aro(.026,.007,16,7).en(c,rot(0,0,PI/2)),'hierro','hierro')
            z=np.linspace(GATE[0]-GATE[1],GATE[0]+GATE[1],5);P(barre([[sg*(media_d(q,.03)-.10),float(yd(q))+.035,q] for q in z],[(-.16,-.05),(.16,-.05),(.16,.022),(.14,.042),(-.14,.042),(-.16,.022)]),'roble','regala',.03)
            # escala de tojinos por fuera del portalón
            for k,v in enumerate((.52,.585,.70,.775)):y=YK+v*(float(yr(-2.55))-YK);x=media(-2.55,y)+(.05 if .6<v<.67 else .02);P(caja((sg*(x+.05),y,-2.55),(.12,.045,.40),b=.014),'roble','claro',.06)
        # trancanil va en cubierta. Quilla, roda, codaste
        P(barre([[0,YK-.10,-7.75],[0,YK-.10,-3],[0,YK-.10,1],[0,YK-.10,5.4]],redondo(.20,.30,.02)),'brea','fondo',.03)
        vv=np.linspace(0,1.06,22);p=A([[0,YK+v*(yr(8.7)-YK),zbo(min(v,1))+.04] for v in vv]);p[0]=[0,YK-.2,5.3];P(barre(p,redondo(.18,.34,.03),(1,0,0)),'roble','oscura',.03)
        # tajamar: la pieza que corta el agua y sube en voluta bajo el bauprés
        zq=lambda y:float(np.interp(y,[float(q[1]) for q in p],[float(q[2]) for q in p]))
        L=[(-.4,.10),(.1,.13),(.6,.17),(1.1,.22),(1.6,.29),(2.05,.40),(2.42,.56),(2.68,.72),(2.86,.80)];q=A([[0,y,zq(y)+.12+a] for y,a in L]);ba=A([[0,y,zq(y)+.10] for y,_ in L])
        o=[]
        for a,b in zip(q,ba):o.append([(-.055,b[1],b[2]),(.055,b[1],b[2]),(.048,a[1],a[2]-.03),(.026,a[1],a[2]),(-.026,a[1],a[2]),(-.048,a[1],a[2]-.03)])
        P(cose(o),'roble','oscura',.03)
        t=np.linspace(0,2.15*2*PI,54);R=.165*np.exp(-t/7.2);c=A([0,2.93,zq(2.86)+.80+.02]);e=A([c+A([0,math.sin(w+.6)*k,math.cos(w+.6)*k]) for w,k in zip(t,R)])
        if not LISO:P(tubo(e,np.linspace(.052,.018,54),10,(1,0,0)),'pintada','ocre',.02);P(torno([(.03,-.06),(.034,0),(.03,.06)],12).en(c,rot(0,0,PI/2)),'pintada','ocre')
        for s in(1,-1):
            g=curva([(s*.10,2.50,zq(2.5)-.02),(s*.09,2.56,zq(2.5)+.28),(s*.07,2.72,zq(2.7)+.52),(s*.055,2.84,zq(2.86)+.70)],14);LISO or P(tubo(g,np.linspace(.045,.03,14),8),'pintada','ocre',.02)
            # escobenes: por aquí sale el cabo del ancla
            c=A([s*.24,2.86,8.45]);n=nz(A([s*.55,-.12,.83]));u=nz(np.cross([0,1.,0],n));Rm=np.stack([u,n,np.cross(u,n)],1);P(aro(.075,.030,22,9).en(c,Rm),'hierro','plomo');P(torno([(.076,-.16),(.082,-.16),(.082,0),(.076,0)],22).en(c,Rm),'hierro','negro') if False else None;P(torno([(.066,-.03),(.068,.0),(.0,.002)],20).en(c-n*.0,Rm),'liso','negro',0)
        vv=np.linspace(0,1,10);p=A([[0,YK+v*(yr(-8.5)-YK)-.1,zst(v)-.10] for v in vv]);P(barre(p,redondo(.18,.22,.02),(1,0,0)),'roble','oscura',.03)
        P.zona='popa';popa(P);P.zona=None;portas(P)
        if not GRADA:mesas(P)
def espejo(P,y0,y1,x0f,x1f,mat,col,o=0.,e=.07,var=.05):
    def w(y):v=(y-YK)/(float(yr(-8.5))-YK);return float(ancho(0.,min(v,1.)))-.01,float(zst(min(v,1.)))
    if LISO and y1-y0<.30 and mat=='pintada' or LISO and y1-y0<.30 and mat=='roble':   # a la vista y sin pintar: tablas con su canto matado, su junta y sus clavos
        a,b=x0f(w((y0+y1)/2)[0]),x1f(w((y0+y1)/2)[0]);n=max(1,round((b-a)/1.7));f=.12*(int(y0*100)%5-2)/2;c=[0.]+[(i+f)/n for i in range(1,n)]+[1.]
        for k0,k1 in zip(c[:-1],c[1:]):
            g=.0015/max(b-a,.1);ks=np.linspace(k0+(g if k0 else 0),k1-(g if k1<1 else 0),6)
            G=A([[[x0f(w(y)[0])*(1-k)+x1f(w(y)[0])*k,y,w(y)[1]-o+(.013 if j in(0,4) else 0)] for k in ks] for j,y in enumerate((y0+.0015,y0+.014,(y0+y1)/2,y1-.014,y1-.0015))]);m=lamina(G,.05);m.U=m.U[...,::-1];P(m,mat,col,.11,.62)
            for k in (ks[0]+.05/max(b-a,.1),ks[-1]-.05/max(b-a,.1)):
                for y in(y0+.045,y1-.045):
                    if y1-y0>.12:clavo(P,(x0f(w(y)[0])*(1-k)+x1f(w(y)[0])*k,y,w(y)[1]-o-.001),(0,0,-1),.011,.005,'oscura','roble',6)
        return
    ys=[y0+.002,y0+.012,(y0+y1)/2,y1-.012,y1-.002];G=A([[[x0f(w(y)[0])*(1-k)+x1f(w(y)[0])*k,y,w(y)[1]-o+(.008 if j in(0,4) else 0)] for k in np.linspace(0,1,7)] for j,y in enumerate(ys)]);m=lamina(G,.05);m.U=m.U[...,::-1];P(m,mat,col,var)
def popa(P):
    lad=lambda a:lambda w:a
    ysp=np.r_[np.linspace(-1.75,0.,9),.14,.28,.95,1.10,1.25,1.42,1.59,1.76,1.93,2.10,2.27,2.44,2.6]
    for y0,y1 in zip(ysp[:-1],ysp[1:]):
        mat,col=('brea','fondo') if y1<=-.2 else ('pintada','amura') if y0>=1.24 else ('roble','casco')
        # la franja del costado sigue por el espejo, y lo de debajo es costado
        if LISO and y0>=1.24:P.zona='=costado' if y1<1.5 else '=franja' if y1<1.8 else 'popa'
        if y0==.28:
            for a,b in((lambda w:-w,lad(-1.03)),(lad(-.31),lad(.31)),(lad(1.03),lambda w:w)):
                for yy in np.linspace(.28,.95,4)[:-1]:espejo(P,yy,yy+.2233,a,b,'pintada','ocre')
        else:espejo(P,y0,y1,lambda w:-w,lambda w:w,mat,col)
    zz=lambda y:float(zst((y-YK)/(yr(-8.5)-YK)))
    we=lambda y:float(ancho(0.,min((y-YK)/(float(yr(-8.5))-YK),1.)))
    # ventanas: vidrio, junquillos, guarnición con su alféizar y su frontón
    P.zona='portas'
    for sx in(-.67,.67):
        z=zz(.6);P(caja((sx,.615,z+.012),(.60,.60,.016)),'vidrio','negro',0);P.p[-1]=('vidrios',*P.p[-1][1:6],.25);P(caja((sx,.615,z+.034),(.60,.60,.016)),'vidrio','negro',0);P.p[-1]=('vidrios',*P.p[-1][1:6],.75)
        for dx in(-.10,.10):P(caja((sx+dx,.615,z+.006),(.022,.62,.05),b=.006),'pintada','crema')
        for dy in(-.16,.0,.16):P(caja((sx,.615+dy,z+.005),(.62,.020,.046),b=.006),'pintada','crema')
        for d in(-.345,.345):P(caja((sx+d,.615,z-.005),(.085,.76,.13),b=.016),'roble','regala');LISO or P(torno(suave([(.024,-.3),(.032,-.27),(.020,-.24),(.028,0),(.020,.24),(.032,.27),(.024,.3)]),12).en((sx+d,.615,z-.085)),'pintada','ocre')
        P(caja((sx,.255,z-.03),(.84,.075,.19),b=.018),'roble','regala');P(caja((sx,.975,z-.03),(.82,.07,.17),b=.016),'roble','regala')
        t=np.linspace(-1,1,17);LISO or P(barre([[sx+.40*q,1.02+.10*(1-q*q),z-.05] for q in t],redondo(.10,.05,.014),(0,1,0)),'pintada','ocre',.02)
    P.zona='popa'
    # molduras de lado a lado y coronamiento tallado
    for y,r in((1.12,.030),(1.245,.036),(2.02,.024)) if not LISO else ():
        q=np.linspace(-1,1,15);t=np.arange(10)*2*PI/10;P(barre([[we(y)*k*1.0,y,zz(y)-.045] for k in q],np.stack([np.cos(t)*r,np.sin(t)*r],1)),'pintada','ocre',.02)
    def hoja(p,q,r,b=.0,g=.020):
        # hoja tallada: gruesa en medio, en punta en los cabos
        P(tubo(curva([p,(A(p)+q)/2+A([0,b,-.012]),q],12),np.maximum(.004,r*np.sin(np.linspace(.05,PI-.02,12))**.8),9,(0,0,1)),'pintada','ocre',.03)
    for s in(1,-1) if not LISO else ():   # talla dorada de popa: roleos con sus hojas a los lados de la estrella
        zc=lambda y:zz(y)-.062
        for x0,y0,R0,g,f in((.70,1.66,.20,1,.4),(1.28,1.62,.15,-1,.2),(.36,1.52,.09,-1,1.)):
            t=np.linspace(0,3.4*PI,46);R=R0*np.exp(-t/5.2);e=A([(s*(x0+math.cos(w+f)*k*g),y0+math.sin(w+f)*k,zc(y0)) for w,k in zip(t,R)]);P(tubo(e,np.linspace(R0*.19,.010,46),9,(0,0,1)),'pintada','ocre',.02);P(torno(suave([(.001,-.016),(.022,-.010),(.026,.002),(.001,.022)]),12).en((s*x0,y0,zc(y0)-.004),rot(-PI/2)),'pintada','ocre')
        for a,b,r,k in(((.20,1.44),(.56,1.42),.030,-.03),((.88,1.50),(1.16,1.46),.026,-.03),((.90,1.78),(1.20,1.80),.022,.03),((1.40,1.56),(1.74,1.74),.028,-.05),((1.40,1.72),(1.66,1.88),.018,.02),((.46,1.70),(.30,1.86),.020,.02)):hoja((s*a[0],a[1],zc(a[1])),(s*b[0],b[1],zc(b[1])),r,k)
        for q in range(5):t=q*2*PI/5+PI/2;hoja((s*1.62,2.16,zc(2.16)),(s*1.62+.085*math.cos(t),2.16+.085*math.sin(t),zc(2.16)),.020)
    yy=np.linspace(-1,1,25);w=float(ancho(0.,1.));P(barre([[w*k,float(yr(-8.5))+.02+.20*(1-k*k),-8.5] for k in yy],[(-.10,-.045),(.10,-.045),(.122,-.02),(.122,.012),(.10,.04),(-.10,.04),(-.122,.012),(-.122,-.02)]),'roble','regala',.03)
    m=lamina(A([[[w*k*.985,float(yr(-8.5))-.06+h*(.24*(1-k*k)+.02),-8.46] for k in yy] for h in(0,.5,1)]),.06);m.U=m.U[...,::-1];P(m,'pintada','amura')
    # aletas que tapan el rincón y llanta de dentro
    for s in(1,-1):
        p=A([[s*(float(ancho(0.,v))-.13),YK+v*(float(yr(-8.4))-YK),float(zst(v))+.13] for v in np.linspace(.22,.98,16)]);P(barre(p,redondo(.22,.22,.02),(1,0,0)),'roble','regala',.04)
        P(barre([[s*(float(ancho(0.,v))-.005),YK+v*(float(yr(-8.5))-YK),float(zst(v))-.02] for v in np.linspace(.36,1.0,18)],redondo(.075,.075,.02),(1,0,0)),'pintada','ocre',.02)
    # herrajes del timón
    for y in(-1.4,-.4,.6,1.5):
        z=zz(max(y,-1.7))-.12
        for s in(1,-1):P(caja((s*.105,y,z-.02),(.016,.06,.40),b=.005),'hierro','hierro')
        P(torno([(.030,-.07),(.036,-.06),(.036,.06),(.030,.07)],12).en((0,y,z-.20)),'hierro','hierro')
    if not GRADA:farol(P,-1.42,float(yr(-8.5))+.16,-8.50,1.6)
def farol(P,x,y,z,k=1.,cuelga=False):
    """farol de seis vidrios, con su techo de cobre y su llama"""
    with P.en((x,y,z)):
        t=[a*PI/3+PI/6 for a in range(6)]
        P(torno([(.082*k,0),(.094*k,.012*k),(.094*k,.030*k),(.070*k,.044*k)],18),'cobre','cobre');P(torno([(.030*k,.040*k),(.034*k,.05*k),(.026*k,.07*k),(.022*k,.075*k)],12),'bronce','bronce')
        P(torno([(.014*k,.07*k),(.014*k,.115*k),(.010*k,.12*k)],10),'liso','cera');P(torno(suave([(.002,.118*k),(.015*k,.135*k),(.011*k,.16*k),(.002,.195*k)]),10),'luz','cera',0)
        P(torno([(.060*k,.045*k),(.074*k,.10*k),(.080*k,.215*k),(.078*k,.215*k),(.072*k,.10*k),(.058*k,.047*k)],6),'luz','cera',0) if False else None
        for a in t:P(tubo([(.066*k*math.cos(a),.036*k,.066*k*math.sin(a)),(.076*k*math.cos(a),.10*k,.076*k*math.sin(a)),(.084*k*math.cos(a),.225*k,.084*k*math.sin(a))],.0065*k,6),'cobre','cobre')
        P(aro(.081*k,.005*k,24,6).en((0,.135*k,0)),'cobre','cobre');P(torno([(.088*k,.215*k),(.108*k,.222*k),(.108*k,.232*k),(.070*k,.272*k),(.045*k,.305*k),(.045*k,.325*k),(.056*k,.33*k),(.030*k,.355*k),(.012*k,.362*k)],18),'cobre','cobre')
        P(aro(.034*k,.0065*k,18,7).en((0,.39*k,0),rot(PI/2)),'cobre','cobre')
        if not cuelga:P(tubo([(0,-.17*k,0),(0,0,0)],.022*k,9,(0,0,1)),'hierro','hierro');P(tubo(curva([(0,-.16*k,0),(.03*k,-.20*k,.05*k),(0.02,-.16*k,.20*k)],8),.016*k,8),'hierro','hierro')
def portas(P):
    for z,w in PORT:
        ya0,ya1=[YK+v*(float(yr(z))-YK) for v in(.80,.93)]
        for sg in(1,-1):
            if LISO:P.zona='portas';porta_cerrada(P,sg,z,ya0,ya1);P.zona=None;continue
            for d in(-.32,.32):P(barre([[sg*(media(z+d,q)-.04),q,z+d] for q in(ya0-.05,(ya0+ya1)/2,ya1+.05)],redondo(.09,.155,.014),(0,0,1)),'pintada','rojo',.03)
            for q in(ya0,ya1):P(barre([[sg*(media(z+d,q)-.04),q,z+d] for d in(-.35,0,.35)],redondo(.08,.165,.014),(0,1,0)),'pintada','rojo',.03)
            if z>0:   # sin cañón detrás: la tapa cerrada, a ras del casco, con sus dos bisagras por fuera y la barra que la tranca por dentro
                h=ya1-ya0-.05;ym=(ya0+ya1)/2;U=nz(A([sg*(media(z,ya1)-media(z,ya0)),ya1-ya0,0]));Z=nz(A([sg*(media(z+.3,ym)-media(z-.3,ym)),0,.6]));N=nz(np.cross(U,Z));N=N*np.sign(N[0]*sg);Z=np.cross(U,N);R=np.stack([U,N,Z],1);c=A([sg*(media(z,ym)+.004),ym,z])
                for k in range(2):P(caja(c+U*(h*(k*.5-.25))+N*.004,(h/2-.004,.046,.60),R,.007),'pintada','amura',.03);P(caja(c+U*(h*(k*.5-.25))-N*.036,(h/2-.02,.030,.56),R,.007),'pintada','rojo',.03)
                for e in(-.2,.2):
                    P(caja(c+U*(h*.06)+N*.032+Z*e,(h*.84,.012,.042),R,.004),'hierro','hierro');P(torno([(.020,-.035),(.020,.035)],10).en(c+U*(h*.50)+N*.036+Z*e,R@rot(PI/2)),'hierro','hierro')
                    P(aro(.034,.007,18,6).en(c-U*(h*.20)-N*.062+Z*e*.5,R),'hierro','hierro')
                P(caja(c-U*(h*.05)-N*.066,(.055,.030,.70),R,.006),'roble','claro',.06)
                continue
            # la tapa, levantada: por fuera del color del casco y por dentro roja, con sus dos bisagras
            a=math.radians(74);h=ya1-ya0-.04;c=A([sg*(media(z,ya1)+.045),ya1+.045,z]);d=A([sg*math.sin(a),-math.cos(a)*.0+.28*0+math.cos(a),0]);d=nz(A([sg*.96,.30,0]));n=nz(np.cross(d,[0,0,1.])*sg);R=np.stack([d,n if n[1]>0 else -n,np.cross(d,n if n[1]>0 else -n)],1)
            for k in range(2):P(caja(c+d*(h*(.25+.5*k)+.02)+R[:,1]*.014,(h/2-.004,.030,.60),R,.007),'pintada','amura',.03);P(caja(c+d*(h*(.25+.5*k)+.02)-R[:,1]*.014,(h/2-.02,.026,.55),R,.007),'pintada','rojo',.03)
            for e in(-.2,.2):P(caja(c+d*(h*.45)+R[:,1]*.034+A([0,0,e]),(h*.86,.010,.042),R,.004),'hierro','hierro');P(torno([(.020,-.035),(.020,.035)],10).en(c+A([0,.0,e]),rot(PI/2)),'hierro','hierro')
            for e in(-.2,.2):soga(P,[c+d*(h*.86)+R[:,1]*.03+A([0,0,e]),c+d*(h*.42)+A([0,.12,e*.9]),A([sg*(media(z,float(yr(z)))+.06),float(yr(z))+.0,z+e*.8])],.008,'cabo2',8,6)
def porta_cerrada(P,sg,z,ya0,ya1):
    """sin cañón, la porta va cerrada: tres tablas que siguen la curva del costado, metidas en su marco, con sus dos bisagras y su tranca por dentro"""
    # el marco, con la curva del costado
    W=lambda d,q,o:(sg*(media(z+d,q)+o),q,z+d)
    for e in(-1,1):P(cose([[W(e*a,q,o) for a,o in((.275,-.112),(.275,.022),(.283,.030),(.352,.030),(.360,.022),(.360,-.112))] for q in np.linspace(ya0-.045,ya1+.045,5)]),'pintada','rojo',.04)
    for y,b in((ya0,-1),(ya1,1)):P(cose([[(W(d,y+k*b,o)) for k,o in((-.040,-.110),(-.040,.018),(-.032,.026),(.032,.026),(.040,.018),(.040,-.110))] for d in np.linspace(-.274,.274,7)]),'pintada','rojo',.04)
    y0,y1=ya0+.043,ya1-.043;Z=np.linspace(-.268,.268,7);x=lambda d,q,o:sg*(media(z+d,q)+o);h=(y1-y0)/3
    for k in range(3):a,b=y0+h*k+.002,y0+h*(k+1)-.002;P(cose([[(x(d,a,-.066),a,z+d),(x(d,b,-.066),b,z+d),(x(d,b,.012),b,z+d),(x(d,b-.008,.020),b-.008,z+d),(x(d,a+.008,.020),a+.008,z+d),(x(d,a,.012),a,z+d)] for d in Z]),'pintada','amura',.07)
    for e in(-.17,.17):
        q=[y0+.045,(y0+y1)/2,y1-.02,y1+.012,ya1+.035];o=[.024,.024,.024,.046,.046];P(barre([[x(e,b,c),b,z+e] for b,c in zip(q,o)],redondo(.045,.011,.003),(0,0,1)),'hierro','hierro');P(torno([(.014,-.036),(.014,.036)],10).en((x(e,y1+.004,.050),y1+.004,z+e),rot(PI/2)),'hierro','hierro')
        for b in(y0+.075,(y0+y1)/2,y1-.055):clavo(P,(x(e,b,.030),b,z+e),(sg,0,0),.012,.006)
        P(caja((x(e,(y0+y1)/2,-.076),(y0+y1)/2,z+e),(.022,y1-y0-.03,.075),b=.006),'roble','costilla',.05)   # barrotes de dentro
    # guarnición de dentro: tapa el canto del forro
    t=[(-1,0),(1,0)]
    for d in(-.335,.335):P(barre([[x(d,q,-.122),q,z+d] for q in(ya0-.075,(ya0+ya1)/2,ya1+.075)],redondo(.028,.125,.008),(0,0,1)),'roble','regala',.04)
    for q in(ya0-.015,ya1+.015):P(barre([[x(d,q,-.120),q,z+d] for d in(-.27,0,.27)],redondo(.026,.115,.008),(0,1,0)),'roble','regala',.04)
    P(cose([[(x(d,v,o),v,z+d) for v,o in((ya1+.005,-.076),(float(yd(z+d))+.735,-.076),(float(yd(z+d))+.735,-.106),(ya1+.005,-.106))] for d in np.linspace(-.335,.335,7)]),'pintada','dentro',.05)   # la tabla de encima
    m=(y0+y1)/2;P(barre([[x(d,m,-.166),m,z+d] for d in(-.40,0,.40)],redondo(.045,.075,.010),(0,1,0)),'roble','claro',.04)
    for d in(-.335,.335):P(barre([[x(d,m-.075,-.140),m-.075,z+d],[x(d,m-.052,-.196),m-.052,z+d],[x(d,m,-.198),m,z+d],[x(d,m+.052,-.196),m+.052,z+d],[x(d,m+.075,-.140),m+.075,z+d]],redondo(.034,.010,.003),(0,0,1)),'hierro','hierro')
def mesas(P):
    zz=np.linspace(-.62,1.92,10)
    ambos(P,cose([[(media(z,float(yr(z))-.3)+o,float(yr(z))-.30+h,z) for o,h in((-.02,-.045),(.29,-.035),(.312,-.018),(.312,.018),(.29,.035),(-.02,.042))] for z in zz]),'pintada','amura',.03)
ZO=[1.55,.95,.35,-.25];tope=A([.10,10.2,ZM-.05])
def pies(sg):
    pie=[A([sg*(media(z,float(yr(z))-.3)+.24),float(yr(z))-.24,z]) for z in ZO];return pie,[p+nz(tope*A([sg,1,1])-p)*.62 for p in pie]
