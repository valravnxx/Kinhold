# Navegar con tu propio barco: el tablón, el barco en el muelle, subir, la carta, soltar, la mar y llegar. PAGINA=http://… python3 pruebas/propio.py [movil] [ingles] [puerto=0] [viaje|bota|otro] -> capt/pr_<p|m>_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
A=sys.argv;mo='movil' in A;en='ingles' in A;W,H=(390,844) if mo else (1280,800);N=int(next((a[7:] for a in A if a.startswith('puerto=')),0));n=('m' if mo else 'p')+('e' if en else '')+str(N);t=[500.]
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else '')+('&idioma=en' if en else ''),mo);e=g.evaluate
    e("N=>{window.N=N;window.MUN=K.red.mundo;window.PASO=MUN.m_paso;MUN.m_paso=()=>{};window.J_=()=>[...MUN.gente.values()].find(j=>j.id===K.co.yo);window.V_=()=>MUN.naves.get('vo1');return 0}",N)
    def pasa(k,dt=.1,ver=False):
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],not ver and i<k-1])
    def foto(x):pasa(1,.03);g.wait_for_timeout(120);pasa(1,.03);g.screenshot(path=f'capt/pr_{n}_{x}.jpg',quality=90,type='jpeg');print(x,flush=True)
    def pon(m,x,z,a,b_=.35,d=8,nv='cubierta'):
        e("""([m,x,z,a,b,d,nv])=>{const q={tipo:'sitio',marco:m,x,z,nivel:nv};if(m[0]==='p')q.y=K.PUERTOS[+m.slice(1)].pueblo.alt(x,z)+1.68;K.al({...q,x:x+.3,z:z+1.5});K.al(q);Object.assign(J_(),{marco:m,x,z,nivel:nv,alto:q.y?{m,x,z,y:q.y}:null,pasa:0});K.C.a=a;K.C.b=b;K.C.d=d;return 0}""",[m,x,z,a,b_,d,nv])
    def boton(x):e("t=>{const b=[...document.querySelectorAll('button')].find(b=>b.getClientRects().length&&t.split('|').some(q=>b.textContent.includes(q)));if(!b)throw Error('no hay '+t+': '+[...document.querySelectorAll('button')].filter(b=>b.getClientRects().length).map(b=>b.textContent).join(' / '));b.click();return 0}",x)
    def espera(c,k=300):
        for _ in range(k):
            if e(c):return
            g.wait_for_timeout(100);e("([d,t])=>{window.MUDO=true;K.cuadro(d,t);return 0}",[.1,t[0]]);t[0]+=.1
        raise Exception('no llega: '+c)
    def vista(x,c,a,pto=None):   # la cámara donde se le diga, en medidas del barco o del puerto
        e("([a,b,p])=>{window.CAM=(cP,cO,up,o)=>{const q=p===null?K.propio.grupo:o.pv[p];q.localToWorld(cP.set(...a));q.localToWorld(cO.set(...b));up.set(0,1,0)};return 0}",[c,a,pto]);pasa(3);foto(x);e("()=>{window.CAM=null;return 0}")
    def dicho():return e("[...document.querySelectorAll('#meta,#manos button,#dicho,.dice')].filter(b=>b.getClientRects().length).map(b=>b.textContent).join(' | ')")
    T=e("N=>[K.PUERTOS[N].tablon.x,K.PUERTOS[N].tablon.z]",N)
    if 'bota' in A:   # recién botado: del pie de la grada al muelle
        pon('p3',22,-4,2.6,.3,12);pasa(4);g.wait_for_function('K.pueblos[3].todo',timeout=300000);e("()=>{MUN.bota({id:'o1',nombre:'La Yara',de:'valravnx',barco:'cuter',clave:J_().clave||J_().id});return 0}")
        for k in range(9):e("t=>{window.T_=t;window.LAZO=setInterval(()=>{window.MUDO=true;K.cuadro(.05,T_+=.05)},50);return 0}",t[0]);g.wait_for_timeout(1500 if k<2 else 24000);t[0]=e("()=>{clearInterval(LAZO);return T_}");pasa(2);e("()=>{window.ver_=V_()?[V_().fase,V_().b.x|0,V_().b.z|0]:0;return 0}");print(e("ver_"),e("!!K.obra.liso?.grupo.visible"));vista(f'bota_{k:02d}',[-6,16,10],[24,1,64],3)
    elif N==2:   # Los Hornos: fondeado fuera, y a bordo en el bote de un pescador
        pon('p2',T[0],T[1]+1.5,3.1);pasa(4);e("()=>{const j=J_();j.barcos=[{id:'o1',tipo:'cuter',nombre:'La Yara',puerto:2,permisos:[]}];MUN.traeBarcos(j);MUN.diceBarcos(j);return 0}");pasa(4);g.wait_for_function('K.pueblos[N].todo',timeout=300000);print(e("[V_().fase,V_().enRada]"));boton('tablón|board');pasa(2);foto('0_tablon');g.keyboard.press('Escape');pasa(1)
        pon('p2',1.5,27,.3,.2,9);espera("!!K.PROPIOS.cuter_liso",900);pasa(10);foto('1_escala');print(dicho());boton('Ir en bote|Take a boat');g.wait_for_timeout(1400);pasa(20);foto('2_a_bordo');print(dicho());b0=e("[V_().b.x-K.PUERTOS[2].x,V_().b.z-K.PUERTOS[2].z]");vista('2_alto',[-50,30,-40],[0,4,0])
        boton('a tierra en un bote|ashore in a boat');g.wait_for_timeout(1400);pasa(20);foto('3_en_tierra')
    else:
        pon(f'p{N}',T[0],T[1]+1.5,3.1);pasa(4);e("N=>{const j=J_();j.barcos=[{id:'o1',tipo:'cuter',nombre:'La Yara',puerto:N,permisos:[['x','Bea']]}];MUN.traeBarcos(j);MUN.diceBarcos(j);return 0}",N);pasa(4);g.wait_for_function('K.pueblos[N].todo',timeout=300000);pasa(5)
        if 'corto' not in A:
          print(e("[V_().fase,V_().atraque]"));boton('tablón|board');pasa(2);foto('0_tablon');g.keyboard.press('Escape');pasa(1)
          q=e("()=>{const a=V_().A;return [a.en(1.6),a.en(.3)]}");pon(f'p{N}',q[1]['x'],q[1]['z'],.8,.3,11);espera("!!K.PROPIOS.cuter_liso&&!!K.act",600);pasa(10);foto('1_muelle');print(dicho());pon(f'p{N}',q[0]['x'],q[0]['z'],.8,.3,9);pasa(6);print(dicho())
          L=e("()=>{const a=V_().A;return [a.x,a.z]}");vista('2_alto',[L[0]-20,26,L[1]+30],[L[0],0,L[1]],N);vista('2_lado',[L[0]+9,4,L[1]-19],[L[0],2,L[1]],N)
          boton('Subir a bordo|Go aboard|Board');pasa(45);foto('3_a_bordo');print(dicho());foto('3b')
          pon('vo1',.98,-4,2.6);pasa(5);foto('4_cubierta');print(dicho());boton('Tu barco|Your ship');pasa(1);foto('5_tu_barco');g.keyboard.press('Escape')
        espera("!!K.PROPIOS.cuter_liso",900) if e("!!K.co.naves.get('vo1')") else 0
        pon('vo1',.62,-4.6,3.1,.4,7);pasa(5);print(e('[K.tabl.abierto,K.pos.x,K.pos.z,K.pos.nivel]'),dicho());foto('6_antes');boton('Mirar la carta|chart');pasa(2);foto('6_carta')
        e("()=>{const c=K.carta,q=c.bocas[N?0:1];c.puntos=[{x:q.x,z:q.z,puerto:q.puerto}];return 0}");pasa(1);foto('6_carta_b');e("N=>{K.carta.cierra();MUN.mensaje(J_(),{tipo:'ruta',p:window.RUTA_(N,N?0:1)});return 0}",N) if e("!!window.RUTA_") else boton('Trazar|Marcar|Set');pasa(3);print('ruta',e("V_().ruta.p.length"),dicho())
        pon('vo1',-.98,-6.6,2.6,.4,7);pasa(4);foto('7_amarra');print(dicho());e("()=>{V_().sueltaAmarra('popa');V_().sueltaAmarra('proa');return 0}");pasa(60);foto('8_sale')
        e("()=>{const n=V_();n.ap.mayor=1;n.ap.foques=1;n.ap.vueltas=3;n.ap.firme=1;return 0}")
        for k in range(3):pasa(150);foto(f'9_sale_{k}')
        espera("V_().fase==='mar'",2500);pasa(20);pon('vo1',.98,-4.4,2.8,.3,16);pasa(60);foto('a_mar');print(dicho());vista('a_mar_lado',[-26,7,6],[0,5,0]);pon('vo1',.3,-3,0,.3,4,'sollado');pasa(20);foto('a_sollado')
        D=0 if N else 1;pon('vo1',.98,-4,2.8,.3,14);e("D=>{const n=V_(),q=K.PUERTOS[D],r=q.rumbo,x=-30,z=560;n.b.x=q.x+Math.cos(r)*x+Math.sin(r)*z;n.b.z=q.z-Math.sin(r)*x+Math.cos(r)*z;n.b.rumbo=r+Math.PI;n.lejos=true;n.llevaMateo();n.ruta.i=n.ruta.p.length-1;return 0}",D);espera("V_().fase==='atraca'",1500);pasa(200);foto('b_entra');vista('b_entra_alto',[-40,45,-40],[10,0,20])
        espera("V_().fase==='arrima'",3000);pasa(5);foto('c_cabo');print(dicho());espera("V_().fase==='amarrado'",1500);pasa(40);foto('d_llega');print(dicho(),e("[V_().puerto,V_().atraque]"));L=e("()=>{const a=V_().A;return [a.x,a.z]}");vista('d_alto',[L[0]-20,26,L[1]+30],[L[0],0,L[1]],D)
    print('errores',g.errores);b.close()
