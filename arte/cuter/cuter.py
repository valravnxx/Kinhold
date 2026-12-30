"""El cúter de Kinhold 2: casco, cubierta, interior y aparejo. Todo piezas cerradas. python3 cuter.py -> cuter.glb + cuter.json"""
from piezas import *
import json,sys
T=Taller();P=T.pon
# ---------- formas
YK=-2.05; ZF,ZB=8.7,-8.5
def yr(z): z=A(z,float);return 2.28+.38*np.clip(-z/8.5,0,2)**2+.85*np.clip(z/8.6,0,2)**2      # regala
def yd(z): return yr(z)-.88                                                                    # cubierta en la banda
def yc(x,z): return yd(z)+.07*(1-(A(x)/2.7)**2)                                                # cubierta con su brusca
I=np.interp
def zbo(v): return I(v,[0,.12,.3,.5,.75,1],[5.6,6.5,7.35,7.95,8.4,8.72])
def zst(v): return I(v,[0,.3,.5,1],[-7.7,-7.95,-8.1,-8.5])
def ancho(s,v):
    s=A(s,float);v=A(v,float);p=1.95+.7*v;q=.92-.30*v;tr=I(v,[0,.15,.3,.45,.6,1],[.03,.16,.46,.66,.74,.70])
    bow=(1-np.clip((s-.56)/.44,0,1)**p)**q;st=1-(1-tr)*np.clip((.56-s)/.56,0,1)**2.1
    m=1-np.clip(abs(s-.53)/.47,0,1)**2.6
    vv=np.clip(v/.60,0,1);llena=(1-(1-vv)**2.7)**(1/1.75);fina=vv**1.05*(.35+.65*vv**.4);f=m*llena+(1-m)*fina
    return .075+(2.72*f*np.where(s>.56,bow,st))*(1-.05*np.clip((v-.6)/.4,0,1)**1.6)
def punto(s,v):
    z=zst(v)+s*(zbo(v)-zst(v));y=YK+v*(yr(z)-YK);return np.stack([ancho(s,v),y,z],-1)
_ss=np.r_[np.linspace(0,.6,70),.6+.4*np.sin(np.linspace(0,np.pi/2,70))[1:]]
def media(z,y):
    """media manga exterior en (z,y)"""
    v=(y-YK)/(float(yr(z))-YK);v=float(np.clip(v,0,1));q=(z-zst(v))/(zbo(v)-zst(v));return float(ancho(np.clip(q,0,1),v)) if 0<=q<=1 else 0.
def media_d(z,d=.0): return media(z,float(yd(z))+d)
# ---------- colores
C=dict(fondo='#b9a47c',brea='#33261f',cinta='#1f2430',casco='#8a4b2b',ocre='#c58f35',amura='#24333f',dentro='#84382c',regala='#8a5a34',cub='#c09262',forro='#a87c4e',costilla='#7d5535',palo='#b98148',negro='#33343b',hierro='#4c515c',bronce='#c0913c',cabo='#cdb485',alq='#4b3a2f',vela='#efe3c6',vela2='#e6d8b7',lona='#d6c39a',rojo='#a2362a',madera='#9a673b',oscura='#684428',vidrio='#6f98a0',papel='#e8d8ae',luz='#ffd98a',azul='#34566f')
for _k,_t in dict(fondo='pintada',brea='pintada',cinta='pintada',casco='madera',ocre='pintada',amura='pintada',dentro='pintada',regala='madera',cub='madera',forro='madera',costilla='madera',palo='madera',negro='hierro',hierro='hierro',bronce='bronce',cabo='cabo',alq='cabo',vela='lona',vela2='lona',lona='lona',rojo='pintada',madera='madera',oscura='madera',vidrio='vidrio',papel='liso',luz='luz',azul='lona').items():MATERIA[C[_k]]=TIPO[_t]
# ---------- casco: tracas
VT=np.r_[np.linspace(0,.50,9),np.linspace(.50,.80,6)[1:],[.865,.93,1.]]
PORT=[(-3.7,.30),(4.1,.30)];GATE=(-2.55,.46);HUECOS=sorted(PORT+[GATE])      # GATE: el portalón, por donde se sube a bordo
def traca(v0,v1,s0,s1,n,col,out=0.,e=.075,var=.05,inn=None):
    s=np.linspace(s0,s1,n) if s1<.9 else s0+(s1-s0)*np.sin(np.linspace(0,np.pi/2,n));ch=.010
    dv=ch/4.3
    def fila(v,o):
        p=punto(s,v);T_=np.gradient(p,axis=0);nn=nz(np.stack([T_[:,2],0*s,-T_[:,0]],-1));nn[nn[:,0]<0]*=-1;q=p+nn*o;q[:,0]=np.maximum(q[:,0],.035);return q
    R=[fila(v0+dv,out),fila(v1-dv,out),fila(v1-.0005,out-ch),fila(v1-.0005,-e),fila(v0+.0005,-e),fila(v0+.0005,out-ch)]
    V,F=rejilla(np.stack(R,1))
    for sg in(1,-1):P('casco',V*A([sg,1,1]),F,col,var)
def s_de_z(z,v): return (z-zst(v))/(zbo(v)-zst(v))
for i,(a,b) in enumerate(zip(VT[:-1],VT[1:])):
    m=(a+b)/2;col=C['fondo'] if b<=.46 else C['brea'] if b<=.51 else C['cinta'] if .60<m<.67 else C['ocre'] if .74<m<.80 else C['casco'] if m<.8 else C['amura'];out=.05 if .60<m<.67 else .02 if .74<m<.80 else 0
    if m>.80:
        cortes=[0.]+[s_de_z(z+d,m) for z,w in (HUECOS if i<len(VT)-2 else [GATE]) for d in(-w,w)]+[1.]
        for k in range(0,len(cortes),2):traca(a,b,cortes[k],cortes[k+1],18,col,out,.07,.03)
    else:
        # cada traca, en dos o tres tablas a tope
        x=[0.]+sorted(T.r.uniform(.2,.8,1 if i%2 else 2).tolist())+[1.]
        if len(x)==4 and x[2]-x[1]<.2:x=[0.,.33,.68,1.]
        for a0,b0 in zip(x[:-1],x[1:]):traca(a,b,a0+(0 if a0==0 else .0008),b0,26,col,out,.075,.06)
# forro de dentro, por debajo de la cubierta, y amurada pintada por dentro
for a,b,col in[(.17,.30,C['forro']),(.30,.42,C['forro']),(.42,.53,C['forro']),(.53,.64,C['forro']),(.64,.75,C['forro'])]:
    s=np.linspace(.012,.93,48);R=[]
    for v,o in((a+.003,-.16),(b-.003,-.16),(b-.003,-.20),(a+.003,-.20)):
        p=punto(s,v);Tn=np.gradient(p,axis=0);nn=nz(np.stack([Tn[:,2],0*s,-Tn[:,0]],-1));q=p+nn*o;q[:,0]=np.maximum(q[:,0],.03);R.append(q)
    V,F=rejilla(np.stack(R,1))
    for sg in(1,-1):P('casco',V*A([sg,1,1]),F,col,.05)
def curva_banda(z0,z1,n,dy,dent,f=yr):
    zz=np.linspace(z0,z1,n);return np.array([[max(media(z,float(f(z))+dy)-dent,.03),float(f(z))+dy,z] for z in zz])
