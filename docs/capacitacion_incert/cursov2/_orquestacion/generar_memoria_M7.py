#!/usr/bin/env python3
"""Genera memoria_calculo_M7.xlsx con SpreadsheetML y biblioteca estándar."""
import ast
import csv
import re
from decimal import Decimal, ROUND_HALF_UP
import math
import os
import zipfile
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(BASE, "memoria_calculo_M7.xlsx")
CSV_PATH = os.path.join(BASE, "datasets", "dataset_verificacion_multipunto.csv")
NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
# Certificado simulado de E02 (dataset_metadata.md): x = (lectura_ref - B) / M
CERT_M = 1.003
CERT_B = -0.4


def load_data():
    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        expected = ["timestamp", "ciclo", "punto", "nivel_nominal", "lectura_ref", "lectura_uut", "T_celda_K", "P_celda_kPa", "flujo_L_min"]
        if reader.fieldnames != expected:
            raise ValueError("Cabecera CSV inesperada")
        rows = list(reader)
    if len(rows) != 24:
        raise ValueError("Se requieren exactamente 24 registros")
    per = {c: [] for c in (1, 2, 3)}
    nominal_rows = {}
    for idx, row in enumerate(rows, 2):
        cyc = int(row["ciclo"])
        if cyc not in per:
            raise ValueError("Ciclo fuera de 1–3")
        per[cyc].append(row)
        if int(row["nivel_nominal"]) == 100:
            if cyc in nominal_rows:
                raise ValueError("Más de un nominal 100 en un ciclo")
            nominal_rows[cyc] = (idx, row)
        for key in expected[3:]:
            value = float(row[key])
            if not math.isfinite(value):
                raise ValueError("Dato no finito: " + key)
    for cyc, rs in per.items():
        if len(rs) != 8 or [r["punto"] for r in rs] != ["cero_pre"] + ["nivel"] * 6 + ["cero_post"]:
            raise ValueError("Secuencia de ciclo inválida: %s" % cyc)
    if set(nominal_rows) != {1, 2, 3} or [nominal_rows[i][0] for i in (1, 2, 3)] != [6, 14, 22]:
        raise ValueError("Filas nominales no coinciden con diseño")
    if CERT_M == 0:
        raise ValueError("Pendiente m nula")
    return rows, nominal_rows


def col(n):
    out = ""
    while n:
        n, r = divmod(n - 1, 26)
        out = chr(65 + r) + out
    return out


def cell(ref, value=None, style=0, formula=None, cache=None, text=False):
    s = ' r="%s" s="%s"' % (ref, style)
    if formula is not None:
        if isinstance(cache, str):
            return '<c%s t="str"><f>%s</f><v>%s</v></c>' % (s, escape(formula.lstrip("=")), escape(cache))
        return '<c%s><f>%s</f><v>%s</v></c>' % (s, escape(formula.lstrip("=")), repr(float(cache)))
    if value is None:
        return ""
    if text or isinstance(value, str):
        return '<c%s t="inlineStr"><is><t xml:space="preserve">%s</t></is></c>' % (s, escape(str(value)))
    return '<c%s><v>%s</v></c>' % (s, repr(float(value)) if isinstance(value, float) else str(value))


def recalculate_caches(sheets):
    """Evalúa el subconjunto de fórmulas usado; nunca confía en cachés manuales."""
    books = {name: rows for name, rows, *_ in sheets}
    values, active = {}, set()
    token = re.compile(r'"(?:[^"]|"")*"|(?:[A-Za-z_][A-Za-z_0-9]*!)?\$?[A-Z]+\$?[0-9]+(?::\$?[A-Z]+\$?[0-9]+)?|[A-Z_][A-Z_0-9]*|[0-9]+(?:\.[0-9]+)?|<=|>=|<>|[+*/^&=(),<>-]')

    def coords(ref):
        match = re.fullmatch(r'\$?([A-Z]+)\$?([0-9]+)', ref)
        if not match:
            raise ValueError('Referencia no admitida: ' + ref)
        c = 0
        for letter in match[1]:
            c = c * 26 + ord(letter) - 64
        return int(match[2]), c

    def get(name, ref):
        key = (name, ref.replace('$', ''))
        if key in values:
            return values[key]
        if key in active:
            raise ValueError('Referencia circular: %s!%s' % key)
        r, c = coords(ref)
        spec = books[name][r][c]
        active.add(key)
        if 'formula' not in spec:
            value = spec['value']
        else:
            formula = spec['formula'].removeprefix('=')
            tokens = token.findall(formula)
            if ''.join(tokens) != formula:
                raise ValueError('Fórmula no admitida: ' + formula)
            parts = []
            for t in tokens:
                if t.startswith('"'):
                    parts.append(repr(t[1:-1].replace('""', '"')))
                elif t != 'LOG10' and re.fullmatch(r'(?:[A-Za-z_][A-Za-z_0-9]*!)?\$?[A-Z]+\$?[0-9]+(?::\$?[A-Z]+\$?[0-9]+)?', t):
                    sheet, address = t.split('!') if '!' in t else (name, t)
                    if ':' in address:
                        start, end = map(coords, address.split(':'))
                        cells = [get(sheet, '%s%d' % (col(cc), rr)) for rr in range(start[0], end[0]+1) for cc in range(start[1], end[1]+1)]
                        parts.append(repr(cells))
                    else:
                        parts.append(repr(get(sheet, address)))
                else:
                    parts.append({'^': '**', '&': '+', '=': '==', '<>': '!='}.get(t, t))
            expression = ''.join(parts)
            tree = ast.parse(expression, mode='eval')
            allowed = (ast.Expression, ast.Constant, ast.List, ast.Load, ast.BinOp, ast.UnaryOp, ast.Compare, ast.Call, ast.Name, ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow, ast.USub, ast.UAdd, ast.Eq, ast.NotEq, ast.Lt, ast.LtE, ast.Gt, ast.GtE)
            functions = {
                'ABS': abs, 'SQRT': math.sqrt, 'SUM': sum, 'INT': math.floor,
                'LOG10': math.log10, 'AND': lambda *xs: all(xs),
                'OR': lambda *xs: any(xs), 'IF': lambda test, yes, no: yes if test else no,
                'COUNT': lambda xs: sum(isinstance(x, (float, int)) for x in xs),
                'ROUND': lambda x, n: float(Decimal(str(x)).quantize(Decimal(1).scaleb(-int(n)), rounding=ROUND_HALF_UP)),
                'TEXT': lambda x, fmt: format(x, '.%df' % len(fmt.split('.')[1])),
            }
            if any(not isinstance(node, allowed) or isinstance(node, ast.Name) and node.id not in functions for node in ast.walk(tree)):
                raise ValueError('Expresión no admitida: ' + expression)
            value = eval(compile(tree, '<formula M7>', 'eval'), {'__builtins__': {}}, functions)
            if isinstance(value, (int, float)) and not math.isfinite(value):
                raise ValueError('Resultado no finito: %s!%s' % key)
            spec['cache'] = value
        active.remove(key)
        values[key] = value
        return value

    for name, rows in books.items():
        for r, cells in rows.items():
            for c, spec in cells.items():
                get(name, '%s%d' % (col(c), r))


