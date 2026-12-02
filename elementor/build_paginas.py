# Convierte las páginas del prototipo en plantillas de Elementor (una por página).
import json, re, random, sys, os
random.seed(11)
HERE=os.path.dirname(os.path.abspath(__file__))
SCR=sys.argv[1]                       # carpeta con views.json y proto.css
V=json.load(open(SCR+'/views.json',encoding='utf8'))
PROTO=open(SCR+'/proto.css',encoding='utf8').read()
EST=open(HERE+'/estilos.css',encoding='utf8').read()
ICO=open(HERE+'/iconos.svg',encoding='utf8').read()
WA='https://wa.me/34668536313'
U='https://tutucamper.com/wp-content/uploads/'
IMG={'img/hero.webp':U+'2024/03/05032024-_DSC4847.jpg','img/miami.webp':U+'2025/03/Camper-Miami-2-plazas.png','img/ginevra.webp':U+'2026/09/8.png',
 'img/capri.webp':U+'2026/09/1-1.png','img/costa-brava.webp':U+'2025/04/63-Sant-Pere-Pescador-roses-bay-scaled.jpg','img/interior-capri.webp':U+'2025/04/2-2.png',
 'img/malaga-playa.webp':U+'2025/04/3.png','img/ruta-alpes.webp':U+'2025/06/Lago-Oeschinen-1.jpg','img/interior-ginevra.webp':U+'2025/03/IMG_4997.jpg',
 'img/interior-miami.webp':U+'2026/09/miami6.png','img/cama.webp':U+'2026/09/3-1.png','img/cafe.webp':U+'2025/03/23.png','img/logo.png':U+'2024/11/LOGO-TUTU-CAMPER-S-FONS-1.png'}
LINK={'#camper-miami':'/camper-miami/','#camper-capri':'/alquiler-camper-capri/','#camper-ginevra':'/alquiler-camper-ginevra/','#campers':'/alquiler-de-campers/',
 '#tarifas':'/tarifas/','#creamos-tu-ruta':'/creamos-tu-ruta/','#nosotros':'/nosotros/','#condiciones-de-alquiler':'/condiciones-de-alquiler/',
 '#preguntas-frecuentes':'/condiciones-de-alquiler/','#blog':'/blog/','#inicio':'/','#rutas':'/#rutas','#resultados':'/alquiler-de-campers/'}
CAL={'miami':('3','2'),'ginevra':('4','3'),'capri':('5','2')}
URL={'miami':'/camper-miami/','ginevra':'/alquiler-camper-ginevra/','capri':'/alquiler-camper-capri/'}

def uid(): return ''.join(random.choice('0123456789abcdef') for _ in range(7))
def W(t,s,cls=''):
    if cls: s['_css_classes']=cls
    return {'id':uid(),'elType':'widget','widgetType':t,'settings':s,'elements':[]}
def C(els,cls='',eid=''):
    s={'content_width':'full','flex_direction':'column','css_classes':cls,'padding':{'unit':'px','top':'0','right':'0','bottom':'0','left':'0','isLinked':False},
       'flex_gap':{'unit':'px','size':0,'column':'0','row':'0'}}
    if eid: s['_element_id']=eid
    return {'id':uid(),'elType':'container','settings':s,'elements':els,'isInner':False}
def HT(h,cls=''): return W('html',{'html':h},cls)

# ---- CSS del prototipo, encerrado en .tcp para no afectar al resto de la web
def split_rules(css):
    out=[];i=0;n=len(css)
    while i<n:
        j=css.find('{',i)
        if j<0: break
        sel=css[i:j].strip();d=1;k=j+1
        while d and k<n:
            if css[k]=='{': d+=1
            elif css[k]=='}': d-=1
            k+=1
        out.append((sel,css[j+1:k-1]));i=k
    return out
def scope_sel(s):
    s=s.strip()
    if not s: return None
    if s.startswith('body::before') or s.startswith('header.site') or s.startswith('footer.site') or s.startswith('.mobile-bar') or s.startswith('.notes-toggle') or s.startswith('.wa-float') or s.startswith('.mnav') or s.startswith('.burger'): return None
    for a in (':root','html','body'):
        if s==a: return '.tcp'
        if s.startswith(a+' ') or s.startswith(a+'['): return '.tcp'+s[len(a):]
    if s=='*': return '.tcp,.tcp *'
    return '.tcp '+s
