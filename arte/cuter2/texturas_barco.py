"""Materiales del barco: 12 capas de 1024 px, todo generado aquí. python3 texturas_barco.py → rec/obra_c.webp (color), obra_n.webp (relieve xy y rugosidad), obra_m.webp (pintura, hueco).
Color: multiplica al del vértice (.5 = neutro) donde «pintura» vale 1; donde vale 0 es color propio (la madera que asoma bajo la pintura)."""
import sys;sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from tex_base import *
import tex_base as X_
OUT={}
TI=dict(roble=.16,cubierta=.2,hierro=.8,lona=1.,brea=.8)
def guarda(n,col,alt,rug,fz,met=None,pin=None,med=None):
    gx=(np.roll(alt,-1,1)-np.roll(alt,1,1))*fz;gy=(np.roll(alt,-1,0)-np.roll(alt,1,0))*fz;v=np.stack([-gx,gy,np.ones_like(gx)],-1);v/=np.linalg.norm(v,axis=-1,keepdims=True)
    hu=np.clip(1+(alt-gf(alt,7))/(alt.std()*3+1e-6),.25,1);col=np.clip(col,0,1);lin=col**2.2;p=np.ones(alt.shape) if pin is None else pin
    m=(lin*p[...,None]).sum((0,1))/max(p.sum(),1) if med is None else med;q=lin/np.maximum(m,1e-4) if p.sum()>1 else lin;l=(q@np.array([.3,.59,.11]))[...,None];q=l*(1+(q/np.maximum(l,1e-4)-1)*TI.get(n,1.));OUT[n]=(np.where(p[...,None]>.5,np.clip(q*.5,0,1),lin),v[...,:2]*.5+.5,rug,p,hu)
X_.guarda=lambda n,c,a,r,fz,met=None:guarda(n,c,a,r,fz)
def tabla_(n,base,osc,cla,gris,sem,f=.26):X_.madera_(n,base,osc,cla,gris,sem);c,v,r,p,h=OUT[n]
def pintada():
    """tabla pintada a mano: brochazo a lo largo, escurridos, sal y cantos comidos por donde asoma la madera"""
    r=np.random.default_rng(4);fib=gf(esp(301,1.1,ax=.35,ay=14),.5);bro=gf(esp(302,1.4,ax=1.6,ay=24),.7);ani=esp(303,2.4,ax=2.2,ay=18);q=esp(304,2.0,ax=.9,ay=6)*.8+fib*.45+ani*.25;k=S(q,1.95,1.62);sa=S(q,1.95,1.62)-S(q,1.6,1.3)
    p=np.ones((N,N,3))*.60;p*=(1+.055*bro+.03*fib)[...,None];p=mz(p,p*.74,S(esp(305,2.6,ax=1,ay=3.2),.3,2.)*.7);p=mz(p,p*.6+.36,S(esp(306,2.7),1.0,2.3)*.40);esc=S(esp(307,2.2,ax=.35,ay=9),1.2,2.4);p=mz(p,p*.66,esc*.6);p*=(1-.22*sa)[...,None]
    w=np.ones((N,N,3))*hx('#8d7355');w=mz(w,hx('#5d4833'),S(ani+.4*fib,-.2,1.2)*.7);w=mz(w,hx('#a99b84'),S(esp(308,2.4,ax=1,ay=4),.2,1.6)*.6)
    c=mz(w,p,k);a=ani*.35+fib*.5+bro*.35+k*1.3+sa*.3;guarda('pintada',c,a,np.clip(.52+.10*bro*.3+.30*(1-k)+.12*S(esp(306,2.7),1.0,2.3),0,1),.24,pin=(k>.5)*1.)
