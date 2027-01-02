(e("K.COMBATE.va();0"),[(pasa(.1,.05),g.wait_for_timeout(600)) for _ in range(6)]);pasa(.5)
quieto="YO().inmune=1e12;MUN.gente.get(K.COMBATE.n.cm.art[0]).inmune=1e12;0"
e(quieto)
def esperaA(c,s=60):
    for i in range(int(s/.5)):
        if e(c):return True
        pasa(.5)
    return False
def asta():
    e("(()=>{window.AS=1})()")
    for i in range(80):
        if e("K.cn.act!=='asta'"):
            e("K.tec.clear();0");return
        e("K.tec[K.cn.A.toco?'delete':'add']('KeyW');K.tec[K.cn.A.toco?'add':'delete']('KeyS');0");pasa(.2)
if hay('apunta'):
    ok(esperaA("(()=>{const n=K.COMBATE.n,i=n.cm.banda>0?0:1;return n.cm.B.c[i].cebado&&K.cn.B.c[i].cebado&&n.cm.d<90})()",90),'cargado el de esa banda');L=e("K.COMBATE.n.cm.banda");e("MUN.gente.get(K.COMBATE.n.cm.art[0]).bot.fin=1;0");ve(1.15*L,-4.3,a=-1.57*L);e(quieto);pasa(.5);foto('10_junto');haz('Apuntar');pasa(1.6);foto('11_apunta');e("K.cn.empuja(-90,25,K.cam);0");pasa(.8);foto('12_movido')
    print('espera al costado',esperaA('K.cn.apunta&&!K.cn.corto',60))
    # apuntar de verdad: se corrige hasta que la marca cae en el casco
    for i in range(260):
        q=e("(()=>{const r=document.querySelector('#miraca').style.transform.match(/[-\\d.]+/g).map(Number),b=K.COMBATE.e.b,v=K.pos;const w=K.co.naves.get(K.COMBATE.e.id).vista.grupo.position.clone();w.y+=.5;w.project(K.cam);return [r[0],r[1],(w.x+1)/2*innerWidth,(1-w.y)/2*innerHeight,w.z]})()")
        if q[4]<1:e(f"K.cn.empuja({(q[2]-q[0])*.5},{(q[3]-q[1])*.5},K.cam);0")
        pasa(.1)
        if i>4 and abs(q[2]-q[0])<14 and abs(q[3]-q[1])<8:break
    print('marca a',round(q[2]-q[0]),round(q[3]-q[1]),'tras',i);foto('13_al_casco');k0=e("K.COMBATE.e.dn.length");haz('¡Fuego!')
    for i in range(8):foto(f'14_f{i}',.25)
    pasa(2);print('agujeros',k0,e("K.COMBATE.e.dn.length"));foto('15_despues')
