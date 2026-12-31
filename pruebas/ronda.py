# la página suelta como la abre una persona, en tiempo de verdad: se elige barco, se va al rombo, se tira con el dedo o el ratón y se afloja. ronda.py <barco 0-3> [movil] [calidad]
import sys,time,json
from playwright.sync_api import sync_playwright
i=int(sys.argv[1]);mo='movil' in sys.argv;cal=[a for a in sys.argv[2:] if a not in('movil','bajo')];tag=f"{i}{'b' if 'bajo' in sys.argv else 'm' if mo else 'p'}"
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);W,H=(780,360) if 'bajo' in sys.argv else (390,700) if mo else (900,640);c=b.new_context(locale='es-ES',viewport={'width':W,'height':H},has_touch=mo,is_mobile=mo);g=c.new_page();er=[];e=g.evaluate
    g.on('console',lambda m:er.append(m.text[:300]) if m.type=='error' else None);g.on('pageerror',lambda x:er.append('ERR '+str(x)[:300]))
    g.goto('file:///home/claude/bw/Maniobra de velas.html'+('?calidad='+cal[0] if cal else ''));g.wait_for_function('window.LISTO',timeout=300000);g.click(f'#portada button[data-k=f{i}]');g.screenshot(path=f'capt/rg_{tag}_0.png',timeout=200000);e("document.querySelector('#empieza').click()")
    N="[...K.red.mundo.naves.values()][0]";J="[...K.red.mundo.gente.values()].find(j=>j.id===K.co.yo)"
    g.wait_for_function(f"()=>K.red?.mundo&&{N}.bz",timeout=240000);print(tag,'orden',e(f"[{N}.F.tipo,{N}.bz?.dir]"),flush=True)
    for n,c_ in enumerate(('tira','afloja')):
        g.wait_for_function(f"()=>{N}.bz&&K.acciones().some(a=>/^{'Tirar' if c_=='tira' else 'Aflojar'}/.test(a.t))||{N}.bz&&({J},K.pos)&&(()=>{{const q={N}.F.BRAZAS({3 if c_=='afloja' else 0},{N}.bz.lado),j={J};Object.assign(j,{{x:q.x,z:q.z}});const m={{tipo:'sitio',marco:j.marco,x:q.x,z:q.z,nivel:'cubierta'}};K.al({{...m,x:m.x+3}});K.al(m);return 0}})()",timeout=200000)
        e(f"K.acciones().find(a=>/^{'Tirar' if c_=='tira' else 'Aflojar'}/.test(a.t)).f()");t=time.time();u=-9;fo=0;bj=0
        cd=c.new_cdp_session(g);R=None;last=[0]*6
        if not R:
            g.wait_for_timeout(500);R=g.query_selector('#compas s').bounding_box() if c_=='tira' else {'x':W/2,'y':H/2,'width':0,'height':0}
        X,Y=R['x']+R['width']/2,R['y']+R['height']/2
        def pon(k,y):
            if mo:cd.send('Input.dispatchTouchEvent',{'type':{'b':'touchStart','m':'touchMove','s':'touchEnd'}[k],'touchPoints':[] if k=='s' else [{'x':X,'y':y}]})
            else:
                g.mouse.move(X,y);(g.mouse.down() if k=='b' else g.mouse.up() if k=='s' else 0)
        while time.time()-t<150:
            s=e(f"(()=>{{const n={N},z=n.bz;return z&&[z.paso,K.red.mundo.hora-z.t0,z.ten,z.bien,z.mal,z.k]}})()")
            if not s:break
            if c_=='tira' and s[0]=='tira':
                x=s[1]%2.2
                if (x>2.0 or x<.12) and s[1]>-.2 and s[1]-u>1.2:u=s[1];pon('b',Y);pon('m',Y+20);pon('m',Y+60);pon('m',Y+95);(not fo) and (g.screenshot(path=f'capt/rg_{tag}_1.png',timeout=200000));fo=1;pon('s',Y+95)
            if c_=='afloja' and s[0]=='tira':
                if s[2]>.55 and not bj:pon('b',Y);bj=1
                if s[2]<.3 and bj:pon('s',Y);bj=0
                if not fo and s[5]>.2:g.screenshot(path=f'capt/rg_{tag}_2.png',timeout=200000);fo=1
            last=s
        print(tag,c_,int(time.time()-t),'s',last[3:5],'tarea',e(f"JSON.stringify({N}.tareas?.braza||0)"),flush=True)
        if n==0:e("document.querySelector('#rola').click()");g.wait_for_function(f"()=>{N}.bz",timeout=240000)
    print(tag,'errores',er[:4]);b.close()
