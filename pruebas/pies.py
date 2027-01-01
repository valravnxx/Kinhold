# Los pies pisan y los movimientos no dan tirones. Con «Fregar el barco.html» hecho (node herramientas/construir.mjs friega): python3 pruebas/pies.py
# Mide lo que corre por el suelo el pie que pisa, andando, parándose, girando y corriendo, y el cambio de giro de un cuadro a otro al pasar de un movimiento a otro. Sale con 1 si algo se pasa.
import sys,os;sys.path.insert(0,'pruebas');os.environ.setdefault('PAGINA','file://'+os.path.abspath('Fregar el barco.html').replace(' ','%20'))
from foto import abre;from carga import JS
from playwright.sync_api import sync_playwright
import numpy as np
from scipy.spatial.transform import Rotation as Ro
M="""window.MIDE=()=>{const v=K.yoV,o=v.huesos,g=v.grupo.parent,V=o.Hips.position.constructor;g.updateMatrixWorld(true);const P=n=>{const q=o[n].getWorldPosition(new V());g.worldToLocal(q);return [q.x,q.y,q.z]},r={p:{},q:{},y:K.pos.y};for(const n of ['LeftToeBase','RightToeBase'])r.p[n]=P(n);for(const n in o)if(o[n].isBone&&!/[123]_[lr]$|fin|_med|giro|ojo|parp|vuelo/i.test(n))r.q[n]=o[n].quaternion.toArray();return r};0"""
mal=[]
def vale(n,x,tope,u):
    print(f"{'bien' if x<=tope else 'MAL '} {n}: {x:.0f} {u} (tope {tope})")
    if x>tope:mal.append(n)
with sync_playwright() as p:
    b,g=abre(p,700,500,'entra&flota&calidad=baja',False);e=g.evaluate;t=[500.];e(JS);e(M)
    def pasa(s,dt):
        L=[]
        for i in range(max(1,round(s/dt))):
            t[0]+=dt;e('([d,t])=>{window.MUDO=1;K.cuadro(d,t);window.MUDO=0;return 0}',[dt,t[0]]);L.append(e('MIDE()') if e('!!K.act&&!!K.yoV') else None)
        return L
    for i in range(200):
        pasa(.1,.1)
        if e("!!K.act&&K.pos.marco==='barco'"):break
        g.wait_for_timeout(200)
    def tecla(c,s):e("([c,s])=>{dispatchEvent(new KeyboardEvent(s?'keydown':'keyup',{code:c,key:c,bubbles:true}));return 0}",[c,s])
    def corre(L,dt):
        s=[]
        for S in('Left','Right'):
            for a,c in zip(L,L[1:]):
                A,C=(np.array(q['p'][S+'ToeBase']) for q in(a,c))
                if max(A[1]-a['y'],C[1]-c['y'])-.022<.03:s.append(np.hypot(*(C-A)[[0,2]])/dt*100)
        return np.mean(s) if s else 0
    def tiron(L):
        m=0
        for k in L[0]['q']:
            r=Ro.from_quat([q['q'][k] for q in L]);w=np.degrees((r[:-1].inv()*r[1:]).as_rotvec());m=max(m,np.linalg.norm(np.diff(w,axis=0),axis=1).max())
        return m
    for dt in(1/60,1/30):
        e("VE(K.act.id,.9,1.5,3.14,.3,4,'cubierta',0);0");pasa(1,1/30)
        for n,ks,s in(('andar',['KeyW'],1.6),('pararse',[],.9),('media vuelta',['KeyS'],1.6),('pararse otra vez',[],.9),('correr',['KeyW','ShiftLeft'],.9),('pararse corriendo',[],.9)):
            for k in ks:tecla(k,1)
            L=pasa(s,dt)
            for k in ks:tecla(k,0)
            vale(f'{n}, a {round(1/dt)} por segundo',corre(L,dt),16,'cm/s')
    pasa(1,1/30)
    for a,c in(('hurra','hablar'),('sentado',None),('recoger',None),('rascarse','hurra'),('arrodillado',None)):
        L=[]
        for n,s in((a,.7),(c,.7)):e("n=>{K.postura=n;return 0}",n);L+=pasa(s,1/30)
        vale(f'de {a} a {c or "quieto"}',tiron(L),27,'grados')
    b.close()
sys.exit(1 if mal else 0)