def make_sheet(rows, widths, autofilter=None, row_heights=None):
    out =['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>', '<worksheet xmlns="%s"><sheetViews><sheetView workbookViewId="0" showGridLines="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><cols>' % NS]
    for i, w in sorted(widths.items()):
        out.append('<col min="%d" max="%d" width="%s" customWidth="1"/>' % (i, i, w))
    out.append('</cols><sheetData>')
    for r in sorted(rows):
        vals = rows[r]
        cells = []
        for c, spec in sorted(vals.items()):
            if isinstance(spec, dict):
                cells.append(cell("%s%d" % (col(c), r), style=spec.get("style", 0), **{k:v for k,v in spec.items() if k not in ("style", "control")}))
            else:
                cells.append(cell("%s%d" % (col(c), r), spec, 1 if r == 1 else 0, text=isinstance(spec, str)))
        height = 32 if r == 1 else 24
        for c, spec in vals.items():
            value = spec.get('value', spec.get('cache', '')) if isinstance(spec, dict) else spec
            if isinstance(value, str):
                height = max(height, 15 * math.ceil(len(value) / max(1, widths[c] - 3)) + 9)
        height = max(height, (row_heights or {}).get(r, 0))
        out.append('<row r="%d" ht="%s" customHeight="1">%s</row>' % (r, height, ''.join(cells)))
    out.append('</sheetData>')
    if autofilter:
        out.append('<autoFilter ref="%s"/>' % autofilter)
    # Excel-compatible conditional red highlighting for REVISAR controls.
    controls = []
    for r, vals in rows.items():
        for c, spec in vals.items():
            if isinstance(spec, dict) and spec.get("control"):
                controls.append("%s%d" % (col(c), r))
    if controls:
        out.append('<conditionalFormatting sqref="%s"><cfRule type="cellIs" dxfId="0" priority="1" operator="equal"><formula>"REVISAR"</formula></cfRule></conditionalFormatting>' % ' '.join(controls))
    out.append('</worksheet>')
    return ''.join(out)


def add(rows, r, c, value, style=0):
    rows.setdefault(r, {})[c] = {"value": value, "style": style, "text": isinstance(value, str)}


def f(rows, r, c, formula, cache, style=3):
    rows.setdefault(r, {})[c] = {"formula": formula, "cache": cache, "style": style}


def control(rows, r, c, formula, cache="OK"):
    rows.setdefault(r, {})[c] = {"formula": formula, "cache": cache, "style": 4, "control": True}


def header(rows, labels):
    for c, v in enumerate(labels, 1):
        add(rows, 1, c, v, 1)


