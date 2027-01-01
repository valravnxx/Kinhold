# Soltar y cobrar la amarra, vistos desde fuera. python3 pruebas/amarras.py <barco> [movil] -> capt/am_<barco>_<p|m>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1000,640);bq=[a for a in sys.argv[1:] if a!='movil'][0]
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);e=g.evaluate
    e("window.HORA=undefined;window.MARCHA=1;window.T=500;window.av=(n,d=.05)=>{window.MUDO=1;for(let i=0;i<n;i++){window.T+=d;K.cuadro(d,window.T)}window.MUDO=0};window.J=()=>[...K.red.mundo.gente.values()].find(j=>j.id===K.co.yo);window.N=()=>K.red.mundo.naves.get(J().marco);window.PON=(q,n='cubierta')=>{const j=J(),M=K.red.mundo;if(j.fa)M.deja(j);Object.assign(j,{x:q.x,z:q.z,nivel:n,alto:null,toca:true});const m={tipo:'sitio',marco:j.marco,x:q.x,z:q.z,nivel:n};K.al({...m,x:m.x+3});K.al(m);av(6);return 0};0")
    def foto(n):e("av(1)");e("K.cuadro(.0001,window.T)");g.screenshot(path=f'capt/am_{bq}_{"m" if mo else "p"}_{n}.jpg',quality=86,type='jpeg',timeout=120000);print(n,e("[K.faena?.tipo,K.fase,K.pos.nivel,K.acciones().map(a=>a.t).join('|')].join(' ')"),flush=True)
    def bordo(f):e("([b,f])=>{const M=K.red.mundo,j=J();K.abordo(M,j,b,f,-1);M.a(j,{tipo:'sitio',marco:j.marco,x:j.x,z:j.z,nivel:j.nivel});av(4)}",[bq,f]);g.wait_for_function("b=>!!K.PROPIOS[b]",arg=bq,timeout=180000);e("av(20)")
    def faena(n,sitio,nivel='cubierta',c=None,antes='0',n2=20):
        e("([s,n,a])=>{const F=N().F;eval(a);PON(F[s],n);K.C.a=K.C.da=.3;K.C.d=5;0}",[sitio,nivel,antes]);foto(n+'0');e("([f,c])=>K.envia({tipo:'faena',f,c})",[n,c]);e("n=>av(n)",n2)
        if n in('halar','cobra','leva','bomba'):e("for(let i=0;i<24;i++){K.envia({tipo:'tira',n:1});K.tira(1);if(K.faena?.tipo==='leva')K.envia({tipo:'da',si:true});av(3)}")
        foto(n+'1');e("K.envia({tipo:'deja'});av(8)")
    bordo('amarrado')
    for c,s_ in(('popa','POPA'),('proa','PROA')):
        e("([s])=>{N().sale=0;N().flota=null;N().encargo.muelle=0;PON(N().F[s]);K.C.a=K.C.da=.9;K.C.b=K.C.db=.35;K.C.d=4;0}",[s_]);e("c=>{K.envia({tipo:'faena',f:'suelta',c});av(20)}",c);foto(c+'0_suelta')
        print(e("""c=>{const j=J(),n=N(),q=j.fa;return JSON.stringify([q,[...n.fa.entries()].map(x=>[x[0],x[1].quien]),n.tr?.length])}""",c)[:300])
        for k in range(9):e("K.envia({tipo:'nodo'});K.faena&&K.faena.q;av(5)")
        e("K.faena.q.hechos.length=0;K.faena.tipo='cobra';K.faena.ac=0;av(12)");print(e("JSON.stringify([J().fa,K.faena?.tipo,N().amarras])")[:300]);foto(c+'1');e("for(let i=0;i<3;i++){K.envia({tipo:'tira',n:1});K.tira(1);av(3)}");foto(c+'2');e("for(let i=0;i<4;i++){K.envia({tipo:'tira',n:1});K.tira(1);av(3)}");foto(c+'3')
    print('errores',g.errores[:4]);b.close()
