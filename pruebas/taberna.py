# Beber en la taberna, dentro del juego. PAGINA=http://…/docs/jugar/demo/vN.html python3 pruebas/taberna.py [movil] [toma…] -> capt/tb_<p|m>_<toma>.jpg
# CU=4: los jarros de la bandeja (de 2 a 6)
# sala, menu, bandeja, posa, sienta, coge, mesa, brinda, bebe, ebrio, sale
import os,sys;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from playwright.sync_api import sync_playwright
CU=os.environ.get('CU','6');mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p'
MAS="""window.TOCA=t=>{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent!==null&&b.textContent.includes(t));if(!b)throw Error('no hay '+t+': '+[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|'));b.click();return 0};
window.T0=K.beb.T;window.OTRO=(nom,x,z,as)=>{const j=MUN.entra({nombre:nom,clave:nom,envia:()=>{}});if(as){j.as=as;MUN.todos({tipo:'aspecto',id:j.id,as})}j.reales=90;Object.assign(j,{marco:'p0',x,z,nivel:'cubierta',alto:{m:'p0',x,z,y:1.675},pasa:0,toca:true});return j.id};
window.DI=(id,m)=>{MUN.mensaje(MUN.gente.get(id),{tipo:'taberna',...m});return 0};window.LL=(id,k,a)=>{const j=MUN.gente.get(id),q=K.beb.M[k].as[a];Object.assign(j,{x:q.ex,z:q.ez,alto:{m:'p0',x:q.ex,z:q.ez,y:1.675},toca:true});DI(id,{v:'sienta',k,a});return !!j.asm};0"""
ASP=[[[3,1,0,3,4,2,1,0,0,0,0],1,2],[[1,4,0,2,2,3,1,1,0,0,0],0,3],[[4,3,1,4,1,4,1,0,0,0,0],1,1]]
class Juego:
    def __init__(s,p,quien=3):
        s.t=402.;s.b,s.g=abre(p,W,H,'entra&flota&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);s.e=s.g.evaluate;s.g.wait_for_function('K.pueblo.todo',timeout=300000);s.e(JS);s.e(MAS);s.e("document.querySelectorAll('.ui,#marca').forEach(e=>e.style.visibility='');0")
        s.e("YO().reales=100;K.co.reales=100;VE('p0',...K.beb.T[0].mostrador,1.2,.62,5.2);YO().alto={m:'p0',x:YO().x,z:YO().z,y:1.675};K.al({tipo:'sitio',marco:'p0',x:YO().x,z:YO().z,nivel:'cubierta',y:1.675});0")
        for _ in range(80):
            s.pasa(.1);s.g.wait_for_timeout(120)
            if s.e("K.beb.lista&&K.pueblo.dentro?.c.c==='taberna'"):break
        s.ids=[s.e("([n,x,z,a])=>OTRO(n,x,z,K.conCuerpo(...a))",[nn,*pp,a]) for nn,pp,a in list(zip(('Marta','Bruno','Inés'),((6.9,-17.2),(7.2,-16.6),(6.9,-18.2)),ASP))[:quien]]
    def pasa(s,q,dt=.05,calla=True):
        k=max(1,round(q/dt))   # aquí el servidor no oye los pasos: se le dice dónde está
        for i in range(k):s.t+=dt;s.e("""([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);const j=YO();if(!j.asm&&K.pos.marco==='puerto'&&MUN.hora>=(j.quieto||0)){j.x=K.pos.x;j.z=K.pos.z;j.alto={m:'p0',x:j.x,z:j.z,y:K.pos.y}}return 0}""",[dt,s.t,calla or i<k-1])
    def foto(s,x):s.pasa(.05,calla=False);s.g.wait_for_timeout(60);s.g.screenshot(path=f'capt/tb_{n}_{x}.jpg',quality=90,type='jpeg');print(x,s.e("[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|')+' '+JSON.stringify([K.pos.x,K.pos.z,K.beb.puntos].map(x=>+x.toFixed(2)))"),flush=True)
    def cam(s,*v):s.e("v=>{window.CERCA(...v);return 0}",list(v)) if v else s.e("()=>{window.CAM=null;return 0}")
if __name__=='__main__':
    q=[a for a in sys.argv[1:] if a!='movil'];quiere=lambda x:not q or x in q
    with sync_playwright() as p:
        J=Juego(p);e=J.e;J.pasa(1);J.foto('sala');e("TOCA('Pedir de beber')");J.pasa(.2);e(f"document.querySelectorAll('#tmenu .tcu button')[{int(CU)-1}].click();0");J.foto('menu');e("TOCA('Bandeja de')");J.pasa(.6);J.foto('bandeja')
        e("TOCA('Dejar')") if e("[...document.querySelectorAll('#manos button')].some(b=>b.textContent.includes('Dejar'))") else e("VE('p0',6.9,-17.4,1.2,.62,4.6);YO().alto={m:'p0',x:6.9,z:-17.4,y:1.675};K.al({tipo:'sitio',marco:'p0',x:6.9,z:-17.4,nivel:'cubierta',y:1.675});0")
        J.pasa(.3);J.foto('lleva');e("TOCA('Dejar')")
        for _ in range(80):
            J.pasa(.1)
            if e("!K.beb.va"):break
        J.pasa(.9);J.foto('posa');J.pasa(1.4);print(e("ids=>ids.map((i,k)=>LL(i,0,[0,2,3][k]))",J.ids));J.pasa(.3);e("TOCA('Sentarse')")
        for _ in range(80):
            J.pasa(.1)
            if e("!K.beb.va"):break
        J.pasa(.8);J.foto('sienta1');J.pasa(1.0);J.foto('sienta2');J.pasa(1.8);e("TOCA('Coger')");e("ids=>{ids.forEach(i=>DI(i,{v:'coge'}));return 0}",J.ids);J.pasa(.95);J.foto('coge');J.pasa(1.3);J.foto('mesa')
        e("TOCA('Proponer')");J.pasa(.3);e("ids=>{ids.forEach(i=>DI(i,{v:'brinda'}));return 0}",J.ids);J.pasa(1.25);J.foto('brinda');J.pasa(2.6);J.foto('bebe');J.pasa(3);e("()=>{const j=YO();j.eb={p:5.5,t:MUN.hora};return 0}");J.pasa(4);J.foto('ebrio');e("TOCA('Levantarse')");J.pasa(.8);J.foto('sale');J.pasa(3);J.foto('depie')
        print('errores',J.g.errores[:6]);J.b.close()