def styles_xml():
    # Paleta M3 (ARGB). Índices de fill: 0 ninguno, 1 gray125, 2 encabezado, 3 entrada,
    # 4 fórmula, 5 control, 6 evidencia, 7 blanco.
    fills_rgb = [None, None, "FF1F4E78", "FFFFF2CC", "FFD9EAF7", "FFE2F0D9", "FFE7E6E6", "FFFFFFFF"]
    fills = ['<fill><patternFill patternType="none"/></fill>', '<fill><patternFill patternType="gray125"/></fill>']
    for color in fills_rgb[2:]:
        fills.append('<fill><patternFill patternType="solid"><fgColor rgb="%s"/><bgColor indexed="64"/></patternFill></fill>' % color)
    # Fuentes: 0 normal, 1 encabezado (negrita blanca), 2 negrita oscura (controles)
    fonts = [
        '<font><sz val="11"/><color rgb="FF1F1F1F"/><name val="Calibri"/></font>',
        '<font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font>',
        '<font><b/><sz val="11"/><color rgb="FF1F1F1F"/><name val="Calibri"/></font>',
    ]
    numfmts = '<numFmts count="3"><numFmt numFmtId="164" formatCode="0.000000"/><numFmt numFmtId="165" formatCode="0.00%"/><numFmt numFmtId="166" formatCode="0.0"/></numFmts>'
    # id: (numFmt, fill, font, wrap). Coincide con la tabla de diseno_memoria_M7.md §2.
    table = {
        0: (0, 7, 0, True),    # texto normal
        2: (164, 3, 0, False), # entrada numérica
        3: (164, 4, 0, False), # fórmula numérica
        4: (0, 5, 2, True),    # control textual
        5: (0, 6, 0, True),    # evidencia / fuente
        6: (165, 4, 0, False), # fórmula porcentaje (fracción)
        7: (1, 3, 0, False),   # entrada entera
        8: (166, 4, 0, False), # fórmula de reporte decimal
        9: (0, 4, 0, True),    # fórmula textual
        10: (164, 6, 0, False),# evidencia numérica / SOL / tolerancia
        11: (0, 3, 0, True),   # entrada textual
        12: (165, 3, 0, False),# entrada porcentaje (fracción)
    }
    xfs = [
        '<xf numFmtId="0" fontId="0" fillId="0" borderId="0"/>',
        '<xf numFmtId="0" fontId="1" fillId="2" borderId="0" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf>',
    ]
    for sid in range(2, 13):
        n, fill, font, wrap = table[sid]
        alignment = '<alignment vertical="top" wrapText="1"/>' if wrap else '<alignment vertical="top"/>'
        xfs.append('<xf numFmtId="%d" fontId="%d" fillId="%d" borderId="0" applyAlignment="1">%s</xf>' % (n, font, fill, alignment))
    # Estilo 0 es el de la tabla (blanco, ajustado); se fija en el índice 0 real del libro.
    n, fill, font, wrap = table[0]
    xfs[0] = '<xf numFmtId="%d" fontId="%d" fillId="%d" borderId="0" applyAlignment="1"><alignment vertical="top" wrapText="1"/></xf>' % (n, font, fill)
    # dxf: el orden del esquema es font, fill; en dxf el color de relleno sólido va en bgColor.
    dxf = '<dxf><font><color rgb="FF9C0006"/></font><fill><patternFill patternType="solid"><bgColor rgb="FFFCE4D6"/></patternFill></fill></dxf>'
    return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="%s">%s<fonts count="%d">%s</fonts><fills count="%d">%s</fills><borders count="1"><border><left style="thin"><color rgb="FFD9E1F2"/></left><right style="thin"><color rgb="FFD9E1F2"/></right><top style="thin"><color rgb="FFD9E1F2"/></top><bottom style="thin"><color rgb="FFD9E1F2"/></bottom></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="%d">%s</cellXfs><dxfs count="1">%s</dxfs></styleSheet>') % (NS, numfmts, len(fonts), ''.join(fonts), len(fills), ''.join(fills), len(xfs), ''.join(xfs), dxf)


