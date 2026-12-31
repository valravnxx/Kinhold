# Las prendas sueltas puestas, de cerca. python3 pruebas/ropa.py <salida> [quien…]  ->  capt/ro_<salida>.jpg   (quien: f0p, f0_0, ay0… o un aspecto en JSON)
import sys,json,os;ANIM=os.environ.get('ANIM','quieto');N=int(os.environ.get('PASOS','8'));LEJOS=os.environ.get('LEJOS');sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
if __name__=='__main__':
    sal=sys.argv[1];Q=sys.argv[2:]
    with sync_playwright() as p:
        b,g=abre(p,1500,820,'entra&flota&calidad=alta');e=g.evaluate;e("K.luz('dia');document.querySelectorAll('.ui,#marca').forEach(e=>e.style.display='none');0")
        t=[402.]
        def pasa(k,m=True):
            for i in range(k):t[0]+=.05;e('([t,m])=>{window.MUDO=m;K.cuadro(.05,t);return 0}',[t[0],m and i<k-1])
        pasa(2);e(f"window.DI0={os.environ.get('DI','0')};window.OY0={os.environ.get('OY','0')};0");e("""q=>{window.GG=q.map((c,i)=>{let a;if(c[0]==='[')a=JSON.parse(c);else if(c.startsWith('ay'))a=K.co.gente.get(c).as;else{const n=K.FLOTA.find(f=>f.id===c.slice(0,2));a=c[2]==='p'?n.patron.as:n.gente[+c[3]].as}const v=K.creaGente(K.pv[0],a);v.siempreCerca=true;const k=q.length;Object.assign(v.vista,{x:.2+(i-(k-1)/2)*.95,y:1.655,z:-2.4,giro:.25*((i%3)-1)});return v});window.SINMAQUETA=1;window.OY=+(window.OY0||.95);window.DI=window.DI0||0;window.CAM=(P,O,up)=>{const g=K.pv[0],k=q.length;g.localToWorld(P.set(.2+(window.OX||0),1.655+1.05,-2.4+(window.DI||.62*k+.6)));g.localToWorld(O.set(.2+(window.OX||0),1.655+(window.OY??.95),-2.4));up.set(0,1,0)};K.yoV.grupo.visible=false;return 0}""",Q)
        for _ in range(40):
            g.wait_for_timeout(400);pasa(1)
            if e("GG.every(v=>v.listo!==false)"):break
        g.wait_for_timeout(2500)
        for v in(['',"GG.forEach(v=>{v.vista.giro+=Math.PI});0"]):
            if v:e(v)
            if LEJOS:e('GG.forEach(v=>{v.siempreCerca=false});window.DI=16;0')
            for i in range(N):e("a=>{if(a!=='quieto')window.AN=a;GG.forEach(v=>v.cuadro(.05,a,a==='andar'?1.48:a==='correr'?3.9:0));return 0}",ANIM)
            pasa(3);g.screenshot(path=f"capt/ro_{sal}{'_b' if v else ''}.jpg",quality=90,type='jpeg')
        print('errores',g.errores[:3],e("GG.map(v=>v.huesos&&1).length"));b.close()
