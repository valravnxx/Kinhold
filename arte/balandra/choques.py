"""Lo que el juego necesita saber del barco para andar por él: sale de las mismas medidas que el modelo. python3 choques.py destino.json"""
import json,sys
from barco import *
n=96;z0,z1=-11.4,11.4;ZZ=np.linspace(z0,z1,n);r=lambda v,k=3:round(float(v),k)
w1=lambda z:max(media_d(z,.05)-.15,0) if z<10.6 else 0
w2=lambda z:max(media(z,float(yr(z)))-.25,0) if z>-10.9 else 0
w3=lambda z:max(min(mp(z,YS+.12),mp(z,YS+.5))+.0,0) if z<9 else 0
w4=lambda z:max(mp(z,YCAM+.15),0) if z>-10.6 else 0
y0,y1,ny=-2.0,3.9,32
D=dict(eslora=22,z0=z0,z1=z1,nz=n,y0=y0,y1=y1,ny=ny,manga=[[r(media(z,y)) if z>tz(y) else 0 for z in ZZ] for y in np.linspace(y0,y1,ny)],cubierta=[[r(yd(z)),r(w1(z))] for z in ZZ],alcazar=[r(w2(z)) for z in ZZ],sollado=[r(w3(z)) for z in ZZ],camara=[r(w4(z)) for z in ZZ],estrecho=[r(max(mp(z,YS-.05),0)) if ZA<z<8.9 else 0 for z in ZZ],
 piso=YS,pisoCamara=YCAM,za=ZA,meseta=MESETA,palo=ZM)
b=lambda *q:[r(v) for v in q]
za_,ha=AMA['popa'];zp,hp=AMA['proa']
D.update(amarras=[b(media(za_,float(yr(za_)))-.111,float(yr(za_))+ha,za_),b(media(zp,float(yr(zp))-.02)-.06,float(yr(zp))+hp,zp)],ancla=b(*CANC),molinete=b(0,ymz,ZMO),palanca=b(BOMBA_[0],YS+1.12,BOMBA_[1]-.17),timon=dict(z=r(ZT0),in_=IN,alto=HY,punta=TIL,pie=r(zeje(HY))),serviola=b(CANC[0]+.05,float(yr(ZSE))+.30,ZSE+.05),escoben=b(.27,3.06,10.78),chimenea=b(CHI[0],float(yc(*CHI))+.80,CHI[1]),faroles={k:b(v[0],v[1]-.36,v[2]) for k,v in FAROLES.items()},popa=[b(s*2.05,TOPE+.36,tz(TOPE)+.02) for s in(1,-1)],
 bitacora=b(.80,float(yq(.8,-7.55))+.9,-7.55),horse=b(0,float(yq(0,-10.2))+.59,-10.2),cana=b(1.75,float(yq(1.75,-9.15)),-9.15),cabz=list(CABZ),cabx=[r(media_d(z,.6)-.185) for z in CABZ],caby=[r(float(yd(z))+.60) for z in CABZ],atadura=b(media(-8.7,float(yr(-8.7)))-.19,float(yq(2.6,-8.7))+.55,-8.7),portal=b(XP0,YP0,YP1,GATE[0],GATE[1]),guia=r(YG),estay=list(PEST),fogon=list(FOG))
xb=-(mp(-2.35,.1))+.70;xl=-(mp(-8.55,YCAM+.42)-.40);xa=-(mp(-7.12,YCAM+.5)-.27);xc=mp(-9.02,YCAM+.2)-.32
cub=[b(-.80,-1.0,.80,1.42),b(-.62,2.55,.62,3.1),b(-1.12,6.84,1.12,7.36),b(-.55,7.3,.55,8.45),b(.38,8.92,.86,9.5),b(-.86,8.92,-.38,9.5)]
for z in CANON_Z:
    for s in(1,-1):a=sitio_canon(s,z);cub.append(b(min(s*9,a[0]-s*.86),z-.48,max(s*9,a[0]-s*.86),z+.48))
cc=[b(0,ZM,.33),b(TINA[0],TINA[1],.29),b(TINA[0]+.42,TINA[1]+.2,.15),b(-1.55,2.75,.15),b(CHI[0],CHI[1],.22)]+[b(s*(media_d(-.92)-.36),-.92,.16) for s in(1,-1)]
alc=[b(-.52,-8.02,.52,-6.98),b(-.58,-6.9,.58,ZA),b(.44,-7.80,1.16,-7.30)]
baj=[b(-9,-3.42,xb+.06,-1.30),b(xb,-1.95,xb+.24,-1.5),b(mp(-2,0)-.52,-3.05,9,-.92),b(.95,ZA,1.06,-4.60),b(.95,-3.94,1.06,-3.1),b(.95,-3.21,9,-3.10),b(1.06,-5.4,1.98,-4.84),b(1.06,-4.02,1.72,-3.86),b(mp(-4.3,.0)-.36,ZA,9,-3.1),
 b(-1.2,-.08,-.20,1.0),b(mp(.25,YS+.15)-.55,-.08,9,.52),b(-9,-.24,-(mp(.25,YS+.1)-.62),.68),b(-9,1.32,-(mp(1.6,YS+.15)-.56),1.90),b(BOMBA_[0]-.17,BOMBA_[1]-.17,BOMBA_[0]+.17,BOMBA_[1]+.17),b(1.62,3.24,9,MR),b(-9,3.0,-1.62,MR),b(-9,MR-.06,-1.50,MR+.06),b(.60,MR-.06,9,MR+.06),
 b(FOG[0]-.60,FOG[1]-.54,FOG[0]+.62,FOG[1]+.54),b(1.36,5.08,1.70,5.44),b(-2.14,4.52,-.98,5.88),b(-9,MV-.06,-.40,MV+.06),b(.40,MV-.06,9,MV+.06),b(-9,7.62,-.12,9),b(.28,7.70,9,9),b(-9,8.2,9,9)]
for s,z in ARC:e=mp(z+.2,YS+.30)-.52;baj.append(b(min(s*e,s*9),z-.26,max(s*e,s*9),z+.26))
bc=[b(0,ZM,.32),b(0,1.72,.11),b(-.92,4.78,.18),b(-1.35,4.30,.18)]
cam=[b(-.60,-9.02,.60,-8.08),b(-9,-9.64,xl+.44,-7.52),b(-9,-7.56,xa+.28,-6.68),b(mp(-7.1,YCAM+.3)-.30,-8.03,9,-6.18),b(xc-.30,-9.52,9,-8.50),b(-9,-11,9,-9.62)]
cac=[b(-.05,-7.75,.20)]
D['choques']=dict(cub=cub,cubc=cc,alc=alc,baj=baj,bajc=bc,cam=cam,camc=cac)
D['escalas']=dict(bodega=dict(x=0,hx=.30,a=ESC_[2],b=ESC_[3]-.03,n=11),proa=dict(x=0,hx=.16,a=PRO[3],b=PRO[2]+.02,n=11),camara=dict(x=0,hx=.24,a=ZA,b=-6.62,n=7))
D['subidas']=dict(x=2.0,hx=.20,a=-4.3,b=ZA,n=5);D['peldanos']=dict(x=(PZ[0]+PZ[1])/2,hx=.14,a=PZ[2],b=ZA,n=6)
json.dump(D,open(sys.argv[1],'w'),separators=(',',':'));print({k:v for k,v in D.items() if k not in('manga','cubierta','alcazar','sollado','camara','estrecho')})
