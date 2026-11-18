#!/usr/bin/env python3
"""Genera PPTX y HTML de la presentación de curva de calibración.

Uso::

    python construir.py

Entrada: ``curva_calibracion_incertidumbre.md`` junto a este archivo.
El PPTX reutiliza la plantilla y las alternativas Unicode de
``../entrega_revisada``; el HTML es autocontenido (MathML, sin CDN).
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENTREGA = HERE.parent / "entrega_revisada"
sys.path.insert(0, str(ENTREGA))
from compatibilidad import add_fallbacks  # noqa: E402

STEM = "curva_calibracion_incertidumbre"
MD = HERE / f"{STEM}.md"
TEMPLATE = ENTREGA / "plantilla_cursov2.pptx"
PANDOC_FROM = "markdown+tex_math_dollars+tex_math_single_backslash+fenced_divs"


def build_pptx() -> None:
    pptx = HERE / f"{STEM}.pptx"
    subprocess.run([
        "pandoc", str(MD), "-o", str(pptx), f"--from={PANDOC_FROM}",
        "--fail-if-warnings", "--to=pptx", "--slide-level=2",
        f"--reference-doc={TEMPLATE}", f"--resource-path={HERE}",
    ], check=True)
    count = add_fallbacks(pptx)
    print(f"Compatibilidad: {count} párrafos con ecuaciones y alternativa Unicode")
    print(f"Convertido: {pptx}")


def build_html() -> None:
    html = HERE / f"{STEM}.html"
    subprocess.run([
        "pandoc", str(MD), "-o", str(html), f"--from={PANDOC_FROM}",
        "--fail-if-warnings", "--to=html5", "--standalone", "--mathml",
        "--section-divs", "--embed-resources", f"--resource-path={HERE}",
        "--metadata", "lang=es",
        f"--include-in-header={HERE / 'html_estilo.html'}",
        f"--include-after-body={HERE / 'html_navegacion.html'}",
    ], check=True)
    print(f"Convertido: {html}")


def main() -> int:
    try:
        subprocess.run([sys.executable, str(HERE / "figuras.py")], check=True)
        build_pptx()
        build_html()
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
