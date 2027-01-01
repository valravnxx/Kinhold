# ¿Tiembla la imagen con fotogramas desiguales? Mide cuánto salta en pantalla un punto fijo del barco (segunda diferencia, en píxeles) al calar y al cobrar. python3 pruebas/tiembla.py [cuter|balandra] [movil]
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
        MIDE="""(des)=>{const q=[];let h=7;const az=()=>((h=Math.imul(h,1103515245)+12345|0)>>>1)/2147483648;window.MUDO=true;for(let i=0;i<260;i++){const d=des?[.006,.012,.018,.035,.05][az()*5|0]:.0167;window.T_+=d;K.cuadro(d,window.T_);K.cam.updateMatrixWorld();K.cam.matrixWorldInverse.copy(K.cam.matrixWorld).invert();const G=K.faPez.B_?.G||window.GB();G.updateMatrixWorld(true);if(i<60)continue;const o=[];for(const p of window.PTS){const v=K.cam.position.clone().set(...p);G.localToWorld(v);v.project(K.cam);o.push((v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight)}q.push(o)}let m=0,s=0,n=0;for(let i=2;i<q.length;i++)for(let c=0;c<q[0].length;c++){const a=Math.abs(q[i][c]-2*q[i-1][c]+q[i-2][c]);m=Math.max(m,a);s+=a;n++}const a0=K.cam.position;return 'cámara en '+a0.x.toFixed(2)+','+a0.y.toFixed(2)+' máximo '+m.toFixed(2)+' px, media '+(s/n).toFixed(3)}"""
        for paso in('cala','cobra'):
            entra(paso);e("t=>{MUN.tic=window.T0_;window.T_=t;window.GB=()=>K.co.naves.get?.(NID)?.vista?.grupo||K.propio?.grupo||K.faPez.CALA.CL.parent;return 0}",t[0])
            e("()=>{const G=GB(),v=K.cam.position.clone();K.cam.getWorldDirection(v);const c=K.cam.position.clone().addScaledVector(v,2);G.worldToLocal(c);window.PTS=[[c.x,c.y,c.z],[c.x+.5,c.y,c.z],[c.x,c.y+.4,c.z+.3]];return 0}")
            print(B,n,paso,'parejos:',e(MIDE,False),'| desiguales:',e(MIDE,True),flush=True);t[0]=e("window.T_");e("K.envia({tipo:'deja'});0");pasa(2)
        print(g.errores[:3]);b.close()
