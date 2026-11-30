# Entrega 1 · Página de Inicio · Cómo importarla

Archivo: **tutucamper-inicio.json**. Todo esto se hace en la **copia de pruebas** (`tutucamper.com/voyager/wp-admin`).

## Paso 1 · Importar la plantilla
1. Menú → **Plantillas** (o Elementor → Plantillas) → **Plantillas guardadas**.
2. Arriba, botón **"Importar plantillas"**.
3. **Elegir archivo** → selecciona `tutucamper-inicio.json` → **"Importar ahora"**.
4. Si pregunta si quieres importar las imágenes, contesta **sí**. Son tus propias fotos.
5. Aparecerá en la lista como **"TutuCamper · Inicio"**.

## Paso 2 · Crear la página nueva
1. **Páginas → Añadir nueva**. Título: **Inicio nuevo**.
2. Pulsa **"Editar con Elementor"**.
3. En Elementor, pulsa el **icono de carpeta** (Añadir plantilla) → pestaña **"Mis plantillas"** → en "TutuCamper · Inicio" pulsa **"Insertar"**.
4. Si pregunta por los ajustes de la página, contesta **sí** (oculta el título).
5. Pulsa **"Publicar"**.

## Paso 3 · Que ocupe todo el ancho (ajuste de Astra)
1. Ve a **Páginas**, pasa el ratón por "Inicio nuevo" → **Editar** (con el editor de WordPress, no con Elementor).
2. En la barra de la derecha busca **"Ajustes de Astra"** (o el icono de Astra arriba a la derecha).
3. **Diseño del contenido / Container**: **"Ancho completo"** (Full Width) y estilo **"Sin caja"** (Unboxed).
4. **Barra lateral: "Sin barra lateral"**.
5. Si existe, marca **"Desactivar título"**.
6. **Actualizar**.

## Paso 4 · Conectar tus dos bloques (2 minutos)
Hay 2 bloques que dependen de tus plugins. Si en vez del buscador o de las reseñas ves un texto entre corchetes `[ ... ]`:

**Buscador de reservas**
1. Abre tu **Inicio actual** con Elementor, pulsa el **buscador** y copia su código (o en **WP Booking System → Search Widget**, copia el shortcode).
2. En "Inicio nuevo", pulsa el bloque "Busca tu camper", luego el bloque de código (shortcode), pega el tuyo y guarda.

**Reseñas de Google (Trustindex)**
1. **Widgets for Google Reviews (Trustindex) → Obtener código / Shortcode** → copia el código (algo como `[trustindex ...]`).
2. En "Inicio nuevo", sección **Opiniones** → pulsa el bloque de código y pega el tuyo.

## Paso 5 · Verla y mandarme capturas
1. Abre la página **"Inicio nuevo"** (botón "Ver página").
2. Mírala en el **ordenador** y en el **móvil**.
3. Mándame capturas de lo que veas raro.

⚠️ Todavía **no la pongas como portada**. Eso se hace el día de publicar.

## Cómo editarla después
- **Textos, títulos, botones y fotos**: clic encima en Elementor y cambias.
- **Precios de la tabla, rutas y preguntas frecuentes**: son bloques "HTML". Clic en el bloque y cambias el texto que hay entre las etiquetas.
- **El primer bloque, "ESTILOS TUTUCAMPER"**, es el diseño de la página. **No lo borres.** En el editor no se ve, pero está arriba del todo.
