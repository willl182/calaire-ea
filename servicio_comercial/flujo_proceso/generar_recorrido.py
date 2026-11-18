"""Genera la lámina "Recorrido del cliente y hitos del servicio" (HTML).

Fuente: presentacion_propuesta_servicio.md, secciones 3 (recorrido) y 6 (puertas).
Uso: python3 generar_recorrido.py  ->  recorrido_cliente_hitos.html
"""
import base64
from pathlib import Path

AQUI = Path(__file__).parent

# Pasos del recorrido: (título, descripción, artefactos, es_tecnico)
PASOS = [
    ("Descubrir el servicio", "Conoce la oferta en el catálogo y la convocatoria de ronda vigente.", "CS-02 · CS-03", False),
    ("Comprender alcance y condiciones", "Qué incluye el servicio, cómo funciona la ronda y bajo qué condiciones se participa.", "CS-02", False),
    ("Expresar interés", "Selecciona uno o más bloques de gases, sin compromiso. La oportunidad entra al rastreador.", "CS-05 · CS-10", False),
    ("Recibir la cotización", "Cotización controlada con la plantilla oficial; estado «cotizado».", "CS-06", False),
    ("Inscribirse y aceptar términos", "Diligencia el formulario de inscripción y firma los términos y condiciones.", "CS-07 · CS-08", False),
    ("Revisión del contrato", "Se verifican alcance, capacidad, términos y pago. Sin cupo: lista de espera.", "CS-09", False),
    ("Recibir la confirmación", "Aceptación, lista de espera o rechazo, según el caso.", "CS-11", False),
    ("Recibir instrucciones técnicas", "Paquete de incorporación con los enlaces a los documentos del SGC.", "CS-11", False),
    ("Participar en la ronda", "Ejecución técnica de la ronda bajo el SGC.", "SGC", True),
    ("Recibir el informe", "Informe y declaración de participación. Cambios en el borrador: registro de cambios.", "CS-13 · CS-12", False),
    ("Cerrar el ciclo", "Retroalimentación, cierre de facturación y mensaje de renovación.", "CS-14 · CS-15", False),
]

# Puertas: (nombre, pregunta, requiere, aprueba)
PUERTAS = {
    "G1": ("Oferta aprobada para el mercado", "La oferta es precisa, tiene precio, es comprensible y está honestamente posicionada.",
           "CS-01 · CS-02 · CS-03 · CS-04 · CS-05", "Profesional de proyectos"),
    "G2": ("Cotización aprobada", "El precio y las condiciones son defendibles y aceptables.",
           "CS-04 aprobado · CS-06 · CS-08", "Profesional de proyectos"),
    "G3": ("Pedido aceptado", "Alcance, capacidad, términos y pago están alineados.",
           "CS-07 · CS-08 firmado · CS-09 · CS-10", "Profesional de proyectos"),
    "G4": ("Traspaso técnico realizado", "El proceso técnico recibe el pedido confirmado y puede actuar sobre él.",
           "CS-11 enviado + admisión en el SGC", "Líder técnico"),
    "G5": ("Informe aprobado para entrega", "El informe controlado correcto va al destinatario correcto.",
           "CS-13 + aprobación del informe en el SGC", "Líder técnico"),
    "G6": ("Ciclo comercial cerrado", "Quedan registrados los comentarios, el estado de ingresos y el interés futuro.",
           "CS-14 · CS-15 · CS-10 final", "Profesional de proyectos"),
}
TRANSVERSAL = ("Cambio o reembolso autorizado", "El efecto económico y de capacidad queda documentado y autorizado.",
               "CS-12 con autorización", "Profesional de proyectos")

# Orden de lectura en dos filas: números = pasos (1-11), "Gx" = puertas
FILAS = [
    ["G1", 1, 2, 3, "G2", 4, 5, 6, "G3"],
    [7, 8, "G4", 9, "G5", 10, 11, "G6"],
]


