"""Los movimientos de la biblioteca Mesh2Motion (CC0) que lleva el juego: python3 anda.py -> pr/*.json; luego, node biblioteca.mjs"""
from pasa import *
import mide2
# sale, de dónde, cuánto se alarga la zancada, si se repite
L=[('andar','walk',1.10),('andar_ella','walk-female',1.08),('correr','run-female',1.08),('atras','walk-backwards',1.05),('cargado_andar','walk-carry',1.12)]
# de ajusta.py: la palma, la forma de los dedos y la mirada
R_=lambda ax,g:Ro.from_rotvec(U(ax)*np.radians(g)).as_matrix()
def palma(o,S):
    q=S[0].lower();H=o['pos'][S+'Hand'];n4=[o['pos'][x+'1_'+q] for x in('indice','medio','anular','menique')];c=np.mean(n4,0)*.6+H*.4;y=U(o['pos']['medio1_'+q]-H);a=U(n4[0]-n4[3]);n=U(np.cross(y,a))*(1 if q=='l' else -1);return c+n*.016,n,y          # centro de la piel de la palma, hacia dónde mira, dedos
def mirada(o,q=.8):
    for h,k in(('neck',.5*q),('Head',q)):
        f=o['D'][h]@[0,0,1.];x=o['D'][h]@[1.,0,0];p=np.degrees(np.arcsin(f[1]));o['D'][h]=R_(x,p*k)@o['D'][h]
    cola(o,'Spine')
def forma(o,S):q=S[0].lower();return {h:o['D'][S+'Hand'].T@o['D'][h] for h in MAPA if h[-2:]=='_'+q}
def dedos(o,S,F,w=1.,dobla=0.):
    """pone los dedos con la forma F (respecto de la mano), en proporción w; dobla: grados de más por falange hacia la palma"""
    _,n,y=palma(o,S);x=np.cross(y,n)
    for h,f in F.items():
        k=0 if h[:3]=='pul' else int(h[-3]);q=R_(x,dobla*k)@o['D'][S+'Hand']@f;a=Ro.from_matrix(o['D'][h]);o['D'][h]=(a*Ro.from_rotvec((a.inv()*Ro.from_matrix(q)).as_rotvec()*w)).as_matrix()
    cola(o,S+'Hand')
def velocidad(c):
    F=mide2.fk(c);dt=c['dur']/(len(F)-1);V=[]
    for S in('Left','Right'):
        q=np.array([p[S+'ToeBase'] for _,p in F]);v=np.gradient(q,dt,axis=0);V+=list(v[q[:,1]<q[:,1].min()+.012,2])
    return -float(np.median(V)),F
def zancada(O,k):
    for o in O:
        z=(o['pos']['LeftUpLeg'][2]+o['pos']['RightUpLeg'][2])/2
        for S in o['pie']:o['pie'][S]=o['pie'][S]*[1,1,k]+[0,0,z*(1-k)]
    # la cadera baja lo justo para que las dos piernas lleguen
    l=lambda a,b:np.linalg.norm(B[a]-B[b]);La=(l('LeftUpLeg','LeftLeg')+l('LeftLeg','LeftFoot'))*.997;b=0
    for o in O:
        for S in o['pie']:
            d=o['pie'][S]-o['pos'][S+'UpLeg'];h=np.hypot(d[0],d[2]);
            if h<La:b=max(b,-d[1]-np.sqrt(La*La-h*h))
    b=min(b,.010)   # bajarla más encoge la figura entera: lo que falte lo pone el pie al levantarse
    for o in O:
        for n in o['pos']:o['pos'][n]=o['pos'][n]-[0,b,0]
    return b
W0=pasa('m2m/walk-relaxed.glb')[0];SUELTA={S:forma(W0[0],S) for S in('Left','Right')}
for sal,de,k in L:
    O,dur,e=pasa(f'm2m/{de}.glb')
    if sal in('andar','andar_ella','atras'):
        for o in O:[dedos(o,S,SUELTA[S]) for S in SUELTA]
    if sal!='cargado_andar':
        for o in O:mirada(o,.6)
    b=zancada(O,k) if k!=1 else 0
    # todos empiezan con el pie izquierdo delante del todo: así se pasa de uno a otro sin cambiar de pie
    n=len(O)-1;a=int(np.argmax([o['pie']['Left'][2]-o['pie']['Right'][2] for o in O[:n]]));O=O[a:n]+O[:a+1]
    c=max(piernas(o) for o in O);[antebrazo(o) for o in O];guarda(sal,O,dur,dict(bucle=1));j=mide2.lee(sal);v,F=velocidad(j);j['velocidad']=round(v,3);json.dump(j,open(f'pr/clip_{sal}.json','w'));print(sal,de,'dur',round(dur,2),'velocidad',round(v,2),'baja',round(b,3),'corta',round(c,3))
