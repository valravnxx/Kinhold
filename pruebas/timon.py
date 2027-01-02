# Quien lleva la caña da pasos y no patina. python3 pruebas/timon.py [balandra|cuter|urca] [fotos|video] -> números, y capt/timon_<barco>_NN.jpg
import sys,json,math,os;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from barco import MAS
from playwright.sync_api import sync_playwright
B=next((x for x in('urca','cuter') if x in sys.argv),'balandra');VI='video' in sys.argv;FO=VI or 'fotos' in sys.argv;W,H=(960,720) if FO else (320,240);DT=1/30
MIDE="""window.MIDE=(v,gr,cana)=>{const H=v.huesos,V3=K.cam.position.constructor,L=n=>{const p=gr.worldToLocal(H[n].getWorldPosition(new V3()));return[p.x,p.y,p.z]},W=gr.userData.V,an=cana*(W.gobierno||.5),o={cana,cad:L('Hips'),cab:L('Head')};for(const[k,N]of[['i','Left'],['d','Right']]){o['m'+k]=L(N+'UpLeg');o['r'+k]=L(N+'Leg');o['p'+k]=L(N+'Foot');o['h'+k]=L(N+'Arm');o['c'+k]=L(N+'ForeArm');o['w'+k]=L(N+'Hand');const q=v.palma(k,new V3());gr.worldToLocal(q);o['g'+k]=[q.x,q.y,q.z]}const j=v.tim&&v.tim.j;if(j){o.t=j.md.p;o.ti=j.mi.f?j.mi.p:null};o.y=K.F.cubiertaY(o.cad[0],o.cad[2]);return o};0"""
def ang(a,b,c):
    u=[a[i]-b[i] for i in range(3)];v=[c[i]-b[i] for i in range(3)];d=sum(x*y for x,y in zip(u,v))/math.hypot(*u)/math.hypot(*v);return math.degrees(math.acos(max(-1,min(1,d))))
def informe(L,nom):
    pies=[];sep=[];sei=[0];rod=[];cod=[]
    for a,b in zip(L,L[1:]):
        for k in 'id':
            y0=min(q['p'+k][1] for q in L)
            if b['p'+k][1]<y0+.022 and a['p'+k][1]<y0+.022:pies.append(math.hypot(b['p'+k][0]-a['p'+k][0],b['p'+k][2]-a['p'+k][2])/DT)
        rod+=[180-ang(b['m'+k],b['r'+k],b['p'+k]) for k in 'id'];cod.append(180-ang(b['hd'],b['cd'],b['wd']))
        if b.get('t'):sep.append(math.dist(b['gd'],b['t']))
        if b.get('ti'):sei.append(math.dist(b['gi'],b['ti']))
    ca=[q['cad'][0] for q in L];vc=[abs(b-a)/DT for a,b in zip(ca,ca[1:])];pies.sort();sep.sort();sei.sort()
    print(nom,'| patinazo del pie apoyado m/s: mediana %.2f, peor 5%% %.2f, máx %.2f'%(pies[len(pies)//2],pies[int(len(pies)*.95)],pies[-1]),'| cuerpo de %.2f a %.2f, máx %.2f m/s'%(min(ca),max(ca),max(vc)),'| manos a su sitio cm: derecha peor 5%% %.1f, máx %.1f; izquierda mediana %.1f, peor 5%% %.1f, máx %.1f'%(sep[int(len(sep)*.95)]*100,sep[-1]*100,sei[len(sei)//2]*100,sei[int(len(sei)*.95)]*100,sei[-1]*100) if sep else '','| rodilla %.0f a %.0f, codo %.0f a %.0f'%(min(rod),max(rod),min(cod),max(cod)),flush=True)
if __name__=='__main__':
    with sync_playwright() as p:
        b,g=abre(p,W,H,'entra&todo&calidad='+('alta' if FO else 'minima'));e=g.evaluate;g.wait_for_function('K.pueblo.todo',timeout=300000);e(JS);e(MAS);e(MIDE);t=[500.];nf=[0]
        def paso(dt=DT,ver=False):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],not ver])
        e(f"TOMA('{B if B!='cuter' else 'carga'}')")
        for _ in range(300):
            paso(.1)
            if e(f"!!K.PROPIOS.{B}&&K.F.tipo==='{B}'"):break
            g.wait_for_timeout(200)
        e("FASE('mar',{m:1,v:6});PUE('TIMON',undefined,2.6,.25,4);K.envia({tipo:'timon',v:'coge'});0")
        for _ in range(75):paso()
        if FO:
            g.add_style_tag(content='.ui,#velo,#marca,#manos,#bocas,#gob,#faena{visibility:hidden!important}');for_=e("[K.F.TIMON.x,K.F.cubiertaY(K.F.TIMON.x,K.F.TIMON.z),K.F.TIMON.z]");x,y,z=for_
            e("([x,y,z])=>{window.CAM=(P,O,u,k)=>{k.local(k.propio.grupo,x+(K.F.tipo==='urca'?-2.6:-.1),y+1.5,z+(K.F.tipo==='urca'?2.3:4.1),P);k.local(k.propio.grupo,x-.2,y+.85,z,O);u.set(0,1,0);if(K.cam.fov!==38){K.cam.fov=38;K.cam.updateProjectionMatrix()}};return 0}",[x,y,z]);paso(.1,True);g.wait_for_timeout(1500)
        R=[];M="MIDE(K.yoV,K.propio.grupo,K.propio.e.cana)"
        for tecla,s in(((None,.5),('d',1.5),(None,.2),('a',2.6),(None,.3),('d',.9),(None,.9))if VI or 'corta' in sys.argv else((None,.6),('d',2.4),(None,1.0),('a',3.6),(None,.6),('d',.5),('a',.5),('d',.5),(None,1.6))):
            if tecla:g.keyboard.down(tecla)
            for i in range(round(s/DT)):
                n=nf[0]=nf[0]+1;ve=FO and(VI or n%3==0);paso(DT,ve);R.append(e(M))
                if ve:g.screenshot(path=f'capt/timon_{B}_{n if VI else n//3:03d}.jpg',type='jpeg',quality=88)
            if tecla:g.keyboard.up(tecla)
        informe(R,B);json.dump(R,open(f'capt/timon_{B}.json','w'));print(g.errores[:3]);b.close()
