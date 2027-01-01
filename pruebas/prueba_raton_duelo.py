# El duelo con ratón de verdad: el clic no puede dejar sin sitio ni al muñeco ni a la cámara (v49: la pantalla se ponía blanca al atacar en PC).
# Necesita la página construida, como las capturas: python3 pruebas/prueba_raton_duelo.py
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mal=[]
def di(t,ok):
    print(('bien  ' if ok else 'MAL   ')+t); ok or mal.append(t)
with sync_playwright() as p:
    for mo in (False,True):
        b,g=abre(p,390 if mo else 960,780 if mo else 540,'entra&calidad=baja'+('&tactil' if mo else ''),mo);e=g.evaluate;g.wait_for_function('K.pueblo.todo',timeout=300000);t=[500.];q='dedo' if mo else 'ratón'
        def pasa(k,d=.05):
            for _ in range(k):t[0]+=d;e('([t,d])=>{window.HORA=t;window.MUDO=true;K.cuadro(d,t);return 0}',[t[0],d])
        e("()=>{const j=K.red.yo;K.al({tipo:'sitio',marco:'p0',x:15.6,z:-2.4,nivel:'cubierta',y:1.68});j.x=15.6;j.z=-2.4;j.alto=null;return 0}")
        for _ in range(160):
            if e('K.esgrima.lista'):break
            g.wait_for_timeout(250);pasa(1)
        pasa(10);e("K.acciones().find(a=>/esgrima/.test(a.t)).f()");pasa(2);e("document.querySelectorAll('#eniv button')[0].click();document.querySelector('#eva').click()")
        for _ in range(600):
            if e("K.esgrima.est")=='juego':break
            pasa(1)
        pasa(30);sitio="()=>{const c=K.cam.position,i=K.esgrima.as.indexOf(K.co.yo),y=K.esgrima.P.p[i];return [c.x,c.y,c.z,y.x,y.z].every(Number.isFinite)}";hechos=set()
        if mo:
            g.mouse.move(90,600);g.mouse.down();g.mouse.move(90,540);pasa(6,1/60);di(q+': la palanca anda',e("K.esgrima.mando.frente")>.5);g.mouse.up();pasa(4,1/60);di(q+': al soltarla, quieto',e("K.esgrima.mando.frente")==0);di(q+': todos en su sitio',e(sitio))
        else:
            for boton,mant in (('left',2),)*6+(('left',26),('right',20)):
                g.mouse.move(620,300);g.mouse.down(button=boton)
                for _ in range(mant):pasa(1,1/60);hechos.add(e("K.esgrima.P.p[K.esgrima.as.indexOf(K.co.yo)].est"))
                g.mouse.up(button=boton)
                for _ in range(40):pasa(1,1/60);hechos.add(e("K.esgrima.P.p[K.esgrima.as.indexOf(K.co.yo)].est"))
            di(q+': todos en su sitio tras ocho clics',e(sitio));di(q+': el clic ataca y el derecho cubre '+str(sorted(hechos)),'rapido' in hechos and bool(hechos&{'guardia','para'}));di(q+': el clic no anda',e("K.esgrima.mando.frente")==0 and e("K.esgrima.mando.lado")==0)
        di(q+': sin errores',not g.errores);b.close()
sys.exit(1 if mal else 0)
