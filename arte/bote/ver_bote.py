import sys;from bote import *;import ver
P=Barco(1812);casco(P)
for z in F.REMAN:
    for sg in(1,-1):
        t=[F.ancho(z+F.TOLETE,F.regala(z+F.TOLETE)-.01)-.004,F.regala(z+F.TOLETE)+.096,z+F.TOLETE]
        with P.en((t[0]*sg,t[1],t[2]),rot(0,(0 if sg>0 else PI),0)@rot(0,0,-.27)):remo(P)
ver.monta(P)
ver.foto('/tmp/b1.png',(3.2,2.2,4.2),(0,0,.1),40);ver.foto('/tmp/b2.png',(-2.6,2.4,-4.2),(0,0,-.4),40);ver.foto('/tmp/b3.png',(.5,2.2,-1.2),(0,.0,.1),24);ver.foto('/tmp/b4.png',(6,.1,0),(0,.1,0),50)
