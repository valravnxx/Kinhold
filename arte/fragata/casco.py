"""Casco de la fragata: tracas, cintón, amurada, regala, portalón, portas, popa, proa, mesas de guarnición."""
from base import *
VT=np.r_[np.linspace(0,.575,14),np.linspace(.575,.82,10)[1:],[.850,.905,.960,1.]]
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
_ex=1.02;_ey=4.72;_ez=max(z for z in np.linspace(15.0,17.0,400) if media(z,_ey)>_ex)
ESCO=(_ex,_ey,_ez+.02,1.,-(media(_ez+.02,_ey)-media(_ez-.10,_ey))/.12)
def casco(P):
    r=np.random.default_rng(8)
    with P.grupo('casco'):
        # base oscura detrás de las juntas: se ve la brea del calafateo, nunca el hueco
        for a,b in((0.004,.815),):
            s=curva_s(.002,.998,70);G=[fila(s,v,-.050) for v in np.linspace(a,b,26)];ambos(P,lamina(np.stack(G),.02),'liso','brea',.0)
        c=[0.002]+[s_de_z(z+d,.9) for z,w in HUECOS for d in(-w,w)]+[.9988]
        for k in range(0,len(c),2):s=curva_s(c[k],c[k+1],30);ambos(P,lamina(np.stack([fila(s,v,-.071) for v in np.linspace(.81,.985,5)]),.003),'liso','brea',0)
        s=np.linspace(.965,1.,14)   # macizo de proa: cierra las juntas contra la roda, cruzando el eje
        def mz(v):q=punto(s,v)-A([0,0,.082]);return np.r_[q,[[-.12,q[-1][1],q[-1][2]]]]
        ambos(P,lamina(np.stack([mz(v) for v in np.linspace(.80,.982,7)]),.04),'brea','oscura',0)
        for i,(a,b) in enumerate(zip(VT[:-1],VT[1:])):
            m=(a+b)/2;mat,col,out=('brea','fondo',0) if b<=.532 else ('brea','brea',.004) if b<=.576 else ('brea','cinta',.055) if .629<m<.711 else ('pintada','amura',.018) if .791<m<.82 else ('roble','casco',0) if m<.82 else ('pintada','ocre',0) if .85<m<.96 else ('pintada','amura',0)
            if m>.82:
                c=[0.]+[s_de_z(z+d,m) for z,w in (HUECOS if .85<m<.96 else [GATE]) for d in(-w,w)]+[1.]
                for k in range(0,len(c),2):
                    n=26 if c[k+1]-c[k]>.2 else 12
                    if c[k+1]-c[k]>.3:q=c[k]+(c[k+1]-c[k])*(.42+.2*(i%2));traca(P,a,b,c[k],q-.0006,n,mat,col,out,.07,.03);traca(P,a,b,q+.0006,c[k+1],n,mat,col,out,.07,.03)
                    else:traca(P,a,b,c[k],c[k+1],n,mat,col,out,.07,.03)
            else:
                x=[0.]+sorted(r.uniform(.16,.8,3 if i%2 else 4).tolist())+[1.]
                for k in range(1,len(x)-1):x[k]=max(x[k],x[k-1]+.16)
                x=[q for q in x if q<.84]+[1.]
                for a0,b0 in zip(x[:-1],x[1:]):traca(P,a,b,a0+(0 if a0==0 else .0007),b0,max(16,int(100*(b0-a0))),mat,col,out,.075,.05 if col!='casco' else .09)
                if i>=11:   # clavos en los topes
                    for q in x[1:-1]:
                        for e in(-.0045,.0045):
                            for v in(a+(b-a)*.28,a+(b-a)*.72):
                                p=fila(np.array([q+e-.002,q+e,q+e+.002]),v,out)[1];n=fila(np.array([q+e-.002,q+e,q+e+.002]),v,out+1)[1]-p
                                for sg in(1,-1):clavo(P,p*A([sg,1,1]),n*A([sg,1,1]),.011,.005,'hierro2' if mat!='roble' else 'oscura','hierro' if mat!='roble' else 'roble',6)
        f=lambda v,d=0.:lambda z:YK+v*(float(yr(z))-YK)+d
        [moldura(P,-15.6,16.2,120,f(q,d),.024,.042,'cinta','brea') for q,d in((.7113,.012),(.6292,-.004))]
        for a,b in((-16.1,GATE[0]-GATE[1]-.1),(GATE[0]+GATE[1]+.1,16.5)):moldura(P,a,b,40,f(.847,.0),.022,.008,'crema');moldura(P,a if a>-16 else -16.31,b,40,f(.963,.0),.020,.006,'crema')
        # forro de dentro (palmejares): hasta la cubierta, y en la cámara hasta el alcázar
        def forra(a,b,s0,s1,n):s=np.linspace(s0,s1,n);ambos(P,cose(np.stack([fila(s,a+.0018,-.162),fila(s,b-.0018,-.162),fila(s,b-.0018,-.20),fila(s,b-.004,-.205),fila(s,a+.004,-.205),fila(s,a+.0018,-.20)],1)),'roble','forro',.10)
        vv=np.linspace(.20,.80,14)
        for h,(a,b) in enumerate(zip(vv[:-1],vv[1:])):
            q=.40+.14*(h%3)
            for s0,s1 in((.0008,q-.001),(q+.001,.985)):forra(a,b,s0,s1,34)
        s=curva_s(.0008,.985,50);ambos(P,lamina(np.stack([fila(s,v,-.150) for v in np.linspace(.20,.80,18)]),.008),'brea','oscura',0)
        # cuadernas, y curvas donde asientan los baos
        for z in np.arange(-14.2,14.6,.95):
            y=np.linspace(YS-.25,float(yd(z))-.08,17);p=A([[max(media(z,q)-.25,.04),q,z] for q in y])
            if p[:,0].max()<.35:continue
            ambos(P,barre(p,redondo(.125,.12,.012),(0,0,1)),'roble','costilla',.09)
        for z in np.arange(-14.6,14.6,.95):
            if any(abs(z-a)<w+.14 for a,w in HUECOS):continue
            p=A([[media_d(z,d)-.135,float(yd(z))+d,z] for d in(.02,.28,.56,.82)]);ambos(P,barre(p,redondo(.105,.115,.012),(0,0,1),[1.08,1.02,.96,.92]),'pintada','dentro',.05)
        # amurada por dentro: tres tablas con su canto
        for d0,d1 in((.05,.29),(.30,.55),(.56,.795)):
            zc=[-15.75]+[z+d for z,w in HUECOS for d in(-w-.02,w+.02)]+[13.4]
            for k in range(0,len(zc),2):
                zz=np.linspace(zc[k],zc[k+1],24);x=lambda z,d,o:max(media_d(z,d)-.076-o,.025)
                ambos(P,cose([[(x(z,d0,0),float(yd(z))+d0,z),(x(z,d1,0),float(yd(z))+d1,z),(x(z,d1,.024),float(yd(z))+d1,z),(x(z,d1-.003,.032),float(yd(z))+d1-.003,z),(x(z,d0+.003,.032),float(yd(z))+d0+.003,z),(x(z,d0,.024),float(yd(z))+d0,z)] for z in zz]),'pintada','dentro',.05)
        for a,b in((.832,.876),(.878,.922),(.924,.966)):   # a proa el costado se cierra: aquí las tablas van a escuadra con él
            s=curva_s(s_de_z(13.39,.9),.9995,34);ambos(P,cose(np.stack([fila(s,a,-.074),fila(s,b,-.074),fila(s,b,-.098),fila(s,b-.0015,-.106),fila(s,a+.0015,-.106),fila(s,a,-.098)],1)),'pintada','dentro',.05)
        # regala: tabla ancha con el canto redondeado, en tramos con su junta, y el batayol debajo
        pf=A([(-.155,-.045),(.155,-.045),(.176,-.024),(.180,.004),(.168,.028),(.138,.044),(-.138,.044),(-.168,.028),(-.180,.004),(-.176,-.024)])
        for a,b in((ZA+.02,GATE[0]-GATE[1]),(GATE[0]+GATE[1],4.4),(4.406,ZP-.02)):
            zz=np.linspace(a,b,18);p=A([[media(z,float(yr(z))-.01)-.05,float(yr(z))+.035,z] for z in zz]);ambos(P,barre(p,pf),'roble','regala',.07)
            for z in np.linspace(zz[0]+.12,zz[-1]-.12,max(2,int((zz[-1]-zz[0])/.8))):
                for o in(-.09,.09):
                    for sg in(1,-1):clavo(P,A([sg*(media(z,float(yr(z))-.01)-.05+o),float(yr(z))+.079,z]),[0,1,0],.013,.003,'claro','roble',7)
        for a,b in((ZA,GATE[0]-GATE[1]-.02),(GATE[0]+GATE[1]+.02,ZP)):moldura(P,a,b,30,lambda z:float(yr(z))-.035,.024,.026,'regala','roble')
        for sg in(1,-1):   # portalón
            for e in(-1,1):
                z=GATE[0]+e*(GATE[1]+.05);y0=float(yd(z))-.12;y1=float(yr(z))+.10;xa,xb=media(z,y0)-.05,media(z,y1-.1)-.05
                P(barre([[sg*xa,y0,z],[sg*(xa+xb)/2,(y0+y1)/2,z],[sg*xb,y1,z]],redondo(.13,.20,.014),(0,0,1)),'roble','regala',.04);P(torno(suave([(.05,-.02),(.085,0),(.088,.03),(.05,.05),(.066,.10),(.045,.145),(.012,.155)]),18).en((sg*xb,y1,z)),'roble','oscura')
                for y in(YP0,YP1):c=A([sg*XP0,y,z-e*.055]);P(aro(.026,.007,16,7).en(c,rot(0,0,PI/2)),'hierro','hierro')
            z=np.linspace(GATE[0]-GATE[1],GATE[0]+GATE[1],5);P(barre([[sg*(media_d(q,.03)-.10),float(yd(q))+.035,q] for q in z],[(-.16,-.05),(.16,-.05),(.16,.022),(.14,.042),(-.14,.042),(-.16,.022)]),'roble','regala',.03)
            P(barre([[sg*(media_d(q,-.04)-.045),float(yd(q))-.055,q] for q in z],redondo(.10,.20,.014),(0,1,0)),'roble','regala',.03)
            # escala de tojinos por fuera del portalón
            for k,v in enumerate((.52,.565,.612,.660,.722,.768,.808)):y=YK+v*(float(yr(GATE[0]))-YK);x=media(GATE[0],y)+.02;P(caja((sg*(x+.05),y,GATE[0]),(.12,.045,.40),b=.014),'roble','claro',.06)
        # trancanil va en cubierta. Quilla, roda, codaste
        P(barre([[0,YK-.10,-14.8],[0,YK-.10,-5],[0,YK-.10,4],[0,YK-.10,11.1]],redondo(.22,.32,.02)),'brea','fondo',.03)
        vv=np.linspace(0,1.0,22);p=A([[0,YK+v*(yr(17.1)-YK),zbo(min(v,1))+.04] for v in vv]);p[0]=[0,YK-.2,10.75];p=np.r_[p,[[0,float(yr(17.1))+.7,17.16],[0,float(yr(17.1))+1.50,17.14]]];P(barre(p,redondo(.27,.34,.04),(1,0,0)),'roble','oscura',.03)
        # tajamar: la pieza que corta el agua y sube en voluta bajo el bauprés
        zq=lambda y:float(np.interp(y,[float(q[1]) for q in p],[float(q[2]) for q in p]))
        L=[(-1.2,.10),(-.3,.15),(.5,.22),(1.2,.34),(1.8,.52),(2.35,.82),(2.8,1.20),(3.2,1.68),(3.55,2.10)];q=A([[0,y,zq(y)+.12+a] for y,a in L]);ba=A([[0,y,zq(y)+.10] for y,_ in L])
        o=[]
        for a,b in zip(q,ba):o.append([(-.065,b[1],b[2]),(.065,b[1],b[2]),(.056,a[1],a[2]-.04),(.030,a[1],a[2]),(-.030,a[1],a[2]),(-.056,a[1],a[2]-.04)])
        P(cose(o),'roble','oscura',.03);beque(P,zq)
        for s in(1,-1):
            # escobenes: por aquí sale el cabo del ancla
            c=A([s*ESCO[0],ESCO[1],ESCO[2]]);n=nz(A([s*ESCO[3],-.10,ESCO[4]]));u=nz(np.cross([0,1.,0],n));Rm=np.stack([u,n,np.cross(u,n)],1);P(aro(.075,.030,22,9).en(c,Rm),'hierro','plomo');P(torno([(.076,-.16),(.082,-.16),(.082,0),(.076,0)],22).en(c,Rm),'hierro','negro') if False else None;P(torno([(.066,-.03),(.068,.0),(.0,.002)],20).en(c-n*.0,Rm),'liso','negro',0)
        vv=np.linspace(0,1,10);p=A([[0,YK+v*(1.2-YK)-.1,zst(v)-.10] for v in vv]);P(barre(p,redondo(.22,.28,.02),(1,0,0)),'roble','oscura',.03)
        # buzarda en la roda y tapa de la limera en el codaste: macizos por dentro, para que no se vea el mar por la junta de las tablas
        zz=np.linspace(15.75,16.74,9);P(cose([[(-w,1.62,z),(w,1.62,z),(w+.02,1.9,z),(w,2.14,z),(-w,2.14,z),(-w-.02,1.9,z)] for z in zz for w in[max(media(z,1.62)-.055,.03)]]),'roble','oscura',.03)
        P(lamina(A([[(x,y,tz(y)+.075) for x in(-.55,0,.55)] for y in(1.02,1.3,1.6,1.86)]),.05),'roble','oscura',.03)
        popa(P);jardines(P)
        with P.grupo('altas'):obras_altas(P)
        portas(P);mesas(P)

