e("window.TEC=(c,s)=>dispatchEvent(new KeyboardEvent(s?'keydown':'keyup',{code:c}));0")
e("PON({x:1.3,z:-1.2});K.C.a=K.C.da=.2;av(20);K.acciones().find(a=>/Fregar/.test(a.t)).f();av(30)")
import io
from PIL import Image
fr=[];n=0;sal=[]
for tecla,k in (('KeyA',5),('KeyD',9),('KeyW',5),('KeyA',7),('KeyS',4)):
    e(f"TEC('{tecla}',1)")
    for i in range(k):
        e("av(3);K.cuadro(.0001,window.T)");sal.append(e("[K.pos.x,K.pos.z,K.pos.giro]"));fr.append(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=80,timeout=120000))).convert('RGB').resize((440,272)))
    e(f"TEC('{tecla}',0)")
o=Image.new('RGB',(440*5,272*6))
for i,m in enumerate(fr[:30]): o.paste(m,((i%5)*440,(i//5)*272))
o.save('/tmp/mov.jpg',quality=85)
print('giro por paso .15s', [round(abs((b[2]-a[2]+3.14159)%6.28318-3.14159),2) for a,b in zip(sal,sal[1:])])
