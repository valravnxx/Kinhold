# Cada faena de cerca, con el cuerpo entero trabajando. python3 pruebas/faenas.py [nombre…] -> capt/f_<faena>.jpg (cuatro momentos)
import sys;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
from PIL import Image
import io
L=dict(halar=('halar',None,'cubierta',(3.2,1.5,2.6),1.1),cobra=('suelta','popa','cubierta',(1.6,1.7,1.9),1.0),lanza=('lanza',None,'cubierta',(2.6,1.3,3.0),1.0),leva=('leva',None,'cubierta',(1.3,1.9,1.6),.8),fondo=('fondo',None,'cubierta',(1.3,1.9,1.6),.8),bomba=('bomba',None,'sollado',(-1.9,1.1,.5),.9),cana=('cana',None,'cubierta',(2.4,1.3,2.8),1.1),cargado=(None,None,'puerto',(-1.4,1.0,2.4),1.0),andar=(None,None,'puerto',(-1.6,.9,2.6),1.0),correr=(None,None,'puerto',(-1.6,.9,2.6),1.0),sentado=(None,None,'puerto',(2.0,1.2,2.4),.6))
LIBRE='libre' in sys.argv   # con la cámara del juego
S={'halar':'DRIZA','suelta':'POPA','lanza':'PROA','leva':'MOLINETE','fondo':'MOLINETE','bomba':'BOMBA','cana':'TIMON'}
with sync_playwright() as p:
    b,g=abre(p,520,520,'entra&calidad=baja');g.wait_for_timeout(300);t=[500.]
    def pasa(n=1,dt=.05):
        for _ in range(n):t[0]+=dt;g.evaluate('t=>K.cuadro(.05,t)',t[0])
    pasa(6)
    for q in ([a for a in sys.argv[1:] if a!='libre'] or L):
        f,c,niv,cam,alto=L[q]
        g.evaluate("""([q,f,c,niv,cam,alto,s])=>{const M=K.red.mundo,j=[...M.gente.values()][0],n=M.naveDe(j);K.S0=1;if(j.fa){n.acaba(j.fa,false);j.fa=null}j.carga=null;n.timon=null;K.tec.clear();K.postura=null;window.MUDO=0;document.querySelectorAll('.ui,#marca').forEach(e=>e.style.visibility='hidden');
          if(!cam)window.CAM=null;else window.CAM=(P,O,up,h)=>{const y=K.yoV,m=y.grupo;m.updateMatrixWorld(true);P.set(...cam);P.y+=0;m.localToWorld(P);O.set(0,alto,0);m.localToWorld(O);up.set(0,1,0)};
          if(niv==='puerto'){Object.assign(j,{marco:'p0',x:0,z:20,nivel:'cubierta'});K.al({tipo:'sitio',marco:'p0',x:0,z:20,nivel:'cubierta'});if(q==='cargado')j.carga=n.id;j.toca=true;return}
          const D=K.SITIOS[s];Object.assign(j,{marco:n.id,x:D.x,z:D.z,nivel:niv});n.fase=q==='cobra'?'amarrado':q==='lanza'?'arrima':'mar';n.amarras={proa:q==='cobra',popa:q==='cobra'};n.ap.mayor=.3;n.agua=.5;if(q==='leva'||q==='fondo'){n.anc.estado=q==='leva'?'fondo':'arriba';n.anc.cabo=q==='leva'?20:0;n.anc.prof=8}if(!n.ruta.hay&&q==='cobra')n.ruta.pon([{x:0,z:500}]);
          M.cambio(n);j.toca=true;K.al({tipo:'nave',l:n.lento()});K.al({tipo:'sitio',marco:n.id,x:D.x,z:D.z,nivel:niv})}""",[q,f,c,niv,None if LIBRE else cam,alto,S.get(f)])
        pasa(4)
        if f=='cana':g.evaluate("K.envia({tipo:'timon',v:'coge'});0")
        elif f:g.evaluate("([f,c])=>{K.envia({tipo:'faena',f,c})}",[f,c])
        pasa(22)
        if q=='cobra':g.evaluate("K.cobra();0")
        if q=='sentado':g.evaluate("K.postura='sentado';0")
        if q in('andar','correr','cargado'):g.evaluate("q=>{K.tec.add('KeyW');if(q==='correr')K.tec.add('ShiftLeft')}",q)
        I=[]
        for k in range(4):
            for _ in range({'andar':3,'correr':3,'cargado':4,'sentado':12,'lanza':7}.get(q,5)):
                if q in('halar','cobra','leva'):g.evaluate("K.tira(.12);0")
                if q=='bomba':g.evaluate("K.faena&&(K.faena.tiro=2);0")
                if q=='fondo':g.evaluate("K.envia({tipo:'da',si:true});0")
                if q=='lanza':g.evaluate("k=>{const f=K.faena;if(!f)return;if(k<2)f.f=Math.min(1,f.f+.12);else if(f.vuela<0){f.vuela=0}}",k)
                pasa()
            I.append(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=90))))
        o=Image.new('RGB',(2080,520));[o.paste(i,(520*k,0)) for k,i in enumerate(I)];o.save(f'capt/f_{q}.jpg',quality=88);print(q,g.evaluate("[K.faena&&K.faena.tipo,K.yoV.vista,K.lleva,K.cargado]"),g.errores[:2],flush=True)
    b.close()
