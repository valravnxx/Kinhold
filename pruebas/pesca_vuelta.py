# De vuelta de la pesca y en la lonja, dentro del juego. PAGINA=http://… python3 pruebas/pesca_vuelta.py [cuter|balandra] [movil] [en] [red|sal|pesa0|pesa1|lonja0|lonja1 …] -> capt/pv_<barco>_<p|m>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from pesca import MAS
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p';B='cuter' if 'cuter' in sys.argv else 'balandra';ID='carga' if B=='cuter' else 'balandra'
MAS2="""window.VUELTA=(peces=5)=>{const n=NV(),j=YO();Object.assign(n.pe,{paso:'vuelta',vu:{red:{q:null,t0:0,sem:0,ya:0},sal:{q:null,t0:0,sem:0,ya:0},peces}});n.faenado=true;n.b.v=3;n.ap.mayor=1;n.ap.vueltas=3;n.ap.firme=1;if(n.encargo){n.encargo.p='ppp';n.encargo.n=3;n.encargo.a=0;n.encargo.l={muelle:[],bodega:[0,1,2],entregados:[]};Object.assign(n.encargo,{muelle:0,bodega:3,entregados:0})}MUN.cambio(n);const s=n.F.PESCA.cobra;VE(n.id,s.x,s.z,-1.4,.35,6);return 0};
window.PESA=(p,l)=>{const M=MUN,j=YO();if(!M.naveDe(j))PES('carga','cala');const n=NV();n.fa.clear();n.trabajo.tipo='pesca';n.trabajo.de=n.trabajo.a=p;n.puerto=p;n.fase='amarrado';n.amarras.proa=n.amarras.popa=true;n.faenado=true;n.encargo=Object.assign(n.encargo||{},{a:p,de:-9,p:l,n:l.length,l:{muelle:[],bodega:[],entregados:[...l].map((_,i)=>i)},muelle:0,bodega:0,entregados:l.length});Object.assign(n.pe,{paso:'lonja',t:-1e6,quien:null,npc:0,sem:5});n.pila;M.cambio(n);const R=K.PUERTOS[p].muelle2.romana,c=Math.cos(R.giro),s=Math.sin(R.giro);VE('p'+p,R.x+.45*c+1.5*s,R.z-.45*s+1.5*c,R.giro,.3,4.5,'cubierta',R.giro+Math.PI);return 0};0"""
def juego(p,en=False):
    b,g=abre(p,W,H,'entra&todo&calidad='+('baja' if mo else 'media')+('&tactil' if mo else '')+('&idioma=en' if en else ''),mo);g.wait_for_function('K.PROPIOS.'+B+'&&K.pueblo.todo',timeout=300000);g.t=[500.];g.evaluate(JS);g.evaluate(MAS);g.evaluate(MAS2);return b,g
def manos(g,pre='pv'):
    t=g.t;e=g.evaluate
    def pasa(s,dt=1/30,ver=False):
        k=max(1,round(s/dt))
        for i in range(0,k,20):
            m=min(20,k-i);e('([d,t,m,u])=>{for(let i=0;i<m;i++){window.MUDO=!(u&&i>=m-2);K.cuadro(d,t+d*(i+1))}return 0}',[dt,t[0],m,ver and i+m>=k]);t[0]+=dt*m
    def foto(x,s=.1):
        pasa(s,ver=True);g.wait_for_timeout(150);g.screenshot(path=f'capt/{pre}_{B}_{n}_{x}.jpg',quality=90,type='jpeg');print(x,e("[K.F.tipo,K.faPez?.modo,K.E.tri,K.E.lla,[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|'),document.querySelector('#toca')?.textContent,document.querySelector('#pesca .dice').textContent,document.querySelector('#dice')?.textContent]"),[x[:150] for x in g.errores[:2]],flush=True)
    D=lambda q,x,y:e("([t,x,y])=>{document.querySelector('#pesca').dispatchEvent(new PointerEvent('pointer'+t,{pointerId:1,clientX:x,clientY:y,bubbles:true,pointerType:'"+('touch' if mo else 'mouse')+"'}));return 0}",[q,x,y])
    return pasa,foto,D
