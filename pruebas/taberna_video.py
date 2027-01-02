# Vídeos de la taberna, dentro del juego y a su velocidad. PAGINA=… python3 pruebas/taberna_video.py [toma…] -> capt/vt_<toma>/NNNN.jpg, FPS por segundo
# pide (pedir y llevar la bandeja), sienta (sentarse y coger), brinda (brindis de cerca y de lejos), cerca (el brindis, de cerca), ebrio (beber, levantarse y andar)
import sys,os,shutil
sys.path.insert(0,'pruebas');import taberna as T
from playwright.sync_api import sync_playwright
FPS=16;T.W,T.H=960,600;CER=(-2.3,1.5,.35,.75)   # desde dónde se ve el brindis de cerca, respecto de la mesa
class V(T.Juego):
    def toma(s,x):s.d=f'capt/vt_{x}';shutil.rmtree(s.d,ignore_errors=True);os.makedirs(s.d);s.i=0
    def rueda(s,q,hasta=None):
        for _ in range(round(q*FPS)):
            s.pasa(1/FPS,dt=1/FPS,calla=False);s.g.screenshot(path=f'{s.d}/{s.i:04d}.jpg',quality=88,type='jpeg');s.i+=1
            if hasta and s.e(hasta):break
    def va(s):s.rueda(7,"!K.beb.va")
    def vestidos(s):
        for _ in range(60):
            if s.e("ids=>ids.every(i=>K.co.gente.get(i)?.v?.vestido)",s.ids):return
            s.pasa(.2);s.g.wait_for_timeout(150)
        print('sin vestir')
    def teclas(s,x,z):
        """hacia ese punto, con las teclas: la más parecida de las ocho direcciones"""
        import math
        px,pz,ca=s.e("[K.pos.x,K.pos.z,K.C.a]");a=math.atan2(x-px,z-pz)-ca;mx,mz=-math.sin(a),math.cos(a);q={k for k,si in(('w',mz>.38),('s',mz<-.38),('a',mx<-.38),('d',mx>.38)) if si}
        for k in s.pul-q:s.g.keyboard.up(k)
        for k in q-s.pul:s.g.keyboard.down(k)
        s.pul=q;return math.hypot(x-px,z-pz)
    pul=set()
    def suelta(s):
        for k in s.pul:s.g.keyboard.up(k)
        s.pul=set()
    def anda(s,x,z,graba,tope=6):
        for _ in range(round(tope*FPS)):
            if s.teclas(x,z)<.25:break
            s.rueda(1/FPS) if graba else s.pasa(1/FPS,dt=1/FPS)
        s.suelta()
if __name__=='__main__':
    q=sys.argv[1:] or ['pide','sienta','brinda','cerca','ebrio'];quiere=lambda x:x in q
    with sync_playwright() as p:
        J=V(p);e=J.e;toca=lambda t:e("t=>TOCA(t)",t);J.vestidos();J.pasa(1);M=e("()=>{const L=K.beb.M[0];return [L.x,L.z]}");hay=lambda t:e("t=>[...document.querySelectorAll('#manos button')].some(b=>b.textContent.includes(t))",t)
        def toma(x):
            if quiere(x):J.toma(x)
        def r(x,s,h=None):
            if quiere(x):J.rueda(s,h)
            else:
                for _ in range(round(s/.1)):
                    J.pasa(.1)
                    if h and e(h):break
        toma('pide');r('pide',1);toca('Pedir de beber');r('pide',1.4);e("document.querySelectorAll('#tmenu .tcu button')[5].click();0");r('pide',.7);toca('Bandeja de');r('pide',1.2);print('mesa',M,e("[K.pos.x,K.pos.z]"))
        for w in((7.9,-18.0),(6.6,-17.5)):J.anda(*w,quiere('pide'))
        print('llega',e("[K.pos.x,K.pos.z]"),hay('Dejar'));r('pide',.4);toca('Dejar');r('pide',7,"!K.beb.va");r('pide',2.6)
        cerca=lambda si:(J.cam(M[0]+CER[0],1.675+CER[1],M[1]+CER[2],M[0],1.675+CER[3],M[1]) if si else J.cam(),e("v=>{document.querySelectorAll('.ui,#marca,#manos,#nombres,.nom').forEach(e=>e.style.visibility=v);return 0}",'hidden' if si else ''))
        acerca=lambda pos:e("([ids,pos])=>{ids.forEach((id,i)=>{const j=MUN.gente.get(id),q=K.beb.M[0].as[pos[i]];Object.assign(j,{x:q.ex,z:q.ez,giro:q.giro,alto:{m:'p0',x:q.ex,z:q.ez,y:1.675},toca:true})});return 0}",[J.ids,pos])
        mio=e("()=>{const L=K.beb.M[0].as,d=a=>Math.hypot(a.ex-K.pos.x,a.ez-K.pos.z);return [0,1,2,3].sort((a,b)=>d(L[a])-d(L[b]))[0]}");libres=[a for a in(2,3,0,1) if a!=mio];acerca(libres);J.pasa(1.2)
        toma('sienta');cerca(1);J.pasa(.6);r('sienta',.3);toca('Sentarse');r('sienta',7,"!K.beb.va");r('sienta',.3);print('sitio',mio,e("()=>YO().asm.a"))
        for k,i in enumerate(J.ids):print(e("([i,a])=>LL(i,0,a)",[i,libres[k]]));r('sienta',.55)
        r('sienta',3.2);toca('Coger')
        for i in J.ids:r('sienta',.45);e("i=>DI(i,{v:'coge'})",i)
        r('sienta',2.6)
        for x in('cerca','brinda'):
            toma(x)
            if x=='brinda':cerca(0);J.pasa(.3)
            r(x,.5);toca('Proponer');r(x,.6)
            for i in J.ids:e("i=>DI(i,{v:'brinda'})",i);r(x,.25)
            r(x,7.2)
        toma('ebrio');e("()=>{K.C.d=4;return 0}")
        e("()=>{const j=YO();j.eb={p:5.5,t:MUN.hora};return 0}");r('ebrio',.8);toca('Beber');r('ebrio',5);toca('Levantarse');r('ebrio',4)
        for w in((7.9,-18.0),(9.0,-19.0),(7.9,-18.0)):J.anda(*w,quiere('ebrio'),5)
        r('ebrio',2.6);print('errores',J.g.errores[:5]);J.b.close()