# cuadernas a la vista bajo cubierta y barraganetes de la amurada
for z in np.arange(-6.6,7.2,.85):
    y=np.linspace(-.9,float(yd(z))-.08,9);p=np.array([[max(media(z,q)-.24,.04),q,z] for q in y])
    if p[:,0].max()<.35:continue
    V,F=perfil(p,[(-.05,-.05),(.05,-.05),(.05,.05),(-.05,.05)],X=A([0,0,1.]),Y=A([1.,0,0]))
    for sg in(1,-1):P('casco',V*A([sg,1,1]),F,C['costilla'],.05)
for z in np.arange(-7.6,7.6,.85):
    if any(abs(z-a)<w+.12 for a,w in HUECOS):continue
    h=.74;x=media_d(z,.4)-.13;x0=media_d(z,.02)-.13
    V,F=perfil([[x0,float(yd(z))+.02,z],[x,float(yd(z))+.4,z],[media_d(z,h)-.13,float(yd(z))+h,z]],[(-.055,-.06),(.055,-.06),(.055,.06),(-.055,.06)],X=A([0,0,1.]),Y=A([1.,0,0]))
    for sg in(1,-1):P('casco',V*A([sg,1,1]),F,C['dentro'],.04)
for d0,d1 in((.03,.36),(.39,.70)):
    zc=[-8.0]+[z+d for z,w in HUECOS for d in(-w-.02,w+.02)]+[8.0]
    for k in range(0,len(zc),2):
        zz=np.linspace(zc[k],zc[k+1],26);R=[[[max(media_d(z,d)-.075-o,.025),float(yd(z))+d,z] for d,o in((d0,0),(d1,0),(d1,.03),(d0,.03))] for z in zz];V,F=rejilla(R)
        for sg in(1,-1):P('casco',V*A([sg,1,1]),F,C['dentro'],.03)
# regala, trancanil, quilla, roda, codaste, espejo
for zz in(np.linspace(-8.42,GATE[0]-GATE[1],22),np.r_[np.linspace(GATE[0]+GATE[1],6.5,30),6.5+2.1*np.sin(np.linspace(0,np.pi/2,16))[1:]]):
    p=np.array([[max(media(z,float(yr(z))-.01)-.05,.03),float(yr(z))+.035,z] for z in zz])
    V,F=perfil(p,[(-.15,-.04),(.15,-.04),(.17,-.015),(.17,.02),(.14,.045),(-.14,.045),(-.17,.02),(-.17,-.015)],X=A([1.,0,0]),Y=A([0,1.,0]))
    for sg in(1,-1):P('casco',V*A([sg,1,1]),F,C['regala'],.03)
# portalón: dos montantes torneados arriba, umbral gastado y peldaño por dentro
for sg in(1,-1):
    for e in(-1,1):
        z=GATE[0]+e*(GATE[1]+.05);y0=float(yd(z))-.12;y1=float(yr(z))+.10;xa,xb=media(z,y0)-.05,media(z,y1-.1)-.05
        V,F=perfil([[sg*xa,y0,z],[sg*(xa+xb)/2,(y0+y1)/2,z],[sg*xb,y1,z]],[(-.06,-.095),(.06,-.095),(.06,.095),(-.06,.095)],X=A([0,0,1.]),Y=A([1.,0,0]));P('casco',V,F,C['regala'],.03);P('casco',*torno((sg*xb,y1,z),[(.05,-.02),(.085,0),(.085,.03),(.05,.05),(.065,.10),(.03,.15)],12),C['oscura'])
    z=np.linspace(GATE[0]-GATE[1],GATE[0]+GATE[1],5);V,F=perfil([[sg*(media_d(q,.03)-.10),float(yd(q))+.035,q] for q in z],[(-.16,-.05),(.16,-.05),(.16,.03),(.13,.045),(-.13,.045),(-.16,.03)],X=A([1.,0,0]),Y=A([0,1.,0]));P('casco',V,F,C['regala'],.02)
zz=np.linspace(-8.1,7.9,60);R=[[[max(media_d(z,.05)-.09-o,.02),float(yc(max(media_d(z)-.3,0),z))+h,z] for o,h in((0,-.05),(0,.09),(.16,.055),(.26,.012),(.26,-.05))] for z in zz];V,F=rejilla(R)
for sg in(1,-1):P('cubierta',V*A([sg,1,1]),F,C['regala'],.03)
V,F=perfil([[0,YK-.10,-7.75],[0,YK-.10,0],[0,YK-.10,5.4]],[(-.10,-.16),(.10,-.16),(.10,.14),(-.10,.14)],X=A([1.,0,0]),Y=A([0,1.,0]));P('casco',V,F,C['oscura'])
vv=np.linspace(0,1.06,18);p=np.array([[0,YK+v*(yr(8.7)-YK),zbo(min(v,1))+.04] for v in vv]);p[0]=[0,YK-.2,5.3]
V,F=perfil(p,[(-.09,-.18),(.09,-.18),(.07,.16),(-.07,.16)],X=A([1.,0,0]),Y=nz(np.cross(np.gradient(p,axis=0),[1.,0,0])));P('casco',V,F,C['oscura'])
vv=np.linspace(0,1,8);p=np.array([[0,YK+v*(yr(-8.5)-YK)-.1,zst(v)-.10] for v in vv]);V,F=perfil(p,[(-.09,-.1),(.09,-.1),(.09,.12),(-.09,.12)],X=A([1.,0,0]),Y=A([0,0,1.]));P('casco',V,F,C['oscura'])
VE=[(-.35,.42),(.42,.95)]                                                       # ventanas de popa, en y
def espejo(y0,y1,x0f,x1f,col,o=0.,e=.07,var=.05):
    def w(y):v=(y-YK)/(float(yr(-8.5))-YK);return float(ancho(0.,min(v,1.)))-.01,float(zst(min(v,1.)))
    ys=np.linspace(y0+.004,y1-.004,3);G=np.array([[[(x0f(w(y)[0])*(1-k)+x1f(w(y)[0])*k),y,w(y)[1]-o] for k in(0,.5,1)] for y in ys]);V,F=lamina(G,A([0,0,1.]),e/2);P('casco',V,F,col,var)
lad=lambda a:lambda w:a
ysp=np.r_[np.linspace(-1.75,0.,7),.28,.95,1.25,1.55,1.9,2.25,2.6]
for y0,y1 in zip(ysp[:-1],ysp[1:]):
    col=C['fondo'] if y1<=-.2 else C['amura'] if y0>=1.24 else C['casco']
    if y0==.28 and y1==.95:
        for a,b in((lambda w:-w,lad(-1.02)),(lad(-.32),lad(.32)),(lad(1.02),lambda w:w)):espejo(y0,y1,a,b,C['ocre'])
    else:espejo(y0,y1,lambda w:-w,lambda w:w,col)
for sx in(-.67,.67):
    z=float(zst((.6-YK)/(yr(-8.5)-YK)))
    P('casco',*caja((sx,.615,z),(.66,.63,.02),ch=.004),C['vidrio'])
    for dx in(-.35,.35,0,-.175,.175):P('casco',*caja((sx+dx,.615,z-.02),(.075 if abs(dx)>.3 else .025,.72,.09 if abs(dx)>.3 else .05),ch=.006),C['vela2'] if abs(dx)<.3 else C['regala'])
    for dy in(-.33,.33,0):P('casco',*caja((sx,.615+dy,z-.02),(.78 if dy else .66,.075 if dy else .025,.10 if dy else .05),ch=.006),C['regala'] if dy else C['vela2'])
