# python3 pruebas/foto.py salida.jpg ancho alto "js antes" [t] [query]
import sys,os
from playwright.sync_api import sync_playwright
def abre(p,w,h,q='',movil=False,foto=True):
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']);c=b.new_context(locale='es-ES',viewport={'width':w,'height':h},device_scale_factor=1,has_touch=movil,is_mobile=movil);g=c.new_page();g.errores=[]
    def m(x):
        if x.type in('error','warning') and 'GPU stall' not in x.text and 'swiftshader' not in x.text.lower():(len(g.errores)<3 and print('  ',x.text[:900]));g.errores.append(x.text)
    g.on('console',m);g.on('pageerror',lambda e:(print('  ERR',e,(e.stack or '')[:700]),g.errores.append(str(e))));g.goto((os.environ.get('PAGINA') or 'file://'+os.path.abspath('Kinhold 2.html'))+'?'+('foto&' if foto else '')+q);g.wait_for_function('window.LISTO',timeout=180000);return b,g
if __name__=='__main__':
    with sync_playwright() as p:
        b,g=abre(p,int(sys.argv[2]),int(sys.argv[3]),sys.argv[6] if len(sys.argv)>6 else '');g.evaluate(sys.argv[4]);t=float(sys.argv[5]) if len(sys.argv)>5 else 500
        for i in range(3):g.evaluate('t=>K.cuadro(.05,t)',t+i*.05)
        g.screenshot(path=sys.argv[1],quality=90,type='jpeg');b.close()
