# Dos barcos que se dan, dentro del juego. PAGINA=…/v900.html python3 pruebas/choques.py [movil] -> capt/ch_<p|m>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p'
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&flota&calidad='+('baja&tactil' if mo else 'media'),mo);e=g.evaluate;t=[500.]
    e("()=>{window.MUN=K.red.mundo;window.PASO=MUN.m_paso;MUN.m_paso=()=>{};window.J_=()=>[...MUN.gente.values()].find(j=>j.id===K.co.yo);return 0}")
    def pasa(k,dt=.05,ver=False):
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],not ver and i<k-1])
    def foto(x):pasa(1,.03);g.wait_for_timeout(120);pasa(1,.03);g.screenshot(path=f'capt/ch_{n}_{x}.jpg',quality=90,type='jpeg');print(x,e("()=>['f0','f1'].map(i=>{const n=MUN.naves.get(i),c=K.co.naves.get(i);return [n.fase,n.b.x|0,n.b.z|0,+n.b.v.toFixed(1),+n.b.rumbo.toFixed(2),c&&c.b.x|0]}).concat([[J_().marco,J_().caido-MUN.hora]]).join(' / ')"),flush=True)
    def camara(f):e("f=>{window.CAM=f?eval(f):null;return 0}",f)
    # los puertos, sin los barcos de adorno: desde lo alto
    for i in range(0 if 'choque' in sys.argv else 5):
        e("i=>{const P=K.PUERTOS[i],y=J_();K.al({tipo:'sitio',marco:'p'+i,x:0,z:60,nivel:'cubierta',y:1.7});Object.assign(y,{marco:'p'+i,x:0,z:60,nivel:'cubierta',alto:{m:'p'+i,x:0,z:60,y:1.7}});return 0}",i);pasa(3)
        try:g.wait_for_function('i=>K.pueblos[i]?.todo',arg=i,timeout=200000)
        except Exception as x:print('puerto',i,str(x)[:80])
        camara("(cP,cO,up,o)=>{const q=o.pv[%d].grupo||o.pv[%d];q.localToWorld(cP.set(30,95,290));q.localToWorld(cO.set(-20,0,60));up.set(0,1,0)}"%(i,i));pasa(6);foto(f'puerto{i}');camara(None)
    # el choque: La Golondrina contra la Santa Inés
    e("""()=>{const a=MUN.naves.get('f0'),b=MUN.naves.get('f1'),P=K.PUERTOS[0],w=(x,z)=>({x:P.x+Math.cos(P.rumbo)*x+Math.sin(P.rumbo)*z,z:P.z-Math.sin(P.rumbo)*x+Math.cos(P.rumbo)*z});MUN.atiende=()=>{};for(const [n,q,r,v] of [[a,w(-22,424),P.rumbo+Math.PI/2,7],[b,w(46,424),P.rumbo,1]]){n.amarras={proa:false,popa:false};n.rec=null;n.ruta.pon([]);Object.assign(n.b,q,{rumbo:r,v,w:0});n.lejos=true;n.ap.mayor=n.ap.foques=1;n.ap.vueltas=3;n.anc.estado='arriba';n.timon='atada';n.atadaCon=0;n.sola=0;n.pon('mar')}b.ap.mayor=b.ap.foques=0;const j=J_();j.nave='f0';a.cuadrilla.add(j.id);Object.assign(j,{marco:'f0',x:.6,z:-3,nivel:'cubierta',alto:null,pasa:0});K.al({tipo:'sitio',marco:'f0',x:.6,z:-3,nivel:'cubierta'});return 0}""")
    for _ in range(0):
        pasa(1,.02);g.wait_for_timeout(250)
        if e("!!K.PROPIOS.balandra||true"):break
    g.wait_for_timeout(6000);pasa(2)
    alto="(cP,cO,up,o)=>{const a=MUN.naves.get('f0').b,b=MUN.naves.get('f1').b;const x=(a.x+b.x)/2,z=(a.z+b.z)/2;cP.set(x+22,26,z+34);cO.set(x,2,z);up.set(0,1,0)}"
    camara(alto);foto('1_antes')
    for k in range(2,9):pasa(18 if k<7 else 50);foto(f'{k}_choque')
    # quien embiste con la caña en la mano: el aviso y, en el papel de la paga, su línea
    e("()=>{const n=MUN.naves.get('f0'),j=J_();n.timon=j.id;n.cana_={id:j.id,t:MUN.hora};j.tEmb=-99;MUN.culpaDe(n,null);return 0}");pasa(2);print('incidentes',e("JSON.stringify(MUN.naves.get('f0').inc)"))
    camara(None);pasa(1);foto('9_cubierta');print('errores',g.errores[:5]);b.close()
