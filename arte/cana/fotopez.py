import bpy,math
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath='/tmp/red/rec/peces_cana.glb');S=bpy.context.scene
for i,o in enumerate([o for o in S.objects if o.type=='MESH']):
    o.rotation_mode='XYZ';o.rotation_euler=(math.pi/2,0,0) if abs(o.dimensions.z)<.3 and False else o.rotation_euler;o.location=(0,0,0);print(o.name,tuple(o.dimensions))
M=[o for o in S.objects if o.type=='MESH']
for i,o in enumerate(M):o.location=(0,0,-i*.42)
S.render.engine='CYCLES';S.cycles.samples=24;S.cycles.device='CPU';w=bpy.data.worlds.new('w');w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.55,.6,.65,1);S.world=w
l=bpy.data.lights.new('s','SUN');l.energy=3;o=bpy.data.objects.new('s',l);o.rotation_euler=(.9,.3,.4);S.collection.objects.link(o)
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=1.35;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;co.location=(0,-4,-.42);co.rotation_euler=(math.pi/2,0,0);S.render.resolution_x=1100;S.render.resolution_y=1050;S.render.filepath='/tmp/f/peces.png';S.view_settings.view_transform='Standard';bpy.ops.render.render(write_still=True)