def beque(P,zq):
    """el tajamar por fuera: la voluta, las curvas que lo abrazan, las brazaletas y el enjaretado donde se pisa para trincar el bauprés"""
    c=A([0,3.66,zq(3.5)+2.42]);t=np.linspace(0,2.4*2*PI,70);R=.36*np.exp(-t/8.2);P(tubo([c+A([0,math.sin(w+.7)*k,math.cos(w+.7)*k]) for w,k in zip(t,R)],np.linspace(.092,.022,70),12,(1,0,0)),'pintada','ocre',.02);P(torno(suave([(.001,-.11),(.050,-.10),(.062,0),(.050,.10),(.001,.11)],2),16).en(c,rot(0,0,PI/2)),'pintada','ocre')
    for s in(1,-1):
        for k,(y0,y1,dz) in enumerate(((2.05,2.62,1.02),(2.62,3.40,1.86))):   # curvas del tajamar
            z0=zq(y0)-1.5;g=curva([(s*(media(z0,y0+.1)+.03),y0+.02,z0),(s*(media(zq(y0)-.5,y0+.1)+.05),y0+.02,zq(y0)-.5),(s*.17,y0+.10,zq(y0)+.18),(s*.10,(y0+y1)/2+.04,zq(y0)+.12+dz*.55),(s*.070,y1,zq(y1)+.10+dz)],20);P(barre(g,redondo(.085,.12,.02),(0,1,0),np.linspace(1.1,.62,20)),'pintada','cinta' if k==0 else 'ocre',.02)
        # brazaletas: tres listones que bajan del castillo a la voluta, con sus pies
        F=[]
        for k,(ya,yb,zb) in enumerate(((3.95,3.86,2.30),(3.45,3.56,2.18),(2.98,3.22,1.66))):
            za=15.9-.05*k;g=curva([(s*(media(za-.62,ya+.05)-.055),ya+.05,za-.62),(s*(media(za-.30,ya+.03)+.012),ya+.03,za-.30),(s*(media(za,ya)+.055),ya,za),(s*.92,ya-.18,16.9),(s*.46,(ya+yb)/2-.16,zq(3.5)+1.25),(s*(.13 if k<2 else .055),yb,zq(3.5)+zb)],30);F.append(g);P(barre(g,redondo(.070,.095,.018),(0,1,0),np.linspace(1.05,.7,30)),'pintada','ocre' if k!=1 else 'azul',.02)
        for i in(12,16,20,24):P(barre([F[2][i]-A([0,.05,0]),F[1][i],F[0][i]+A([0,.03,0])],redondo(.060,.060,.012),(0,0,1)),'pintada','ocre',.03)
    for k in range(9):   # enjaretado
        z=zq(3.5)+.10+.155*k;w=.80-.072*k;P(caja((0,3.36+.012*k,z),(2*w,.045,.075),b=.010),'roble','claro',.08)
    for x in(-.55,-.28,0,.28,.55):l=1.32*(1-abs(x)*.75);P(caja((x,3.33,zq(3.5)+.04+l/2),(.055,.05,l),b=.008),'roble','roble2',.06)
