"""Casco: tracas, cintón, amurada, regala, portalón, portas, popa, proa, mesas de guarnición."""
from base import *
VT=np.r_[np.linspace(0,.50,11),np.linspace(.50,.82,8)[1:],[.850,.905,.960,1.]]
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
        for a,b in((0.004,.815),):
            s=curva_s(.002,.998,70);G=[fila(s,v,-.050) for v in np.linspace(a,b,26)];ambos(P,lamina(np.stack(G),.02),'liso','brea',.0)
        c=[0.002]+[s_de_z(z+d,.9) for z,w in HUECOS for d in(-w,w)]+[.985]
        for k in range(0,len(c),2):s=curva_s(c[k],c[k+1],30);ambos(P,lamina(np.stack([fila(s,v,-.071) for v in np.linspace(.81,.985,5)]),.003),'liso','brea',0)
        for i,(a,b) in enumerate(zip(VT[:-1],VT[1:])):
            m=(a+b)/2;mat,col,out=('brea','fondo',0) if b<=.451 else ('brea','brea',.004) if b<=.51 else ('brea','cinta',.055) if .637<m<.683 else ('pintada','ocre',.022) if .774<m<.82 else ('roble','casco',0) if m<.82 else ('pintada','amura',0)
            if m>.82:
                c=[0.]+[s_de_z(z+d,m) for z,w in (HUECOS if .85<m<.96 else [GATE]) for d in(-w,w)]+[1.]
                for k in range(0,len(c),2):
                    n=26 if c[k+1]-c[k]>.2 else 12
                    if c[k+1]-c[k]>.3:q=c[k]+(c[k+1]-c[k])*(.42+.2*(i%2));traca(P,a,b,c[k],q-.0006,n,mat,col,out,.07,.03);traca(P,a,b,q+.0006,c[k+1],n,mat,col,out,.07,.03)
                    else:traca(P,a,b,c[k],c[k+1],n,mat,col,out,.07,.03)
            else:
                x=[0.]+sorted(r.uniform(.2,.8,2 if i%2 else 3).tolist())+[1.]
                for k in range(1,len(x)-1):x[k]=max(x[k],x[k-1]+.16)
                x=[q for q in x if q<.86]+[1.]
                for a0,b0 in zip(x[:-1],x[1:]):traca(P,a,b,a0+(0 if a0==0 else .0007),b0,max(14,int(80*(b0-a0))),mat,col,out,.075,.05 if col!='casco' else .09)
                if i>=8:   # clavos en los topes
                    for q in x[1:-1]:
                        for e in(-.0045,.0045):
                            for v in(a+(b-a)*.28,a+(b-a)*.72):
                                p=fila(np.array([q+e-.002,q+e,q+e+.002]),v,out)[1];n=fila(np.array([q+e-.002,q+e,q+e+.002]),v,out+1)[1]-p
                                for sg in(1,-1):clavo(P,p*A([sg,1,1]),n*A([sg,1,1]),.011,.005,'hierro2' if mat!='roble' else 'oscura','hierro' if mat!='roble' else 'roble',6)
        f=lambda v,d=0.:lambda z:YK+v*(float(yr(z))-YK)+d
        moldura(P,-10.7,10.2,84,f(.683,.012),.022,.040,'cinta','brea');moldura(P,-10.7,10.15,84,f(.637,-.004),.022,.036,'cinta','brea')
        for a,b in((-10.75,GATE[0]-GATE[1]-.1),(GATE[0]+GATE[1]+.1,10.35)):moldura(P,a,b,40,f(.822,.0),.026,.012,'ocre')
        # forro de dentro (palmejares): hasta la cubierta, y en la cámara hasta el alcázar
        def forra(a,b,s0,s1,n):s=np.linspace(s0,s1,n);ambos(P,cose(np.stack([fila(s,a+.0018,-.162),fila(s,b-.0018,-.162),fila(s,b-.0018,-.20),fila(s,b-.004,-.205),fila(s,a+.004,-.205),fila(s,a+.0018,-.20)],1)),'roble','forro',.10)
        vv=np.linspace(.20,.80,14)
        for h,(a,b) in enumerate(zip(vv[:-1],vv[1:])):
            q=.40+.14*(h%3)
            for s0,s1 in((.012,q-.001),(q+.001,.93)):forra(a,b,s0,s1,30)
        se=s_de_z(ZA+.02,.9)
        for a,b in zip(np.linspace(.80,.985,5)[:-1],np.linspace(.80,.985,5)[1:]):forra(a,b,.012,se,18)
        s=curva_s(.012,.93,44);ambos(P,lamina(np.stack([fila(s,v,-.150) for v in np.linspace(.20,.80,18)]),.008),'brea','oscura',0)
        s=np.linspace(.012,se,16);ambos(P,lamina(np.stack([fila(s,v,-.150) for v in np.linspace(.79,.985,5)]),.008),'brea','oscura',0)
        # cuadernas, y curvas donde asientan los baos
        for z in np.arange(-10.0,9.0,.95):
            aq=z<ZA;y=np.linspace((YCAM if aq else YS)-.25,float(yd(z))+(MESETA if aq else 0)-.08,11);p=A([[max(media(z,q)-.25,.04),q,z] for q in y])
            if p[:,0].max()<.35 or abs(z-ZA)<.12:continue
            ambos(P,barre(p,redondo(.125,.12,.012),(0,0,1)),'roble','costilla',.09)
        for z in np.arange(ZA+.55,9.9,.95):
            if any(abs(z-a)<w+.14 for a,w in HUECOS):continue
            p=A([[media_d(z,d)-.135,float(yd(z))+d,z] for d in(.02,.28,.56,.82)]);ambos(P,barre(p,redondo(.105,.115,.012),(0,0,1),[1.08,1.02,.96,.92]),'pintada','dentro',.05)
        # amurada por dentro: tres tablas con su canto
        for d0,d1 in((.05,.29),(.30,.55),(.56,.795)):
            zc=[ZA+.03]+[z+d for z,w in HUECOS for d in(-w-.02,w+.02)]+[8.2]
            for k in range(0,len(zc),2):
                zz=np.linspace(zc[k],zc[k+1],24);x=lambda z,d,o:max(media_d(z,d)-.076-o,.025)
                ambos(P,cose([[(x(z,d0,0),float(yd(z))+d0,z),(x(z,d1,0),float(yd(z))+d1,z),(x(z,d1,.024),float(yd(z))+d1,z),(x(z,d1-.008,.032),float(yd(z))+d1-.008,z),(x(z,d0+.008,.032),float(yd(z))+d0+.008,z),(x(z,d0,.024),float(yd(z))+d0,z)] for z in zz]),'pintada','dentro',.05)
        for a,b in((.832,.876),(.878,.922),(.924,.966)):   # a proa el costado se cierra: aquí las tablas van a escuadra con él
            s=curva_s(s_de_z(8.19,.9),.992,20);ambos(P,cose(np.stack([fila(s,a,-.074),fila(s,b,-.074),fila(s,b,-.098),fila(s,b-.0015,-.106),fila(s,a+.0015,-.106),fila(s,a,-.098)],1)),'pintada','dentro',.05)
        # regala: tabla ancha con el canto redondeado, en tramos con su junta, y el batayol debajo
        pf=A([(-.155,-.045),(.155,-.045),(.176,-.024),(.180,.004),(.168,.028),(.138,.044),(-.138,.044),(-.168,.028),(-.180,.004),(-.176,-.024)])
        for a,b in((-10.86,-7.6),(-7.594,-4.6),(-4.594,GATE[0]-GATE[1]),(GATE[0]+GATE[1],2.0),(2.006,5.6),(5.606,None)):
            zz=np.linspace(a,b,18) if b is not None else np.r_[np.linspace(a,8.3,12),8.3+2.65*np.sin(np.linspace(0,PI/2,18))[1:]]
            p=A([[max(media(z,float(yr(z))-.01)-.05,.03),float(yr(z))+.035,z] for z in zz]);ambos(P,barre(p,pf),'roble','regala',.07)
            for z in np.linspace(zz[0]+.12,min(zz[-1],9.4)-.12,max(2,int((zz[-1]-zz[0])/.8))):
                for o in(-.09,.09):
                    for sg in(1,-1):clavo(P,A([sg*(media(z,float(yr(z))-.01)-.05+o),float(yr(z))+.079,z]),[0,1,0],.013,.003,'claro','roble',7)
        for a,b in((-10.8,GATE[0]-GATE[1]-.02),(GATE[0]+GATE[1]+.02,10.0)):moldura(P,a,b,30,lambda z:float(yr(z))-.035,.024,.026,'regala','roble')
        for sg in(1,-1):   # portalón
            for e in(-1,1):
                z=GATE[0]+e*(GATE[1]+.05);y0=float(yd(z))-.12;y1=float(yr(z))+.10;xa,xb=media(z,y0)-.05,media(z,y1-.1)-.05
                P(barre([[sg*xa,y0,z],[sg*(xa+xb)/2,(y0+y1)/2,z],[sg*xb,y1,z]],redondo(.13,.20,.014),(0,0,1)),'roble','regala',.04);P(torno(suave([(.05,-.02),(.085,0),(.088,.03),(.05,.05),(.066,.10),(.045,.145),(.012,.155)]),18).en((sg*xb,y1,z)),'roble','oscura')
                for y in(YP0,YP1):c=A([sg*XP0,y,z-e*.055]);P(aro(.026,.007,16,7).en(c,rot(0,0,PI/2)),'hierro','hierro')
            z=np.linspace(GATE[0]-GATE[1],GATE[0]+GATE[1],5);P(barre([[sg*(media_d(q,.03)-.10),float(yd(q))+.035,q] for q in z],[(-.16,-.05),(.16,-.05),(.16,.022),(.14,.042),(-.14,.042),(-.16,.022)]),'roble','regala',.03)
            # escala de tojinos por fuera del portalón
            for k,v in enumerate((.52,.578,.612,.705,.752,.80)):y=YK+v*(float(yr(GATE[0]))-YK);x=media(GATE[0],y)+.02;P(caja((sg*(x+.05),y,GATE[0]),(.12,.045,.40),b=.014),'roble','claro',.06)
        # trancanil va en cubierta. Quilla, roda, codaste
        P(barre([[0,YK-.10,-9.95],[0,YK-.10,-4],[0,YK-.10,1],[0,YK-.10,6.9]],redondo(.22,.32,.02)),'brea','fondo',.03)
        vv=np.linspace(0,1.0,22);p=A([[0,YK+v*(yr(11.0)-YK),zbo(min(v,1))+.04] for v in vv]);p[0]=[0,YK-.2,6.8];P(barre(p,redondo(.18,.34,.03),(1,0,0)),'roble','oscura',.03)
        # tajamar: la pieza que corta el agua y sube en voluta bajo el bauprés
        zq=lambda y:float(np.interp(y,[float(q[1]) for q in p],[float(q[2]) for q in p]))
        L=[(-.5,.10),(.1,.14),(.7,.19),(1.3,.26),(1.85,.35),(2.35,.48),(2.75,.66),(3.05,.86),(3.25,.96)];q=A([[0,y,zq(y)+.12+a] for y,a in L]);ba=A([[0,y,zq(y)+.10] for y,_ in L])
        o=[]
        for a,b in zip(q,ba):o.append([(-.055,b[1],b[2]),(.055,b[1],b[2]),(.048,a[1],a[2]-.03),(.026,a[1],a[2]),(-.026,a[1],a[2]),(-.048,a[1],a[2]-.03)])
        P(cose(o),'roble','oscura',.03)
        t=np.linspace(0,2.15*2*PI,54);R=.20*np.exp(-t/7.2);c=A([0,3.33,zq(3.25)+.98]);e=A([c+A([0,math.sin(w+.6)*k,math.cos(w+.6)*k]) for w,k in zip(t,R)]);P(tubo(e,np.linspace(.052,.018,54),10,(1,0,0)),'pintada','ocre',.02);P(torno([(.03,-.06),(.034,0),(.03,.06)],12).en(c,rot(0,0,PI/2)),'pintada','ocre')
        for s in(1,-1):
            g=curva([(s*.10,2.80,zq(2.8)-.02),(s*.09,2.88,zq(2.8)+.32),(s*.07,3.06,zq(3.05)+.62),(s*.055,3.21,zq(3.25)+.84)],14);P(tubo(g,np.linspace(.045,.03,14),8),'pintada','ocre',.02)
            # escobenes: por aquí sale el cabo del ancla
            c=A([s*.27,3.06,10.78]);n=nz(A([s*.55,-.12,.83]));u=nz(np.cross([0,1.,0],n));Rm=np.stack([u,n,np.cross(u,n)],1);P(aro(.075,.030,22,9).en(c,Rm),'hierro','plomo');P(torno([(.076,-.16),(.082,-.16),(.082,0),(.076,0)],22).en(c,Rm),'hierro','negro') if False else None;P(torno([(.066,-.03),(.068,.0),(.0,.002)],20).en(c-n*.0,Rm),'liso','negro',0)
        vv=np.linspace(0,1,10);p=A([[0,YK+v*(yr(ZB)-YK)-.1,zst(v)-.10] for v in vv]);P(barre(p,redondo(.20,.24,.02),(1,0,0)),'roble','oscura',.03)
        popa(P);alcazar(P)
        portas(P);mesas(P)

