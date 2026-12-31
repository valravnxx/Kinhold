"""Lo que el juego necesita saber de la fragata para andar por ella: sale de las mismas medidas que el modelo. python3 choques.py destino.json"""
import json,sys
from barco import *
n=140;z0,z1=-17.4,17.6;Z_=np.linspace(z0,z1,n);r=lambda v,k=3:round(float(v),k);b=lambda *q:[r(v) for v in q]
class PP:   # para usar marco_en sin dibujar nada
    def en(s,*a,**k):
        class C:
            def __enter__(c):return s
            def __exit__(c,*a):pass
        return C()
Q=PP()
w1=lambda z:max(media_d(z,.05)-(.26 if ZA<z<ZP else .40),0) if -15.95<z<15.6 else 0      # la batería, y su combés
w2=lambda z:max(media(z,float(yr(z))+.95)-.40,0) if z<0 else max(media(z,float(yr(z))+.85)-.40,0)   # alcázar y castillo
suelo=lambda z,y:max(min(mp(z,y+.12),mp(z,y+.5),mp(z,y+1.4)),0)
y0,y1,ny=-2.6,5.3,46
D=dict(id='fragata',eslora=33.5,z0=z0,z1=z1,nz=n,y0=y0,y1=y1,ny=ny,manga=[[r(media(z,y)) if z>tz(y) else 0 for z in Z_] for y in np.linspace(y0,y1,ny)],cubierta=[[r(yd(z)),r(w1(z))] for z in Z_],alcazar=[r(w2(z)) for z in Z_],bajo=[r(suelo(z,YS)) if -9.8<z<7 else 0 for z in Z_],entre=[r(suelo(z,YE)) if -13<z<14.3 else 0 for z in Z_],
 estrecho=[r(max(mp(z,YS-.05),0)) if ZSB<z<6.8 else 0 for z in Z_],piso=YS,pisoEntre=YE,za=ZA,zp=ZP,meseta=MESETA,mec=MEC,palo=ZM,trin=ZT,mesana=ZZ,finPopa=-15.05,finProa=14.9,finCamara=-15.6,finBateria=14.7,finEntre=[-11.15,13.9],finBajo=[-9.1,5.35])
za_,ha=AMA['popa'];zp_,hp=AMA['proa'];xp,xq=media(za_,float(yr(za_))+HA)-.08,media(zp_,float(yr(zp_))+HC)-.08
D.update(amarras=[b(xp,float(yr(za_))+ha,za_),b(xq,float(yr(zp_))+hp,zp_)],ancla=b(*CANC),molinete=b(0,ymz,ZMO),palanca=b(BOMBA_[0],YS+1.12,BOMBA_[1]-.17),timon=dict(z=r(ZT0),in_=IN,alto=HY,punta=ZCT,pie=r(zeje(HY))),rueda=dict(y=r(YRU),z=ZPI,r=RRU,puno=.625),guardin=b(*GUA),serviola=b(CANC[0]+.05,YSE+.42,ZSE+.05),escoben=b(*ESCO[:3]),chimenea=b(CHI[0],float(yf(*CHI))+.80,CHI[1]),faroles={k:b(v[0],v[1]-.36,v[2]) for k,v in FAROLES.items()},popa=[b(FARP[0],FARP[1]+.32,FARP[2])]*2,
 bitacora=b(BIT[0],float(yq(*BIT))+.9,BIT[1]),cana=b(1.30,float(yq(1.30,-9.)),-9.),portal=b(XP0,YP0,YP1,GATE[0],GATE[1]),guia=r(YG),fogon=b(.32-.50,float(yc(.3,ZCO))+.72,ZCO),
 cab={k:[b(media(z,float(yd(z))+f+h)-(.185 if not f else .27),float(yd(z))+f+h,z) for z in Z] for k,Z,f,h in(('mayor',CABZ,0,.62),('trin',CABT,MEC,.36))},escotilla=b(*BOD),estiba=b(*(EST_C-A([0,.06,0]))),cabrestante=b(0,float(yc(0,ZCA)),ZCA),cable=b(ymz),
 vergas={k:dict(l=q['l'],y=q['y'],z=r(q['z']),dz=q['dz'],r=q['r'],p=q['p'],n=q['n'],ho=(.92,.90,.80)[q['n']]) for k,q in VER.items()},palos={k:dict(z=r(q['z']),r=q['r'],cof=q['cof'],rc=q['rc'],alto=q['alto'],mt=list(q['mt']),tg=list(q['tg']) if q['tg'] else None) for k,q in MA.items()},cangreja=dict(bot=list(CAN_['bot']),pico=list(CAN_['pico']),rm=.18),botalon=[b(*t0),b(*t1)],estay=[b(0,ESA,ZM+.32),b(*ESM)],flechaste=PASO_F,obenques={k:[[b(*u),b(*t)] for u,t in ((q,pies(k,1)[2]) for q in pies(k,1)[1])] for k in PALOS},burda=BUR,baupres=[b(*b0),b(*b1)],yb=r(ym),ymes=r(yq(0,ZZ)),ytrin=r(yf(0,ZT)))
