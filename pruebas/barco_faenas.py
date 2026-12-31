# Todas las faenas de un barco, con la cámara del juego. python3 pruebas/barco_faenas.py bergantin [movil] -> capt/bf_<p|m>_<faena>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1000,640);bq=[a for a in sys.argv[1:] if a!='movil'][0]
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);e=g.evaluate
    e("window.HORA=undefined;window.MARCHA=1;window.T=500;window.av=(n,d=.05)=>{window.MUDO=1;for(let i=0;i<n;i++){window.T+=d;K.cuadro(d,window.T)}window.MUDO=0};window.J=()=>[...K.red.mundo.gente.values()].find(j=>j.id===K.co.yo);window.N=()=>K.red.mundo.naves.get(J().marco);window.PON=(q,n='cubierta')=>{const j=J(),M=K.red.mundo;if(j.fa)M.deja(j);Object.assign(j,{x:q.x,z:q.z,nivel:n,alto:null,toca:true});const m={tipo:'sitio',marco:j.marco,x:q.x,z:q.z,nivel:n};K.al({...m,x:m.x+3});K.al(m);av(6);return 0};0")
    def foto(n):e("av(1)");e("K.cuadro(.0001,window.T)");g.screenshot(path=f'capt/bf_{"m" if mo else "p"}_{n}.jpg',quality=86,type='jpeg',timeout=120000);print(n,e("[K.faena?.tipo,K.fase,K.pos.nivel,K.acciones().map(a=>a.t).join('|')].join(' ')"),flush=True)
    def bordo(f):e("([b,f])=>{const M=K.red.mundo,j=J();K.abordo(M,j,b,f,-1);M.a(j,{tipo:'sitio',marco:j.marco,x:j.x,z:j.z,nivel:j.nivel});av(4)}",[bq,f]);g.wait_for_function("b=>!!K.PROPIOS[b]",arg=bq,timeout=180000);e("av(20)")
    def faena(n,sitio,nivel='cubierta',c=None,antes='0',n2=20):
        e("([s,n,a])=>{const F=N().F;eval(a);PON(F[s],n);K.C.a=K.C.da=.3;K.C.d=5;0}",[sitio,nivel,antes]);foto(n+'0');e("([f,c])=>K.envia({tipo:'faena',f,c})",[n,c]);e("n=>av(n)",n2)
        if n in('halar','cobra','leva','bomba'):e("for(let i=0;i<24;i++){K.envia({tipo:'tira',n:1});K.tira(1);if(K.faena?.tipo==='leva')K.envia({tipo:'da',si:true});av(3)}")
        foto(n+'1');e("K.envia({tipo:'deja'});av(8)")
    bordo('mar');foto('cubierta');e("K.C.da=K.C.a=3.4;K.C.d=9;av(20)");foto('popa');e("K.C.d=16;K.C.db=K.C.b=.35;av(30)");foto('lejos');e("K.C.d=5;PON(N().F.TIMON)");e("K.acciones().find(a=>/timón/.test(a.t))?.f();av(30)");foto('timon');e("K.envia({tipo:'timon',v:'ata'});av(10)");foto('atado')
    faena('halar','DRIZA',antes="N().ap.mayor=.3;N().ap.vueltas=0");faena('nudo','DRIZA',antes="N().ap.mayor=1;N().ap.vueltas=0")
    faena('fondo','MOLINETE',antes="N().b.v=.5;N().m.costaEn=()=>100");faena('leva','MOLINETE',antes="Object.assign(N().anc,{estado:'fondo',cabo:30,prof:12,x:N().b.x+20,z:N().b.z+20})")
    faena('bomba','BOMBA','sollado',antes="N().agua=.5;N().anc.estado='arriba';N().anc.cabo=0");faena('trinca','BODEGA','sollado',antes="N().trinca=0")
    e("PON(N().F.BODEGA,'sollado');K.C.da=2;av(20)");foto('bodega')
    if bq=='bergantin' :
        bordo('mar');e("N().ap.mayor=0;N().ap.tom=0;PON(N().F.SITIO.obenque[0])");e("K.envia({tipo:'faena',f:'aferrar'});for(let i=0;i<20;i++){K.envia({tipo:'tira',n:1});av(4)}");foto('aferrar1');e("for(let i=0;i<60;i++){K.envia({tipo:'tira',n:1});av(4)}");foto('aferrar2');e("for(let i=0;i<4;i++){K.envia({tipo:'nodo'});av(6)}av(20)");foto('aferrar3');e("K.envia({tipo:'deja'});av(80)")
    bordo('amarrado');foto('muelle');faena('suelta','POPA',c='popa',antes="N().sale=0;N().flota=null;N().encargo.muelle=0")
    print('errores',g.errores[:4]);b.close()
