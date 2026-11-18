"""Extrae el discurso del presentador (bloques ::: notes) de una presentación SOL a un guion independiente."""
import re
import sys
from pathlib import Path

src = Path(sys.argv[1])
text = src.read_text(encoding="utf-8")
title = re.search(r'^title:\s*"?(.*?)"?\s*$', text, re.M).group(1)
body = text.split("\n---\n", 1)[1] if text.startswith("---") else text

out = [f"# Discurso — {title}", "", f"Guion del presentador para `{src.name}` (una sección por diapositiva).", ""]
for n, block in enumerate(re.split(r"^## ", body, flags=re.M)[1:], start=1):
    head, _, rest = block.partition("\n")
    notes = re.search(r"^::: notes\n(.*?)^:::\s*$", rest, re.S | re.M)
    out += [f"## {n}. {head.strip()}", "", notes.group(1).strip() if notes else "_(sin discurso)_", ""]

dst = src.with_name(src.name.replace("presentacion_", "discurso_"))
dst.write_text("\n".join(out), encoding="utf-8")
print(dst, n)
