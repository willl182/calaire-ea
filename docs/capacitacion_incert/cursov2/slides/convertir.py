#!/usr/bin/env python3
"""Convierte los slides Markdown del cursov2 a PowerPoint con Pandoc.

Uso (desde cualquier directorio)::

    python /ruta/al/proyecto/docs/capacitacion_incert/cursov2/slides/convertir.py

El script busca sus entradas junto a este archivo y escribe los dos ``.pptx``
en la misma carpeta. ``--init-template`` crea/actualiza la plantilla a partir
de la plantilla oficial de Pandoc. No requiere paquetes de Python externos.
"""

from __future__ import annotations

import argparse
import io
import re
import subprocess
import sys
import zipfile
from pathlib import Path

SLIDES = Path(__file__).resolve().parent
TEMPLATE = SLIDES / "plantilla_cursov2.pptx"
JOBS = (
    (SLIDES / "M1_trazabilidad_slides.md", SLIDES / "M1_trazabilidad_slides.pptx"),
    (SLIDES / "M2_modelo_medicion_slides.md", SLIDES / "M2_modelo_medicion_slides.pptx"),
)


def pandoc_template() -> bytes:
    """Obtiene la plantilla binaria oficial sin usar ``-o`` (stdout es binario)."""
    return subprocess.check_output(
        ["pandoc", "--print-default-data-file", "reference.pptx"]
    )


def _xml_bytes(data: bytes, *, title_size: str = "3200", body_size: str = "2400") -> bytes:
    """Ajusta tipografía y tamaño en XML DrawingML conservando el paquete."""
    # El XML de PowerPoint es suficientemente regular para esta sustitución y
    # así evitamos depender de lxml. La plantilla mantiene sus namespaces.
    text = data.decode("utf-8")
    text = re.sub(r'typeface="[^"]+"', 'typeface="Liberation Sans"', text)
    # Todos los runs de contenido reciben 24 pt; los que están dentro de una
    # forma cuyo placeholder es title/ctrTitle reciben 32 pt.
    text = re.sub(r'(<a:(?:rPr|defRPr|endParaRPr)\b[^>]*?)sz="\d+"',
                  rf'\1sz="{body_size}"', text)
    def title_shape(match: re.Match[str]) -> str:
        chunk = match.group(0)
        return re.sub(r'(<a:(?:rPr|defRPr|endParaRPr)\b[^>]*?)sz="\d+"',
                      rf'\1sz="{title_size}"', chunk)
    text = re.sub(
        r'<p:sp>.*?<p:ph[^>]+type="(?:title|ctrTitle)".*?</p:sp>',
        title_shape, text, flags=re.DOTALL,
    )
    # Los tamaños predeterminados viven en txStyles (no dentro del
    # placeholder), por lo que se ajustan explícitamente por estilo.
    text = re.sub(
        r'(<p:titleStyle>.*?<a:defRPr\b[^>]*?)sz="\d+"',
        rf'\1sz="{title_size}"', text, flags=re.DOTALL,
    )
    text = re.sub(
        r'(<p:bodyStyle>.*?<a:defRPr\b[^>]*?)sz="\d+"',
        rf'\1sz="{body_size}"', text, flags=re.DOTALL,
    )
    return text.encode("utf-8")


def customize_template(source: bytes) -> bytes:
    """Devuelve una plantilla 16:9 clara, sobria y con Liberation Sans."""
    out = io.BytesIO()
    with zipfile.ZipFile(io.BytesIO(source), "r") as zin, zipfile.ZipFile(
        out, "w", compression=zipfile.ZIP_DEFLATED
    ) as zout:
        for item in zin.infolist():
            payload = zin.read(item.filename)
            if item.filename == "ppt/theme/theme1.xml":
                payload = _xml_bytes(payload)
            elif item.filename.startswith("ppt/slideLayouts/") or item.filename.startswith("ppt/slideMasters/"):
                payload = _xml_bytes(payload)
            zout.writestr(item, payload)
    return out.getvalue()


def init_template() -> None:
    TEMPLATE.write_bytes(customize_template(pandoc_template()))
    print(f"Plantilla creada: {TEMPLATE}")


def convert(md: Path, pptx: Path) -> None:
    if not md.exists():
        raise FileNotFoundError(md)
    if not TEMPLATE.exists():
        init_template()
    command = [
        "pandoc", str(md), "-o", str(pptx),
        "--from=markdown+tex_math_dollars+tex_math_single_backslash+fenced_divs",
        "--to=pptx", "--slide-level=2", f"--reference-doc={TEMPLATE}",
    ]
    subprocess.run(command, check=True)
    print(f"Convertido: {pptx}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--init-template", action="store_true", help="solo crear la plantilla")
    args = parser.parse_args()
    try:
        if args.init_template:
            init_template()
        else:
            for md, pptx in JOBS:
                convert(md, pptx)
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
