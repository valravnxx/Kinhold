# Las tres mesas de juego de La Galerna (San Telmo), dentro de la ciudad. python3 pruebas/mesas_telmo.py [movil] [bj|poker|dados, para sentarse a jugar: una por vez] -> capt/mt_<p|m>_<toma>.jpg
import sys,time,os;os.environ.setdefault('PAGINA','http://127.0.0.1:8099/jugar/demo/local.html');sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p'
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&flota&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);t=[500.];g.set_default_timeout(400000);e=g.evaluate
    e("window.MUDO=1;K.red.mundo.m_paso=()=>{};0");g.wait_for_function('window.K&&K.PUERTOS&&K.pos',timeout=100000);g.wait_for_timeout(3000)
    # [a, b, giro de la cámara] en medidas de la casa; d, inclinación y distancia
    e("""window.EN=(a,b)=>{const c=K.PUERTOS[5].pueblo.CASAS.find(c=>c.c==='s_taberna');return [c.x+a*c.co+b*c.si,c.z-a*c.si+b*c.co,c.ry,c.y]};
    window.AL=(a,b,g,i,d)=>{const [x,z,ry]=EN(a,b);K.luz('dia');const y=1.68+K.PUERTOS[5].pueblo.piso(x,z,K.PUERTOS[5].pueblo.alt(x,z)+.4);K.al({tipo:'sitio',marco:'p5',x:x+.5,z,nivel:'cubierta',y});K.al({tipo:'sitio',marco:'p5',x,z,nivel:'cubierta',y});K.C.a=K.C.da=ry+g;K.C.b=K.C.db=i;K.C.d=d;K.girado(ry+g);return [x,z,y]};0""")
    def pasa(k,ve=False):
        for i in range(k):t[0]+=.1;e('([t,m])=>{window.MUDO=m;K.cuadro(.1,t);return 0}',[t[0],not ve or i<k-1])
    def al(a,b_,g_,i,d):print(e('v=>AL(...v)',[a,b_,g_,i,d]))
    al(-1,-2,0,.9,7);pasa(2)
    for i in range(400):
        if e("K.pueblos[5].todo&&K.pueblos[5].repes?.hecho"):break
        g.wait_for_timeout(1000);pasa(1)
    print('cargado',i,g.errores[:5],flush=True)
    for nom,v in dict(sala=(-1,-2,0,1.0,10),bj=(-.9,-3.0,0,.75,4.5),dados=(3.0,-2.9,0,.75,4.5),poker=(8.4,-2.2,0,.8,5)).items():
        al(*v);pasa(3)
        for _ in range(60):
            if not e("K.pueblos[5].EDI.some(e=>e.est===1&&e.d<10)"):break
            g.wait_for_timeout(300);pasa(1)
        pasa(20,True);g.wait_for_timeout(100);g.screenshot(path=f'capt/mt_{n}_{nom}.jpg',quality=88,type='jpeg',timeout=180000);print(nom,e("[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|')"),e('[K.pos.x,K.pos.y,K.pos.z]'),g.errores[:3],flush=True)
    for nom,tx,v in(('bj_juega','Sentarse al b',(-.9,-3.0,0,.75,4.5)),('poker_juega','Sentarse al p',(8.4,-2.2,0,.8,5)),('dados_juega','Jugar a los d',(3.0,-2.9,0,.75,4.5))):
        if not any(a in nom for a in sys.argv[1:]):continue
        al(*v);pasa(5);e("{const j=[...K.red.mundo.gente.values()][0];Object.assign(j,{marco:'p5',nivel:'cubierta',x:K.pos.x,y:K.pos.y,z:K.pos.z})}");e("K.red.mundo.gente?.forEach(j=>j.reales=300);K.co.reales=300;0")
        e("t=>{[...document.querySelectorAll('#manos button')].find(b=>b.textContent.includes(t))?.click();return 0}",tx);pasa(10);print(nom,e("[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>b.textContent).join('|')")[:600])
        g.screenshot(path=f'capt/mt_{n}_{nom}1.jpg',quality=88,type='jpeg',timeout=180000)
        e("{const B=[...document.querySelectorAll('button')].filter(b=>b.offsetParent);(B.filter(b=>b.textContent==='Sentarse').at(-1)||{click(){}}).click()}0");pasa(140,True);g.wait_for_timeout(100);g.screenshot(path=f'capt/mt_{n}_{nom}2.jpg',quality=88,type='jpeg',timeout=180000);print(nom,e("[...document.querySelectorAll('button')].filter(b=>b.offsetParent).map(b=>b.textContent).join('|')")[:400],g.errores[:3],flush=True)
        for _ in range(3):g.keyboard.press('Escape');pasa(2)
        e("{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent&&/Levantarse|Dejarlo|Salir de la mesa/.test(b.textContent));b&&b.click()}0");pasa(30)
    b.close()