yy=np.linspace(-1,1,17);we=float(ancho(0.,1.));p=np.array([[we*k,float(yr(-8.5))+.02+.20*(1-k*k),-8.5] for k in yy]);V,F=perfil(p,[(-.09,-.04),(.09,-.04),(.11,0),(.09,.05),(-.09,.05),(-.11,0)],X=A([0,0,1.]),Y=A([0,1.,0]));P('casco',V,F,C['regala'])
G=np.array([[[we*k*.985,float(yr(-8.5))-.06+h*(.24*(1-k*k)+.02),-8.49] for k in yy] for h in(0,1)]);V,F=lamina(G,A([0,0,1.]),.035);P('casco',V,F,C['amura'])
# ---------- cubierta: tablas con sus topes, y los huecos de las escotillas
ESC=(-.52,.52,-2.15,-.15); BOD=(-.45,.45,3.2,4.5); LUC=(-.42,.42,-5.1,-4.2); HU=[ESC,BOD,LUC]
an=.195
for c in np.arange(-13,14)*an:
    zs=np.linspace(-8.35,8.2,400);ok=np.array([media_d(z)-.12>abs(c)-an*.2 for z in zs])
    if ok.sum()<20:continue
    z0,z1=zs[ok][0],zs[ok][-1];tr=[(z0,z1)]
    for x0,x1,a,b in HU:
        if c+an/2>x0+.02 and c-an/2<x1-.02:tr=[q for s0,s1 in tr for q in((s0,min(s1,a)),(max(s0,b),s1)) if q[1]-q[0]>.1]
    for a,b in tr:
        x=[a]
        while b-x[-1]>5.2:x.append(x[-1]+T.r.uniform(2.4,4.4))
        x.append(b)
        for s0,s1 in zip(x[:-1],x[1:]):
            q=np.linspace(s0+.004,s1-.004,max(2,int((s1-s0)/.9)+1));h=an/2-.004;ch=.009
            # recorte por la banda: la tabla no pasa del trancanil
            R=[]
            for z in q:
                lim=media_d(z)-.12;l=max(min(c-h,lim),-lim);r=max(min(c+h,lim),-lim)
                if r-l<.02:m=(l+r)/2;l,r=m-.01,m+.01
                k=min(ch,(r-l)*.3);R.append([(l,yc(l,z)-.055,z),(l,yc(l,z)-ch,z),(l+k,yc(l,z),z),(r-k,yc(r,z),z),(r,yc(r,z)-ch,z),(r,yc(r,z)-.055,z)])
            V,F=rejilla(R);P('cubierta',V,F,C['cub'],.075)
# baos
for z in np.arange(-7.4,7.3,.95):
    w=media_d(z,-.15)-.14
    tr=[(-w,w)]
    for x0,x1,a,b in HU:
        if a-.08<z<b+.08:tr=[(-w,x0-.06),(x1+.06,w)]
    for a,b in tr:
        if b-a<.2:continue
        xs=np.linspace(a,b,7);V,F=perfil([[x,float(yc(x,z))-.125,z] for x in xs],[(-.065,-.065),(.065,-.065),(.065,.065),(-.065,.065)],X=A([0,0,1.]),Y=A([0,1.,0]));P('cubierta',V,F,C['costilla'],.04)
def brazola(h,al=.2,quitar=()):
    x0,x1,a,b=h
    for k,(c0,t) in enumerate((((x0-.045,0,(a+b)/2),(.09,al+.2,b-a+.18)),((x1+.045,0,(a+b)/2),(.09,al+.2,b-a+.18)),((0,0,a-.045),(x1-x0,al+.2,.09)),((0,0,b+.045),(x1-x0,al+.2,.09)))):
        if k in quitar:t=(t[0],.24,t[2]);yy=float(yc(0,c0[2]))-.105
        else:yy=float(yc(0,c0[2]))+al/2-.1
        P('cubierta',*caja((c0[0],yy,c0[2]),t),C['regala'],.03)
brazola(ESC,.16,(2,));brazola(BOD,.26);brazola(LUC,.30)
# enjaretado de la bodega
y=float(yc(0,3.85))+.235
for x in np.linspace(-.37,.37,6):P('cubierta',*caja((x,y,3.85),(.055,.05,1.26),ch=.006),C['madera'],.06)
for z in np.linspace(3.32,4.38,8):P('cubierta',*caja((0,y+.028,z),(.88,.035,.055),ch=.006),C['madera'],.06)
# lumbrera de la cámara
y=float(yc(0,-4.65))+.33
for sg in(1,-1):
    R=rot(0,0,-sg*.42);P('cubierta',*caja((sg*.235,y+.10,-4.65),(.50,.03,.94),R),C['vidrio'])
    for z in np.linspace(-5.1,-4.2,5):P('cubierta',*caja((sg*.235,y+.112,z),(.54,.045,.045),R,.006),C['regala'])
    for u in(-.235,.235):P('cubierta',*caja(A([sg*.235,y+.112,-4.65])+R@A([sg*u,0,0]),(.055,.05,.98),R,.006),C['regala'])
for z in(-5.09,-4.21):
    V=A([[-.44,y-.03,z-.02],[.44,y-.03,z-.02],[0,y+.18,z-.02],[-.44,y-.03,z+.02],[.44,y-.03,z+.02],[0,y+.18,z+.02]]);P('cubierta',V,[(0,2,1),(3,4,5),(0,1,4),(0,4,3),(1,2,5),(1,5,4),(2,0,3),(2,3,5)],C['regala'])
# barandilla de la escala
for sx in(-.60,.60):
    for z in(-2.1,-1.1,-.12):P('cubierta',*torno((sx,float(yc(sx,z))-.02,z),[(.045,0),(.045,.18),(.026,.24),(.036,.42),(.024,.62),(.040,.80),(.040,.84)],10),C['regala'])
    P('cubierta',*caja((sx,float(yc(sx,-1.1))+.85,-1.11),(.085,.055,2.16)),C['madera'])
P('cubierta',*caja((0,float(yc(0,-.12))+.85,-.12),(1.28,.055,.085)),C['madera'])
def farol(g,x,y,z,k=1.):
    P(g,*torno((x,y,z),[(.075*k,0),(.085*k,.02*k),(.085*k,.045*k)],8),C['negro']);P(g,*torno((x,y+.05*k,z),[(.055*k,0),(.06*k,.08*k),(.055*k,.16*k)],8),C['luz'],nombre='luz')
    for a in range(4):t=a*np.pi/2+np.pi/4;P(g,*tubo([[x+.075*k*np.cos(t),y+.03*k,z+.075*k*np.sin(t)],[x+.075*k*np.cos(t),y+.23*k,z+.075*k*np.sin(t)]],.008*k,5),C['negro'])
    P(g,*torno((x,y+.215*k,z),[(.095*k,0),(.09*k,.02*k),(.035*k,.085*k),(.03*k,.12*k)],8),C['negro']);P(g,*aro((x,y+.37*k,z),.035*k,.007*k,12,5,rot(np.pi/2)),C['negro'])
# ---------- escala: zancas y nueve peldaños, con rellano arriba y abajo
YS=-.62;ya=float(yc(0,-2.15));N=9
for i in range(1,N):
    y=ya-(ya-YS)*i/N;z=-2.15+.12+(1.86)*(i-.5)/(N-1);P('interior',*caja((0,y-.02,z),(.90,.045,.25)),C['madera'],.05)
for sx in(-.475,.475):
    a=A([sx,ya-.10,-2.13]);b=A([sx,YS+.03,-.20]);V,F=perfil([a,(a+b)/2,b],[(-.03,-.13),(.03,-.13),(.03,.13),(-.03,.13)],X=A([1.,0,0]),Y=nz(np.cross(b-a,[1.,0,0])));P('interior',V,F,C['oscura'])
