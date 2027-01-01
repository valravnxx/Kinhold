"""Los movimientos de los heridos, sobre capturas de personas: caer doblándose (Mesh2Motion death-d, CC0), levantarse del suelo, cojear y estar dolido (Carnegie Mellon 140_09, 91_16, 91_26) y el que ayuda (Mesh2Motion fixing-kneeling).
python3 heridos.py -> pr/clip_*.json"""
from pasa_bvh import *
import copy,sys
from scipy.ndimage import gaussian_filter1d as gf
from scipy.optimize import minimize
np.set_printoptions(precision=3,suppress=True)
R_=lambda ax,g:Ro.from_rotvec(U(ax)*np.radians(g)).as_matrix()
sua=lambda x:(lambda x:x*x*(3-2*x))(np.clip(x,0,1))
FPS=30
BRAZO={S:[S+a for a in('Shoulder','Arm','ForeArm','Hand')]+[h for h in MAPA if h[-2:]=='_'+S[0].lower()] for S in('Left','Right')}
PIERNA={S:[S+a for a in('UpLeg','Leg','Foot','ToeBase')] for S in('Left','Right')}
def palma(o,S):
    q=S[0].lower();H=o['pos'][S+'Hand'];n4=[o['pos'][x+'1_'+q] for x in('indice','medio','anular','menique')];c=np.mean(n4,0)*.6+H*.4;y=U(o['pos']['medio1_'+q]-H);a=U(n4[0]-n4[3]);n=U(np.cross(y,a))*(1 if q=='l' else -1);return c+n*.016,n,y
def rota(o,S,g):
    for h in MAPA:
        if h[-2:]=='_'+S[0].lower():o['D'][h]=g@o['D'][h]
def mano(o,S,T,y1=None,n1=None,polo=None,w=1.,tope=None):
    """palma a T, dedos hacia y1, palma mirando a n1. w: en qué proporción. tope: grados que puede doblarse la muñeca; lo que falte, lo cede la mano"""
    if w<=0:return
    E0=U(o['pos'][S+'ForeArm']-(o['pos'][S+'Arm']+o['pos'][S+'Hand'])/2);E1=E0 if polo is None else U(E0*(1-w)+U(polo)*w);c,n,y=palma(o,S);T=c+(T-c)*w
    def gira_(y2):
        c,n,y=palma(o,S);n2=U(n1-y2*(n1@y2));G=marco(y2,n2)@marco(y,n).T;o['D'][S+'Hand']=G@o['D'][S+'Hand'];rota(o,S,G);cola(o,S+'Hand')
    if y1 is not None:
        y1=U(y1);yw=U(y*(1-w)+y1*w);n0=n;n1_=U(n1);n1=U(n0*(1-w)+n1_*w);gira_(yw)
    for v in range(8 if tope else 1):
        for _ in range(4):
            c,_,_=palma(o,S);t=o['pos'][S+'Hand']+T-c;D0=o['D'][S+'Hand'].copy();miembro(o,S+'Arm',S+'ForeArm',S+'Hand',t,E1,.985);o['D'][S+'Hand']=D0;cola(o,S+'Hand')
        if tope and y1 is not None:
            f=U(o['pos'][S+'Hand']-o['pos'][S+'ForeArm']);a=np.degrees(np.arccos(np.clip(f@yw,-1,1)))
            if a<=tope:y2=yw
            else:ax=np.cross(f,yw);y2=R_(ax,tope)@f
            gira_(y2)
def dedos(o,S,k,w=1.,ab=0.):
    """dedos cerrados por igual: k grados por falange hacia la palma"""
    _,n,y=palma(o,S);q=S[0].lower();H=o['D'][S+'Hand']
    for h in MAPA:
        if h[-2:]!='_'+q:continue
        g=int(h[-3]);x=np.cross(y,n);kk=k*g if h[:3]!='pul' else k*.35*g
        q1=R_(x,kk)@H;a=Ro.from_matrix(o['D'][h]);o['D'][h]=(a*Ro.from_rotvec((a.inv()*Ro.from_matrix(q1)).as_rotvec()*w)).as_matrix()
    cola(o,S+'Hand')
def fk(o):cola(o,'Hips')
def mez(a,b,w,solo=None):
    """de una postura a otra; solo: nada más que esos huesos (lo demás, de a)"""
    o=dict(D={},pos={'Hips':a['pos']['Hips']*(1-w)+b['pos']['Hips']*w if solo is None else a['pos']['Hips'].copy()})
    for n in MAPA:
        if solo is not None and n not in solo:o['D'][n]=a['D'][n].copy();continue
        r=Ro.from_matrix(a['D'][n]);o['D'][n]=(r*Ro.from_rotvec((r.inv()*Ro.from_matrix(b['D'][n])).as_rotvec()*w)).as_matrix()
    fk(o);o['pie']={S:o['pos'][S+'Foot'].copy() for S in('Left','Right')};return o
