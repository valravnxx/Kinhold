import bpy,math,sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath='rocas_b.glb');S=bpy.context.scene
S.render.engine='BLENDER_WORKBENCH';d=S.display;d.shading.light='STUDIO';d.shading.color_type='VERTEX';d.shading.show_cavity=True;d.shading.cavity_type='BOTH';d.shading.show_shadows=True
q=lambda p:Vector((p[0],-p[2],p[1]))
for n,ojo,ob,le in(('1',(-1.3,3.4,5.0),(0,-.3,-2.5),28),('2',(7,3,-6),(0,0,-1),28),('3',(1,1.6,-4.5),(2.9,-1.,-1.5),35)):
    c=bpy.data.cameras.new('c');c.lens=le;o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=q(ojo);o.rotation_euler=(q(ob)-q(ojo)).to_track_quat('-Z','Y').to_euler();S.camera=o;S.render.resolution_x=1100;S.render.resolution_y=620;S.render.filepath=f'/tmp/f/r{n}.png';bpy.ops.render.render(write_still=True)
