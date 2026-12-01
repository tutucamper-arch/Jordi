const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();
fs.writeFileSync('/home/user/Jordi/prototipos/_t.html','<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+fs.readFileSync('/home/user/Jordi/prototipos/inicio.html','utf8')+'</body></html>');
const p=await (await b.newContext({viewport:{width:1366,height:900}})).newPage();
await p.goto('file:///home/user/Jordi/prototipos/_t.html');await p.waitForTimeout(500);
const out={};
for(const [k,h] of [['campers','campers'],['miami','camper-miami'],['ginevra','camper-ginevra'],['capri','camper-capri'],['tarifas','tarifas'],['ruta','creamos-tu-ruta'],['nosotros','nosotros'],['condiciones','condiciones-de-alquiler'],['blog','blog'],['contacto','contacto']]){
 await p.evaluate(h=>{location.hash=h},h);await p.waitForTimeout(350);
 out[k]=await p.evaluate(()=>{const v=[...document.querySelectorAll('.view')].find(e=>!e.hidden);
   const c=v.cloneNode(true);c.querySelectorAll('.note,.demo-tag').forEach(e=>e.remove());c.removeAttribute('hidden');
   const parts=[];[...c.children].forEach(ch=>{ if(ch.classList.contains('view-pad')||ch.classList.contains('tf')){ // contenedor con secciones
       const inner=ch; const kids=[...inner.children]; parts.push({wrap:inner.className,items:kids.map(x=>x.outerHTML)}); } else parts.push({html:ch.outerHTML}); });
   return {cls:v.className,parts}});
}
fs.writeFileSync('views.json',JSON.stringify(out));
const css=fs.readFileSync('/home/user/Jordi/prototipos/inicio.html','utf8').match(/<style>([\s\S]*?)<\/style>/)[1];fs.writeFileSync('proto.css',css);
console.log(Object.fromEntries(Object.entries(out).map(([k,v])=>[k,v.parts.map(x=>x.html?'H':('W'+x.items.length)).join(',')])));
await b.close();fs.unlinkSync('/home/user/Jordi/prototipos/_t.html')})();
