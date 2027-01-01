"""Los movimientos de sable del duelo, a partir de los tratados y de combates de sable militar filmados.
Láminas: ejercicios de Angelo para el sable (guardias, corte con fondo, paradas) y texto de Roworth (1824): pie derecho delante y apuntando al rival, el izquierdo a 90 grados,
peso atrás, cuerpo de perfil, mano izquierda a la cadera; el corte sale de la muñeca y el brazo se estira; el pie delantero va primero y la hoja llega detrás; se para con la mano a la altura de la cabeza y la hoja colgando.
Tiempos: medidos cuadro a cuadro en vídeo a 25 por segundo (subir la hoja .16, fondo .16, corte .08, volver .35).
Aquí cada postura se dice con lo que se ve (pies, cadera, pecho, mano y hoja) y el esqueleto se calcula. Se corre como clips.py. x izquierda, y arriba (0 = cintura; suelo en -.952), z hacia el rival."""
import sys,os,math;sys.path.insert(0,os.getcwd())
from pasa import *
from scipy.spatial.transform import RotationSpline,Slerp
from scipy.interpolate import PchipInterpolator as Pch, CubicSpline as Cub
YO=lambda y,p=0,r=0:Ro.from_euler('YXZ',[y,p,r],degrees=True).as_matrix()
A=lambda *v:np.array(v,float)
def abre(n):
    f=f'm2m/{n}.glb' if os.path.exists(f'm2m/{n}.glb') else f'm2/{n}.glb';O,dur,e=pasa(f)
    for o in O:piernas(o);antebrazo(o)
    return O,dur
_s=abre('one-hand-slash-combo')[0];_m=_s[7];_i=abre('idle-sword')[0][0]
DR=[f'{d}{k}_r' for d in DED for k in(1,2,3)];DL=[f'{d}{k}_l' for d in DED for k in(1,2,3)]
PUNO={h:_m['D']['RightHand'].T@_m['D'][h] for h in DR};SUELTA={h:_i['D']['LeftHand'].T@_i['D'][h] for h in DL}
# dónde queda el sable dentro del puño: la misma cuenta que sable.js
def _agarre(cae):
    p={'RightHand':np.zeros(3)}
    for d in DED:
        for k in(1,2,3):
            n=f'{d}{k}_r';a='RightHand' if k==1 else f'{d}{k-1}_r';p[n]=p[a]+(np.eye(3) if k==1 else PUNO[a])@(B[n]-B[a])
    eje=U(p['indice2_r']+p['indice1_r']-p['menique2_r']-p['menique1_r']);nud=(p['medio2_r']+p['anular2_r'])/2;base=(p['medio1_r']+p['anular1_r'])/2;f=nud-base*.55;f=U(f-eje*(f@eje));return np.array([np.cross(eje,f),eje,f]).T@Ro.from_euler('x',cae).as_matrix()
CAE=.62;GRIP=_agarre(CAE)
def mano(hoja,filo):   # giro de la mano para que la hoja y el filo miren ahí
    y=U(hoja);z=U(filo-y*(filo@y));return np.array([np.cross(y,z),y,z]).T@GRIP.T
def hueso2(o,a,b,c,T,codo,dobla):
    """a-b-c hasta T, con la articulación hacia «codo»; dobla: hacia dónde se flexiona en reposo"""
    H=o['pos'][a];l1,l2=np.linalg.norm(B[b]-B[a]),np.linalg.norm(B[c]-B[b]);d=T-H;Lr=np.linalg.norm(d);Lg=np.clip(Lr,abs(l1-l2)+.02,(l1+l2)*.997);u=d/Lr;p=U(codo-u*(codo@u));x=(l1*l1-l2*l2+Lg*Lg)/(2*Lg);K=H+u*x+p*np.sqrt(max(0,l1*l1-x*x));T2=H+u*Lg;s=1 if dobla>0 else -1;Z=A(0,0,1.)
    o['D'][a]=marco(K-H,-p*s)@marco(B[b]-B[a],Z).T;o['D'][b]=marco(T2-K,-p*s)@marco(B[c]-B[b],Z).T;o['pos'][b]=K;o['pos'][c]=T2;return Lr-Lg
