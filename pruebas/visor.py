# el mismo bloqueo que un visor cerrado: ni red ni direcciones blob:. python3 pruebas/visor.py salida.jpg
import sys,re
from playwright.sync_api import sync_playwright
h=open(sys.argv[2] if len(sys.argv)>2 else 'Kinhold 2.html',encoding='utf-8').read().replace('<head>','<head><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; script-src \'unsafe-inline\' \'unsafe-eval\' \'wasm-unsafe-eval\'; style-src \'unsafe-inline\'; font-src data:; img-src data:; connect-src \'none\'">',1);open('/tmp/visor.html','w',encoding='utf-8').write(h)
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);c=b.new_context(viewport=dict(width=390,height=844),device_scale_factor=2,has_touch=True,is_mobile=True);g=c.new_page();E=[];g.on('console',lambda m:E.append(m.text[:170]) if m.type=='error' else 0);g.goto('file:///tmp/visor.html?foto&entra');g.wait_for_function('window.LISTO',timeout=90000);print(g.evaluate('K.figura'),'mapa:',g.evaluate("(()=>{let r=[];K.pv[0].traverse(o=>{if(o.isSkinnedMesh&&o.visible)r.push(!!o.material.map)});return r})()"),len(E),E[:2])
    for i in range(3):g.evaluate('K.cuadro(.05,500)')
    g.screenshot(path=sys.argv[1],type='jpeg');b.close()
