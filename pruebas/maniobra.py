# la maniobra en cada barco: tirando y aflojando, cazando y largando. python3 maniobra.py f0 [movil]
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
src=open('pruebas/barco_faenas.py').read();ini=src[src.index('    e("window.HORA')+4:src.index('    def foto')].rstrip()
mo='movil' in sys.argv;b_=sys.argv[1];tag=b_+('m' if mo else 'p');W,H=(390,780) if mo else (1100,680)
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&flota&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);e=g.evaluate
    exec(ini)
    tipo={'f0':'cuter','f1':'balandra','f2':'bergantin','f3':'urca','f4':'fragata'}[b_]
    e("(()=>{const M=K.red.mundo,j=J(),n=K.abordoFlota(M,j,'%s');M.a(j,{tipo:'sitio',marco:j.marco,x:j.x,z:j.z,nivel:j.nivel});av(4)})()"%b_);g.wait_for_function("()=>!!K.PROPIOS.%s"%tipo,timeout=300000);e("av(30)")
    def foto(n):e("av(1)");e("K.cuadro(.0001,window.T)");g.screenshot(path=f'capt/mn_{tag}_{n}.png',timeout=120000);print(tag,n,e("JSON.stringify([K.faena?.tipo,N().bz&&[N().bz.paso,+N().bz.k.toFixed(2),+N().bz.ten.toFixed(2),N().bz.lado],+N().ap.escota.toFixed(2),[...N().fa].map(q=>q[0]+q[1].quien),K.acciones().map(a=>a.t)])"),flush=True)
    for s,(de,a) in(('caza',(.62,.2)),('larga',(.1,.62))):
      for c in('tira','afloja'):
        e("(()=>{let k=0;while(N().bz&&k++<4000)av(1);N().ap.escota=%s;N().ultBz=-99;N().bracea(%s);av(20);const s=N().F.BRAZAS(%d,N().bz.lado);PON({x:s.x,z:s.z-.3});K.C.da=K.C.a=0;K.C.d=6;av(150)})()"%(de,a,3 if c=='afloja' else 0))
        if c=='tira':foto(s+'_0orden')
        e("(()=>{K.envia({tipo:'faena',f:'braza',c:'%s'});av(40)})()"%c)
        if s=='caza' and c=='tira':foto(s+'_1espera')
        e("(()=>{for(let i=0;i<1400&&N().bz?.paso!=='tira';i++)av(1);const z=N().bz;while(window.T<z.t0+2.2*2-.1)av(1)})()");foto(s+'_'+c)
        if s=='caza' and c=='tira':
            e("(()=>{dispatchEvent(new KeyboardEvent('keydown',{code:'KeyS'}));dispatchEvent(new KeyboardEvent('keyup',{code:'KeyS'}));av(4)})()");foto(s+'_tiron')
        e("K.envia({tipo:'deja'});av(3)")
    print(tag,'errores',g.errores[:4]);b.close()