# la mano de atrás: apoyada en la cadera por fuera, dedos hacia delante y pulgar atrás, como en las láminas; nunca dentro del cuerpo ni de la ropa
from scipy.spatial import cKDTree
def _ropa():
    j,b=m.j,m.b;V=[];N=[];K=[];nj=[m.nom[a] for a in m.jo]
    for nd in j['nodes']:
        if nd.get('name') not in('fuera','largo') and not(('mesh' in nd) and j['meshes'][nd['mesh']].get('name') in('fuera','largo')):continue
        if 'mesh' not in nd:continue
        for p in j['meshes'][nd['mesh']]['primitives']:
            a=p['attributes'];v=np.asarray(acc(j,b,a['POSITION']),float);I=np.asarray(acc(j,b,p['indices'])).reshape(-1,3).astype(int);fn=np.cross(v[I[:,1]]-v[I[:,0]],v[I[:,2]]-v[I[:,0]]);n=np.zeros_like(v);[np.add.at(n,I[:,q],fn) for q in(0,1,2)];jo=np.asarray(acc(j,b,a['JOINTS_0'])).astype(int);w=np.asarray(acc(j,b,a['WEIGHTS_0']),float);d=[nj[q] for q in jo[np.arange(len(v)),w.argmax(1)]];V.append(v);N.append(n);K+=d
    V=np.concatenate(V);N=np.concatenate(N);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9;K=np.array(K);s_=np.isin(K,['Hips','Spine02','Spine01','Spine','LeftUpLeg']);R_=V.copy()
    for k in set(K[s_]):R_[K==k]-=V[K==k].mean(0)
    R_[:,1]=0;s_&=np.einsum('ij,ij->i',R_,N)>0   # solo la cara de fuera: la tela tiene dos
    return V[s_],N[s_],K[s_]
RV,RN,RK=_ropa();print('ropa',len(RV),RV.min(0).round(2),RV.max(0).round(2))
_ax=U(B['medio1_l']-B['LeftHand']);_tip=sum((SUELTA[f'{d}1_l']@(B[f'{d}3_l']-B[f'{d}1_l']) for d in('indice','medio','anular')),np.zeros(3));_pn=U(_tip-_ax*(_tip@_ax))
def apoya(cad):   # giro de la mano izquierda apoyada
    f=U(A(-.22,-.42,.88));n=U(A(-.95,-.10,-.20));n=U(n-f*(n@f));return cad@np.array([np.cross(f,n),f,n]).T@np.array([np.cross(_ax,_pn),_ax,_pn])
PM=[('LeftHand',0)]+[(f'{d}{k}_l',0) for d in('indice','medio','anular','menique') for k in(1,2,3)]+[(f'{d}3_l',1) for d in('indice','medio','anular','menique','pulgar')]
def hondo(o):   # cuánto se mete la mano de atrás en la ropa, y hacia dónde sacarla
    P_=[]
    for k in np.unique(RK):
        s_=RK==k;P_.append((o['pos'][k]+(RV[s_]-B[k])@o['D'][k].T,RN[s_]@o['D'][k].T))
    V=np.concatenate([a for a,_ in P_]);N=np.concatenate([b for _,b in P_]);t=cKDTree(V);Q=np.array([o['pos'][h]+(o['D'][h]@(B[h]-B[h[:-3]+'2_l'])*.9 if e else 0) for h,e in PM]);d,i=t.query(Q,k=4);e=np.einsum('ijk,ijk->ij',Q[:,None]-V[i],N[i]).mean(1);k=e.argmin();return e[k],N[i[k]].mean(0)
