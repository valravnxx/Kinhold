# qué hay posado en el suelo de cada barco (cabos, cubos, pies de muebles): del modelo del juego a src/logica/bultos.json, por filas de casillas.
# Antes, borrar de bultos.json los barcos que se vayan a medir, y node herramientas/construir.mjs friega.   python3 herramientas/bultos.py [balandra urca bergantin fragata]
import json,sys,os
from playwright.sync_api import sync_playwright
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));B=dict(cuter='f0',balandra='f1',urca='f3',bergantin='f2',fragata='f4');f=R+'/src/logica/bultos.json';J=json.load(open(f))
for k in sys.argv[1:] or B:
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_context(viewport={'width':500,'height':400}).new_page();g.on('pageerror',lambda x:print('ERR',x))
        g.goto('file://'+R+'/Fregar el barco.html?foto&entra&flota&calidad=media&barco='+B[k]);g.wait_for_function('window.LISTO',timeout=300000);g.wait_for_timeout(1500)
        g.evaluate("window.T=500;window.G_=null;window.CAM=(p,o,u,{propio})=>{window.G_=propio;p.set(0,20,0);o.set(0,0,1)};0")
        for i in range(40): g.evaluate("for(let i=0;i<5;i++)K.cuadro(.05,window.T+=.05);0");g.wait_for_timeout(400) if i<39 and not g.evaluate("!!(K.friega()&&G_&&G_.piezas.cubierta)") else None
        r=g.evaluate("""()=>{const g=G_.grupo,F=g.userData.V.F,out={},nom={};g.updateMatrixWorld(true);const inv=g.matrixWorld.clone().invert(),ms=[];g.traverse(h=>{if(!h.isMesh||h.isSkinnedMesh||!h.geometry.attributes.position)return;let q=h,c=[],vis=true;while(q&&q!==g){c.push(q.name);if(q.isGroup&&!q.visible)vis=false;q=q.parent}const n=c.join('/');if(!vis||/mayor|foque|vela|obenq|palo|v_|entena|pico|botavara|casco|altas|ancla|estay|sentina/.test(n)||h.geometry.type==='PlaneGeometry')return;if(!/cubierta|alcazar|interior|entre|camara|molinete|cabrestante|canon|braga|bomba|palanca|lumbre/.test(n))return;ms.push([h,n])});
for(const nv in K.friega().s){const s=K.friega().s[nv],H=new Uint8Array(s.zona.length),Li=new Uint8Array(s.zona.length),W_=new Float32Array(s.zona.length),N_=new Float32Array(s.zona.length);for(const [h,nm] of ms){const M=inv.clone().multiply(h.matrixWorld).elements,P=h.geometry.attributes.position,uv=h.geometry.attributes.uv1,I=h.geometry.index,n=I?I.count:P.count,T=[[0,0,0],[0,0,0],[0,0,0]];for(let i=0;i<n;i+=3){for(let k=0;k<3;k++){const a=I?I.getX(i+k):i+k,x=P.getX(a),y=P.getY(a),z=P.getZ(a);T[k]=[M[0]*x+M[4]*y+M[8]*z+M[12],M[1]*x+M[5]*y+M[9]*z+M[13],M[2]*x+M[6]*y+M[10]*z+M[14]]}
const u_=T[1].map((v,k)=>v-T[0][k]),w_=T[2].map((v,k)=>v-T[0][k]),N3=[u_[1]*w_[2]-u_[2]*w_[1],u_[2]*w_[0]-u_[0]*w_[2],u_[0]*w_[1]-u_[1]*w_[0]],nt=Math.abs(N3[1])/(Math.hypot(...N3)||1),ma=uv?uv.getX(I?I.getX(i):i):0;const ex=k=>Math.max(...T.map(t=>t[k])),en=k=>Math.min(...T.map(t=>t[k]));const fl=F.sueloY({x:T[0][0],z:T[0][2],nivel:nv});if(ex(1)<fl-.3||en(1)>fl+.9)continue;const N=Math.min(60,Math.max(1,Math.ceil(Math.max(ex(0)-en(0),ex(2)-en(2),(ex(1)-en(1))*.5)/.05)));for(let a=0;a<=N;a++)for(let b=0;b<=N-a;b++){const u=a/N,w=b/N,q=1-u-w,x=T[0][0]*q+T[1][0]*u+T[2][0]*w,y=T[0][1]*q+T[1][1]*u+T[2][1]*w,z=T[0][2]*q+T[1][2]*u+T[2][2]*w,c=s.en(x,z);if(c<0)continue;const d=y-F.sueloY({x,z,nivel:nv});if(nt>.9&&Math.abs(d)<.05){if(ma>1.99&&ma<11)N_[c]=Math.max(N_[c],9+d);else W_[c]=Math.max(W_[c],9+d+.002);if(d>.022&&ma<2&&nv!=='cubierta')Li[c]=1}if(H[c])continue;if(d>.05&&d<.34){H[c]=1;if(s.zona[c]>=0)nom[nm]=(nom[nm]||0)+1}}}}
const filas=(H,zona)=>{const f=[];let n=0;for(let j=0;j<s.nz;j++)for(let i=0;i<s.nx;i++){if(!H[j*s.nx+i])continue;let e=i;while(e+1<s.nx&&H[j*s.nx+e+1])e++;let z=false;for(let k=i;k<=e;k++)if(s.zona[j*s.nx+k]>=0){z=true;n++}if(z)f.push([j,i,e]);i=e}return [f,n,s.z_.reduce((a,q)=>a+q.n,0)]};
for(let c=0;c<H.length;c++)if(!H[c]&&N_[c]>W_[c])H[c]=1;out[nv]=filas(H);out[nv+'_l']=filas(Li)}return [out,nom]}""")
        for nv,(l,n,t) in r[0].items(): print(k,nv,'filas',len(l),'casillas',n,'de',t)
        print('  ',r[1]);J[k]={nv:q[0] for nv,q in r[0].items()};b.close()
    # los puntos sueltos (la junta de una tabla) no son bultos
    for nv,l in J[k].items():
        C={(j,i) for j,a,z in l for i in range(a,z+1)};V=set()
        for c in list(C):
            if c in V: continue
            q=[c];V.add(c)
            for j,i in q:
                for dj in(-1,0,1):
                    for di in(-1,0,1):
                        o=(j+dj,i+di)
                        if o in C and o not in V:V.add(o);q.append(o)
            if len(q)<4:C-=set(q)
        o=[]
        for j,i in sorted(C):
            if o and o[-1][0]==j and o[-1][2]==i-1:o[-1][2]=i
            else:o.append([j,i,i])
        J[k][nv]=o;print('  ',k,nv,len(C),'casillas')
    json.dump(J,open(f,'w'),separators=(',',':'))
