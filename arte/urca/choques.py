"""Lo que el juego necesita saber de la urca para andar por ella: sale de las mismas medidas que el modelo. python3 choques.py destino.json"""
import json,sys
from barco import *
n=112;z0,z1=-14.3,14.5;ZZ=np.linspace(z0,z1,n);r=lambda v,k=3:round(float(v),k);b=lambda *q:[r(v) for v in q]
class PP:   # para usar marco_en sin dibujar nada
    def en(s,*a,**k):
        class C:
            def __enter__(c):return s
            def __exit__(c,*a):pass
        return C()
Q=PP();w1=lambda z:max(media_d(z,.05)-.15,0) if z<13.4 else 0
w2=lambda z:max(media(z,float(yr(z))-.01)-.25,0) if z>-13.6 else 0
suelo=lambda z,y:max(min(mp(z,y+.12),mp(z,y+.5),mp(z,y+1.4)),0)
y0,y1,ny=-2.3,4.3,34;eje=[r(max(suelo(z,YCAM if z<ZA else YS if z<ZR else YR),0)) if -13.1<z<12 else 0 for z in ZZ]
D=dict(id='urca',eslora=28,z0=z0,z1=z1,nz=n,y0=y0,y1=y1,ny=ny,manga=[[r(media(z,y)) if z>tz(y) else 0 for z in ZZ] for y in np.linspace(y0,y1,ny)],cubierta=[[r(yd(z)),r(w1(z))] for z in ZZ],alcazar=[r(w2(z)) for z in ZZ],bajo=eje,estrecho=[r(max(mp(z,YS-.05),0)) if ZA<z<ZR+1.1 else 0 for z in ZZ],
 piso=YS,pisoCamara=YCAM,pisoRancho=YR,za=ZA,meseta=MESETA,palo=ZM,trin=ZT,mesana=ZE,finPopa=-12.95,finProa=13.0,
 zonas=[dict(z0=-13.2,z1=ZA,y=YCAM,k='cam'),dict(z0=ZA,z1=ZR,y=YS,k='baj'),dict(z0=ZR,z1=11.0,y=YR,k='ran')])
za_,ha=AMA['popa'];zp,hp=AMA['proa']
D.update(amarras=[b(media(za_,float(yr(za_)))-.111,float(yr(za_))+ha,za_),b(media(zp,float(yr(zp))-.02)-.06,float(yr(zp))+hp,zp)],ancla=b(*CANC),molinete=b(0,ymz,ZMO),palanca=b(BOMBA_[0],YS+1.12,BOMBA_[1]-.17),timon=dict(z=r(ZT0),in_=IN,alto=HY,punta=ZPI,pie=r(zeje(HY))),pinzote=b(0,YPI,ZPI),mango=1.02,serviola=b(CANC[0]+.05,float(yr(ZSE))+.34,ZSE+.05),escoben=b(*ESCO[:3]),chimenea=b(CHI[0],float(yc(*CHI))+.80,CHI[1]),faroles={k:b(v[0],v[1]-.36,v[2]) for k,v in FAROLES.items()},popa=[b(FARP[0],FARP[1]+.32,FARP[2])]*2,
 bitacora=b(.92,float(yq(.92,-10.45))+.9,-10.45),cana=b(1.35,float(yq(1.35,-12.2)),-12.2),atadura=b(ATA[0],float(yq(ATA[0],ZPI))+.07,ZPI),portal=b(XP0,YP0,YP1,GATE[0],GATE[1]),guia=r(YG),fogon=b(FOG[0],YR+.75,FOG[1]+RANCHO[1]),
 cab={k:[b(media_d(z,.62)-.185,float(yd(z))+.62,z) for z in Z] for k,Z in(('mayor',CABZ),('trin',CABT))},escotilla=b(*BOD),estiba=b(*(EST_C-A([0,.06,0]))),cabrestante=b(0,float(yc(0,ZCA)),ZCA),cable=b(ymz),
 vergas={k:dict(l=q['l'],y=q['y'],z=r(q['z']),dz=q['dz'],r=q['r']) for k,q in VER.items()},palos={k:dict(z=r(q['z']),r=q['r'],cof=q['cof'],rc=q['rc'],alto=q['alto'],mt=list(q['mt'])) for k,q in MA.items()},entena=dict(y=ENT['y'],a=list(ENT['a']),b=list(ENT['b'])),baupres=[b(*b0),b(*b1)],yb=r(ym))
