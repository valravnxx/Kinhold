"""Los puertos de la prueba: muelle de tablas, malecón, plaza, casas encaladas, lonja, torre, palmeras y el terreno de alrededor.
Coordenadas propias: el origen es el arranque del muelle en la orilla, +z mar adentro, x a babor de quien sale. python3 puerto.py A|D"""
import sys;sys.path.insert(0,'../cuter')
import cuter as K,json
from piezas import *
from salida import guarda,sombra
from scipy.ndimage import map_coordinates,spline_filter
QUE=sys.argv[1];PT=dict(A=dict(i=239.6,j=234.2,rumbo=np.pi/2,sem=11),D=dict(i=510,j=326.6,rumbo=np.pi,sem=29))[QUE]
H=np.fromfile('/home/claude/k2islas/H1728.f32','<f4').reshape(1300,1300);H=spline_filter(H,3,mode='nearest');OX,OZ=(PT['i']+.5)*20-13000,(PT['j']+.5)*20-13000;cr,sr=np.cos(PT['rumbo']),np.sin(PT['rumbo'])
T=Taller();T.r=np.random.default_rng(PT['sem']);P=T.pon;K.P=P;K.T=T;r=T.r;C=K.C
D=dict(cal='#ece1cb',cal2='#e6d3b0',cal3='#dfc3a0',zoc='#5f86a6',zoc2='#b07a4d',teja='#b4552f',teja2='#a34a2b',piedra='#ab9c84',piedra2='#8f8370',tabla='#a9805a',pilote='#7a5a3f',verde='#3f6a57',azul='#3c6283',rojo='#8f3b2c',hueco='#2a2320',tronco='#8d7354',hoja='#5d8a3a',hoja2='#7aa044',hoja3='#49742f',loza='#b7a68b')
MATERIA.update({D[k]:TIPO[t] for k,t in dict(cal='cal',cal2='cal',cal3='cal',zoc='cal',zoc2='cal',teja='teja',teja2='teja',piedra='piedra',piedra2='piedra',tabla='madera',pilote='madera',verde='pintada',azul='pintada',rojo='pintada',hueco='liso',tronco='madera',hoja='hoja',hoja2='hoja',hoja3='hoja',loza='piedra').items()})
CHOQUES=[];CIRC=[]
YM=1.62;YP=1.60      # tablas del muelle; plaza
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
rn=np.random.default_rng(7);NG=rn.random((64,64))
def ruido(x,z,e):x=A(x)/e;z=A(z)/e;return map_coordinates(NG,[z%64,x%64],order=1,mode='grid-wrap')
def fb(x,z,e):return ruido(x,z,e)*.5+ruido(x+31,z+7,e/2.1)*.28+ruido(x+5,z+53,e/4.3)*.15+ruido(x+17,z+3,e/9)*.07
def alto(x,z):
    """altura del terreno en coordenadas del puerto"""
    esc=np.ndim(x)==0 and np.ndim(z)==0;x,z=np.broadcast_arrays(np.atleast_1d(A(x,float)),np.atleast_1d(A(z,float)));wx=OX+cr*x+sr*z;wz=OZ-sr*x+cr*z;h=map_coordinates(H,[(wz+13000)/20-.5,(wx+13000)/20-.5],order=3,mode='nearest',prefilter=False)
    h=h+(fb(x,z,70)-.5)*np.clip(h,0,30)*.30+(fb(x,z,22)-.5)*np.clip(h,0,14)*.16
    # la plaza y las calles del pueblo: llano junto al agua y una subida suave detrás
    dx=np.maximum(np.abs(x)-58,0);pl=np.where(z>-36,YP,YP+(-36-z)*.105);w=(1-ss(0,42,dx))*(1-ss(-88,-150,z)*0-ss(88,150,-z));h=h*(1-w)+pl*w
    # delante del malecón, agua honda
    m=ss(-1.6,1.2,z+np.where(np.abs(x)<60,0,-(np.abs(x)-60)*.30));cer=(1-ss(60,150,np.abs(x)));h=h*(1-m*cer)+np.minimum(h,-3.2)*m*cer
    return h[0] if esc else h
# ---------- el terreno
def lineas(c,l,fino,grueso,d):
    o=[0.]
    while o[-1]<l:o.append(o[-1]+np.interp(max(o[-1]-c,0),[0,d],[fino,grueso]))
    return A(o)
xp=lineas(75,560,3.0,20,320);xs=np.r_[-xp[:0:-1],xp];zs=np.r_[-lineas(110,640,3.0,20,360)[:0:-1],0,3,7,13,22,40,70,110,160]
XX,ZZ=np.meshgrid(xs,zs);YY=alto(XX,ZZ);n0=len(zs);m0=len(xs)
e=1.5;gx=(alto(XX+e,ZZ)-alto(XX-e,ZZ))/(2*e);gz=(alto(XX,ZZ+e)-alto(XX,ZZ-e))/(2*e);N=nz(np.stack([-gx,np.ones_like(gx),-gz],-1));pen=np.hypot(gx,gz)
q=fb(XX,ZZ,46);roca=ss(.50,.85,pen+(q-.5)*.5)*ss(3,9,YY);arena=(1-ss(1.15,2.2,YY+(q-.5)*1.6))*(1-roca);pueblo=(np.abs(XX)<62)&(ZZ>-37)&(ZZ<-1);cam=np.exp(-((XX-6*np.sin(ZZ/26))/3.2)**2)*(ZZ<-30)*(ZZ>-190);plaza=np.where(pueblo,1,0)*ss(66,54,np.abs(XX));tierra=np.clip(np.maximum(cam,plaza)+.55*ss(-150,-60,ZZ)*ss(90,50,np.abs(XX))*(q>.48),0,1)
def rg(h):c=A(rgb(h));return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
mz=lambda a,b,k:a*(1-k[...,None])+b*k[...,None]
c=mz(rg('#5e7a35'),rg('#8a9445'),ss(.35,.65,fb(XX,ZZ,60)));c=mz(c,rg('#4a662f'),ss(.52,.72,fb(XX+90,ZZ,31))*.8);c=mz(c,rg('#a99a5c'),ss(.60,.78,fb(XX,ZZ+40,85))*.7);c=mz(c,rg('#a08c70'),roca);c=mz(c,rg('#d9be88'),arena);c=mz(c,rg('#b59a70'),tierra);c=mz(c,rg('#8b7a5c'),ss(.25,-.4,YY))
pesos=np.stack([roca,np.clip(arena+tierra,0,1),plaza],-1)
idx=[];qq=lambda j,i:j*m0+i
for j in range(n0-1):
    for i in range(m0-1):
        if YY[j:j+2,i:i+2].max()<-1.5:continue
        idx+=[(qq(j,i),qq(j+1,i),qq(j+1,i+1)),(qq(j,i),qq(j+1,i+1),qq(j,i+1))]
