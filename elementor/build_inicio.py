import os
# Genera la plantilla de Elementor de la página de Inicio de TutuCamper.
import json, random, string, sys
random.seed(7)
U='https://tutucamper.com/wp-content/uploads/'
IMG={'hero':U+'2024/03/05032024-_DSC4847.jpg','miami':U+'2025/03/Camper-Miami-2-plazas.png','ginevra':U+'2026/09/8.png','capri':U+'2026/09/1-1.png',
     'costa':U+'2025/04/63-Sant-Pere-Pescador-roses-bay-scaled.jpg','intcapri':U+'2025/04/2-2.png','playa':U+'2025/04/3.png','alpes':U+'2025/06/Lago-Oeschinen-1.jpg'}
L={'campers':'/alquiler-de-campers/','miami':'/camper-miami/','capri':'/alquiler-camper-capri/','ginevra':'/alquiler-camper-ginevra/','tarifas':'/tarifas/',
   'ruta':'/creamos-tu-ruta/','cond':'/condiciones-de-alquiler/','contacto':'/contacto/','wa':'https://wa.me/34668536313'}
def uid(): return ''.join(random.choice('0123456789abcdef') for _ in range(7))
def W(t,s,cls=''):
    if cls: s['_css_classes']=cls
    return {'id':uid(),'elType':'widget','widgetType':t,'settings':s,'elements':[]}
def C(els,cls='',d='column',boxed=False,bg=None,inner=True,extra=None):
    s={'flex_direction':d,'content_width':'boxed' if boxed else 'full','css_classes':cls,
       'padding':{'unit':'px','top':'0','right':'0','bottom':'0','left':'0','isLinked':False},'flex_gap':{'unit':'px','size':0,'column':'0','row':'0'}}
    if boxed: s['boxed_width']={'unit':'px','size':1240}
    if bg: s.update({'background_background':'classic','background_image':{'url':bg,'id':''},'background_size':'cover','background_position':'center center'})
    if extra: s.update(extra)
    return {'id':uid(),'elType':'container','settings':s,'elements':els,'isInner':inner}
def H(t,tag='h2',cls=''): return W('heading',{'title':t,'header_size':tag},cls)
def T(html,cls=''): return W('text-editor',{'editor':html},cls)
def B(t,url,cls='tc-btn-amber'): return W('button',{'text':t,'link':{'url':url,'is_external':'','nofollow':''}},cls)
def I(key,alt,cls=''): return W('image',{'image':{'url':IMG[key],'id':'','alt':alt},'image_size':'full'},cls)
def HT(html,cls=''): return W('html',{'html':html},cls)
def K(t,cls='tc-kicker'): return T('<p>'+t+'</p>',cls)

ICO=open(sys.argv[1],encoding='utf8').read()   # símbolos SVG
CSS=open(sys.argv[2],encoding='utf8').read()
G='<svg class="tc-g" viewBox="0 0 48 48" aria-hidden="true"><use href="#g-logo"/></svg>'
def tiles(items):
    out='<ul class="tc-tiles">'
    for t,i,hot in items: out+='<li class="%s"><svg class="tc-ico" aria-hidden="true"><use href="#%s"/></svg>%s</li>'%('hot' if hot else '',i,t)
    return HT(out+'</ul>')

S=[]
# 0 · Estilos e iconos (no borrar)
S.append(C([HT('<!-- ESTILOS TUTUCAMPER: no borrar este bloque -->\n<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..900&family=Figtree:wght@400;500;600;700;800&display=swap">\n<style>'+CSS+'</style>\n<svg width="0" height="0" style="position:absolute" aria-hidden="true">'+ICO+'</svg>')],'tc-styles',inner=False))
# 1 · Portada
S.append(C([C([
  K('Furgonetas camper · Costa del Sol','tc-kicker tc-kicker-light'),
  H('Alquiler de campers en <span class="tc-amber">Málaga</span>','h1','tc-h1'),
  T('<p>Alquila una furgoneta camper en Málaga y recorre la Costa del Sol y Andalucía a tu ritmo. Cocina, ducha y WC a bordo, <strong>recogida gratis en el aeropuerto de Málaga a cualquier hora</strong> y una ruta hecha a tu medida, gratis.</p>','tc-lead-light'),
  HT('<div class="tc-proof"><a class="tc-gbadge" href="https://www.google.com/search?q=TUTU+CAMPER+%7C+Alquiler+de+campers" target="_blank" rel="noopener">'+G+'<span><span class="tc-stars">★★★★★</span><br>Excelente · 30 reseñas en Google</span></a><div class="tc-from"><span>desde</span><b>80 €</b><span>/día</span></div></div>'),
  C([B('Ver disponibilidad →','#reservar'),B('Ver las campers',L['campers'],'tc-btn-ghost-light')],'tc-row',d='row')
 ],'tc-hero-copy')],'tc-hero',boxed=True,bg=IMG['hero'],inner=False))