def espejo(o):
    M=np.diag([-1.,1,1]);sw=lambda n:n.replace('Left','#').replace('Right','Left').replace('#','Right') if n[0] in 'LR' else n[:-1]+dict(l='r',r='l')[n[-1]] if n[-2:] in('_l','_r') else n
    p=dict(D={sw(n):M@d@M for n,d in o['D'].items()},pos={'Hips':M@o['pos']['Hips']});fk(p);p['pie']={S:p['pos'][S+'Foot'].copy() for S in('Left','Right')};return p
def gira(O,g):
    Q=R_([0,1,0],g)
    for o in O:
        for n in o['D']:o['D'][n]=Q@o['D'][n]
        o['pos']={n:Q@p for n,p in o['pos'].items()};o['pie']={S:Q@p for S,p in o['pie'].items()}
def mueve(o,d):
    for k in('pos','pie'):o[k]={n:p+d for n,p in o[k].items()}
def en(O,f):
    """la postura en el cuadro f (con decimales)"""
    f=float(np.clip(f,0,len(O)-1));i=min(int(f),len(O)-2);return mez(O[i],O[i+1],f-i)
def suelo(o,holg=dict(Hand=.035,Head=.10,Foot=.075,ToeBase=.022,ForeArm=.045,Leg=.06,Arm=.06,Spine=.10,Hips=.10)):
    """nada por debajo de la cubierta: se levanta el brazo o la pierna que se hunda"""
    for S in('Left','Right'):
        for a,b,c,z in((S+'Arm',S+'ForeArm',S+'Hand','Hand'),(S+'UpLeg',S+'Leg',S+'Foot','Foot')):
            m_=SUELO+holg[z];p=o['pos'][c].copy();E=o['pos'][b]-(o['pos'][a]+o['pos'][c])/2;me=SUELO+holg['ForeArm' if z=='Hand' else 'Leg'];f=max(0,me-o['pos'][b][1])
            dd=min((o['pos'][h][1] for h in (BRAZO[S][4:] if z=='Hand' else [S+'ToeBase'])),default=9);alza=max(0,m_-p[1],SUELO+(.012 if z=='Hand' else .02)-dd)
            if alza or f:
                D0=o['D'][c].copy();miembro(o,a,b,c,p+[0,alza,0],U(E)+[0,f*9,0],.999);o['D'][c]=D0;cola(o,c)
def suaviza(O,hs,sig):
    """el giro de cada hueso respecto del anterior, sin tirones: media de los cuadros vecinos"""
    for h in hs:
        q=np.array([Ro.from_matrix(o['D'][PAD[h]].T@o['D'][h]).as_quat() for o in O])
        for i in range(1,len(q)):
            if q[i]@q[i-1]<0:q[i]*=-1
        q=gf(q,sig,axis=0,mode='nearest');q/=np.linalg.norm(q,axis=1,keepdims=True);N=Ro.from_quat(q).as_matrix()
        for o,n in zip(O,N):o['_'+h]=n
    for o in O:
        for h in [m.nom[z] for z in m.ord if m.nom[z] in MAPA]:
            if h=='Hips':continue
            if '_'+h in o:o.setdefault('L',{})[h]=o.pop('_'+h)
            else:o.setdefault('L',{})[h]=o['D'][PAD[h]].T@o['D'][h]
        for h in [m.nom[z] for z in m.ord if m.nom[z] in MAPA]:
            if h!='Hips':o['D'][h]=o['D'][PAD[h]]@o['L'][h]
        del o['L'];fk(o)
def antebrazos(O):
    """la torsión del antebrazo pasa a la mano, como en pasa.py, pero sin que dé la vuelta de un cuadro a otro cuando el codo va muy cerrado"""
    for S in('Left','Right'):
        a,b=S+'Arm',S+'ForeArm';ax=B[S+'Hand']-B[b];ant=None
        for o in O:
            d=U(o['D'][b]@ax);ide=giro(o['D'][a]@ax,o['D'][b]@ax)@o['D'][a]
            if ant is None:n=ide
            else:
                n=giro(ant@ax,d)@ant;rv=Ro.from_matrix(ide@n.T).as_rotvec();g=np.degrees(rv@d);n=R_(d,np.clip(g*.25,-7,7))@n
            o['D'][b]=n;ant=n
def fin(nom,O,dur=None,**k):
    if "mide" in sys.argv:import rodillas;rodillas.tabla(nom,O)
    antebrazos(O)
    low=min(min(p[1] for p in o['pos'].values())-SUELO for o in O);print(nom,len(O),'más bajo',round(low,3),'cadera',(O[0]['pos']['Hips']-[0,SUELO,0]).round(2),(O[-1]['pos']['Hips']-[0,SUELO,0]).round(2));guarda(nom,O,dur or (len(O)-1)/FPS,k)
