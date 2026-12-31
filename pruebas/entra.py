# Un navegador contra el servidor de verdad (75 ms por lado): entrar, apuntarse a la próxima salida y verla en el tablón. python3 pruebas/entra.py
import sys,time,json,subprocess;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright
P=8193;sv=subprocess.Popen(['node','pruebas/con_retraso.mjs',str(P),'75','35'],stdout=open('/tmp/sv2.log','w'),stderr=subprocess.STDOUT);time.sleep(1.5)
try:
    with sync_playwright() as p:
        b,g=abre(p,1000,640,f'calidad=baja&servidor=ws://127.0.0.1:{P}',False,False);e=g.evaluate;e("window.MUDO=1;document.querySelector('#enombre').value='Valravn';document.querySelector('#empieza').click();0");g.wait_for_function("document.documentElement.classList.contains('juega')",timeout=60000);g.wait_for_timeout(6000)
        e("window.MUDO=0;0");N=e("({naves:[...K.co.naves.values()].map(n=>[n.l.nombre,n.l.fase,n.l.puerto,n.B.length]),gente:[...K.co.gente.values()].map(p=>p.nombre+' '+p.marco),tablon:K.co.tablon.map(l=>l.map(o=>[o.barco,Math.round(o.sale-K.red.hora())]))})");print(json.dumps(N,ensure_ascii=False));assert len(N['naves'])==4 and len(N['gente'])==20 and all(len(l)==4 for l in N['tablon'])
        g.screenshot(path='capt/entra.jpg',type='jpeg',quality=85);print('errores',[x for x in g.errores if 'ERR_' not in x][:3]);b.close()
finally:sv.terminate()
