
e("window.DEJA=()=>[...document.querySelectorAll('button')].find(b=>/Dejarlo/.test(b.textContent)&&b.offsetParent)?.click();0")
e("PON({x:1.3,z:-1.2});K.C.a=K.C.da=.2;K.C.b=K.C.db=.5;K.C.d=5;av(20)");foto('0sucia')
e("K.acciones().find(a=>/Fregar/.test(a.t)).f();av(30)");foto('1rodillas')
# el dedo: se apoya en medio y va y viene
c=g.context.new_cdp_session(g) if hasattr(g,'context') else None
def toca(t,x=0,y=0): c.send('Input.dispatchTouchEvent',{'type':t,'touchPoints':[] if t=='touchEnd' else [{'x':x,'y':y,'id':1}]})
def dedo(n):
    import math
    toca('touchStart',W*.5,H*.5)
    for i in range(n): toca('touchMove',W*(.5+.30*math.sin(i*.5)),H*(.48+.17*math.sin(i*.07)));e("av(3)")
    toca('touchEnd');e("av(3)")
dedo(90);foto('2dedo')
for x,z,n in ((.9,-1.0,'bodega'),(.3,3.2,'rancho'),(-.5,-3.7,'camara')):
    e("DEJA();av(10);PON({x:%s,z:%s},'sollado');K.C.a=K.C.da=.2;K.C.b=K.C.db=.3;K.C.d=2.5;av(20)"%(x,z));e("K.acciones().find(a=>/Fregar/.test(a.t))?.f();av(25)");dedo(60);foto('3'+n)
