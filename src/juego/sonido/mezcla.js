// Kinhold 2 — la mezcla: cuánto suena cada cosa, desde cuándo se deja de oír y en qué paquete viaja. Aquí se sube o se baja un sonido.
// valravnx (1 ene 2027): «realista, trabajado, cómodo de jugar, no estridente y agradable». Nada del juego depende de oír.
// Todos los archivos salen del taller (arte/sonido) al mismo nivel; lo que se oye lo deciden estos decibelios.
// [dB, grupo, metros a los que ya no se oye, segundos mínimos entre uno y otro]. Grupos: a, ambiente; e, efectos; m, menús. Sin metros: suena igual en todas partes.
export const MEZCLA = {
  // ambiente, seguido
  mar_calma: [-22, 'a'], mar_brisa: [-20, 'a'], mar_temporal: [-17, 'a'], orilla: [-22, 'a'], muelle_agua: [-22, 'a'], viento_suave: [-29, 'a'], viento_fuerte: [-22, 'a'], lluvia: [-21, 'a'], campo_dia: [-29, 'a'], campo_noche: [-28, 'a'], palmeras: [-31, 'a'], bodega: [-22, 'a'], taberna: [-23, 'a', 26], plaza: [-31, 'a'], fuego: [-28, 'a', 9],
  trueno: [-17, 'a', 0, 25], gaviotas: [-29, 'a', 0, 9], gallinas: [-28, 'a', 26, 8], yunque: [-29, 'a', 42, 6],
  // pasos: se oyen miles; bajos y siempre distintos
  paso_madera_pie: [-27, 'e', 13], paso_madera: [-25, 'e', 16], paso_piedra_pie: [-30, 'e', 11], paso_piedra: [-27, 'e', 15], paso_tierra: [-28, 'e', 13], paso_arena: [-28, 'e', 12], paso_hierba: [-29, 'e', 12], escala: [-24, 'e', 14, .18], cae_pies: [-20, 'e', 18, .3], resbalon: [-18, 'e', 20, .8], chapuzon: [-15, 'e', 50, .4], nado: [-22, 'e', 24],
  // el barco
  estela: [-22, 'e', 30], proa_ola: [-20, 'e', 40, 2.2], crujido_casco: [-25, 'e', 26, 2.5], crujido_cabo: [-28, 'e', 20, 2], vela_flamea: [-23, 'e', 34], vela_hincha: [-20, 'e', 40, 3], vela_sube: [-22, 'e', 26, .5], vela_baja: [-21, 'e', 28, 2], timon: [-27, 'e', 12, 1.1], arrima: [-18, 'e', 40, 4], campana: [-24, 'e', 120, 12],
  // faenas
  tira_cabo: [-20, 'e', 18, .22], cabo_corre: [-22, 'e', 18], vuelta_cabo: [-22, 'e', 11, .1], cabo_firme: [-19, 'e', 14, .5], cabo_aire: [-25, 'e', 12, .25], cabo_agua: [-19, 'e', 26, .6], cabo_muelle: [-19, 'e', 22, .6], molinete: [-20, 'e', 24, .2], ancla_agua: [-15, 'e', 60, 3], bomba: [-20, 'e', 18, .25], chorro: [-18, 'e', 18, .8], braza: [-20, 'e', 20, .3], fregar: [-23, 'e', 10], escurre: [-23, 'e', 10, 1], remo: [-21, 'e', 26, .2], bote_agua: [-18, 'e', 30, 2],
  // carga
  coge_bulto: [-22, 'e', 14, .2], barril_pon: [-18, 'e', 24, .1], caja_pon: [-18, 'e', 24, .1], saco_pon: [-19, 'e', 20, .1], fardo_pon: [-20, 'e', 20, .1], barril_rueda: [-22, 'e', 20], carga_golpe: [-15, 'e', 40, .3], carreta: [-21, 'e', 30], buey: [-23, 'e', 28, 14], pezunas: [-24, 'e', 20], aparejo: [-23, 'e', 26],
  // pueblo y menús
  puerta_abre: [-23, 'e', 14, .4], puerta_cierra: [-22, 'e', 16, .4], monedas: [-21, 'm', 0, .15], paga: [-18, 'm', 0, .6], papel: [-23, 'm', 0, .1], mapa: [-21, 'm', 0, .4], pluma: [-25, 'm', 0, .4], tela: [-23, 'm', 0, .12], toque: [-30, 'm', 0, .05], aviso: [-23, 'm', 0, 1], jarra: [-23, 'e', 12, .2],
  // los dados del viejo duende
  dados_vaso: [-20, 'e', 12, .5], dados_caen: [-18, 'e', 12, .2], vaso_golpe: [-19, 'e', 12, .2], dado_rompe: [-17, 'e', 12, .08],
  // sable
  sable_saca: [-21, 'e', 16, .5], sable_aire: [-22, 'e', 16, .1], sable_para: [-18, 'e', 30, .06], sable_toca: [-18, 'e', 18, .1],
  // pesca
  red_agua: [-21, 'e', 20, .7], red_cobra: [-22, 'e', 18], potala: [-16, 'e', 30, .5], peces: [-26, 'e', 12], pez_cesto: [-19, 'e', 12, .15], hilo_red: [-22, 'e', 9, .06], navaja: [-22, 'e', 9, .15], sal: [-23, 'e', 9, .2], aguja_red: [-23, 'e', 9, .15], romana: [-22, 'e', 14, .6],
  // astillero
  azuela: [-17, 'e', 20, .12], lija: [-22, 'e', 12], raja: [-17, 'e', 16, .3], agua_caliente: [-20, 'e', 12], tabla_dobla: [-19, 'e', 16, .9], estopa: [-22, 'e', 9, .12], mazo: [-18, 'e', 24, .1], brea: [-23, 'e', 9], cubo_agua: [-18, 'e', 16, .6],
  // cañones
  canonazo: [-9, 'e', 400, .05], canonazo_lejos: [-15, 'e', 2500, .2], bala_casco: [-12, 'e', 120, .1], bala_agua: [-15, 'e', 150, .1], ataca: [-19, 'e', 16, .2], canon_rueda: [-18, 'e', 20, .4], bala_coge: [-19, 'e', 14, .3], mecha: [-22, 'e', 10, .3],
  // pulsos y cartas
  esfuerzo: [-24, 'e', 14, .9], mirones: [-25, 'e', 22, 3], carta_reparte: [-24, 'e', 10, .06], carta_baraja: [-23, 'e', 12, .8] };
