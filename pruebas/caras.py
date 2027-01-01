# Una cara de cerca dentro del juego. CARA=1 (el número de CARAS en aspecto.js) python3 pruebas/caras.py <salida> '<[pelo…],sexo,cuerpo,barba,tono[,cabeza]>'…  -> capt/ca_<salida>_<n>_<ángulo>.jpg
import sys,json,os;os.environ.setdefault('PAGINA','http://127.0.0.1:8123/docs/jugar/demo/v99999.html');sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
CARA=os.environ.get('CARA','');ANG=json.loads(os.environ.get('ANG','[0,40,88]'));LUZ=os.environ.get('LUZ','dia');DI=float(os.environ.get('DI','1.0'));CAL=os.environ.get('CAL','media');OJOS=os.environ.get('OJOS');GIRO=float(os.environ.get('GIRO','0'))   # GIRO: grados que gira la cabeza sobre el cuerpo, como al mirar a alguien
CLIP=dict(zip(('x','y','width','height'),json.loads(os.environ.get('CLIP','[450,420,600,660]'))))
with sync_playwright() as p:
    b,g=abre(p,1500,1500,'entra&flota&calidad='+CAL);e=g.evaluate;e(f"K.luz('{LUZ}');document.querySelectorAll('.ui,#marca').forEach(e=>e.style.display='none');0");t=[402.]
    def pasa(k):
        for i in range(k):t[0]+=.05;e('([t,m])=>{window.MUDO=m;K.cuadro(.05,t);return 0}',[t[0],i<k-1])
    pasa(2)
    for n,q in enumerate(sys.argv[2:]):
        e("""q=>{const [a,s,c,b,t,cab]=JSON.parse(q);let as=K.conCuerpo(a,s,c,b,t);if(cab)as[28]=cab;as[38]="""+str(CARA or 0)+""";window.GG&&(GG.grupo.visible=false);const v=window.GG=K.creaGente(K.pv[0],as);v.siempreCerca=true;Object.assign(v.vista,{x:.2,y:1.655,z:-2.4,giro:0});K.yoV.grupo.visible=false;
        window.ANG=0;window.CAM=(P,O,up)=>{let h,E=[];GG.grupo.traverse(o=>{if(o.name==='Head'&&!h)h=o;if(o.isBone&&/^ojo/.test(o.name))E.push(o)});h.updateWorldMatrix(true,true);const H=O.clone().setFromMatrixPosition(h.matrixWorld),F=O.clone().set(0,0,0);for(const o of E)F.add(O.clone().setFromMatrixPosition(o.matrixWorld));F.multiplyScalar(1/E.length);O.copy(H);O.y=F.y-.01;const gg=K.pv[0].worldToLocal(F.clone()).sub(K.pv[0].worldToLocal(H.clone())),G0=Math.atan2(gg.x,gg.z);const g=K.pv[0],L=g.worldToLocal(O.clone()),D="""+str(DI)+""";L.x+=Math.sin(ANG+G0)*D;L.z+=Math.cos(ANG+G0)*D;L.y+=.01;P.copy(g.localToWorld(L));up.set(0,1,0)};return 0}""",q)
        for _ in range(40):
            g.wait_for_timeout(300);pasa(1)
            if e("GG.listo!==false"):break
        g.wait_for_timeout(1500)
        for i in range(8):e("()=>{GG.cuadro(.05,'quieto',0);return 0}")
        if GIRO:e("""g=>{let h,c;GG.grupo.traverse(o=>{if(o.isBone&&o.name==='Head'&&!h)h=o;if(o.isBone&&o.name==='neck'&&!c)c=o});const V=h.position.constructor,Q=h.quaternion.constructor,o=GG.cuadro;const gira=(b,a)=>{b.updateWorldMatrix(true,false);const r=new Q().setFromAxisAngle(new V(0,1,0).applyQuaternion(K.pv[0].getWorldQuaternion(new Q())),a),p=b.parent.getWorldQuaternion(new Q()),w=b.getWorldQuaternion(new Q());b.quaternion.copy(p.invert().multiply(r).multiply(w));b.updateWorldMatrix(false,true)};GG.cuadro=(...a)=>{const r=o.apply(GG,a);gira(c,g*.4);gira(h,g*.6);return r};return 0}""",GIRO*3.14159/180)
        if OJOS==str(n):e("()=>{GG.grupo.traverse(o=>{if(o.isBone&&/^parpado/.test(o.name))o.rotation.x=1.02*o.userData.cierra*Math.PI/180});return 0}")
        for a in ANG:
            e('a=>{window.ANG=a*Math.PI/180;return 0}',a);pasa(2);g.screenshot(path=f"capt/ca_{sys.argv[1]}_{n}_{a}.jpg",quality=93,type='jpeg',clip=CLIP)
    print(CARA or 'nuestra','errores',g.errores[:3]);b.close()
