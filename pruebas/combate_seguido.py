
import time,re
e("(()=>{const r=K.r,f=r.render.bind(r);let n=0;r.render=(...a)=>{if(window.DIB)f(...a)};window.DIB=0})();0")
e("""window.LOG=[];window.MALO=[];const V=MUN.mensaje.bind(MUN);let ult='';MUN.mensaje=(j,m)=>{if(m?.tipo!=='canon')return V(j,m);const n=K.COMBATE.n,cm=n.cm,f=()=>{const B=cm.B,c=B.c[m.i===1?1:0];return JSON.stringify([c.q.join(''),c.ata,c.dentro,c.sucio,c.cebado,cm.manos.get(j.id)?.mano||null,B.cajas.map(q=>q.en+q.n)])};const a=cm&&f();V(j,m);if(cm){const b=f();LOG.push([+MUN.hora.toFixed(2),m.f,m.que||'',m.i,a===b?'IGUAL':'ok',a,(j.tc||0).toFixed(1),[j.fa,j.tapa,j.lev,j.carga,j.abatido]]);}};0""")
e("window.SIN=()=>{K.COMBATE.n.dn.length=0;K.COMBATE.e.dn.length=0;K.COMBATE.n.agua=.1;K.COMBATE.e.agua=.1;const n=K.COMBATE.n;n.cm.B.balas[0]=Math.max(4,n.cm.B.balas[0]);n.cm.B.balas[1]=Math.max(4,n.cm.B.balas[1]);n.cm.B.tacos=[9,9];n.cm.B.alm.n=40};0")
def L_(): return e("K.COMBATE.n.cm.banda")
def boton(t,s=3):
    for k in range(int(s/.25)):
        b=e("(()=>{const q=[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&b.textContent.includes(%r));if(q[0]){q[0].click();return true}return false})()"%t)
        if b: pasa(.1);return True
        pasa(.25)
    print('   sin boton',t,e("JSON.stringify([K.cn.act,K.cn.puesto?.p,K.cn.B.mano,K.cn.B.c.map(c=>[c.q.join(''),c.ata,c.dentro,c.sucio,c.cebado]),K.pos.nivel,K.acciones().map(q=>q.t),!!K.cn.mira,K.cn.puesto?.sale||0,K.cn.puesto?.llega])"));return False
def libre(s=8):
    for k in range(int(s/.1)):
        if not e("!!(K.cn.gesto||K.cn.act)"):return
        pasa(.3)
def palo():
    for k in range(120):
        if k>4 and e("K.cn.act!=='asta'"):break
        e("K.tec[K.cn.A.toco?'delete':'add']('KeyW');K.tec[K.cn.A.toco?'add':'delete']('KeyS');0");pasa(.25)
    e("K.tec.clear();0")
def v_(x,z,l,ni='cubierta'): e("K.cn.libera();0");ve(x*l,z,ni,a=-1.57*l);e(quieto)
t9=time.time();disp=0
LIM=int(os.environ.get('LIM','400'))
while time.time()-t9<LIM:
    e("SIN()");l=L_();i=0 if l>0 else 1;c=e(f"(()=>{{const c=K.cn.B.c[{i}];return [c.q.join(''),c.ata,c.dentro,c.sucio,c.cebado,K.cn.B.mano?.k||'']}})()");n0=e("LOG.length")
    if c[5] and c[5]!='':
        boton('Dejar',1);libre()
    if not c[0]:
        # la caja de saquitos, a mano
        e("(()=>{const q=K.COMBATE.n.cm.B.cajas[0];if(q.en!=='mano'){q.en='cubierta';q.n=8;q.x=1;q.z=-5.3}MUN.pasaBat(K.COMBATE.n)})();0");pasa(.3)
        if c[3]:
            v_(1.55,-5.5,l);boton('Coger la lanada');libre();v_(1.55,-6.1,l);boton('Mojar');libre();v_(1.7,-4.6,l);boton('Limpiar');pasa(.3);palo();print('  limpio?',e(f"[K.cn.B.c[{i}].sucio,K.COMBATE.n.cm.B.c[{i}].sucio]"));v_(1.55,-5.3,l);boton('Dejar');libre()
        v_(1.25,-4.85,1);boton('Coger un saquito');libre();boton('Coger otro');libre();v_(1.7,-4.6,l);boton('Meter un saq');libre();boton('Meter un saq');libre()
        for k,z in (('taco',-5.36),('bala',-4.9),('taco',-5.36)):v_(1.6,z,l);boton('Coger un taco' if k=='taco' else 'Coger una bala');libre();v_(1.7,-4.6,l);boton('Meter la bala' if k=='bala' else 'Meter el taco');libre()
    c=e(f"(()=>{{const c=K.cn.B.c[{i}];return [c.q.join(''),c.ata,c.dentro,c.sucio,c.cebado]}})()")
    if c[0] and c[1]<len(c[0]):v_(1.55,-5.3,l);boton('Coger el atacador');libre();v_(1.7,-4.6,l);boton('Atacar');pasa(.3);palo();v_(1.55,-5.3,l);boton('Dejar');libre()
    if c[2]:v_(1.1,-4.3,l);boton('Sacar el ca');libre();pasa(.4)
    v_(1.15,-4.3,l)
    if not c[4]:boton('Cebar');libre()
    k0=e("K.COMBATE.n.cm.tiros");ocupado=e(f"(()=>{{const q=MUN.gente.get(K.COMBATE.n.cm.art[0]).bot;return q.i==={i}&&!!q.w?q.w.hace:0}})()");boton('Apuntar');pasa(1.2);boton('¡Fuego!');pasa(3);k1=e("K.COMBATE.n.cm.tiros");disp+=1;ya=e(f"(()=>{{const a=K.cn.B.c[{i}],b=K.COMBATE.n.cm.B.c[{i}];return [a.q.join(''),a.dentro,a.cebado,a.sucio].join()===[b.q.join(''),b.dentro,b.cebado,b.sucio].join()}})()")
    print('DISPARO',disp,'Tomás ahí:',ocupado,'banda',l,'sale' if k1>k0 else 'NO SALE','igual que el servidor' if ya else 'DISTINTO',e(f"JSON.stringify(LOG.slice({n0}).filter(q=>q[4]==='IGUAL'))")[:900],e("K.COMBATE.n.hun||K.COMBATE.e.hun||0"))
    if k1<=k0:e('window.DIB=1;0');foto('nosale%d'%disp,.1);e('window.DIB=0;0')
