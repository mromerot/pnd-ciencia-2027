"""Cuenta términos de CTeI por eje en el texto de las Bases del PND 2026-2030.

Uso: python3 conteos_ctei.py <bases-pnd-2026-2030-2026-11-13.pdf>
Requiere pdftotext (poppler). Escribe terminos_por_eje.json junto a este archivo.
El PDF está en https://dnp.gov.co/plan-nacional-desarrollo/pnd-2026-2030/
"""
import json, re, subprocess, sys, unicodedata
from pathlib import Path

txt = subprocess.run(["pdftotext", "-layout", sys.argv[1], "-"], capture_output=True, text=True, check=True).stdout
pag = [re.sub(r"\s+", " ", unicodedata.normalize("NFKC", p)) for p in txt.split("\f")]
# Rangos de páginas del PDF (incluyen la bibliografía de cada eje)
EJES = {"V": (9, 98), "1": (99, 144), "2": (145, 172), "3": (173, 230), "4": (231, 316),
        "5": (317, 402), "6": (403, 444), "7": (445, 496)}
KW = {"IA": r"inteligencia artificial", "datos abiertos": r"datos abiertos", "prospectiva": r"prospectiva",
      "vigilancia tecnol": r"vigilancia tecnol", "evidencia": r"evidencia", "espacial/satelital": r"espacial|satelital",
      "apropiación social": r"apropiaci[oó]n social", "bioeconomía": r"bioeconom",
      "propiedad intelectual": r"propiedad intelectual",
      "regalías CTeI": r"asignaci[oó]n (para (la )?)?(inversi[oó]n en )?ciencia|SGR-CTeI",
      "MinCiencias": r"Ministerio de Ciencia|MinCiencias", "científic": r"cient[ií]fic",
      "base científica y tec": r"base cient[ií]fica", "ciencia abierta": r"ciencia abierta",
      "CODECTI": r"CODECTI", "investigador": r"investigador"}
res = {e: {k: len(re.findall(v, " ".join(pag[a - 1:b]), re.I)) for k, v in KW.items()} for e, (a, b) in EJES.items()}
Path(__file__).with_name("terminos_por_eje.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