if hay('carga'):
    e("K.cn.libera();K.COMBATE.va();0");[(pasa(.1,.05),g.wait_for_timeout(600)) for _ in range(6)];e(quieto)
    e("MUN.gente.get(K.COMBATE.n.cm.art[0]).bot.fin=1;for(const c of K.COMBATE.n.cm.B.c){Object.assign(c,{q:[],ata:0,sucio:true,tP:null})};MUN.pasaBat(K.COMBATE.n);0");pasa(1)
    Q="K.COMBATE.n.cm.B.c[0]"
    ve(1.1,-.9,'sollado',a=1.57,d=3);e(quieto);pasa(1);foto('20_panol');haz('Coger la caja');pasa(1.2);foto('20_coge_caja');pasa(1);foto('20_con_caja');ok(e("K.cn.B.mano?.k==='caja'"),'caja en brazos')
    ve(1.25,-4.75,a=-1.9,gi=2.6);e(quieto);pasa(.5);foto('21_caja_arriba');haz('Dejar la caja');pasa(2.5);ok(e("K.COMBATE.n.cm.B.cajas.some(c=>c.en==='cubierta')"),'caja en cubierta');foto('21_caja_dejada')
    ve(1.55,-5.5,a=-1.57);e(quieto);pasa(.4);haz('Coger la lanada');pasa(1.3);ve(1.55,-6.1,a=-1.57);haz('Mojar');pasa(.8);foto('22_moja');pasa(1);ve(1.7,-4.6,a=-1.57);haz('Limpiar');pasa(1.5);foto('23_lanada_boca');asta();pasa(.8);ok(not e(Q+".sucio"),'limpio')
    ve(1.55,-5.3,a=-1.57);haz('Dejar la lanada');pasa(1.3)
    def caja():
        c=e("K.COMBATE.n.cm.B.cajas.find(c=>c.en==='cubierta')");ve(c['x']+.25,c['z']+.45,a=-1.57)
    caja();haz('Coger un saquito');pasa(1.1);haz('Coger otro');pasa(1.1);foto('24_saquitos');ve(1.7,-4.6,a=-1.57);haz('Meter un saquito');pasa(1.3);foto('25_mete');pasa(.6);haz('Meter un saquito');pasa(2)
    for k,z in (('taco',-5.36),('bala',-4.9),('taco',-5.36)):ve(1.6,z,a=-1.57);haz('Coger un' if k=='taco' else 'Coger una');pasa(1.1);ve(1.7,-4.6,a=-1.57);haz('Meter');pasa(2)
    print(e(Q+".q.join('')"));ve(1.55,-5.3,a=-1.57);haz('Coger el atacador');pasa(1.3);ve(1.7,-4.6,a=-1.57);haz('Atacar');pasa(1.5);foto('26_ataca');asta();pasa(.8);ok(e(Q+".ata")==5,'atacado');ve(1.55,-5.3,a=-1.57);haz('Dejar');pasa(1.3)
    ve(1.1,-4.3,a=-1.57);haz('Sacar el cañón');pasa(2.2);foto('27_empuja');pasa(3);haz('Cebar',40);pasa(1.5);foto('28_ceba');pasa(1.2);ok(e(Q+".cebado"),'cebado');foto('29_listo')

if hay('pelea'):
    ve(.6,1.0,'sollado');(e("K.COMBATE.va();0"),[(pasa(.1,.05),g.wait_for_timeout(600)) for _ in range(6)]);pasa(1);ok(e("K.pos.nivel==='cubierta'&&Math.abs(K.pos.z+2.2)<.3"),'al repetir, se empieza en cubierta')
    # quien juega ayuda de verdad: tapona, achica y dispara lo que Tomás deja listo; hasta que uno se hunda
    (e("K.COMBATE.va();0"),[(pasa(.1,.05),g.wait_for_timeout(600)) for _ in range(6)]);pasa(1);n=0
    e("""window.AYUDA=()=>{const q=K.COMBATE,n=q.n,M=MUN;if(!n.cm||n.hun)return;const e=M.naves.get(n.cm.con);if(!e)return;const i=n.cm.banda>0?0:1,c=n.cm.B.c[i];if(c.cebado&&n.cm.d<90&&K.pos.nivel==='cubierta'&&!K.cn?.ocupado)return 'apunta';};0""")
    for i in range(260):
        pasa(5);a=e("AYUDA()")
        if i%6==0:foto(f'40_p{i:02d}')
        r=e("(()=>{const q=K.COMBATE;return [q.n.hun,q.e.hun,!!MUN.naves.get(q.e.id),q.n.dn.length,q.e.dn.length,q.n.agua,q.e.agua]})()")
        if r[0] or r[1]:break
    ok(r[0] or r[1],'alguien se hunde');print('final',r);e("""window.CAM=(P,O,up)=>{const a=(K.COMBATE.e.hun?K.COMBATE.e:K.COMBATE.n).b,n=(K.COMBATE.e.hun?K.COMBATE.n:K.COMBATE.e).b,dx=a.x-n.x,dz=a.z-n.z,l=Math.hypot(dx,dz);P.set(a.x-dx/l*24+dz/l*10,7,a.z-dz/l*24-dx/l*10);O.set(a.x,2,a.z);up.set(0,1,0)};0""")
    for i in range(5):foto(f'41_hunde{i}',3)
    cam();g.wait_for_timeout(13500);foto('42_panel',3);ok(e("!!document.querySelector('#fincm')"),'panel del final');e("document.querySelector('#fincm button').click();0");[(pasa(.3,.05),g.wait_for_timeout(600)) for _ in range(6)];foto('43_otro');ok(e("K.COMBATE.n.hun===0&&K.pos.marco==='barco'&&!!K.cn"),'otro combate')

