#!/usr/bin/env python3
"""Genera resumen_hallazgos.html: errores principales de cada libro FO-AM-132-02,
agrupados por hoja, con las capturas incrustadas (archivo autocontenido).

Uso: python3 reportes/html/generar_resumen.py   (desde cualquier directorio)
"""
import base64
import datetime as dt
import html
import os

DIR = os.path.dirname(os.path.abspath(__file__))
CAP = os.path.join(os.path.dirname(DIR), "capturas")

GASES = {
    "O3": {
        "nombre": "Ozono (O₃)", "equipo": "HORIBA APOA-370 · generador Environics 6103 · 0–500 ppb",
        "hallazgos": [
            ("1. LIN, CURV DE CAL Y SENSI", "mayor", "Ensayo a 18 °C, fuera del rango aprobado",
             "La hoja declara un rango aprobado de 20–30 °C, pero las diez lecturas de ambiente de la curva 2 son 18 °C. "
             "Debe aclararse si el criterio aplica al ambiente, al shelter o al equipo.",
             "N78:N87", "O3/O3_01_temperatura_fuera_rango.png"),
            ("4. PRECI. (PRECI INTERME)", "mayor", "La precisión intermedia no compara analistas ni días",
             "Los dos bloques registran el mismo analista y la misma fecha, aunque el informe afirma que se compararon analistas. "
             "El estudio no demuestra la variación que pretende evaluar.",
             "J29, Q29, J30, Q30", "O3/O3_03_identificadores_precision_intermedia.png"),
            ("4. PRECI. (PRECI INTERME)", "critico", "Conclusión invertida en la prueba t de QC",
             "|t| = 6,10 supera el t crítico de dos colas (2,10) y p = 9,1·10⁻⁶; existe diferencia significativa. "
             "Sin embargo, la fórmula compara el valor p con el t crítico y concluye «se acepta la hipótesis nula».",
             "P86, P89:P90, P99:P100", "resumen/O3_resumen_prueba_t_qc.png"),
            ("5. INCERTIDUMBRE", "critico", "Las contribuciones se suman en lugar de combinarse en cuadratura",
             "T102 = SUM(T97:U101) suma linealmente contribuciones estándar independientes. "
             "Con las mismas entradas, la combinación en cuadratura da 0,0063 en lugar de 0,0122.",
             "T97:T102", "O3/O3_12_divisor_200_suma_lineal.png"),
            ("5. INCERTIDUMBRE", "mayor", "Tipo A combinado entre los cuatro niveles",
             "Q38 combina en un solo número las contribuciones de 4 concentraciones distintas; "
             "no corresponde a la incertidumbre de un resultado a una concentración concreta.",
             "Q34:S37, Q38, Q40", "O3/O3_09_tipo_a_combinacion_niveles.png"),
            ("5. INCERTIDUMBRE", "mayor", "Incertidumbres tipo B sin certificado ni k",
             "Los porcentajes de los equipos de calibración (0,62 %, 0,54 % y 0,42 %) son valores fijos; no se identifica certificado, factor de cobertura ni vigencia. "
             "Dividir entre 200 supone k = 2 sin evidencia.",
             "T13:T15", "O3/O3_10_tipo_b_sin_soporte.png"),
            ("5. INCERTIDUMBRE", "menor", "Resolución dividida por √6",
             "Para un indicador digital de resolución q lo habitual es u = q/√12; q/√6 requiere justificación.",
             "I18, T87:T88", "O3/O3_11_division_raiz6.png"),
            ("6. INFORME", "mayor", "El valor declarado se presenta como «combinado» y como base de U",
             "A59 llama «incertidumbre combinada» a 0,0122 —resultado de la suma lineal— y lo expande con k = 2.",
             "A59", "O3/O3_13_incertidumbre_informe.png"),
        ],
    },
    "NO2": {
        "nombre": "Dióxido de nitrógeno (NO₂)", "equipo": "HORIBA APNA-370 · cilindro NO 51,3 ppm + Sabio 4010M · 0–500 ppb",
        "hallazgos": [
            ("1. LIN, CURV DE CAL Y SENSI", "critico", "Celda mal enlazada en las tres curvas de NOx",
             "En el punto de 400 ppb la respuesta del analizador toma el valor del patrón: AE63 = V71 en lugar de W71 "
             "(igual en AE166 y AE274). La pendiente y el R² de las tres curvas NOx están calculados con un dato equivocado.",
             "AE63, V71, W71", "NO2/NO2_09_error_curva_nox_1.png"),
            ("1. LIN, CURV DE CAL Y SENSI", "mayor", "Ensayo a 18 °C, fuera del rango aprobado",
             "El rango aprobado es 20–30 °C y una de las campañas registra 18 °C.",
             "X250:Y250", "NO2/NO2_08_temperatura_fuera_rango.png"),
            ("1. LIN, CURV DE CAL Y SENSI", "mayor", "Trazabilidad del cilindro incompleta",
             "Se registra cilindro y certificado, pero no vencimiento, incertidumbre certificada ni factor de cobertura.",
             "O23:AD23", "NO2/NO2_18_trazabilidad_cilindro.png"),
            ("3. PRECI. / 6. INFORME", "mayor", "Dos criterios distintos para QC",
             "La hoja 3 programa la aceptación de QC como 80 ppb ± 10,1 % (O50); el informe narra 80 ppb ± 15,1 % (B48).",
             "O50 · INFORME!B48", "NO2/NO2_14_criterio_qc.png"),
            ("4. PRECI. (PRECI INTERME)", "mayor", "Prueba t mal planteada",
             "Las decisiones comparan el valor p con el t crítico, que son magnitudes distintas. "
             "Con estos datos la conclusión coincide por casualidad, pero la regla es incorrecta.",
             "I87:I90, I100:I101", "NO2/NO2_15_prueba_t.png"),
            ("5. INCERTIDUMBRE", "critico", "La incertidumbre del fotómetro se divide entre 2 dos veces",
             "H99 = F99/(2·E99) ya convierte a incertidumbre estándar; T118 = R118/200 vuelve a dividir entre 2. "
             "Esa contribución queda subestimada a la mitad.",
             "H99, J99, T15, T118", "NO2/NO2_19_doble_conversion_fotometro.png"),
            ("5. INCERTIDUMBRE", "critico", "Las contribuciones se suman en lugar de combinarse en cuadratura",
             "T123 = SUM(T117:U122) suma linealmente; no existe fórmula para la incertidumbre expandida (T124 es texto).",
             "T123:T124", "NO2/NO2_01_combinacion_y_expandida.png"),
            ("6. INFORME", "mayor", "Incertidumbre declarada derivada de la suma lineal",
             "A59 declara una incertidumbre combinada de 0,0176 y U = 3,52 %, ambas heredadas de la suma lineal.",
             "A59", "NO2/NO2_16_referencia_informe_a59.png"),
        ],
    },
    "SO2": {
        "nombre": "Dióxido de azufre (SO₂)", "equipo": "HORIBA APSA-370 · cilindro SO₂ 20,2 ppm + Environics 6103 · 0–500 ppb",
        "hallazgos": [
            ("1. LIN, CURV DE CAL Y SENSI", "mayor", "Fechas de las curvas fuera de secuencia",
             "La curva 1 figura el 05/04/2024, después de las curvas 2 y 3 (febrero de 2024).",
             "U36, U73, U110", "SO2/SO2_03_fecha_curva1.png"),
            ("1. LIN, CURV DE CAL Y SENSI", "mayor", "Ensayos a 19 °C y 18 °C, fuera del rango aprobado",
             "El rango aprobado es 20–30 °C; las curvas 2 y 3 registran 19 °C y 18 °C de ambiente.",
             "N80, N117 · I15", "SO2/SO2_06_temperatura_curva2.png"),
            ("1. LIN, CURV DE CAL Y SENSI", "menor", "#DIV/0! en el error del cero",
             "El error porcentual del cero divide por un valor de referencia igual a cero en las tres curvas; "
             "en el cero debe usarse una diferencia absoluta.",
             "D55, D92, D129", "SO2/SO2_12_cero_curva1.png"),
            ("4. PRECI. (PRECI INTERME)", "critico", "Conclusión invertida en la prueba t de span",
             "t = 8,53 frente a un t crítico de 2,20: existe diferencia significativa entre las series. "
             "La hoja compara el valor p con el t crítico y acepta la hipótesis nula, y el informe la reporta como aceptada.",
             "I87, I90:I91, I100:I101", "SO2/SO2_17_decision_t_span.png"),
            ("4. PRECI. (PRECI INTERME)", "mayor", "Selección de varianzas contraria al informe",
             "Para QC la prueba F elige varianzas desiguales, mientras que el informe (B49) afirma lo contrario.",
             "P67, P69, P75 · INFORME!B49", "SO2/SO2_16_decision_F_QC.png"),
            ("5. INCERTIDUMBRE", "critico", "Las contribuciones se suman en lugar de combinarse en cuadratura",
             "T104 suma linealmente; con las mismas entradas en cuadratura resulta 0,0121 en lugar de 0,0244.",
             "T104", "SO2/SO2_22_suma_lineal.png"),
            ("5. INCERTIDUMBRE", "mayor", "El resumen usa 0,92 % y la hoja calcula 0,00204 %",
             "La contribución de la división de escala del analizador declarada en el resumen no coincide con la que calcula la propia hoja (T91).",
             "T17:T18 · T91", "SO2/SO2_20_resolucion_resumen.png"),
            ("5. / 6. INFORME", "mayor", "Límite de detección declarado distinto del calculado",
             "Se declara un LD de 0,5 ppb, mientras que el LDLMAX calculado es 0,03 ppb.",
             "I17 · INFORME!B47", "SO2/SO2_01_ld_declarado.png"),
        ],
    },
    "CO": {
        "nombre": "Monóxido de carbono (CO)", "equipo": "HORIBA APMA-370 · cilindro CO 2026 ppm + Sabio 4010M · 0–50 ppm",
        "hallazgos": [
            ("1. LIN, CURV DE CAL Y SENSI", "mayor", "Cero alto y #DIV/0! en las tres curvas",
             "La respuesta media en cero es 0,48–0,63 ppm (interceptos 0,32–0,44 ppm) y no hay criterio de aceptación para el cero; "
             "el error porcentual del cero divide entre cero.",
             "E53, D55 (y filas 90–92, 127–129)", "CO/CO_07_cero_div0_serie1.png"),
            ("1. LIN, CURV DE CAL Y SENSI", "mayor", "Ensayo a 19 °C, fuera del rango aprobado",
             "La tercera serie registra 19 °C de ambiente frente al rango aprobado de 20–30 °C.",
             "N117:N126", "CO/CO_06_temperatura_fuera_rango.png"),
            ("2. LIMITES", "mayor", "Span rotulado como «0,4 ppm»",
             "El 80 % de un fondo de escala de 50 ppm es 40 ppm; la etiqueta dice 0,4 ppm y las lecturas rondan 0,04 ppm. "
             "Hay que confirmar el nivel realmente ensayado.",
             "N33:N35", "CO/CO_13_span_escala.png"),
            ("3. PRECI. (REPETI), EXA Y VER", "mayor", "Unidades mezcladas ppb / ppm",
             "Los encabezados de cero, span y QC dicen ppb, pero los niveles y las lecturas están en ppm.",
             "G35:O37", "CO/CO_14_unidades_repetibilidad.png"),
            ("4. PRECI. (PRECI INTERME)", "mayor", "Prueba F de QC con el umbral equivocado",
             "P75 compara F con el crítico inferior (0,3146) y selecciona varianzas desiguales de forma incorrecta.",
             "P67, P69, P75", "CO/CO_19_decision_prueba_F.png"),
            ("4. PRECI. (PRECI INTERME)", "mayor", "Prueba t mal planteada",
             "I102 = IF(I91<=I92, …) compara el valor p con el t crítico. Con estos datos la conclusión coincide, pero la regla es incorrecta.",
             "I91:I92, I102 (y P102)", "CO/CO_20_prueba_t_span.png"),
            ("5. INCERTIDUMBRE", "critico", "Las contribuciones se suman en lugar de combinarse en cuadratura",
             "T104 = SUM(T99:U103) da 0,0111; en cuadratura resulta 0,0059 con las mismas entradas. No hay fórmula para U (T105 es texto).",
             "T104:T105", "CO/CO_25_suma_lineal_expansion.png"),
            ("6. INFORME", "mayor", "Criterio de pendiente citado pero no evaluado",
             "El informe menciona el criterio 1 ± 0,05 para la pendiente, pero ninguna fórmula lo evalúa.",
             "B45:B46", "CO/CO_16_criterio_pendiente.png"),
        ],
    },
}

