import bpy,numpy as np,math,os,sys
from mathutils import Vector,Matrix,Euler
from PIL import Image
CAPA=dict(roble=0,cubierta=1,pintada=2,brea=3,hierro=4,bronce=5,cabo=6,lona=7,lana=8,ladrillo=9,liso=10,cobre=11,vidrio=12,luz=13)
REC='/home/claude/k/rec/'
def nueva(w,h,s=96,exp=0.,look='AgX - Medium High Contrast'):
    bpy.ops.wm.read_factory_settings(use_empty=True);_M.clear();_I.clear()
    c=bpy.context.scene;c.render.engine='CYCLES';c.cycles.device='CPU';c.cycles.samples=s;c.cycles.use_denoising=True;c.cycles.denoiser='OPENIMAGEDENOISE';c.cycles.use_adaptive_sampling=True;c.cycles.adaptive_threshold=.02
    c.cycles.max_bounces=6;c.render.film_transparent=True;c.render.resolution_x=w;c.render.resolution_y=h;c.render.resolution_percentage=100;c.render.image_settings.file_format='PNG';c.render.image_settings.color_mode='RGBA';c.render.image_settings.color_depth='16'
    c.view_settings.view_transform='AgX';c.view_settings.look=look;c.view_settings.exposure=exp
    w=bpy.data.worlds.new('w');c.world=w;w.use_nodes=True
    return c
_M={};_I={}
def _im(nm,la,que):
    k=(nm,que)
    if k in _I:return _I[k]
    g=la//4;f=Image.open(f'{REC}obra_{ {"c":"c","n":"n","r":"n"}[que]}_u{g}.webp').convert('RGB');b=(0,(la%4)*2048,2048,(la%4)*2048+2048);a=np.asarray(f.crop(b))/255.
    if que=='c':
        p=np.asarray(Image.open(f'{REC}obra_m_u{g}.webp').convert('RGB').crop(b))[...,:1]/255.;a=a**2*np.where(p>.5,2,1)*.5
    elif que=='r':a=np.repeat(a[...,2:],3,2)
    else:
        xy=a[...,:2]*2-1;z=np.sqrt(np.clip(1-(xy**2).sum(-1),.02,1));a=np.dstack([xy*.5+.5,z*.5+.5])
    i=bpy.data.images.new(nm+'_'+que,2048,2048,float_buffer=(que=='c'));i.colorspace_settings.name='Non-Color';i.pixels.foreach_set(np.dstack([a,np.ones((2048,2048))])[::-1].astype('f4').ravel());i.pack();_I[k]=i;return i