# pesa como una persona: coge, arrastra a trozos, se pasa y vuelve. Devuelve cuánto ha tardado
def pesar(g,pasa,foto,D):
    e=g.evaluate;t0=g.t[0];k=0
    def lleva(a,b,n=10):
        D('down',*a)
        for q in range(1,n+1):D('move',a[0]+(b[0]-a[0])*q/n,a[1]+(b[1]-a[1])*q/n);pasa(1/30)
    while e("K.faPez?.fase")=='bulto' and k<6:
        a,b=e("(()=>{const V=K.faPez,o=V.L.find(o=>o.est==='espera'),p=o.m.position.clone();p.y+=.16;const q=V.RO.plato.position.clone();q.y-=.7;return[V.pant(p),V.pant(q)]})()");lleva(a,b);pasa(.2);k==0 and foto('pesa_lleva',.05);D('up',*b);pasa(1);k==0 and foto('pesa_cae',.1)
        x0=e("K.faPez.RO.x");f="(x=>{const V=K.faPez,R=V.RO,p=R.g.position.clone().set(x*Math.cos(R.a),1.70+x*Math.sin(R.a)-.12,0);return V.pant(p)})(%s)"
        w=e("K.faPez.RO.w");m=e("K.faPez.aX(%s)"%w);lleva(e(f%x0),e(f%(m+.09)),8);pasa(.5);k==0 and foto('pesa_pasado',.1);c=e(f%(m+(.02 if k%2 else -.02)))
        for q in range(8):D('move',*c);pasa(1/30)
        pasa(.9);D('up',*c);k==0 and foto('pesa_plomo',.1);pasa(1.6);print('bulto',k,'pesaba',w,'leído',e("K.faPez?.RO.x!==undefined?K.faPez.deX(K.faPez.RO.x):null"),e("K.faPez?.fase"),round(g.t[0]-t0,1),'s');k+=1
    if k:foto('pesa_fin',.3);pasa(1.5);foto('pesa_cobro',.5);print('después',e("[K.faPez?.modo??null,NV()?.pe?.paso,document.querySelector('#cobro')?.innerText]"))
if __name__=='__main__':
    q=[a for a in sys.argv[1:] if a not in('movil','cuter','balandra','en')];quiere=lambda x:not q or x in q
    with sync_playwright() as p:
        b,g=juego(p,'en' in sys.argv);e=g.evaluate;pasa,foto,D=manos(g)
        if quiere('red') or quiere('sal'):
            print(e(f"PES('{ID}','cobra')"));pasa(.5);e('VUELTA()');pasa(1);foto('vuelta',.5)
            for f in('red','sal'):
                if not quiere(f):continue
                e("K.envia({tipo:'pesca',f:'%s',v:'empieza'});0"%f);pasa(.3);g.wait_for_timeout(2500);g.wait_for_function('K.faPez?.modo',timeout=90000);foto(f+'1',1.2);foto(f+'2',2);e("document.querySelector('#pesca .info').click();0");foto(f+'_ayuda',.2);e("document.querySelector('#pesca .aok').click();0");pasa(.3);e("document.querySelector('#pesca .atras').click();0");pasa(.5);print('deja',e("[K.faPez?.modo??null,NV().pe.vu]"))
        for i in(0,1):
            if not(quiere(f'pesa{i}') or quiere(f'lonja{i}')):continue
            e("PES('carga','cala')") if not e('!!NV()') else 0;pasa(.3);e(f"PESA({i},'jjpp')");pasa(3);g.wait_for_timeout(4000);pasa(2)
            for _ in range(40):
                if not e("K.pueblos?.[%d]?.EDI?.some(e=>e.est===1&&e.d<21)"%i):break
                g.wait_for_timeout(300);pasa(.1)
            foto(f'lonja{i}',1)
            if quiere(f'pesa{i}'):e("K.envia({tipo:'pesca',f:'pesa',v:'empieza'});0");pasa(.3);foto(f'pesa{i}_1',1.5);pesar(g,pasa,foto if i==0 or mo else lambda *a:0,D)
        print([x[:300] for x in g.errores[:4]]);b.close()