def build():
    data, nominal = load_data()
    sheets = []
    # Modelo
    R={}; header(R,["Magnitud","Valor / cálculo","Unidad","Valor SOL","Tolerancia absoluta","Control","Fuente / interpretación"])
    widths={1:27,2:22,3:25,4:18,5:20,6:14,7:85}
    entries=[("x",100,"nmol/mol",100,0,"SOL §1, valor asignado BIPM-SRP27"),("a0",.41,"nmol/mol",.41,0,"KRISS §14.1, ec. 9–10, p. 9; SOL §1"),("u(a0)",.28,"nmol/mol",.28,0,"SOL §1"),("a1",.9971,"1",.9971,0,"SOL §1"),("u(a1)",.0046,"1",.0046,0,"SOL §1"),("cov(a0,a1)",-.000347,"nmol/mol",-.000347,0,"Covarianza publicada; no es u ni varianza individual"),("Constante fotométrica",.28,"nmol/mol",None,None,"BIPM.QM-K1 v2.1, App. 1, ec. 14, p. 23; SOL §2"),("Coeficiente fotométrico",.00292,"1",None,None,"SOL §2; distinto de u(a1)"),("Término constante²",None,"(nmol/mol)²",.0784,.0000005,"SOL §2"),("Término proporcional²",None,"(nmol/mol)²",.085264,.0000005,"SOL §2"),("u(x)",None,"nmol/mol",.404554,.0000005,"Expresión resumida; no agregar L, P, T ni D otra vez"),("c_x",None,"1",.9971,0,"SOL §1"),("c_a0",1,"1",1,0,"Derivada analítica del modelo, constante documentada"),("c_a1",None,"nmol/mol",100,0,"SOL §1"),("Coeficiente covarianza",None,"nmol/mol",200,0,"Derivado de ecuación SOL §3, no cifra tabulada"),("y",None,"nmol/mol",100.120,.0005,"SOL §3")]
    vals=[100,.41,.28,.9971,.0046,-.000347,.28,.00292]
    for r,(label,v,unit,ref,tol,source) in enumerate(entries,2):
        add(R,r,1,label); add(R,r,2,v if v is not None else 0,2 if v is not None else 3); add(R,r,3,unit);
        if ref is not None: add(R,r,4,ref,10); add(R,r,5,tol,10)
        add(R,r,7,source,5)
    for r,form,cache in [(10,"=B8^2",.0784),(11,"=(B9*B2)^2",.085264),(12,"=SQRT(SUM(B10:B11))",math.sqrt(.0784+.085264)),(13,"=B5",.9971),(15,"=B2",100),(16,"=2*B2",200),(17,"=B3+B5*B2",100.12)]: f(R,r,2,form,cache)
    # row 14 is constant input already
    for r in [2,3,4,5,6,7,10,11,12,13,14,15,16,17]: control(R,r,6,'=IF(ABS(B%d-D%d)<=E%d,"OK","REVISAR")'%(r,r,r))
    sheets.append(("M7_Modelo",R,widths,None,{1:32}))
    # Presupuesto
    R={}; header(R,["Componente / resultado","Estimación / cálculo","u estándar","Sensibilidad / coeficiente","Término en varianza","Unidad del término","Valor SOL","Tolerancia absoluta","Control","Origen / nota"]); widths={1:30,2:22,3:20,4:24,5:22,6:24,7:18,8:20,9:14,10:85}
    labels={2:"Valor x",3:"Intercepto a0",4:"Pendiente a1",5:"Covarianza a0,a1"}
    forms={2:["=M7_Modelo!B2","=M7_Modelo!B12","=M7_Modelo!B13","=(C2*D2)^2"],3:["=M7_Modelo!B3","=M7_Modelo!B4","=M7_Modelo!B14","=(C3*D3)^2"],4:["=M7_Modelo!B5","=M7_Modelo!B6","=M7_Modelo!B15","=(C4*D4)^2"],5:["=M7_Modelo!B7",None,"=M7_Modelo!B16","=B5*D5"]}
    caches={2:[100,math.sqrt(.163664),.9971,(math.sqrt(.163664)*.9971)**2],3:[.41,.28,1,.0784],4:[.9971,.0046,100,.2116],5:[-.000347,None,200,-.0694]}
    refs={2:.162716,3:.0784,4:.2116,5:-.0694}
    for r in range(2,6):
        add(R,r,1,labels[r]);
        for c in (2,3,4,5):
            if forms[r][c-2]: f(R,r,c,forms[r][c-2],caches[r][c-2])
        add(R,r,6,"(nmol/mol)²"); add(R,r,7,refs[r],10); add(R,r,8,.0000005,10); control(R,r,9,'=IF(ABS(E%d-G%d)<=H%d,"OK","REVISAR")'%(r,r,r));
        add(R,r,10,{2:"SOL §3; presupuesto BIPM resumido",3:"SOL §3; regresión KRISS",4:"SOL §3; regresión KRISS",5:"Término cruzado firmado; no elevar covarianza al cuadrado ni tomar ABS"}[r],5)
    add(R,5,3,"No aplica",5)
    add(R,7,1,"y"); f(R,7,2,"=M7_Modelo!B17",100.12); add(R,7,6,"nmol/mol"); add(R,7,7,100.120,10); add(R,7,8,.0005,10); control(R,7,9,'=IF(ABS(B7-G7)<=H7,"OK","REVISAR")'); add(R,7,10,"SOL §3; cálculo sin redondeo intermedio",5)
    for r,label,form,cache,unit,ref,tol in [(8,"Varianza combinada","=SUM(E2:E5)",.38331612521423997,"(nmol/mol)²",.383316,.0000005),(9,"u_c","=SQRT(E8)",math.sqrt(.38331612521423997),"nmol/mol",.619125,.0000005),(10,"Varianza sin covarianza","=SUM(E2:E4)",.452716,"(nmol/mol)²",None,None),(11,"u sin covarianza (diagnóstico)","=SQRT(E10)",math.sqrt(.452716),"nmol/mol",None,None),(12,"Reducción relativa de varianza","=-E5/E10",.0694/.452716,"1",None,None)]:
        add(R,r,1,label); f(R,r,5,form,cache,6 if r==12 else 3); add(R,r,6,unit)
        if ref is not None: add(R,r,7,ref,10); add(R,r,8,tol,10); control(R,r,9,'=IF(ABS(E%d-G%d)<=H%d,"OK","REVISAR")'%(r,r,r))
        add(R,r,10,"SOL §3; cálculo sin redondeo intermedio" if r in (8,9) else "Diagnóstico derivado; no reemplaza el presupuesto publicado",5)
    sheets.append(("M7_Presupuesto",R,widths,None,{1:32}))
    # Reporte
    R={}; header(R,["Magnitud","Valor / cálculo","Unidad","Valor SOL","Tolerancia absoluta","Control","Fuente / interpretación"]); widths={1:27,2:55,3:25,4:18,5:20,6:14,7:85}
    report=[("y sin redondear",None,"nmol/mol",100.120,.0005),("u_c sin redondear",None,"nmol/mol",.619125,.0000005),("k convencional",2,"1",2,0),("U sin redondear",None,"nmol/mol",1.23825,.000005),("Cifras significativas U",2,"1",None,None),("Decimales de reporte",None,"decimales",None,None),("U reportada",None,"nmol/mol",1.2,.000000001),("y reportada",None,"nmol/mol",100.1,.000000001),("u_c para declaración",None,"nmol/mol",.619,.000000001),("Cobertura orientativa",.95,"1",None,None)]
    for r,(lab,val,unit,ref,tol) in enumerate(report,2):
        add(R,r,1,lab); add(R,r,3,unit)
        if val is not None: add(R,r,2,val,7 if r in (4,6) else (12 if r==11 else 2))
        if ref is not None: add(R,r,4,ref,10); add(R,r,5,tol,10)
    for r,form,cache in [(2,"=M7_Presupuesto!B7",100.12),(3,"=M7_Presupuesto!E9",math.sqrt(.38331612521423997)),(5,"=B3*B4",2*math.sqrt(.38331612521423997)),(7,"=B6-1-INT(LOG10(ABS(B5)))",1),(8,"=ROUND(B5,B7)",1.2),(9,"=ROUND(B2,B7)",100.1),(10,"=ROUND(B3,3)",.619)]: f(R,r,2,form,cache,8 if r in (8,9) else 3)
    for r in [2,3,4,5,8,9,10]: control(R,r,6,'=IF(ABS(B%d-D%d)<=E%d,"OK","REVISAR")'%(r,r,r))
    add(R,4,7,"Convención del ejercicio; no factor publicado por KRISS/BIPM",5); add(R,7,7,"Regla de dos cifras significativas; requiere U>0 y escenario base",5); add(R,11,7,"Aproximadamente 95 %; no probabilidad exacta demostrada",5)
    f(R,12,2,'="("&TEXT(B9,"0.0")&" ± "&TEXT(B8,"0.0")&") nmol/mol"',"(100.1 ± 1.2) nmol/mol",9); add(R,12,1,"Resultado"); add(R,12,7,"SOL §4: (100.1 ± 1.2) nmol/mol; el separador decimal visual puede depender de configuración regional",5)
    add(R,13,1,"Declaración y alcance"); add(R,13,2,"O₃ en aire seco atribuido a KRISS-SRP5 frente a BIPM-SRP27, antes del transporte, a x=100 nmol/mol. Modelo y=a0+a1*x. Parámetros y covarianza KRISS §14.1, ec. 9–10, p. 9; u(x) BIPM.QM-K1 v2.1, App. 1, ec. 14, p. 23. Consultar B2:B12 para cifras, u_c, k y U. No representa incertidumbre de estación ni línea de muestreo.",5); add(R,13,7,"SOL §§1,4,6",5)
    add(R,14,1,"Welch–Satterthwaite"); add(R,14,2,"Opcional, no calculado: faltan grados de libertad sustentados. k=2 no resulta de un cálculo de ν_eff en este libro.",5); add(R,14,7,"SOL §5; JCGM 100:2008, G.4",5)
    sheets.append(("M7_Reporte",R,widths,None,{1:32,13:120,14:120}))
    # Datos CSV
    R={}; header(R,["timestamp","ciclo","punto","nivel_nominal","lectura_ref","lectura_uut","T_celda_K","P_celda_kPa","flujo_L_min","X corregida (nmol/mol)","UUT-X (nmol/mol)","Fuente"]); widths={i:w for i,w in enumerate([25,10,16,18,18,18,17,18,18,23,23,65],1)}
    xs=[]; diffs=[]
    for r,row in enumerate(data,2):
        for c,key in enumerate(["timestamp","ciclo","punto","nivel_nominal","lectura_ref","lectura_uut","T_celda_K","P_celda_kPa","flujo_L_min"],1):
            val=row[key]
            if c==2 or c==4: val=int(val); st=7
            elif c>=5: val=float(val); st=2
            else: st=11
            add(R,r,c,val,st)
        x=(float(row["lectura_ref"])-CERT_B)/CERT_M; diff=float(row["lectura_uut"])-x; xs.append(x); diffs.append(diff)
        f(R,r,10,"=(E%d-$B$29)/$B$28"%r,x); f(R,r,11,"=F%d-J%d"%(r,r),diff)
        add(R,r,12,"datasets/dataset_verificacion_multipunto.csv, registro %d"%(r-1),5)
    add(R,27,1,"Certificado simulado"); add(R,28,1,"Pendiente m"); add(R,28,2,CERT_M,2); add(R,29,1,"Intercepto b (nmol/mol)"); add(R,29,2,CERT_B,2); add(R,30,1,"Nota de unidades y alcance"); add(R,30,2,"CSV en ppb para fracción molar: numéricamente equivalente a nmol/mol. Dataset sintético E02/M5, distinto de la comparación KRISS/BIPM. No usar su certificado ni sus lecturas en el presupuesto de M7.",5); add(R,28,12,"dataset_metadata.md, certificado simulado",5); add(R,29,12,"dataset_metadata.md, certificado simulado",5)
    sheets.append(("Datos_E02",R,widths,"A1:L25",{1:32,30:72}))
    # Seguimiento
    R={}; header(R,["Control / ciclo","X corregida","UUT","Diferencia UUT-X","Valor SOL","Tolerancia absoluta","Control","Evidencia / fuente","Interpretación / acción"]); widths={1:28,2:21,3:18,4:24,5:18,6:20,7:14,8:70,9:85}
    expected_d=[-.2103,-.5693,.6290]
    for r,cyc in enumerate((1,2,3),2):
        csvrow=nominal[cyc][0]; add(R,r,1,"E02 ciclo %d"%cyc); f(R,r,2,"=Datos_E02!J%d"%csvrow,xs[csvrow-2]); f(R,r,3,"=Datos_E02!F%d"%csvrow,float(nominal[cyc][1]["lectura_uut"])); f(R,r,4,"=C%d-B%d"%(r,r),diffs[csvrow-2]); add(R,r,5,expected_d[cyc-1],10); add(R,r,6,.00005,10); control(R,r,7,'=IF(ABS(D%d-E%d)<=F%d,"OK","REVISAR")'%(r,r,r)); add(R,r,8,"SOL §6, E02/dataset sintético; referencia de cuatro decimales BRIEF",5); add(R,r,9,"Nominal 100; no es validación externa independiente del dataset",5)
    add(R,6,1,"Cambio ciclo 2−1"); f(R,6,4,"=D3-D2",diffs[nominal[2][0]-2]-diffs[nominal[1][0]-2]); add(R,7,1,"Cambio ciclo 3−2"); f(R,7,4,"=D4-D3",diffs[nominal[3][0]-2]-diffs[nominal[2][0]-2]); add(R,8,1,"Lectura de tendencia"); f(R,8,4,'=IF(OR(AND(D6>0,D7>0),AND(D6<0,D7<0)),"Monótona: investigar","No monótona en estos tres puntos")',"No monótona en estos tres puntos",9); add(R,8,9,"SOL §6: revisar también residuos y todos los niveles; no extrapolar a un año ni inventar una falla",5)
    evidence=[("E08 ilustrativo","SOL §6, ficha de seguimiento","Ceros 0.20/0.75/1.65 crecientes; span corregido 150.20/149.85/148.90 decreciente. Ejemplo ilustrativo, no CSV. Investigar incluso dentro de límites; evitar doble conteo si s_PI ya cubre deriva."),("QC O₃","SOL §6; tarjeta EPA 2017","Cada 14 días; magnitud de diferencia <7.1 % o <1.5 ppb, el límite mayor. Solicitar error, trazabilidad, cero/span, alarmas, mantenimiento. Investigar t₀–t₂; distinguir analizador y sistema de comprobación."),("QC NO₂/NOx/NO","SOL §6; tarjeta EPA 2017","Cada 14 días; magnitud de diferencia <15.1 % o <1.5 ppb, el límite mayor. Control omitido: documentar no conformidad y evaluar vencimiento–t₂, ampliando a t₀ si hay indicios; no demuestra por sí solo falla instrumental."),("Eficiencia NO₂","SOL §6; tarjeta EPA 2017","Durante multipunto, span y auditoría; cada 14 días. Distinguir >96 % citado y banda recomendada 96–104.1 %. Superar 104.1 % no implica deterioro automático; investigar ensayo/sesgo y canales dependientes de conversión."),("Validación y registro","SOL §6; ISO/IEC 17025 §§7.6–7.7","Validación externa: comparación independiente postransporte, QC histórico representativo, otra SRP o segundo nivel. Registrar procedimiento/versión, equipo, fecha, responsable, originales, tendencia, acción y periodo. Datos ya usados en componentes no son validación independiente."),("Transferencia a NOx","SOL §6","Modelo c_NO2=(c_NOx-c_NO)/eta_c. Reconocer correlación de canales e incertidumbre de eficiencia; evitar doble corrección de software. Validar con GPT independiente o método selectivo. Sin datos para cálculo numérico aquí.")]
    for r,(a,h,i) in enumerate(evidence,9): add(R,r,1,a); add(R,r,8,h,5); add(R,r,9,i,5)
    sheets.append(("M7_Seguimiento",R,widths,None,{1:32,9:84,10:84,11:84,12:84,13:84,14:84}))
    # Rubrica
    R={}; header(R,["Criterio","Puntaje máximo","Fuente","Nota"]); widths={1:85,2:20,3:35,4:75}
    rubric=["(1) mensurando/unidad/nivel/alcance/modelo","(2) u(x) sin doble conteo","(3) propagación y covarianza con signo","(4) u_c, k, U y redondeo","(5) reporte GUM §7/QUAM cap. 9","(6) validación externa","(7) transferencia NOx"]
    for r,(txt,score) in enumerate(zip(rubric,[1.5,1.5,2,1.5,1.5,1,1]),2): add(R,r,1,txt); add(R,r,2,score,2); add(R,r,3,"SOL §7",5)
    add(R,9,1,"Total máximo"); f(R,9,2,"=SUM(B2:B8)",sum([1.5,1.5,2,1.5,1.5,1,1])); add(R,9,3,10,10); control(R,9,4,'=IF(ABS(B9-C9)<=0,"OK","REVISAR")'); add(R,10,1,"Alcance"); add(R,10,4,"No evalúa respuestas automáticamente. Tarjeta EPA y ficha formativas, sin añadir puntaje ni sustituir presupuesto.",5)
    sheets.append(("M7_Rubrica",R,widths,None,{1:32,10:72}))
    # Auditoria
    R={}; header(R,["ID","Ámbito / fuente","Riesgo / hallazgo","Tratamiento / límite","Estado / cálculo","Referencia / evidencia"]); widths={1:18,2:40,3:85,4:85,5:24,6:85}
    audit=[("B-M6-D6","BRIEF, M6 §3","NO₂ formado 0.18/0.43/0.62 subestimado 70–100× según metadata D6","Advertencia transversal; no modificar SOL ni importar esos datos al presupuesto M7","NO APLICA AL CÁLCULO M7","BRIEF líneas 28–30; datasets/dataset_nox_metadata.md, D6 (citado por BRIEF)"),("B-M6-D4","BRIEF, M6 §2","Dataset GPT con NO residual ≈6 %","No usarlo como validación independiente de M7","NO APLICA AL CÁLCULO M7","BRIEF línea 30"),("B-M6-F","BRIEF, M6 §5","Filas del Anexo F no suman 30.4","Conservar advertencia; no reproducir suma como dato M7","NO APLICA AL CÁLCULO M7","BRIEF línea 31"),("B-TB-DER","BRIEF, TipoB","Deriva APNA 1 % FS semana/mes frente a ±1 % FS/día y ±2 % FS/semana en §5","No escoger una periodicidad sin evidencia","NO APLICA AL CÁLCULO M7","BRIEF línea 32"),("B-M5-N","BRIEF, M5 §7","24 observaciones frente a siete medias","E02 incrusta 24 filas; solo tres puntos a nominal 100 en chequeo, no regresión nueva","CONTEXTO E02","BRIEF línea 33; CSV; metadata"),("M7-COV","SOL §§1,3","Quitar signo o tratar cov como u independiente","Usar E5 firmado y comprobar matriz de covarianza","DOCUMENTADO","M7_Presupuesto!E5"),("M7-DOBLE","SOL §§2,8","Duplicar L/P/T/D o sigma común al usar u(x) resumida","No desagregar ni volver a sumar; sigma común excluida solo en esta comparación","DOCUMENTADO","M7_Modelo!B12"),("M7-K","SOL §§4–5","Presentar k=2 como publicado o calculado con grados inventados","Convención aproximada 95 %; Welch–Satterthwaite no calculado","SUPUESTO EXPLÍCITO","M7_Reporte!B4, B14"),("M7-RED","SOL §§3–4","Redondear contribuciones o publicar 100.12 ±1.24 como resultado final de consigna","Mantener precisión interna y reportar 100.1 ±1.2","DOCUMENTADO","M7_Reporte!B8:B12"),("E02-D7","dataset_metadata.md D7; SOL §6","CSV en ppb","Equivalencia numérica con nmol/mol para fracción molar; no confundir con masa/volumen","DOCUMENTADO","Datos_E02!B30"),("E02-D8","dataset_metadata.md D8; SOL §6","Dataset sintético conforme no garantiza ejercicio de rechazo","No inventar falla ni deriva anual; tres puntos no prueban estabilidad general","LIMITACIÓN","M7_Seguimiento!D2:D8"),("M7-VAL","SOL §6","Confundir reproducción SOL con validación externa","Requiere datos independientes, condiciones pertinentes; no extrapolar a estación","PENDIENTE EVIDENCIA EXTERNA","README; M7_Seguimiento!I13"),("EPA-2017","SOL §6","Automatizar invalidación, actualizar CFR por inferencia o confundir QC con U","Guía orientativa 2017, sin vigencia actual/local verificada; ventanas requieren decisión documentada, no aceptación por defecto","LIMITACIÓN","Tarjeta EPA: pp. físicas 2–5 y 11 citadas en SOL"),("M7-NOX","SOL §6","Doble corrección eta y omisión de correlación NO/NOx","Transferencia conceptual; sin presupuesto NOx numérico inventado","DOCUMENTADO","M7_Seguimiento!I14")]
    for r,row in enumerate(audit,2):
        for c,v in enumerate(row,1): add(R,r,c,v,5)
    tech=[("CTRL-COV","Consistencia covarianza","|cov| ≤ u(a0)u(a1)","Necesario para matriz semidefinida positiva",'=IF(ABS(M7_Modelo!B7)<=M7_Modelo!B4*M7_Modelo!B6,"OK","REVISAR")',"Límite derivado, no valor SOL"),("CTRL-VAR","Varianza no negativa","Suma firmada","No corregir una varianza negativa con ABS",'=IF(M7_Presupuesto!E8>=0,"OK","REVISAR")',"Umbral matemático 0"),("CTRL-RED","Redondeo habilitado","U positiva, dos cifras significativas","La fórmula de decimales supone U>0",'=IF(AND(M7_Reporte!B5>0,M7_Reporte!B6=2),"OK","REVISAR")',"Condición de aplicación, no valor SOL"),("CTRL-CSV","Registros incrustados","24 registros con ciclo","Complementa validación estricta del generador",'=IF(COUNT(Datos_E02!B2:B25)=24,"OK","REVISAR")',"24, dataset_metadata.md; no cifra de SOL")]
    for r,row in enumerate(tech,16):
        for c,v in enumerate(row,1):
            if c==5: control(R,r,c,v)
            else: add(R,r,c,v,5)
    sheets.append(("Auditoria",R,widths,"A1:F19",{1:32,2:72,3:72,4:72,5:72,6:72,7:72,8:72,9:72,10:72,11:72,12:72,13:72,14:72,15:72}))
    # README
    R={}; header(R,["Tema","Instrucción / declaración","Fuente"]); widths={1:30,2:115,3:75}
    readme=[("Propósito","Reproducir SOL M7: comparación previa al transporte KRISS-SRP5/BIPM-SRP27 a 100 nmol/mol. Material didáctico, no certificado ni validación de equipo real.","SOL §§1,6"),("Recorrido","M7_Modelo → M7_Presupuesto → M7_Reporte. Datos_E02/M7_Seguimiento son un caso sintético separado. M7_Rubrica es orientación; Auditoria reúne límites.","Este diseño"),("Colores","Amarillo entrada; azul fórmula; verde control; gris evidencia, Valor SOL y tolerancia. REVISAR se resalta, sin ocultar texto.","BRIEF; paleta M3"),("Edición","Cambiar solo entradas amarillas con evidencia. Referencias SOL grises permanecen fijas: si se explora otro escenario, REVISAR puede ser esperado y no prueba error del nuevo escenario.","BRIEF"),("Fórmulas y caché","Fórmulas reales con caché para lectura inicial y recálculo automático al abrir. Vista previa sin motor Excel puede mostrar caché antigua tras editar.","Contrato de implementación"),("Referencias y tolerancias","Controles comparan resultados contra números publicados independientes. Tolerancia absoluta según último decimal de SOL; no es incertidumbre ni criterio QC. Los diagnósticos sin referencia no llevan control SOL.","SOL §§2–4,6; BRIEF"),("Unidades","nmol/mol, (nmol/mol)² y coeficientes adimensionales según magnitud. En E02, ppb de fracción molar equivale numéricamente a nmol/mol.","SOL §1; dataset_metadata.md D7"),("Datos incrustados","CSV completo de 24 filas en orden original; certificado simulado m=1.003 y b=-0.4 solo para E02. No participa en la estimación KRISS/BIPM.","datasets/dataset_verificacion_multipunto.csv; dataset_metadata.md"),("Reporte","Consultar M7_Reporte: y, u_c, k=2 convencional, U y resultado redondeado. Cobertura aproximada 95 %, no exacta; Welch–Satterthwaite no calculado por falta de grados sustentados.","SOL §§4–5"),("Validación externa","Requiere evidencia independiente; reproducir cifras del SOL no valida completitud del presupuesto ni incertidumbre de estación, línea o niveles distintos.","SOL §6"),("Tarjeta EPA","Guía estadounidense de 2017 citada por SOL, no vigencia actual del CFR ni obligación local verificada. t₀ último control satisfactorio, t₁ hallazgo, t₂ restablecimiento. Ventana de investigación no equivale a invalidación universal; decidir con evidencia. QC no es u_c ni U.","SOL §6"),("Riesgos","Leer Auditoria: incluye riesgos M6/TipoB/M5 del BRIEF como transversales, no como datos de M7. No se corrige ni reescribe el SOL.","_orquestacion/BRIEF.md"),("Fuentes primarias citadas","KRISS §14.1 ec. 9–10 p. 9; BIPM.QM-K1 v2.1 App. 1 ec. 14 p. 23; JCGM 100:2008 G.4 opcional. Referencias citadas a través del solucionario, no una nueva revisión documental.","modulos/soluciones/SOL_M7.md"),("Reproducción","Generador previsto solo biblioteca estándar Python, zipfile y SpreadsheetML; leer CSV al generar, incrustar valores y recalcular cachés con precisión completa. Sin macros, vínculos externos o datos operativos reales.","BRIEF")]
    for r,row in enumerate(readme,2):
        for c,v in enumerate(row,1): add(R,r,c,v,5)
    sheets.append(("README",R,widths,None,{1:32,2:72,3:72,4:72,5:72,6:72,7:72,8:72,9:72,10:72,11:72,12:72,13:72,14:72,15:72}))
    # Ensure empty cells omitted and package
    workbook='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="%s" xmlns:r="%s"><bookViews><workbookView/></bookViews><sheets>%s</sheets><calcPr calcId="191029" calcMode="auto" fullCalcOnLoad="1" forceFullCalc="1"/></workbook>'%(NS,REL,''.join('<sheet name="%s" sheetId="%d" r:id="rId%d"/>'%(name,i,i) for i,(name,*_) in enumerate(sheets,1)))
    rels='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'+''.join('<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet%d.xml"/>'%(i,i) for i in range(1,len(sheets)+1))+'<Relationship Id="rId%d" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/></Relationships>'%(len(sheets)+1)
    types='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/><Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>'+''.join('<Override PartName="/xl/worksheets/sheet%d.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>'%i for i in range(1,len(sheets)+1))+'</Types>'
    rootrels='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>'
    recalculate_caches(sheets)
    parts = {"[Content_Types].xml": types, "_rels/.rels": rootrels,
             "xl/workbook.xml": workbook, "xl/_rels/workbook.xml.rels": rels,
             "xl/styles.xml": styles_xml()}
    for i, (name, rows, widths, autofilter, heights) in enumerate(sheets, 1):
        parts["xl/worksheets/sheet%d.xml" % i] = make_sheet(rows, widths, autofilter, heights)
    for xml in parts.values():
        ET.fromstring(xml.encode("utf-8"))
    with zipfile.ZipFile(OUT,"w",zipfile.ZIP_DEFLATED) as z:
        for part, xml in parts.items():
            z.writestr(part, xml)
    print(OUT)

if __name__ == "__main__":
    build()