# (gas, U declarada o calculada por la hoja, U con las mismas entradas en cuadratura, nota)
IMPACTO = [
    ("O3", "2,44 %", "1,27 %", "A59 declara 0,0122 → U = 2·0,0122."),
    ("NO2", "3,52 %", "1,66 %", "Al corregir además la doble división del fotómetro, ≈ 1,97 %."),
    ("SO2", "4,88 %", "2,41 %", "A59 declara 0,0244 → U = 2·0,0244."),
    ("CO", "2,24 %", "1,18 %", "El informe declara 0,0112; la hoja calcula 0,0111."),
]

COMUNES = [
    ("Suma lineal en lugar de cuadratura", {"O3": 1, "NO2": 1, "SO2": 1, "CO": 1}),
    ("÷200 (supone k = 2) sin certificados, k ni vigencias", {"O3": 1, "NO2": 1, "SO2": 1, "CO": 1}),
    ("Prueba t: compara el valor p con el t crítico", {"O3": 1, "NO2": 1, "SO2": 1, "CO": 1}),
    ("…y la conclusión resulta invertida", {"O3": 1, "NO2": 0, "SO2": 1, "CO": 0}),
    ("Tipo A combinado entre niveles de concentración", {"O3": 1, "NO2": 1, "SO2": 1, "CO": 1}),
    ("Resolución dividida por √6 (habitual: √12)", {"O3": 1, "NO2": 1, "SO2": 1, "CO": 1}),
    ("Ensayos por debajo de 20 °C", {"O3": 1, "NO2": 1, "SO2": 1, "CO": 1}),
    ("Unidades ppb / ppm mezcladas o sin declarar", {"O3": 1, "NO2": 1, "SO2": 1, "CO": 1}),
    ("#DIV/0! en el error del cero", {"O3": 0, "NO2": 0, "SO2": 1, "CO": 1}),
    ("Celda de fórmula mal enlazada", {"O3": 0, "NO2": 1, "SO2": 0, "CO": 0}),
    ("Doble conversión de una incertidumbre", {"O3": 0, "NO2": 1, "SO2": 0, "CO": 0}),
]