# ---- popa: la bovedilla, cinco ventanas de la cámara, el coronamiento tallado y tres faroles
DY=0.;Y1=float(yr(ZB))
def tw(y):v=(y-YK)/(Y1-YK);return float(ancho(0.,np.clip(v,0,1)))-.01-max(0,y-Y1)*.085
def tz(y):v=(y-YK)/(Y1-YK);return float(zst(np.clip(v,0,1)))-max(0,y-Y1)*.25
VX=(-1.92,-.96,0.,.96,1.92);VY=3.16;VA=.66;VH=.98;TOPE=5.72;LIM=(-.30,.30,1.18,1.62)   # LIM: la limera, por donde sale la cabeza del timón
AI=math.atan(.25)                     # lo que cae el espejo por encima de la regala
def espejo(P,y0,y1,x0f,x1f,mat,col,o=0.,e=.07,var=.05):
    ys=[y0+.002,y0+.012,(y0+y1)/2,y1-.012,y1-.002];G=A([[[x0f(tw(y))*(1-k)+x1f(tw(y))*k,y,tz(y)-o+(.008 if j in(0,4) else 0)] for k in np.linspace(0,1,7)] for j,y in enumerate(ys)]);m=lamina(G,.05);m.U=m.U[...,::-1];P(m,mat,col,var)
