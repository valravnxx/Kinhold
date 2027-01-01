# fregar, en la página suelta y a mano: capt/fr_<p|m|b>_*.png
import sys,json
from playwright.sync_api import sync_playwright
mo='movil' in sys.argv;ba='bajo' in sys.argv;tag='b' if ba else 'm' if mo else 'p';W,H=(780,360) if ba else (390,780) if mo else (1100,680);cal=([a for a in sys.argv[1:] if a not in('movil','bajo')] or ['baja' if mo else 'media'])[0]
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_context(locale='es-ES',viewport={'width':W,'height':H},has_touch=mo,is_mobile=mo).new_page();er=[];e=g.evaluate
    g.on('console',lambda m:(er.append(m.text[:600]),print('  ',m.text[:900])) if m.type in('error',) or ('shader' in m.text.lower() and m.type=='warning') else None);g.on('pageerror',lambda x:(er.append(str(x)),print('  ERR',x)))
    g.goto('file:///home/claude/bg/Fregar el cuter.html?foto&entra&flota&calidad='+cal+('&tactil' if mo else ''));g.wait_for_function('window.LISTO',timeout=300000)
    e("window.HORA=undefined;window.MARCHA=1;window.T=500;window.av=(n,d=.05)=>{window.MUDO=1;for(let i=0;i<n;i++){window.T+=d;K.cuadro(d,window.T);if(i%8==0)window.VUELVE?.()}window.MUDO=0};window.J=()=>[...K.red.mundo.gente.values()].find(j=>j.id===K.co.yo);window.N=()=>K.red.mundo.naves.get(J().marco);window.PON=(q,n='cubierta')=>{const j=J(),M=K.red.mundo;if(j.fa)M.deja(j);Object.assign(j,{x:q.x,z:q.z,nivel:n,alto:null,toca:true});const m={tipo:'sitio',marco:j.marco,x:q.x,z:q.z,nivel:n};K.al({...m,x:m.x+3});K.al(m);av(6);return 0};0")
    g.wait_for_function("()=>window.N&&N()&&N().fr",timeout=60000) if False else g.wait_for_timeout(1500);e("av(30)");e("N().ultBz=N().m.hora+9e3;if(N().bz)N().bz=null;K.cuadro(.05,window.T+=.05);av(5)")
    def foto(n,cam=''):
        e("av(1)");e(cam or '0');e("K.cuadro(.0001,window.T)");g.screenshot(path=f'capt/fr_{tag}_{n}.png',timeout=120000);e("window.CAM=null");print(n,e("JSON.stringify([K.faena?.tipo,K.pos.nivel,K.faena?.van,K.friega&&K.friega().s[K.pos.nivel].z_.map(q=>[q.nombre,q.capa,...q.h.map(h=>+(h/q.n).toFixed(2))]),K.acciones().map(a=>a.t)])"),flush=True)
    exec(open('pruebas/friega_pasos.py').read())
    print('errores',er[:4]);b.close()
