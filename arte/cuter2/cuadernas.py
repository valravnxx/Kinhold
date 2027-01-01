"""El casco en cuadernas: tracas puestas hasta media altura y las costillas al aire. GRADA=1 python3 cuadernas.py -> rec/tabla.glb
Grupos: casco, antes_0..2 (la tabla de al lado, ya puesta, según el sitio donde se trabaja) y las herramientas."""
import os;os.environ['GRADA']='1'
from cubierta import *
import grada as G
from casco import traca,fila,curva_s,clavo,VT
TI=-2.80;YA=-1.06
SF=[.04+.0272*i for i in range(35)]          # dónde va cada cuaderna
VA,VB=.5,.56                                  # la traca que toca
SITIOS=[(25,34),(18,26),(14,6)]               # cuaderna donde empieza la tabla y donde acaba: amura, costado, popa
def marco_s(s,v):
    e=.0015;p=fila(np.array([s-e,s,s+e]),v,0.);q=fila(np.array([s-e,s,s+e]),v,1.);n=nz(q[1]-p[1]);t=nz(p[2]-p[0]);return p[1],n,t
def cuaderna(P,s,sg,col):
    vv=np.r_[np.linspace(.045,.5,9),np.linspace(.56,1.0,6)];S=[]
    for v in vv:
        p,n,t=marco_s(s,v);a=.062;g=.135 if v<.8 else .12;c=.010;L=[(-a+c,-.076),(-a,-.076-c),(-a,-.076-g+c),(-a+c,-.076-g),(a-c,-.076-g),(a,-.076-g+c),(a,-.076-c),(a-c,-.076)]
        S.append([(p+t*x+n*o)*A([1,1,1]) for x,o in L])
    S=A(S);S[:,:,0]=np.maximum(S[:,:,0],.012);P(mir(cose(S),sg),'roble',col,.12)
    y=vv;  # las dos piezas de cada costilla, con sus cabillas
    for v in(.30,.36,.655,.70):
        p,n,t=marco_s(s,v);clavo(P,(p+n*-.0765)*A([sg,1,1]),n*A([sg,1,1]),.013,.004,'claro','roble',12)
def maestra(P,v,s0,s1,sg):
    """listón provisional que sujeta las cuadernas a su distancia"""
    s=np.linspace(s0,s1,46);h=.012;P(mir(cose(np.stack([fila(s,v-h,-.074),fila(s,v+h,-.074),fila(s,v+h,-.030),fila(s,v-h,-.030)],1)),sg),'roble','claro',.06)
    for q in SF:
        if s0+.01<q<s1-.01:p,n,t=marco_s(q,v);clavo(P,(p+n*-.030)*A([sg,1,1]),n*A([sg,1,1]),.010,.004)
def tablas_(P,i,sg,s0,s1,sem):
    r=np.random.default_rng(100+i*7+sem);a,b=VT[i],VT[i+1];x=[s0]
    while s1-x[-1]>.42:x.append(min(SF,key=lambda q:abs(q-(x[-1]+r.uniform(.24,.33)))))
    x.append(s1)
    for a0,b0 in zip(x[:-1],x[1:]):
        am=ambos_;am(P,sg,a,b,a0+(.0007 if a0>0 else 0),b0)
        for q,d in((a0,.0045),(b0,-.0045)):
            if .02<q<.98:
                for v in(a+(b-a)*.28,a+(b-a)*.72):p,n,t=marco_s(q+d,v);clavo(P,p*A([sg,1,1]),n*A([sg,1,1]),.012,.005,'oscura','roble',12)
    for q in SF:
        if s0+.008<q<s1-.008 and i>=5 and min(abs(q-k) for k in x)>.006:
            for e in(-1,1):p,n,t=marco_s(q+e*.0016,a+(b-a)*(.5+e*.21));clavo(P,p*A([sg,1,1]),n*A([sg,1,1]),.012,.005,'oscura','roble',12)
import casco as CS
def ambos_(P,sg,a,b,s0,s1):
    v=CS.ambos;CS.ambos=lambda P,m,mt,cl,var=.05,**k:P(mir(m,sg),mt,cl,var,**k);traca(P,a,b,s0,s1,max(10,int(70*(s1-s0))),'roble','casco',0.,.075,.09);CS.ambos=v
