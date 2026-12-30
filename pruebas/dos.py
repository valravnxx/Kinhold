# junta las parejas de fotos: python3 pruebas/dos.py salida 01 02 ...
import sys,glob;from PIL import Image
f=sys.argv[2:];W=[]
for k in f:
    p=Image.open(glob.glob(f'capt/p_{k}_*')[0]);m=glob.glob(f'capt/m_{k}_*');o=Image.new('RGB',(1280+333,720));o.paste(p.resize((1280,720)),(0,0));m and o.paste(Image.open(m[0]).resize((333,720)),(1280,0));W.append(o)
c=2 if len(W)>1 else 1;O=Image.new('RGB',(1613*c,720*-(-len(W)//c)));[O.paste(o,(i%c*1613,i//c*720)) for i,o in enumerate(W)];O.save(sys.argv[1],quality=86)
