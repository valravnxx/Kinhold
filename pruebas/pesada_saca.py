# Sacar lo pesado de la bodega. python3 pruebas/pesada_saca.py [movil] [barco=f3] [toma…] -> /tmp/gpu/ps_<p|m>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
A=sys.argv[1:];mo='movil' in A;W,H=(390,844) if mo else (1200,740);n='m' if mo else 'p';B=next((a[6:] for a in A if a.startswith('barco=')),'f3');CAL=next((a[4:] for a in A if a.startswith('cal=')),'baja' if mo else 'media');q=[a for a in A if a!='movil' and '=' not in a]
JS="""window.PU=-1;window.MARCHA=1;window.T=402;window.M=K.red.mundo;window.J=()=>M.gente.get(K.co.yo);
window.av=(n,d=.05)=>{window.MUDO=1;for(let i=0;i<n;i++){T+=d;K.cuadro(d,T)}window.MUDO=0};
window.corre=(f,max=4000)=>{for(let i=0;i<max*4;i++){T+=.25;K.red.avanza(T);if(f())return true}return false};
window.pon=(m,x,z,nivel='cubierta',g=0)=>{const j=J();Object.assign(j,{marco:m,x,z,nivel,alto:null,pasa:0,toca:true,credito:4});K.al({tipo:'sitio',marco:m,x:x+3,z,nivel});K.al({tipo:'sitio',marco:m,x,z,nivel});K.girado(g);return 0};
window.cam=(a,b,d)=>{K.C.a=K.C.da=a;K.C.b=K.C.db=b;K.C.d=d;return 0};
window.CERCA=(x,y,z,ox,oy,oz)=>{window.CAM=x===undefined?null:(P,O,up)=>{const g=K.pos.marco==='barco'?K.propio.grupo:K.pv[K.puerto];P.set(x,y,z);g.localToWorld(P);O.set(ox,oy,oz);g.localToWorld(O);up.set(0,1,0)};return 0};K.luz('dia');0"""
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&es&flota&todo&calidad='+CAL+('&tactil' if mo else ''),mo);e=g.evaluate;e(JS)
    def foto(x):
        if q and x not in q:return
        e("av(2)");g.wait_for_timeout(120);e("K.cuadro(.0001,T)");g.screenshot(path=f'/tmp/gpu/ps_{n}{B[1]}{PU if PU>0 else 0}_{x}.jpg',quality=88,type='jpeg',timeout=120000);print(x,e("[K.E.tri,document.querySelector('#meta')?.textContent,[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|'),document.querySelector('#dice')?.textContent]"),g.errores[:3],flush=True)
    def espera(f,s=60):
        for _ in range(int(s/.4)):
            e("av(1)");g.wait_for_timeout(400)
            if e(f):return
        print('NO LLEGA',f,g.errores[:3])
    PU=next((int(a[7:]) for a in A if a.startswith("puerto=")),-1);e(f"window.PU={PU}");e("B=>{window.N=M.naves.get(B);const j=J();j.viajes=9;corre(()=>N.encargo?.pes&&N.encargo.a===N.puerto&&(PU<0||N.puerto===PU)&&['atraca','arrima'].includes(N.fase)&&M.carretas[N.puerto].n===N&&N.encargo.pes.e==='bb');j.nave=N.id;N.cuadrilla.add(j.id);M.cambio(N);window.CR=M.carretas[N.puerto];pon('p'+N.puerto,CR.x+2.2,CR.z+4);return 0}",B)
    print('en',e("[N.nombre,N.puerto,N.atraque,N.fase,N.encargo.pes.e,CR.est,CR.k]"));e("av(3)");espera("K.pes.lista&&K.pueblo.todo");e("av(20)")
    L=e("N.A.lado")
    if B=='f3':e("corre(()=>CR.z>9,90)");e("pon('p'+N.puerto,1.6,CR.z-6)");e("cam(2.6,.35,9);av(30)");foto('entra');e("CERCA(2.4,3,CR.z-7,-.2,2.3,CR.z);0");foto('entra_frente');e("CERCA();0")
    print(e("[corre(()=>CR.est==='costado'&&N.fase==='amarrado',200),CR.x,CR.z,CR.giro]"));e("pon('p'+N.puerto,%f,CR.z-4)"%(1.7*-L));e("av(60)");e("cam(%f,.45,10);av(10)"%(-2.2*L));foto('costado');e("CERCA(%f,4.2,CR.z-3.2,CR.x,2.3,CR.z);0"%(3.4*-L));foto('estacones');e("CERCA();0")
    e("(()=>{const [x,z]=K.APAREJO[N.F.tipo].puestos[0];pon(N.id,x,z);return 0})()");e("av(6)");espera("!!K.PROPIOS[N.F.tipo]&&K.act?.id===N.id");e("cam(.5,.5,7);av(20)");foto('puesto');e("M.mensaje(J(),{tipo:'aparejo',v:'coge'});av(4)");espera("K.pes.E&&K.pes.man?.listo");foto('ayuda');e("document.querySelector('#cayuda').hidden=true;av(60)");foto('elige')
    e("""window.SACA=(f,max=1600)=>{const x=K.pes.man.x;window.pilotoE=E=>{if(E.act)[E.cabo[0].manda,E.cabo[1].manda]=K.maestroSaca(E,x)};for(let i=0;i<max;i++){av(1);const E=K.pes.E;if(!E)return 'acabado';const c=E.act;if(!c)return 'suelta';const p=c.cu.translation();if(f(p,E))return p.x.toFixed(2)+' '+p.y.toFixed(2);const v=c.cu.linvel();if(E.enCarro(c,x)&&E.apoyada&&Math.hypot(v.x,v.y)<.15){window.Pf=[p.x,p.y];if(window.ANTES){ANTES=0;return 'posada '+p.x.toFixed(2)+' '+p.y.toFixed(2)}K.pes.suelta()}}return 'tope'};window.ANTES=0;0""")
    e("K.pes.elige(1);0");e("av(14)");foto('engancha');e("av(30)");print(e("SACA((p,E)=>p.y>.5)"));foto('bodega');print(e("SACA((p,E)=>p.y>E.K.borda+.6)"));foto('arriba');print(e("SACA((p,E)=>p.x<-3.4)"));foto('borda');print(e("SACA((p,E)=>p.x<-5.6)"));foto('sobre');print(e("ANTES=1,SACA(()=>false)"));foto('posada');print(e("SACA(()=>false)"));e("av(1)");foto('suelta0');e("av(16)");print(e("[N.encargo.pes.e,CR.l,N.gana]"));foto('una');e("K.pes.elige(0);0");e("av(44)");print(e("SACA(()=>false)"));e("av(60)");print(e("[N.encargo.pes.e,CR.est,N.gana,J().ap]"));foto('hecho')
    if B=='f3':
        e("pon('p'+N.puerto,CR.x+Math.sin(CR.giro)*4.6,CR.z+Math.cos(CR.giro)*4.6)");e("av(6)");e("cam(%f,.35,8);av(10)"%(.6));foto('llena');e("M.mensaje(J(),{tipo:'tiro',v:'coge'});av(3)");print('llevo',e("[!!K.pes.mio,CR.quien,CR.est]"))
        e("""window.LLEVA=(f,max=2400)=>{const q=K.meta(CR.p,'v');for(let i=0;i<max;i++){const T_=K.pes.mio?.T;if(!T_)return 'fin '+CR.est;if(f(T_))return 'x '+T_.x.toFixed(1)+' z '+T_.z.toFixed(1);const p=K.camino(CR.p,'v',T_),a=Math.atan2(p.x-T_.guia.x,p.z-T_.guia.z);K.C.a=K.C.da=a;K.tec.clear();K.tec.add('KeyW');av(1)}return 'no llega'};0""")
        print(e("LLEVA(T=>T.z<20)"));e("cam(3.6,.32,8.5)");foto('llevo_muelle');print(e("LLEVA(T=>T.z<-5)"));e("cam(%f,.35,9)"%(-1 if e("N.puerto")==0 else 1));foto('llevo_plaza');print(e("LLEVA(()=>false)"));e("K.tec.clear();av(10)");foto('almacen');print(e("[CR.est,N.encargo.pes.e,N.gana]"));e("av(200)");foto('gira');e("av(300)");print(e("[CR.est,CR.x,CR.z]"));foto('casa')
    else:e("av(500)");foto('vuelve')
    b.close()
