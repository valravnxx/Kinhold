# Las mesas de cartas, dibujadas. python3 pruebas/cartas.py [movil|tumbado] [ing] [noche] poker|bj [toma…] -> capt/ca_<p|m|t>_<mesa>_<toma>.jpg
# póker: vacia, menu, sentado, reparto, turno, sube, mesa, final, gana, mira. blackjack: apuesta, reparto, turno, final, mira
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from playwright.sync_api import sync_playwright
A=sys.argv[1:];mo='movil' in A;tu='tumbado' in A;W,H=(390,844) if mo else (844,390) if tu else (1280,800);n=('m' if mo else 't' if tu else 'p')+('e' if 'ing' in A else '');bj='bj' in A
MAS="""window.BJ=%d;window.n_=()=>1;window.T=()=>MUN.cartas.L[BJ];window.TV=()=>K.cart.MESAS[BJ];window.PI=q=>MUN.cartas.pide(YO(),{s:T().s,...q});window.OTRO=(nom,k)=>{const j=MUN.entra({nombre:nom,clave:nom,envia:()=>{}}),q=T().S.atras[k];j.reales=300;Object.assign(j,{marco:'p1',nivel:'cubierta',x:q.x,z:q.z,giro:q.giro,toca:true});j.alto={m:'p1',x:q.x,z:q.z,y:T().S.y};window['J'+nom]=j;MUN.cartas.pide(j,{s:T().s,v:'sienta',n:100});return 0};
window.TOCA=t=>{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent!==null&&b.textContent.includes(t));if(!b)throw Error('no hay '+t);b.click();return 0};window.SIGUE=()=>{const t=T(),P=t.P;if(!P||P.fin||MUN.hora<t.lista+.3)return 0;const q=P.de,j=MUN.gente.get(t.as[q.n]);if(!j)return 0;if(j===YO()&&!window.AUTO)return 1;MUN.cartas.pide(j,{v:'hace',q:BJ?'planta':'sigue',r:t.ronda,k:t.jug});return 0};0"""%(1 if bj else 0)
if __name__=='__main__':
    q=[a for a in A if a not in('movil','tumbado','ing','noche','poker','bj')];t=[402.];si='bj' if bj else 'poker'
    with sync_playwright() as p:
        ch=mo or tu;b,g=abre(p,W,H,('idioma=en&' if 'ing' in A else '')+'entra&flota&calidad='+('baja' if ch else 'media')+('&tactil' if ch else ''),ch);e=g.evaluate;g.wait_for_function('K.pueblo.todo',timeout=300000);e(JS);e(MAS);e("document.querySelectorAll('.ui,#marca').forEach(e=>e.style.visibility='');0")
        if 'noche' in A:e("K.luz('noche');0")
        def pasa(s,dt=.05,calla=True):
            k=max(1,round(s/dt))
            for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],calla or i<k-1])
        quiere=lambda x:not q or x in q
        def foto(x,s=.1,si_=si):
            if not quiere(x):pasa(s);return
            pasa(s);pasa(.05,calla=False);g.wait_for_timeout(80);g.screenshot(path=f'capt/ca_{n}_{si_}_{x}.jpg',quality=90,type='jpeg');print(si_,x,e("JSON.stringify([T().est,K.cart.modo,T().as,T().P?.bote,[...document.querySelectorAll('#cbots button')].filter(b=>b.offsetParent).map(b=>b.textContent).join('|')])"),g.errores[:3],flush=True)
        def hasta(f,m=60,sigue=False):
            for _ in range(int(m/.05)):
                pasa(.05)
                if sigue:e("SIGUE()")
                if e(f):return
            raise SystemExit('no llega: '+f+' '+e("JSON.stringify(T().foto)"))
        e("{const S=T().S,q=S.atras[BJ?1:0];VE('p1',q.x,q.z,0,.35,3.2,'cubierta',q.giro)}0")
        for _ in range(110):
            pasa(.1);g.wait_for_timeout(150)
            if e("!!TV().g&&TV().g.visible&&!K.pueblo.EDI?.some(e=>e.est===1&&e.d<14)"):break
        else:print('no se ve la mesa',e("JSON.stringify([!!TV().g,K.cart.MESAS.length,K.pueblo.EDI?.find(e=>e.c.c==='g_taberna')?.est])"))
        pasa(1);print(e("[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|')"),flush=True);e("YO().reales=300;K.co.reales=300;0");foto('vacia',.5);print(e("JSON.stringify(['ca00','ca01','ca02','ca03','ca0b','ca1b'].map(i=>{const p=K.co.gente.get(i);return p?[i,p.v?.vestido,p.v?.grupo.visible,p.sentaC?.toFixed(1),p.x.toFixed(1),p.v?.vista.x.toFixed(1),p.lejosDe?.toFixed(1)]:i}))"))
        if not bj:
            if quiere('menu'):e("TOCA('%s')"%('Sit down' if 'ing' in A else 'Sentarse al p'));foto('menu',.3);e("document.querySelector('#ccer').click();0")
            e("PI({v:'sienta',n:50});0")
            if 'amigos' in q:e("OTRO('Marco',3);0")
            foto('sentado',2);hasta("T().est==='juego'");foto('reparto',1.2);hasta("T().P&&!T().P.fin&&T().P.de.n===T().sitio(YO())&&MUN.hora>T().lista+.4");foto('turno',.3)
            if quiere('sube'):e("[...document.querySelectorAll('#cbots button')].filter(b=>b.offsetParent).at(-1).click();0");foto('sube',.2);e("document.querySelector('#cbots button').click();0")
            e("for(const r of T().riv)r.car={suelto:3,bravo:0,farol:0};window.AUTO=1;0");hasta("T().P?.mesa.length>=3||T().est==='espera'",80,True);hasta("T().P?.mesa.length===4||T().est==='espera'",80,True);pasa(1.8);foto('mesa',.3);hasta("T().est==='fin'&&T().P.vistas",900,True);hasta("TV().fin?.hecho",12);foto('final',.5);foto('gana',1.6)
        else:
            e("PI({v:'sienta'});0");foto('apuesta',2);e("OTRO('Marco',2);0");pasa(1);e("PI({v:'apuesta',n:25});MUN.cartas.pide(JMarco,{v:'apuesta',n:10});0");hasta("T().est==='juego'||T().est==='fin'");foto('reparto',1.5)
            for _ in range(8):
                hasta("(T().est==='juego'&&T().P.de.n===T().sitio(YO())&&MUN.hora>T().lista+.4)||T().est==='fin'",60,True)
                if e("T().est")=='juego':break
                hasta("T().est==='apuestas'",60);e("PI({v:'apuesta',n:25});MUN.cartas.pide(JMarco,{v:'apuesta',n:10});0")
            foto('turno',.3);e("window.AUTO=1;0");e("PI({v:'hace',q:'carta',r:T().ronda,k:T().jug});0");foto('carta',1.1);hasta("T().est==='fin'",60,True);hasta("TV().fin?.hecho",20);foto('final',1)
        if 'botones' in q:   # diez rondas enteras pulsando los botones: nunca puede tocarte sin que salgan
            e("window.AUTO=0;0");r0=e('T().ronda');sin=0;peor=0;n=0
            while e('T().ronda')<r0+10 and n<9000:
                n+=1;pasa(.05);e('SIGUE()');x=e("(()=>{const t=T(),P=t.P,i=t.sitio(YO());if(i<0)return 'fuera';const b=[...document.querySelectorAll('#cbots button')].filter(b=>b.offsetParent&&!b.disabled),mio=P&&!P.fin&&P.de?.n===i&&MUN.hora>t.lista+1.6;if(b.length&&n_()){const q=BJ&&t.est==='juego'?b.find(x=>/Partir|Split/.test(x.textContent))||b.find(x=>/Carta|Hit/.test(x.textContent)&&parseInt(document.querySelector('#crot .va,#crot').textContent.replace(/\\D+/g,' ').trim().split(' ').at(-1))<15)||b.find(x=>/Plantarse|Stand/.test(x.textContent)):b.find(x=>/^(Pasar|Igualar|Poner 20|Check|Call|10)/.test(x.textContent));q?.click();return 'pulsa'}return mio&&!b.length?'SIN':''})()")if n%8==0 else ''
                if x=='SIN':sin+=8;peor=max(peor,sin)
                elif x:sin=0
            print('botones: rondas',e('T().ronda')-r0,'el rato más largo tocándote sin botones',peor*.05,'s')
        if 'releva' in q:   # a uno se le acaba el dinero: se levanta y viene otro de la barra
            hasta("T().est==='fin'",300,True);e("{const i=T().as.indexOf('ca01'),r=T().riv[1];r.bolsa=0;if(T().q(i))T().q(i).st=0;T().st[i]=0}0")
            for k in range(9):
                pasa(1.6)
                e('SIGUE()');q.append('releva%d'%k);foto('releva%d'%k,.1)
        if 'partir' in q:   # una mano partida, con dos ochos
            hasta("T().est==='apuestas'",60,True);e("window.AUTO=0;PI({v:'apuesta',n:25});0");hasta("T().est==='juego'&&T().P.de?.n===T().sitio(YO())",40,True);e("{const m=T().P.J.find(q=>q.n===T().sitio(YO())).M[0];m.c=[6,19];T().P.B=[8,9];T().cuenta();TV().deGolpe()}0");hasta("MUN.hora>T().lista+.6",5);e("TOCA('%s')"%('Split' if 'ing' in A else 'Partir'));pasa(2);foto('partir',.3)
        if quiere('mira'):
            hasta("T().est!=='fin'",20);e("for(let i=0;i<6;i++){const j=T().quien(i);if(j===YO())T().fuera(i)}0");pasa(2);e("OTRO('Lucas',0);0" if not bj else "0");pasa(3);e("K.cart.mira(TV(),.7);0");hasta("T().est==='juego'||T().est==='apuestas'",60);foto('mira',3)
        print(e("JSON.stringify([getComputedStyle(document.querySelector('#cnota')).height,getComputedStyle(document.querySelector('#cnota')).aspectRatio,getComputedStyle(document.querySelector('#cnota')).width])"))
        print('errores',g.errores[:6]);b.close()