MAL=[]
def resuelve(k,nom='',t=0):
    D={};pos={};o=dict(D=D,pos=pos);cad=YO(k['cad'][3],k['cad'][4]);pec=YO(*k['pec']);D['Hips']=cad;pos['Hips']=A(*k['cad'][:3])+B['Hips'];M=lambda a,b,w:Slerp([0,1],Ro.concatenate([Ro.from_matrix(a),Ro.from_matrix(b)]))(w).as_matrix()
    D['Spine02']=M(cad,pec,.3);D['Spine01']=M(cad,pec,.7);D['Spine']=pec;cab=YO(*k['cab']);D['neck']=M(pec,cab,.5);D['Head']=cab
    for h in('Spine02','Spine01','Spine','neck','Head'):pos[h]=pos[PAD[h]]+D[PAD[h]]@(B[h]-B[PAD[h]])
    H=mano(k['hoja'],k['filo']) if 'Rm' not in k else np.asarray(k['Rm']);TR=A(*k['md']);TL=pos['Hips']+cad@A(*k['mi'])
    for S,T in(('Right',TR),('Left',TL)):
        c=S+'Shoulder';pos[c]=pos['Spine']+pec@(B[c]-B['Spine']);r=pec@(B[S+'Arm']-B[c]);q=T-pos[c];sube=np.clip((q@pec[:,1]+.10)/.45,-.2,1.1);ade=np.clip((q@pec[:,2])/.55,-.5,1);s=-1 if S=='Right' else 1
        D[c]=pec@Ro.from_euler('ZY',[s*(17*sube),-s*13*ade],degrees=True).as_matrix();pos[S+'Arm']=pos[c]+D[c]@(B[S+'Arm']-B[c])
        co=k['cd'] if S=='Right' else pec@A(.75,-.15,-.65);f=hueso2(o,S+'Arm',S+'ForeArm',S+'Hand',T,A(*co),1)
        if f>.012 and S=='Right':MAL.append((nom,round(t,2),'brazo corto',round(f,3)))
    if 'Rm' in k:   # entre postura y postura, un tope blando
        a_=U(D['RightForeArm']@(B['RightHand']-B['RightForeArm']));b_=H@EJE;an_=np.degrees(np.arccos(np.clip(a_@b_,-1,1)))
        if an_>46:H=Ro.from_rotvec(U(np.cross(b_,a_))*np.radians(an_-46-16*(1-math.exp(-(an_-46)/16)))).as_matrix()@H
    D['RightHand']=H;z_=np.clip((np.linalg.norm(A(*k['mi'])-A(*MI0))-.05)/.11,0,1);D['LeftHand']=Slerp([0,1],Ro.concatenate([Ro.from_matrix(apoya(cad)),Ro.from_matrix(D['LeftForeArm'])]))(z_*z_*(3-2*z_)).as_matrix()
    an=np.degrees(np.arccos(np.clip(U(D['RightForeArm']@(B['RightHand']-B['RightForeArm']))@(H@U(B['medio1_r']-B['RightHand'])),-1,1)))
    if an>62:MAL.append((nom,round(t,2),'muñeca',round(an)))
    for h in DR:D[h]=H@PUNO[h]
    for h in DL:D[h]=D['LeftHand']@SUELTA[h]
    for S,p in(('Right','pd'),('Left','pi')):
        x,z,alto,yaw,pun=k[p];n=S+'UpLeg';pos[n]=pos['Hips']+cad@(B[n]-B['Hips']);b0=np.degrees(np.arctan2(*(B[S+'ToeBase']-B[S+'Foot'])[[0,2]]));F=YO(yaw-b0);F=F@Ro.from_euler('x',pun,degrees=True).as_matrix()
        T=A(x,-.868+alto+(.055*max(0,pun)/45 if pun>0 else 0),z);rod=YO(yaw*.8+k['cad'][3]*.2)@A(0,0,1.);f=hueso2(o,n,S+'Leg',S+'Foot',T,rod,-1);D[S+'Foot']=F;D[S+'ToeBase']=F@Ro.from_euler('x',-pun*.8 if pun>0 else 0,degrees=True).as_matrix()
        if f>.02:MAL.append((nom,round(t,2),'pierna corta '+S,round(f,3)))
    cola(o,'Hips');return o
def saca_mano(k):   # la aparta lo justo, si hace falta, siempre hacia fuera de la cadera: así no baila de un cuadro a otro
    q=dict(k);x,y,z=k['mi'];f=lambda d:hondo(resuelve({**q,'mi':(x+d,y,z)}))[0]-.024
    if f(0)<0:
        a,b=0,.02
        while f(b)<0 and b<.16:a=b;b+=.02
        for _ in range(6):
            c=(a+b)/2
            if f(c)<0:a=c
            else:b=c
        q['mi']=(x+b,y,z)
    return q
MI0=(.235,.05,-.10)
# ---- posturas
G=dict(pd=(-.03,.31,0,-4,0),pi=(.05,-.33,0,78,0),cad=(0,-.105,-.05,42,3),pec=(50,7,0),cab=(8,2,0),md=(-.13,.33,.41),hoja=A(.16,.62,.77),filo=A(-.50,-.55,.55),cd=(-.45,-.85,-.25),mi=(.235,.05,-.10))
MI0=saca_mano(G)['mi'];print('mano en guardia',MI0);G['mi']=MI0
def P(b=G,**c):r=dict(b);r.update(c);return r
def mas(b,**c):   # cambia sumando
    r=dict(b)
    for k,v in c.items():r[k]=tuple(np.array(r[k],float)+v)
    return r