ARTEFACTOS = [
    ("CS-01", "Hoja de decisión comercial"), ("CS-02", "Catálogo de servicios"),
    ("CS-03", "Programa y convocatoria de ronda"), ("CS-04", "Modelo de costos y precios"),
    ("CS-05", "Expresión de interés"), ("CS-06", "Cotización"),
    ("CS-07", "Formulario de inscripción"), ("CS-08", "Términos y condiciones"),
    ("CS-09", "Revisión del contrato"), ("CS-10", "Rastreador de inscripciones e ingresos"),
    ("CS-11", "Confirmación, lista de espera o rechazo e incorporación"),
    ("CS-12", "Cambios, cancelaciones y reembolsos"),
    ("CS-13", "Entrega del informe y declaración de participación"),
    ("CS-14", "Retroalimentación del cliente"), ("CS-15", "Renovación"),
]


def artefactos():
    if SIN_CS:
        return ""
    li = "".join(f"<li><b>{c}</b> {d}</li>" for c, d in ARTEFACTOS)
    return f'<div class="arts"><h3>Artefactos comerciales</h3><ul>{li}</ul></div>'


SIN_CS = False  # True: versión sin códigos de artefactos CS


def paso(n):
    t, d, a, tec = PASOS[n - 1]
    cls = "paso tec" if tec else "paso"
    return (f'<div class="{cls}"><div class="num">{n}</div><h3>{t}</h3>'
            f'<p>{d}</p>' + ('' if SIN_CS else f'<div class="art">{a}</div>') + '</div>')


def puerta(g, extra=""):
    nombre, preg, req, apr = PUERTAS[g] if g in PUERTAS else TRANSVERSAL
    etiqueta = f"Hito {g[1]}" if g in PUERTAS else "Hito transversal · en cualquier momento"
    req = req.replace("CS-", "CS\u2011").replace(" · ", "\u00a0· ")
    return (f'<div class="puerta {extra}"><div class="tag">✓ {etiqueta}</div><h4>{nombre}</h4>'
            f'<p class="preg">{preg}</p>' + ('' if SIN_CS else f'<p><b>Soportes:</b> {req}</p>')
            + f'<p><b>Aprobado por:</b> {apr}</p></div>')


def fila(items):
    partes = [paso(x) if isinstance(x, int) else puerta(x) for x in items]
    return '<div class="fila">' + '<span class="fl">›</span>'.join(partes) + "</div>"