# 2 · Buscador
S.append(C([C([
  H('Busca tu camper de alquiler <span>Recogida en Málaga o gratis en el aeropuerto · Ves las campers libres al momento</span>','h2','tc-booker-title'),
  W('shortcode',{'shortcode':'[wpbs-search calendars="all" language="auto" title="no" redirect="https://tutucamper.com/alquiler-de-campers/"]'}),
  W('html',{'html':open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'booker-ph.js.html'),encoding='utf8').read()}),
 ],'tc-booker'),
 tiles([]) if False else HT('<div class="tc-usps"><div class="tc-usp-hot"><svg class="tc-ico"><use href="#a-plane"/></svg><span>Recogida en el aeropuerto<small>Gratis y a cualquier hora</small></span></div><div><svg class="tc-ico"><use href="#i-route"/></svg><span>Ruta personalizada<small>Gratis con tu reserva</small></span></div><div><svg class="tc-ico"><use href="#i-shield"/></svg><span>Seguro a todo riesgo<small>Viaja tranquilo</small></span></div><div><svg class="tc-ico"><use href="#i-cal"/></svg><span>Cancelación gratis<small>Hasta 60 días antes</small></span></div><div><svg class="tc-ico"><use href="#i-phone"/></svg><span>Asistencia 24 h<small>Durante todo el viaje</small></span></div><div><svg class="tc-ico"><use href="#i-paw"/></svg><span>Pet friendly<small>Tu perro viaja gratis</small></span></div><div><svg class="tc-ico"><use href="#a-people"/></svg><span>Trato directo<small>Hablas con Jordi y Clara</small></span></div></div>')
],'tc-booker-sec',boxed=True,inner=False,extra={'_element_id':'reservar'}))
# 3 · Campers
def card(key,name,pax,tag,items,price,badge=''):
    els=[]
    if badge: els.append(HT('<span class="tc-badge">'+badge+'</span>','tc-badge-w'))
    img=I(key,'Alquiler '+name+' '+pax+' en Málaga','tc-card-img'); img['settings'].update({'link_to':'custom','link':{'url':L[key],'is_external':'','nofollow':''}})
    els+= [img,
      C([H(name,'h3','tc-card-title'),T('<p>'+pax+'</p>','tc-card-pax')],'tc-card-head',d='row'),
      T('<p>'+tag+'</p>','tc-card-tag'), tiles(items),
      C([T('<p>desde<br><b>'+price+'</b></p>','tc-card-price'),B('Ver fechas y precio',L[key],'tc-btn-black')],'tc-card-foot',d='row')]
    return C(els,'tc-card')