if hay('mira'):
    # los dos barcos desde fuera, y el cañón de cerca
    (e("K.COMBATE.va();0"),[(pasa(.1,.05),g.wait_for_timeout(600)) for _ in range(6)]);pasa(33);cam(3.2,3.9,-2.0,1.9,2.2,-4.1);foto('03_canon',.2);e("window.CAM=(P,O,up)=>{const a=K.COMBATE.e.b,n=K.COMBATE.n.b,dx=a.x-n.x,dz=a.z-n.z,l=Math.hypot(dx,dz);P.set(a.x-dx/l*17+dz/l*9,4.5,a.z-dz/l*17-dx/l*9);O.set(a.x,2,a.z);up.set(0,1,0)};0")
    for i in range(3):foto(f'04_enemigo{i}',3)
    e("window.CAM=(P,O,up)=>{const a=K.COMBATE.e.b,n=K.COMBATE.n.b,x=(a.x+n.x)/2,z=(a.z+n.z)/2,dx=a.x-n.x,dz=a.z-n.z,l=Math.hypot(dx,dz);P.set(x+dz/l*62,14,z-dx/l*62);O.set(x,4,z);up.set(0,1,0)};0");foto('05_los_dos',2);cam()

if hay('pierde'):
    (e("K.COMBATE.va();0"),[(pasa(.1,.05),g.wait_for_timeout(600)) for _ in range(6)]);foto('50_empieza',.5);foto('50_sigue',4)
    e("K.COMBATE.n.agua=.995;K.COMBATE.n.dn.push({x:2.2,y:-.3,z:0,d:[-1,0,0],r:.15,s:77,e:1,c:0,p:0,l:0});MUN.cambio(K.COMBATE.n);0")
    for i in range(6):foto(f'51_pierde{i}',2)
    g.wait_for_timeout(13500);foto('52_panel',3);ok(e("!!document.querySelector('#fincm')"),'panel al perder');e("document.querySelector('#fincm button').click();0");[(pasa(.3,.05),g.wait_for_timeout(700)) for _ in range(6)];foto('53_otro',1);ok(e("(()=>{const p=K.co.gente.get(MUN.naves.get(K.COMBATE.n.id).cm.art[0]);return !!p?.visto&&p.v.vestido&&p.v.grupo.visible})()"),'Tomás está en cubierta al repetir');ok(e("K.pos.marco==='barco'&&K.COMBATE.n.hun===0&&!!K.cn"),'otra vez a bordo')

if hay('proa'):   # dos cañones, uno por banda: las portas de proa, cerradas
    e("K.COMBATE.va();0");pasa(2);g.wait_for_timeout(5000);pasa(1)
    cam(-.3,2.9,3.7,2.3,1.85,4.1);foto('60_porta_dentro',.2);cam(7.5,3.2,7.5,1.5,1.5,3.6);foto('61_porta_fuera',.2);cam(-1.0,4.2,7.2,.4,1.2,1.5);foto('62_proa',.2);cam()

if 'seguido' in PT:   # cargar y tirar sin pararse, con las dos bandas y el artillero trabajando (valravnx, 1 ene 2027: «no se limpian las brasas», «das a fuego y no disparas»)
    exec(open(os.path.join('pruebas','combate_seguido.py')).read())
