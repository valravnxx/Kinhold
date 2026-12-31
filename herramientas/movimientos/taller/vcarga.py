import sys,shutil,time;sys.path.insert(0,'.')
from car import *
D='/tmp/vc';os.makedirs(D,exist_ok=True);n=0;SOLO=[int(x) for x in os.environ.get('SOLO','0,1,2,3,4').split(',')]
# quién, bulto, plano, segundos
T=[(0,0,((3.6,1.3,1.3),(0,.98,.12)),2.0),(0,2,((-2.6,1.4,2.7),(0,.98,.12)),2.0),(0,1,((1.3,1.4,3.6),(0,.98,.1)),2.0),(0,3,((3.4,1.3,1.8),(0,.98,.12)),2.0),(0,None,((3.7,1.25,1.0),(0,.98,.05)),2.5)]
with sync_playwright() as p:
    c=C(p,760,680,os.environ.get('CAL','media'));t0=time.time()
    c.g.evaluate("document.head.insertAdjacentHTML('beforeend','<style>#cobro{display:none!important}</style>');0")
    for e_,(q,k,v,s) in enumerate(T):
        if e_ not in SOLO:n+=int(s*60);continue
        c.viste(q);c.g.evaluate("k=>{K.tec.clear();lleva(k,"+("24" if 1 else "")+");0}",k);c.pasa(20);c.ve(*v,36);c.pasa(12,1/60)
        for i in range(int(s*60)):
            if i>=10:c.g.evaluate("K.tec.add('KeyW');0")
            c.pasa(1,1/60,0);c.g.screenshot(path=f'{D}/{n:04d}.jpg',type='jpeg',quality=93);n+=1
            if n%60==20:print('s/cuadro',(time.time()-t0)/20,flush=True)
    print(n,c.g.errores[:3]);c.b.close()
