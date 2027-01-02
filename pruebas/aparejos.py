# Equipar tu barco y pescar con él: el panel, lo que se ve a bordo, la carta con los caladeros, echar la red, la bodega y el tablón. PAGINA=http://… python3 pruebas/aparejos.py [movil] [ingles] [apaisado] -> capt/eq_<n>_<toma>.jpg
import sys,json;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
A=sys.argv;mo='movil' in A;en='ingles' in A;ap='apaisado' in A;W,H=(740,340) if ap else (390,844) if mo else (1280,800);n=('a' if ap else 'm' if mo else 'p')+('e' if en else '');t=[500.]
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else '')+('&idioma=en' if en else ''),mo);e=g.evaluate
    e("()=>{window.MUN=K.red.mundo;MUN.m_paso=()=>{};window.J_=()=>[...MUN.gente.values()].find(j=>j.id===K.co.yo);window.V_=()=>MUN.naves.get('vo1');return 0}")
    def pasa(k,dt=.1):
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],i<k-1])
    def foto(x):pasa(1,.03);g.wait_for_timeout(150);pasa(1,.03);g.screenshot(path=f'capt/eq_{n}_{x}.jpg',quality=90,type='jpeg');print(x,flush=True)
    def boton(x,k=0):e("([t,k])=>{const b=[...document.querySelectorAll('button')].filter(b=>b.getClientRects().length&&t.split('|').some(q=>b.textContent.includes(q)));if(!b[k])throw Error('no hay '+t+': '+[...document.querySelectorAll('button')].filter(b=>b.getClientRects().length).map(b=>b.textContent));b[k].click();return 0}",[x,k])
    def vista(x,c,a,k=8):e("([a,b])=>{window.CAM=(cP,cO,up)=>{const q=(K.co.naves.get('vo1').vista||K.PROPIOS.cuter_liso).grupo;q.localToWorld(cP.set(...a));q.localToWorld(cO.set(...b));up.set(0,1,0)};return 0}",[c,a]);pasa(k);foto(x);e("()=>{window.CAM=null;return 0}")
    def a_bordo(x,z,nivel='cubierta'):e("([x,z,nv])=>{const n=V_(),j=J_(),y=nv==='sollado'?n.F.YP:n.F.cubiertaY(x,z);Object.assign(j,{marco:'vo1',x,z,nivel:nv,alto:null,pasa:0,carga:null});K.al({tipo:'sitio',marco:'vo1',x,z,nivel:nv,y});return 0}",[x,z,nivel]);pasa(6)
    def tablon():
        T=e("[K.PUERTOS[0].tablon.x,K.PUERTOS[0].tablon.z]");e("([x,z])=>{const q={tipo:'sitio',marco:'p0',x,z,nivel:'cubierta',y:K.PUERTOS[0].pueblo.alt(x,z)+1.68};K.al({...q,x:x+.3,z:z+1.5});K.al(q);Object.assign(J_(),{marco:'p0',x,z,nivel:'cubierta',alto:{m:'p0',x,z,y:q.y},pasa:0});K.C.a=3.1;return 0}",[T[0],T[1]+1.5]);pasa(5)
    tablon();g.wait_for_function('K.pueblos[0].todo',timeout=300000)
    e("()=>{const j=J_();j.reales=3000;K.co.reales=3000;j.barcos=[{id:'o1',tipo:'cuter',nombre:'La Yara',puerto:0,permisos:[]}];MUN.traeBarcos(j);MUN.diceBarcos(j);return 0}")
    for _ in range(900):
        t[0]+=.1;e('t=>{window.MUDO=true;K.cuadro(.1,t);return 0}',t[0]);g.wait_for_timeout(150)
        if e("!!K.PROPIOS.cuter_liso&&!!K.co.naves.get('vo1')"):break
    boton('tablón|board');pasa(4);foto('0_tablon');boton('Equiparlo|Fit it out');pasa(30);foto('1_sin_nada');boton('Aparejo de pesca|Fishing gear');pasa(20);g.wait_for_timeout(2500);pasa(20);foto('2_a_ver');boton('Comprar|Buy');pasa(10);foto('3_comprado');e("()=>{document.querySelector('#pintado .pregunta').click();return 0}");pasa(1);foto('3_ayuda');e("()=>{document.querySelector('#pintado .q').click();return 0}");pasa(14)
    print(e("JSON.stringify([J_().reales,V_().equipo,K.co.naves.get('vo1').l.equipo])"));boton('tablón|board');pasa(6);e("()=>{const l=document.querySelector('#tlista');l.scrollTop=0;return 0}");pasa(1);foto('4_no_cabe');e("()=>{document.querySelector('#tcierra').click();return 0}");pasa(3)
    vista('5_proa',[3.4,4.3,7.2],[0,1.9,3.8]);a_bordo(.6,-7.0);K="K.co.naves.get('vo1').l"
    e("()=>{document.querySelectorAll('#manos button');return 0}");vista('5_a_bordo',[.2,3.5,2.6],[1.6,1.75,3.9]);vista('5_boya',[-.2,3.3,2.9],[-1.6,1.9,4.0])
    # la carta
    a_bordo(.3,-6.6);e("()=>{const c=K.carta;if(!c)throw Error('sin carta');c.abre([]);return 0}");pasa(2);foto('6_carta');g.wait_for_timeout(1500);r=e("(()=>{const q=K.carta.aPantalla({x:-5430,z:-7560});return q})()");g.mouse.click(r[0],r[1]);pasa(2);foto('6_carta_marcada');print(e("JSON.stringify(K.carta.puntos)"));e("()=>{K.carta.cierra();return 0}")
    # en el caladero
    e("()=>{const n=V_();n.sueltaAmarra('popa');n.sueltaAmarra('proa');return 0}");pasa(4);e("()=>{const n=V_();n.ruta.pon([]);n.rs=9e9;n.amarras={proa:false,popa:false};n.pon('mar');Object.assign(n.b,{x:-5400,z:-7500,rumbo:.4,v:1});n.lejos=true;n.pairo=true;n.timon=null;n.ma.cana=false;return 0}");pasa(20);a_bordo(.62,-7.0);pasa(10);foto('7_echa_la_red');boton('Echar la red|Shoot the net');pasa(10);foto('8_calar');boton('Calar la red|Set the net')
    for _ in range(60):
        pasa(2);g.wait_for_timeout(200)
        if e("!!K.faPez?.modo"):break
    pasa(5);foto('9_faena');e("()=>{K.envia({tipo:'pesca',v:'deja'});return 0}");pasa(2);e("()=>{document.querySelector('#pesca .atras').click();return 0}");pasa(4)
    e("()=>{const n=V_();n.pe.npc=MUN.hora-1;return 0}");pasa(4);e("()=>{const n=V_();n.pe.t=9999;return 0}");pasa(4);e("()=>{const n=V_();n.pe.npc=MUN.hora-1;return 0}");pasa(6);print(e("JSON.stringify([V_().pe?.paso,V_().encargo?.p,V_().encargo?.l,V_().ruta.p])"));g.wait_for_timeout(2500)
    a_bordo(.74,.46,'sollado');pasa(20);foto('10_bodega');vista('11_bodega_cerca',[.15,1.5,.9],[1.5,.45,.45],12)
    print('errores',g.errores);b.close()
