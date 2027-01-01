from pasa import *
LEVANTA=dict(nadar=[('neck',14),('Head',42)],bracear2=[('neck',4),('Head',16)],flotar=[('Head',4)])
for nom,f in(('nadar','swim-fwd'),('bracear2','swim-2'),('flotar','swim-idle')):
    O,dur,e=pasa(f'm2m/{f}.glb')
    fa=max(piernas(o) for o in O)
    for o in O:
        antebrazo(o)
        for h,g in LEVANTA[nom]:o['D'][h]=Ro.from_euler('x',-g,degrees=True).as_matrix()@o['D'][h]   # la cara, fuera del agua
    guarda(nom,O,dur,dict(bucle=1));P=np.array([o['pos']['Hips'] for o in O]);H=np.array([o['pos']['Head'] for o in O]);T=np.array([o['pos']['LeftFoot'] for o in O])
    print(nom,round(dur,2),len(O),'no llega',round(float(fa),3),'cadera',P.min(0).round(2),P.max(0).round(2),'cabeza',H.min(0).round(2),H.max(0).round(2),'pie',T.min(0).round(2),T.max(0).round(2),e)
