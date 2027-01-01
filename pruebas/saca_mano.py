import sys,json;sys.path.insert(0,'pruebas')
from foto import abre
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b,g=abre(p,480,300,'entra&flota&calidad=media',False);g.wait_for_timeout(3000)
    for k in range(20):g.evaluate('t=>{K.cuadro(.05,t);return 0}',400+k*.05)
    r=g.evaluate("""()=>{const out={};const L=[...K.co.gente.values()].filter(p=>p.v?.huesos);
      for(const p of L){const s=p.as[11]?'ella':'el';if(out[s])continue;const v=p.v,H=v.huesos;let M=[];v.grupo.traverse(o=>{if(o.isSkinnedMesh&&/^piel/.test(o.name||''))M.push(o)});
       const ns=Object.keys(H).filter(n=>/_r$|^RightHand$|^RightForeArm$/.test(n)&&!/index_01|middle_01|pinky_01|agarre/.test(n)),o={nombre:p.nombre,meshes:M.map(m=>m.name+':'+m.visible+':'+m.geometry.attributes.position.count),h:{}};
       for(const n of ns){const h=H[n];o.h[n]={pa:h.parent.name,pos:h.position.toArray(),q:h.quaternion.toArray(),rep:h.userData.reposo||null}}
       const m=M.find(m=>m.visible)||M[0];const G=m.geometry,sk=m.skeleton,a=G.attributes,W=a.skinWeight,I=a.skinIndex,names=sk.bones.map(b=>b.name);o.bones=names;const keep=[],ix=new Map();
       const ok=new Set(ns.map(n=>names.indexOf(n)));o.v=[];o.sk=[];
       for(let i=0;i<a.position.count;i++){let w=0,l=[];for(let k=0;k<4;k++){const b=I.getComponent(i,k),x=W.getComponent(i,k);if(x>0){if(b<names.length){if(ok.has(b)&&names[b]!=='RightForeArm')w+=x;l.push([names[b],x])}else l.push(['aux'+b,x])}}if(w>.5){ix.set(i,o.v.length);o.v.push([a.position.getX(i),a.position.getY(i),a.position.getZ(i)]);o.sk.push(l)}}
       o.t=[];const t=G.index;for(let i=0;i<t.count;i+=3){const q=[0,1,2].map(k=>ix.get(t.getX(i+k)));if(q.every(x=>x!==undefined))o.t.push(q)}
       o.inv={};for(const n of ns)o.inv[n]=sk.boneInverses[names.indexOf(n)].toArray();o.bind=m.bindMatrix.toArray();o.esc=v.escala;
       const P=v.oficio;o.manoesc=new H.RightHand.position.constructor().setFromMatrixScale(H.RightHand.matrixWorld).toArray();out[s]=o}
      return out}""")
    json.dump(r,open('/tmp/mano.json','w'));print({k:(o['nombre'],o['meshes'],len(o['v']),len(o['t']),o['manoesc'],list(o['h'])) for k,o in r.items()});b.close()
