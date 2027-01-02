# Los barcos en la rada y sus lanchas. python3 pruebas/lanchas.py [movil] [puerto] -> capt/la_<p|m>_<toma>.jpg
import sys,time,os;os.environ.setdefault('PAGINA','http://127.0.0.1:8098/jugar/demo/lan.html');sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p'
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&flota&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);t=[500.];g.set_default_timeout(300000);e=g.evaluate
    e("window.MUDO=1;0");g.wait_for_function('window.K&&K.PUERTOS&&K.pos&&K.red.mundo',timeout=100000);g.wait_for_timeout(3000)
    e("window.MUN=K.red.mundo;window.YO=()=>[...MUN.gente.values()][0];window.BU=()=>{const b=[...document.querySelectorAll('#manos button')].map(b=>b.textContent);return b.join('|')};window.TOCA=t=>{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent!==null&&b.textContent.includes(t));if(!b)throw Error('no hay '+t+': '+BU());b.click();return 0};window.META=()=>document.querySelector('#meta,#objetivo,#guia')?.textContent||''")
    def pasa(s,ve=False,dt=.1):
        k=max(1,round(s/dt))
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],not ve or i<k-1])
    def foto(x):pasa(.1,True);g.wait_for_timeout(80);g.screenshot(path=f'capt/la_{n}_{x}.jpg',quality=88,type='jpeg',timeout=180000);print(x,e('BU()'),'·',e("document.querySelector('#rumbo')?.parentElement?.innerText?.slice(0,160)||''").replace('\n',' / '),g.errores[:3],flush=True)
    def cam(a,b_,d):e("([a,b,d])=>{K.C.a=K.C.da=a;K.C.b=K.C.db=b;K.C.d=d;return 0}",[a,b_,d])
    def pon(marco,x,z,y,nivel='cubierta'):e("([m,x,z,y,n])=>{const j=YO();Object.assign(j,{marco:m,x,z,nivel:n,alto:m[0]==='p'?{m,x,z,y}:null,pasa:0,credito:1,toca:true});MUN.a(j,{tipo:'sitio',marco:m,x,z,nivel:n,y});return 0}",[marco,x,z,y,nivel])
    print(e("MUN.flota.map(n=>[n.id,n.nombre,n.fase,n.puerto,n.atraque,n.bo?.est].join(' ')).join('\\n')"))
    exec(open(os.environ['GUION']).read()) if os.environ.get('GUION') else None
    b.close()