mirar=[]
def piernas2(o,abre=.10):
    """de pie, la rodilla va hacia donde mira el pie, apenas hacia fuera: la captura las junta"""
    for S,s in(('Left',1),('Right',-1)):
        f=o['D'][S+'Foot']@[0,0,1.];p=U(U(f*[1,0,1])+np.array([s*abre,0,0]));z=o['D'][S+'UpLeg']@np.array([0,0,1.]);miembro(o,S+'UpLeg',S+'Leg',S+'Foot',o['pie'][S],z)
        # girar todo el muslo y la espinilla sobre la línea cadera-tobillo
        H,K,T=o['pos'][S+'UpLeg'],o['pos'][S+'Leg'],o['pos'][S+'Foot'];u=U(T-H);a=K-H;a=a-u*(a@u);b=p-u*(p@u);g=np.arctan2(u@np.cross(U(a),U(b)),U(a)@U(b));Q=Ro.from_rotvec(u*g).as_matrix();DF,DT=o['D'][S+'Foot'].copy(),o['D'][S+'ToeBase'].copy()
        for h in(S+'UpLeg',S+'Leg'):o['D'][h]=Q@o['D'][h]
        o['D'][S+'Foot'],o['D'][S+'ToeBase']=DF,DT;cola(o,S+'UpLeg')
# ---- 1. cómo queda en el suelo y cómo se levanta: la misma captura, así que no hay salto
A,_,_=pasa_bvh('140_09',60,600);[piernas(o) for o in A];n=len(A)
d=A[-1]['pos']['Hips']-A[0]['pos']['Hips'];gira(A,-np.degrees(np.arctan2(d[0],d[2])))
# el rumbo del final, mirando a proa: se reparte mientras se pone en pie
z=A[-1]['D']['Hips']@[0,0,1.];yf=np.degrees(np.arctan2(z[0],z[2]));z=A[0]['D']['Spine']@[0,1.,0];print('rumbo final',yf,'cabeza hacia',z)
for i,o in enumerate(A):
    w=sua((i/(n-1)-.35)/.55);c=o['pos']['Hips'].copy();Q=R_([0,1,0],-yf*w)
    for h in o['D']:o['D'][h]=Q@o['D'][h]
    o['pie']={S:c+Q@(p-c) for S,p in o['pie'].items()};fk(o)
Y=np.array([o['pos']['Hips'] for o in A]);ZS=-.60    # dónde queda la cadera tendido
LARGO=-Y[0][2]+Y[-1][2];print('avance',LARGO)
for i,o in enumerate(A):
    w=sua((i/(n-1)-.15)/.45);baja=.095*(1-sua((i/(n-1)-.22)/.4));mueve(o,[-Y[0][0]*(1-w)-Y[-1][0]*w,-baja,(ZS-Y[0][2])*(1-w)+(-.03-Y[-1][2])*w])
# ---- 2. dolido, de pie: la mano izquierda en la herida (91_26, los tres segundos de antes de andar)
Ddol,_,_=pasa_bvh('91_26',20,330,rumbo=176);[piernas(o) for o in Ddol]
HER=np.array([.075,-.035,.150])   # la herida, desde «Spine02» (los riñones), por delante y a la izquierda: fuera de la piel
def encoge(o,g,lado=3.,cab=.45):
    """el tronco se cierra sobre la herida; la cabeza se queda mirando al frente"""
    for h,k in(('Spine02',.3),('Spine01',.65),('Spine',1.),('neck',1-.5*cab),('Head',1-cab)):
        G=R_([1,0,0],g*k)@R_([0,0,1],-lado*k);o['D'][h]=G@o['D'][h]
    G=R_([1,0,0],g)@R_([0,0,1],-lado)
    for S in BRAZO:
        for h in BRAZO[S]:o['D'][h]=G@o['D'][h]
    fk(o)
def herida(o,S='Left',w=1.,fuera=0.):
    s=1 if S=='Left' else -1;M=o['D']['Spine02'];T=o['pos']['Spine02']+M@(HER*[s,1,1]+[0,0,fuera]);mano(o,S,T,M@np.array([-s*.90,-.20,.18]),M@np.array([-s*.18,.02,-1.]),M@np.array([s*.75,-.55,-.25]),w);dedos(o,S,4,w)
def suelto(o,S,w=1.):
    """el otro brazo, caído, con el codo algo doblado"""
    s=1 if S=='Left' else -1;T=o['pos'][S+'Arm']+np.array([s*.11,-.565,.05]);mano(o,S,T,np.array([-s*.05,-1,.16]),np.array([-s*.72,-.05,-.68]),np.array([s*.5,-.1,-.8]),w);dedos(o,S,16,w)
for o in Ddol:
    encoge(o,11);herida(o)
c=np.mean([o['pos']['Hips'] for o in Ddol],0)
for o in Ddol:mueve(o,[-c[0],0,-c[2]-.03]);o['pie']={S:o['pos'][S+'Foot'].copy() for S in o['pie']}
# los pies, clavados: la captura apenas los mueve
for S in('Left','Right'):
    m_=np.mean([o['pie'][S] for o in Ddol],0)
    m_[1]=SUELO+(B['LeftFoot'][1]-SUELO);yp=np.mean([np.arctan2(*(o['D'][S+'Foot']@[0,0,1.])[[0,2]]) for o in Ddol])
    for o in Ddol:
        for h in('Foot','ToeBase'):o['D'][S+h]=Ro.from_euler('y',yp).as_matrix()
    m_[0]=.125 if S=='Left' else -.125;m_[2]=.05 if S=='Left' else -.09      # separados, uno algo adelantado
    for o in Ddol:o['pie'][S]=m_.copy()