cub=[b(-1.42,.13,1.42,3.67),b(-.76,3.64,.76,4.0),b(-.62,ZM-.55,.62,ZM),b(-.62,ZT-.55,.62,ZT),b(-1.12,ZMO-.26,1.12,ZMO+.26),b(-.55,10.55,.55,11.75),b(-.30,11.7,.30,14),b(.38,12.18,.86,12.75),b(-.86,12.18,-.38,12.75),b(1.56,-.50,3.02,3.36),b(-2.70,.40,-2.0,1.70)]
for z in CANON_Z:
    for s in(1,-1):a=sitio_canon(s,z);cub.append(b(min(s*9,a[0]-s*.86),z-.48,max(s*9,a[0]-s*.86),z+.48))
cc=[b(0,ZM,.36),b(0,ZT,.34),b(0,ZCA,.58),b(TINA[0],TINA[1],.29),b(TINA[0]-.42,TINA[1]+.2,.15),b(1.45,8.2,.15),b(CHI[0],CHI[1],.22)]
cub+=[b(2.70,3.30,9,4.15),b(-9,3.58,-2.72,4.15)]
alc=[b(-.52,LUC[2]-.12,.52,LUC[3]+.12),b(-.58,TAM[2]-.2,.58,ZA),b(.92-.36,-10.70,.92+.36,-10.20),b(-.37,ZPI-.17,.37,ZPI+.17)];alcc=[b(0,ZE,.24)]
def corre(L,dz):return [[q[0],r(q[1]+dz)]+([q[2],r(q[3]+dz)] if len(q)==4 else [q[2]]) for q in L]
ZL=-5.4
with marco_en(Q,*TALLER):
    xb=-min(mp(-2.35,.1),mp(-3.15,-1.3)+.02)+.70
    baj=corre([b(-9,-3.42,xb+.06,-1.30),b(xb,-1.95,xb+.24,-1.5),b(mp(-2,0)-.52,-3.05,9,-.92),b(.95,ZL,1.06,-4.60),b(.95,-3.94,1.06,-3.1),b(.95,-3.21,9,-3.10),b(1.06,-5.4,1.98,-4.84),b(1.06,-4.02,1.72,-3.86),b(mp(-4.3,.0)-.36,ZL,9,-3.1)],TALLER[1])
baj+=corre([b(-1.2,-.08,-.20,1.0)],CARGA[1])+[b(2.08,-1.72,9,4.7),b(-9,-1.88,-2.17,4.7),b(BOMBA_[0]-.17,BOMBA_[1]-.17,BOMBA_[0]+.17,BOMBA_[1]+.17),b(1.16,.05,1.76,.60)]
bc=[b(0,ZM,.36)]+[b(x,z,.15) for x,z in PUN]+[b(-1.76,4.02,.16)]
with marco_en(Q,*RANCHO):
    ran=[b(FOG[0]-.60,FOG[1]-.54,FOG[0]+.62,FOG[1]+.54),b(1.36,5.08,1.70,5.44),b(-2.14,4.52,-.98,5.88)]
    for s,z in ARC:e=mp(z+.2,-.70+.30)-.52;ran.append(b(min(s*e,s*9),z-.26,max(s*e,s*9),z+.26))
    ran=corre(ran,RANCHO[1]);rc=corre([b(-.92,4.78,.18),b(-1.35,4.30,.18)],RANCHO[1])
