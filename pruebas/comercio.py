# Ganar dinero con tu barco: el tablón con los portes y el género, el montón junto al muelle, la bodega y la venta. PAGINA=http://… python3 pruebas/comercio.py [movil] [ingles] -> capt/co_<p|m>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
A=sys.argv;mo='movil' in A;en='ingles' in A;W,H=(390,844) if mo else (1280,800);n=('m' if mo else 'p')+('e' if en else '');t=[500.]
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else '')+('&idioma=en' if en else ''),mo);e=g.evaluate
    e("()=>{window.MUN=K.red.mundo;MUN.m_paso=()=>{};window.J_=()=>[...MUN.gente.values()].find(j=>j.id===K.co.yo);window.V_=()=>MUN.naves.get('vo1');window.DI=m=>{J_().tk=-9;MUN.mensaje(J_(),m);return 0};return 0}")
    def pasa(k,dt=.1):
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],i<k-1])
    def foto(x):pasa(1,.03);g.wait_for_timeout(150);pasa(1,.03);g.screenshot(path=f'capt/co_{n}_{x}.jpg',quality=90,type='jpeg');print(x,flush=True)
    def pon(m,x,z,a,b_=.35,d=8,nv='cubierta'):
        e("""([m,x,z,a,b,d,nv])=>{const q={tipo:'sitio',marco:m,x,z,nivel:nv};if(m[0]==='p')q.y=K.PUERTOS[+m.slice(1)].pueblo.alt(x,z)+1.68;K.al({...q,x:x+.3,z:z+1.5});K.al(q);Object.assign(J_(),{marco:m,x,z,nivel:nv,alto:q.y?{m,x,z,y:q.y}:null,pasa:0,toca:true});K.C.a=a;K.C.b=b;K.C.d=d;return 0}""",[m,x,z,a,b_,d,nv])
    def boton(x,k=0):e("([t,k])=>{const b=[...document.querySelectorAll('button')].filter(b=>b.getClientRects().length&&t.split('|').some(q=>b.textContent.includes(q)));if(!b[k])throw Error('no hay '+t+': '+[...document.querySelectorAll('button')].filter(b=>b.getClientRects().length).map(b=>b.textContent).join(' / '));b[k].click();return 0}",[x,k])
    def baja(s):e("s=>{const l=document.querySelector('#tlista');const q=[...l.children].find(d=>d.querySelector(s));l.scrollTop+=q.getBoundingClientRect().top-l.getBoundingClientRect().top;return 0}",s)
    def espera(c,k=600):
        for _ in range(k):
            if e(c):return
            g.wait_for_timeout(100);pasa(1)
        raise Exception('no llega: '+c)
    def dicho():return e("[...document.querySelectorAll('#meta,#manos button,#dicho,.dice')].filter(b=>b.getClientRects().length).map(b=>b.textContent).join(' | ')")
    def vista(x,c,a,pto):e("([a,b,p])=>{window.CAM=(cP,cO,up,o)=>{const q=o.pv[p];q.localToWorld(cP.set(...a));q.localToWorld(cO.set(...b));up.set(0,1,0)};return 0}",[c,a,pto]);pasa(4);foto(x);e("()=>{window.CAM=null;return 0}")
    pila=lambda N:e("N=>{const A=K.PUERTOS[N].acopios;return A[A.length>2?3:0]}",N)
    for N in ([0] if mo or en else [3,4,1,0]):
        T=e("N=>[K.PUERTOS[N].tablon.x,K.PUERTOS[N].tablon.z]",N);pon(f'p{N}',T[0],T[1]+1.5,3.1);pasa(4);g.wait_for_function('N=>K.pueblos[N].todo',arg=N,timeout=300000)
        e("N=>{const j=J_();j.reales=1400;K.co.reales=1400;if(V_())MUN.quitaNave(V_());j.barcos=[{id:'o1',tipo:'cuter',nombre:'La Yara',puerto:N,permisos:[]}];MUN.traeBarcos(j);MUN.diceBarcos(j);return 0}",N);pasa(6)
        if N:
            e("N=>{const l={1:[['ron',2],['tabaco',2],['azucar',2]],3:[['brea',3],['estopa',3]],4:[['cueros',2],['salada',2],['sebo',2]]}[N];return DI({tipo:'comercio',v:'compra',id:'o1',l})}",N);pasa(4);q=pila(N);d=3.2 if N in (3,4) else 7;pon(f'p{N}',q['x']+(-1.3 if N in(3,4) else 1.1),q['z']+.9,.8,.35,5);pasa(10);foto(f'pila_{N}');print(dicho());vista(f'pila_{N}_alto',[q['x']+d*.5,4.4 if N in (3,4) else 7,q['z']+d],[q['x'],1.9,q['z']],N);continue
        boton('tablón|board');pasa(8);foto('0_tablon');baja('.paga');foto('1_portes');baja('.genero');foto('2_genero')
        for k,i in ((1,0),(3,1),(5,3)):   # dos de vino, dos de herramienta…
            for _ in range(2):e("k=>{document.querySelectorAll('.genero li')[k].querySelectorAll('.cuenta button')[1].click();return 0}",[1,2,3][(1,3,5).index(k)])
        e("()=>{[...document.querySelectorAll('.pregunta')].at(-1).click();return 0}");pasa(1);baja('.genero');foto('3_elegido');boton('Comprar|Buy');pasa(4);foto('4_comprado');e("()=>{document.querySelector('#tcierra').click();return 0}");pasa(1)
        q=pila(0);pon('p0',q['x']+1.2,q['z']+.5,-1.9,.3,6);pasa(8);foto('5_pila');print(dicho());vista('5_pila_alto',[q['x']+8,8,q['z']-9],[q['x']+2,1.6,q['z']],0);boton('Coger|Pick|Take');pasa(8);foto('6_en_brazos');print(dicho());espera("!!K.PROPIOS.cuter_liso",900)
        e("()=>{const n=V_(),j=J_();for(let k=0;k<6;k++){if(j.carga===null){Object.assign(j,{marco:'p0',x:n.pila.x,z:n.pila.z,nivel:'cubierta',pasa:0});MUN.mensaje(j,{tipo:'carga',v:'coge'});}Object.assign(j,{marco:'vo1',x:n.F.BODEGA.x,z:n.F.BODEGA.z,nivel:'sollado',pasa:0});MUN.mensaje(j,{tipo:'carga',v:'deja'});}return 0}");pasa(3);f=e("()=>V_().F.BODEGA");pon('vo1',f['x']-.5,f['z']+.9,2.6,.45,3.4,'sollado');pasa(20);foto('7_bodega');print(dicho(),e("JSON.stringify(V_().encargo.l)"));e("()=>{const n=V_();document.querySelector('#btareas').click();return 0}");pasa(1);foto('8_lo_que_lleva');g.keyboard.press('Escape')
        e("()=>{const n=V_();MUN.zarpaPropio(n);n.puerto=1;n.fija();MUN.llegaPropio(n);return 0}");pasa(6);q=pila(1);e("()=>{const n=V_(),j=J_();for(let k=0;k<4;k++){Object.assign(j,{marco:'vo1',x:n.F.BODEGA.x,z:n.F.BODEGA.z,nivel:'sollado',pasa:0});MUN.mensaje(j,{tipo:'carga',v:'coge'});Object.assign(j,{marco:'p1',x:n.pila.x,z:n.pila.z,nivel:'cubierta',pasa:0});MUN.mensaje(j,{tipo:'carga',v:'deja'});}return 0}");pasa(1)
        T=e("[K.PUERTOS[1].tablon.x,K.PUERTOS[1].tablon.z]");pon('p1',T[0],T[1]+1.5,3.1);pasa(6);g.wait_for_function('K.pueblos[1].todo',timeout=300000);pon('p1',q['x']+1.1,q['z']+1,.8,.35,6);pasa(10);foto('9_vendiendo');print(dicho());pon('p1',T[0],T[1]+1.5,3.1);pasa(4);boton('tablón|board');pasa(6);baja('.contitulo');foto('a_quedan');e("()=>{document.querySelector('#tcierra').click();return 0}")
        e("()=>{const n=V_(),j=J_();while(n.encargo){Object.assign(j,{marco:'vo1',x:n.F.BODEGA.x,z:n.F.BODEGA.z,nivel:'sollado',pasa:0});MUN.mensaje(j,{tipo:'carga',v:'coge'});Object.assign(j,{marco:'p1',x:n.pila.x,z:n.pila.z,nivel:'cubierta',pasa:0});MUN.mensaje(j,{tipo:'carga',v:'deja'});}return 0}");pasa(3);foto('b_cuenta')
    print('errores',g.errores);b.close()