def scope(css):
    css=re.sub(r'/\*.*?\*/','',css,flags=re.S);out=[]
    for sel,body in split_rules(css):
        if sel.startswith('@media') or sel.startswith('@supports'):
            out.append(sel+'{'+scope(body)+'}')
        elif sel.startswith('@'):
            out.append(sel+'{'+body+'}')
        else:
            ss=[x for x in (scope_sel(p) for p in sel.split(',')) if x]
            if ss: out.append(','.join(ss)+'{'+body+'}')
    return '\n'.join(out)
EXTRA='''
.e-con.tcp-sec,.e-con.tcp-sec>.e-con-inner{flex-wrap:nowrap!important}.e-con.tcp-sec>.elementor-widget,.e-con.tcp-sec>.e-con-inner>.elementor-widget{width:100%}
.tcp .view-title{margin:0 0 14px!important}.tcp label.check{display:flex!important;align-items:center;gap:10px;font-size:15px;cursor:pointer}.tcp label.check input{width:22px;height:22px;margin:0!important;flex:none;accent-color:#F7B000}
@media(max-width:767px){.tcp .cmp{min-width:0!important;font-size:14px}.tcp .cmp th,.tcp .cmp td{padding:10px 6px!important}.tcp .cmp td:first-child{width:34%}}
@media(max-width:767px){.tcp .kicker,.tcp .van-foot .from,.tcp .cmp th a,.tcp .cpx-zones h3,.tcp [class^=sz-] small,.tcp .tl-labels span,.tcp .field label,.tcp .calc-lbl,.tcp .rdays,.tcp .tl-tag,.tcp .bl-cat,.tcp .tp-mini-w span{font-size:12px!important}.tcp .yrow.ynum span{font-size:10.5px!important}}
.tcp{font-family:var(--body);color:var(--ink);font-size:17px;line-height:1.65;background:transparent}
.tcp h1,.tcp h2,.tcp h3,.tcp h4{font-family:var(--display);font-stretch:112%;color:inherit;text-transform:none;letter-spacing:-.01em}
.tcp .faq summary .q{font:inherit!important;letter-spacing:0!important}
.tcp button,.tcp .btn,.tcp input,.tcp select,.tcp textarea{text-transform:none!important;letter-spacing:normal!important;box-shadow:none}
.tcp .btn{border-radius:7px!important;text-decoration:none!important}
.tcp .btn-amber{background:var(--amber)!important;color:var(--black)!important}
.tcp .btn-black{background:var(--black)!important;color:#fff!important}
.tcp .btn-wa{background:#25D366!important;color:#06371E!important}
.tcp .btn-ghost{background:transparent!important;color:var(--ink)!important;border:2px solid currentColor!important}
.tcp a{text-decoration-thickness:1px}
.tcp .view-pad{padding-block:40px 80px}
.tcp img{max-width:100%;height:auto}
.e-con.tcp-sec{padding:0!important}
body:has(.tcp) .ast-container,body:has(.tcp) .site-content>.ast-container{padding-left:0!important;padding-right:0!important;max-width:100%!important;width:100%!important}
body:has(.tcp) #primary,body:has(.tcp) .content-area{margin:0!important;padding:0!important;width:100%!important;max-width:100%!important}
body:has(.tcp) .entry-header{display:none!important}
/* caja de reserva con WP Booking System */
.tcp .bk-real{display:grid;gap:14px}
.tcp .bk-real .wpbs-container{font-family:var(--body)!important}
.tcp .bk-real .wpbs-calendar{border-radius:10px;overflow:hidden}
.tcp .bk-real .wpbs-calendar-header{background:var(--black)!important;color:#fff!important}
.tcp .bk-real .wpbs-form-container input[type=text],.tcp .bk-real .wpbs-form-container input[type=email],.tcp .bk-real .wpbs-form-container input[type=tel],.tcp .bk-real .wpbs-form-container select,.tcp .bk-real .wpbs-form-container textarea{border:1px solid var(--line)!important;border-radius:8px!important;background:var(--sand)!important;min-height:46px;font:600 16px var(--body)!important;padding:10px 12px!important;width:100%}
.tcp .bk-real .wpbs-form-container label{font:700 13px var(--body)!important;color:var(--muted)!important}
.tcp .bk-real .wpbs-form-container button[type=submit],.tcp .bk-real .wpbs-form-container input[type=submit],.tcp .bk-real .wpbs-form-submit-button{background:var(--amber)!important;color:var(--black)!important;border:0!important;border-radius:8px!important;font:800 17px var(--body)!important;min-height:54px;width:100%;cursor:pointer}
.tcp .bk-real .wpbs-pricing-table{font-variant-numeric:tabular-nums}
.tcp .bk-real .wpbs-pricing-table td{padding:8px 10px!important}
/* resultados del buscador */
.tcp .wpbs_s-search-widget-results-wrap{margin-top:24px}
.tcp .wpbs_s-search-widget-result{border:1px solid var(--line)!important;border-radius:12px!important;overflow:hidden;background:#fff}
.tcp .wpbs_s-search-widget-result a.wpbs_s-search-widget-result-button,.tcp .wpbs_s-search-widget-result-button{background:var(--black)!important;color:#fff!important;border-radius:7px!important;text-transform:none!important;letter-spacing:0!important}
/* barra fija móvil */
.tc-mbar{display:none}
@media(max-width:767px){.tc-mbar{display:block;position:fixed;left:0;right:0;bottom:0;z-index:9990;padding:10px 14px calc(10px + env(safe-area-inset-bottom,0px));background:#fff;box-shadow:0 -10px 30px -12px rgba(0,0,0,.3)}
.tc-mbar-go{display:flex;flex-direction:column;align-items:center;background:#F9AE00;color:#111!important;border-radius:10px;padding:10px;text-decoration:none!important;line-height:1.15;font-family:"Figtree",system-ui,sans-serif}
.tc-mbar-go span{font-weight:800;font-size:16px}.tc-mbar-go small{font-weight:600;font-size:12px;opacity:.8}body{padding-bottom:72px}}
'''
SCOPED=scope(PROTO)+EXTRA
COMMON='''<script>(function(){document.addEventListener('click',function(e){
var j=e.target.closest('[data-jump]');if(j){var el=document.getElementById(j.dataset.jump);if(el)el.scrollIntoView({behavior:'smooth',block:'start'});return}
var g=e.target.closest('[data-gal]');if(g&&+g.dataset.gal!==0){var box=g.parentNode,f=box.children[0].querySelector('img'),im=g.querySelector('img'),t=f.src;f.src=im.src;im.src=t;return}
var c=e.target.closest('[data-cat]');if(c){var k=c.dataset.cat;document.querySelectorAll('.bl-filters button').forEach(function(x){x.classList.toggle('on',x===c)});document.querySelectorAll('[data-c]').forEach(function(a){a.style.display=(k==='todo'||a.dataset.c===k)?'':'none'})}
})})();</script>'''

