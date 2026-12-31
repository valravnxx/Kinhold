# La carreta y los aparejos. python3 pruebas/pesada.py [movil] [barco=f3] [toma…] -> /tmp/gpu/pe_<p|m>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
A=sys.argv[1:];mo='movil' in A;W,H=(390,844) if mo else (1200,740);n='m' if mo else 'p';B=next((a[6:] for a in A if a.startswith('barco=')),'f3');CAL=next((a[4:] for a in A if a.startswith('cal=')),'baja' if mo else 'media');q=[a for a in A if a!='movil' and '=' not in a]
JS="""window.MARCHA=1;window.T=402;window.M=K.red.mundo;window.J=()=>M.gente.get(K.co.yo);
window.av=(n,d=.05)=>{window.MUDO=1;for(let i=0;i<n;i++){T+=d;K.cuadro(d,T)}window.MUDO=0};
window.corre=(f,max=4000)=>{for(let i=0;i<max*4;i++){T+=.25;K.red.avanza(T);if(f())return true}return false};
window.pon=(m,x,z,nivel='cubierta',g=0)=>{const j=J();Object.assign(j,{marco:m,x,z,nivel,alto:null,pasa:0,toca:true,credito:4});K.al({tipo:'sitio',marco:m,x:x+3,z,nivel});K.al({tipo:'sitio',marco:m,x,z,nivel});K.girado(g);return 0};
window.cam=(a,b,d)=>{K.C.a=K.C.da=a;K.C.b=K.C.db=b;K.C.d=d;return 0};
window.CERCA=(x,y,z,ox,oy,oz)=>{window.CAM=x===undefined?null:(P,O,up)=>{const g=K.pos.marco==='barco'?K.propio.grupo:K.pv[K.puerto];P.set(x,y,z);g.localToWorld(P);O.set(ox,oy,oz);g.localToWorld(O);up.set(0,1,0)};return 0};K.luz('dia');0"""
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&es&flota&todo&calidad='+CAL+('&tactil' if mo else ''),mo);e=g.evaluate;e(JS)
    def foto(x):
        if q and x not in q:return
        e("av(2)");g.wait_for_timeout(120);e("K.cuadro(.0001,T)");g.screenshot(path=f'/tmp/gpu/pe_{n}_{x}.jpg',quality=88,type='jpeg',timeout=120000);print(x,e("[K.E.tri,document.querySelector('#meta')?.textContent,[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|'),document.querySelector('#dice')?.textContent]"),g.errores[:3],flush=True)
    def espera(f,s=60):
        for _ in range(int(s/.4)):
            e("av(1)");g.wait_for_timeout(400)
            if e(f):return
        print('NO LLEGA',f,g.errores[:3])
    e("B=>{window.N=M.naves.get(B);const j=J();j.viajes=9;corre(()=>N.fase==='amarrado'&&N.trabajo&&N.encargo?.pes&&N.encargo.de===N.puerto&&/^[ac]*$/.test(N.encargo.pes.e)&&T<N.sale-280);j.nave=N.id;N.cuadrilla.add(j.id);M.cambio(N);window.CR=M.carretas[N.puerto];pon('p'+N.puerto,N.puerto?8:-12,-7);corre(()=>CR.est==='lista',60);return 0}",B)
    print('en',e("[N.nombre,N.puerto,N.atraque,N.encargo.pes.e,CR.est]"));e("pon('p'+N.puerto,CR.x+Math.sin(CR.giro)*4.6,CR.z+Math.cos(CR.giro)*4.6+1.1)");e("av(3)");espera("K.pes.lista&&K.pueblo.todo");e("av(20)")
    dw=1 if e("N.puerto")==0 else -1
    e(f"cam({-dw*.9},.32,8)");e("av(20)");foto('lista');e("CERCA(CR.x+%f,3.2,CR.z+3.4,CR.x+%f,2.4,CR.z);0"%(dw*4.2,dw*1.6));foto('buey');e("CERCA();0")
    e("M.mensaje(J(),{tipo:'tiro',v:'coge'});av(3)");print('llevo',e("[!!K.pes.mio,CR.quien,CR.est]"))
    # la lleva uno: se sigue el camino con las teclas del juego
    e("""window.LLEVA=(hasta,max=2400)=>{const c=()=>K.co.carretas[K.puerto],q=K.PARA[CR.b];for(let i=0;i<max;i++){const T_=K.pes.mio?.T;if(!T_)return 'fin '+CR.est;if(T_.z>hasta)return 'z '+T_.z.toFixed(1);const p=K.camino(CR.p,CR.b,T_),l=Math.hypot(p.x-T_.guia.x,p.z-T_.guia.z)||1,a=Math.atan2(p.x-T_.guia.x,p.z-T_.guia.z);K.C.a=K.C.da=a;K.tec.clear();if(T_.z<q.z-.55&&l>.1)K.tec.add('KeyW');av(1)}return 'no llega'};0""")
    print(e("LLEVA(-6,700)"));e("cam(%f,.3,8)"%(-dw*.6));e("K.tec.clear();av(2)");foto('llevo_plaza');print(e("LLEVA(12)"));e("cam(.5,.32,8.5)");foto('llevo_muelle');e("CERCA(-2,3.4,CR.z+7,0,2.2,CR.z+2);0");foto('llevo_frente');e("CERCA();0")
    print(e("LLEVA(99)"));e("K.tec.clear();av(30)");print('al costado',e("[CR.est,CR.x,CR.z,N.gana]"));e("cam(-2.4*N.A.lado,.42,11)");e("av(30)");foto('costado')
    e("av(500)");foto('boyero_espera')
    # los cabos
    e("(()=>{const [x,z]=K.APAREJO[N.F.tipo].puestos[0];pon(N.id,x,z);return 0})()");e("av(6)");espera("!!K.PROPIOS[N.F.tipo]&&K.act?.id===N.id");e("cam(.5,.5,7);av(20)");foto('puesto');e("M.mensaje(J(),{tipo:'aparejo',v:'coge'});av(4)");espera("K.pes.E&&K.pes.man?.listo");foto('ayuda');e("document.querySelector('#cayuda').hidden=true;av(40)");foto('elige')
    e("""window.IZA=(f,max=1600)=>{window.pilotoE=E=>{if(E.act)[E.cabo[0].manda,E.cabo[1].manda]=K.maestro(E)};let i=0;for(;i<max;i++){av(1);const E=K.pes.E;if(!E)return 'acabado';const c=E.act;if(!c)return 'suelta';const p=c.cu.translation();if(f(p,E))return p.x.toFixed(2)+' '+p.y.toFixed(2);const v=c.cu.linvel();if(E.dentro(c)&&E.apoyada&&Math.hypot(v.x,v.y)<.15)K.pes.suelta()}return 'tope'};0""")
    BC="(o,m)=>{window.CAM=(P,O,up)=>{const S=K.S,s=Math.sin(S.rumbo),c=Math.cos(S.rumbo);P.set(S.x+c*o[0]+s*o[2],o[1],S.z-s*o[0]+c*o[2]);O.set(S.x+c*m[0]+s*m[2],m[1],S.z-s*m[0]+c*m[2]);up.set(0,1,0)};return 0}"
    zp=e("K.APAREJO[N.F.tipo].puestos[0][1]");cub=e("N.F.cubiertaY(-1.18,-2.12)");e("av(40)");e(f"({BC})([-3.6,{cub+2.2},{zp-1.4}],[-1.0,{cub+1.5},{zp+.1}])");foto('manos');e("CERCA();0")
    e("K.pes.elige(CR.l[0]);0");e("K.pes.mandos[0].id=1;K.pes.mandos[0].ob=1;0");e("av(16)");foto('engancha');print(e("IZA((p,E)=>p.y>2.9)"));foto('iza');print(e("IZA((p,E)=>p.x>-3.2)"));foto('borda');print(e("IZA((p,E)=>p.x>-.8&&p.y<3.4)"));foto('escotilla');print(e("IZA((p,E)=>p.y<E.K.brazola+.25)"));hy=e('K.pes.E.K.brazola');hz=e('K.APAREJO[N.F.tipo].z');e(f'({BC})([-4.4,{hy+1.6},{hz-3.2}],[0,{hy},{hz}])');foto('lado');e(f"({BC})([-3.4,{cub+2.0},{zp-1.6}],[-1.0,{cub+1.35},{zp+.1}])");foto('manos2');e('CERCA();0');print(e("IZA((p,E)=>p.y<.6)"));foto('bodega');print(e("IZA(()=>false)"));e("av(50)");print(e("[N.encargo.pes.e,CR.l,N.gana]"));foto('una');e("K.pes.elige(CR.l[0]);0");print(e("IZA(()=>false)"));e("av(60)");print(e("[N.encargo.pes.e,CR.est,N.gana,J().ap]"));foto('hecho')
    e("av(400)");foto('vuelve') if not q or 'vuelve' in q else None
    e("(()=>{pon(N.id,N.F.BODEGA.x,N.F.BODEGA.z,'sollado');cam(1.2,.7,5);return 0})()");e("av(20)");foto('abajo');Y=e('N.F.YP');zb=e('K.APAREJO[N.F.tipo].sitio[0][1]');e(f'({BC})([-1.7,{Y+1.0},{zb-2.4}],[.2,{Y+.45},{zb}])');foto('estiba')
    b.close()
