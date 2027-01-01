# Remendar, salar y pesar de principio a fin dentro del juego, con sucesos de verdad, y cuánto tiembla la imagen con fotogramas desiguales. PAGINA=… python3 pruebas/pesca_entera.py [cuter|balandra] [movil] [en] [red|sal|pesa|tiembla] -> capt/pw_…
import sys;sys.path.insert(0,'pruebas')
from pesca_vuelta import juego,manos,pesar,ID,B,n,mo
from playwright.sync_api import sync_playwright
ADAP="""t0=>{window.T_=t0;window.toca=(n,x,y)=>document.querySelector('#pesca').dispatchEvent(new PointerEvent('pointer'+n,{pointerId:1,clientX:x,clientY:y,bubbles:true,pointerType:'%s'}));window.avanza=s=>{window.MUDO=true;for(let k=Math.max(1,Math.round(s*30));k>0;k--){T_+=1/30;K.cuadro(1/30,T_)}};
Object.defineProperty(window,'COSE',{configurable:true,get:()=>K.faPez?.COSE||{centro:K.cam.position.clone()}});Object.defineProperty(window,'SAL',{configurable:true,get:()=>K.faPez.SAL});window.enPlano=(x,y,z)=>{const v=K.cam.position.clone().set(x,y,z);K.faPez.PL.localToWorld(v).project(K.cam);return[(v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight]};window.SAL_perfil=(p,s)=>K.perfilPez(p.e,s)[0];return 0}"""%('touch' if mo else 'mouse')
MIDE="""([des,P])=>{const q=[];let h=7;const az=()=>((h=Math.imul(h,1103515245)+12345|0)>>>1)/2147483648;window.MUDO=true;for(let i=0;i<260;i++){const d=des?[.006,.012,.018,.035,.05][az()*5|0]:.0167;T_+=d;K.cuadro(d,T_);K.cam.updateMatrixWorld();K.cam.matrixWorldInverse.copy(K.cam.matrixWorld).invert();if(i<60)continue;const G=K.faPez.PL||K.faPez.RO.g;G.updateWorldMatrix(true,true);const o=[];for(const p of P){const v=K.cam.position.clone().set(...p);G.localToWorld(v);v.project(K.cam);o.push((v.x+1)/2*innerWidth,(1-v.y)/2*innerHeight)}q.push(o)}let m=0,s=0,n=0;for(let i=2;i<q.length;i++)for(let c=0;c<q[0].length;c++){const a=Math.abs(q[i][c]-2*q[i-1][c]+q[i-2][c]);m=Math.max(m,a);s+=a;n++}return 'máximo '+m.toFixed(2)+' px, media '+(s/n).toFixed(3)}"""
q=[a for a in sys.argv[1:] if a not in('movil','cuter','balandra','en')];quiere=lambda x:not q or x in q
with sync_playwright() as p:
    b,g=juego(p,'en' in sys.argv);e=g.evaluate;pasa,foto,D=manos(g,'pw')
    def sinc():g.t[0]=e('T_')
    e(f"PES('{ID}','cobra')");pasa(.5);e('VUELTA(5)');pasa(1);e(ADAP,g.t[0]);e(open('pruebas/pesca_cose_robot.js').read());e(open('pruebas/pesca_sala_robot.js').read())
    def entra(f):
        e("K.envia({tipo:'pesca',f:'%s',v:'empieza'});0"%f);pasa(.3);g.wait_for_timeout(2500);print('entra',f,e("[NV().pe.paso,NV().fase,JSON.stringify(NV().pe.vu),document.querySelector('#dice').textContent,document.querySelector('#pesca').hidden,K.pos.marco,YO().marco,YO().nivel,YO().fa,YO().ap,YO().carga,YO().caido,MUN.hora,[...NV().cuadrilla],YO().id,YO().x,YO().z]"));g.wait_for_function('K.faPez?.modo',timeout=90000);pasa(1.5);e('t=>{T_=t;return 0}',g.t[0])
    if quiere('red') or quiere('tiembla'):
        entra('red')
        if quiere('tiembla'):print('red parejos',e(MIDE,[False,[[0,1.4,0],[.3,1.5,0],[0,1.2,.1]]]),'| desiguales',e(MIDE,[True,[[0,1.4,0],[.3,1.5,0],[0,1.2,.1]]]))
        t0=e('T_');print('corta',e('ROB.corta()'));sinc();foto('red_teje',.3);e('t=>{T_=t;return 0}',g.t[0]);print('teje',e('ROB.teje(3)'));sinc();foto('red_medio',.1);e('t=>{T_=t;return 0}',g.t[0]);print('teje',e('ROB.teje()'));sinc();foto('red_fin',.6);print('tarda',round(g.t[0]-t0),'s');pasa(3);print('acabada',e('[K.faPez?.modo??null,NV().pe.vu.red]'));foto('red_hecha',.5);e('t=>{T_=t;return 0}',g.t[0])
    if quiere('sal') or quiere('tiembla'):
        entra('sal')
        if quiere('tiembla'):print('sal parejos',e(MIDE,[False,[[0,.74,.4],[.3,.74,.4],[0,0,1]]]),'| desiguales',e(MIDE,[True,[[0,.74,.4],[.3,.74,.4],[0,0,1]]]))
        t0=e('T_');print('fresco',e('SR.fresco()'),e('SAL.S.peces.map(p=>p.tipo+" "+p.est)'))
        for k in range(7):
            if e('SAL.S.fin'):break
            r=[e('SR.mesa()'),e('SR.cabeza()'),e('SR.lomo()')]
            if k==0:sinc();foto('sal_abre',.8);e('t=>{T_=t;return 0}',g.t[0])
            e('avanza(.8)');r.append(e('SR.sal(12)'))
            if k==0:sinc();foto('sal_sal',.1);e('t=>{T_=t;return 0}',g.t[0])
            r.append(e('SR.cajon()'));print(r)
        sinc();foto('sal_fin',.2);print('tarda',round(g.t[0]-t0),'s');pasa(3);print('acabada',e('[K.faPez?.modo??null,NV().pe.vu.sal,NV().encargo.p]'));foto('sal_hecha',.5)
    if quiere('pesa') or quiere('tiembla'):
        e("PESA(1,'jjppp')");pasa(1);g.wait_for_timeout(6000);pasa(2);e("K.envia({tipo:'pesca',f:'pesa',v:'empieza'});0");pasa(.5);foto('pesa1',1.5);e('t=>{T_=t;return 0}',g.t[0])
        if quiere('tiembla'):print('pesa parejos',e(MIDE,[False,[[0,1.7,0],[.5,1.2,0]]]),'| desiguales',e(MIDE,[True,[[0,1.7,0],[.5,1.2,0]]]));sinc()
        pesar(g,pasa,foto if quiere('pesa') else lambda *a:0,D)
    print([x[:300] for x in g.errores[:4]]);b.close()
