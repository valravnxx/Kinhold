# Segunda pintura (v57). La primera tapaba la escultura: cejas en arco por encima del hueso, pliegues a tinta, manchas y nariz roja. Aquí la forma la da la escultura de Meshy; la pintura solo acompaña.
# Pinta la cara: color propio de cada uno (rubor, curtido, pecas, manchas), labios, cejas a pelo y los pliegues cargados de color. El color va en proporción al de la piel, así vale para todos los tonos.
import numpy as np,cv2,sys
from quien import ELLA,DIR,TODAS,suya,desuya
from PIL import Image
from scipy.ndimage import gaussian_filter as G, zoom
X0,X1,Y0,Y1=-80.,80.,680.,920.;W,H=768,1152
ss=lambda a,b,t:(lambda u:u*u*(3-2*u))(np.clip((t-a)/(b-a),0,1))
xx,yy=np.meshgrid(X0+(np.arange(W)+.5)/W*(X1-X0),Y1-(np.arange(H)+.5)/H*(Y1-Y0));ax=np.abs(xx)
def ruido(s,sem,oct=3):
    r=np.random.default_rng(sem);o=np.zeros((H,W));p=1;t=0
    for _ in range(oct):o+=p*(lambda q:(q-q.mean())/q.std())(G(r.normal(size=(H,W)),s));t+=p*p;s/=2;p*=.55
    return o/np.sqrt(t)
def bola(x,y,rx,ry,dos=True):
    u=ax if dos else xx;return np.exp(-(((u-x)/rx)**2+((yy-y)/ry)**2))
CF={
'viejo':dict(pliegue=1.0,rincon=1.0,rubor=.55,nariz=.62,mejilla=.45,pecas=0,manchas=1,curtido=.55,venas=1,ojeras=.8,sombra_barba=.55,labio=(.90,.70,.66),labio_f=.62,borde=.35,
  ceja=dict(pts=[(7,837.5),(20,843),(36,846.5),(52,842.5),(60,838)],alto=[5.4,7.4,7.2,5.6,2.6],n=430,largo=8.5,rev=.5,grosor=.85)),
'joven':dict(pliegue=.12,rincon=.8,rubor=.6,nariz=0,mejilla=.45,pecas=.6,manchas=0,curtido=.05,venas=0,ojeras=0,sombra_barba=.12,labio=(1.0,.70,.66),labio_f=.66,borde=.15,
  ceja=dict(pts=[(9,841),(22,845.5),(36,848),(49,845),(57,840)],alto=[5.0,6.2,5.4,3.8,1.6],n=400,largo=6.0,rev=.24,grosor=.75))}
_b=dict(pliegue=.9,rincon=.95,rubor=.5,nariz=.4,mejilla=.4,pecas=0,manchas=0,curtido=.3,venas=0,ojeras=.4,sombra_barba=.5,labio=(.96,.68,.64),labio_f=.66,borde=.2)
CF.update({
# bronco: barba de dos días, nariz castigada y una cicatriz que le parte la ceja
'ancho':dict(_b,curtido=.5,nariz=.6,mejilla=.35,ojeras=.55,sombra_barba=.85,labio=(.92,.68,.63),labio_f=.55,h=(4.8,5.4),cicatrices=[[(-27,856),(-31,848),(-33.5,839),(-35,834)],[(-39,811),(-42,803),(-46,797)],[(16,729),(20,723),(21,716)]],corte=(-32.5,2.0),puente=.85,
  ceja=dict(pts=[(7,837.5),(20,841.5),(34,845.5),(48,845.5),(58,842)],alto=[6.0,7.6,7.4,5.8,2.6],n=520,largo=6.5,rev=.42,grosor=.95)),
'labios':dict(_b,pliegue=.6,rubor=.35,nariz=.2,mejilla=.25,curtido=.12,ojeras=.25,sombra_barba=.22,labio=(.90,.62,.60),labio_f=.62,h=(11.0,10.5),ancho_boca=30.5,raya=2.1,
  ceja=dict(pts=[(9,841),(22,844),(36,846),(49,844.5),(58,840.5)],alto=[4.8,5.6,5.2,3.8,1.4],n=520,largo=4.6,rev=.2,grosor=.8)),
# seco y ojeroso: cejas finas que suben, un lunar
'aguileno':dict(_b,pliegue=.8,nariz=.45,mejilla=.15,curtido=.25,ojeras=1.,sombra_barba=.75,manchas=.45,labio=(.90,.68,.66),labio_f=.5,h=(4.2,4.6),lunares=[(-31,770,1.5),(41,806,.9)],
  ceja=dict(pts=[(8,837.5),(21,842.5),(35,848),(48,848.5),(59,843)],alto=[3.8,4.6,4.2,3.2,1.2],n=380,largo=7.0,rev=.22,grosor=.72)),
# coloradote y de buen humor
'redondo':dict(_b,pliegue=.45,rubor=1.,nariz=.85,mejilla=1.,curtido=.1,venas=.7,ojeras=.35,sombra_barba=.3,labio=(1.,.66,.64),labio_f=.7,h=(6.0,6.6),
  ceja=dict(pts=[(11,840.5),(22,845),(34,847.5),(45,845.5),(53,841)],alto=[5.0,6.0,5.4,4.0,1.8],n=420,largo=5.0,rev=.36,grosor=.8))})
