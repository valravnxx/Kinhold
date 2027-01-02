# La mesa de dados de la taberna, dibujada. python3 pruebas/dados.py [movil] [noche] [toma…] -> capt/da_<p|m>_<toma>.jpg
# sala, menu, viene, sentado, turno, agita, cae, ojos, nefasta, rompe, vuelve, fin, dos (con otra persona, visto desde su sitio), mira
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;W,H=(390,844) if mo else (1280,800);n='m' if mo else 'p'
MAS="""window.D=()=>MUN.dados.L[0];window.TOCA=t=>{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent!==null&&b.textContent.includes(t));if(!b)throw Error('no hay '+t);b.click();return 0};
window.SALE=(j,c,d,ya=true)=>{const m=D();m.P.turno=j;if(d)m.P.dados=d;const l=c.map(x=>(x-.5)/6);const az=m.azar;m.azar=()=>l.length?l.shift():Math.random();m.quiere=ya?{suelta:true}:null;m.agita=0;m.lista=MUN.hora;K.mesaD.al({...m.foto});window.AZ=az;return 0};
window.OTRO=(nom,k)=>{const j=MUN.entra({nombre:nom,clave:nom,envia:()=>{}});j.reales=60;const M=[7.914,-19.212],N=[7.817,-20.649],p=k?N:M;Object.assign(j,{marco:'p0',x:p[0]+.6,z:p[1]+(k?-.35:.35),alto:{m:'p0',x:p[0]+.6,z:p[1]+(k?-.35:.35),y:D().riv[0].alto.y},toca:true});return j.id};0"""
if __name__=='__main__':
    q=[a for a in sys.argv[1:] if a not in('movil','noche')];t=[402.]
    with sync_playwright() as p:
        b,g=abre(p,W,H,'entra&flota&calidad='+('baja' if mo else 'media')+('&tactil' if mo else ''),mo);e=g.evaluate;g.wait_for_function('K.pueblo.todo',timeout=300000);e(JS);e(MAS);e("document.querySelectorAll('.ui,#marca').forEach(e=>e.style.visibility='');0")
        if 'noche' in sys.argv:e("K.luz('noche');0")
        def pasa(s,dt=.05,calla=False):
            k=max(1,round(s/dt))
            for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],calla or i<k-1])
        def foto(x,s=.1):pasa(s);pasa(.05);g.wait_for_timeout(80);g.screenshot(path=f'capt/da_{n}_{x}.jpg',quality=90,type='jpeg');print(x,e("[D().est,K.mesaD.modo,K.mesaD.F.est,K.mesaD.libre,D().as.join()].join(' ')"),flush=True)
        def hasta(f,m=40):
            for _ in range(int(m/.05)):
                pasa(.05,calla=True)
                if e(f):return
            raise SystemExit('no llega: '+f)
        quiere=lambda x:not q or x in q
        e("VE('p0',8.05,-18.75,3.1,.75,4.6)")
        for _ in range(80):
            pasa(.1);g.wait_for_timeout(150)
            if e("K.mesaD.lista&&K.mesaD.grupo.visible"):break
        pasa(1);print('mesa',e("K.mesaD.lista"),e("[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|')"))
        if quiere('sala'):foto('sala',.5)
        e("YO().reales=100;K.co.reales=100;0");e("TOCA('Jugar a los dados')")
        if quiere('menu'):foto('menu')
        e("TOCA('La cocinera');TOCA('10 reales');TOCA('Sentarse')");pasa(3)
        if quiere('viene'):foto('viene')
        hasta("D().est==='juego'")
        if quiere('sentado'):foto('sentado',1)
        hasta("K.mesaD.libre")
        if quiere('turno'):e("SALE(D().as.indexOf(YO().id),[2,4,5],null,false)");hasta("K.mesaD.toca()");foto('turno')
        if quiere('agita'):
            e("K.mesaD.pulsa();0");pasa(1.3);foto('agita');pasa(.6);e("K.mesaD.suelta();0");hasta("K.mesaD.est.cam>0");foto('cae',.35);foto('queda',.8);hasta("K.mesaD.libre")
        yo="D().as.indexOf(YO().id)"
        for nom,quien,caras,dados,ss in(('ojos',yo,[1,1,4],None,(1.2,2.2,3.2)),('rompe',yo,[5,5,5],[3,3],(1.0,1.9,2.4)),('surompe','1-'+yo,[4,4],'x',(1.0,1.9)),('uno','1-'+yo,[1,3,5],[3,3],(.5,)),('vuelve',yo,[6],'v',(.9,1.6)),('nefasta',yo,[1,1,1],[3,3],(1.6,2.6))):
            if not quiere(nom):continue
            d='null' if dados is None else f"({yo}?[2,1]:[1,2])" if dados=='v' else f"({yo}?[2,3]:[3,2])" if dados=='x' else str(dados)
            e(f"SALE({quien},{caras},{d})");hasta("K.mesaD.est.cam>0",8);t0=0
            for i,s in enumerate(ss):foto(nom+str(i+1),s-t0);t0=s+.1
            hasta("K.mesaD.libre",12)
        if quiere('corte'):   # se juntan mensajes con los dados en el aire, y alguien se levanta mientras se agita: la mesa sigue viva
            e(f"SALE({yo},[2,4,5],[3,3])");hasta("K.mesaD.est.cam>0",8);e("for(let i=0;i<6;i++)K.mesaD.al({...D().foto,e:'mesa'});0");pasa(1,calla=True);assert e("K.mesaD.libre");e(f"D().est==='juego'&&SALE({yo},[2,4,5],[3,3],false)");hasta("K.mesaD.toca()");e("K.mesaD.pulsa();0");pasa(.4,calla=True);e("D().quiere=null;D().agita=0;K.mesaD.al({...D().foto,e:'mesa'});0");hasta("K.mesaD.toca()",6);print('corte bien',flush=True)
        if quiere('fin'):
            if e("D().est")=='juego':e(f"SALE(1-{yo},[1],({yo}?[1,2]:[2,1]))");
            hasta("!document.querySelector('#dfin').hidden");foto('fin',.3)
        if quiere('dos') or quiere('mira'):
            e("MUN.m_dados(YO(),{v:'levanta'});0");pasa(20);e("OTRO('Yulia',1);0");pasa(.5);e("MUN.dados.pide([...MUN.gente.values()].find(j=>j.nombre==='Yulia'),{v:'sienta',ap:5});0");pasa(2)
            if quiere('mira'):foto('espera');e("OTRO('Marco',0);MUN.dados.pide([...MUN.gente.values()].find(j=>j.nombre==='Marco'),{v:'une'});0");pasa(2.2);foto('ven');e("TOCA('Mirar la partida')");foto('mira',2);e("SALE(0,[3,5,2],[3,3])");foto('mira2',1.4);hasta("K.mesaD.est.cam>0",8);foto('mira3',1)
            else:e("TOCA('Jugar por')");foto('dos',3);e(f"SALE(1-{yo},[3,5,2],[3,3])");foto('dos2',1.4);hasta("K.mesaD.est.cam>0",8);foto('dos3',1)
        print('errores',[x for x in g.errores][:5]);b.close()