def fix(h,page):
    h=re.sub(r'\s(hidden|aria-pressed|aria-checked)(="[^"]*")?(?=[\s>])',lambda m:'' if m.group(1)=='hidden' else m.group(0),h)
    for a,b in IMG.items(): h=h.replace('"'+a+'"','"'+b+'"').replace("'"+a+"'","'"+b+"'")
    for a,b in sorted(LINK.items(),key=lambda x:-len(x[0])): h=h.replace('href="'+a+'"','href="'+b+'"')
    h=re.sub(r'<a class="btn btn-wa" href="#contacto">','<a class="btn btn-wa" href="'+WA+'" target="_blank" rel="noopener">',h)
    h=h.replace('href="#contacto"','href="/contacto/"')
    if page in CAL: h=h.replace('href="#reservar"','href="#reserva"')
    else: h=h.replace('href="#reservar"','href="/#reservar"')
    h=h.replace('href="https://www.google.com/maps','target="_blank" rel="noopener" href="https://www.google.com/maps')
    return h

def styles(): return C([HT('<!-- ESTILOS TUTUCAMPER: no borrar este bloque -->\n<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..900&family=Figtree:wght@400;500;600;700;800&display=swap">\n<style>'+EST+'\n'+SCOPED+'</style>'+COMMON+'\n<svg width="0" height="0" style="position:absolute" aria-hidden="true">'+ICO+'</svg>')],'tc-styles')
def mbar(href,txt,sub): return C([HT('<div class="tc-mbar"><a class="tc-mbar-go" href="'+href+'"><span>'+txt+'</span><small>'+sub+'</small></a></div>')],'tc-mbar-sec')
def sec(h,cls='',eid=''): return C([HT('<div class="tcp">'+h+'</div>')],'tcp-sec e-no-lazyload '+cls,eid)

