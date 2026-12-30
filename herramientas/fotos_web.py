# las imágenes de la portada, sacadas del juego: python3 herramientas/fotos_web.py
import sys;sys.path.insert(0,'pruebas');from foto import abre;from playwright.sync_api import sync_playwright;from PIL import Image
HTML="window.MUDO=1;window.MARCHA=1;window.HH=400;window.anda=(s,dt=.05)=>{for(let i=0;i<s/dt;i++){HH+=dt;K.cuadro(dt,HH)}};0"
def saca(p,w,h,pasos):
    b,g=abre(p,w,h,'calidad=alta');J=g.evaluate;J(HTML);g.click('#empieza');g.wait_for_timeout(300);J("anda(.5)");g.add_style_tag(content='.ui,#velo,#marca,#manos,#bocas,#gob,#faena,#dice{display:none!important}')
    J("""(()=>{const M=K.red.mundo,n=[...M.naves.values()][0],j=[...M.gente.values()][0];n.fase='mar';n.b.x=-5600;n.b.z=-7250;n.b.rumbo=1.35;n.b.v=6;n.ap.mayor=1;n.ap.foques=1;n.ap.vueltas=3;n.ap.escota=.5;n.llevaMateo();n.ruta.pon([{x:-3000,z:-7000}]);Object.assign(j,{marco:n.id,x:.9,z:-3,nivel:'cubierta'});M.cambio(n);K.al({tipo:'sitio',marco:n.id,x:.9,z:-3,nivel:'cubierta'})})();0""");J("anda(8)")
    for nombre,js,t,wh in pasos:
        J(js+";0");J(f"anda({t})");J("window.MUDO=0;K.cuadro(.016,HH+=.016);K.cuadro(.016,HH+=.016);window.MUDO=1");g.wait_for_timeout(500);g.screenshot(path='/tmp/w.png');i=Image.open('/tmp/w.png').convert('RGB');i.resize(wh,Image.LANCZOS).save(f'docs/web/{nombre}.jpg',quality=86);print(nombre)
    b.close()
with sync_playwright() as p:
    saca(p,1920,1080,[('mar',"window.CAM=(P,O,u,k)=>{k.local(k.propio.grupo,-17,3.4,17,P);k.local(k.propio.grupo,6.5,6.4,6.5,O);P.y=Math.max(P.y,2.4)}",2,(1920,1080))])
    saca(p,900,1500,[('mar_movil',"window.CAM=(P,O,u,k)=>{k.local(k.propio.grupo,-15,4,19,P);k.local(k.propio.grupo,0,2.6,0,O);P.y=Math.max(P.y,2.4)}",2,(900,1500))])
    saca(p,1200,800,[('cubierta',"window.CAM=(P,O,u,k)=>{k.local(k.propio.grupo,1.7,5.2,-8.6,P);k.local(k.propio.grupo,-.3,2.9,2,O)}",1,(1200,800)),('temporal',"K.red.mundo.tiempo={de:'temporal',a:'temporal',t:-99};K.al({tipo:'mar',tiempo:{de:'temporal',a:'temporal',t:-99}});window.CAM=(P,O,u,k)=>{k.local(k.propio.grupo,-14,4,18,P);k.local(k.propio.grupo,0,3.6,0,O);P.y=Math.max(P.y,3)}",12,(1200,800)),('abajo',"window.CAM=null;K.red.mundo.tiempo={de:'brisa',a:'brisa',t:-99};K.al({tipo:'mar',tiempo:{de:'brisa',a:'brisa',t:-99}});K.al({tipo:'sitio',marco:K.miMarco(),x:.72,z:.4,nivel:'sollado'});[...K.red.mundo.gente.values()][0].nivel='sollado';Object.assign([...K.red.mundo.gente.values()][0],{x:.72,z:.4});K.C.a=K.C.da=.6;K.C.d=5",2,(1200,800))])
