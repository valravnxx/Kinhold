# Calar y cobrar la red dentro del juego. python3 pruebas/pesca.py [cuter|balandra] [movil] [en] [toma…] -> capt/pe_<barco>_<p|m>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p';B='cuter' if 'cuter' in sys.argv else 'balandra';ID='carga' if B=='cuter' else 'balandra'
MAS="""window.PES=(tipo,paso)=>{const M=MUN,j=YO();if(!M.naveDe(j)){const o=M.tablon.l[0].find(o=>o.tipo===tipo);Object.assign(j,{marco:'p0',x:-4.4,z:-10});M.mensaje(j,{tipo:'toma',id:o.id})}const n=M.naveDe(j),id=window.NID=n.id;n.trabajo.tipo='pesca';n.trabajo.a=n.trabajo.de=0;if(!n.pe)n.pe={paso:'ida',t:0,cal:.9,quien:null,sem:0,nivel:0,t0:0,npc:0};Object.assign(n.pe,{paso,t:0,quien:null,npc:0,cal:.9});n.fase='mar';n.lejos=true;n.faenado=false;n.fa.clear();n.ma.cola=[];n.amarras.proa=n.amarras.popa=false;Object.assign(n.b,{x:-5430,z:-7560,rumbo:1.3,v:.3});n.ap.mayor=0;n.cuadrilla.add(j.id);j.nave=id;const s=n.F.PESCA[paso];n.pe.t=-1e6;M.cambio(n);VE(id,s.x,s.z,paso==='cala'?3.1:-1.4,.35,6);return [n.trabajo.tipo,n.pe.paso]};
window.cam_=()=>K.faPez.B.cam;window.PAN=(p,G)=>{const v=p.clone();G.localToWorld(v);v.project(K.cam);return[(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]};0"""
if __name__=='__main__':
    q=[a for a in sys.argv[1:] if a not in('corto','movil','cuter','balandra','en')];quiere=lambda x:not q or x in q
    with sync_playwright() as p:
        b,g=abre(p,W,H,'entra&todo&calidad='+('baja' if mo else 'media')+('&tactil' if mo else '')+('&idioma=en' if 'en' in sys.argv else ''),mo);g.wait_for_function('K.PROPIOS.'+B+'&&K.pueblo.todo',timeout=300000);t=[500.];e=g.evaluate;e(JS);e(MAS)
        def pasa(s,dt=1/30,ver=False):
            k=max(1,round(s/dt))
            for i in range(0,k,20):
                m=min(20,k-i);e('([d,t,m,u])=>{for(let i=0;i<m;i++){window.MUDO=!(u&&i>=m-2);K.cuadro(d,t+d*(i+1))}return 0}',[dt,t[0],m,ver and i+m>=k]);t[0]+=dt*m
        def foto(x,s=.1):
            pasa(s,ver=True);g.wait_for_timeout(150);g.screenshot(path=f'capt/pe_{B}_{n}_{x}.jpg',quality=90,type='jpeg');print(x,e("[K.F.tipo,K.faPez?.modo,K.faPez?.CALA.C?.fase,K.faPez?.R&&K.faPez.L.map(p=>p.est).join(','),K.E.tri,K.E.lla,[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|'),document.querySelector('#meta')?.textContent,document.querySelector('#pesca .dice').textContent]"),g.errores[:3],flush=True)
        def entra(paso):
            print(e(f"PES('{ID}','{paso}')"));pasa(1.5);foto(paso+'0');e("K.envia({tipo:'pesca',v:'empieza'});0");pasa(.3);g.wait_for_timeout(3000);g.wait_for_function('K.faPez?.modo',timeout=60000);e('NV().pe.t0-=100;window.T0_=MUN.tic.bind(MUN);MUN.tic=()=>{};0');foto(paso+'_ayuda',.3);e("document.querySelector('#pesca .aok').click();0");foto(paso+'1',1.0)
        D=lambda t,x,y:e("([t,x,y])=>{document.querySelector('#pesca').dispatchEvent(new PointerEvent('pointer'+t,{pointerId:1,clientX:x,clientY:y,bubbles:true}));return 0}",[t,x,y])
        def echa(i):
            x,y=e(f"PAN(K.faPez.CALA.cosas[{i}].p,K.faPez.CALA.CL)");D('down',x,y)
            for k in range(1,13):D('move',x,y-k*H*.035);pasa(1/30)
            D('up',x,y-H*.42);pasa(1/30)
        if quiere('cala'):
            entra('cala');echa(0);foto('cala2',.8);echa(1);foto('cala3',3);'corto' in sys.argv and sys.exit()
            for i in range(200):
                s=e("(()=>{const C=K.faPez.CALA.C;return[C.fase,C.sigma,C.lios.findIndex(l=>l.est==='corre'&&l.k>.5)]})()")
                if s[0]!='corre':break
                if s[2]>=0:
                    a=e(f"(()=>{{const l=K.faPez.CALA.C.lios[{s[2]}],p=l.p||l.v;return p?[...PAN(p,K.faPez.CALA.CL),...PAN(p.clone().setX(l.lado*.62),K.faPez.CALA.CL)]:null}})()")
                    if a:
                        D('down',a[0],a[1])
                        for k in range(1,13):D('move',a[0]+(a[2]-a[0])*k/12,a[1]);pasa(1/30)
                        D('up',0,0);continue
                if abs(s[1])>.08:x,y=e(f"PAN(K.faPez.CALA.cosas[0].p.clone().set({.36 if s[1]>0 else -.36},.05,.1),K.faPez.CALA.CL)");D('down',x,y);pasa(.15);D('up',x,y)
                else:pasa(.15)
                if i==60:foto('cala4')
            foto('cala5',3);echa(2);e('MUN.tic=T0_;0');foto('cala6',.6);pasa(4);print('después',e("[K.faPez?.modo??null,NV().pe.paso,NV().pe.cal]"));foto('cala7',1)
        if quiere('cobra'):
            entra('cobra');foto('cobra2',4);'corto' in sys.argv and sys.exit();e("(()=>{for(const p of K.faPez.L)p.est='monton';return 0})()") if 0 else None;foto('cobra3',6)
            e("document.querySelector('#pesca .atras').click();0");foto('cobra4',1.2);print('deja',e("[K.faPez?.modo??null,NV().pe.paso,NV().pe.quien]"))
        b.close()