# ---- estorbos. Cajas: x0, z0, x1, z1. Círculos: x, z, radio
def pieza(z,a=0):
    L=[]
    for s in(1,-1):o=sitio_canon(s,z,a);L.append(b(min(s*9,o[0]-s*.86),z-.48,max(s*9,o[0]-s*.86),z+.48))
    return L
def corre(L,dz):return [[q[0],r(q[1]+dz)]+([q[2],r(q[3]+dz)] if len(q)==4 else [q[2]]) for q in L]
pts=lambda Z:[b(x,Z,.11) for x in(-2.55,-.78,.78,2.55)]
cub=[b(-1.14,1.02,1.14,3.58),b(-.62,ZM-.42,.62,ZM)];cubc=[b(0,ZM,.36),b(0,ZCA,.58),b(TINA[0],TINA[1],.29),b(TINA[0]-.42,TINA[1]+.2,.15)]+pts(ZA+.02)+pts(ZP-.02)
for z in CANON_Z:
    if ZA<z<ZP:cub+=pieza(z)
alc=[b(LUC[0]-.10,LUC[2]-.12,LUC[1]+.10,LUC[3]+.12),b(-.50,ZZ-.42,.50,ZZ),b(-.40,BIT[1]-.24,.40,BIT[1]+.22),b(-.30,ZPI-.02,.30,ZPI+.62)]+sum([pieza(z,1) for z in CANON_A],[]);alcc=[b(0,ZZ,.27)]
cas=[b(-.56,ZP+.12,.56,ZP+.46),b(-.62,ZT-.42,.62,ZT),b(-1.12,ZMO-.26,1.12,ZMO+.26),b(-.55,ZBI-.2,.55,ZBI+.2),b(-.32,ZBI,.32,17)];casc=[b(0,ZT,.35),b(CHI[0],CHI[1],.22),b(1.5,11.,.15)]
bat=sum([pieza(z) for z in CANON_Z if z<ZA or z>ZP],[])
bat+=[b(-9,MAM-.06,.55,MAM+.06),b(1.25,MAM-.06,9,MAM+.06),b(1.27,-12.12,1.46,MAM),b(XCA-.58,-13.64,XCA+.58,-12.70),b(-.92,-15.9,9,-15.18),b(.32-.60,ZCO-.54,.32+.62,ZCO+.54),b(.08,10.16,.50,10.62),b(.62,13.10,2.40,13.92),b(-9,13.06,-1.02,14.24),b(-.30,12.6,.30,17)]
batc=[b(0,ZZ,.30),b(0,ZT,.35),b(XCA-.02,-13.95,.24),b(-1.35,-12.55,.24),b(XCA-.05,-12.37,.19),b(GUB[0],GUB[1],.05),b(-GUB[0],GUB[1],.05)]
d=YCM-MU.YCAM
with marco_en(Q,d,-6.05):xl=-(min(mp(-8.55,.78),mp(-9.45,.41)+.42)-.96);an=math.atan2(mp(-7.6,.86)-mp(-9.4,.86),1.8);bat+=corre([b(-9,-9.60,xl+.40+.9*abs(math.sin(an)),-8.55),b(-9,-8.55,xl+.42,-7.52)],-6.05)
with marco_en(Q,d,-4.86):xa=-(min(mp(-7.12,.56),mp(-7.47,1.26),mp(-7.12,1.26))-.33);bat+=corre([b(-9,-7.56,xa+.28,-6.68)],-4.86)
x=min(mp(-14.86,YCM+.03),mp(-13.86,YCM+.93),mp(-14.86,YCM+.88))-.24;bat+=[b(x-.40,-14.92,9,-13.80)]
# entrepuente
e0,e1=ZE;ent=[]
for s in(1,-1):
    m=lambda a,c,z,w:b(min(s*a,s*c),z,max(s*a,s*c),w)
    ent+=[m(XT-.05,XT+.05,e0,e0+2.80),m(XT-.05,XT+.05,e0+3.72,e1),m(XT,9,e0-.05,e0+.05),m(XT,9,e1-.05,e1+.05),m(XT+.05,XT+.74,e0+3.60,e1),m(1.95,9,5.12,7.65)]