# ---------- bajo cubierta
def piso(z): return max(media(z,YS)-.20,.0)
for c in np.arange(-10,11)*.24:
    zs=np.linspace(-7.3,6.6,300);ok=np.array([piso(z)>abs(c)+.02 for z in zs])
    if ok.sum()<15:continue
    z0,z1=zs[ok][0],zs[ok][-1];x=[z0]
    while z1-x[-1]>4.5:x.append(x[-1]+T.r.uniform(2.2,3.8))
    x.append(z1)
    for a,b in zip(x[:-1],x[1:]):
        R=[]
        for z in np.linspace(a+.004,b-.004,max(2,int((b-a)/.9)+1)):
            lim=piso(z)+.10;l=np.clip(c-.116,-lim,lim-.02);r=np.clip(c+.116,-lim+.02,lim);R.append([(l,YS-.05,z),(l,YS-.009,z),(l+.008,YS,z),(r-.008,YS,z),(r,YS-.009,z),(r,YS-.05,z)])
        V,F=rejilla(R);P('interior',V,F,C['forro'],.09)
def mamparo(zb,puerta=None,alto=None):
    """tablas verticales de banda a banda, con hueco de puerta"""
    top=lambda x:alto if alto else float(yc(x,zb))-.19
    w=media(zb,.8)-.19
    for x in np.arange(-w+.09,w,.18):
        if puerta and puerta[0]-.02<x<puerta[1]+.02:y0=1.27
        else:
            y0=YS
            while media(zb,y0)-.20<abs(x)+.05 and y0<1.2:y0+=.03
        if top(x)-y0>.05:P('interior',*caja((x,(y0+top(x))/2,zb),(.172,top(x)-y0,.05),ch=.008),C['madera'],.06)
    if puerta:
        a,b=puerta
        for x in(a-.03,b+.03):P('interior',*caja((x,(YS+1.29)/2,zb),(.09,1.29-YS,.11)),C['oscura'])
        P('interior',*caja(((a+b)/2,1.27,zb),(b-a+.15,.09,.11)),C['oscura'])
mamparo(-3.25,(.50,1.32));mamparo(6.0);mamparo(-6.92,None,.235)
P('interior',*caja((0,.25,-7.35),(2*(media(-7.35,.3)-.12),.045,.92)),C['madera'],.04);P('interior',*caja((0,.25,-7.93),(2*(media(-8.05,.3)-.10),.045,.30)),C['madera'],.04)
for sg in(1,-1):   # aletas: tapan el rincón entre el costado y el espejo
    p=A([[sg*(float(ancho(0.,v))-.13),YK+v*(float(yr(-8.4))-YK),float(zst(v))+.13] for v in np.linspace(.22,.98,14)]);V,F=perfil(p,[(-.11,-.11),(.11,-.11),(.11,.11),(-.11,.11)],X=A([1.,0,0]),Y=A([0,0,1.]));P('casco',V,F,C['regala'],.03)
# hoja de la puerta, abierta contra la banda
R=rot(0,-1.25,0);o=A([1.36,0,-3.30])
for i in range(4):P('interior',*caja(o+R@A([.10+.195*i,(YS+1.2)/2+.03,-.02]),(.188,1.2-YS-.05,.04),R,.007),C['madera'],.05)
for y in(-.2,.85):P('interior',*caja(o+R@A([.39,y,-.055]),(.74,.12,.03),R,.006),C['oscura'])
P('interior',*caja((0,float(yc(0,-3.5))-.235,-3.52),(.07,.07,.56)),C['oscura']);farol('interior',0,float(yc(0,-3.7))-.68,-3.75)
for z in(.68,4.62):   # barrotes de donde cuelgan los coyes y el farol
    w=media(z,.95)-.22;P('interior',*caja((0,float(yc(1.6,z))-.215,z),(2*w,.08,.09)),C['oscura'])
farol('interior',.9,float(yc(.9,.68))-.66,.68)
def barril(g,x,y,z,r=.28,h=.72,R=None):
    pf=[(r*.80,0),(r*.84,.0)]+[(r*(.84+.16*np.sin(np.pi*k)),h*k) for k in np.linspace(.03,.97,9)]+[(r*.84,h),(r*.80,h),(r*.78,h-.03)]
    P(g,*torno((x,y,z),pf,16,R),C['madera'],.08)
    for k in(.08,.27,.73,.92):
        q=r*(.84+.16*np.sin(np.pi*k))+.006;c=A([0,h*k,0]);c=(c if R is None else R@c)+A([x,y,z]);V,F=torno((0,0,0),[(q-.02,-.022),(q,-.02),(q,.02),(q-.02,.022)],16);V=A(V);V=V if R is None else V@R.T;P(g,V+c,F,C['hierro'])
for x,z in((-1.55,.35),(-1.50,1.02),(-1.10,.72)):barril('interior',x,YS,z)
barril('interior',-1.42,YS+.72,.66,.24,.6)
def cajon(g,x,y,z,t,ry=0.,col='madera'):
    R=rot(0,ry,0);a,h,b=t;n=max(2,int(h/.16));hh=h/n
    for i in range(n):
        for d,s in((A([0,0,b/2-.015]),(a,hh-.008,.03)),(A([0,0,-b/2+.015]),(a,hh-.008,.03)),(A([a/2-.015,0,0]),(.03,hh-.008,b-.06)),(A([-a/2+.015,0,0]),(.03,hh-.008,b-.06))):P(g,*caja(A([x,y+hh*(i+.5),z])+R@d,s,R,.005),C[col],.06)
    for k in range(3):P(g,*caja(A([x,y+h-.012,z])+R@A([0,0,(k-1)*b/3]),(a,.026,b/3-.008),R,.005),C[col],.06)
    for sx in(-1,1):
        for sz in(-1,1):P(g,*caja(A([x,y+h/2,z])+R@A([sx*(a/2-.03),0,sz*(b/2+.012)]),(.07,h,.026),R,.005),C['oscura'])
cajon('interior',1.32,YS,2.75,(.8,.55,.65),.1);cajon('interior',1.25,YS+.56,2.80,(.55,.42,.5),-.2);cajon('interior',-1.2,YS,3.1,(.7,.6,.7),-.08);cajon('interior',-1.1,YS,3.95,(.6,.45,.6),.15,'forro')
def saco(x,y,z,s,ry):
    n=14;pf=[(.02,0),(.17,.015),(.23,.08),(.24,.17),(.21,.28),(.12,.37),(.05,.40),(.075,.46),(.03,.47)];V,F=torno((0,0,0),pf,n);V=A(V)*s;V[:,0]*=1+.12*np.sin(V[:,1]*9+ry);V[:,2]*=.86;P('interior',V@rot(.0,ry,.06).T+A([x,y,z]),F,C['lona'],.05)
for a in((.55,YS,4.75,1.1,.3),(.98,YS,4.55,1.,1.4),(.75,YS+.0,5.25,.95,2.2),(-.35,YS,5.2,1.05,.8)):saco(*a)
# hamacas
for sx in(1,-1):
    z=np.linspace(.0,2.9,25)+(1.2 if sx>0 else 1.25);k=np.linspace(-1,1,25);x=sx*1.62;yy=.62+.36*k**2;G=[]
    for i in range(25):
        a=.36*(1-abs(k[i])**6)+.02;G.append([[x+a*q,yy[i]+.14*(q*q-1)*(1-k[i]**4),z[i]] for q in np.linspace(-1,1,9)])
    V,F=lamina(G,A([0,1.,0]),.012)
    V=A(V);P('interior',V,F,C['lona'],.03)
    # manta doblada
    for kx in(0,1):
        for q in np.linspace(-1,1,5):P('interior',*tubo([[x+.35*q*.06,yy[-kx]+.0,z[-kx]],[x+.02*q,yy[-kx]+.18,z[-kx]+(.22 if kx else -.22)]],.006,4),C['cabo'])
        P('interior',*tubo([[x,yy[-kx]+.17,z[-kx]+(.21 if kx else -.21)],[x,1.02,z[-kx]+(.42 if kx else -.42)],[x,float(yc(x,z[-kx]))-.12,z[-kx]+(.55 if kx else -.55)]],.011,5),C['cabo'])
