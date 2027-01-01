"""Pasa un movimiento de la base de Carnegie Mellon (BVH de B. Hahne, primer cuadro en T) a nuestro esqueleto. Mismo criterio que pasa.py: la dirección de cada hueso en el mundo."""
from pasa import *
from bvh import Bvh
CM=dict(Hips='Hips',Spine02='LowerBack',Spine01='Spine',Spine='Spine1',neck='Neck1',Head='Head')
for S in('Left','Right'):CM.update({S+a:S+a for a in('Shoulder','Arm','ForeArm','Hand','UpLeg','Leg','Foot','ToeBase')})
CMU='/tmp/cmu/data/'
def pasa_bvh(x,a,b,fps=30,rumbo=None,rel=None):
    """a, b: cuadros (120 por segundo). rumbo: los grados que se giran para que mire a +z. Dedos medio cerrados"""
    s=Bvh(f'{CMU}{int(x.split("_")[0]):03d}/{x}.bvh');R0,P0=s.pose(0);Z=np.array([0,0,1.]);A={}
    for n,q in CM.items():A[n]=np.eye(3)
    for S in('Left','Right'):
        for c in('Arm','ForeArm','UpLeg','Leg'):
            n=S+c;h=hijo(n);A[n]=marco(P0[h]-P0[n],Z)@marco(B[h]-B[n],Z).T
        q=S[0].lower();A[S+'Hand']=giro(B['medio1_'+q]-B[S+'Hand'],P0[S+'Hand']-P0[S+'ForeArm'])
        t=B[S+'ToeBase']-B[S+'Foot'];ts=P0[S+'ToeBase']-P0[S+'Foot'];y=np.degrees(np.arctan2(ts[0],ts[2])-np.arctan2(t[0],t[2]));A[S+'Foot']=A[S+'ToeBase']=Ro.from_euler('y',y,degrees=True).as_matrix()
    L=lambda u,v:np.linalg.norm(B[u]-B[v]);ls=lambda u,v:np.linalg.norm(P0[u]-P0[v]);e=(L('LeftUpLeg','LeftLeg')+L('LeftLeg','LeftFoot'))/(ls('LeftUpLeg','LeftLeg')+ls('LeftLeg','LeftFoot'))
    dur=(b-a)*s.dt;N=max(2,round(dur*fps));O=[];Q=Ro.from_euler('y',rumbo or 0,degrees=True);tob=B['LeftFoot'][1]-SUELO
    # el suelo: lo más bajo que llega el tobillo en todo el movimiento
    F=[s.pose(a+(b-a)*k/N if 0 else int(round(a+(b-a)*k/N))) for k in range(N+1)];bajo=rel if rel is not None else min(min(P['LeftFoot'][1],P['RightFoot'][1]) for _,P in F)
    c0=Q.apply((F[0][1]['LeftUpLeg']+F[0][1]['RightUpLeg'])/2*e)
    for R,P in F:
        D={n:(Q*R[q]*R0[q].inv()).as_matrix()@A[n] for n,q in CM.items()};W=lambda p:Q.apply(p*e)-[c0[0],0,c0[2]]+[0,SUELO+tob-bajo*e,0];pos={}
        for n in MAPA:
            if n not in D:
                S='Left' if n[-1]=='l' else 'Right';k=.55 if not n.startswith('pulgar') else .15;ax=B['indice1_'+n[-1]]-B['menique1_'+n[-1]];ax/=np.linalg.norm(ax);g=int(n[-3]);sg=-1 if S=='Left' else 1
                D[n]=(D[S+'Hand']@Ro.from_rotvec(ax*sg*CIERRA*k*g).as_matrix())
        pos['Hips']=W((P['LeftUpLeg']+P['RightUpLeg'])/2)-D['Hips']@((B['LeftUpLeg']+B['RightUpLeg'])/2-B['Hips'])
        for n in m.ord:
            n=m.nom[n]
            if n in D and n!='Hips':pos[n]=pos[PAD[n]]+D[PAD[n]]@(B[n]-B[PAD[n]])
        O.append(dict(D=D,pos=pos,pie={S:W(P[S+'Foot']) for S in('Left','Right')},man={S:W(P[S+'Hand']) for S in('Left','Right')}))
    for o in O:o['pie0']={S:o['pie'][S].copy() for S in o['pie']}
    return O,dur,e
CIERRA=.5