def talla(P,p,q,r,b=.0,col='ocre'):P(tubo(curva([p,(A(p)+q)/2+A([0,b,-.016]),q],12),np.maximum(.005,r*np.sin(np.linspace(.05,PI-.02,12))**.8),9,(0,0,1)),'pintada',col,.03)
def roleo(P,x,y,R0,g,f,zc,vu=3.4,col='ocre'):
    t=np.linspace(0,vu*PI,50);R=R0*np.exp(-t/5.2);e=A([(x+math.cos(w+f)*k*g,y+math.sin(w+f)*k,zc(y+math.sin(w+f)*k)) for w,k in zip(t,R)]);P(tubo(e,np.linspace(R0*.20,.011,50),9,(0,0,1)),'pintada',col,.02);P(torno(suave([(.001,-.018),(.026,-.012),(.030,.002),(.001,.026)]),12).en((x,y,zc(y)-.004),rot(-PI/2)),'pintada',col)
def popa(P):
    lad=lambda a:lambda w:a
    ysp=np.r_[np.linspace(-3.0,1.18,24),1.40,1.62,1.82,2.02,2.22,2.44,2.66,2.90,3.16,3.42,3.66,3.90,4.12,4.34,4.56,4.78,5.00,5.20]
    for y0,y1 in zip(ysp[:-1],ysp[1:]):
        P.g='altas' if y0>=4.11 else 'casco';m=(y0+y1)/2;mat,col=('brea','fondo') if y1<=-.12 else ('brea','brea') if y1<=.16 else ('roble','casco') if m<1.9 else ('pintada','azul') if m<2.44 else ('pintada','ocre') if m<3.90 else ('pintada','azul')
        if 2.64<y0+.01 and m<3.66:
            c=[lambda w:-w]+[lad(q) for x in VX for q in(x-VA/2,x+VA/2)]+[lambda w:w]
            for k in range(0,len(c),2):espejo(P,y0,y1,c[k],c[k+1],mat,col)
        elif LIM[2]<m<LIM[3]:espejo(P,y0,y1,lambda w:-w,lad(LIM[0]),mat,col);espejo(P,y0,y1,lad(LIM[1]),lambda w:w,mat,col)
        else:espejo(P,y0,y1,lambda w:-w,lambda w:w,mat,col)
    P.g='casco'
    for y in(LIM[2]-.03,LIM[3]+.03):P(caja((0,y,tz(y)-.03),(.80,.085,.15),b=.018),'roble','regala')
    for s in(1,-1):P(caja((s*.335,(LIM[2]+LIM[3])/2,tz(1.4)-.03),(.085,LIM[3]-LIM[2],.15),rot(-.2),.016),'roble','regala')
    R=rot(-math.atan((tz(2.8)-tz(3.5))/.7),0,0)
    for sx in VX:
        z=tz(VY)
        for g,d,t in((.012,.25,0),(.034,.75,1)):P(caja((sx,VY,z+g),(VA+.02,VH+.02,.016),R),'vidrio','negro',0);P.p[-1]=('vidrios',*P.p[-1][1:6],d)
        for dx in(-.11,.11):P(caja((sx+dx,VY,z+.006),(.022,VH,.05),R,b=.006),'pintada','crema')
        for dy in(-.30,-.10,.10,.30):P(caja((sx,VY+dy,tz(VY+dy)+.005),(VA+.02,.020,.046),b=.006),'pintada','crema')
        P(caja((sx,VY-VH/2-.045,tz(VY-.53)-.03),(VA+.22,.075,.17),b=.018),'roble','regala')
        # frontón curvo sobre cada ventana
        y=VY+VH/2+.05;P(barre([[sx+(VA/2+.08)*q,y+.075*(1-q*q),tz(y)-.035] for q in np.linspace(-1,1,9)],redondo(.075,.10,.016),(0,1,0)),'pintada','ocre',.02)
    for x in(-2.40,-1.44,-.48,.48,1.44,2.40):   # pilastras torneadas entre ventana y ventana
        if abs(x)<tw(VY)-.04:P(torno(suave([(.050,-.56),(.062,-.53),(.040,-.47),(.034,-.40),(.050,-.20),(.044,.10),(.034,.34),(.046,.40),(.040,.46),(.066,.52),(.052,.56)],2),14).en((x,VY,tz(VY)-.085),R),'pintada','ocre')
    for y,r in((1.88,.036),(2.44,.040),(3.92,.042),(5.18,.030)):
        P.g='altas' if y>4 else 'casco';q=np.linspace(-1,1,21);t=np.arange(10)*2*PI/10;P(barre([[tw(y)*k,y+.05*(1-k*k),tz(y)-.045] for k in q],np.stack([np.cos(t)*r,np.sin(t)*r],1)),'pintada','ocre',.02)
    zc=lambda y:tz(y)-.062
    # la rosa de los vientos, tallada en su medallón, entre roleos: la fragata lleva la estrella de los otros barcos, en grande
    P.g='altas';yc_=4.56;t=np.linspace(0,2*PI,41)[:-1];rx,ry=.62,.50;q=A([(math.cos(w)*rx,yc_+math.sin(w)*ry,zc(yc_+math.sin(w)*ry)+.012) for w in t])
    P(cose([[(math.cos(-w)*rx*k,yc_+math.sin(-w)*ry*k,zc(yc_+math.sin(-w)*ry*k)+d) for w in t] for d,k in((.05,1.),(.010,1.),(.002,.97))]),'pintada','dentro',.02);P(tubo(np.r_[q,q[:2]],.042,10,(0,0,1)),'pintada','ocre',.02)
    for k in range(16):
        a=k*PI/8;L=.41 if k%4==0 else .31 if k%2==0 else .20;w=.062 if k%4==0 else .048 if k%2==0 else .030;d=A([math.sin(a)*1.08,math.cos(a)]);n=A([d[1],-d[0]]);pt=lambda u,v,h:(d[0]*u+n[0]*v,yc_+d[1]*u+n[1]*v,zc(yc_+d[1]*u+n[1]*v)-h);h=.052 if k%2==0 else .030
        P(cose([[pt(L,.002,.006),pt(L,-.002,.006),pt(L,0,.010)],[pt(.085,w,.004),pt(.085,-w,.004),pt(.085,0,h-.006)],[pt(.0,.010,.004),pt(.0,-.010,.004),pt(.0,0,h)]]),'pintada','ocre',.04)
    P(torno(suave([(.001,-.018),(.046,-.012),(.056,.004),(.038,.026),(.001,.034)]),18).en((0,yc_,zc(yc_)-.044),rot(-PI/2)),'pintada','ocre')
    for k in range(32):a=k*PI/16;P(torno([(.001,-.011),(.012,-.004),(.012,.004),(.001,.011)],8).en((math.sin(a)*rx*.86,yc_+math.cos(a)*ry*.85,zc(yc_+math.cos(a)*ry*.85)-.008),rot(-PI/2)),'pintada','ocre',.05)
    for s in(1,-1):
        for x,y,R0,g,f in((.98,4.66,.26,1,.4),(1.46,4.36,.18,-1,.2),(1.92,4.68,.20,1,.9),(2.26,4.32,.13,-1,.5),(1.42,4.90,.11,1,1.6),(1.0,2.18,.13,1,.6),(1.62,2.18,.13,-1,1.),(2.15,2.18,.11,1,.3)):P.g='altas' if y>4 else 'casco';roleo(P,s*x,y,R0,g*s,f,zc)
        for a,b,r,k in(((.70,4.24),(1.18,4.16),.034,-.05),((.74,4.92),(1.20,5.02),.032,.04),((1.20,4.56),(1.36,4.72),.026,.02),((1.66,4.22),(2.02,4.14),.030,-.03),((1.70,4.96),(2.10,4.98),.030,.03),((2.10,4.52),(2.36,4.60),.026,.02),((.40,2.14),(.80,2.18),.026,.03),((1.22,2.20),(1.44,2.16),.022,-.02),((1.82,2.16),(2.0,2.20),.022,.02)):P.g='altas' if a[1]>4 else 'casco';talla(P,(s*a[0],a[1],zc(a[1])),(s*b[0],b[1],zc(b[1])),r,k)
        for g_,ya,yb,n_ in(('casco',1.86,4.12,12),('altas',4.121,TOPE-.42,9)):P.g=g_;P(barre([[s*(tw(y)+.01),y,tz(y)-.02] for y in np.linspace(ya,yb,n_)],redondo(.095,.10,.02),(1,0,0)),'pintada','ocre',.02)
        for g_,ya,yb,n_ in(('casco',.9,4.12,13),('altas',4.121,5.1,6)):P.g=g_;P(barre([[s*(tw(y)-.14),y,tz(y)+.14] for y in np.linspace(ya,yb,n_)],redondo(.22,.24,.02),(1,0,0)),'roble','regala',.04)
    P.g='altas'
    # coronamiento: sube en dos tramos hacia el centro
    cy=lambda q:TOPE-.44+.44*(1-abs(q)**1.7);k=np.linspace(-1,1,33);W=lambda q:tw(cy(q))*q
    m=lamina(A([[[W(q)*.99,5.17+h*(cy(q)-5.17),tz(5.17+h*(cy(q)-5.17))+.02] for q in k] for h in(0,.5,1)]),.06);m.U=m.U[...,::-1];P(m,'pintada','azul')
    P(barre([[W(q)*1.03,cy(q)+.01,tz(cy(q))+.01] for q in k],[(-.13,-.045),(.13,-.045),(.152,-.02),(.152,.014),(.13,.042),(-.13,.042),(-.152,.014),(-.152,-.02)],(0,1,0)),'roble','regala',.03)
    for y0,y1 in((4.16,4.46),(4.465,4.77),(4.775,5.10)):P(caja((0,(y0+y1)/2,tz(y0)+.10),(2*tw(y0)-.34,y1-y0-.004,.030),b=.007),'pintada','dentro',.05)
    P.g='casco'
    for y in(-2.6,-1.7,-.8,.1,.82):
        for s in(1,-1):P(caja((s*.125,y,tz(y)-.16),(.016,.070,.46),b=.005),'hierro','hierro')
        P(torno([(.034,-.07),(.040,-.06),(.040,.06),(.034,.07)],12).en((0,y,tz(y)-.36)),'hierro','hierro')
    with P.grupo('farolpopa'):   # tres faroles, el del medio más alto
        for x,h,g in((0.,.78,2.7),(1.62,.52,2.1),(-1.62,.52,2.1)):
            y0=cy(x/tw(TOPE));z=tz(TOPE);P(tubo(curva([(x,y0+.02,z+.03),(x,y0+h*.55,z-.08),(x,y0+h*.86,z-.24),(x,y0+h,z-.40)],12),[.036]*8+[.032,.030,.028,.026],10,(1,0,0)),'hierro','hierro')
            for s in(1,-1):P(tubo(curva([(x+s*.24,y0+.06,z),(x+s*.16,y0+h*.45,z-.08),(x,y0+h*.80,z-.22)],8),.012,7),'hierro','hierro')
            farol(P,x,y0+h+.03,z-.40,g,True);P(torno([(.05,-.03),(.12,-.015),(.12,.008),(.05,.01)],18).en((x,y0+h+.028,z-.40)),'hierro','hierro')
