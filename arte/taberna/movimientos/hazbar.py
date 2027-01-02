"""Base de los movimientos de la taberna: sentarse en un banco, estar sentado, hablar, levantarse, andar borracho y tambalearse (Mesh2Motion, CC0)."""
from rodillas import *
from scipy.ndimage import gaussian_filter1d as gf
def vel(O,dur):
    n=len(O);dt=dur/(n-1);V=[]
    for S in('Left','Right'):
        P=np.array([o['pos'][S+'ToeBase'] for o in O]);v=np.gradient(P,dt,axis=0);k=P[:,1]<P[:,1].min()+.018;V+=list(-v[k][:,2])
    return float(np.median(V))
if __name__=='__main__':
  for f,nom,b in(('sitting-enter','sentarse_banco',0),('sitting-idle','sentado_banco',1),('sitting-talking','hablar_banco',1),('sitting-exit','levantarse_banco',0),('drunk-walk','andar_ebrio',1),('dizzy','quieto_ebrio',1),('cheer-one-arms','alza_brazo',0),('consume','traga',0)):
      O,dur,e=pasa(f'm2m/{f}.glb',fps=30);[piernas(o) for o in O]
      if 'ebrio' in nom:arregla(O,bucle=True)
      k=dict(bucle=1) if b else {}
      if nom=='andar_ebrio':k['velocidad']=vel(O,dur)
      [antebrazo(o) for o in O];h=np.array([o['pos']['Hips'] for o in O]);print(nom,round(dur,2),'cadera',(h[0]-[0,SUELO,0]).round(3),(h[-1]-[0,SUELO,0]).round(3),'lado',h[:,0].min().round(3),h[:,0].max().round(3),k);guarda(nom,O,dur,k)
