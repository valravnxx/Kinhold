import sys,json;sys.path.insert(0,'.')
from taller import *
JS2=r"""()=>{const TOL=window.TOL_||1;const O=()=>K.yoV.oficio,DN=['indice','medio','anular','menique','pulgar'];let tt=window.TT0;
 const pasa=n=>{for(let i=0;i<n;i++){tt+=.06;window.MUDO=1;K.cuadro(.06,tt)}K.yoV.grupo.updateMatrixWorld(true)};
 // solo la piel de las manos, por dedo
 const LISTA=()=>{const m=TA.mallas().find(q=>/^piel/.test(q.name)),I=m.geometry.attributes.skinIndex,W=m.geometry.attributes.skinWeight,G={};for(let i=0;i<I.count;i++){let k=0,b=-1;for(let q=0;q<4;q++){const w=W.array[i*4+q];if(w>b){b=w;k=I.array[i*4+q]}}const n=m.skeleton.bones[k]?.name||'';const d=/^(indice|medio|anular|menique|pulgar)([123])_([lr])$/.exec(n);if(d)G[d[1]+d[3]]?.add(i)||(G[d[1]+d[3]]=new Set([i]));else if(/Hand$/.test(n)){const q='mano'+(n[0]==='L'?'l':'r');(G[q]||=new Set).add(i)}}return[m,G]};
 let ML=null;const hondo=k=>{const[m,G]=ML;m.skeleton.update();const S=G[k],P=TA.piel(m,(I,W,i)=>S.has(i)),r=TA.prof(P,K.yoV.bulto);return r.length?r[0][0]:0},lejos=k=>{const[m,G]=ML;m.skeleton.update();const S=G[k];return TA.cerca(TA.piel(m,(I,W,i)=>S.has(i)),K.yoV.bulto)};
 window.AJ={ini(){pasa(4);ML=LISTA();return Object.entries(ML[1]).map(([k,v])=>[k,v.size])},
  pon(c,G,D){O().PRESA[c]=G;O().LLEVA[c]=D;pasa(6)},
  mano(c,G){const D=[...Array(12).fill(0),.05];AJ.pon(c,G,D);return Math.max(hondo('manol'),hondo('manor'))},
  dedos(c,G){const D=[...Array(12).fill(0),.05],ang=t=>t>=0?[t*70,t*78,t*52]:[t*60,t*20,0],res={};
   const lo=[-.35,-.35,-.35,-.35],hi=[1,1,1,1];for(let v=0;v<8;v++){const mid=lo.map((x,i)=>(x+hi[i])/2);mid.forEach((t,i)=>{const a=ang(t);D[i*3]=a[0];D[i*3+1]=a[1];D[i*3+2]=a[2]});AJ.pon(c,G,D);for(let i=0;i<4;i++){const h=Math.max(hondo(DN[i]+'l'),hondo(DN[i]+'r'));if(h>TOL)hi[i]=mid[i];else lo[i]=mid[i]}}
   lo.forEach((t,i)=>{const a=ang(t);D[i*3]=a[0];D[i*3+1]=a[1];D[i*3+2]=a[2]});let pl=0,ph=.6;for(let v=0;v<6;v++){const m=(pl+ph)/2;D[12]=m;AJ.pon(c,G,D);if(Math.max(hondo('pulgarl'),hondo('pulgarr'))>1.0)ph=m;else pl=m}D[12]=pl;AJ.pon(c,G,D);
   for(const n of[...DN,'mano'])res[n]=[Math.max(hondo(n+'l'),hondo(n+'r')).toFixed(1),Math.max(lejos(n+'l'),lejos(n+'r')).toFixed(1)];return{t:lo.map(x=>+x.toFixed(2)),D:D.map(x=>+x.toFixed(2)),res}}};return AJ.ini()}"""
if __name__=='__main__':
    KS=[int(x) for x in sys.argv[1].split(',')];SAL={}
    with sync_playwright() as p:
        c=C(p,200,200);c.viste(0);c.g.evaluate(JS);TOLP=6;c.g.evaluate('window.TOL_=5;window.TT0='+str(c.t+2)+';0')
        for k in KS:
            c.g.evaluate("k=>{K.tec.clear();lleva(k,30);0}",k);c.pasa(26);print(NOM_:=['barril','caja','saco','fardo'][k],c.g.evaluate(JS2),flush=True);mejor=None
            for n,pp in((38,-.05),(50,-.05),(62,-.05),(50,.12)):
                for a in(.15,.35,.6):
                    G=dict(a=a,n=n,f=0.,p=pp,s=.019);h=c.g.evaluate("([k,G])=>AJ.mano(k,G)",[k,G]);G['f']=round(min(.022,max(0,h-2)/1000),4)
                    r=c.g.evaluate("([k,G])=>AJ.dedos(k,G)",[k,G]);q=r['res'];cost=sum(max(0,float(q[d][0])-TOLP)*3 for d in q)+sum(min(40,float(q[d][1])) for d in('indice','medio','anular','menique','mano'))+.3*float(q['pulgar'][1])+sum(40*max(0,.12-t) for t in r['t'])+sum(6*max(0,t-.55) for t in r['t'])+abs(n-55)*.05
                    if mejor is None or cost<mejor[0]:mejor=(cost,G,r)
            print('  mejor',round(mejor[0],1),mejor[1],mejor[2],flush=True);SAL[k]=dict(G=mejor[1],D=mejor[2]['D'])
        json.dump(SAL,open('./presas_%s.json'%sys.argv[1].replace(',','')  ,'w'));print(c.g.errores[:3]);c.b.close()
