import sys;sys.path.insert(0,'/tmp/ui3')
from piezas import *
def liso(n,c,me,ru):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=next(q for q in m.node_tree.nodes if q.type=='BSDF_PRINCIPLED');b.inputs['Base Color'].default_value=(*c,1);b.inputs['Metallic'].default_value=me;b.inputs['Roughness'].default_value=ru;return m
def aro(f,w,h,r,g,i,esc):
    """w,h,r y gruesos en píxeles de pantalla; esc = píxeles de imagen por píxel"""
    nueva(round(w*esc),round(h*esc),128,look='AgX - Punchy');la=liso('laton',(1.,.62,.20),1.,.24);ma=liso('marfil',(1.,.93,.78),0,.34)
    P=[];n=40
    for cx,cy,a in((w/2-r,-h/2+r,-90),(w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180)):P+=[(cx,cy,math.radians(a+90*k/n)) for k in range(n+1)]
    P=[p for k,p in enumerate(P) if k==0 or math.dist((p[0]+r*math.cos(p[2]),p[1]+r*math.sin(p[2])),(P[k-1][0]+r*math.cos(P[k-1][2]),P[k-1][1]+r*math.sin(P[k-1][2])))>1e-4]
    if r*2>=w and r*2>=h:P=P[:-1]
    def banda(d0,d1,alt,m,pla=1.):
        Q=[];k=18
        for j in range(k+1):
            t=math.pi*j/k;Q.append(((d0+d1)/2-math.cos(t)*(d1-d0)/2,alt*math.sin(t)**pla))
        V=[];F=[];K=len(Q);N_=len(P)
        for cx,cy,a in P:
            for d,z in Q:V.append((cx+(r-d)*math.cos(a),cy+(r-d)*math.sin(a),z))
        for u in range(N_):
            for j in range(K-1):a=u*K+j;b=((u+1)%N_)*K+j;F.append([a,b,b+1,a+1])
        o=malla('b',V,F,m)
        for p in o.data.polygons:p.use_smooth=True
    banda(.15,g,g*.55,la);banda(g-.15,g+i,i*.34,ma,.8);banda(g+i-.1,g+i+.55,.25,la)
    mundo((1,1,1),1.);t=bpy.context.scene.world.node_tree;bg=next(x for x in t.nodes if x.type=='BACKGROUND');tc=t.nodes.new('ShaderNodeTexCoord');sp=t.nodes.new('ShaderNodeSeparateXYZ');mr=t.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=-1;cr=t.nodes.new('ShaderNodeValToRGB');t.links.new(tc.outputs['Generated'],sp.inputs[0]);t.links.new(sp.outputs['Y'],mr.inputs[0]);t.links.new(mr.outputs[0],cr.inputs[0]);t.links.new(cr.outputs[0],bg.inputs[0])
    e=cr.color_ramp.elements;e[0].position=0;e[0].color=(.16,.13,.11,1);e[1].position=1;e[1].color=(1,.95,.85,1)
    for p,c in((.34,(.30,.27,.24)),(.46,(.16,.13,.10)),(.56,(.62,.55,.45)),(.72,(1.,.92,.78))):q=e.new(p);q.color=(*c,1)
    bg.inputs[1].default_value=1.25;luz('SUN',(-3,7,8),(0,0,0),2.2,.1,(1,.93,.8));cam((0,0,60),(0,0,0),orto=max(w,h));saca(f'/tmp/ui3/aro/{f}.png')
aro('aro',60,60,24,3.1,2.9,4)
aro('disco',104,104,52,4.2,3.8,3)
aro('marco',72,72,14,3.1,2.9,4)