S.append(C([
  K('Nuestras campers'),H('Alquiler de furgonetas camper en Málaga: elige la tuya','h2','tc-h2'),
  T('<p>Las tres se recogen en Málaga. Todas incluyen 150 km al día acumulables, kit de cocina, mesa y sillas exteriores.</p>','tc-lead'),
  C([card('miami','Camper Miami','2 plazas','Cómoda y fácil de conducir. Perfecta para escapadas en pareja.',[('Ducha','a-shower',0),('WC portátil','a-wc',0),('Calefacción','a-flame',1),('Placa solar','a-solar',0),('Cocina','a-stove',0),('Mesa y sillas','a-table',0)],'80 €/día','La más reservada'),
     card('ginevra','Camper Ginevra','4 plazas','Amplia y equipada para viajar en familia o con amigos.',[('Ducha','a-shower',0),('WC portátil','a-wc',0),('Calefacción','a-flame',1),('Placa solar','a-solar',0),('Cocina','a-stove',0),('Literas','a-bed',0)],'115 €/día','Familias'),
     card('capri','Camper Capri','2 plazas','Cama grande de 1,80 × 2 m y congelador. Ideal para viajes largos en pareja.',[('Agua caliente','a-shower',0),('WC portátil','a-wc',0),('A/A cabina','a-snow',0),('Placa solar','a-solar',0),('Congelador','a-fridge',0),('Cama 1,80 m','a-bed',0)],'80 €/día')],'tc-cards',d='row')
],'tc-sec',boxed=True,inner=False))
# 4 · Ruta gratis
S.append(C([
  C([I('costa','Cala mediterránea entre pinos','tc-route-main'),I('intcapri','Cama de la camper con vistas al mar','tc-route-float')],'tc-route-photos'),
  C([K('Creamos tu ruta','tc-kicker tc-kicker-light'),H('Ruta por Andalucía gratis: tú pones las fechas, nosotros la ruta','h2','tc-h2'),
     T('<p>Con cada reserva te preparamos una ruta personalizada, sin plantillas genéricas. Nos cuentas qué te gusta y diseñamos el viaje contigo.</p>','tc-lead-light'),
     T('<ol class="tc-steps"><li><b>Paradas que no salen en las guías</b>Calas, pueblos y miradores que conocemos de primera mano.</li><li><b>Dónde dormir y cargar agua</b>Áreas y zonas de pernocta según tu ruta.</li><li><b>Kilómetros a tu ritmo</b>Etapas pensadas para disfrutar, no para correr.</li></ol>'),
     B('Quiero mi ruta gratis →',L['ruta'])],'tc-route-copy')
],'tc-sec tc-dark tc-split',d='row',boxed=True,inner=False))
# 5 · Opiniones (widget de Trustindex)
S.append(C([
  K('Opiniones'),H('Opiniones de nuestro alquiler de campers en Málaga','h2','tc-h2'),
  W('shortcode',{'shortcode':'[trustindex no-registration=google]'}),
],'tc-sec tc-sand',boxed=True,inner=False))
# 6 · Cómo funciona
def step(n,t,x): return C([T('<p>Paso '+n+'</p>','tc-step-n'),H(t,'h3','tc-h3'),T('<p>'+x+'</p>','tc-step-t')],'tc-step')
S.append(C([
  K('Cómo funciona','tc-kicker tc-kicker-light'),H('Cómo alquilar una camper en Málaga en 4 pasos','h2','tc-h2'),
  C([step('1','Elige fechas y camper','Consulta la disponibilidad y el precio final al momento.'),step('2','Reserva online','Asegura tus fechas con solo un 10 % y recibe tu ruta personalizada.'),
     step('3','Recogida con tour','Revisamos la camper contigo y te explicamos agua, luz, cocina y cama.'),step('4','A la carretera','Asistencia 24 h durante todo el viaje. Si dudas, nos escribes.')],'tc-steps4',d='row')
],'tc-sec tc-dark',boxed=True,inner=False))
# 7 · Rutas desde Málaga (pestañas)
RUT=open(sys.argv[3],encoding='utf8').read()
S.append(C([
  K('Rutas desde Málaga'),H('Rutas en camper desde Málaga por la Costa del Sol y Andalucía','h2','tc-h2'),
  T('<p>Playa, montaña y pueblos blancos a menos de dos horas. Te preparamos la ruta gratis según los días que tengas.</p>','tc-lead'),
  C([I('playa','Camper TutuCamper aparcada junto a la playa en la Costa del Sol','tc-rimg'),HT(RUT)],'tc-routes',d='row')
],'tc-sec',boxed=True,inner=False))
# 8 · Texto SEO Costa del Sol
S.append(C([C([
  K('Alquiler de camper en la Costa del Sol'),H('Tu furgoneta camper en Málaga para recorrer toda la Costa del Sol','h2','tc-h2'),
  T('<p>En TutuCamper alquilamos <strong>furgonetas camper en Málaga</strong> pensadas para viajar sin complicaciones: se conducen con carnet B, aparcan como un coche grande y llevan todo lo necesario para dormir donde quieras. Son una alternativa más ágil que una <strong>autocaravana</strong> para moverte por pueblos, calas y carreteras de montaña.</p><p>Recoges la camper en Málaga capital y, si llegas en avión, <strong>te recogemos gratis en el aeropuerto de Málaga a cualquier hora</strong>. En pocos minutos estás en la costa. Hacia el oeste tienes <strong>Torremolinos, Benalmádena, Fuengirola, Mijas, Marbella y Estepona</strong>. Hacia el este, <strong>Rincón de la Victoria, Nerja y Frigiliana</strong>. Y tierra adentro, el <strong>Caminito del Rey, Antequera y Ronda</strong>.</p><p>La Costa del Sol tiene más de 300 días de sol, así que el <strong>alquiler de campers en invierno</strong> es tan buena idea como en verano, y más barato. Con cada reserva te preparamos una ruta personalizada gratis.</p>','tc-seo-text'),
  C([B('Ver disponibilidad →','#reservar'),B('Ver tarifas',L['tarifas'],'tc-btn-ghost')],'tc-row',d='row')],'tc-seo-main'),
 HT('<div class="tc-seo-side"><h3>Alquiler de camper para cada tipo de viaje</h3><ul><li><a href="'+L['miami']+'"><b>Camper para 2</b><span>Escapadas en pareja · Miami y Capri</span></a></li><li><a href="'+L['ginevra']+'"><b>Camper de 4 plazas</b><span>Familias y amigos · Ginevra</span></a></li><li><a href="'+L['cond']+'"><b>Camper con perro</b><span>Pet friendly, sin suplemento</span></a></li><li><a href="'+L['tarifas']+'"><b>Fin de semana en camper</b><span>Desde 2 días</span></a></li><li><a href="'+L['cond']+'"><b>Primera vez en camper</b><span>Te lo explicamos todo</span></a></li></ul></div>')
],'tc-sec tc-sand tc-split',d='row',boxed=True,inner=False))
# 9 · Precios
S.append(C([
  K('Tarifas 2027'),H('Precio del alquiler de camper en Málaga, sin costes ocultos','h2','tc-h2'),
  T('<p>Precio por día. Incluye 150 km diarios acumulables, seguro a todo riesgo y asistencia 24 h.</p>','tc-lead'),
  HT('<div class="tc-table"><table><thead><tr><th>Camper</th><th>Baja</th><th>Media</th><th>Alta</th><th>Extra</th></tr></thead><tbody><tr><td><b>Miami</b> · 2 plazas</td><td>80 €</td><td>90 €</td><td>95 €</td><td>100 €</td></tr><tr><td><b>Capri</b> · 2 plazas</td><td>80 €</td><td>90 €</td><td>95 €</td><td>100 €</td></tr><tr><td><b>Ginevra</b> · 4 plazas</td><td>115 €</td><td>125 €</td><td>135 €</td><td>140 €</td></tr></tbody></table></div>'),
  HT('<div class="tc-pcards"><div><b>Miami</b><span>2 plazas</span><ul><li>Baja<b>80 €</b></li><li>Media<b>90 €</b></li><li>Alta<b>95 €</b></li><li>Extra<b>100 €</b></li></ul></div><div><b>Capri</b><span>2 plazas</span><ul><li>Baja<b>80 €</b></li><li>Media<b>90 €</b></li><li>Alta<b>95 €</b></li><li>Extra<b>100 €</b></li></ul></div><div><b>Ginevra</b><span>4 plazas</span><ul><li>Baja<b>115 €</b></li><li>Media<b>125 €</b></li><li>Alta<b>135 €</b></li><li>Extra<b>140 €</b></li></ul></div></div>'),
  C([T('<p><b>Alquila 6 días y el 7.º es gratis</b><br>Ideal para una semana completa de ruta.</p>'),B('Ver tarifas y calcular mi precio',L['tarifas'],'tc-btn-black')],'tc-offer',d='row')
],'tc-sec',boxed=True,inner=False))
# 10 · Preguntas frecuentes
FAQ=[('¿Cuánto cuesta alquilar una camper en Málaga?','Desde 80 € al día la camper de 2 plazas y desde 115 € la de 4 plazas, en temporada baja. Incluye 150 km diarios y seguro a todo riesgo. Si alquilas 7 días, uno te sale gratis.'),
 ('¿Me recogéis en el aeropuerto de Málaga?','Sí, y es gratis. Te recogemos en el aeropuerto de Málaga a la hora que llegue tu vuelo, sin coste extra, y te llevamos a tu camper.'),
 ('¿Necesito un carnet especial?','No. Se conducen con el carnet B de coche. Necesitas al menos 25 años y 2 años de carnet.'),
 ('¿Cuántos kilómetros incluye?','150 km por día, acumulables: en 7 días tienes 1.050 km. Si necesitas más, añade un pack de 500 km (109,95 €) o de 1.000 km (199,95 €).'),
 ('¿Puedo viajar con mi perro?','Sí, somos pet friendly y tu perro viaja sin suplemento. Solo avísanos al reservar.'),
 ('¿Cuánto es la fianza?','950 €. Se paga en la recogida y se devuelve al entregar la camper en el mismo estado.'),
 ('¿Dónde se puede dormir con una camper en la Costa del Sol?','En campings y áreas de autocaravanas de toda la costa. En tu ruta personalizada te indicamos los mejores sitios.')]