ETIQ = {"critico": "Crítico", "mayor": "Mayor", "menor": "Menor"}


def img64(ruta):
    with open(os.path.join(CAP, ruta), "rb") as fh:
        return "data:image/png;base64," + base64.b64encode(fh.read()).decode()


def e(t):
    return html.escape(t, quote=True)


def seccion_gas(g, d):
    n = {k: sum(1 for h in d["hallazgos"] if h[1] == k) for k in ETIQ}
    partes = [f'<section class="gas" id="{g}"><div class="gas-cab"><h2>{e(d["nombre"])}</h2>'
              f'<p class="equipo">{e(d["equipo"])}</p>'
              f'<p class="cuenta"><span class="pill critico">{n["critico"]} crítico{"s" if n["critico"] != 1 else ""}</span>'
              f'<span class="pill mayor">{n["mayor"]} mayor{"es" if n["mayor"] != 1 else ""}</span>'
              f'<span class="pill menor">{n["menor"]} menor{"es" if n["menor"] != 1 else ""}</span></p></div>']
    hoja_actual = None
    for i, (hoja, sev, tit, desc, celdas, img) in enumerate(d["hallazgos"], 1):
        if hoja != hoja_actual:
            if hoja_actual is not None:
                partes.append("</div>")
            partes.append(f'<div class="hoja"><h3><span class="hoja-et">Hoja</span> {e(hoja)}</h3>')
            hoja_actual = hoja
        partes.append(
            f'<details class="hallazgo {sev}"{" open" if sev == "critico" else ""}>'
            f'<summary><span class="pill {sev}">{ETIQ[sev]}</span><span class="h-tit">{e(tit)}</span>'
            f'<code class="celdas">{e(celdas)}</code></summary>'
            f'<div class="h-cuerpo"><p>{e(desc)}</p>'
            f'<img src="{img64(img)}" alt="{e(g + " · " + tit)}" loading="lazy"></div></details>')
    partes.append("</div></section>")
    return "\n".join(partes)


