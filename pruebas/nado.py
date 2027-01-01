# Nadar, jugado: del muelle al agua, a flote, nadando y apretando, y arriba por la escala; de cada barco, al bote y desmayarse. python3 pruebas/nado.py prefijo ancho alto calidad [parte…]
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from playwright.sync_api import sync_playwright
import os;PTO=int(os.environ.get('PTO','0'));pre=sys.argv[1];W,H,cal=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];mo=W<H;PT=sys.argv[5:];mal=0
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+cal+('&tactil' if mo else ''),mo);e=g.evaluate;e(JS);e("delete MUN.m_paso;document.querySelectorAll('#pbarco').forEach(e=>e.style.display='none');0");t=[500.]
    def pasa(s,dt=.05):
        k=max(1,round(s/dt))
        t0=t[0];t[0]+=k*dt;e('([d,t,k])=>{for(let i=1;i<=k;i++){window.MUDO=i<k;K.cuadro(d,t+i*d)}window.MUDO=0;return 0}',[dt,t0,k])
    def foto(x,s=0):
        if s:pasa(s)
        g.screenshot(path=f'{pre}_{x}.jpg',quality=88,type='jpeg');print(x,e("(()=>[K.pos.marco,+K.pos.x.toFixed(1),+K.pos.z.toFixed(1),K.fase,[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|'),document.querySelector('#meta')?.textContent,document.querySelector('#clase')?.textContent,document.querySelector('#dice')?.textContent.slice(0,90),YO().fuerza?.toFixed(2),YO().anim])()"),g.errores[:2],flush=True)
    def ok(c,q):
        global mal
        mal+=not c;print('  bien' if c else '  MAL ',q,flush=True)
    ac=lambda:e("K.acciones().map(q=>q.t)")
    def haz(x):
        for i in range(12):
            if e("x=>{const a=K.acciones().find(q=>q.t.startsWith(x));if(a)a.f();return !!a}",x):return True
            pasa(.3)
        ok(False,'no sale «'+x+'»: '+str(ac()));return False
    def tecla(k,si):(g.keyboard.down if si else g.keyboard.up)(k)
    marco=lambda:e("K.pos.marco")
    # nada solo hasta un punto del mundo: gira la cámara hacia él y le da a la W
    def nada_a(js,s,lim=.7):
        tecla('w',1)
        for i in range(int(s/.4)):
            d=e("([js])=>{const w=eval(js),a=Math.atan2(w.x-K.pos.x,w.z-K.pos.z);K.C.a=K.C.da=a;return Math.hypot(w.x-K.pos.x,w.z-K.pos.z)}",[js])
            if d<lim or marco()!='agua':break
            pasa(.4,.1)
        tecla('w',0);pasa(.3);return d
    for i in range(200):
        pasa(.1,.1)
        if e("!!K.botes.listo"):break
        g.wait_for_timeout(300)
    if not PT or 'muelle' in PT:
        e(f"VE('p{PTO}',1.95,26.8,1.2,.35,6);0");pasa(1);g.wait_for_timeout(PTO*6000);foto('01_muelle',1);ok('Tirarse al agua' in ac(),str(ac()));haz('Tirarse')
        for i in range(4):foto(f'02_salta{i}',.33)
        ok(marco()=='agua','en el agua: '+marco());foto('03_flota',2.5);e("K.C.a=K.C.da=K.C.a+1.5;0");foto('03b_flota',1.3)
        e("window.W0=(()=>{const P=K.pv[0],v=P.localToWorld(P.position.clone().set(30,0,52));return {x:v.x,z:v.z}})();0")
        tecla('w',1);e("K.C.a=K.C.da=Math.atan2(W0.x-K.pos.x,W0.z-K.pos.z);0")
        for i in range(5):foto(f'04_nada{i}',.9 if not i else .33)
        e("K.C.da=K.C.a+1.57;0");tecla('w',0);tecla('a',1);
        for i in range(3):foto(f'05_lado{i}',1.2 if not i else .4)
        tecla('a',0);tecla('Shift',1);tecla('a',1)
        for i in range(5):foto(f'06_ya{i}',1.4 if not i else .4)
        tecla('Shift',0);tecla('a',0)
        e("YO().fuerza=.10;K.al({tipo:'fuerza',f:.10});0");tecla('a',1);foto('07_cansado',2);foto('07_cansado2',.5);tecla('a',0);e("YO().fuerza=.9;0")
        d=nada_a("(()=>{const P=K.pv["+str(PTO)+"],v=P.localToWorld(P.position.clone().set(3.9,0,26.8));return {x:v.x,z:v.z}})()",80);ok(d<1.2,f'llega a la escala {d:.2f}');foto('08_escala',.5);ok('Subir al muelle' in ac(),str(ac()));haz('Subir')
        for i in range(7):foto(f'09_sube{i}',.6)
        ok(marco()=='puerto','en tierra: '+marco());foto('10_tierra',.8)
    B=[k for k in('cuter','balandra','urca','bergantin','fragata') if not PT or k in PT]
    for k in B:
        e(f"K.abordo(MUN,YO(),'{k}','mar',1);{{const j=YO();MUN.a(j,{{tipo:'sitio',marco:j.marco,x:j.x,z:j.z,nivel:j.nivel}})}};0")
        for i in range(300):
            pasa(.1,.1)
            if e(f"!!K.PROPIOS.{k}&&K.F.tipo==='{k}'"):break
            g.wait_for_timeout(300)
        s=e("(()=>{const F=K.F,E=K.escalaDe(F);VE(NV().id,E.s*E.xin,E.s*E.z,E.s>0?1.57:-1.57,.35,6);return E.s})()");foto(k+'_1_borda',1);ok('Tirarse al agua' in ac(),k+' '+str(ac()));haz('Tirarse');foto(k+'_2_salta',.5);foto(k+'_3_agua',4);e("K.C.a=K.C.da=Math.atan2(NV().b.x-K.pos.x,NV().b.z-K.pos.z);0");foto(k+'_4_espera',5)
        d=nada_a("K.pieBarco(K.F,NV().b)",70);ok(d<1.4,f'{k}: llega a la escala {d:.2f}');foto(k+'_5_escala',.3);ok(any(x.startswith('Subir a') for x in ac()),str(ac()));haz('Subir a')
        for i in range(6):foto(f'{k}_6_sube{i}',.62)
        pasa(.8);ok(marco()=='barco',k+': a bordo '+marco());foto(k+'_7_abordo',.5)
    if not PT or 'desmayo' in PT:
        e("YO().reales=90;K.co.reales=90;{const s=K.escalaDe(K.F);VE(NV().id,s.s*s.xin,s.s*s.z,0,.3,6)};0") if B else e("YO().reales=90;K.co.reales=90;VE('p0',1.95,26.8,1.2,.35,6);0")
        pasa(.6);haz('Tirarse');pasa(3);e("(()=>{const P=K.pv[0],v=P.localToWorld(P.position.clone().set(0,0,420)),j=YO();Object.assign(j,{x:v.x,z:v.z,credito:2,fuerza:.0035});K.pos.x=v.x;K.pos.z=v.z;if(NV())NV().fase='guardada';return 0})()");foto('20_agotado',2.5);foto('21_negro',1.1);g.wait_for_timeout(1300);foto('22_despierta',.35);foto('23_despierta',.5);foto('24_depie',1.2);ok(e("K.co.reales")==85,'le cuesta: '+str(e("K.co.reales")))
    print('errores',g.errores[:4],'mal',mal);b.close()