faqhtml='<div class="tc-faq">'+''.join('<details%s><summary><h3>%s</h3></summary><p>%s</p></details>'%(' open' if i==0 else '',q,a) for i,(q,a) in enumerate(FAQ))+'</div>'
ld={'@context':'https://schema.org','@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in FAQ]}
faqhtml+='<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>'
biz={'@context':'https://schema.org','@type':'AutoRental','name':'TutuCamper','url':'https://tutucamper.com/','telephone':'+34668536313','image':IMG['hero'],'priceRange':'80 € - 140 € por día',
 'description':'Alquiler de furgonetas camper en Málaga para recorrer la Costa del Sol y Andalucía. Campers de 2 y 4 plazas con ducha, WC, cocina y placa solar.',
 'address':{'@type':'PostalAddress','streetAddress':'Parking de Sacaba','addressLocality':'Málaga','addressRegion':'Málaga','addressCountry':'ES'},'geo':{'@type':'GeoCoordinates','latitude':36.67931,'longitude':-4.448612},'hasMap':'https://www.google.com/maps?q=36.67931,-4.448612',
 'openingHoursSpecification':[{'@type':'OpeningHoursSpecification','dayOfWeek':['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday'],'opens':'09:00','closes':'20:00'}],
 'areaServed':['Aeropuerto de Málaga','Málaga','Costa del Sol','Torremolinos','Benalmádena','Fuengirola','Mijas','Marbella','Estepona','Nerja','Rincón de la Victoria','Andalucía'],
 'sameAs':['https://www.instagram.com/tutucamper/','https://www.google.com/search?q=TUTU+CAMPER+%7C+Alquiler+de+campers']}
faqhtml+='<script type="application/ld+json">'+json.dumps(biz,ensure_ascii=False)+'</script>'
S.append(C([
  C([K('Preguntas frecuentes'),H('Preguntas frecuentes sobre el alquiler de campers en Málaga','h2','tc-h2'),
     T('<p>¿No encuentras tu respuesta? Escríbenos por WhatsApp y te contestamos nosotros.</p>','tc-lead'),
     B('Ver todas las condiciones',L['cond'],'tc-btn-ghost'),B('Preguntar por WhatsApp',L['wa'],'tc-btn-wa')],'tc-faq-head'),
  HT(faqhtml)
],'tc-sec tc-sand tc-split',d='row',boxed=True,inner=False))
# 11 · Llamada final
S.append(C([
  K('¿Hablamos?','tc-kicker tc-kicker-light'),H('Semana Santa y agosto vuelan. Asegura tus fechas.','h2','tc-h2'),
  T('<p>Reserva online en 2 minutos con solo un 10 %, o escríbenos por WhatsApp y te respondemos nosotros.</p>','tc-lead-light'),
  C([B('Ver disponibilidad →','#reservar'),B('WhatsApp · 668 536 313',L['wa'],'tc-btn-wa')],'tc-row',d='row')
],'tc-sec tc-dark tc-final',boxed=True,inner=False))

MBARJS=open('mbar.js.html',encoding='utf8').read()+'<script>document.querySelectorAll(".tc-booker .wpbs_s-search-widget-field input[type=text]").forEach(function(i){if(!i.placeholder)i.placeholder="Elige fecha"});</script>'
S.append(C([HT('<div class="tc-mbar"><a class="tc-mbar-go" href="#reservar"><span>Ver disponibilidad</span><small>desde 80 €/día · recogida gratis en el aeropuerto</small></a></div>'+MBARJS+'')],'tc-mbar-sec',inner=False))
tpl={'version':'0.4','title':'TutuCamper · Inicio','type':'page','content':S,'page_settings':{'hide_title':'yes'}}
json.dump(tpl,open(sys.argv[4],'w',encoding='utf8'),ensure_ascii=False,indent=1)
print('secciones:',len(S))
