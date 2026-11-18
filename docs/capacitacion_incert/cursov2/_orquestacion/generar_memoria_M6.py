#!/usr/bin/env python3
"""Genera memoria reproducible del solucionario M6 en SpreadsheetML mínimo."""
import csv
import math
import os
import re
import zipfile
from xml.sax.saxutils import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'memoria_calculo_M6.xlsx')
NS = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'


def load_csv(name, expected, ncols):
    with open(os.path.join(ROOT, 'datasets', name), newline='', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        if len(reader.fieldnames or ()) != ncols or len(rows) != expected:
            raise ValueError(f'{name}: esquema o número de registros inesperado')
        return reader.fieldnames, rows


def check_cols(names, expected):
    # Verifica por posición (índice base 0) que las columnas usadas en fórmulas existan.
    for idx, name in expected.items():
        if names[idx] != name:
            raise ValueError(f'columna {idx + 1} inesperada: {names[idx]!r} (esperada {name!r})')


def n(v): return float(str(v).replace(',', '.'))
def col(i):
    out=''
    while i: i,r=divmod(i-1,26); out=chr(65+r)+out
    return out

def esc(v): return escape(str(v), {'"':'&quot;'})
def cxml(ref,v=None,style=0,formula=None,cache=None,text_formula=False):
    if formula is not None:
        t=' t="str"' if text_formula else ''
        return f'<c r="{ref}" s="{style}"{t}><f>{esc(formula)}</f><v>{esc(cache)}</v></c>'
    if v is None: return ''
    if isinstance(v,(int,float)) and not isinstance(v,bool):
        if not math.isfinite(v): raise ValueError(f'Número inválido {ref}')
        return f'<c r="{ref}" s="{style}"><v>{v:.15g}</v></c>'
    return f'<c r="{ref}" s="{style}" t="inlineStr"><is><t xml:space="preserve">{esc(v)}</t></is></c>'

class Sheet:
    def __init__(self,name,mc,mr,widths=None,filter_ref=None):
        self.name=name; self.mc=mc; self.mr=mr; self.widths=widths or {}; self.filter=filter_ref
        self.rows={}; self.cache={}; self.tlen={}
    def width(self,c): return self.widths.get(c, 32 if c==1 else 16)
    def put(self,r,c,v=None,style=0,formula=None,cache=None,tf=False):
        ref=f'{col(c)}{r}'
        # Evita mostrar como cero referencias y tolerancias pequeñas.
        if isinstance(v, (int, float)) and 0 < abs(v) < .0001 and style in (8, 9):
            style = 12 if style == 8 else 13
        self.rows.setdefault(r,{})[c]=cxml(ref,v,style,formula,cache,tf)
        val=cache if formula is not None else v
        if isinstance(val,(int,float)) and not isinstance(val,bool): self.cache[ref]=float(val)
        if isinstance(val,str) and val: self.tlen[(r,c)]=len(val)
    def headers(self,values):
        for i,v in enumerate(values,1): self.put(1,i,v,1)
    def row(self,r,values,styles=None):
        for i,v in enumerate(values,1):
            if v is not None: self.put(r,i,v,(styles or {}).get(i,0))
    def xml(self):
        cols=''.join(f'<col min="{i}" max="{i}" width="{self.width(i)}" customWidth="1"/>' for i in range(1,self.mc+1))
        data=[]
        for r in range(1,self.mr+1):
            row=self.rows.get(r,{})
            if not row: continue
            # Altura de fila estimada para que el texto ajustado no quede cortado (Excel no la recalcula al abrir).
            lines=max([1]+[math.ceil(L/(self.width(c)*1.1)) for (rr,c),L in self.tlen.items() if rr==r])
            h=max(15*lines, 30 if r==1 else 15)
            attr=f' ht="{h}" customHeight="1"' if h!=15 else ''
            data.append(f'<row r="{r}"{attr}>{"".join(row[i] for i in sorted(row))}</row>')
        af=f'<autoFilter ref="{self.filter}"/>' if self.filter else ''
        cf=f'<conditionalFormatting sqref="A1:{col(self.mc)}{self.mr}"><cfRule type="cellIs" dxfId="0" priority="1" operator="equal"><formula>"REVISAR"</formula></cfRule></conditionalFormatting>'
        return f'<worksheet xmlns="{NS}"><dimension ref="A1:{col(self.mc)}{self.mr}"/><sheetViews><sheetView workbookViewId="0" showGridLines="0"><pane ySplit="1" topLeftCell="A2" activePane="bottomLeft" state="frozen"/></sheetView></sheetViews><cols>{cols}</cols><sheetData>{"".join(data)}</sheetData>{af}{cf}</worksheet>'

def formula(s,r,c,f,v,style=3,tf=False): s.put(r,c,None,style,f,v,tf)
def ctrl(s,r,c,ra,rb,rt):
    # Control con referencias de celda; la caché se calcula con los valores ya escritos en la hoja.
    ok=abs(s.cache[ra]-s.cache[rb])<=s.cache[rt]
    formula(s,r,c,f'IF(ABS({ra}-{rb})<={rt},"OK","REVISAR")','OK' if ok else 'REVISAR',4,True)
def headers(s,h): s.headers(h)

def regression(x,y):
    xm=sum(x)/len(x); ym=sum(y)/len(y); m=sum((a-xm)*(b-ym) for a,b in zip(x,y))/sum((a-xm)**2 for a in x); b=ym-m*xm
    return b,m,math.sqrt(sum((v-(b+m*u))**2 for u,v in zip(x,y))/(len(x)-2))

def build():
    gc,gd=load_csv('dataset_nox_gpt_convertidor.csv',15,25); lc,ld=load_csv('dataset_nox_linea_muestreo.csv',3,16)
    check_cols(gc,dict(enumerate(['ciclo', 'nivel', 'timestamp', 'no_cilindro_umol_mol', 'u_no_cilindro_umol_mol', 'impureza_no2_nmol_mol', 'flujo_no_ml_min', 'u_flujo_no_ml_min', 'flujo_dilucion_l_min', 'u_flujo_dilucion_l_min', 'flujo_o3_l_min', 'u_flujo_o3_l_min', 'temperatura_K', 'u_temperatura_K', 'presion_kPa', 'u_presion_kPa', 'no_generado_nmol_mol', 'no2_gpt_nmol_mol', 'lectura_no_nmol_mol', 'lectura_nox_nmol_mol', 'lectura_no2_nmol_mol', 'temperatura_convertidor_C', 'presion_camara_kPa', 'caudal_muestra_l_min', 'observacion'])))
    check_cols(lc,dict(enumerate(['configuracion', 'longitud_m', 'diametro_interno_mm', 'volumen_interno_ml', 'caudal_l_min', 'tiempo_residencia_externo_s', 'tiempo_residencia_interno_s', 'tiempo_residencia_total_s', 'temperatura_C', 'no_entrada_nmol_mol', 'o3_entrada_nmol_mol', 'no2_entrada_nmol_mol', 'no2_formado_estimado_nmol_mol', 'cambio_relativo_pct', 'criterio_pct', 'decision_esperada'])))
    sheets=[]
    s=Sheet('GPT_Datos',31,16,{2:14,3:25,25:30},'A1:AE16'); headers(s,gc+['NO2 diferencial nmol/mol','Diferencia frente CSV nmol/mol','Tolerancia redondeo nmol/mol','Control identidad','q_NO L/min','NO generado diagnóstico nmol/mol']); sheets.append(s)
    for r,d in enumerate(gd,2):
        vals=[]
        for j,key in enumerate(gc,1):
            raw=d[key]
            try: v=n(raw)
            except ValueError: v=raw
            vals.append(v); s.put(r,j,v,10 if j==1 else (5 if j in (2,3,25) or isinstance(v,str) else 2))
        # Columnas CSV: D cilindro, G flujo, I dilución, R NO2 GPT, S NO, T NOx, U NO2 dependiente.
        diff=vals[19]-vals[18]; delta=diff-vals[20]; q=vals[6]/1000
        formula(s,r,26,f'T{r}-S{r}',diff); formula(s,r,27,f'Z{r}-U{r}',delta); s.put(r,28,.011,8)
        formula(s,r,29,f'IF(ABS(AA{r})<=AB{r},"OK","REVISAR")','OK' if abs(delta)<=.011 else 'REVISAR',4,True)
        formula(s,r,30,f'G{r}/1000',q); formula(s,r,31,f'D{r}*1000*AD{r}/(I{r}+AD{r})',vals[3]*1000*q/(vals[8]+q))

    # Ajustes GPT
    s=Sheet('GPT_Ajustes',11,8,{11:65}); headers(s,['Ciclo','b calculado nmol/mol','b SOL','tol b','Control b','m calculada','m SOL','tol m','Control m','s residual nmol/mol','Fuente/alcance']); sheets.append(s)
    for row,(lo,hi,bref,mref) in enumerate(((3,6,.4425,.97067),(8,11,.1445,.97203),(13,16,.0720,.97190)),2):
        pts=gd[lo-2:hi-1]; xs=[n(p[gc[17]]) for p in pts]; ys=[n(p[gc[20]]) for p in pts]; b,m,sr=regression(xs,ys)
        s.put(row,1,row-1,10); formula(s,row,2,f'INTERCEPT(GPT_Datos!U{lo}:U{hi},GPT_Datos!R{lo}:R{hi})',b)
        s.put(row,3,bref,8); s.put(row,4,.0001,8); ctrl(s,row,5,f'B{row}',f'C{row}',f'D{row}')
        formula(s,row,6,f'SLOPE(GPT_Datos!U{lo}:U{hi},GPT_Datos!R{lo}:R{hi})',m); s.put(row,7,mref,8); s.put(row,8,.00001,8); ctrl(s,row,9,f'F{row}',f'G{row}',f'H{row}')
        formula(s,row,10,f'STEYX(GPT_Datos!U{lo}:U{hi},GPT_Datos!R{lo}:R{hi})',sr); s.put(row,11,'SOL_M6 §2; precisión de referencia ampliada BRIEF §23–26',5)
    for r,a,k in ((6,'Limitaciones','D4: titulación profunda, NO residual ~6 %; reproducir no valida eficiencia real'),(7,'Tendencia','No inferir deriva de estas tres pendientes'),(8,'Incertidumbre','1-m no es u(eta); s residual no basta para trazabilidad GPT')): s.put(r,1,a,5); s.put(r,11,k,5)

    # Linea
    s=Sheet('Linea',23,4,{23:38},'A1:W4'); headers(s,lc+['Residencia calculada s','Valor SOL s','Tolerancia s','Control residencia','Cambio calculado','Control cambio','Decisión didáctica']); sheets.append(s)
    refs=(3.01,9.34,10.56)
    for r,d in enumerate(ld,2):
        vals=[]
        for j,key in enumerate(lc,1):
            try:v=n(d[key])
            except ValueError:v=d[key]
            if j in (14,15): v=n(v)/100
            vals.append(v); s.put(r,j,v,5 if j in (1,16) else (6 if j in (14,15) else 2))
        residence=n(d[lc[5]])+n(d[lc[6]]); change=n(d[lc[12]])/n(d[lc[11]])
        formula(s,r,17,f'F{r}+G{r}',residence); s.put(r,18,refs[r-2],8); s.put(r,19,.005,8); ctrl(s,r,20,f'Q{r}',f'R{r}',f'S{r}')
        formula(s,r,21,f'M{r}/L{r}',change,7); formula(s,r,22,f'IF(ABS(U{r}-N{r})<=0.000001,"OK","REVISAR")','OK' if abs(change-vals[13])<=1e-6 else 'REVISAR',4,True)
        decision=('aceptar_y_vigilar','reducir_residencia_y_repetir','invalidar_hasta_corregir')[r-2]; op=('<=','>','>')[r-2]
        cumple=vals[13]<=vals[14] if op=='<=' else vals[13]>vals[14]
        formula(s,r,23,f'IF(N{r}{op}O{r},"{decision}","REVISAR")',decision if cumple else 'REVISAR',4,True)

    s=Sheet('Covarianza',6,30,{1:32,6:65}); headers(s,['Magnitud','Calculado/entrada','Valor SOL','Tolerancia','Control','Unidad / fuente']); sheets.append(s)
    entries=[('NOx',205,'nmol/mol'),('NO',200,'nmol/mol'),('eta',.97,'adimensional'),('uNOx',1.2,'nmol/mol'),('uNO',1.,'nmol/mol'),('ueta',.01,'adimensional'),('k',2,'adimensional'),('rho',.70,'adimensional')]
    for r,(a,v,u) in enumerate(entries,2): s.put(r,1,a,5); s.put(r,2,v,2); s.put(r,6,u,5)
    specs=[(11,'y nmol/mol','(B2-B3)/B4',5.1546,.00005),(12,'c_NOx','1/B4',1.03093,.000005),(13,'c_NO','-1/B4',-1.03093,.000005),(14,'c_eta','-(B2-B3)/B4^2',-5.3141,.00005),(15,'var canales rho=0','(B5^2+B6^2)/B4^2',2.5933,.0001),(16,'var eta','(B14*B7)^2',.00282,.00001),(17,'uc rho=0','SQRT(B15+B16)',1.611,.0005),(18,'U rho=0','B8*B17',3.222,.001),(20,'cov NOx,NO','B9*B5*B6',.84,.000001),(21,'término cruzado con signo','2*B12*B13*B20',None,None),(22,'var canales correlacionados','B15+B21',.8077,.0001),(23,'uc rho=0.70','SQRT(B22+B16)',.900,.0005),(24,'U rho=0.70','B8*B23',1.800,.001)]
    values={2:205,3:200,4:.97,5:1.2,6:1.,7:.01,8:2,9:.7}
    for r,name,f,ref,tol in specs:
        s.put(r,1,name,5); v=eval_formula(f,values); formula(s,r,2,f,v)
        if ref is not None: s.put(r,3,ref,8); s.put(r,4,tol,8); ctrl(s,r,5,f'B{r}',f'C{r}',f'D{r}')
        s.put(r,6,'(nmol/mol)^2; SOL_M6 §4' if 'var' in name or 'término' in name or name.startswith('cov') else 'nmol/mol o adimensional; SOL_M6 §4',5)
        values[r]=v
    # Validaciones de criterio (sin constantes): rho en [-1,1] y eta positiva.
    s.put(26,1,'Validación rho',5); formula(s,26,2,'IF(ABS(B9)<=1,"OK","REVISAR")','OK',4,True)
    s.put(27,1,'Validación eta',5); formula(s,27,2,'IF(B4>0,"OK","REVISAR")','OK',4,True)
    for r,name,note in ((28,'Signo covarianza','La correlación positiva reduce varianza por coeficientes de signos opuestos'),(29,'Corrección','Aplicar eta solo si el software no corrigió ya'),(30,'No combinar','Este caso diferencial y los otros presupuestos son alternativas; no sumar totales ni duplicar canal/convertidor')): s.put(r,1,name,5); s.put(r,6,note,5)

    # Anexo F
    s=Sheet('Anexo_F',6,12,{1:32,6:90}); headers(s,['Magnitud','Calculado/entrada','Valor SOL','Tolerancia','Control','Unidad / fuente']); sheets.append(s)
    for r,(a,v,u) in enumerate((('Suma publicada',30.4,'(nmol/mol)^2'),('uc publicado',5.5,'nmol/mol'),('k',2,'adimensional'),('Nivel horario',104,'nmol/mol'),('W publicado',.106,'fracción')),2): s.put(r,1,a,5); s.put(r,2,v,6 if r==6 else 2); s.put(r,6,'SOL_M6 §5; '+u,5)
    for r,a,f,v,ref,tol,st in ((8,'uc desde suma publicada','SQRT(B2)',math.sqrt(30.4),5.5,.05,3),(9,'U usando uc publicado','B4*B3',11,11,.000001,3),(10,'W usando uc publicado','B9/B5',11/104,.106,.0005,7)):
        s.put(r,1,a,5); formula(s,r,2,f,v,st); s.put(r,3,ref,9 if r==10 else 8); s.put(r,4,tol,9 if r==10 else 8); ctrl(s,r,5,f'B{r}',f'C{r}',f'D{r}'); s.put(r,6,'SOL_M6 §5; '+('fracción' if r==10 else 'nmol/mol'),5)
    s.put(11,1,'Adopción documental',5); s.put(11,6,'Las filas F.4 no reproducen el total 30.4; SOL adopta el publicado. No hay reconciliación aritmética disponible en estas fuentes.',5)
    s.put(12,1,'Alcance',5); s.put(12,6,'Anexo informativo; no asigna incertidumbre al equipo propio; 15 % solo en contexto europeo aplicable. No dividir todo por SQRT(7884).',5)

    build_typeb(sheets); build_comparison(sheets); build_audit(sheets); build_readme(sheets)
    write_xlsx(sheets)

def eval_formula(f,v):
    # Evaluador limitado a las expresiones aritméticas explícitas del diseño.
    import ast
    expr=f
    for key,val in sorted(v.items(),key=lambda x:-len(str(x[0]))): expr=expr.replace(f'B{key}',f'({val!r})')
    expr=expr.replace('SQRT(', 'math.sqrt(').replace('^','**')
    tree=ast.parse(expr,mode='eval')
    allowed=(ast.Expression,ast.BinOp,ast.UnaryOp,ast.Constant,ast.Add,ast.Sub,ast.Mult,ast.Div,ast.Pow,ast.USub,ast.UAdd,ast.Call,ast.Attribute,ast.Name,ast.Load)
    if any(not isinstance(node,allowed) for node in ast.walk(tree)): raise ValueError(f'Expresión no admitida: {f}')
    return eval(compile(tree,'<formula>','eval'),{'__builtins__':{},'math':math},{})

def build_typeb(sheets):
    s=Sheet('TipoB_NOx',17,24,{1:25,3:36,13:18}); sheets.append(s)
    for c,v in enumerate(['Parámetro','Valor'],1): s.put(1,c,v,1)
    for r,(a,v) in enumerate((('y nmol/mol',100),('FS nmol/mol',200),('k',2)),2): s.put(r,1,a,5); s.put(r,2,v,2)
    s.put(2,4,'Independencia y gl infinito, caso sintético; ppb del SOL usado numéricamente como nmol/mol',5)
    hdr=['Componente','Dato','Base','a o U nmol/mol','Divisor','c_i','u(x_i)','u_i(y)','Varianza','Participación','Ranking','u_i SOL','tol u_i','Control u_i','p_i SOL','tol p_i','Control p_i']
    for j,x in enumerate(hdr,1): s.put(6,j,x,1)
    rows=[('Ruido RMS',.30,'normal RMS 60 s',.30,1,.3000,.0230),('Deriva cero 24h',1.,'rectangular, absoluto',1,math.sqrt(3),.5774,.0851),('Deriva span SUPUESTO',.015,'rectangular, lectura/24h',None,math.sqrt(3),.8660,.1915),('Linealidad',.01,'rectangular, FS',None,math.sqrt(3),1.1547,.3404),('H2O SUPUESTO',.60,'rectangular, absoluto',.60,math.sqrt(3),.3464,.0306),('Convertidor SUPUESTO',1.20,'rectangular, efecto equivalente',1.20,math.sqrt(3),.6928,.1226),('Certificado SUPUESTO',1.8,'normal, expandida',1.8,2,.9000,.2068)]
    uc=[]
    for r,(name,dato,base,a,div,uref,pref) in enumerate(rows,7):
        av=dato*100 if r==9 else (dato*200 if r==10 else dato); ui=av/div; uc.append(ui)
        s.put(r,1,name,5); s.put(r,2,dato,6 if r in (9,10) else 2); s.put(r,3,base,5)
        formula(s,r,4,'B%d*$B$2'%r if r==9 else ('B%d*$B$3'%r if r==10 else f'B{r}'),av)
        if r not in (7,13): formula(s,r,5,'SQRT(3)',div)
        else: s.put(r,5,div,2)
        s.put(r,6,1,2); formula(s,r,7,f'D{r}/E{r}',ui); formula(s,r,8,f'ABS(F{r})*G{r}',ui); formula(s,r,9,f'H{r}^2',ui**2)
        s.put(r,12,uref,8); s.put(r,13,.00005,8); ctrl(s,r,14,f'H{r}',f'L{r}',f'M{r}')
        s.put(r,15,pref,9); s.put(r,16,.00005,9)
    total=sum(x*x for x in uc)
    ordenadas=sorted([x*x for x in uc],reverse=True)
    for r in range(7,14):
        part=uc[r-7]**2/total; rank=ordenadas.index(uc[r-7]**2)+1
        formula(s,r,10,f'I{r}/$I$15',part,7); formula(s,r,11,f'RANK(I{r},$I$7:$I$13,0)',rank,11)
        ctrl(s,r,17,f'J{r}',f'O{r}',f'P{r}')
    s.put(15,1,'Suma varianzas',5); formula(s,15,9,'SUM(I7:I13)',total); formula(s,15,10,'SUM(J7:J13)',1,7)
    s.put(15,12,3.9167,8); s.put(15,13,.00005,8); ctrl(s,15,14,'I15','L15','M15'); s.put(15,15,1,9); s.put(15,16,.000000001,9); ctrl(s,15,17,'J15','O15','P15')
    for c,v in enumerate(['Resultado','Calculado','Valor SOL','Tolerancia','Control'],1): s.put(17,c,v,1)
    ucval=math.sqrt(total); U=2*ucval; W=U/100
    for r,a,val,ref,tol,f in ((18,'uc nmol/mol',ucval,1.979,.0005,'SQRT(I15)'),(19,'U nmol/mol',U,3.958,.0005,'$B$4*B18'),(20,'W',W,.0396,.00005,'B19/$B$2')):
        s.put(r,1,a,5); formula(s,r,2,f,val,7 if r==20 else 3); s.put(r,3,ref,9 if r==20 else 8); s.put(r,4,tol,9 if r==20 else 8); ctrl(s,r,5,f'B{r}',f'C{r}',f'D{r}')
    for r,a,text in ((22,'Híbrido conceptual','u_c²=u_PI²+u_patron²+u_externas_no_cubiertas²; retirar filas ya cubiertas por u_PI'),(23,'Nivel','A 10 predomina parte aditiva; a 180 la relativa; a 100 ambas. No cuantificar sin u0 y ur justificados.'),(24,'Causal','Respuesta: ruido/linealidad; estabilidad: cero/span; matriz: H2O; conversión: convertidor; referencia: certificado')): s.put(r,1,a,5); s.put(r,3,text,5)

def build_comparison(sheets):
    s=Sheet('Comparativa',13,22,{1:20,2:28,9:60,13:60}); sheets.append(s)
    hdr=['Modelo','Fila','Dato','Base','a o U nmol/mol','Divisor','u_i nmol/mol','Varianza','Fuente/condición','uc SOL','tol uc','Control uc','Nota']; s.headers(hdr)
    blocks=[('APNA-370',[.01,.01,.01,.01,1.8],['FS']*4+['U certificado']),('Thermo 42i',[.20,.40,.01,.01,1.8],['absoluto']*2+['FS']*2+['U certificado']),('T200',[.10,.50,.005,.01,1.8],['absoluto']*2+['FS']*2+['U certificado'])]
    refs=[2.479,1.890,1.603]; totals=[]
    for bi,(model,vals,bases) in enumerate(blocks):
        start=2+bi*5; vars=[]
        for j,(v,base) in enumerate(zip(vals,bases)):
            r=start+j; divisor=2 if j==4 else (1 if j==0 and bi>0 else math.sqrt(3)); av=v*200 if base=='FS' else v; ui=av/divisor; vars.append(ui**2)
            s.put(r,1,model,5); s.put(r,2,['reproducibilidad','cero 24h','span 24h','linealidad','certificado'][j],5); s.put(r,3,v,6 if base=='FS' else 2); s.put(r,4,base,5)
            formula(s,r,5,f'C{r}*TipoB_NOx!$B$3' if base=='FS' else f'C{r}',av)
            if divisor in (1,2): s.put(r,6,divisor,2)
            else: formula(s,r,6,'SQRT(3)',divisor)
            formula(s,r,7,f'E{r}/F{r}',ui); formula(s,r,8,f'G{r}^2',ui**2)
            s.put(r,9,'SOL TipoB §5; ficha citada',5); s.put(r,13,'Reproducibilidad rectangular APNA, no ruido RMS' if j==0 and bi==0 else ('Certificado común SUPUESTO' if j==4 else ('Límite < usado conservadoramente como cota' if model=='T200' and j<3 else '')),5)
        totals.append((sum(vars),math.sqrt(sum(vars))))
    # Cabecera propia de la tabla de resultados (fila 18); F:I quedan vacías.
    res_hdr={1:'Modelo',2:'Suma varianzas',3:'uc',4:'U',5:'W',10:'uc SOL',11:'tol uc',12:'Control uc',13:'Alcance'}
    for c in range(1,14): s.put(18,c,res_hdr.get(c,''),1)
    for i,(model,(var,uc),ref) in enumerate(zip([x[0] for x in blocks],totals,refs),19):
        s.put(i,1,model,5); formula(s,i,2,f'SUM(H{2+(i-19)*5}:H{6+(i-19)*5})',var); formula(s,i,3,f'SQRT(B{i})',uc); formula(s,i,4,f'TipoB_NOx!$B$4*C{i}',2*uc); formula(s,i,5,f'D{i}/TipoB_NOx!$B$2',2*uc/100,7)
        s.put(i,10,ref,8); s.put(i,11,.0005,8); ctrl(s,i,12,f'C{i}',f'J{i}',f'K{i}')
        nota='Comparativa de fichas, no desempeño propio; no sumar modelos'
        if model=='Thermo 42i':
            nota+=f'. uc exacta {uc:.4f} frente a {ref:.3f} del SOL: el SOL usa u_i redondeados (0.231; 1.155); diferencia documentada, no corregida'
        s.put(i,13,nota,5)
    s.put(22,1,'LDL excluido',5); s.put(22,13,'APNA sensibilidad 0.5 (2sigma) en rango ≤0.2 ppm; LDL de otros modelos es informativo, no u directa',5)

def build_audit(sheets):
    s=Sheet('Auditoria',7,13,{1:22,2:45,3:65,4:65,5:65,6:65,7:16}); sheets.append(s); s.headers(['ID','Fuente','Hallazgo','Impacto','Decisión de reproducción','Acción requerida','Estado'])
    rows=[('D4','SOL_M6 §2; metadata','NO residual ~6 %','Pendientes no validan eficiencia operativa','conservar GPT original solo como reproducción','usar protocolo E04 corregido, regresión y trazabilidad'),('D6','SOL_M6 §3; metadata','0.18/0.43/0.62 subestimados 70–100×','No inferir formación física','mantener decisiones didácticas','para cinética usar E07; cifras recalculadas documentadas 18.45/42.43/45.13, no sustituidas'),('F4','SOL_M6 §5','filas F.4 no suman 30.4','Total adoptado, no reconciliado','conservar 30.4 y uc 5.5 publicados','revisar tabla normativa antes de uso operativo; filas no disponibles en SOL'),('APNA_PERIODOS','TipoB §2 paso 5 vs §5','1 % FS semana/mes frente a ±1 % FS/día y ±2 % FS/semana','Contradicción documental','reproducir caso y comparativa por separado','verificar versión/manual y condiciones, no convertir periodo por etiqueta'),('SPAN','TipoB §2','1.5 % lectura/24h SUPUESTO','Base/periodo no respaldados','conservar 1.5 nmol/mol','reemplazar por historial span del sistema real'),('H2O','TipoB §2','0.60 ejemplo EN sin validación local','Matriz no caracterizada','mantener rectangular','ensayo de interferencia en matriz real, separar reproducibilidad'),('CONVERTIDOR','TipoB §2','±1.20 efecto equivalente supuesto','No es u(eta) ni spec local','mantener rectangular','GPT eficiencia/selectividad/estabilidad y comprobar firmware'),('GAS','TipoB §2','U=1.8,k=2 supuesto','Trazabilidad no demostrada','mantener conversión u=0.90','certificado real vigente E14 con alcance y cobertura'),('D5','Metadata GPT','impureza 0.40 mal dimensionada como cilindro','No usar como certificado','conservar CSV, no propagar ese campo','obtener certificado y unidades; 1 % de planificación no es dato operativo'),('DOBLE_CONTEO','SOL_M6 §§1,4,5 y TipoB §2','Corrección doble y suma de presupuestos alternativos','no combinar totales','delimitar cobertura; híbrido retira aportes ya incluidos en u_PI',''),('DOCUMENTAL','SOL_M6 §8 y TipoB §1','APOA-370 es O3, no NOx','excluir cifras APOA','verificar que APNA corresponde al equipo instalado; reproducibilidad APNA no equivale a ruido RMS',''),('ALCANCE','SOL_M6 §5 y metadata','2 % didáctico; 15 % europeo contextual; promedio anual no reduce todo por raíz de horas','conservar alcance','validar normativa vigente y componentes aleatorios antes de uso','')]
    # Separar impacto, decisión y acción también en las tres filas finales.
    rows[-3] = ('DOBLE_CONTEO', rows[-3][1], rows[-3][2], 'Riesgo de duplicar contribuciones', 'no combinar totales', 'delimitar cobertura; híbrido retira aportes ya incluidos en u_PI')
    rows[-2] = ('DOCUMENTAL', rows[-2][1], rows[-2][2], 'Fuente instrumental incorrecta si se usa APOA', 'excluir cifras APOA', 'verificar que APNA corresponde al equipo instalado; reproducibilidad APNA no equivale a ruido RMS')
    rows[-1] = ('ALCANCE', rows[-1][1], rows[-1][2], 'Extrapolación normativa o reducción anual indebida', 'conservar alcance', 'validar normativa vigente y componentes aleatorios antes de uso')
    for r,row in enumerate(rows,2):
        for c,v in enumerate(row,1): s.put(r,c,v,5)
        s.put(r,7,'REVISAR',4)

def build_readme(sheets):
    s=Sheet('README',2,19,{1:30,2:110}); sheets.append(s); s.headers(['Tema','Instrucción / alcance'])
    rows=['Propósito: reproducir SOL_M6 y SOL_M6_TipoB_NOx sin corregir sus entradas.','Fuentes: rutas exactas de ambos SOL, BRIEF y metadata NOx.','Datos: rutas exactas de los dos CSV, 15 registros GPT y tres de línea, semilla 20260819, sintéticos.','Navegación: GPT_Datos → GPT_Ajustes; Linea; Covarianza; Anexo_F; TipoB_NOx; Comparativa; Auditoria.','Unidades: nmol/mol para fracción molar; cilindro GPT µmol/mol; qNO mL/min a L/min /1000; en TipoB ppb del SOL se usa numéricamente como nmol/mol, sin afirmar conversión a masa.','Porcentajes: fracciones; importación N/O de Linea divide % CSV entre 100; W=U/y y participación=varianza/total.','Colores: amarillo entrada, azul fórmula, verde control, gris evidencia/SOL; REVISAR visible con fondo naranja.','Controles: referencia independiente y tolerancia absoluta por redondeo; OK no significa conformidad, calibración ni calidad de fuente.','Recálculo: fórmulas reales y cachés; cálculo automático forzado al abrir; no redondear intermediarios.','GPT: ceros conservados en datos y excluidos del ajuste; usar U del CSV, no diferencia recalculada; D4 impide uso operativo.','Línea: decisiones y formación son didácticas con D6; no predicción cinética ni límite universal.','Covarianza: rho=0.70 supuesto del caso, justificar con datos reales; eta solo si no incorporada por firmware.','Anexo F: total publicado adoptado; filas individuales ausentes de fuentes; uc publicado usado para U/W; no inventar reconciliación.','Tipo B: independencia, c_i=1, gl infinito, k=2; cuatro filas SUPUESTO; ranking no valida entradas.','Comparativa: cuatro filas instrumentales + certificado, LDL excluido, reproducibilidad APNA ≠ ruido RMS; no sumar modelos ni totales O3/NOx.','Reemplazos: deriva span por historial; convertidor por GPT E04; certificado por E14. H2O requiere validación local; ruido/QC E03 y cero E08 son opciones adicionales. Retirar contribuciones cubiertas por u_PI.','Limitaciones: Auditoria enumera D4/D6/F4/APNA periodos, D5 y otros riesgos; validación normativa y equipo instalado pendiente.','Implementación: biblioteca estándar zipfile/XML, inlineStr, fórmulas y cachés, fullCalcOnLoad; sin enlaces externos, macros ni hojas ocultas.']
    rows[1] = 'Fuentes: modulos/soluciones/SOL_M6.md; modulos/soluciones/SOL_M6_TipoB_NOx.md; _orquestacion/BRIEF.md; datasets/dataset_nox_metadata.md.'
    rows[2] = 'Datos: datasets/dataset_nox_gpt_convertidor.csv (15 registros); datasets/dataset_nox_linea_muestreo.csv (3 registros); semilla 20260819, sintéticos.'
    for r,text in enumerate(rows,2):
        tema,_,resto=text.partition(': ')
        s.put(r,1,tema,5); s.put(r,2,resto,5)

def absoluta(rango):
    return re.sub(r'([A-Z]+)(\d+)', r'$\1$\2', rango)

def write_xlsx(sheets):
    types=['<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>','<Default Extension="xml" ContentType="application/xml"/>','<Override PartName="/xl/workbook.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet.main+xml"/>','<Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>']
    for i in range(1,len(sheets)+1): types.append(f'<Override PartName="/xl/worksheets/sheet{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>')
    content=f'<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">{"".join(types)}</Types>'
    rootrels='<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>'
    rels=''.join(f'<Relationship Id="rId{i}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet{i}.xml"/>' for i in range(1,len(sheets)+1))+f'<Relationship Id="rId{len(sheets)+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
    sheet_tags=''.join(f'<sheet name="{x.name}" sheetId="{i}" r:id="rId{i}"/>' for i,x in enumerate(sheets,1))
    # Nombre definido de filtro automático (requerido por Excel para autoFilter).
    filtros=''.join(f'<definedName name="_xlnm._FilterDatabase" localSheetId="{i}" hidden="1">{x.name}!{absoluta(x.filter)}</definedName>' for i,x in enumerate(sheets) if x.filter)
    defined=f'<definedNames>{filtros}</definedNames>' if filtros else ''
    workbook=f'<workbook xmlns="{NS}" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><bookViews><workbookView/></bookViews><sheets>{sheet_tags}</sheets>{defined}<calcPr calcId="191029" calcMode="auto" fullCalcOnLoad="1" forceFullCalc="1"/></workbook>'
    with zipfile.ZipFile(OUT,'w',zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml',content); z.writestr('_rels/.rels',rootrels); z.writestr('xl/workbook.xml',workbook); z.writestr('xl/_rels/workbook.xml.rels',f'<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">{rels}</Relationships>'); z.writestr('xl/styles.xml',style_xml())
        for i,s in enumerate(sheets,1): z.writestr(f'xl/worksheets/sheet{i}.xml',s.xml())

def style_xml():
    fills=['<fill><patternFill patternType="none"/></fill>','<fill><patternFill patternType="gray125"/></fill>']+[f'<fill><patternFill patternType="solid"><fgColor rgb="{c}"/><bgColor indexed="64"/></patternFill></fill>' for c in ('FF1F4E78','FFFFF2CC','FFD9EAF7','FFE2F0D9','FFE7E6E6')]
    xfs=['<xf numFmtId="0" fontId="0" fillId="0" borderId="0"/>']
    # (fuente, relleno, formato) en el orden de los índices 1..11 del diseño.
    mapping=[(1,2,0),(0,3,164),(0,4,164),(2,5,0),(0,6,0),(0,3,165),(0,4,165),(0,6,164),(0,6,165),(0,3,1),(0,4,1),(0,6,166),(0,6,167)]
    for idx,(font,fill,nfmt) in enumerate(mapping,1):
        if idx==1: xfs.append(f'<xf numFmtId="{nfmt}" fontId="{font}" fillId="{fill}" borderId="0" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf>')
        else: xfs.append(f'<xf numFmtId="{nfmt}" fontId="{font}" fillId="{fill}" borderId="0" applyAlignment="1"><alignment vertical="center" wrapText="1"/></xf>')
    fonts=['<font><sz val="11"/><name val="Calibri"/><color rgb="FF1F1F1F"/></font>','<font><b/><sz val="11"/><name val="Calibri"/><color rgb="FFFFFFFF"/></font>','<font><b/><sz val="11"/><name val="Calibri"/><color rgb="FF1F1F1F"/></font>']
    return f'<styleSheet xmlns="{NS}"><numFmts count="4"><numFmt numFmtId="164" formatCode="0.0000"/><numFmt numFmtId="165" formatCode="0.00%"/><numFmt numFmtId="166" formatCode="0.00E+00"/><numFmt numFmtId="167" formatCode="0.0000000%"/></numFmts><fonts count="{len(fonts)}">{"".join(fonts)}</fonts><fills count="{len(fills)}">{"".join(fills)}</fills><borders count="1"><border><left style="thin"><color rgb="FFD9E1F2"/></left><right style="thin"><color rgb="FFD9E1F2"/></right><top style="thin"><color rgb="FFD9E1F2"/></top><bottom style="thin"><color rgb="FFD9E1F2"/></bottom></border></borders><cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs><cellXfs count="{len(xfs)}">{"".join(xfs)}</cellXfs><dxfs count="1"><dxf><font><color rgb="FF9C0006"/></font><fill><patternFill patternType="solid"><bgColor rgb="FFFCE4D6"/></patternFill></fill></dxf></dxfs><tableStyles count="0" defaultTableStyle="TableStyleMedium2" defaultPivotStyle="PivotStyleLight16"/></styleSheet>'

if __name__=='__main__': build()
