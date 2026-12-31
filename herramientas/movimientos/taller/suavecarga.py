# suavidad: coger el bulto parado, andar con él, parar y soltarlo; aceleraciones de codo, mano y bulto a 60 por segundo
import sys;sys.path.insert(0,'.')
from car import *
import numpy as np
with sync_playwright() as p:
    c=C(p,200,200)
    for q in(0,2,3):
        for k in(0,2):
            c.viste(q);c.g.evaluate("lleva(null,30)");c.pasa(20);L=[]
            for f in range(260):
                if f==20:c.g.evaluate("k=>{lleva(k,30);0}",k)
                if f==80:c.g.evaluate("K.tec.add('KeyW');0")
                if f==200:c.g.evaluate("K.tec.clear();0")
                c.pasa(1,1/60);L.append(c.g.evaluate("""()=>{const T=K.yoV.huesos,g=K.yoV.grupo,w=n=>g.worldToLocal(T[n].getWorldPosition(T.Hips.position.clone())),O=K.yoV.oficio,a=(x,y,z)=>{const u=w(x).sub(w(y)),v=w(z).sub(w(y));return u.angleTo(v)*57.3};return[...['RightForeArm','RightHand','LeftForeArm','LeftHand'].map(n=>w(n).toArray()),(K.yoV.bulto?.visible?K.yoV.bulto.position:T.Hips.position.clone().multiplyScalar(0)).toArray(),[a('LeftArm','LeftForeArm','LeftHand'),a('RightArm','RightForeArm','RightHand'),0]]}"""))
            c.g.evaluate("K.tec.clear();0");A=np.array(L);ac=np.linalg.norm(np.diff(A[:,:5],2,axis=0),axis=2)*3600
            for nom,(i,j) in dict(coger=(17,75),arrancar=(78,110),andar=(115,196),parar=(198,250)).items():print(q,k,nom,'acel codo d, mano d, codo i, mano i, bulto',ac[i:j].max(0).round().tolist() if nom!='coger' else ac[i:j,:4].max(0).round().tolist(),'codo',A[i:j,5,:2].min().round(),A[i:j,5,:2].max().round(),flush=True)
    c.b.close()