for o in Ddol:
    o['pos']['Hips'][1]-=.022;fk(o);piernas2(o);suelto(o,'Right');herida(o)
mirar.append(('dolido',Ddol))
# ---- tendido: respira corto, mueve la cabeza y encoge una pierna; la mano, en la herida
import rodillas as rd
def recoge(o,x,g,w=1.):
    """la pierna izquierda del tendido, recogida: abierta, el que ayuda se arrodillaba encima"""
    p=o['pos']['LeftFoot'].copy();p[0]=p[0]*(1-w)+x*w;o['pie']={'Left':p,'Right':o['pos']['RightFoot'].copy()};piernas(o);d1,d2,K=rd.pon(o,'Left',rd.angulo(o,'Left')*(1-w)+g*w);y=np.arctan2(*(o['D']['LeftFoot']@[0,0,1.])[[0,2]]);Q=Ro.from_euler('y',(np.radians(25)-y)*w).as_matrix()
    o['D']['LeftUpLeg'],o['D']['LeftLeg']=d1,d2
    for h in('LeftFoot','LeftToeBase'):o['D'][h]=Q@o['D'][h]
    cola(o,'LeftUpLeg')
T0=copy.deepcopy(A[0]);recoge(T0,.25,-14);TD=[];NT=int(5.2*FPS)
for i in range(NT+1):
    f=2*np.pi*i/NT;o=copy.deepcopy(T0);r=np.sin(f*3);q=np.sin(f);q2=np.sin(f*2+.6)
    for h,k in(('Spine02',.5),('Spine01',1.2),('Spine',1.)):
        G=R_([1,0,0],-1.3*k*r+1.5*max(0,q2)*k);o['D'][h]=G@o['D'][h]
    for h,k in(('neck',.5),('Head',1)):o['D'][h]=R_(T0['D']['Spine']@[0,1.,0],(9*q+5*q2)*k)@R_([1,0,0],(4+3*q2)*k)@o['D'][h]
    o['D']['Head']=o['D']['Head'];fk(o)
    for S,a,b in(('Left',.5,.10),('Right',-.6,.045)):o['pie'][S]=T0['pos'][S+'Foot']+np.array([0,0,-b*(.5-.5*np.cos(f+a))])
    piernas(o);herida(o,'Left',1.);suelo(o);TD.append(o)
TD[-1]=copy.deepcopy(TD[0]);mirar.append(('tendido',TD))
# levantarse: sale del tendido y acaba en el dolido; el paso final, pie a pie
AL=[]
for i,o in enumerate(A):
    t=i/FPS
    w=sua(t/.7);p=mez(TD[0],o,w) if w<1 else copy.deepcopy(o);p['pie']={S:p['pos'][S+'Foot'].copy() for S in('Left','Right')};AL.append(p)
ta=len(AL);NF=int(.75*FPS);u=AL[-1]
for i in range(1,NF+1):
    t=i/NF;o=mez(u,Ddol[min(i,len(Ddol)-1)] if 0 else Ddol[0],sua(t));pie={}
    for S,a in(('Right',0.),('Left',.42)):
        k=sua((t-a)/.55);p0,p1=u['pos'][S+'Foot'],Ddol[0]['pos'][S+'Foot'];pie[S]=p0*(1-k)+p1*k+np.array([0,.055*np.sin(np.pi*k)*min(1,np.hypot(*(p1-p0)[[0,2]])/.12),0])
    o['pie']=pie;piernas2(o);AL.append(o)
for i,o in enumerate(AL[:ta]):
    w=sua((i/FPS-3.55)/.45)
    if w>0:
        q=copy.deepcopy(o);q['pie']={S:q['pos'][S+'Foot'].copy() for S in q['pie']};q['pos']['Hips'][1]+=.03*w;fk(q);piernas2(q);AL[i]=mez(o,q,w)
# la mano vuelve a la herida al ponerse en pie
for i,o in enumerate(AL):
    t=i/FPS;w=sua((t-3.6)/.8)
    if 0<w:suelto(o,'Right',w)
    herida(o,'Left',1)
    suelo(o)
# el reloj de la subida: incorporarse, algo más vivo; ponerse en pie, a su paso
TAL=4.3;WT=([0,.25,1.5,2.5,3.35,TAL],[0,.45,2.05,3.25,4.1,(len(AL)-1)/FPS]);from scipy.interpolate import PchipInterpolator
wt=PchipInterpolator(*WT);AL=[en(AL,float(wt(i/FPS))*FPS) for i in range(round(TAL*FPS)+1)]
# para levantarse se recogen los pies: la captura deja el izquierdo a medio metro del cuerpo y la rodilla se iba hacia dentro
yd=Ddol[0]['pos']['Hips'][1]
for i,o in enumerate(AL):
    y=o['pos']['Hips'][1];w=sua((i/FPS-2.7)/.5);k=.02;y1=-k*np.log(np.exp(-y/k)+np.exp(-(yd+.004)/k));mueve(o,[0,(y1-y)*w,0])
    for S in('Left','Right'):o['pos'][S+'Foot'][1]-=(y1-y)*w
