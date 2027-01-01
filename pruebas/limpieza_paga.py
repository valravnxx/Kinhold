# El contrato de limpiar en el tablón y la paga al acabar. python3 pruebas/limpieza_paga.py [movil] [en] -> capt/lp_<p|m>_*.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;en='en' in sys.argv;W,H=(390,844) if mo else (1280,800);n=('m' if mo else 'p')+('e' if en else '')
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&flota&calidad='+('baja' if mo else 'media')+('&tactil' if mo else '')+('&idioma=en' if en else ''),mo);e=g.evaluate;t=[500.]
    def pasa(s):
        for i in range(round(s*10)):t[0]+=.1;e('([t,m])=>{window.MUDO=m;window.HORA=t;K.cuadro(.1,t);return 0}',[t[0],i<round(s*10)-2])
    def foto(x):pasa(1.5);g.wait_for_timeout(300);g.screenshot(path=f'capt/lp_{n}_{x}.jpg',quality=90,type='jpeg');print(x,g.errores[:3],flush=True)
    g.wait_for_function("K.pueblo.todo",timeout=300000);e("window.MARCHA=1;window.M=K.red.mundo;M.m_paso=()=>{};window.J=()=>[...M.gente.values()].find(j=>j.envia);0")
    for _ in range(900):
        if e("!!(M.tablon.l[0]||[]).find(o=>o.tipo==='limpia')"):break
        t[0]+=20;e("t=>{window.MARCHA=1;window.HORA=t;K.red.avanza(t);return 0}",t[0])   # el mundo corre sin dibujar
    e("(()=>{const o=M.tablon.l[0].find(o=>o.tipo==='limpia'),T=K.PUERTOS[0].tablon;window.BID=o.en;K.al({tipo:'sitio',marco:'p0',x:-4.4,z:-10.1,nivel:'cubierta',y:1.68});Object.assign(J(),{marco:'p0',x:-4.4,z:-10.1});return 0})()");pasa(2)
    e("[...document.querySelectorAll('#manos button')].find(b=>/tablón|board/.test(b.textContent)).click();0");pasa(1);e("[...document.querySelectorAll('#tlista .hoja')].find(c=>/Limpiar el barco|Clean the/.test(c.textContent)).scrollIntoView();0");foto('1_hoja')
    e("[...document.querySelectorAll('#tlista .hoja')].find(c=>/Limpiar el barco|Clean the/.test(c.textContent)).querySelector('.coge').click();0");foto('2_cogido')
    print(e("""(()=>{const j=J(),n=M.naves.get(j.limpia);Object.assign(j,{marco:n.id});const r=j.reales;for(const nv in n.fr.s){const S=n.fr.s[nv];S.z_.forEach((q,k)=>{for(let v=0;v<400&&q.capa<3;v++)for(let c=0;c<S.zona.length;c++)if(S.zona[c]===k&&q.capa<3)n.friega({f:'friega',quien:j.id,k:0,n:0},nv,{x:S.x(c%S.nx),z:S.z(Math.floor(c/S.nx))},{x:S.x(c%S.nx)+.3,z:S.z(Math.floor(c/S.nx))})})}return [r,j.reales,j.limpia]})()"""));foto('3_paga');b.close()