def page_from_view(key,cls_extra=''):
    v=V[key];secs=[]
    for part in v['parts']:
        if 'html' in part: secs.append(sec(fix(part['html'],key)))
        else:
            for it in part['items']: secs.append(sec('<div class="'+part['wrap']+'" style="padding-block:24px">'+fix(it,key)+'</div>'))
    return secs

def save(name,title,secs,extra_sections=None):
    content=[styles()]+secs+(extra_sections or [])
    json.dump({'version':'0.4','title':title,'type':'page','content':content,'page_settings':{'hide_title':'yes'}},open(HERE+'/paginas/'+name+'.json','w',encoding='utf8'),ensure_ascii=False)
    print(name,len(content),'secciones')

# ============ páginas sencillas ============
for key,name,title in [('ruta','creamos-tu-ruta','TutuCamper · Creamos tu ruta'),('nosotros','sobre-nosotros','TutuCamper · Sobre nosotros'),
                       ('condiciones','condiciones-de-alquiler','TutuCamper · Condiciones de alquiler'),('blog','blog','TutuCamper · Blog'),('contacto','contacto','TutuCamper · Contacto')]:
    secs=page_from_view(key)
    save(name,title,secs,[mbar('/#reservar','Ver disponibilidad','desde 80 €/día · recogida gratis en el aeropuerto')])

# ============ formularios reales (Elementor Pro) ============
def fid(): return uid()
def FORM(name,fields,button,subject):
    ff=[]
    for cid,typ,label,ph,req,w in fields:
        ff.append({'_id':fid(),'custom_id':cid,'field_type':typ,'field_label':label,'placeholder':ph,'required':'true' if req else '','width':w,'rows':4})
    s={'form_name':name,'form_fields':ff,'button_text':button,'button_size':'md','button_width':'100',
       'submit_actions':['email','collect_submissions'],'email_to':'tutucamper@gmail.com','email_subject':subject,'email_content':'[all-fields]',
       'email_from_name':'Web TutuCamper','success_message':'¡Gracias! Te respondemos por WhatsApp en menos de 24 h.','error_message':'No se ha podido enviar. Escríbenos por WhatsApp al 668 536 313.',
       'required_field_message':'Este campo es obligatorio.','invalid_message':'Revisa este campo.','label_spacing':{'unit':'px','size':6},'row_gap':{'unit':'px','size':12}}
    return W('form',s,'tc-form')
FORMCSS='''<style>
.tc-form .elementor-field-group>label{font:800 12px "Figtree",sans-serif!important;letter-spacing:.08em!important;text-transform:uppercase!important;color:#4D4A44!important}
.tc-form .elementor-field-textual{min-height:50px;border:1px solid #E5E2DA!important;border-radius:8px!important;background:#F6F4EF!important;font:600 16px "Figtree",sans-serif!important;color:#1B1B1B!important}
.tc-form textarea.elementor-field-textual{min-height:120px}
.tc-form .elementor-button{background:#F9AE00!important;color:#111!important;border-radius:8px!important;font:800 17px "Figtree",sans-serif!important;text-transform:none!important;letter-spacing:0!important;min-height:54px}
.tc-dark-form .elementor-field-group>label{color:#A9A9A3!important}
.tc-dark-form .elementor-field-textual{background:#1F1F1F!important;border-color:#333!important;color:#fff!important}
.e-con.tc-formrow,.e-con.tc-formrow>.e-con-inner{flex-direction:row!important;gap:32px!important;align-items:flex-start!important}
.e-con.tc-formrow>.e-con-inner>*,.e-con.tc-formrow>.e-con{flex:1 1 0;min-width:0;--width:auto!important;width:auto!important}
@media(max-width:820px){.e-con.tc-formrow,.e-con.tc-formrow>.e-con-inner{flex-direction:column!important}}
.e-con.tc-formcol{gap:14px!important}
.e-con.tc-formbox{background:#F6F4EF;border-radius:12px;padding:clamp(20px,3vw,32px)!important}
.e-con.tc-formbox-dark{background:#111;border-radius:12px;padding:clamp(20px,3vw,40px)!important;color:#fff}
</style>'''
def CB(els,cls,inner=True):
    c=C(els,cls);c['isInner']=inner;return c

