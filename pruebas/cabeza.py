# Un dato malo en un solo cuadro (sitio, giro, punto al que mira o tiempo) no deja a nadie sin cabeza. PAGINA=http://… python3 pruebas/cabeza.py
import sys,time,json;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b,g=abre(p,500,400,'calidad=baja&foto',False,False);g.set_default_timeout(100000);g.wait_for_function("window.LISTO")
    o=(g.evaluate("""async()=>{const T=K.pv[0],V3=K.cam.position.constructor,base=K.conCuerpo([1,3,0,1,0,0,1,1,0,0,0],0,5,6,3);base[11]=1;const out={};
     for(const caso of ['normal','x','giro','punto','dt']){const v=K.creaGente(T,base.slice());v.siempreCerca=true;await new Promise(r=>setTimeout(r,2500));const P=new V3(1,2,21);T.localToWorld(P);const paso=(n,f)=>{for(let i=0;i<n;i++){Object.assign(v.vista,{x:0,y:1,z:20,giro:0});v.mira(P);let dt=.016;if(f)dt=f()??dt;v.cuadro(dt,'quieto',0)}};
      paso(60);paso(1,()=>{if(caso==='x')v.vista.x=NaN;if(caso==='giro')v.vista.giro=NaN;if(caso==='punto')v.mira(new V3(NaN,0,0));if(caso==='dt')return NaN});paso(120);v.grupo.updateMatrixWorld(true);const f=h=>v.huesos[h].matrixWorld.elements.every(Number.isFinite);out[caso]=Object.fromEntries(['Hips','Spine','neck','Head','LeftHand'].map(h=>[h,f(h)]));v.grupo.removeFromParent()}return out}"""));print(o);b.close();assert all(all(v.values()) for v in o.values()),"alguien se queda a medias"
