# Los barcos con itinerario y su gente. python3 pruebas/flota.py [movil] [toma…] -> capt/fl_<p|m>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p'
MAS="""window.F_=i=>MUN.flota[i];window.QUIEN=(i,k=0)=>F_(i).tr[k];
window.SIGUE=(i,k,a,b,d,dy=1.1)=>{const t=QUIEN(i,k),p=K.co.gente.get(t.id);window.CAM=(P,O,up)=>{const g=p.v?.grupo;if(!g)return;g.localToWorld(O.set(0,dy,0));const G=g.rotation.y+(g.parent?.rotation?.y||0)+a;P.set(O.x+Math.sin(G)*Math.cos(b)*d,O.y+Math.sin(b)*d,O.z+Math.cos(G)*Math.cos(b)*d);up.set(0,1,0)};return t.marco+' '+t.nivel+' '+t.anim+' '+t.pz};
window.HASTA=(t,f,m)=>{const T=t+m;while(t<T&&!f()){t+=.25;K.red.avanza(t)}return t};window.MIO=i=>{const n=F_(i),j=YO();if(j.cita)MUN.quitaCita(j);for(const q of MUN.flota)q.cuadrilla.delete(j.id);n.cuadrilla.add(j.id);j.nave=n.id;j.viajes=9;MUN.cambio(n);return n.id};0"""
if __name__=='__main__':
    q=[a for a in sys.argv[1:] if a!='movil'];OF=[int(a) for a in q if a.isdigit()]
    with sync_playwright() as p:
        b,g=abre(p,W,H,'entra&flota&todo&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);g.wait_for_function('K.PROPIOS.urca&&K.pueblo.todo',timeout=300000);t=[402.];e=g.evaluate;e(JS);e(MAS);e("document.querySelectorAll('.ui,#marca').forEach(e=>e.style.visibility='');0")
        def pasa(s,dt=.1):
            k=max(1,round(s/dt))
            for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],i<k-2])
        def espera(f,m=900):t[0]=e('([t,m])=>HASTA(t,()=>'+f+',m)',[t[0],m]);pasa(.4)
        def salta(h):t[0]=e('([t,m])=>HASTA(t,()=>false,m)',[t[0],max(0,h-t[0])]);pasa(.4)
        def foto(x,s=1.5):
            pasa(s);g.wait_for_timeout(150)
            for _ in range(40):
                if not e(f"K.pueblo.EDI.some(e=>e.est===1&&e.d<{12 if mo else 21})"):break
                g.wait_for_timeout(300);pasa(.1)
            pasa(.3);g.screenshot(path=f'capt/fl_{n}_{x}.jpg',quality=88,type='jpeg');print(x,round(t[0]),e("document.querySelector('#meta').textContent"),flush=True)
        quiere=lambda x:not q or x in q
        e("VE('p0',-3.4,-7.4,3.3,.18,5.5)")
        if quiere('inicio'):foto('inicio')
        e("VE('p0',-4.3,-9.9,3.14,.2,3)");pasa(1.2)
        if quiere('tablon'):
            e("[...document.querySelectorAll('#manos button')].find(b=>b.textContent.includes('tablón')).click();0");foto('tablon');e("document.querySelector('#tlista').scrollTop=9999;0");foto('tablon2',.3);e("document.querySelector('#tlista').scrollTop=0;[...document.querySelectorAll('.hoja')].find(h=>h.textContent.includes('Llega a')).querySelector('.coge').click();0");foto('cita');e("document.querySelector('#btareas').click();0");foto('mio');e("document.querySelector('#tcierra').click();0")
        if quiere('monton'):
            e("VE('p0',-33.6,-10.4,2.2,.75,5)")
            espera("QUIEN(1,0).marco==='p0'&&QUIEN(1,0).x<-32.5")
            foto('monton',.6);print(e("SIGUE(1,0,.6,.2,3.2)"));foto('coge',.5);foto('lleva',7);e("window.CAM=null;0")
        if quiere('muelle'):
            e("VE('p0',.3,36,.35,.2,9)");espera("QUIEN(1,1).marco==='p0'&&QUIEN(1,1).pz!==null&&QUIEN(1,1).z>38");foto('muelle',.3)
        if 'garza' in q:   # Cala Garza: llegan, se cargan desde el almacén y salen
            e("VE('p1',.3,33,.2,.25,13)");espera("[0,1,2,3].some(i=>F_(i).fase==='atraca'&&F_(i).puerto===1)",3000);espera("MUN.flota.filter(n=>n.puerto===1&&n.fase==='amarrado'&&n.amarras.proa&&n.amarras.popa).length>0",2000);foto('garza_muelle')
            e("VE('p1',28,-11,.4,.7,7)");foto('garza_almacen');I=e("MUN.flota.findIndex(n=>n.puerto===1&&n.fase==='amarrado')");e("VE('p1',12,-4,-1.2,.25,9)");espera(f"[0,1,2,3].some(k=>QUIEN({I},k).marco==='p1'&&QUIEN({I},k).carga!==null&&QUIEN({I},k).x>9&&QUIEN({I},k).z>-6)",1500);foto('garza_lleva',.3);e("VE('p1',.3,20,.1,.3,12)");espera(f"F_({I}).fase!=='amarrado'",2500);foto('garza_sale',9)
        if 'bergantin' in q:
            espera("F_(2).fase==='amarrado'&&F_(2).puerto===0&&F_(2).amarras.proa&&F_(2).amarras.popa",4000);e("VE('p0',.3,30,.1,.16,12)");foto('berg_muelle');espera("[0,1,2,3].some(k=>QUIEN(2,k).marco==='p0'&&QUIEN(2,k).pz!==null&&QUIEN(2,k).z>30)");e("VE('p0',-.6,38,.5,.2,8)");foto('berg_carga',.3);e("MIO(2);VE('f2',F_(2).F.DENTRO.x,F_(2).F.DENTRO.z,.6,.3,7)");foto('berg_abordo');espera("F_(2).fase==='mar'");foto('berg_sale',20)
        if 'carga' in q:
            espera("QUIEN(1,1).marco==='p0'&&QUIEN(1,1).carga!==null&&QUIEN(1,1).anim==='andar'&&QUIEN(1,1).z>20")
            for i,an in enumerate((1.57,1.57,1.57,.5,2.6)):e(f"SIGUE(1,1,{an},.12,3.1,1.0)");foto(f'carga{i}',.05)
            e("window.CAM=null;0")
        if quiere('trinca'):
            espera("[...F_(1).fa.values()].some(q=>q.f==='trinca')")
            e("MIO(1);VE('f1',F_(1).F.BODEGA.x+.1,F_(1).F.BODEGA.z+2.2,2.2,.6,4,'sollado')");foto('trinca',1.2)
        if quiere('llega'):e("VE('p0',.3,34,.5,.14,8)");salta(740);foto('llega');salta(800)
        if quiere('sale'):
            e("window.CAM=null;MIO(1);VE('f1',F_(1).F.ESPERA.x,F_(1).F.ESPERA.z,.2,.4,9)");salta(808)
            espera("[...F_(1).fa.values()].length>0")
            foto('amarra',.8)
        if quiere('iza'):
            e("window.CAM=null;MIO(1);VE('f1',F_(1).F.ESPERA.x-.4,F_(1).F.ESPERA.z-1.5,.2,.35,7)")
            espera("[...F_(1).fa.values()].some(q=>q.f==='halar'&&q.k>1)")
            foto('iza',.8);salta(t[0]+30);foto('mar')
        if 'oficio' in q:
            e("document.querySelector('#cobro').style.display='none';0")
            for i in(OF or(0,1,3)):
                e("window.CAM=null;MIO(%d);VE('f%d',F_(%d).F.ESPERA.x,F_(%d).F.ESPERA.z,.2,.35,7)"%(i,i,i,i))
                for f in('halar','nudo'):
                    espera("[...F_(%d).fa.values()].some(q=>q.f==='%s'&&(q.k>1||q.n>1))"%(i,f),3000)
                    k=e("(q=>F_(%d).tr.findIndex(t=>t.id===q.quien))([...F_(%d).fa.values()].find(q=>q.f==='%s'))"%(i,i,f))
                    for an in(.9,-1.1):pasa(.4,.05);e(f"SIGUE({i},{k},{an},.18,2.4,1.25)");foto(f'oficio{i}_{f}_{1 if an>0 else 2}',.3);print(e("([i,k])=>{const p=K.co.gente.get(QUIEN(i,k).id),O=p.v.oficio,g=p.v.grupo.parent,m=['i','d'].map(q=>{const M=O.M[q],c=g.worldToLocal(M.ag.clone().applyMatrix4(M.m.matrixWorld));return c.distanceTo(g.worldToLocal(M.T.clone())).toFixed(3)});return 'mano-cabo '+m+' firme '+O.firme+' puesto a '+p.lejosDe.toFixed(2)}",[i,k]),flush=True)
                    e("window.CAM=null;0")
        if 'bordo' in q:e("window.CAM=null;MIO(1);VE('f1',F_(1).F.ESPERA.x,F_(1).F.ESPERA.z,.2,.35,7)");foto('bordo')
        if quiere('garza'):e("window.CAM=null;for(const q of MUN.flota)q.cuadrilla.clear();YO().nave=null;MUN.cambio(F_(1));VE('p1',4.5,-1.5,2.7,.3,9)");salta(1010);foto('garza');espera('F_(1).tr.some(t=>t.marco==="p1")');e("VE('p1',-.3,24,.1,.2,12)");foto('garza2')
        print('errores',len(g.errores));b.close()