// qué se baja junto: lo primero al entrar; lo demás, cuando hace falta la primera vez
export const PAQUETES = {
  base: ['mar_calma', 'mar_brisa', 'orilla', 'muelle_agua', 'viento_suave', 'campo_dia', 'gaviotas', 'paso_madera_pie', 'paso_madera', 'paso_piedra_pie', 'paso_piedra', 'paso_tierra', 'paso_arena', 'paso_hierba', 'cae_pies', 'chapuzon', 'puerta_abre', 'puerta_cierra', 'monedas', 'paga', 'papel', 'mapa', 'tela', 'toque', 'aviso', 'coge_bulto', 'barril_pon', 'caja_pon', 'saco_pon', 'fardo_pon'],
  tiempo: ['mar_temporal', 'viento_fuerte', 'lluvia', 'trueno'], noche: ['campo_noche', 'fuego'], pueblo: ['plaza', 'taberna', 'palmeras', 'gallinas', 'yunque', 'jarra', 'pluma', 'carreta', 'buey', 'pezunas', 'campana'],
  barco: ['bodega', 'estela', 'proa_ola', 'crujido_casco', 'crujido_cabo', 'vela_flamea', 'vela_hincha', 'vela_sube', 'vela_baja', 'timon', 'arrima', 'escala', 'resbalon', 'tira_cabo', 'cabo_corre', 'vuelta_cabo', 'cabo_firme', 'cabo_aire', 'cabo_agua', 'cabo_muelle', 'molinete', 'ancla_agua', 'bomba', 'chorro', 'braza', 'fregar', 'escurre', 'barril_rueda', 'carga_golpe', 'aparejo'],
  bote: ['remo', 'bote_agua', 'nado'], dados: ['dados_vaso', 'dados_caen', 'vaso_golpe', 'dado_rompe'], sable: ['sable_saca', 'sable_aire', 'sable_para', 'sable_toca'], pesca: ['red_agua', 'red_cobra', 'potala', 'peces', 'pez_cesto', 'hilo_red', 'navaja', 'sal', 'aguja_red', 'romana'],
  astillero: ['azuela', 'lija', 'raja', 'agua_caliente', 'tabla_dobla', 'estopa', 'mazo', 'brea', 'cubo_agua'], canones: ['canonazo', 'canonazo_lejos', 'bala_casco', 'bala_agua', 'ataca', 'canon_rueda', 'bala_coge', 'mecha'], pulso: ['esfuerzo', 'mirones'], cartas: ['carta_reparte', 'carta_baraja'] };
export const EN = Object.fromEntries(Object.entries(PAQUETES).flatMap(([p, l]) => l.map(n => [n, p])));
// los seguidos: se tocan en bucle; el resto, de golpe
export const SEGUIDOS = new Set(['mar_calma', 'mar_brisa', 'mar_temporal', 'orilla', 'muelle_agua', 'viento_suave', 'viento_fuerte', 'lluvia', 'campo_dia', 'campo_noche', 'palmeras', 'bodega', 'taberna', 'plaza', 'fuego', 'nado', 'estela', 'vela_flamea', 'cabo_corre', 'fregar', 'barril_rueda', 'carreta', 'pezunas', 'aparejo', 'red_cobra', 'peces', 'lija', 'agua_caliente', 'brea']);
