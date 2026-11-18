#!/usr/bin/env python3
"""Genera una captura PNG de un rango de una hoja del libro FO-AM-132-02.

Dibuja el rango con encabezados de fila/columna al estilo Excel, usando los
valores calculados guardados en el archivo, resalta las celdas indicadas y
muestra debajo la fórmula de cada celda resaltada.

Uso:
  .venv_capturas/bin/python reportes/capturas/captura_rango.py \
      --xlsx "FO-AM-132-02 ... (CO) - 9MJV3D5A.xlsx" \
      --hoja "5. INCERTIDUMBRE" --rango T97:U105 \
      --resaltar T104 --nota "T104 suma linealmente; debe combinarse en cuadratura" \
      --salida reportes/capturas/CO/CO_01_suma_lineal.png
"""
import argparse
import datetime as dt
import html
import os
import subprocess
import sys
import tempfile

import openpyxl
from openpyxl.utils import get_column_letter, range_boundaries
from openpyxl.utils.cell import coordinate_from_string, column_index_from_string

ANONIMOS = []  # textos a ocultar (se completan con --anonimizar)


def expandir(celdas):
    out = set()
    for c in celdas:
        for parte in c.split(","):
            parte = parte.strip()
            if not parte:
                continue
            if ":" in parte:
                c1, r1, c2, r2 = range_boundaries(parte)
                for r in range(r1, r2 + 1):
                    for col in range(c1, c2 + 1):
                        out.add(f"{get_column_letter(col)}{r}")
            else:
                out.add(parte.upper())
    return out


