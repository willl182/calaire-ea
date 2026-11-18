#!/usr/bin/env python3
"""Genera la hoja de cálculo del ejercicio (curva de calibración, APOA-370).

Uso::

    python hoja_calculo.py   # requiere openpyxl

Lee las 3 curvas del archivo del cliente (solo lectura) y escribe
``ejercicio_curva_calibracion_APOA370.xlsx`` junto a este script. Todo
resultado es una fórmula de Excel: al cambiar la curva o t, se recalcula.
"""

from __future__ import annotations

from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.chart import Reference, ScatterChart, Series
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

HERE = Path(__file__).resolve().parent
CLIENTE = HERE.parents[2] / "aplicacion" / "FO-AM-132-02 Verificación Aire automático Ozono (O3) - 1FXNS3SH.xlsx"
SALIDA = HERE / "ejercicio_curva_calibracion_APOA370.xlsx"
HOJA_CLIENTE = "1. LIN, CURV DE CAL Y SENSI"
CLIENTE_SO2 = CLIENTE.with_name("FO-AM-132-02 Verificación Aire automático Dioxido de azufre (SO2) - 12LN5R3M.xlsx")
FOTOMETRO = "Fotómetro (O₃)"
CILINDRO = "Cilindro + dilución"

NIVELES = (0, 100, 200, 300, 400)
COLS = (("D", "E"), ("F", "G"), ("H", "I"), ("J", "K"), ("L", "M"))
FILA0 = (41, 78, 115)  # primera fila de datos de cada curva
N = 50
R0, R1 = 16, 16 + N - 1  # filas de datos en «Datos»
S0, S1 = 6, 6 + N - 1    # filas de cálculo en «Recta»

FONT = "Arial"
AZUL = Font(name=FONT, color="0000FF")
VERDE = Font(name=FONT, color="008000")
NEGRO = Font(name=FONT)
NEGRITA = Font(name=FONT, bold=True)
TITULO = Font(name=FONT, bold=True, size=14)
CABECERA = Font(name=FONT, bold=True, color="FFFFFF")
FONDO_CAB = PatternFill("solid", fgColor="1F4E78")
AMARILLO = PatternFill("solid", fgColor="FFFF00")
RESULTADO = PatternFill("solid", fgColor="DDEBF7")
FINO = Side(style="thin", color="BFBFBF")
BORDE = Border(top=FINO, bottom=FINO, left=FINO, right=FINO)
AJUSTE = Alignment(wrap_text=True, vertical="top")


def leer_cliente():
    """Devuelve, por curva, la lista de 50 (nivel, columnas, X, y) y metadatos."""
    ws = load_workbook(CLIENTE, data_only=True)[HOJA_CLIENTE]
    curvas = []
    for f0 in FILA0:
        filas = []
        for nivel, (cx, cy) in zip(NIVELES, COLS):
            for r in range(f0, f0 + 10):
                filas.append((nivel, f"{cx}{r}", f"{cy}{r}", ws[f"{cx}{r}"].value, ws[f"{cy}{r}"].value))
        fecha = ws.cell(f0 - 7, 21).value
        curvas.append({"filas": filas, "analista": ws.cell(f0 - 8, 21).value,
                       "fecha": fecha.date().isoformat() if fecha else ""})
    return curvas


def celda(ws, ref, valor, font=NEGRO, fmt=None, fill=None, borde=True, wrap=False):
    c = ws[ref]
    c.value = valor
    c.font = font
    if fmt:
        c.number_format = fmt
    if fill:
        c.fill = fill
    if borde:
        c.border = BORDE
    if wrap:
        c.alignment = AJUSTE
    return c


def cabecera(ws, fila, textos, col=1):
    for j, t in enumerate(textos):
        c = ws.cell(fila, col + j, t)
        c.font, c.fill, c.border = CABECERA, FONDO_CAB, BORDE
        c.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")


def anchos(ws, anchos_):
    for letra, a in anchos_.items():
        ws.column_dimensions[letra].width = a


def titulo(ws, texto, sub):
    ws["A1"].value, ws["A1"].font = texto, TITULO
    ws["A2"].value, ws["A2"].font = sub, Font(name=FONT, italic=True, color="595959")