# cámara: mesa, carta, banco de popa, litera y arcón
P('interior',*caja((0,YS+.76,-4.85),(1.05,.05,.80)),C['madera']);
for sx in(-.44,.44):
    for sz in(-.31,.31):P('interior',*torno((sx,YS,-4.85+sz),[(.035,0),(.045,.05),(.025,.12),(.045,.36),(.028,.6),(.045,.70),(.045,.74)],8),C['oscura'])
P('interior',*caja((.03,YS+.79,-4.87),(.72,.008,.52),rot(0,.08,0),.002),C['papel'])
for k,(x,z,w,d) in enumerate(((-.16,-4.95,.14,.10),(.10,-4.80,.20,.13),(.26,-5.0,.09,.08))):P('interior',*caja((x,YS+.7955,z),(w,.004,d),rot(0,.5*k,0),.001),'#b7a069')
P('interior',*torno((-.40,YS+.785,-4.62),[(.036,0),(.04,.01),(.036,.09),(.03,.09),(.03,.03)],10),C['bronce']);P('interior',*tubo([[.36,YS+.80,-5.12],[.30,YS+.81,-4.95]],.016,8),C['bronce'])
P('interior',*torno((.43,YS+.785,-4.60),[(.05,0),(.05,.012),(.012,.02),(.012,.13),(.02,.14)],8),C['bronce']);P('interior',*torno((.43,YS+.92,-4.60),[(.014,0),(.014,.09),(.002,.12)],7),C['vela'])
for sx,rr in((-.05,.05),):
    c=A([sx,YS,-4.05]);P('interior',*caja(c+A([0,.44,0]),(.44,.04,.42),rot(0,rr,0)),C['madera'])
    for a in(-.17,.17):
        for b in(-.16,.16):P('interior',*caja(c+rot(0,rr,0)@A([a,.21,b]),(.04,.43,.04),rot(0,rr,0),.006),C['oscura'])
w=media(-6.5,-.2)-.24;P('interior',*caja((0,YS+.42,-6.55),(2*w,.05,.62)),C['madera'],.04);P('interior',*caja((0,YS+.20,-6.28),(2*w-.1,.40,.04)),C['oscura']);P('interior',*caja((0,YS+.49,-6.55),(2*w-.12,.10,.54),ch=.035),C['rojo'])
P('interior',*caja((-1.42,YS+.42,-4.75),(.72,.05,1.9)),C['madera']);P('interior',*caja((-1.08,YS+.27,-4.75),(.04,.52,1.94)),C['oscura']);P('interior',*caja((-1.44,YS+.50,-4.75),(.62,.12,1.8),ch=.04),C['vela2']);P('interior',*caja((-1.44,YS+.585,-4.98),(.65,.05,1.3),ch=.02),C['azul']);P('interior',*caja((-1.44,YS+.60,-4.02),(.50,.12,.30),ch=.05),C['vela'])
cajon('interior',1.42,YS,-4.55,(.50,.46,.85),0,'oscura')
for z in(-4.85,-4.25):P('interior',*caja((1.42,YS+.235,z),(.515,.475,.05),ch=.004),C['bronce'])
# ---------- palo y arboladura
ZM=1.9;ym=float(yc(0,ZM))
P('palo',*tubo([[0,YS-.1,ZM],[0,ym,ZM],[0,6.5,ZM],[0,11.6,ZM]],[.17,.17,.15,.115],14,(0,0,1)),C['palo'])
P('palo',*torno((0,ym-.03,ZM),[(.30,0),(.30,.06),(.22,.13),(.18,.13)],14),C['oscura'])
for y in(3.2,4.4,5.6,6.8,8.):P('palo',*torno((0,y,ZM),[(.12,-.05),(.175,-.045),(.175,.045),(.12,.05)],14),C['hierro'])
P('palo',*tubo([[0,10.3,ZM+.27],[0,13,ZM+.27],[0,16.2,ZM+.27]],[.09,.08,.035],10,(0,0,1)),C['palo'])
P('palo',*caja((0,11.55,ZM+.13),(.30,.12,.62)),C['oscura']);P('palo',*caja((0,10.35,ZM+.14),(.9,.08,.62)),C['oscura']);P('palo',*caja((0,10.25,ZM+.0),(.10,.12,.62)),C['oscura'])
P('palo',*torno((0,16.18,ZM+.27),[(.03,0),(.075,.02),(.075,.05),(.03,.07)],10),C['bronce'])
# cabillero al pie del palo
for sx in(-.42,.42):P('cubierta',*caja((sx,ym+.42,ZM-.32),(.10,.92,.10)),C['regala'])
P('cubierta',*caja((0,ym+.68,ZM-.32),(1.14,.10,.13)),C['regala'])
for x in np.linspace(-.3,.3,5):
    P('cubierta',*torno((x,ym+.45,ZM-.32),[(.014,0),(.020,.03),(.020,.17),(.034,.27),(.036,.30),(.030,.34),(.032,.40),(.036,.43),(.026,.47),(.010,.485)],12),C['oscura'])
    if abs(x)>.01:
        for q in range(3):P('cubierta',*aro((x,ym+.47-.012*q,ZM-.21+.02*q),.085+.012*q,.017,18,6,rot(np.pi/2,0,.12*q)),C['cabo'],.06)
# bitácora, con la aguja y la tablilla de la carta, delante de quien gobierna
yb0=float(yc(0,-5.55))
P('cubierta',*caja((0,yb0+.03,-5.55),(.62,.06,.40)),C['oscura']);P('cubierta',*caja((0,yb0+.42,-5.55),(.52,.74,.32)),C['madera'],.02)
for sx in(-.265,.265):
    for sz in(-.165,.165):P('cubierta',*caja((sx,yb0+.42,-5.55+sz),(.05,.76,.05)),C['oscura'])
for y in(.10,.78):P('cubierta',*caja((0,yb0+y,-5.55),(.60,.05,.40)),C['oscura'])
P('cubierta',*torno((0,yb0+.80,-5.55),[(.165,0),(.165,.10),(.150,.115),(.140,.115),(.140,.085)],24),C['bronce']);P('cubierta',*torno((0,yb0+.86,-5.55),[(.139,0),(.139,.012)],24),C['papel'])
for k in range(8):
    t=k*np.pi/4;l=.115 if k%2==0 else .075;w=.02 if k%2==0 else .013;c_,s_=np.cos(t),np.sin(t);q=A([[0,l],[w,.02],[0,-.005],[-w,.02]]);V=[[a*c_+b*s_,y,-a*s_+b*c_] for y in(.873,.8765) for a,b in q];V=A(V)+A([0,yb0,-5.55]);P('cubierta',V,[(0,2,1),(0,3,2),(4,5,6),(4,6,7)]+[f for i in range(4) for f in((i,(i+1)%4,4+(i+1)%4),(i,4+(i+1)%4,4+i))],C['rojo'] if k==0 else C['azul'],tipo='liso')
