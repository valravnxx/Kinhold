// node pruebas/cruces.mjs: lo más cerca que pasan entre sí los barcos de la compañía en cuatro horas. Ninguno debería bajar de 6 m
const lim = 6; let malos = 0;
import { gunzipSync } from 'zlib'; import { readFileSync } from 'fs'; const R = new URL('../src/logica/', import.meta.url).pathname; const { lectorCosta } = await import(R+'costa.js'), { Mundo, TIC } = await import(R+'mundo.js');
const M = new Mundo({ costaEn: lectorCosta(gunzipSync(readFileSync(R+'costa.bin.gz'))), hora: 300 }); let h = 300; const F = {};
const pts=n=>{const l=[];for(let k=-3;k<=3;k++)l.push([n.b.x+Math.sin(n.b.rumbo)*k/3*(n.F.LARGO-2),n.b.z+Math.cos(n.b.rumbo)*k/3*(n.F.LARGO-2)]);return l};
while (h < 300+14400) { h += TIC; M.tic(h); if(M.n%10)continue; for(let i=0;i<M.flota.length;i++)for(let j=0;j<i;j++){const a=M.flota[i],b=M.flota[j];if(Math.hypot(a.b.x-b.b.x,a.b.z-b.b.z)>60)continue;let m=99;for(const p of pts(a))for(const q of pts(b))m=Math.min(m,Math.hypot(p[0]-q[0],p[1]-q[1]));m-=a.F.medio+b.F.medio;const k=[a.id,b.id].join()+' '+[a.fase,b.fase].join('/');if(!(F[k]?.m<m))F[k]={m:+m.toFixed(1),h:Math.round(h),p:a.puerto+'/'+b.puerto}}}
console.table(Object.fromEntries(Object.entries(F).filter(e=>e[1].m<12).sort((a,b)=>a[1].m-b[1].m)));
for (const [k, v] of Object.entries(F)) if (v.m < lim) { console.log('MAL: demasiado cerca', k, v); malos++; } process.exit(malos ? 1 : 0);
