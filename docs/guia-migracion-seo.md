# Guía para pasar a la web nueva sin perder el SEO

**La idea clave:** Google tiene guardadas las direcciones (URL) de tu web. Si una página nueva mantiene
**la misma dirección** que la antigua, Google no nota el cambio y conservas la posición. Si una dirección
cambia o desaparece, hay que poner una **redirección 301**: un aviso permanente que dice "esta página se ha
mudado aquí", como el reenvío del correo cuando te cambias de casa. Así no se pierden ni las visitas ni la
posición.

---

## FASE 1 · Antes de tocar nada (1 día)

1. **Copia de seguridad completa** (UpdraftPlus o el panel del hosting). Descárgala a tu ordenador.
2. **Google Search Console**: comprueba que tienes acceso a tutucamper.com. Si no lo tienes, configúralo ahora.
3. **Apunta tus datos de hoy**, para comparar después:
   - Search Console → Rendimiento → últimos 3 meses: clics, impresiones y **las 20 páginas con más clics**.
   - Search Console → Páginas: cuántas están indexadas.
4. **Lista de direcciones actuales** (la tienes en la tabla del final).
5. **Instala el plugin Redirection** (gratis). Sirve para hacer las redirecciones 301 y para ver qué
   páginas dan error 404 cuando ya esté publicada la web nueva.

## FASE 2 · Montar la web nueva en una copia de pruebas (staging)

6. Crea la copia de pruebas (WP Staging o la herramienta de tu hosting). La copia **no debe salir en Google**:
   Ajustes → Lectura → marcar "Disuadir a los motores de búsqueda". (Solo en la copia).
7. Importa el kit de Elementor (Elementor → Herramientas → Importar kit).
8. **Pon a cada página nueva la MISMA dirección que la antigua** (tabla de abajo). Para eso:
   - Borra (o manda a la papelera) la página antigua.
   - Edita la nueva: en "Enlace permanente" o "Slug", escribe la dirección antigua (por ejemplo, `tarifas`).
   - Si WordPress añade "-2" (`tarifas-2`), es porque la antigua sigue en la papelera: vacía la papelera y vuelve a intentarlo.
9. **Yoast en cada página**: copia el título SEO y la meta descripción de `docs/seo-mapa-web.md`.
10. Configura WP Booking System (precios 2027, descuento del 14,2857 %, señal del 10 %, mínimos por
    temporada y formulario corto) y **haz una reserva de prueba completa**.
11. Revisa todo en el móvil y en el ordenador.

## FASE 3 · Publicar (una tarde tranquila, mejor un martes o miércoles)

12. Pasa la copia a la web real (botón "Push" o "Publicar" del staging, o con el hosting).
13. En la web real, **comprueba que en Ajustes → Lectura NO está marcado** "Disuadir a los motores de búsqueda".
    (Es el error más frecuente al migrar: la web desaparece de Google).
14. **Ajustes → Enlaces permanentes**: no cambies la estructura (debe seguir como "Nombre de la entrada").
    Pulsa "Guardar" una vez, sin cambiar nada, para refrescar las direcciones.
15. **Haz las redirecciones 301** en Herramientas → Redirection (tabla de abajo).
16. Vacía la caché (plugin de caché y hosting).

## FASE 4 · Los días siguientes

17. **Search Console → Sitemaps**: envía `https://tutucamper.com/sitemap_index.xml`.
18. **Search Console → Inspección de URLs**: pega la portada, Tarifas y las 3 fichas, y pulsa "Solicitar indexación".
19. **Revisa los errores 404** cada pocos días durante 2 semanas: Redirection → "404". Si aparece una
    dirección antigua, redirígela a la página nueva más parecida.
20. **Google Business Profile**: comprueba que el enlace a la web y la dirección (C. del Jalón, 8, Málaga) son correctos.
21. A las 4-6 semanas, compara con los datos que apuntaste en el paso 3. Es normal que las posiciones
    se muevan un poco la primera semana y se estabilicen después.

---

## Tabla de direcciones

### Se quedan igual (sin redirección)
| Página | Dirección |
|---|---|
| Inicio | `/` |
| Nuestras campers (y resultados del buscador) | `/alquiler-de-campers/` |
| Camper Miami | `/camper-miami/` |
| Camper Capri | `/alquiler-camper-capri/` |
| Camper Ginevra | `/alquiler-camper-ginevra/` |
| Tarifas | `/tarifas/` |
| Creamos tu ruta | `/creamos-tu-ruta/` |
| Sobre nosotros | `/sobre-nosotros/` |
| Contacto | `/contacto/` |
| Condiciones de alquiler | `/condiciones-de-alquiler/` |
| Blog y **todos los artículos** | `/blog/` y cada artículo con su dirección actual |

### Nuevas
Ninguna: las preguntas frecuentes van dentro de Condiciones de alquiler (`/condiciones-de-alquiler/`).

### Redirecciones 301 (Herramientas → Redirection → Añadir nueva)
| Dirección antigua | Redirigir a | Por qué |
|---|---|---|
| `/nosotros/` | `/sobre-nosotros/` | Página duplicada |
| `/home-test/` | `/` | Página de pruebas |
| `/reservas1234/` | `/alquiler-de-campers/` | Página de pruebas |
| `/wpbc-booking/` | `/alquiler-de-campers/` | Resto de otro plugin de reservas (comprueba antes que no lo usas) |

### Se quedan, pero ocultas para Google (Yoast → Avanzado → "¿Permitir que los motores de búsqueda muestren esta página?" → No)
| Dirección | Por qué |
|---|---|
| `/gracias/` y `/reserva-confirmada/` | Las usa la reserva: no borrar |
| `/checkout/` | Puede usarla el pago: no borrar |
| `/search-result/` | Comprueba si la usa el buscador antes de tocarla |

### Si alguna vez cambias una dirección
Pon siempre la redirección 301 de la antigua a la nueva **el mismo día**. Nunca borres una página que
tenga visitas sin redirigirla.

---

## Enlaces: ¿ventana nueva o la misma?
- Páginas de tu web y reserva: **misma ventana**.
- Google Maps, reseñas de Google, Instagram: **ventana nueva** (en Elementor, en el enlace: "Abrir en una nueva ventana").
- WhatsApp y teléfono: da igual (abren la aplicación).