FARP=(0.,TOPE+.81,tz(TOPE)-.40)
JZ=(-15.95,-14.35)
def jardines(P):
    """los jardines: el balcón cerrado de cada banda, a popa, con sus tres ventanas, su repisa y su tejadillo"""
    z0,z1=JZ;y0,y1=2.40,3.88;n=17
    def x(z,y):
        u=(z-z0)/(z1-z0);return media(max(z,-16.1),min(y,3.1))+.50*math.sin(PI*min(1,max(0,u*.86+.14)))**.55*(1 if u<1 else 0)
    zz=np.linspace(z0,z1,n)
    for a,b,mat,col in((y0,2.66,'pintada','azul'),(2.66,2.72,'pintada','ocre'),(3.60,3.66,'pintada','ocre'),(3.66,y1,'pintada','azul')):ambos(P,lamina(A([[(x(z,3.)-.0,q,z) for z in zz] for q in(a,(a+b)/2,b)]),.05),mat,col,.02)
    ambos(P,lamina(A([[(x(z,3.)-.03,q,z) for z in zz] for q in(2.68,3.15,3.64)]),.012),'vidrio','negro',0)
    for i in(-1,-2):P.p[i]=('vidrios',*P.p[i][1:6],.25)
    for z in np.linspace(z0+.02,z1-.02,8):   # montantes; los de los extremos y uno de cada tres, gruesos
        g=.085 if abs((z-z0)/(z1-z0)*3%1-.0)<.10 or z in(zz[0],) else .030;ambos(P,barre([[x(z,3.)+.004,q,z] for q in(2.68,3.15,3.64)],redondo(g,g*.9,.008),(0,0,1)),'pintada','ocre' if g>.05 else 'crema',.02)
    for q in(2.92,3.16,3.40):ambos(P,barre([[x(z,3.)+.002,q,z] for z in zz],redondo(.030,.022,.006),(0,1,0)),'pintada','crema',.02)
    for q,r_ in((2.40,.050),(2.69,.034),(3.63,.034),(3.88,.048)):t=np.arange(10)*2*PI/10;ambos(P,barre([[x(z,3.)+.012,q,z] for z in zz],np.stack([np.cos(t)*r_,np.sin(t)*r_],1),(0,1,0)),'pintada','ocre',.02)
    # repisa: se recoge contra el costado hasta morir en una piña; y el tejadillo, en curva
    F=[]
    for h,k in((0,1.),(.18,.86),(.40,.60),(.66,.30),(.90,.06)):F.append([(media(max(z,-16.05),max(2.38-h,.8))-.04+(x(z,3.)-media(max(z,-16.1),3.)+.05)*k,2.38-h,z0+(z1-z0)*(.5*(1-k**.5)*.55)+(z-z0)*(1-(1-k**.5)*.55)) for z in zz])
    ambos(P,lamina(A(F),.05),'pintada','azul',.02)
    for u in(.22,.5,.78):i=int(u*(n-1));ambos(P,tubo([A(f[i])+A([.018,0,0]) for f in F],[.040,.038,.032,.026,.018],8,(0,0,1)),'pintada','ocre',.02)
    e=A(F[-1]).mean(0);ambos(P,torno(suave([(.001,-.16),(.040,-.12),(.062,-.05),(.050,.02),(.070,.06),(.040,.10)],2),12).en(e+A([.02,-.02,0])),'pintada','ocre')
    T=[]
    for h,k in((0,1.04),(.16,.92),(.34,.64),(.50,.30),(.60,.0)):T.append([(media(max(z,-16.1),3.9+h)-.03+(x(z,3.)-media(max(z,-16.1),3.)+.03)*k,3.90+h,z) for z in zz])
    ambos(P,lamina(A(T),.05),'pintada','dentro',.03)
    for i in range(0,n,2):ambos(P,tubo([A(f[i])+A([.012,.012,0]) for f in T],[.022,.021,.019,.016,.012],7,(0,0,1)),'pintada','ocre',.03)
