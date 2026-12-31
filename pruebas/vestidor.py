# El vestidor y cada prenda y peinado, de cerca. python3 pruebas/vestidor.py [movil]  -> capt/v_*.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1100,760);n='m' if mo else 'p'
def espera(g,k=8,t0=[500]):
    for i in range(k):t0[0]+=.05;g.evaluate('([t,m])=>{window.MUDO=m;K.cuadro(.05,t);return 0}',[t0[0],i<k-2])
    return t0[0]
def viste(g,a):
    g.evaluate('a=>{K.yoV.viste(a)}',a)
    if a[0]:g.wait_for_function('n=>K.yoV.peinado===n',arg=['','rapado','corto','revuelto','media','larga','coleta','trenza','calva'][a[0]],timeout=60000)
if __name__=='__main__':
    with sync_playwright() as p:
        b,g=abre(p,W,H,'entra&calidad=media',mo);g.wait_for_function('K.co.yo||true');g.wait_for_timeout(300);espera(g,4);print('figura',g.evaluate('K.figura'));g.evaluate('K.vest.abre();0')
        A=[[6,2,1,2,0,1,0,1,0,1,0],[2,0,0,1,2,2,1,1,1,0,0],[5,4,0,2,3,1,2,0,0,0,0],[8,6,0,1,1,1,3,1,2,1,1],[4,2,0,6,1,4,0,1,1,0,0,0,35,100,100,100,0,100,100,100,5,2,1,0,1,1,1,1,1,0]]
        for i,a in enumerate(A):
            viste(g,a);g.evaluate("a=>{localStorage.setItem('k2-aspecto',JSON.stringify(a))}",a);espera(g,30);g.screenshot(path=f'capt/v_{n}{i}.jpg',type='jpeg',quality=88)
        for h in ['Cabeza','Cuello','Camisa','Chaleco','Chaqueta','Pantalón','Pelo']:
            g.evaluate("h=>{[...document.querySelectorAll('#vhuecos button')].find(b=>b.textContent===h).click()}",h);espera(g,60);g.screenshot(path=f'capt/v_{n}_{h[:5]}.jpg',type='jpeg',quality=88)
        print('errores',g.errores);b.close()
