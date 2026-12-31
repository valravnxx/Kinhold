"""Pasa un movimiento de Mesh2Motion (CC0) a nuestro esqueleto: mismas direcciones de cada hueso en el mundo, dedos incluidos; los pies se rehacen al largo de nuestras piernas."""
from esq import *
import json
U=lambda v:np.asarray(v,float)/np.linalg.norm(v)
def marco(y,z):
    y=U(y);x=U(np.cross(y,z));return np.array([x,y,np.cross(x,y)]).T
m=Esq('m2m/marinero.glb');SB=Esq('m2m/skeleton.glb') if 0 else None
B={n:M[:3,3] for n,M in m.bind.items()};BR={n:Ro.from_matrix(M[:3,:3]/np.linalg.norm(M[:3,0])) for n,M in m.bind.items()}
DED=dict(pulgar='thumb',indice='index',medio='middle',anular='ring',menique='pinky');MAPA=dict(Hips='pelvis',Spine02='spine_01',Spine01='spine_02',Spine='spine_03',neck='neck_01',Head='head')
for S,q in(('Left','l'),('Right','r')):
    MAPA.update({S+a:b+'_'+q for a,b in dict(Shoulder='clavicle',Arm='upperarm',ForeArm='lowerarm',Hand='hand',UpLeg='thigh',Leg='calf',Foot='foot',ToeBase='ball').items()});MAPA.update({f'{a}{k}_{q}':f'{b}_0{k}_{q}' for a,b in DED.items() for k in(1,2,3)})
def hijo(n):
    if n[-2:] in('_l','_r'):return n[:-3]+str(int(n[-3])+1)+n[-2:] if n[-3]!='3' else None
    S='Left' if n[0]=='L' else 'Right';return S+dict(Arm='ForeArm',ForeArm='Hand',UpLeg='Leg',Leg='Foot')[n[len(S):]]
def ajuste(s):
    sb={n:M[:3,3] for n,M in s.bind.items()};A={n:np.eye(3) for n in MAPA};Z=np.array([0,0,1.])
    for S,q in(('Left','l'),('Right','r')):
        for a in('Arm','ForeArm','UpLeg','Leg'):
            n=S+a;h=hijo(n);A[n]=marco(sb[MAPA[h]]-sb[MAPA[n]],Z)@marco(B[h]-B[n],Z).T
        FT=marco(B['medio1_'+q]-B[S+'Hand'],B['indice1_'+q]-B['menique1_'+q]);FS=marco(sb['middle_01_'+q]-sb['hand_'+q],sb['index_01_'+q]-sb['pinky_01_'+q]);A[S+'Hand']=FS@FT.T
        for d in DED:
            for k in(1,2,3):
                n=f'{d}{k}_{q}';a,b=(k,k+1) if k<3 else (2,3);dt=B[f'{d}{b}_{q}']-B[f'{d}{a}_{q}'];ds=sb[f'{DED[d]}_0{b}_{q}']-sb[f'{DED[d]}_0{a}_{q}'];rT,rS=(FT[:,2],FS[:,2]) if d!='pulgar' else (FT[:,0],FS[:,0]);A[n]=marco(ds,rS)@marco(dt,rT).T
        t=B[S+'ToeBase']-B[S+'Foot'];ts=sb['ball_'+q]-sb['foot_'+q];y=np.degrees(np.arctan2(ts[0],ts[2])-np.arctan2(t[0],t[2]));A[S+'Foot']=A[S+'ToeBase']=Ro.from_euler('y',y,degrees=True).as_matrix()
    return A,sb
SUELO=-.952
PAD={n:next((x for x in [m.nom[m.pa[m.ix[n]]]]),None) for n in MAPA}
def pasa(f,fps=30,abre_pies=0.,quieto_pies=None):
    s=Esq(f);C,dur=s.anim();A,sb=ajuste(s);N=max(2,round(dur*fps));SBR={n:Ro.from_matrix(M[:3,:3]) for n,M in s.bind.items()};L=lambda a,b:np.linalg.norm(B[a]-B[b]);ls=lambda a,b:np.linalg.norm(sb[a]-sb[b]);e=(L('LeftUpLeg','LeftLeg')+L('LeftLeg','LeftFoot'))/(ls('thigh_l','calf_l')+ls('calf_l','foot_l'));tob=B['LeftFoot'][1]-SUELO;O=[]
    for k in range(N+1):
        R,P=s.pose(C,dur*k/N);D={n:(R[q]*SBR[q].inv()).as_matrix()@A[n] for n,q in MAPA.items()};pos={}
        c=(P['thigh_l']+P['thigh_r'])/2*e;c[1]+=SUELO+tob-sb['foot_l'][1]*e;pos['Hips']=c-D['Hips']@((B['LeftUpLeg']+B['RightUpLeg'])/2-B['Hips'])
        for n in m.ord:
            n=m.nom[n]
            if n in D and n!='Hips':pos[n]=pos[PAD[n]]+D[PAD[n]]@(B[n]-B[PAD[n]])
        pie={S:P['foot_'+q]*e+[0,SUELO+tob-sb['foot_l'][1]*e,0] for S,q in(('Left','l'),('Right','r'))};O.append(dict(D=D,pos=pos,pie=pie,man={S:P['hand_'+q]*e+[0,SUELO+tob-sb['foot_l'][1]*e,0] for S,q in(('Left','l'),('Right','r'))}))
    for o in O:o['pie0']={S:o['pie'][S].copy() for S in o['pie']}
    return O,dur,e
