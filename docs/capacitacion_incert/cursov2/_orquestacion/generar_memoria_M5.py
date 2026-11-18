#!/usr/bin/env python3
"""Genera la memoria de cálculo M5 como paquete SpreadsheetML mínimo."""
import csv
import math
import os
import statistics
import xml.etree.ElementTree as ET
import zipfile
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(ROOT, "datasets", "dataset_verificacion_multipunto.csv")
OUT_PATH = os.path.join(ROOT, "memoria_calculo_M5.xlsx")
NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


def die(message):
    raise SystemExit("ERROR: " + message)


def load_data():
    with open(CSV_PATH, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        expected = ["timestamp", "ciclo", "punto", "nivel_nominal", "lectura_ref", "lectura_uut", "T_celda_K", "P_celda_kPa", "flujo_L_min"]
        if reader.fieldnames != expected:
            die("columnas CSV inesperadas")
        rows = list(reader)
    if len(rows) != 24:
        die(f"se esperaban 24 registros; hay {len(rows)}")
    seq = [("cero_pre", 0), ("nivel", 20), ("nivel", 40), ("nivel", 70), ("nivel", 100), ("nivel", 140), ("nivel", 180), ("cero_post", 0)]
    for i, row in enumerate(rows):
        if int(row["ciclo"]) != i // 8 + 1 or (row["punto"], int(row["nivel_nominal"])) != seq[i % 8]:
            die(f"secuencia inesperada en registro {i + 1}")
        for key in expected[3:]:
            try:
                v = float(row[key])
            except ValueError:
                die(f"valor no numérico {key}, registro {i + 1}")
            if not math.isfinite(v):
                die(f"valor no finito {key}, registro {i + 1}")
    return rows


def fit(xs, ys):
    xm, ym = statistics.mean(xs), statistics.mean(ys)
    sxx = sum((x - xm) ** 2 for x in xs)
    slope = sum((x - xm) * (y - ym) for x, y in zip(xs, ys)) / sxx
    intercept = ym - slope * xm
    residuals = [y - (intercept + slope * x) for x, y in zip(xs, ys)]
    return slope, intercept, math.sqrt(sum(e * e for e in residuals) / (len(xs) - 2)), residuals


def col(n):
    out = ""
    while n:
        n, rem = divmod(n - 1, 26)
        out = chr(65 + rem) + out
    return out


class Sheet:
    def __init__(self, name, ref, widths=None, autofilter=False, tall=(), cf=()):
        self.name, self.ref = name, ref
        self.cells, self.widths, self.autofilter = {}, widths or {}, autofilter
        self.tall, self.cf = set(tall), cf
        self.maxrow = int(''.join(c for c in ref.split(":")[1] if c.isdigit()))

    def put(self, addr, value, style=0):
        self.cells[addr] = ("text", str(value), style)

    def num(self, addr, value, style=2):
        if not math.isfinite(float(value)):
            die(f"caché numérica no finita en {self.name}!{addr}")
        self.cells[addr] = ("num", float(value), style)

    def formula(self, addr, formula, cached, style=3, text=False):
        self.cells[addr] = ("formula_text" if text else "formula_num", (formula, cached), style)

    def xml(self):
        rows = {}
        for addr, item in self.cells.items():
            letters = ''.join(c for c in addr if c.isalpha())
            digits = ''.join(c for c in addr if c.isdigit())
            rows.setdefault(int(digits), []).append((letters, addr, item))
        # Sort using conventional column indices.
        def ci(s):
            n = 0
            for c in s: n = n * 26 + ord(c) - 64
            return n
        out = [f'<worksheet xmlns="{NS}"><sheetViews><sheetView showGridLines="0" workbookViewId="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><cols>']
        for c, width in sorted(self.widths.items(), key=lambda x: ci(x[0])):
            out.append(f'<col min="{ci(c)}" max="{ci(c)}" width="{width}" customWidth="1"/>')
        out.append('</cols><sheetData>')
        for r in range(1, self.maxrow + 1):
            ht = 34 if r == 1 else 76 if self.name == "README" else 64 if r in self.tall else 24
            out.append(f'<row r="{r}" ht="{ht}" customHeight="1">')
            for _, addr, (kind, val, style) in sorted(rows.get(r, []), key=lambda x: ci(x[0])):
                if kind == "text":
                    out.append(f'<c r="{addr}" s="{style}" t="inlineStr"><is><t xml:space="preserve">{escape(val)}</t></is></c>')
                elif kind == "num":
                    out.append(f'<c r="{addr}" s="{style}"><v>{val!r}</v></c>')
                else:
                    formula, cached = val
                    typ = ' t="str"' if kind == "formula_text" else ""
                    cv = escape(str(cached)) if kind == "formula_text" else repr(float(cached))
                    out.append(f'<c r="{addr}" s="{style}"{typ}><f>{escape(formula[1:])}</f><v>{cv}</v></c>')
            out.append('</row>')
        out.append('</sheetData>')
        if self.autofilter:
            out.append(f'<autoFilter ref="{self.ref}"/>')
        for n, sqref in enumerate(self.cf):
            out.append(f'<conditionalFormatting sqref="{sqref}">')
            for k, word in enumerate(("REVISAR", "NO CONFORME")):
                out.append(f'<cfRule type="cellIs" dxfId="0" priority="{2 * n + k + 1}" operator="equal"><formula>"{word}"</formula></cfRule>')
            out.append('</conditionalFormatting>')
        out.append('</worksheet>')
        return ''.join(out)


def main():
    raw = load_data()
    points = []
    for r in raw:
        x = (float(r["lectura_ref"]) + 0.4) / 1.003
        y = float(r["lectura_uut"])
        points.append(dict(raw=r, x=x, y=y, d=y-x))
    meanx = statistics.mean(p['x'] for p in points)
    fits = []
    for j in range(3):
        group = points[j*8:(j+1)*8]
        m,b,s,res = fit([p['x'] for p in group],[p['y'] for p in group])
        for p,e in zip(group,res): p['pred_cycle']=b+m*p['x']; p['res_cycle']=e
        fits.append(dict(m=m,b=b,s=s,res=res,group=group))
    gm,gb,gs,gres=fit([p['x'] for p in points],[p['y'] for p in points])
    for p,e in zip(points,gres): p['pred_global']=gb+gm*p['x']; p['res_global']=e
    sm=statistics.stdev([f['m'] for f in fits]); sb=statistics.stdev([f['b'] for f in fits])
    def sformula(sheet, addr, f, v, style=3): sheet.formula(addr,f,v,style)
    def tformula(sheet, addr, f, v, style=11): sheet.formula(addr,f,v,style,True)
    names = ['Parametros','Datos','Ciclos','Estabilidad','Global','Niveles_EN','GUM_H3','Contrastes','Conformidad','Cobertura','Auditoria','README']
    refs = ['A1:D23','A1:Z25','A1:V4','A1:F12','A1:F8','A1:K8','A1:O3','A1:F18','A1:H10','A1:E5','A1:F11','A1:B16']
    widths = [dict(A=32,B=20,C=22,D=78),dict(A=25,B=9,C=16,D=16,E=16,F=16,G=16,H=16,I=16,**{col(i):18 for i in range(10,17)},Q=13,**{col(i):18 for i in range(18,27)}),dict(A=9,B=18,C=18,D=18,E=18,F=24,G=24,**{col(i):18 for i in range(8,19)},S=13,T=13,U=13,V=13),dict(A=36,B=19,C=19,D=19,E=19,F=70),dict(A=36,B=19,C=19,D=19,E=19,F=70),dict(A=12,B=12,**{col(i):20 for i in range(3,10)},J=18,K=60),dict(A=20,**{col(i):19 for i in range(2,15)},O=70),dict(A=36,B=19,C=19,D=19,E=19,F=70),dict(A=42,B=20,C=20,D=20,E=16,F=16,G=22,H=70),dict(A=30,B=30,C=70,D=70,E=28),dict(A=18,B=65,C=65,D=75,E=24,F=60),dict(A=28,B=115)]
    tall={'Auditoria': range(2, 12), 'Cobertura': range(2, 6), 'Conformidad': [8]}
    cf={'Datos': ['Q2:Q25'], 'Ciclos': ['S2:V4'], 'Estabilidad': ['E2:E12'], 'Global': ['E2:E8'], 'Niveles_EN': ['H2:H8'], 'Contrastes': ['E2:E18'], 'Conformidad': ['E2:F10'], 'Auditoria': ['E2:E11']}
    sheets=[Sheet(n,r,w, n in ('Datos','Auditoria'), tall.get(n, ()), cf.get(n, [])) for n,r,w in zip(names,refs,widths)]
    P,D,C,ST,G,EN,GUM,CT,CO,COV,AU,RD=sheets
    headers={
      'Parametros':['Parámetro','Valor de entrada','Unidad','Fuente / alcance'],
      'Datos':['timestamp','ciclo','punto','nivel_nominal','lectura_ref','lectura_uut','T_celda_K','P_celda_kPa','flujo_L_min','X corregido','d UUT-X','d relativo','abs(d)','abs(d) relativo','abs(d) tramo bajo','U certificado','Cumple punto','u certificado','UUT predicho ciclo','residuo ciclo','abs(residuo ciclo)','UUT predicho global','residuo global','abs(residuo global)','theta origen cero','theta origen centrado'],
      'Ciclos':['Ciclo','m','b','s_res','Máx abs(e)','Punto máx e','Punto máx d','Máx abs(d)','Cero previo','Cero posterior','Cambio cero','SSE','s_res explícito','Valor SOL m','Valor SOL b','Valor SOL s','Valor SOL máx e','Valor SOL máx d','Control m','Control b','Control s','Control máximos'],
      'Estabilidad':['Magnitud','Calculado','Valor SOL','Tolerancia absoluta','Control','Fuente / alcance'],
      'Global':['Magnitud','Calculado','Valor SOL','Tolerancia absoluta','Control','Fuente / alcance'],
      'Niveles_EN':['Nominal','n','X media','UUT media','Predicción media','Residuo medio','Valor SOL residuo','Control residuo','abs relativo positivo','Tolerancia','Alcance'],
      'GUM_H3':['Parametrización','t0','n','suma theta','suma theta²','D','s²','u(y1)','u(y2)','r','delta_t','término cruzado','varianza recta media','u recta media','Alcance'],
      'Contrastes':['Magnitud','Calculado','Valor SOL','Tolerancia absoluta','Control','Fuente / alcance'],
      'Conformidad':['Requisito','Observado','Límite inferior','Límite superior','Decisión','Control SOL','Valor SOL','Fuente / alcance'],
      'Cobertura':['Dato','Fuente que cuantifica','Qué cubre','Qué no cubre','Advertencia'],
      'Auditoria':['ID','Riesgo / comprobación','Evidencia / referencia independiente','Tratamiento / alcance','Estado','Fuente'],
      'README':['Tema','Instrucciones y alcance']}
    for sh in sheets:
        for i,h in enumerate(headers[sh.name],1): sh.put(f'{col(i)}1',h,1)
    # Parameters
    params=[('m_cert',1.003,'1','SOL §1; certificado simulado',2),('b_cert',-.4,'nmol/mol','SOL §1',2),('U_constante',.5,'nmol/mol','SOL §1',2),('U_proporcional',.01,'fracción','SOL §1; estilo 6',6),('k_cert',2,'1','SOL §1',9),('Umbral_X',50,'nmol/mol','SOL §1',2),('Límite_absoluto',1.5,'nmol/mol','SOL §1',2),('Límite_relativo',.031,'fracción','SOL §1; estilo 6',6),('m_mínimo',.97,'1','SOL §1',2),('m_máximo',1.03,'1','SOL §1',2),('b_mínimo',-3,'nmol/mol','SOL §1',2),('b_máximo',3,'nmol/mol','SOL §1',2),('Límite_s_m',.0075,'1','SOL §1; estricto menor',2),('Límite_s_b',1,'nmol/mol','SOL §1; estricto menor',2),('t_evaluación',120,'nmol/mol','SOL §7',2),('Curvatura_inyectada',-.0000185,'(nmol/mol)^-1','SOL paso 6; metadata',2),('m_base',.995,'1','metadata',2),('offset_base',.30,'nmol/mol','metadata',2),('deriva_cero',.15,'nmol/mol por ciclo','metadata',2),('deriva_pendiente',.0008,'por ciclo','metadata',2),('ruido_RMS',.25,'nmol/mol','metadata',2),('ruido_proporcional',.0015,'fracción','metadata; estilo 6',6)]
    for r,(a,b,c,d,sty) in enumerate(params,2): P.put(f'A{r}',a,5);P.num(f'B{r}',b,sty);P.put(f'C{r}',c,5);P.put(f'D{r}',d,5)
    # Data and cached calculations
    q_status=[]
    for i,p in enumerate(points,2):
        r=p['raw']; row=i
        for c,key in zip('ABCDEFGHI',['timestamp','ciclo','punto','nivel_nominal','lectura_ref','lectura_uut','T_celda_K','P_celda_kPa','flujo_L_min']):
            if key in ('timestamp','punto'): D.put(f'{c}{row}',r[key],5)
            else: D.num(f'{c}{row}',float(r[key]),9 if key in ('ciclo','nivel_nominal') else 2)
        valsrow={'J':p['x'],'K':p['d'],'L':p['d']/p['x'] if p['x']>50 else None,'M':abs(p['d']),'N':abs(p['d']/p['x']) if p['x']>50 else None,'O':abs(p['d']) if p['x']<=50 else None,'P':.5+.01*p['x'],'R':(.5+.01*p['x'])/2,'S':p['pred_cycle'],'T':p['res_cycle'],'U':abs(p['res_cycle']),'V':p['pred_global'],'W':p['res_global'],'X':abs(p['res_global']),'Y':p['x'],'Z':p['x']-meanx}
        for c,v in valsrow.items():
            f={'J':f'=(E{row}-Parametros!$B$3)/Parametros!$B$2','K':f'=F{row}-J{row}','L':f'=IF(J{row}>Parametros!$B$7,K{row}/J{row},"")','M':f'=ABS(K{row})','N':f'=IF(J{row}>Parametros!$B$7,ABS(L{row}),"")','O':f'=IF(J{row}<=Parametros!$B$7,M{row},"")','P':f'=Parametros!$B$4+Parametros!$B$5*J{row}','R':f'=P{row}/Parametros!$B$6','S':f'=Ciclos!$C${2+(row-2)//8}+Ciclos!$B${2+(row-2)//8}*J{row}','T':f'=F{row}-S{row}','U':f'=ABS(T{row})','V':f'=Global!$B$3+Global!$B$2*J{row}','W':f'=F{row}-V{row}','X':f'=ABS(W{row})','Y':f'=J{row}-GUM_H3!$B$2','Z':f'=J{row}-GUM_H3!$B$3'}[c]
            if v is not None: D.formula(f'{c}{row}',f,v,7 if c in ('L','N') else 3)
            else: D.formula(f'{c}{row}',f,'',7 if c in ('L','N') else 3,True)
        ok=abs(p['d'])<=1.5 if p['x']<=50 else abs(p['d']/p['x'])<=.031
        q_status.append('OK' if ok else 'REVISAR')
        D.formula(f'Q{row}',f'=IF(J{row}<=Parametros!$B$7,IF(M{row}<=Parametros!$B$8,"OK","REVISAR"),IF(N{row}<=Parametros!$B$9,"OK","REVISAR"))','OK' if ok else 'REVISAR',4,True)
    # Cycles
    sol=[[.991209,.593923,.368146,.627464,1.361675],[.995917,.206211,.360195,.688215,.609402],[.992973,.856651,.522569,.931952,1.129671]]
    for j,f in enumerate(fits):
        r=j+2; lo=2+j*8; hi=lo+7; g=f['group']; ix=max(range(8),key=lambda k:abs(g[k]['res_cycle'])); idd=max(range(8),key=lambda k:abs(g[k]['d']))
        formulas={'B':f'=SLOPE(Datos!F{lo}:F{hi},Datos!J{lo}:J{hi})','C':f'=INTERCEPT(Datos!F{lo}:F{hi},Datos!J{lo}:J{hi})','D':f'=STEYX(Datos!F{lo}:F{hi},Datos!J{lo}:J{hi})','E':f'=MAX(Datos!U{lo}:U{hi})','F':f'=INDEX(Datos!C{lo}:C{hi},MATCH(E{r},Datos!U{lo}:U{hi},0))&" "&INDEX(Datos!D{lo}:D{hi},MATCH(E{r},Datos!U{lo}:U{hi},0))','G':f'=INDEX(Datos!C{lo}:C{hi},MATCH(H{r},Datos!M{lo}:M{hi},0))&" "&INDEX(Datos!D{lo}:D{hi},MATCH(H{r},Datos!M{lo}:M{hi},0))','H':f'=MAX(Datos!M{lo}:M{hi})','I':f'=Datos!F{lo}','J':f'=Datos!F{hi}','K':f'=J{r}-I{r}','L':f'=SUMSQ(Datos!T{lo}:T{hi})','M':f'=SQRT(L{r}/(COUNT(Datos!F{lo}:F{hi})-2))'}
        expectedvals={'B':f['m'],'C':f['b'],'D':f['s'],'E':max(abs(x) for x in f['res']),'F':f'{g[ix]["raw"]["punto"]} {g[ix]["raw"]["nivel_nominal"]}','G':f'{g[idd]["raw"]["punto"]} {g[idd]["raw"]["nivel_nominal"]}','H':max(abs(x['d']) for x in g),'I':g[0]['y'],'J':g[-1]['y'],'K':g[-1]['y']-g[0]['y'],'L':sum(x*x for x in f['res']),'M':f['s']}
        C.num(f'A{r}',j+1,9)
        for c,v in expectedvals.items(): (tformula if c in ('F','G') else sformula)(C,f'{c}{r}',formulas[c],v,11 if c in ('F','G') else 3)
        for c,v in zip(['N','O','P','Q','R'],sol[j]): C.num(f'{c}{r}',v,5)
        for c,formula,v in [('S',f'=IF(ABS(B{r}-N{r})<=0.0000005,"OK","REVISAR")','OK' if abs(f['m']-sol[j][0])<=.0000005 else 'REVISAR'),('T',f'=IF(ABS(C{r}-O{r})<=0.0000005,"OK","REVISAR")','OK' if abs(f['b']-sol[j][1])<=.0000005 else 'REVISAR'),('U',f'=IF(AND(ABS(D{r}-P{r})<=0.0000015,ABS(M{r}-D{r})<=0.0000000001),"OK","REVISAR")','OK' if abs(f['s']-sol[j][2])<=.0000015 else 'REVISAR'),('V',f'=IF(AND(ABS(E{r}-Q{r})<=0.0000005,ABS(H{r}-R{r})<=0.0000005),"OK","REVISAR")','OK' if abs(expectedvals['E']-sol[j][3])<=.0000005 and abs(expectedvals['H']-sol[j][4])<=.0000005 else 'REVISAR')]: C.formula(f'{c}{r}',formula,v,4,True)
    stability=[('Media m','=AVERAGE(Ciclos!B2:B4)',statistics.mean(x['m'] for x in fits),.993366226,1e-9),('s_m muestral','=STDEV(Ciclos!B2:B4)',sm,.002378,5e-7),('Media b','=AVERAGE(Ciclos!C2:C4)',statistics.mean(x['b'] for x in fits),.552261190,1e-9),('s_b muestral','=STDEV(Ciclos!C2:C4)',sb,.327215,5e-7),('m2-m1','=Ciclos!B3-Ciclos!B2',fits[1]['m']-fits[0]['m'],.004708,5e-7),('m3-m2','=Ciclos!B4-Ciclos!B3',fits[2]['m']-fits[1]['m'],-.002943,5e-7),('b2-b1','=Ciclos!C3-Ciclos!C2',fits[1]['b']-fits[0]['b'],-.387712,5e-7),('b3-b2','=Ciclos!C4-Ciclos!C3',fits[2]['b']-fits[1]['b'],.650440,5e-7),('Cero post-pre ciclo 1','=Ciclos!K2',fits[0]['group'][-1]['y']-fits[0]['group'][0]['y'],-.03,1e-9),('Cero post-pre ciclo 2','=Ciclos!K3',fits[1]['group'][-1]['y']-fits[1]['group'][0]['y'],.17,1e-9),('Cero post-pre ciclo 3','=Ciclos!K4',fits[2]['group'][-1]['y']-fits[2]['group'][0]['y'],-.63,1e-9)]
    globalrows=[('m global','=SLOPE(Datos!F2:F25,Datos!J2:J25)',gm,.993370,5e-7),('b global','=INTERCEPT(Datos!F2:F25,Datos!J2:J25)',gb,.552141,5e-7),('s global','=STEYX(Datos!F2:F25,Datos!J2:J25)',gs,.453232,5e-7),('Máx abs e global','=MAX(Datos!X2:X25)',max(abs(e) for e in gres),.737749,5e-7),('n individual','=COUNT(Datos!J2:J25)',24,24,0,10),('X media','=AVERAGE(Datos!J2:J25)',statistics.mean(p['x'] for p in points),68.717597,5e-7,12),('s² global','=SUMSQ(Datos!W2:W25)/(B6-2)',sum(e*e for e in gres)/22,.205419,5e-7,12)]
    nominal=[0,20,40,70,100,140,180]; refs=[-.0880,-.0430,.0437,.1651,.0602,.2241,-.2742]
    grouped=[]
    for nom in nominal:
        grp=[p for p in points if int(p['raw']['nivel_nominal'])==nom]
        xm=statistics.mean(p['x'] for p in grp); ym=statistics.mean(p['y'] for p in grp); pred=gb+gm*xm; resid=ym-pred
        grouped.append((nom,len(grp),xm,ym,pred,resid,refs[len(grouped)]))
    rmax=max(abs(g[5]/g[2]) for g in grouped if g[0]>0)
    contrasts=[('X ciclo1 nominal20','=Datos!J3',points[1]['x'],20.069791,5e-7,3),('d ciclo1 nominal20','=Datos!K3',points[1]['d'],.370209,5e-7,3),('U ciclo1 nominal20','=Datos!P3',.5+.01*points[1]['x'],.700698,5e-7,3),('X ciclo1 nominal180','=Datos!J8',points[6]['x'],179.441675,5e-7,3),('d ciclo1 nominal180','=Datos!K8',points[6]['d'],-1.361675,5e-7,3),('abs relativo ciclo1 nominal180','=Datos!N8',abs(points[6]['d']/points[6]['x']),.00758840,5e-9,7,8),('Predicción ciclo1 nominal140','=Datos!S7',points[5]['pred_cycle'],138.572535881,2e-9,3),('Residuo ciclo1 nominal140','=Datos!T7',points[5]['res_cycle'],.627464119,2e-9,3),('Predicción ciclo2 nominal70','=Datos!S13',points[11]['pred_cycle'],69.721785,5e-7,3),('Residuo ciclo3 cero_post','=Datos!T25',points[23]['res_cycle'],-.931952125,2e-9,3),('Curvatura teórica a180','=Parametros!B17*180^2',-.0000185*180**2,-.5994,1e-9,3),('u GUM origen cero','=GUM_H3!N2',.119879,.119879,5e-7,3),('u GUM centrado','=GUM_H3!N3',.119879,.119879,5e-7,3),('r máximo EN fracción','=MAX(Niveles_EN!I2:I8)',rmax,.00235886767,1e-11,7,8),('u EN a120','=B15*Parametros!B16/SQRT(3)',rmax*120/math.sqrt(3),.163427,5e-7,3),('X medio nominal70','=Niveles_EN!C5',grouped[3][2],69.980060,5e-7,3),('Residuo medio nominal70','=Niveles_EN!F5',grouped[3][5],.165074,5e-7,3)]
    def fill_repro(sh, items, sources):
        for r,item in enumerate(items,2):
            label,formula,calc,ref,tol,*sty=item; style=sty[0] if sty else 3; refsty=sty[1] if len(sty)>1 else 5
            sh.put(f'A{r}',label,5);sh.formula(f'B{r}',formula,calc,style);sh.num(f'C{r}',ref,refsty);sh.num(f'D{r}',tol,2);sh.formula(f'E{r}',f'=IF(ABS(B{r}-C{r})<=D{r},"OK","REVISAR")','OK' if abs(calc-ref)<=tol else 'REVISAR',4,True);sh.put(f'F{r}',sources[r-2],5)
    fill_repro(ST,stability,['SOL §2 paso 5']*len(stability))
    fill_repro(G,globalrows,['SOL §2 paso 4 y §7; diagnóstico opcional']*len(globalrows))
    fill_repro(CT,contrasts,['SOL §2 paso 1']*6+['SOL §2 paso 3']*4+['SOL §2 paso 6; 180 es coordenada fija de evaluación']+['SOL §7']*6)
    # grouped EN statistics from global regression
    for i,g in enumerate(grouped,2):
        n,count,xm,ym,pred,resid,ref=g
        EN.num(f'A{i}',n,9); EN.formula(f'B{i}',f'=COUNTIF(Datos!$D$2:$D$25,A{i})',count,10); EN.formula(f'C{i}',f'=SUMIF(Datos!$D$2:$D$25,A{i},Datos!$J$2:$J$25)/B{i}',xm,3);EN.formula(f'D{i}',f'=SUMIF(Datos!$D$2:$D$25,A{i},Datos!$F$2:$F$25)/B{i}',ym,3);EN.formula(f'E{i}',f'=Global!$B$3+Global!$B$2*C{i}',pred,3);EN.formula(f'F{i}',f'=D{i}-E{i}',resid,3);EN.num(f'G{i}',ref,5);EN.formula(f'H{i}',f'=IF(ABS(F{i}-G{i})<=J{i},"OK","REVISAR")','OK' if abs(resid-ref)<=.00005 else 'REVISAR',4,True);EN.formula(f'I{i}',f'=IF(A{i}>0,ABS(F{i}/C{i}),"")',abs(resid/xm) if n else '',7 if n else 7,n==0);EN.num(f'J{i}',.00005,2);EN.put(f'K{i}','SOL §7; adaptación demostrativa, no test EN conforme',5)
    # GUM calculations
    sx=points; n=24; s2=sum(e*e for e in gres)/22; gum_u={}
    for rr,origin,theta in [(2,0,[p['x'] for p in sx]),(3,meanx,[p['x']-meanx for p in sx])]:
        smth=sum(theta); ss=sum(t*t for t in theta); dd=n*ss-smth**2; u1=math.sqrt(s2*ss/dd);u2=math.sqrt(n*s2/dd);corr=-smth/math.sqrt(n*ss);dt=120-origin;cross=2*dt*corr*u1*u2;var=u1*u1+dt*dt*u2*u2+cross;gum_u[rr]=math.sqrt(var)
        GUM.put(f'A{rr}','Origen cero' if rr==2 else 'Origen centrado',5)
        if rr==2:GUM.num('B2',0,2)
        else:GUM.formula('B3','=Global!B7',meanx,3)
        for c,formula,v in [('C',f'=Global!B6',n),('D',f'=SUM(Datos!{ "Y" if rr==2 else "Z" }2:{ "Y" if rr==2 else "Z" }25)',smth),('E',f'=SUMSQ(Datos!{"Y" if rr==2 else "Z"}2:{"Y" if rr==2 else "Z"}25)',ss),('F',f'=C{rr}*E{rr}-D{rr}^2',dd),('G',f'=Global!B8',s2),('H',f'=SQRT(G{rr}*E{rr}/F{rr})',u1),('I',f'=SQRT(C{rr}*G{rr}/F{rr})',u2),('J',f'=-D{rr}/SQRT(C{rr}*E{rr})',corr),('K',f'=Parametros!$B$16-B{rr}',dt),('L',f'=2*K{rr}*J{rr}*H{rr}*I{rr}',cross),('M',f'=H{rr}^2+K{rr}^2*I{rr}^2+L{rr}',var),('N',f'=SQRT(M{rr})',math.sqrt(var))]:GUM.formula(f'{c}{rr}',formula,v,10 if c=='C' else 12)
        GUM.put(f'O{rr}','SOL §7; OLS con X fijo, residuos independientes e igual varianza; excluye patrón y lectura individual',5)
    # Contrast rows whose caches depend on GUM and grouped EN results.
    for idx,val in [(13,gum_u[2]),(14,gum_u[3]),(15,rmax),(16,rmax*120/math.sqrt(3)),(17,grouped[3][2]),(18,grouped[3][5])]:
        item=contrasts[idx-2]; CT.cells[f'B{idx}']=('formula_num',(item[1],val),item[5] if len(item)>5 else 3)
        CT.cells[f'E{idx}']=('formula_text',(f'=IF(ABS(B{idx}-C{idx})<=D{idx},"OK","REVISAR")','OK' if abs(val-item[3])<=item[4] else 'REVISAR'),4)
    # Conformity
    req=[('Puntos X<=50','=MAX(Datos!O2:O25)',max(abs(p['d']) for p in points if p['x']<=50),None,1.5,'OK','SOL §1 y §2 paso8; límites activos en Parametros'),('Puntos X>50','=MAX(Datos!N2:N25)',max(abs(p['d']/p['x']) for p in points if p['x']>50),None,.031,'OK','SOL §1 y §2 paso8; límites activos en Parametros'),('Pendientes por ciclo','=MIN(Ciclos!B2:B4)',min(f['m'] for f in fits),.97,1.03,'OK','B muestra mínimo; decisión comprueba mínimo y máximo'),('Interceptos por ciclo','=MIN(Ciclos!C2:C4)',min(f['b'] for f in fits),-3,3,'OK','B muestra mínimo; decisión comprueba mínimo y máximo'),('s pendientes, estricto','=Estabilidad!B3',sm,None,.0075,'OK','SOL §1; límite estricto'),('s interceptos, estricto','=Estabilidad!B5',sb,None,1,'OK','SOL §1; límite estricto')]
    estados=[]
    for r,(label,form,v,lo,hi,ref,source) in enumerate(req,2):
        CO.put(f'A{r}',label,5); CO.formula(f'B{r}',form,v,7 if r==3 else 3);
        if lo is not None: CO.num(f'C{r}',lo,2)
        if hi is not None: CO.num(f'D{r}',hi,6 if r==3 else 2)
        decision={2:v<=hi,3:v<=hi,4:all(.97<=f['m']<=1.03 for f in fits),5:all(-3<=f['b']<=3 for f in fits),6:v<hi,7:v<hi}[r]
        estados.append('OK' if decision else 'REVISAR')
        CO.formula(f'E{r}', '=IF(B2<=Parametros!B8,"OK","REVISAR")' if r==2 else '=IF(B3<=Parametros!B9,"OK","REVISAR")' if r==3 else '=IF(AND(MIN(Ciclos!B2:B4)>=Parametros!B10,MAX(Ciclos!B2:B4)<=Parametros!B11),"OK","REVISAR")' if r==4 else '=IF(AND(MIN(Ciclos!C2:C4)>=Parametros!B12,MAX(Ciclos!C2:C4)<=Parametros!B13),"OK","REVISAR")' if r==5 else '=IF(B6<Parametros!B14,"OK","REVISAR")' if r==6 else '=IF(B7<Parametros!B15,"OK","REVISAR")','OK' if decision else 'REVISAR',4,True)
        CO.formula(f'F{r}',f'=IF(E{r}=G{r},"OK","REVISAR")','OK' if decision else 'REVISAR',4,True);CO.put(f'G{r}',ref,5);CO.put(f'H{r}',source,5)
    conf='CONFORME' if estados.count('OK')==6 and q_status.count('OK')==24 else 'NO CONFORME'
    CO.formula('E8','=IF(AND(COUNTIF(E2:E7,"OK")=6,COUNTIF(Datos!Q2:Q25,"OK")=24),"CONFORME","NO CONFORME")',conf,4,True);CO.put('G8','CONFORME',5);CO.formula('F8','=IF(E8=G8,"OK","REVISAR")','OK' if conf=='CONFORME' else 'REVISAR',4,True);CO.put('A8','Decisión binaria',5);CO.put('H8','SOL §4: conservar estado encontrado. Revisar extremo alto, estabilización, aire cero, fugas, tubería, flujo, presión, temperatura y aplicación del certificado antes de ajustar. No prueba ausencia de deriva histórica.',5)
    for r, label, formula, value, tol, style in [(9,'Máximo bajo: reproducción SOL','=B2',max(abs(p['d']) for p in points if p['x']<=50),.0000005,3),(10,'Máximo alto: reproducción SOL','=B3',max(abs(p['d']/p['x']) for p in points if p['x']>50),.000000005,7)]:
        CO.put(f'A{r}',label,5);CO.formula(f'B{r}',formula,value,style);CO.num(f'D{r}',tol,2);ref=1.129671 if r==9 else .00873963;CO.num(f'G{r}',ref,8 if r==10 else 5);CO.formula(f'F{r}',f'=IF(ABS(B{r}-G{r})<=D{r},"OK","REVISAR")','OK' if abs(value-ref)<=tol else 'REVISAR',4,True);CO.put(f'H{r}','SOL §2 paso8; D es tolerancia, no límite',5)
    # Coverage
    coverage=[('Residuos dentro de ciclo','Regresión OLS por ciclo','Dispersión y falta de ajuste local bajo puntos/condiciones ensayados','Incertidumbre del patrón, estabilidad de meses, montaje futuro','SOL §2 paso7; no sumar solapamientos'),('Variación entre ciclos','Tres ciclos independientes','Estabilidad corta durante verificación','Deriva histórica entre meses, otros operadores/equipos','SOL §2 paso7; no sumar solapamientos'),('Certificado','Calibración superior simulada','Valor corregido X y U(X) declarada','Pérdidas o montaje local salvo declaración explícita','SOL §2 paso7; patrón no incluido automáticamente en OLS'),('Ceros pre/post','Verificación actual','Cambio aditivo corto y estabilidad dentro del ciclo','Pendiente, interferencias y deriva histórica completa','SOL §2 paso7; sin límite de rechazo adicional')]
    for r,row in enumerate(coverage,2):
        for c,v in zip('ABCDE',row):COV.put(f'{c}{r}',v,5)
    # Audit rows, including independent spreadsheet controls
    audits=[('M5-24-vs-7','Riesgo BRIEF: 24 observaciones vs siete medias','SOL §7 leído distingue expresamente ajuste individual n=24 de agrupación posterior en siete niveles','Conservar ambos; no afirmar contradicción actual. Riesgo mitigado por Global n=24 y Niveles_EN n=6/3. No ajustar sobre medias.','REVISAR','BRIEF riesgos; SOL §7'),('D7','CSV etiqueta ppb','Equivalencia numérica ppb=nmol/mol para fracción molar','Mostrar nmol/mol sin transformar números; conservar cabeceras CSV','REVISAR','dataset_metadata.md D7'),('D8','Dataset enteramente conforme','No ejercita rechazo con datos iniciales','No fabricar observaciones ni regenerar CSV; rama NO CONFORME implementada','REVISAR','dataset_metadata.md D8'),('OLS-EN','Alcance de GUM y adaptación EN','X tratado fijo; tres réplicas positivas, referencias ligeramente diferentes; EN exige al menos cinco','No test EN conforme; no sumar u EN y u GUM como mismo efecto; patrón y lectura individual excluidos','REVISAR','SOL §7'),('REDONDEO','s residual ciclo3 difiere en último dígito','SOL 0.522569; BRIEF 0.522570','Referencia operativa SOL; tolerancia 1.5e-6; no corregir fuente','REVISAR','SOL §2 paso3; BRIEF')]
    for r,row in enumerate(audits,2):
        for c,v in zip('ABCDEF',row):AU.put(f'{c}{r}',v,4 if c=='E' else 5)
    audit_formulas={7:('=IF(AND(COUNTA(Datos!A2:A25)=24,COUNTIF(Datos!B2:B25,1)=8,COUNTIF(Datos!B2:B25,2)=8,COUNTIF(Datos!B2:B25,3)=8,COUNTIFS(Datos!B2:B25,1,Datos!C2:C25,"cero_pre")=1,COUNTIFS(Datos!B2:B25,1,Datos!C2:C25,"cero_post")=1,COUNTIFS(Datos!B2:B25,2,Datos!C2:C25,"cero_pre")=1,COUNTIFS(Datos!B2:B25,2,Datos!C2:C25,"cero_post")=1,COUNTIFS(Datos!B2:B25,3,Datos!C2:C25,"cero_pre")=1,COUNTIFS(Datos!B2:B25,3,Datos!C2:C25,"cero_post")=1),"OK","REVISAR")'),8:('=IF(AND(COUNTIF(Ciclos!S2:V4,"OK")=12,COUNTIF(Estabilidad!E2:E12,"OK")=11,COUNTIF(Global!E2:E8,"OK")=7,COUNTIF(Contrastes!E2:E18,"OK")=17,COUNTIF(Niveles_EN!H2:H8,"OK")=7,COUNTIF(Conformidad!F2:F10,"OK")=9),"OK","REVISAR")'),9:('=IF(AND(Conformidad!D2=Parametros!B8,Conformidad!D3=Parametros!B9,Conformidad!C4=Parametros!B10,Conformidad!D4=Parametros!B11,Conformidad!C5=Parametros!B12,Conformidad!D5=Parametros!B13,Conformidad!D6=Parametros!B14,Conformidad!D7=Parametros!B15),"OK","REVISAR")'),10:('=IF(AND(ABS(GUM_H3!F2-2230917.8235)<=0.0001,ABS(GUM_H3!F3-2230917.8235)<=0.0001,ABS(GUM_H3!H2-0.137820)<=0.0000005,ABS(GUM_H3!H3-0.092516)<=0.0000005,ABS(GUM_H3!I2-0.00148657)<=0.000000005,ABS(GUM_H3!I3-0.00148657)<=0.000000005,ABS(GUM_H3!J2+0.741207)<=0.0000005,ABS(GUM_H3!J3)<=0.000000000001,ABS(GUM_H3!L2+0.0364459)<=0.00000005,ABS(GUM_H3!L3)<=0.000000000001,ABS(GUM_H3!N2-GUM_H3!N3)<=0.000000000001),"OK","REVISAR")'),11:('=IF(AND(Global!B6=24,Niveles_EN!B2=6,COUNTIF(Niveles_EN!B3:B8,3)=6,SUM(Niveles_EN!B2:B8)=24),"OK","REVISAR")')}
    def cache(sh, addr): return sh.cells[addr][1][1]
    def ok_all(sh, cols, rows): return all(cache(sh, f'{c}{r}') == 'OK' for c in cols for r in rows)
    gum=lambda a: cache(GUM, a)
    # Cachés de los controles de Auditoria, calculados con las mismas reglas que sus fórmulas.
    aud_ok={
      7: len(points)==24 and all(sum(1 for p in points if int(p['raw']['ciclo'])==c)==8 for c in (1,2,3)) and all(sum(1 for p in points if int(p['raw']['ciclo'])==c and p['raw']['punto']==pt)==1 for c in (1,2,3) for pt in ('cero_pre','cero_post')),
      8: ok_all(C,'STUV',(2,3,4)) and ok_all(ST,'E',range(2,13)) and ok_all(G,'E',range(2,9)) and ok_all(CT,'E',range(2,19)) and ok_all(EN,'H',range(2,9)) and ok_all(CO,'F',range(2,11)),
      9: all(CO.cells[a][1]==P.cells[b][1] for a,b in [('D2','B8'),('D3','B9'),('C4','B10'),('D4','B11'),('C5','B12'),('D5','B13'),('D6','B14'),('D7','B15')]),
      10: abs(gum('F2')-2230917.8235)<=.0001 and abs(gum('F3')-2230917.8235)<=.0001 and abs(gum('H2')-.137820)<=5e-7 and abs(gum('H3')-.092516)<=5e-7 and abs(gum('I2')-.00148657)<=5e-9 and abs(gum('I3')-.00148657)<=5e-9 and abs(gum('J2')+.741207)<=5e-7 and abs(gum('J3'))<=1e-12 and abs(gum('L2')+.0364459)<=5e-8 and abs(gum('L3'))<=1e-12 and abs(gum('N2')-gum('N3'))<=1e-12,
      11: cache(G,'B6')==24 and cache(EN,'B2')==6 and all(cache(EN,f'B{r}')==3 for r in range(3,9)) and sum(cache(EN,f'B{r}') for r in range(2,9))==24,
    }
    for r,f in audit_formulas.items():
        AU.put(f'A{r}',{7:'ESTRUCTURA',8:'REPRODUCCION',9:'LIMITES',10:'GUM-H3',11:'EN-GRUPOS'}[r],5); AU.put(f'B{r}',{7:'Integridad de filas/ciclos/ceros',8:'Controles numéricos independientes',9:'Coherencia límites visibles y activos',10:'Parámetros y covarianza H.3',11:'Agrupación sin cambiar ajuste'}[r],5); AU.put(f'C{r}',{7:'24 filas, ocho por ciclo y un cero de cada tipo por ciclo',8:'Se espera OK en todas las tablas de reproducción',9:'Límites de Conformidad copiados del SOL',10:'D=2230917.8235; u1=0.137820/0.092516; u2=0.00148657; r=-0.741207/0; cruzado=-0.0364459/0',11:'Cero n=6; positivos n=3; ajuste n=24'}[r],5); AU.put(f'D{r}',{7:'El generador valida la secuencia nominal completa del CSV; este control comprueba filas, ciclos y ceros',8:'No confundir con conformidad metrológica',9:'Si Parametros cambia, advertir diferencia frente al ejercicio',10:'Invariancia de u recta al centrar',11:'Se mantiene solo adaptación demostrativa'}[r],5); AU.formula(f'E{r}',f,'OK' if aud_ok[r] else 'REVISAR',4,True);AU.put(f'F{r}',{7:'CSV; SOL §1',8:'SOL completo',9:'SOL §1',10:'SOL §7',11:'SOL §7'}[r],5)
    # README
    readme=[('Propósito','Reproducción didáctica de SOL_M5 con datos sintéticos; no datos de instrumento real, certificado real ni presupuesto completo.'),('Fuentes','modulos/soluciones/SOL_M5.md; datasets/dataset_verificacion_multipunto.csv; datasets/dataset_metadata.md; _orquestacion/BRIEF.md.'),('Recorrido','Parametros → Datos → Ciclos → Estabilidad; Global, Niveles_EN y GUM_H3 son diagnósticos; Contrastes reproduce ejemplos; Conformidad decide. Cobertura y Auditoria delimitan alcance.'),('Colores','Amarillo: entrada/valor; azul: fórmula; verde: control/decisión; gris: evidencia, fuente o referencia SOL. REVISAR se destaca también en naranja/rojo.'),('Edición','Editar entradas amarillas, excepto Conformidad C2:D7: son evidencia congelada del SOL, no configuración; los límites activos están en Parametros. Auditoria E9 detecta discrepancias. Referencias SOL grises son evidencia congelada. No redondear antes de calcular. Cambiar datos puede activar REVISAR aunque siga conforme.'),('Unidades','nmol/mol, numéricamente equivalente a ppb para fracción molar. Temperatura K, presión kPa, flujo L/min; sin corrección ambiental no solicitada.'),('Porcentajes','Se guardan fracciones: 0.031 se muestra 3.1000 %. No calcular porcentajes para X<=50 ni residuos EN relativos en cero.'),('Regresión','OLS UUT contra X corregido; ocho observaciones por ciclo, incluidos ambos ceros. Ajuste global usa 24 observaciones, no siete medias.'),('Decisión','Regla binaria predefinida del ejercicio; U certificado no se suma al límite. s_m y s_b usan desviación muestral y límites estrictos. Cambio de cero y s_res no añaden requisitos de rechazo.'),('Resultado esperado','CONFORME. Conservar estado encontrado y comprobar montaje/estabilización antes de ajustar. No demuestra ausencia de sesgo o deriva histórica.'),('Controles','OK/REVISAR compara cálculo con referencia SOL independiente y tolerancia absoluta. No es una segunda regla de conformidad. Riesgos documentales de Auditoria pueden permanecer REVISAR.'),('GUM y EN','u recta media a120 ≈0.119879 nmol/mol; adaptación EN ≈0.163427 nmol/mol. No sumar como dos estimaciones del mismo efecto. No test EN conforme ni incertidumbre de lectura individual.'),('Recalcular','Fórmulas reales con cachés Python; Excel recalcula al abrir. Bibliotecas que no recalculan muestran cachés. Cambios posteriores requieren motor de hoja de cálculo.'),('Riesgos de otros módulos','D4/D6/Anexo F y deriva APNA del BRIEF corresponden a M6/TipoB, fuera del alcance M5. Para M5 consultar Auditoria y notas D7/D8.'),('Límites de cobertura','Residual, repetibilidad y precisión intermedia pueden solaparse. OLS no incorpora automáticamente incertidumbre del patrón. No extrapolar fuera de intervalo, condiciones, montaje y periodo ensayados.')]
    for r,(a,b) in enumerate(readme,2):RD.put(f'A{r}',a,5);RD.put(f'B{r}',b,5)
    # Header style, print layout, sheet dimensions and package parts.
    workbook=''.join(f'<sheet name="{escape(s.name)}" sheetId="{i}" r:id="rId{i}"/>' for i,s in enumerate(sheets,1))
    ct_over=''.join(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>' for i in range(1,13))
    rels=''.join(f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i}.xml"/>' for i in range(1,13))+'<Relationship Id="rId13" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships" Target="styles.xml"/>'
    types=f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>{ct_over}<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/></Types>'
    workbook_xml=f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="{NS}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><bookViews><workbookView/></bookViews><sheets>{workbook}</sheets><definedNames><definedName name="_xlnm._FilterDatabase" localSheetId="1" hidden="1">Datos!$A$1:$Z$25</definedName><definedName name="_xlnm._FilterDatabase" localSheetId="10" hidden="1">Auditoria!$A$1:$F$11</definedName></definedNames><calcPr calcId="191029" calcMode="auto" fullCalcOnLoad="1" forceFullCalc="1"/></workbook>'
    styles=f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?><styleSheet xmlns="{NS}"><numFmts count="3"><numFmt numFmtId="164" formatCode="0.000000"/><numFmt numFmtId="165" formatCode="0.0000%"/><numFmt numFmtId="166" formatCode="0.000000000"/></numFmts><fonts count="3"><font><sz val="11"/><color rgb="FF1F1F1F"/><name val="Calibri"/></font><font><b/><sz val="11"/><color rgb="FFFFFFFF"/><name val="Calibri"/></font><font><b/><sz val="11"/><color rgb="FF1F1F1F"/><name val="Calibri"/></font></fonts><fills count="7"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill><fill><patternFill patternType="solid"><fgColor rgb="FF1F4E78"/></patternFill></fill><fill><patternFill patternType="solid"><fgColor rgb="FFFFF2CC"/></patternFill></fill><fill><patternFill patternType="solid"><fgColor rgb="FFD9EAF7"/></patternFill></fill><fill><patternFill patternType="solid"><fgColor rgb="FFE2F0D9"/></patternFill></fill><fill><patternFill patternType="solid"><fgColor rgb="FFE7E6E6"/></patternFill></fill></fills><borders count="2"><border/><border><left style="thin"><color rgb="FFD9E1F2"/></left><right style="thin"><color rgb="FFD9E1F2"/></right><top style="thin"><color rgb="FFD9E1F2"/></top><bottom style="thin"><color rgb="FFD9E1F2"/></bottom></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="13"><xf numFmtId="0" fontId="0" fillId="0" borderId="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf numFmtId="0" fontId="1" fillId="2" borderId="1" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf><xf numFmtId="164" fontId="0" fillId="3" borderId="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf numFmtId="164" fontId="0" fillId="4" borderId="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf numFmtId="0" fontId="2" fillId="5" borderId="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf numFmtId="0" fontId="0" fillId="6" borderId="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf numFmtId="165" fontId="0" fillId="3" borderId="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf numFmtId="165" fontId="0" fillId="4" borderId="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf numFmtId="165" fontId="0" fillId="6" borderId="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf numFmtId="1" fontId="0" fillId="3" borderId="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf numFmtId="1" fontId="0" fillId="4" borderId="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf numFmtId="0" fontId="0" fillId="4" borderId="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf><xf numFmtId="166" fontId="0" fillId="4" borderId="1" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf></cellXfs><dxfs count="1"><dxf><font><color rgb="FF9C0006"/></font><fill><patternFill patternType="solid"><bgColor rgb="FFFCE4D6"/></patternFill></fill></dxf></dxfs></styleSheet>'''
    rootrels=f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>'
    with zipfile.ZipFile(OUT_PATH,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml',types);z.writestr('_rels/.rels',rootrels);z.writestr('xl/workbook.xml',workbook_xml);z.writestr('xl/_rels/workbook.xml.rels',f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{rels}</Relationships>');z.writestr('xl/styles.xml',styles)
        for i,s in enumerate(sheets,1):z.writestr(f'xl/worksheets/sheet{i}.xml',s.xml())
    # Validate every XML part and formula/input invariants.
    with zipfile.ZipFile(OUT_PATH) as z:
        bad=z.testzip()
        if bad: die(f"ZIP dañado: {bad}")
        for name in z.namelist():
            if name.endswith(('.xml','.rels')): ET.fromstring(z.read(name))
        for i,s in enumerate(sheets,1):
            root=ET.fromstring(z.read(f'xl/worksheets/sheet{i}.xml'))
            for cell in root.findall(f'.//{{{NS}}}c'):
                f=cell.find(f'{{{NS}}}f');v=cell.find(f'{{{NS}}}v')
                if f is not None and v is None: die(f"fórmula sin caché: hoja {s.name} {cell.get('r')}")
    print(f"Generado y validado: {OUT_PATH}")
    print(f"Controles de referencia: max bajo={max(abs(p['d']) for p in points if p['x']<=50):.9f}; max relativo alto={max(abs(p['d']/p['x']) for p in points if p['x']>50):.11f}; ciclos={[(round(f['m'],6),round(f['b'],6),round(f['s'],6)) for f in fits]}; global={(gm,gb,gs)}; cero ciclo3={fits[2]['group'][-1]['y']-fits[2]['group'][0]['y']:.2f}; EN={rmax:.11f}")

if __name__ == '__main__':
    main()
