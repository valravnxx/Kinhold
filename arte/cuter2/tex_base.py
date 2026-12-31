"""Materiales del pueblo: color, relieve y rugosidad, repetibles sin costura. Todo generado aquí, nada de terceros. python3 texturas.py [nombre…]"""
import numpy as np,sys
from PIL import Image
from scipy.ndimage import gaussian_filter,map_coordinates,distance_transform_edt as edt
N=1024
def esp(s,b,a0=1.,ax=1.,ay=1.,lo=0):
    """ruido repetible con pendiente b; ax, ay estiran"""
    r=np.random.default_rng(s);f=np.fft.fftfreq(N)*N;X,Y=np.meshgrid(f*ax,f*ay);q=np.hypot(X,Y);q[0,0]=1;A=q**(-b/2);A[q<lo]=0;A[0,0]=0;z=np.fft.ifft2(np.fft.fft2(r.standard_normal((N,N)))*A).real;z-=z.mean();return z/z.std()*a0
S=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float)/255
mz=lambda a,b,k:a*(1-k[...,None])+b*k[...,None]
gf=lambda x,s:gaussian_filter(x,s,mode='wrap')
def mueve(x,dx,dy):Y,X=np.mgrid[0:N,0:N].astype(float);return map_coordinates(x,[(Y+dy)%N,(X+dx)%N],order=1,mode='grid-wrap')
def celdas(s,n,ny=None,jit=.8):
    """puntos en rejilla movida: distancia al primero, al segundo y cuál es"""
    ny=ny or n;r=np.random.default_rng(s);Y,X=np.mgrid[0:N,0:N].astype(float);cx,cy=N/n,N/ny;P=r.uniform(-.5,.5,(ny,n,2))*jit;d1=np.full((N,N),1e9);d2=d1.copy();id_=np.zeros((N,N),int);I,J=(Y//cy).astype(int),(X//cx).astype(int)
    for a in(-1,0,1):
        for b in(-1,0,1):
            i,j=(I+a),(J+b);q=P[i%ny,j%n];d=np.hypot((X-(j+.5+q[...,0])*cx),(Y-(i+.5+q[...,1])*cy)*cx/cy);k=(i%ny)*n+j%n;m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));id_=np.where(m,k,id_);d1=np.minimum(d1,d)
    return d1/cx,d2/cx,id_
def guarda(n,col,alt,rug,fz,met=None):
    """alt en unidades libres; fz: fuerza del relieve"""
    gx=(np.roll(alt,-1,1)-np.roll(alt,1,1))*fz;gy=(np.roll(alt,-1,0)-np.roll(alt,1,0))*fz;v=np.stack([-gx,gy,np.ones_like(gx)],-1);v/=np.linalg.norm(v,axis=-1,keepdims=True)
    cav=np.clip((alt-gf(alt,9))/(alt.std()+1e-6),-2,2);col=col*(1+.05*cav[...,None])
    g=lambda a,k,q:Image.fromarray((np.clip(a,0,1)*255+.5).astype('u1')).save('tex/%s_%s.webp'%(n,k),quality=q,method=5)
    g(col,'c',84);g(v*.5+.5,'n',78);g(np.stack([np.ones_like(rug),rug,met if met is not None else np.zeros_like(rug)],-1),'r',74)
def cal():
    llana=gf(esp(1,2.6,ax=.45,ay=1.3),1.5)*.7+gf(esp(2,2.2,ax=1.2,ay=.5),1.2)*.45;gr=esp(3,.9);ond=esp(4,3.6);a=llana*.55+ond*.9+gf(gr,.8)*.18
    d1,d2,_=celdas(5,5);wx,wy=esp(6,2.6)*16,esp(7,2.6)*16;gri=mueve(d2-d1,wx,wy);sel=S(esp(8,3.2),.55,1.2);fis=(1-S(gri,.0,.018))*sel;poros=S(gf(esp(9,.4),1.4),.42,.62)
    a=a-fis*2.2-poros*.35;c=np.ones((N,N,3))*hx('#e9e0cd');c=mz(c,hx('#d9c8a8'),S(esp(10,3.1),.1,1.7)*.75);c=mz(c,hx('#f5efe2'),S(esp(11,2.8),.2,1.6)*.7);c=mz(c,hx('#b9a585'),S(esp(12,2.7,ax=1.7,ay=.4),1.0,2.4)*.55);c=mz(c,hx('#a6a08f'),S(esp(13,3.),1.2,2.4)*.35);c*=(1-.42*fis-.07*poros)[...,None];c*=1+.022*gr[...,None];guarda('cal',c,a,.90-.05*S(llana,0,2),.5)
