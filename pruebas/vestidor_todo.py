# El vestidor con el armario lleno: los huecos nuevos y la ropa de capitán. python3 pruebas/vestidor_todo.py [movil] -> capt/vt_<p|m>_<hueco>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from vestidor import espera
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1100,760);n='m' if mo else 'p'
IDS='raida raido_largo camisa_lino calzon_ancho calzon_fino largo calzon zapatos zapato_basto bota_alta guantes chaleco_marinero chupa_larga chaqueta_pano casaca_capitan panuelo_lunares tricornio sombrero_ancho gorro_lana panuelo_cabeza medias_punto parche_ojo anteojos panuelo_boca'.split()
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);g.wait_for_timeout(300);espera(g,4)
    g.evaluate("i=>{K.co.ropa=i.flatMap(q=>[0,1,2,3,4,5].map(m=>q+':'+m));K.red.yo&&(K.red.yo.ropa=K.co.ropa);K.vest.abre();return 0}",IDS)
    t=[]
    for h,op in [('Abrigo',2),('Chaleco',2),('Pantalón',4),('Medias',1),('Calzado',3),('Ojos',1),('Boca',1)]:
        g.evaluate("h=>{[...document.querySelectorAll('#vhuecos button')].find(b=>b.textContent===h).click()}",h);espera(g,2);g.evaluate("k=>{document.querySelectorAll('#vprendas button')[k].click()}",op);espera(g,4);g.wait_for_timeout(1500);espera(g,50);g.screenshot(path=f'capt/vt_{n}_{h[:5]}.jpg',type='jpeg',quality=88)
    print('errores',g.errores[:3],g.evaluate("JSON.stringify(K.yoV.aspecto)"));b.close()
