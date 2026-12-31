"""Fragata.blend: el barco del juego, por grupos, con sus materiales. python3 blend.py"""
import bpy,json,struct,numpy as np,sys
from PIL import Image
from base import CAPA
b=open('fragata_nuevo.glb','rb').read();l=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+l]);B=b[28+l:]
def acc(i):
    a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];n={'VEC2':2,'VEC3':3,'VEC4':4,'SCALAR':1}[a['type']];t={5126:'f4',5120:'i1',5123:'u2',5125:'u4'}[a['componentType']];st=v.get('byteStride');c=a['count'];return np.frombuffer(B,t,c*(st//np.dtype(t).itemsize if st else n),v['byteOffset']).reshape(c,-1)
bpy.ops.wm.read_factory_settings(use_empty=True);C=np.asarray(Image.open('../../rec/obra_c.webp').convert('RGB'))/255.;N=np.asarray(Image.open('../../rec/obra_n.webp').convert('RGB'))/255.;M=np.asarray(Image.open('../../rec/obra_m.webp').convert('RGB'))/255.;ms=[]
def img(n,a,cs='Non-Color'):
    h,w=a.shape[:2];i=bpy.data.images.new(n,w,h);i.colorspace_settings.name=cs;i.pixels.foreach_set(np.dstack([a,np.ones((h,w))])[::-1].astype('f4').ravel());i.pack();return i
for k,(nm,la) in enumerate(CAPA.items()):
    m=bpy.data.materials.new(nm);ms.append(m);m.use_nodes=True;t=m.node_tree;bs=t.nodes.get('Principled BSDF') or next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');at=t.nodes.new('ShaderNodeVertexColor');at.layer_name='Color';L=t.links.new
    if la<12:
        s=slice(la*1024,la*1024+1024);p=M[s][...,:1];x=t.nodes.new('ShaderNodeTexImage');x.image=img(nm+'_color',C[s]**2*np.where(p>.5,2,1)*.5);mu=t.nodes.new('ShaderNodeVectorMath');mu.operation='MULTIPLY';L(x.outputs[0],mu.inputs[0]);e=t.nodes.new('ShaderNodeVectorMath');e.operation='SCALE';e.inputs['Scale'].default_value=2.;L(mu.outputs[0],e.inputs[0])
        if nm=='ladrillo':mu.inputs[1].default_value=(1,1,1)
        else:L(at.outputs[0],mu.inputs[1])
        L(e.outputs[0],bs.inputs['Base Color']);r=t.nodes.new('ShaderNodeTexImage');r.image=img(nm+'_rugosidad',np.repeat(N[s][...,2:],3,2));L(r.outputs[0],bs.inputs['Roughness']);xy=N[s][...,:2]*2-1;z=np.sqrt(np.clip(1-(xy**2).sum(-1),0.02,1));nn=t.nodes.new('ShaderNodeTexImage');nn.image=img(nm+'_relieve',np.dstack([xy*.5+.5,z*.5+.5]));nm_=t.nodes.new('ShaderNodeNormalMap');L(nn.outputs[0],nm_.inputs['Color']);L(nm_.outputs[0],bs.inputs['Normal']);bs.inputs['Metallic'].default_value=.9 if nm in('hierro','bronce','cobre') else 0
    else:
        L(at.outputs[0],bs.inputs['Base Color'])
        if nm=='luz':bs.inputs['Emission Color'].default_value=(1,.6,.25,1);bs.inputs['Emission Strength'].default_value=4
Q=lambda v:np.c_[v[:,0],-v[:,2],v[:,1]]
ya={}
for i,nd in enumerate(j['nodes']):
    def pon(o):
        q=nd.get('rotation');tr=nd.get('translation',[0,0,0]);o.location=(tr[0],-tr[2],tr[1])
        if q:o.rotation_mode='QUATERNION';o.rotation_quaternion=(q[3],q[0],-q[2],q[1])
    if nd['mesh'] in ya:o=bpy.data.objects.new(nd['name'],ya[nd['mesh']]);pon(o);bpy.context.scene.collection.objects.link(o);continue
    a=j['meshes'][nd['mesh']]['primitives'][0];at=a['attributes'];V=acc(at['POSITION']);F=acc(a['indices']).reshape(-1,3);No=acc(at['NORMAL'])[:,:3]/127.;U=acc(at['TEXCOORD_0']);U1=acc(at['TEXCOORD_1']);Co=acc(at['COLOR_0'])/65535.
    u,ix=np.unique(np.round(V*20000).astype(int),axis=0,return_inverse=True)[0:2];_,fi=np.unique(np.round(V*20000).astype(int),axis=0,return_index=True);ix=ix.reshape(-1);me=bpy.data.meshes.new(nd['name']);W=Q(V[fi]);T=ix[F];ok=(T[:,0]!=T[:,1])&(T[:,1]!=T[:,2])&(T[:,0]!=T[:,2]);T=T[ok];FF=F[ok]
    me.vertices.add(len(W));me.vertices.foreach_set('co',W.astype('f4').ravel());me.loops.add(len(T)*3);me.loops.foreach_set('vertex_index',T.astype('i4').ravel());me.polygons.add(len(T));me.polygons.foreach_set('loop_start',np.arange(len(T))*3)
    for m in ms:me.materials.append(m)
    me.polygons.foreach_set('material_index',np.floor(U1[FF[:,0],0]+.001).astype('i4'));me.update(calc_edges=True);uv=me.uv_layers.new(name='uv');w=U[FF.ravel()].copy();w[:,1]=1-w[:,1];uv.data.foreach_set('uv',w.astype('f4').ravel());c=me.color_attributes.new('Color','FLOAT_COLOR','CORNER');c.data.foreach_set('color',Co[FF.ravel()].astype('f4').ravel());me.normals_split_custom_set(Q(No)[FF.ravel()].tolist())
    ya[nd['mesh']]=me;o=bpy.data.objects.new(nd['name'],me);pon(o);bpy.context.scene.collection.objects.link(o)
    if nd['name'] in('moton','garrucho','barrilito'):o.location=(7,{'moton':0,'garrucho':1.5,'barrilito':3}[nd['name']],1)
bpy.ops.wm.save_as_mainfile(filepath=sys.argv[1],compress=True)
