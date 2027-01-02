"""Los tres peces de la caña: lisa y róbalo nuevos; la vieja, la de la red. Mismo taller que arte/pesca/peces.py. Cabeza en -x, lomo en +y, costado en ±z; miden 1 de largo y el juego les da su talla.
Un solo relieve (labios, agallas, cuenca del ojo, escamas) hace la forma y la luz: lo grande va en la malla y lo fino en la textura de relieve.
python3 peces_cana.py lisa robalo vieja -> ../../rec/peces_cana.glb. Tiene que decir «abiertas 0»."""
import numpy as np, math, sys, bpy, io
from scipy.interpolate import PchipInterpolator as C
from scipy.ndimage import gaussian_filter as gf, map_coordinates as mc
A=np.asarray; PI=math.pi; TW,TH=2048,2048; FIN=.905   # hasta dónde llega el cuerpo en la textura
S=A([0,.012,.03,.06,.10,.16,.24,.34,.46,.58,.70,.80,.86,.90])
F=dict(
 lisa=dict(u=[.020,.034,.045,.056,.066,.076,.086,.094,.095,.086,.066,.049,.044,.043],d=[.014,.026,.037,.051,.066,.082,.097,.106,.106,.093,.068,.049,.044,.043],g=[.016,.032,.044,.056,.066,.074,.080,.081,.076,.062,.042,.025,.017,.012],
  boca=(.040,-.004,-.014),ojo=(.082,.014,.0190),op=.225,cola='horca',esc=.0225),
 robalo=dict(u=[.005,.012,.020,.031,.044,.064,.092,.110,.108,.092,.066,.048,.043,.042],d=[.014,.022,.031,.042,.054,.069,.084,.094,.093,.080,.060,.045,.041,.040],g=[.006,.015,.022,.031,.040,.050,.060,.066,.064,.053,.036,.021,.014,.010],
  boca=(.122,.004,-.026),ojo=(.136,.022,.0180),op=.285,cola='horca',esc=.0125),
 sama=dict(u=[.006,.028,.048,.077,.110,.150,.180,.187,.172,.140,.094,.060,.051,.048],d=[.010,.022,.032,.046,.064,.090,.114,.129,.128,.108,.074,.049,.046,.045],g=[.006,.018,.028,.040,.051,.062,.069,.070,.064,.050,.030,.016,.011,.007],
  boca=(.080,-.014,-.040),ojo=(.128,.052,.0235),op=.262,cola='horca',esc=.0185),
 mero=dict(u=[.016,.034,.050,.073,.100,.130,.153,.160,.150,.128,.097,.073,.068,.066],d=[.026,.044,.058,.077,.098,.120,.137,.141,.132,.112,.081,.061,.057,.056],g=[.016,.034,.047,.062,.077,.090,.098,.096,.084,.064,.040,.022,.015,.010],
  boca=(.118,-.004,-.052),ojo=(.128,.048,.0205),op=.285,cola='abanico',esc=.0100),
 vieja=dict(u=[.024,.046,.064,.089,.114,.137,.151,.153,.142,.120,.091,.071,.066,.064],d=[.022,.040,.054,.074,.096,.115,.129,.131,.120,.100,.076,.061,.058,.057],g=[.016,.030,.040,.051,.062,.070,.075,.072,.062,.048,.030,.018,.012,.008],
  boca=(.034,-.004,-.012),ojo=(.128,.050,.0170),op=.255,cola='corta',esc=.0320),
 caballa=dict(u=[.004,.014,.024,.038,.052,.067,.081,.090,.088,.071,.044,.021,.014,.012],d=[.005,.014,.023,.036,.049,.063,.078,.088,.087,.070,.043,.021,.014,.012],g=[.004,.011,.019,.029,.040,.052,.063,.069,.065,.050,.029,.013,.009,.006],
  boca=(.092,-.004,-.018),ojo=(.112,.014,.0165),op=.215,cola='luna',esc=0))
