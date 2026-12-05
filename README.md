# PND 2026-2030 y ciencia y tecnología

Tablero en HTML puro sobre las *Bases del Plan Nacional de Desarrollo 2026-2030. Colombia, la Patria Milagro* (DNP, versión del 13 de noviembre de 2026) y el lugar que ocupan en ellas la ciencia, la tecnología y la innovación.

**Sitio:** <https://mromerot.github.io/pnd-ciencia-2027/>

## Secciones

1. **Plan Nacional de Desarrollo (PND).** Estructura del documento y ocho resúmenes visuales (general y ejes 1 a 7). Una barra encima del tablero cambia de eje.
2. **PND y ciencia y tecnología.** Ocho tableros, uno por pregunta: dónde está la CTeI, metas, territorio, instrumentos, financiación, riesgo y reconstrucción, vacíos y preguntas clave para quienes deciden y para la academia.
3. En preparación.

## Construir

```bash
python3 construir.py        # genera index.html desde src/plantilla.html
```

- `src/plantilla.html`: página, estilos y gráficos (SVG con JavaScript, sin librerías).
- `src/tableros/`: los resúmenes visuales por eje. `construir.py` les quita los enlaces externos y el recuadro de lectura.
- `data/pnd_estructura.json`: segmentación del PDF en ejes, temas y estrategias a partir del índice.
- `data/terminos_por_eje.json`: conteos de términos de CTeI por eje, generados con `data/conteos_ctei.py` a partir del PDF oficial.

## Fuente

