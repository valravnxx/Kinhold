# Se juega la subida como un jugador, con las teclas y la rueda (o el pulgar y dos dedos): de la cubierta a la cofa, un paseo, la vista lejos y abajo.
# python3 pruebas/juega_cofa.py prefijo ancho alto calidad [barcos…]
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
pre=sys.argv[1];W,H,cal=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];mal=0
with sync_playwright() as p:
    mv=W<H;b,g=abre(p,W,H,'entra&calidad='+cal,movil=mv);e=g.evaluate;e("window.HORA=undefined;window.MARCHA=1;window.T=500;window.av=(n,d=.05)=>{window.MUDO=1;for(let i=0;i<n;i++){window.T+=d;K.cuadro(d,window.T)}window.MUDO=0};0")
    cd=g.context.new_cdp_session(g)
    for s in sys.argv[5:] or['cuter','balandra','urca','bergantin']:
        for lado in(-1,1):
            f=lambda n:(e("av(1)"),e("K.cuadro(.0001,window.T)"),g.screenshot(path=f'{pre}_{s}_{"e" if lado<0 else "b"}{n}.jpg',quality=86,type='jpeg',timeout=120000))
            def ok(c,t):
                global mal
                if not c:mal+=1
                print(('  bien ' if c else '  MAL  ')+s+' '+('estribor' if lado<0 else 'babor')+': '+t,flush=True)
            e("window.CAM=null;K.tec.clear();0");e("([b,l])=>{const M=K.red.mundo,j=[...M.gente.values()].find(j=>j.id===K.co.yo);K.abordo(M,j,b,'mar',l);M.a(j,{tipo:'sitio',marco:j.marco,x:j.x,z:j.z,nivel:j.nivel});av(4)}",[s,lado]);g.wait_for_function("b=>!!K.PROPIOS[b]",arg=s,timeout=180000);e("av(30)")
            ac=lambda:e("K.acciones().map(q=>q.t)");ok('Subir a la cofa' in ac(),'al pie sale «Subir a la cofa»');f(0)
            est=lambda:e("(()=>{const j=[...K.red.mundo.gente.values()].find(j=>j.id===K.co.yo);return [K.pos.nivel,K.pos.h||0,j.nivel,j.alto?.y||0,K.C.d]})()")
            e("K.acciones().find(q=>q.t==='Subir a la cofa').f()");e("av(30)");f(1);e("av(40)");f(2)
            if mv:g.touchscreen.tap(5,5) if False else None;e("K.tec.add('KeyW')")
            else:g.keyboard.down('w')
            t=0;h0=-1;salto=0
            for i in range(60):
                e("av(10)");t+=.5;q=est();salto=max(salto,h0-q[1] if q[0]=='jarcia' else 0);h0=q[1]
                if i==8:f(3)
                if q[0]=='cofa':break
            ok(q[0]=='cofa',f'llega arriba en {t:.0f} s');ok(salto<.02,f'sin que el servidor le haga bajar ({salto:.2f})')
            e("K.tec.clear()");g.keyboard.up('w') if not mv else None
            e("av(20)");q=est();ok(q[2]=='cofa','el servidor también lo tiene arriba: '+q[2]);f(4)
            for k in('KeyS','KeyA','KeyW','KeyD','KeyS'):
                e("k=>{K.tec.add(k);av(22);K.tec.clear();av(3)}",k)
            q=est();ok(q[0]=='cofa'and q[2]=='cofa','se anda por la cofa sin caerse');f(5)
            if mv:
                for n in range(6):
                    cd.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':90,'y':430,'id':1},{'x':300,'y':430,'id':2}]})
                    for z in range(8):cd.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':90+z*12,'y':430,'id':1},{'x':300-z*12,'y':430,'id':2}]})
                    cd.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
            else:
                g.mouse.move(W*.55,H*.45)
                for n in range(30):g.mouse.wheel(0,240)
                g.wait_for_timeout(200)
            e("av(60)");q=est();ok(abs(q[4]-60)<1.5,f'la vista se aleja a {q[4]:.0f} m');f(6)
            ok('Bajar de la cofa' in ac(),'sale «Bajar de la cofa»');e("K.acciones().find(q=>q.t==='Bajar de la cofa').f()")
            for i in range(16):
                e("av(10)")
                if est()[0]=='jarcia':break
            e("av(30)");q=est();ok(q[0]=='jarcia',f'pasa la boca de lobo hacia abajo ({q[0]} {q[1]:.1f})')
            e("K.tec.add('KeyS')");e("K.C.d=6")
            for i in range(60):
                e("av(10)");q=est()
                if i==8:f(7)
                if q[0]=='cubierta':break
            e("K.tec.clear();av(20)");q=est();ok(q[0]=='cubierta'and q[2]=='cubierta','vuelve a la cubierta');ok(q[4]<=30.5,'y la vista vuelve a lo normal');f(8)
    print('errores',g.errores[:4],'mal',mal);b.close();sys.exit(1 if mal or g.errores else 0)
