# Un grumete en la urca: qué se le ofrece, qué se le apaga y qué se le manda. python3 pruebas/faenas_prestigio.py [movil] [ingles] -> capt/fp_<p|m>[e]_<toma>.jpg (PAGINA=http://… si «Kinhold 2.html» no cabe)
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;en='ingles' in sys.argv;W,H=(390,844) if mo else (1280,800);n=('m' if mo else 'p')+('e' if en else '');t=[500.]
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&flota&calidad='+('baja' if mo else 'media')+('&tactil' if mo else '')+('&idioma=en' if en else ''),mo);e=g.evaluate
    e("window.MUN=K.red.mundo;window.J=()=>[...MUN.gente.values()].find(j=>j.id===K.co.yo);0")
    def pasa(k,dt=.05):
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],i<k-1])
    def pon(s,niv='cubierta'):e("([s,v])=>{const F=MUN.naveDe(J()).F,q=F[s],j=J();Object.assign(j,{x:q.x,z:q.z,nivel:v,pasa:0,toca:true,credito:3});MUN.a(j,{tipo:'sitio',marco:j.marco,x:j.x,z:j.z,nivel:v});return 0}",[s,niv]);pasa(8)
    def ve(x):
        g.wait_for_timeout(300);pasa(2);g.screenshot(path=f'capt/fp_{n}_{x}.jpg',quality=88,type='jpeg');print(x,'|',e("K.acciones().map(a=>a.t+(a.no?' ['+a.no+']':'')).join(' / ')"),'|',e("document.querySelector('#manos').innerText.replace(/\\n/g,' ')"),'| toca:',e("[...document.querySelectorAll('#sup,#sup *')].filter(q=>!q.children.length&&q.offsetParent).map(q=>q.textContent).join(' ').slice(0,140)"),flush=True)
    def va(id,tipo,es):
        e("([id,es])=>{const j=J();j.prueba=false;K.co.prueba=false;j.carrera.p.es=es;K.co.carrera=j.carrera;const n=K.abordoFlota(MUN,j,id);MUN.a(j,{tipo:'sitio',marco:j.marco,x:j.x,z:j.z,nivel:j.nivel});return 0}",[id,es]);
        for i in range(150):
            pasa(1);g.wait_for_timeout(700)
            if e("t=>!!K.PROPIOS[t]",tipo):break
        else:raise SystemExit("no se ha cargado "+tipo+": "+e("Object.keys(K.PROPIOS).join()"))
        pasa(20)
    va('f3','urca',5)
    pon('TIMON');ve('timon_grumete');e("K.acciones().find(a=>a.no)?.f();0");pasa(3);ve('timon_le_dice_que_no');print('  lleva',e("MUN.naveDe(J()).timon===J().id"))
    pon('DRIZA');ve('velas_grumete');pon('BOMBA','sollado');e("MUN.naveDe(J()).agua=.5;0");pasa(30);ve('bomba_grumete');pon('BODEGA','sollado');e("MUN.naveDe(J()).trinca=0;0");pasa(30);ve('trinca_grumete')
    e("J().carrera.p.es=90;K.co.carrera=J().carrera;0");pon('TIMON');ve('timon_timonel');e("K.acciones().find(a=>/tim|helm/i.test(a.t))?.f();0");pasa(4);print('  lleva',e("MUN.naveDe(J()).timon===J().id"));e("MUN.mensaje(J(),{tipo:'timon',v:'suelta'});0");pasa(3)
    va('f0','cuter',0);pon('TIMON');ve('cuter_grumete')
    e("document.querySelector('#bperfil')&&K.perfil.abre();document.querySelector('#peayuda').click();0");pasa(4);ve('ayuda');e("K.perfil.sal();0")
    e("()=>{const c=JSON.parse(JSON.stringify(J().carrera));K.al({tipo:'cobra',c:80,l:[['base',1,58],['bomba',1,22]],t:'',barco:'La Tramontana',reales:80,carrera:{...c,p:{es:92}},r:{patron:'Efraín',nave:'urca',antes:26,ahora:92,pAntes:0,pAhora:2,nuevas:[],tono:'bien'}});return 0}");pasa(4);g.wait_for_timeout(1500);ve('ascenso')
    # el tablón, con lo que no puede marcado
    e("document.querySelector('#cobro').hidden=true;0");e("()=>{const j=J();MUN.sale(j,MUN.naveDe(j));j.carrera.p.es=0;K.co.carrera=j.carrera;K.al({tipo:'sitio',marco:'p0',x:0,z:0,nivel:'cubierta'});return 0}");pasa(4);e("K.tabl?.abre();0");pasa(3);e("()=>{const h=[...document.querySelectorAll('#tlista .hoja')].find(h=>h.querySelector('.veda'));h?.scrollIntoView();return 0}");ve('tablon')
    print('errores',g.errores);b.close()