def piedra():
    """caliza labrada: marcas de trinchante, poros y conchuela"""
    a=esp(21,3.0)*.8;m=esp(22,1.6,ax=.5,ay=1.8);m=mueve(m,0,esp(23,3)*20);tr=np.sin(np.mgrid[0:N,0:N][0]*2*np.pi*40/N+esp(24,3)*2.4)*.5*S(esp(25,3),-.4,1);d1,_,_=celdas(26,42);por=(1-S(d1,.10,.24))*S(esp(27,2.4),.1,1.1);d3,_,_=celdas(28,17);por2=(1-S(d3,.09,.2))*S(esp(29,2.6),.5,1.3)
    a=a+m*.35+tr*.5-por*2.4-por2*3.4;c=np.ones((N,N,3))*hx('#c0ae8b');c=mz(c,hx('#d8c9a8'),S(esp(30,2.8),.1,1.6)*.8);c=mz(c,hx('#94846a'),S(esp(31,2.6),.5,1.9)*.7);c=mz(c,hx('#b08a5c'),S(esp(32,3.),1.,2.2)*.45);c=mz(c,hx('#7f8a78'),S(esp(33,2.8),1.3,2.4)*.35);c*=(1-.40*por-.45*por2)[...,None];c*=1+.04*esp(34,.7)[...,None];guarda('piedra',c,a,np.full((N,N),.88),.5)
def madera_(n,base,osc,cla,gris,sem,pint=None):
    """tabla: la veta corre en vertical (v). Nudos, repelo, fendas"""
    r=np.random.default_rng(sem);Y,X=np.mgrid[0:N,0:N].astype(float);w=esp(sem,3.4,ax=1.,ay=3.5)*26;nu=np.zeros((N,N));nd=np.zeros((N,N))
    for _ in range(7):
        x,y=r.uniform(0,N,2);R=r.uniform(16,34);dx=(X-x+N/2)%N-N/2;dy=((Y-y+N/2)%N-N/2)/2.3;d=np.hypot(dx,dy);nu+=np.exp(-(d/R)**2)*np.sign(dx+1e-3)*R*1.5;nd=np.maximum(nd,1-S(d,R*.30,R*.62))
    u=(X+w-nu);an=u*2*np.pi/N;ani=np.sin(an*17+esp(sem+1,3.,ax=1,ay=4)*1.6)*.5+np.sin(an*43+2)*.22;fib=gf(esp(sem+2,1.1,ax=.35,ay=14),.5);fib2=esp(sem+3,1.9,ax=.6,ay=20);fen=(1-S(np.abs(mueve(esp(sem+4,2.6,ax=.8,ay=16),w,0)),.0,.045))*S(esp(sem+5,2.8,ax=1,ay=2),.35,1.2)
    a=ani*.8+fib*.55+fib2*.4-fen*3.2-nd*.4;c=np.ones((N,N,3))*base;c=mz(c,osc,S(ani+.35*fib,-.1,1.)*.62);c=mz(c,cla,S(fib2-ani*.5,.3,1.8)*.6);c=mz(c,gris,S(esp(sem+6,2.8,ax=.8,ay=2.4),.1,1.7)*.65);c=mz(c,osc*.5,np.clip(nd*.85+fen*.85,0,1));c*=(1+.05*fib)[...,None];ru=.72+.1*S(fib2,0,2)
    if pint is not None:
        q=esp(sem+7,2.0,ax=.8,ay=5)*.75+fib*.5+ani*.35;k=S(q,1.28,1.05);sa=S(q,1.28,1.02)-S(q,1.05,.8);p=np.ones((N,N,3))*pint;p=mz(p,pint*.62,S(esp(sem+8,2.6,ax=1,ay=2.4),.2,1.9)*.6);p=mz(p,pint*.5+.42,S(esp(sem+9,2.8),.6,2.)*.42);p*=(1+.05*fib)[...,None];c=mz(c,p,k);a=a*.6+k*1.5+sa*.3-fen*1.5;ru=ru*(1-k)+.62*k
    guarda(n,c,a,ru,.26)