# --- Contacto
v=V['contacto'];hero=fix(v['parts'][0]['html'],'contacto')
cards=re.search(r'<div class="contact-cards">.*?</div>\s*</div>\s*</div>\s*</div>',v['parts'][1]['items'][0],re.S)
grid=v['parts'][1]['items'][0]
cards_html=grid[grid.index('<div class="contact-cards">'):grid.index('<form')]
cards_html=cards_html.strip()
cards_html=fix(cards_html,'contacto')
f=FORM('Contacto',[('name','text','Nombre','',1,'100'),('phone','tel','Teléfono / WhatsApp','600 000 000',1,'50'),('email','email','Email','tu@email.com',1,'50'),('message','textarea','Mensaje','Fechas, camper que te interesa, dudas…',0,'100')],'Enviar mensaje','Nuevo mensaje desde la web · Contacto')
row=C([CB([HT('<div class="tcp">'+cards_html+'</div>')],'tc-formcol'),CB([HT(FORMCSS+'<div class="tcp"><h2 style="font-size:1.6rem;margin:0">Escríbenos y te ayudamos con tu reserva</h2></div>'),f],'tc-formcol tc-formbox')],'tc-formrow')
row['settings']['content_width']='boxed';row['settings']['boxed_width']={'unit':'px','size':1240};row['settings']['padding']={'unit':'px','top':'40','right':'20','bottom':'80','left':'20','isLinked':False}
save('contacto','TutuCamper · Contacto',[sec(hero),row],[mbar('/#reservar','Ver disponibilidad','desde 80 €/día · recogida gratis en el aeropuerto')])

# --- Creamos tu ruta
v=V['ruta'];secs=[sec(fix(v['parts'][0]['html'],'ruta'))]
items=v['parts'][1]['items']
for it in items[:-1]: secs.append(sec('<div class="'+v['parts'][1]['wrap']+'" style="padding-block:24px">'+fix(it,'ruta')+'</div>'))
f=FORM('Creamos tu ruta',[('name','text','Nombre','',1,'50'),('phone','tel','WhatsApp','600 000 000',1,'50'),('days','text','¿Cuántos días y cuándo?','Ej.: 7 días en julio',1,'100'),('likes','textarea','¿Qué te gusta?','Playa, montaña, pueblos, viajo con perro…',0,'100')],'Quiero mi ruta gratis →','Nueva petición de ruta personalizada')
row=C([CB([HT('<div class="tcp"><img src="'+IMG['img/interior-capri.webp']+'" alt="Vista al mar desde la cama de una camper" style="width:100%;border-radius:12px;aspect-ratio:4/3;object-fit:cover"></div>')],'tc-formcol'),
       CB([HT(FORMCSS+'<div class="tcp" style="color:#fff"><span class="kicker" style="color:var(--aqua)">Pide tu ruta</span><h2 style="font-size:1.8rem;margin:8px 0 0;color:#fff">Pide tu ruta personalizada por Andalucía</h2><p style="color:#BDBDB8;margin-top:8px">Te respondemos por WhatsApp en menos de 24 h.</p></div>'),f],'tc-formcol tc-formbox-dark tc-dark-form')],'tc-formrow')
row['settings']['content_width']='boxed';row['settings']['boxed_width']={'unit':'px','size':1240};row['settings']['padding']={'unit':'px','top':'24','right':'20','bottom':'80','left':'20','isLinked':False}
secs.append(row)
save('creamos-tu-ruta','TutuCamper · Creamos tu ruta',secs,[mbar('/#reservar','Ver disponibilidad','ruta personalizada gratis con tu reserva')])