ran+=[b(1.12,4.86,9,5.50),b(-9,4.6,-2.05,6.28),b(-9,4.6,-1.70,5.80),b(-9,MV-.06,.50,MV+.06),b(1.30,MV-.06,9,MV+.06),b(-9,MV,-.08,11),b(-9,10.28,9,11),b(1.75,MV,9,11)];rc+=[b(0,ZT,.32)]
with marco_en(Q,.44,-1.35):xl=-(min(mp(-8.55,.78),mp(-9.45,.41)+.42)-.88);cam=corre([b(-9,-9.64,xl+.50,-7.52)],-1.35)
with marco_en(Q,.44,-.35):xa=-(min(mp(-7.12,.56),mp(-7.47,1.26),mp(-7.12,1.26))-.27);cam+=corre([b(-9,-7.56,xa+.28,-6.68)],-.35)
with marco_en(Q,.44,-1.60):cam+=corre([b(mp(-7.1,.66)-.30,-8.03,9,-6.18)],-1.60)
with marco_en(Q,.44,-2.55):xc=mp(-9.02,.56)-.66;cam+=corre([b(xc-.30,-9.52,9,-8.50)],-2.55)
x=min(mp(-11.15,YCAM+.1),mp(-10.15,YCAM+.95),mp(-11.15,YCAM+.9))-.24
cam+=[b(-.60,-11.77,.60,-10.83),b(-9,-14,9,-12.60),b(x-.40,-11.2,9,-10.1)];cac=[b(0,ZE,.28),b(-.98,-11.15,.22),b(.98,-11.45,.22),b(1.75,-7.35,.25)]
D['choques']=dict(cub=cub,cubc=cc,alc=alc,alcc=alcc,baj=baj,bajc=bc,ran=ran,ranc=rc,cam=cam,camc=cac)
D['escalas']=dict(bodega=dict(x=0,hx=.30,a=ESC_[2],b=ESC_[3]-.03,n=15,y=YS),proa=dict(x=0,hx=.16,a=PRO[3],b=PRO[2]+.02,n=11,y=YR),camara=dict(x=0,hx=.24,a=ZA,b=-7.85,n=7,y=YCAM))
D['subidas']=dict(x=1.95,hx=.20,a=ZA+1.1,b=ZA,n=5);D['peldanos']=dict(x=(PEL[0]+PEL[1])/2,hx=.14,lim=ZR,fin=PEL[2],y0=YS,y1=YR,n=6)
# los puestos de trabajo: dónde se pone cada uno y hacia dónde mira la cámara
cx,cz=CARGA[1],0
p=lambda x,z:dict(x=r(x),z=r(z))
D['puestos']=dict(TIMON=p(0,ZPI-.52),BITACORA=p(.92,-9.95),DRIZA=p(0,ZM-.86),POPA=p(-(media(za_,float(yr(za_)))-.73),za_+.30),PROA=p(-(media(zp-.5,float(yr(zp)))-.73),zp-.45),PORTALON=p(-(media_d(GATE[0],.1)-.55),GATE[0]),BOMBA=p(.62,BOMBA_[1]-.67),MOLINETE=p(-1.32,ZMO-.10),DENTRO=p(-(media_d(GATE[0],.1)-.85),GATE[0]),ESPERA_MATEO=p(-1.35,-4.6),FOQUES=p(-.95,ZT-.40),MANO_PROA=p(-(media(zp-.5,float(yr(zp)))-.55),zp-.45),RESPIRO=p(1.1,-5.2),BOMBA2=p(.60,BOMBA_[1]+.35),MOLINETE2=p(1.32,ZMO-.10),ESTIBADOR=p(-1.46,.44+CARGA[1]),CARTA=p(0,-10.35),ENTRADA=p(1.1,-5.2),TRINQUETE=p(0,ZT-.86),CABRESTANTE=p(-.95,ZCA),COCINA=p(1.9,4.86+.95),PORTAL_CAM=p(0,0))
D['carga']=dict(x=-.71,z=r(.45+CARGA[1]),estiba=[[-.94,r(.20+CARGA[1])],[-.94,r(.68+CARGA[1])],[-.48,r(.22+CARGA[1])],[-.48,r(.70+CARGA[1])]])
D['firmes']={k:[b(*firme_en(z)),b(media(z,float(yr(z)))-.02,float(yr(z))+.10,z)] for k,z in FIR.items()};D['firmes']['braza']=[b(media(BRZ[0],float(yr(BRZ[0]))-.01)-.17,float(yr(BRZ[0]))+BRZ[1],BRZ[0]),b(media(BRZ[0],float(yr(BRZ[0]))-.01)-.06,float(yr(BRZ[0]))+1.0,BRZ[0])];D['barra']=b(-1.05,.42,TOPE+.27,tz(TOPE)+.02);D['frente']=b(1.0,float(yq(1.0,ZA))+.79,ZA-.055)
D['mapa']=b(.03,YCAM+.784,-11.34)
json.dump(D,open(sys.argv[1],'w'),separators=(',',':'));print({k:v for k,v in D.items() if k not in('manga','cubierta','alcazar','bajo','estrecho','choques')})
