"""Hueco entre el que ayuda y el herido, cuadro a cuadro: cada brazo y cada pierna es un tubo con su grosor. Negativo: se atraviesan (cm)"""
import pickle;from rodillas import *
np.set_printoptions(linewidth=220)
QH_=Ro.from_euler('y',-90,degrees=True).as_matrix();HP_=np.array([.62,0,-.42]);ADEL=.70;FPS=30
RAD=dict(UpLeg=.078,Leg=.052,Foot=.04,Arm=.05,ForeArm=.036,Mano=.022,Torso=.12)
def seg(a,b,c,d,n=14):
    s=np.linspace(0,1,n)[:,None];P=a+(b-a)*s;Q=c+(d-c)*s;return np.linalg.norm(P[:,None]-Q[None],axis=2).min()
def tubos(o,S,f=lambda p:p):
    p=lambda n:f(o['pos'][n]);q=S[0].lower();return dict(UpLeg=(p(S+'UpLeg')*.7+p(S+'Leg')*.3,p(S+'Leg')),Leg=(p(S+'Leg'),p(S+'Foot')),Foot=(p(S+'Foot'),p(S+'ToeBase')),Arm=(p(S+'Arm')*.6+p(S+'ForeArm')*.4,p(S+'ForeArm')),ForeArm=(p(S+'ForeArm'),p(S+'Hand')),Mano=(p(S+'Hand'),p('medio2_'+q)))
def choca(o,v):
    f=lambda p:HP_+QH_@p;r={}
    for S in('Left','Right'):
        A=tubos(o,S,f)
        for S2 in('Left','Right'):
            V=tubos(v,S2);V['Torso']=(v['pos']['Hips'],v['pos']['Spine'])
            for a in A:
                for b in V:
                    if a in('UpLeg','Leg','Foot') and b in('Arm','ForeArm','Mano') and 0:continue
                    r[S[0]+a+'-'+S2[0]+b]=100*(seg(*A[a],*V[b])-RAD[a]-RAD[b])
    return r
def informe(AYU,AL,TD,lim=-1.5):
    M={}
    for i,o in enumerate(AYU):
        x=i-ADEL*FPS;v=AL[min(int(round(x)),len(AL)-1)] if x>0 else TD[i%(len(TD)-1)]
        for k,d in choca(o,v).items():M.setdefault(k,[]).append(d)
    for k,d in sorted(M.items(),key=lambda z:min(z[1])):
        d=np.array(d);w=np.where(d<lim)[0]
        if len(w):
            g=np.split(w,np.where(np.diff(w)>1)[0]+1);print(k.ljust(16),'peor',d.min().round(1),'|',', '.join(f'{q[0]}-{q[-1]} ({d[q].min():.1f})' for q in g))
if __name__=='__main__':
    import sys
    C=pickle.load(open('/tmp/clips.pkl','rb'));informe(C['AYU'],C['AL'],C['TD']);print('--- por el otro lado');HP_[0]*=-1;QH_[:]=QH_.T;informe(C['AYE'],C['ALE'],C['TD'])