def main():
    fecha = dt.date.today().strftime("%d/%m/%Y")
    total = {k: sum(1 for d in GASES.values() for h in d["hallazgos"] if h[1] == k) for k in ETIQ}
    filas_imp = "".join(
        f'<tr><th scope="row">{g}</th><td class="num tachado">{a}</td><td class="num">{b}</td><td>{e(n)}</td></tr>'
        for g, a, b, n in IMPACTO)
    filas_com = "".join(
        "<tr><td>" + e(t) + "</td>" + "".join(
            f'<td class="marca">{"●" if m[g] else "–"}</td>' for g in GASES) + "</tr>"
        for t, m in COMUNES)
    pestanas = []
    for g, d in GASES.items():
        n = sum(h[1] == "critico" for h in d["hallazgos"])
        nombre = d["nombre"].rsplit("(", 1)[-1].rstrip(")")
        pestanas.append(
            f'<button type="button" role="tab" id="tab-{g}" aria-selected="false" aria-controls="panel-{g}" tabindex="-1" data-tab="{g}" title="{e(d["nombre"])}">'
            f'{e(nombre)} <span class="contador" aria-label="{n} crítico{"s" if n != 1 else ""}">{n}</span></button>')
    nav = "".join(pestanas)
    ayuda = '<p class="sub" style="margin:28px 0 0">Por libro, agrupados por hoja. Los críticos aparecen abiertos; haga clic en cualquier hallazgo para ver la captura y en la captura para ampliarla. En cada captura, la celda con error está en rojo y las celdas de referencia en amarillo, con su fórmula debajo.</p>'
    acciones = '<div class="acciones"><button type="button" data-acc="abrir">Abrir todos</button><button type="button" data-acc="cerrar">Cerrar todos</button></div>'
    cuerpo = "\n".join(
        f'<div role="tabpanel" id="panel-{g}" aria-labelledby="tab-{g}" tabindex="0" hidden>'
        f'{ayuda}{acciones}{seccion_gas(g, d)}</div>' for g, d in GASES.items())

    doc = f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Hallazgos FO-AM-132-02</title>