# ---- obras altas: el costado sigue subiendo a popa y a proa, para cerrar la cámara y el castillo
PF=suave([(.026,0),(.030,.015),(.022,.05),(.034,.11),(.036,.15),(.022,.21),(.028,.25),(.024,.30)],3)
HA,HC=1.92,1.50                       # hasta dónde sube cada una sobre la regala
def alta(s,h,o):   # un punto del costado por encima de la regala: h metros arriba, o hacia fuera
    p=fila(s,1.,o);z=p[:,2];p=p+0.;p[:,1]+=h;p[:,0]=np.maximum(p[:,0]-.085*h,.03);k=np.clip((-14.8-z)/1.6,0,1);p[:,2]-=.25*h*k;return p
def obras_altas(P):
    sa,sp=s_de_z(ZA,1.),s_de_z(ZP,1.)
    def pano(s0,s1,h0,h1,n,mat,col,din,hue=()):
        c=[s0]+[s_de_z(z+d,1.) for z,w in hue for d in(-w,w)]+[s1]
        for k in range(0,len(c),2):
            s=curva_s(c[k],c[k+1],max(6,int(n*(c[k+1]-c[k])/(s1-s0))+3))
            for o0,o1,m,cc in((0.,-.05,mat,col),(-.115,-.165,'pintada',din)):ambos(P,cose(np.stack([alta(s,h0+.002,o0),alta(s,(h0+h1)/2,o0+.002),alta(s,h1-.002,o0),alta(s,h1-.002,o1),alta(s,h0+.002,o1)],1)),m,cc,.05)
    # alcázar
    hp=(1.17,1.74)
    for a,b,col,hu in((.0,.24,'ocre',0),(.24,.50,'azul',0),(.50,.77,'azul',0),(.77,1.0,'azul',0),(1.0,1.17,'azul',0),(1.17,1.45,'azul',1),(1.45,1.74,'azul',1),(1.74,HA,'azul',0)):pano(.0008,sa,a,b,46,'pintada',col,'roble2' if b<=.95 else 'dentro',PORTA if hu else ())
    # castillo
    for a,b,col in((.0,.24,'ocre'),(.24,.50,'azul'),(.50,.76,'azul'),(.76,1.02,'azul'),(1.02,HC,'azul')):pano(sp,.9992,a,b,40,'pintada',col,'roble2' if b<.80 else 'dentro')
    s=curva_s(sp,.9985,46);ambos(P,lamina(np.stack([alta(s,h,-.085) for h in np.linspace(.01,HC-.03,6)]),.02),'liso','brea',0)
    c=[.0012]+[s_de_z(z+d,1.) for z,w in PORTA for d in(-w-.03,w+.03)]+[sa]
    s=np.linspace(.0012,sa,40);ambos(P,lamina(np.stack([alta(s,h,-.085) for h in np.linspace(.01,hp[0]-.03,5)]),.02),'liso','brea',0)
    for k in range(0,len(c),2):s=np.linspace(c[k],c[k+1],12);ambos(P,lamina(np.stack([alta(s,h,-.085) for h in np.linspace(hp[0]-.02,HA-.03,4)]),.02),'liso','brea',0)
    cor=lambda s0,s1,h,o,pf,mat,col,n=40:ambos(P,barre(alta(curva_s(s0,s1,n),h,o),pf,(0,1,0)),mat,col,.03);t=np.arange(10)*2*PI/10;cir=lambda r:np.stack([np.cos(t)*r,np.sin(t)*r],1)
    PFr=[(-.145,-.040),(.145,-.040),(.168,-.014),(.168,.012),(.145,.040),(-.145,.040),(-.168,.012),(-.168,-.014)]
    cor(.001,sa,HA+.035,-.08,PFr,'roble','regala');cor(sp,.9985,HC+.035,-.08,PFr,'roble','regala')
    for h,r_ in((.0,.030),(.245,.028),(1.0,.026),(HA-.07,.028)):cor(.001,sa,h,.012,cir(r_),'pintada','ocre')
    for h,r_ in((.0,.030),(.245,.028),(.98,.026),(HC-.07,.028)):cor(sp,.998,h,.012,cir(r_),'pintada','ocre')
    for z,w in PORTA:   # las portas del alcázar, con su cerco
        for d in(-w,w):p=alta(np.array([s_de_z(z+d-.01,1.),s_de_z(z+d,1.),s_de_z(z+d+.01,1.)]),0,-.08)[1];ambos(P,barre([[p[0]-.085*h,p[1]+h,p[2]] for h in(hp[0]-.03,1.45,hp[1]+.03)],redondo(.08,.19,.012),(0,0,1)),'pintada','rojo',.03)
        for h in hp:ambos(P,barre(alta(np.array([s_de_z(z+d,1.) for d in(-w-.03,0,w+.03)]),h,-.08),redondo(.19,.07,.012),(0,1,0)),'pintada','rojo',.03)
    for s in(1,-1):   # donde acaba cada obra alta, baja en voluta hasta la regala
        for z,H,e in((ZA,HA,1),(ZP,HC,-1)):
            y=float(yr(z));x=s*(media(z,y+H/2)-.08);q=np.linspace(0,1,18);P(barre([[x+s*.04*(k-.5),y+.05+H-.0-(H-.10)*(k*k*(3-2*k)),z+e*(.05+.85*k)] for k in q],redondo(.13,.16,.02),(1,0,0),np.linspace(1,.62,18)),'pintada','ocre',.02)
            w=np.linspace(0,2.1*2*PI,44);R=.13*np.exp(-w/7.5);P(tubo([(x+s*.03,y+.20+k*math.sin(-u+PI/2),z+e*(.95+k*math.cos(-u+PI/2))) for u,k in zip(w,R)],np.linspace(.042,.014,44),9,(1,0,0)),'pintada','ocre')
            P(barre([[x+s*.04-s*.085*(h-H/2),y+h,z] for h in(-.02,H/2,H+.02)],redondo(.20,.14,.018),(0,0,1)),'roble','regala',.03)
    P.g='alcazar';frente(P,ZA,1,yq,SUBA);frente(P,ZP,-1,yf,SUBC);P.g='altas'
    for s in(1,-1):   # candeleros de hierro del castillo, con dos cabos: el antepecho es bajo
        zz=np.linspace(ZP+.5,15.4,8);B=[[s*(media(z,float(yr(z))+HC)-.08),float(yr(z))+HC+.05,z] for z in zz]
        for b in B:P(tubo([b,A(b)+A([0,.30,0]),A(b)+A([0,.56,0])],[.017,.014,.012],8,(0,0,1)),'hierro','hierro');P(torno([(.001,-.022),(.022,-.010),(.022,.010),(.001,.022)],9).en(A(b)+A([0,.57,0])),'hierro','hierro')
        for h in(.28,.54):soga(P,[p for a,b in zip(B[:-1],B[1:]) for p in(A(a)+A([0,h,0]),(A(a)+b)/2+A([0,h-.035,0]))]+[A(B[-1])+A([0,h,0])],.011,'cabo',40)
