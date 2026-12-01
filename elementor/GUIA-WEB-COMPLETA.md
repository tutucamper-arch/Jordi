# TutuCamper · Montar la web completa (sesión de 6:30 a 8:30)

Todo en la **copia de pruebas**: `tutucamper.com/voyager/wp-admin` (barra naranja "STAGING").

Archivo: **tutucamper-web-completa.zip** (13 plantillas: Inicio, Campers, las 3 fichas, Tarifas,
Creamos tu ruta, Sobre nosotros, Condiciones, Blog, Contacto, Cabecera y Pie).

---

## PASO 1 · Importar todo de golpe (5 min)
1. **Elementor → Plantillas guardadas → "Importar plantillas"**.
2. Elige **tutucamper-web-completa.zip** (el zip tal cual, sin descomprimir) → **Importar ahora**.
3. Espera: está descargando tus fotos. En la lista aparecerán 13 plantillas "TutuCamper · …".

## PASO 2 · Poner cada plantilla en su página (5 min por página)
**Truco importante:** NO crees páginas nuevas. Abre **tu página de siempre** y cámbiale el contenido.
Así mantiene su dirección (URL) y su SEO.

Para cada fila de la tabla:
1. **Páginas** → busca la página → **"Editar con Elementor"**.
2. Pulsa **Ctrl + A** y luego **Supr** (se vacía).
3. **Carpeta 📁 → Mis plantillas →** la plantilla que toca → **Insertar**.
4. Flechita junto al nombre de la página → **Ajustes de página → "Ocultar título"**.
5. **Actualizar**.

| Página de tu web | Dirección | Plantilla que insertas |
|---|---|---|
| Inicio (portada) | `/` | TutuCamper · Inicio |
| Alquiler de campers | `/alquiler-de-campers/` | TutuCamper · Campers |
| Camper MIAMI | `/camper-miami/` | TutuCamper · Camper Miami |
| Camper GINEVRA | `/alquiler-camper-ginevra/` | TutuCamper · Camper Ginevra |
| Camper Capri | `/alquiler-camper-capri/` | TutuCamper · Camper Capri |
| Tarifas | `/tarifas/` | TutuCamper · Tarifas |
| Creamos tu ruta | `/creamos-tu-ruta/` | TutuCamper · Creamos tu ruta |
| Nosotros | `/sobre-nosotros/` | TutuCamper · Sobre nosotros |
| Condiciones de alquiler | `/condiciones-de-alquiler/` | TutuCamper · Condiciones de alquiler |
| Contacto | `/contacto/` | TutuCamper · Contacto |
| Blog | `/blog/` | TutuCamper · Blog (ver nota) |

**Nota Blog:** si en **Ajustes → Lectura** tu página "Blog" está puesta como "Página de entradas",
WordPress ignora Elementor en ella. Déjala para el final y me lo dices.

## PASO 3 · Cabecera y pie nuevos (10 min)
1. **Elementor → Plantillas → Maquetador de temas** (Theme Builder).
2. En **Cabecera** verás "TutuCamper · Cabecera". Ábrela → **Publicar** → **Añadir condición → Todo el sitio** → Guardar.
3. Igual con **Pie de página** → "TutuCamper · Pie" → **Todo el sitio**.
4. Si ya tenías otra cabecera/pie de Elementor con "Todo el sitio", quítale la condición (o desactívala).

## PASO 3b · Texto de las fotos de la portada (5 min, importante para Google)
Al importar, WordPress crea copias de las fotos **sin texto alternativo**. Ve a **Medios**, busca cada foto
(las últimas subidas) y pega su texto en **"Texto alternativo"**:

| Foto | Texto alternativo |
|---|---|
| Camper-Miami-2-plazas | Alquiler Camper Miami 2 plazas en Málaga |
| 8 (furgoneta azul en el bosque) | Alquiler Camper Ginevra 4 plazas en Málaga |
| 1-1 (furgoneta blanca) | Alquiler Camper Capri 2 plazas en Málaga |
| 63-Sant-Pere-Pescador… (cala con pinos) | Cala mediterránea entre pinos |
| 2-2 (interior con ventana al mar) | Cama de la camper con vistas al mar |
| 3 (furgoneta en la playa) | Camper TutuCamper aparcada junto a la playa en la Costa del Sol |

## PASO 4 · Comprobar (20 min)
Abre cada página **fuera del editor** (en el móvil y en el ordenador):
- [ ] Inicio: el buscador abre el calendario y lleva a "Campers" con las libres.
- [ ] Fichas: el **calendario de reservas** sale en la caja "Reserva tu camper" (Miami = calendario 3, Ginevra = 4, Capri = 5).
- [ ] Tarifas: tocar camper y mes cambia el precio; la calculadora funciona.
- [ ] Contacto y Creamos tu ruta: el **formulario** aparece. Envía uno de prueba: debe llegarte un email a tutucamper@gmail.com.
- [ ] Menú del móvil (☰) abre y cierra.

⚠️ **No hagas una reserva pagando con tarjeta en la copia**: Stripe cobraría de verdad.

## Si algo no sale
Haz captura y mándamela. Lo normal:
- Sale texto entre corchetes `[wpbs …]` → el plugin no está activo en esa página o el número de calendario es otro.
- El formulario no aparece → Elementor Pro no está activo en la copia.
- Los enlaces del pie "Aviso legal / Privacidad / Cookies" → dime las direcciones de tus páginas legales y las cambio.

## Cómo editar después
- **Inicio**: títulos y textos con clic (widgets normales).
- **Resto de páginas**: cada sección es un bloque **HTML**. Clic en el bloque → cambias el texto entre las etiquetas.
- **Primer bloque "ESTILOS TUTUCAMPER"** de cada página: es el diseño. **No lo borres.**
- **Precios de Tarifas**: están en el último bloque (código) de la página y en la tabla de temporadas; lo que se cobra de verdad es lo de WP Booking System.
