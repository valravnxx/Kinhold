# Ir con gente: el tablón con otro apuntado, la vuelta desde un puerto pequeño, la paga con cada prima, la ayuda y el aviso del tablón. PAGINA=http://… python3 pruebas/primas.py [movil] [ingles] -> capt/pr_<p|m>[e]_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;en='ingles' in sys.argv;W,H=(390,844) if mo else (1280,800);n=('m' if mo else 'p')+('e' if en else '');t=[500.]
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&flota&calidad='+('baja' if mo else 'media')+('&tactil' if mo else '')+('&idioma=en' if en else ''),mo);e=g.evaluate
    e("window.MUN=K.red.mundo;window.J=()=>[...MUN.gente.values()].find(j=>j.id===K.co.yo);0")
    def pasa(k,dt=.05):
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],i<k-1])
    def ve(x):g.wait_for_timeout(400);pasa(2);g.screenshot(path=f'capt/pr_{n}_{x}.jpg',quality=88,type='jpeg')
    aviso=lambda:e("[...document.querySelectorAll('#sup,#sup *')].filter(q=>!q.children.length&&q.offsetParent).map(q=>q.textContent).join(' ').slice(0,140)")
    pasa(10);print('nuevo:',aviso());e("J().carrera.viajes=3;K.co.carrera={...K.co.carrera,viajes:3};0");pasa(10);print('con viajes:',aviso());ve('sin_aviso')
    e("""()=>{const l=K.co.tablon[0],o=l.filter(o=>o.tipo!=='limpia'&&o.tipo!=='pesca'),c=l.find(o=>o.vuelta);o[0].gente=['Ana'];if(o[1])o[1].gente=['Ana','Berto'];window.CH=c;K.tabl.abre();return 0}""");ve('tablon')
    if not e("!!window.CH"):e("()=>{const l=K.co.tablon[0],o=l.find(o=>o.tipo!=='limpia'&&o.tipo!=='pesca');o.a=2;o.vuelta=o.sale+5400;K.tabl.cierra();K.tabl.abre();return 0}")
    e("()=>{for(const q of document.querySelectorAll('#tlista .cuando'))if(q.children.length>3)q.closest('.hoja').scrollIntoView();return 0}");ve('vuelta');e("K.tabl.cierra();0")
    for k,l in (('gente',[['base',1,58],['carga',3,27],['trinca',1,10],['braza',2,22],['cabo',1,10],['gente',1,25]]),('rinde',[['base',1,58],['carga',3,27],['aparejo',2,22],['carreta',1,16],['rinde',1,155]])):
        e("([k,l])=>{const c=JSON.parse(JSON.stringify(J().carrera));c.p.es=40;const s=l.reduce((a,q)=>a+q[2],0);K.al({tipo:'cobra',c:s,l,t:'',barco:'La Tramontana',reales:s,carrera:c,r:{patron:'Efraín',nave:'urca',antes:31,ahora:40,pAntes:1,pAhora:1,nuevas:[],prima:k,tono:'bien'}});return 0}",[k,l]);pasa(4);g.wait_for_timeout(900);ve('paga_'+k);e("document.querySelector('#cobro').hidden=true;0")
    e("K.perfil.abre();document.querySelector('#peayuda').click();document.querySelector('#peinfo').scrollIntoView();0");pasa(4);e("()=>{const h=[...document.querySelectorAll('#peinfo h4')].at(-2);h.scrollIntoView({block:'center'});return 0}");ve('ayuda')
    print('errores',g.errores);b.close()