for i,o in enumerate(AL):
    t=i/FPS;w=sua((t-.95)/1.05);p=o['pos']['LeftFoot'].copy();p[0]=.25*(1-w)+max(.20,min(p[0],.215))*w;p[1]+=.035*np.sin(np.pi*w);o['pie']={'Left':p,'Right':o['pos']['RightFoot'].copy()};piernas(o)
mirar.append(('alza',AL))
# ---- 3. caer: se dobla, cede y cae sentado y de espaldas. Los brazos no vuelan: uno se queda en la herida y el otro busca el suelo
C,dc,_=pasa('m2m/death-d.glb');[piernas(o) for o in C];CA=[];nc=len(C);Zc=C[-1]['pos']['Hips'][2]
dur=1.75;N=int(dur*FPS)
def reloj(t):   # el golpe, seco; la caída, a su peso; el final del original, que es largo, se acorta
    return np.interp(t,[0,.16,.42,.86,1.14,1.7],[0,.20,.72,1.12,1.42,2.1])
for i in range(N+1):
    t=i/FPS;o=en(C,reloj(t)/dc*(nc-1));z=o['pos']['Hips'][2];k=1-sua((t-.62)/.3);pz=.17*sua((t-.06)/.24)
    for S,s in(('Left',1),('Right',-1)):
        p=o['pos'][S+'Foot'].copy();x=o['pos']['Hips'][0]+s*.115;p[0]+=(x+(p[0]-x)*.6-p[0])*k
        if S=='Right':p[2]-=pz*k;p[1]+=.05*np.sin(np.pi*np.clip((t-.06)/.24,0,1))
        o['pie'][S]=p
    o['pos']['Hips'][1]+=.07*k*sua(t/.1)*(1-.5*sua((t-.3)/.3));fk(o)
    if k>0:q=copy.deepcopy(o);piernas2(q);o=mez(o,q,k)
    mueve(o,[0,0,(ZS-Zc)*sua((t-.34)/.56)])
    c_=sua((t-.03)/.22)*(1-sua((t-.98)/.30));encoge(o,13*c_+13*sua((t-.36)/.2)*c_,4*c_,.35);o['pie']={S:o['pos'][S+'Foot'].copy() for S in o['pie']}
    w=sua((t-.80)/.58);o=mez(o,TD[0],w)
    k=sua((t-.05)/.22);herida(o,'Left',k)
    # el brazo derecho: atrás, a parar el golpe, y se abre en el suelo
    e=sua((t-.38)/.28)*(1-sua((t-.98)/.40))
    if e>0:
        h=o['pos']['RightArm'];T=np.array([h[0]-.28,max(SUELO+.035,h[1]-.50),h[2]-.20]);mano(o,'Right',T,np.array([-.55,-.35,-.6]),np.array([.1,-1,.1]),np.array([-.8,.1,-.6]),e);dedos(o,'Right',4,e)
    suelo(o);CA.append(o)
mirar.append(('derriba_c',CA))
# ---- 4. cojear: las piernas de la captura de la cojera (91_16) y el tronco de la del herido en el vientre (91_26)
L,_,_=pasa_bvh('91_16',380,800,rumbo=180,fps=60);V=np.array([o['pos']['Hips'] for o in L]);best=None
fir=lambda i:np.concatenate([(L[i]['pie'][S]-L[i]['pos']['Hips']) for S in('Left','Right')])
for i in range(0,len(L)-70):
    for j in range(i+55,min(len(L)-3,i+110)):
        e=np.linalg.norm(fir(i)-fir(j))+.12*np.linalg.norm((fir(i+2)-fir(i))-(fir(j+2)-fir(j)))*10
        if best is None or e<best[0]:best=(e,i,j)
e,i0,i1=best;print('ciclo de la cojera',e,i0,i1,'s',(i1-i0)/60,'v',(V[i1][2]-V[i0][2])/((i1-i0)/60))
VC=.96;du=(i1-i0)/60;CO=[];nn=i1-i0;v0=(V[i1]-V[i0])/nn;K0=copy.deepcopy(Ddol[0])
for k in range(nn+1):
    o=copy.deepcopy(L[i0+k]);mueve(o,-np.array([V[i0][0]+v0[0]*k,0,V[i0][2]+v0[2]*k]));o['pie']={S:p for S,p in o['pie'].items()};CO.append(o)
# cerrar el ciclo: el error se reparte
ef={S:CO[-1]['pie'][S]-CO[0]['pie'][S] for S in('Left','Right')};eh=CO[-1]['pos']['Hips']-CO[0]['pos']['Hips']
for k,o in enumerate(CO):
    w=k/nn;o['pos']['Hips']=o['pos']['Hips']-eh*w;o['pie']={S:o['pie'][S]-ef[S]*w for S in ef}
    for h in MAPA:
        r=Ro.from_matrix(o['D'][h]);
    fk(o)
