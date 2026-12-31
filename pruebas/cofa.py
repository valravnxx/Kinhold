# Capturas de la subida a la cofa, dentro del juego. python3 pruebas/cofa.py vistas.json prefijo ancho alto calidad
# cada vista: { b: barco, fase, h | nivel+x,z, lado, va (velocidad con signo), cam: [da, db, d] o p/o/f (cámara fija en el barco) }
import sys,json;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
V=json.load(open(sys.argv[1]));pre=sys.argv[2];W,H,cal=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+cal,movil=W<H);e=g.evaluate;e("window.HORA=undefined;window.MARCHA=1;window.T=500;0");e("document.querySelectorAll('.ui,#marca').forEach(q=>q.style.visibility=location.search.includes('conui')?'':'hidden')") if '--sinui' in sys.argv else 0
    e("window.av=(n,d=.05)=>{window.MUDO=1;for(let i=0;i<n;i++){window.T+=d;K.cuadro(d,window.T)}window.MUDO=0}");ant=None
    for n,v in V.items():
        q=(v['b'],v.get('fase','mar'),v.get('lado',-1))
        if q!=ant:
            e("window.CAM=null;K.tec.clear();0");e("([b,f,l])=>{const M=K.red.mundo,j=[...M.gente.values()].find(j=>j.id===K.co.yo);K.abordo(M,j,b,f,l);M.a(j,{tipo:'sitio',marco:j.marco,x:j.x,z:j.z,nivel:j.nivel});av(4)}",list(q));g.wait_for_function("b=>!!K.PROPIOS[b]",arg=q[0],timeout=180000);e("av(30)");ant=q
        e("h=>K.luz(h)",v.get('hora','dia'));e("a=>{const y=K.yoV;y.viste(a)}",v['as']) if 'as' in v else 0
        # colocar
        e("""v=>{const M=K.red.mundo,j=[...M.gente.values()].find(j=>j.id===K.co.yo),J=K.F.JARCIA,l=v.lado||-1;K.sube=null;K.tec.clear();if(v.h!==undefined){const h=v.h<0?J.L+v.h:v.h,s=J.sitio(h,l);Object.assign(j,{x:s.x,z:s.z,nivel:'jarcia',alto:{m:j.marco,x:s.x,z:s.z,y:h}});Object.assign(K.pos,{x:s.x,z:s.z,nivel:'jarcia',h});K.sube={paso:'x',lado:l,a:h}}else{const q=v.nivel==='cofa'&&v.x===undefined?J.arriba(l):{x:v.x,z:v.z};Object.assign(j,{...q,nivel:v.nivel||'cubierta',alto:null});Object.assign(K.pos,{...q,nivel:v.nivel||'cubierta',h:undefined})}
          if(v.p){window.CAM=(P,O,up,k)=>{const r=v.rel?[K.yoV.vista.x,K.yoV.vista.y,K.yoV.vista.z]:[0,0,0],s=v.rel?l:1;k.local(k.propio.grupo,r[0]+s*v.p[0],r[1]+v.p[1],r[2]+v.p[2],P);k.local(k.propio.grupo,r[0]+s*v.o[0],r[1]+v.o[1],r[2]+v.o[2],O);K.cam.fov=v.f||45;K.cam.updateProjectionMatrix()}}else{window.CAM=null;const c=v.cam||[1,.3,6];K.C.a=K.C.da=c[0];K.C.b=K.C.db=c[1];K.C.d=c[2]}}""",v)
        e("n=>av(n)",v.get('n',14))
        if v.get('js'):e(v['js'])
        e("av(1);K.cuadro(.0001,window.T)");g.screenshot(path=f'{pre}_{n}.jpg',quality=88,type='jpeg',timeout=120000);print(n,e("K.pos.nivel+' h '+(K.pos.h??0).toFixed?.(2)+' '+K.pos.x.toFixed(2)+','+K.pos.z.toFixed(2)+' dist '+K.cam.position.distanceTo(K.yoV.grupo.getWorldPosition(new K.cam.position.constructor())).toFixed(1)+' tri '+K.E.tri+' '+K.acciones().map(q=>q.t).join('|')"),flush=True)
    print(g.errores[:4]);b.close()
