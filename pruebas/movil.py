# en el móvil, solo y con los dedos: palanca, botones y campana. Y el visor cerrado de la app.
import sys;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b,g=abre(p,390,844,'calidad=baja&tactil',True);J=g.evaluate;J("HTMLCanvasElement.prototype.setPointerCapture=()=>{};window.MUDO=1;window.MARCHA=1;window.HH=400;window.anda=(s,dt=.05)=>{for(let i=0;i<s/dt;i++){HH+=dt;K.cuadro(dt,HH)}}");g.tap('#empieza');g.wait_for_timeout(300);J("anda(.5)")
    def palanca(x,z,t=.35):
        for i in range(300):
            q=J("[K.pos.x,K.pos.z]");import math;dx,dz=x-q[0],z-q[1]
            if math.hypot(dx,dz)<t:break
            J(f"K.C.a=K.C.da={math.atan2(dx,dz)}");g.dispatch_event('#lienzo','pointerdown' if i==0 else 'pointermove',dict(pointerId=7,clientX=90,clientY=600 if i==0 else 556,pointerType='touch',bubbles=True));J("anda(.15)")
        g.dispatch_event('#lienzo','pointerup',dict(pointerId=7,clientX=90,clientY=556,pointerType='touch',bubbles=True));J("anda(.3)")
    [palanca(*q) for q in((.1,-1),(-3.4,-8.4),(-4.3,-10))];g.locator('#manos button',has_text='Mirar el tablón').tap();g.locator('.hoja',has_text='Cuatro bultos').locator('.coge').tap();J("anda(75)");print(J("K.fase"));[palanca(*q) for q in((-6,-7),(-14,-10.2),(-28.4,-9.9),(-31.4,-9.8),(-32,-11.1))];g.locator('#manos button',has_text='Coger').tap();J("anda(.5)");J("K.C.a=K.C.da=2.6;K.C.d=3.2;anda(1)");J("window.MUDO=0;K.cuadro(.016,HH+=.016)");g.wait_for_timeout(300);g.screenshot(path='capt/barril.jpg',type='jpeg');print(J("[K.fase,K.cargado,document.querySelector('#meta').textContent]"),g.errores[:3]);b.close()