PARA=P(pd=(-.03,.19,0,-4,0),cad=(0,-.065,-.09,44,1),pec=(46,2,-2),cab=(6,4,0),md=(-.22,.62,.36),hoja=A(.86,-.25,.42),filo=A(.05,.60,.80),cd=(-.95,-.15,.0))
OUT={};ESC={}
# la muñeca: cada postura busca el giro del filo, del codo y de la hoja más cercano a lo pedido que una muñeca de verdad puede hacer
from scipy.optimize import minimize
EJE=U(B['medio1_r']-B['RightHand'])
def desvio(o):return np.degrees(np.arccos(np.clip(U(o['D']['RightForeArm']@(B['RightHand']-B['RightForeArm']))@(o['D']['RightHand']@EJE),-1,1)))
def gira(v,e,a):return Ro.from_rotvec(U(e)*np.radians(a)).apply(v)
HECHAS={}
def comoda(l):
    cl=repr(sorted((k,np.round(v,4).tolist()) for k,v in l.items()))
    if cl in HECHAS:return HECHAS[cl]
    S0=resuelve(l)['pos']['RightArm'];T0=A(*l['md'])
    def con(x):
        y=U(l['hoja']);e1=U(np.cross(y,A(.3,.9,.2)));y2=gira(gira(y,e1,x[2]),np.cross(y,e1),x[3]);r=dict(l);r['hoja']=y2;r['filo']=gira(l['filo'],y2,x[0]);r['cd']=tuple(gira(A(*l['cd']),T0-S0,x[1]));return r
    def f(x):return max(0,desvio(resuelve(con(x)))-40)**2+.012*x[0]**2+.010*x[1]**2+.10*(x[2]**2+x[3]**2)
    m=min((minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=260,xatol=.3,fatol=.3)) for x0 in([0,0,0,0],[45,20,0,0],[-45,-20,0,0],[60,-40,0,0],[-60,40,0,0])),key=lambda q:q.fun);HECHAS[cl]=con(m.x);INF.append((round(desvio(resuelve(l))),round(desvio(resuelve(con(m.x)))),[round(v) for v in m.x]));return HECHAS[cl]
INF=[];HO=[]
def clip(nom,K,fps=60,bucle=0):
    """K: [(segundo, postura)…]"""
    ts=np.array([k[0] for k in K]);L=[comoda(k[1]) for k in K];n=max(2,round(ts[-1]*fps));T=np.linspace(0,ts[-1],n+1);V={}
    for c in('pd','pi','cad','pec','cab','md','cd','mi'):
        Y=np.array([l[c] for l in L],float);V[c]=(Cub(ts,Y,bc_type='periodic') if bucle else Pch(ts,Y))(T)
    R=Ro.from_matrix([mano(l['hoja'],l['filo']) for l in L]);RS=RotationSpline(ts,R) if len(ts)>2 else Slerp(ts,R);Rm=RS(T).as_matrix();KS=[{**{c:V[c][i] for c in V},'Rm':Rm[i]} for i in range(n+1)];MI=np.array([saca_mano(k)['mi'] for k in KS]);dm=MI-V['mi'];from_=__import__('scipy.ndimage',fromlist=['x']);dm=from_.gaussian_filter1d(from_.maximum_filter1d(np.abs(dm),13,axis=0)*np.sign(dm),1.5,axis=0,mode='wrap' if bucle else 'nearest')
    for i in range(n+1):KS[i]['mi']=tuple(V['mi'][i]+dm[i])
    O=[resuelve(KS[i],nom,T[i]) for i in range(n+1)];HO.append((nom,min(hondo(o)[0] for o in O)));guarda1(nom,O,ts[-1],bucle);return O
def guarda1(nom,O,dur,bucle=0):
    X=[locales(o) for o in O];n=len(X);T={h:np.array([x[0][h] for x in X]) for h in MAPA}
    for h in T:
        for i in range(1,n):
            if T[h][i]@T[h][i-1]<0:T[h][i]*=-1
    d=dict(name=nom,dur=dur,t=[round(dur*i/(n-1),4) for i in range(n)],q={h:np.round(v,4).ravel().tolist() for h,v in T.items()},p=np.round(np.array([x[1] for x in X]),3).ravel().tolist())
    if bucle:d['bucle']=1
    OUT[nom]=d