def miembro(o,a,b,c,T,pl,mx=.999):
    """dos huesos: lleva c a T con la articulación hacia pl; conserva el giro de cada hueso sobre sí mismo"""
    D,pos=o['D'],o['pos'];H=pos[a];l1,l2=np.linalg.norm(B[b]-B[a]),np.linalg.norm(B[c]-B[b]);d=T-H;Lr=np.linalg.norm(d);Lg=min(Lr,(l1+l2)*mx);u=d/Lr;p=U(pl-u*(pl@u));x=(l1*l1-l2*l2+Lg*Lg)/(2*Lg);K=H+u*x+p*np.sqrt(max(0,l1*l1-x*x));T2=H+u*Lg
    for n,h,y in((a,b,K-H),(b,c,T2-K)):
        y0=D[n]@(B[h]-B[n]);q=Ro.align_vectors([U(y)],[U(y0)])[0] if 0 else giro(y0,y);D[n]=q@D[n]
    pos[b]=K;pos[c]=T2;return Lr-(l1+l2)*mx
def giro(a,b):
    a,b=U(a),U(b);v=np.cross(a,b);c=a@b;return np.eye(3)+(lambda K:K+K@K/(1+c))(np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]))
def cola(o,n):
    for h in MAPA:
        if PAD[h]==n:o['pos'][h]=o['pos'][n]+o['D'][n]@(B[h]-B[n]);cola(o,h)
def piernas(o):
    f=0
    for S in('Left','Right'):
        k=(o['D'][S+'UpLeg']@BR[S+'UpLeg'].as_matrix())  # hacia dónde mira la rodilla
        z=o['D'][S+'UpLeg']@np.array([0,0,1.]);f=max(f,miembro(o,S+'UpLeg',S+'Leg',S+'Foot',o['pie'][S],z));cola(o,S+'Foot')
    return f
def antebrazo(o):
    """la torsión que traiga el antebrazo pasa a la mano: así la reparten los huesos auxiliares"""
    for S in('Left','Right'):
        a,b=S+'Arm',S+'ForeArm';ax=B[S+'Hand']-B[b];o['D'][b]=giro(o['D'][a]@ax,o['D'][b]@ax)@o['D'][a]
def locales(o):
    q={n:Ro.from_matrix(o['D'][n])*BR[n] for n in MAPA};r={};
    for n in MAPA:r[n]=(q[PAD[n]].inv()*q[n] if PAD[n] in q else q[n]).as_quat()
    return r,(o['pos']['Hips']+[0,.9516,0])*100
def guarda(nom,O,dur,extra={}):
    X=[locales(o) for o in O];n=len(X);T={h:np.array([x[0][h] for x in X]) for h in MAPA}
    for h in T:
        for i in range(1,n):
            if T[h][i]@T[h][i-1]<0:T[h][i]*=-1
    if extra.get('bucle'):   # el final se acerca al principio en el último cuarto, para que el ciclo no dé un salto
        w=np.clip((np.arange(n)/(n-1)-.75)/.25,0,1);w=w*w*(3-2*w)
        for h in T:
            q=Ro.from_quat(T[h]);e=(q[-1].inv()*q[0]).as_rotvec();T[h]=(q*Ro.from_rotvec(e*w[:,None])).as_quat()
            for i in range(1,n):
                if T[h][i]@T[h][i-1]<0:T[h][i]*=-1
        P0=np.array([x[1] for x in X]);dP=P0[0]-P0[-1];X=[(x[0],x[1]+dP*w[i]) for i,x in enumerate(X)]
        if 'obj' in extra:
            ob=extra['obj'];d=np.array(ob[0]['p'])-ob[-1]['p'];dg=ob[0]['g']-ob[-1]['g']
            for i,o in enumerate(ob):o['p']=(np.array(o['p'])+d*w[i]).tolist();o['g']+=dg*w[i]
    json.dump(dict(name=nom,dur=dur,t=[round(dur*i/(n-1),5) for i in range(n)],q={h:np.round(v,5).ravel().tolist() for h,v in T.items()},p=np.round([x[1] for x in X],4).ravel().tolist(),**extra),open(f'pr/clip_{nom}.json','w'))