Dm={h:Ro.concatenate([Ro.from_matrix(o['D'][h]) for o in CO[:-1]]).mean() for h in MAPA};De={h:(Ro.from_matrix(CO[-1]['D'][h]).inv()*Ro.from_matrix(CO[0]['D'][h])).as_rotvec() for h in MAPA}
for k,o in enumerate(CO):
    for h in MAPA:o['D'][h]=(Ro.from_matrix(o['D'][h])*Ro.from_rotvec(De[h]*k/nn)).as_matrix()
    b=mez(o,K0,1.,[h for h in MAPA if h in('Spine02','Spine01','Spine','neck','Head') or h in BRAZO['Left'] or h in BRAZO['Right']])
    # del balanceo del tronco de la cojera se queda la mitad, sobre el tronco del herido
    for h,am in(('Spine02',.6),('Spine01',.55),('Spine',.5),('neck',.25),('Head',.15)):
        q=(Ro.from_matrix(o['D'][h])*Dm[h].inv()).as_rotvec();b['D'][h]=Ro.from_rotvec(q*am).as_matrix()@b['D'][h]
        if h=='Spine':G=Ro.from_rotvec(q*am).as_matrix()
    for S in BRAZO:
        for h in BRAZO[S]:b['D'][h]=G@b['D'][h]
    fk(b);o['D'],o['pos']=b['D'],b['pos'];encoge(o,4,1.)
v_=-v0[2]*60;print('velocidad',v_)
# la velocidad exacta: el pie que apoya va hacia atrás a VC
TC=du*(-v_)/VC if 0 else du
sc=VC/(v0[2]*60);print('escala de zancada',sc)
for o in CO:
    for S in o['pie']:o['pie'][S][2]*=sc**.5
TC=du*sc**-.5
# altura del pie que apoya: cada pie, a ras de cubierta; nunca por debajo
for S in('Left','Right'):
    b_=np.percentile([o['pie'][S][1] for o in CO],12)-(SUELO+(B['LeftFoot'][1]-SUELO))
    for o in CO:o['pie'][S][1]-=b_
# la cojera: al cargar sobre la pierna del lado herido, el cuerpo se vence hacia ella y se hunde; y sale de ahí deprisa
mL=np.argmin([abs(o['pie']['Left'][2]-o['pos']['Hips'][2])+9*(o['pie']['Left'][1]>SUELO+.11) for o in CO]);print('media pisada izquierda',mL,nn)
for k,o in enumerate(CO):
    d_=((k-mL)/nn+.5)%1-.5;w=np.exp(-(d_/.13)**2);o['pos']['Hips'][1]-=.032*w;o['pos']['Hips'][0]+=.022*w;cola(o,'Hips')
    for h,kk in(('Hips',.15),('Spine02',.45),('Spine01',.8),('Spine',1.),('neck',.6),('Head',.55)):o['D'][h]=R_([0,0,1],-9*w*kk)@R_([1,0,0],6*w*kk)@o['D'][h]
    for S in BRAZO:
        for h in BRAZO[S]:o['D'][h]=R_([0,0,1],-9*w)@R_([1,0,0],6*w)@o['D'][h]
    cola(o,'Hips')
for k,o in enumerate(CO):
    for S in o['pie']:o['pie'][S][1]=max(o['pie'][S][1],SUELO+(B['LeftFoot'][1]-SUELO)-.004)
    o['pos']['Hips'][1]+=.0;fk(o);f=piernas2(o,.05)
    w=k/nn*2*np.pi;herida(o,'Left');fz=(o['pie']['Left'][2]-o['pie']['Right'][2])
    h=o['pos']['RightArm'];T=h+np.array([-.13,-.49,.06+.28*fz]);mano(o,'Right',T,np.array([.05,-1,.25+.3*fz]),np.array([.75,0,-.6]),np.array([-.5,-.1,-.8]),1);dedos(o,'Right',17)
mirar.append(('cojear',CO))
# ---- 5. el que ayuda: se arrodilla al lado, le pasa un brazo por la espalda, le coge la mano y se levantan juntos
ADEL=.70                                   # segundos que tarda en llegar abajo antes de que el herido empiece a subir
LADO,ATRAS=.62,.42                         # dónde lo pone el servidor: a este lado y a esta altura del cuerpo
K_,dk,_=pasa('m2m/fixing-kneeling.glb');[piernas(o) for o in K_];nk=len(K_)
QH=R_([0,1,0],-90);HP=np.array([LADO,0,-ATRAS]);aV=lambda p:QH.T@(p-HP);dV=lambda v:QH.T@v      # del herido al que ayuda
TY=ADEL+TAL;NY=round(TY*FPS);AY=[];con=[]
rel=PchipInterpolator([0,.22,ADEL+.15,ADEL+2.45,ADEL+3.45,TY],[0,.08,1.05,5.30,6.15,dk-.001])
def obj_(t):
    v=en(AL,max(0,t-ADEL)*FPS) if t>ADEL else TD[int(t*FPS)%(len(TD)-1)];S=v['D']['Spine'];p=v['pos']['Spine']
    ts=t-ADEL;a1=sua((ts-.5)/.9);a2=sua((ts-2.1)/.5);esp=p+S@np.array([.075-.19*a1+.065*a2,.035-.03*a1+.03*a2,-.112-.008*a1-.16*sua((ts-3.2)/.45)]);return v,esp,S
