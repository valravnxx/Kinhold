# Una pieza entera jugada con el ratón, dentro del juego, hasta cobrarla. python3 pruebas/astillero_juega.py costilla|tabla|calafate [A|C] [movil] -> capt/aj_<faena>_<p|m>_<n>.jpg
import sys,math,re;sys.argv=sys.argv[:1]+[a for a in sys.argv[1:]];F=next(a for a in sys.argv if a in('costilla','tabla','calafate'));mo='movil' in sys.argv
sys.path.insert(0,'pruebas');s=open('pruebas/astillero.py').read();i=s.index("    for f in a[3]:");j=s.index("    print('errores'")
CUERPO='''
    e("window.DT=1/60;K.co.reales=100;J_().reales=100;0");boton(NOM[F][en])
    for _ in range(300):
        if e("!!K.astil.modo"):break
        g.wait_for_timeout(100);pasa(1,.05,False)
    e("window.O=K.astil.obra;0");e("K.astil.ayuda(false)");n=[0]
    def va(k):
        t[0]+=k/60;e("([n,t])=>{window.MUDO=true;for(let i=0;i<n;i++)K.cuadro(1/60,t-(n-i)/60);return 0}",[k,t[0]])
    def cap(x):va(1);e("t=>{window.MUDO=false;K.cuadro(.001,t);return 0}",t[0]);g.wait_for_timeout(80);g.screenshot(path=f"capt/aj_{F}_{'m' if mo else 'p'}_{x}.jpg",quality=90,type='jpeg')
    va(60);fin=lambda:e("!!document.querySelector('#tab:not([hidden]) .fin,#cal:not([hidden]) .fin')")
    if F=='costilla':
        k=0
        while not e("!!O.W.as") and k<90:
            k+=1
            m=e("""()=>{const W=O.W,L=1.9,N=304,tope=Math.max(95,Math.min(190,Math.min(innerWidth,innerHeight)*.30));let m=null;for(let x=.02;x<L;x+=.04){if(Math.abs(x-O.mira)>O.medio()*.9)continue;for(const d of[-1,1])for(const p of[.08,.2,.35,.5,.7,.9]){const c=O.corte(x,d,p);if(c.raja>.1)continue;let s=0,f=0;for(const[i,y]of c.C)if(y<W.h[i]){s+=W.h[i]-Math.max(y,W.t[i]);f=Math.max(f,W.t[i]-y)}if(f<.006&&(!m||s>m.s))m={s,x,d,p}}}if(!m||m.s<2e-4)return null;const a=O.pant(m.x,O.en(W.h,m.x)-.03),b=O.pant(m.x+.2,0),c=O.pant(m.x,0),l=Math.hypot(b[0]-c[0],b[1]-c[1]),r=12+m.p*(tope-12);return[a[0],a[1],-m.d*(b[0]-c[0])/l*r,-m.d*(b[1]-c[1])/l*r]}""")
            if not m:
                q=[q for q in g.query_selector_all('#tab .ir') if q.is_visible()]
                if q:q[0].click()
                va(50);continue
            g.mouse.move(m[0],m[1]);g.mouse.down();g.mouse.move(m[0]+m[2]*.5,m[1]+m[3]*.5);va(3);g.mouse.move(m[0]+m[2],m[1]+m[3]);va(4)
            if k==3:cap('1_apunta')
            g.mouse.up();va(7)
            if k==4:cap('2_golpe')
            va(28)
        cap('3_labrada');print('golpes',e("O.W.golpes"),'mellas',e("O.W.mellas"));va(40);k=0
        while not e("!!O.W.fin") and k<90:
            k+=1
            e("O.giro.y=O.giro.p=0");va(8)   # si se ha ido fuera de la madera, habrá girado la vista
            o=e("""()=>{const W=O.W,n=W.as.length/(O.N+1),m=O.medio()*.8;let b=null,s=0;for(const z0 of[-.05,.05])for(let x=.1;x<O.L-.1;x+=.05){if(Math.abs(x-O.mira)>m)continue;let c=0;for(let i=Math.round((x-.2)/O.DX);i<=(x+.2)/O.DX;i++)for(let j=0;j<n;j++){const z=.096-j*.024;if(i>=0&&i<=O.N&&Math.abs(z-z0)<.055)c+=W.as[i*n+j]>.2}if(c>s){s=c;b=[x,z0]}}if(!b)return null;const P=x=>O.pant(x,O.en(W.t,x),b[1]);return[...P(Math.max(.06,b[0]-.2)),...P(Math.min(O.L-.06,b[0]+.2)),s]}""")
            if not o or o[4]<1:
                q=[q for q in g.query_selector_all('#tab .ir') if q.is_visible()]
                if q:q[0].click()
                va(50);continue
            o[0]=min(W-25,max(25,o[0]));o[2]=min(W-25,max(25,o[2]));g.mouse.move(o[0],o[1]);g.mouse.down()
            for c in range(3):
                for u in [i/10 for i in range(11)]+[1-i/10 for i in range(11)]:g.mouse.move(o[0]+(o[2]-o[0])*u,o[1]+(o[3]-o[1])*u+math.sin(c)*3);va(1)
                if k==3 and c==1:cap('4_lija')
            g.mouse.up();va(6)
    elif F=='tabla':
        zona=lambda:(lambda r:(r['x']+r['width']/2,r['y']+r['height']/2))(g.query_selector('#tab .zona').bounding_box());fr=lambda:e("document.querySelector('#tab .paso')?.innerText||''");k=0
        while k<40 and not fin():
            k+=1;f=fr()
            if 'cubo' in f or 'agua' in f:
                bb=g.query_selector('#tab .cu').bounding_box();x,y=bb['x']+bb['width']/2,bb['y']+bb['height']/2;tx,ty=zona();g.mouse.move(x,y);g.mouse.down()
                for i in range(12):g.mouse.move(x+(tx-x)*(i+1)/12,y+(ty-y)*(i+1)/12);va(2)
                for i in range(200):
                    va(2)
                    if i==12 and k<3:cap('1_agua')
                    if 'Ahora' in fr():break
                g.mouse.up();va(4)
            elif 'Ahora' in f:
                x,y=zona();c=e("""(()=>{const c=O.W.cu.find(c=>!c.fija),h=O.W.H[Math.min(O.N,c.k+1)],v=K.cam.position.clone().set(h.p.x-h.nx*.05,h.p.y,h.p.z-h.nz*.05);O.raiz.localToWorld(v).project(K.cam);return[(v.x*.5+.5)*innerWidth,(.5-v.y*.5)*innerHeight]})()""");g.mouse.move(x,y);g.mouse.down();k0=e("O.W.cu.filter(c=>c.fija).length");dx,dy=c[0]-x,c[1]-y
                for i in range(400):
                    u=min(1.05,(i+1)/35);g.mouse.move(x+dx*u,y+dy*u);va(2)
                    if i==60 and k<4:cap('2_aguanta')
                    if e("O.W.cu.filter(c=>c.fija).length")>k0 or e("!!O.W.rota"):break
                g.mouse.up();va(20)
            else:va(20)
        cap('3_puesta')
    else:
        P="i=>{const v=K.cam.position.clone();O.enSitio(i,v).project(K.cam);return[(v.x*.5+.5)*innerWidth,(.5-v.y*.5)*innerHeight]}";NN=e("O.W.N");b_=lambda q:g.click(f'#cal .her button:nth-child({q})');va(20)
        def pasada(falta,vel,k_):
            for _ in range(60):
                i=e(falta)
                if i<0:return
                x,y=e(P,i)
                if not(20<x<W-20):
                    g.mouse.move(W/2,H*.12);g.mouse.down();g.mouse.move(W/2-(W*.35 if x>W/2 else -W*.35),H*.12,steps=3);g.mouse.up();va(20);continue
                g.mouse.move(x,y);g.mouse.down();j=i
                for q in range(700):
                    j=min(NN-1,j+vel);x,y=e(P,j);va(1);g.mouse.move(min(W-15,max(15,x)),y)
                    if _==0 and q==40:cap(k_)
                    if j>=NN-1 or (q%20==19 and e(falta)<0):break
                g.mouse.up();va(5)
        pasada("(()=>{for(let i=2;i<O.W.N-2;i++)if(O.porque(i)==='estopa')return i;return -1})()",.35,'1_estopa');b_(2);va(40);k=0
        while e("(()=>{for(let i=3;i<O.W.N-3;i++)if(O.W.A[i]>1&&O.W.d[i]<.7)return i;return -1})()")>=0 and k<400:
            k+=1;i=e("(()=>{for(let i=3;i<O.W.N-3;i++)if(O.W.A[i]>1&&O.W.d[i]<.7)return i;return -1})()");x,y=e(P,i);g.mouse.move(min(W-15,max(15,x)),y);g.mouse.down();va(26);g.mouse.up();va(14)
            if k==5:cap('2_mazo')
        b_(3);va(40);pasada("(()=>{for(let i=2;i<O.W.N-2;i++)if(O.pierde(i)>.05)return i;return -1})()",.8,'3_brea');b_(4);va(160)
        for _ in range(30):
            if fin():break
            i=e("O.W.fugas[0]?O.W.fugas[0].k:-1")
            if i<0:va(40);continue
            w=e("i=>O.porque(i)",i);b_({'estopa':1,'mazo':2,'brea':3}[w]);va(20);x,y=e(P,i);g.mouse.move(min(W-15,max(15,x)),y);g.mouse.down();va(40);g.mouse.up();va(60)
    va(60);g.wait_for_timeout(2300);va(60);g.wait_for_timeout(300);va(4);cap('9_fin');print(F,'fin',fin(),'tiempo de juego',round(e("O.W.tiempo"),1),'reales',e("[K.co.reales,J_().reales]"),e("document.querySelector('#tab:not([hidden]) .fin,#cal:not([hidden]) .fin')?.innerText.replace(/\\\\n/g,' | ')"))
    if fin():g.click('#tab:not([hidden]) .fin .dos button:last-child,#cal:not([hidden]) .fin .dos button:last-child');g.wait_for_timeout(600);va(40);cap('91_otra');print('otra',fin(),e("[O.W.tiempo,J_().ob?.f,J_().ob?.tipo]"));e("document.querySelector('#tab:not([hidden]) .q.s,#cal:not([hidden]) .q.s').click();0");va(40);cap('92_sale');print('sale',e("[K.astil.modo,J_().ob]"))
'''
exec(s[:i]+CUERPO+s[j:])