def casco_(P):
    for sg in(1,-1):
        for i in range(8):tablas_(P,i,sg,0.,1.,0 if sg>0 else 9)
        for k,s in enumerate(SF):cuaderna(P,s,sg,('costilla','roble','forro')[k%3])
        maestra(P,.735,.03,.955,sg);maestra(P,.90,.03,.955,sg)
    tablas_(P,8,-1,0.,1.,9);tablas_(P,9,-1,0.,1.,9)
    # quilla, sobrequilla, roda y codaste
    P(barre([[0,YK-.10,-7.75],[0,YK-.10,-3],[0,YK-.10,1],[0,YK-.10,5.4]],redondo(.20,.30,.02)),'roble','oscura',.05)
    P(barre([[0,YK+.16,-6.6],[0,YK+.14,-3],[0,YK+.14,1],[0,YK+.16,5.0]],redondo(.22,.20,.015)),'roble','roble2',.05)
    vv=np.linspace(0,1.06,22);p=A([[0,YK+v*(yr(8.7)-YK),zbo(min(v,1))+.04] for v in vv]);p[0]=[0,YK-.2,5.3];P(barre(p,redondo(.18,.34,.03),(1,0,0)),'roble','oscura',.04)
    vv=np.linspace(0,1,10);p=A([[0,YK+v*(yr(-8.5)-YK)-.1,zst(v)-.10] for v in vv]);P(barre(p,redondo(.18,.22,.02),(1,0,0)),'roble','oscura',.04)
    for v in np.linspace(.34,.98,6):   # yugos de popa
        y=YK+v*(float(yr(-8.5))-YK);x=float(ancho(0.,v))-.10
        if x>.1:P(barre([[-x,y,float(zst(v))+.05],[0,y+.04,float(zst(v))-.04],[x,y,float(zst(v))+.05]],redondo(.13,.15,.014),(0,1,0)),'roble','costilla',.08)
    for i,z in enumerate(np.arange(-6.9,6.6,.89)):   # baos de cubierta, uno sí y otro no todavía
        if i%4==3:continue
        y=float(yd(z))-.12;x=media(z,y)-.20
        P(barre([[-x,y,z],[-x*.5,y+.05,z],[0,y+.07,z],[x*.5,y+.05,z],[x,y,z]],redondo(.13,.15,.014),(0,1,0)),'roble',('claro','roble')[i%2],.10)
    for sg in(1,-1):s=np.linspace(.03,.95,40);P(mir(cose(np.stack([fila(s,.60,-.213),fila(s,.66,-.213),fila(s,.66,-.26),fila(s,.60,-.26)],1)),sg),'roble','forro',.08)   # durmiente
    for z in(-6.6,-5.,-3.4,-1.7,0.,1.7,3.4,4.9):G.picadero(P,z)
    for z in(-6.4,-4.4,-1.6,1.4):G.puntal(P,z,-1)
def andamio(P):
    """andamio corrido por babor, siguiendo el costado"""
    r=P.r;zs=[-7.0,-4.7,-2.4,0.,2.3,4.4,6.4];xi=[max(G.XB(z,YA),.35)+.24 for z in zs]
    for z,x in zip(zs,xi):
        for x0,dx in((x,0.),(x+1.02,.12)):P(barre([[x0+dx,TI-.12,z],[x0+dx*.4,(TI+YA)/2,z],[x0,YA-.05,z]],redondo(.095,.095,.012),(0,0,1)),'roble','costilla',.12)
        P(barre([[x-.10,YA-.10,z],[x+1.16,YA-.10,z]],redondo(.09,.12,.012),(0,1,0)),'roble','oscura',.10);P(barre([[x+.02,TI+.30,z+.05],[x+1.05,YA-.28,z+.05]],redondo(.05,.08,.010),(0,0,1)),'roble','roble2',.08)
    for h,((z0,x0),(z1,x1)) in enumerate(zip(zip(zs[:-1],xi[:-1]),zip(zs[1:],xi[1:]))):
        for k in range(4):
            o=.02+.135+k*.262;u=r.uniform(.06,.22);d=nz(A([x1-x0,0,z1-z0]));y=YA-.018+(.046 if h%2 else 0.);a=A([x0+o,y,z0])-d*u;b=A([x1+o,y,z1])+d*(.05 if k%2 else -.06)
            P(barre([a,(a+b)/2+A([0,-.006,0]),b],redondo(.246,.042,.008),(0,1,0)),'roble',('claro','roble','forro','claro')[(k+int(z0))%4],.12)
