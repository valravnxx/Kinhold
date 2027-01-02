# Los cañones de tu barco: elegirlos, pintarlos, verlos a bordo y salir en flota con la Marina. PAGINA=http://… python3 pruebas/canones_propios.py [movil] [ingles] [apaisado] -> capt/ca_<n>_<toma>.jpg
import sys,json;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
A=sys.argv;mo='movil' in A;en='ingles' in A;ap='apaisado' in A;W,H=(740,340) if ap else (390,844) if mo else (1280,800);n=('a' if ap else 'm' if mo else 'p')+('e' if en else '');t=[500.]
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else '')+('&idioma=en' if en else ''),mo);e=g.evaluate
    e("()=>{window.MUN=K.red.mundo;MUN.m_paso=()=>{};window.J_=()=>[...MUN.gente.values()].find(j=>j.id===K.co.yo);window.V_=()=>MUN.naves.get('vo1');return 0}")
    def pasa(k,dt=.1):
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],i<k-1])
    def foto(x):pasa(1,.03);g.wait_for_timeout(150);pasa(1,.03);g.screenshot(path=f'capt/ca_{n}_{x}.jpg',quality=90,type='jpeg');print(x,flush=True)
    def boton(x,k=0):e("([t,k])=>{const b=[...document.querySelectorAll('button')].filter(b=>b.getClientRects().length&&t.split('|').some(q=>b.textContent.includes(q)));if(!b[k])throw Error('no hay '+t+': '+[...document.querySelectorAll('button')].filter(b=>b.getClientRects().length).map(b=>b.textContent));b[k].click();return 0}",[x,k])
    def vista(x,c,a,k=8):e("([a,b])=>{window.CAM=(cP,cO,up)=>{const q=(K.co.naves.get('vo1').vista||K.PROPIOS.cuter_liso).grupo;q.localToWorld(cP.set(...a));q.localToWorld(cO.set(...b));up.set(0,1,0)};return 0}",[c,a]);pasa(k);foto(x);e("()=>{window.CAM=null;return 0}")
    def a_bordo(x,z,nivel='cubierta'):e("([x,z,nv])=>{const n=V_(),j=J_(),y=nv==='sollado'?n.F.YP:n.F.cubiertaY(x,z);Object.assign(j,{marco:'vo1',x,z,nivel:nv,alto:null,pasa:0,carga:null});K.al({tipo:'sitio',marco:'vo1',x,z,nivel:nv,y});return 0}",[x,z,nivel]);pasa(6)
    def tablon():
        T=e("[K.PUERTOS[0].tablon.x,K.PUERTOS[0].tablon.z]");e("([x,z])=>{const q={tipo:'sitio',marco:'p0',x,z,nivel:'cubierta',y:K.PUERTOS[0].pueblo.alt(x,z)+1.68};K.al({...q,x:x+.3,z:z+1.5});K.al(q);Object.assign(J_(),{marco:'p0',x,z,nivel:'cubierta',alto:{m:'p0',x,z,y:q.y},pasa:0});K.C.a=3.1;return 0}",[T[0],T[1]+1.5]);pasa(5)
    tablon();g.wait_for_function('K.pueblos[0].todo',timeout=300000)
    e("()=>{const j=J_();j.reales=30000;K.co.reales=30000;j.barcos=[{id:'o1',tipo:'cuter',nombre:'La Yara',puerto:0,permisos:[]}];MUN.traeBarcos(j);MUN.diceBarcos(j);return 0}")
    for _ in range(900):
        t[0]+=.1;e('t=>{window.MUDO=true;K.cuadro(.1,t);return 0}',t[0]);g.wait_for_timeout(150)
        if e("!!K.PROPIOS.cuter_liso&&!!K.co.naves.get('vo1')"):break
    boton('tablón|board');pasa(4);foto('0_tablon');boton('Equiparlo|Fit it out');pasa(30);foto('1_sin_nada');boton('Aparejo de pesca|Fishing gear');pasa(20);g.wait_for_timeout(2500);pasa(20);foto('2_a_ver');boton('Comprar|Buy');pasa(10);foto('3_comprado');e("()=>{document.querySelector('#pintado .pregunta').click();return 0}");pasa(1);foto('3_ayuda');e("()=>{document.querySelector('#pintado .q').click();return 0}");pasa(14)
    en_='#pintado '
    def chip(x):e("t=>{const b=[...document.querySelectorAll('#pintado .pp button')].find(b=>b.getClientRects().length&&t.split('|').includes(b.textContent));if(!b)throw Error('no hay '+t);b.click();return 0}",x)
    def color(k):e("k=>{document.querySelectorAll('#pintado .eq .pigs button')[k].click();return 0}",k)
    def paga():e("()=>{const b=document.querySelector('#pintado .pieza:last-child .pie2 button');if(b.disabled)throw Error('no deja');b.click();return 0}")
    def abajo():e("()=>{const p=document.querySelector('#pintado .pp');p.scrollTop=9999;return 0}")
    boton('tablón|board');pasa(4);boton('Equiparlo|Fit it out');pasa(25);abajo();foto('0_panel');chip('Babor|Port');pasa(30);abajo();foto('1_babor_a_ver');paga();pasa(12);abajo();foto('2_babor_puesto');color(7);pasa(8);foto('3_cureña_a_ver');paga();pasa(8);foto('4_cureña')
    chip('Estribor|Starboard');pasa(25);chip('De a 3, largo|Long 3-pounder');chip('Bronce|Bronze');color(6);pasa(25);abajo();foto('5_estribor_a_ver');paga();pasa(8);paga();pasa(8);foto('6_estribor');print(e("JSON.stringify([J_().reales,V_().equipo,V_().canones,J_().barcos[0].equipo])"))
    e("()=>{document.querySelector('#pintado .q').click();return 0}");pasa(14)
    a_bordo(.2,-2.2);vista('7_cubierta',[0,3.6,-1.2],[0,1.9,-4.6]);vista('8_babor',[.3,2.9,-2.4],[2.1,1.95,-3.8]);vista('8_estribor',[-.3,2.9,-2.4],[-2.1,1.95,-3.8]);vista('9_fuera',[9,2.6,-9],[0,1.9,-3]);vista('9_lejos',[26,7,-20],[0,3,0])
    a_bordo(.75,-1.3,'sollado');vista('10_arcon',[.1,1.5,-.2],[1.6,.3,-1.4])
    # se choca con ellos
    a_bordo(.9,-3.7);e("()=>{K.C.a=K.C.da=-Math.PI/2;return 0}");print('choca',e("(()=>{const q={...K.pos};return [q.x,q.z]})()"))
    # al patio, y a la mar
    e("()=>{const j=J_();j.carrera.marina={gana:5,tablas:0,pierde:0,bien:5};const q={tipo:'sitio',marco:'p0',x:54,z:-4.5,nivel:'cubierta',y:K.PUERTOS[0].pueblo.alt(54,-4.5)+1.68};K.al(q);Object.assign(j,{marco:'p0',x:54,z:-4.5,nivel:'cubierta',alto:{m:'p0',x:54,z:-4.5,y:q.y},pasa:0,nave:null});return 0}");pasa(12);foto('11_patio');boton('Salir con|Sail out');pasa(6);foto('12_apuntado');boton('Zarpar ya|now');
    for _ in range(300):
        pasa(1,.1);g.wait_for_timeout(60)
        if e("!!K.cn&&!document.querySelector('#negro').classList.contains('si')"):break
    for j in range(40):pasa(1,.1);g.wait_for_timeout(50)
    print(e("JSON.stringify([...MUN.naves.values()].filter(n=>n.marina).map(n=>[n.nombre,n.F.tipo,Math.round(n.b.x),Math.round(n.b.z),!!n.dueno]))"));foto('13_mar')
    vista('14_los_dos',[14,9,-24],[0,2,20]);vista('15_cubierta',[.1,3.7,-1.0],[.2,1.9,-4.8]);vista('15_babor',[.2,2.9,-2.2],[2.1,1.9,-4.2]);vista('15_estribor',[-.2,2.9,-2.2],[-2.1,1.9,-4.2])
    e("()=>{K.pos.x=1.0;K.pos.z=-4.1;K.C.a=K.C.da=-1.6;return 0}");pasa(10);foto('16_junto_al_canon')
    for j in range(260):pasa(1,.1);g.wait_for_timeout(8)
    foto('17_combate')
    print('errores',g.errores);b.close()
