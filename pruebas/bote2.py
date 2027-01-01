# El bote entre dos, con carga, haciendo agua y hundiéndose. python3 pruebas/bote2.py prefijo ancho alto calidad
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from playwright.sync_api import sync_playwright
pre=sys.argv[1];W,H,cal=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];mo=W<H;q=sys.argv[5:]
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+cal+('&tactil' if mo else ''),mo);e=g.evaluate;e(JS);e("delete MUN.m_paso;document.querySelectorAll('.ui,#marca').forEach(e=>e.style.visibility='');0");t=[500.]
    def pasa(s,dt=.05,pinta=1):
        k=max(1,round(s/dt));t0=t[0];t[0]+=k*dt;e('([d,t,k,p])=>{for(let i=1;i<=k;i++){window.MUDO=i<k||!p;K.cuadro(d,t+i*d)}window.MUDO=0;return 0}',[dt,t0,k,pinta])
    def foto(x,s=0):
        if s:pasa(s)
        e('t=>{K.cuadro(.0001,t);0}',t[0]);g.screenshot(path=f'{pre}_{x}.jpg',quality=88,type='jpeg');print(x,e("(()=>{const o=K.act?.bote;return [K.pos.marco,o?.est,o&&o.k,o&&+o.v.toFixed(2),o&&o.agua,[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|'),document.querySelector('#meta')?.textContent,document.querySelector('#dice')?.textContent]})()"),g.errores[:2],flush=True)
    cam=lambda a,c,d:e(f"K.C.a=K.C.da={a};K.C.b=K.C.db={c};K.C.d={d};0")
    e("K.abordo(MUN,YO(),'fragata','fondeado',1);{const j=YO();MUN.a(j,{tipo:'sitio',marco:j.marco,x:j.x,z:j.z,nivel:j.nivel})};window.BER=MUN.entra({nombre:'Berta',clave:null,envia(){},aspecto:K.conCuerpo([5,3,1,2,1,1,2,1,1,0,0],1,1)});NV().cuadrilla.add(BER.id);BER.nave=NV().id;0")
    for i in range(500):
        pasa(.2,.1,0)
        if e("!!K.PROPIOS.fragata&&K.F.tipo==='fragata'&&K.botes.listo"):break
        g.wait_for_timeout(300)
    pasa(2)
    # arriando entre dos, uno por delante
    e("Object.assign(BER,{marco:NV().id,x:3.02,z:-9.35,nivel:'cubierta',alto:null,giro:0,toca:true});VE(NV().id,3.02,-6.95,1.2,.4,6);0");pasa(.5);e("MUN.mensaje(BER,{tipo:'faena',f:'arriabote'});K.acciones().find(q=>q.t.startsWith('Arriar')).f();0");pasa(.5);e("MUN.mensaje(BER,{tipo:'da',si:true});0");foto('01_ladeado',2);e("K.envia({tipo:'da',si:true});0");foto('02_dos',1.5);foto('03_dos',1.4);pasa(6);
    # los dos en el bote, con carga
    e("(()=>{const n=NV(),o=n.bo,e=n.encargo;e.l.bote=[];while(e.muelle){const i=e.l.muelle.pop();e.muelle--;e.l.bote.push(i)}e.bote=3;MUN.cambio(n);const P=[0,1];o.cambia('suelto');const c=Math.cos(o.b.rumbo),s=Math.sin(o.b.rumbo);o.b.x+=c*22+s*20;o.b.z+=-s*22+c*20;[YO(),BER].forEach((j,i)=>{o.as[i]=j.id;Object.assign(j,{marco:o.marco,x:0,z:i?.5:-.72,nivel:'cubierta',alto:null,toca:true})});MUN.a(YO(),{tipo:'sitio',marco:o.marco,x:0,z:-.72,nivel:'cubierta'});return 0})()");pasa(1)
    e("window.RE=(i,d)=>{for(const j of [YO(),BER])MUN.mensaje(j,{tipo:'bote',v:'rema',i,d})};RE(1,1)");cam(.12,.3,5);
    e("K.tec.add('KeyW');0");pasa(3)
    for i in range(4 if not q else 1):foto(f'04_reman{i}',.45)
    cam(1.75,.18,5.5)
    for i in range(6 if not q else 0):foto(f'05_lado{i}',.36)
    cam(-1.2,.5,6);foto('06_babor',.4);cam(2.9,.3,4.5);foto('07_proa',.4)
    e("NV().bo.agua=.45;0");cam(.4,.75,5);foto('08_agua',.6)
    e("(()=>{const o=NV().bo;o.b.x+=0;o.agua=.97;o.b.z-=430;return 0})()");pasa(1.5);cam(.6,.35,8);foto('09_adentro',.8);foto('10_hunde',1.2);foto('11_hunde',1.2);foto('12_hunde',.9);pasa(3);foto('13_tierra',1.5)
    # de noche, amarrado en la escala
    e("K.luz('noche');0");cam(-1.4,.35,9);foto('14_noche',1.5)
    print('errores',g.errores[:4]);b.close()
