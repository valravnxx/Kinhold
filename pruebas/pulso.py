# Los pulsos, dibujados. python3 pruebas/pulso.py [movil|tumbado] [en] [noche] [en=p0|p1|p2|p3|p4|cuter|balandra|urca|bergantin|fragata] [toma…] -> capt/pu_<p|m>_<sitio>_<toma>.jpg
# tonel, menu, espera, cuenta, igual, gano, pierdo, tumba, fin, mira (dos que pelean, vistos de lado)
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from carga import JS
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;tu='tumbado' in sys.argv;W,H=(390,844) if mo else (844,390) if tu else (1280,800);n=('m' if mo else 't' if tu else 'p')+('e' if 'ing' in sys.argv else '');en=[a[3:] for a in sys.argv if a.startswith('en=')] or ['p0']
MAS="""window.T=()=>MUN.pulsos.de(window.SI);window.TOCA=t=>{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent!==null&&b.textContent.includes(t));if(!b)throw Error('no hay '+t);b.click();return 0};
window.OTRO=(nom,i,l=1)=>{const j=MUN.entra({nombre:nom,clave:nom,envia:()=>{}});j.reales=60;const S=T().S,q=S.lado[i],p=window.SI[0]==='p'&&window.SI.length===2;Object.assign(j,{marco:window.SI,nivel:'cubierta',x:S.x+(q.x-S.x)*l,z:S.z+(q.z-S.z)*l,giro:q.giro,toca:true});j.alto=p?{m:window.SI,x:j.x,z:j.z,y:S.y}:null;window['J'+nom]=j;return 0};
window.PON=b=>{const t=T();t.P.b=b;const f=K.puls.F.get(window.SI);f.b=b;return 0};0"""
if __name__=='__main__':
    q=[a for a in sys.argv[1:] if a not in('movil','noche','tumbado','ing') and not a.startswith('en=')];t=[402.]
    with sync_playwright() as p:
        ch=mo or tu;b,g=abre(p,W,H,('idioma=en&' if 'ing' in sys.argv else '')+'entra&flota&calidad='+('baja' if ch else 'media')+('&tactil' if ch else ''),ch);e=g.evaluate;g.wait_for_function('K.pueblo.todo',timeout=300000);e(JS);e(MAS);e("document.querySelectorAll('.ui,#marca').forEach(e=>e.style.visibility='');0")
        if 'noche' in sys.argv:e("K.luz('noche');0")
        def pasa(s,dt=.05,calla=False):
            k=max(1,round(s/dt))
            for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],calla or i<k-1])
        for si in en:
            quiere=lambda x:not q or x in q
            def foto(x,s=.1):pasa(s,calla=True);pasa(.05);g.wait_for_timeout(80);g.screenshot(path=f'capt/pu_{n}_{si}_{x}.jpg',quality=90,type='jpeg');print(si,x,e("[T().est,K.puls.modo,T().as.join(),T().P?.b].join(' ')"),g.errores[:3],flush=True)
            def hasta(f,m=40):
                for _ in range(int(m/.05)):
                    pasa(.05,calla=True)
                    if e(f):return
                raise SystemExit('no llega: '+f)
            if si[0]=='p':e(f"window.SI='{si}';0")
            else:e(f"window.SI=[...MUN.naves.values()].find(n=>n.F.tipo==='{si}').id;0")
            e("{const S=T().S,l=S.lado[0];if(SI.length===2&&SI[0]==='p')VE(SI,l.x+Math.sin(S.g)*.35,l.z+Math.cos(S.g)*.35,S.g,.25,3.2,'cubierta',S.g+Math.PI);else{const n=MUN.naves.get(SI);K.abordoFlota(MUN,YO(),SI,l.x+Math.sin(S.g)*.3,l.z+Math.cos(S.g)*.3);const j=YO();MUN.a(j,{tipo:'sitio',marco:j.marco,x:j.x,z:j.z,nivel:j.nivel});K.girado(S.g+Math.PI);K.C.a=K.C.da=S.g;K.C.b=K.C.db=.3;K.C.d=4}}0")
            for _ in range(70):
                pasa(.1,calla=True);g.wait_for_timeout(120)
                if e("!!K.puls.aqui(SI,T().S.lado[0].x,T().S.lado[0].z)&&!K.pueblo.EDI?.some(e=>e.est===1&&e.d<14)"):break
            pasa(1);print(si,e("[...document.querySelectorAll('#manos button')].map(b=>b.textContent).join('|')"),flush=True)
            if quiere('tonel'):foto('tonel',.5)
            e("YO().reales=100;K.co.reales=100;0")
            if quiere('menu'):e("TOCA('%s')"%('Arm wrestle' if 'ing' in sys.argv else 'Echar un pulso'));foto('menu',.3);e("document.querySelector('#pcierra').click();0")
            if q==['tonel'] or q==['menu']:continue
            if quiere('rival') and si[0]=='p':e("MUN.pulsos.pide(YO(),{v:'rival'});0")
            else:
                e("MUN.pulsos.pide(YO(),{v:'espera',ap:10});0")
                if quiere('espera'):foto('espera',1)
                e("OTRO('Marco',1-T().sitio(YO()),1.6);0");pasa(.4,calla=True);e("MUN.pulsos.pide(JMarco,{v:'une',ap:T().ap});0")
            hasta("T().est==='juego'")
            if quiere('cuenta'):
                foto('cuenta',1.5)
                if 'rival' in q:print('rival',e("(()=>{const r=T().rival,p=K.co.gente.get(r.id),v=p.v;return [v.grupo.visible,v.vestido,v.grupo.parent?.visible,K.puls.en(r.id),p.lejosDe,v.vista.x-p.x].join(' ')})()"))
            hasta("MUN.hora>T().t0+1.2");e("T().F=null;0");yo="(T().sitio(YO())?1:-1)"
            for x,v in(('igual',0),('gano',6),('pierdo',-7)):
                if quiere(x):e(f"PON({v}*{yo})");foto(x,.9)
            if 'mano' in q:   # de cerca, por los dos lados y desde arriba, sin letreros
                e("document.querySelector('#phud').style.visibility='hidden';0")
                for k,v in(('0',0),('7',7),('-7',-7),('11',11)):
                    e(f"PON({v}*{yo})");pasa(1.2,calla=True)
                    for c,(u,w,y,oy) in(('a',(0,.95,1.60,1.22)),('b',(0,-.95,1.60,1.22)),('c',(0,2.3,1.45,1.0)),('d',(0,.48,1.50,1.40)),('e',(0,-.48,1.50,1.40)),('f',(0,.10,1.95,1.38))):
                        e(f"{{const S=T().S,c=Math.cos(S.g),s=Math.sin(S.g);CERCA(S.x+c*{w},S.y+{y},S.z-s*{w},S.x,S.y+{oy},S.z)}}0");foto('mano%s%s'%(v,c))
                    print('   del sitio (m): codo y muñeca',e("T().as.map(i=>{const v=i===K.co.yo?K.yoV:K.co.gente.get(i)?.v,p=v?.oficio?.pulso;return p?[p.codo.toFixed(3),p.mano.toFixed(3),p.dy.toFixed(3),p.l2.toFixed(3),p.alto.toFixed(3),p.esc.toFixed(5)].join('/'):'?'}).join('  ')"))
                e("CERCA();document.querySelector('#phud').style.visibility='';0")
            if quiere('juega'):
                for k in range(3):
                    for _ in range(200):
                        pasa(.03,dt=.03,calla=True)
                        if e("(()=>{const f=K.puls.F.get(SI),t=K.red.hora()-f.t0,i=T().sitio(YO()),q=f.P.mira(i,K.puls.vueltas(t));return t>f.P.libre[i]&&q&&q.q!==null})()"):e("K.puls.da();0");break
                    foto('juega%d'%k,.1)
                e(f"{{const f=K.puls.F.get(SI),t=K.red.hora()-f.t0;f.P.roja[T().sitio(YO())]={{a:K.puls.vueltas(t)+.3}};f.P.racha[T().sitio(YO())]=6}}0");foto('roja',.05)
            if quiere('tumba') or quiere('fin'):
                e(f"PON(11.5*{yo});{{const t=T();t.P.mueve({yo});t.m.todos({{tipo:'pulso',s:SI,e:'da',i:t.sitio(YO()),q:'oscuro',v:t.P.libre?1.5:1,t:1,b:t.P.b,r:[3,3]}});t.acaba(t.P.gana,'tumba')}}0");foto('tumba',.5);foto('fin',1.6)
            if quiere('mira'):
                e("MUN.pulsos.pide(YO(),{v:'deja'});JMarco&&MUN.pulsos.pide(JMarco,{v:'deja'});0");pasa(.3,calla=True);e("OTRO('Yulia',0);0");e("MUN.pulsos.pide(JYulia,{v:'espera',ap:0});0");pasa(.3);e("MUN.pulsos.pide(JMarco,{v:'une',ap:T().ap});0");hasta("T().est==='juego'");e("K.puls.mira(SI);0");hasta("MUN.hora>T().t0+1");e("PON(4)");foto('mira',.9)
            e("for(const j of [YO(),window.JMarco,window.JYulia])if(j)MUN.pulsos.seVa(j);0");pasa(1,calla=True)
            e("for(const k of ['JMarco','JYulia'])if(window[k]){MUN.va(window[k]);window[k]=null}0")
        print('errores',g.errores[:5]);b.close()