for sx in(-1,1):farol('cubierta',sx*.36,yb0+.52,-5.55,.62)
# cornamusas: escota junto a la caña (babor y estribor) y amarras en las bandas
def cornamusa(g,x,y,z,R=None,k=1.):
    R=np.eye(3) if R is None else R;c=A([x,y,z]);P(g,*caja(c+R@A([0,.025*k,0]),(.07*k,.05*k,.17*k),R),C['oscura']);P(g,*tubo([c+R@A(q)*k for q in([0,.075,-.17],[0,.085,-.09],[0,.075,0],[0,.085,.09],[0,.075,.17])],[.014*k,.024*k,.030*k,.024*k,.014*k],8),C['madera'])
for sx in(-1,1):cornamusa('cubierta',sx*1.55,float(yc(1.55,-6.95)),-6.95,None,1.25)
# bauprés y molinete
b0=A([0,float(yd(6.0))+.42,5.9]);b1=A([0,4.62,14.0]);P('palo',*tubo([b0,b0*.6+b1*.4,b1],[.15,.14,.075],12),C['palo'])
P('casco',*caja((0,float(yr(8.7))+.10,8.55),(.62,.16,.30)),C['oscura'])
for sx in(-.24,.24):P('cubierta',*caja((sx,float(yd(6.05))+.42,6.05),(.12,1.0,.14)),C['regala'])
P('cubierta',*caja((0,float(yd(6.05))+.82,6.05),(.80,.12,.16)),C['regala'])
ymz=float(yc(0,5.25))+.44
for sx in(-.72,.72):P('cubierta',*caja((sx,ymz-.10,5.25),(.10,.78,.30)),C['regala'])
# el tambor gira: va en su grupo, con el eje en el origen
P('molinete',*torno((-.66,0,0),[(.13,0),(.15,.02),(.15,.56),(.17,.58),(.17,.74),(.15,.76),(.15,1.30),(.13,1.32)],8,rot(0,0,-np.pi/2)),C['madera'])
for k,x in enumerate((-.42,-.15,.2,.45)):t=.6+k*.8;d=A([0,np.cos(t),np.sin(t)]);P('molinete',*caja(d*.17+A([x,0,0]),(.05,.12,.05),rot(t,0,0),.006),C['negro'])
for k in range(5):P('molinete',*aro((.05+.038*k,0,0),.168,.018,18,5,rot(0,0,np.pi/2)),C['cabo'],.05)
for x,t in((-.34,.5),(-.34,.5+np.pi/2),(.46,.5),(.46,.5+np.pi/2)):   # espeques
    d=A([0,np.cos(t),np.sin(t)]);P('molinete',*tubo([A([x,0,0])-d*.60,A([x,0,0])-d*.2,A([x,0,0])+d*.2,A([x,0,0])+d*.60],[.020,.030,.030,.020],8,(1,0,0)),C['regala'],.05)
# ---------- obenques, mesas, vigotas y flechastes
ZO=[1.55,.95,.35,-.25];tope=A([.10,10.2,ZM-.05])
for sg in(1,-1):
    zz=np.linspace(-.55,1.85,8);R=[[[sg*(media(z,float(yr(z))-.3)+o),float(yr(z))-.30+h,z] for o,h in((-.02,-.04),(.30,-.03),(.30,.03),(-.02,.04))] for z in zz];V,F=rejilla(R);P('casco',V,F,C['regala'])
    pie=[A([sg*(media(z,float(yr(z))-.3)+.24),float(yr(z))-.24,z]) for z in ZO];sup=[p+nz(tope*A([sg,1,1])-p)*.62 for p in pie]
    for p,s,z in zip(pie,sup,ZO):
        d=nz(s-p);X,Y=marco(d[None],(0,0,1));Rm=np.stack([X[0],d,Y[0]],1)
        for c in(p+d*.10,s):
            Rv=np.stack([A([0,0,1.]),nz(A([sg*1.,.2,0])),np.cross(A([0,0,1.]),nz(A([sg*1.,.2,0])))],1);P('palo',*torno(c,[(.05,-.04),(.085,-.025),(.085,.025),(.05,.04)],10,Rv),C['negro'])
        for o in(-.045,0,.045):P('palo',*tubo([p+d*.12+A([0,0,o]),s-d*.02+A([0,0,o])],.010,4),C['cabo'])
        P('palo',*tubo([s,tope*A([sg,1,1])],[.026,.022],6),C['alq'])
        P('casco',*caja(p-A([sg*.10,.42,0]),(.03,.62,.05),rot(0,0,sg*.28),.006),C['hierro'])
    for y in np.arange(3.35,9.4,.40):
        q=[s+(tope*A([sg,1,1])-s)*((y-s[1])/(tope[1]-s[1])) for s in sup];P('palo',*tubo(q,.011,4),C['alq'])
# estays
def cabo(g,a,b,r=.018,comba=0.,n=9,col='alq'):
    k=np.linspace(0,1,n)[:,None];p=A(a)*(1-k)+A(b)*k;p[:,1]-=(comba*4*k*(1-k))[:,0];P(g,*tubo(p,r,5),C[col])
cabo('palo',(0,10.35,ZM+.35),(0,float(yr(8.6))+.30,8.72),.030);cabo('palo',(0,13.0,ZM+.35),(0,4.60,13.75),.020);cabo('palo',(0,15.9,ZM+.30),(0,4.66,13.95),.014)
cabo('palo',(0,4.45,13.2),(0,.55,8.15),.022)
for sg in(1,-1):
    cabo('palo',(sg*.05,4.45,13.0),(sg*1.25,float(yr(7.2))-.2,7.3),.016);cabo('palo',(sg*.04,15.7,ZM+.25),(sg*(media(-1.2,2.)+.08),float(yr(-1.2))+.02,-1.2),.014);cabo('palo',(sg*.05,10.3,ZM-.1),(sg*.33,ym+.72,ZM-.32),.012,.05,col='cabo');cabo('palo',(sg*.09,9.4,ZM-.12),(sg*.18,ym+.72,ZM-.32),.012,.05,col='cabo')
# ---------- mayor: botavara, pico y vela (giran juntos sobre el palo). El grupo está en el eje del palo
def vela(g,e,panza,nu=22,nv=18,rizos=(),paños=9,ori=(0,0,0),eje=A([1.,0,0])):
    """e: puño de amura, puño de escota, pico, garganta (cuadrilátero; en los foques, pico=garganta)"""
    am,es,pi,ga=[A(x,float)-A(ori) for x in e]
    u=np.linspace(0,1,nu);v=np.linspace(0,1,nv);G=np.zeros((nv,nu,3))
    for i,q in enumerate(v):
        a=am*(1-q)+ga*q;b=es*(1-q)+pi*q
        for j,w in enumerate(u):
            p=a*(1-w)+b*w;pz=np.sin(np.pi*w**.75)*(np.sin(np.pi*min(q*.9+.12,1.)))**.8;p=p+eje*panza*pz
            if q==0 or True:p[1]-=.10*np.sin(np.pi*w)*(1-q)**4*-1
            G[i,j]=p
    N=nz(np.cross(np.gradient(G,axis=1),np.gradient(G,axis=0)));N[~np.isfinite(N).all(-1)]=eje
    N=np.where((N@eje)[...,None]<0,-N,N);bad=np.linalg.norm(N,axis=-1)<.5;N[bad]=eje
    # paños verticales: cada uno un tono, con su costura en relieve
    cor=np.linspace(0,nu-1,paños+1).round().astype(int)
    for k,(a,b) in enumerate(zip(cor[:-1],cor[1:])):
        V,F=lamina(G[:,a:b+1],N[:,a:b+1],.010);P(g,V,F,C['vela'] if k%2 else C['vela2'],.03)
    borde=[G[0],G[:,-1],G[-1],G[:,0]]
    for b in borde:
        if np.linalg.norm(b[0]-b[-1])>.5:P(g,*tubo(b,.026,5),C['cabo'])
    for q in rizos:
        i=q*(nv-1);i0=int(i);f=i-i0;L=G[i0]*(1-f)+G[i0+1]*f;n_=N[i0]
        up=nz(G[i0+1]-G[i0])*.07;V,F=lamina(np.stack([L-up,L+up]),n_,.017);P(g,V,F,C['lona'])
        for j in range(1,nu-1,2):
            for s in(1,-1):p=L[j]+n_[j]*s*.02;P(g,*tubo([p,p+n_[j]*s*.05-A([0,.14,0]),p+n_[j]*s*.04-A([0,.34,0])],.011,4),C['cabo'])
    return G
