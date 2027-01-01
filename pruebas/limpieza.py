# El contrato de limpieza dentro del juego: tablón, barco sucio, fregar, aviso y paga. python3 pruebas/limpieza.py [movil] [ingles] -> capt/li_<p|m>_<toma>.jpg
import sys,math;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;en='ingles' in sys.argv;W,H=(390,844) if mo else (1280,800);B=next((a for a in sys.argv[1:] if a[0]=='f' and a[1:].isdigit()),'f0');n=(B if B!='f0' else '')+('m' if mo else 'p')+('e' if en else '');t=[402.]
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&flota&calidad='+('baja' if mo else 'media')+('&tactil' if mo else '')+('&idioma=en' if en else ''),mo);e=g.evaluate;g.wait_for_function('K.pueblo.todo',timeout=300000);e("window.MARCHA=1;window.MUN=K.red.mundo;MUN.m_paso=()=>{};window.J=()=>[...MUN.gente.values()].find(j=>j.id===K.co.yo);0")
    def pasa(k,dt=.1):
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[min(dt,.1),t[0],i<k-1])
    def foto(x):pasa(12);g.wait_for_timeout(600);pasa(10);g.wait_for_timeout(100);g.screenshot(path=f'capt/li_{n}_{x}.jpg',quality=90,type='jpeg',timeout=120000);print(x,e("[K.co.limpia,K.co.peon,K.co.reales,J().marco,J().nivel,[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|')].join(' , ')"),flush=True)
    pon="""([m,x,z,a,y,nv])=>{for(const d of [.3,0])K.al({tipo:'sitio',marco:m,x:x+d,z,nivel:nv,y});Object.assign(J(),{marco:m,x,z,nivel:nv,alto:{m,x,z,y}});K.C.a=K.C.da=a;K.C.b=K.C.db=.75;K.C.d=7;K.girado(a);return 0}"""
    toca="t=>{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent!==null&&b.textContent.includes(t));if(!b)throw Error('no hay '+t);b.click();return 0}"
    for i in range(200):
        t[0]+=40;e('t=>{K.red.avanza(t);return 0}',t[0])
        if e(f"(window.BID='{B}')&&(MUN.tablon.l[0].some(o=>o.id==='l:'+window.BID)||K.co.tablon[0].some(o=>o.id==='l:'+window.BID))"):break
    pasa(3);print('hora',t[0],e("JSON.stringify(K.co.tablon[0].map(o=>o.id+' '+o.tipo+' '+(o.zonas||'')))"))
    e(pon,['p0',-4.4,-10.1,3.14,1.68,'cubierta']);foto('0_plaza')
    e(toca,'board' if en else 'tablón');foto('1_tablon');e("(()=>{const l=document.querySelector('#tlista'),h=[...l.children].find(c=>/Limpiar el barco|Clean the/.test(c.textContent));h.scrollIntoView();})()");foto('2_hoja')
    e("[...document.querySelectorAll('#tlista .hoja')].find(c=>/Limpiar el barco|Clean the/.test(c.textContent)).querySelector('.coge').click()");foto('3_cogido')
    e(pon,[B,0,-3.2,2.6,1.2,'cubierta']);foto('4_abordo')
    if B!='f0':
        for i,nv in enumerate(e("Object.keys(MUN.naves.get(BID).fr.s)")):
            P=e("""nv=>{const n=MUN.naves.get(BID),S=n.fr.s[nv];let m=null;for(let c=0;c<S.zona.length;c++){const k=S.zona[c];if(k<0||S.z_[k].capa>2)continue;const x=S.x(c%S.nx),z=S.z(Math.floor(c/S.nx)),q=n.F.anda({x,z,nivel:nv},0,0);if(!n.F.valido({x,z,nivel:nv})||q.nivel!==nv||Math.hypot(q.x-x,q.z-z)>.02)continue;let v=0;for(let a=0;a<6.3;a+=.5)for(const r of [.5,1]){const K=S.en(x+Math.cos(a)*r,z+Math.sin(a)*r);if(K>=0&&S.zona[K]>=0)v++;}if(!m||v>m[2])m=[x,z,v,n.F.sueloY({x,z,nivel:nv})];}return m}""",nv)
            if not P:print(nv,'limpio');continue
            e(pon,[B,P[0],P[1],2.6,P[3],nv]);foto(f'{i}a_{nv}');e(toca,'Fregar aquí');foto(f'{i}b_{nv}');g.mouse.move(W/2,H/2);g.mouse.down()
            for k in range(50):g.mouse.move(W/2+W*.25*math.sin(k*.7),H*.5+H*.1*math.sin(k*.13));pasa(2)
            foto(f'{i}c_{nv}');g.mouse.up();pasa(3);e(toca,'Dejarlo');pasa(5)
        print('errores',g.errores);b.close();sys.exit()
    for q in range(0 if 'corta' in sys.argv else 2):
        e(toca,'Scrub' if en else 'Fregar');foto(f'{5+q*2}_friega');g.mouse.move(W/2,H/2);g.mouse.down()
        for i in range(60):g.mouse.move(W/2+W*.28*math.sin(i*.7),H*.5+H*.1*math.sin(i*.13));pasa(2)
        foto(f'{6+q*2}_frota');g.mouse.up();pasa(3)
        g.keyboard.press('Escape') if not mo else None;pasa(3)
        if e("[...document.querySelectorAll('button')].some(b=>b.offsetParent!==null&&/Dejarlo|Stop/.test(b.textContent))"):e(toca,'Stop' if en else 'Dejarlo');pasa(5)
        if q==0:e(pon,[B,0,.75,0.4,.1,'sollado']);foto('7a_sollado')
    e("""()=>{const n=MUN.naves.get(BID),S=n.fr.s.cubierta;const q=S.z_[0];for(let c=0;c<S.zona.length;c++)if(S.zona[c]===0){S.mugre[c]=0;S.brea[c]=0;S.agua[c]=1;}q.h=[q.n,0];q.capa=2;for(let c=0;c<S.zona.length;c++)if(S.zona[c]===0&&S.x(c%S.nx)<-.2){S.agua[c]=0;S.limpio[c]=1;q.h[1]++;}return 0}""")
    e("K.al({tipo:'mugre',nave:BID,f:MUN.naves.get(BID).fr.foto()});0");pasa(3);e(pon,[B,-1.1,-5.2,2.6,1.2,'cubierta']);foto('8b_seca');e(toca,'Secar aquí');foto('8c_secando');e(toca,'Dejarlo');pasa(4)
    e(pon,['p0',-4.4,-10.1,3.14,1.68,'cubierta']);pasa(5);e(toca,'board' if en else 'tablón');foto('9a_mia');e("[...document.querySelectorAll('#tlista button')].find(b=>/Ir de peón/.test(b.textContent)).scrollIntoView({block:'end'});0");foto('9a2_ofrece');e(toca,'Dejar la limpieza');pasa(6);e(toca,'Ir de peón');pasa(6)
    if not e("!document.querySelector('#tablon').hidden"):e(toca,'tablón')
    foto('9b_peon')
    print('errores',g.errores);b.close()