def patio(P):
    """lo que hay alrededor: caballetes con tablas, montón de madera, el cajón del vapor y su caldera"""
    r=np.random.default_rng(12)
    with P.en((6.6,TI,3.4),ry=.25):   # pila de tablones
        for z in(-1.6,0,1.6):P(caja((0,.06,z),(1.5,.12,.14),None,.012),'roble','oscura',.10)
        for j in range(4):
            for k in range(5-j//2):P(barre([[-.56+k*.28+r.uniform(-.02,.02),.155+j*.082,-2.2+r.uniform(-.18,.1)],[-.56+k*.28,.155+j*.082,2.2+r.uniform(-.1,.2)]],redondo(.255,.074,.008),(0,1,0)),'roble',('claro','casco','roble')[(j*2+k)%3],.12)
    with P.en((6.1,TI,-2.6),ry=-.12):   # el cajón del vapor, sobre borriquetes, con su caldera
        for z in(-2.,0,2.):
            for x in(-.28,.28):P(barre([[x*1.5,-.1,z],[x,.62,z]],redondo(.08,.08,.010),(0,0,1)),'roble','roble2',.1)
            P(caja((0,.66,z),(.80,.09,.10),None,.01),'roble','oscura',.1)
        for x,y,w,h in((0,.73,.62,.05),(0,1.17,.62,.05),(-.285,.95,.05,.40),(.285,.95,.05,.40)):P(caja((x,y,0),(w,h,5.2),None,.008,eje=2) if False else barre([[x,y,-2.6],[x,y,2.6]],redondo(w,h,.008),(0,1,0)),'roble','costilla',.1)
        P(caja((0,.95,-2.6),(.60,.42,.045),None,.008),'roble','roble2',.1);P(caja((0,1.02,2.63),(.60,.40,.035),rot(-.5,0,0),.008),'roble','roble2',.1)
        for z in(-1.9,-.65,.65,1.9):
            for y in(.70,1.20):P(caja((0,y,z),(.70,.025,.07),None,.005),'hierro','hierro')
            for x in(-.33,.33):P(caja((x,.95,z),(.022,.52,.07),None,.005),'hierro','hierro')
        P(tubo(curva([(0,.45,-3.55),(0,1.02,-3.5),(0,1.05,-3.1),(0,.98,-2.58)],14),.05,12),'cobre','cobre' if 'cobre' in K else 'bronce')
        P(torno(suave([(.001,.02),(.26,.03),(.36,.16),(.37,.34),(.28,.46),(.09,.52),(.075,.56),(.001,.57)],3),30).en((0,.0,-3.6)),'cobre','cobre' if 'cobre' in K else 'bronce')
        for k in range(16):a=k*2*PI/16;P(caja((.47*math.cos(a),.05,-3.6+.47*math.sin(a)),(.17,.13,.12),rot(0,-a,0),.02),'ladrillo','teja',.12)
    with P.en((5.2,TI,.7),ry=.5):   # borriquete con una tabla a medio labrar
        for z in(-.9,.9):
            for x in(-.2,.2):
                for d in(-.16,.16):P(barre([[x*1.8,-.05,z+d*1.4],[x*.4,.60,z+d*.3]],redondo(.06,.06,.008),(0,0,1)),'roble','roble2',.1)
            P(caja((0,.64,z),(.55,.09,.11),None,.01),'roble','oscura',.1)
        P(barre([[0,.725,-1.7],[0,.725,1.7]],redondo(.26,.075,.008),(0,1,0)),'roble','claro',.08)
    for k in range(150):   # virutas y astillas
        a=r.uniform(0,2*PI);x=r.uniform(3.4,6.2);z=r.uniform(-5.5,7);l=r.uniform(.03,.11);P(caja((x,TI+.006,z),(l,.007,l*r.uniform(.2,.5)),rot(r.uniform(-.15,.15),a,r.uniform(-.15,.15)),.0015,n=1),'roble',('claro','casco')[k%2],.2)
# ---- herramientas. En las del costado: x a lo largo, y hacia arriba de la tabla, z hacia fuera
def gancho(P):
    """la barra dentada: chapa clavada a la cuaderna y brazo que sale. Origen: la cara de la cuaderna, a ras del canto alto de la tabla"""
    P(caja((0,.105,.007),(.085,.150,.014),None,.004),'hierro','hierro2',.05)
    for x in(-.024,.024):
        for y in(.055,.155):P(torno([(.011,0),(.011,.004),(.006,.010),(.001,.011)],10).en((x,y,.014),rot(PI/2,0,0)),'hierro','hierro')
    pf=[(-.012,.045),(.012,.045),(.012,.072),(-.012,.072)];P(barre([[0,0,0.],[0,0,.20],[0,0,.43]],[(a,b) for a,b in pf],(0,1,0)) if False else caja((0,.0585,.225),(.024,.027,.43),None,.003),'hierro','hierro',.04)
    for k in range(18):z=.075+k*.020;P(cose([[(x,.070,z-.009),(x,.070,z+.009),(x,.083,z-.007)] for x in(-.011,.011)]),'hierro','hierro2',.03)
    P(caja((0,.0585,.445),(.044,.044,.014),None,.004),'hierro','hierro2')
def zapata(P):
    """la uña que corre por la barra y se echa encima de la tabla. Origen: el eje, en la barra"""
    P(anillo([(.0,0)]*0 or [(.020,-.017),(.033,-.017),(.033,.017),(.020,.017)],14).en((0,0,0),rot(PI/2,0,0)),'hierro','hierro2')
    P(barre([[0,-.022,.0],[0,-.07,.012],[0,-.14,.012],[0,-.185,.002]],redondo(.036,.016,.005),(1,0,0),[1.,1.05,1.15,1.3]),'hierro','hierro',.04)
    P(caja((0,-.175,-.006),(.070,.050,.014),None,.004),'hierro','hierro2',.05);P(barre([[0,.022,0],[0,.050,-.012],[0,.075,-.034]],redondo(.022,.012,.004),(1,0,0)),'hierro','hierro')
def cabilla(P):
    """la cabilla de madera. Origen: a ras de la tabla; +y hacia fuera"""
    P(torno([(.001,-.10),(.0125,-.09),(.0138,.0),(.0138,.082),(.0125,.088),(.001,.089)],14),'roble','claro',.05)
def puntal_(P):
    """la pértiga con que se empuja. Origen: la punta; +y hacia quien empuja"""
    P(barre([[0,.02,0],[0,.10,0],[0,.9,0],[0,2.2,0]],[(.034*math.cos(a),.034*math.sin(a)) for a in np.arange(12)*2*PI/12],(1,0,0),[.95,1.,1.02,1.]),'roble','claro',.05)
    P(torno(suave([(.001,-.004),(.050,.0),(.056,.014),(.050,.05),(.040,.075),(.036,.075)],2),16),'lona','lona' if 'lona' in K else 'claro',.05)
    for y in(.056,.068):P(aro(.043,.0045,16,6).en((0,y,0)),'cabo','cabo',soga=.0045)
def cubo(P):
    """el cubo del agua caliente. Origen: el centro del borde"""
    pf=[(.001,-.250),(.105,-.250),(.110,-.245),(.142,-.004),(.142,.0),(.128,.0),(.098,-.225),(.001,-.225)];P(torno(pf,20),'roble','claro',.06)
    for y,q in((-.20,.118),(-.06,.137)):P(anillo([(q-.004,y-.014),(q+.004,y-.014),(q+.006,y+.014),(q-.002,y+.014)],24),'hierro','hierro')
    w=np.linspace(0,PI,17);P(tubo([(.138*math.cos(q),.15*math.sin(q),0) for q in w],.007,8),'cabo','cabo',soga=.007);P(torno([(.001,-.075),(.128,-.075),(.128,-.070),(.001,-.069)],20),'vidrio' if False else 'liso','#3b5a60',.02)
TOOLS=(('gancho',gancho),('zapata',zapata),('cabilla',cabilla),('puntal',puntal_),('cubo',cubo),('mazo',G.mazo))
def todo():
    P=Barco(91)
    with P.grupo('casco'):casco_(P);andamio(P)
    with P.grupo('patio'):patio(P)
    for k,(a,b) in enumerate(SITIOS):
        with P.grupo(f'antes_{k}'):tablas_(P,8,1,*((0.,SF[a]) if b>a else (SF[a],1.)),20+k)
    for g,f in TOOLS:
        with P.grupo(g):f(P)
    return P
if __name__=='__main__':
    P=todo();saca_barco(P,'tabla_b.glb',{},1.6,tuple(g for g,_ in TOOLS)+('antes_0','antes_1','antes_2'),24)
    import subprocess;subprocess.run(['gltfpack','-i','tabla_b.glb','-o','../../rec/tabla.glb','-kn','-km','-kv','-vpf','-vtf','-vn','8','-cc'],check=True);print(os.path.getsize('../../rec/tabla.glb')/1e6,'MB')
