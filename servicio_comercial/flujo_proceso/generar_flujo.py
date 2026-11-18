"""Genera el flujograma del servicio comercial CALAIRE-EA (HTML con SVG).

Uso: python3 generar_flujo.py  ->  flujo_servicio_comercial.html
Luego exportar PDF/PNG con chromium headless (ver README en mapa_viaje.md).
"""
import base64
from pathlib import Path

AQUI = Path(__file__).parent
W, H = 1640, 830
BW, BH = 170, 60          # caja estándar
DW, DH = 120, 100         # rombo de decisión

# Carriles: (nombre, y0, y1, color)
LANES = [
    ("Cliente", 60, 300, "#eaf2fb"),
    ("Gestión del\nservicio", 300, 640, "#eef7ee"),
    ("Proceso\ntécnico\n(SGC)", 640, 820, "#f3f1f8"),
]
# Fases: (nombre, x centro)
PHASES = [
    ("1. Promoción", 200), ("2. Cotización", 420), ("3. Contratación", 640),
    ("4. Pago y confirmación", 860), ("5. Prestación", 1080),
    ("6. Entrega", 1300), ("7. Cierre y renovación", 1520),
]

# id: (tipo, x, y, texto)
N = {
    "pub":  ("start", 200, 400, "Publicación de la oferta\nCS-02 · CS-03"),
    "int":  ("box",   200, 180, "Expresión de interés\nCS-05"),
    "reg":  ("box",   420, 520, "Registro de la oportunidad\nCS-10 Rastreador"),
    "cot":  ("box",   420, 380, "Cotización\nCS-06"),
    "acp":  ("dec",   420, 200, "¿Acepta la\ncotización?"),
    "fin1": ("end",   420, 88,  "Oportunidad cerrada"),
    "ins":  ("box",   640, 180, "Inscripción y términos\nCS-07 · CS-08"),
    "rev":  ("box",   640, 380, "Revisión del contrato\nCS-09"),
    "cup":  ("dec",   640, 510, "¿Cupo y\ncondiciones?"),
    "rech": ("end",   640, 604, "Rechazo o lista de espera · CS-11"),
    "oc":   ("box",   860, 180, "Orden de compra\no pago"),
    "fac":  ("box",   860, 380, "Facturación"),
    "conf": ("box",   860, 510, "Confirmación e\nincorporación · CS-11"),
    "via":  ("dec",  1080, 380, "¿Ronda\nviable?"),
    "can":  ("alert",1080, 560, "Cancelación y\nreembolso · CS-12"),
    "eje":  ("sub",  1080, 730, "Ejecución de la ronda\ncon el participante"),
    "inf":  ("sub",  1300, 730, "Emisión del informe\nde resultados"),
    "ent":  ("box",  1300, 440, "Entrega del informe y\ndeclaración · CS-13"),
    "cnf":  ("dec",  1300, 200, "¿Conforme?"),
    "quej": ("sub",  1520, 730, "Queja o apelación"),
    "ret":  ("box",  1520, 180, "Retroalimentación\nCS-14"),
    "cie":  ("box",  1520, 380, "Cierre comercial\nCS-10"),
    "ren":  ("box",  1520, 520, "Renovación\nCS-15"),
}

STYLE = {
    "box":   ("#ffffff", "#1f3a5f"),
    "start": ("#1f3a5f", "#1f3a5f"),
    "dec":   ("#fff7e0", "#c58b00"),
    "end":   ("#f1f1f1", "#8a8a8a"),
    "alert": ("#fdecec", "#b3261e"),
    "sub":   ("#ffffff", "#5b4a8b"),
}


def size(k):
    t = N[k][0]
    if t == "dec":
        return DW, DH
    if t == "start":
        return 180, BH
    if t == "end":
        return (230 if len(N[k][3]) > 22 else 160), 30
    return BW, BH


def port(k, side):
    _, x, y, _ = N[k]
    w, h = size(k)
    return {"t": (x, y - h / 2), "b": (x, y + h / 2),
            "l": (x - w / 2, y), "r": (x + w / 2, y)}[side]


def text(x, y, s, cls, lh=15):
    lines = s.split("\n")
    y0 = y - (len(lines) - 1) * lh / 2
    ts = "".join(f'<tspan x="{x}" y="{y0 + i * lh:.1f}">{l}</tspan>'
                 for i, l in enumerate(lines))
    return f'<text class="{cls}" text-anchor="middle" dominant-baseline="middle">{ts}</text>'