idx=A(idx)
# ---------- casas
def frente(x,z,ry):return lambda p:A([x,0,z])+rot(0,ry,0)@A(p,float)
def tejado(o,R,w,d,h,vol=.35,paso=.44,col='teja',cuatro=False):
    """dos o cuatro aguas; cada agua, una lámina de tejas curvas en hiladas que se montan"""
    L=np.hypot(d/2+vol,h);nf=max(3,int(L/.52));nc=int((w+2*vol)/paso)
    for sg in(1,-1):
        for lado in((0,) if not cuatro else(0,)):
            fil=[]
            for i in range(nf):fil+=[(i+.02,.050),(i+.98,.004)]
            u=np.linspace(-(w/2+vol),w/2+vol,nc*3+1);on=A([0,1.,.25]*nc+[0]);G=[]
            for t,le in fil:
                k=t/nf;y=h*(1-k)-.02;z=(d/2+vol)*k;rec=0
                if cuatro:rec=max(0.,(1-k))*(d/2)*.95
                uu=np.clip(u,-(w/2+vol)+rec,(w/2+vol)-rec);G.append(np.stack([uu,y+on*.085+le+0*uu,np.full_like(uu,z)],-1))
            G=A(G);G[...,2]*=sg;V,F=lamina(G,nz(A([0,d/2+vol,sg*h])),.028);uv=None;P('casas',A(V)@R.T+o,F,D[col],.05)
            # hastial de la limatesa
    if cuatro:
        for sx in(1,-1):
            nf2=nf;G=[];nc2=max(3,int((d+2*vol)/paso));u=np.linspace(-(d/2+vol),d/2+vol,nc2*3+1);on=A([0,1.,.25]*nc2+[0])
            for i in range(nf2):
                for t,le in((i+.02,.050),(i+.98,.004)):
                    k=t/nf2;uu=np.clip(u,-(d/2+vol)*k,(d/2+vol)*k);G.append(np.stack([np.full_like(uu,sx*((w/2+vol)-(1-k)*(d/2)*.95)),h*(1-k)-.02+on*.085+le,uu],-1))
            V,F=lamina(A(G),nz(A([sx*h,d/2,0])),.028);P('casas',A(V)@R.T+o,F,D[col],.05)
        cum=w/2+vol-(d/2)*.95
    else:cum=w/2+vol
    P('casas',*tubo([o+R@A([x,h+.03,0]) for x in np.linspace(-cum,cum,max(4,int(cum*2/.5)))],.105,7),D[col],.04)
def ventana(o,R,x,y,w=.85,h=1.15,col='verde',reja=False,postigo=True):
    q=lambda p:o+R@A(p,float)
    P('casas',*caja(q((x,y,.0)),(w,h,.05),R,.004),D['hueco'])
    for sx in(-1,1):P('casas',*caja(q((x+sx*(w/2+.045),y,.03)),(.11,h+.2,.13),R),D['cal'] if not reja else D['piedra']);P('casas',*caja(q((x+sx*w*.25,y,.035)),(.035,h,.03),R,.005),D[col])
    P('casas',*caja(q((x,y+h/2+.05,.03)),(w+.24,.12,.15),R),D['piedra']);P('casas',*caja(q((x,y-h/2-.05,.07)),(w+.32,.09,.26),R),D['piedra'])
    for yy in(-.18,.18):P('casas',*caja(q((x,y+yy*h,.035)),(w,.035,.03),R,.005),D[col])
    if reja:
        for k in np.linspace(-.4,.4,5):P('casas',*tubo([q((x+k*w,y-h/2,.13)),q((x+k*w,y+h/2,.13))],.012,5),C['negro'])
        for k in(-.3,.3):P('casas',*tubo([q((x-w/2-.03,y+k*h,.13)),q((x+w/2+.03,y+k*h,.13))],.012,5),C['negro'])
    elif postigo:
        for sx in(-1,1):
            a=sx*r.uniform(.12,.55);R2=R@rot(0,-a,0);b=q((x+sx*(w/2+.09),y,.09))
            P('casas',*caja(b+R2@A([sx*w*.25,0,.0]),(w*.49,h,.045),R2,.008),D[col],.05)
            for yy in np.linspace(-.40,.40,6):P('casas',*caja(b+R2@A([sx*w*.25,yy*h,.028]),(w*.40,h*.10,.022),R2,.006),D[col],.08)