# ---- popa: espejo con cuatro ventanas, dos a cada lado del timón, y su coronamiento
Y1=float(yr(ZB))
def tw(y):v=(y-YK)/(Y1-YK);return float(ancho(0.,min(v,1.)))-.01-max(0,y-Y1)*.10
def tz(y):v=(y-YK)/(Y1-YK);return float(zst(min(v,1.)))-max(0,y-Y1)*.19
VX=(-1.44,-.56,.56,1.44);VY=1.46;TOPE=Y1+.80
def espejo(P,y0,y1,x0f,x1f,mat,col,o=0.,e=.07,var=.05):
    ys=[y0+.002,y0+.012,(y0+y1)/2,y1-.012,y1-.002];G=A([[[x0f(tw(y))*(1-k)+x1f(tw(y))*k,y,tz(y)-o+(.008 if j in(0,4) else 0)] for k in np.linspace(0,1,7)] for j,y in enumerate(ys)]);m=lamina(G,.05);m.U=m.U[...,::-1];P(m,mat,col,var)
def popa(P):
    lad=lambda a:lambda w:a
    ysp=np.r_[np.linspace(-2.25,0.,12),.17,.34,.50,.66,.82,.98,1.98,2.14,2.30,2.46,2.62,2.78,2.94,3.10,3.26,3.42,3.58,3.70]
    for y0,y1 in zip(ysp[:-1],ysp[1:]):
        mat,col=('brea','fondo') if y1<=-.19 else ('brea','brea') if y1<=.01 else ('pintada','amura') if y0>=2.13 else ('brea','cinta') if abs(y0-.82)<.01 else ('roble','casco')
        if y0==.98:
            c=[lambda w:-w]+[lad(q) for x in VX for q in(x-.35,x+.35)]+[lambda w:w]
            for k in range(0,len(c),2):
                for yy in np.linspace(.98,1.98,6)[:-1]:espejo(P,yy,yy+.20,c[k],c[k+1],'pintada','ocre')
        else:espejo(P,y0,y1,lambda w:-w,lambda w:w,mat,col)
    for sx in VX:
        z=tz(VY);R=rot(-.188,0,0)
        for g,d,t in((.012,.25,0),(.034,.75,1)):P(caja((sx,VY,z+g),(.64,.84,.016),R),'vidrio','negro',0);P.p[-1]=('vidrios',*P.p[-1][1:6],d)
        for dx in(-.107,.107):P(caja((sx+dx,VY,z+.006),(.022,.86,.05),R,b=.006),'pintada','crema')
        for dy in(-.255,-.085,.085,.255):P(caja((sx,VY+dy,tz(VY+dy)+.005),(.66,.020,.046),b=.006),'pintada','crema')
        for d in(-.365,.365):P(caja((sx+d,VY,z-.010),(.085,1.02,.13),R,b=.016),'roble','regala');P(torno(suave([(.024,-.42),(.034,-.38),(.020,-.34),(.030,0),(.020,.34),(.034,.38),(.024,.42)]),12).en((sx+d,VY,z-.085),R),'pintada','ocre')
        P(caja((sx,VY-.51,tz(VY-.51)-.03),(.88,.080,.19),b=.018),'roble','regala');P(caja((sx,VY+.505,tz(VY+.505)-.03),(.86,.07,.17),b=.016),'roble','regala')
        t=np.linspace(-1,1,17);P(barre([[sx+.41*q,VY+.555+.11*(1-q*q),tz(VY+.6)-.05] for q in t],redondo(.10,.05,.014),(0,1,0)),'pintada','ocre',.02)
    for y,r in((.90,.034),(2.16,.030),(3.02,.036),(3.60,.024)):
        q=np.linspace(-1,1,17);t=np.arange(10)*2*PI/10;P(barre([[tw(y)*k,y,tz(y)-.045] for k in q],np.stack([np.cos(t)*r,np.sin(t)*r],1)),'pintada','ocre',.02)
    def hoja(p,q,r,b=.0):P(tubo(curva([p,(A(p)+q)/2+A([0,b,-.012]),q],12),np.maximum(.004,r*np.sin(np.linspace(.05,PI-.02,12))**.8),9,(0,0,1)),'pintada','ocre',.03)
    zc=lambda y:tz(y)-.062
    for s in(1,-1):   # talla dorada: roleos de más a menos hacia las bandas, una estrella por lado y guirnalda debajo del coronamiento
        for x0,y0,R0,g,f in((.62,2.62,.23,1,.4),(1.22,2.56,.18,-1,.2),(1.74,2.62,.13,1,.9),(.62,3.30,.13,-1,1.),(1.62,3.30,.13,1,.4)):
            t=np.linspace(0,3.4*PI,46);R=R0*np.exp(-t/5.2);e=A([(s*(x0+math.cos(w+f)*k*g),y0+math.sin(w+f)*k,zc(y0+math.sin(w+f)*k)) for w,k in zip(t,R)]);P(tubo(e,np.linspace(R0*.19,.010,46),9,(0,0,1)),'pintada','ocre',.02);P(torno(suave([(.001,-.016),(.022,-.010),(.026,.002),(.001,.022)]),12).en((s*x0,y0,zc(y0)-.004),rot(-PI/2)),'pintada','ocre')
        for a,b,r,k in(((.22,2.42),(.50,2.36),.030,-.03),((.84,2.40),(1.10,2.36),.026,-.03),((.86,2.80),(1.14,2.76),.024,.03),((1.40,2.44),(1.66,2.44),.024,-.04),((1.90,2.62),(2.14,2.80),.026,-.05),((.40,2.74),(.24,2.90),.020,.02),((.78,3.30),(1.02,3.22),.022,-.03),((1.46,3.30),(1.24,3.22),.022,-.03),((1.78,3.30),(2.04,3.38),.022,-.02),((.46,3.30),(.22,3.38),.020,-.02)):hoja((s*a[0],a[1],zc(a[1])),(s*b[0],b[1],zc(b[1])),r,k)
        for q in range(6):t=q*2*PI/6+PI/2;hoja((s*1.13,3.32,zc(3.32)),(s*1.13+.095*math.cos(t),3.32+.095*math.sin(t),zc(3.32)),.021)
        p=A([[s*(tw(y)-.12),y,tz(y)+.13] for y in np.linspace(-1.2,3.62,20)]);P(barre(p,redondo(.22,.22,.02),(1,0,0)),'roble','regala',.04)
        P(barre([[s*(tw(y)-.0),y,tz(y)-.02] for y in np.linspace(-.6,3.66,22)],redondo(.080,.080,.02),(1,0,0)),'pintada','ocre',.02)
    k=np.linspace(-1,1,25);w=tw(TOPE)
    P(barre([[(w+.05)*q,TOPE-.02+.07*(1-q*q),tz(TOPE)+.02] for q in k],[(-.12,-.045),(.12,-.045),(.142,-.02),(.142,.012),(.12,.04),(-.12,.04),(-.142,.012),(-.142,-.02)]),'roble','regala',.03)
    m=lamina(A([[[w*q*.985,3.66+h*(TOPE-3.70+.07*(1-q*q)+.02),tz(3.7)+.03] for q in k] for h in(0,.5,1)]),.06);m.U=m.U[...,::-1];P(m,'pintada','amura')
    for y0,y1 in((2.98,3.22),(3.225,3.46),(3.465,3.68)):   # por dentro, tablas
        P(caja((0,(y0+y1)/2,tz(y0)+.095),(2*tw(y0)-.36,y1-y0-.004,.030),b=.007),'pintada','dentro',.05)
    for y in(-2.0,-1.0,0.,1.0,2.4):
        for s in(1,-1):P(caja((s*.105,y,tz(y)-.14),(.016,.065,.42),b=.005),'hierro','hierro')
        P(torno([(.032,-.07),(.038,-.06),(.038,.06),(.032,.07)],12).en((0,y,tz(y)-.33)),'hierro','hierro')
    for s in(1,-1):farol(P,s*2.05,TOPE+.17,tz(TOPE)+.02,1.7)
