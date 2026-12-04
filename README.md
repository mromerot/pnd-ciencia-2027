# PND 2026-2030 y ciencia y tecnología

Tablero en HTML puro sobre las *Bases del Plan Nacional de Desarrollo 2026-2030. Colombia, la Patria Milagro* (DNP, versión del 13 de noviembre de 2026) y el lugar que ocupan en ellas la ciencia, la tecnología y la innovación.

**Sitio:** <https://mromerot.github.io/pnd-ciencia-2027/>

## Secciones

1. **Plan Nacional de Desarrollo (PND).** Estructura del documento y los ocho resúmenes visuales (general y ejes 1 a 7) del artículo [«Plan Nacional de Desarrollo 2026-2030»](https://mromerot.github.io/web/grd/politica-publica/plan-nacional-desarrollo.html) de MR-Web. Una barra encima del tablero cambia de eje.
2. **PND y ciencia y tecnología.** Ocho tableros, uno por pregunta: dónde está la CTeI, metas, territorio, instrumentos, financiación, riesgo y reconstrucción, vacíos y preguntas clave para quienes deciden y para la academia.
3. En preparación.

## Construir

```bash
python3 construir.py        # genera index.html desde src/plantilla.html
```

- `src/plantilla.html`: página, estilos y gráficos (SVG con JavaScript, sin librerías).
- `src/tableros/`: los resúmenes visuales copiados de MR-Web (`grd/politica-publica/_pnd-rv-*.html`). No se editan aquí: se regeneran en MR-Web y se vuelven a copiar.
- `data/pnd_estructura.json`: segmentación del PDF (MR-Web, `grd/data/pnd/`).
- `data/terminos_por_eje.json`: conteos de términos de CTeI por eje, generados con `data/conteos_ctei.py` a partir del PDF oficial.

## Fuente

Bases del PND 2026-2030 en el [sitio del DNP](https://dnp.gov.co/plan-nacional-desarrollo/pnd-2026-2030/). Las páginas citadas son las del PDF (496 páginas).

El análisis lo hizo Mauricio Romero Torres con apoyo de IA (Claude) el 4 de diciembre de 2026. Las etiquetas *documentado*, *inferido* y *propuesta* separan lo que dice el documento de la interpretación del autor. Requiere revisión humana.