def frente(P,Z,e,yy,SU):
    """el borde de una cubierta alta sobre el combés: el bao del borde, los puntales que lo aguantan, la barandilla con su paso en las dos subidas, y las
    subidas. e: hacia dónde queda el combés"""
    P.g='alcazar';w=media(Z,float(yy(3.,Z))-.2)-.20;q=np.linspace(-1,1,13);t=np.arange(10)*2*PI/10
    P(barre([[k*w,float(yy(k*w,Z))-.080,Z+e*.045] for k in q],redondo(.13,.19,.02),(0,1,0)),'pintada','azul',.02)
    for h,r_ in((.025,.030),(-.155,.024)):P(barre([[k*w,float(yy(k*w,Z))+h-.01,Z+e*.115] for k in q],np.stack([np.cos(t)*r_,np.sin(t)*r_],1),(0,1,0)),'pintada','ocre',.02)
    P.g='cubierta'
    for x in(-2.55,-.78,.78,2.55):   # puntales torneados
        y0=float(yc(x,Z));H=float(yy(x,Z))-.17-y0;P(torno([(r_,h*H) for r_,h in((.095,0),(.095,.05),(.070,.07),(.060,.12),(.078,.30),(.066,.70),(.056,.86),(.072,.89),(.090,.93),(.090,1.))],18).en((x,y0,Z+e*.02)),'pintada','ocre',.03)
        P(caja((x,y0+.03,Z+e*.02),(.24,.08,.24),b=.016),'roble','oscura')
    P.g='alcazar';x0,x1=SU[0]-.05,SU[1]+.05;ZR_=Z-e*.055
    for a,b,s in((-x0,x0,0),(x1,w-.03,1),(x1,w-.03,-1)):
        a_,b_=(a,b) if s==0 else (min(s*a,s*b),max(s*a,s*b))
        for x in(a_,b_):P(caja((x,float(yy(x,Z))+.43,ZR_),(.095,.90,.095),b=.012),'roble','regala',.04);P(torno(suave([(.044,0),(.058,.012),(.050,.04),(.064,.075),(.034,.115),(.002,.125)],2),14).en((x,float(yy(x,Z))+.875,ZR_)),'pintada','ocre')
        for h,l,an in((.09,.05,.08),(.82,.065,.115)):P(barre([[x,float(yy(x,Z))+h,ZR_] for x in np.linspace(a_,b_,7)],redondo(an,l,.012),(0,1,0)),'roble','regala',.04)
        n=max(2,int((b_-a_)/.165))
        for i in range(1,n):x=a_+(b_-a_)*i/n;P(torno(PF,12).en((x,float(yy(x,Z))+.115,ZR_),None,(1.15,2.24,1.15)),'pintada','ocre',.03)
    P.g='cubierta';x0,x1,za,zb=SU;N=10;xm=(x0+x1)/2;an=x1-x0
    for s in(1,-1):   # las subidas: nueve peldaños, dos zancas y pasamanos por los dos lados; abajo se pisa cubierta llana, y arriba también
        ya,yb=float(yy(xm,za)),float(yc(xm,zb));L=abs(zb-za)
        for i in range(1,N):y=yb+(ya-yb)*i/N;z=zb+(za-zb)*(i-.5)/(N-1);P(caja((s*xm,y-.022,z),(an-.07,.044,.255),b=.012,n=2),'roble','claro',.06)
        for q in(x0+.018,x1-.018):
            P(barre([[s*q,yb+.02,zb+e*.10],[s*q,(ya+yb)/2-.10,(za+zb)/2],[s*q,ya-.24,za+e*.02]],redondo(.052,.27,.012),(1,0,0)),'roble','roble2',.03)
            P(caja((s*q,yb+.45,zb+e*.02),(.075,.92,.075),b=.012),'roble','regala');P(torno(suave([(.036,0),(.050,.012),(.042,.035),(.054,.062),(.002,.105)],2),14).en((s*q,yb+.905,zb+e*.02)),'pintada','ocre')
            P(barre(curva([(s*q,yb+.84,zb+e*.02),(s*q,yb+.96,zb-e*.12),(s*q,(ya+yb)/2+.92,(za+zb)/2),(s*q,ya+.84,za+e*.02)],14),redondo(.062,.052,.018,2),(1,0,0)),'roble','claro',.03)
            for u in(.28,.52,.76):z=zb+(za-zb)*u;y=yb+(ya-yb)*u;P(tubo([(s*q,y+.02,z),(s*q,y+.86,z)],.013,8,(0,0,1)),'hierro','hierro')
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
            for e in(-.22,.22):soga(P,[c+d*(h*.86)+R[:,1]*.03+A([0,0,e]),c+d*(h*.42)+A([0,.12,e*.9]),A([sg*(media(z,float(yr(z)))+.05),float(yr(z))-.02,z+e*.8])],.008,'cabo2',8,6)