def brea():
    """fondo embreado: pasta oscura, a brocha gorda, con goterones y verdín cerca del agua"""
    b=gf(esp(321,1.7,ax=1.2,ay=5),1.2);g=esp(322,2.6);d,_,_=celdas(323,34);go=(1-S(d,.12,.34))*S(esp(324,2.4),.3,1.4);a=b*.8+g*.5+go*2.2;c=np.ones((N,N,3))*.55;c*=(1+.10*b+.06*g)[...,None];c=mz(c,c*1.22,S(esp(325,2.4),1.0,2.2)*.4);c=mz(c,hx('#6f7a58'),S(esp(326,2.5),1.3,2.4)*.35);guarda('brea',c,a,np.clip(.42+.10*g+.18*S(esp(325,2.4),.6,2.),.2,.9),.32)
def bronce():
    a=esp(341,2.6)*.35+esp(342,1.1)*.12;ra=gf(esp(343,1.,ax=.3,ay=20),.4);d,_,_=celdas(344,40);p=(1-S(d,.08,.2))*S(esp(345,2.2),.5,1.4);c=np.ones((N,N,3))*.60;c*=(1+.05*ra)[...,None];ox=S(esp(346,2.5),.3,1.7);c=mz(c,c*A3([.55,.50,.42]),ox*.75);c=mz(c,A3([.30,.46,.38])*1.0,S(esp(347,2.4),1.3,2.2)*.5);guarda('bronce',c,a-p*.8,np.clip(.26+.34*ox+.04*ra,.1,1),.22)
A3=lambda q:np.array(q,float)
def cabo():
    """cabo de tres cordones, colchado a derechas. v a lo largo (1 = un paso de torcido), u alrededor"""
    Y,X=np.mgrid[0:N,0:N]/N;f=(X*3+Y*3)%1;s=np.abs(f-.5)*2;al=np.sqrt(np.clip(1-s**2.2,0,1));hil=np.sin(2*np.pi*(X*3*7-Y*3*5+.12*np.sin(2*np.pi*X*3)))*.5+.5;fi=gf(esp(361,.9,ax=1.,ay=1.),.6);pe=S(esp(362,1.2),1.6,2.6)
    a=al*3.6+hil*.42*al+fi*.12;c=np.ones((N,N,3))*.62;c=mz(c,A3([.36,.30,.22]),S(al,.62,.0)*.9);c*=(.90+.18*hil*al)[...,None];c=mz(c,c*1.22,pe*.5);c=mz(c,c*A3([.80,.76,.70]),S(esp(363,2.4),.2,1.8)*.6);c*=(1+.04*fi)[...,None];guarda('cabo',c,a,np.full((N,N),.90),.42)
def lona_():
    """loneta: trama fina, arrugas y manchas de sal"""
    Y,X=np.mgrid[0:N,0:N]*2*np.pi/N;w=esp(171,3.)*.4;u=np.sin(X*128+w);v=np.sin(Y*128+w);tr=np.maximum(u,v)*.6;ar=esp(382,2.7,ax=1,ay=1.6);a=tr*.55+ar*1.0;c=np.ones((N,N,3))*.70;c=mz(c,A3([.60,.52,.42]),S(esp(383,2.8),.3,2.)*.28);c=mz(c,A3([.82,.79,.73]),S(esp(384,2.6),.4,1.9)*.35);c*=(1+.035*tr)[...,None];guarda('lona',c,a,np.full((N,N),.93),.20)
def ladrillo():
    Y,X=np.mgrid[0:N,0:N].astype(float);nf=10;nc=5;f=np.floor(Y/N*nf);x=(X/N*nc+(f%2)*.5);c0=np.floor(x)%nc;u=(x%1);v=(Y/N*nf)%1;w=esp(401,2.)*.012;d=np.minimum(np.minimum(u,1-u)*2.05,np.minimum(v,1-v))+w;b=S(d,.06,.13);r=np.random.default_rng(9).random((nf,nc));t=r[f.astype(int),c0.astype(int)];a=b*2.4+esp(402,1.6)*.35*b+esp(403,1.)*.12;q=np.ones((N,N,3))*hx('#a4624a');q=mz(q,hx('#7c4434'),t*.8);q=mz(q,hx('#c08a66'),S(esp(404,2.4),.3,1.8)*.5);q=mz(q,hx('#2c2622'),S(esp(405,2.8),.4,2.)*.75);c=mz(np.ones((N,N,3))*hx('#9c9080'),q,b);guarda('ladrillo',c,a,np.full((N,N),.90),.4,pin=np.zeros((N,N)))
