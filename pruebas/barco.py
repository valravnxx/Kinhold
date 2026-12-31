# Un barco por dentro y por fuera, y sus faenas. python3 pruebas/barco.py [cuter|balandra] [movil] [toma…] -> capt/bq_<barco>_<p|m>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p';B=next((x for x in('urca','balandra') if x in sys.argv),'cuter')
MAS="""window.TOMA=(t)=>{const j=YO(),o=MUN.tablon.l[0].find(o=>o.tipo===t);Object.assign(j,{marco:'p0',x:-4.4,z:-10});MUN.mensaje(j,{tipo:'toma',id:o.id});const n=MUN.naveDe(j);for(const a of MUN.ay)a.toca_=()=>null;return n.id};
window.FASE=(f,o={})=>{const n=NV();if(n.fa.size){n.fa.clear();YO().fa=null}n.ma.cola=[];n.fase=f;n.puerto=0;n.atraque=o.k||0;n.lejos=true;n.timon=null;n.sinVela=-1e9;n.sinCana=-1e9;if(f==='amarrado'||f==='arrima')n.fija();else Object.assign(n.b,{x:-6400,z:-7550,rumbo:o.r??1.2,v:o.v??5});const e=n.encargo;if(e){e.ay=9;e.ad=9;while(e.muelle){const i=e.l.muelle.shift();e.muelle--;e.l.bodega.push(i);e.bodega++}}n.amarras={proa:f==='amarrado',popa:f==='amarrado'};n.tArrima=-9999;n.ap.mayor=o.m??0;n.ap.foques=o.m??0;n.ap.vueltas=3;n.trinca=o.t??3;if(f==='amarrado')n.marcaRuta();K.al({tipo:'faena',f:null});MUN.cambio(n);return 0};
window.PUE=(k,niv='cubierta',a=0,b=.3,d=5,dx=0,dz=0)=>{const q=typeof k==='string'?K.F[k]:{x:k[0],z:k[1]};return VE(NV().id,q.x+dx,q.z+dz,a,b,d,niv)};window.FAE=(f,c)=>{K.envia({tipo:'faena',f,c});return 0};0"""
if __name__=='__main__':
    q=[a for a in sys.argv[1:] if a not in('movil','cuter','balandra','urca')];bal=B!='cuter'
    with sync_playwright() as p:
        b,g=abre(p,W,H,'entra&todo&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);g.wait_for_function('K.PROPIOS.'+B+'&&K.pueblo.todo',timeout=300000);t=[500.];e=g.evaluate;e(JS);e(MAS);e("document.querySelectorAll('.ui,#marca').forEach(e=>e.style.visibility='');0")
        def pasa(s,dt=.1):
            k=max(1,round(s/dt))
            for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],i<k-2])
        def foto(x,s=1.5):
            pasa(s);g.wait_for_timeout(150);g.screenshot(path=f'capt/bq_{B}_{n}_{x}.jpg',quality=88,type='jpeg');print(x,e("[K.F.tipo,K.E.tri,K.E.lla,K.faena?.tipo,K.pos.nivel,K.pos.x,K.pos.z,[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|'),document.querySelector('#meta')?.textContent]"),g.errores[:2],flush=True)
        quiere=lambda x:not q or x in q
        e(f"TOMA('{B if bal else 'carga'}')");e("FASE('amarrado');VE('p0',.3,44,1.2,.2,8)");pasa(1.5)
        if quiere('muelle'):e("VE('p0',.3,34,.62,.16,9)");foto('muelle')
        if quiere('pasarela'):e("VE('p0',1.2,NV().A.pas,1.57,.3,6)");foto('pasarela');e("VE('p0',1.2,NV().A.pas-7,.5,.2,5)");foto('pasarela2')
        if quiere('subir'):e("VE('p0',1.0,NV().A.pas,.6,.3,6)");pasa(.3);e("K.envia({tipo:'subir',nave:NV().id});0");foto('subir',1.7);pasa(2.5)
        if quiere('cubierta'):e("PUE('PORTALON','cubierta',.5,.35,6,.6,-.2)");foto('cubierta');e("PUE('PORTALON','cubierta',2.7,.35,6,.6,-.2)");foto('cubierta2')
        if quiere('bodega'):e("FASE('amarrado',{t:0});PUE('BODEGA','sollado',%s,.6,3)"%('1.2' if bal else '1.3'));foto('bodega');e("K.F.tipo==='urca'?CERCA(-1.9,.35,.95,-.7,-.85,1.9):(K.F.tipo==='balandra')?CERCA(-1.9,.8,-.5,-.7,-.25,.45):CERCA(-.15,1.0,-.5,1.5,-.2,.5);0");foto('carga',.5);e("CERCA();0")
        if quiere('firme'):e("FASE('amarrado',{t:3});PUE('BODEGA','sollado',1.2,.6,3);K.F.tipo==='urca'?CERCA(-1.6,.9,.2,-.7,-.75,1.9):K.F.tipo==='balandra'?CERCA(-1.6,1.5,-1.25,-.7,-.15,.45):CERCA(-.15,1.2,-.5,1.5,-.2,.5);0");foto('firme',1.5);e("CERCA();0")
        if quiere('trinca'):e("FASE('amarrado',{t:0});PUE('BODEGA','sollado',1.3,.6,3);FAE('trinca')");foto('trinca',2.5);e("FASE('amarrado',{t:3});0")
        if quiere('suelta'):
            for c in('popa','proa'):e(f"FASE('amarrado');PUE('{c.upper()}');FAE('suelta','{c}')");foto('suelta_'+c,2.5)
        if quiere('bomba'):e("FASE('mar',{m:1});NV().agua=.5;PUE('BOMBA','sollado',0,.6,3);FAE('bomba')");foto('bomba',2.2)
        if quiere('halar'):e("FASE('mar',{m:0,v:2});PUE('DRIZA');FAE('halar')");pasa(1);e("K.tira(1);0");foto('halar',1.2)
        if quiere('nudo'):e("FASE('mar',{m:1});NV().ap.vueltas=1;MUN.cambio(NV());PUE('DRIZA')");pasa(.4);e("FAE('nudo')");foto('nudo',2.5)
        if quiere('cana'):e("FASE('mar',{m:1,v:6});PUE('TIMON');K.envia({tipo:'timon',v:'coge'});0");foto('cana',3)
        if quiere('manos'):
            e("FASE('mar',{m:1,v:5});PUE('TIMON');K.envia({tipo:'timon',v:'coge'});0");pasa(2);e("{const p=K.pos,F=K.F;CERCA(p.x+1.1,F.cubiertaY(p.x,p.z)+1.9,p.z+.9,p.x-.3,F.cubiertaY(p.x,p.z)+1,p.z-.1)};0");foto('mano_cana',.6)
            e("FASE('mar',{m:0,v:2});PUE('DRIZA');FAE('halar')");pasa(1);e("K.tira(1);0");pasa(.8);e("{const p=K.pos,F=K.F;CERCA(p.x+1.0,F.cubiertaY(p.x,p.z)+1.8,p.z-.2,p.x,F.cubiertaY(p.x,p.z)+1.4,p.z+.35)};0");foto('mano_driza',.3);e("CERCA();0")
        if quiere('fondo'):e("FASE('mar',{m:0,v:.3});NV().anc.estado='fondo';NV().anc.cabo=20;NV().anc.prof=8;NV().anc.x=NV().b.x+20;NV().anc.z=NV().b.z+5;PUE('MOLINETE');FAE('leva')");foto('leva',2.5);e("NV().anc.estado='arriba';NV().anc.cabo=0;0")
        if quiere('lanza'):e("FASE('arrima');PUE('PROA');FAE('lanza')");foto('lanza',2.5)
        if quiere('mar'):
            e("FASE('mar',{m:1,v:7});PUE('RESPIRO','cubierta',2.4,.12,16)");foto('mar',3);e("PUE('RESPIRO','cubierta',-.9,.25,9)");foto('mar2',1)
        if quiere('escala'):e("FASE('mar',{m:1});VE(NV().id,0,({urca:-4,balandra:-2.9,cuter:-1.2})[K.F.tipo],.3,.5,4,'escala')");foto('escala')
        if quiere('camara') and bal:e("FASE('mar',{m:1});VE(NV().id,0,K.F.tipo==='urca'?-10.4:-7.7,3.1,.6,4,'sollado')");foto('camara');e("VE(NV().id,K.F.tipo==='urca'?.4:0,K.F.tipo==='urca'?6.2:3.9,.2,.6,4,'sollado')");foto('rancho')
        if quiere('otros'):e("FASE('amarrado');VE('p0',1.2,62,-2.4,.12,9)");foto('otros')
        b.close()