<style>
:root{{--fondo:#f5f6f8;--papel:#fff;--texto:#1c2230;--suave:#5c6576;--borde:#dde2ea;--acento:#0f5c8c;--sombra:0 1px 3px rgba(16,24,40,.06),0 1px 2px rgba(16,24,40,.04);
--c:#b42318;--c-f:#fef3f2;--m:#b54708;--m-f:#fffaeb;--n:#475467;--n-f:#f2f4f7}}
@media (prefers-color-scheme: dark){{:root:not([data-theme="light"]){{--fondo:#12151a;--papel:#1a1e25;--texto:#e7eaf0;--suave:#9aa3b2;--borde:#2c323d;--acento:#6cb6e8;--sombra:none;
--c:#f97066;--c-f:#2b1614;--m:#fdb022;--m-f:#2a2010;--n:#b0b8c5;--n-f:#232830}}}}
:root[data-theme="dark"]{{--fondo:#12151a;--papel:#1a1e25;--texto:#e7eaf0;--suave:#9aa3b2;--borde:#2c323d;--acento:#6cb6e8;--sombra:none;
--c:#f97066;--c-f:#2b1614;--m:#fdb022;--m-f:#2a2010;--n:#b0b8c5;--n-f:#232830}}
*{{box-sizing:border-box}} html{{scroll-behavior:smooth}}
body{{margin:0;background:var(--fondo);color:var(--texto);font:16px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
.barra{{position:sticky;top:0;z-index:5;background:var(--papel);border-bottom:1px solid var(--borde);display:flex;gap:8px;align-items:center;padding:8px 16px;max-width:100%}}
.pestanas{{display:flex;gap:4px;flex:1;min-width:0;overflow-x:auto}}
.pestanas button{{flex-shrink:0;border:0;border-bottom:3px solid transparent;background:transparent;color:var(--texto);padding:6px 12px;white-space:nowrap;font-size:14px;cursor:pointer}}
.pestanas button:hover{{background:var(--n-f);color:var(--acento)}}
.pestanas button[aria-selected="true"]{{border-bottom-color:var(--acento);color:var(--acento);font-weight:700}}
.pestanas button:focus-visible{{outline:2px solid var(--acento);outline-offset:-2px}}
@media (max-width:520px){{.barra{{padding:6px 8px;gap:4px}} .pestanas button{{padding:6px 7px;font-size:13px}} .barra .tema{{padding:4px 7px;font-size:12px}}}}
.contador{{display:inline-flex;align-items:center;justify-content:center;min-width:1.6em;height:1.6em;border-radius:50%;background:var(--c-f);color:var(--c);border:1px solid var(--c);font-size:12px;font-weight:700;margin-left:4px}}
.barra .tema{{margin-left:auto;flex-shrink:0;white-space:nowrap;border:1px solid var(--borde);background:var(--papel);color:var(--texto);border-radius:6px;padding:5px 10px;cursor:pointer;font-size:13px}}
main{{max-width:1080px;margin:0 auto;padding:32px 16px 80px}}
h1{{font-size:clamp(1.5rem,3vw,2rem);line-height:1.2;margin:0 0 6px}}
.sub{{color:var(--suave);margin:0 0 28px}}
.tarjetas{{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin-bottom:28px}}
.tarjeta{{background:var(--papel);border:1px solid var(--borde);border-radius:10px;padding:14px 16px;box-shadow:var(--sombra)}}
.tarjeta b{{display:block;font-size:1.8rem;line-height:1.1;font-variant-numeric:tabular-nums}}
.tarjeta span{{color:var(--suave);font-size:14px}}
.tarjeta.critico b{{color:var(--c)}} .tarjeta.mayor b{{color:var(--m)}} .tarjeta.menor b{{color:var(--n)}}
.bloque{{background:var(--papel);border:1px solid var(--borde);border-radius:10px;padding:20px 22px;margin-bottom:22px;box-shadow:var(--sombra)}}
.bloque h2{{margin:0 0 6px;font-size:1.2rem}} .bloque>p{{margin:0 0 14px;color:var(--suave);font-size:15px}}
.tabla{{overflow-x:auto}}
table{{border-collapse:collapse;width:100%;font-size:14.5px}}
th,td{{padding:8px 10px;border-bottom:1px solid var(--borde);text-align:left;vertical-align:top}}
thead th{{color:var(--suave);font-weight:600;font-size:13px;text-transform:uppercase;letter-spacing:.03em}}
td.num{{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap;font-weight:600}}
td.tachado{{color:var(--c);text-decoration:line-through;font-weight:500}}
td.marca{{text-align:center;color:var(--c);font-size:15px}}
.aviso{{margin-top:12px;font-size:14px;color:var(--suave);border-left:3px solid var(--m);padding:4px 0 4px 12px}}
.gas{{margin-top:44px;scroll-margin-top:60px}}
.gas-cab{{border-bottom:2px solid var(--borde);padding-bottom:10px;margin-bottom:8px}}
.gas h2{{margin:0;font-size:1.5rem}} .equipo{{margin:2px 0 8px;color:var(--suave);font-size:14px}}
.cuenta{{margin:0;display:flex;gap:6px;flex-wrap:wrap}}
.hoja h3{{font-size:1rem;margin:22px 0 8px;color:var(--acento)}}
.hoja-et{{font-size:12px;text-transform:uppercase;letter-spacing:.05em;color:var(--suave);font-weight:600;margin-right:4px}}
.pill{{display:inline-block;font-size:12px;font-weight:700;padding:2px 9px;border-radius:999px;white-space:nowrap}}
.pill.critico{{background:var(--c-f);color:var(--c)}} .pill.mayor{{background:var(--m-f);color:var(--m)}} .pill.menor{{background:var(--n-f);color:var(--n)}}
details.hallazgo{{background:var(--papel);border:1px solid var(--borde);border-left:4px solid var(--n);border-radius:8px;margin:8px 0;box-shadow:var(--sombra)}}
details.critico{{border-left-color:var(--c)}} details.mayor{{border-left-color:var(--m)}}
summary{{cursor:pointer;list-style:none;display:flex;gap:10px;align-items:baseline;flex-wrap:wrap;padding:12px 14px}}
summary::-webkit-details-marker{{display:none}}
summary::before{{content:"▸";color:var(--suave);transition:transform .15s}}
details[open] summary::before{{transform:rotate(90deg)}}
.h-tit{{font-weight:600;flex:1 1 280px}}
code.celdas{{font:12.5px ui-monospace,Consolas,monospace;background:var(--n-f);padding:2px 7px;border-radius:5px;color:var(--suave);overflow-wrap:anywhere}}
.h-cuerpo{{padding:0 16px 16px 34px}} .h-cuerpo p{{margin:0 0 12px}}
.h-cuerpo img{{display:block;max-width:100%;height:auto;border:1px solid var(--borde);border-radius:6px;background:#fff;padding:4px;cursor:zoom-in}}
.zoom{{position:fixed;inset:0;background:rgba(10,12,16,.88);display:none;align-items:center;justify-content:center;z-index:20;cursor:zoom-out;padding:20px}}
.zoom.on{{display:flex}} .zoom img{{max-width:100%;max-height:100%;background:#fff;border-radius:6px;padding:8px}}
.acciones{{display:flex;gap:8px;margin:14px 0 0}}
.acciones button{{border:1px solid var(--borde);background:var(--papel);color:var(--texto);border-radius:6px;padding:5px 10px;cursor:pointer;font-size:13px}}
footer{{margin-top:48px;color:var(--suave);font-size:13px;border-top:1px solid var(--borde);padding-top:14px}}
@media print{{.barra,.acciones{{display:none}} body{{background:#fff}} [role=tabpanel][hidden]{{display:block!important}} [role=tabpanel]:not(#panel-resumen){{break-before:page}} details{{break-inside:avoid}}}}
</style></head><body>
<nav class="barra" aria-label="Secciones del informe"><div class="pestanas" role="tablist" aria-label="Resumen y gases"><button type="button" role="tab" id="tab-resumen" aria-selected="true" aria-controls="panel-resumen" tabindex="0" data-tab="resumen">Resumen</button>{nav}</div><button class="tema" type="button">◐ Tema</button></nav>
<main>
<div role="tabpanel" id="panel-resumen" aria-labelledby="tab-resumen" tabindex="0">
<header id="resumen">
<h1>Revisión de las hojas de cálculo FO-AM-132-02</h1>
<p class="sub">Hallazgos principales de los cuatro libros de verificación de analizadores automáticos (O₃, NO₂, SO₂ y CO) · {fecha}</p>
</header>
<div class="tarjetas">
<div class="tarjeta"><b>4</b><span>libros revisados</span></div>
<div class="tarjeta critico"><b>{total["critico"]}</b><span>hallazgos críticos</span></div>
<div class="tarjeta mayor"><b>{total["mayor"]}</b><span>hallazgos mayores</span></div>
<div class="tarjeta menor"><b>{total["menor"]}</b><span>hallazgos menores</span></div>
</div>

<section class="bloque">
<h2>Impacto en la incertidumbre declarada</h2>
<p>En los cuatro libros la hoja «5. INCERTIDUMBRE» suma linealmente las contribuciones en vez de combinarlas en cuadratura, lo que infla el resultado.</p>
<div class="tabla"><table>
<thead><tr><th>Gas</th><th style="text-align:right">U declarada (suma lineal)</th><th style="text-align:right">U en cuadratura, mismas entradas</th><th>Nota</th></tr></thead>
<tbody>{filas_imp}</tbody></table></div>
<p class="aviso">La columna en cuadratura solo corrige la forma de combinar. No es una incertidumbre validada: las entradas siguen sin certificados ni k documentados y faltan fuentes (deriva, precisión intermedia, falta de ajuste), por lo que el valor final puede ser mayor.</p>
</section>

<section class="bloque">
<h2>Errores que se repiten entre libros</h2>
<p>Comparten el mismo formato, así que corregir la plantilla resuelve la mayoría de una sola vez.</p>
<div class="tabla"><table>
<thead><tr><th>Error</th>{"".join(f'<th style="text-align:center">{g}</th>' for g in GASES)}</tr></thead>
<tbody>{filas_com}</tbody></table></div>
</section>

</div>
{cuerpo}
<footer>Capturas generadas directamente de los archivos .xlsx entregados (valores y fórmulas almacenados). El detalle completo de cada hallazgo está en los informes de revisión por gas.</footer>
</main>
<div class="zoom" role="dialog" aria-label="Captura ampliada"><img alt=""></div>
<script>
(function () {{
  var pestanas = Array.from(document.querySelectorAll('[role=tab]'));
  function activar(pestana, enfocar) {{
    pestanas.forEach(function (p) {{
      var activa = p === pestana;
      p.setAttribute('aria-selected', activa ? 'true' : 'false');
      p.tabIndex = activa ? 0 : -1;
      document.getElementById(p.getAttribute('aria-controls')).hidden = !activa;
    }});
    if (enfocar) pestana.focus({{preventScroll:true}});
    pestana.scrollIntoView({{block:'nearest', inline:'nearest'}});
    history.replaceState(history.state, '', '#' + pestana.dataset.tab);
    window.scrollTo(0, 0);
  }}
  function desde_hash() {{
    activar(pestanas.find(function (p) {{ return '#' + p.dataset.tab === location.hash; }}) || pestanas[0], false);
  }}
  pestanas.forEach(function (p, i) {{
    p.addEventListener('click', function () {{ activar(p, false); }});
    p.addEventListener('keydown', function (ev) {{
      var indice;
      if (ev.key === 'ArrowLeft') indice = (i + pestanas.length - 1) % pestanas.length;
      else if (ev.key === 'ArrowRight') indice = (i + 1) % pestanas.length;
      else if (ev.key === 'Home') indice = 0;
      else if (ev.key === 'End') indice = pestanas.length - 1;
      else return;
      ev.preventDefault();
      activar(pestanas[indice], true);
    }});
  }});
  window.addEventListener('hashchange', desde_hash);
  desde_hash();
  var z = document.querySelector('.zoom'), zi = z.querySelector('img');
  document.querySelectorAll('.h-cuerpo img').forEach(function (i) {{
    i.addEventListener('click', function () {{ zi.src = i.src; zi.alt = i.alt; z.classList.add('on'); }});
  }});
  z.addEventListener('click', function () {{ z.classList.remove('on'); }});
  document.addEventListener('keydown', function (ev) {{ if (ev.key === 'Escape') z.classList.remove('on'); }});
  document.querySelectorAll('[data-acc]').forEach(function (b) {{
    b.addEventListener('click', function () {{
      var abrir = b.dataset.acc === 'abrir';
      var panel = b.closest('[role=tabpanel]');
      if (!panel.hidden) panel.querySelectorAll('details.hallazgo').forEach(function (d) {{ d.open = abrir; }});
    }});
  }});
  var r = document.documentElement;
  try {{ var t = localStorage.getItem('tema'); if (t) r.dataset.theme = t; }} catch (ev) {{}}
  document.querySelector('.tema').addEventListener('click', function () {{
    var osc = r.dataset.theme ? r.dataset.theme === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches;
    r.dataset.theme = osc ? 'light' : 'dark';
    try {{ localStorage.setItem('tema', r.dataset.theme); }} catch (ev) {{}}
  }});
  window.addEventListener('beforeprint', function () {{
    document.querySelectorAll('details.hallazgo').forEach(function (d) {{ d.open = true; }});
  }});
}})();
</script>
</body></html>"""
    salida = os.path.join(DIR, "resumen_hallazgos.html")
    with open(salida, "w", encoding="utf-8") as fh:
        fh.write(doc)
    print(salida)


if __name__ == "__main__":
    main()