def tea():madera_('tea',hx('#7d5330'),hx('#4a2c18'),hx('#a5764a'),hx('#8a7a66'),40)
def tabla():madera_('tabla',hx('#8f7354'),hx('#584330'),hx('#b69a75'),hx('#99917f'),60)
def verde():madera_('verde',hx('#8a6a48'),hx('#523722'),hx('#a98a62'),hx('#8f8674'),80,hx('#3d5f4c'))
def azul():madera_('azul',hx('#8a6a48'),hx('#523722'),hx('#a98a62'),hx('#8f8674'),100,hx('#3f6480'))
def almagre():madera_('almagre',hx('#8a6a48'),hx('#523722'),hx('#a98a62'),hx('#8f8674'),120,hx('#7e3b2a'))
def barro():
    a=esp(141,2.6)*.6+esp(142,1.4)*.5;est=gf(esp(143,1.6,ax=.25,ay=9),.8);d,_,_=celdas(144,60);p=(1-S(d,.1,.26))*S(esp(145,2.2),.2,1.2);a=a+est*.5-p*1.6;c=np.ones((N,N,3))*hx('#ad6a46');c=mz(c,hx('#8d4c33'),S(esp(146,2.8),.1,1.6)*.7);c=mz(c,hx('#cf9468'),S(esp(147,2.6),.3,1.7)*.7);c=mz(c,hx('#6d5a4a'),S(esp(148,2.7),.9,2.1)*.6)
    li=S(esp(149,2.2),1.15,1.5)*S(esp(150,1.2),-.6,.6);c=mz(c,hx('#b5ad8d'),li*.75);l2=S(esp(151,2.3),1.4,1.7);c=mz(c,hx('#4b473c'),l2*.6);a+=li*1.1;c*=(1-.3*p)[...,None];guarda('barro',c,a,np.full((N,N),.84),.4)
def hierro():
    a=esp(161,2.4)*.7;d,_,i=celdas(162,26);r=np.random.default_rng(3).random(9999);a=a+S(d,.1,.8)*(.6+r[i])*1.1+esp(163,1.)*.25;ox=S(esp(164,2.5),.3,1.5);c=np.ones((N,N,3))*hx('#35332f');c=mz(c,hx('#4f4a43'),S(a,.6,2.2)*.7);c=mz(c,hx('#6e4026'),ox*.72);c=mz(c,hx('#94592f'),S(esp(165,2.2),1.2,2.2)*.6);guarda('hierro',c,a,.52+.34*ox,.26,.75*(1-ox))
def lona():
    Y,X=np.mgrid[0:N,0:N]*2*np.pi/N;w=esp(171,3.)*.5;u=np.sin(X*128+w);v=np.sin(Y*128+w);a=np.maximum(u*(np.sin(X*64+np.pi*(np.floor(Y*128/np.pi)%2))>0),v)*.6+esp(172,2.8)*.8;c=np.ones((N,N,3))*hx('#d8cbb0');c=mz(c,hx('#b6a586'),S(esp(173,2.8),.2,1.9)*.7);c=mz(c,hx('#ece3cf'),S(esp(174,2.6),.4,1.8)*.5);c*=(1+.05*a)[...,None];guarda('lona',c,a,np.full((N,N),.95),.24)
def esparto():
    Y,X=np.mgrid[0:N,0:N].astype(float);n=16;k=np.floor(X/N*n);y=(Y/N*32+(k%2)*.5);f=np.abs(((X/N*n)%1)-.5)*2;g=(y+f*.55)%1;a=np.sin(np.pi*g)**.6*(1-f**4)*2.4+esp(181,1.3,ax=1.4,ay=.8)*.35;c=np.ones((N,N,3))*hx('#a98a55');c=mz(c,hx('#6f5631'),S(-a,-1.1,-.1)*.85);c=mz(c,hx('#cdb27b'),S(esp(182,1.8),.3,1.6)*.6);guarda('esparto',c,a,np.full((N,N),.93),.4)
