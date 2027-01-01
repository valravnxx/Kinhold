e("window.DEJA=()=>[...document.querySelectorAll('button')].find(b=>/Dejarlo/.test(b.textContent)&&b.offsetParent)?.click();0")
e("PON({x:1.3,z:-1.2});K.C.a=K.C.da=.2;K.C.b=K.C.db=.5;K.C.d=5;av(20)");foto('0sucia')
e("K.acciones().find(a=>/Fregar/.test(a.t)).f();av(25)")
# un robot que va a lo sucio más cercano, llevando el trapo con las teclas
e("""(()=>{window.TEC=(c,s)=>dispatchEvent(new KeyboardEvent(s?'keydown':'keyup',{code:c}));window.ROB=(tope,capa,G=1600)=>{const S=K.friega().s[K.pos.nivel],T=()=>K.faena?.trapo||K.pos;let g=0;while(g<G&&K.faena?.tipo==='friega'){const q=S.zonaEn(T().x,T().z);if(!q||q.capa>capa||S.parte(q,capa)>=tope)break;let m=null,md=1e9;const k=S.z_.indexOf(q);for(let c=0;c<S.zona.length;c++)if(S.zona[c]===k&&(capa===1?S.mugre[c]>0:S.agua[c]>0)&&!(MAL.get(c)>2)){const d=Math.hypot(S.x(c%S.nx)-T().x,S.z(Math.floor(c/S.nx))-T().z);if(d<md){md=d;m=c}}if(m===null)break;const X=S.x(m%S.nx),Z=S.z(Math.floor(m/S.nx));let n=0;for(;n<60;n++){const dx=X-T().x,dz=Z-T().z,s=Math.sin(K.C.a),c=Math.cos(K.C.a),f=dx*s+dz*c,r=-dx*c+dz*s;const P=(a,b)=>TEC(a,b);P('KeyW',f>.04);P('KeyS',f<-.04);P('KeyD',r>.04);P('KeyA',r<-.04);const x0=T().x,z0=T().z;av(1);g++;if((capa===1?S.mugre[m]:S.agua[m])<=0)break;if(Math.hypot(T().x-x0,T().z-z0)<.004&&n>6)break}if((capa===1?S.mugre[m]:S.agua[m])>0)MAL.set(m,(MAL.get(m)||0)+1)}for(const k of 'WASD')TEC('Key'+k,0);av(4);return g};window.MAL=new Map()})()""")
print(e("ROB(.5,1)"));foto('1media')
print(e("ROB(.93,1)"));foto('2casi')
print(e("ROB(1,1)"));foto('3mojada')
e("MAL.clear()");print(e("ROB(.5,2)"));foto('4secando')
e("MAL.clear()");print(e("ROB(1,2)"));foto('5limpia')
e("DEJA();av(20);K.C.a=K.C.da=.2;K.C.b=K.C.db=.6;K.C.d=7;av(20)");foto('6fin')
for z,x,n in ((-1.0,.9,'bodega'),(3.2,.3,'rancho'),(-4.2,0,'camara')):
    e("MAL.clear();PON({x:%s,z:%s},'sollado');K.C.a=K.C.da=.2;K.C.b=K.C.db=.3;K.C.d=2.5;av(20)"%(x,z));foto('7'+n)
    e("K.acciones().find(a=>/Fregar/.test(a.t))?.f();av(25)");print(e("ROB(.55,1)"));foto('8'+n);print(e("ROB(1,1)"));e("MAL.clear()");print(e("ROB(.5,2)"));foto('9'+n);e("DEJA();av(10)")