PALOS=dict(mayor=dict(z=ZM,tope=13.35,zo=[-1.20,-1.85,-2.50,-3.15]),trin=dict(z=ZT,tope=12.75,zo=[10.85,10.35,9.85,9.35],al=1.22,ex=.06),mes=dict(z=ZZ,tope=11.35,zo=[-11.05,-11.60,-12.15],al=1.66,ex=.10))
BUR=dict(mayor=-3.95,trin=8.85,mes=-12.75)      # burdas de los masteleros
def mesas(P):
    g0=P.g
    for k,q in PALOS.items():
        P.g='altas' if q.get('al') else g0;z=sorted(q['zo']+[BUR[k]]);tr=[(z[0]-.22,z[-1]+.24)];e=q.get('ex',0.)
        for a,b in tr:
            zz=np.linspace(a,b,10);y=lambda z,al=q.get('al',0.):float(yr(z))-.30+al
            ambos(P,cose([[(media(z,y(z))+o,y(z)+h,z) for o,h in((-.02,-.045),(.40+e,-.035),(.422+e,-.018),(.422+e,.018),(.40+e,.035),(-.02,.042))] for z in zz]),'pintada','amura',.03)
            for w in np.linspace(a+.12,b-.12,max(2,int((b-a)/.5)+1)):   # curvas que la aguantan por debajo
                ambos(P,cose([[(media(w,y(w)-.04)-.02,y(w)-.04,w+d),(media(w,y(w)-.04)+.34+e,y(w)-.04,w+d),(media(w,y(w)-.30)+.02,y(w)-.34,w+d)] for d in(-.035,.035)]),'roble','regala',.04)
    P.g=g0
def pies(k,sg):
    q=PALOS[k];tope=A([.12,q['tope'],q['z']-.05]);al=q.get('al',0.)
    pie=[A([sg*(media(z,float(yr(z))-.3+al)+.34+q.get('ex',0.)),float(yr(z))-.24+al,z]) for z in q['zo']];return pie,[p+nz(tope*A([sg,1,1])-p)*.66 for p in pie],tope*A([sg,1,1])
YP0,YP1=[float(yd(GATE[0]))+d for d in(.40,.80)];XP0=media_d(GATE[0],.6)-.10
