// Prueba cómo responde Chac sin usar el navegador.
// Uso: node herramientas/probar_chac.js
// Lee docs/index.html (conocimiento base), docs/chac.json (conocimiento que mejora el agente)
// y herramientas/preguntas.txt (una pregunta por línea). Muestra qué entrada responde cada pregunta.
const fs=require('fs');
const html=fs.readFileSync('docs/index.html','utf8');
const i=html.indexOf('const KB=[');
if(i<0){console.error('No encontré const KB en index.html');process.exit(1)}
let depth=0,j=i+'const KB='.length,start=j;
for(;j<html.length;j++){const c=html[j];if(c==='[')depth++;else if(c===']'){depth--;if(depth===0){j++;break}}}
const KB=eval(html.slice(start,j));
let CK=[];try{CK=JSON.parse(fs.readFileSync('docs/chac.json','utf8'))}catch(e){console.error('chac.json inválido:',e.message);process.exit(1)}
const bad=[];CK.forEach((e,n)=>{if(!e||typeof e.r!=='string'||typeof e.a!=='string')bad.push('entrada '+n+' sin r o a');else{try{new RegExp(e.r)}catch(x){bad.push('entrada '+n+' regex inválida: '+e.r)}}if(e&&e.a&&e.a.length>900)bad.push('entrada '+n+' demasiado larga')});
if(bad.length){console.log('ERRORES en chac.json:\n- '+bad.join('\n- '));process.exitCode=1}
const norm=t=>String(t||'').toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g,'');
const all=[...CK.map((e,n)=>({...e,_o:'chac.json #'+n})),...KB.map((e,n)=>({...e,_o:'base #'+n}))];
const preguntas=fs.readFileSync('herramientas/preguntas.txt','utf8').split('\n').map(x=>x.trim()).filter(x=>x&&!x.startsWith('#'));
let sin=0;
for(const q of preguntas){const nq=norm(q);const h=all.find(e=>{try{return new RegExp(e.r).test(nq)}catch(_){return false}});
 if(h)console.log('OK   | '+q+'  →  '+h._o+' | '+String(h.a||(h.live?'[clima en vivo]':h.fx?'[cambio en vivo]':'')).slice(0,60).replace(/\n/g,' '));
 else{sin++;console.log('SIN RESPUESTA | '+q)}}
console.log('\nTotal: '+preguntas.length+' preguntas, '+sin+' sin respuesta propia. Entradas: '+CK.length+' en chac.json + '+KB.length+' base.');
