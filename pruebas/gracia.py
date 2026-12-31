# Las faenas nuevas de cerca. python3 pruebas/gracia.py [nombre…] -> capt/g_<nombre>.jpg (cuatro momentos cada una)
import sys,io;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
from PIL import Image
PON="""window.BARCO=()=>{const M=K.red.mundo,j=[...M.gente.values()][0];if(!j.nave){const p=[j.marco,j.x,j.z];Object.assign(j,{marco:'p0',x:-4.4,z:-10.1});M.mensaje(j,{tipo:'toma',id:M.tablon.l[0].find(o=>o.tipo==='carga').id});[j.marco,j.x,j.z]=p}return M.naveDe(j)};window.PON=(marco,x,z,nivel,giro=0)=>{const M=K.red.mundo,j=[...M.gente.values()][0],n=BARCO();if(j.fa){n.acaba(j.fa,false);j.fa=null}Object.assign(j,{marco:marco==='b'?n.id:marco,x,z,nivel,caido:0,inmune:0,pasa:0});j.toca=true;M.cambio(n);K.al({tipo:'faena',f:null});K.al({tipo:'nave',l:n.lento()});K.al({tipo:'sitio',marco:j.marco,x:x+2,z,nivel});K.al({tipo:'sitio',marco:j.marco,x,z,nivel});K.girado(giro);j.giro=giro;return 0};
window.OTRO=(marco,x,z,nivel,giro)=>{const M=K.red.mundo,j=[...M.gente.values()][0],n=M.naveDe(j);let o=M.gente.get('jo');if(!o){o=M.entra({nombre:'Yara',clave:null,envia:()=>{},aspecto:window.ASP||[7,3,0,1,1,0,1,1,0,1,0]});M.gente.delete(o.id);const w=M.naves.get(o.nave);M.quitaNave(w);K.al({tipo:'sale',id:o.id});o.id='jo';M.gente.set('jo',o);n.invitados.add('jo')}if(o.fa){n.acaba(o.fa,false);o.fa=null}Object.assign(o,{marco:marco==='b'?n.id:marco,x,z,nivel,giro,caido:0,inmune:0,pasa:0,carga:null,anim:'quieto',toca:true});K.al({tipo:'entra',j:M.fotoJ(o)});return 0};
window.N=()=>{const M=K.red.mundo;return BARCO()};window.ENC=(o)=>{const n=N();o=Object.assign({muelle:4,bodega:0},o);const e={de:0,a:1,que:'x',p:'bbbb',n:4,ya:'',ay:9,ad:9,l:{muelle:[],bodega:[],entregados:[]},muelle:0,bodega:0,entregados:0};for(let i=0;i<4;i++){const d=i<o.bodega?'bodega':'muelle';e.l[d].push(i);e[d]++}n.encargo=e;n.sueltos=[];K.red.mundo.cambio(n);return 0};
window.FASE=(f,am)=>{const n=N();n.ma.cola=[];n.fase=f;n.puerto=0;n.atraque=0;n.lejos=true;if(f==='amarrado'||f==='arrima')n.fija();else{n.b.x=-6000;n.b.z=-7600}n.amarras={proa:!!am,popa:!!am};n.tArrima=-9999;n.ap.mayor=0;n.ap.foques=0;K.red.mundo.cambio(n);return 0};
document.querySelectorAll('.ui,#marca').forEach(e=>e.style.visibility='');
window.CERCA=(x,y,z,ox,oy,oz)=>{window.CAM=x===undefined?null:(P,O,up,h)=>{const g=K.pos.marco==='barco'?K.propio.grupo:K.pv[K.puerto];P.set(x,y,z);g.localToWorld(P);O.set(ox,oy,oz);g.localToWorld(O);up.set(0,1,0)};return 0};0"""
W,H=(390,844) if 'movil' in sys.argv else (640,520)
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('alta' if 'alta' in sys.argv else 'baja')+('&tactil' if W<400 else ''),W<400);g.wait_for_timeout(300);t=[500.];e=g.evaluate;e(PON)
    def pasa(n=1,dt=.05):
        for _ in range(n):t[0]+=dt;e('([t,d])=>K.cuadro(d,t)',[t[0],dt])
    def foto():return Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90)))
    def hoja(q,I):o=Image.new('RGB',(W*len(I),H));[o.paste(i,(W*k,0)) for k,i in enumerate(I)];o.save(f'capt/{"gc" if "cuerpos" in sys.argv else "gd" if "cuerpos2" in sys.argv else "g"}_{q}.jpg',quality=88);print(q,e('[K.faena&&K.faena.tipo,K.pos,K.cargado,K.caido]'),g.errores[:2],flush=True)
    pasa(6)
    # con «cuerpos»: una mujer de 1,57 y un gigante de 2,00; con «cuerpos2», al revés
    if 'cuerpos' in sys.argv or 'cuerpos2' in sys.argv:
        r=['K.conCuerpo([7,2,1,2,1,1,0,1,0,0,0],1,1)','K.conCuerpo([3,5,0,1,2,1,2,1,2,0,0],0,6)','K.conCuerpo([5,4,0,2,0,2,2,1,2,0,0],1,4)','K.conCuerpo([2,2,0,2,3,1,1,1,0,0,0],0,1)'];r=r[:2] if 'cuerpos' in sys.argv else r[2:]
        e(f"K.yoV.viste({r[0]});window.ASP={r[1]};0");g.wait_for_function('K.yoV.peinado',timeout=60000)
    def lanzar():
        e("FASE('amarrado',1);ENC({});PON('p0',-32.1,-11,'cubierta')");pasa(6);e("K.envia({tipo:'carga',v:'coge'});0");pasa(4);e("PON('p0',1.6,49.2,'cubierta',Math.PI/2);K.C.a=K.C.da=Math.PI/2;K.C.d=4.5;0");e("OTRO('b',-.7,1.2,'cubierta',-Math.PI/2)");pasa(12);I=[];e("K.apunta();0");pasa(13);I.append(foto());e("K.suelta_();0");pasa(4);I.append(foto());pasa(9);I.append(foto());pasa(14);I.append(foto());return I
    def tumba():
        e("FASE('amarrado',1);ENC({});PON('p0',-.2,44,'cubierta',Math.PI);K.C.a=K.C.da=2.2;K.C.d=3.6;0");pasa(10);e("(()=>{const n=N(),M=K.red.mundo;n.encargo.muelle--;const s=n.encargo;n.sueltos.push(new (Object.getPrototypeOf(M.sueltaBarril({marco:'p0',nivel:'cubierta',x:-.2,z:47,id:'zz',giro:0,carga:n.id},n,0,-3.4,.6)).constructor)('b99','p0','cubierta',9,0,0));n.sueltos.pop();return 0})()");I=[]
        for k in (13,4,5,20):pasa(k);I.append(foto())
        return I
    def caida():
        e("CERCA();PON('p0',-.2,44,'cubierta',0);CERCA(2.4,2.7,45.2,-.2,2.3,43.8)");pasa(8);e("(()=>{const M=K.red.mundo,j=[...M.gente.values()][0];j.inmune=0;M.tumba(j);return 0})()");I=[]
        for k in (3,4,6,20):pasa(k);I.append(foto())
        e("CERCA()");return I
    def trinca():
        e("FASE('amarrado',1);ENC({muelle:0,bodega:4});PON('b',.74,.46,'sollado',Math.PI/2)");pasa(8);e("K.envia({tipo:'faena',f:'trinca'});0");pasa(24);I=[foto()]
        for k in range(12):
            e("(()=>{const m=document.querySelector('#nodo').style.transform.match(/-?[\\d.]+/g).map(Number),c=document.querySelector('#lienzo');c.setPointerCapture=()=>{};c.dispatchEvent(new PointerEvent('pointerdown',{pointerId:4,clientX:m[0],clientY:m[1]}));return 0})()");pasa(3)
            if k in(1,5):I.append(foto())
        I.append(foto());e("document.querySelector('#rematar').click();0");pasa(20);I.append(foto());return I
    def rueda():
        e("FASE('mar');ENC({muelle:0,bodega:2});PON('b',-.4,1.6,'sollado',1.2);K.C.a=K.C.da=.9;K.C.d=4;(()=>{const M=K.red.mundo,n=N();M.tiempo={de:'temporal',a:'temporal',t:-999};K.al({tipo:'mar',tiempo:M.tiempo});const j=[...M.gente.values()][0];n.trinca=3;for(const [x,z] of [[.7,.9],[.2,2.6]]){const q=M.sueltaBarril({marco:n.id,nivel:'sollado',x,z,id:'zz',giro:0,carga:n.id},n,-1.2,.3,.4)}return 0})()");I=[]
        for k in (14,16,16,16):pasa(k);I.append(foto())
        return I
    def bomba():
        e("FASE('mar');(()=>{const M=K.red.mundo;M.tiempo={de:'brisa',a:'brisa',t:-999};K.al({tipo:'mar',tiempo:M.tiempo});N().agua=.5;return 0})();PON('b',.62,1.12,'sollado',0);OTRO('b',.6,2.94,'sollado',Math.PI)");pasa(8);e("K.envia({tipo:'faena',f:'bomba'});(()=>{const M=K.red.mundo;M.mensaje(M.gente.get('jo'),{tipo:'faena',f:'bomba'});return 0})()");pasa(26);I=[]
        def da(n):
            for _ in range(n):e("(()=>{const M=K.red.mundo,n=N(),j=n.turno?M.gente.get('jo'):[...M.gente.values()][0];M.mensaje(j,{tipo:'tira',n:.3});return 0})()");pasa(1)
        da(9);I.append(foto());da(7);I.append(foto());e("N().hastaPez=.01;0");da(4);e("N().atasco=.01;0");da(9);I.append(foto());pasa(12);I.append(foto());e("K.red.mundo.todos({tipo:'chorro',nave:N().id});0");pasa(10);I.append(foto());e("N().acaba([...N().fa.values()][0]);0");return I
    def pez():
        e("FASE('mar');N().agua=.02;PON('b',-.35,1.3,'sollado',1);CERCA(-1.6,.55,1.0,-.55,-.5,1.7)");pasa(10);I=[]
        e("K.al({tipo:'pez',nave:N().id});0")
        for k in (6,8,10,8):pasa(k);I.append(foto())
        e("CERCA()");return I
    def leva():
        e("FASE('mar');PON('b',-1.02,5.15,'cubierta',1.2);OTRO('b',1.02,5.15,'cubierta',-1.2);Object.assign(N().anc,{estado:'fondo',cabo:30,prof:9,x:N().b.x,z:N().b.z+20});0");pasa(8);e("K.envia({tipo:'faena',f:'leva'});(()=>{const M=K.red.mundo;M.mensaje(M.gente.get('jo'),{tipo:'faena',f:'leva'});return 0})()");pasa(24);I=[]
        for q in range(2):
            for _ in range(160):
                if e("K.act.tenso")==q:break
                if q:e("K.tira(.03);0")
                pasa(1)
            if q==0:
                for _ in range(5):e("K.tira(.12);0");pasa(1)
            I.append(foto())
        e("(()=>{const M=K.red.mundo;M.mensaje(M.gente.get('jo'),{tipo:'da',si:false});K.envia({tipo:'da',si:false});return 0})()")
        for _ in range(200):
            pasa(1)
            if e("K.caido>0||K.red.mundo.gente.get('jo').caido>K.red.mundo.hora"):break
        pasa(5);I.append(foto());pasa(12);I.append(foto());return I
    def cabo():
        e("FASE('arrima');(()=>{N().amarras.popa=true;N().encargo=null;return 0})();PON('b',-.95,6.7,'cubierta',-1.15)");pasa(8);e("K.envia({tipo:'faena',f:'lanza'});0");pasa(24);I=[foto()]
        for k in range(26):
            e("K.faena&&(K.faena.w+=.42);0");pasa(1)
            if k in(16,20):I.append(foto())
        e("(()=>{const f=K.faena;f.f=.43;f.d=0;return 0})()")
        r=e("(()=>{const n=N(),j=[...K.red.mundo.gente.values()][0];for(let f=.05;f<1;f+=.01)for(let d=-.6;d<.6;d+=.03){j.fa.vuela=-1;const r=n.lanzo(j.fa,f,d);if(r.gorro){K.faena.vuela=0;K.faena.f=f;K.faena.d=d;return [f,d]}}})()");print(r);pasa(10);I.append(foto());pasa(16);I.append(foto());e("K.envia({tipo:'deja'});PON('b',-1.2,5.6,'cubierta',-1.2);K.C.a=K.C.da=1.9;K.C.d=2.6;K.C.b=K.C.db=.15;0");pasa(12);I.append(foto());return I
    def mozo():
        e("CERCA();FASE('amarrado',1);PON('p0',-.6,60.5,'cubierta',1);CERCA(2.6,3.5,62.4,1.3,3.2,61.5)");pasa(10);I=[foto()];e("(()=>{const h=K.mozos[0].gorro,w=h.getWorldPosition(new (K.pos.constructor===Object?K.cam.position.constructor:Object)());window.CAM=(P,O,up)=>{O.copy(w);P.copy(w);P.x+=.55;P.y+=.22;P.z+=.5;up.set(0,1,0)};return 0})()");pasa(2);I.append(foto());e("CERCA()");return I
    L=dict(lanzar=lanzar,tumba=tumba,caida=caida,trinca=trinca,rueda=rueda,bomba=bomba,pez=pez,leva=leva,cabo=cabo,mozo=mozo)
    for q in ([a for a in sys.argv[1:] if a in L] or L):hoja(q,L[q]())
    b.close()
