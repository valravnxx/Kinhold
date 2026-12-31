# La tienda de ropa dentro del juego: entrar, probarse, comprar y salir. python3 pruebas/tienda.py [movil [apaisado]] [ingles] [0|1|2] -> capt/ti_<p|m|a>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;en='ingles' in sys.argv;ap='apaisado' in sys.argv;solo=[a for a in sys.argv[1:] if a.isdigit()];W,H=(844,390) if ap else (390,844) if mo else (1280,800);n=('a' if ap else 'm' if mo else 'p')+('e' if en else '');t=[500.]
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else '')+('&idioma=en' if en else ''),mo);e=g.evaluate;g.wait_for_function('K.pueblo.todo',timeout=300000);e("window.MUN=K.red.mundo;MUN.m_paso=()=>{};window.J=()=>[...MUN.gente.values()].find(j=>j.id===K.co.yo);0")
    def pasa(k,dt=.1):
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],i<k-1])
    def foto(x):pasa(12);g.wait_for_timeout(600);pasa(10);g.wait_for_timeout(100);g.screenshot(path=f'capt/ti_{n}_{x}.jpg',quality=90,type='jpeg');print(x,e("[K.co.reales,K.co.ropa.join(' '),document.querySelector('#tidice').textContent,document.querySelector('#tipaga').textContent].join(' | ')"),flush=True)
    pon="""([m,x,z,a])=>{K.al({tipo:'sitio',marco:m,x:x+.3,z,nivel:'cubierta',y:1.68});K.al({tipo:'sitio',marco:m,x,z,nivel:'cubierta',y:1.68});const j=J();Object.assign(j,{marco:m,x,z,nivel:'cubierta',alto:{m,x,z,y:1.68}});K.C.a=K.C.da=a;K.C.b=K.C.db=.7;K.C.d=6;K.girado(a);return 0}"""
    toca="t=>{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent!==null&&b.textContent.includes(t));if(!b)throw Error('no hay '+t);b.click();return 0}"
    S=e("window.TI=K.TIENDAS.map(t=>[t.x,t.z,t.giro]);TI")
    for q,(x,z,r) in enumerate(S):
        if solo and str(q) not in solo:continue
        e(pon,['p%d'%q,x,z,r+3.14159]);pasa(8)
        for _ in range(80):
            if e("[...document.querySelectorAll('#manos button')].some(b=>/Comprar ropa|Buy clothes/.test(b.textContent))"):break
            g.wait_for_timeout(300);pasa(1)
        print('dentro',e("[K.pueblo.dentro?.c.c,K.pos.x,K.pos.y,K.pos.z,K.pueblo.P?.c].join()"))
        e("J().reales=%d;K.co.reales=%d;0"%((1000,)*2 if q==0 else (3000,)*2));foto(f'{q}_mostrador');print(e("[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|')"));e(toca,'Buy clothes' if en else 'Comprar ropa');foto(f'{q}_abre')
        if en:e(toca,'Linen shirt' if q==0 else 'Slops');foto(f'{q}_prueba');e("K.vest.cierra();0");pasa(3);continue
        L=['Camisa de lino','Chaqueta de paño','Casaca de capitán','Botas altas','Anteojos'] if q==0 else ['Calzón ancho','Pañuelo de cabeza'] if q==1 else ['Pañuelo de cabeza','Calzón ancho']
        for i,k in enumerate(L):
            e(toca,k);foto(f'{q}_{i}')
            if i<2 and e("!document.querySelector('#tipaga').disabled"):e("document.querySelector('#tipaga').click();0");g.wait_for_timeout(200);foto(f'{q}_{i}b')
        e("document.querySelector('#tiayuda').click();0");foto(f'{q}_ayuda');e(toca,'Salir');foto(f'{q}_sale');print('puesto',e("K.co.ropa.join()+' '+J().as.join()"),'abierta',e("K.vest.abierto"))
    print('errores',g.errores);b.close()
