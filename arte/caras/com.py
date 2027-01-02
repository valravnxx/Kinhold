import numpy as np,bpy,json
from quien import ELLA,DIR,OC,DN,TODAS
from mathutils import Vector
B=DIR+'base/';FINA=True
def lee(n,d=B):
    if n=='piel' and FINA:
        z=np.load(DIR+'piel_fina.npz');return z['P'],z['F'],z['U'],z['N']
    f=lambda k,t,c:np.fromfile(f'{d}{n}.{k}',t).reshape(-1,c)
    P=f('POSITION',np.float32,3).astype(float);return P,f('IDX',np.uint32,3).astype(int),f('TEXCOORD_0',np.float32,2).astype(float),f('NORMAL',np.float32,3).astype(float)
def meta(): return json.load(open(B+'meta.json'))['meta']
def limpia():
    bpy.ops.wm.read_factory_settings(use_empty=True);return bpy.context.scene
def malla(nom,P,F,UV=None,N=None,mat=None,liso=True):
    m=bpy.data.meshes.new(nom);Q=np.c_[P[:,0],-P[:,2],P[:,1]];m.from_pydata(Q.tolist(),[],F.tolist())
    if UV is not None:
        u=m.uv_layers.new(name='UV');L=np.zeros(len(m.loops),int);m.loops.foreach_get('vertex_index',L);V=UV[L].copy();V[:,1]=1-V[:,1];u.data.foreach_set('uv',V.ravel())
    if liso:m.polygons.foreach_set('use_smooth',[True]*len(m.polygons))
    if N is not None:m.normals_split_custom_set_from_vertices(np.c_[N[:,0],-N[:,2],N[:,1]].tolist())
    o=bpy.data.objects.new(nom,m);bpy.context.scene.collection.objects.link(o)
    if mat:m.materials.append(mat)
    return o
def meshy(f):
    a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f);o=[x for x in bpy.data.objects if x not in a and x.type=='MESH'][0];bpy.context.view_layer.update();M=np.array(o.matrix_world);n=len(o.data.vertices);P=np.zeros(n*3);o.data.vertices.foreach_get('co',P);P=P.reshape(-1,3)@M[:3,:3].T+M[:3,3];F=np.zeros(len(o.data.polygons)*3,int);o.data.polygons.foreach_get('vertices',F)
    for x in [x for x in bpy.data.objects if x not in a]:bpy.data.objects.remove(x)
    return np.c_[P[:,0],P[:,2],-P[:,1]],F.reshape(-1,3)
def camara(S,centro,d,esc,px):
    c=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));S.collection.objects.link(c);S.camera=c;c.data.type='ORTHO';c.data.ortho_scale=esc;c.data.clip_start=.01;D=Vector((d[0],-d[2],d[1])).normalized();p=Vector((centro[0],-centro[2],centro[1]));c.location=p+D*1.5;c.rotation_euler=(-D).to_track_quat('-Z','Y').to_euler();S.render.resolution_x=S.render.resolution_y=px;return c
MS={k:f'/tmp/mh/m{i}.glb' for i,k in enumerate(['viejo','joven','ancho','labios','aguileno','redondo'])}