# ============ script común (saltos, galería, filtro del blog) ============

def SC(code,cls=''): return W('shortcode',{'shortcode':code},cls)
def boxed(row,top='24',bot='80'):
    row['settings']['content_width']='boxed';row['settings']['boxed_width']={'unit':'px','size':1240};row['settings']['padding']={'unit':'px','top':top,'right':'20','bottom':bot,'left':'20','isLinked':False};return row

def unhide(h): return h
def fixblog(h): return re.sub(r'(href="https://tutucamper\.com/[^"]*") target="_blank" rel="noopener"',r'\1',h)

# Rehacer las páginas sencillas con el script común
for key,name,title in [('nosotros','sobre-nosotros','TutuCamper · Sobre nosotros'),('condiciones','condiciones-de-alquiler','TutuCamper · Condiciones de alquiler'),('blog','blog','TutuCamper · Blog')]:
    secs=[ (lambda s: (s['elements'][0]['settings'].__setitem__('html',fixblog(s['elements'][0]['settings']['html'])) or s))(x) for x in page_from_view(key)]
    save(name,title,secs,[mbar('/#reservar','Ver disponibilidad','desde 80 €/día · recogida gratis en el aeropuerto')])

# ============ fichas de camper ============
PRICE={'miami':80,'ginevra':115,'capri':80}
for v in ['miami','ginevra','capri']:
    items=V[v]['parts'][0]['items'];wrap=V[v]['parts'][0]['wrap'];secs=[]
    for it in items:
        if 'class="cpx-grid"' in it:
            info=it[it.index('<div class="cpx-info">'):]
            info=info[:info.rindex('</div>')]  # quitar cierre de cpx-grid
            info=fix(info,v)
            cid,fid_=CAL[v]
            bk=CB([HT('<div class="tcp"><div class="bk-head" style="display:flex;justify-content:space-between;align-items:baseline;gap:12px;flex-wrap:wrap"><h2 style="font-size:1.35rem;margin:0">Reserva tu camper</h2><span style="font-weight:800;color:var(--aqua-ink)">desde '+str(PRICE[v])+' €/día</span></div><p style="color:var(--muted);font-size:.95rem;margin:6px 0 0">Elige el día de recogida y el de devolución en el calendario. Por cada semana, 1 día gratis.</p></div>'),
                  SC('[wpbs id="'+cid+'" form_id="'+fid_+'" title="no" legend="yes" language="auto" selection_style="normal"]','tcp-bk'),
                  HT('<div class="tcp"><p class="secure" style="text-align:center;color:var(--muted);font-size:.85rem;font-weight:600">🔒 Pago seguro con tarjeta · Señal del 10 % · Cancelación gratis hasta 60 días antes<br>✈️ Recogida gratis en el aeropuerto a cualquier hora</p></div>')],'tc-bkbox')
            bk['settings']['_element_id']='reserva'
            row=C([CB([HT('<div class="tcp">'+info+'</div>')],'tc-cpinfo'),bk],'tc-cprow');boxed(row,'8','24')
            secs.append(row)
        else:
            secs.append(sec('<div class="'+wrap+'" style="padding-block:16px">'+fix(it,v)+'</div>'))
    secs[0]['elements'][0]['settings']['html']=secs[0]['elements'][0]['settings']['html'].replace('padding-block:16px','padding-block:32px 8px')
    CPCSS='''<style>.e-con.tc-cprow,.e-con.tc-cprow>.e-con-inner{flex-direction:row!important;gap:40px!important;align-items:flex-start!important}
.e-con.tc-cprow .tc-cpinfo{flex:1.25 1 0;min-width:0;--width:auto!important;width:auto!important}
.e-con.tc-bkbox{flex:1 1 0;min-width:0;--width:auto!important;width:auto!important;position:sticky;top:100px;background:#fff;border:1px solid #E5E2DA;border-radius:12px;padding:22px!important;gap:14px!important;box-shadow:0 24px 60px -36px rgba(0,0,0,.35)}
@media(max-width:920px){.e-con.tc-cprow,.e-con.tc-cprow>.e-con-inner{flex-direction:column!important}.e-con.tc-bkbox{order:-1;position:static;width:100%!important}}
.tcp-bk .wpbs-container,.tcp-bk .wpbs-main-wrapper{font-family:"Figtree",system-ui,sans-serif!important;max-width:100%!important}
.tcp-bk input[type=text],.tcp-bk input[type=email],.tcp-bk input[type=tel],.tcp-bk select,.tcp-bk textarea{border:1px solid #E5E2DA!important;border-radius:8px!important;background:#F6F4EF!important;min-height:46px;font:600 16px "Figtree",sans-serif!important;width:100%!important;box-sizing:border-box}
.tcp-bk label{font:700 13px "Figtree",sans-serif!important;color:#4D4A44!important;text-transform:none!important;letter-spacing:0!important}
.tcp-bk button,.tcp-bk input[type=submit]{background:#F9AE00!important;color:#111!important;border:0!important;border-radius:8px!important;font:800 17px "Figtree",sans-serif!important;text-transform:none!important;letter-spacing:0!important;min-height:52px;cursor:pointer}
.tcp-bk .wpbs-calendar{border-radius:10px;overflow:hidden}
'''+open(HERE+'/reserva.css',encoding='utf8').read()+'''</style>'''+open(HERE+'/reserva.js.html',encoding='utf8').read()
    secs[0]['elements'][0]['settings']['html']=CPCSS+secs[0]['elements'][0]['settings']['html']
    save('camper-'+v,'TutuCamper · '+('Camper '+v.capitalize()),secs,[mbar('#reserva','Ver fechas y reservar','desde '+str(PRICE[v])+' €/día · 7.º día gratis')])

