# El perfil y la paga dentro del juego. python3 pruebas/perfil.py [movil [apaisado]] [ingles] -> capt/pf_<p|m|a>[e]_<toma>.jpg
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;en='ingles' in sys.argv;ap='apaisado' in sys.argv;W,H=(844,390) if ap else (390,844) if mo else (1280,800);n=('a' if ap else 'm' if mo else 'p')+('e' if en else '');t=[500.]
with sync_playwright() as p:
    b,g=abre(p,W,H,'entra&calidad='+('baja' if mo else 'media')+('&tactil' if mo else '')+('&idioma=en' if en else ''),mo);e=g.evaluate;g.wait_for_function('K.pueblo.todo',timeout=300000);e("window.MUN=K.red.mundo;window.J=()=>[...MUN.gente.values()].find(j=>j.id===K.co.yo);0")
    def pasa(k,dt=.1):
        for i in range(k):t[0]+=dt;e('([d,t,m])=>{window.MUDO=m;K.cuadro(d,t);return 0}',[dt,t[0],i<k-1])
    def foto(x):pasa(14);g.wait_for_timeout(1300);pasa(2);g.screenshot(path=f'capt/pf_{n}_{x}.jpg',quality=90,type='jpeg')
    def mal(x):
        r=e("""s=>{const c=document.querySelector(s);if(!c||c.hidden)return 'cerrado';const o=[];for(const q of c.querySelectorAll('button,h3,h4,p,li,b,span')){if(!q.offsetParent)continue;if(q.scrollWidth>q.clientWidth+1&&getComputedStyle(q).display!=='inline')o.push('ancho '+q.textContent.slice(0,40));if(q.tagName==='BUTTON'){const r=q.getBoundingClientRect();if(r.bottom>innerHeight+1||r.right>innerWidth+1||r.top<-1)o.push('fuera '+q.textContent);if(r.height<43)o.push('bajo '+q.textContent+r.height)}}return o.join(' | ')||'ok'}""",x);print('  ',x,r)
    toca="t=>{const b=[...document.querySelectorAll('button')].find(b=>b.offsetParent!==null&&b.textContent===t);if(!b)throw Error('no hay '+t);b.click();return 0}"
    T=(lambda a,b:b if en else a)
    pasa(8);foto('0_juego');(e("document.querySelector('#bperfil').click();0") if not mo or ap else (e("document.querySelector('#bgente').click();0"),foto('0_gente'),e(toca,T('Perfil','Profile'))));foto('1_nuevo');mal('#perfil');print('  lado',e("[K.vest.abierto,document.querySelector('#perfil').className].join()"))
    e("document.querySelector('#peayuda').click();0");foto('2_ayuda');mal('#perfil');e(toca,T('Cerrar','Close'));pasa(3);print('  cerrado',e("[K.vest.abierto,document.querySelector('#perfil').hidden].join()"))
    # una carrera larga, hecha con la cuenta de verdad
    e("""()=>{const j=J(),M=MUN;let c=j.carrera;const H=(b,hechas,inc=[],corte=false)=>{const n={gana:{x:hechas},inc:{x:inc},tareas:Object.fromEntries(Object.entries({carga:3,trinca:1,amarra:1,mayor:1,braza:3,cana:1,bomba:1,cabo:1,descarga:3}).map(([k,v])=>[k,[hechas[k]||0,v]])),trabajo:{nave:b,base:{cuter:26,balandra:46,urca:58,bergantin:52}[b]},patron:{cuter:'Mateo',balandra:'Doña Brígida',urca:'Efraín',bergantin:'Tadeo'}[b]};const q=M.cuenta(n,'x',c,corte);c=q.c;return q.m};window.H=(...a)=>{const m=H(...a);j.carrera=c;j.reales+=m.c;return m};const T={carga:3,trinca:1,amarra:1,mayor:1,braza:3,cana:1,bomba:1,cabo:1,descarga:3};for(let i=0;i<23;i++)window.H(['cuter','balandra','urca','bergantin'][i%4],T,i===5?[{k:'golpe'}]:i===9?[{k:'borda',vale:28}]:[]);return 0}""")
    cobra="""([b,h,i,c,nom])=>{const m=window.H(b,h,i,c);K.al({...m,t:'',barco:nom,reales:J().reales,carrera:J().carrera});return JSON.stringify(m.r)}"""
    TT={'carga':3,'trinca':1,'amarra':1,'mayor':1,'braza':3,'cana':1,'bomba':1,'cabo':1,'descarga':3}
    for k,(bb,h,i,c,nom) in enumerate([('urca',TT,[],False,'La Tramontana'),('urca',{'carga':2,'trinca':1,'mayor':1,'cana':1,'cabo':1,'descarga':2},[{'k':'golpe'},{'k':'golpe'},{'k':'rota','vale':52}],False,'La Tramontana'),('cuter',{},[],False,'La Golondrina'),('cuter',{'cabo':1},[],False,'La Golondrina')]):
        print(k,e(cobra,[bb,h,i,c,nom])[:150]);foto(f'3_paga{k}');mal('#cobro');e("document.querySelector('#cocierra').click();0");pasa(1)
    e("J().carrera.p.es=86;0");print(e(cobra,['urca',TT,[],False,'La Tramontana'])[:150]);foto('4_ascenso');mal('#cobro');e(toca,T('Ver mi perfil','See my profile'));foto('5_carrera');mal('#perfil')
    for x in [T('Faenas','Work'),T('Hazañas','Deeds')]:e(toca,x);foto('6_'+x[:4]);mal('#perfil')
    e(toca,T('Carrera','Career'));e(toca,T('Cómo me ven','How others see me'));foto('7_otros');e(toca,T('Ver el mío','See my own'));e("document.querySelector('#pesale').click();0");pasa(2)
    # el de otro
    e("()=>{const o=MUN.entra({nombre:'Barco',clave:'z',envia:()=>{}});o.carrera.p.es=40;o.carrera.viajes=8;window.O=o;Object.assign(o,{marco:'p0',x:K.pos.x+1,z:K.pos.z});return 0}");pasa(6);g.wait_for_timeout(300);e("document.querySelector('#bgente').click();0");foto('8_gente');print(e("()=>{const q=[...document.querySelectorAll('#lgente>div')].find(d=>d.textContent.startsWith('Barco'));[...q.querySelectorAll('button')].pop().click();return 'otro'}"));foto('8_otro');mal('#perfil');print('  dinero a la vista',e("/Dinero|Money/.test(document.querySelector('#pecuerpo').textContent)"),e("document.querySelector('#penombre').textContent"));g.keyboard.press('Escape');pasa(2);print('  Escape cierra',e("document.querySelector('#perfil').hidden"))
    e("document.querySelector('#gentes').hidden=true;0")
    # la paga llega con otro panel abierto: se ve encima, y Escape cierra de uno en uno
    alto="()=>{const r=document.querySelector('#cocierra').getBoundingClientRect();return document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)?.id+' '+(innerHeight>=r.bottom)}"
    for que in ['mio','otro','vestidor']:
        e({'mio':"K.perfil.abre();0",'otro':"K.perfil.pide(O.id);0",'vestidor':"document.querySelector('#bropa').click();0"}[que]);pasa(3);e(cobra,['cuter',{'cabo':1},[{'k':'rota','vale':200}],False,'La Golondrina']);foto('9_sobre_'+que);print('  paga sobre',que,e(alto));g.keyboard.press('Escape');pasa(2);a=e("[document.querySelector('#cobro').hidden,document.querySelector('#perfil').hidden&&document.querySelector('#vestidor').hidden].join()");g.keyboard.press('Escape');pasa(2);print('   Escape',a,'->',e("[document.querySelector('#cobro').hidden,document.querySelector('#perfil').hidden&&document.querySelector('#vestidor').hidden,K.vest.abierto].join()"))
    # vuelve de un corte largo con el perfil abierto: otro id
    e("K.perfil.abre();0");pasa(2);e("()=>{const q=K.co.yo;K.co.yo='j999';const m=window.H('cuter',{cabo:1});K.al({...m,t:'',barco:'X',reales:1,carrera:J()?.carrera||K.co.carrera});K.co.yo=q;return 0}");pasa(2);print('  otro id: paga a la vista',e("!document.querySelector('#cobro').hidden"));e("document.querySelector('#cocierra').click();0");e("K.perfil.sal();0")
    print('errores',g.errores);b.close()