for i in range(NY+1):
    t=i/FPS;o=en(K_,float(rel(t))/dk*(nk-1));h=o['pos']['Hips'].copy();pies={S:o['pos'][S+'Foot'].copy() for S in o['pie']}
    Sp=o['D']['Spine'].copy();rel_={h:Ro.from_matrix(o['D'][PAD[h]].T@o['D'][h]).as_rotvec() for h in('Spine02','Spine01','Spine')}
    for h in('Spine02','Spine01','Spine'):o['D'][h]=o['D'][PAD[h]]@Ro.from_rotvec(rel_[h]*.45).as_matrix()
    G=o['D']['Spine']@Sp.T
    for h in BRAZO['Left']+BRAZO['Right']+['neck','Head']:o['D'][h]=G@o['D'][h]
    DD=np.array([-.27,0,-.14]);ks=sua((t-ADEL-2.15)/.9)*(1-sua((t-ADEL-3.45)/.75));kb=sua(t/.5)*(1-sua((t-ADEL-2.5)/1.));d=DD*kb+np.array([-.04,0,.08])*ks
    p0=K_[0]['pos']['LeftFoot'];P1=en(K_,float(rel(1.5))/dk*(nk-1))['pos']['LeftFoot']+DD+[0,0,.05];P2=K_[-1]['pos']['LeftFoot'];a=sua((t-.06)/.42);b=sua((t-ADEL-3.3)/.42)
    d=d+np.array([0,.03*kb,0]);mueve(o,d);fk(o);o['pie']={'Left':(p0*(1-a)+P1*a)*(1-b)+P2*b+np.array([0,.07*np.sin(np.pi*a)+.05*np.sin(np.pi*b),0]),'Right':pies['Right']+DD*sua(t/.45)*(1-sua((t-ADEL-2.5)/.8))};v,esp,S=obj_(t)
    wr=sua((t-.35)/.5)*(1-sua((t-TY+.95)/.80));wl=sua((t-.40)/.45)*(1-sua((t-ADEL-3.02)/.85));con.append((wr,wl))
    AY.append((o,aV(esp),S,wr,wl,v,t-ADEL))
def inclina(o,a,b,c):
    q=copy.deepcopy(o)
    for h,k in(('Hips',.82),('Spine02',.88),('Spine01',.94),('Spine',1.),('neck',.8),('Head',.55)):q['D'][h]=R_([0,1,0],b*k)@R_([0,0,1],c*k)@R_([1,0,0],a*k*(1 if h not in('neck','Head') else .35)-(0 if h not in('neck','Head') else 9))@q['D'][h]
    G=R_([0,1,0],b)@R_([0,0,1],c)@R_([1,0,0],a)
    for S in BRAZO:
        for h in BRAZO[S]:q['D'][h]=G@q['D'][h]
    fk(q);return q
LB=np.linalg.norm(B['RightForeArm']-B['RightArm'])+np.linalg.norm(B['RightHand']-B['RightForeArm'])
P=[];x0=np.zeros(3)
for o,esp,S,wr,wl,v,_ in AY:
    Mz=aV(v['pos']['LeftForeArm'])
    def f(x):
        q=inclina(o,*x);r=max(0,np.linalg.norm(q['pos']['RightArm']-esp)-LB*.93);l=max(0,np.linalg.norm(q['pos']['LeftArm']-Mz)-LB*.93);return 60*(wr*r*r+wl*l*l)+.00022*(x[0]**2+.8*x[1]**2+1.5*x[2]**2)+.02*(max(0,abs(x[0]-6)-20)**2+max(0,abs(x[1])-32)**2+max(0,abs(x[2])-14)**2)
    x0=minimize(f,x0*.7,method='Nelder-Mead',options=dict(maxiter=220,xatol=.2,fatol=1e-6,initial_simplex=np.array([x0*.7,x0*.7+[12,0,0],x0*.7+[0,12,0],x0*.7+[0,0,8]]))).x;P.append(x0)
