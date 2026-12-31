# Andar y llevar la carga, vistos de cerca en el juego. python3 pruebas/anda_carga.py [movil] -> capt/ac_<p|m>_<toma>_<n>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from barco import MAS
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (900,900);n='m' if mo else 'p'
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);g.wait_for_function('K.pueblo.todo',timeout=300000);t=[500.];g.evaluate(JS);g.evaluate("document.querySelectorAll('.ui,#marca').forEach(e=>e.style.visibility='hidden');0")
    def pasa(s,dt=.05):
        for i in range(max(1,round(s/dt))):t[0]+=dt;g.evaluate('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],i<round(s/dt)-1])
    e=lambda x:g.evaluate(x)
    e(MAS);e("TOMA('carga')");e("NV().encargo.p='bcsf'+NV().encargo.p.slice(4);0")
    for k in (('','b') if mo else ('','b','c','s','f')):
        e(f"LLEVA({repr(k) if k else 'null'})")
        # de lado, andando de verdad: la tecla adelante
        e("VE('p0',-24,-9,2.4,.12,2.1,'cubierta',-.6)");pasa(1.2);g.screenshot(path=f'capt/ac_{n}_{k or "nada"}_0.jpg',quality=88,type='jpeg')
        e("K.C.a=K.C.da=1.2;K.C.d=3.6;K.C.b=K.C.db=.1;0")
        g.keyboard.down('d');pasa(.9)
        for i in range(1,5):pasa(.25);g.screenshot(path=f'capt/ac_{n}_{k or "nada"}_{i}.jpg',quality=88,type='jpeg')
        g.keyboard.up('d');pasa(.3)
    print(e("[K.pos.x,K.pos.z]"));b.close()