# ---- alcázar: antepecho con balaustres, frente con la puerta de la cámara, tambucho y dos subidas
PF=suave([(.026,0),(.030,.015),(.022,.05),(.034,.11),(.036,.15),(.022,.21),(.028,.25),(.024,.30)],3)
def alcazar(P):
    xo=lambda z,h:media(z,float(yr(z)))-.035-.05*h
    zz=np.linspace(-10.86,ZA+.02,26)
    for o,mat,col in((0.,'pintada','amura'),(-.040,'pintada','dentro')):
        for h0,h1 in((.07,.23),(.234,.40)):
            ambos(P,cose([[(xo(z,h0)+o,float(yr(z))+h0,z),(xo(z,h1)+o,float(yr(z))+h1,z),(xo(z,h1)+o-.036,float(yr(z))+h1,z),(xo(z,h0)+o-.036,float(yr(z))+h0,z)] for z in zz]),mat,col,.04)
    f=lambda h,o,r_,mat='roble',col='regala':ambos(P,barre([[xo(z,h)-.036+o,float(yr(z))+h,z] for z in zz],r_,(0,1,0)),mat,col,.04)
    f(.425,0.,redondo(.13,.045,.012));f(.805,0.,[(-.10,-.030),(.10,-.030),(.122,-.012),(.122,.012),(.10,.034),(-.10,.034),(-.122,.012),(-.122,-.012)]);f(.735,.0,redondo(.09,.03,.008),'pintada','ocre')
    for z in np.arange(-10.66,ZA-.12,.235):
        for s in(1,-1):P(torno(PF,12).en((s*(xo(z,.6)-.036),float(yr(z))+.437,z),None,(1.12,.945,1.12)),'pintada','ocre',.03)
    for z in(-9.1,-7.0,ZA+.0):
        for s in(1,-1):P(barre([[s*(xo(z,h)-.036),float(yr(z))+h,z] for h in(-.0,.4,.79)],redondo(.105,.12,.014),(0,0,1)),'roble','regala',.04)
    for s in(1,-1):   # voluta que baja del antepecho a la regala
        y=float(yr(ZA));x=s*(xo(ZA,.4)-.036);t=np.linspace(0,1,16);P(barre([[x,y+.78-.70*(q*q*(3-2*q)),ZA+.05+.62*q] for q in t],redondo(.10,.13,.02),(1,0,0),np.linspace(1,.62,16)),'pintada','ocre',.02)
        w=np.linspace(0,2.1*2*PI,40);R=.095*np.exp(-w/7.5);P(tubo([(x,y+.155+k*math.sin(-w_+PI/2),ZA+.66+k*math.cos(-w_+PI/2)) for w_,k in zip(w,R)],np.linspace(.034,.012,40),9,(1,0,0)),'pintada','ocre')
    # frente del alcázar
    top=lambda x:float(yq(x,ZA))-.06;w=media_d(ZA,.5)-.10;an=.172
    for x in np.arange(-w+an/2,w,an):
        if abs(x)<.50 or any(a-.02<x*q<b+.02 for a,b in((1.03,1.41),) for q in(1,-1)):
            if abs(x)<.50:continue
            for a,b in((float(yc(x,ZA)),2.02),(2.44,top(x))):P(caja((x,(a+b)/2,ZA),(an-.004,b-a,.05),b=.008),'pintada','amura',.05)
            continue
        P(caja((x,(float(yc(x,ZA))+top(x))/2,ZA),(an-.004,top(x)-float(yc(x,ZA)),.05),b=.008),'pintada','amura',.05)
    for s in(1,-1):
        P(caja((s*1.22,2.23,ZA+.0),(.38,.42,.014)),'vidrio','negro',0);P.p[-1]=(*P.p[-1][:6],.25)
        for d in(-.215,.215):P(caja((s*1.22+d,2.23,ZA+.012),(.055,.50,.085),b=.010),'roble','regala')
        for d in(-.225,.225):P(caja((s*1.22,2.23+d,ZA+.016),(.50,.055,.095),b=.010),'roble','regala')
        P(caja((s*1.22,2.23,ZA+.012),(.020,.42,.034),b=.005),'pintada','crema');P(caja((s*1.22,2.23,ZA+.012),(.38,.020,.034),b=.005),'pintada','crema')
        P(caja((s*.49,2.30,ZA+.0),(.085,1.10,.13),b=.014),'roble','regala')
        for i in range(2):   # las dos hojas de la puerta, abiertas contra el frente
            P(caja((s*(.645+.0),2.05+.50*i,ZA+.055),(.21,.46,.032),b=.010),'roble','roble2',.05)
        P(caja((s*.645,2.30,ZA+.045),(.24,1.02,.030),b=.008),'roble','oscura');P(torno([(.012,0),(.020,.014),(.018,.026),(.001,.030)],12).en((s*.72,2.28,ZA+.07),rot(PI/2)),'bronce','bronce')
        for y in(1.95,2.62):P(caja((s*.60,y,ZA+.075),(.17,.035,.008),b=.003),'hierro','hierro')
    q=np.linspace(-1,1,9);P(barre([[k*(w+.04),float(yq(k*w,ZA))-.075,ZA+.035] for k in q],redondo(.13,.10,.02),(0,1,0)),'roble','regala',.03);t=np.arange(10)*2*PI/10;P(barre([[k*(w+.02),float(yq(k*w,ZA))-.155,ZA+.035] for k in q],np.stack([np.cos(t)*.026,np.sin(t)*.026],1)),'pintada','ocre',.02)
    # barandilla del frente, con paso en las dos subidas y en el tambucho
    for a,b in((.52,1.56),(2.44,w-.10)):
        for s in(1,-1):
            for x in(a,b):P(caja((s*x,float(yq(x,ZA))+.40,ZA-.055),(.085,.84,.085),b=.012),'roble','regala',.04);P(torno(suave([(.040,0),(.052,.012),(.046,.04),(.058,.07),(.030,.105),(.002,.115)],2),14).en((s*x,float(yq(x,ZA))+.815,ZA-.055)),'pintada','ocre')
            for h,t_ in((.09,.045),(.76,.06)):P(caja((s*(a+b)/2,float(yq((a+b)/2,ZA))+h,ZA-.055),(b-a,t_,.095 if h>.5 else .06),b=.012),'roble','regala',.04)
            n=max(2,int((b-a)/.155))
            for i in range(1,n):x=a+(b-a)*i/n;P(torno(PF,12).en((s*x,float(yq(x,ZA))+.105,ZA-.055),None,(1.12,2.08,1.12)),'pintada','ocre',.03)
    # subidas: cinco peldaños con sus zancas y un pasamanos
    for a,b in ALC:
        xm=(a+b)/2;y0=float(yc(xm,-4.3));y1=float(yq(xm,ZA))
        for i in range(1,5):y=y0+(y1-y0)*i/5;z=-4.3-1.1*(i-.5)/4.55;P(caja((xm,y-.022,z-.02),(.74,.044,.27),b=.012,n=2),'roble','claro',.06)
        for s in(1,-1):
            p=A([[xm+s*.392,y0+.04,-4.14],[xm+s*.392,(y0+y1)/2-.07,-4.80],[xm+s*.392,y1-.20,ZA+.03]]);P(barre(p,redondo(.05,.26,.012),(1,0,0)),'roble','roble2',.03)
        s=1 if xm>0 else -1;x=xm-s*.392;P(caja((x,y0+.42,-4.20),(.07,.86,.07),b=.012),'roble','regala');P(torno(suave([(.034,0),(.046,.012),(.040,.035),(.050,.06),(.002,.10)],2),14).en((x,y0+.845,-4.20)),'pintada','ocre')
        P(barre(curva([(x,y0+.78,-4.20),(x,y0+1.28,-4.80),(x,y1+.72,ZA-.02)],10),redondo(.06,.05,.018,2),(1,0,0)),'roble','claro',.03)
    # tambucho: por aquí se baja a la cámara sin agacharse
    yb=lambda z:float(yq(0,z))-.05;H=lambda z:.36+.60*np.clip((z+6.80)/1.40,0,1)
    for s in(1,-1):
        for k in range(4):
            a,b=[-6.80+1.42*q for q in(k/4,(k+1)/4)];P(cose([[(s*.505+d,yb(z),z),(s*.505+d,yb(z)+H(z),z)][::1]+[(s*.505+d+.04*0,yb(z)+H(z),z+.001),(s*.505+d,yb(z),z+.001)] for z in(a+.002,b-.002) for d in(0,)]),'roble','roble2',.05) if False else P(cose([[(s*.505+d,yb(z),z) for d in(-.02,.02)]+[(s*.505+d,yb(z)+H(z),z) for d in(.02,-.02)] for z in(a+.002,b-.002)]),'pintada','amura',.05)
        P(barre([[s*.505,yb(z)+H(z)+.012,z] for z in(-6.83,-6.1,ZA+.04)],redondo(.085,.04,.012),(0,1,0)),'roble','regala',.03);P(caja((s*.505,yb(ZA)+.49,ZA+.01),(.085,.98,.085),b=.012),'roble','regala',.03)
        P(barre([[s*.505,yb(z)+.03,z] for z in(-6.86,-6.1,ZA-.0)],redondo(.13,.09,.012),(0,1,0)),'roble','regala',.03)
    P(caja((0,yb(-6.8)+.18,-6.80),(1.0,.36,.045),b=.008),'pintada','amura');P(caja((0,yb(-6.8)+.03,-6.82),(1.13,.09,.12),b=.012),'roble','regala')
    for k in range(5):   # techo de tablas, en curva
        x=(k-2)*.215;P(cose([[(x+d,yb(z)+H(z)+.035+.035*(1-((x+d)/.55)**2)+h,z) for d,h in((-.106,0),(.106,0),(.106,.024),(-.106,.024))] for z in(-6.86,-6.1,ZA+.09)]),'roble','claro',.09)
    P(barre([[x,yb(ZA)+H(ZA)+.06+.035*(1-(x/.55)**2),ZA+.09] for x in np.linspace(-.55,.55,9)],redondo(.05,.07,.014),(0,0,1)),'roble','regala',.03)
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
        ya0,ya1=[YK+v*(float(yr(z))-YK) for v in(.850,.960)]
        for sg in(1,-1):
            for d in(-.35,.35):P(barre([[sg*(media(z+d,q)-.04),q,z+d] for q in(ya0-.05,(ya0+ya1)/2,ya1+.05)],redondo(.09,.155,.014),(0,0,1)),'pintada','rojo',.03)
            for q in(ya0,ya1):P(barre([[sg*(media(z+d,q)-.04),q,z+d] for d in(-.38,0,.38)],redondo(.08,.165,.014),(0,1,0)),'pintada','rojo',.03)
            # la tapa, levantada: por fuera del color del casco y por dentro roja, con sus dos bisagras
            a=math.radians(74);h=ya1-ya0-.04;c=A([sg*(media(z,ya1)+.045),ya1+.045,z]);d=A([sg*math.sin(a),-math.cos(a)*.0+.28*0+math.cos(a),0]);d=nz(A([sg*.96,.30,0]));n=nz(np.cross(d,[0,0,1.])*sg);R=np.stack([d,n if n[1]>0 else -n,np.cross(d,n if n[1]>0 else -n)],1)
            for k in range(2):P(caja(c+d*(h*(.25+.5*k)+.02)+R[:,1]*.014,(h/2-.004,0.030,.66),R,.007),'pintada','amura',.03);P(caja(c+d*(h*(.25+.5*k)+.02)-R[:,1]*.014,(h/2-.02,.026,.61),R,.007),'pintada','rojo',.03)
            for e in(-.22,.22):P(caja(c+d*(h*.45)+R[:,1]*.034+A([0,0,e]),(h*.86,.010,.042),R,.004),'hierro','hierro');P(torno([(.020,-.035),(.020,.035)],10).en(c+A([0,.0,e]),rot(PI/2)),'hierro','hierro')
            for e in(-.22,.22):soga(P,[c+d*(h*.86)+R[:,1]*.03+A([0,0,e]),c+d*(h*.42)+A([0,.12,e*.9]),A([sg*(media(z,float(yr(z)))+.06),float(yr(z))+.0,z+e*.8])],.008,'cabo2',8,6)
def mesas(P):
    zz=np.linspace(.55,3.20,10)
    ambos(P,cose([[(media(z,float(yr(z))-.3)+o,float(yr(z))-.30+h,z) for o,h in((-.02,-.045),(.33,-.035),(.352,-.018),(.352,.018),(.33,.035),(-.02,.042))] for z in zz]),'pintada','amura',.03)
ZO=[2.86,2.22,1.58,.94];tope=A([.11,14.35,ZM-.10])
def pies(sg):
    pie=[A([sg*(media(z,float(yr(z))-.3)+.27),float(yr(z))-.24,z]) for z in ZO];return pie,[p+nz(tope*A([sg,1,1])-p)*.66 for p in pie]
YP0,YP1=[float(yd(GATE[0]))+d for d in(.40,.80)];XP0=media_d(GATE[0],.6)-.10