def loza():
    a=esp(191,3.2)*.5;d1,d2,_=celdas(192,16);cr=(1-S(mueve(d2-d1,esp(193,2.6)*6,esp(194,2.6)*6),0,.03));c=np.ones((N,N,3))*hx('#ded6c2');c=mz(c,hx('#c6b798'),S(esp(195,2.6),.3,2.)*.6);c*=(1-.18*cr)[...,None];guarda('loza',c,a-cr*.2,np.full((N,N),.28),.3)
def cobre():
    d,_,i=celdas(201,20,jit=.6);a=-S(d,.0,.62)*1.8+esp(202,2.6)*.25;ve=S(esp(203,2.4),1.,2.);c=np.ones((N,N,3))*hx('#b06a3c');c=mz(c,hx('#5e3420'),S(esp(204,2.6),.1,1.8)*.7);c=mz(c,hx('#5f8a75'),ve*.6);guarda('cobre',c,a,.34+.4*ve+.1*S(esp(205,2.4),0,2),.5,.9*(1-ve*.8))
def mamposteria():
    """piedra de muro con barro: lo que hay bajo la cal"""
    d1,d2,i=celdas(211,9,13,.75);g=mueve(d2-d1,esp(212,2.4)*7,esp(213,2.4)*7);ii=mueve(i.astype(float),0,0).astype(int);r=np.random.default_rng(5).random((999,3));k=S(g,.05,.22);a=k*3.2+esp(214,2.4)*.7;c=np.ones((N,N,3))*hx('#9a835f');c=mz(c,hx('#7d694b'),S(esp(215,2.2),0,1.5)*.6);p=hx('#8c7f69')*(.78+.5*r[ii][...,:1])*(1+.1*(r[ii]-.5));p=p*(1+.07*esp(216,1.8)[...,None]);c=mz(c,p,k);guarda('mamposteria',c,a,np.full((N,N),.93),.30)
def masa():
    """neutro mate algo moteado: pan, carne, queso, cera, pescado"""
    a=esp(221,2.2)*.6+esp(222,1.2)*.3;c=np.ones((N,N,3))*hx('#d8cbb8');c=mz(c,hx('#a98f72'),S(esp(223,2.5),.1,1.8)*.7);c=mz(c,hx('#efe6d8'),S(esp(224,2.4),.3,1.8)*.6);guarda('masa',c,a,np.full((N,N),.62),.3)
def estano():
    a=esp(231,3.)*.4+esp(232,1.2,ax=.4,ay=5)*.12;c=np.ones((N,N,3))*hx('#8f918f');c=mz(c,hx('#5c5e5e'),S(esp(233,2.6),.1,1.8)*.7);guarda('estano',c,a,.40+.2*S(esp(234,2.5),0,2),.2,np.full((N,N),.8))
def lana():
    """paño teñido: tejido tupido y algo de pelusa"""
    Y,X=np.mgrid[0:N,0:N]*2*np.pi/N;a=np.sin((X+Y)*90)*.5+np.sin((X-Y)*90)*.25+esp(241,1.3)*.5+esp(242,2.8)*.5;c=np.ones((N,N,3))*hx('#d3ccc0');c=mz(c,hx('#a49b8c'),S(esp(243,2.6),.2,2.)*.6);c*=(1+.05*a)[...,None];guarda('lana',c,a,np.full((N,N),.97),.2)
def tierra():
    """suelo de calle: tierra pisada con arena, chinas y rodadas"""
    d,d2,i=celdas(251,34,jit=.95);r=np.random.default_rng(8).random(9999);ch=(1-S(d,.16,.34))*(r[i]>.62);e,_,i2=celdas(252,90,jit=.95);r2=np.random.default_rng(9).random(9999);c2=(1-S(e,.15,.36))*(r2[i2]>.6)
    a=esp(253,2.8)*1.1+esp(254,1.5)*.35+ch*2.2+c2*.9;c=np.ones((N,N,3))*hx('#a08a66');c=mz(c,hx('#84704f'),S(esp(255,2.7),0,1.7)*.75);c=mz(c,hx('#bba985'),S(esp(256,2.6),.2,1.8)*.7);p=hx('#8b7f6c')*(.6+.45*r[i])[...,None];c=mz(c,p,ch);p=hx('#8d7e66')*(.65+.7*r2[i2])[...,None];c=mz(c,p,c2*.35);c*=(1+.04*esp(257,1.))[...,None];guarda('tierra',c,a,np.full((N,N),.96),.28)