def node(k):
    t, x, y, s = N[k]
    w, h = size(k)
    fill, stroke = STYLE[t]
    cls = "tw" if t == "start" else "t"
    if t == "dec":
        pts = f"{x},{y-h/2} {x+w/2},{y} {x},{y+h/2} {x-w/2},{y}"
        shape = f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
    else:
        r = h / 2 if t in ("end", "start") else 8
        shape = (f'<rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="{r}" '
                 f'fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
        if t == "sub":  # subproceso: barras laterales
            shape += "".join(f'<line x1="{x+d}" y1="{y-h/2}" x2="{x+d}" y2="{y+h/2}" '
                             f'stroke="{stroke}" stroke-width="1.5"/>' for d in (-w/2+9, w/2-9))
    if t == "end":
        cls = "ts"
    return shape + text(x, y, s, cls)


def edge(a, sa, b, sb, via=None, label=None, lpos=None, dash=False):
    """via: lista de puntos intermedios (x, y); None = codo automático."""
    p0, p1 = port(a, sa), port(b, sb)
    pts = [p0]
    if via:
        pts += via
    elif p0[0] != p1[0] and p0[1] != p1[1]:
        pts.append((p1[0], p0[1]) if sa in "lr" else (p0[0], p1[1]))
    pts.append(p1)
    d = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in pts)
    st = ' stroke-dasharray="6 5"' if dash else ""
    out = f'<path d="{d}" fill="none" stroke="#3d4a5c" stroke-width="1.8"{st} marker-end="url(#ar)"/>'
    if label:
        lx, ly = lpos or ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
        out += (f'<rect x="{lx-len(label)*3.6-6}" y="{ly-10}" width="{len(label)*7.2+12}" '
                f'height="20" rx="4" fill="#fff" stroke="#d0d5dd"/>'
                + text(lx, ly + 1, label, "tl"))
    return out


EDGES = [
    edge("pub", "t", "int", "b"),
    edge("int", "r", "reg", "l", via=[(300, 180), (300, 520)]),
    edge("reg", "t", "cot", "b"),
    edge("cot", "t", "acp", "b"),
    edge("acp", "t", "fin1", "b", label="No", lpos=(445, 130)),
    edge("acp", "l", "cot", "l", via=[(318, 200), (318, 380)], label="Ajustes", lpos=(356, 300)),
    edge("acp", "r", "ins", "l", label="Sí"),
    edge("ins", "b", "rev", "t"),
    edge("rev", "b", "cup", "t"),
    edge("cup", "b", "rech", "t", label="No", lpos=(665, 572)),
    edge("cup", "r", "oc", "l", via=[(750, 510), (750, 180)], label="Sí", lpos=(750, 300)),
    edge("oc", "b", "fac", "t"),
    edge("fac", "b", "conf", "t"),
    edge("conf", "r", "via", "l", via=[(1000, 510), (1000, 380)]),
    edge("via", "b", "can", "t", label="No", lpos=(1105, 465)),
    edge("via", "r", "eje", "t", via=[(1175, 380), (1175, 672), (1080, 672)], label="Sí", lpos=(1175, 470)),
    edge("conf", "b", "can", "l", via=[(860, 560)], label="Retiro del cliente",
         lpos=(920, 585), dash=True),
    edge("eje", "r", "inf", "l"),
    edge("inf", "t", "ent", "b"),
    edge("ent", "t", "cnf", "b"),
    edge("cnf", "r", "ret", "l", label="Sí"),
    edge("cnf", "l", "quej", "b", via=[(1203, 200), (1203, 800), (1520, 800)],
         label="No", lpos=(1203, 255)),
    edge("quej", "l", "inf", "r"),
    edge("ret", "b", "cie", "t"),
    edge("cie", "b", "ren", "t"),
    edge("ren", "b", "reg", "b", via=[(1520, 628), (420, 628)],
         label="Nueva ronda: nueva oportunidad", lpos=(980, 628), dash=True),
]


def svg():
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%">',
         '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" '
         'markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" '
         'fill="#3d4a5c"/></marker></defs>']
    # fases
    for i, (name, x) in enumerate(PHASES):
        o.append(f'<rect x="{x-108}" y="10" width="216" height="40" rx="6" '
                 f'fill="{"#1f3a5f" if i % 2 == 0 else "#2f5480"}"/>')
        o.append(text(x, 31, name, "tp"))
    # carriles
    for name, y0, y1, col in LANES:
        o.append(f'<rect x="0" y="{y0}" width="{W}" height="{y1-y0}" fill="{col}" '
                 f'stroke="#c9d1dc"/>')
        o.append(f'<rect x="0" y="{y0}" width="90" height="{y1-y0}" fill="#1f3a5f"/>')
        o.append(text(45, (y0 + y1) / 2, name, "tlane", lh=17))
    for i in range(len(PHASES) - 1):  # separadores de fase
        x = (PHASES[i][1] + PHASES[i + 1][1]) / 2
        o.append(f'<line x1="{x}" y1="60" x2="{x}" y2="820" stroke="#b8c2cf" '
                 f'stroke-dasharray="2 4"/>')
    o += EDGES
    o += [node(k) for k in N]
    o.append("</svg>")
    return "\n".join(o)