O=A([0,0,ZM]);yb=ym+2.06
bo0,bo1=A([0,yb,-.24]),A([0,yb+.62,-10.6]);pk0,pk1=A([0,9.35,-.20]),A([0,12.75,-6.1])
P('mayor',*tubo([bo0,(bo0+bo1)/2,bo1],[.085,.115,.075],10),C['palo']);P('mayor',*torno(bo1,[(.05,-.03),(.095,-.02),(.095,.05),(.05,.07)],10,rot(-np.pi/2,0,0)),C['hierro'])
P('mayor',*aro((0,yb,0),.215,.05,18,6),C['oscura'])
P('pico',*tubo([pk0,(pk0+pk1)/2,pk1],[.075,.095,.055],10),C['palo']);P('pico',*aro((0,9.35,0),.20,.045,18,6),C['oscura'])
vela('vmayor',(bo0+A([0,.16,-.05]),bo1+A([0,.16,.45]),pk1+A([0,-.16,.25]),pk0+A([0,-.18,-.02])),.62,26,20,(.17,.31,.45),10)
for y in np.linspace(yb+.75,8.7,8):P('vmayor',*aro((0,y,0),.225,.018,16,5),C['madera'])
for k in(.35,.7):cabo('pico',pk0*(1-k)+pk1*k+A([0,.1,0]),(0,11.2,-.10),.012,0,5,'cabo')
cabo('mayor',bo1+A([0,.08,.5]),(0,11.2,-.12),.013,.12,12,'cabo')
# ---------- foques; el origen de cada uno es su puño de amura
tr=(A([0,float(yr(8.6))+.42,8.62]),A([0,3.05,3.0]),A([0,9.55,2.55]),A([0,9.62,2.50]));vela('trinquetilla',tr,.34,14,18,(.16,),6,tr[0])
fq=(A([0,4.70,13.55]),A([0,3.45,4.2]),A([0,12.35,2.75]),A([0,12.42,2.70]));vela('foque',fq,.55,18,20,(),8,fq[0])
# gallardete
L=[];n=22
for i in range(n):
    k=i/(n-1);L.append([[.10*np.sin(k*7)*k,h*(.24*(1-k)**.8+.02),-k*2.6] for h in(-1,1)])
V,F=lamina(L,A([1.,0,0]),.006);P('gallardete',V,F,C['rojo'])
# ---------- timón: pala, caña
zt=-8.42
G=[[[0,y,-7.95-.25-.05*k-(.75 if y<0 else .75-.42*min(y/1.6,1))*k] for k in(0,.5,1)] for y in np.linspace(-1.95,2.0,8)]
V,F=lamina(A(G)-A([0,0,-8.42]),A([1.,0,0]),.06);P('timon',V,F,C['oscura'])
P('timon',*tubo([[0,1.6,-.12],[0,float(yr(-8.5))+.42,-.12]],.11,8,(0,0,1)),C['oscura'])
hy=float(yr(-8.5))+.26;P('timon',*tubo([[0,hy,-.2],[0,hy+.03,.6],[0,hy-.12,1.5],[0,hy-.26,2.45]],[.10,.085,.068,.058],10),C['palo'])
for k in(0,1,2):P('timon',*aro((0,hy-.235+.012*k,2.28-.05*k),.056,.010,12,5,rot(np.pi/2-.15)),C['cabo'])
# ---------- cañones de a cuatro con su cureña
def canon(sg,z):
    x=sg*(media_d(z,.4)-.72);y=float(yc(x,z));R=rot(0,sg*np.pi/2,0)   # boca hacia fuera
    pt=lambda a:A([x,y,z])+R@A(a)
    Rb=R@rot(np.pi/2,0,0);pf=[(.02,-.62),(.05,-.60),(.055,-.55),(.03,-.52),(.11,-.50),(.125,-.44),(.12,-.20),(.13,-.19),(.13,-.15),(.105,-.14),(.095,.18),(.105,.19),(.105,.23),(.085,.24),(.070,.62),(.095,.68),(.095,.72),(.045,.73),(.04,.45)]
    P('cubierta',*torno(pt((0,.50,0)),pf,14,Rb),C['negro']);P('cubierta',*tubo([pt((-.20,.48,-.02)),pt((.20,.48,-.02))],.035,8),C['negro'])
    for sx in(-1,1):
        P('cubierta',*caja(pt((sx*.145,.33,.03)),(.06,.26,.52),R),C['rojo'],.03);P('cubierta',*caja(pt((sx*.145,.26,-.36)),(.06,.14,.34),R),C['rojo'],.03)
        for zz,r in((.18,.10),(-.38,.09)):P('cubierta',*torno(pt((sx*.225,.10,zz)),[(r*.9,-.03),(r,-.022),(r,.022),(r*.9,.03)],14,R@rot(0,0,np.pi/2)),C['oscura'])
    for zz in(.18,-.38):P('cubierta',*caja(pt((0,.115,zz)),(.40,.07,.09),R),C['rojo'])
    P('cubierta',*caja(pt((0,.30,-.40)),(.10,.07,.20),R),C['madera'])
    # braguero
    from scipy.interpolate import CubicSpline
    for s in(-1,1):
        q=A([(0,.50,-.60),(.17,.36,-.62),(.33,.10,-.44),(.40,.06,-.05),(.41,.17,.32),(.40,.40,.54)])*A([s,1,1]);P('cubierta',*tubo([pt(a) for a in CubicSpline(np.arange(6),q)(np.linspace(0,5,19))],.020,5),C['cabo'])
for z,_ in PORT:
    for sg in(1,-1):
        canon(sg,z)
        y0=float(yd(z))
        ya0,ya1=[YK+v*(float(yr(z))-YK) for v in(.80,.93)]   # marco de la porta: por fuera sobresale 3 cm, por dentro 5
        for d in(-.32,.32):
            p=A([[sg*(media(z+d,q)-.04),q,z+d] for q in(ya0-.05,(ya0+ya1)/2,ya1+.05)]);V,F=perfil(p,[(-.045,-.075),(.045,-.075),(.045,.075),(-.045,.075)],X=A([0,0,1.]),Y=A([1.,0,0]));P('casco',V,F,C['rojo'],.02)
        for q in(ya0,ya1):
            p=A([[sg*(media(z+d,q)-.04),q,z+d] for d in(-.35,0,.35)]);V,F=perfil(p,[(-.04,-.08),(.04,-.08),(.04,.08),(-.04,.08)],X=A([0,1.,0]),Y=A([1.,0,0]));P('casco',V,F,C['rojo'],.02)
        P('cubierta',*caja((sg*(media_d(z)-.30),float(yc(2.0,z))+.05,z+.75),(.24,.10,.40)),C['madera'])
        for i in range(3):P('cubierta',*torno((sg*(media_d(z)-.30),float(yc(2.,z))+.16,z+.75+(i-1)*.115),[(.002,-.05),(.035,-.036),(.05,0),(.035,.036),(.002,.05)],10),C['negro'])
