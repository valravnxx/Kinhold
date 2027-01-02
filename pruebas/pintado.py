# Pintar tu barco: el panel, cada parte de cerca, el barco pintado a 20, 100 y 700 m, y cuatro libreas. PAGINA=http://… python3 pruebas/pintado.py [movil] [ingles] -> capt/pt_<p|m>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
A=sys.argv;mo='movil' in A;en='ingles' in A;ap='apaisado' in A;W,H=(740,340) if ap else (390,844) if mo else (1280,800);n=('a' if ap else 'm' if mo else 'p')+('e' if en else '');t=[500.]
LIB={'negra':dict(costado='ocre:pura',franja='humo:pura',amura='humo:pura',dentro='almagre:pura',portas='ocre:pura',popa='ocre:clara',regala='humo:clara'),'azul':dict(costado='albayalde:pura',franja='prusia:pura',amura='prusia:pura',dentro='almagre:clara',portas='albayalde:pura',popa='bermellon:pura',regala='ocre:pura'),'verde':dict(costado='cardenillo:oscura',franja='ocre:pura',amura='cardenillo:pura',dentro='ocre:clara',portas='bermellon:pura',popa='ocre:pura',regala='sombra:oscura')}
import json
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else '')+('&idioma=en' if en else ''),mo);e=g.evaluate
    e("()=>{window.MUN=K.red.mundo;MUN.m_paso=()=>{};window.J_=()=>[...MUN.gente.values()].find(j=>j.id===K.co.yo);window.V_=()=>MUN.naves.get('vo1');return 0}")
    def pasa(k,dt=.1):
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],i<k-1])
    def foto(x):pasa(1,.03);g.wait_for_timeout(150);pasa(1,.03);g.screenshot(path=f'capt/pt_{n}_{x}.jpg',quality=90,type='jpeg');print(x,flush=True)
    def boton(x,k=0):e("([t,k])=>{const b=[...document.querySelectorAll('button')].filter(b=>b.getClientRects().length&&t.split('|').some(q=>b.textContent.includes(q)));if(!b[k])throw Error('no hay '+t);b[k].click();return 0}",[x,k])
    def vista(x,c,a):e("([a,b])=>{window.CAM=(cP,cO,up,o)=>{const q=(K.co.naves.get('vo1').vista||K.PROPIOS.cuter_liso).grupo;q.localToWorld(cP.set(...a));q.localToWorld(cO.set(...b));cP.y=Math.max(cP.y,1);up.set(0,1,0)};return 0}",[c,a]);pasa(5);foto(x);e("()=>{window.CAM=null;return 0}")
    T=e("[K.PUERTOS[0].tablon.x,K.PUERTOS[0].tablon.z]");e("([x,z])=>{const q={tipo:'sitio',marco:'p0',x,z,nivel:'cubierta',y:K.PUERTOS[0].pueblo.alt(x,z)+1.68};K.al({...q,x:x+.3,z:z+1.5});K.al(q);Object.assign(J_(),{marco:'p0',x,z,nivel:'cubierta',alto:{m:'p0',x,z,y:q.y},pasa:0});K.C.a=3.1;return 0}",[T[0],T[1]+1.5]);pasa(4);g.wait_for_function('K.pueblos[0].todo',timeout=300000)
    e("()=>{const j=J_();j.reales=1400;K.co.reales=1400;j.barcos=[{id:'o1',tipo:'cuter',nombre:'La Yara',puerto:0,permisos:[]}];MUN.traeBarcos(j);MUN.diceBarcos(j);return 0}")
    for _ in range(900):
        t[0]+=.1;e('t=>{window.MUDO=true;K.cuadro(.1,t);return 0}',t[0]);g.wait_for_timeout(150)
        if e("!!K.PROPIOS.cuter_liso&&!!K.co.naves.get('vo1')"):break
    print('barco');boton('tablón|board');pasa(4);foto('0_tablon');boton('Pintarlo|Paint it');pasa(30);foto('1_sin_pintar')
    Z=['costado','franja','amura','dentro','portas','popa','regala'];li=lambda k:e("k=>{document.querySelectorAll('#pintado .zona')[k].click();return 0}",k);PG=['']+['almagre','ocre','sombra','humo','tverde','albayalde','anil','cardenillo','bermellon','prusia'];MZ=['clara','pura','oscura']
    def pinta(l):
        for i,z in enumerate(Z):a,m=l[z].split(':');li(i);e("k=>{document.querySelectorAll('#pintado .pig')[k].click();return 0}",PG.index(a));e("k=>{document.querySelectorAll('#pintado .mez')[k].click();return 0}",MZ.index(m))
    solo='solo' in A
    pinta(LIB['negra'])
    for i,z in enumerate(Z):
        if not solo or z=='dentro':li(i);pasa(30);foto('2_'+z)
    e("()=>{document.querySelector('#pintado .pregunta').click();return 0}");pasa(1);foto('3_ayuda');e("()=>{document.querySelector('#pintado .pregunta').click();document.querySelector('#pintado .pag').click();return 0}");pasa(4);foto('4_pagado');e("()=>{document.querySelector('#pintado .q').click();return 0}");pasa(12);print(e("[...document.querySelectorAll('button')].filter(b=>b.getClientRects().length).map(b=>b.textContent).join('|')"));boton('tablón|board');pasa(4);boton('Pintarlo|Paint it');pasa(30);foto('4_otro_dia');print(e("JSON.stringify([J_().reales,V_().pinta])"))
    # el nombre en la popa y las velas
    def uno(z,pg,m=1):li(z);e("k=>{document.querySelectorAll('#pintado .pig')[k].click();return 0}",pg);e("k=>{document.querySelectorAll('#pintado .mez')[k].click();return 0}",m)
    if 'nombre' in A or not solo:
        e("()=>{J_().reales=K.co.reales=30000;return 0}")
        for nm,pg,x in (('La Yara',11,'oro'),('Nuestra Señora del Mar',6,'blanco'),('Intrépido',9,'rojo')):e("t=>{const k=K.co.naves.get('vo1');k.l.nombre=t;V_().nombre=t;return 0}",nm);uno(7,pg);pasa(30);foto('8_nombre_'+x)
        for pg,m,x in ((1,1,'almagre'),(4,1,'negra'),(10,0,'azul')):uno(8,pg,m);pasa(45);foto('9_velas_'+x)
        vista('9_velas_lejos',[14,9,44],[0,6,0]);vista('8_popa_20m',[9,4,-26],[0,2,-8]);vista('8_popa_32m',[14,5,-37],[0,2,-8]);vista('8_popa_cerca',[.9,2.6,-11.2],[0,2.2,-8.4]);vista('8_popa_lado',[4.5,2.4,-11],[.3,2.1,-8.4])
        if 'nombre' in A:e("()=>{document.querySelector('#pintado .pag').click();return 0}");pasa(4);print(e("JSON.stringify([J_().reales,V_().pinta])"))
    for k in (() if solo else ('azul','verde')):
        e("()=>{J_().reales=K.co.reales=30000;return 0}");pinta(LIB[k]);li(0);pasa(30);foto('5_'+k);li(5);pasa(30);foto('5_'+k+'_popa')
    e("()=>{document.querySelector('#pintado .des').click();document.querySelector('#pintado .q').click();return 0}");pasa(5);foto('6_fuera')
    if not mo and not en:   # el de otro, en Cala Garza, en sus tres niveles
        e("q=>{MUN.guardados.set('clave-Bea',{nombre:'Bea',reales:9,puerto:1,barcos:[{id:'o2',tipo:'cuter',nombre:'El Loro',puerto:1,pinta:q}]});MUN.entra({nombre:'Bea',clave:'clave-Bea',envia(){}});const T=K.PUERTOS[1].tablon,q2={tipo:'sitio',marco:'p1',x:T.x,z:T.z+1.5,nivel:'cubierta'};q2.y=K.PUERTOS[1].pueblo.alt(q2.x,q2.z)+1.68;K.al({...q2,x:q2.x+.3});K.al(q2);Object.assign(J_(),{marco:'p1',x:q2.x,z:q2.z,nivel:'cubierta',alto:null,pasa:0});return 0}",{**LIB['azul'],'nombre':'oro:pura','velas':'bermellon:pura'});pasa(20);g.wait_for_function('K.pueblos[1].todo',timeout=300000);pasa(4)
        for i,d in ((0,14),(1,14),(2,14),(1,110),(2,520)):
            e("([i,d])=>{window.CAM=(cP,cO,up)=>{const v=K.co.naves.get('vo2').vista||K.PROPIOS.cuter_liso,q=v.grupo;for(let k=0;k<3;k++)q.children[k].visible=k===i;q.localToWorld(cP.set(-d*.9,3+d*.05,-d*.45));q.localToWorld(cO.set(0,2.2,0));cP.y=Math.max(cP.y,1);up.set(0,1,0)};return 0}",[i,d]);pasa(5);foto(f'7_nivel{i}_{d}m')
    # cambiar de barco y volver no lo despinta; y al irse suelta lo suyo
    print('sigue pintado',e("()=>{const v=K.PROPIOS.cuter_liso;v.tinta(null);return v.pintables.every(o=>o.geometry===o.userData.pintada)}"))
    print('errores',g.errores);b.close()
