# El daño, jugado: la bala, el agujero por fuera y por dentro, la vía de agua y su tapón, los heridos y el barco a pique. PAGINA=file://…/Bajo%20el%20fuego.html python3 pruebas/dano.py prefijo ancho alto calidad [parte…]
import sys,os;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from playwright.sync_api import sync_playwright
os.environ.setdefault('PAGINA','file://'+os.path.abspath('Bajo el fuego.html').replace(' ','%20'))
pre=sys.argv[1];W,H,cal=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];mo=W<H;PT=sys.argv[5:];mal=0
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+cal+('&tactil' if mo else '')+('&barco='+os.environ['BARCO'] if os.environ.get('BARCO') else ''),mo);e=g.evaluate;e(JS);e("delete MUN.m_paso;0");t=[500.];hay=lambda x:not PT or x in PT
    def pasa(s,dt=.05):
        k=max(1,round(s/dt));t0=t[0];t[0]+=k*dt;e('([d,t,k])=>{for(let i=1;i<=k;i++){window.MUDO=i<k;K.cuadro(d,t+i*d)}window.MUDO=0;return 0}',[dt,t0,k])
    def foto(x,s=0,dt=.05):
        if s:pasa(s,dt)
        g.screenshot(path=f'{pre}_{x}.jpg',quality=90,type='jpeg');print(x,e("[K.pos.marco,K.pos.nivel,+K.pos.x.toFixed(1),+K.pos.z.toFixed(1),K.acciones().map(q=>q.t).join('|'),document.querySelector('#meta')?.textContent,document.querySelector('#dice')?.textContent.slice(0,90),'agua '+K.agua.toFixed(2),'her '+K.heri,K.E.tri,K.E.lla]"),[x[:150] for x in g.errores[:2]],flush=True)
    def ok(c,q):
        global mal
        mal+=not c;print('  bien' if c else '  MAL ',q,flush=True)
    def haz(x):
        for i in range(12):
            if e("x=>{const a=K.acciones().find(q=>q.t.startsWith(x));if(a)a.f();return !!a}",x):return True
            pasa(.2)
        ok(False,'no sale «'+x+'»: '+str(e("K.acciones().map(q=>q.t)")));return False
    # cámara fija en las medidas del barco
    cam=lambda *q:e("q=>{window.CAM=q.length<6?null:(P,O,up)=>{const g=K.propio.grupo;P.set(q[0],q[1],q[2]);g.localToWorld(P);O.set(q[3],q[4],q[5]);g.localToWorld(O);up.set(0,1,0)};return 0}",list(q))
    ve=lambda x,z,niv='cubierta',a=0,b_=.3,d=4,gi=0:e(f"VE(DANO_().n.id,{x},{z},{a},{b_},{d},'{niv}',{gi});0")
    e("window.DANO_=()=>K.DANO;0")
    for i in range(300):
        pasa(.1,.1)
        if e("!!K.DANO?.e&&!!K.co.naves.get(K.DANO.e.id)?.vista&&!!K.act"):break
        g.wait_for_timeout(300)
    e("K.DANO.t.inmune=1e12;YO().inmune=1e12;0");pasa(2)
    n=lambda x:e("(()=>{const n=K.DANO.n;return "+x+"})()")
    if hay('costado'):
        foto('01_pagina',1);e("document.querySelector('#pdano').style.visibility='hidden';0");cam(6.6,1.7,2.6,2.6,.7,.1);pasa(.3)
        e("K.DANO.tira({y:.62,z:.3,v:200});0");t1=0
        for i in range(60):
            pasa(.02,.02)
            if n("n.dn.length"):break
        for i in range(6):foto(f'02_pega{i}',.03 if i<2 else .1 if i<4 else .3,.02)
        foto('03_agujero',2.5);cam(4.1,1.0,.75,2.75,.62,.2);foto('03b_cerca',.2)
        h=e("K.DANO.n.dn[0]");print(h);ok(h and h['e']==1,'agujero')
        e("K.co.naves.get(K.DANO.n.id);0")
    e("document.querySelector('#pdano').style.visibility='hidden';0")
    if hay('dentro'):
        if not n("n.dn.length"):
            e("K.DANO.tira({y:.62,z:.3,v:200});0");pasa(1.5)
        ve(0,-.6,'sollado',.6,.3,2.2,.6);pasa(1);foto('04_dentro',.5);h=e("K.DANO.n.dn[0]");cam(h['x']-1.3,h['y']+.15,h['z']-.7,h['x'],h['y'],h['z']);foto('04b_dentro',.3)
        cam(0,1.2,-1.6,h['x']*.8,.3,h['z']);e("K.DANO.tira({y:.5,z:1.4,v:180});0")
        k0=n("n.dn.length")
        for i in range(60):
            pasa(.02,.02)
            if n("n.dn.length")>k0:break
        for i in range(5):foto(f'05_revienta{i}',.03 if i<2 else .12,.02)
        cam()
    if hay('sellado'):
        e("K.DANO.va();0");pasa(1);e("K.DANO.t.inmune=1e12;YO().inmune=1e12;0")
        for y,z in((.6,-3),(.5,0),(-.3,2),(.8,3.5),(1.9,1)):e(f"K.DANO.tira({{y:{y},z:{z},v:180}});0");pasa(1.2)
        e("K.DANO.n.dn.forEach(h=>{h.p=1});MUN.cambio(K.DANO.n);0");pasa(1);r=e('''(()=>{const B=K.dano.barcos.get(K.propio);let ab=0,mas=0,np=0,rev=0;const mira=g=>{np++;const P=g.attributes.position,m=new Map(),k=i=>[P.getX(i),P.getY(i),P.getZ(i)].map(v=>Math.round(v*1e5)).join();for(let i=0;i<P.count;i+=3){const q=[k(i),k(i+1),k(i+2)];if(q[0]===q[1]||q[1]===q[2]||q[0]===q[2])continue;for(let j=0;j<3;j++){const a=q[j],b=q[(j+1)%3],s=a<b?a+'|'+b:b+'|'+a,w=m.get(s)||[0,0];w[a<b?0:1]++;m.set(s,w)}}for(const [a,b] of m.values()){if(a!==b)ab++;if(a+b>2)mas++}};for(const H of B.H){mira(H.bor.geometry);if(H.tap)mira(H.tap.geometry)}B.tro.forEach(t=>mira(t.geometry));return [np,ab,mas,B.H.length]})()''');print('mallas, aristas abiertas o mal vueltas, compartidas de más, agujeros',r);ok(r[1]==0,'selladas')
    if hay('cubierta'):
        e("K.DANO.va();0");pasa(1);e("K.DANO.t.inmune=1e12;YO().inmune=1e12;0");e("K.C.a=K.C.da=2.3;K.C.b=K.C.db=.3;K.C.d=5.5;0");pasa(.5)
        for k,(y,z) in enumerate(((.5,'K.pos.z+1.6'),(.5,'K.pos.z-1.9'))):
            k0=n("n.dn.length");e(f"K.DANO.tira({{y:{y}+K.propio.V.F.cubiertaY(1.5,K.pos.z),z:{z},v:200}});0")
            for i in range(60):
                pasa(.02,.02)
                if n("n.dn.length")>k0:break
            for i in range(5):foto(f'18_borda{k}{i}',.04 if i<2 else .14,.02)
        print('corte, ms:',e("K.dano.ms"));foto('18c_despues',2);cam(.2,3.3,.6,2.9,2.2,3.4);foto('18d_borda',.3);cam(7.5,2.6,5.5,2.6,1.6,1.5);foto('18e_fuera',.3);cam()
        e("K.DANO.va();0");pasa(1);e("K.DANO.t.inmune=1e12;YO().inmune=1e12;0");cam(13,3.5,8,1,1,-.5);e("K.DANO.O[3][1]();0");g.wait_for_timeout(2300)
        for i in range(10):foto(f'19_andanada{i}',.12,.03)
        foto('19b_final',2.5);cam()
        # el que dispara, visto desde a bordo: su humo
        cam(1.2,4.3,-3.4,25,2.2,0);pasa(.5);e("K.DANO.tira({y:.6,z:1,v:200});0")
        for i in range(4):foto(f'20_humo{i}',.06 if i<2 else .5,.02)
        cam()
    if hay('agua'):
        e("K.DANO.va();0");pasa(1);e("K.DANO.t.inmune=1e12;YO().inmune=1e12;0");ve(.5,0,'sollado',.6,.3,2.4,1.2);pasa(1)
        e("K.DANO.tira({y:-.35,z:.6,v:150});0");pasa(1.5);h=e("K.DANO.n.dn.find(h=>h.e)");print(h);ok(h['y']<0,'bajo el agua');foto('06_via',2);cam(h['x']-1.7,h['y']+.55,h['z']-1.0,h['x']-.4,h['y']-.1,h['z']);foto('06b_chorro',.4);foto('06c_chorro',.13);cam()
        a0=n("n.agua");pasa(10,.1);print('agua',a0,n("n.agua"));foto('06d_nivel');cam(h['x']-1.55,h['y']+.75,h['z']+.9,h['x']-.35,h['y']-.25,h['z']);foto('06e_lado',.3);foto('06f_lado',.1);cam()
        e(f"VE(DANO_().n.id,{h['x']-.95},{h['z']},.6,.35,2.4,'sollado',1.4);0");pasa(.5);ok('Taponar el agujero' in e("K.acciones().map(q=>q.t)"),str(e("K.acciones().map(q=>q.t)")));haz('Taponar');
        foto('07_clava0',.8);cam(h['x']-.95,h['y']+1.15,h['z']-1.35,h['x']-.45,h['y']+.1,h['z'])
        for i in range(2):foto(f'07_clava{i+1}',.3)
        cam(h['x']-.75,h['y']+.5,h['z']+1.25,h['x']-.4,h['y']+.05,h['z'])
        for i in range(2,8):foto(f'07_clava{i+1}',.2)
        cam()
        pasa(3);ok(n("n.dn.every(h=>h.p||!h.e)"),'taponado');cam(h['x']-1.1,h['y']+.35,h['z']-.6,h['x'],h['y'],h['z']);foto('08_tapon',.5);cam(4.6,.9,1.6,2.6,-.1,.6);foto('08b_tapon_fuera',.5);cam()
    if hay('herido'):
        # el compañero, en cubierta despejada; la cámara, mirándolos de cerca
        def mira(q,l=2.9,a=.9,al=1.5,cada=None):e(f"window.CAM=(P,O,up)=>{{const q={q},g=K.propio.grupo,y=K.propio.V.F.cubiertaY(q.x,q.z);P.set(q.x+Math.sin({a})*{l},y+{al},q.z+Math.cos({a})*{l});g.localToWorld(P);O.set(q.x,y+.55,q.z);g.localToWorld(O);up.set(0,1,0)}};0")
        e("K.DANO.va();0");pasa(1);e("YO().inmune=1e12;K.DANO.t.inmune=0;0");ve(1.45,1.9,'cubierta',2.5,.35,4.5,.4);e("(()=>{const c=K.DANO.t,w=K.F.anda({x:.95,z:3.0,nivel:'cubierta'},0,0);Object.assign(c,{x:w.x,z:w.z,giro:1.57,toca:true});return 0})()");pasa(1);mira("K.DANO.t",3.3,-1.9);e("MUN.hiere(K.DANO.t,[-1,0,0]);0");print(e("[K.DANO.t.x,K.DANO.t.z,K.DANO.t.giro]"))
        for i in range(5):foto(f'09_cae{i}',.22)
        foto('09b_tendido',1.5)
        ok(e("K.acciones().some(q=>q.t.startsWith('Levantar'))"),'levantar: '+str(e("K.acciones().map(q=>q.t)")));haz('Levantar')
        for i in range(8):foto(f'10_levanta{i}',.7)
        ok(e("K.DANO.t.herido===1&&!K.DANO.t.abatido"),'en pie y herido')
        mira("K.pos",3.3,-1.9);e("K.DANO.t.inmune=1e12;YO().inmune=0;MUN.hiere(YO(),[-1,0,0]);0");foto('11_yo',.5);foto('11b_yo',2);ok(e("K.heri")==2,'yo en el suelo');x0=e("[K.pos.x,K.pos.z]");g.keyboard.down('w');pasa(1);g.keyboard.up('w');ok(x0==e("[K.pos.x,K.pos.z]"),'no se anda desde el suelo');e("window.CAM=null;K.C.a=K.C.da=-2.2;K.C.b=K.C.db=.45;K.C.d=4;0");foto('11c_normal',.6)
        mira("K.pos",3.3,-1.9);e("(()=>{const t=K.DANO.t,j=YO(),w=K.F.anda({x:j.x-.1,z:j.z+.95,nivel:'cubierta'},0,0);t.x=w.x;t.z=w.z;t.giro=Math.atan2(j.x-t.x,j.z-t.z);t.toca=true;t.caido=0;MUN.m_levanta(t,{id:j.id});return 0})()");foto('12_me_levanta',1.2);pasa(4);ok(e("K.heri")==1,'en pie');foto('13_cojea0',.2);e("K.C.a=K.C.da=3.14;0");g.keyboard.down('w')
        for i in range(5):foto(f'13_cojea{i+1}',.25)
        g.keyboard.up('w');e("window.CAM=null;0");foto('14_herido',1.5)
        e("(()=>{const j=YO();j.reales=20;VE('p0',-4.1,-9.7,3.3,.18,5.5);return 0})()");pasa(1.5);ok(e("K.acciones().some(q=>q.t.startsWith('Que te vea'))"),'cirujano: '+str(e("K.acciones().map(q=>q.t)")));foto('15_cirujano');haz('Que te vea');pasa(1);ok(e("K.heri")==0 and e("YO().reales")==14,'curado, 14 reales');foto('15b_curado',1)
    if hay('pique'):
        e("K.DANO.va();0");pasa(1);e("K.DANO.t.inmune=1e12;YO().inmune=1e12;0");e("K.DANO.n.agua=.97;MUN.cambio(K.DANO.n);K.DANO.tira({y:-.35,z:.6,v:150});K.DANO.tira({y:-.4,z:-1.4,v:150});0");cam(16,6,-10,0,2,0)
        pasa(2);print('hun',n("n.hun"));foto('16_pique0',3);e("window.PN=K.co.naves.get(K.DANO.n.id);window.CAM=(P,O,up)=>{const q=PN.b;window.PQ={x:q.x,z:q.z};P.set(PQ.x+21,8,PQ.z-12);O.set(PQ.x,3,PQ.z);up.set(0,1,0)};0")
        for i in range(10):foto(f'16_pique{i+1}',2.2)
        pasa(4);print(e("K.pos.marco"));e("window.CAM=null;0");foto('17_al_agua',1)
    print('errores',len(g.errores),'MAL',mal);b.close()
