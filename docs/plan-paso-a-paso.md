# TutuCamper · Plan paso a paso para pasar a la web nueva

Marca cada casilla cuando la hagas. Si algo no te cuadra, haz una captura y mándamela.

---

## FASE 1 · Preparación (la haces tú, esta semana) ⏱️ 1 tarde

### 1.1 Copia de seguridad de la web
- [ ] Entra en el panel de **Arsys** → busca **"Copias de seguridad"** (o "Backup") → haz una copia completa (archivos + base de datos).
- [ ] Si no la encuentras: en WordPress → **Plugins → Añadir nuevo** → busca **UpdraftPlus** → Instalar → Activar → **Ajustes → Copias de seguridad UpdraftPlus → "Hacer copia ahora"** → al acabar, descarga los archivos a tu ordenador.

### 1.2 Google Search Console
- [ ] WordPress → **Plugins → Añadir nuevo** → busca **Site Kit by Google** → Instalar → Activar.
- [ ] Pulsa **"Comenzar configuración"** → entra con tu cuenta de Google → acepta los permisos.
- [ ] Entra en **search.google.com/search-console** → **Rendimiento** → fecha **"Últimos 3 meses"** → **Exportar → Google Sheets**. Guarda esa hoja.

### 1.3 Copia de pruebas (staging) en Arsys
- [ ] Escribe al soporte de Arsys (chat o teléfono): *"Tengo WordPress en mi hosting. ¿Mi plan tiene entorno de pruebas (staging) o una opción para clonar la web?"*
- [ ] **Si dicen que sí:** créala desde su panel y dime cómo se llama la dirección de la copia.
- [ ] **Si dicen que no:** WordPress → Plugins → Añadir nuevo → **WP Staging** → Instalar → Activar → **WP Staging → "Crear nuevo sitio de pruebas"** → nombre: `pruebas` → **Empezar clonado**. Al acabar, entra en la copia con tu mismo usuario.

### 1.4 Comprobaciones en la COPIA de pruebas (no en la web real)
- [ ] **Elementor → Ajustes → Funciones**: "Contenedor flexbox" (Flexbox Container) **activo**.
- [ ] **Ajustes → Lectura**: marcado **"Disuadir a los motores de búsqueda"** (solo en la copia, para que Google no la vea).
- [ ] Instala el plugin **Redirection** (gratis). Lo usaremos el día de publicar.

### 1.5 Mándame
- [ ] Captura de **Plugins → Plugins instalados** (para ver cuáles sobran y frenan la web).
- [ ] Captura de **WP Booking System → Add-ons** (los complementos que tienes activos).
- [ ] El **enlace de tu ficha de Google** (búscate en Google Maps → Compartir → Copiar enlace).
- [ ] Qué te ha dicho **Arsys** sobre el staging.

---

## FASE 2 · Construcción del kit de Elementor (lo hago yo) ⏱️ en paralelo

Lo entrego por partes y cada parte la pruebo antes en una instalación de WordPress de pruebas:

1. **Base de la web**: colores, tipografías (Archivo + Figtree), botones, cabecera con menú y pie.
2. **Inicio**.
3. **Campers** + fichas de **Miami, Capri y Ginevra** (con el calendario de WP Booking System).
4. **Tarifas** (con la calculadora y "tu precio en 2 toques").
5. **Condiciones de alquiler, Creamos tu ruta, Nosotros, Contacto y Blog**.

Con cada parte te doy: el archivo para importar + una guía corta de 3-5 clics.

---

## FASE 3 · Montaje en la copia de pruebas (lo haces tú, con mis guías) ⏱️ 2-3 tardes

1. Importar cada parte del kit (Plantillas → Importar).
2. Poner a cada página nueva **la misma dirección que la antigua** (tabla en `docs/guia-migracion-seo.md`).
3. **WP Booking System** (te daré la guía de clics):
   - Precios 2027 por temporada en los 3 calendarios.
   - Descuento "7.º día gratis": 14,2857 % a partir de 7 días.
   - Pagos parciales: señal del 10 %.
   - Mínimo de días por temporada (Booking Restrictions): baja 2 · media 3 · alta 5 · extra 7.
   - Formulario corto y extras: kit de cama 19,95 € · gas 29,95 € · pack 500 km 109,95 € · pack 1.000 km 199,95 € · limpieza 45 € · mascota gratis.
   - Textos en español ("VISTA" → "Ver precio y reservar", "ENVIAR" → "Reservar y pagar"…).
4. **Yoast**: título y descripción de cada página (`docs/seo-mapa-web.md`).
5. **Reserva de prueba completa** en el móvil.
6. Lo miras todo y me mandas capturas de lo que no te guste.

---

## FASE 4 · Publicar (una tarde de martes o miércoles) ⏱️ 1-2 horas

Pasos 12 a 16 de `docs/guia-migracion-seo.md`: publicar, quitar "Disuadir a los motores de búsqueda", guardar enlaces permanentes, 4 redirecciones y vaciar caché.

## FASE 5 · Las 2 semanas siguientes

Enviar el sitemap en Search Console, pedir la indexación de las páginas principales y revisar los errores 404 en Redirection.

---
## Datos recogidos en la Fase 1 ✅
- Copia de pruebas: `https://tutucamper.com/voyager/` (WP Staging). Contenedor de Elementor activo, oculta a Google y con Redirection configurado (registros de 1 mes, sin IP).
- El día de publicar: instalar y configurar **Redirection igual en la web real** (mismas opciones).
- Ficha de Google: `https://www.google.com/search?q=TUTU+CAMPER+%7C+Alquiler+de+campers`
- Reseñas: se mantiene el widget de **Trustindex** (Widgets for Google Reviews) dentro del diseño nuevo.
- Plugins a quitar tras migrar (probando antes en la copia): Cookie Consent, SimpleTOC, My Sticky Bar, Poptin, Sticky Header Effects, Importador de WordPress, Manage, WPBS Multiple Currencies, WPBS Pricelabs, WPBS SMS Notifications. A revisar: Cabeceras y pies de página de WP / WPCode / Fragmentos de código (juntar en uno), PowerPack Lite, Spectra Legacy, Fuentes personalizadas, Angie, AAA Autoload Optimizer.
