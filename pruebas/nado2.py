# Dos en el agua: se hunde el bote, uno lo recoge con otro bote, tirarse de él, y el golpe de mar con temporal. python3 pruebas/nado2.py prefijo ancho alto calidad
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from playwright.sync_api import sync_playwright
pre=sys.argv[1];W,H,cal=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];mo=W<H;mal=0
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+cal+('&tactil' if mo else ''),mo);e=g.evaluate;e(JS);e("delete MUN.m_paso;document.querySelectorAll('#pbarco').forEach(e=>e.style.display='none');0");t=[500.]
    def pasa(s,dt=.05):
        k=max(1,round(s/dt));t0=t[0];t[0]+=k*dt;e('([d,t,k])=>{for(let i=1;i<=k;i++){window.MUDO=i<k;K.cuadro(d,t+i*d)}window.MUDO=0;return 0}',[dt,t0,k])
    def foto(x,s=0):
        if s:pasa(s)
        g.screenshot(path=f'{pre}_{x}.jpg',quality=88,type='jpeg');print(x,e("(()=>[K.pos.marco,K.act?.bote?.est,[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|'),document.querySelector('#meta')?.textContent,document.querySelector('#dice')?.textContent.slice(0,110),window.BER?.marco])()"),g.errores[:2],flush=True)
    def ok(c,q):
        global mal
        mal+=not c;print('  bien' if c else '  MAL ',q,flush=True)
    cam=lambda a,c,d:e(f"K.C.a=K.C.da={a};K.C.b=K.C.db={c};K.C.d={d};0")
    def haz(x):
        for i in range(12):
            if e("x=>{const a=K.acciones().find(q=>q.t.startsWith(x));if(a)a.f();return !!a}",x):return True
            pasa(.3)
        ok(False,'no sale «'+x+'»: '+str(e("K.acciones().map(q=>q.t)")));return False
    e("K.abordo(MUN,YO(),'fragata','fondeado',1);{const j=YO();MUN.a(j,{tipo:'sitio',marco:j.marco,x:j.x,z:j.z,nivel:j.nivel})};window.BER=MUN.entra({nombre:'Berta',clave:null,envia(){},aspecto:K.conCuerpo([5,3,1,2,1,1,2,1,1,0,0],1,1)});NV().cuadrilla.add(BER.id);BER.nave=NV().id;0")
    for i in range(500):
        pasa(.2,.1)
        if e("!!K.PROPIOS.fragata&&K.F.tipo==='fragata'&&K.botes.listo"):break
        g.wait_for_timeout(300)
    pasa(1)
    PON="const n=NV(),o=n.bo;o.cambia('suelto');const c=Math.cos(o.b.rumbo),s=Math.sin(o.b.rumbo);"
    # yo en el agua, Berta con el bote: viene y subo
    e("(()=>{"+PON+"o.b.x+=c*24+s*10;o.b.z+=-s*24+c*10;o.b.v=0;o.as[0]=BER.id;Object.assign(BER,{marco:o.marco,x:0,z:-.72,nivel:'cubierta',alto:null,toca:true});const j=YO();Object.assign(j,{marco:'agua',x:o.b.x+c*7,z:o.b.z-s*7,nivel:'cubierta',alto:null,fuerza:.45,credito:1,visto:MUN.hora,pasa:0,toca:true});MUN.a(j,{tipo:'sitio',marco:'agua',x:j.x,z:j.z,nivel:'cubierta'});MUN.a(j,{tipo:'fuerza',f:.45});return 0})()")
    pasa(.6);e("(()=>{const o=NV().bo.b;K.C.a=K.C.da=Math.atan2(o.x-K.pos.x,o.z-K.pos.z);K.C.d=7;K.C.b=K.C.db=.3;return 0})()");foto('01_bote',1)
    g.keyboard.down('w')
    for i in range(24):
        if e("K.acciones().some(q=>q.t==='Subir al bote')"):break
        e("(()=>{const o=NV().bo.b;K.C.a=K.C.da=Math.atan2(o.x-K.pos.x,o.z-K.pos.z);return 0})()");pasa(.4)
    g.keyboard.up('w');foto('02_llega',.2);haz('Subir al bote')
    for i in range(8):foto(f'03_sube{i}',.45)
    pasa(1.2);ok(e("K.pos.marco")=='bote','en el bote: '+e("K.pos.marco"));foto('04_sentado',.8);ok('Tirarse al agua' in e("K.acciones().map(q=>q.t)"),str(e("K.acciones().map(q=>q.t)")))
    # se hunde con los dos
    e("(()=>{const o=NV().bo;o.agua=.98;const o2=o.b,c=Math.cos(o2.rumbo),s=Math.sin(o2.rumbo);for(const [x,z] of [[0,1],[1,0],[0,-1],[-1,0],[.7,.7],[-.7,.7],[.7,-.7],[-.7,-.7]]){const X=NV().b.x+x*520,Z=NV().b.z+z*520;if(MUN.costaEn(X,Z)>70){o2.x=X;o2.z=Z;break}}return MUN.costaEn(o2.x,o2.z)})()");foto('05_hunde',3);foto('06_hunde',1.5);foto('07_agua',1.6);foto('08_agua',2);ok(e("K.pos.marco")=='agua' and e("BER.marco")=='agua','los dos nadando');cam(1.0,.3,7);foto('09_dos',1);cam(2.6,.25,6);foto('09b_dos',.6)
    e("MUN.mensaje(BER,{tipo:'nada',x:BER.x,z:BER.z,giro:1,q:1});MUN.mensaje(YO(),{tipo:'agua',v:'rinde'});0");pasa(.5);g.wait_for_timeout(1200);foto('10_despierta',.35);foto('11_despierta',1.4);print('  reales',e("K.co.reales"),flush=True)
    # el temporal: el golpe de mar
    e("BER.nave=null;MUN.va(BER);window.BER=null;K.abordo(MUN,YO(),'bergantin','mar',1);{const j=YO();MUN.a(j,{tipo:'sitio',marco:j.marco,x:j.x,z:j.z,nivel:j.nivel})};MUN.tiempo={de:'temporal',a:'temporal',t:-9999};MUN.todos({tipo:'mar',tiempo:MUN.tiempo});0")
    for i in range(400):
        pasa(.2,.1)
        if e("!!K.PROPIOS.bergantin&&K.F.tipo==='bergantin'"):break
        g.wait_for_timeout(300)
    e("VE(NV().id,-3.05,1.5,-1.3,.35,7);window.OLA0=MUN.golpeDeMar.bind(MUN);MUN.golpeDeMar=n=>{if(n.id===NV().id&&window.YA){n.ola={t:window.YA,s:-1};if(MUN.hora>window.YA)window.YA=0;}OLA0(n)};0")
    for k in range(6):
        e("VE(NV().id,-3.05,1.5,-1.3,.35,7);window.YA=MUN.hora+1.2;YO().inmune=0;0");pasa(.7);foto('12_aviso',.3);foto('13_golpe',.55);foto('14_golpe',.35)
        if e("YO().marco")=='agua':break
        pasa(5.5)
    ok(e("YO().marco")=='agua','barrido al agua');foto('15_cae',.6);foto('16_temporal',3);cam(.5,.3,7);foto('17_temporal',4)
    print('errores',g.errores[:4],'mal',mal);b.close()
