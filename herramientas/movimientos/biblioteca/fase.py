"""Deja un ciclo empezando con el mismo pie que la carrera de siempre y le apunta su velocidad. python3 fase.py"""
from pasa import *
import mide2
def delante(c):F=mide2.fk(c);return int(np.argmax([p['LeftFoot'][2]-p['RightFoot'][2] for _,p in F[:-1]]))/(len(F)-1),F
f0,_=delante(json.load(open('pr/clip_t_viejo.json')))
for sal,de in(('andar','walk'),('cargado_andar','llevar_saco')):
    c=json.load(open(f'pr/clip_{de}.json'));f,F=delante(c);n=len(F)-1;d=int(round((f-f0)*n))%n;gira=lambda v,k:(lambda a:np.vstack([a[d:n],a[:d+1]]))(np.array(v).reshape(-1,k)).ravel().tolist()
    V=[]
    for S in('Left','Right'):
        q=np.array([p[S+'ToeBase'] for _,p in F]);v=np.gradient(q,c['dur']/n,axis=0);V+=list(v[q[:,1]<q[:,1].min()+.012,2])
    o=dict(name=sal,dur=c['dur'],t=c['t'],q={h:gira(v,4) for h,v in c['q'].items()},p=gira(c['p'],3),bucle=1,velocidad=round(-float(np.median(V)),3))
    json.dump(o,open(f'pr/clip_{sal}.json','w'));print(sal,o['velocidad'],'fase',round(f,2),'->',round(f0,2))