LEGEND = [
    ("start", "Inicio del proceso"), ("box", "Actividad comercial"),
    ("dec", "Decisión"), ("sub", "Actividad del proceso técnico (SGC)"),
    ("alert", "Excepción con efecto económico"), ("end", "Salida del proceso"),
]


def legend():
    items = []
    for t, label in LEGEND:
        fill, stroke = STYLE[t]
        rad = "50%" if t in ("start", "end") else ("2px" if t == "dec" else "4px")
        rot = "transform:rotate(45deg) scale(.8);" if t == "dec" else ""
        items.append(f'<span class="lg"><i style="background:{fill};border-color:{stroke};'
                     f'border-radius:{rad};{rot}"></i>{label}</span>')
    items.append('<span class="lg"><b class="dl"></b>Flujo alternativo</span>')
    return "".join(items)


CODES = [
    ("CS-02", "Catálogo de servicios"), ("CS-03", "Programa y convocatoria de ronda"),
    ("CS-05", "Expresión de interés"), ("CS-06", "Cotización"),
    ("CS-07", "Formulario de inscripción"), ("CS-08", "Términos y condiciones"),
    ("CS-09", "Revisión del contrato"), ("CS-10", "Rastreador de inscripciones e ingresos"),
    ("CS-11", "Confirmación, lista de espera o rechazo"),
    ("CS-12", "Cambios, cancelaciones y reembolsos"),
    ("CS-13", "Entrega del informe y declaración"), ("CS-14", "Retroalimentación del cliente"),
    ("CS-15", "Renovación"),
]


def html():
    logo = base64.b64encode((AQUI / "../../assets/logo.png").read_bytes()).decode()
    codes = "".join(f"<li><b>{c}</b> {d}</li>" for c, d in CODES)
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<title>Flujo del proceso del servicio comercial — CALAIRE-EA</title>
<style>
@page {{ size: A3 landscape; margin: 10mm; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; padding: 24px 28px; font-family: "Segoe UI", Arial, sans-serif; color: #1d2733; background: #fff; }}
header {{ display: flex; align-items: center; gap: 22px; border-bottom: 3px solid #1f3a5f; padding-bottom: 12px; margin-bottom: 14px; }}
header img {{ height: 58px; }}
h1 {{ margin: 0; font-size: 24px; color: #1f3a5f; }}
header p {{ margin: 4px 0 0; font-size: 13px; color: #55606e; }}
.meta {{ margin-left: auto; text-align: right; font-size: 12px; color: #55606e; }}
svg text {{ font-family: "Segoe UI", Arial, sans-serif; }}
.t {{ font-size: 13px; fill: #1d2733; }}
.tw {{ font-size: 12.5px; fill: #fff; font-weight: 600; }}
.ts {{ font-size: 12px; fill: #555; }}
.tl {{ font-size: 11.5px; fill: #3d4a5c; font-weight: 600; }}
.tp {{ font-size: 14px; fill: #fff; font-weight: 600; }}
.tlane {{ font-size: 14px; fill: #fff; font-weight: 600; }}
footer {{ display: grid; grid-template-columns: 1fr 2fr; gap: 28px; margin-top: 14px; font-size: 12px; }}
footer h3 {{ margin: 0 0 6px; font-size: 13px; color: #1f3a5f; }}
.lg {{ display: inline-flex; align-items: center; gap: 7px; margin: 0 14px 6px 0; }}
.lg i {{ width: 16px; height: 16px; border: 2px solid; display: inline-block; }}
.dl {{ width: 22px; border-top: 2px dashed #3d4a5c; display: inline-block; }}
ul {{ columns: 3; margin: 0; padding: 0; list-style: none; }}
li {{ margin-bottom: 3px; }} li b {{ color: #1f3a5f; }}
.nota {{ margin-top: 8px; color: #55606e; }}
</style></head><body>
<header>
  <img src="data:image/png;base64,{logo}" alt="Universidad Nacional de Colombia">
  <div><h1>Flujo del proceso del servicio comercial</h1>
  <p>Ensayos de aptitud para gases contaminantes criterio — CALAIRE-EA</p></div>
  <div class="meta">Versión 1.0 · noviembre de 2026</div>
</header>
{svg()}
<footer>
  <div><h3>Convenciones</h3>{legend()}
  <p class="nota">El rastreador CS-10 registra cada cambio de estado del cliente a lo largo de todo el flujo.</p></div>
  <div><h3>Artefactos comerciales</h3><ul>{codes}</ul>
  <p class="nota">Las actividades del proceso técnico se rigen por el SGC del PEA (docs/qms/); la capa comercial solo las referencia.</p></div>
</footer>
</body></html>"""


if __name__ == "__main__":
    (AQUI / "flujo_servicio_comercial.html").write_text(html(), encoding="utf-8")
    print("ok")
