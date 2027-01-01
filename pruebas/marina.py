# La instrucción de la Marina dentro del juego: la primera lección entera. PAGINA=http://… python3 pruebas/marina.py [movil] -> capt/ma_<p|m>_<toma>.jpg
import sys,os;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,780) if mo else (1000,600);n='m' if mo else 'p';t=[500.]
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);e=g.evaluate;g.wait_for_function('K.pueblo.todo',timeout=300000)
    def pasa(k,dt=.05,mu=False):
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.HORA=t;window.MUDO=m;window.BOT&&BOT();K.cuadro(d,t);return 0}',[dt,t[0],mu or i<k-1])
    def foto(x):g.screenshot(path=f'capt/ma_{n}_{x}.jpg',quality=90,type='jpeg')
    e("""()=>{K.luz('dia');const x=54.4,z=-6.2,j=K.red.yo;j.x=x;j.z=z;j.alto=null;j.ropa=[...j.ropa,'sable:0'];j.as=j.as.slice();j.as[36]=1;j.as[37]=0;K.red.mundo.saluda(j);for(const u of [2,0])K.al({tipo:'sitio',marco:'p0',x:x+u,z,nivel:'cubierta',y:1.6});K.C.a=K.C.da=2.3;K.C.b=K.C.db=.35;K.C.d=7;K.girado(-1.2);return 0}""")
    for _ in range(120):
        if e('K.esgrima.lista'):break
        g.wait_for_timeout(250);pasa(1)
    g.wait_for_timeout(5000);pasa(20);foto('patio');print(e("[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|')"),e('K.esgrima.aqui'))
    e("K.C.a=K.C.da=.1;K.C.d=8;0");pasa(20);foto('armero')
    e("K.esgrima.abre();0");pasa(3);foto('menu');e("document.querySelector('#eva').click();0");pasa(30);foto('va')
    k=0
    while e("K.esgrima.est")!='juego' and k<400:k+=1;pasa(1,.05,True)
    pasa(12);foto('saludo')
    e("""()=>{let r=0;window.BOT=()=>{const E=K.esgrima,P=E.P;if(!P||E.est!=='juego')return;const i=K.red.mundo.duelos[1].as.indexOf(K.co.yo),m=E.mando,a=P.p[i],o=P.p[1-i],d=Math.hypot(a.x-o.x,a.z-o.z);r++;m.frente=d>1.6?1:0;m.g=['prepara','rapido'].includes(o.est)}}""")
    f=0;h=0
    for _ in range(900):
        pasa(1,.05,True);q=e("(()=>{const l=K.red.mundo.duelos[1].lec;return [l?.h[0]||0,K.esgrima.est,K.esgrima.P?.p.map(p=>p.est).join()||'']})()")
        if 'rapido' in q[2] and f<3:f+=1;pasa(1);foto(f'pelea{f}')
        if q[0]>h:h=q[0];pasa(1);foto(f'cuenta{h}')
        if q[1]!='juego':break
    pasa(6);foto('fin');print(h,q,g.errores[:3]);b.close()