def puerta(o,R,x,w=1.05,h=2.15,col='azul'):
    q=lambda p:o+R@A(p,float)
    for sx in(-1,1):P('casas',*caja(q((x+sx*(w/2+.1),h/2,.03)),(.2,h+.02,.17),R),D['piedra'],.04)
    P('casas',*caja(q((x,h+.12,.03)),(w+.42,.26,.2),R),D['piedra']);P('casas',*caja(q((x,.06,.28)),(w+.5,.14,.6),R),D['piedra'],.03)
    n=5
    for k in range(n):P('casas',*caja(q((x+(k-(n-1)/2)*w/n,h/2+.05,.0)),(w/n-.008,h-.08,.07),R,.008),D[col],.07)
    for yy in(.45,1.15,1.85):P('casas',*caja(q((x,yy,.045)),(w-.06,.13,.04),R,.008),D[col],.05)
    P('casas',*aro(q((x+w*.3,1.12,.085)),.06,.012,12,5,R@rot(np.pi/2,0,0)),C['hierro'])
def balcon(o,R,x,y,w=2.):
    q=lambda p:o+R@A(p,float);P('casas',*caja(q((x,y,.42)),(w,.12,.88),R),C['oscura'])
    for s in(-.4,.4):P('casas',*caja(q((x+s*w,y-.17,.32)),(.12,.22,.66),R),C['oscura'])
    for k in np.linspace(-.48,.48,int(w/.17)):P('casas',*tubo([q((x+k*w,y+.05,.82)),q((x+k*w,y+.95,.82))],.022,6),C['madera'])
    for s in(-1,1):
        for zz in(.2,.45,.65):P('casas',*tubo([q((x+s*.48*w,y+.05,zz)),q((x+s*.48*w,y+.95,zz))],.022,6),C['madera'])
        P('casas',*caja(q((x+s*.48*w,y+.98,.45)),(.08,.07,.82),R),C['oscura'])
    P('casas',*caja(q((x,y+.98,.82)),(w+.04,.07,.09),R),C['oscura'])
    for s in(-.3,.05,.34):   # macetas
        P('casas',*torno(q((x+s*w,y+.06,.6)),[(.07,0),(.11,.2),(.125,.2),(.125,.23),(.10,.23)],10),D['teja'],.05)
        for k in range(9):a=k*2.4;P('casas',*tubo([q((x+s*w,y+.25,.6)),q((x+s*w+.07*np.cos(a),y+.42,.6+.07*np.sin(a))),q((x+s*w+.17*np.cos(a),y+.46+.05*np.sin(k),.6+.17*np.sin(a)))],[.012,.035,.008],5),D['hoja2'] if k%3 else D['rojo'],.1)
def casa(x,z,ry,w,d,pisos,cal='cal',teja='teja',post='verde',zoc='zoc',bal=False,cuatro=False,puer='azul'):
    y=float(min(alto(x+a*w/2,z+b*d/2) for a in(-1,1) for b in(-1,1)));yM=float(alto(*(A([x,z])+(rot(0,ry,0)@A([0,0,d/2]))[[0,2]])));R=rot(0,ry,0);h=2.95*pisos+.25;o=A([x,yM,z]);b=yM-y+.4
    P('casas',*caja(o+A([0,(h-b)/2,0]),(w,h+b,d),R,.035),D[cal],.02)
    P('casas',*caja(o+A([0,.35-b/2,0]),(w+.05,.9+b,d+.05),R,.02),D[zoc],.03)
    for sx in(-1,1):
        for sz in(-1,1):P('casas',*caja(o+R@A([sx*(w/2-.12),h/2,sz*(d/2-.12)]),(.34,h,.34),R,.02),D['piedra'] if cal!='cal3' else D['cal'],.04)
    P('casas',*caja(o+A([0,h+.02,0]),(w+.34,.16,d+.34),R,.03),D['cal'])
    ht=d*.27;top=o+A([0,h+.08,0])
    if not cuatro:
        for sx in(-1,1):V=A([[sx*(w/2-.02)+e_,yy,zz] for e_ in(-.12,.12) for yy,zz in((0,-d/2),(0,d/2),(ht,0))]);P('casas',V@R.T+top,[(0,1,2),(3,5,4),(0,3,4),(0,4,1),(1,4,5),(1,5,2),(2,5,3),(2,3,0)],D[cal])
    tejado(top,R,w,d,ht,col=teja,cuatro=cuatro)
    f=o+R@A([0,0,d/2]);nv=max(2,int(w/2.4));xx=(np.arange(nv)-(nv-1)/2)*w/nv;pu=r.integers(nv)
    for p in range(pisos):
        for k,x_ in enumerate(xx):
            if p==0 and k==pu:puerta(f,R,x_,col=puer)
            elif p==1 and bal and k==pu:puerta(f+A([0,2.95,0]),R,x_,.95,2.1,post);balcon(f,R,x_,2.95)
            else:ventana(f,R,x_,1.55+2.95*p,col=post,reja=p==0 and r.random()<.5)
    for lado in(-1,1):
        Rl=R@rot(0,lado*np.pi/2,0);g=o+R@A([lado*w/2,0,0])
        for p in range(pisos):
            for zz in((-.24,.26) if d>6 else(0,)):
                if r.random()<.75:ventana(g,Rl,zz*d,1.6+2.95*p,.75,1.05,post,postigo=r.random()<.7)
    # chimenea
    c0=top+R@A([r.uniform(-.3,.3)*w,ht*.55,-d*.16]);P('casas',*caja(c0+A([0,.55,0]),(.6,1.5,.6),R,.02),D[cal]);P('casas',*caja(c0+A([0,1.33,0]),(.78,.12,.78),R),D['piedra'])
    for s in(-.17,.17):P('casas',*tubo([c0+R@A([s,1.4,-.3]),c0+R@A([s,1.52,0]),c0+R@A([s,1.4,.3])],.12,6),D[teja])
    CHOQUES.append([x,z,ry,w/2+.1,d/2+.1])
