# La fragata: todas sus faenas, sus pisos y sus escalas, con la cámara del juego. python3 pruebas/fragata.py prefijo ancho alto calidad [toma…]
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
import barco
from playwright.sync_api import sync_playwright
pre=sys.argv[1];W,H,cal=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];q=sys.argv[5:];mo=W<H
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+cal+('&tactil' if mo else ''),mo);e=g.evaluate;e(JS);e(barco.MAS);e("document.querySelectorAll('.ui,#marca').forEach(e=>e.style.visibility='');0");t=[500.]
    def pasa(s,dt=.1):
        k=max(1,round(s/dt))
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],i<k-2])
    e("K.abordo(MUN,YO(),'fragata','amarrado',-1);0")
    for i in range(400):
        pasa(.2)
        if e("!!K.PROPIOS.fragata&&K.F.tipo==='fragata'"):break
        g.wait_for_timeout(300)
    pasa(2)
    def foto(x,s=1.5,js=None):
        if js:e(js+';0')
        pasa(s);g.wait_for_timeout(120);g.screenshot(path=f'{pre}_{x}.jpg',quality=88,type='jpeg');print(x,e("[K.E.tri,K.faena?.tipo,K.pos.nivel,+K.pos.x.toFixed(2),+K.pos.z.toFixed(2),[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|'),document.querySelector('#meta')?.textContent]"),g.errores[:2],flush=True)
    N='NV().id'
    T=[('muelle',"FASE('amarrado');VE('p0',.3,24,.42,.12,11)",2),('pasarela',"VE('p0',1.2,NV().A.pas-5,.45,.25,7)",1.5),
     ('portalon',"FASE('amarrado');PUE('DENTRO','cubierta',.6,.35,7)",1.5),
     ('suelta_popa',"FASE('amarrado');PUE('POPA');FAE('suelta','popa')",2.5),('suelta_proa',"FASE('amarrado');PUE('PROA');FAE('suelta','proa')",2.5),
     ('esc_combes',f"FASE('mar',{{m:1}});VE({N},0,5.7,.3,.5,5,'escala')",1.2),('esc_popa',f"VE({N},0,-8.5,3.3,.5,5,'escala')",1.2),('esc_honda',f"VE({N},0,-5.8,.3,.5,5,'escala')",1.2),
     ('subida',f"VE({N},1.52,-3.7,2.7,.4,6)",1.2),('subida_proa',f"VE({N},-1.52,7.7,.4,.4,6)",1.2),
     ('bodega',f"FASE('amarrado',{{t:0}});PUE('BODEGA','sollado',1.2,.6,4)",1.5),('trinca',"FASE('amarrado',{t:0});PUE('BODEGA','sollado',1.3,.6,3);FAE('trinca')",2.5),
     ('bomba',"FASE('mar',{m:1});NV().agua=.5;PUE('BOMBA','sollado',0,.6,3);FAE('bomba')",2.2),
     ('halar',"FASE('mar',{m:0,v:2});PUE('DRIZA');FAE('halar')",1.0),('halar2',"K.tira(1)",1.2),('medio',"NV().ap.mayor=.5;NV().ap.foques=.5",1.5),('nudo',"FASE('mar',{m:1});NV().ap.vueltas=1;MUN.cambio(NV());PUE('DRIZA');setTimeout(()=>0,0)",.4),('nudo2',"FAE('nudo')",2.5),
     ('cana',"FASE('mar',{m:1,v:6});PUE('TIMON');K.envia({tipo:'timon',v:'coge'})",3),
     ('leva',"FASE('mar',{m:0,v:.3});NV().anc.estado='fondo';NV().anc.cabo=20;NV().anc.prof=8;NV().anc.x=NV().b.x+20;NV().anc.z=NV().b.z+5;PUE('MOLINETE');FAE('leva')",2.5),
     ('lanza',"NV().anc.estado='arriba';NV().anc.cabo=0;FASE('arrima');PUE('PROA');FAE('lanza')",3.5),
     ('respiro',"FASE('mar',{m:1,v:7});PUE('RESPIRO','cubierta',2.4,.2,14)",3),('alcazar',f"VE({N},-1.4,-13.6,.35,.3,8)",1.2),('proa',f"VE({N},0.9,12.2,.2,.3,8)",1.2),
     ('camara',f"VE({N},.9,-12.7,2.9,.8,5,'bateria')",1.2),('popa_bat',f"VE({N},-.9,-6.6,.25,.8,6,'bateria')",1.2),('fogon',f"VE({N},-.75,9.9,.55,.8,5,'bateria')",1.2),
     ('rancho',f"VE({N},-1.1,-.0,.2,.8,6,'entrepuente')",1.2),('cirujano',f"VE({N},1.15,10.0,2.2,.85,5,'entrepuente')",1.2),('carpinteria',f"VE({N},-1.95,-5.2,-1.2,.85,5,'entrepuente')",1.2),('armas',f"VE({N},1.8,-9.2,1.0,.85,4,'entrepuente')",1.2),('camarote',f"VE({N},-1.75,-8.2,-2.0,.85,4,'entrepuente')",1.2),('velas',f"VE({N},-.95,12.34,.3,.85,4,'entrepuente')",1.2),
     ('polvora',f"VE({N},0,-8.0,3.0,.85,4,'sollado')",1.2),('despensa',f"VE({N},.9,-4.3,2.8,.8,5,'sollado')",1.2)]
    for n,js,s in T:
        if q and n not in q:continue
        if 'FASE' in js or n in('bodega',):e("K.envia({tipo:'faena',f:null});0")
        foto(n,s,js)
    b.close()
