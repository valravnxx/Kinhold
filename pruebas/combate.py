# El combate, jugado: PAGINA=file://…/Combate.html python3 pruebas/combate.py prefijo ancho alto calidad [parte…]
import sys,os,time;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from playwright.sync_api import sync_playwright
os.environ.setdefault('PAGINA','file://'+os.path.abspath('Combate.html'))
pre=sys.argv[1];W,H,cal=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];mo=W<H;PT=sys.argv[5:];mal=0
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+cal+('&tactil' if mo else ''),mo);e=g.evaluate;e(JS);t=[500.];hay=lambda x:not PT or x in PT;nf=[0]
    def pasa(s,dt=.05):
        k=max(1,round(s/dt))
        while k>0:
            q=min(k,200);t0=t[0];t[0]+=q*dt;k-=q;e('([d,t,k])=>{for(let i=1;i<=k;i++){window.MUDO=i<k;K.cuadro(d,t+i*d)}window.MUDO=0;return 0}',[dt,t0,q])
    EST="(()=>{const q=K.COMBATE,n=q.n,x=q.e;return [(MUN.hora-500).toFixed(0),K.pos.nivel,+K.pos.x.toFixed(1),+K.pos.z.toFixed(1),K.acciones().map(q=>q.t).join('|'),document.querySelector('#dice')?.textContent.slice(0,80),'d '+Math.round(Math.hypot(n.b.x-x.b.x,n.b.z-x.b.z)),'agua '+n.agua.toFixed(2)+' '+x.agua.toFixed(2),n.cm?.B.c.map(c=>c.q.join('')+(c.dentro?'':'>')+(c.cebado?'*':'')).join('/'),K.cn?.puesto?.p,K.cn?.act,K.heri,K.E.tri,K.E.lla]})()"
    def foto(x,s=0,dt=.05):
        if s:pasa(s,dt)
        g.screenshot(path=f'{pre}_{x}.jpg',quality=90,type='jpeg');print(x,e(EST),[x[:200] for x in g.errores[:2]],flush=True)
    def ok(c,q):
        global mal
        mal+=not c;print('  bien' if c else '  MAL ',q,flush=True)
    def haz(x,n=12):
        for i in range(n):
            if e("x=>{const a=K.acciones().find(q=>q.t.startsWith(x));if(a)a.f();return !!a}",x):return True
            pasa(.2)
        ok(False,'no sale «'+x+'»: '+str(e("K.acciones().map(q=>q.t)")));return False
    cam=lambda *q:e("q=>{window.CAM=q.length<6?null:(P,O,up)=>{const g=K.propio.grupo;P.set(q[0],q[1],q[2]);g.localToWorld(P);O.set(q[3],q[4],q[5]);g.localToWorld(O);up.set(0,1,0)};return 0}",list(q))
    ve=lambda x,z,niv='cubierta',a=0,b_=.3,d=4,gi=0:e(f"VE(K.COMBATE.n.id,{x},{z},{a},{b_},{d},'{niv}',{gi});0")
    for i in range(300):
        pasa(.1,.1)
        if e("!!K.COMBATE?.e&&!!K.co.naves.get(K.COMBATE.e.id)?.vista&&!!K.act&&!!K.cn&&K.cn.gente.size>0"):break
        g.wait_for_timeout(300)
    exec(open(os.path.join('pruebas','combate_partes.py')).read())
    print('errores',g.errores[:5],'mal',mal);b.close()
sys.exit(1 if mal or g.errores else 0)