def arcada(x,z,ry,n,h=3.5,luz=2.5,fondo=4.2,cal='cal',teja='teja'):
    """soportal de n arcos con su muro de fondo: la lonja"""
    R=rot(0,ry,0);y=float(alto(x,z));o=A([x,y,z]);w=n*(luz+.7)+.7;q=lambda p:o+R@A(p,float);hp=h-luz/2-.35
    for k in range(n+1):
        xx=-w/2+.35+k*(luz+.7);P('casas',*caja(q((xx,hp/2,0)),(.7,hp,.7),R,.03),D[cal],.02);P('casas',*caja(q((xx,.25,0)),(.86,.5,.86),R,.03),D['piedra'],.04);P('casas',*caja(q((xx,hp+.02,0)),(.88,.17,.88),R,.03),D['piedra'],.03)
    for k in range(n):   # arco: dovelas de piedra y la enjuta encalada, en franjas verticales cerradas
        cx=-w/2+.7+luz/2+k*(luz+.7);a=np.linspace(0,np.pi,15);rr=luz/2
        for i in range(14):
            p=[(cx+q_*np.cos(t),hp+.1+q_*np.sin(t)) for t,q_ in((a[i]+.006,rr),(a[i+1]-.006,rr),(a[i+1]-.006,rr+.30),(a[i]+.006,rr+.30))];V=[q((u,v,s)) for s in(-.38,.38) for u,v in p];P('casas',V,[(0,1,2),(0,2,3),(4,6,5),(4,7,6)]+[f for j in range(4) for f in((j,4+j,4+(j+1)%4),(j,4+(j+1)%4,(j+1)%4))],D['piedra'],.05)
            u0,u1=cx+(rr+.27)*np.cos(a[i]),cx+(rr+.27)*np.cos(a[i+1]);v0,v1=hp+.1+(rr+.27)*np.sin(a[i]),hp+.1+(rr+.27)*np.sin(a[i+1]);u0=np.clip(u0,cx-rr-.36,cx+rr+.36);u1=np.clip(u1,cx-rr-.36,cx+rr+.36)
            V=[q((u,v,s)) for s in(-.34,.34) for u,v in((u0,v0),(u1,v1),(u1,h+.6),(u0,h+.6))];P('casas',V,[(0,1,2),(0,2,3),(4,6,5),(4,7,6)]+[f for j in range(4) for f in((j,4+j,4+(j+1)%4),(j,4+(j+1)%4,(j+1)%4))],D[cal],0)
    for k in range(n+1):xx=-w/2+.35+k*(luz+.7);P('casas',*caja(q((xx,(hp+h+.6)/2+.05,0)),(.66,h+.6-hp-.05,.68),R,.01),D[cal],0)
    P('casas',*caja(q((0,(h+.6)/2,-fondo)),(w,h+.6,.35),R,.03),D[cal]);P('casas',*caja(q((0,.45,-fondo+.03)),(w+.02,.9,.36),R,.02),D['zoc'])
    for sx in(-1,1):P('casas',*caja(q((sx*(w/2-.17),(h+.6)/2,-fondo/2-.2)),(.34,h+.6,fondo-.4),R,.03),D[cal]);P('casas',*caja(q((sx*(w/2-.17),.45,-fondo/2-.2)),(.38,.9,fondo-.42),R,.02),D['zoc'])
    P('casas',*caja(q((0,h+.66,-fondo/2)),(w+.4,.16,fondo+1.1),R,.03),D['cal'])
    for k in range(int(w/.6)):P('casas',*caja(q((-w/2+.4+k*.6,h+.5,-fondo/2)),(.13,.17,fondo-.1),R),C['oscura'],.05)
    tejado(o+R@A([0,h+.72,-fondo/2]),R,w,fondo+.7,1.35,col=teja)
    for k in range(1,n,2):K.farol('casas',*q((-w/2+.7+luz/2+k*(luz+.7),h-1.05,-fondo/2)),1.2)
    for k in range(n):puerta(q((0,0,-fondo+.19)),R,-w/2+.7+luz/2+k*(luz+.7),1.5,2.4,'rojo' if k%2 else 'azul') if k%2==0 else ventana(q((0,0,-fondo+.19)),R,-w/2+.7+luz/2+k*(luz+.7),1.7,1.2,1.2,'verde',True)
    CHOQUES.append([*(o+R@A([0,0,-fondo+.3]))[[0,2]],ry,w/2,.5]);
    for k in range(n+1):xx=-w/2+.35+k*(luz+.7);a=q((xx,0,0));CIRC.append([a[0],a[2],.55])
    return q,w
