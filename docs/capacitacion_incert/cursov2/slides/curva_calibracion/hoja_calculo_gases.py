#!/usr/bin/env python3
"""Libros didácticos SO2, CO y NO/NOx/NO2; fuentes del cliente solo lectura.

Ejecutar con el Python del entorno openpyxl y -I. No importa hoja_calculo.py.
Después de generar es obligatorio recalcular con LibreOffice (recalc.py).
Las entradas no documentadas se identifican como supuestos, no como mediciones.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.comments import Comment
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

HERE = Path(__file__).resolve().parent
CLIENTES = HERE.parents[2] / 'aplicacion'
LIN = '1. LIN, CURV DE CAL Y SENSI'
INC = '5. INCERTIDUMBRE'
O3_ARCHIVO = 'FO-AM-132-02 Verificación Aire automático Ozono (O3) - 1FXNS3SH.xlsx'
RAW = 82
N = 50
FONT = 'Arial'
AZUL = Font(name=FONT, color='0000FF')
VERDE = Font(name=FONT, color='008000')
NEGRO = Font(name=FONT, color='000000')
NEGRITA = Font(name=FONT, bold=True)
TITULO = Font(name=FONT, bold=True, size=14)
CABECERA = Font(name=FONT, bold=True, color='FFFFFF')
FONDO_CAB = PatternFill('solid', fgColor='1F4E78')
AMARILLO = PatternFill('solid', fgColor='FFFF00')
RESULTADO = PatternFill('solid', fgColor='DDEBF7')
FINO = Side(style='thin', color='BFBFBF')
BORDE = Border(top=FINO, bottom=FINO, left=FINO, right=FINO)
AJUSTE = Alignment(wrap_text=True, vertical='top')
CONFIG = {
    'SO2': dict(unidad='ppb', norma='EN 14212', t=120, lh=131.6, factor=1000),
    'CO': dict(unidad='ppm', norma='EN 14626', t=10, lh=8.6, factor=1),
    'NO2': dict(unidad='ppb', norma='EN 14211', t=120, lh=104, factor=1000),
}


def celda(ws, ref, valor, font=None, fmt=None, editable=False, resultado=False, fuente=None):
    c = ws[ref]
    c.value = valor
    formula = isinstance(valor, str) and valor.startswith('=')
    c.font = font or (VERDE if formula and '!' in valor else NEGRO)
    c.border, c.alignment = BORDE, AJUSTE
    if fmt:
        c.number_format = fmt
    elif formula or isinstance(valor, (int, float)):
        c.number_format = '0.000000'
    if editable:
        c.fill = AMARILLO
        if not formula:
            c.font = AZUL
    if resultado:
        c.fill = RESULTADO
    if fuente:
        if any(ref in fuente for ref in ('image10.png', 'image11.png', 'F79')):
            fuente = O3_ARCHIVO + ' · ' + fuente
        c.comment = Comment(fuente, 'CALAIRE')
    return c


def cabecera(ws, fila, textos, col=1):
    for j, texto in enumerate(textos, col):
        c = celda(ws, f'{letra(j)}{fila}', texto, CABECERA)
        c.fill = FONDO_CAB
        c.alignment = Alignment(wrap_text=True, vertical='center', horizontal='center')
    ws.row_dimensions[fila].height = 34


def letra(n):
    from openpyxl.utils import get_column_letter
    return get_column_letter(n)


def titulo(ws, texto, sub):
    celda(ws, 'A1', texto, TITULO)
    celda(ws, 'A2', sub, Font(name=FONT, italic=True, color='595959'))
    ultima={'Instrucciones':'B','Datos':'K','Recta':'P','M1_GUM':'G','M2_EN':'J','Patrón':'D','GPT':'D','Resumen':'E'}[ws.title]
    ws.merge_cells(f'A1:{ultima}1')
    ws.merge_cells(f'A2:{ultima}2')
    ws.row_dimensions[1].height = 27
    ws.row_dimensions[2].height = 36
    ws.sheet_view.showGridLines = False
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.orientation = 'landscape'
    ws.page_setup.paperSize = ws.PAPERSIZE_A3
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
    ws.print_options.horizontalCentered = True
    ws.print_title_rows = '1:2'
    ws.oddFooter.center.text = 'CALAIRE · &A · página &P de &N'


def anchos(ws, mapping):
    for col, width in mapping.items():
        ws.column_dimensions[col].width = width


def lista(ws, ref, opciones):
    dv = DataValidation(type='list', formula1='"' + ','.join(map(str, opciones)) + '"')
    dv.errorTitle, dv.error = 'Entrada no válida', 'Seleccione uno de los valores de la lista.'
    dv.showErrorMessage, dv.errorStyle = True, 'stop'
    ws.add_data_validation(dv)
    dv.add(ref)


def fila(ws, r, nombre, valor, unidad, explicacion, editable=False, fuente=None, resultado=False):
    celda(ws, f'A{r}', nombre)
    celda(ws, f'B{r}', valor, editable=editable, fuente=fuente, resultado=resultado)
    celda(ws, f'C{r}', unidad)
    celda(ws, f'D{r}', explicacion)
    ws.row_dimensions[r].height = 44


def fuente(archivo, hoja, refs):
    return f'{archivo.name} · «{hoja}»!{refs}'


def leer_cliente(gas):
    archivo = next(CLIENTES.glob(f'*({gas})*.xlsx'))
    # Nunca guardar estos objetos: el cliente es solo lectura.
    valores = load_workbook(archivo, data_only=True)
    formulas = load_workbook(archivo, data_only=False)
    ws, inc = valores[LIN], valores[INC]
    cfg = dict(CONFIG[gas], gas=gas, archivo=archivo, curvas=[], gpt=[])
    cfg['entradas'] = {ref: inc[ref].value for ref in ('T13', 'T14', 'T15', 'T16', 'T17', 'T18', 'I18')}
    if gas != 'NO2':
        for camp, r0 in enumerate((43, 80, 117), 1):
            obs = []
            for j in range(5):
                cx, cy = letra(4 + 2*j), letra(5 + 2*j)
                nivel = ws[f'{cx}{r0-2}'].value
                for rep, r in enumerate(range(r0, r0+10), 1):
                    obs.append(dict(nivel=nivel, rep=rep, x=ws[f'{cx}{r}'].value,
                                    y=ws[f'{cy}{r}'].value, cx=f'{cx}{r}', cy=f'{cy}{r}', cn=f'{cx}{r0-2}'))
            cfg['curvas'].append(dict(canal=gas, camp=camp, fila=r0, obs=obs,
                                      fecha=str(ws[f'U{r0-7}'].value), analista=ws[f'U{r0-8}'].value))
    else:
        # En NO2 los encabezados de las campañas NO se separan uniformemente:
        # primeras réplicas NO 40,142,250; NOx 61,164,272; GPT 82,190,298.
        for camp, (rno, rnox, rgpt) in enumerate(((40, 61, 82), (142, 164, 190), (250, 272, 298)), 1):
            for canal, r0 in (('NO', rno), ('NOx', rnox)):
                obs = []
                for j in range(5):
                    cx, cy = letra(14+2*j), letra(15+2*j)
                    nivel = ws[f'{cx}{r0-2}'].value
                    for rep, r in enumerate(range(r0, r0+10), 1):
                        obs.append(dict(nivel=nivel, rep=rep, x=ws[f'{cx}{r}'].value,
                                        y=ws[f'{cy}{r}'].value, cx=f'{cx}{r}', cy=f'{cy}{r}', cn=f'{cx}{r0-2}'))
                cfg['curvas'].append(dict(canal=canal, camp=camp, fila=r0, obs=obs,
                                          fecha=str(ws[f'X{rno-7}'].value), analista=ws[f'X{rno-8}'].value))
            for canal in ('NO2', 'CONV'):
                obs = []
                for j in range(5):
                    base = 5+7*j
                    for rep, r in enumerate(range(rgpt, rgpt+10), 1):
                        cx = f'{letra(base+5)}{r}'
                        cy = f'{letra(base+4 if canal == "NO2" or j == 0 else base+6)}{r}'
                        # CONV reproduce el cero de la regresión de eficiencia del cliente (NO2_ind).
                        obs.append(dict(nivel=100*j, rep=rep, x=ws[cx].value, y=ws[cy].value,
                                        cx=cx, cy=cy, cn=f'{letra(base)}{rgpt-2}', gptr=90+(camp-1)*50+j*10+rep-1))
                cfg['curvas'].append(dict(canal=canal, camp=camp, fila=rgpt, obs=obs,
                                          fecha=str(ws[f'X{rno-7}'].value), analista=ws[f'X{rno-8}'].value))
            for j in range(5):
                for rep, r in enumerate(range(rgpt, rgpt+10), 1):
                    base = 5+7*j
                    refs = [f'{letra(base+k)}{r}' for k in range(5)]
                    cfg['gpt'].append(dict(camp=camp, nivel=100*j, rep=rep, refs=refs,
                                           valores=[ws[c].value for c in refs], cero=f'I{r}'))
        # Hoja 5 NO2: disposición distinta de SO2/CO.
        cfg['entradas'] = {ref: inc[ref].value for ref in ('T13', 'T14', 'T15', 'T16', 'T17', 'T18', 'T19', 'I18')}
        cfg['refs_patron'] = {'cil':'T13', 'ucil':'T14', 'air':'T16', 'gas':'T17', 'k':'T19', 'res':'I18'}
    for cur in cfg['curvas']:
        if len(cur['obs']) != N or any(not isinstance(o[k], (int, float)) for o in cur['obs'] for k in ('x','y','nivel')):
            raise ValueError(f'Datos incompletos en {gas} {cur["canal"]} campaña {cur["camp"]}')
        for obs in cur['obs']:
            obs['formula_x_cliente'] = formulas[LIN][obs['cx']].value
            obs['formula_y_cliente'] = formulas[LIN][obs['cy']].value
    # Se almacenan entradas tal cual; las direcciones particulares se verifican al construir.
    cfg['inc_valores'] = {c.coordinate: c.value for row in inc for c in row if c.value is not None}
    valores.close()
    formulas.close()
    return cfg


def instrucciones(wb, cfg):
    ws = wb.active
    ws.title = 'Instrucciones'
    titulo(ws, f'Incertidumbre de la curva · {cfg["gas"]} · CALAIRE',
           f'GUM H.3 y falta de ajuste {cfg["norma"]}; cilindro + dilución y trazabilidad explícita.')
    notas = [
        ('Uso', 'Datos!C4 selecciona curva/canal; C6 = t; C7 = l_h; C8 = k de la combinación ilustrativa. Todas las curvas están en la tabla de origen desde Datos!A82.'),
        ('Recorrido', 'Datos → Recta → M1_GUM → M2_EN → Patrón → GPT (NO2) → Resumen.'),
        ('Azul', 'Dato copiado; cada celda numérica copiada tiene comentario con archivo, hoja y celda.'),
        ('Azul + amarillo', 'Entrada editable. Sustituya los supuestos documentados por datos trazables.'),
        ('Verde / negro', 'Verde: fórmula enlazada a otra hoja; negro: fórmula local. No escribir sobre resultados.'),
        ('Unidades', f'{cfg["unidad"]}. Cilindro expresado originalmente en ppm; conversión explícita a la unidad del ejercicio.'),
        ('Método 1', 'JCGM 100:2008, H.3/H.13. OLS de las 50 observaciones, no solo de cinco promedios. u_c[b(t)] es incertidumbre de la recta, no predicción de una lectura ni calibración inversa.'),
        ('Método 2', f'{cfg["norma"]}: ≥6 niveles incluido el cero y ≥5 réplicas/nivel. El cliente tiene 5×10: NO cumple el diseño, aunque r_max sea pequeño. Resultados ilustrativos, no declaración de conformidad EN.'),
        ('l_h / l_8h', 'Editable: NO2=104 ppb (handout_no_nox.md:153); SO2≈131.6 ppb y CO l_8h≈8.6 ppm (reportes/verificacion_EN14212_EN14626.md:148–151). Para SO2/CO el material señala pendiente cotejo con Directiva y conversión T/P. CO no es nivel horario: el rótulo común l_h representa l_8h.'),
        ('Patrón', 'X=C_cil Qgas/(Qgas+Qaire). Incertidumbres expandidas porcentuales se dividen por 100 y por su propio k. Independencia de cilindro/MFC supuesta.'),
        ('Caudales', 'No constan registros de Qgas y Qaire para estos puntos. Modo 0 infiere caudales nominales del X objetivo y Qtotal supuesto: NO son mediciones. Modo 1 usa caudales manuales.'),
        ('Sesgo MFC', 'No se sabe si se corrigió. Patrón!B24: 0=pendiente/omitido, 1=corrección en caudal, 2=límites rectangulares residuales. No sumar el mismo sesgo dos veces. Los errores de la imagen están en % de fondo de escala, no % de lectura.'),
        ('MFC verificados', 'O3 / xl/media/image10.png: alta 0–10 L/min, U=0.54%, k=2; image11.png: baja 0–100 cm³/min, U=0.42%, k=2. CAL_9197_6103_2402313. Confirmar base del porcentaje U y aplicabilidad al calibrador real.'),
        ('Advertencia CO/NO2', 'CO identifica Sabio 4010M serie 33400918; NO2 identifica Sabio 4010M serie 9197. No coincide inequívocamente con certificado Environics 6103/9197: U_MFC copiadas de hoja 5 requieren confirmar trazabilidad.'),
        ('No doble conteo', 'GUM y EN son alternativas para la curva: NO se suman. La resolución del analizador y la eficiencia no pertenecen a la incertidumbre del cilindro.'),
        ('Alcance', 'Resultados docentes, no presupuesto acreditable completo: faltan registros de caudal, pureza aire cero, correlaciones y evidencia de correcciones. k=2 del cilindro es supuesto pendiente de certificado, no inferido del /200.'),
        ('Fuente cliente', cfg['archivo'].name + ' (solo lectura), hojas «'+LIN+'» y «'+INC+'».'),
        ('Fuente O3 (solo lectura)', O3_ARCHIVO+'; certificados MFC incrustados xl/media/image10.png y image11.png; polinomio fotómetro en hoja «5. INCERTIDUMBRE»!F79.'),
    ]
    if cfg['gas'] == 'NO2':
        notas += [
            ('Canales NO2', '12 selecciones: NO, NOx, NO2_ind frente a OUT y CONV frente a OUT, tres campañas. OUT y CONV se reconstruyen con fórmulas de GPT. NO/NOx usan cilindro diluido; NO2/CONV usan GPT. OLS en OUT tiene X medido/correlacionado: solo ilustrativo, no referencia independiente.'),
            ('GPT físico', 'ΔNO = NO inicial − NO remanente; NO2 total = ΔNO + fondo NO2. O3 es ruta de referencia alternativa y comprobación estequiométrica: no sumar su u otra vez si ya se usa ΔNO.'),
            ('Eficiencia', 'η afecta canal analítico, no cantidad físicamente generada. GPT separa u(X_NO2) de u(X_NO2 equivalente corregido por η); Resumen no agrega η dos veces.'),
        ]
    for r, (a,b) in enumerate(notas, 4):
        celda(ws, f'A{r}', a, NEGRITA)
        celda(ws, f'B{r}', b)
        ws.row_dimensions[r].height = 47
    anchos(ws, {'A':25, 'B':120})
    ws.print_area = f'A1:B{3+len(notas)}'


def datos(wb, cfg):
    ws = wb.create_sheet('Datos')
    u = cfg['unidad']
    titulo(ws, f'Datos · {cfg["gas"]} · 50 observaciones por selección',
           'La tabla inferior conserva todas las curvas; los enlaces superiores cambian con C4.')
    celda(ws, 'A4', 'Curva seleccionada', NEGRITA)
    celda(ws, 'C4', 1, editable=True, fuente='Entrada docente: selector de la tabla N16:T; no es dato de medición.')
    lista(ws, 'C4', range(1, len(cfg['curvas'])+1))
    for r, nombre, valor, unidad, nota in [
        (6,'t: concentración de evaluación',cfg['t'],u,'Supuesto docente editable, no punto normativo.'),
        (7,'l_8h: nivel CO' if cfg['gas']=='CO' else 'l_h: nivel EN',cfg['lh'],u,
         'NO2 104 ppb: handout_no_nox.md:153. SO2 131.6 ppb / CO l_8h 8.6 ppm: verificacion_EN14212_EN14626.md:148–151; conversión y Directiva pendientes de cotejo.'),
        (8,'k combinación ilustrativa',2,'—','Supuesto de cobertura para Resumen; no sustituye los k individuales de certificados.'),
        (9,'Criterio r_max',4,'%','Criterio EN de falta de ajuste; no sustituye comprobar diseño. Material del curso / tablas de prestaciones EN.'),
    ]:
        ws.merge_cells(f'A{r}:B{r}')
        celda(ws,f'A{r}',nombre)
        celda(ws,f'C{r}',valor,editable=True,fuente=nota)
        celda(ws,f'D{r}',unidad)
        ws.merge_cells(f'E{r}:K{r}')
        celda(ws,f'E{r}',nota)
        ws.row_dimensions[r].height = 32
    for r,nombre,formula in [(10,'Canal', '=INDEX($O$16:$O$27,$C$4)'),
                             (11,'Campaña', '=INDEX($P$16:$P$27,$C$4)'),
                             (12,'Fecha', '=INDEX($Q$16:$Q$27,$C$4)')]:
        celda(ws,f'A{r}',nombre)
        celda(ws,f'C{r}',formula)
    cabecera(ws,15,['i',f'Nivel ({u})','Réplica','Fuente X','Fuente y','','','','',f'X seleccionada ({u})',f'y seleccionada ({u})'])
    end = RAW+N*len(cfg['curvas'])-1
    for i in range(N):
        r = 16+i
        celda(ws,f'A{r}',i+1,fmt='0')
        offset=f'($C$4-1)*50+A{r}'
        for dest,src in [('B','C'),('C','D'),('D','G'),('E','H'),('J','E'),('K','F')]:
            celda(ws,f'{dest}{r}',f'=INDEX(${src}${RAW}:${src}${end},{offset})',resultado=dest in 'JK')
    cabecera(ws,15,['ID','Canal','Campaña','Fecha','Analista','Primera fila','Unidad'],14)
    for idx, cur in enumerate(cfg['curvas'],1):
        r = 15+idx
        for col,val in zip('NOPQRST',(idx,cur['canal'],cur['camp'],cur['fecha'],cur['analista'],cur['fila'],u)):
            meta0=(40,142,250)[cur['camp']-1] if cfg['gas']=='NO2' else cur['fila']
            meta_col='X' if cfg['gas']=='NO2' else 'U'
            origen=fuente(cfg['archivo'],LIN,f'{meta_col}{meta0-7 if col=="Q" else meta0-8}') if col in 'QR' else 'Índice o rótulo del diseño extraído; '+fuente(cfg['archivo'],LIN,f'filas desde {cur["fila"]}')
            celda(ws,f'{col}{r}',val,AZUL,fuente=origen)
        for i, obs in enumerate(cur['obs']):
            rr = RAW+(idx-1)*N+i
            values=(idx,cur['canal'],obs['nivel'],obs['rep'],obs['x'],obs['y'],obs['cx'],obs['cy'])
            for col,val in zip('ABCDEFGH',values):
                ref_cliente=obs['cn'] if col=='C' else (obs['cx'] if col in 'EG' else obs['cy'])
                origen=fuente(cfg['archivo'],LIN,ref_cliente) if col in 'CEFGH' else 'Índice generado del orden de curvas/niveles/réplicas; no es resultado de medición.'
                celda(ws,f'{col}{rr}',val,AZUL,fuente=origen)
            if cur['canal'] in ('NO2','CONV'):
                gr=obs['gptr']
                celda(ws,f'E{rr}',f'=GPT!J{gr}',fuente=fuente(cfg['archivo'],LIN,obs['cx'])+'; reconstruido en GPT, no resultado fijo.')
                coly = 'H' if cur['canal']=='NO2' or obs['nivel']==0 else 'K'
                celda(ws,f'F{rr}',f'=GPT!{coly}{gr}',fuente=fuente(cfg['archivo'],LIN,obs['cy'])+'; CONV cero usa NO2_ind como cliente.')
    cabecera(ws,81,['ID curva','Canal',f'Nivel ({u})','Réplica',f'X ({u})',f'y ({u})','Celda X cliente','Celda y cliente'])
    celda(ws,'A69','OLS: X se considera sin error dentro del ajuste; u(X) se trata aparte. En NO2 X=OUT comparte mediciones con y: resultado docente, no validación metrológica.')
    ws.merge_cells('A69:K70')
    anchos(ws,{'A':10,'B':13,'C':14,'D':17,'E':17,'F':16,'G':15,'H':15,'I':3,'J':18,'K':18,
               'M':3,'N':9,'O':14,'P':10,'Q':23,'R':12,'S':14,'T':10})
    ws.freeze_panes='J16'
    ws.auto_filter.ref=f'A81:H{end}'
    ws.print_area='A1:T70'


def recta(wb,cfg):
    ws=wb.create_sheet('Recta');u=cfg['unidad']
    titulo(ws,'Paso 0 · Recta y = A + B·X por OLS de todas las observaciones',
           'X y y en '+u+'. Cada fila es una réplica; cero incluido. No usar R² como falta de ajuste.')
    cabecera(ws,5,['i','Nivel',f'X ({u})',f'y ({u})','X−X̄','(X−X̄)²','y−ȳ','(X−X̄)(y−ȳ)','ŷ = A+BX','e = y−ŷ','e²'])
    for i in range(N):
        r,d=6+i,16+i
        forms={'A':f'=Datos!A{d}','B':f'=Datos!B{d}','C':f'=Datos!J{d}','D':f'=Datos!K{d}',
               'E':f'=C{r}-$N$9','F':f'=E{r}^2','G':f'=D{r}-$N$10','H':f'=E{r}*G{r}',
               'I':f'=$N$14+$N$13*C{r}','J':f'=D{r}-I{r}','K':f'=J{r}^2'}
        for col,f in forms.items():celda(ws,f'{col}{r}',f)
    for col in 'CDEFGHJK':celda(ws,f'{col}56',f'=SUM({col}6:{col}55)')
    cabecera(ws,5,['Magnitud','Valor','Unidad','Qué significa'],13)
    rows=[(6,'n','=COUNT(C6:C55)','—','Número de pares, no número de niveles.'),
          (7,'ΣX','=C56',u,'Suma de X.'),(8,'Σy','=D56',u,'Suma de y.'),
          (9,'X̄','=N7/N6',u,'Promedio de X.'),(10,'ȳ','=N8/N6',u,'Promedio de y.'),
          (11,'Sxx','=F56',u+'²','Dispersión de X alrededor de su promedio.'),
          (12,'Sxy','=H56',u+'²','Producto cruzado centrado.'),(13,'B pendiente','=N12/N11','—','Ideal uno.'),
          (14,'A intercepto','=N10-N13*N9',u,'Ideal cero.'),
          (15,'B comprobación','=SLOPE(D6:D55,C6:C55)','—','Misma pendiente.'),
          (16,'A comprobación','=INTERCEPT(D6:D55,C6:C55)',u,'Mismo intercepto.'),
          (17,'Σe²','=K56',u+'²','Suma de cuadrados residual.'),(18,'Σe','=J56',u,'Cero salvo redondeo.')]
    for r,n,v,unit,note in rows:
        for col,val in zip('MNOP',(n,v,unit,note)):celda(ws,f'{col}{r}',val,resultado=col=='N' and r in (13,14))
        ws.row_dimensions[r].height=29
    anchos(ws,{**{letra(j):14 for j in range(1,12)},'L':3,'M':26,'N':18,'O':10,'P':45})
    ws.freeze_panes='C6';ws.print_area='A1:P56'


def m1(wb,cfg):
    ws=wb.create_sheet('M1_GUM');u=cfg['unidad']
    titulo(ws,'Método 1 · GUM H.3 / H.13', 'Dos orígenes equivalentes: t₀=X̄ y t₀=0; conservar la correlación de intercepto y pendiente.')
    cabecera(ws,5,['Paso','Magnitud','Fórmula','t₀ = X̄','t₀ = 0','Unidad','Qué significa'])
    rows=[
        (6,'1','n','', '=Recta!N6','=Recta!N6','—','Número de observaciones.'),
        (7,'1','Σe²','', '=Recta!N17','=Recta!N17',u+'²','Residuo cuadrático total.'),
        (8,'1','s²','Σe²/(n−2)','=D7/(D6-2)','=E7/(E6-2)',u+'²','Varianza residual; n−2 grados de libertad.'),
        (9,'1','s','√s²','=SQRT(D8)','=SQRT(E8)',u,'Dispersión residual.'),
        (10,'1','s comprobación','STEYX','=STEYX(Recta!D6:D55,Recta!C6:C55)','',u,'Debe coincidir con D9.'),
        (11,'2','t₀','', '=Recta!N9',0,u,'Origen elegido; cero es constante matemática.'),
        (12,'2','Σθ','ΣX−n t₀','=Recta!N7-D6*D11','=Recta!N7-E6*E11',u,'θ=X−t₀.'),
        (13,'2','Σθ²','Σ(X−t₀)²','=SUMPRODUCT((Recta!$C$6:$C$55-D11)^2)','=SUMPRODUCT((Recta!$C$6:$C$55-E11)^2)',u+'²','Suma de cuadrados con el origen elegido.'),
        (14,'2','Determinante','n Σθ²−(Σθ)²','=D6*D13-D12^2','=E6*E13-E12^2',u+'²','No cambia al trasladar el origen.'),
        (15,'3','u(y₁)','√(s² Σθ² / D)','=SQRT(D8*D13/D14)','=SQRT(E8*E13/E14)',u,'Incertidumbre del valor ajustado en t₀.'),
        (16,'3','u(y₂)','√(n s² / D)','=SQRT(D6*D8/D14)','=SQRT(E6*E8/E14)','—','Incertidumbre de pendiente.'),
        (17,'4','r(y₁,y₂)','−Σθ/√(n Σθ²)','=-D12/SQRT(D6*D13)','=-E12/SQRT(E6*E13)','—','Correlación; con t₀=X̄ es cero.'),
        (18,'5','t','', '=Datos!C6','=Datos!C6',u,'Punto de evaluación editable en Datos.'),
        (19,'5','Término 1','u²(y₁)','=D15^2','=E15^2',u+'²','Incertidumbre del valor en el origen.'),
        (20,'5','Término 2','(t−t₀)² u²(y₂)','=(D18-D11)^2*D16^2','=(E18-E11)^2*E16^2',u+'²','Contribución de pendiente.'),
        (21,'5','Término 3','2(t−t₀)u(y₁)u(y₂)r','=2*(D18-D11)*D15*D16*D17','=2*(E18-E11)*E15*E16*E17',u+'²','Covarianza imprescindible al usar origen cero.'),
        (22,'5','u_c²[b(t)]','Σ términos','=SUM(D19:D21)','=SUM(E19:E21)',u+'²','Varianza de la recta.'),
        (23,'5','u_c[b(t)]','√varianza','=SQRT(D22)','=SQRT(E22)',u,'Resultado: D23 y E23 deben coincidir.'),
        (24,'✘','Sin correlación (incorrecto)','', '', '=SQRT(E19+E20)',u,'No usar este resultado.'),
    ]
    for r,p,n,form,d,e,unit,note in rows:
        for col,val in zip('ABCDEFG',(p,n,form,d,e,unit,note)):celda(ws,f'{col}{r}',val,resultado=col in 'DE' and r==23)
        ws.row_dimensions[r].height=35
    anchos(ws,{'A':7,'B':28,'C':28,'D':20,'E':20,'F':10,'G':63})
    ws.print_area='A1:G24'


def m2(wb,cfg):
    ws=wb.create_sheet('M2_EN');u=cfg['unidad'];norma=cfg['norma']
    titulo(ws,'Método 2 · Falta de ajuste '+norma,
           'Misma recta OLS; promedios de cada nivel. EN 14211: Anexo A y E.11; cálculo con cinco niveles solo ilustrativo.')
    cabecera(ws,4,['Diseño','Observado','Exigido','Qué significa'])
    for r,n,v,req,note in [(5,'Niveles','=COUNT(A12:A16)',6,'Incluido el cero: cliente NO cumple ≥6.'),
                           (6,'Mínimo réplicas','=MIN(B12:B16)',5,'Cada nivel requiere ≥5.')]:
        for col,val in zip('ABCD',(n,v,req,note)):celda(ws,f'{col}{r}',val,fuente=norma+' · diseño de falta de ajuste')
    celda(ws,'A7','Validez del diseño')
    celda(ws,'B7','=IF(AND(B5>=C5,B6>=C6),"Diseño suficiente","ILUSTRATIVO: diseño insuficiente")')
    ws.merge_cells('B7:D7')
    cabecera(ws,11,[f'Nivel ({u})','Réplicas','ΣX',f'X̄_c ({u})','Σy',f'ȳ_c ({u})','Recta A+B X̄_c','r_c','r_rel (%)','|r_rel| (%)'])
    for j in range(5):
        r=12+j
        celda(ws,f'A{r}',f'=Datos!B{16+10*j}')
        fs={'B':f'=COUNTIF(Recta!$B$6:$B$55,A{r})','C':f'=SUMIF(Recta!$B$6:$B$55,A{r},Recta!$C$6:$C$55)',
            'D':f'=C{r}/B{r}','E':f'=SUMIF(Recta!$B$6:$B$55,A{r},Recta!$D$6:$D$55)',
            'F':f'=E{r}/B{r}','G':f'=Recta!$N$14+Recta!$N$13*D{r}',
            'H':f'=F{r}-G{r}','I':f'=IF(A{r}=0,"no aplica",100*H{r}/D{r})',
            'J':f'=IF(ISNUMBER(I{r}),ABS(I{r}),"")'}
        for col,f in fs.items():celda(ws,f'{col}{r}',f)
    cabecera(ws,19,['Magnitud','Valor','Unidad','Qué significa'])
    for r,n,v,unit,note in [
        (20,'r_max','=MAX(J12:J16)','%','Máximo residuo relativo absoluto excluido el nivel nominal cero.'),
        (21,'Nivel peor','=INDEX(A12:A16,MATCH(B20,J12:J16,0))',u,'Nivel nominal donde ocurre r_max.'),
        (22,'Criterio','=Datos!C9','%','Prestación de falta de ajuste, no incertidumbre.'),
        (23,'Comparación numérica','=IF(B20<=B22,"BAJO criterio; diseño no válido","SOBRE criterio; diseño no válido")','—','NO es conformidad normativa: ver B7.'),
        (24,'l_h','=Datos!C7',u,'Entrada editable: supuesto docente, no nivel reglamentario confirmado.'),
        (25,'u_l,lh','=B20/100*B24/SQRT(3)',u,'(r_max/100) l_h / √3; distribución rectangular. Alternativa a M1, no sumar.'),
    ]:fila(ws,r,n,v,unit,note,resultado=r==25)
    anchos(ws,{'A':32,'B':24,'C':12,'D':52,'E':16,'F':16,'G':23,'H':17,'I':19,'J':19})
    ws.print_area='A1:J25'


def patron(wb,cfg):
    ws=wb.create_sheet('Patrón');u=cfg['unidad'];gas=cfg['gas']
    titulo(ws,'Patrón · cilindro y dilución dinámica',
           'Se separan incertidumbre de certificado y sesgo. Caudales nominales inferidos: sustituir por registros reales.')
    cabecera(ws,4,['Magnitud','Valor','Unidad','Qué significa / fuente'])
    # Las referencias de NO2 se completan tras verificar la disposición real de hoja 5.
    refs = cfg.get('refs_patron',{'cil':'T13','ucil':'T14','air':'T15','gas':'T16','k':'T18','res':'I18'})
    inc=cfg['inc_valores']
    rows=[
        (5,'C_cil (certificado)',inc[refs['cil']],'ppm','Concentración cilindro; '+fuente(cfg['archivo'],INC,refs['cil']),True,refs['cil']),
        (6,'Conversión ppm → unidad',cfg['factor'],u+'/ppm','Identidad de unidades: 1000 ppb/ppm; para CO, 1 ppm/ppm.',False,None),
        (7,'C_cil en unidad del ejercicio','=B5*B6',u,'Concentración antes de diluir.',False,None),
        (8,'U_cil expandida',inc[refs['ucil']],'%','Dato hoja 5; verificar certificado del cilindro y k.',True,refs['ucil']),
        (9,'k_cil',2,'—','Supuesto k=2: hoja 5 usa /200, pero falta verificar declaración del certificado del cilindro.',True,None),
        (10,'U_MFC gas expandida',inc[refs['gas']],'%','Hoja 5 '+refs['gas']+'; O3 image11.png, baja 0–100 cm³/min, 0.42%, k=2. Aplicabilidad/base de % pendientes.',True,refs['gas']),
        (11,'k_MFC gas',2,'—','Verificado: O3 xl/media/image11.png, encabezado «Incertidumbre % (k=2)».',True,None),
        (12,'U_MFC aire expandida',inc[refs['air']],'%','Hoja 5 '+refs['air']+'; O3 image10.png, alta 0–10 L/min, 0.54%, k=2. Aplicabilidad/base de % pendientes.',True,refs['air']),
        (13,'k_MFC aire',2,'—','Verificado: O3 xl/media/image10.png, encabezado k=2.',True,None),
        (14,'X objetivo nominal','=IF(OR(Datos!C10="NO2",Datos!C10="CONV"),GPT!B7,Datos!C6)' if gas=='NO2' else '=Datos!C6',u,'NO2/CONV: NO inicial objetivo, GPT!B7. NO/NOx/SO2/CO: t. No es un caudal observado.',False,None),
        (15,'Qtotal nominal',2000,'cm³/min','Supuesto docente, no registro del cliente. Misma base T/P para ambos caudales.',True,None),
        (16,'Modo de caudales (0/1)',0,'—','0=inferidos de X objetivo; 1=manuales B17/B18.',True,None),
        (17,'Qgas manual',20,'cm³/min','Ejemplo editable, NO dato del cliente. Solo se usa en modo 1.',True,None),
        (18,'Qaire manual',1980,'cm³/min','Ejemplo editable, NO dato del cliente. Solo se usa en modo 1.',True,None),
        (19,'Qgas nominal','=IF(B16=0,B14/B7*B15,B17)','cm³/min','Si modo 0: Qgas = Xobjetivo/Ccil × Qtotal.',False,None),
        (20,'Qaire nominal','=IF(B16=0,(1-B14/B7)*B15,B18)','cm³/min','Si modo 0: Qaire=(1−f)Qtotal.',False,None),
        (21,'X sin corrección','=B7*B19/(B19+B20)',u,'X=Ccil Qgas/(Qgas+Qaire).',False,None),
        (22,'Corrección δQgas',0,'cm³/min','Opcional: flujo real menos indicado. No cargar automáticamente errores %FE como % de lectura.',True,None),
        (23,'Corrección δQaire',0,'cm³/min','Opcional; se aplica únicamente con B24=1.',True,None),
        (24,'Modo sesgo (0/1/2)',0,'—','0=pendiente, omitido; 1=corregir Q; 2=sesgo residual rectangular. No se conoce qué hizo el cliente.',True,None),
        (25,'a_gas: semiancho residual',0,'cm³/min','B24=2: límite absoluto de sesgo no corregido. Convertir %FE × escala/100; cero aquí NO significa ausencia comprobada.',True,None),
        (26,'a_aire: semiancho residual',0,'cm³/min','B24=2: límite absoluto. Alta errores 0.762–1.497 %FE; baja 0.34–2.68 %FE (imágenes O3).',True,None),
        (27,'u impureza en aire cero',0,u,'Incertidumbre estándar de concentración en aire antes de diluir; sensibilidad (1−f). Sin dato: cero omitido, no pureza perfecta. Media de impureza supuesta cero.',True,None),
        (28,'Qgas efectivo','=B19+IF(B24=1,B22,0)','cm³/min','Aplica corrección solo en modo 1.',False,None),
        (29,'Qaire efectivo','=B20+IF(B24=1,B23,0)','cm³/min','Misma condición que Qgas.',False,None),
        (30,'X diluido','=B7*B28/(B28+B29)',u,'Referencia de SO2/CO/NO. Para NO2, es NO inicial, no NO2.',False,None),
        (31,'f dilución','=B30/B7','fracción','f = X/Ccil.',False,None),
        (32,'u_rel cilindro','=B8/(100*B9)','fracción','Ucil/(100 kcil).',False,None),
        (33,'u_rel MFCgas','=B10/(100*B11)','fracción','Se trata el porcentaje U como relativo a lectura: confirmar base del certificado.',False,None),
        (34,'u_rel MFCaire','=B12/(100*B13)','fracción','Separado de los errores %FE de verificación.',False,None),
        (35,'u_rel² dilución','=B32^2+(1-B31)^2*(B33^2+B34^2)','fracción²','Modelo solicitado: independencia, (1−f) para ambos MFC. No dividir nuevamente por k.',False,None),
        (36,'u sesgo residual','=IF(B24=2,SQRT((B7*B29/(B28+B29)^2*B25)^2+(B7*B28/(B28+B29)^2*B26)^2)/SQRT(3),0)',u,'Derivadas ∂X/∂Qgas y ∂X/∂Qaire × semianchos /√3. Evita singularidad en cero.',False,None),
        (37,'u(X) estándar','=SQRT(B30^2*B35+B36^2+((1-B31)*B27)^2)',u,'Cilindro+dilución + sesgo opcional + (1−f)·u impureza aire cero. RESULTADO condicionado a supuestos.',False,None),
        (38,'u(X)/X','=IF(B30=0,0,B37/ABS(B30))','fracción','En cero no hay porcentaje definido; se muestra cero convencional y se revisa u absoluta.',False,None),
        (39,'Estado','=IF(B24=0,"PENDIENTE: sesgo MFC no evaluado","Modelo de sesgo activado; verificar entradas")','—','Nunca inferir que el calibrador estaba corregido a partir de esta hoja.',False,None),
        (42,'Resolución del analizador',inc[refs['res']],u,'Fuente '+refs['res']+'. NO se agrega a incertidumbre del patrón. El cliente usa resolución/√6 (diferencia de lecturas); lectura única rectangular sería /√12.',False,refs['res']),
    ]
    for r,n,v,unit,note,edit,ref in rows:
        fila(ws,r,n,v,unit,note,editable=edit,fuente=fuente(cfg['archivo'],INC,ref) if ref else note,resultado=r==37)
        if ref and not isinstance(v,str):ws[f'B{r}'].font=AZUL
    lista(ws,'B16',(0,1));lista(ws,'B24',(0,1,2))
    certref={'SO2':'U26','CO':'T26','NO2':'T27'}[gas]
    fila(ws,43,'Certificado del cilindro',inc[certref],'—',fuente(cfg['archivo'],INC,certref)+'; el identificador no demuestra k ni vigencia.',fuente=fuente(cfg['archivo'],INC,certref))
    ws['B43'].font=AZUL
    for r,note in [(44,'No basta con /200: es válido solo si U está en % y el certificado declara k=2.'),
                   (45,'Cliente hoja5 T104 suma linealmente componentes estándar; aquí la combinación es cuadrática con sensibilidades.'),
                   (46,'Estas contribuciones del patrón están correlacionadas entre niveles: no dividir entre √50 ni incorporarlas como ruido OLS.'),
                   (47,'CO y NO2: comprobar identidad del calibrador; no trasladar automáticamente certificado 6103/9197 a Sabio 4010M.')]:
        celda(ws,f'A{r}',note);ws.merge_cells(f'A{r}:D{r}');ws.row_dimensions[r].height=32
    anchos(ws,{'A':39,'B':27,'C':14,'D':104});ws.print_area='A1:D47'


def gpt(wb,cfg):
    ws=wb.create_sheet('GPT')
    titulo(ws,'GPT · NO + O₃ → NO₂ + O₂',
           'Referencia física ΔNO separada de eficiencia del canal. Datos reales de las tres campañas abajo; supuestos explícitos arriba.')
    cabecera(ws,4,['Magnitud','Valor','Unidad','Qué significa'])
    rows=[
        (5,'Campaña seleccionada','=Datos!C11','—','El selector de Datos elige campaña y canal.',False),
        (6,'Razón nominal NO inicial / t','=IF(B43=1,B45/(B45-B46),2)','—','Modo B43=1: conserva fracción NO remanente observada en el nivel B44 del cliente y la escala a t. Modo 0: escenario NO inicial=2t. No son caudales registrados.',False),
        (7,'NO inicial objetivo','=Datos!C6*B6','ppb','Fija Patrón!B14; se diluye el cilindro NO de 51.3 ppm. Cambiar t cambia todo el modelo.',False),
        (8,'NO inicial asignado','=\'Patrón\'!B30','ppb','NO0 = Ccil Qgas/(Qgas+Qaire), con correcciones opcionales.',False),
        (9,'u(NO inicial)','=\'Patrón\'!B37','ppb','Incluye cilindro+dilución, no la dispersión de una lectura NO.',False),
        (10,'Modo NO remanente (0/1)',0,'—','0=escenario NO0−t, no medición; 1=medición manual B11.',True),
        (11,'NO remanente manual',120,'ppb','Ejemplo editable: reemplazar por valor asignado con calibración NO. No extraído del cliente.',True),
        (12,'NO remanente usado','=IF(B10=0,B8-Datos!C6,B11)','ppb','Concentración NO después de titular. Debe ser ≥0 y menor que NO0.',False),
        (13,'u_ind(NO remanente)','=IF(B43=1,STDEV(INDEX(F90:F239,(B5-1)*50+B44/100*10+1):INDEX(F90:F239,(B5-1)*50+B44/100*10+10))/SQRT(10),0.5)','ppb','Modo cliente: s(NOrem)/√10 del nivel B44; incertidumbre de media, no de lectura única. Modo escenario: supuesto estándar 0.5 ppb. Uso absoluto a t supuesto. Faltan calibración NO y covarianza de lecturas.',False),
        (14,'u_ind(NO inicial)','=IF(B43=1,STDEV(INDEX(D90:D239,(B5-1)*50+B44/100*10+1):INDEX(D90:D239,(B5-1)*50+B44/100*10+10))/SQRT(10),0.5)','ppb','Modo cliente: s(NOorg)/√10. Se supone independencia de las fluctuaciones inicial/remanente y de la escala común; confirmar covarianza de lecturas.',False),
        (15,'Escala común NO (0/1)',1,'—','1: misma escala de cilindro/dilución en NO0 y NOrem. 0: remanente independiente y su u total se ingresa en B13.',True),
        (16,'u escala común remanente','=IF(AND(B15=1,B8<>0),ABS(B12/B8)*B9,0)','ppb','Para escala común: u(NOr)=|NOr/NO0|u(NO0).',False),
        (17,'cov(NO0,NOrem)','=IF(B15=1,B9*B16,0)','ppb²','Covarianza de escala común, correlación +1. Cancelación parcial al restar; no sumar NO0 y NOrem como independientes.',False),
        (18,'ΔNO generado','=B8-B12','ppb','NO2 generado por estequiometría 1:1; eficiencia NO2→NO NO modifica esta cantidad.',False),
        (19,'u(ΔNO)','=SQRT(MAX(0,B9^2+B16^2-2*B17+B13^2+B14^2))','ppb','Ley de propagación con covarianza. Supuesto: lecturas independientes y misma escala común si B15=1.',False),
        (20,'Fondo NO2 inicial',0,'ppb','Dato faltante: inicialmente cero omitido. Cliente suma I(fila), que es NO2 indicado en cero, no certificado de impureza.',True),
        (21,'u(fondo NO2)',0,'ppb','Falta dato del cilindro/aire cero: cero omitido, no incertidumbre nula demostrada.',True),
        (22,'O3 añadido asignado','=Datos!C6','ppb','Entrada de escenario inicialmente igual a t, NO medición trazable del cliente. Reemplazar por O3 asignado si se usa ruta 2; no dar trazabilidad por igualdad con ΔNO.',False),
        (23,'m3 certificado O3',1.3e-8,'ppb⁻²','O3 cliente «5. INCERTIDUMBRE»!F79. Uexp(x)=m3 x³+m2 x²+m1 x+b; no es corrección.',True),
        (24,'m2 certificado O3',-5.8e-6,'ppb⁻¹','O3 cliente hoja 5!F79.',True),
        (25,'m1 certificado O3',0.005,'—','O3 cliente hoja 5!F79.',True),
        (26,'b certificado O3',0.62,'ppb','O3 cliente hoja 5!F79; rango 0–500 ppb.',True),
        (27,'k fotómetro',2,'—','Certificado O3, k=2. Aplicabilidad al equipo GPT real pendiente.',True),
        (28,'u(O3) fotómetro','=(B23*B22^3+B24*B22^2+B25*B22+B26)/B27','ppb','Ruta alternativa con O3 asignado: Uexp/k. No sumar de nuevo al u(ΔNO).',False),
        (29,'u reacción / pérdidas',0,'ppb','Entrada opcional faltante: pérdidas/incompletitud GPT. No confundir con eficiencia del convertidor.',True),
        (30,'Ruta de referencia (1/2)',1,'—','1=ΔNO; 2=O3 consumido (requiere NO en exceso y reacción completa). Rutas alternativas, no RSS de ambas.',True),
        (31,'X_NO2 físico','=IF(B30=1,B18,B22)+B20','ppb','Referencia NO2 = NO consumido (u O3 no se suma) o O3 asignado, más fondo.',False),
        (32,'u(X_NO2) físico','=SQRT(IF(B30=1,B19^2,B28^2)+B21^2+B29^2)','ppb','RESULTADO de la referencia física. Sin η del analizador.',False),
        (33,'NO2 − O3 (comprobación)','=B18-B22','ppb','Ideal cero con reacción completa y NO en exceso. Si discrepa, revisar asignación y pérdidas; no forzar igualdad.',False),
        (34,'η cliente (pendiente)','=INDEX($Q$70:$Q$72,B5)','fracción','Pendiente CONV vs OUT, cinco promedios; se reproduce cero NO2_ind como cliente. No es validación EN de eficiencia.',False),
        (35,'Modo η (0/1)',0,'—','0=pendiente cliente; 1=η manual. Usar certificado/ensayo adecuado si está disponible.',True),
        (36,'η manual',0.99,'fracción','Ejemplo editable, no certificado. Eficiencia del convertidor NO2→NO.',True),
        (37,'u(η) estándar',0.005,'fracción','Supuesto docente (0.5 puntos porcentuales). Falta incertidumbre de η del cliente; reemplazar.',True),
        (38,'η usada','=IF(B35=0,B34,B36)','fracción','η no pertenece a la generación química; se usa en corrección del canal.',False),
        (39,'X_NO2 equivalente / η','=B31/B38','ppb','Corrección equivalente del canal para señal sin corregir. NO es concentración físicamente generada; no aplicar si canal ya corregido.',False),
        (40,'u equivalente corregido','=SQRT((B32/B38)^2+(B31*B37/B38^2)^2-2*B31*B32*B37*B73/B38^3)','ppb','Para X/η: u²=uX²/η²+X²uη²/η⁴−2X cov(X,η)/η³. B73=rho. Si η sale de los mismos datos, no se conoce independencia.',False),
        (41,'u canal por η','=ABS(B31/B38^2)*B37','ppb','Contribución separada de eficiencia; Resumen muestra diagnóstico, no la suma de nuevo a u físico.',False),
        (42,'Comprobación física','=IF(OR(Datos!C10="NO",Datos!C10="NOx"),"Seleccione curva NO2/CONV para evaluar GPT",IF(AND(B12>=0,B12<B8,B38>0,B38<=1),"Revisar además margen GPT y trazabilidad","ENTRADAS NO FISICAS"))','—','El ensayo EN requiere condiciones/diseño adicionales; el archivo casi agota el NO en todos los puntos.',False),
        (43,'Modo proporción NO (0/1)',1,'—','1=fracción remanente de datos del cliente, escalada a t; 0=escenario NO0=2t. NOorg no es por sí mismo concentración trazable.',True),
        (44,'Nivel GPT del cliente',100,'ppb','Nivel para proporción NO y repetibilidad, campaña elegida en Datos. Solo 100/200/300/400; no interpolación inventada.',True),
        (45,'Media NOorg cliente','=INDEX(C48:C62,(B5-1)*5+B44/100+1)','ppb','Dato observado de la tabla inferior; es indicación del canal NO. Requiere corrección de ganancia/offset para asignar referencia.',False),
        (46,'Media NOrem cliente','=INDEX(D48:D62,(B5-1)*5+B44/100+1)','ppb','Dato observado; casi agotado en el cliente. Su proporción sirve solo para escenario condicionado a t, no demuestra reacción GPT válida.',False),
    ]
    for r,n,v,unit,note,edit in rows:
        fila(ws,r,n,v,unit,note,editable=edit,fuente=note,resultado=r in (32,40))
    for ref,opts in [('B10',(0,1)),('B15',(0,1)),('B30',(1,2)),('B35',(0,1)),('B43',(0,1)),('B44',(100,200,300,400))]:lista(ws,ref,opts)
    fila(ws,73,'rho(X_NO2,η)',0,'—','Supuesto editable 0: falta covarianza. Si η comparte datos, realizar análisis conjunto; no confundir ausencia de dato con independencia demostrada.',editable=True)
    dv=DataValidation(type='decimal',operator='between',formula1=-1,formula2=1)
    dv.showErrorMessage=True;dv.errorStyle='stop';ws.add_data_validation(dv);dv.add('B73')
    # Datos originales de GPT y reconstrucción de las dos columnas calculadas del cliente.
    cabecera(ws,89,['Campaña','Nivel','Réplica','NO_ORG','NOx_ORG','NO_REM','NOx_REM','NO2_ind','Cero NO2_ind','OUT cliente','CONV cliente','ΔNO','Fuente cliente (D:H)'])
    for i,o in enumerate(cfg['gpt']):
        r=90+i
        for col,val in zip('ABC',(o['camp'],o['nivel'],o['rep'])):celda(ws,f'{col}{r}',val,AZUL,fuente='Índice del diseño '+fuente(cfg['archivo'],LIN,o['refs'][0]))
        for col,val,ref in zip('DEFGH',o['valores'],o['refs']):
            celda(ws,f'{col}{r}',val,AZUL,fuente=fuente(cfg['archivo'],LIN,ref))
        # Se enlazan ORG a las respuestas crudas de NO/NOx para no duplicar entradas.
        for col,idlocal in [('D',0),('E',1)]:
            idcur=(o['camp']-1)*4+idlocal
            dr=RAW+idcur*50+(o['nivel']//100)*10+o['rep']-1
            celda(ws,f'{col}{r}',f'=Datos!F{dr}',fuente=fuente(cfg['archivo'],LIN,o['refs'][0 if col=='D' else 1]))
        rz=90+(o['camp']-1)*50+o['rep']-1
        for col,f in [('I',f'=H{rz}'),('J',f'=D{r}-F{r}+I{r}'),
                      ('K',f'=J{r}-(E{r}-G{r})'),('L',f'=D{r}-F{r}')]:celda(ws,f'{col}{r}',f)
        celda(ws,f'M{r}',fuente(cfg['archivo'],LIN,', '.join(o['refs'])))
    cabecera(ws,47,['Campaña','Nivel','NO0 media','NOrem media','NO2_ind media','OUT media','CONV media','ΔNO media','NOx0 media','NOxrem media','η_i diagnóstico'])
    for camp in range(1,4):
        for j in range(5):
            r=48+(camp-1)*5+j;r0=90+(camp-1)*50+j*10;r1=r0+9
            celda(ws,f'A{r}',camp,AZUL);celda(ws,f'B{r}',j*100,AZUL)
            for dest,src in [('C','D'),('D','F'),('E','H'),('F','J'),('G','K'),('H','L'),('I','E'),('J','G')]:
                celda(ws,f'{dest}{r}',f'=AVERAGE({src}{r0}:{src}{r1})')
            celda(ws,f'K{r}',f'=IF(H{r}>0,1-(I{r}-J{r})/H{r},0)')
    cabecera(ws,69,['Campaña','η cliente','η cero coherente','Qué significa'],16)
    for camp in range(1,4):
        r=69+camp;r0=48+(camp-1)*5;r1=r0+4
        celda(ws,f'P{r}',camp)
        # OLS con promedios: versión exacta cliente (cero E) y versión coherente (cero G).
        for j in range(5):
            rr=76+(camp-1)*6+j;mr=r0+j
            celda(ws,f'P{rr}',f'=F{mr}')
            celda(ws,f'Q{rr}',f'={"E" if j==0 else "G"}{mr}')
            celda(ws,f'R{rr}',f'=G{mr}')
        start=76+(camp-1)*6
        celda(ws,f'Q{r}',f'=SLOPE(Q{start}:Q{start+4},P{start}:P{start+4})')
        celda(ws,f'R{r}',f'=SLOPE(R{start}:R{start+4},P{start}:P{start+4})')
        celda(ws,f'S{r}','Cliente usa NO2_ind en cero y CONV en otros niveles. Segunda pendiente usa CONV también en cero.')
    for r,note in [(65,'Modelo del cliente: OUT = NO_ORG − NO_REM + NO2_ind(cero); CONV = OUT − (NOx_ORG − NOx_REM).'),
                   (66,'Físico: NO2 generado = ΔNO, fondo separado. OUT no es cilindro de NO2; CONV no es señal independiente: ambos comparten mediciones.'),
                   (67,'En el cliente NO_REM ≈0–2 ppb: titulación casi total. No demuestra condiciones GPT válidas ni independencia para OLS.'),
                   (68,'No hay O3 asignado ni incertidumbre de η/NOrem documentados. El certificado O3 se usa como escenario, no prueba de equipo del cliente.')]:
        celda(ws,f'A{r}',note);ws.merge_cells(f'A{r}:M{r}');ws.row_dimensions[r].height=32
    anchos(ws,{'A':34,'B':23,'C':14,'D':99,'E':18,'F':18,'G':18,'H':18,'I':18,'J':18,'K':18,'L':18,'M':60,
               'O':3,'P':16,'Q':20,'R':22,'S':64})
    ws.freeze_panes='D90';ws.print_area='A1:D42'


def resumen(wb,cfg):
    ws=wb.create_sheet('Resumen');u=cfg['unidad'];no2=cfg['gas']=='NO2'
    titulo(ws,'Resumen · contribuciones separadas en t',
           'GUM y EN son alternativas; no se suman. Las combinaciones son docentes, no presupuesto completo.')
    cabecera(ws,4,['Contribución',f'u ({u})','u / t (%)','Qué significa'])
    ref='=IF(OR(Datos!C10="NO2",Datos!C10="CONV"),GPT!B32,\'Patrón\'!B37)' if no2 else '=\'Patrón\'!B37'
    for r,n,v,note in [
        (5,'Curva · GUM H.3','=M1_GUM!D23','Dispersión de todas las observaciones; referencia separada.'),
        (6,'Curva · falta de ajuste EN','=M2_EN!B25','Diseño de cinco niveles insuficiente: ilustrativo.'),
        (7,'Referencia física',ref,'NO2/CONV: GPT físico. NO/NOx: NO diluido. SO2/CO: cilindro diluido. Supuestos pendientes.'),
    ]:
        fila(ws,r,n,v,u,note,resultado=True)
        celda(ws,f'E{r}',f'=IF(Datos!C6=0,0,B{r}/ABS(Datos!C6))',fmt='0.000%')
    # Columna E separa la fracción para no sobrescribir «Qué significa» de la plantilla común.
    celda(ws,'C4','Unidad');celda(ws,'E4','u / t (%)',CABECERA);ws['E4'].fill=FONDO_CAB
    cabecera(ws,11,['Combinación ilustrativa',f'u_c ({u})',f'U ({u})','Qué significa','U/t (%)'])
    for r,n,f in [(12,'Referencia + curva por GUM','=SQRT(B7^2+B5^2)'),(13,'Referencia + curva por EN','=SQRT(B7^2+B6^2)')]:
        celda(ws,f'A{r}',n);celda(ws,f'B{r}',f);celda(ws,f'C{r}',f'=Datos!C8*B{r}')
        celda(ws,f'D{r}','Independencia supuesta; NO2 comparte X/y: combinación NO validada sin modelo de covarianza.')
        celda(ws,f'E{r}',f'=IF(Datos!C6=0,0,C{r}/ABS(Datos!C6))',fmt='0.000%')
        ws.row_dimensions[r].height=43
    notas=[
        'No sumar M1+M2. NO dividir u del cilindro entre √n: es una escala común a los niveles.',
        'k de cobertura combinado no se confunde con los k de cada certificado. Cada U se convierte a estándar una sola vez.',
        'l_h es supuesto editable. Cinco niveles NO satisfacen diseño EN; R² alto no subsana esta carencia.',
        'Sesgo MFC y pureza aire cero no evaluados por defecto. Confirmar aplicación de certificados, base de U y k del cilindro.',
        'OLS no trata error en X, heterocedasticidad ni covarianza entre referencia y respuesta. NO2/CONV necesitan tratamiento adicional.',
        'No se han sumado resolución, deriva, repetibilidad futura, T/P ni interferentes. Las combinaciones no son un certificado.',
    ]
    if no2:
        fila(ws,15,'u referencia GPT físico','=GPT!B32',u,'Sin eficiencia del analizador; para NO2/CONV se usa en B7.')
        fila(ws,16,'u equivalente con η','=GPT!B40',u,'Diagnóstico separado de canal corregido; no volver a agregar η a este resultado.')
    for r,note in enumerate(notas,19):
        celda(ws,f'A{r}',note);ws.merge_cells(f'A{r}:E{r}');ws.row_dimensions[r].height=34
    anchos(ws,{'A':40,'B':23,'C':17,'D':92,'E':20});ws.print_area='A1:E24'


def construir(gas, destino=HERE):
    cfg=leer_cliente(gas)
    wb=Workbook()
    instrucciones(wb,cfg);datos(wb,cfg);recta(wb,cfg);m1(wb,cfg);m2(wb,cfg)
    patron(wb,cfg)
    if gas=='NO2':gpt(wb,cfg)
    resumen(wb,cfg)
    wb.calculation.fullCalcOnLoad=True
    path=destino/f'ejercicio_curva_calibracion_{gas}.xlsx'
    wb.save(path)
    print(f'Escrito: {path} ({len(cfg["curvas"])} selecciones)')
    return path


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--gas',choices=CONFIG,action='append')
    parser.add_argument('--destino',type=Path,default=HERE)
    args=parser.parse_args()
    for gas in args.gas or CONFIG:construir(gas,args.destino)


if __name__=='__main__':
    main()