# pedreros en la regala
for z in(-6.4,6.0):
    for sg in(1,-1):
        c=A([sg*(media(z,float(yr(z))-.02)-.06),float(yr(z))+.06,z]);P('casco',*torno(c,[(.06,0),(.06,.05),(.03,.07),(.03,.20)],8),C['hierro']);R=rot(0,sg*np.pi/2,0)@rot(np.pi/2-.10,0,0)
        P('casco',*torno(c+A([0,.27,0]),[(.012,-.48),(.018,-.30),(.05,-.28),(.055,-.10),(.045,.12),(.035,.34),(.05,.37),(.05,.40),(.02,.41)],10,R),C['bronce'])
# ---------- detalles: fanal, ancla, cabos adujados, cubos, bitas, escotas
farol('casco',-1.42,float(yr(-8.5))+.16,-8.50,1.6)
for sg in(1,-1):
    c=A([sg*(media(6.9,2.0)+.20),1.75,6.85]);d=nz(A([sg*.10,-1,-.32]))
    if sg>0:
        CA=c.copy();c=A([0.,0,0])
        P('ancla',*tubo([c+A([0,.62,.20]),c-A([0,.55,.18])],[.035,.05],8,(0,0,1)),C['hierro']);k=np.linspace(-1,1,11);P('ancla',*tubo([c+A([0,-.55+.28*q*q,-.18+.46*q]) for q in k],[.02]+[.045]*9+[.02],7,(1,0,0)),C['hierro'])
        P('ancla',*caja(c+A([0,.56,.18]),(.95,.13,.12)),C['oscura']);P('ancla',*aro(c+A([0,.74,.24]),.09,.016,14,5,rot(np.pi/2)),C['hierro'])
        for q in(-1,1):P('ancla',*caja(c+A([0,-.30,-.18+.44*q]),(.20,.20,.03),rot(q*.6,0,0),.006),C['hierro'])
def aduja(x,z,r=.22,n=4):
    for k in range(n):P('cubierta',*aro((x,float(yc(x,z))+.025+.038*k,z),r-.02*(k%2)-.01*k,.024,22,5,rot(.02*k,0,.02)),C['cabo'],.05)
for a in((-1.85,1.55),(1.75,.35,.20),(-1.15,6.9,.2,3),(1.2,-7.0,.24),(-1.7,-1.3,.19,3)):aduja(*a)
for x,z in((1.55,2.3),(1.28,2.62)):
    y=float(yc(x,z));P('cubierta',*torno((x,y,z),[(.10,0),(.135,.26),(.12,.26),(.09,.03)],12),C['madera']);P('cubierta',*torno((x,y+.07,z),[(.10,-.012),(.118,-.012),(.121,.012),(.10,.012)],12),C['hierro']);k=np.linspace(0,np.pi,9);P('cubierta',*tubo([[x+.125*np.cos(q),y+.25+.14*np.sin(q),z] for q in k],.010,5,(0,0,1)),C['cabo'])
barril('cubierta',-1.55,float(yc(-1.55,2.45)),2.45,.25,.62)
for sg in(1,-1):
    for z in(-7.5,7.1):cornamusa('casco',sg*(media(z,float(yr(z))-.02)-.06),float(yr(z))+.075,z,None,1.75)
    for z in(-1.0,):P('casco',*caja((sg*(media(z,float(yr(z))-.02)-.06),float(yr(z))+.13,z),(.07,.05,.34)),C['oscura']);P('casco',*caja((sg*(media(z,float(yr(z))-.02)-.06),float(yr(z))+.09,z),(.05,.07,.12)),C['oscura'])
P('cubierta',*tubo([[-1.35,float(yr(-7.6))-.14,-7.75],[0,float(yr(-7.6))-.10,-7.75],[1.35,float(yr(-7.6))-.14,-7.75]],.028,7),C['hierro'])

# bomba de achique al pie del palo, bajo cubierta; la palanca es pieza aparte
bx,bz=.62,1.95
P('interior',*torno((bx,YS,bz),[(.15,0),(.15,.05),(.095,.07),(.10,.40),(.095,.86),(.115,.88),(.115,.93),(.085,.94)],14),C['madera'],.03)
for y in(.12,.40,.74):P('interior',*torno((bx,YS+y,bz),[(.092,-.02),(.108,-.018),(.108,.018),(.092,.02)],14),C['hierro'])
P('interior',*tubo([[bx+.06,YS+.70,bz],[bx+.22,YS+.69,bz],[bx+.33,YS+.60,bz]],[.045,.042,.040],9),C['hierro'])
P('interior',*tubo([[bx,YS+.88,bz+.0],[bx,YS+1.12,bz+.0]],.016,7,(0,0,1)),C['hierro'])
for sx in(-.055,.055):P('interior',*caja((bx+sx,YS+1.02,bz-.17),(.025,.30,.07)),C['hierro'])
P('interior',*caja((bx,YS+.88,bz-.13),(.15,.05,.16)),C['hierro'])
P('palanca',*tubo([[0,.0,.20],[0,.012,0],[0,.02,-.40],[0,.0,-.74]],[.020,.028,.026,.022],9),C['regala']);P('palanca',*tubo([[-.19,0,-.72],[0,0,-.72],[.19,0,-.72]],[.018,.021,.018],8),C['oscura'])
from salida import guarda
if __name__=='__main__':
    GIRAN=('molinete','ancla','palanca','mayor','pico','vmayor','trinquetilla','foque','gallardete','timon');guarda(T,'cuter.glb',sueltos=('molinete','ancla','palanca','vmayor','trinquetilla','foque','gallardete'),no_tapa=GIRAN,ORI=dict(mayor=O,pico=O,vmayor=O,trinquetilla=tr[0],foque=fq[0],gallardete=A([0,16.0,ZM+.20]),timon=A([0,0,zt]),molinete=A([0,ymz,5.25]),ancla=CA,palanca=A([bx,YS+1.12,bz-.17])))
    # medidas para el juego: media manga por (z, y), cubierta y sollado
    nz_,ny_=96,28;z=np.linspace(-9,9.2,nz_);y=np.linspace(-1.6,3.4,ny_)
    M=[[round(media(a,b),3) if b<=float(yr(a)) else round(media(a,float(yr(a))),3) for a in z] for b in y]
    AM=[[round(float(media(z,float(yr(z))-.02)-.06),3),round(float(yr(z))+.075,3),z] for z in(-7.5,7.1)]
    json.dump(dict(amarras=AM,ancla=[round(float(q),3) for q in CA],molinete=[0,round(ymz,3),5.25],palanca=[bx,round(YS+1.12,3),bz-.17],eslora=17.2,z0=-9,z1=9.2,nz=nz_,y0=-1.6,y1=3.4,ny=ny_,manga=M,cubierta=[[round(float(yd(a)),3),round(max(media_d(a)-.42,0),3)] for a in z],sollado=[round(max(media(a,.25)-.45 if media(a,-.45)-.30>.3 else 0,0),3) for a in z],piso=round(YS,3),estrecho=[round(max(piso(a)-.08,0),3) for a in z]),open('cuter.json','w'))