def formatear(v, fmt):
    if v is None:
        return ""
    if isinstance(v, (dt.datetime, dt.date)):
        return v.strftime("%d/%m/%Y")
    if isinstance(v, bool):
        return "VERDADERO" if v else "FALSO"
    if isinstance(v, (int, float)):
        fmt = fmt or "General"
        pct = "%" in fmt
        x = v * 100 if pct else v
        dec = None
        if "." in fmt:
            seccion = fmt.split(";")[0]
            tras = seccion.split(".")[1]
            dec = sum(1 for ch in tras if ch in "0#")
        elif fmt not in ("General", "@") and "0" in fmt:
            dec = 0
        s = f"{x:.{dec}f}" if dec is not None else f"{x:.10g}"
        s = s.replace(".", ",")
        return s + ("%" if pct else "")
    s = str(v)
    for a in ANONIMOS:
        s = s.replace(a, "▇" * min(len(a), 8))
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--xlsx", required=True)
    ap.add_argument("--hoja", required=True)
    ap.add_argument("--rango", required=True)
    ap.add_argument("--resaltar", nargs="*", default=[], help="celdas o rangos con error (rojo)")
    ap.add_argument("--contexto", nargs="*", default=[], help="celdas de referencia (amarillo)")
    ap.add_argument("--nota", default="", help="texto explicativo bajo la captura")
    ap.add_argument("--titulo", default="")
    ap.add_argument("--anonimizar", nargs="*", default=[])
    ap.add_argument("--salida", required=True)
    ap.add_argument("--ancho", type=int, default=0, help="ancho px de la ventana (0=auto)")
    a = ap.parse_args()
    ANONIMOS.extend(a.anonimizar)

    wb_v = openpyxl.load_workbook(a.xlsx, data_only=True)
    wb_f = openpyxl.load_workbook(a.xlsx, data_only=False)
    if a.hoja not in wb_v.sheetnames:
        sys.exit(f"Hoja no encontrada: {a.hoja!r}. Disponibles: {wb_v.sheetnames}")
    ws_v, ws_f = wb_v[a.hoja], wb_f[a.hoja]
    c1, r1, c2, r2 = range_boundaries(a.rango)
    rojo, amarillo = expandir(a.resaltar), expandir(a.contexto)

    # celdas combinadas que empiezan dentro del rango
    tapadas, spans = set(), {}
    for mr in ws_f.merged_cells.ranges:
        if mr.min_row > r2 or mr.max_row < r1 or mr.min_col > c2 or mr.max_col < c1:
            continue
        rr1, cc1 = max(mr.min_row, r1), max(mr.min_col, c1)
        rr2, cc2 = min(mr.max_row, r2), min(mr.max_col, c2)
        spans[(rr1, cc1)] = (rr2 - rr1 + 1, cc2 - cc1 + 1)
        for r in range(rr1, rr2 + 1):
            for c in range(cc1, cc2 + 1):
                if (r, c) != (rr1, cc1):
                    tapadas.add((r, c))

    filas = []
    cab = "<th class='esq'></th>" + "".join(
        f"<th>{get_column_letter(c)}</th>" for c in range(c1, c2 + 1))
    filas.append(f"<tr>{cab}</tr>")
    for r in range(r1, r2 + 1):
        tds = [f"<th class='fila'>{r}</th>"]
        for c in range(c1, c2 + 1):
            if (r, c) in tapadas:
                continue
            ref = f"{get_column_letter(c)}{r}"
            celda_v, celda_f = ws_v.cell(r, c), ws_f.cell(r, c)
            texto = formatear(celda_v.value, celda_f.number_format)
            clases = []
            if ref in rojo:
                clases.append("err")
            elif ref in amarillo:
                clases.append("ctx")
            if isinstance(celda_v.value, (int, float)):
                clases.append("num")
            if celda_f.font is not None and celda_f.font.b:
                clases.append("b")
            span = ""
            if (r, c) in spans:
                rs, cs = spans[(r, c)]
                span = f" rowspan={rs} colspan={cs}"
            tds.append(f"<td class='{' '.join(clases)}'{span}>{html.escape(texto)}</td>")
        filas.append("<tr>" + "".join(tds) + "</tr>")

    def clave(ref):
        col, row = coordinate_from_string(ref)
        return (row, column_index_from_string(col))

    formulas = []
    for ref in sorted(rojo | amarillo, key=clave):
        f = ws_f[ref].value
        v = formatear(ws_v[ref].value, ws_f[ref].number_format)
        tipo = "err" if ref in rojo else "ctx"
        contenido = html.escape(str(f)) if isinstance(f, str) and f.startswith("=") else \
            "<i>valor fijo (sin fórmula)</i>"
        formulas.append(f"<div class='fx {tipo}'><b>{ref}</b> <span class='fxi'>fx</span> "
                        f"<code>{contenido}</code> <span class='val'>→ {html.escape(v)}</span></div>")

    titulo = a.titulo or f"{os.path.basename(a.xlsx)} · hoja «{a.hoja}» · {a.rango}"
    doc = f"""<!doctype html><html><head><meta charset='utf-8'><style>
body{{font-family:Calibri,'Carlito','Liberation Sans',Arial,sans-serif;margin:0;padding:14px;background:#fff;color:#111;display:inline-block}}
.tit{{font-size:13px;color:#333;margin-bottom:6px}}
table{{border-collapse:collapse;font-size:12px}}
th{{background:#e9ecef;color:#555;font-weight:normal;border:1px solid #c8c8c8;padding:2px 6px;min-width:22px}}
th.fila{{text-align:right}}
td{{border:1px solid #d9d9d9;padding:2px 6px;white-space:nowrap;max-width:260px;overflow:hidden;text-overflow:ellipsis}}
td.num{{text-align:right}} td.b{{font-weight:bold}}
td.err{{background:#ffd6d6;outline:2px solid #d00000;outline-offset:-2px;font-weight:bold;color:#900}}
td.ctx{{background:#fff4c2;outline:1px dashed #b38f00;outline-offset:-1px}}
.fx{{font-size:12px;margin-top:5px;padding:3px 6px;border-left:4px solid #d00000;background:#fafafa}}
.fx.ctx{{border-left-color:#b38f00}}
.fxi{{font-style:italic;color:#666;margin:0 4px}} code{{font-family:Consolas,'DejaVu Sans Mono',monospace}}
.val{{color:#555}}
.nota{{margin-top:8px;font-size:13px;padding:6px 8px;background:#fff0f0;border:1px solid #f0b0b0;max-width:900px}}
</style></head><body>
<div class='tit'>{html.escape(titulo)}</div>
<table>{''.join(filas)}</table>
{''.join(formulas)}
{f"<div class='nota'>⚠ {html.escape(a.nota)}</div>" if a.nota else ''}
</body></html>"""

    os.makedirs(os.path.dirname(os.path.abspath(a.salida)), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        ruta = os.path.join(tmp, "c.html")
        with open(ruta, "w", encoding="utf-8") as fh:
            fh.write(doc)
        ancho = a.ancho or max(700, 60 + 95 * (c2 - c1 + 1))
        # alto holgado: el texto largo de las fórmulas se envuelve en varias líneas; -trim recorta el sobrante
        alto = 1200 + 22 * (r2 - r1 + 1) + 200 * len(formulas)
        crudo = os.path.join(tmp, "c.png")
        subprocess.run(["chromium", "--headless", "--disable-gpu", "--no-sandbox",
                        "--hide-scrollbars", f"--window-size={ancho},{alto}",
                        f"--screenshot={crudo}", f"file://{ruta}"],
                       check=True, capture_output=True)
        # recorta el blanco sobrante
        subprocess.run(["magick", crudo, "-trim", "-bordercolor", "white", "-border", "12",
                        a.salida], check=True)
    print(a.salida)


if __name__ == "__main__":
    main()