def torre(x,z,ry=0):
    y=float(alto(x,z))-.6;o=A([x,y,z]);R=rot(0,ry,0);q=lambda p:o+R@A(p,float)
    P('casas',*caja(q((0,5.5,0)),(3.6,11,3.6),R,.05),D['cal']);P('casas',*caja(q((0,.8,0)),(3.8,1.8,3.8),R,.04),D['piedra'])
    for yy in(6.4,11.):P('casas',*caja(q((0,yy,0)),(4.05,.28,4.05),R,.08),D['piedra'])
    for sx in(-1,1):
        for sz in(-1,1):
            for yy in np.arange(1.9,10.8,.52):P('casas',*caja(q((sx*1.72,yy,sz*1.72)),(.55 if int(yy*2)%2 else .38,.47,.38 if int(yy*2)%2 else .55),R,.03),D['piedra'],.06)
            P('casas',*caja(q((sx*1.35,12.4,sz*1.35)),(.72,2.7,.72),R,.04),D['cal'])
    for a in range(4):
        R2=R@rot(0,a*np.pi/2,0);t=np.linspace(0,np.pi,11)
        for i in range(10):
            p=[(c_*np.cos(u),13.0+s_*np.sin(u)) for u,c_,s_ in((t[i],1.0,.72),(t[i+1],1.0,.72))];V=[o+R2@A([u,v,s]) for s in(1.02,1.68) for u,v in(*p,(p[1][0],14.02),(p[0][0],14.02))];P('casas',V,[(0,1,2),(0,2,3),(4,6,5),(4,7,6)]+[f for j in range(4) for f in((j,4+j,4+(j+1)%4),(j,4+(j+1)%4,(j+1)%4))],D['cal'],0)
        P('casas',*caja(o+R2@A([0,8.4,1.80]),(.8,1.5,.06),R2),D['hueco']);P('casas',*caja(o+R2@A([0,9.22,1.84]),(1.1,.16,.2),R2),D['piedra']);P('casas',*caja(o+R2@A([0,7.6,1.84]),(1.1,.14,.24),R2),D['piedra'])
    P('casas',*caja(q((0,14.12,0)),(4.1,.26,4.1),R,.08),D['piedra']);P('casas',*torno(q((0,11.7,0)),[(.52,0),(.50,.12),(.36,.5),(.30,.9),(.12,1.05),(.05,1.2)],16),C['bronce']);P('casas',*caja(q((0,13.0,0)),(2.6,.16,.16),R),C['oscura'])
    P('casas',*torno(q((0,14.2,0)),[(1.75,0),(1.72,.25),(1.55,.95),(1.18,1.55),(.62,1.95),(.30,2.08),(.30,2.45),(.36,2.5),(.20,2.72),(.05,3.1)],24),D['teja'],0)
    P('casas',*tubo([q((0,17.2,0)),q((0,18.2,0))],.035,6),C['hierro']);P('casas',*tubo([q((-.3,17.85,0)),q((.3,17.85,0))],.03,6),C['hierro'])
    CHOQUES.append([x,z,ry,2,2])
casas=[]
if QUE=='A':
    qL,wL=arcada(-29,-31,0.,6)
    casa(-6.5,-38,0,8.4,7,2,'cal','teja','verde','zoc',True);casa(5.6,-39,.03,8,7.4,2,'cal2','teja2','azul','zoc2',False,True,'rojo');casa(17.5,-37.6,-.05,9,7,1,'cal','teja','rojo','zoc');casa(29.6,-38.6,-.10,9,8,2,'cal3','teja','verde','zoc',True,False,'azul');casa(43,-36.5,-.22,9.6,7,1,'cal','teja2','azul','zoc2')
    casa(-19,-55,.08,9,7,2,'cal','teja','azul','zoc');casa(-34,-56,.15,8.5,7,1,'cal2','teja','verde','zoc2');casa(1,-60,-.05,8,7,2,'cal','teja2','verde','zoc',False,True);casa(24,-58,-.1,9,7.5,2,'cal','teja','rojo','zoc2');casa(37,-55,-.25,8,7,1,'cal2','teja','verde','zoc')
    torre(12.5,-55);casa(-9,-79,.1,9,7,1,'cal','teja','azul','zoc2');casa(14,-80,0,8,7,1,'cal','teja','verde','zoc');casa(-27,-77,.2,8,6.5,1,'cal','teja2','rojo','zoc')
else:
    casa(-41,-35,.24,9,7,1,'cal','teja','azul','zoc2');casa(-28,-37.6,.12,9,7.5,2,'cal3','teja','verde','zoc',True);casa(-14.5,-38.4,.04,9.4,7,1,'cal','teja2','rojo','zoc');casa(-2.5,-39,0,8,7.4,2,'cal','teja','azul','zoc',True,True)
    qL,wL=arcada(22,-31,-.03,5);casa(43,-35,-.2,8.5,7,2,'cal2','teja','verde','zoc2')
    torre(-20,-56);casa(-33,-57,.2,8.5,7,1,'cal','teja','verde','zoc');casa(-6,-60,0,9,7,2,'cal','teja','rojo','zoc2');casa(12,-58,-.1,8.5,7,1,'cal2','teja2','azul','zoc');casa(28,-56,-.12,9,7,2,'cal','teja','verde','zoc',False,True);casa(2,-80,.05,9,7,1,'cal','teja','azul','zoc')
# ---------- malecón: sillares, coronación y argollas
for h0,h1 in((-1.6,-.72),(-.70,.10),(.12,.86)):
    x=-61.
    while x<61:
        l=r.uniform(1.0,1.9);P('muelle',*caja((x+l/2,(h0+h1)/2,-1.35+r.uniform(-.03,.03)),(l-.03,h1-h0-.02,.9),None,.05),D['piedra'] if r.random()<.6 else D['piedra2'],.10);x+=l
x=-61.
while x<61:l=r.uniform(1.3,2.1);P('muelle',*caja((x+l/2,1.24,-1.45),(l-.02,.74,1.25),None,.06),D['piedra'],.08);x+=l
for x in(-40,-26,-14,14,26,40):P('muelle',*aro((x,.75,-.80),.17,.028,18,6,rot(np.pi/2,0,0)),C['hierro'])
for x in np.arange(-56,57,8):
    if abs(x)<6:continue
    P('muelle',*torno((x,1.55,-1.5),[(.17,0),(.17,.12),(.13,.18),(.13,.42),(.21,.50),(.22,.58),(.14,.66)],14),C['negro'])
    CIRC.append([x,-1.5,.25])
