# Los Hornos con su barco amarrado y su gente descargando. python3 pruebas/barco_g.py [movil] -> capt/gb_<p|m>_<k>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p'
V=[(0,50,.9,.3,16),(0,60,2.6,.35,16)]
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&flota&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo)
    print(g.evaluate("""()=>{const M=K.red.mundo;let T=M.hora;window.MARCHA=1;const A=()=>M.flota.find(n=>n.fase==='amarrado'&&n.puerto===2&&n.encargo&&n.encargo.a===2&&n.encargo.entregados>=3);let i=0;for(;i<60000&&!A();i+=20){T+=1;K.red.avanza(T)}window.T9=T;return [i,T,A()?.id]}"""))
    g.evaluate("K.al({tipo:'sitio',marco:'p2',x:0,z:20,nivel:'cubierta',y:1.7});0")
    for i in range(4):g.evaluate('()=>{T9+=.05;K.red.avanza(T9);K.cuadro(.05,T9);return 0}')
    g.wait_for_function('K.pueblos[2].todo',timeout=300000)
    for k,(x,z,a,bb,d) in enumerate(V):
        g.evaluate("([x,z,a,b,d])=>{K.al({tipo:'sitio',marco:'p2',x:x,z,nivel:'cubierta',y:1.7});K.C.a=K.C.da=a;K.C.b=K.C.db=b;K.C.d=d;K.girado(a);return 0}",[x,z,a,bb,d])
        for i in range(14):g.evaluate('m=>{window.MUDO=m;T9+=.05;K.red.avanza(T9);K.cuadro(.05,T9);return 0}',i<13)
        g.screenshot(path=f'capt/gb_{n}_{k}.jpg',quality=88,type='jpeg')
    print(g.errores[:4]);b.close()