# ============ página Campers (resultados del buscador) ============
v=V['campers'];hero=v['parts'][0]['html']
hero=re.sub(r'<form class="mini-search page-search".*?</form>\s*<p class="err"[^>]*>.*?</p>','',hero,flags=re.S)
secs=[sec(fix(hero,'campers'))]
srch=C([CB([HT('<style>.e-con.tc-booker-sec.tc-bk-camp{margin-top:-56px!important}@media(max-width:767px){.e-con.tc-booker-sec.tc-bk-camp{margin-top:-36px!important}}body:has(.tc-bk-camp) .tcp .tf-hero{padding-bottom:110px!important}@media(max-width:767px){body:has(.tc-bk-camp) .tcp .tf-hero{padding-bottom:70px!important}}</style><div class="tcp"><h2 style="font-size:1.25rem;margin:0">Busca por fechas y mira cuáles están libres</h2></div>'+open(HERE+'/booker-ph.js.html',encoding='utf8').read()+open(HERE+'/resultados.js.html',encoding='utf8').read()),SC('[wpbs-search calendars="all" language="auto" title="no" featured_image="yes" starting_price="yes" results_layout="grid" show_results_on_load="no"]')],'tc-booker')],'tc-booker-sec tc-bk-camp')
srch['settings']['content_width']='boxed';srch['settings']['boxed_width']={'unit':'px','size':1240}
secs.append(srch)
for it in v['parts'][1]['items']: secs.append(sec('<div class="'+v['parts'][1]['wrap']+'" style="padding-block:24px">'+fix(it,'campers')+'</div>'))
save('alquiler-de-campers','TutuCamper · Campers',secs,[mbar('/#reservar','Ver disponibilidad','desde 80 €/día · recogida gratis en el aeropuerto')])

# ============ Tarifas ============
v=V['tarifas'];secs=[sec(fix(v['parts'][0]['html'],'tarifas'))]
for it in v['parts'][1]['items']: secs.append(sec('<div class="'+v['parts'][1]['wrap']+'" style="padding-block:20px">'+fix(it,'tarifas')+'</div>'))
TJ=open(HERE+'/tarifas.js.html',encoding='utf8').read().replace('IMGMIAMI',IMG['img/miami.webp']).replace('IMGGINEVRA',IMG['img/ginevra.webp']).replace('IMGCAPRI',IMG['img/capri.webp'])
secs.append(C([HT(TJ)],'tc-styles'))
save('tarifas','TutuCamper · Tarifas',secs,[mbar('/#reservar','Ver disponibilidad','desde 80 €/día · 7.º día gratis')])