def cobre_():
    d,_,_=celdas(421,22,jit=.35);ma=S(d,.55,.1);a=ma*.7+esp(422,2.4)*.25;c=np.ones((N,N,3))*.62;ox=S(esp(423,2.6),.2,1.8);c=mz(c,c*A3([.52,.42,.36]),ox*.8);c=mz(c,A3([.34,.52,.46]),S(esp(424,2.4),1.5,2.4)*.5);guarda('cobre',c,a,np.clip(.24+.36*ox,0,1),.26)
def liso_():
    a=esp(441,2.8)*.3+esp(442,1.2)*.08;c=np.ones((N,N,3))*.66;c=mz(c,A3([.58,.53,.44]),S(esp(443,2.7),.3,2.)*.5);guarda('liso',c,a,np.full((N,N),.78),.16)
def lana_():
    Y,X=np.mgrid[0:N,0:N]*2*np.pi/N;t=np.sin(X*64)*np.sin(Y*64);f=esp(461,1.1);a=t*.6+f*.5;c=np.ones((N,N,3))*.62;c*=(1+.07*t+.05*f)[...,None];c=mz(c,c*.75,S(esp(462,2.6),.3,2.)*.5);guarda('lana',c,a,np.full((N,N),.97),.3)
def hierro_():
    a=esp(161,2.4)*.6;d,_,i=celdas(162,26);r=np.random.default_rng(3).random(9999);a=a+S(d,.1,.8)*(.6+r[i])*.8+esp(163,1.)*.2;ox=S(esp(164,2.5),.7,2.0);c=np.ones((N,N,3))*.50;c=mz(c,A3([.62,.60,.57]),S(a,.6,2.2)*.6);c=mz(c,A3([.52,.42,.34]),ox*.5);guarda('hierro',c,a,np.clip(.44+.36*ox,0,1),.22)
CAPAS=['roble','cubierta','pintada','brea','hierro','bronce','cabo','lona','lana','ladrillo','liso','cobre']
if __name__=='__main__':
    X_.guarda=lambda n,c,a,r,fz,met=None:guarda(n,c,a,np.clip(r-.06,0,1),fz)
    X_.madera_('roble',hx('#7d5330'),hx('#4a2c18'),hx('#a5764a'),hx('#8a7a66'),40);X_.madera_('cubierta',hx('#a58d6c'),hx('#7a6248'),hx('#c4b191'),hx('#b3aa99'),60)
    for f in(pintada,brea,hierro_,bronce,cabo,lona_,lana_,ladrillo,liso_,cobre_):f()
    L=[OUT[k] for k in CAPAS];g=lambda a,f,q:Image.fromarray((np.clip(np.concatenate(a),0,1)*255+.5).astype('u1')).save(f,quality=q,method=6)
    for t,e in((1024,''),(512,'_m')):
        z=lambda a:a if t==1024 else a.reshape(512,2,512,2,-1).mean((1,3))
        g([np.sqrt(z(l[0])) for l in L],f'tex/obra_c{e}.webp',84);g([z(np.dstack([l[1],l[2]])) for l in L],f'tex/obra_n{e}.webp',84);g([z(np.dstack([gf(l[3],.6),l[4],l[3]*0])) for l in L],f'tex/obra_m{e}.webp',70)
    o=Image.new('RGB',(4*400,3*400))
    for k,l in enumerate(L):o.paste(Image.fromarray((np.sqrt(l[0])*255).astype('u1')).resize((396,396)),(k%4*400,k//4*400))
    o.save('/tmp/tb.jpg',quality=90)