def respira(b,a=1.):return mas(b,cad=(0,-.012*a,.012*a,0,0),pec=(1.5*a,1.*a,0),md=(.004*a,-.012*a,.012*a))
def quieta(nom,b,T,a=1.):clip(nom,[(0,b),(T*.5,respira(b,a)),(T,b)],30,1)
quieta('d_guardia',G,2.4);quieta('d_para',PARA,2.4,.5)
# ---- pasos: nunca se cruzan los pies. Avanza el de delante y lo sigue el de atrás; al retroceder, al revés
PASO=dict(adelante=(0,1,.50,.42,'d'),atras=(0,-1,.46,.42,'i'),izq=(1,0,.42,.44,'i'),der=(-1,0,.42,.44,'d'))
def paso(nom,b,dx,dz,L,T,pri):
    N=12;K=[];v=L/T
    def pie(f,a,c):   # a..c: parte del ciclo en el aire; devuelve el adelanto respecto al cuerpo y la altura
        f=f%1;w=c-a
        if a<=f<c:
            u=(f-a)/w;s=u*u*(3-2*u);return -v*T*0+(-(1-w)/2+(1-w)*s)*L,.050*math.sin(PI_*u)**.8
        g=((f-c)%1)/(1-w);return ((1-w)/2-(1-w)*g)*L,0
    for i in range(N+1):
        f=i/N;r=pie(f,.02,.42);t=pie(f,.50,.90);D_,I_=(r,t) if pri=='d' else (t,r);sb=.010*math.cos(4*PI_*f);K.append((T*f,mas(b,pd=(dx*D_[0],dz*D_[0],D_[1],0,0),pi=(dx*I_[0],dz*I_[0],I_[1],0,0),cad=(0,.018+sb,0,0,0),pec=(0,2*dz,-1.5*dx),md=(0,.4*sb,0))))
    clip(nom,K,40,1);ESC[nom]=round(v,3)
import math;PI_=math.pi
for n,(dx,dz,L,T,p) in PASO.items():paso('d_'+n,G,dx,dz,L,T,p);paso('d_para_'+n,mas(PARA,pd=(0,.05,0,0,0),cad=(0,-.02,0,0,0)),dx,dz,L*.72,T*1.12,p)
# ---- tajo rápido de su derecha a su izquierda (corte 1): .30 al tocar
FON=dict(pd=(-.03,.56,0,-4,0),pi=(.05,-.36,0,74,0),cad=(-.01,-.185,.10,36,8),mi=(.30,.04,-.26))
TOCA1=P(**FON,pec=(30,14,2),cab=(4,4,0),md=(.00,.54,.80),hoja=A(.22,.20,.95),filo=A(.66,-.74,0),cd=(-.75,-.65,0))
def tajo(nom,sube,alto,toca,baja,vuelve):
    clip(nom,[(0,G),(.09,sube),(.19,alto),(.30,toca),(.37,baja),(.50,vuelve),(.64,G)])
tajo('d_tajo1',P(pd=(-.03,.38,.055,-4,-14),cad=(0,-.10,-.03,44,2),pec=(56,2,1),md=(-.24,.50,.38),hoja=A(-.20,.93,.12),filo=A(-.20,-.10,.95),cd=(-.85,-.45,-.1)),
 P(pd=(-.03,.53,.02,-4,-8),cad=(0,-.135,.04,40,5),pec=(54,4,1),md=(-.24,.66,.40),hoja=A(-.52,.42,-.74),filo=A(-.25,.80,.55),cd=(-.9,-.35,.1),mi=(.27,.04,-.18)),TOCA1,
 P(**FON,pec=(24,17,3),cab=(5,5,0),md=(.17,.33,.70),hoja=A(.80,-.28,.52),filo=A(.25,-.85,-.35),cd=(-.75,-.65,0)),
 P(pd=(-.03,.44,.03,-4,0),cad=(0,-.14,.01,40,5),pec=(42,9,1),md=(.03,.32,.50),hoja=A(.52,.40,.75),filo=A(-.05,-.85,.45)))
# ---- de vuelta, de su izquierda a su derecha (corte 2)
tajo('d_tajo2',P(pd=(-.03,.38,.055,-4,-14),cad=(0,-.10,-.03,40,3),pec=(36,6,-1),md=(.07,.50,.40),hoja=A(.42,.88,.18),filo=A(.35,-.30,.85),cd=(-.85,-.5,.1)),
 P(pd=(-.03,.53,.02,-4,-8),cad=(0,-.135,.04,36,6),pec=(30,8,-1),md=(.12,.62,.42),hoja=A(.62,.40,-.67),filo=A(.40,.72,.55),cd=(-.85,-.45,.25),mi=(.27,.04,-.18)),
 P(**FON,pec=(42,13,-2),cab=(6,4,0),md=(-.09,.54,.80),hoja=A(-.20,.20,.95),filo=A(-.74,-.66,0),cd=(-.6,-.75,0)),
 P(**FON,pec=(54,13,-3),cab=(8,5,0),md=(-.36,.36,.66),hoja=A(-.82,-.16,.52),filo=A(-.35,-.85,-.25),cd=(-.6,-.75,-.2)),
 P(pd=(-.03,.44,.03,-4,0),cad=(0,-.14,.01,42,5),pec=(52,9,0),md=(-.24,.34,.50),hoja=A(-.30,.50,.80),filo=A(-.62,-.62,.30)))
