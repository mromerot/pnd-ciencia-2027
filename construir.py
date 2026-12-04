"""Construye index.html a partir de src/plantilla.html.

Incrusta los 8 resúmenes visuales del artículo de MR-Web (src/tableros/),
los conteos de términos por eje (data/terminos_por_eje.json) y las
10 estrategias con más menciones de CTeI (data/pnd_estructura.json).

Uso: python3 construir.py
"""
import json
from pathlib import Path

R = Path(__file__).parent
s = (R / "src/plantilla.html").read_text(encoding="utf-8")

rv = {}
for k in ["general", "1", "2", "3", "4", "5", "6", "7"]:
    nombre = "_pnd-rv-general.html" if k == "general" else f"_pnd-rv-eje-{k}.html"
    rv[k] = (R / "src/tableros" / nombre).read_text(encoding="utf-8")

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