def liso():
    a=esp(261,3.)*.3+esp(262,1.4)*.05;c=np.ones((N,N,3))*hx('#d2cec4');c=mz(c,hx('#b9b3a6'),S(esp(263,2.8),0,2)*.5);guarda('liso',c,a,.16+.10*S(esp(264,2.6),0,2),.15)
def arena():
    """arena de playa rubia con conchas y ondas suaves"""
    a=esp(271,2.9)*1.0+esp(272,1.,ax=.6,ay=1.6)*.22;d,_,i=celdas(273,60,jit=.95);r=np.random.default_rng(12).random(9999);ch=(1-S(d,.10,.24))*(r[i]>.86);c=np.ones((N,N,3))*hx('#c9b184');c=mz(c,hx('#dccaa2'),S(esp(274,2.8),.1,1.8)*.7);c=mz(c,hx('#a98f66'),S(esp(275,2.7),.4,2.)*.55);c=mz(c,hx('#e9dfc8')*(.7+.4*r[i])[...,None],ch*.8);c*=(1+.06*esp(276,.7))[...,None];guarda('arena',c,a+ch*1.4,np.full((N,N),.95),.22)
def hierba():
    """pasto bajo y seco de costa"""
    a=esp(281,1.7,ax=1.3,ay=.7)*.8+esp(282,1.7,ax=.7,ay=1.3)*.8+esp(283,2.8)*.6;c=np.ones((N,N,3))*hx('#7c7a45');c=mz(c,hx('#5b6636'),S(esp(284,2.6),-.1,1.5)*.8);c=mz(c,hx('#a4935a'),S(esp(285,2.5),.3,1.7)*.7);c=mz(c,hx('#8a7550'),S(esp(286,2.8),1.,2.1)*.7);c*=(1+.14*gf(a,.7))[...,None].clip(.6,1.5);guarda('hierba',c,a,np.full((N,N),.96),.35)
def roca():
    """peña volcánica parda, con grietas y líquenes"""
    d1,d2,i=celdas(291,7,jit=.9);g=mueve(d2-d1,esp(292,2.6)*30,esp(293,2.6)*30);k=S(g,.0,.09);a=esp(294,2.3)*1.5+k*2.0+esp(295,1.3)*.35;c=np.ones((N,N,3))*hx('#75685a');c=mz(c,hx('#4f463e'),S(-a,-.6,1.6)*.8);c=mz(c,hx('#988a74'),S(a,.4,2.2)*.7);c=mz(c,hx('#8f9468'),S(esp(296,2.4),1.1,1.9)*.5);guarda('roca',c,a,np.full((N,N),.90),.55)
def hoja():
    """verde de hoja, con sus nervios"""
    Y,X=np.mgrid[0:N,0:N]*2*np.pi/N;a=np.sin(X*40)*.5+esp(301,2.2)*.5;c=np.ones((N,N,3))*hx('#9aa27c');c=mz(c,hx('#7d8a5a'),S(esp(302,2.5),0,1.7)*.7);c=mz(c,hx('#b9b184'),S(esp(303,2.4),.6,2.)*.5);c*=(1+.05*a)[...,None];guarda('hoja',c,a,np.full((N,N),.62),.22)
T=dict(arena=arena,hierba=hierba,roca=roca,hoja=hoja,liso=liso,tierra=tierra,masa=masa,estano=estano,lana=lana,cal=cal,piedra=piedra,tea=tea,tabla=tabla,verde=verde,azul=azul,almagre=almagre,barro=barro,hierro=hierro,lona=lona,esparto=esparto,loza=loza,cobre=cobre,mamposteria=mamposteria)