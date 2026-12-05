"""Construye index.html a partir de src/plantilla.html.

Incrusta los 8 resúmenes visuales (src/tableros/),
los conteos de términos por eje (data/terminos_por_eje.json) y las
10 estrategias con más menciones de CTeI (data/pnd_estructura.json).

Uso: python3 construir.py
"""
import json
import re
from pathlib import Path

R = Path(__file__).parent
s = (R / "src/plantilla.html").read_text(encoding="utf-8")

rv = {}
for k in ["general", "1", "2", "3", "4", "5", "6", "7"]:
    nombre = "_pnd-rv-general.html" if k == "general" else f"_pnd-rv-eje-{k}.html"
    rv[k] = (R / "src/tableros" / nombre).read_text(encoding="utf-8")

def quitar_div(html, apertura):
    """Quita el <div> que empieza con `apertura`, con todo su contenido."""
    i = html.find(apertura)
    assert i >= 0, apertura
    nivel = 0
    for m in re.finditer(r"<div\b|</div>", html[i:]):
        nivel += -1 if m.group(0) == "</div>" else 1
        if nivel == 0:
            return html[:i] + html[i + m.end():]
    raise ValueError("div sin cerrar")

# El recuadro «Cómo leer este artículo» remite a otro documento; aquí sobra.
# Los scripts del tablero no lo usan (solo animan las cajas numeradas).
# Sin enlaces a otros sitios: se quitan los «Ir a la sección →» y la remisión a la nota de método.
for k in rv:
    rv[k] = rv[k].replace('<a class="ir" href="#${c.a}">Ir a la sección →</a>', "")
    rv[k] = rv[k].replace("conteos automáticos (ver la nota de método).", "conteos automáticos.")
    rv[k] = rv[k].replace(" (MR-Web).", ".")
# Visión general sin énfasis en desastres (eso está en el tablero del eje 7).
def cambiar(html, viejo, nuevo):
    assert viejo in html, viejo[:70]
    return html.replace(viejo, nuevo)

g = rv["general"]
g = cambiar(g, "Siete ejes, 30 temas y 123 estrategias; los desastres se concentran en el eje 7",
            "Siete ejes, 30 temas y 123 estrategias")
i = g.find('{"n": "Desastres"')
j = g.find(']]}, ', i)
assert i >= 0 and j > i
g = g[:i] + g[j + len(']]}, '):]
g = cambiar(g, '"Ejemplo: «Sistema Nacional de Información para la Gestión del Riesgo de Desastres» (7.4.1)"',
            '"Ejemplo: «Plan Nacional de Educación Inicial» (2.1.3)"')
g = cambiar(g, '"col": "#d8572a"', '"col": "#0279b0"')
rv["general"] = g

rv["general"] = quitar_div(rv["general"], '<div class="gr" style="margin-top:10px"><div class="tl ac" data-i="a">')
assert "desastre" not in rv["general"].lower()

kw = json.loads((R / "data/terminos_por_eje.json").read_text(encoding="utf-8"))
est = [x for x in json.loads((R / "data/pnd_estructura.json").read_text(encoding="utf-8")) if x["nivel"] == "estrategia"]
top = [{"id": x["id"], "t": x["titulo"], "m": x["menciones_ctei"], "p": x["palabras"]}
       for x in sorted(est, key=lambda x: -x["menciones_ctei"])[:10]]

def js(o):
    # evita que un </script> dentro de los fragmentos cierre el bloque
    return json.dumps(o, ensure_ascii=False).replace("</", "<\\/")

for ph, val in [("/*__RV__*/", rv), ("/*__KW__*/", kw), ("/*__TOP__*/", top)]:
    assert ph in s, ph
    s = s.replace(ph, js(val))

(R / "index.html").write_text(s, encoding="utf-8")
print(f"index.html: {len(s)/1024:.0f} KB")