def hexa(h): return A([int(h[i:i+2],16)/255 for i in(1,3,5)])
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); mez=lambda a,b,k:a+(b-a)*k[...,None]
def ruido(n,sx,sy,sem):
    r=np.random.default_rng(sem).normal(size=(TH//2,TW)); q=gf(r,(sy,sx),mode='nearest'); return q/q.std()
def curvas(f): return [C(S,f[k]) for k in 'udg']
# ---- el costado, punto a punto: x a lo largo, a el ángulo (de lomo, PI/2, a vientre, -PI/2)
def lienzo(f):
    u,d,g=curvas(f); x=(np.arange(TW)+.5)/TW*FIN; v=(np.arange(TH//2)+.5)/(TH//2); a=PI/2-v*PI; X,A_=np.meshgrid(x,a); U,D,G=[c(x)[None] for c in(u,d,g)]
    Y=np.where(A_>0,U,D)*np.sin(A_); ra=np.sqrt((np.where(A_>0,U,D)*np.cos(A_))**2+(G*np.sin(A_))**2); arco=np.cumsum(ra,0)*(PI/(TH//2)); arco-=arco[TH//4][None]; return X,A_,Y,arco,ra*PI/(TH//2)
def segm(X,Y,P):
    m=np.full(X.shape,9.); t0=np.zeros(X.shape); L=0
    for (a,b),(c,d) in zip(P,P[1:]):
        l=math.hypot(c-a,d-b); t=np.clip(((X-a)*(c-a)+(Y-b)*(d-b))/l**2,0,1); q=np.hypot(X-a-t*(c-a),Y-b-t*(d-b)); k=q<m; m=np.where(k,q,m); t0=np.where(k,L+t*l,t0); L+=l
    return m,t0/L
def escamas(X,B,c):
    """tejado de escamas: la de delante tapa a la de detrás. Devuelve altura (0-1), borde (0-1) y un número por escama"""
    dx,dy=c*.62,c*.92; r=c*.66; h=np.zeros(X.shape); bo=np.zeros(X.shape); idd=np.zeros(X.shape); hecho=np.zeros(X.shape,bool); i0=np.floor(X/dx).astype(int)
    for k in range(-2,3):
        i=i0+k; of=(i%2)*.5; j=np.round(B/dy-of); q=np.hypot((X-i*dx)*1.0,(B-(j+of)*dy)*1.08)/r; ok=(q<1)&~hecho; h=np.where(ok,.25+.75*q**1.6*(X>i*dx-.2*c),h); bo=np.where(ok,sm(.80,.97,q),bo); idd=np.where(ok,np.modf(np.abs(np.sin(i*12.9898+j*78.233)*43758.5))[0],idd); hecho|=ok
    return h,bo,idd
def pinta(e):
    f=F[e]; X,An,Y,B,da=lienzo(f); u,d,g=curvas(f); nU=np.where(An>0,Y/np.maximum(u(X[0])[None],1e-4),Y/np.maximum(d(X[0])[None],1e-4)); xm,y0,y1=f['boca']; xe,ye,re=f['ojo']; sem=abs(hash_(e))
    n1,n2,n3=ruido(0,40,40,sem),ruido(0,12,12,sem+1),ruido(0,3,3,sem+2); H=np.zeros(X.shape)
    # agalla: la tapa sobresale y acaba en un canto; delante, el preopérculo
    xo=f['op']+.004*n1*.4-.062*np.abs(nU+.12)**2.3-.010*(nU>.1)*(nU-.1); t=X-xo; H+=.0070*sm(.0025,-.0018,t)*sm(-.12,-.01,t)*sm(1.02,.80,np.abs(nU)); agalla=np.exp(-((t-.0022)/.0026)**2)*sm(1.0,.75,np.abs(nU))
    t2=X-(xo-.070-.014*np.cos(nU*2)); pre=np.exp(-((t2)/.0030)**2)*sm(.62,.40,np.abs(nU+.18)); H+=.0030*sm(.002,-.002,t2)*sm(-.04,-.004,t2)*sm(.62,.40,np.abs(nU+.18))
    # boca: comisura, labios y quijada
    P=[(0,y0+.0),(xm*.35,y0+(y1-y0)*.18),(xm*.75,y0+(y1-y0)*.66),(xm,y1)]; m,tm=segm(X,Y,P); lab=1.-tm*.35; H+=.0052*np.exp(-((m-.0095)/.0060)**2)*lab*sm(xm+.008,xm-.012,X); H-=.0105*np.exp(-(m/.0026)**2); boca=np.exp(-(m/.0021)**2)
    mx=np.exp(-(((X-xm*.80)/(xm*.28))**2+((Y-(y0+(y1-y0)*.72+.007))/.0085)**2)); H+=.0050*mx*(1 if e!='vieja' else 0)
    # cuenca del ojo, ventana de la nariz, línea del costado
    q=np.hypot(X-xe,Y-ye)/re; H+=.0040*np.exp(-((q-1.20)/.16)**2)-.004*sm(1.1,.75,q); na=[np.hypot((X-xe*.50-k*.014)/.0040,(Y-ye*.86-k*.0035-(.006 if e!='mero' else .010))/.0028) for k in(0,1)]; nar=sum(np.exp(-k**2) for k in na); H-=.0028*nar
    yl=C([.24,.40,.60,.80,.90],A([.52,.56,.42,.12,.02])*A([float(u(k)) for k in(.24,.40,.60,.80,.90)]))(np.clip(X[0],.24,.90))[None]; ll=np.exp(-((Y-yl)/.0016)**2)*(X>.25); H+=.0008*ll*(.5+.5*np.sin(X*900))
    cue=sm(-.004,.030,t)   # 1 en el cuerpo, 0 en la cabeza
    if f['esc']:
        h,bo,idd=escamas(X+.0008*n2,B+.0008*n1,f['esc']); kc=cue*sm(.905,.84,X)*sm(1.,.93,np.abs(nU))+(1-cue)*(.45*sm(xe+.02,xe+.07,X) if e!='vieja' else .8*sm(xe+.01,xe+.05,X)); Hf=.0016*(f['esc']/.02)**.6*h*kc
    else: h=bo=idd=np.zeros(X.shape); kc=cue*0; Hf=.00016*n3
    Hf=Hf+.00022*n3*(1-cue)+.0004*n2*(1-cue)
    col=np.zeros(X.shape+(3,)); lomo=sm(-.05,.85,nU+.10*n1*.5); ven=sm(-.35,-.95,nU+.06*n1); P_=lambda *c:[hexa(k) for k in c]
    if e=='sama':
        a,b,c,o=P_('#b2432f','#e0785c','#f7ddcf','#7d2a20'); col=mez(np.broadcast_to(b,X.shape+(3,)),a,lomo); col=mez(col,c,ven*.95); col=mez(col,hexa('#f2a58a'),bo*.0+sm(.2,-.4,nU)*.35); col=mez(col,o,bo*kc*.42); col*=(1+.16*(idd-.5)*kc)[...,None]; pu=np.exp(-(((np.modf(X/.030+.5*(np.round(Y/.028)%2))[0]-.5)*.030/.0030)**2+((Y/.028-np.round(Y/.028))*.028/.0026)**2))*sm(.0,.4,nU)*cue; col=mez(col,hexa('#8fc0e0'),pu*.62); col=mez(col,hexa('#c4523a'),(1-cue)*sm(.35,.95,nU)*.5); col=mez(col,hexa('#e9b06a'),sm(.55,.0,np.abs(nU+.05))*(1-cue)*.30)
    if e=='mero':
        a,b,c,o=P_('#8a6643','#b8946a','#e2cfb0','#4a2f20'); col=mez(np.broadcast_to(b,X.shape+(3,)),a,lomo*.85); col=mez(col,c,ven); ba=np.zeros(X.shape)
        for k,(xc,w) in enumerate(((.33,.030),(.45,.034),(.57,.032),(.69,.028),(.79,.018))): o2=.012*n1+.010*np.sin(Y*34+k*2); ba=np.maximum(ba,sm(w,w*.45,np.abs(X-xc+o2-.10*(nU*.12)))*sm(-.85,-.25,nU+.2*n1*.4))
        man=sm(.5,1.3,n2*.7+n1*.6); col=mez(col,o,ba*.80); col=mez(col,hexa('#efe0c2'),sm(.7,1.5,-n2*.8+n1*.3)*.40*(1-ba)); col=mez(col,o,man*.30); m1,_=segm(X,Y,[(.015,.012),(xe,ye),(.235,.128)]); col=mez(col,o,sm(.017,.007,m1)*.85); si=sm(.024,.012,np.hypot((X-.815)*1.0,(Y-.062)*.9)); col=mez(col,hexa('#17120e'),si); rp=np.random.default_rng(3); pt=np.max([sm(1.25,.6,np.hypot(X-xe-math.cos(w)*k,Y-ye-math.sin(w)*k)/z) for w,k,z in((q*2*PI/9+rp.uniform(-.22,.22),re*rp.uniform(1.62,2.1),rp.uniform(.0020,.0034)) for q in range(9))],0); col=mez(col,hexa('#20140e'),pt*.8); col*=(1-.22*bo*kc)[...,None]; col*=(1+.10*(idd-.5)*kc)[...,None]
    if e=='lisa':
        a,b,c,o=P_('#4c5a58','#a8b2ac','#f0efe6','#39433f'); col=mez(np.broadcast_to(b,X.shape+(3,)),a,sm(.05,.80,nU+.05*n1)); col=mez(col,hexa('#8f8a64'),np.exp(-((nU-.42)/.18)**2)*.35); col=mez(col,c,sm(-.15,-.75,nU)); fr=np.zeros(X.shape)
        for k in range(7): yy=.066-.0162*k; fr=np.maximum(fr,sm(.0044,.0014,np.abs(Y-yy*(1-.35*sm(.45,.9,X))))*(1-.09*k))
        col=mez(col,hexa('#3f4a47'),fr*cue*.62); col=mez(col,o,bo*kc*.28); col*=(1+.14*(idd-.5)*kc)[...,None]; col=mez(col,hexa('#c8a95a'),sm(.05,.02,np.hypot(X-.19,Y-.0))*.30*(1-cue))
    if e=='robalo':
        a,b,c=P_('#565a3c','#b9b692','#f3efe0'); col=mez(np.broadcast_to(b,X.shape+(3,)),a,sm(.10,.72,nU+.06*n1)); col=mez(col,hexa('#c6a63e'),np.exp(-((nU-.34)/.20)**2)*.30); col=mez(col,c,sm(.05,-.55,nU)); col=mez(col,hexa('#4a4a38'),bo*kc*.22); col*=(1+.10*(idd-.5)*kc)[...,None]
        col=mez(col,hexa('#14130f'),sm(.0066,.0036,np.abs(Y-yl))*sm(.262,.292,X)*.95); col=mez(col,hexa('#8d7f45'),sm(.3,1.3,n2)*(1-cue)*sm(-.2,.3,nU)*.25)
    if e=='vieja':
        a,b,c,o=P_('#1f7f7c','#38a99a','#9ed8c8','#a8527a'); col=mez(np.broadcast_to(b,X.shape+(3,)),a,lomo); col=mez(col,c,ven*.8); col=mez(col,o,bo*kc*.62); col=mez(col,hexa('#5cc0c8'),(1-bo)*kc*.25*idd); col*=(1+.14*(idd-.5)*kc)[...,None]
        for yy,xx in(([(.0,-.018),(.06,-.030),(.13,-.022),(.20,-.030)],1),([(.02,.020),(xe-.02,ye-.016),(xe+.03,ye-.012),(.215,.030)],1),([(xe+.02,ye+.012),(.21,.085)],1)): m1,tr=segm(X+.004*n2*.4,Y+.0016*n2+.003*n1*.5,yy); an_=np.clip(np.sin(np.clip(tr,.02,.98)*PI),0,1)**.55; col=mez(col,hexa('#e8895e'),sm(1.,.55,m1/(.0092*an_+1e-4))*.82*(1-cue))
        col=mez(col,hexa('#f4c62e'),sm(.017,.011,np.hypot(X-(f['op']-.012),(Y-.088)))); col=mez(col,hexa('#f4d06a'),sm(.030,.015,np.hypot((X-.875)*.8,Y*.55))*.9); pi=sm(.034,.026,X)*sm(.022,.016,np.abs(Y-y0+.002)); col=mez(col,hexa('#e9e2cf'),pi)
    if e=='caballa':
        a,b,c=P_('#1f4a5e','#a9bcc0','#f1f3ee'); k=sm(.12,.62,nU+.05*n1); col=mez(np.broadcast_to(b,X.shape+(3,)),a,k); col=mez(col,hexa('#4f93a0'),np.exp(-((nU-.34)/.16)**2)*.6); col=mez(col,c,sm(.15,-.55,nU)); pu=np.zeros(X.shape); r=np.random.default_rng(5)
        for fila,yy in enumerate((.32,.06,-.20)):
            for j in range(13): xc=.27+j*.046+(fila%2)*.022+r.uniform(-.011,.011); yc=yy*float(u(min(xc,.88)) if yy>0 else d(min(xc,.88)))+r.uniform(-.008,.008); z=r.uniform(.55,1.05); pu=np.maximum(pu,sm(1.3,.55,np.hypot((X-xc)/(.0088*z),(Y-yc)/(.0066*z)))*r.uniform(.55,1.))
        col=mez(col,hexa('#c99a35'),pu*cue*.82); col=mez(col,hexa('#d8c078'),np.exp(-((Y-yl)/.0030)**2)*cue*.55); col*=(1+.035*n3)[...,None]
    kc_=sm(.835,.900,X+.006*n1+.010*np.sin(Y*330)*.35); col=mez(col,hexa(ALE[e][0])*.55+hexa(ALE[e][1])*.45,kc_*.85); Hf=Hf*(1-kc_*.7)
    # agallas por dentro, boca, nariz, anillo del ojo
    col=mez(col,hexa('#5c1f1c'),np.clip(agalla*1.15,0,1)*.88); col=mez(col,hexa('#3a1713'),boca*.9); col=mez(col,hexa('#22110e'),np.clip(nar*1.2,0,1)*.85); col*=(1-.28*pre)[...,None]; col=mez(col,hexa('#2a1814'),np.exp(-((q-1.06)/.07)**2)*.7); col*=(1+.030*n1+.025*n2)[...,None]
    return np.clip(col,0,1),H,Hf,X,da
def hash_(s):
    h=7
    for c in s: h=(h*131+ord(c))%100003
    return h
# ---- las aletas, cada una en su cuadro de la mitad de abajo: a lo ancho la base y a lo alto los radios
CUA=dict(dorsal=(0,.5,.5,.25),anal=(.5,.5,.25,.25),cola=(0,.75,.5,.25),pecho=(.5,.75,.25,.25),ojo=(.75,.75,.125,.125),chica=(.75,.5,.25,.25))   # x, y, ancho, alto
ALE=dict(lisa=('#6d7672','#a9ada0','#3d4644'),robalo=('#8c8243','#d8bb4c','#4d4b2f'),sama=('#d2462f','#f0936a','#8f2a1e'),mero=('#6a4a30','#b98f5c','#2f1e14'),vieja=('#2a8f94','#e8a07a','#cf5f7a'),caballa=('#3c5560','#9fb0ac','#22343c'))
RAD=dict(dorsal=22,anal=11,cola=26,pecho=15,chica=7)
def aletas(e,col,H):
    a,b,c=[hexa(k) for k in ALE[e]]; r=np.random.default_rng(hash_(e)+9)
    for n,(x,y,w,h) in CUA.items():
        X0,Y0,W,Hh=int(x*TW),int(y*TH),int(w*TW),int(h*TH); t,q=np.meshgrid((np.arange(W)+.5)/W,(np.arange(Hh)+.5)/Hh)   # q=0, base; q=1, punta
        if n=='ojo':
            p=np.hypot(t-.5,q-.5)*2; an=np.arctan2(q-.5,t-.5); iris=dict(lisa='#c9c2a0',robalo='#d6b548',sama='#d8502c',mero='#b0793a',vieja='#e0774a',caballa='#d9d3a4')[e]; k=np.broadcast_to(hexa(iris),p.shape+(3,)).copy(); k*=(1+.16*np.sin(an*37+3*np.sin(an*5))*sm(.9,.6,p))[...,None]; k=mez(k,hexa('#f2d68c'),np.exp(-((p-.56)/.05)**2)*.8); k=mez(k,hexa('#1b0f0b'),sm(.86,.97,p)); k=mez(k,hexa('#060607'),sm(.52,.47,np.hypot((t-.5)*1.92,(q-.5)*2.08))); col[Y0:Y0+Hh,X0:X0+W]=k; continue
        nr=RAD[n]; z=t*nr-.5; ra=np.abs(z-np.round(z)); ray=sm(.20,.06,ra*(1+.0*q)); fino=np.abs(np.modf(z*2+.25)[0]-.5)*2; ray=np.maximum(ray*sm(1.05,.5,q),sm(.35,.12,np.abs(np.modf(np.abs(z)*2)[0]-.5))*.6*sm(.45,.9,q)); an=.5+.5*np.sin(q*70+np.round(z)*2); nu=gf(r.normal(size=t.shape),9); nu/=nu.std()
        k=mez(np.broadcast_to(b,t.shape+(3,)),a,np.clip(.55*ray+.45*sm(.55,0,q)+.10*nu,0,1)); k=mez(k,c,sm(.86,1.,q+.02*nu)*.65); k*=(1-.12*an*ray)[...,None]
        if e=='mero': k=mez(k,hexa('#3a2517'),sm(.5,1.4,nu)*.55); k=mez(k,hexa('#e0b45a'),sm(.95,1.,q)*.7 if n=='dorsal' else np.zeros(t.shape))
        if e=='vieja' and n=='cola': k=mez(k,hexa('#f1b04a'),np.exp(-((q-.62-.22*(2*t-1)**2)/.13)**2)*.85); k=mez(k,hexa('#d9577c'),sm(.80,.95,np.abs(2*t-1))*.7)
        if e=='sama' and n in('dorsal','cola'): k=mez(k,hexa('#f3b75a'),np.exp(-((q-.55)/.16)**2)*.35)
        col[Y0:Y0+Hh,X0:X0+W]=k; H[Y0:Y0+Hh,X0:X0+W]=.0012*ray
def texturas(e):
    c,H,Hf,X,da=pinta(e); col=np.zeros((TH,TW,3)); HH=np.zeros((TH,TW)); col[:TH//2]=c; HH[:TH//2]=H+Hf; aletas(e,col,HH); dx=FIN/TW; gx=np.gradient(HH,axis=1)/dx; gy=np.zeros(HH.shape); gy[:TH//2]=np.gradient(HH[:TH//2],axis=0)/np.maximum(da,2e-5); gx[TH//2:]*=.25; gy[TH//2:]=np.gradient(HH[TH//2:],axis=0)/(dx*4)
    k=1.15; n=np.stack([-gx*k,gy*k,np.ones(HH.shape)],-1); n[...,:2]=np.clip(n[...,:2],-1.6,1.6); n/=np.linalg.norm(n,axis=-1,keepdims=True); return col,n*.5+.5,gf(H,(9,7),mode='nearest')
# ---- la malla
class Pieza:
    def __init__(s): s.V=[];s.F=[];s.U=[];s.n=0;s.abiertas=0
    def mete(s,V,F,U):
        V=A(V,float);F=[tuple(int(i) for i in f) for f in F]; e={}
        for f in F:
            for a,b in zip(f,f[1:]+f[:1]): k=(min(a,b),max(a,b)); e[k]=e.get(k,0)+1
        s.abiertas+=sum(1 for v in e.values() if v!=2); s.V.append(V); s.F+=[tuple(i+s.n for i in f) for f in F]; s.U+=U; s.n+=len(V)
def cuerpo(P,e,H):
    f=F[e]; u,d,g=curvas(f); s=np.r_[.0015,.006,np.linspace(.012,.30,54),np.linspace(.31,FIN-.004,40)[0:]]; na=44; th=np.linspace(0,2*PI,na,endpoint=False)+PI/2; n=len(s); V=[]; uv=[]
    for x in s:
        for t in th:
            a=t%(2*PI); a=a-2*PI if a>PI else a; z=1 if math.cos(a)>=0 else -1; al=math.asin(max(-1,min(1,math.sin(a)))); r=u(x) if al>0 else d(x); y=r*math.sin(al); zz=z*g(x)*abs(math.cos(al))**.88*(1 if x<.862 else max(.10,1-((x-.862)/.040)**2)**.5); v=(PI/2-al)/PI; h=float(mc(H,[[v*(TH//2)-.5],[x/FIN*TW-.5]],order=1,mode='nearest')[0]); N=A([0,math.sin(al)/max(r,1e-3),math.cos(al)*z/max(float(g(x)),1e-3)]); N/=np.linalg.norm(N); V.append(A([x,y,zz])+N*h); uv.append((x/FIN,v*.5))
    q=lambda i,j:i*na+j%na; Fc=[];U=[]
    # la costura del lomo y del vientre no se parte: las dos bandas usan el mismo costado de la textura
    for i in range(n-1):
        for j in range(na): f4=(q(i,j),q(i+1,j),q(i+1,j+1),q(i,j+1)); Fc.append(f4); U.append([uv[k] for k in f4])
    k0=len(V); y0=f['boca'][1]; V.append(A([-.0010,y0*.5,0])); V.append(A([FIN,0,0]))
    for j in range(na): Fc.append((k0,q(0,j),q(0,j+1))); U.append([(0,.25),uv[q(0,j)],uv[q(0,j+1)]]); Fc.append((k0+1,q(n-1,j+1),q(n-1,j))); U.append([(1,.25),uv[q(n-1,j+1)],uv[q(n-1,j)]])
    P.mete(V,Fc,U)
def hoja(P,G,cua,gr0,gr1=.0007,uv=None):
    """aleta cerrada: G[i][j], i de la base (0) a la punta, j a lo ancho; gruesa en la base y fina en la punta"""
    G=A(G,float); n,m=G.shape[:2]; N=np.cross(np.gradient(G,axis=1),np.gradient(G,axis=0)); N/=np.maximum(np.linalg.norm(N,axis=-1,keepdims=True),1e-9); e=(gr0+(gr1-gr0)*np.linspace(0,1,n)**.6)[:,None,None]; V=np.r_[(G+N*e).reshape(-1,3),(G-N*e).reshape(-1,3)]; k=n*m; x,y,w,h=CUA[cua]; q=lambda i,j:i*m+j; t=lambda i,j:(x+w*(.01+.98*j/(m-1)),y+h*(.01+.98*i/(n-1))); Fc=[];U=[]
    for i in range(n-1):
        for j in range(m-1): c=[(i,j),(i,j+1),(i+1,j+1),(i+1,j)]; Fc.append(tuple(q(*p) for p in c)); U.append([t(*p) for p in c]); c=c[::-1]; Fc.append(tuple(k+q(*p) for p in c)); U.append([t(*p) for p in c])
    bo=[(0,j) for j in range(m)]+[(i,m-1) for i in range(1,n)]+[(n-1,j) for j in range(m-2,-1,-1)]+[(i,0) for i in range(n-2,0,-1)]
    for a,b in zip(bo,bo[1:]+bo[:1]): Fc.append((q(*b),q(*a),k+q(*a),k+q(*b))); U.append([t(*b),t(*a),t(*a),t(*b)])
    P.mete(V,Fc,U)
def vela(P,e,x0,x1,alt,cua,sg,caida,puas=0,nr=None,onda=.004):
    """aleta de canto: del lomo (sg=1) o del vientre (-1). alt: altura según 0-1; puas: hasta dónde son espinas"""
    f=F[e]; u,d,_=curvas(f); r=u if sg>0 else d; nr=nr or RAD[cua]; m=nr*4+1; t=np.linspace(0,1,m); a=C(np.linspace(0,1,len(alt)),alt)(t); z=t*nr-.5; pico=np.abs(np.cos(z*PI)); a=a*np.where(t<puas,.70+.30*pico**1.5,.955+.045*pico); X=x0+(x1-x0)*t; n=7; G=[]
    for i in range(n): k=i/(n-1); G.append([(X[j]+caida*k*a[j]*(.5+.5*k),sg*(float(r(X[j]))*.965-.004+a[j]*k),onda*math.sin(j*.55+k*2.)*k) for j in range(m)])
    hoja(P,G if sg>0 else [g[::-1] for g in G],cua,.0042)
def cola(P,e):
    f=F[e]; u,d,_=curvas(f); m=RAD['cola']*2+1; q=np.linspace(-1,1,m); ab=np.abs(q); x,y={'horca':(.972+.058*ab**1.7,.150*q),'abanico':(1.0-.034*ab**2.2,.112*q*(1-.05*ab**4)),'corta':(.978+.034*ab**3,.118*q),'luna':(.915+.125*ab**1.25,.172*q)}[f['cola']]; x=x-.006*np.abs(np.sin(np.linspace(0,RAD['cola']*PI,m)))*(ab<.95); xb=.862; h=np.where(q>0,float(u(xb)),float(d(xb)))*.93; n=9; G=[]
    for i in range(n): k=i/(n-1); G.append([(xb+(x[j]-xb)*k,h[j]*q[j]*(1-k)+y[j]*k**1.12,.0035*math.sin(j*.5+k*3)*k) for j in range(m)])
    hoja(P,[g[::-1] for g in G],'cola',.0062,.0008)
def par(P,e,x,yk,largo,ancho,cua,ang,abre,base):
    """aletas de los lados (pecho y vientre): abanico plegado hacia atrás"""
    f=F[e]; u,d,g=curvas(f); nr=RAD[cua]; m=nr*2+1
    for z in(1,-1):
        G=[]; n=6
        for i in range(n):
            k=i/(n-1); fila=[]
            for j in range(m):
                t=j/(m-1); al=math.radians(ang+(t-.5)*ancho); L=largo*(.72+.28*math.sin(PI*min(1,t*.85+.22)))*(.975+.025*abs(math.cos((t*nr-.5)*PI))); yy=yk*(float(u(x)) if yk>0 else float(d(x))); yb=yy+(t-.5)*base; al0=math.asin(max(-1,min(1,yb/(float(u(x)) if yb>0 else float(d(x)))))); zb=float(g(x))*abs(math.cos(al0))**.88-.004
                fila.append((x+.006*t+L*k*math.cos(al),yb+L*k*math.sin(al),z*(zb+L*k*math.sin(math.radians(abre))*(1-.25*k)+.003*math.sin(j*.9+k*3)*k)))
            G.append(fila)
        hoja(P,G if z>0 else [q[::-1] for q in G],cua,.0034)
def ojos(P,e,H):
    f=F[e]; u,d,g=curvas(f); xe,ye,re=f['ojo']; al=math.asin(ye/float(u(xe))); X,Y,W,Hh=CUA['ojo']; na=28; an=np.linspace(0,2*PI,na,endpoint=False); pf=[(1.02,-.42),(1.0,.02),(.90,.17),(.70,.31),(.44,.40),(.18,.44)]
    for z in(1,-1):
        o=A([xe,ye,z*(float(g(xe))*math.cos(al)**.88+.0002)]); dg=float(g(xe+.01)-g(xe-.01))/.02; N=A([-dg*.6,math.sin(al)*.55,z]); N/=np.linalg.norm(N); T=np.cross([0,1,0],N); T/=np.linalg.norm(T); B=np.cross(N,T); V=[];uv=[]
        for r,h in pf:
            for a in an: V.append(o+(T*math.cos(a)+B*math.sin(a))*re*r+N*re*h); rr=min(r,1)*.49; uv.append((X+W*(.5+rr*math.cos(a)),Y+Hh*(.5+rr*math.sin(a))))
        n=len(pf); q=lambda i,j:i*na+j%na; Fc=[];U=[]
        for i in range(n-1):
            for j in range(na): c=(q(i,j),q(i,j+1),q(i+1,j+1),q(i+1,j)); Fc.append(c);U.append([uv[k] for k in c])
        k=len(V); V+= [o+N*re*.455,o-N*re*.45]
        for j in range(na): Fc.append((k,q(n-1,j),q(n-1,j+1)));U.append([(X+W*.5,Y+Hh*.5),uv[q(n-1,j)],uv[q(n-1,j+1)]]);Fc.append((k+1,q(0,j+1),q(0,j)));U.append([(X+W*.5,Y+Hh*.99),uv[q(0,j+1)],uv[q(0,j)]])
        P.mete(V,Fc,U)
def pez(e):
    col,nor,H=texturas(e); P=Pieza(); cuerpo(P,e,H); ojos(P,e,H); cola(P,e)
    if e=='sama': vela(P,e,.262,.800,[.030,.062,.078,.076,.066,.056,.054,.062,.050],'dorsal',1,.55,.58); vela(P,e,.625,.800,[.020,.056,.078,.052,.022],'anal',-1,.62,.25); par(P,e,.272,-.28,.215,34,'pecho',-9,17,.040); par(P,e,.300,-.90,.120,30,'chica',-26,8,.012)
    if e=='mero': vela(P,e,.275,.830,[.026,.058,.064,.058,.052,.056,.070,.074,.040],'dorsal',1,.45,.56); vela(P,e,.655,.825,[.018,.050,.070,.066,.030],'anal',-1,.45,.2); par(P,e,.292,-.34,.165,62,'pecho',-6,20,.052); par(P,e,.310,-.90,.105,36,'chica',-24,9,.014)
    if e=='lisa':
        vela(P,e,.440,.540,[.060,.082,.066,.042,.016],'chica',1,.75,1.); vela(P,e,.655,.765,[.050,.082,.066,.046,.030,.022],'dorsal',1,.60,.1); vela(P,e,.630,.760,[.030,.078,.068,.048,.030,.022],'anal',-1,.60,.15); par(P,e,.240,.30,.150,26,'pecho',6,14,.032); par(P,e,.385,-.92,.100,30,'chica',-16,8,.012)
    if e=='robalo':
        vela(P,e,.345,.490,[.040,.108,.124,.104,.078,.050,.020],'dorsal',1,.55,1.,8); vela(P,e,.545,.690,[.030,.094,.084,.066,.050,.040],'anal',1,.60,.12); vela(P,e,.640,.735,[.030,.100,.078,.054,.038],'anal',-1,.60,.45); par(P,e,.295,-.34,.118,40,'pecho',-10,15,.030); par(P,e,.330,-.90,.112,28,'chica',-20,8,.012)
    if e=='vieja': vela(P,e,.262,.845,[.030,.040,.042,.042,.042,.043,.044,.044,.034],'dorsal',1,.40,.5); vela(P,e,.575,.835,[.018,.034,.038,.038,.028],'anal',-1,.40,.2); par(P,e,.265,-.22,.165,48,'pecho',4,18,.044); par(P,e,.300,-.90,.095,30,'chica',-24,8,.012)
    if e=='caballa':
        vela(P,e,.262,.475,[.020,.052,.050,.042,.032,.022,.010],'dorsal',1,.45,1.,14); vela(P,e,.500,.600,[.012,.070,.052,.030,.016,.008],'anal',1,.90,0.); vela(P,e,.530,.625,[.012,.066,.050,.028,.014,.008],'anal',-1,.90,0.); par(P,e,.228,-.05,.120,26,'pecho',-7,12,.026); par(P,e,.262,-.88,.060,26,'chica',-20,6,.010)
        for sg in(1,-1):
            for k in range(8):
                x=.640+k*.0275; vela(P,e,x,x+.017,[.010,.016,.006],'chica',sg,1.25,0.,3,0.)
    return P,col,nor
def imagen(n,a,datos):
    h,w=a.shape[:2]; im=bpy.data.images.new(n,w,h,alpha=False); q=np.ones((h,w,4),'f4'); q[...,:3]=a[::-1]
    if datos: im.colorspace_settings.name='Non-Color'
    im.pixels.foreach_set(q.ravel()); im.pack(); return im
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True); L=[k for k in F if len(sys.argv)<2 or k in sys.argv[1:]]; ab=0
    for i,e in enumerate(L):
        P,col,nor=pez(e); V=np.concatenate(P.V); V[:,0]-=.5; me=bpy.data.meshes.new(e); me.from_pydata([tuple(v) for v in V],[],P.F); lu=me.uv_layers.new(name='UV'); lu.data.foreach_set('uv',np.concatenate([A(u,float) for u in P.U]).ravel()*np.tile([1,-1],sum(len(u) for u in P.U))+np.tile([0,1],sum(len(u) for u in P.U))); me.validate(); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); me.update(); o=bpy.data.objects.new(e,me); bpy.context.scene.collection.objects.link(o)
        m=bpy.data.materials.new(e); m.use_nodes=True; nt=m.node_tree; bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); bs.inputs['Roughness'].default_value=.35; t1=nt.nodes.new('ShaderNodeTexImage'); t1.image=imagen(e+'_color',col,False); t2=nt.nodes.new('ShaderNodeTexImage'); t2.image=imagen(e+'_relieve',nor,True); nm=nt.nodes.new('ShaderNodeNormalMap'); nt.links.new(t1.outputs[0],bs.inputs['Base Color']); nt.links.new(t2.outputs[0],nm.inputs['Color']); nt.links.new(nm.outputs[0],bs.inputs['Normal']); me.materials.append(m); ab+=P.abiertas; print(e,'caras',len(P.F),'abiertas',P.abiertas,flush=True)
        import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); print('   no selladas en Blender',sum(1 for q in bm.edges if len(q.link_faces)!=2)); bm.to_mesh(me); bm.free()
    bpy.ops.export_scene.gltf(filepath='../../rec/peces_cana.glb',export_format='GLB',export_yup=False,export_image_format='WEBP',export_image_quality=88,export_apply=True,export_tangents=False)
    bpy.ops.wm.save_as_mainfile(filepath='Peces de la caña.blend',compress=True)
    for im in bpy.data.images: im.scale(1024,1024)   # el del móvil, con la mitad de textura
    bpy.ops.export_scene.gltf(filepath='../../rec/peces_cana_m.glb',export_format='GLB',export_yup=False,export_image_format='WEBP',export_image_quality=86,export_apply=True)
    bpy.ops.wm.open_mainfile(filepath='Peces de la caña.blend')
    for i,o in enumerate(bpy.context.scene.objects): o.location=(0,0,-i*.5)
    bpy.ops.wm.save_as_mainfile(filepath='Peces de la caña.blend',compress=True); import os; print('abiertas',ab,round(os.path.getsize('../../rec/peces_cana.glb')/1e6,2),'MB')
