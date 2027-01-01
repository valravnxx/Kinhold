# El barco de encargo en El Carenero: el trato, el aviso, el recibo, cómo crece y las tres veces que le toca a su dueño. PAGINA=http://… python3 pruebas/obra.py [movil] [ingles] [noche] [trato|crece|quilla|final] -> capt/ob_<p|m>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;en='ingles' in sys.argv;W,H=(390,844) if mo else (1280,800);n=('m' if mo else 'p')+('e' if en else '')+('n' if 'noche' in sys.argv else '');t=[500.];Q=[x for x in('trato','crece','quilla','final') if x in sys.argv] or ([] if 'faena' in sys.argv else ['trato','quilla','crece','final'])
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else '')+('&idioma=en' if en else ''),mo);e=g.evaluate
    e("()=>{window.N=3;window.MUN=K.red.mundo;MUN.m_paso=()=>{};window.J_=()=>[...MUN.gente.values()].find(j=>j.id===K.co.yo);return 0}")
    def pasa(k,dt=.1,ver=False):
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],not ver and i<k-1])
    def foto(x):pasa(1,.03);g.wait_for_timeout(120);pasa(1,.03);g.screenshot(path=f'capt/ob_{n}_{x}.jpg',quality=90,type='jpeg');print(x,flush=True)
    def pon(x,z,a,b_=.35,d=8):
        e("""([x,z,a,b,d])=>{const m='p'+N,y=K.PUERTOS[N].pueblo.alt(x,z)+1.68;K.al({tipo:'sitio',marco:m,x:x+.3,z,nivel:'cubierta',y});K.al({tipo:'sitio',marco:m,x,z,nivel:'cubierta',y});Object.assign(J_(),{marco:m,x,z,nivel:'cubierta',alto:{m,x,z,y}});K.C.a=K.C.da=a;K.C.b=K.C.db=b;K.C.d=d;K.girado(a);return 0}""",[x,z,a,b_,d])
    def boton(x):e("t=>{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent!==null&&t.split('|').some(q=>b.textContent.includes(q)));if(!b)throw Error('no hay '+t);b.click();return 0}",x)
    def espera(c,k=200):
        for _ in range(k):
            if e(c):return
            g.wait_for_timeout(150);e("([d,t])=>{window.MUDO=true;K.cuadro(d,t);return 0}",[.1,t[0]]);t[0]+=.1
        raise Exception('no llega: '+c)
    def menu():
        pon(25.3,-16.4,2.4);pasa(4);espera("[...document.querySelectorAll('#manos button')].some(b=>/astillero|shipyard/i.test(b.textContent))");boton('astillero|shipyard');pasa(2)
    def vista(x,cx,cz,y,ax,ay,az):   # la cámara donde se le diga, en medidas del puerto
        e("([a,b])=>{window.CAM=(cP,cO,up,o)=>{const q=o.pv[3];q.localToWorld(cP.set(...a));q.localToWorld(cO.set(...b));up.set(0,1,0)};return 0}",[[cx,y,cz],[ax,ay,az]]);pasa(3);foto(x);e("()=>{window.CAM=null;return 0}")
    pon(25.3,-16.4,2.4);pasa(3);g.wait_for_function('K.pueblos[N].todo',timeout=300000)
    if 'noche' in sys.argv:e("K.luz('noche');0")
    e("()=>{J_().reales=9600;K.co.reales=9600;return 0}")
    if 'trato' in Q:
        menu();foto('0_trato');boton('Encargar|Order a ship');pasa(1);foto('1_encargo');g.fill('#asobra input','La Golondrina de Yara' if mo else 'La Yara');boton('Encargarlo|Order it');pasa(2);foto('2_duda');boton('Encárguelo|anyway');pasa(2);foto('3_recibo')
    else:e("()=>{MUN.obras.push({id:'o1',clave:J_().clave||J_().id,de:'valravnx',nombre:'La Yara',barco:'cuter',t:0,q:MUN.hora,n:0});MUN.sigO=1;MUN.ticObra(true);return 0}")
    hay="!!(K.obra.foto.l.length&&K.obra.N.poste)"
    if 'quilla' in Q:
        if 'trato' in Q:boton('Poner la quilla|Lay the keel')
        else:menu();boton('Poner la quilla|Lay the keel')
        espera("K.obra.modo==='quilla'",400);pasa(10);foto('4_quilla_0');boton('Golpear|Strike');pasa(4,.05);foto('4_quilla_1');pasa(2,.05);foto('4_quilla_2');pasa(10)
        for _ in range(2):boton('Golpear|Strike');pasa(10)
        pasa(18);foto('5_puesta');pasa(80);print('modo',e("K.obra.modo"),e("MUN.obras[0].golpe"))
    elif 'trato' in Q:boton('Guardar|Keep');g.keyboard.press('Escape')
    if 'crece' in Q:
        for h in(0,50,100,140,175,200,250,299):
            e("h=>{const o=MUN.obras[0];o.q=MUN.hora;o.n=h;MUN.ticObra(true);return 0}",h);pon(22,-26,2.6,.3,10);pasa(3);espera(hay,400);pasa(6)
            vista(f'6_crece_{h:03d}',20.5,-25,5.6,33.5,1.3,-11)
            if h in(0,100,175,250):vista(f'7_lado_{h:03d}',20.,-6,3.2,34,1.,-10)
            print(h,e("[K.E.tri,K.E.lla]"),flush=True)
        vista('8_cartel',28.2,-24.6,3.2,29.1,2.7,-21.6);menu();foto('9_trato_en_obra');boton('Salir|Leave')
    if 'final' in Q:
        e("()=>{const o=MUN.obras[0];o.q=MUN.hora;o.n=300;MUN.ticObra(true);return 0}");menu();foto('a0_listo');boton('Botar|Launch');espera("K.obra.modo==='moneda'",600);pasa(10);foto('a1_moneda');boton('moneda|coin');pasa(4,.07);foto('a1_moneda_b');pasa(8);foto('a2_moneda');pasa(18);foto('a3_arbola');pasa(17);foto('a4_arbola');pasa(12);foto('a4_arbola_b');pasa(12);foto('a4_arbola_c');espera("K.obra.modo==='puntal'");pasa(10);foto('a5_puntal');boton('Golpear|Strike');pasa(4,.05);foto('a5_puntal_b')
        pasa(10)
        for _ in range(2):boton('Golpear|Strike');pasa(10)
        pasa(5);espera("K.obra.modo==='baja'")
        e('()=>{window.TB=0;const f=K.obra.cuadro.bind(K.obra);K.obra.cuadro=(dt,d,x)=>{const b=K.obra.foto.bota;if(b&&TB<1e3){TB+=dt;b.t=K.red.hora()-TB}return f(dt,d,x)};return 0}')
        for k in range(9):pasa(20 if k else 4);foto(f'b{k}_baja')
        pasa(60);print('modo',e("K.obra.modo"),e("JSON.stringify(J_().barcos)"));vista('c_cartel',27.9,-24.4,3.0,29.1,2.8,-21.6);vista('c_a_flote',20,26,5,34,2.5,44);vista('c_grada',20.5,-25,5.6,33.5,1.3,-11);menu();foto('d_trato')
    if 'faena' in sys.argv:   # trabajar en el casco con un barco en la grada: se ve uno, no dos
        e("()=>{MUN.obras[0].n=150;MUN.obras[0].q=MUN.hora;MUN.ticObra(true);return 0}");menu();boton('Poner la tabla|Hang');espera("K.astil.modo==='tabla'",400);pasa(20);e("K.astil.ayuda(false)");pasa(10);foto('f_faena');print('obra a la vista',e("K.obra.grupo.visible"));e("K.astil.sale()");pasa(3);print('y al salir',e("K.obra.grupo.visible"))
    print('errores',g.errores);b.close()