# ---- tajo fuerte: se recoge el pie, el brazo sube y la hoja cae a la espalda; al soltar, fondo entero
ARMA=P(pd=(-.03,.16,.012,-4,-6),pi=(.05,-.34,0,80,0),cad=(.0,-.115,-.16,50,-3),pec=(66,-6,4),cab=(4,2,0),md=(-.29,.76,.10),hoja=A(-.30,.30,-.90),filo=A(-.10,.92,.30),cd=(-.95,.10,-.10),mi=(.245,.05,-.12))
clip('d_carga',[(0,G),(.12,P(pd=(-.03,.29,.03,-4,-6),cad=(0,-.10,-.08,45,0),pec=(56,1,2),md=(-.25,.52,.34),hoja=A(-.18,.96,.05),filo=A(-.15,-.05,.98),cd=(-.9,-.4,-.1))),(.30,mas(ARMA,md=(.01,-.03,.05),cad=(0,.01,.02,0,0))),(.46,ARMA)])
FB=dict(pd=(-.04,.74,0,-4,0),pi=(.05,-.40,0,70,0),cad=(-.02,-.275,.17,32,12),mi=(.24,.02,-.32))
clip('d_fuerte',[(0,ARMA),(.09,P(pd=(-.04,.56,.05,-4,-10),pi=(.05,-.36,0,76,0),cad=(0,-.16,.02,42,4),pec=(54,3,2),cab=(4,3,0),md=(-.25,.80,.32),hoja=A(-.42,.62,-.66),filo=A(-.15,.70,.68),cd=(-.95,-.10,.1),mi=(.26,.05,-.17))),
 (.20,P(**FB,pec=(26,20,3),cab=(3,2,0),md=(.02,.44,.90),hoja=A(.20,.10,.97),filo=A(.50,-.86,0),cd=(-.75,-.65,0))),(.28,P(**FB,pec=(18,25,4),cab=(4,2,0),md=(.19,.11,.74),hoja=A(.80,-.30,.52),filo=A(.15,-.90,-.40),cd=(-.75,-.65,0))),
 (.38,P(**FB,pec=(18,24,4),cab=(4,2,0),md=(.21,.06,.66),hoja=A(.86,-.30,.42),filo=A(.10,-.90,-.40),cd=(-.75,-.65,0))),(.52,P(pd=(-.03,.52,.035,-4,0),cad=(0,-.19,.04,38,8),pec=(36,13,2),md=(.06,.27,.55),hoja=A(.60,.28,.75),filo=A(0,-.90,.35))),(.66,G)])
