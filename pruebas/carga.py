# El tablón, el almacén, los bultos y quien ayuda. python3 pruebas/carga.py [movil] [toma…] -> capt/ca_<p|m>_<toma>.jpg
import sys,time;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p'
JS="""window.MARCHA=1;window.MUN=K.red.mundo;MUN.m_paso=()=>{};window.YO=()=>MUN.gente.get(K.co.yo);
window.VE=(m,x,z,a,b,d,nivel='cubierta',g=a)=>{const j=YO();Object.assign(j,{marco:m,x,z,nivel,alto:null,pasa:0,toca:true});K.al({tipo:'sitio',marco:m,x:x+2,z,nivel});K.al({tipo:'sitio',marco:m,x,z,nivel});K.C.a=K.C.da=a;K.C.b=K.C.db=b;K.C.d=d;K.girado(g);return 0};
window.JOB=(p,q)=>{const j=YO();const o=MUN.tablon.l[p].find(o=>o.tipo==='carga');if(q){o.bultos=q}MUN.mensaje(j,{tipo:'toma',id:o.id});return MUN.naveDe(j).id};window.NV=()=>MUN.naveDe(YO());
window.LLEVA=k=>{const j=YO(),e=NV().encargo;if(j.carga!==null)MUN.sueltaCarga(j);if(k!==null){const i=e.l.muelle.findIndex(i=>e.p[i]===k);const q=e.l.muelle.splice(i,1)[0];e.muelle--;j.carga=NV().id;j.pz=q;j.desde='muelle'}j.toca=true;MUN.cambio(NV());return 0};
window.CERCA=(x,y,z,ox,oy,oz)=>{window.CAM=x===undefined?null:(P,O,up)=>{const g=K.pos.marco==='barco'?K.propio.grupo:K.pv[K.puerto];P.set(x,y,z);g.localToWorld(P);O.set(ox,oy,oz);g.localToWorld(O);up.set(0,1,0)};return 0};K.luz('dia');0"""
if __name__=='__main__':
    q=[a for a in sys.argv[1:] if a!='movil']
    with sync_playwright() as p:
        b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);g.wait_for_function('K.pueblo.todo',timeout=300000);t=[500.];g.evaluate(JS);g.evaluate("document.querySelectorAll('.ui,#marca').forEach(e=>e.style.visibility='');0")
        def pasa(s,dt=.1):
            k=max(1,round(s/dt))
            for i in range(k):t[0]+=dt;g.evaluate('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],i<k-2])
        def casas():
            for _ in range(60):
                if not g.evaluate("K.pueblo.EDI.some(e=>e.est===1&&e.d<(document.documentElement.classList.contains('tactil')?14:21))"):break
                g.wait_for_timeout(300);pasa(.1)
        def foto(x,s=1.5):
            if q and x not in q:return
            pasa(s);casas();pasa(1);g.wait_for_timeout(150);g.screenshot(path=f'capt/ca_{n}_{x}.jpg',quality=88,type='jpeg');print(x,g.evaluate("[K.E.tri,K.E.lla,document.querySelector('#toca')?.textContent,[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|'),document.querySelector('#dice')?.textContent]"),g.errores[:2],flush=True)
        e=lambda x:g.evaluate(x)
        e("VE('p0',-3.4,-7,3.3,.18,5.5)");foto('tablon');e("VE('p0',-4.3,-9.9,3.14,.2,3)");pasa(.5);foto('leer')
        e("JOB(0,'bcsfbc')");foto('saluda',1.6);foto('camina',4)
        e("Object.assign(MUN.ay[0],{x:-31.4,z:-9.8,alto:null});0");e("VE('p0',-31.6,-10.7,-2.7,.45,3.2)");foto('almacen',3);e("CERCA(-30.9,3.1,-10.9,-32.1,1.95,-12.15);0");foto('monton',.4);e('CERCA();0')
        for k,m in(('b','barril'),('c','caja'),('s','saco'),('f','fardo')):
            e(f"LLEVA('{k}')");e("VE('p0',-24,-9,2.4,.12,1.9,'cubierta',-.6)");foto('lleva_'+m,1.2)
        e("LLEVA(null)");e("VE('p0',-14,-8,-1.2,.25,5)");e("Object.assign(MUN.ay[0],{x:-17,z:-10.2,alto:null});0");foto('ayuda',4)
        e("(()=>{const n=NV(),e=n.encargo;for(const a of MUN.ay)if(a.hace)a.corta();n.fase='amarrado';n.puerto=0;n.atraque=0;n.fija();n.amarras={proa:true,popa:true};while(e.muelle){const i=e.l.muelle.shift();e.muelle--;e.l.bodega.push(i);e.bodega++}e.ay=9;n.trinca=0;MUN.cambio(n);return 0})()");e("VE(NV().id,.2,1.0,-1.6,.5,2.4,'sollado',1.6)");foto('bodega');e("CERCA(-.15,1.75,-.5,1.5,.65,.5);0");foto('bodega_cerca',.4);e("NV().trinca=2;MUN.cambio(NV());0");foto('trincada',.6);e("CERCA();0")
        e("(()=>{const n=NV(),e=n.encargo;n.puerto=1;n.fija();while(e.bodega>1){const i=e.l.bodega.pop();e.bodega--;e.l.entregados.push(i);e.entregados++}MUN.cambio(n);return 0})()");e("VE('p1',-2.6,-1.9,3.3,.2,5)");foto('garza_tablon');e("VE('p1',6.6,-3.2,-2.2,.3,5)");foto('garza_carga')
        # entregar el último y cobrar
        if not q or 'cobra' in q:
            e("(()=>{const n=NV(),j=YO(),e=n.encargo;for(const a of MUN.ay)if(a.hace)a.corta();const i=e.l.bodega.pop();e.bodega--;j.carga=n.id;j.pz=i;j.desde='bodega';e.n=e.entregados+1;j.toca=true;MUN.cambio(n);return 0})()");e("VE('p1',9.5,-4.3,-2.9,.3,4)");foto('entrega') if q else pasa(1.5);pasa(1);g.locator('#manos button',has_text='Entregar').dispatch_event('click');pasa(1.5);g.wait_for_timeout(300);g.screenshot(path=f'capt/ca_{n}_cobra.jpg',quality=88,type='jpeg');print('cobra',g.evaluate("[document.querySelector('#cototal').textContent,document.querySelector('#cobro').hidden]"),g.errores[:3])
        b.close()
