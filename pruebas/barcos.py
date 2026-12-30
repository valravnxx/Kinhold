# dos barcos a la vez en el muelle, uno pasa cerca del otro en la mar, corte del servidor y vuelta. python3 pruebas/barcos.py
import re,os,tempfile;src=open('pruebas/pareja.py').read();exec(src[:src.index("JS=[]\ntry:")].replace("P=8191","P=8291"))
JS=[]
try:
  with sync_playwright() as p:
    a=J(p,'Valravn',False);JS.append(a);b=J(p,'Yara',False);JS.append(b);a.ve(-.8,32.2);a.boton('Pedir el barco');b.ve(-.5,32.0);b.boton('Pedir el barco')
    fase=lambda e,i:next(x for x in e['naves'] if x['id']==i)['fase'];espera(lambda e:fase(e,'n1')=='amarrado' and fase(e,'n2')=='amarrado',150,'dos amarrados')
    a.ve(-.2,36);b.ve(.6,37.5);a.e("K.C.a=K.C.da=Math.PI+.5;K.C.d=4");b.e("K.C.a=K.C.da=Math.PI-.2;K.C.d=4");a.e("window.CAM=(P,O,up,k)=>{k.local(k.pv[0],3,15,78,P);k.local(k.pv[0],0,2,44,O)};0");b.e("window.CAM=(P,O,up,k)=>{k.local(k.pv[0],1.2,3.6,42.5,P);k.local(k.pv[0],-4,2.2,50,O)};0");a.g.wait_for_timeout(400);foto('dosbarcos')
    a.e("window.CAM=(P,O,up,k)=>{k.local(k.pv[0],-.6,3.4,32.8,P);k.local(k.pv[0],.3,2.9,37.5,O)};0");b.e("window.CAM=(P,O,up,k)=>{k.local(k.pv[0],.4,3.3,44.2,P);k.local(k.pv[0],-1.4,2.2,40.5,O)};0");a.g.wait_for_timeout(300);foto('camisas');b.e("window.CAM=null")
    b.ve(-1.0,48.55,.3);b.boton('Subir a bordo');b.g.wait_for_timeout(1500);b.foto('sube2');b.g.wait_for_function("K.miMarco()[0]=='n'&&!K.faena",timeout=9000);b.g.wait_for_timeout(500);b.e("K.C.a=K.C.da=.3");b.foto('abordo2')
    b.ve(.98,-3.3,.3);b.ve(.78,-5.2,.3);b.boton('Mirar la carta');c=b.e("K.carta.bocas[1]")
    for x,z in((-6600,-7600),(-3900,-7300),(c['x'],c['z'])):b.g.mouse.click(*b.e(f"K.carta.aPantalla({{x:{x},z:{z}}})"))
    b.g.locator('#ctraza').click();b.ve(.98,-6.4,.3);b.ve(-1.0,-6.95,.3);b.boton('Soltar la amarra de popa');b.aros(8,99);b.tira('cobra');espera(lambda e:fase(e,'n2')=='sale',30,'sale sola con Mateo');b.g.wait_for_timeout(9000);a.e("window.CAM=null");a.ve(-.6,56,espera=False);b.foto('sale2');b.g.wait_for_timeout(8000);a.llega();a.e("K.C.a=K.C.da=-.6;K.C.d=5");a.foto('lo_ve_irse')
    # suavidad: lo que avanza el barco en cada cuadro, medido en el cuadro
    b.e("window.MV=[];const k0=K.cuadro;K.cuadro=d=>{k0(d);MV.push([K.red.hora(),K.S.x,K.S.z,K.S.v])};0");time.sleep(8);m=b.e("MV.splice(0)");v=[(math.hypot(y[1]-x[1],y[2]-x[2])/(y[0]-x[0]),y[3]) for x,y in zip(m,m[1:]) if y[0]-x[0]>.012];d=sorted(abs(q-w) for q,w in v);print(f'suavidad: {len(v)} cuadros, la velocidad vista se aparta de la real {d[len(d)//2]:.2f} m/s de media y {d[int(len(d)*.98)]:.2f} en el peor 2 %; margen {b.e("K.red.retraso"):.2f} s')
    b.e("K.red.manda=(o=>m=>{})(K.red.manda)") if False else None
    sv.kill();time.sleep(2.5);a.foto('corte');print('corte visible',a.e("getComputedStyle(document.querySelector('#corte')).display"));print('errores',a.g.errores[:4],b.g.errores[:4])
finally:sv.kill()