with marco_en(Q,YE-MU.YCAM,-2.55):ent+=corre([b(mp(-7.1,.66)-.50,-8.03,9,-6.18)],-2.55)
with marco_en(Q,YE-MU.YCAM,-1.05):xl=-(min(mp(-8.55,.78),mp(-9.45,.41)+.42)-.96);ent+=corre([b(-9,-9.64,xl+.55,-7.52)],-1.05)
with marco_en(Q,YE-MU.YS,TAB_[0]):xb=-min(mp(-2.35,.1),mp(-3.15,-1.3)+.02)+.70;ent+=corre([b(-9,-3.42,xb+.06,-1.30),b(xb,-1.95,xb+.24,-1.5),b(mp(-2,0)-.52,-3.05,9,-.92)],TAB_[0])
for s,z in MESAS:ent.append(b(min(s*1.58,s*3.02),z-.77,max(s*1.58,s*3.02),z+.77))
ent+=[b(BOD[0]-.07,BOD[2]-.05,BOD[1]+.07,BOD[3]+.05)]
x0_,c0,c1=CIR;ent+=[b(x0_-.05,c0,x0_+.05,c0+.95),b(x0_-.05,c0+1.85,x0_+.05,c1),b(x0_,c0-.05,9,c0+.05),b(x0_,c1-.05,9,c1+.05),b(1.50,9.10,2.22,11.0),b(1.60,c0,2.80,c0+.46)]
ent+=[b(-2.72,8.36,-1.80,8.80),b(-2.35,8.75,-1.12,9.86),b(-9,MVE-.05,-1.32,MVE+.05),b(-.56,MVE-.05,9,MVE+.05),b(-1.0,12.68,1.0,13.9)]
entc=[b(0,ZM,.36),b(0,ZT,.35),b(0,ZZ,.30),b(1.28,c1-.36,.16),b(2.38,c1-.62,.16),b(2.52,c0+1.02,.17),b(-1.36,10.13,.18)]+[b(x,z,.09) for x,z in((1.42,.62),(-1.42,.62),(1.42,4.25),(-1.42,4.25),(.95,-3.55),(-.95,-3.55))]
for s,z in((1,-2.45),(-1,-2.45),(1,.30),(-1,.30),(1,2.65),(-1,2.65)):entc.append(b(s*(min(mp(z,YE+.05),mp(z,YE+.35))-.27),z,.27))
for z in(-10.75,-8.05):entc.append(b(mp(z,YE+.3)-.62,z,.36))
entc.append(b(-1.72,-10.95,.30))
with marco_en(Q,YE-MU.YS,4.25):
    for z in(5.72,6.28):entc.append(b(-(mp(z+.2,-.40)-.30),z+4.25,.27))
