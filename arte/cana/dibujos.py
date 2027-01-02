"""Los dibujos del cuaderno: cada pez, a tinta y aguada, sacado de su propio modelo. python3 dibujos.py -> ../../rec/dibujo_*.webp"""
import bpy,math,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as gf
bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath='../../rec/peces_cana.glb');S=bpy.context.scene;M={o.name:o for o in S.objects if o.type=='MESH'}
S.render.engine='CYCLES';S.cycles.samples=48;S.cycles.device='CPU';S.render.film_transparent=True;w=bpy.data.worlds.new('w');w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.8,.8,.8,1);S.world=w
l=bpy.data.lights.new('s','SUN');l.energy=2.4;o=bpy.data.objects.new('s',l);o.rotation_euler=(.75,.25,.3);S.collection.objects.link(o)
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=1.10;co=bpy.data.objects.new('c',c);S.collection.objects.link(co);S.camera=co;co.location=(0,-4,0);co.rotation_euler=(math.pi/2,0,0);W,H=1400,620;S.render.resolution_x=W;S.render.resolution_y=H;S.view_settings.view_transform='Standard'
sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1));r=np.random.default_rng(3);X,Y=np.meshgrid(np.arange(W),np.arange(H));ond=gf(r.normal(size=(H,W)),22);ond/=ond.std();gra=gf(r.normal(size=(H,W)),1.1);gra/=gra.std()
for n in('lisa','vieja','robalo'):
    for k,q in M.items():q.hide_render=k!=n;q.location=(0,0,0)
    f=f'/tmp/f/d_{n}.png';S.render.filepath=f;bpy.ops.render.render(write_still=True);I=np.asarray(Image.open(f).convert('RGBA')).astype(float)/255;a=I[...,3];C=I[...,:3]*a[...,None]+(1-a[...,None]);L=C@[.3,.59,.11]
    linea=np.clip((gf(L,3.2)-gf(L,1.0))*13,0,1);bor=np.clip(np.hypot(*np.gradient(gf(a,1.3)))*5.5,0,1);som=gf(1-L,2.)*(a>.02)
    tr=np.zeros(L.shape)
    for ang,per,u in((.62,8.5,.40),(-.55,9.5,.60)):
        t=(X*math.sin(ang)+Y*math.cos(ang))/per+ond*.16;q=np.abs(np.modf(t+100)[0]-.5)*2;g=sm(u,u+.34,som);tr=np.maximum(tr,sm(.30+.42*g,.10+.30*g,q)*sm(0,.10,g)*.85)
    tin=np.clip(np.maximum.reduce([linea*.95,bor,tr*a])*(.86+.14*gra),0,1);ag=np.clip(1.02-gf(a,1.5)*0,0,1)
    tinta=np.array([.20,.125,.075]);col=gf(C,(3.5,3.5,0));col=.45*col+.55*col.mean(-1,keepdims=True);agu=np.clip(a*(.62+.10*ond),0,.8)
    al=tin+(1-tin)*agu*.62;rgb=(tinta*tin[...,None]+np.clip(col*1.02,0,1)*((1-tin)*agu*.62)[...,None])/np.maximum(al,1e-4)[...,None]
    O=np.dstack([np.clip(rgb,0,1),np.clip(al,0,1)]);Image.fromarray((O*255).round().astype('u1'),'RGBA').resize((840,372),Image.LANCZOS).save(f'../../rec/dibujo_{n}.webp',quality=82)
    P=Image.new('RGB',(840,372),(241,227,196));d=Image.open(f'../../rec/dibujo_{n}.webp');P.paste(d,(0,0),d);P.save(f'/tmp/f/dd_{n}.png')