# enlosado de la plaza: losas grandes junto al malecón
for row in range(2):
    x=-60.+r.uniform(0,1);z0=-2.15-row*1.35
    while x<59:l=r.uniform(1.2,2.0);P('muelle',*caja((x+l/2,1.575+r.uniform(-.008,.008),z0-.66),(l-.035,.12,1.31),None,.03),D['loza'],.09);x+=l
# ---------- el muelle de madera
L0,L1,BW=-1.9,70.,2.4
for z in np.arange(L0,L1,.262):
    e=r.uniform(-.05,.05);P('muelle',*caja((r.uniform(-.03,.03),YM-.035+r.uniform(-.006,.006),z+.13),(2*BW+.1+e,.07,.245),rot(0,r.uniform(-.004,.004),0),.013),D['tabla'],.13)
for z in np.arange(L0,L1,.262):   # clavos: dos por tabla en cada viga
    for x in(-1.9,0,1.9):
        for d in(.07,.19):P('muelle',*torno((x+r.uniform(-.02,.02),YM-.002,z+d),[(.017,-.004),(.015,.006),(.004,.010)],5),C['negro'])
for x in(-1.9,0,1.9):P('muelle',*caja((x,YM-.19,(L0+L1)/2),(.20,.24,L1-L0),None,.02),D['pilote'],.03)
for x in(-BW-.02,BW+.02):
    for z0,z1 in((L0,20),(20.02,43.9),(47.0,L1)) if x>0 else((L0,24),(24.02,43.9),(47,L1)):P('borde',*caja((x,YM+.09,(z0+z1)/2),(.20,.18,z1-z0-.02),None,.03),D['pilote'],.05)
PIL=np.arange(1.5,L1,4.6)
for z in PIL:
    P('muelle',*caja((0,YM-.42,z),(2*BW+.7,.24,.24),None,.02),D['pilote'],.05)
    for sx in(-1,1):
        x=sx*(BW+.18);h=.0;P('muelle',*torno((x,-4.,z),[(.17,0),(.17,3.3),(.185,3.9),(.18,4.6),(.165,YM+4-.25),(.15,YM+4-.20)],12),D['pilote'],.08)
        P('muelle',*tubo([[x,.95,z],[-x*.2,-1.0,z]],.085,7),D['pilote'],.06)
NOR=[]
def noray(x,z,cabo=True,h=.98,rr=.20):
    pf=[(rr*1.0,-2.6),(rr*1.03,0),(rr,.2),(rr*.97,.6*h),(rr*1.03,h-.12),(rr*.98,h-.04),(rr*.80,h)];P('muelle',*torno((x,YM,z),pf,14,rot(0,r.uniform(0,3),0)),D['pilote'],.05)
    if cabo:
        for k in range(4):P('muelle',*aro((x,YM+.36+.052*k,z),rr*1.0+.028,.030,22,7,rot(.05*np.sin(k*2),0,.06*np.cos(k*3))),C['cabo'],.05)
    CIRC.append([x,z,rr+.05]);NOR.append([x,YM+.44,z])
for z in(36.,60.2):noray(BW-.18,z)
for z in(36.,60.2):noray(-BW+.18,z)
for x in(-1.6,1.6):noray(x,69.2,False,.8,.17)
# barandilla en el tramo de tierra
for sx in(-1,1):
    zz=np.arange(1.5,29,4.6)[:6 if sx>0 else 6]
    for z in zz:P('muelle',*tubo([[sx*(BW+.02),YM-.1,z],[sx*(BW+.02),YM+1.02,z]],[.075,.065],9),D['pilote'],.05)
    for y in(.52,.96):P('muelle',*tubo([[sx*(BW+.02),YM+y+.02*np.sin(k*3.1),z] for k,z in enumerate(np.linspace(1.3,zz[-1]+.2,14))],.045,7),D['pilote'],.05)
# farolas del muelle
FAR=[]
for x,z in((-2.15,30.6),(2.15,30.6),(-2.15,50.5),(2.15,66.5)):
    P('muelle',*tubo([[x,YM-.05,z],[x,YM+2.65,z]],[.065,.05],8),D['pilote']);P('muelle',*tubo([[x,YM+2.4,z],[x*.88,YM+2.62,z],[x*.72,YM+2.60,z]],.03,7),D['pilote']);K.farol('muelle',x*.74,YM+2.14,z,1.15);FAR.append([x*.74,YM+2.3,z]);CIRC.append([x,z,.12])
# la campana de llamar al barco, con su tejadillo
cx,cz=-1.75,33.4
for s in(-.42,.42):P('muelle',*caja((cx,YM+1.12,cz+s),(.11,2.3,.11)),D['pilote'])
P('muelle',*caja((cx,YM+2.18,cz),(.12,.13,1.15)),D['pilote'])
for s in(-1,1):P('muelle',*caja((cx+s*.20,YM+2.42,cz),(.52,.045,1.45),rot(0,0,-s*.5),.01),D['tabla'],.06)
P('muelle',*torno((cx,YM+1.62,cz),[(.20,0),(.205,.03),(.165,.10),(.125,.24),(.105,.36),(.05,.42),(.04,.50)],18),C['bronce']);P('muelle',*torno((cx,YM+1.55,cz),[(.02,0),(.045,.02),(.045,.07),(.015,.1),(.012,.4)],9),C['negro']);P('muelle',*tubo([[cx,YM+1.56,cz],[cx+.02,YM+1.2,cz],[cx,YM+.95,cz]],.013,6),C['cabo'])
P('muelle',*caja((cx,YM+.55,cz),(.10,.42,.78)),D['tabla']);CIRC.append([cx,cz,.45])
# mercancía por el muelle y la plaza
K.barril('muelle',-1.55,YM,14.0,.33,.86);K.barril('muelle',-1.75,YM,14.85,.33,.86);K.barril('muelle',-1.0,YM,14.6,.30,.80);CIRC.append([-1.5,14.5,.85])
K.cajon('muelle',1.55,YM,21.,(.95,.7,.9),.12);K.cajon('muelle',1.6,YM+.71,21.05,(.7,.5,.66),-.25);K.cajon('muelle',1.5,YM,22.15,(.8,.6,.8),-.1,'forro');CIRC.append([1.55,21.5,.95])
def sacos(g,x,z,y,n):
    for k in range(n):
        s=1.35;m=14;pf=[(.02,0),(.17,.015),(.23,.08),(.24,.17),(.21,.28),(.12,.37),(.05,.40),(.075,.46),(.03,.47)];V,F=torno((0,0,0),pf,m);V=A(V)*s;V[:,0]*=1+.12*np.sin(V[:,1]*9+k);V[:,2]*=.86;a=k*2.4;P(g,V@rot(0,k*1.3,.08).T+A([x+.42*np.cos(a)*(k>0),y+(.42 if k==n-1 and n>3 else 0),z+.42*np.sin(a)*(k>0)*(k<n-1 or n<=3)]),F,C['lona'],.06)