# bodega
with marco_en(Q,0,DZB):baj=corre([b(-1.2,-.08,-.20,1.0)],.60)
baj+=[b(BABOR_[0]-.08,BABOR_[1]-.05+DZB,9,4.7+DZB) for BABOR_ in(BABOR,)]+[b(-9,ESTRI[1]-.12+DZB,ESTRI[0]+.05,-.05+DZB),b(-9,-.05+DZB,ESTRI[0]-.30,2.25+DZB),b(-9,2.25+DZB,ESTRI[0]+.05,4.7+DZB),b(BOMBA_[0]-.17,BOMBA_[1]-.17,BOMBA_[0]+.17,BOMBA_[1]+.17)]
baj+=[b(-9,ZSB-.06,-.37,ZSB+.06),b(.37,ZSB-.06,9,ZSB+.06),b(-.72,-9.7,.76,-8.72),b(.90,ZSB,1.30,ZSB+.34),b(-.62,-8.22,-.42,-7.52),b(-9,5.75,9,9)]
bajc=[b(0,ZM,.40)]+[b(x,z+DZB,.15) for x,z in PUN]+[b(-.95,-1.85+DZB,.28),b(.36,5.40,.16)]+[b(x,z,.29) for x,z in((-1.40,-6.85),(-1.62,-6.22),(-1.78,-5.58),(-1.92,-4.94),(1.40,-6.85),(1.62,-6.22),(1.60,-5.55),(1.86,-5.10),(1.52,-5.02))]
# los faroles que cuelgan a la altura de la cabeza, y los pedreros de la borda
F_=lambda *n:[b(FAROLES[k][0],FAROLES[k][2],.04) for k in n]
batc+=F_('farolB');entc+=F_('farolD','farolE','farolF','farolI','farolJ','farolK');bajc+=F_('farolG')
alcc+=[b(s*(media(z,float(yr(z))+HA)-.25),z,.16) for s,z in((1,-14.6),(-1,-14.6),(-1,-8.1))]
D['choques']=dict(cub=cub,cubc=cubc,alc=alc,alcc=alcc,cas=cas,casc=casc,bat=bat,batc=batc,ent=ent,entc=entc,baj=baj,bajc=bajc)
# las escalas van de una cubierta a la de abajo. a: dónde empiezan arriba; b: dónde acaban
D['escalas']=dict(bodega=dict(x=0,hx=.30,a=ESC_[2],b=ESC_[3]-.03,n=11,y=YE,de='cubierta',al='entrepuente'),popa=dict(x=0,hx=.28,a=POP[3],b=POP[2]+.03,n=11,y=YE,de='bateria',al='entrepuente'),honda=dict(x=0,hx=.28,a=ESB[2],b=ESB[3]-.03,n=11,y=YS,de='entrepuente',al='sollado'))
D['subidas']=[dict(x=(q[0]+q[1])/2,hx=.18,a=q[3],b=q[2],n=10,alto=h) for q,h in((SUBA,MESETA),(SUBC,MEC))]     # a: abajo, en el combés; b: arriba
CZ=1.70;p=lambda x,z,k=None:dict(x=r(x),z=r(z),**({'nivel':k} if k else {}))
D['puestos']=dict(TIMON=p(0,ZPI-.50),BITACORA=p(.72,BIT[1]),DRIZA=p(0,ZM-.86),POPA=p(-(xp-.62),za_+.30),PROA=p(-(xq-.62),zp_-.40),PORTALON=p(-(media_d(GATE[0],.1)-.55),GATE[0]),BOMBA=p(BOMBA_[0],BOMBA_[1]-.67),MOLINETE=p(-1.32,ZMO-.10),DENTRO=p(-(media_d(GATE[0],.1)-.85),GATE[0]),ESPERA_MATEO=p(-.55,-3.55),FOQUES=p(-.95,ZT-.35),MANO_PROA=p(-(xq-.45),zp_-.40),RESPIRO=p(.55,-3.55),BOMBA2=p(.60,BOMBA_[1]+.35),MOLINETE2=p(1.32,ZMO-.10),ESTIBADOR=p(-1.46,CZ-.01),CARTA=p(XCA+.88,-13.10,'bateria'),TRINQUETE=p(0,ZT-.86),CABRESTANTE=p(-.95,ZCA),COCINA=p(-.62,ZCO,'bateria'),
 CIRUJANO=p(1.18,10.0,'entrepuente'),CARPINTERO=p(xb+.40,TAB_[0]-2.35,'entrepuente'),SANTABARBARA=p(0,-8.1,'sollado'),ARMERO=p(1.75,-9.4,'entrepuente'),CAMAROTE=p(-1.70,-8.3,'entrepuente'),RANCHO=p(0,.35,'entrepuente'),VELAS=p(-.95,12.34,'entrepuente'))
D['carga']=dict(x=-.71,z=CZ,estiba=[[-.94,r(CZ-.25)],[-.94,r(CZ+.23)],[-.48,r(CZ-.23)],[-.48,r(CZ+.25)]])
D['firmes']={k:[b(*firme_en(z)),b(*tapa_en(z))] for k,z in FIR.items()};D['firmes']['braza']=[b(*firme_en(BRZ)),b(*tapa_en(BRZ))];D['barra']=b(-.62,.62,BARRA[1],BARRA[2]);D['frente']=b(.62,float(yq(.6,ZA))+.79,ZA-.055)
D['mapa']=b(XCA+.03,YCM+.784,-8.59-4.62)
json.dump(D,open(sys.argv[1],'w'),separators=(',',':'));print({k:v for k,v in D.items() if k in('puestos','firmes','amarras','mapa','fogon','escoben','ancla','portal','estiba')})