# ---- lo que recibe cada uno
TOCA2=P(**FON,pec=(42,13,-2),cab=(6,4,0),md=(-.09,.54,.80),hoja=A(-.20,.20,.95),filo=A(-.74,-.66,0),cd=(-.6,-.75,0))
clip('d_rebota1',[(0,TOCA1),(.07,P(P(**FON),pec=(46,2,-5),md=(-.20,.68,.56),hoja=A(-.42,.88,.20),filo=A(-.30,-.15,.94),cd=(-.8,-.6,0))),(.20,P(pd=(-.03,.44,.02,-4,0),cad=(.02,-.12,-.05,46,-4),pec=(62,-7,-4),cab=(2,6,-2),md=(-.38,.64,.32),hoja=A(-.62,.74,-.26),filo=A(-.35,.05,.93),cd=(-.8,-.6,-.2),mi=(.30,.06,-.12))),(.36,mas(G,pec=(6,-4,-1),md=(-.10,.12,-.04))),(.54,G)])
clip('d_rebota2',[(0,TOCA2),(.07,P(P(**FON),pec=(36,2,3),md=(.02,.68,.56),hoja=A(.40,.88,.24),filo=A(.25,-.20,.94),cd=(-.8,-.6,0))),(.20,P(pd=(-.03,.44,.02,-4,0),cad=(-.01,-.12,-.05,40,-4),pec=(34,-7,4),cab=(10,6,2),md=(.05,.66,.36),hoja=A(.60,.76,-.22),filo=A(.40,.0,.92),cd=(-.8,-.6,.1),mi=(.30,.06,-.12))),(.36,mas(G,pec=(-6,-4,1),md=(.08,.12,-.02))),(.54,G)])
clip('d_para_golpe',[(0,PARA),(.05,mas(PARA,md=(.02,-.055,-.085),pec=(-3,-4,1),cad=(0,-.02,-.03,0,0))),(.22,PARA)])
clip('d_rota',[(0,PARA),(.08,P(PARA,pec=(62,-10,-5),cab=(2,5,-3),cad=(.0,-.09,-.13,48,-6),md=(-.40,.36,.36),hoja=A(-.72,-.10,.68),filo=A(-.50,-.75,-.20),cd=(-.6,-.8,-.3),mi=(.40,.26,-.02))),(.24,P(pd=(-.05,.24,0,-6,0),pi=(.09,-.52,0,74,0),cad=(.02,-.14,-.20,50,-7),pec=(64,-9,-7),cab=(0,8,-3),md=(-.44,.17,.26),hoja=A(-.68,-.52,.52),filo=A(-.45,-.45,-.75),cd=(-.5,-.8,-.4),mi=(.47,.32,-.04))),(.46,P(pd=(-.04,.27,.02,-5,0),pi=(.06,-.44,0,76,0),cad=(.01,-.13,-.12,46,-1),pec=(56,1,-3),md=(-.30,.24,.34),hoja=A(-.35,.12,.92),filo=A(-.60,-.70,0),mi=(.29,.10,-.12))),(.70,G)])
clip('d_empujado',[(0,G),(.06,P(cad=(0,-.14,-.20,34,16),pec=(14,34,8),cab=(12,-24,6),md=(-.30,.28,.26),hoja=A(-.42,.40,.81),mi=(.40,.18,.06))),(.13,P(pd=(-.04,.26,.02,-5,-4),pi=(.06,-.44,.02,77,0),cad=(0,-.16,-.22,38,8),pec=(22,24,6),cab=(10,-12,5),md=(-.36,.27,.24),hoja=A(-.52,.36,.77),mi=(.43,.21,.02))),(.26,P(pd=(-.05,.20,.03,-5,-8),pi=(.07,-.54,0,76,0),cad=(0,-.14,-.20,44,-2),pec=(46,4,0),cab=(5,6,0),md=(-.30,.34,.34),hoja=A(-.32,.55,.77),mi=(.38,.16,-.06))),(.44,G)])
clip('d_toca1',[(0,G),(.06,P(cad=(.02,-.12,-.15,40,-2),pec=(24,-14,13),cab=(-16,-12,9),md=(-.27,.24,.27),hoja=A(-.20,.30,.93),mi=(.31,.12,-.08))),(.20,P(pd=(-.03,.27,0,-4,0),cad=(.02,-.13,-.11,40,2),pec=(38,3,7),cab=(-4,2,4),md=(-.21,.23,.34),hoja=A(-.02,.35,.94),mi=(.28,.06,-.10))),(.40,G)])
b0=P(pd=(-.05,.16,0,-6,0),pi=(.10,-.24,0,70,0),cad=(0,-.06,-.12,40,-6),pec=(44,-10,0),cab=(4,10,0),md=(-.40,.52,.22),hoja=A(-.55,.72,.42),cd=(-.7,-.7,-.2),mi=(.44,.40,.08))
clip('d_borde',[(0,b0),(.14,mas(b0,pd=(.03,.03,.07,0,-6),pec=(6,8,7),md=(-.05,.12,.05),mi=(-.04,-.16,.10),cad=(.01,-.02,.05,0,4))),(.28,mas(b0,pec=(0,14,0),md=(.05,-.10,.10),mi=(0,-.05,.18),cad=(0,-.03,.07,0,6))),(.42,mas(b0,pi=(-.04,.05,.05,0,8),pec=(-6,6,-7),md=(.02,.02,.04),mi=(.02,.06,.04),cad=(-.01,-.01,.03,0,2))),(.56,b0)],60,1)
# ---- saludo y final
F1=dict(pd=(-.03,.09,0,-4,0),pi=(.05,-.10,0,72,0),cad=(0,-.008,-.03,44,0))
s0=P(**F1,pec=(42,0,0),cab=(6,0,0),md=(-.30,.10,.26),hoja=A(-.12,-.50,.86),filo=A(-.45,-.80,-.30),cd=(-.5,-.8,-.3));s1=P(**F1,pec=(38,-2,0),cab=(5,-1,0),md=(-.03,.63,.27),hoja=A(.02,.99,.06),filo=A(.55,0,.84),cd=(-.75,-.75,-.1))
clip('d_salute',[(0,s0),(.35,s1),(.72,mas(s1,md=(0,.01,.01))),(1.02,P(**F1,pec=(50,2,0),cab=(5,6,0),md=(-.40,.20,.44),hoja=A(-.50,-.42,.76),filo=A(-.55,-.60,-.45),cd=(-.5,-.8,-.3))),(1.24,mas(G,pd=(0,-.10,.05,0,-8),cad=(0,.05,.0,0,0),md=(-.10,-.02,.02))),(1.45,G),(1.6,G)])
g0=P(**F1,pec=(34,-3,0),cab=(8,-2,0),md=(-.26,.14,.30),hoja=A(-.06,.99,-.10),filo=A(-.45,.10,.90),cd=(-.75,-.6,-.45));al=P(**F1,pec=(40,-7,3),cab=(8,-8,0),md=(-.26,.92,.20),hoja=A(-.05,.96,.28),filo=A(0,-.25,.96),cd=(-.95,-.1,.1))
clip('d_gana',[(0,G),(.30,mas(al,md=(0,-.12,.05))),(.55,al),(1.15,mas(al,md=(0,.01,0))),(1.65,g0),(3.2,respira(g0,.8))])
# ---- lo que se queda de antes: la patada, la caída y el vuelo al agua, con la guardia nueva a los lados
VIEJO=json.load(open(sys.argv[2])) if len(sys.argv)>2 else {}
for n in('d_vuela','d_cae_d'):
    if n in VIEJO:OUT[n]=VIEJO[n]