P=gf(np.array(P),3,axis=0);print('inclinación del que ayuda',P.min(0),P.max(0));AYU=[];FAB=[];FAL=[];PREV={}
for i,((o,esp,S,wr,wl,v,ts_),x) in enumerate(zip(AY,P)):
    q=inclina(o,*x);q['pie']=o['pie'];piernas(q);SL=dV(1) if 0 else QH.T@S
    # la derecha, por la espalda: los dedos hacia el otro hombro, la palma contra la camisa
    lib=copy.deepcopy(q)      # los brazos sueltos, como vienen: al llegar y al soltar se pasa de una postura a otra, hueso a hueso
    if wr>0:mano(q,'Right',esp,SL@np.array([-.90,.12,.10]),SL@np.array([.30,0,.95]),np.array([-.5,-.75,-.1]),1.,45);dedos(q,'Right',7,1.)
    # la izquierda, en el brazo del herido, por encima del codo; él no suelta la herida
    eje=v['pos']['LeftArm']*.34+v['pos']['LeftForeArm']*.66;ej=U(v['pos']['LeftForeArm']-v['pos']['LeftArm']);hb=HP+QH@q['pos']['LeftArm'];fu=hb-eje;fu=U(fu-ej*(fu@ej));si=np.sin(np.pi*np.clip((ts_+.25)/.75,0,1))**2;sb=np.sin(np.pi*np.clip((ts_-1.95)/.85,0,1))**2;k1=sua((ts_-2.80)/.28);k2=sua((ts_-2.93)/.85);de=U(np.cross(ej,fu));cod=(eje+de*(.050+.13*k1+.13*sb+.08*si)+fu*.012+ej*.05*sb)*(1-k2)+(HP+QH@palma(lib,'Left')[0])*k2+de*.13*np.sin(np.pi*k2)   # al soltar, la mano se separa hacia fuera y va por el aire, sin cruzar la manga, a donde la tiene de pie   # por delante del brazo, los dedos hacia dentro: así la muñeca va recta
    if wl>0:mano(q,'Left',aV(cod),dV(-fu+.15*de),dV(-de),np.array([.35,-.9,-.35]),1.,38);dedos(q,'Left',26,1.)
    pie_=q['pie'];q=mez(lib,q,wr,BRAZO['Right']) if 0 else q
    for S,w_ in(('Right',wr),('Left',wl)):
        N_={}
        for b_ in BRAZO[S]:      # cada hueso, respecto del anterior: la mano gira sobre el antebrazo y la muñeca no se quiebra
            pa_=PAD[b_];la,lb=(Ro.from_matrix(z_['D'][pa_].T@z_['D'][b_]) for z_ in(lib,q));rv=(la.inv()*lb).as_rotvec();an_=np.linalg.norm(rv);ant=PREV.get(b_);rv=min((rv,rv*(1-2*np.pi/max(an_,1e-6))),key=lambda z_:np.linalg.norm(z_-ant)) if ant is not None and an_>1.5 else rv;PREV[b_]=rv;N_[b_]=(la*Ro.from_rotvec(rv*w_)).as_matrix()
        for b_ in [m.nom[z_] for z_ in m.ord if m.nom[z_] in N_]:q['D'][b_]=q['D'][PAD[b_]]@N_[b_]
    fk(q);q['pie']=pie_;FAL.append(np.linalg.norm(palma(q,'Right')[0]-esp)*(wr>.95));FAB.append(np.linalg.norm(palma(q,'Left')[0]-aV(cod))*(wl>.95))
    AYU.append(q)
print('palma al brazo',(np.array(FAB)[::5]*100).round().astype(int));mirar.append(('ayuda',AYU));mirar.append(('alza2',AL))
AYE=[espejo(o) for o in AYU];ALE=[espejo(o) for o in AL]
# en el espejo, la mano del herido acaba en la misma herida de siempre
for i,o in enumerate(ALE):
    t=i/FPS;w=sua((t-2.9)/.8);w0=1-sua(t/.5);o2=AL[i]
    herida(o,'Left',1);ALE[i]=mez(o,o2,w) if w>0 else o
if __name__=='__main__':
    sys.path.insert(0,'/tmp');from gira import pinta
    P0_=[[{S:o['pos'][S+'Foot'].copy() for S in('Left','Right')} for o in X_] for X_ in(AL,ALE)];suaviza(AL,PIERNA['Right']+PIERNA['Left'],1.6);suaviza(ALE,PIERNA['Right']+PIERNA['Left'],1.6);suaviza(CA,['RightArm','RightForeArm','RightHand'],1.7);[suelo(o) for o in AL+ALE+CA];import rodillas as rd;[(o.__setitem__('pie',p),piernas(o)) for X_,Q_ in zip((AL,ALE),P0_) for o,p in zip(X_,Q_)];Ddm=[copy.deepcopy(o) for o in Ddol];wa_=[float(sua((i/FPS-1.5)/.5)*(1-sua((i/FPS-4.0)/.3))) for i in range(len(AL))];[(rd.arregla(X_,TD[0],Ddol[0]),rd.apoya(X_,wa_,tope=28.)) for X_ in(AL,ALE) for _ in(0,1)];wb_=[float(sua((i/FPS-.1)/.5)) for i in range(len(AYU))];rd.arregla(AL,TD[0],Ddol[0]);rd.arregla(CA,None,TD[0]);rd.arregla(AYU);rd.apoya(AYU,wb_,pies=('Left',),puntas=False,tope=28.);rd.arregla(AYU);rd.arregla(CO,bucle=True);AE_=[espejo(TD[0]),espejo(Ddol[0])];rd.arregla(ALE,TD[0],Ddol[0]);AYE[:]=[espejo(o) for o in AYU];fin('dolido',Ddol,bucle=1);fin('tendido',TD,bucle=1);fin('alza',AL);fin('derriba_c',CA);fin('ayuda',AYU,adel=ADEL);fin('ayuda_e',AYE,adel=ADEL);fin('alza_e',ALE);fin('cojear',CO,TC,bucle=1,velocidad=VC)
    pinta(mirar,'/tmp/s5.png')
