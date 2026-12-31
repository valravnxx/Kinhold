"""Materiales del barco, segunda generación (31 dic): 12 capas de 2048 px, todo generado aquí, nada de terceros.
python3 texturas_barco.py → tex/obra_c (color) obra_n (relieve xy y rugosidad) obra_m (pintura, hueco), en 2048 «_u», 1024 «» y 512 «_m».
La madera se dibuja como lo que es: anillos del árbol cortados por la sierra, con nudos que apartan la veta, poros, fendas y lo que le hace el uso.
En la madera y la pintura la baldosa mide .75 m de ancho y 1.5 m de largo (la veta corre en v). Color: multiplica al del vértice (.5 = neutro) donde «pintura» vale 1."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import tex_base as X_;from tex_base import S,hx,mz
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
N=int(sys.argv[1]) if len(sys.argv)>1 else 2048;X_.N=N;ES=N/1024
esp=X_.esp;A=lambda *q:np.array(q,float)
gf=lambda x,s:gaussian_filter(x,s*ES,mode='wrap')
def mueve(x,dx,dy):return X_.mueve(x,dx*N,dy*N)
celdas=X_.celdas
YY,XX=np.mgrid[0:N,0:N]/N;UNO=np.ones((N,N,3));OUT={}
def dif(d):return (d+.5)%1-.5
def guarda(n,c,a,ru,fz,ti,p=None,hu=1.,ct=1.):
    """a: altura en milímetros más o menos; fz: fuerza; ti: cuánto del matiz propio se conserva"""
    gx=(np.roll(a,-1,1)-np.roll(a,1,1))*fz*ES;gy=(np.roll(a,-1,0)-np.roll(a,1,0))*fz*ES;v=np.stack([-gx,gy,np.ones_like(gx)],-1);v/=np.linalg.norm(v,axis=-1,keepdims=True)
    q=a-gf(a,5);h=np.clip(1+q/(a.std()*1.6+1e-6)*hu,.12,1);c=np.clip(c,0,1);L=c**2.2;p=np.ones((N,N)) if p is None else p
    if p.sum()>1:
        m=(L*p[...,None]).sum((0,1))/p.sum();r=np.maximum(L/np.maximum(m,1e-4),1e-4)**ct;r=r/((r*p[...,None]).sum((0,1))/p.sum());l=(r@A(.3,.59,.11))[...,None];r=l*(1+(r/np.maximum(l,1e-4)-1)*ti);T=np.where(p[...,None]>.5,np.clip(r*.5,0,1),L)
    else:T=L
    OUT[n]=(T,v[...,:2]*.5+.5,np.clip(ru,.05,1),p,h);print(n,'contraste %.2f'%(T.mean(-1).std()/T.mean()),flush=True)
# ---------------- la madera
def veta(sem,an=17,onda=.055,nudos=6,Rn=(.012,.034),por=1.):
    """devuelve los campos de una tabla: anillo (0 temprana, 1 tardía), cada anillo con su suerte, nudo, borde de nudo, fibra, poro, fenda"""
    r=np.random.default_rng(sem);w=esp(sem,4.2,ax=1.,ay=2.6)*onda+esp(sem+1,3.4,ax=1.6,ay=6)*.005;des=np.zeros((N,N));nd=np.zeros((N,N));bo=np.zeros((N,N));dn=np.full((N,N),9.);an_=np.zeros((N,N))
    P=[]
    while len(P)<nudos:
        q=r.uniform(0,1,2)
        if all(np.hypot(*(dif(q-o)*A(1,1.6)))>.24 for o in P):P.append(q)
    for x,y in P:
        R=r.uniform(*Rn);dx=dif(XX-x);dy=dif(YY-y)*2/r.uniform(1.2,1.9);te=r.uniform(-.35,.35);dx=dx+dy*te;d=np.hypot(dx,dy)*(1+.10*np.sin(3*np.arctan2(dy,dx)+r.uniform(0,6)))/R
        des+=dx/(np.abs(dx)+R*.35)*R*1.15*np.exp(-((dx/R/2.6)**2+(dy/R/5.2)**2));m=d<dn;an_=np.where(m,np.arctan2(dy,dx),an_);dn=np.where(m,d,dn)
    nd=1-S(dn,.80,1.02);bo=np.exp(-((dn-.98)/.13)**2);f=(XX+w-des)*an
    f+=esp(sem+2,2.2,ax=1.,ay=16)*.05;i=np.floor(f).astype(int);u=f-i;su=r.random(4096);k=su[i%an];ga=.35+.4*su[(i%an)+500]           # ancho de la madera tardía de cada año
    tar=S(u,1-ga-.25,.93)*(1-S(u,.965,1.));fn=dn*5.5+esp(sem+3,2.2)*.25;un=fn%1;tar=np.where(nd>.5,S(un,.2,.95)*(1-S(un,.95,1))*.8,tar)
    fib=gf(esp(sem+4,.9,ax=.22,ay=26),.45);fib/=fib.std();hil=esp(sem+5,1.7,ax=.5,ay=30)
    # poros: rayitas hundidas, sobre todo en la madera temprana
    po=gf(esp(sem+6,.35,ax=.55,ay=13),.55);po/=po.std();poro=S(po,1.15,2.1)*(1-.65*tar)*(1-nd)*por
    # fendas: siguen la veta, se afilan en las puntas
    fe=esp(sem+7,2.3,ax=1.1,ay=17);fe=mueve(fe,w*.6-des*.8,0);ma=S(esp(sem+8,2.4,ax=1.3,ay=2.6),.35,1.4);fen=(1-S(np.abs(fe),.010*ma,.075*ma+1e-4))*ma**.5
    ra=np.zeros((N,N))
    rad=nd*(1-S(np.abs(np.sin(an_*1.5+esp(sem+9,2.4)*.35)),0,.10))*S(dn,.0,.25)*(1-S(dn,.55,.95));fen=np.maximum(fen,rad*.9)
    return dict(tar=tar,k=k,nd=nd,bo=bo,fib=fib,hil=hil,poro=poro,fen=np.clip(fen,0,1),w=w,dn=dn)
def color_madera(q,sem,tem,tar,osc,gris,ng=.6,nm=.55):
    c=UNO*tem;c=mz(c,UNO*tar,q['tar']*(.55+.45*q['k']));c=c*(1+.17*(q['k']-.5)+.055*q['fib']+.075*q['hil'])[...,None]
    c=mz(c,c*A(1.10,.98,.84),S(esp(sem+20,2.9,ax=.9,ay=2.2),-.2,1.8)*.6);c=mz(c,c*A(.80,.74,.70),S(esp(sem+21,2.6,ax=1.,ay=2.4),.2,2.1)*nm)
    c=mz(c,osc*1.7*(1+.10*q['fib'][...,None]),q['nd']*.62);c=mz(c,osc,np.clip(q['bo']*.72+q['nd']*q['tar']*.4,0,1));c=mz(c,osc*.9,q['poro']*.62)
    gr=S(esp(sem+22,2.5,ax=1.1,ay=2.6)+.35*q['hil'],-.1,1.7)*ng;c=mz(c,UNO*gris*(.80+.32*(1-q['tar'])+.06*q['fib'])[...,None],gr);return mz(c,UNO*osc*.28,q['fen'])
def roble():
    """roble serrado y azuelado: anillos anchos, tanino, golpe de azuela"""
    q=veta(40,an=15,onda=.075);c=color_madera(q,40,hx('#9c6c3f'),hx('#5f3a20'),hx('#2c1a10'),hx('#8b7a64'),.42)
    d,_,i=celdas(71,7,11,.7);az=-S(d,.05,.62);sie=gf(np.sin(YY*2*np.pi*150+esp(72,3.)*1.3),1)*S(esp(73,2.8,ax=1,ay=2),.2,1.3)
    a=.55*q['tar']+.16*q['fib']+.22*q['hil']-1.3*q['poro']-5.5*q['fen']-.7*q['bo']+.5*q['nd']+az*.9+sie*.14;c*=(1+.022*sie-.10*S(d,.45,.75))[...,None]
    guarda('roble',c,a,.66+.14*(1-q['tar'])+.16*q['poro']-.10*q['nd'],.40,.50,ct=.84)
def cubierta():
    """pino de cubierta fregado con arena: la veta dura queda en alto, la blanda se come; gris de sal, pisadas y gotas de alquitrán"""
    q=veta(60,an=26,onda=.045,nudos=7,Rn=(.009,.024),por=.28);c=color_madera(q,60,hx('#c6a878'),hx('#8d6238'),hx('#46301c'),hx('#b0a892'),.72,.4)
    pi=S(esp(81,2.3,ax=1.,ay=1.6),.5,2.);c=mz(c,c*A(.70,.64,.58),pi*.55);d,_,i=celdas(82,26,40,.95);r=np.random.default_rng(83).random(4000);go=(1-S(d+.10*esp(88,1.8),.05,.07+3.2*np.clip(r[i]-.965,0,1)*4))*(r[i]>.965);c=mz(c,UNO*hx('#2b221b'),go*.85)
    ray=gf(esp(84,.8,ax=3.2,ay=.55),.5);ray=mueve(ray,0,esp(85,3.)*.02);rs=S(ray/ray.std(),2.3,3.1)*S(esp(86,2.4),.2,1.4);c=mz(c,c*1.28+.03,rs*.7)
    a=.95*q['tar']+.20*q['fib']+.34*q['hil']-1.*q['poro']-5.*q['fen']+1.0*q['nd']-.5*q['bo']-rs*.8+go*1.6+esp(87,2.9,ax=1,ay=2)*.35;guarda('cubierta',c,a,.80+.10*(1-q['tar'])-.22*go-.05*pi,.44,.75,ct=.92)
def pintada():
    """tabla pintada muchas veces: brochazos, capas saltadas con su canto, cuarteado, escurridos y la madera gris debajo"""
    q=veta(100,an=15,onda=.06,nudos=4);w=color_madera(q,100,hx('#96754e'),hx('#5e4027'),hx('#2c1d13'),hx('#a89a84'),.8)
    bro=gf(esp(302,1.5,ax=1.,ay=30),.8);bro/=bro.std();b2=esp(303,2.,ax=1.6,ay=22);d1,d2,_=celdas(304,34,30,.9);cu=mueve(d2-d1,esp(305,2.4)*.010,esp(306,2.4)*.010);cua=(1-S(cu,.0,.055))*S(esp(307,2.7),.1,1.3)
    f=esp(308,1.95,ax=.9,ay=4.2)*.70+q['fib']*.09+q['hil']*.26+q['tar']*.32+cua*.35;f=f+esp(314,2.7,ax=1,ay=1.6)*.42;k=1-S(f,1.36,1.46);sa=S(f,1.10,1.36)*k                       # sa: el canto levantado de la pintura
    v=1-S(f,1.12,1.18);p=UNO*.60;p=p*(1+.060*bro+.050*b2-.06*q['tar'])[...,None];cap=S(esp(309,2.5,ax=1,ay=2.6),-.3,1.7);p=mz(p,p*A(.74,.78,.82),cap*.62);p=mz(p,p*.62+.33,S(esp(310,2.6,ax=1.,ay=2.),.7,2.1)*.55)
    sup=S(esp(311,2.3,ax=.7,ay=3.4)+.2*bro,1.00,1.10)*k;p=mz(p,p*A(1.16,1.10,1.0),sup*.75)                                                                 # repintes
    esc=S(gf(esp(312,2.,ax=.30,ay=16),.8),1.25,2.4);p=mz(p,p*A(.62,.58,.54),esc*.62);sal=S(gf(esp(313,1.8,ax=.35,ay=12),.8),1.5,2.6);p=mz(p,p*.55+.42,sal*.5);p*=(1-.42*cua-.30*sa*(1-S(sa,.7,1.)))[...,None];p=mz(p,p*1.25+.03,sa*.25)
    c=mz(w,p,k);a=np.where(k>.5,1.,0.);a=gf(a,.5)*2.6+sa*.9+.30*bro*k+.30*b2*k+sup*.55+(1-k)*(.5*q['tar']+.2*q['fib']-1.*q['poro'])-3.4*q['fen']*(1-.45*k)-cua*1.1+.45*q['tar']+.2*q['hil']
    c=mz(c,UNO*A(.10,.075,.06),q['fen']*(1-.35*k)*.9);guarda('pintada',c,a,np.clip(.44+.07*bro*.4+.38*(1-k)+.18*S(esp(310,2.6,ax=1.,ay=2.),.7,2.1)+.12*cap,0,1),.40,.8,p=(k>.5)*1.)
# ---------------- lo demás
def hoyos(sem,n,pr,mx=.20):
    """picaduras y poros: pocos, de tamaños distintos y nunca redondos del todo"""
    d,_,i=celdas(sem,n,jit=1.);r=np.random.default_rng(sem).random((2,n*n+9));t=mx*(.12+.88*r[0][i]**3);d=d*(1+.30*esp(sem+700,1.6));return (1-S(d,t*.45,t))*(r[1][i]<pr)
def brea():
    b=gf(esp(321,1.6,ax=1.1,ay=7),1.);b/=b.std();b2=esp(322,2.5,ax=1,ay=2.);d,_,i=celdas(323,30,44);r=np.random.default_rng(3).random(4000);go=(1-S(d,.10,.20+.2*r[i]))*(r[i]>.70);ch=gf(esp(327,1.7,ax=.45,ay=9),1.2);ch=S(ch/ch.std(),1.,1.5);d1,d2,_=celdas(328,16,20,.9);cr=(1-S(mueve(d2-d1,esp(329,2.4)*.015,esp(330,2.4)*.015),0,.03))*S(esp(331,2.6),.4,1.4)
    a=b*.55+b2*.7+go*2.4+ch*1.8-cr*2.5;c=UNO*.55;c*=(1+.16*b+.12*b2)[...,None];c=mz(c,c*A(1.55,1.36,1.12),S(esp(325,2.4,ax=1,ay=2),.6,2.)*.6);c=mz(c,c*.62,ch*.6);c=mz(c,UNO*hx('#7a8462'),S(esp(326,2.3),1.1,2.2)*.45);c=mz(c,UNO*hx('#c9c2b0'),S(esp(332,1.9,ax=.6,ay=5),1.7,2.8)*.5);c*=(1-.5*cr)[...,None]
    guarda('brea',c,a,np.clip(.40+.10*b2-.10*ch-.06*go+.26*S(esp(325,2.4,ax=1,ay=2),.4,1.8),.16,.92),.42,.9)
def hierro():
    """hierro de fragua: martillazos, cascarilla y óxido en los poros"""
    d,_,i=celdas(162,15,jit=.85);d3,_,i3=celdas(163,9,jit=.9);r=np.random.default_rng(3).random(9999);mar=-(1-S(d,.05,.62))*(.5+r[i])-(1-S(d3,.05,.6))*(.4+r[i3]);pi=gf(esp(164,1.0),.7);pi/=pi.std();pic=S(pi,1.3,2.4);ox=S(esp(165,2.2)+.35*pi,.55,1.9);cas=S(esp(166,1.9),.9,1.05)
    a=mar*1.6+esp(167,2.2)*.35-pic*1.0-cas*.35+ox*pi*.25;c=UNO*.42;c*=(1+.10*esp(168,1.6)+.16*np.clip(mar+1,-1,1))[...,None];c=mz(c,UNO*A(.60,.58,.56),S(-mar,.2,.05)*.28);c=mz(c,c*.62,cas*.5);c=mz(c,UNO*(A(.56,.34,.20))*(1+.16*pi)[...,None],ox*.72);c=mz(c,UNO*A(.72,.42,.20),S(esp(169,1.8),1.5,2.4)*ox*.7);c*=(1-.35*pic)[...,None]
    guarda('hierro',c,a,np.clip(.40+.42*ox+.10*pic-.05*S(-mar,.2,.0),0,1),.34,.9)
def bronce():
    ra=gf(esp(343,.9,ax=.25,ay=30),.45);ra/=ra.std();p=hoyos(344,44,.30)*S(esp(352,2.4),-.2,1.);ox=S(esp(346,2.3),-.1,1.6);ve=S(esp(347,2.1)+.25*esp(348,1.2),1.0,1.7);hu=S(esp(349,2.5),.4,1.6);c=UNO*.62;c*=(1+.06*ra+.05*esp(345,1.4))[...,None];c=mz(c,c*A(.62,.52,.42),ox*.8);c=mz(c,c*A(1.2,1.12,.95),hu*(1-ox)*.6);c=mz(c,UNO*A(.33,.50,.42),ve*.62);c=mz(c,c*.45,p*.8)
    guarda('bronce',c,esp(341,2.5)*.5+ra*.16-p*1.6+ve*.5,np.clip(.22+.36*ox+.05*ra+.35*ve,.1,1),.30,.9)
def cabo():
    """tres cordones a derechas, cada uno con sus filásticas y su pelusa"""
    X,Y=XX,YY;f=(X*3+Y*3)%1;s=np.abs(f-.5)*2;al=np.sqrt(np.clip(1-s**2.1,0,1));h=(X*3*7-Y*3*5+.12*np.sin(2*np.pi*X*3));hi=np.abs((h%1)-.5)*2;hil=np.sqrt(np.clip(1-hi**2.4,0,1));r=np.random.default_rng(6).random(999);kk=r[(np.floor(h).astype(int)%105)];fi=esp(361,.9);pel=gf(esp(362,.7,ax=2.2,ay=.7),.5);pel=S(pel/pel.std(),1.7,2.7)
    a=al*4.2+hil*1.0*al+fi*.12+pel*.5;c=UNO*A(.66,.60,.50);c*=(.74+.30*hil*al+.22*(kk-.5)+.05*fi)[...,None];c=mz(c,A(.24,.18,.12)*UNO,S(al,.66,.0)*.92);c=mz(c,c*1.30+.03,pel*.6);c=mz(c,c*A(.66,.60,.54),S(esp(363,2.2),.1,1.7)*.7);guarda('cabo',c,a,np.full((N,N),.92),.46,.8)
def tela(sem,n,az=1.):
    w=esp(sem,3.)*.5;w2=esp(sem+1,3.)*.5;X,Y=XX*n+w*.12,YY*n+w2*.12;i=np.floor(X).astype(int)%n;j=np.floor(Y).astype(int)%n;r=np.random.default_rng(sem).random((2,n));u=np.sin(np.pi*(X%1));v=np.sin(np.pi*(Y%1));enc=(i+j)%2==0;alt=np.where(enc,u*(.55+.45*v),v*(.55+.45*u));to=np.where(enc,r[0][i],r[1][j]);return alt,to
def lona():
    """lona de lino: trama de verdad con hilos gordos y finos y arrugas menudas. Las manchas grandes las pone el juego, que si no se repiten a cada metro"""
    t,k=tela(371,220);ar=esp(382,2.2,ax=1,ay=1.8,lo=5);m=esp(383,1.7,lo=6);a=t*1.4+ar*.9+k*.35;c=UNO*A(.70,.66,.58);c*=(.84+.20*t+.16*(k-.5)+.035*m)[...,None];c=mz(c,c*A(.84,.76,.63),S(m,.6,2.6)*.35);c=mz(c,c*1.14,S(esp(384,1.8,lo=6),.6,2.4)*.4);c=mz(c,c*.6,hoyos(387,40,.05,.22)*.6);guarda('lona',c,a,np.full((N,N),.94),.30,.9,hu=.8)
def lana():
    t,k=tela(461,104);f=esp(462,.9);pel=gf(esp(463,.7,ax=1.8,ay=.8),.6);pel=S(pel/pel.std(),1.5,2.6);a=t*2.+f*.45+pel*.7;c=UNO*.62;c*=(.76+.30*t+.24*(k-.5)+.07*f)[...,None];c=mz(c,c*1.3,pel*.5);c=mz(c,c*A(.72,.70,.70),S(esp(464,2.4),.0,1.9)*.6);guarda('lana',c,a,np.full((N,N),.97),.34,.9)
def ladrillo():
    nf=10;nc=5;f=np.floor(YY*nf);x=XX*nc+(f%2)*.5+esp(400,2.6)*.012;c0=np.floor(x).astype(int)%nc;u=x%1;v=(YY*nf+esp(406,2.6)*.02)%1;w=esp(401,1.7)*.018;d=np.minimum(np.minimum(u,1-u)*2.05,np.minimum(v,1-v))+w;b=S(d,.055,.12);r=np.random.default_rng(9).random((nf,nc));t=r[f.astype(int)%nf,c0];por=hoyos(407,80,.5,.45);gr=esp(403,1.)
    a=b*3.4+esp(402,1.7)*.6*b+gr*.22-por*1.3*b+(1-b)*esp(408,1.5)*.4;q=UNO*hx('#ad6546');q=mz(q,UNO*hx('#7a4130'),t);q=mz(q,UNO*hx('#c99a72'),S(esp(404,2.2),.3,1.8)*.5);q*=(1+.09*gr)[...,None];q=mz(q,q*.5,por*.7);m=UNO*hx('#a59a88')*(1+.10*esp(408,1.5)[...,None]);c=mz(m,q,b);c=mz(c,UNO*hx('#201b18'),S(esp(405,2.6)-.25*b,.1,1.9)*.82);guarda('ladrillo',c,a,np.full((N,N),.90),.46,1.,p=np.zeros((N,N)))
def liso():
    """barro, loza, cera, cuero, papel: grano fino, roces, manchas"""
    a1=esp(441,2.4);gr=esp(442,1.1);ro=gf(esp(445,.8,ax=.35,ay=9),.5);ro=S(ro/ro.std(),1.9,2.9);p=hoyos(446,60,.16,.30)*S(esp(447,2.3),0,1.2);a=a1*.45+gr*.20-ro*.6-p*1.1;c=UNO*A(.66,.65,.63);c*=(1+.07*a1+.045*gr)[...,None];c=mz(c,c*A(.76,.68,.56),S(esp(443,2.4),.0,1.9)*.65);c=mz(c,c*1.2+.02,S(esp(444,2.2),.8,2.)*.45);c=mz(c,c*1.22,ro*.6);c=mz(c,c*.6,p*.6);guarda('liso',c,a,np.clip(.66+.12*a1*.5+.14*S(esp(443,2.4),0,1.9)+.1*ro,.3,.95),.26,.9)
def cobre():
    d,_,i=celdas(421,20,jit=.5);r=np.random.default_rng(7).random(9999);ma=1-S(d,.05,.60);ox=S(esp(423,2.3),-.1,1.7);ve=S(esp(424,2.)+.2*esp(425,1.2),1.1,1.8);c=UNO*.62;c*=(1+.10*(r[i]-.5)+.05*esp(426,1.3))[...,None];c=mz(c,c*A(.52,.40,.36),ox*.78);c=mz(c,c*A(1.22,1.10,.98),ma*(1-ox)*.45);c=mz(c,UNO*A(.36,.56,.50),ve*.62);guarda('cobre',c,-ma*1.5+esp(422,2.2)*.35+ve*.4,np.clip(.20+.36*ox+.35*ve,0,1),.36,.9)
CAPAS=['roble','cubierta','pintada','brea','hierro','bronce','cabo','lona','lana','ladrillo','liso','cobre']
CO=dict(roble='#7a5232',cubierta='#bd9668',pintada='#2c4a3c',brea='#2a241f',hierro='#3a3b40',bronce='#b0853c',cabo='#bfa370',lona='#d9ccb0',lana='#8c3026',ladrillo='#ffffff',liso='#d8d2c2',cobre='#96654a')
def muestra(n):
    """la capa con su color de barco y una luz rasante"""
    T,v,ru,p,h=OUT[n];k=hx(CO[n])**2.2;c=np.where(p[...,None]>.5,T*2*k,T);n2=v*2-1;nz=np.sqrt(np.clip(1-(n2**2).sum(-1),0,1));l=np.clip(n2[...,0]*-.55+n2[...,1]*.45+nz*.70,0,1)*1.15+.22;c=np.clip(c*(l*(.45+.55*h))[...,None],0,1)**(1/2.2);im=Image.fromarray((c*255).astype('u1'));im=im.resize((N,N*2)) if n in CAPAS[:4] else im;im.crop((0,0,N,N)).resize((1024,1024),3).save(f'/tmp/tx_{n}.jpg',quality=92)
if __name__=='__main__':
    solo=sys.argv[2].split(',') if len(sys.argv)>2 else CAPAS;TA=((2048,'_u'),(1024,''),(512,'_m'));os.makedirs('/tmp/capas',exist_ok=True)
    for n in ([] if solo==['junta'] else solo):
        globals()[n]();muestra(n);T,v,ru,p,h=OUT.pop(n)
        if N!=2048:continue
        for t,e in TA:
            f=N//t;z=lambda a:a if f==1 else a.reshape(t,f,t,f,-1).mean((1,3));b=lambda a:(np.clip(a,0,1)*255+.5).astype('u1');np.savez(f'/tmp/capas/{n}{e}.npz',c=b(np.sqrt(z(T))),n=b(z(np.dstack([v,ru]))),m=b(z(np.dstack([p,h,p*0]))))
        del T,v,ru,p,h
    if N==2048 and (solo is CAPAS or solo==['junta']):
        for t,e in TA:
            for k,q in(('c',82),('n',80),('m',66)):Image.fromarray(np.concatenate([np.load(f'/tmp/capas/{n}{e}.npz')[k] for n in CAPAS])).save(f'tex/obra_{k}{e}.webp',quality=q,method=4) if t<2048 else [Image.fromarray(np.concatenate([np.load(f'/tmp/capas/{n}{e}.npz')[k] for n in CAPAS[a:a+4]])).save(f'tex/obra_{k}{e}{a//4}.webp',quality=q-4,method=4) for a in(0,4,8)]
