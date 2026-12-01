import json,random
random.seed(5)
def uid(): return ''.join(random.choice('0123456789abcdef') for _ in range(7))
def tpl(title,typ,html):
    c={'id':uid(),'elType':'container','settings':{'content_width':'full','padding':{'unit':'px','top':'0','right':'0','bottom':'0','left':'0','isLinked':False}},
       'elements':[{'id':uid(),'elType':'widget','widgetType':'html','settings':{'html':html},'elements':[]}],'isInner':False}
    return {'version':'0.4','title':title,'type':typ,'content':[c],'page_settings':[]}
LOGO='https://tutucamper.com/wp-content/uploads/2024/11/LOGO-TUTU-CAMPER-S-FONS-1.png'
MENU=[('Campers','/alquiler-de-campers/'),('Tarifas','/tarifas/'),('Creamos tu ruta','/creamos-tu-ruta/'),('Nosotros','/sobre-nosotros/'),('Condiciones','/condiciones-de-alquiler/'),('Blog','/blog/'),('Contacto','/contacto/')]
css='''<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..900&family=Figtree:wght@400;500;600;700;800&display=swap">
<style>
.tch{position:sticky;top:0;z-index:999;background:#fff;border-bottom:1px solid #E5E2DA;font-family:"Figtree",system-ui,sans-serif}
.admin-bar .tch{top:32px}
.tch-promo{background:#111;color:#fff;text-align:center;font-size:14px;font-weight:600;padding:8px 16px}
.tch-promo b{color:#F9AE00}
.tch-in{max-width:1240px;margin:0 auto;padding:0 20px;height:80px;display:flex;align-items:center;justify-content:space-between;gap:20px}
.tch-logo img{height:62px;width:auto;display:block}
.tch-nav{display:flex;gap:26px;list-style:none;margin:0;padding:0}
.tch-nav a{color:#1B1B1B!important;text-decoration:none!important;font-weight:700;font-size:15.5px;padding:6px 0;border-bottom:2px solid transparent}
.tch-nav a:hover,.tch-nav a.on{border-color:#F9AE00}
.tch-right{display:flex;align-items:center;gap:16px}
.tch-phone{color:#1B1B1B!important;text-decoration:none!important;font-weight:800;font-size:15px;line-height:1.2}
.tch-phone small{display:block;font-weight:600;font-size:12px;color:#4D4A44}
.tch-btn{background:#F9AE00;color:#111!important;text-decoration:none!important;font-weight:800;font-size:15px;padding:13px 20px;border-radius:7px;white-space:nowrap}
.tch-burger{display:none;width:46px;height:46px;border:1px solid #E5E2DA;border-radius:8px;background:#fff;font-size:22px;cursor:pointer;color:#111;padding:0;text-transform:none}
.tch-panel{display:none;position:fixed;inset:0;z-index:100000;background:rgba(0,0,0,.45)}
.tch-panel.open{display:flex;justify-content:flex-end}
.tch-panel nav{background:#fff;width:min(340px,86vw);height:100%;padding:24px;display:grid;align-content:start;gap:4px;overflow:auto}
.tch-panel nav a{font:700 18px "Archivo",sans-serif;letter-spacing:-.005em;color:#1B1B1B!important;text-decoration:none!important;padding:14px 0 14px 14px;border-bottom:1px solid #EEEBE4;border-left:3px solid transparent}
.tch-panel nav a.on{border-left-color:#F9AE00;color:#000!important}
.tch-panel nav a.tch-wa{margin-top:10px;text-align:center;border:0;border-radius:8px;background:#25D366;color:#0B2E17!important;font:800 16px "Figtree",sans-serif;padding:13px}
body:has(.tch-panel.open){overflow:hidden}body:has(.tch-panel.open) .tc-mbar,body:has(.tch-panel.open) .tcp-mbar{display:none!important}
.tch-panel nav a.tch-btn{margin-top:18px;text-align:center;border:0;font:800 17px "Figtree",sans-serif;padding:14px}
.tch-close{justify-self:end;background:none;border:0;font-size:26px;cursor:pointer;color:#111}
@media(max-width:1100px){.tch-nav{display:none}.tch-burger{display:grid;place-items:center}}
@media(max-width:640px){.tch-phone{display:none}.tch-in{height:68px}.tch-logo img{height:50px}.tch-btn{padding:11px 14px;font-size:14px}.tch-promo{font-size:12.5px}}
</style>'''
links=''.join('<li><a href="%s">%s</a></li>'%(u,t) for t,u in MENU)
plinks='<a href="/">Inicio</a>'+''.join('<a href="%s">%s</a>'%(u,t) for t,u in MENU)
header=css+'''<header class="tch">
<div class="tch-promo">✈️ <b>Recogida gratis en el aeropuerto</b> · Alquila 6 días y el 7.º es gratis</div>
<div class="tch-in">
<a class="tch-logo" href="/" aria-label="TutuCamper, inicio"><img src="'''+LOGO+'''" alt="TutuCamper · Alquiler de campers en Málaga" width="391" height="400"></a>
<ul class="tch-nav">'''+links+'''</ul>
<div class="tch-right"><a class="tch-phone" href="https://wa.me/34668536313" target="_blank" rel="noopener"><small>WhatsApp</small>+34 668 536 313</a><a class="tch-btn" href="/#reservar">Reservar</a><button class="tch-burger" type="button" aria-label="Abrir menú">☰</button></div>
</div>
<div class="tch-panel"><nav aria-label="Menú"><button class="tch-close" type="button" aria-label="Cerrar menú">✕</button>'''+plinks+'''<a class="tch-btn" href="/#reservar">Reservar</a><a class="tch-wa" href="https://wa.me/34668536313" target="_blank" rel="noopener">WhatsApp · 668 536 313</a></nav></div>
</header>
<script>(function(){var p=document.querySelector('.tch-panel');document.addEventListener('click',function(e){if(e.target.closest('.tch-burger'))p.classList.add('open');else if(e.target.closest('.tch-close')||e.target===p||e.target.closest('.tch-panel a'))p.classList.remove('open')});
var path=location.pathname;document.querySelectorAll('.tch-nav a,.tch-panel nav a:not(.tch-btn):not(.tch-wa)').forEach(function(a){var h=a.getAttribute('href');if(h==='/'?path==='/':path.indexOf(h)===0)a.classList.add('on')})})();</script>'''
footer='''<style>
.tcf{background:#111;color:#A9A9A3;font-family:"Figtree",system-ui,sans-serif;font-size:15px;padding:64px 20px 110px}
.tcf-in{max-width:1240px;margin:0 auto;display:grid;grid-template-columns:1.5fr 1fr 1fr 1.2fr;gap:36px}
.tcf a{color:#A9A9A3!important;text-decoration:none!important}.tcf a:hover{color:#fff!important}
.tcf-logo{display:inline-block;background:#fff;border-radius:10px;padding:8px}.tcf-logo img{height:70px;width:auto;display:block}
.tcf p.h{color:#fff;margin:0 0 12px;font:800 13px "Archivo",sans-serif;letter-spacing:.12em;text-transform:uppercase}
.tcf ul{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.tcf-legal{max-width:1240px;margin:40px auto 0;padding-top:20px;border-top:1px solid #2A2A2A;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;font-size:13px}
@media(max-width:860px){.tcf-in{grid-template-columns:1fr 1fr}}
@media(max-width:480px){.tcf-in{grid-template-columns:1fr}}
@media(min-width:768px){.tcf{padding-bottom:48px}}
@media(max-width:767px){.tcf ul{gap:0}.tcf ul a,.tcf-legal a{display:inline-block;padding:11px 0;min-height:44px;box-sizing:border-box}.tcf-legal{font-size:14px}}
</style>
<footer class="tcf"><div class="tcf-in">
<div><a class="tcf-logo" href="/"><img src="'''+LOGO+'''" alt="TutuCamper" width="391" height="400" loading="lazy"></a><p style="margin:14px 0 0">Alquiler de furgonetas camper en Málaga y la Costa del Sol. Recogida gratis en el aeropuerto. Jordi y Clara, hermanos y viajeros.</p></div>
<div><p class="h">Campers</p><ul><li><a href="/camper-miami/">Camper Miami · 2 plazas</a></li><li><a href="/alquiler-camper-ginevra/">Camper Ginevra · 4 plazas</a></li><li><a href="/alquiler-camper-capri/">Camper Capri · 2 plazas</a></li><li><a href="/tarifas/">Tarifas 2027</a></li></ul></div>
<div><p class="h">Viajar</p><ul><li><a href="/creamos-tu-ruta/">Creamos tu ruta</a></li><li><a href="/condiciones-de-alquiler/">Condiciones y preguntas</a></li><li><a href="/blog/">Blog de rutas</a></li><li><a href="/sobre-nosotros/">Sobre nosotros</a></li></ul></div>
<div><p class="h">Contacto</p><ul><li><a href="https://wa.me/34668536313" target="_blank" rel="noopener">WhatsApp +34 668 536 313</a></li><li>C. del Jalón, 8 · 29004 Málaga</li><li>✈️ Recogida gratis en el aeropuerto</li><li><a href="https://www.instagram.com/tutucamper/" target="_blank" rel="noopener">Instagram</a></li><li><a href="/contacto/">Escríbenos</a></li></ul></div>
</div>
<div class="tcf-legal"><span>© 2026 TutuCamper · Alquiler de campers en Málaga</span><span><a href="/aviso-legal/">Aviso legal</a> · <a href="/politica-de-privacidad/">Privacidad</a> · <a href="/politica-de-cookies/">Cookies</a></span></div>
</footer>'''
json.dump(tpl('TutuCamper · Cabecera','header',header),open('paginas/cabecera.json','w',encoding='utf8'),ensure_ascii=False)
json.dump(tpl('TutuCamper · Pie','footer',footer),open('paginas/pie.json','w',encoding='utf8'),ensure_ascii=False)
open('/tmp/claude-0/-home-user-Jordi/d2c37263-10c5-5871-a489-c003e5056758/scratchpad/hf.html','w',encoding='utf8').write(header+'<div style="height:1200px;background:#F6F4EF;padding:40px;font:20px system-ui">contenido</div>'+footer)
print('ok')
