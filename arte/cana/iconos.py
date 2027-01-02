"""Los dibujos de la caña y del catalejo para la tienda y el menú de equipo, sacados de los mismos modelos. python3 iconos.py -> ../../rec/icono_cana.webp e icono_catalejo.webp"""
import sys;sys.path[:0]=['../balandra','../cuter2','../pesca']
import bpy,ver;from equipo import *;from PIL import Image
P=Barco(1711)
for f in(catalejo,cana_atada):
    with P.grupo(f.__name__):f(P)
ver.monta(P)
for n,ojo,ob,le,gira in(('catalejo',(1.35,.62,.14),(0,.0,.408),44,0),('cana_atada',(.62,.25,1.15),(0,.10,0),38,1)):
    for o in bpy.context.scene.objects:
        if o.type=='MESH':o.hide_render=o.name.split('.')[0]!=n
    f=f'/tmp/f/ic_{n}.png';ver.foto(f,ojo,ob,le,1200,1200);im=Image.open(f).convert('RGBA')
    im=im.rotate(-68 if gira else 24,expand=True,resample=Image.BICUBIC);a=im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox();im=im.crop(a);print(n,im.size)
    H=300;W=520;k=min(W/im.width,H/im.height) if not gira else W/im.width*1.0;im=im.resize((int(im.width*k),int(im.height*k)),Image.LANCZOS)
    L=Image.new('RGBA',(W,H),(0,0,0,0));L.alpha_composite(im.crop((0,max(0,(im.height-H)//2),W,max(0,(im.height-H)//2)+min(H,im.height))),((W-min(W,im.width))//2,max(0,(H-im.height)//2)));L.save(f'../../rec/icono_{"cana" if gira else n}.webp',quality=86)