Bases del PND 2026-2030 en el [sitio del DNP](https://dnp.gov.co/plan-nacional-desarrollo/pnd-2026-2030/). Las páginas citadas son las del PDF (496 páginas).

El análisis lo hizo Mauricio Romero Torres con apoyo de IA (Claude) el 4 de diciembre de 2026. Las etiquetas *documentado*, *inferido* y *propuesta* separan lo que dice el documento de la interpretación del autor. Requiere revisión humana.

## Replícame

Este prompt sirve para construir un tablero igual a este, sobre este documento o sobre otro tema. Cópialo en un asistente de IA con acceso a archivos y a terminal (por ejemplo, Claude Code), cambia los valores entre `{llaves}` y adjunta o enlaza el documento fuente.

El método de análisis (estructura del documento, conteos, etiquetas de evidencia, resúmenes visuales por eje) viene de los artículos de [MR-Web](https://mromerot.github.io/web/), el sitio de Mauricio Romero Torres. El ejemplo completo es el artículo [«Plan Nacional de Desarrollo 2026-2030»](https://mromerot.github.io/web/grd/politica-publica/plan-nacional-desarrollo.html), del que salen los resúmenes visuales de la sección 1.

````text
ROL
Eres analista de política pública y desarrollador front-end. Vas a construir un tablero web
en HTML puro (un solo index.html, sin frameworks ni librerías externas) que analice un
documento largo y lo publique en GitHub Pages.

DATOS DE ENTRADA
- Tema del tablero: {TEMA}  (ej.: «El PND 2026-2030 y la ciencia y la tecnología»)
- Documento fuente: {DOCUMENTO}  (título, entidad, versión, fecha, número de páginas y URL oficial del PDF)
- Unidades del documento: {UNIDADES}  (ej.: «7 ejes → 30 temas → 123 estrategias → iniciativas»)
- Tema transversal que se analiza a fondo: {TRANSVERSAL}  (ej.: «ciencia, tecnología e innovación (CTeI)»)
- Público: {PUBLICO}  (ej.: «quienes toman decisiones y la academia»)
- Repositorio: {USUARIO}/{REPO} en GitHub; sitio: https://{USUARIO}.github.io/{REPO}/
- Idioma de todo el contenido: {IDIOMA}  (por defecto, español)
- Referencia de método y estilo de los resúmenes visuales: https://mromerot.github.io/web/
  (ejemplo: https://mromerot.github.io/web/grd/politica-publica/plan-nacional-desarrollo.html)

PASO 1. LEER Y MEDIR EL DOCUMENTO
1. Descarga el PDF oficial. Si el servidor tiene un certificado incompleto, agrega el
   certificado intermedio (URL «CA Issuers» del certificado del servidor) a un bundle y usa
   --cacert. No desactives la verificación TLS.
2. Extrae el texto con pdftotext -layout. Normaliza con Unicode NFKC antes de contar: los
   PDF traen ligaduras («ﬁ») que rompen las búsquedas.
3. Segmenta el documento a partir de su índice en unidades con página inicial y final.
   Guarda la estructura en data/estructura.json (id, nivel, título, páginas, palabras,
   menciones por tema), sin el texto completo.
4. Lee completas las secciones donde está {TRANSVERSAL}. Anota cada cifra con su página.
5. Cuenta términos clave por unidad con expresiones regulares, sin distinguir mayúsculas ni
   tildes. Guarda el script (data/conteos.py) y su salida (data/terminos.json) para que el
   conteo sea reproducible. Di si el conteo incluye o no la bibliografía.

REGLAS DE CONTENIDO
- No inventes cifras, fuentes, siglas ni páginas. Toda cifra lleva la página del PDF.
- Marca cada afirmación con una etiqueta: «documentado» (lo dice el documento), «inferido»
  (interpretación del autor) o «propuesta» (idea propia). Una propuesta nunca se presenta
  como algo que el documento pide.
- Si algo no aparece en el documento, dilo con el conteo (ej.: «cero menciones de ciencia abierta»).
- Escribe en un lenguaje claro: frases cortas, voz activa, sin jerga innecesaria.
- Incluye, debajo de la introducción, un aviso visible: el tablero es un análisis
  independiente, no es un recurso oficial y no debe usarse como fuente única para tomar
  decisiones; prevalece el texto oficial, con un enlace a él.
- No enlaces sitios personales dentro del tablero salvo que se pida. Las fuentes enlazan al
  documento oficial.

PASO 2. ESTRUCTURA DEL TABLERO
Estilo «vidrio» (glassmorphism), cálido y luminoso:
- Fondo: degradados radiales en tonos tierra y arena, más manchas desenfocadas fijas
  (position:fixed) que imitan una foto fuera de foco.
- Paneles translúcidos: fondo blanco al 30-78 %, borde blanco semitransparente,
  backdrop-filter: blur(18-26px), esquinas de 18 a 34 px, sombra suave.
- Tipografía sin serifa, títulos grandes (hasta 62 px) y cifras grandes con tabular-nums.
- Acento turquesa (#0e8f84) y naranja (#e0702c) para comparar dos series. Valida que el par
  se distinga con daltonismo. Gris neutro para «resto» o «visión».
Elementos fijos:
1. Barra superior en forma de píldora: iniciales del autor, título corto, una píldora con
   los datos del documento (título, versión, páginas) y un botón redondo al documento oficial.
2. Barra lateral vertical en píldora (horizontal en móvil): arriba, el ícono de GitHub que
   abre el repositorio; un separador; tres botones redondos de sección con número y
   tooltip. El botón activo es blanco. La tercera sección puede quedar «en preparación».
3. Panel principal de vidrio con una vista por sección.
4. Barra flotante inferior (dock) con anclas de la vista activa y un botón «+» que cambia de sección.

SECCIÓN 1: EL DOCUMENTO
- Título, introducción y el aviso de análisis independiente.
- Una franja de tres tarjetas: (a) estructura, con la cifra principal y mini tarjetas por
  nivel; (b) una cuadrícula 2×2 de cifras, la primera destacada en turquesa; (c) un gráfico de
  barras de unidades por nivel, con la opción «Ver como tabla».
- Tableros por unidad: una barra de pestañas (General, 1, 2, 3…) ENCIMA de un cuadrado que
  muestra el resumen visual de la unidad elegida. Si los resúmenes son fragmentos HTML con
  sus propios estilos y scripts, incrústalos en un iframe con srcdoc (el desplegable abierto
  y el encabezado oculto) y ajusta su altura con ResizeObserver.
- La vista general no destaca el tema transversal ni otros temas específicos; eso va en su unidad.
- Al final, «Cómo está organizado el documento»: las partes del documento en bloques
  proporcionales a sus páginas; una escalera de niveles (cantidad en plural, cómo los nombra
  el documento, qué es en términos de planeación y un ejemplo real); lo que el documento NO
  es, en tarjetas numeradas; y un ejemplo de lectura de una numeración (5 → 5.1 → 5.1.1 → iniciativa).

SECCIÓN 2: EL DOCUMENTO Y {TRANSVERSAL}
- Una franja de cifras clave: meta principal con un gráfico de brecha (hoy, meta, aspiración,
  referente internacional); cuatro cifras de diagnóstico; menciones del tema por unidad.
- De 6 a 8 tableros, uno por pregunta, con la barra de pestañas encima del cuadrado. Cada
  tablero empieza con la pregunta y una respuesta corta resaltada, y sigue con gráficos,
  tablas y cajas de lectura. Preguntas sugeridas:
  1. ¿Dónde está el tema en el documento y con qué justificación?
  2. ¿Qué metas fija y qué tan lejos está?
  3. ¿Dónde están las capacidades y quién queda por fuera (territorio)?
  4. ¿Con qué instrumentos y quién los lidera? (tabla: iniciativa, quién lidera, qué propone, qué es nuevo)
  5. ¿Cómo se financia y qué riesgos hay?
  6. ¿Cómo se cruza con otro tema prioritario? Incluye una tabla de dos columnas:
     «Brecha (con dato y página)» | «Línea de investigación o acción», marcada como propuesta.
  7. ¿Qué no está? Mapa de calor de términos × unidades, con los ceros resaltados.
  8. Preguntas clave para {PUBLICO}: tarjetas con «Qué dice el documento» y «Qué vigilar».
- Pie de fuentes: documento oficial, método de conteo, significado de las etiquetas, fecha
  del análisis y uso de IA.

GRÁFICOS
- SVG dibujado con JavaScript propio. Barras finas con puntas redondeadas de 4 px, etiquetas
  directas, un solo eje (nunca dos escalas), cuadrícula tenue.
- Tooltip al pasar el mouse en cada barra o celda, y la opción «Ver como tabla» en cada gráfico.
- Si un valor es «menos de X», dibújalo con trama rayada y etiqueta «< X», no como un valor exacto.

PASO 3. CÓDIGO Y CONSTRUCCIÓN
- src/plantilla.html con marcadores (/*__DATOS__*/) y construir.py, que inyecta los JSON y
  los fragmentos HTML y escribe index.html. Las adaptaciones de los fragmentos (quitar
  enlaces o recuadros) se hacen en construir.py con comprobaciones (assert), nunca a mano.
- Escapa «</» como «<\/» al incrustar HTML dentro de <script>.
- Archivos: index.html, construir.py, src/, data/, README.md, .nojekyll y un .gitignore
  sin PDF, .DS_Store ni cachés.

PASO 4. PRUEBAS
- Sirve el sitio con python3 -m http.server y pruébalo con Playwright en Chrome a 1440 px y
  a 390 px: sin errores de JavaScript, sin desborde horizontal, con todas las pestañas y los
  tableros funcionando. Toma capturas y revísalas antes de entregar.
- Abre una vista previa local para el usuario antes de publicar.

PASO 5. PUBLICAR (solo cuando el usuario lo pida)
- git init, commit en main, crea el repositorio público {USUARIO}/{REPO} con gh, haz push
  y activa GitHub Pages desde main (carpeta raíz).
- Verifica que la ejecución «pages build and deployment» termine bien y que el sitio
  responda con el contenido nuevo.

ENTREGA
Resume en pocas líneas qué se construyó, la URL, qué se verificó y qué queda pendiente.
````
