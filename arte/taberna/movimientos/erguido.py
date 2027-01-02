"""Los dos movimientos de bebido, más erguidos: la captura va en cuclillas y, parado, se quedaba con las rodillas dobladas. Sube la cadera sin mover los pies."""
from rodillas import *
from scipy.ndimage import gaussian_filter1d as gf, minimum_filter1d as mf
from hazbar import vel
import json,sys
M='../../../rec/movimientos.json'
def sube(O,obj,mx=.985):
    """obj: a qué altura media queda la cadera sobre la de pie (0 = de pie del todo)"""
    l=np.linalg.norm(B['LeftLeg']-B['LeftUpLeg'])+np.linalg.norm(B['LeftFoot']-B['LeftLeg']);y=np.array([o['pos']['Hips'][1] for o in O]);d=np.zeros(len(O))
    for i,o in enumerate(O):
        t=[]
        for S in('Left','Right'):
            v=o['pos'][S+'UpLeg']-o['pos'][S+'Foot'];h=np.hypot(v[0],v[2]);t.append(np.sqrt(max(0,(l*mx)**2-h*h))-v[1])
        d[i]=min(max(0,min(t)),9)
    n=len(d);lim_=mf(np.tile(d,3),7)[n:2*n];q=np.minimum(lim_,max(0,B['Hips'][1]+obj-y.mean()));q=gf(np.tile(q,3),4.)[n:2*n];q=np.minimum(q,d)
    for i,o in enumerate(O):
        pie={S:o['pos'][S+'Foot'].copy() for S in('Left','Right')}
        for h in o['pos']:o['pos'][h]=o['pos'][h]+[0,q[i],0]
        o['pie']=pie;piernas(o)
    return q
def mece(O,mas=.030):
    """los pies, quietos; la cadera dibuja un ocho pequeño, para que al pararse no parezca congelado de cintura para abajo"""
    n=len(O)-1;c=np.mean([o['pos'][S+'Foot'] for o in O for S in('Left','Right')],axis=0);h=np.mean([o['pos']['Hips'] for o in O],axis=0);k=np.array([.85,1,.15])   # y los pies, menos abiertos: con uno tan atrás no hay forma de enderezar la otra rodilla
    for i,o in enumerate(O):
        a=2*np.pi*i/n;d=np.array([mas*np.sin(a+.6),0,mas*.7*np.sin(2*a)]);pie={S:c*(1-k)+o['pos'][S+'Foot']*k for S in('Left','Right')}
        for q in o['pos']:o['pos'][q]=o['pos'][q]+d+[c[0]-h[0],0,(c[2]-h[2])*.6]
        o['pie']=pie;piernas(o)
def rod(O):
    r=[]
    for o in O:
        for S in('Left','Right'):a=U(o['pos'][S+'Leg']-o['pos'][S+'UpLeg']);b=U(o['pos'][S+'Foot']-o['pos'][S+'Leg']);r.append(np.degrees(np.arccos(np.clip(a@b,-1,1))))
    return np.round([min(r),np.mean(r),max(r)])
if __name__=='__main__':
    for f,nom,obj in(('drunk-walk','andar_ebrio',-.035),('dizzy','quieto_ebrio',0.)):
        O,dur,e=pasa(f'm2m/{f}.glb',fps=30);[piernas(o) for o in O];arregla(O,bucle=True);print(nom,'rodilla antes',rod(O));k=dict(bucle=1)
        if nom=='andar_ebrio':k['velocidad']=vel(O,dur)
        if nom=='quieto_ebrio':mece(O);dur*=1.35
        q=sube(O,obj,.985 if nom=='andar_ebrio' else .992);print('  sube',q.min().round(3),q.max().round(3),'rodilla',rod(O));[antebrazo(o) for o in O];guarda(nom,O,dur,k)