# ---- la estocada: la punta baja y mira al rival, el brazo se estira primero y el pie sale detrás; queda un momento clavada y se vuelve
FE=dict(pd=(-.03,.60,0,-4,0),pi=(.05,-.38,0,72,0),cad=(-.01,-.215,.09,40,7),mi=(.31,.04,-.29))
ES=P(**FE,pec=(48,13,0),cab=(5,2,0),md=(-.07,.45,.83),hoja=A(.04,-.03,1),filo=A(-.80,-.60,0),cd=(-.65,-.75,0))
clip('d_estocada',[(0,G),(.15,P(pd=(-.03,.28,.0,-4,0),cad=(0,-.125,-.12,48,-1),pec=(62,-3,1),cab=(4,2,0),md=(-.27,.35,.17),hoja=A(.16,.07,.98),filo=A(-.45,-.88,0),cd=(-.45,-.75,-.60))),(.27,P(pd=(-.03,.46,.05,-4,-10),cad=(0,-.145,.0,44,4),pec=(54,6,0),md=(-.12,.42,.60),hoja=A(.07,0,1),filo=A(-.70,-.70,0),cd=(-.65,-.75,-.1),mi=(.27,.04,-.18))),(.39,ES),(.47,mas(ES,cad=(0,-.01,.02,0,1))),(.62,P(pd=(-.03,.46,.03,-4,0),cad=(0,-.15,.0,42,4),pec=(50,7,0),md=(-.12,.40,.52),hoja=A(.10,.35,.93),filo=A(-.60,-.70,.2),mi=(.27,.04,-.18))),(.80,G)])
json.dump(OUT,open(sys.argv[1],'w'),separators=(',',':'))
def acero(o,k0=.10,k1=.66):
    H=o['D']['RightHand'];h=o['pos']['RightHand'];hub=h+H@(B['medio1_r']-B['RightHand'])*.75;y=H@GRIP[:,1];return hub+y*k0,hub+y*k1
def cruce(a,b,d):
    P0,P1=acero(a);Q0,Q1=[A(-q[0],q[1],d-q[2]) for q in acero(b)];u=np.linspace(0,1,60);X=P0+(P1-P0)*u[:,None];Y=Q0+(Q1-Q0)*u[:,None];M=np.linalg.norm(X[:,None]-Y[None],axis=2);return M.min(),divmod(M.argmin(),60)
if 'mide' in sys.argv:
    tc=dict(t1=TOCA1,t2=TOCA2)
    for d in(1.40,1.46,1.6):print('cruce a',d,{k:round(cruce(resuelve(comoda(v)),resuelve(comoda(PARA)),d)[0],3) for k,v in tc.items()})
print('mano de atrás, separación mínima de la ropa (m):',{a:round(float(b),3) for a,b in HO})
print('muñeca al pedirla y al resolverla (grados), y cuánto se ha girado filo, codo y hoja');[print('  ',*i) for i in INF if i[0]>40]
print(len(OUT),round(os.path.getsize(sys.argv[1])/1e6,2),'MB; velocidad de cada paso',ESC)
r={}
for n,t,q,v in MAL:r.setdefault((n,q),[]).append((t,v))
for k,v in r.items():print('  ojo',k,len(v),v[0],v[len(v)//2])
