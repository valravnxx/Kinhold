# El bote de la fragata, jugado de principio a fin con las teclas o el palo: arriar, bajar, remar, muelle, provisiones, vuelta, izar y descargar; y hundirse.
# python3 pruebas/bote.py prefijo ancho alto calidad [fase de parada]
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from playwright.sync_api import sync_playwright
pre=sys.argv[1];W,H,cal=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];mo=W<H;solo=sys.argv[5:];mal=0
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+cal+('&tactil' if mo else ''),mo);e=g.evaluate;e(JS);e("MUN.m_paso=Object.getPrototypeOf(MUN).m_paso;delete MUN.m_paso;document.querySelectorAll('.ui,#marca').forEach(e=>e.style.visibility='');0");t=[500.]
    def pasa(s,dt=.05,pinta=1):
        k=max(1,round(s/dt))
        t0=t[0];t[0]+=k*dt;e('([d,t,k,p])=>{for(let i=1;i<=k;i++){window.MUDO=i<k||!p;K.cuadro(d,t+i*d)}window.MUDO=0;return 0}',[dt,t0,k,pinta])
    def foto(x,s=0):
        if s:pasa(s)
        e('t=>{K.cuadro(.0001,t);0}',t[0]);g.screenshot(path=f'{pre}_{x}.jpg',quality=88,type='jpeg');print(x,e("(()=>{const o=K.act?.bote;return [K.pos.marco,+K.pos.x.toFixed(2),+K.pos.z.toFixed(2),o?.est,o&&o.k.map(v=>+v.toFixed(2)),o&&+o.v.toFixed(2),[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|'),document.querySelector('#meta')?.textContent,document.querySelector('#fdice')?.textContent.slice(0,60),K.E.tri]})()"),g.errores[:2],flush=True)
    def ok(c,q):
        global mal
        mal+=not c;print('  bien' if c else '  MAL ',q,flush=True)
    ac=lambda:e("K.acciones().map(q=>q.t)")
    def haz(x):
        for i in range(12):
            if e("x=>{const a=K.acciones().find(q=>q.t.startsWith(x));if(a)a.f();return !!a}",x):return True
            pasa(.3)
        ok(False,'no sale «'+x+'»: '+str(ac()));return False
    est=lambda:e("K.act?.bote?.est")
    pon=lambda x,z,a=0,m='NV().id',n='cubierta',c=.4,d=6:e(f"VE({m},{x},{z},{a},{c},{d},'{n}')")
    e("K.abordo(MUN,YO(),'fragata','fondeado',1);{const j=YO();MUN.a(j,{tipo:'sitio',marco:j.marco,x:j.x,z:j.z,nivel:j.nivel})};0")
    for i in range(500):
        pasa(.2,.1,0)
        if e("!!K.PROPIOS.fragata&&K.F.tipo==='fragata'&&K.botes.listo"):break
        g.wait_for_timeout(300)
    pasa(3);pon(.3,-8.1,1.45,c=.35,d=8);foto('01_colgado',1.5)
    e("K.C.a=K.C.da=-1.3;K.C.b=K.C.db=.12;K.C.d=16");foto('02_colgado_fuera',1.5)
    pon(3.0,-6.95,1.3);pasa(1);ok('Arriar el bote' in ac(),str(ac()));haz('Arriar');pasa(.6);e("0");tecla=lambda k,si:g.keyboard.down(k) if si else g.keyboard.up(k)
    tecla('s',1);foto('03_arriando',2.4);foto('04_arriando2',2.6);pasa(6);tecla('s',0);ok(est() in('va','costado'),'al agua: '+str(est()));foto('05_va',.2);pasa(4);ok(est()=='costado',est())
    pon(3.47,-.2,1.3,c=.5,d=6);foto('06_portalon',1);haz('Bajar al bote')
    for i in range(7):foto(f'07_baja{i}',.55)
    pasa(1.2);ok(e("K.pos.marco")=='bote','sentado');foto('08_sentado',1);
    e("K.C.a=K.C.da=2.6;K.C.b=K.C.db=.25;K.C.d=4.5");foto('08b_sentado',.6);e("K.C.a=K.C.da=.12;K.C.b=K.C.db=.3")
    mv=(lambda k,si:tecla(k,si))
    mv('w',1);pasa(3);ok(est()=='suelto','suelta y rema')
    for i in range(6):foto(f'09_rema{i}',.36)
    e("K.C.a=K.C.da=1.7;K.C.b=K.C.db=.16;K.C.d=4.6");
    for i in range(6):foto(f'10_lado{i}',.36)
    e("K.C.a=K.C.da=3.0;K.C.b=K.C.db=.3;K.C.d=4.2");foto('11_frente',.5);foto('11_frente2',.9);mv('w',0);mv('d',1);e("K.C.a=K.C.da=.12;K.C.b=K.C.db=.35;K.C.d=7");foto('12_gira',2);mv('d',0)
    haz('Roque, al muelle');pasa(4);foto('13_roque',2)
    for i in range(170):
        pasa(1,.1,0)
        if est()=='muelle':break
    ok(est()=='muelle','Roque llega');foto('14_muelle',1);e("K.C.a=K.C.da=1.9;K.C.b=K.C.db=.3;K.C.d=7");foto('14b_muelle',.6);haz('Subir al muelle')
    for i in range(6):foto(f'15_sube{i}',.62)
    pasa(1.2);ok(e("K.pos.marco")=='puerto','en tierra');foto('16_tierra',1)
    for k in 'bbs':
        e(f"LLEVA('{k}')");pasa(.6)
        if k=='b':foto('17_carga')
        haz('Dejarlo');pasa(.5)
    foto('18_cargado',1);haz('Bajar al bote');pasa(5);foto('19_dentro',1);haz('Roque, a la fragata');pasa(3);foto('20_vuelta',6)
    for i in range(170):
        pasa(1,.1,0)
        if est()=='costado':break
    ok(est()=='costado','de vuelta');foto('21_costado',1);haz('Subir a la fragata');pasa(2);foto('22_sube',.1);pasa(3);ok(e("K.pos.marco")=='barco','a bordo');pon(3.0,-9.35,1.3);pasa(1);haz('Izar el bote');pasa(3.6)
    for i in range(16):
        e("K.tira(1)");pasa(.55)
        if i in(3,9):foto(f'23_iza{i}')
    pasa(3);e("K.tira(1)");pasa(2)
    for i in range(8):
        if est()=='colgado':break
        e("K.tira(1)");pasa(.6)
    ok(est()=='colgado','arriba: '+str(est()));pon(3.05,-8.15,1.3);foto('24_descarga',1);haz('Coger');pasa(1);ok(e("K.cargado")>0,'con el bulto en brazos');foto('25_bulto')
    print('errores',g.errores[:4],'mal',mal);b.close();sys.exit(1 if mal or g.errores else 0)
