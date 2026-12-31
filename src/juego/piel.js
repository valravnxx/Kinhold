// Tonos de piel. Un solo dato por personaje (0..10; 0 = la piel original); vale para él y para ella, y para los vecinos del pueblo.
// La piel se recolorea por proporción: cada punto conserva lo que se aparta del color medio (poros, venas, sombras) y se aplica al tono nuevo.
// Labios, palmas y plantas tienen su propio color, porque llevan menos melanina. La ropa interior pintada no se toca.
// [nombre, piel, labios, palmas]
export const PIELES = [
  ['De serie', null, null, null], ['Muy clara', '#e8c0a9', '#c98274', '#ebbda8'], ['Clara', '#e2b592', '#c17c6c', '#eabda2'], ['Trigueña', '#d29f72', '#b5715c', '#dcab89'],
  ['Aceituna', '#b98e62', '#a06853', '#cfa380'], ['Morena', '#a06e48', '#8d5444', '#c69573'], ['Cobriza', '#935a3e', '#83483c', '#be8a6a'], ['Castaña', '#7a4b34', '#74433a', '#b37f61'],
  ['Marrón oscura', '#643e2d', '#693f38', '#a8755a'], ['Muy oscura', '#503328', '#5c3932', '#9b6b54'], ['Ébano', '#402a22', '#50322d', '#8f624e']];
export const MUESTRA = i => PIELES[i][1] || '#dfa16a';
const lin = h => [1, 3, 5].map(k => Math.pow(parseInt(h.slice(k, k + 2), 16) / 255, 2.2));
export function tonos(T, ref) {
  const v = () => ({ value: new T.Vector3(1, 1, 1) }), U = { pOn: { value: 0 }, pLu: { value: 0 }, pTo: v(), pLa: v(), pPa: v() };
  // noche: los tonos oscuros se aclaran un poco, como cuando el ojo se acostumbra, para que se lean los rasgos
  return { U, noche(n) { U.pLu.value = n ? .75 : 0; }, pon(i) { const p = PIELES[i] || PIELES[0]; U.pOn.value = p[1] ? 1 : 0; if (p[1]) { U.pTo.value.set(...lin(p[1])); U.pLa.value.set(...lin(p[2])); U.pPa.value.set(...lin(p[3])); } },
    // mapa: textura R piel, G palmas y plantas, B labios; sin mapa (párpados), todo es piel
    mete(h, sexo, mapa) { const r = ref[sexo]; Object.assign(h.uniforms, U, { pBp: { value: new T.Vector3(...r.piel) }, pBl: { value: new T.Vector3(...r.labios) } }); if (mapa) h.uniforms.pMa = { value: mapa };
      h.fragmentShader = h.fragmentShader.replace('#include <common>', '#include <common>\nuniform float pOn,pLu;uniform vec3 pTo,pLa,pPa,pBp,pBl;' + (mapa ? 'uniform sampler2D pMa;' : '')).replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nif(pOn>.5)roughnessFactor*=mix(.90,1.,smoothstep(.02,.22,pTo.g));'); }, // la piel oscura refleja lo mismo, pero se le nota más
    glsl: mapa => `\nif(pOn>.5){vec3 m=${mapa ? 'texture2D(pMa,vMapUv).rgb' : 'vec3(1.,0.,0.)'};vec3 d=max(diffuseColor.rgb,vec3(0.))/mix(pBp,pBl,m.b);float l=dot(d,vec3(.35,.5,.15));d=pow(max(mix(vec3(l),d,.55),vec3(0.)),vec3(.88));diffuseColor.rgb=mix(diffuseColor.rgb,mix(mix(pTo,pPa,m.g),pLa,m.b)*d*(1.+pLu*vec3(.55,1.15,1.)*(1.-smoothstep(.02,.20,pTo.g))),m.r);}` };
}
