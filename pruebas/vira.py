# El buey se suelta y da la vuelta en el muelle. CASO=carga|descarga|descarga_b|almacen PUERTO=0|1 python3 pruebas/vira.py fotos t1 t2 … | video salida.mp4 [camara]
import sys,os,subprocess;sys.path.insert(0,'pruebas')
src=open('pruebas/pesada.py').read();JS=src.split('JS="""')[1].split('"""')[0]
from foto import abre
from playwright.sync_api import sync_playwright
modo=sys.argv[1];PT=os.environ.get('PUERTO','0');CASO={'carga':"CR.b==='urca'&&CR.modo==='sube'&&CR.est==='costado'&&!CR.l.length",'descarga':"CR.k==='du'&&CR.s>60",'descarga_b':"CR.k==='db'&&CR.s>64",'almacen':"CR.est==='gira'"}[os.environ.get('CASO','carga')]
CAMS={'gira':"(P,O,t)=>{const k=Math.max(0,Math.min(1,(t-12)/22)),u=k*k*(3-2*k),q=VI(t),x=(q.carro.x+q.buey.x+q.bo.x)/3*.5,z=(q.carro.z*1.4+q.buey.z+q.bo.z)/3.4;const Z=PV.z-.4+(z-PV.z)*.35;const f=t>PV.T?CR.z-PV.Z1:0;P.set(7.2,5.4,Z+4.2-9.2*u+f);O.set(x*.6+.2,2.15,Z-.3*u+f*.9)}",'lado':"(P,O)=>{P.set(8.5,7.2,38.5);O.set(-.2,2.1,44.3)}",'borde':"(P,O,t)=>{const q=VI(t);P.set(q.carro.x+2.6,2.9,q.carro.z-2.2);O.set(q.carro.x+.7,1.7,q.carro.z)}",'plomo':"(P,O,t)=>{const q=VI(t);P.set(q.carro.x+.9,6.5,q.carro.z+.01);O.set(q.carro.x+.9,1.3,q.carro.z)}",'yugo':"(P,O,t)=>{const q=VI(t);P.set(q.buey.x+3,3.3,q.buey.z+Math.cos(q.buey.giro)*2.2);O.set(q.buey.x,2.2,q.buey.z+Math.cos(q.buey.giro)*.5)}",'cerca':"(P,O,t)=>{const q=VI(t),x=(q.carro.x+q.buey.x+2*q.bo.x)/4,z=(q.carro.z+q.buey.z+2*q.bo.z)/4;P.set(x+4.8,4.3,z+3.6);O.set(x,2.3,z)}",'mar':"(P,O,t)=>{P.set(4.6,5.2,55);O.set(0,2.2,45)}",'banda':"(P,O,t)=>{const q=VI(t),e=PV.e*(t>27?1:-1)*0+PV.e;const b=q.bo;P.set(b.x+(t>27?-e:e)*2.6+.2,3.5,b.z+2.6);O.set(b.x,2.35,b.z)}",'frente':"(P,O,t)=>{const b=VI(t).bo;P.set(b.x+Math.sin(b.giro)*3.2+.9,3.1,b.z+Math.cos(b.giro)*3.2+.4);O.set(b.x,2.2,b.z)}",'sitio':"(P,O,t)=>{P.set(PV.x+2,8,PV.z+10);O.set(PV.x-1,1.6,PV.z)}",'largo':"(P,O,t)=>{P.set(.8,5.6,36.6);O.set(0,1.9,45)}",'alto':"(P,O,t)=>{P.set(2,15,44);O.set(0,1.3,43.9)}"}
with sync_playwright() as p:
    W,H=(960,600) if modo=='fotos' else (800,450)
    b,g=abre(p,W,H,'entra&es&flota&todo&calidad=baja',False);e=g.evaluate;e(JS)
    print(e("(()=>{window.CR=M.carretas["+PT+"];corre(()=>"+CASO+",6000);return [CR.est,CR.b,CR.x,CR.z,T]})()"),flush=True)
    e("pon('p"+PT+"',"+("-20,-8" if "gira" in CASO else "-1.6,34")+")");e("cam(0,.5,6)")
    for _ in range(300):
        e("av(1)");g.wait_for_timeout(250)
        if e("K.pes.lista&&K.pueblo.todo"):break
    e("av(10)")
    for _ in range(4000):
        e("av(1)")
        if e("CR.est==='vira'"):break
    print(e("[CR.est,JSON.stringify(CR.vi),T]"),flush=True)
    e("""(()=>{const pu=K.pv[0],B=o=>{let x0=1e9,x1=-1e9,z0=1e9,z1=-1e9,n=0;o.traverse(q=>{if(!q.isMesh)return;n+=(q.geometry.index?q.geometry.index.count:0)/3*(q.count||1);q.geometry.computeBoundingSphere();const c=q.geometry.boundingSphere,v=c.center.clone();q.localToWorld(v);pu.worldToLocal(v);x0=Math.min(x0,v.x-c.radius);x1=Math.max(x1,v.x+c.radius);z0=Math.min(z0,v.z-c.radius);z1=Math.max(z1,v.z+c.radius)});return [Math.round(n),x0|0,x1|0,z0|0,z1|0]};window.LE=[];const r=[];const baja=o=>{for(const c of o.children){const b=B(c);if(b[0]<1500)continue;if(b[4]<34){LE.push(c);continue}if(c.children.length&&!c.isMesh&&b[3]<30)baja(c);else r.push([c.name,...b])}};baja(pu);return [LE.length,r.slice(0,30)]})()""");e("window.ESCONDE=()=>LE.forEach(c=>{c.visible=false});0")
    def cam(n):e("(async()=>{window.CF="+CAMS[n]+";window.CAM=(P,O,up)=>{const g=K.pv[K.puerto];CF(P,O,T-V0);g.localToWorld(P);g.localToWorld(O);up.set(0,1,0)};return 0})()")
    e("window.V0=CR.vi.t;window.PV={...CR.vi};window.CZ=null;PV.T=K.vira.T?.(PV)??50.2;PV.Z1=PV.z-1.15;window.VI=t=>K.vira(Math.max(0,t),PV);0")
    e("[...document.body.children].forEach(q=>{if(q.tagName!=='CANVAS')q.style.visibility='hidden'});0")
    if modo=='fotos':
        for a in sys.argv[2:]:
            n,t=a.split('@') if '@' in a else ('lado',a);cam(n);e("t=>{while(T-V0<t)av(1);window.MUDO=0;ESCONDE();K.cuadro(.0001,T);return 0}",float(t));g.wait_for_timeout(60);g.screenshot(path=f'capt/vi_{n}_{t}.jpg',quality=88,type='jpeg',timeout=120000);print(n,t,e("(()=>{const C=K.pes.C,V=C.carro.position.constructor,a=C.yugo.getWorldPosition(new V()),b=C.buey.grupo.localToWorld(C.buey.cuello.clone());return [C.vi?.bo.que,a.distanceTo(b).toFixed(2),C.buey.cuello.z.toFixed(2),C.yugo.parent===C.carro].join()})()"),g.errores[:2],flush=True)
    else:
        e("document.querySelectorAll('.ui,#marca,#charla,#dicho').forEach(q=>q.style.visibility='hidden');[...document.body.children].forEach(q=>{if(q.tagName!=='CANVAS')q.style.visibility='hidden'});0")
        cam(sys.argv[3] if len(sys.argv)>3 else 'lado');F=15;ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(F),'-c:v','mjpeg','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','19',sys.argv[2]],stdin=subprocess.PIPE);d=float(sys.argv[4]) if len(sys.argv)>4 else 56
        for k in range(int(d*F)):
            e("d=>{T+=d;window.MUDO=0;ESCONDE();K.cuadro(d,T);return 0}",1/F);ff.stdin.write(g.screenshot(type='jpeg',quality=92,timeout=120000))
            if k%120==0:print(k,flush=True)
        ff.stdin.close();ff.wait();print('fin',g.errores[:3])
    b.close()