def hoja_instrucciones(wb):
    ws = wb.active
    ws.title = "Instrucciones"
    titulo(ws, "Incertidumbre de la curva de calibración · HORIBA APOA-370 (O₃)",
           "Ejercicio: Método 1 (GUM H.3, mínimos cuadrados) y Método 2 (falta de ajuste EN 14625)")
    texto = [
        ("Qué hace este libro", ""),
        ("", "Desarrolla, con fórmulas, el ejercicio de la presentación «Curva de calibración e incertidumbre» "
             "con los datos reales del cliente: analizador HORIBA APOA-370, serie 1FXNS3SH."),
        ("Cómo usarlo", ""),
        ("1.", "En «Datos», celda C4, elija la curva (1, 2 o 3). En C6 elija la concentración t donde quiere la incertidumbre."),
        ("2.", "Recorra las hojas en orden: Datos → Recta → M1_GUM → M2_EN → Patrón → Resumen."),
        ("3.", "En Patrón!G5 seleccione Fotómetro (O₃) para el APOA-370 (opción inicial) o Cilindro + dilución para un contraste pedagógico SO₂. "
                "X siempre procede de Datos!C6, en ppb. Cambiar el patrón no convierte las curvas reales O₃ en curvas de otro gas."),
        ("4.", "En Patrón!B34:B42 están las entradas del cilindro y MFC. Los porcentajes se introducen como porcentajes de Excel (por ejemplo 1.5%). "
                "B41:B42 son sesgos relativos al caudal, por defecto cero; G11 = Sí los incluye como semianchos rectangulares |sesgo|/√3. "
                "No los incluya de nuevo si ya se corrigieron. No copie errores %FE como % de lectura: convierta con FE/Q."),
        ("5.", "Patrón!G8 es el u(X) seleccionado que alimenta Resumen!B7. "
                "G10 avisa del dominio. Revise k de cada certificado y la base de los % MFC: aquí se suponen relativos al caudal; "
                "si fueran %FE, conviértalos antes. Las fórmulas negras y los enlaces verdes no se editan."),
        ("Código de colores", ""),
        ("Azul", "Dato de entrada (copiado del archivo del cliente o de la norma)."),
        ("Azul + fondo amarillo", "Celda que usted puede cambiar (curva, t, l_h, k, selector, cilindro, MFC y sesgos)."),
        ("Verde", "Enlace a otra hoja de este libro."),
        ("Negro", "Fórmula."),
        ("Fondo celeste", "Resultado principal de la hoja."),
        ("Fuentes", ""),
        ("Datos", "FO-AM-132-02 Verificación Aire automático Ozono (O3) - 1FXNS3SH.xlsx, hoja «1. LIN, CURV DE CAL Y SENSI», "
                  "filas 41–50 (curva 1), 78–87 (curva 2), 115–124 (curva 3)."),
        ("Fotómetro", "Mismo archivo O₃, hoja «5. INCERTIDUMBRE», F79 (polinomio expandido); contraste T101, R101 y T13. No es una curva de corrección."),
        ("Cilindro / MFC", f"{CLIENTE_SO2.name}, hoja «5. INCERTIDUMBRE»: T13 = 20.2 ppm, T14 = 1.5%, T16 gas = 0.42%, T15 aire = 0.54%. "
                            "k_cil = 2 es supuesto pedagógico a confirmar en el certificado (T18 = 2 es el k global del cliente). "
                            "MFC: datos facilitados por el usuario, certificado CAL_9197_6103_2402313, imágenes 10/11 del archivo O₃, k = 2. "
                            "Base de U (%) no explícita: supuesto % del caudal, pendiente confirmar."),
        ("Límites del modelo", "Cilindro y MFC independientes; sin impurezas del aire cero por falta de dato. Los sesgos opcionales son límites residuales, "
                                "no correcciones aplicadas ni datos reales inferidos. El modelo de cilindro no representa NO₂ por GPT. "
                                "En O₃ no se añaden MFC al fotómetro: confirmar el control del 6103 antes de sumar posibles efectos duplicados."),
        ("Método 1", "JCGM 100:2008 (GUM), Anexo H.3, ec. H.13."),
        ("Método 2", "EN 14625:2012, Anexo A y ec. E.11. Con 5 niveles el diseño no cumple el Anexo A (pide ≥ 6): cálculo ilustrativo."),
        ("Unidades", "1 ppb = 1 nmol/mol."),
    ]
    for i, (a, b) in enumerate(texto, start=4):
        ws.cell(i, 1, a).font = NEGRITA if not b or a in ("Azul", "Azul + fondo amarillo", "Verde", "Negro", "Fondo celeste") else NEGRO
        c = ws.cell(i, 2, b)
        c.font, c.alignment = NEGRO, AJUSTE
        if a == "Azul":
            ws.cell(i, 1).font = AZUL
        elif a == "Azul + fondo amarillo":
            ws.cell(i, 1).font, ws.cell(i, 1).fill = AZUL, AMARILLO
        elif a == "Verde":
            ws.cell(i, 1).font = VERDE
        elif a == "Fondo celeste":
            ws.cell(i, 1).fill = RESULTADO
        ws.row_dimensions[i].height = max(20, 15 * ((len(b) + 104) // 105))
    anchos(ws, {"A": 24, "B": 110})


def hoja_datos(wb, curvas):
    ws = wb.create_sheet("Datos")
    titulo(ws, "Datos · las 50 mediciones de cada curva",
           "Fuente: archivo del cliente, hoja «1. LIN, CURV DE CAL Y SENSI». X = salida del calibrador; y = respuesta del analizador.")
    celda(ws, "A4", "Curva seleccionada (1, 2 o 3):", NEGRITA, borde=False)
    celda(ws, "C4", 1, AZUL, fill=AMARILLO)
    dv = DataValidation(type="list", formula1='"1,2,3"', allow_blank=False)
    ws.add_data_validation(dv)
    dv.add("C4")

    cabecera(ws, 5, ["Parámetro", "", "Valor", "Unidad", "Fuente / qué es", "", "", "", "", "", ""])
    ws.merge_cells("E5:K5")
    params = [
        (6, "t: concentración de evaluación", 120, "ppb", "Punto donde se calcula la incertidumbre de la recta (Método 1)", True),
        (7, "l_h: nivel de evaluación EN", 120, "ppb", "EN 14625: nivel horario del ejemplo informativo; aquí igual a t", True),
        (8, "k: cobertura de salida / fotómetro", 2, "—", "Fotómetro k = 2 (≈ 95 %); también k de salida ilustrativa en Resumen. Cilindro/MFC tienen k propios en Patrón.", True),
        (9, "Criterio r_max", 4, "%", "EN 14625, Tabla 1: criterio de aceptación de la falta de ajuste", False),
        (10, "m₃ (certificado)", 1.3e-8, "ppb⁻²", "Hoja «5. INCERTIDUMBRE»!F79: U_exp(x) = m₃x³ + m₂x² + m₁x + b", False),
        (11, "m₂ (certificado)", -5.8e-6, "ppb⁻¹", "Idem", False),
        (12, "m₁ (certificado)", 5e-3, "—", "Idem", False),
        (13, "b (certificado)", 0.62, "ppb", "Idem; válido de 0 a 500 ppb", False),
    ]
    for fila, nombre, valor, unidad, fuente, editable in params:
        ws.merge_cells(f"A{fila}:B{fila}")
        celda(ws, f"A{fila}", nombre)
        celda(ws, f"C{fila}", valor, AZUL, fill=AMARILLO if editable else None,
              fmt="0.0E+00" if abs(valor) < 1e-3 else "General")
        celda(ws, f"D{fila}", unidad)
        ws.merge_cells(f"E{fila}:K{fila}")
        celda(ws, f"E{fila}", fuente, wrap=True)

    cabecera(ws, 15, ["i", "Nivel (ppb)", "Celdas cliente (curva 1)",
                      "X curva 1", "y curva 1", "X curva 2", "y curva 2", "X curva 3", "y curva 3",
                      "X seleccionada (ppb)", "y seleccionada (ppb)"])
    for k in range(N):
        r = R0 + k
        nivel, cx, cy, _, _ = curvas[0]["filas"][k]
        celda(ws, f"A{r}", k + 1)
        celda(ws, f"B{r}", nivel, AZUL)
        celda(ws, f"C{r}", f"{cx} / {cy}", AZUL)
        for j, cur in enumerate(curvas):
            _, ccx, ccy, x, y = cur["filas"][k]
            cx_ = celda(ws, f"{'DFH'[j]}{r}", x, AZUL, fmt="0.00")
            cy_ = celda(ws, f"{'EGI'[j]}{r}", y, AZUL, fmt="0.00")
            for c, origen in ((cx_, ccx), (cy_, ccy)):
                c.comment = Comment(f"Fuente: {CLIENTE.name}, hoja «{HOJA_CLIENTE}», {origen} (curva {j + 1}). Copia de solo lectura.", "CALAIRE")
        celda(ws, f"J{r}", f"=CHOOSE($C$4,D{r},F{r},H{r})", fmt="0.00", fill=RESULTADO)
        celda(ws, f"K{r}", f"=CHOOSE($C$4,E{r},G{r},I{r})", fmt="0.00", fill=RESULTADO)
    ws["C15"].comment = Comment("Celdas de la curva 1. Curva 2: mismas columnas, filas 78–87. Curva 3: filas 115–124.", "CALAIRE")

    cabecera(ws, 15, ["Curva", "Analista (código)", "Fecha", "Filas en hoja cliente"], col=13)
    for j, cur in enumerate(curvas):
        r = 16 + j
        celda(ws, f"M{r}", j + 1)
        celda(ws, f"N{r}", cur["analista"], AZUL).comment = Comment(
            f"Fuente: {CLIENTE.name}, «{HOJA_CLIENTE}»!U{FILA0[j] - 8}.", "CALAIRE")
        celda(ws, f"O{r}", cur["fecha"], AZUL).comment = Comment(
            f"Fuente: {CLIENTE.name}, «{HOJA_CLIENTE}»!U{FILA0[j] - 7}.", "CALAIRE")
        celda(ws, f"P{r}", f"{FILA0[j]}–{FILA0[j] + 9}", AZUL)
    celda(ws, "M20", "Analista 1: Sofia Forero; analista 2: Maycol Vasquez (hoja «5. INCERTIDUMBRE», I26/T26).", borde=False)
    anchos(ws, {"A": 8, "B": 12, "C": 14, "D": 11, "E": 11, "F": 11, "G": 11, "H": 11, "I": 11, "J": 14, "K": 14,
                "L": 3, "M": 8, "N": 16, "O": 12, "P": 18})
    ws.column_dimensions["E"].width = 11
    ws.freeze_panes = "A16"
    # La columna E de parámetros necesita ancho: se usa la fila de parámetros con ajuste de texto.
    for fila in range(6, 14):
        ws.row_dimensions[fila].height = 18


def hoja_recta(wb):
    ws = wb.create_sheet("Recta")
    titulo(ws, "Paso 0 (común) · Ajustar la recta y = A + B·X por mínimos cuadrados",
           "Cada fila es una medición. Las columnas E–K son los cálculos intermedios; la fila 56 los suma.")
    cabecera(ws, 5, ["i", "Nivel (ppb)", "Xᵢ (ppb)", "yᵢ (ppb)", "Xᵢ − X̄", "(Xᵢ − X̄)²", "yᵢ − ȳ",
                     "(Xᵢ − X̄)(yᵢ − ȳ)", "ŷᵢ = A + B·Xᵢ", "eᵢ = yᵢ − ŷᵢ", "eᵢ²"])
    for k in range(N):
        r, d = S0 + k, R0 + k
        celda(ws, f"A{r}", f"=Datos!A{d}", VERDE)
        celda(ws, f"B{r}", f"=Datos!B{d}", VERDE)
        celda(ws, f"C{r}", f"=Datos!J{d}", VERDE, "0.00")
        celda(ws, f"D{r}", f"=Datos!K{d}", VERDE, "0.00")
        celda(ws, f"E{r}", f"=C{r}-$N$9", fmt="0.0000")
        celda(ws, f"F{r}", f"=E{r}^2", fmt="#,##0.0000")
        celda(ws, f"G{r}", f"=D{r}-$N$10", fmt="0.0000")
        celda(ws, f"H{r}", f"=E{r}*G{r}", fmt="#,##0.0000")
        celda(ws, f"I{r}", f"=$N$14+$N$13*C{r}", fmt="0.0000")
        celda(ws, f"J{r}", f"=D{r}-I{r}", fmt="0.0000")
        celda(ws, f"K{r}", f"=J{r}^2", fmt="0.0000")
    t = S1 + 1
    celda(ws, f"A{t}", "Σ", NEGRITA)
    for col in "CDEFGHJK":
        celda(ws, f"{col}{t}", f"=SUM({col}{S0}:{col}{S1})", NEGRITA, "#,##0.0000")

    cabecera(ws, 5, ["Resultado del Paso 0", "Valor", "Unidad", "Fórmula / qué significa"], col=13)
    filas = [
        (6, "n: número de mediciones", f"=COUNT(C{S0}:C{S1})", "—", "Cuenta las parejas (X, y)", "0"),
        (7, "ΣX", f"=C{t}", "ppb", "Suma de las 50 salidas del calibrador", "#,##0.00"),
        (8, "Σy", f"=D{t}", "ppb", "Suma de las 50 lecturas del analizador", "#,##0.00"),
        (9, "X̄: promedio de X", "=N7/N6", "ppb", "X̄ = ΣX / n", "0.0000"),
        (10, "ȳ: promedio de y", "=N8/N6", "ppb", "ȳ = Σy / n", "0.0000"),
        (11, "Σ(Xᵢ − X̄)²", f"=F{t}", "ppb²", "Suma de la columna F: cuánto se reparten las X", "#,##0.0000"),
        (12, "Σ(Xᵢ − X̄)(yᵢ − ȳ)", f"=H{t}", "ppb²", "Suma de la columna H", "#,##0.0000"),
        (13, "B: pendiente", "=N12/N11", "—", "B = Σ(X−X̄)(y−ȳ) / Σ(X−X̄)²; ideal 1", "0.000000"),
        (14, "A: intercepto", "=N10-N13*N9", "ppb", "A = ȳ − B·X̄; ideal 0", "0.0000"),
        (15, "Comprobación B (PENDIENTE)", f"=SLOPE(D{S0}:D{S1},C{S0}:C{S1})", "—", "Debe coincidir con N13", "0.000000"),
        (16, "Comprobación A (INTERSECCION.EJE)", f"=INTERCEPT(D{S0}:D{S1},C{S0}:C{S1})", "ppb", "Debe coincidir con N14", "0.0000"),
        (17, "Σeᵢ²: suma de residuos al cuadrado", f"=K{t}", "ppb²", "Suma de la columna K; se usa en el Método 1", "0.0000"),
        (18, "Σeᵢ (comprobación)", f"=J{t}", "ppb", "En mínimos cuadrados siempre da 0", "0.0000"),
    ]
    for fila, nombre, f, unidad, expl, fmt in filas:
        celda(ws, f"M{fila}", nombre)
        celda(ws, f"N{fila}", f, fmt=fmt, fill=RESULTADO if fila in (13, 14) else None)
        celda(ws, f"O{fila}", unidad)
        celda(ws, f"P{fila}", expl, wrap=True)

    ch = ScatterChart()
    ch.title = "Residuos eᵢ por concentración"
    ch.style = 13
    ch.x_axis.title = "Salida del calibrador X (ppb)"
    ch.y_axis.title = "Residuo e (ppb)"
    serie = Series(Reference(ws, min_col=10, min_row=S0, max_row=S1), Reference(ws, min_col=3, min_row=S0, max_row=S1), title="eᵢ")
    serie.marker.symbol = "circle"
    serie.marker.size = 7
    serie.graphicalProperties.line.noFill = True
    ch.series.append(serie)
    ch.legend = None
    ch.x_axis.number_format = "0"
    ch.y_axis.number_format = "0.0"
    ch.height, ch.width = 9, 17
    ws.add_chart(ch, "M21")
    anchos(ws, {"A": 6, "B": 10, "C": 11, "D": 11, "E": 11, "F": 14, "G": 11, "H": 18, "I": 14, "J": 12, "K": 10,
                "L": 3, "M": 34, "N": 16, "O": 8, "P": 48})
    ws.freeze_panes = "A6"


def hoja_m1(wb):
    ws = wb.create_sheet("M1_GUM")
    titulo(ws, "Método 1 · GUM H.3: incertidumbre de la recta en t",
           "Columna D: origen t₀ = X̄ (recomendado). Columna E: t₀ = 0 (lo que reporta Excel). Ambas deben dar el mismo u_c[b(t)].")
    cabecera(ws, 5, ["Paso", "Magnitud", "Fórmula", "t₀ = X̄", "t₀ = 0", "Unidad", "Qué significa"])
    R = "Recta!"
    filas = [
        (6, "1", "n", "", f"={R}N6", f"={R}N6", "—", "Número de mediciones"),
        (7, "1", "Σeᵢ²", "", f"={R}N17", f"={R}N17", "ppb²", "Suma de residuos al cuadrado (hoja Recta, columna K)"),
        (8, "1", "s²: varianza residual", "Σeᵢ² / (n − 2)", "=D7/(D6-2)", "=E7/(E6-2)", "ppb²", "Se divide entre n − 2: grados de libertad"),
        (9, "1", "s: desviación estándar residual", "√s²", "=SQRT(D8)", "=SQRT(E8)", "ppb", "Cuánto se alejan, típicamente, los puntos de la recta"),
        (10, "1", "s (comprobación ERROR.TIPICO.XY)", "", f"=STEYX({R}D{S0}:D{S1},{R}C{S0}:C{S1})", "", "ppb", "Debe coincidir con D9"),
        (11, "2", "t₀: origen elegido", "", f"={R}N9", 0, "ppb", "Punto del eje X desde el que se escribe la recta"),
        (12, "2", "Σθᵢ", "ΣX − n·t₀", f"={R}N7-D6*D11", f"={R}N7-E6*E11", "ppb", "θᵢ = Xᵢ − t₀. Con t₀ = X̄ vale 0"),
        (13, "2", "Σθᵢ²", "Σ(Xᵢ − t₀)²", f"=SUMPRODUCT(({R}$C${S0}:$C${S1}-D11)^2)",
         f"=SUMPRODUCT(({R}$C${S0}:$C${S1}-E11)^2)", "ppb²", "Con t₀ = X̄ es Σ(Xᵢ − X̄)²"),
        (14, "2", "D: determinante de las ecuaciones normales", "n·Σθᵢ² − (Σθᵢ)²", "=D6*D13-D12^2", "=E6*E13-E12^2", "ppb²",
         "Qué tan repartidos están los niveles en X; no cambia con t₀"),
        (15, "3", "u(y₁): incertidumbre del valor en t₀", "√(s²·Σθᵢ² / D)", "=SQRT(D8*D13/D14)", "=SQRT(E8*E13/E14)", "ppb",
         "GUM H.13c. Con t₀ = X̄ es s/√n"),
        (16, "3", "u(y₂): incertidumbre de la pendiente", "√(n·s² / D)", "=SQRT(D6*D8/D14)", "=SQRT(E6*E8/E14)", "—", "GUM H.13d"),
        (17, "4", "r(y₁, y₂): correlación", "−Σθᵢ / √(n·Σθᵢ²)", "=-D12/SQRT(D6*D13)", "=-E12/SQRT(E6*E13)", "—",
         "GUM H.13e. Con t₀ = X̄ vale 0"),
        (18, "5", "t: concentración de evaluación", "", "=Datos!$C$6", "=Datos!$C$6", "ppb", "Se cambia en Datos!C6"),
        (19, "5", "Término 1", "u²(y₁)", "=D15^2", "=E15^2", "ppb²", "Duda del valor de la recta en t₀"),
        (20, "5", "Término 2", "(t − t₀)²·u²(y₂)", "=(D18-D11)^2*D16^2", "=(E18-E11)^2*E16^2", "ppb²", "Duda de la pendiente × distancia"),
        (21, "5", "Término 3", "2(t − t₀)·u(y₁)·u(y₂)·r", "=2*(D18-D11)*D15*D16*D17", "=2*(E18-E11)*E15*E16*E17", "ppb²",
         "Correlación; con t₀ = X̄ vale 0"),
        (22, "5", "u_c²[b(t)]", "Término 1 + 2 + 3", "=SUM(D19:D21)", "=SUM(E19:E21)", "ppb²", "Varianza de la recta en t"),
        (23, "5", "u_c[b(t)]: incertidumbre de la recta en t", "√u_c²", "=SQRT(D22)", "=SQRT(E22)", "ppb", "RESULTADO del Método 1"),
        (24, "✘", "Error típico: t₀ = 0 sin correlación", "√(Término 1 + Término 2)", "", "=SQRT(E19+E20)", "ppb",
         "Lo que sale si se usan los errores de ESTIMACION.LINEAL y se olvida r: sobreestima"),
    ]
    for fila, paso, nombre, formula, fd, fe, unidad, expl in filas:
        celda(ws, f"A{fila}", paso)
        celda(ws, f"B{fila}", nombre, wrap=True)
        celda(ws, f"C{fila}", formula, wrap=True)
        enlace = lambda v: VERDE if isinstance(v, str) and v.startswith("=") and "!" in v and "SUMPRODUCT" not in v and "STEYX" not in v else NEGRO
        fmt = "0.000000" if fila in (16, 17) else ("#,##0.0000" if fila in (13, 14) else "0.0000")
        celda(ws, f"D{fila}", fd, enlace(fd), fmt, fill=RESULTADO if fila == 23 else None)
        celda(ws, f"E{fila}", fe, AZUL if fe == 0 else enlace(fe), fmt, fill=RESULTADO if fila == 23 else None)
        celda(ws, f"F{fila}", unidad)
        celda(ws, f"G{fila}", expl, wrap=True)
    ws["E11"].comment = Comment("Dato fijo: origen en 0 ppb, para comprobar que el resultado no depende de t₀.", "CALAIRE")

    celda(ws, "A27", "Forma de embudo: u_c[b(t)] para distintas concentraciones", NEGRITA, borde=False)
    cabecera(ws, 28, ["t (ppb)", "u_c[b(t)] (ppb)"])
    for j, tv in enumerate(range(0, 425, 25)):
        r = 29 + j
        celda(ws, f"A{r}", tv, AZUL)
        celda(ws, f"B{r}", f"=SQRT($D$15^2+(A{r}-$D$11)^2*$D$16^2)", fmt="0.0000")
    ch = ScatterChart()
    ch.title = "Incertidumbre de la recta según t"
    ch.style = 13
    ch.x_axis.title = "t (ppb)"
    ch.y_axis.title = "u_c[b(t)] (ppb)"
    s = Series(Reference(ws, min_col=2, min_row=29, max_row=45), Reference(ws, min_col=1, min_row=29, max_row=45), title="u_c")
    s.smooth = True
    ch.series.append(s)
    ch.legend = None
    ch.x_axis.number_format = "0"
    ch.y_axis.number_format = "0.00"
    ch.height, ch.width = 8, 15
    ws.add_chart(ch, "D27")
    anchos(ws, {"A": 7, "B": 34, "C": 24, "D": 15, "E": 15, "F": 8, "G": 52})


def hoja_m2(wb):
    ws = wb.create_sheet("M2_EN")
    titulo(ws, "Método 2 · Falta de ajuste según EN 14625",
           "Se usa la MISMA recta del Paso 0. Se promedian las réplicas de cada nivel y se busca el nivel que peor se ajusta.")
    R = "Recta!"
    cabecera(ws, 4, ["Paso 1 · ¿El ensayo sirve?", "Valor", "Exigido", "¿Cumple?"])
    celda(ws, "A5", "Número de niveles (incluido el cero)")
    celda(ws, "B5", "=COUNT(A12:A16)")
    celda(ws, "C5", 6, AZUL)
    celda(ws, "D5", '=IF(B5>=C5,"Sí","No: cálculo ilustrativo")')
    celda(ws, "A6", "Mínimo de réplicas por nivel")
    celda(ws, "B6", "=MIN(B12:B16)")
    celda(ws, "C6", 5, AZUL)
    celda(ws, "D6", '=IF(B6>=C6,"Sí","No")')
    ws["C5"].comment = Comment("EN 14625:2012, Anexo A: al menos 6 niveles incluido el cero y 5 réplicas por nivel.", "CALAIRE")

    celda(ws, "A9", "Pasos 2 y 3 · Promedio y residuo de cada nivel", NEGRITA, borde=False)
    cabecera(ws, 11, ["Nivel c (ppb)", "N_c: réplicas", "ΣX del nivel", "X̄_c (ppb)", "Σy del nivel", "ȳ_c (ppb)",
                      "Recta A + B·X̄_c (ppb)", "r_c = ȳ_c − recta (ppb)", "r_c,rel = 100·r_c/X̄_c (%)", "|r_c,rel| (%)"])
    rng_b, rng_c, rng_d = f"{R}$B${S0}:$B${S1}", f"{R}$C${S0}:$C${S1}", f"{R}$D${S0}:$D${S1}"
    for j, nivel in enumerate(NIVELES):
        r = 12 + j
        celda(ws, f"A{r}", nivel, AZUL)
        celda(ws, f"B{r}", f"=COUNTIF({rng_b},A{r})", fmt="0")
        celda(ws, f"C{r}", f"=SUMIF({rng_b},A{r},{rng_c})", fmt="#,##0.00")
        celda(ws, f"D{r}", f"=C{r}/B{r}", fmt="0.000")
        celda(ws, f"E{r}", f"=SUMIF({rng_b},A{r},{rng_d})", fmt="#,##0.00")
        celda(ws, f"F{r}", f"=E{r}/B{r}", fmt="0.000")
        celda(ws, f"G{r}", f"={R}$N$14+{R}$N$13*D{r}", fmt="0.000")
        celda(ws, f"H{r}", f"=F{r}-G{r}", fmt="0.000")
        celda(ws, f"I{r}", f'=IF(A{r}=0,"no aplica",100*H{r}/D{r})', fmt="0.000")
        celda(ws, f"J{r}", f'=IF(ISNUMBER(I{r}),ABS(I{r}),"")', fmt="0.000")
    celda(ws, "A17", "En el nivel 0 no se calcula el %: se dividiría entre cero. Se revisa en ppb (columna H).", borde=False)

    cabecera(ws, 19, ["Pasos 4 y 5", "Valor", "Unidad", "Fórmula / qué significa"])
    filas = [
        (20, "r_max: residuo relativo máximo", "=MAX(J12:J16)", "%", "Mayor |r_c,rel| sin contar el cero", "0.000"),
        (21, "Nivel donde ocurre", "=INDEX(A12:A16,MATCH(B20,J12:J16,0))", "ppb", "El nivel que peor se ajusta", "0"),
        (22, "Criterio EN", "=Datos!C9", "%", "EN 14625, Tabla 1 (criterio de aceptación, no dato para el presupuesto)", "0"),
        (23, "¿Cumple el criterio?", '=IF(B20<=B22,"CUMPLE","NO CUMPLE")', "", "Compara r_max con el criterio", None),
        (24, "l_h: nivel de evaluación", "=Datos!C7", "ppb", "Se cambia en Datos!C7", "0"),
        (25, "u_l,lh: incertidumbre por falta de ajuste", "=B20/100*B24/SQRT(3)", "ppb",
         "(r_max/100)·l_h/√3; distribución rectangular (EN 14625, ec. E.11). RESULTADO del Método 2", "0.0000"),
    ]
    for fila, nombre, f, unidad, expl, fmt in filas:
        celda(ws, f"A{fila}", nombre, wrap=True)
        celda(ws, f"B{fila}", f, VERDE if f.startswith("=Datos") else NEGRO, fmt, fill=RESULTADO if fila == 25 else None)
        celda(ws, f"C{fila}", unidad)
        celda(ws, f"D{fila}", expl, wrap=True)
    anchos(ws, {"A": 36, "B": 14, "C": 13, "D": 44, "E": 13, "F": 12, "G": 16, "H": 16, "I": 18, "J": 12})
    ws.row_dimensions[11].height = 45


def hoja_patron(wb):
    ws = wb.create_sheet("Patrón")
    titulo(ws, "Incertidumbre del patrón · fotómetro o cilindro + dilución",
           "Fotómetro O₃: U_exp(x) = m₃x³ + m₂x² + m₁x + b (ppb, k = 2). Es incertidumbre, no corrección: X se usa tal cual.")
    cabecera(ws, 4, ["Magnitud", "Valor", "Unidad", "Fórmula / qué significa"])
    P = "Datos!$C$"
    filas = [
        (5, "x: concentración evaluada", "=Datos!C6", "ppb", "Igual a t (Datos!C6)", "0"),
        (6, "U_exp(x): incertidumbre expandida", f"={P}10*B5^3+{P}11*B5^2+{P}12*B5+{P}13", "ppb", "Polinomio del certificado", "0.0000"),
        (7, "k: factor de cobertura", "=Datos!C8", "—", "Certificado", "0"),
        (8, "u(X): incertidumbre estándar del patrón", "=B6/B7", "ppb", "Se divide UNA sola vez entre k. RESULTADO", "0.0000"),
        (9, "u(X) relativa del fotómetro", '=IF(B5=0,"",B8/B5)', "%", "Cambia con la concentración; no definida en cero", "0.000%"),
    ]
    for fila, nombre, f, unidad, expl, fmt in filas:
        celda(ws, f"A{fila}", nombre)
        celda(ws, f"B{fila}", f, VERDE if f.startswith("=Datos") else NEGRO, fmt, fill=RESULTADO if fila == 8 else None)
        celda(ws, f"C{fila}", unidad)
        celda(ws, f"D{fila}", expl, wrap=True)

    celda(ws, "A12", "Tabla: el % cambia con la concentración", NEGRITA, borde=False)
    cabecera(ws, 13, ["x (ppb)", "U_exp (ppb)", "u(X) (ppb)", "u(X)/x (%)"])
    for j, x in enumerate((80, 100, 120, 200, 300, 400, 500)):
        r = 14 + j
        celda(ws, f"A{r}", x, AZUL)
        celda(ws, f"B{r}", f"={P}10*A{r}^3+{P}11*A{r}^2+{P}12*A{r}+{P}13", fmt="0.0000")
        celda(ws, f"C{r}", f"=B{r}/{P}8", fmt="0.0000")
        celda(ws, f"D{r}", f"=C{r}/A{r}", fmt="0.000%")

    celda(ws, "A23", "Contraste con la hoja del cliente (5. INCERTIDUMBRE)", NEGRITA, borde=False)
    cabecera(ws, 24, ["Magnitud", "Valor", "Unidad", "Comentario"])
    celda(ws, "A25", "T101 usado por el cliente (u relativa del fotómetro)")
    celda(ws, "B25", 0.0031, AZUL, "0.00000")
    ws["B25"].comment = Comment("Archivo del cliente, hoja «5. INCERTIDUMBRE», T101 = R101/200 con R101 = T13 = 0.62 (escrito a mano).", "CALAIRE")
    celda(ws, "C25", "fracción")
    celda(ws, "D25", "T101 = T13/200, con T13 = 0.62 escrito a mano (origen no documentado)", wrap=True)
    celda(ws, "A26", "u relativa según el certificado a 80 ppb (equivale a H79)")
    celda(ws, "B26", f"=({P}10*80^3+{P}11*80^2+{P}12*80+{P}13)/({P}8*80)", fmt="0.00000")
    celda(ws, "C26", "fracción")
    celda(ws, "D26", "U_exp(80)/(k·80): lo que corresponde al certificado en el punto de 80 ppb", wrap=True)
    celda(ws, "A27", "Razón certificado / usado")
    celda(ws, "B27", "=B26/B25", fmt="0.00")
    celda(ws, "C27", "—")
    celda(ws, "D27", "Discrepancia ≈ 2: confirmar origen de T13 y aplicación de k antes de concluir un error del cliente.", wrap=True)

    # El panel de selección no altera los cálculos originales del fotómetro.
    cabecera(ws, 4, ["Selección del patrón", "Valor", "Qué significa"], col=6)
    celda(ws, "F5", "Tipo de patrón")
    celda(ws, "G5", FOTOMETRO, AZUL, fill=AMARILLO)
    celda(ws, "H5", "APOA-370: mantener Fotómetro (O₃). Cilindro es solo un contraste pedagógico SO₂.", wrap=True)
    dv = DataValidation(type="list", formula1=f'"{FOTOMETRO},{CILINDRO}"', allow_blank=False)
    dv.errorTitle, dv.error, dv.showErrorMessage = "Seleccione un patrón", "Use la lista desplegable.", True
    dv.errorStyle = "stop"
    ws.add_data_validation(dv)
    dv.add("G5")
    celda(ws, "F6", "X: concentración de evaluación (ppb)")
    celda(ws, "G6", "=Datos!C6", VERDE, "0.0000")
    celda(ws, "H6", "La concentración se cambia solo en Datos!C6. No se modifican las curvas O₃.", wrap=True)
    celda(ws, "F8", "u(X) seleccionado (ppb)", NEGRITA)
    celda(ws, "G8", f'=IF(G5="{FOTOMETRO}",B8,B54)', fmt="0.0000", fill=RESULTADO)
    celda(ws, "H8", "Único resultado del patrón utilizado por Resumen!B7.", wrap=True)
    celda(ws, "F9", "u_rel(X) seleccionado")
    celda(ws, "G9", '=IF(G6=0,"",G8/G6)', fmt="0.000%")
    celda(ws, "F10", "Comprobación del dominio")
    celda(ws, "G10", f'=IF(G5="{FOTOMETRO}",IF(AND(G6>=0,G6<=500),"OK: 0–500 ppb","Fuera de rango"),IF(AND(G6>=0,G6<B43),"OK: 0 ≤ X < C_cil","Fuera de rango"))', wrap=True)
    celda(ws, "H10", "No utilizar resultados fuera del dominio. En cero no existe u_rel del fotómetro.", wrap=True)
    celda(ws, "F11", "¿Incluir sesgos MFC rectangulares?")
    celda(ws, "G11", "No", AZUL, fill=AMARILLO)
    celda(ws, "H11", "Sí: incorpora B41:B42 como límites residuales independientes. No afecta al modo fotómetro.", wrap=True)
    dv = DataValidation(type="list", formula1='"No,Sí"', allow_blank=False)
    dv.showErrorMessage, dv.errorStyle = True, "stop"
    ws.add_data_validation(dv)
    dv.add("G11")
    celda(ws, "F13", "Fuentes y supuestos", NEGRITA)
    notas = [
        "MFC: U gas 0.42%, U aire 0.54%, k = 2. Datos del usuario; coinciden con SO₂ hoja 5 T16/T15. Certificado Ambientalia CAL_9197_6103_2402313 (O₃ xl/media/image11.png gas e image10.png aire).",
        "La U MFC se interpreta aquí relativa al caudal: el certificado solo indica %. Confirmar la base; si es %FE, convertir U_rel = U_FE·FE/Q antes de usarla.",
        "Los errores MFC de la verificación son %FE, no % de lectura. Para B41:B42: sesgo_rel = (error_%FE/100)·FE/Q; requiere FE y Q en la misma unidad. No se importan sesgos reales sin esa conversión.",
        "Sesgo ≠ U. El tratamiento rectangular es un supuesto conservador para un residuo acotado por |sesgo|, no una corrección. Si ya se corrigió, no volver a incluirlo; no se afirma si el cliente corrigió.",
        "Cilindro/MFC se suponen independientes. Sin término de aire cero por falta de datos; añadirlo si está documentado. Modelo de cilindro no válido para NO₂ por GPT.",
        "O₃: no sumar MFC al fotómetro por defecto. Confirmar el modo de control del Environics 6103 para evitar posible doble conteo.",
    ]
    for r, nota in enumerate(notas, 14):
        ws.merge_cells(start_row=r, start_column=6, end_row=r, end_column=8)
        celda(ws, f"F{r}", nota, wrap=True)
        ws.row_dimensions[r].height = 45

    celda(ws, "A31", "Cilindro + dilución · ejemplo SO₂ (no es un cilindro de O₃)", NEGRITA, borde=False)
    celda(ws, "A32", "X = C_cil·Q_gas/(Q_gas + Q_aire); f = X/C_cil. C_cil y X deben estar ambos en ppb.", borde=False)
    cabecera(ws, 33, ["Magnitud / paso", "Valor", "Unidad", "Fuente / fórmula / qué significa"])
    so2 = f"{CLIENTE_SO2.name}, «5. INCERTIDUMBRE»"
    entradas = [
        (34, "C_cil: concentración del cilindro", 20.2, "ppm", f"{so2}!T13. Ejemplo real SO₂; editable para otro cilindro.", "0.0000"),
        (35, "U_cil: incertidumbre expandida relativa", 0.015, "%", f"{so2}!T14 = 1.5%; se almacena 0.015 (fracción).", "0.000%"),
        (36, "k_cil: factor de cobertura", 2, "—", "Supuesto pedagógico k = 2; confirmar en certificado del cilindro. SO₂!T18 = 2 es el k global del cliente, no prueba del k_cil.", "0.00"),
        (37, "U_MFC gas: expandida relativa", 0.0042, "%", f"{so2}!T16 = 0.42%; datos del usuario y certificado CAL_9197_6103_2402313. Supuesto: % del caudal, no %FE.", "0.000%"),
        (38, "k_MFC gas", 2, "—", "Usuario: certificado CAL_9197_6103_2402313, O₃ xl/media/image11.png (baja, gas).", "0.00"),
        (39, "U_MFC aire: expandida relativa", 0.0054, "%", f"{so2}!T15 = 0.54%; datos del usuario y certificado CAL_9197_6103_2402313. Supuesto: % del caudal, no %FE.", "0.000%"),
        (40, "k_MFC aire", 2, "—", "Usuario: certificado CAL_9197_6103_2402313, O₃ xl/media/image10.png (alta, aire).", "0.00"),
        (41, "Sesgo residual gas (semiancho relativo)", 0, "%", "Supuesto inicial 0: no se atribuye un sesgo al cliente. Si G11 = Sí, u = |sesgo_rel|/√3. Convertir %FE a %lectura antes de introducir.", "0.000%"),
        (42, "Sesgo residual aire (semiancho relativo)", 0, "%", "Supuesto inicial 0. Se supone independiente del gas. Si el sesgo fue corregido, no incluirlo otra vez.", "0.000%"),
    ]
    for r, nombre, valor, unidad, fuente, fmt in entradas:
        celda(ws, f"A{r}", nombre, wrap=True)
        celda(ws, f"B{r}", valor, AZUL, fmt, fill=AMARILLO).comment = Comment(fuente, "CALAIRE")
        celda(ws, f"C{r}", unidad)
        celda(ws, f"D{r}", fuente, wrap=True)
        ws.row_dimensions[r].height = 60

    calculos = [
        (43, "1. C_cil convertido a ppb", "=B34*1000", "ppb", "Conversión exacta de unidades: 1 ppm = 1000 ppb.", "0.0000"),
        (44, "2. X: concentración evaluada", "=Datos!C6", "ppb", "Se usa exactamente Datos!C6; no 120 ppm ni el valor nominal del cilindro.", "0.0000"),
        (45, "3. f: fracción de dilución", "=B44/B43", "—", "f = X/C_cil = Q_gas/(Q_gas + Q_aire).", "0.000000"),
        (46, "4. Sensibilidad relativa MFC: 1 − f", "=1-B45", "—", "Gas: +(1−f); aire: −(1−f). El signo desaparece al elevar al cuadrado si son independientes.", "0.000000"),
        (47, "5. u_rel(C_cil)", "=B35/B36", "%", "U_cil/k_cil: dividir una sola vez por k.", "0.000%"),
        (48, "6. u_rel(Q_gas): certificado", "=B37/B38", "%", "U_MFCgas/k_MFCgas.", "0.000%"),
        (49, "7. u_rel(Q_aire): certificado", "=B39/B40", "%", "U_MFCaire/k_MFCaire.", "0.000%"),
        (50, "8. u_rel sesgo gas (opcional)", '=IF($G$11="Sí",ABS(B41)/SQRT(3),0)', "%", "Distribución rectangular, semiancho relativo |B41|; cero si G11 = No.", "0.000%"),
        (51, "9. u_rel sesgo aire (opcional)", '=IF($G$11="Sí",ABS(B42)/SQRT(3),0)', "%", "Distribución rectangular, semiancho relativo |B42|; cero si G11 = No.", "0.000%"),
        (52, "10. u_rel debida a la dilución", "=ABS(B46)*SQRT(SUMSQ(B48:B51))", "%", "|1−f|·√[u²_rel(Qgas)+u²_rel(Qaire)+u²_rel(sesgogas)+u²_rel(sesgoaire)].", "0.000%"),
        (53, "11. u_rel(X) del cilindro diluido", "=SQRT(B47^2+B52^2)", "%", "Raíz de la suma de cuadrados de cilindro y dilución; fuentes independientes.", "0.000%"),
        (54, "12. u(X) del cilindro diluido", "=ABS(B44)*B53", "ppb", "u(X) = |X|·u_rel(X). G8 lo selecciona solo en modo Cilindro + dilución.", "0.0000"),
    ]
    for r, nombre, formula, unidad, expl, fmt in calculos:
        celda(ws, f"A{r}", nombre, wrap=True)
        celda(ws, f"B{r}", formula, VERDE if r == 44 else NEGRO, fmt, fill=RESULTADO if r in (53, 54) else None)
        celda(ws, f"C{r}", unidad)
        celda(ws, f"D{r}", expl, wrap=True)
        ws.row_dimensions[r].height = 45

    # Entradas positivas y fracciones: nunca usar 1.5 para representar 1.5%.
    for refs, minimo, maximo in (("B34 B36 B38 B40", 0.000001, 1e9),
                                ("B35 B37 B39", 0, 1), ("B41 B42", -1, 1)):
        dv = DataValidation(type="decimal", operator="between", formula1=str(minimo), formula2=str(maximo), allow_blank=False)
        dv.errorTitle, dv.error = "Entrada fuera de dominio", "Revise unidades y porcentaje (1.5% se almacena como 0.015)."
        dv.showErrorMessage, dv.errorStyle = True, "stop"
        ws.add_data_validation(dv)
        for ref in refs.split():
            dv.add(ref)
    for r in (5, 8, 10, 11, 25, 26, 27):
        ws.row_dimensions[r].height = max(ws.row_dimensions[r].height or 15, 45)
    anchos(ws, {"A": 50, "B": 14, "C": 10, "D": 60, "E": 3, "F": 39, "G": 24, "H": 53})
    ws.freeze_panes = "B5"


def hoja_resumen(wb):
    ws = wb.create_sheet("Resumen")
    titulo(ws, "Resumen · contribuciones a la incertidumbre en t",
           "GUM y EN describen el MISMO efecto (la curva): se elige uno, no se suman. El patrón es otro efecto y va siempre aparte.")
    cabecera(ws, 4, ["Contribución", "u (ppb)", "u / t (%)", "De dónde sale"])
    filas = [
        (5, "Curva · Método 1 (GUM H.3)", "=M1_GUM!D23", "Dispersión de todos los puntos (s)"),
        (6, "Curva · Método 2 (falta de ajuste EN)", "=M2_EN!B25", "El peor nivel (r_max)"),
        (7, "Patrón · tipo seleccionado en Patrón!G5", "='Patrón'!G8", "u(X) seleccionado: fotómetro O₃ o cilindro + dilución (incluye sesgos solo si G11 = Sí)"),
    ]
    for fila, nombre, f, expl in filas:
        celda(ws, f"A{fila}", nombre)
        celda(ws, f"B{fila}", f, VERDE, "0.0000", fill=RESULTADO)
        celda(ws, f"C{fila}", f'=IF(Datos!$C$6=0,"",B{fila}/Datos!$C$6)', fmt="0.000%")
        celda(ws, f"D{fila}", expl, wrap=True)

    celda(ws, "A10", "Combinación ilustrativa (solo estas dos fuentes; un presupuesto real incluye más filas)", NEGRITA, borde=False)
    cabecera(ws, 11, ["Opción", "u_c (ppb)", "U = k·u_c (ppb)", "U / t (%)"])
    combos = [
        (12, "Patrón + curva por GUM", "=SQRT(B7^2+B5^2)"),
        (13, "Patrón + curva por EN", "=SQRT(B7^2+B6^2)"),
    ]
    for fila, nombre, f in combos:
        celda(ws, f"A{fila}", nombre)
        celda(ws, f"B{fila}", f, fmt="0.0000")
        celda(ws, f"C{fila}", f"=Datos!$C$8*B{fila}", fmt="0.0000")
        celda(ws, f"D{fila}", f'=IF(Datos!$C$6=0,"",C{fila}/Datos!$C$6)', fmt="0.000%")
    notas = [
        "Curva seleccionada: Datos!C4. Concentración: Datos!C6. Patrón: Patrón!G5; u(X): Patrón!G8.",
        "Cambiar a cilindro es un contraste pedagógico SO₂: las curvas, el analizador y la norma del libro siguen siendo O₃.",
        "Antes de usar: revisar Patrón!G10, k de cada certificado y la base % de los MFC (supuesto % del caudal).",
        "Datos!C8 aplica a la cobertura de salida; k_cil y k_MFC se cambian en Patrón, no se dividen otra vez en Resumen.",
        "No sume GUM + EN: ambos cuantifican la incertidumbre de la misma curva con enfoques distintos.",
        "La combinación es cuadrática (raíz de la suma de cuadrados) y supone fuentes independientes.",
        "Faltan, entre otras: repetibilidad de la lectura, deriva, presión, temperatura, interferentes.",
    ]
    for j, t in enumerate(notas):
        celda(ws, f"A{16 + j}", "• " + t, borde=False)
    anchos(ws, {"A": 44, "B": 14, "C": 16, "D": 44})


def main():
    curvas = leer_cliente()
    wb = Workbook()
    hoja_instrucciones(wb)
    hoja_datos(wb, curvas)
    hoja_recta(wb)
    hoja_m1(wb)
    hoja_m2(wb)
    hoja_patron(wb)
    hoja_resumen(wb)
    wb.save(SALIDA)
    print(f"Escrito: {SALIDA}")


if __name__ == "__main__":
    main()