def mat(nm,color=None,box=None,metal=None,rug=None,relieve=1.,rot=0,capa=0.):
    """material del barco. color: lineal; None = el del vértice. box: escala (m por baldosa) proyectado por cajas; None = UV"""
    k=(nm,color,box,metal,rug,relieve,rot,capa)
    if k in _M:return _M[k]
    m=bpy.data.materials.new(nm);m.use_nodes=True;t=m.node_tree;N=t.nodes.new;L=t.links.new
    bs=next((n for n in t.nodes if n.type=='BSDF_PRINCIPLED'),None) or N('ShaderNodeBsdfPrincipled');la=CAPA[nm]
    if color is None:at=N('ShaderNodeVertexColor');at.layer_name='Color';co=at.outputs[0]
    else:r=N('ShaderNodeRGB');r.outputs[0].default_value=(*color,1);co=r.outputs[0]
    if la<12:
        vec=None
        if box:
            tc=N('ShaderNodeTexCoord');mp=N('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/box,)*3;mp.inputs['Rotation'].default_value=(0,0,rot);L(tc.outputs['Object'],mp.inputs[0]);vec=mp.outputs[0]
        def tx(q):
            x=N('ShaderNodeTexImage');x.image=_im(nm,la,q)
            if box:x.projection='BOX';x.projection_blend=.2;L(vec,x.inputs[0])
            return x.outputs[0]
        mu=N('ShaderNodeVectorMath');mu.operation='MULTIPLY';L(tx('c'),mu.inputs[0]);e=N('ShaderNodeVectorMath');e.operation='SCALE';e.inputs['Scale'].default_value=2.;L(mu.outputs[0],e.inputs[0])
        if nm=='ladrillo':mu.inputs[1].default_value=(1,1,1)
        else:L(co,mu.inputs[1])
        L(e.outputs[0],bs.inputs['Base Color']);ru=tx('r')
        if rug is not None:
            mr=N('ShaderNodeMapRange');mr.inputs['To Min'].default_value=rug[0];mr.inputs['To Max'].default_value=rug[1];L(ru,mr.inputs[0]);ru=mr.outputs[0]
        L(ru,bs.inputs['Roughness']);nn=N('ShaderNodeNormalMap');nn.inputs['Strength'].default_value=relieve;L(tx('n'),nn.inputs['Color']);L(nn.outputs[0],bs.inputs['Normal'])
        bs.inputs['Metallic'].default_value=metal if metal is not None else (.9 if nm in('hierro','bronce','cobre') else 0);bs.inputs['Coat Weight'].default_value=capa;bs.inputs['Coat Roughness'].default_value=.12
    else:
        L(co,bs.inputs['Base Color'])
        if nm=='luz':bs.inputs['Emission Color'].default_value=(1,.6,.25,1);bs.inputs['Emission Strength'].default_value=3
        else:bs.inputs['Roughness'].default_value=.1
    _M[k]=m;return m
def trae(f,solo=None):
    """piezas de un .glb del juego con sus materiales"""
    a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'/tmp/ui3/glb/{f}.glb');R={}
    for o in [o for o in bpy.data.objects if o not in a]:
        if o.type!='MESH' or (solo and o.name.split('.')[0] not in solo):bpy.data.objects.remove(o);continue
        me=o.data;u=np.zeros(len(me.loops)*2,'f4');me.uv_layers[1].data.foreach_get('uv',u);ls=np.zeros(len(me.polygons),'i4');me.polygons.foreach_get('loop_start',ls);c=np.floor(u[::2][ls]+.001).astype('i4')
        me.materials.clear();us=sorted(set(c.tolist()));nm=list(CAPA)
        for x in us:me.materials.append(mat(nm[min(x,13)]))
        me.polygons.foreach_set('material_index',np.searchsorted(us,c).astype('i4'));me.update();R[o.name.split('.')[0]]=o
    return R
def luz(tipo,pos,a,en,tam,col=(1,1,1),tamy=None):
    l=bpy.data.lights.new('l',tipo);l.energy=en;l.color=col
    if tipo=='AREA':l.size=tam;l.shape='RECTANGLE' if tamy else 'SQUARE';l.size_y=tamy or tam
    elif tipo=='SUN':l.angle=tam
    o=bpy.data.objects.new('l',l);bpy.context.scene.collection.objects.link(o);o.location=pos;o.rotation_euler=(Vector(a)-Vector(pos)).to_track_quat('-Z','Y').to_euler();return o
def mundo(col,f):
    b=bpy.context.scene.world.node_tree;n=next((n for n in b.nodes if n.type=='BACKGROUND'),None)
    if not n:n=b.nodes.new('ShaderNodeBackground');o=b.nodes.new('ShaderNodeOutputWorld');b.links.new(n.outputs[0],o.inputs[0])
    n.inputs[0].default_value=(*col,1);n.inputs[1].default_value=f
def cam(pos,a,orto=None,lente=50,arriba='Y'):
    c=bpy.data.cameras.new('c');o=bpy.data.objects.new('c',c);bpy.context.scene.collection.objects.link(o);bpy.context.scene.camera=o;o.location=pos;o.rotation_euler=(Vector(a)-Vector(pos)).to_track_quat('-Z',arriba).to_euler();c.clip_end=500
    if orto:c.type='ORTHO';c.ortho_scale=orto
    else:c.lens=lente
    return o
def caja(obs):
    P=[o.matrix_world@Vector(b) for o in obs for b in o.bound_box];return Vector([min(p[i] for p in P) for i in range(3)]),Vector([max(p[i] for p in P) for i in range(3)])
def saca(f):bpy.context.scene.render.filepath=f;bpy.ops.render.render(write_still=True)
