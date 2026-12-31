"""python3 ver.py salida.png modulo vista... : dibujo rápido de lo hecho, para revisar la forma (la revisión buena es dentro del juego)"""
import bpy,sys,math,importlib,numpy as np
from mathutils import Vector
from base import Barco,A,K
def monta(P,sin=()):
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='BLENDER_WORKBENCH';d=S.display;d.shading.light='STUDIO';d.shading.color_type='VERTEX';d.shading.show_cavity=True;d.shading.cavity_type='BOTH';d.shading.show_shadows=True;d.shading.show_backface_culling=True;S.display.shadow_focus=.4;S.view_settings.view_transform='Standard'
    gr={}
    for p in P.p:
        if p[0] in sin:continue
        gr.setdefault(p[0],[]).append(p)
    for g,l in gr.items():
        b=0;V=[];F=[];C=[]
        for _,mt,v,f,u,k,se in l:V.append(v);F.append(f+b);b+=len(v);C.append(np.repeat(np.r_[np.clip(k*1.6,0,1),1][None],len(v),0))
        V=np.concatenate(V);F=np.concatenate(F);C=np.concatenate(C);me=bpy.data.meshes.new(g);W=np.c_[V[:,0],-V[:,2],V[:,1]];me.vertices.add(len(W));me.vertices.foreach_set('co',W.astype('f4').ravel());me.loops.add(len(F)*3);me.loops.foreach_set('vertex_index',F.astype('i4').ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(len(F))*3);me.update(calc_edges=True);c=me.color_attributes.new('Color','FLOAT_COLOR','POINT');c.data.foreach_set('color',C.astype('f4').ravel());o=bpy.data.objects.new(g,me);S.collection.objects.link(o)
def foto(f,ojo,obj,lente=35,W=1100,H=720,orto=None):
    S=bpy.context.scene;c=bpy.data.cameras.new('c');c.lens=lente;c.clip_start=.02;o=bpy.data.objects.new('c',c);S.collection.objects.link(o);q=lambda p:Vector((p[0],-p[2],p[1]));o.location=q(ojo);o.rotation_euler=(q(obj)-q(ojo)).to_track_quat('-Z','Y').to_euler();S.camera=o
    if orto:c.type='ORTHO';c.ortho_scale=orto
    S.render.resolution_x=W;S.render.resolution_y=H;S.render.filepath=f;bpy.ops.render.render(write_still=True)
