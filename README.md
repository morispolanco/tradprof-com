# TRADPROF — exportación completa del sitio

Copia estática autónoma de https://trad-prof.onhercules.app/ (una sola página, con sus
anclas internas). No depende del servidor original: todo el contenido, los estilos, las
tipografías y las imágenes están en esta carpeta.

## Cómo verlo

- **Doble clic en `abrir-sitio.cmd`** → levanta un servidor local y abre el navegador en
  http://localhost:8787.
- No abrir `index.html` con doble clic directo: el navegador bloquea los módulos
  JavaScript en `file://`, y sin ellos no funcionan el acordeón de preguntas frecuentes,
  los diálogos, el menú móvil ni el formulario de cotización.

## Cómo publicarlo

Copie **todo el contenido** de esta carpeta (no la carpeta misma) a la raíz de cualquier
hosting estático: Netlify, Cloudflare Pages, Vercel, GitHub Pages, cPanel, un bucket S3…
No necesita Node, PHP ni base de datos.

## Estructura

```
index.html            página completa (HTML ya renderizado)
abrir-sitio.cmd       visor local para Windows (doble clic)
servir.py             servidor local mínimo + abre el navegador
assets/site.css       hoja de estilos del sitio
assets/fonts.css      @font-face de las dos familias tipográficas
assets/fonts/*.woff2  Cormorant Garamond y Source Sans 3 (17 archivos)
assets/*.js           aplicación React del original (para las interacciones)
images/               logos, icono de WhatsApp, fondo decorativo y favicon
images/cdn/           fotografías y logotipos de clientes
```

## Detalles técnicos de la copia

- Las rutas de CSS, tipografías, scripts e imágenes se reescribieron a rutas relativas;
  el HTML de origen se conservó íntegro (mismo marcado, mismo contenido).
- Las dos fotografías grandes usan `srcSet` con tres anchos (640/1080/1600) en AVIF,
  igual que en el original.
- Las constantes de assets dentro del bundle React (`/assets/index-….css` y
  `/_hercules/font/css2…`) se apuntaron a los archivos locales para que la
  hidratación no vuelva a pedir nada al servidor de origen.
- Se quitó el script de analítica de la plataforma (`@usehercules/analytics`): la copia
  no envía telemetría ni llama a ningún servidor externo. La insignia «Built with
  Hercules» del original se conserva como enlace.
- Los metadatos `og:url` y `og:image` siguen apuntando a `https://tradprof.com/`,
  que es el dominio canónico del negocio. Si publica esta copia en otro dominio,
  actualícelos en `index.html`.

## Qué sigue siendo externo (a propósito)

- WhatsApp `wa.me/50254171388` (botones y envío del formulario de cotización).
- Blog `tradprof.blogspot.com`, Google Forms del diplomado y de los talleres,
  sitio del diplomado en Google Sites, redes sociales y correo `julio@tradprof.com`.
- Insignia «Built with Hercules» del original.

## Observaciones sobre el sitio original (no se corrigieron)

1. El botón «Solicite cotización para interpretación» apunta a un marcador sin reemplazar:
   `[PEGAR_AQUÍ_URL_FORMULARIO_INTERPRETACIÓN]`.
2. El enlace telefónico del pie quedó enmascarado: `tel:+502****1388`.

Ambos se heredaron tal cual para que la copia sea fiel; conviene arreglarlos en el
original (Hercules) y volver a exportar.

Exportado el 13 de diciembre de 2026 · 51 archivos · ~2.8 MB