def html():
    logo = base64.b64encode((AQUI / "../../assets/logo.png").read_bytes()).decode()
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<title>Recorrido del cliente y hitos del servicio — CALAIRE-EA</title>
<style>
@page {{ size: A3 landscape; margin: 9mm; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; padding: 22px 26px; width: 1560px; font-family: "Segoe UI", Arial, sans-serif; color: #1d2733; background: #fff; }}
header {{ display: flex; align-items: center; gap: 22px; border-bottom: 3px solid #1f3a5f; padding-bottom: 12px; margin-bottom: 16px; }}
header img {{ height: 58px; }}
h1 {{ margin: 0; font-size: 25px; color: #1f3a5f; }}
header p {{ margin: 4px 0 0; font-size: 13.5px; color: #55606e; }}
.meta {{ margin-left: auto; text-align: right; font-size: 12px; color: #55606e; }}
.etq {{ font-size: 12px; font-weight: 700; letter-spacing: .08em; color: #55606e; text-transform: uppercase; margin: 4px 0 8px; }}
.fila {{ display: flex; align-items: stretch; margin-bottom: 10px; }}
.fl {{ align-self: center; font-size: 30px; color: #9aa6b5; padding: 0 3px; }}
.paso {{ flex: 1.15 1 0; background: #fff; border: 2px solid #1f3a5f; border-top-width: 7px; border-radius: 10px; padding: 12px 12px 10px; position: relative; display: flex; flex-direction: column; }}
.paso.tec {{ border-color: #5b4a8b; background: #f6f4fb; }}
.num {{ width: 30px; height: 30px; border-radius: 50%; background: #1f3a5f; color: #fff; font-weight: 700; display: grid; place-items: center; font-size: 15px; margin-bottom: 7px; }}
.tec .num {{ background: #5b4a8b; }}
.paso h3 {{ margin: 0 0 6px; font-size: 15px; color: #1f3a5f; line-height: 1.2; }}
.tec h3 {{ color: #5b4a8b; }}
.paso p {{ margin: 0 0 8px; font-size: 12.5px; line-height: 1.38; color: #3b4654; flex: 1; }}
.art {{ font-size: 11.5px; font-weight: 700; color: #1f3a5f; background: #e8eef6; border-radius: 5px; padding: 4px 7px; align-self: flex-start; }}
.tec .art {{ color: #5b4a8b; background: #e9e4f5; }}
.puerta {{ flex: 1 1 0; background: #eef8f0; border: 2px solid #2e7d4f; border-radius: 10px; padding: 10px 11px; font-size: 11.8px; line-height: 1.35; }}
.tag {{ font-size: 10.5px; font-weight: 800; letter-spacing: .06em; color: #2e7d4f; text-transform: uppercase; }}
.puerta h4 {{ margin: 3px 0 5px; font-size: 14px; color: #1e5c39; }}
.puerta p {{ margin: 0 0 4px; color: #2c3b31; }}
.puerta .preg {{ font-style: italic; }}
.cont {{ text-align: right; font-size: 12px; color: #9aa6b5; margin: -4px 4px 6px; }}
.pie {{ display: grid; grid-template-columns: 1.05fr 1fr; gap: 22px; margin-top: 14px; }}
.puerta.trans {{ display: grid; grid-template-columns: auto 1fr; column-gap: 16px; }}
.puerta.trans .tag, .puerta.trans h4 {{ grid-column: 1; }}
.puerta.trans p {{ grid-column: 2; }}
.puerta.trans .tag {{ grid-row: 1; }} .puerta.trans h4 {{ grid-row: 2 / 4; }}
.conv {{ font-size: 12.5px; color: #3b4654; line-height: 1.6; }}
.conv b {{ color: #1f3a5f; }}
.arts {{ margin-top: 14px; border-top: 1px solid #d0d7e1; padding-top: 10px; }}
.arts h3 {{ margin: 0 0 6px; font-size: 13px; color: #1f3a5f; }}
.arts ul {{ columns: 4; margin: 0; padding: 0; list-style: none; font-size: 12px; color: #3b4654; }}
.arts li {{ margin-bottom: 3px; break-inside: avoid; }} .arts li b {{ color: #1f3a5f; }}
.sw {{ display: inline-block; width: 15px; height: 15px; border-radius: 3px; vertical-align: -3px; margin-right: 6px; border: 2px solid; }}
</style></head><body>
<header>
  <img src="data:image/png;base64,{logo}" alt="Universidad Nacional de Colombia">
  <div><h1>Recorrido del cliente y hitos del servicio</h1>
  <p>Servicio comercial de ensayos de aptitud para gases contaminantes criterio — CALAIRE-EA</p></div>
  <div class="meta">Versión 1.0 · noviembre de 2026</div>
</header>
<div class="etq">Del primer contacto al compromiso</div>
{fila(FILAS[0])}
<div class="cont">continúa ↓</div>
<div class="etq">De la confirmación a la renovación</div>
{fila(FILAS[1])}
<div class="pie">
  {puerta("T", "trans")}
  <div class="conv">
    <span class="sw" style="border-color:#1f3a5f;background:#fff"></span><b>Paso comercial</b> — lo que vive el cliente{'' if SIN_CS else ' y el artefacto que lo soporta'}.<br>
    <span class="sw" style="border-color:#5b4a8b;background:#f6f4fb"></span><b>Paso técnico</b> — se ejecuta bajo el SGC del PEA (docs/qms/).<br>
    <span class="sw" style="border-color:#2e7d4f;background:#eef8f0"></span><b>Hito aprobado</b> — condición cumplida y aprobada que habilita el siguiente paso.<br>
    El rastreador {'de inscripciones' if SIN_CS else '<b>CS-10</b>'} registra cada cambio de estado del cliente a lo largo de todo el recorrido.
  </div>
</div>
{artefactos()}
</body></html>"""


if __name__ == "__main__":
    (AQUI / "recorrido_cliente_hitos.html").write_text(html(), encoding="utf-8")
    SIN_CS = True
    (AQUI / "recorrido_cliente_hitos_sin_cs.html").write_text(html(), encoding="utf-8")
    print("ok")