sacos('muelle',1.55,8.6,YM,5);CIRC.append([1.55,8.6,.8]);K.barril('muelle',-1.7,YM,56.,.32,.84);K.cajon('muelle',-1.6,YM,57.1,(.8,.65,.8),.2);CIRC.append([-1.65,56.6,.85])
for x,z in((-20,-9),(12,-7),(27,-12),(-38,-14)):
    for k in range(5):K.barril('muelle',x+.75*(k%3)+r.uniform(-.05,.05),YP+.03,z+.8*(k//3),.34,.90)
    K.cajon('muelle',x-1.2,YP+.03,z+.3,(1.,.75,.95),r.uniform(-.3,.3));K.cajon('muelle',x-1.15,YP+.79,z+.3,(.75,.55,.7),r.uniform(-.4,.4));sacos('muelle',x+.6,z+2.3,YP+.03,5);CIRC.append([x+.3,z+.7,2.])
# puesto con toldo a rayas
def puesto(x,z,ry,c1,c2):
    R=rot(0,ry,0);o=A([x,YP,z]);q=lambda p:o+R@A(p,float)
    for sx in(-1.5,1.5):
        for sz,h in((-1.,2.5),(1.,2.15)):P('muelle',*tubo([q((sx,0,sz)),q((sx,h,sz))],.05,8),D['pilote'])
    n=12
    for k in range(n):
        u0,u1=-1.7+3.4*k/n,-1.7+3.4*(k+1)/n;G=[]
        for t in np.linspace(0,1,7):zz=-1.15+2.5*t;yy=2.55-.42*t-.09*np.sin(np.pi*t);G.append([(u0,yy,zz),((u0+u1)/2,yy-.012,zz),(u1,yy,zz)])
        G.append([(u0,2.0,1.37),((u0+u1)/2,1.86,1.38),(u1,2.0,1.37)]);V,F=lamina(A(G),A([0,1.,.15]),.011);P('muelle',A(V)@R.T+o,F,c1 if k%2 else c2,.02,tipo='lona')
    P('muelle',*caja(q((0,.86,.35)),(3.,.07,1.1),R),D['tabla'],.04)
    for k in range(12):P('muelle',*caja(q((-1.38+.25*k,.43,.86)),(.235,.8,.05),R),D['tabla'],.09)
    for k in range(4):
        cx=-1.05+.7*k;P('muelle',*caja(q((cx,.94,.38)),(.6,.10,.8),R),C['oscura'])
        for i in range(12):
            a=q((cx-.18+.12*(i%4),1.03+.02*(i%3),.12+.2*(i//4)));c_=('#d9862b','#c9b33a','#8f9b3a','#b5402c')[k];P('muelle',*torno(a,[(.015,-.06),(.055,-.04),(.068,0),(.055,.04),(.015,.058)],9),c_,.08,tipo='liso')
    CHOQUES.append([x,z,ry,1.7,1.25])
s_=-1 if QUE=='A' else 1
puesto(s_*-9,-17,0,C['vela'],D['rojo']);puesto(s_*-15,-17.4,.06,C['vela'],D['azul']);puesto(s_*22,-18,-.05,C['vela'],D['zoc'])
# ---------- palmeras: un modelo, muchas veces
TP=Taller();TP.r=np.random.default_rng(4)
def palmera():
    P2=TP.pon;k=np.linspace(0,1,26);p=np.stack([1.5*k**1.8,8.2*k,.35*np.sin(k*3)],1);V,F=tubo(p,[.24-.11*q+.012*(i%2)+.10*max(0,.07-q)/.07 for i,q in enumerate(k)],11);P2('palmera',V,F,D['tronco'])
    c=p[-1]
    for i in range(17):
        a=i*2.39996;el=np.interp(i,[0,16],[1.15,-.35]);L=TP.r.uniform(3.1,3.8);t=np.linspace(0,1,13);dirh=A([np.cos(a),0,np.sin(a)]);rz=np.stack([c+dirh*L*(np.cos(el)*q+.0)*(1-.12*q*q)+A([0,1,0])*(L*np.sin(el)*q-1.75*q**2.1*(1.1-.35*np.sin(el))) for q in t]);P2('palmera',*tubo(rz,[.045*(1-.8*q)+.006 for q in t],5),D['hoja2'])
        X,Y=marco(np.gradient(rz,axis=0))
        for s in(-1,1):
            for q in np.linspace(.10,.985,23):
                j=q*12;i0=min(int(j),11);f=j-i0;b=rz[i0]*(1-f)+rz[i0+1]*f;tn=nz(rz[i0+1]-rz[i0]);la=(.95*np.sin(np.pi*min(q*.80+.17,1))**.7)*TP.r.uniform(.85,1.1);d=nz(X[i0]*s*.86+tn*.52-Y[i0]*.10);w=nz(np.cross(d,Y[i0]))*.045;cae=A([0,-.30*la,0])
                G=[[b-w*.5,b+w*.5],[b+d*la*.45-w+cae*.16,b+d*la*.45+w+cae*.16],[b+d*la*.8-w*.7+cae*.55,b+d*la*.8+w*.7+cae*.55],[b+d*la-w*.12+cae,b+d*la+w*.12+cae]];V,F=lamina(A(G),nz(np.cross(d,w)),.006);P2('palmera',V,F,(D['hoja'],D['hoja2'],D['hoja3'])[int(TP.r.integers(3))],.07)
    for i in range(6):a=i*1.05;P2('palmera',*torno(c+A([.2*np.cos(a),-.22,.2*np.sin(a)]),[(.02,-.13),(.10,-.07),(.125,0),(.10,.08),(.02,.13)],9),'#7d5a34',.1,tipo='madera')
palmera()
# ---------- dónde crece cada cosa
rp=np.random.default_rng(PT['sem']+5);PAL=[];ARB=[];MAT=[];ROC=[]
def libre(x,z,m):
    for a,b,ry,w,d in CHOQUES:
        q=rot(0,-ry,0)@A([x-a,0,z-b])
        if abs(q[0])<w+m and abs(q[2])<d+m:return False
    return True
fijas=[(-47,-12),(-52,-22),(49,-10),(53,-24),(33,-27),(-3,-28.5),(11.5,-28.),(-60,-6),(62,-9),(-66,-20),(70,-24),(-76,-14),(80,-12)] if QUE=='A' else [(-47,-12),(-53,-22),(50,-10),(55,-24),(-34,-26),(4.5,-28.5),(-8,-28),(37,-24),(-61,-7),(64,-9),(-68,-22),(72,-20),(82,-12),(-80,-14)]
for x,z in fijas:PAL.append([x,z])
for _ in range(16000):
    x=rp.uniform(-520,520);z=rp.uniform(-600,-6);y=float(alto(x,z));dd=np.hypot(x,z)
    if y<1.75 or not libre(x,z,2.6) or(abs(x)<56 and z>-34):continue
    pd=float(np.hypot(alto(x+2,z)-alto(x-2,z),alto(x,z+2)-alto(x,z-2)))/4;v=float(fb(A([x]),A([z]),60)[0])
    u=rp.random()
    if y<9 and pd<.3 and u<.35 and len(PAL)<74:PAL.append([x,z])
    elif u<.62 and pd<.75 and v>.43 and(dd<330 or rp.random()<.65):ARB.append([x,z])
    elif u<.86 and pd<.9 and dd<340:MAT.append([x,z])
    elif pd>.35 and dd<400:ROC.append([x,z])
def lista(L,nmax,s0,s1):
    L=sorted(L,key=lambda q:np.hypot(q[0],q[1]+20))[:nmax];return[[round(x,2),round(float(alto(x,z)),2),round(z,2),round(rp.uniform(s0,s1),2),round(rp.uniform(0,6.28),2)] for x,z in L]
VEG=dict(palmera=lista(PAL,74,.75,1.15),arbol=lista(ARB,760,.8,1.35),mata=lista(MAT,520,.7,1.4),roca=lista(ROC,70,.6,2.2));print({k:len(v) for k,v in VEG.items()})
# ---------- escribir
F2=idx;VT_=np.stack([XX,YY,ZZ],-1).reshape(-1,3)
guarda(T,f'puerto_{QUE}.glb',dmax=2.2,no_tapa=('borde',),suelo=(VT_.tolist(),F2.tolist()))
if QUE=='A':guarda(TP,'palmera.glb',dmax=1.4)
import bpy;from mathutils.bvhtree import BVHTree
vs=[];fs=[];b0=0
for p in T.p:
    if p[0]=='casas':vs.append(p[1]);fs.append(p[2]+b0);b0+=len(p[1])
ar=BVHTree.FromPolygons(np.concatenate([*vs,VT_]).tolist(),np.concatenate([*fs,F2+b0]).tolist());cerca=(np.hypot(VT_[:,0],VT_[:,2])<170);ao=np.ones(len(VT_));NN=N.reshape(-1,3);ao[cerca]=sombra(VT_[cerca]+A([0,.05,0]),NN[cerca],ar,5.);ao=np.clip(ao,.25,1)
u,inv=np.unique(F2,return_inverse=True);tri=inv.reshape(-1,3);import struct
cc=c.reshape(-1,3)[u];B=struct.pack('<II',len(u),len(tri))+VT_[u].astype('<f4').tobytes()+np.round(NN[u]*127).astype('i1').tobytes()+np.round(np.sqrt(np.clip(cc,0,1))*255).astype('u1').tobytes()+np.round(np.c_[pesos.reshape(-1,3)[u],ao[u]]*255).clip(0,255).astype('u1').tobytes()
B+=b'\0'*(-len(B)%4)+tri.astype('<u4').tobytes();open(f'terreno_{QUE}.bin','wb').write(B);print('terreno',len(u),len(tri),len(B))
f=lambda a:[[round(float(v),3) for v in q] for q in a]
json.dump(dict(x=OX,z=OZ,rumbo=PT['rumbo'],veg=VEG,cajas=f(CHOQUES),circ=f(CIRC),norays=f(NOR),faroles=f(FAR)),open(f'puerto_{QUE}.json','w'))