# ellas: sin barba, cejas más finas y más altas, labios del color de la piel y apenas más rojos
_e=dict(_b,sombra_barba=0,nariz=.2,mejilla=.45,rubor=.3,borde=.15)
CF.update({
'mayor':dict(_e,pliegue=.5,rincon=1.,nariz=.35,mejilla=.35,manchas=.8,curtido=.5,venas=.5,ojeras=.65,labio=(.92,.68,.65),labio_f=.5,h=(4.6,5.6),ancho_boca=29.5,lunares=[(-36,768,1.2)]),
'joven_ella':dict(_e,pliegue=.10,rincon=.7,nariz=.12,mejilla=.6,pecas=.55,curtido=.03,ojeras=0,labio=(1.,.62,.62),labio_f=.85,h=(8.0,8.6),ancho_boca=25.5),
'mandibula':dict(_e,ancho_boca=25.5,pliegue=.55,nariz=.3,mejilla=.35,curtido=.35,ojeras=.3,labio=(.96,.64,.62),labio_f=.65,h=(7.2,7.8),cicatrices=[[(41,781),(45,772),(47,762)]]),
'labios_ella':dict(_e,pliegue=.4,nariz=.15,mejilla=.3,curtido=.10,ojeras=.15,labio=(.92,.58,.58),labio_f=.75,h=(9.4,10.2),ancho_boca=29.,raya=1.6),
'afilada':dict(_e,pliegue=.5,nariz=.2,mejilla=.25,curtido=.12,ojeras=.45,labio=(.98,.58,.58),labio_f=.75,h=(6.6,8.2),lunares=[(27,765,1.0)]),
'redonda':dict(_e,pliegue=.4,rubor=.9,nariz=.5,mejilla=1.,curtido=.1,venas=.35,ojeras=.15,labio=(1.,.62,.61),labio_f=.7,h=(6.0,7.0),ancho_boca=30.)})
CF['viejo']['h']=(4.6,5.2);CF['joven']['h']=(7.0,7.6)
def ceja(c,sem):
    S=4;im=np.zeros((H*S//2,W*S//2),np.uint8);K=W*S/2/(X1-X0);r=np.random.default_rng(sem);p=np.array(c['pts'],float);t=np.linspace(0,1,len(p));Cx=np.polyfit(t,p[:,0],3);Cy=np.polyfit(t,p[:,1],4 if len(p)>4 else 3);al=c['alto']
    for s in (1,-1):
        for _ in range(c['n']):
            u=r.beta(1.55,1.3);x=np.polyval(Cx,u);y=np.polyval(Cy,u);h=np.interp(u,t,al);v=r.uniform(-1,1);v=np.sign(v)*abs(v)**.8
            dx=np.polyval(np.polyder(Cx),u);dy=np.polyval(np.polyder(Cy),u);a=np.arctan2(dy,dx);a0=a+(1.05*(1-u)**1.6+.10)*(1 if v<.25 else .55)-max(0,v)*.45+r.normal(0,c['rev']);L=c['largo']*r.uniform(.55,1.05)*(1-.35*u)
            q=np.array([x-.25*L*np.cos(a),y+v*h/2-.2*L*np.sin(a)]);P=[];ang=a0
            for i in range(7):P.append(q.copy());q=q+L/6*np.array([np.cos(ang),np.sin(ang)]);ang+=(a-ang)*.22
            P=np.array(P);P[:,0]*=s
            for i in range(6):
                g=c['grosor']*(1-i/6.5)*.62*K/2
                cv2.line(im,tuple(np.int32(((P[i,0]-X0)*K*16,(Y1-P[i,1])*K*16))),tuple(np.int32(((P[i+1,0]-X0)*K*16,(Y1-P[i+1,1])*K*16))),255,max(1,int(round(g*2))),cv2.LINE_AA,4)
    f=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA)/255.
    return f
FI={'viejo':(1.25,9.5,.95,1.0),'joven':(1.06,7.0,.95,1.15),'ancho':(1.15,7.4,1.0,1.1),'labios':(.90,5.2,.85,1.0),'aguileno':(.92,7.2,.80,.9),'redondo':(1.0,6.0,.85,.95)}   # alto, largo del pelo, grosor, cuántos
# cuánto bajan las cejas desde la cresta del hueso, de dentro a fuera, y cuánto caen las comisuras: es lo que da el ceño de cada escultura
CAE={'viejo':(np.array([8.6,6.6,4.2,3.0,3.6]),1.0),'joven':(np.array([8.4,7.4,5.8,4.5,4.6]),0.),'ancho':(np.array([10.4,8.2,5.4,3.8,3.8]),1.2),'labios':(np.array([8.8,6.8,4.6,3.6,4.2]),0.),'aguileno':(np.array([8.4,6.4,4.2,3.2,3.6]),.8),'redondo':(np.array([6.0,4.8,3.8,3.6,4.6]),-1.5)}
CON={'viejo':.28,'joven':.34,'ancho':.28,'labios':.34,'aguileno':.26,'redondo':.10}   # cuánto se marcan los lados
def filas(a,f):   # cambia las alturas de una imagen: la fila que mira y se coge de f(y)
    n=a.shape[0];y=Y1-(np.arange(n)+.5)/n*(Y1-Y0);r=np.clip((Y1-f(y))/(Y1-Y0)*n-.5,0,n-1.001);i=r.astype(int);t=(r-i).reshape((-1,)+(1,)*(a.ndim-1));return a[i]*(1-t)+a[i+1]*t
def carga(k):
    h=dict(np.load(f'{DIR}h_{k}.npz'));return {q:filas(v.astype(float),desuya) if q in('n','v','fino','ancho','zona','ojo','cara','d','ao') else v if q!='uv' else v[np.clip(((Y1-desuya(Y1-(np.arange(len(v))+.5)/len(v)*(Y1-Y0)))/(Y1-Y0)*len(v)).astype(int),0,len(v)-1)] for q,v in h.items()} if ELLA else h
guarda=lambda im:(filas(im.astype(float),suya)+.5).astype(np.uint8) if ELLA else im
FI.update({'mayor':(.74,6.0,.95,1.0),'joven_ella':(.80,5.6,1.0,1.45),'mandibula':(.92,6.0,1.05,1.45),'labios_ella':(.74,5.0,1.0,1.4),'afilada':(.60,5.6,.90,1.3),'redonda':(.72,5.2,.95,1.25)})
CAE.update({'mayor':(np.array([6.4,4.8,3.0,2.2,3.0]),.3),'joven_ella':(np.array([8.2,5.6,2.6,1.2,2.6]),0.),'mandibula':(np.array([7.0,5.2,3.2,2.2,2.8]),0.),'labios_ella':(np.array([6.4,5.0,3.2,2.2,3.2]),0.),'afilada':(np.array([9.0,5.8,2.2,1.0,2.0]),0.),'redonda':(np.array([5.0,3.8,2.6,2.2,3.4]),0.)})
CON.update({'mayor':.24,'joven_ella':.18,'mandibula':.24,'labios_ella':.22,'afilada':.22,'redonda':.08})
MED=(.6712,.2997,.108) if ELLA else (.7419,.3626,.1444)   # la piel de serie (gente.js, REF)
# la raya de la boca de ellas, leída a mano en la luz de cada escultura: del centro a la comisura, cada 3 mm
RAYA={'mayor':[750.6,750.3,749.8,749.2,748.6,748.2,747.7,747.4,747.,746.7,746.4],'joven_ella':[748.5,748.6,748.8,748.9,748.9,748.6,748.1,747.6,747.5,747.8,748.3],'mandibula':[749.,748.9,748.6,748.3,748.2,748.2,748.4,748.7,749.2,749.8,750.4],'afilada':[748.7,748.8,748.9,748.9,748.9,748.6,748.1,747.5,746.9,746.5,746.1],'redonda':[748.3,748.4,748.5,748.6,748.7,748.9,749.1,749.6,750.2,750.9,751.7]}
def boca(h):
    f=G(h['fino'],1.2);h_,w_=f.shape;Y=Y1-(np.arange(h_)+.5)/h_*(Y1-Y0);X=X0+(np.arange(w_)+.5)/w_*(X1-X0);m=(Y<753)&(Y>744);x=np.arange(0,31,3.);v=[Y[m][(f[m][:,abs(X-a).argmin()]+f[m][:,abs(X+a).argmin()]).argmax()] for a in x]
    return np.polyval(np.polyfit(x[1:-1],v[1:-1],2),x)
def hueso(k,c):
    h=carga(k);n=h['n'];h_,w_=n.shape[:2];ny=G(n[...,1],2.5);Y=Y1-(np.arange(h_)+.5)/h_*(Y1-Y0);X=X0+(np.arange(w_)+.5)/w_*(X1-X0);m=(Y<866)&(Y>829);cr=[]
    for x in np.arange(10,62,2.):
        v=[]
        for s in (-1,1):
            q=ny[m,abs(X-s*x).argmin()];j=np.where(q<0)[0];v.append(Y[m][j[0]] if len(j) else 846)
        cr.append(np.mean(v))
    cr=G(np.array(cr),2.2);x=np.arange(10,62,2.);f=FI[k];xs=np.array([8.5,19,32,45,56.5]);baja=CAE[k][0]
    return dict(pts=[(a,np.interp(a,x,cr)-b) for a,b in zip(xs,baja)],alto=list(np.array([3.4,7.4,7.0,4.9,1.6])*f[0]+np.array([2.2,.4,0,.4,.6])*(k.startswith('joven'))),n=int(470*f[3]),largo=f[1]*.9,rev=.26 if k!='viejo' else .42,grosor=f[2]*.7)
def hace(k):
    c=CF[k];h=carga(k);up=lambda a,o=1:cv2.resize(a.astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    zona,ojo=np.clip(up(h['zona']),0,1),np.clip(up(h['ojo']),0,1);ao=np.clip(up(G(h['ao'],.9)),0,1);fino=up(G(h['fino'],.8))*ojo;ancho=up(G(h['ancho'],1.5))*ojo;lib=ss(.70,.97,zona)*ss(701,709,yy+.10*ax)*(1-ss(63,70,ax));fino=fino*lib;ancho=np.where(ancho>0,ancho*lib,ancho);ao=1-(1-ao)*lib;sua=np.exp(-(xx/7)**4)*ss(750,753,yy)*(1-ss(770,774,yy));fino=fino*(1-.9*sua);ancho=ancho*(1-.55*sua);ent=np.exp(-(xx/9)**4)*ss(843,848,yy);fino=fino*(1-ent)+G(fino,3)*.8*ent;ancho=ancho*(1-.7*ent)
    # entre la nariz y el labio, sin rincones pintados: los agujeros ya llevan su sombra en la vista de abajo
    suba=(1-ss(20,25,ax))*ss(754,759,yy)*(1-ss(777,781,yy));ao=1-(1-ao)*(1-.9*suba);fino=fino*(1-.9*suba);ancho=ancho*(1-.9*suba)
    if 'puente' in c:pu=(1-ss(12,17,ax))*ss(790,796,yy)*(1-ss(815,822,yy))*c['puente'];fino=fino*(1-pu);ancho=ancho*(1-pu);ao=1-(1-ao)*(1-pu)
    # la pintura de siempre, vista de frente: de ella quedan el poro y lo de alrededor del ojo
    base=cv2.cvtColor(cv2.imread(DIR+'base0.png'),cv2.COLOR_BGR2RGB).astype(np.float32)/255.;uv=h['uv'];bh,bw=base.shape[:2]
    mu,mv=up(uv[...,0]),up(uv[...,1]);uvx=cv2.resize(uv[...,0].astype(np.float32),(W,H),interpolation=cv2.INTER_NEAREST);uvy=cv2.resize(uv[...,1].astype(np.float32),(W,H),interpolation=cv2.INTER_NEAREST)
    col=cv2.remap(base,(uvx*bw-.5).astype(np.float32),(uvy*bh-.5).astype(np.float32),cv2.INTER_LINEAR);med=np.array(MED)**(1/2.2);col=col/med;val=uvx>0
    med_l=np.median(col[(zona>.9)&(ojo>.9)],0)
    lum=np.where(val,col.mean(-1),1);poro=np.clip(lum-G(lum,5),-.07,.07)*(.4 if ELLA else 1)*(1-ss(.83,.86,yy/1000)*(1-ss(.853,.86,yy/1000)))
    P=np.ones((H,W,3))
    mul=lambda m,cc:P.__imul__(1+(np.array(cc)-1)*np.clip(m,0,1)[...,None])
    n1,n2,n3=ruido(26,1),ruido(9,2),ruido(3,3)
    P*=(1+.016*n1+.012*n2+.010*n3)[...,None]*np.stack([1+.006*n2,1-.012*n2,1-.014*n2],-1)
    # planos de color de una cara: frente dorada, centro encendido, mandíbula fría
    mul(ss(845,875,yy)*.25,(1.03,1.01,.93));mul(ss(772,735,yy)*.6+bola(50,750,22,22)*.3,(.95,.975,1.03))
    mul(c['curtido']*.6*(ss(.2,1.2,n1+.5)*.3+.7),(.95,.87,.80))
    mul(c['mejilla']*bola(43,793,17,14)*(.8+.25*n2),(1.01,.86,.82));mul(c['nariz']*(bola(0,785,15,13,0)+.7*bola(17,783,9,9))*(.85+.2*n2),(1.01,.85,.80));mul(c['rubor']*.5*bola(0,715,15,10,0),(1.,.84,.80));mul(c['rubor']*.35*bola(0,849,16,10,0),(1.,.86,.82))
    mul(c['ojeras']*.7*(bola(33,812,17,5.5)+.5*bola(20,820,6,7)),(.86,.74,.77))
    bar=ss(778,764,yy)*ss(9,15,np.hypot(ax*.55,(yy-749)*1.25))*ss(.2,.9,1-ss(56,74,ax))+.9*ss(50,66,ax)*ss(805,770,yy);r=np.random.default_rng(8);pt=G((r.random((H,W))>.90).astype(float),.55)*3.2
    mul(c['sombra_barba']*G(bar,4)*(.62+.38*pt),(.78,.78,.81))
    if c['pecas']:
        f=np.zeros((H,W),np.float32);r=np.random.default_rng(5)
        for _ in range(430):
            x=r.normal(0,27);y=r.normal(797-.004*x*x,9)
            if abs(x)>62:continue
            a=r.uniform(.25,.75);q=r.uniform(.45,1.05);f=np.maximum(f,0) ;i,j=int((x-X0)/.20833),int((Y1-y)/.20833);R=6
            sl=(slice(max(0,j-R),j+R),slice(max(0,i-R),i+R));f[sl]=np.maximum(f[sl],a*np.exp(-(((xx[sl]-x)/q)**2+((yy[sl]-y)/(q*.85))**2)**1.5))
        mul(G(f,.5)*.62,(.84,.68,.56))
    if c['manchas']:
        r=np.random.default_rng(12);f=np.zeros((H,W))
        for _ in range(20):
            s=r.choice([-1,1]);zn=r.random();x,y=(s*r.uniform(8,62),r.uniform(868,905)) if zn<.45 else (s*r.uniform(48,68),r.uniform(800,870)) if zn<.85 else (s*r.uniform(30,55),r.uniform(775,800));q=r.uniform(.9,3.1);a=r.uniform(.25,.7);f=np.maximum(f,a*np.exp(-((np.hypot((xx-x)/q,(yy-y)/(q*.8))+.25*n3)**2)**1.6))
        mul(G(f,1.5)*.5*c['manchas'],(.84,.72,.62))
    if c['venas']: # venillas de la nariz y las mejillas
        r=np.random.default_rng(4);v=np.zeros((H*2,W*2),np.uint8)
        for _ in range(95):
            if r.random()<.5:x,y=r.choice([-1,1])*r.uniform(8,19),r.uniform(776,798)
            else:x,y=r.choice([-1,1])*r.normal(42,8),r.normal(793,7)
            a=r.uniform(0,6.28)
            for _ in range(r.integers(5,13)):
                x2,y2=x+.8*np.cos(a),y+.8*np.sin(a);cv2.line(v,(int((x-X0)*9.6),int((Y1-y)*9.6)),(int((x2-X0)*9.6),int((Y1-y2)*9.6)),255,1,cv2.LINE_AA);x,y=x2,y2;a+=r.normal(0,.55)
        mul(cv2.resize(v,(W,H),interpolation=cv2.INTER_AREA)/255.*.35*c['venas'],(.95,.66,.62))
    P+=poro[...,None]*.9
    for lx,ly,lr in c.get('lunares',[]):mul(np.exp(-((np.hypot(xx-lx,(yy-ly)*1.1)+.12*n3)/lr)**4)*.9,(.36,.25,.20))
    cic=np.zeros((H,W),np.float32)
    for q in c.get('cicatrices',[]):
        m_=np.zeros((H*2,W*2),np.uint8);q=np.array(q,float);t=np.linspace(0,1,len(q));tt=np.linspace(0,1,40);q=np.c_[np.interp(tt,t,q[:,0]),np.interp(tt,t,q[:,1])];q=np.c_[G(q[:,0],3),G(q[:,1],3)]
        for a_,b_,w_ in zip(q[:-1],q[1:],np.sin(np.linspace(.25,2.9,39))):cv2.line(m_,(int((a_[0]-X0)*9.6),int((Y1-a_[1])*9.6)),(int((b_[0]-X0)*9.6),int((Y1-b_[1])*9.6)),255,max(2,int(13*w_)),cv2.LINE_AA)
        cic=np.maximum(cic,cv2.resize(m_,(W,H),interpolation=cv2.INTER_AREA)/255.)
    # relieve pintado: rincones cargados de color, lomos claros
    mul(ss(722,700,yy+.10*ax)*.8,(.93,.84,.80));nz_=G(up(h['n'][...,2]),7);mul(ss(.93,.42,nz_)*(1-ss(852,868,yy))*ss(700,716,yy)*CON[k],(.66,.50,.43));bor=(1-ss(850,860,yy))*ss(708,722,yy);ra_=G(1-ao,2.2)*(.25+.75*bor)*(.62 if ELLA else 1);ra_=ra_*(1-.7*(k.startswith('joven'))*(1-ss(2.2,3.2,np.sqrt(((ax-34.5)/21)**2+((yy-823.5)/9.5)**2))));fino=np.where(fino>0,fino*bor,fino);ancho=np.where(ancho>0,ancho*bor,ancho);mul(ss(.04,.62,ra_)*.95,(.50,.33,.27));mul(ss(.05,.60,G(fino,2.0))*.85*c['pliegue'],(.62,.42,.35));mul(ss(1.0,4.6,G(ancho,3))*.42*c['pliegue'],(.76,.60,.53));mul(ss(-.10,-.85,G(fino,1.5))*.30,(1.08,1.07,1.04))
    # labios: dos formas suaves, apenas más rojas que la piel, y la raya de la boca a pluma
    m=c.get('ancho_boca',27.5);u=np.clip(ax/m,0,1);ra=np.interp(ax,np.arange(0,31,3.),RAYA.get(k) or boca(h))-CAE[k][1]*u**3;   # la raya va por donde la tiene la escultura
    sup=ra+c['h'][0]*(1-u**1.9)*(1-.24*np.exp(-(xx/3.6)**2));inf=ra-c['h'][1]*(1-u**2.3)
    la=ss(-.7,.8,sup-yy)*ss(-1.0,1.2,yy-inf)*(ax<m);la=G(la,1.6);estr=1+.10*np.sin(xx*3.1+1.5*n3)*ss(2,5,np.abs(yy-ra)*1.5)
    mul(G(la,2.2)*c['labio_f']*.62,np.array(c['labio']));P*=(1+la*.05*(estr-1)*10)[...,None]*1;mul(la*(yy>ra)*.28,(.86,.78,.78));mul(bola(0,745,10,1.6,0)*.35,(1.10,1.06,1.05))
    d=np.abs(yy-ra);mul(np.exp(-(d/((.55+.35*(1-u))*c.get('raya',1.)))**2)*(ax<m+1.5)*ss(1.06,.9,ax/m)*.72,(.46,.28,.24));mul(bola(28.5,750,2.6,2.2)*.22,(.70,.52,.46));mul(bola(0,739.5,13,2.2,0)*.35,(.80,.66,.60))
    # ojo: cerca del párpado, la pintura de siempre
    dO=np.sqrt(((ax-34.5)/np.where(ax>34.5,22.5,19.5))**2+((yy-823.5)/9.5)**2);qo=(1-ss(.72,1.02,dO))*(1-ss(833,836.5,yy));cc=col/med_l;cc=np.where((xx>0)[...,None],cc[:,::-1],cc);gr=cc.mean(-1,keepdims=True);cc=gr*np.array([1.03,.985,.985])*.75+cc*.25
    P=P*(1-qo[...,None])+np.clip(cc,0,1.35)*qo[...,None]
    ce=ceja(hueso(k,c),7);mul(ce*0+G(ce,3)*.35,(.80,.70,.66))
    if cic.any():bo=np.clip(G(cic,3.2)*1.6-cic,0,1);mul(bo*.7,(.72,.46,.42));mul(G(cic,.8),(1.20,1.02,1.00))
    if 'corte' in c:ce=ce*(1-np.exp(-((xx-c['corte'][0]-(yy-843)*.28)/c['corte'][1])**4)*(yy>834))
    fuera=(1-zona)[...,None]
    pie=ss(682,704,yy);rgb=np.clip(P/2,0,1);al=zona*pie   # el pie de la imagen, a cero: si no, raya en el cuello
    im=(np.dstack([rgb,al])*255+.5).astype(np.uint8);Image.fromarray(guarda(im)).save(f'{DIR}sal/{k}_color.webp',quality=88,method=6,exact=True);Image.fromarray(im[...,:3]).save(f'{DIR}pc_{k}.png')
    # la luz
    fi=(ss(.15,.42,h['cara'])*(1-ss(.0025,.0055,h['d']))*(ss(-.05,.4,(h['n']*h['v']).sum(-1)) if ELLA else 1))[...,None];n=h['v']*(1-fi)+h['n']*fi;n=np.dstack([G(n[...,i],.9) for i in range(3)]);X_=X0+(np.arange(n.shape[1])+.5)/n.shape[1]*(X1-X0);Y_=Y1-(np.arange(n.shape[0])+.5)/n.shape[0]*(Y1-Y0);f0=int(np.argmin(abs(Y_-760.)));fila=np.stack([G(n[f0-2:f0+3,:,i].mean(0),5) for i in range(3)],-1)
    # justo bajo la punta, lo que de frente se cogía de la nariz se cambia por la luz del labio que sigue debajo
    sb=(ss(758.5,761,Y_)*(1-ss(773,777,Y_)))[:,None]*(1-ss(13,19,np.abs(X_)))[None];sb=sb[...,None];n=n*(1-sb)+fila[None]*sb;n/=np.maximum(np.linalg.norm(n,axis=-1,keepdims=True),1e-6)
    if c.get('raya',1)>1: # el canto de arriba del labio de abajo mira al cielo y salía gris
        Yg,Xg=np.meshgrid(Y_,X_,indexing='ij');bb=np.exp(-((Yg-747.2)/2.6)**4)*(1-ss(22,28,np.abs(Xg)));bb=bb[...,None];n=n*(1-bb)+np.array([0,-.35,.94])*bb
    hh,ww=n.shape[:2];B=cv2.resize(ce.astype(np.float32),(ww,hh),interpolation=cv2.INTER_AREA);a2=G(h['zona']*h['ojo'],1.2)
    L=cv2.resize(np.dstack([n[...,0]*.5+.5,n[...,1]*.5+.5,a2]).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC);im=(np.clip(np.dstack([L[...,:2],ce,L[...,2]]),0,1)*255+.5).astype(np.uint8);im[...,3]=np.maximum(im[...,3]*pie,1)
    Image.fromarray(guarda(im)).save(f'{DIR}sal/{k}.webp',quality=92,method=6,exact=True)
    v=np.clip(P*med,0,1);v=v*(1-ce[...,None]*.9)+np.array([.16,.10,.07])*ce[...,None]*.9;Image.fromarray((v*255).astype(np.uint8)).save(f'{DIR}pv_{k}.png')
for k in sys.argv[1:] or TODAS:hace(k)
