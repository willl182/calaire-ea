# Diseño implementable — memoria_calculo_M6.xlsx

## 1. Alcance y contrato de implementación

Fuentes leídas: `_orquestacion/BRIEF.md`, `modulos/soluciones/SOL_M6.md`, `modulos/soluciones/SOL_M6_TipoB_NOx.md`, los dos CSV NOx y `datasets/dataset_nox_metadata.md`. Se inspeccionaron con `unzip -p` los estilos de M4/M3 y el libro de M4. No modificar fuentes ni regenerar CSV. Este libro reproduce soluciones didácticas; no certifica un analizador real.

Orden exacto de hojas: `GPT_Datos`, `GPT_Ajustes`, `Linea`, `Covarianza`, `Anexo_F`, `TipoB_NOx`, `Comparativa`, `Auditoria`, `README`. Nombres sin tildes para referencias inequívocas. No gráficos. Cada hoja tiene encabezado en fila 1, congelación A2, `showGridLines=0`, autofiltro solo en tablas de datos, ajuste de texto y alturas suficientes. No combinar celdas. Las regiones no especificadas quedan vacías; no insertar filas ni columnas.

Las fórmulas siguientes se escriben en sintaxis Excel inglesa, coma como separador y punto decimal. En XML `<f>` se omite el `=` inicial y se escapan los caracteres XML. Todas las fórmulas llevan caché `<v>` calculada con Python, sin redondear intermediarios; fórmulas de texto llevan `t="str"`. Entradas numéricas son valores, nunca fórmulas constantes. Textos son `inlineStr`. Establecer `calcMode="auto"`, `fullCalcOnLoad="1"`, `forceFullCalc="1"`. Generador exclusivamente biblioteca estándar. Leer CSV mediante `csv.DictReader`, preservar el orden y valores originales; verificar nombres de columnas y exactamente 15/3 registros, abortar ante discrepancias.

Notación de este diseño: una fórmula con `r` se expande sustituyendo `r` por cada número del intervalo declarado; no es una fórmula literal con una variable. Las referencias SOL son valores independientes copiados, nunca enlaces al resultado calculado. Todos los controles numéricos siguen `=IF(ABS(B2-C2)<=D2,"OK","REVISAR")` con las coordenadas específicas indicadas. Tolerancias absolutas en la unidad de la celda, inclusivas. Un OK prueba reproducción numérica, no validez metrológica.

## 2. Estilos (índices `cellXfs` nuevos y estables)

No copiar los índices de M3: su orden interno difiere de M4. Mantener el encabezado azul de M4 y la semántica cromática obligatoria de M3.

| id | Uso | Fondo ARGB | Fuente/formato |
|---:|---|---|---|
|0|Texto normal|FFFFFFFF|Calibri 11, FF1F1F1F, General|
|1|Encabezados|FF1F4E78|Blanca negrita, centrada, wrap|
|2|Entrada numérica|FFFFF2CC|0.0000|
|3|Fórmula numérica|FFD9EAF7|0.0000|
|4|Control texto|FFE2F0D9|General, negrita|
|5|Evidencia, fuente, nota o referencia SOL|FFE7E6E6|General, wrap|
|6|Entrada porcentual|FFFFF2CC|0.00%|
|7|Fórmula porcentual|FFD9EAF7|0.00%|
|8|Referencia SOL numérica/tolerancia|FFE7E6E6|0.0000|
|9|Referencia SOL porcentual/tolerancia porcentual|FFE7E6E6|0.00%|
|10|Entrada entera|FFFFF2CC|0|
|11|Fórmula entera/ranking|FFD9EAF7|0|

Crear formatos personalizados 164=`0.0000`, 165=`0.00%`; General e integer pueden usar formatos incorporados. Borde fino FFD9E1F2; wrap para texto. Regla condicional de texto `REVISAR`: fondo FFFCE4D6 y fuente FF9C0006, conservando texto visible. No usar color como único indicador. Anchos por defecto A=32, columnas numéricas=16, fuente/nota=65; excepciones debajo. Fórmulas de decisión usan estilo 4; evidencia textual usa 5, incluso valores importados textuales. Encabezados de cada bloque usan 1. Referencias/tolerancias usan 8/9, no amarillo.

## 3. GPT_Datos — A1:AE16

A1:Y1 son, en orden exacto, los 25 nombres de columna del CSV `datasets/dataset_nox_gpt_convertidor.csv`. Incrustar sus 15 registros en A2:Y16. A (ciclo) estilo 10; B (nivel), C (timestamp ISO como texto) y Y (observación) estilo 5; D:X numéricos estilo 2. No convertir las incertidumbres declaradas en desviaciones estándar empíricas. Anchos B=14, C=25, Y=30. Unidades permanecen en encabezados.

Columnas añadidas:

|Columna|Encabezado|Contenido filas r=2:16|
|---|---|---|
|Z|NO2 diferencial nmol/mol|`=Tr-Sr` (3)|
|AA|Diferencia frente CSV nmol/mol|`=Zr-Ur` (3)|
|AB|Tolerancia redondeo nmol/mol|valor 0.011 (8)|
|AC|Control identidad|`=IF(ABS(AAr)<=ABr,"OK","REVISAR")` (4)|
|AD|q_NO L/min|`=Gr/1000` (3)|
|AE|NO generado diagnóstico nmol/mol|`=Dr*1000*ADr/(Ir+ADr)` (3)|

Aquí S=lectura NO, T=NOx, U=NO2, G=flujo NO mL/min, I=flujo dilución L/min, D=cilindro µmol/mol. AE ilustra el modelo de metadatos; no reemplaza Q ni lleva un control contra SOL (redondeo y construcción sintética). AC compara AA contra referencia independiente cero implícita en la identidad, no aprobación del GPT. Conservar U como dependiente del ajuste para reproducir SOL, sin sustituirla por Z.

## 4. GPT_Ajustes — A1:K8

A1:K1: `Ciclo`, `b calculado nmol/mol`, `b SOL`, `tol b`, `Control b`, `m calculada`, `m SOL`, `tol m`, `Control m`, `s residual nmol/mol`, `Fuente/alcance`.

A2:A4 valores 1,2,3. Para filas 2,3,4 usar respectivamente intervalos de GPT_Datos 3:6, 8:11, 13:16 (excluir los ceros 2,7,12). Fórmulas exactas primera fila:

- B2 `=INTERCEPT(GPT_Datos!U3:U6,GPT_Datos!R3:R6)`.
- F2 `=SLOPE(GPT_Datos!U3:U6,GPT_Datos!R3:R6)`.
- J2 `=STEYX(GPT_Datos!U3:U6,GPT_Datos!R3:R6)`.
- B3/F3/J3 iguales con 8:11; B4/F4/J4 iguales con 13:16.
- C2:C4 valores 0.4425, 0.1445, 0.0720; D2:D4=0.0001.
- G2:G4 valores 0.97067, 0.97203, 0.97190; H2:H4=0.00001.
- E r=2:4 `=IF(ABS(Br-Cr)<=Dr,"OK","REVISAR")`.
- I r=2:4 `=IF(ABS(Fr-Gr)<=Hr,"OK","REVISAR")`.
- K2:K4 texto `SOL_M6 §2; precisión de referencia ampliada BRIEF §23–26`.

A6:K8: solo A6=`Limitaciones`, K6=`D4: titulación profunda, NO residual ~6 %; reproducir no valida eficiencia real`; A7=`Tendencia`, K7=`No inferir deriva de estas tres pendientes`; A8=`Incertidumbre`, K8=`1-m no es u(eta); s residual no basta para trazabilidad GPT`. Estilo 5. B/F/J estilo 3, C/D/G/H estilo 8, E/I estilo 4.

## 5. Linea — A1:W4

A1:P1 son las 16 columnas originales del CSV `datasets/dataset_nox_linea_muestreo.csv`; filas 2:4 son sus tres registros. A/P textuales (5), B:M valores numéricos (2). N=`cambio_relativo_pct` y O=`criterio_pct` se importan **divididos por 100**, estilos 6; explicitar esta transformación en README. M preserva 0.18/0.43/0.62 sin corregir D6.

Q1:W1: `Residencia calculada s`, `Valor SOL s`, `Tolerancia s`, `Control residencia`, `Cambio calculado`, `Control cambio`, `Decisión didáctica`.

Por r=2:4:
- Qr `=Fr+Gr`; R2:R4 valores 3.01,9.34,10.56; Sr=0.005; Tr `=IF(ABS(Qr-Rr)<=Sr,"OK","REVISAR")`.
- Ur `=Mr/Lr` (7); Vr `=IF(ABS(Ur-Nr)<=0.000001,"OK","REVISAR")` (4). Referencia SOL cambio en N, tolerancia 0.000001 fracción; no reconstruir una cinética física.
- W2 `=IF(N2<=O2,"aceptar_y_vigilar","REVISAR")`.
- W3 `=IF(N3>O3,"reducir_residencia_y_repetir","REVISAR")`.
- W4 `=IF(N4>O4,"invalidar_hasta_corregir","REVISAR")`.

W reproduce decisiones por configuración del SOL, no una regla general que distinga dos grados de exceso. P conserva la evidencia original; W ancho 38, estilo 4. Q estilo 3, R/S estilo 8. Sin aceptar la magnitud física de formación NO2; vínculo documental a Auditoria D6.

## 6. Covarianza — A1:F30

A1:F1: `Magnitud`, `Calculado/entrada`, `Valor SOL`, `Tolerancia`, `Control`, `Unidad / fuente`.

Entradas B2:B9 (2): NOx=205, NO=200, eta=0.97, uNOx=1.2, uNO=1.0, ueta=0.01, k=2, rho=0.70. A2:A9 con esos nombres; B9 no es porcentaje sino coeficiente adimensional. F2:F9 unidades nmol/mol para 2,3,5,6; adimensional para 4,7,8,9. C:E vacías en entradas.

|Fila|A|Fórmula B|C referencia|D tolerancia|
|---:|---|---|---:|---:|
|11|y nmol/mol|`=(B2-B3)/B4`|5.1546|0.00005|
|12|c_NOx|`=1/B4`|1.03093|0.000005|
|13|c_NO|`=-1/B4`|-1.03093|0.000005|
|14|c_eta|`=-(B2-B3)/B4^2`|-5.3141|0.00005|
|15|var canales rho=0|`=(B5^2+B6^2)/B4^2`|2.5933|0.0001|
|16|var eta|`=(B14*B7)^2`|0.00282|0.00001|
|17|uc rho=0|`=SQRT(B15+B16)`|1.611|0.0005|
|18|U rho=0|`=B8*B17`|3.222|0.001|
|20|cov NOx,NO|`=B9*B5*B6`|0.84|0.000001|
|21|término cruzado con signo|`=2*B12*B13*B20`|vacío|vacío|
|22|var canales correlacionados|`=B15+B21`|0.8077|0.0001|
|23|uc rho=0.70|`=SQRT(B22+B16)`|0.900|0.0005|
|24|U rho=0.70|`=B8*B23`|1.800|0.001|

En cada fila con referencia, E r `=IF(ABS(Br-Cr)<=Dr,"OK","REVISAR")`. B fórmulas estilo 3, C/D 8, E 4. F11:F24 texto de unidad pertinente y `SOL_M6 §4`; varianzas en (nmol/mol)^2. E21 queda vacía: no inventar referencia SOL. A26=`Validación rho`; B26 `=IF(ABS(B9)<=1,"OK","REVISAR")`. A27=`Validación eta`; B27 `=IF(B4>0,"OK","REVISAR")`. A28=`Signo covarianza`; F28=`La correlación positiva reduce varianza por coeficientes de signos opuestos`. A29=`Corrección`; F29=`Aplicar eta solo si el software no corrigió ya`. A30=`No combinar`; F30=`Este caso diferencial y los otros presupuestos son alternativas; no sumar totales ni duplicar canal/convertidor`. Filas 28:30 estilo 5.

## 7. Anexo_F — A1:F12

Columnas A:F idénticas a Covarianza. El SOL **no contiene las filas individuales F.4**: no inventarlas ni obtenerlas de otra fuente fuera del alcance. Registrar total adoptado frente a derivados distinguiendo redondeo publicado. Entradas: B2=30.4 (suma publicada, (nmol/mol)^2), B3=5.5 (uc publicado nmol/mol), B4=2 (k), B5=104 (nivel horario nmol/mol, SOL §5), B6=0.106 (W publicado, estilo 6). C:E vacías para 2:6.

- A8=`uc desde suma publicada`; B8 `=SQRT(B2)`; C8=5.5; D8=0.05; E8 `=IF(ABS(B8-C8)<=D8,"OK","REVISAR")`.
- A9=`U usando uc publicado`; B9 `=B4*B3`; C9=11; D9=0.000001; E9 `=IF(ABS(B9-C9)<=D9,"OK","REVISAR")`.
- A10=`W usando uc publicado`; B10 `=B9/B5`; C10=0.106; D10=0.0005; E10 `=IF(ABS(B10-C10)<=D10,"OK","REVISAR")`. B10 estilo 7; C10/D10 estilo 9.
- A11=`Adopción documental`; F11=`Las filas F.4 no reproducen el total 30.4; SOL adopta el publicado. No hay reconciliación aritmética disponible en estas fuentes.`
- A12=`Alcance`; F12=`Anexo informativo; no asigna incertidumbre al equipo propio; 15 % solo en contexto europeo aplicable. No dividir todo por SQRT(7884).`

B8 no alimenta B9: 11.0 y 10.6 % se reproducen usando 5.5 publicado. La diferencia se documenta, no se oculta con redondeo intermedio. F2:F10 indican fuente SOL_M6 §5 y unidades.

## 8. TipoB_NOx — A1:Q24

A1:B1=`Parámetro`,`Valor`; A2=`y nmol/mol`, B2=100; A3=`FS nmol/mol`, B3=200; A4=`k`, B4=2 (entradas). D2:Q4 quedan vacías salvo D2=`Independencia y gl infinito, caso sintético; ppb del SOL usado numéricamente como nmol/mol` (5).

A6:Q6: `Componente`, `Dato`, `Base`, `a o U nmol/mol`, `Divisor`, `c_i`, `u(x_i)`, `u_i(y)`, `Varianza`, `Participación`, `Ranking`, `u_i SOL`, `tol u_i`, `Control u_i`, `p_i SOL`, `tol p_i`, `Control p_i`.

|r|A|B valor|C texto|D fórmula|E divisor|L ref u|O ref p (fracción)|
|---:|---|---:|---|---|---|---:|---:|
|7|Ruido RMS|0.30|normal RMS 60 s|`=B7`|valor 1|0.3000|0.0230|
|8|Deriva cero 24h|1.0|rectangular, absoluto|`=B8`|`=SQRT(3)`|0.5774|0.0851|
|9|Deriva span SUPUESTO|0.015|rectangular, lectura/24h|`=B9*$B$2`|`=SQRT(3)`|0.8660|0.1915|
|10|Linealidad|0.01|rectangular, FS|`=B10*$B$3`|`=SQRT(3)`|1.1547|0.3404|
|11|H2O SUPUESTO|0.60|rectangular, absoluto|`=B11`|`=SQRT(3)`|0.3464|0.0306|
|12|Convertidor SUPUESTO|1.20|rectangular, efecto equivalente|`=B12`|`=SQRT(3)`|0.6928|0.1226|
|13|Certificado SUPUESTO|1.8|normal, expandida|`=B13`|valor 2|0.9000|0.2068|

Por r=7:13: F r valor 1; G r `=Dr/Er`; H r `=ABS(Fr)*Gr`; I r `=Hr^2`; J r `=Ir/$I$15`; K r `=RANK(Ir,$I$7:$I$13,0)`; M r valor 0.00005; N r `=IF(ABS(Hr-Lr)<=Mr,"OK","REVISAR")`; P r valor 0.00005; Q r `=IF(ABS(Jr-Or)<=Pr,"OK","REVISAR")`. Porcentajes B9:B10 estilo 6, J estilo 7, O/P 9; demás entradas 2, fórmulas 3, K 11, controles 4, evidencias 5/8. E fórmulas son azules y E7/E13 amarillas. No ordenar físicamente la tabla: K contiene ranking (7,5,3,1,6,4,2).

A15=`Suma varianzas`; I15 `=SUM(I7:I13)`; J15 `=SUM(J7:J13)`; L15=3.9167; M15=0.00005; N15 `=IF(ABS(I15-L15)<=M15,"OK","REVISAR")`; O15=1; P15=0.000000001; Q15 `=IF(ABS(J15-O15)<=P15,"OK","REVISAR")`.

A17:E17=`Resultado`,`Calculado`,`Valor SOL`,`Tolerancia`,`Control`. Filas:
- A18=`uc nmol/mol`; B18 `=SQRT(I15)`; C18=1.979; D18=0.0005.
- A19=`U nmol/mol`; B19 `=$B$4*B18`; C19=3.958; D19=0.0005.
- A20=`W`; B20 `=B19/$B$2`; C20=0.0396; D20=0.00005 (porcentajes).
- E r=18:20 `=IF(ABS(Br-Cr)<=Dr,"OK","REVISAR")`.
- A22=`Híbrido conceptual`; C22=`u_c²=u_PI²+u_patron²+u_externas_no_cubiertas²; retirar filas ya cubiertas por u_PI`.
- A23=`Nivel`; C23=`A 10 predomina parte aditiva; a 180 la relativa; a 100 ambas. No cuantificar sin u0 y ur justificados.`
- A24=`Causal`; C24=`Respuesta: ruido/linealidad; estabilidad: cero/span; matriz: H2O; conversión: convertidor; referencia: certificado`.

No inventar parámetros u0/ur, ni sumar el presupuesto diferencial o Anexo F. Fuente general SOL_M6_TipoB_NOx §2 pasos 1–8.

## 9. Comparativa — A1:M22

A1:M1: `Modelo`, `Fila`, `Dato`, `Base`, `a o U nmol/mol`, `Divisor`, `u_i nmol/mol`, `Varianza`, `Fuente/condición`, `uc SOL`, `tol uc`, `Control uc`, `Nota`.

Filas 2:6 APNA-370, 7:11 Thermo 42i, 12:16 T200: dimensión A1:M22. Cada bloque tiene exactamente cinco filas en orden reproducibilidad/ruido, cero 24h, span 24h, linealidad, certificado; son cuatro aportes instrumentales más certificado, no cinco más certificado (el texto del SOL tiene un lapsus de conteo).

Entradas C2:C6 = 0.01,0.01,0.01,0.01,1.8; C7:C11 = 0.20,0.40,0.01,0.01,1.8; C12:C16 = 0.10,0.50,0.005,0.01,1.8. D=`FS` en 2:5,9:10,14:15; D=`absoluto` en 7:8,12:13; D=`U certificado` en 6,11,16. E r `=Cr*TipoB_NOx!$B$3` para filas FS, `=Cr` en las demás. F r `=SQRT(3)` para 2:5,8:10,13:15; F7/F12 valores 1; F6/F11/F16 valores 2. G r=2:16 `=Er/Fr`; H r `=Gr^2`. C de base FS estilo 6; otros valores estilo 2. A/B/D/I/M estilo 5. I de cada fila identifica SOL TipoB §5 y el documento allí citado; M2=`Reproducibilidad rectangular APNA, no ruido RMS`; M6/M11/M16=`Certificado común SUPUESTO`; M12/M13/M14=`Límite < usado conservadoramente como cota`. LDL no ingresa en ninguna fila.

A18:M18 repite encabezados de resultados: A=`Modelo`, B=`Suma varianzas`, C=`uc`, D=`U`, E=`W`, J=`uc SOL`, K=`tol uc`, L=`Control uc`, M=`Alcance`; F:I vacías.

- A19:A21 textos APNA-370,42i,T200.
- B19 `=SUM(H2:H6)`; B20 `=SUM(H7:H11)`; B21 `=SUM(H12:H16)`.
- C r=19:21 `=SQRT(Br)`; D r `=TipoB_NOx!$B$4*Cr`; E r `=Dr/TipoB_NOx!$B$2`.
- J19:J21 valores 2.479,1.890,1.603; K19:K21 valor 0.0005; L r `=IF(ABS(Cr-Jr)<=Kr,"OK","REVISAR")`.
- M19:M21=`Comparativa de fichas, no desempeño propio; no sumar modelos`.
- A22=`LDL excluido`; M22=`APNA sensibilidad 0.5 (2sigma) en rango ≤0.2 ppm; LDL de otros modelos es informativo, no u directa`.

Para cachés usar los divisores exactos y no 1.155/0.231/0.289 redondeados. U y W derivados no tienen referencia de control adicional: sus valores SOL están redondeados de forma heterogénea; uc es el control clave independiente requerido. Unidades nmol/mol, porcentajes como fracción. A ancho 20, B 28, I/M 60.

## 10. Auditoria — A1:G13

Todas las celdas son evidencia textual estilo 5, encabezado 1. No poner un OK numérico en esta hoja: los riesgos no desaparecen por cuadrar cifras. Columnas: `ID`, `Fuente`, `Hallazgo`, `Impacto`, `Decisión de reproducción`, `Acción requerida`, `Estado`. Estados valores `REVISAR` (estilo 4 con condicional naranja), no fórmulas.

|Fila / ID|Fuente y hallazgo|Impacto / decisión / acción (D/E/F)|
|---|---|---|
|2 D4|SOL_M6 §2; metadata: NO residual ~6 %|Pendientes no validan eficiencia operativa / conservar GPT original solo como reproducción / usar protocolo E04 corregido, regresión y trazabilidad|
|3 D6|SOL_M6 §3; metadata: 0.18/0.43/0.62 subestimados 70–100×|No inferir formación física / mantener decisiones didácticas / para cinética usar E07; cifras recalculadas documentadas 18.45/42.43/45.13, no sustituidas|
|4 F4|SOL_M6 §5: filas F.4 no suman 30.4|Total adoptado, no reconciliado / conservar 30.4 y uc 5.5 publicados / revisar tabla normativa antes de uso operativo; filas no disponibles en SOL|
|5 APNA_PERIODOS|TipoB §2 paso 5 vs §5: 1 % FS semana/mes frente a ±1 % FS/día y ±2 % FS/semana|Contradicción documental / reproducir caso y comparativa por separado / verificar versión/manual y condiciones, no convertir periodo por etiqueta|
|6 SPAN|TipoB §2: 1.5 % lectura/24h SUPUESTO|Base/periodo no respaldados / conservar 1.5 nmol/mol / reemplazar por historial span del sistema real|
|7 H2O|TipoB §2: 0.60 ejemplo EN sin validación local|Matriz no caracterizada / mantener rectangular / ensayo de interferencia en matriz real, separar reproducibilidad|
|8 CONVERTIDOR|TipoB §2: ±1.20 efecto equivalente supuesto|No es u(eta) ni spec local / mantener rectangular / GPT eficiencia/selectividad/estabilidad y comprobar firmware|
|9 GAS|TipoB §2: U=1.8,k=2 supuesto|Trazabilidad no demostrada / mantener conversión u=0.90 / certificado real vigente E14 con alcance y cobertura|
|10 D5|Metadata GPT: impureza 0.40 mal dimensionada como cilindro|No usar como certificado / conservar CSV, no propagar ese campo / obtener certificado y unidades; 1 % de planificación no es dato operativo|
|11 DOBLE_CONTEO|SOL_M6 §§1,4,5 y TipoB §2|Corrección doble y suma de presupuestos alternativos / no combinar totales / delimitar cobertura; híbrido retira aportes ya incluidos en u_PI|
|12 DOCUMENTAL|SOL_M6 §8 y TipoB §1|APOA-370 es O3, no NOx / excluir cifras APOA / verificar que APNA corresponde al equipo instalado; reproducibilidad APNA no equivale a ruido RMS|
|13 ALCANCE|SOL_M6 §5 y metadata|2 % didáctico; 15 % europeo contextual; promedio anual no reduce todo por raíz de horas / conservar alcance / validar normativa vigente y componentes aleatorios antes de uso|

Cada fila tiene siete celdas: B=fuente, C=hallazgo indicado antes de la barra, D/E/F las tres cláusulas separadas por `/`, G=`REVISAR`. Para fila 5 conservar literalmente ambas declaraciones contradictorias sin decidir cuál reemplaza al SOL. Riesgo M5 §7 del BRIEF no aplica a este libro y no se transfiere. A ancho 22, B 45, C:F 65, G 16.

## 11. README — A1:B19

A1=`Tema`, B1=`Instrucción / alcance`. A2:B19 textos estilo 5; A ancho 30, B 110:

2. Propósito: reproducir SOL_M6 y SOL_M6_TipoB_NOx sin corregir sus entradas.
3. Fuentes: rutas exactas de ambos SOL, BRIEF y metadata NOx.
4. Datos: rutas exactas de los dos CSV, 15 registros GPT y tres de línea, semilla 20260819, sintéticos.
5. Navegación: GPT_Datos → GPT_Ajustes; Linea; Covarianza; Anexo_F; TipoB_NOx; Comparativa; Auditoria.
6. Unidades: nmol/mol para fracción molar; cilindro GPT µmol/mol; qNO mL/min a L/min /1000; en TipoB ppb del SOL se usa numéricamente como nmol/mol, sin afirmar conversión a masa.
7. Porcentajes: fracciones; importación N/O de Linea divide % CSV entre 100; W=U/y y participación=varianza/total.
8. Colores: amarillo entrada, azul fórmula, verde control, gris evidencia/SOL; REVISAR visible con fondo naranja.
9. Controles: referencia independiente y tolerancia absoluta por redondeo; OK no significa conformidad, calibración ni calidad de fuente.
10. Recálculo: fórmulas reales y cachés; cálculo automático forzado al abrir; no redondear intermediarios.
11. GPT: ceros conservados en datos y excluidos del ajuste; usar U del CSV, no diferencia recalculada; D4 impide uso operativo.
12. Línea: decisiones y formación son didácticas con D6; no predicción cinética ni límite universal.
13. Covarianza: rho=0.70 supuesto del caso, justificar con datos reales; eta solo si no incorporada por firmware.
14. Anexo F: total publicado adoptado; filas individuales ausentes de fuentes; uc publicado usado para U/W; no inventar reconciliación.
15. Tipo B: independencia, c_i=1, gl infinito, k=2; cuatro filas SUPUESTO; ranking no valida entradas.
16. Comparativa: cuatro filas instrumentales + certificado, LDL excluido, reproducibilidad APNA ≠ ruido RMS; no sumar modelos ni totales O3/NOx.
17. Reemplazos: deriva span por historial; convertidor por GPT E04; certificado por E14. H2O requiere validación local; ruido/QC E03 y cero E08 son opciones adicionales. Retirar contribuciones cubiertas por u_PI.
18. Limitaciones: Auditoria enumera D4/D6/F4/APNA periodos, D5 y otros riesgos; validación normativa y equipo instalado pendiente.
19. Implementación: biblioteca estándar zipfile/XML, inlineStr, fórmulas y cachés, fullCalcOnLoad; sin enlaces externos, macros ni hojas ocultas.

## 12. Comprobaciones exigidas al implementador

1. Validar ZIP/XML, nueve hojas y dimensiones exactas (Comparativa A1:M22), nombres y tipos de celda; sin constantes encubiertas como fórmulas.
2. Reproducir cachés por regresión OLS exacta, varianzas y fórmulas descritas. Controles numéricos deben dar OK en datos de origen; Auditoria permanece REVISAR. La tolerancia del diferencial CSV admite discrepancias de 0.01 por redondeo.
3. Verificar referencias y fórmulas al menos en primera/última fila de cada bloque y ausencia de cero en regresiones. Nunca autocorregir fuentes si un control falla: informar resultado y discrepancia.
4. Verificar uc TipoB ~1.979, U~3.958, suma ~3.9167; participación total 1; ranking 7/5/3/1/6/4/2; comparativa ~2.479/1.890/1.603; covarianza reduce uc ~1.611 a ~0.900.
5. Si se dispone de motor Excel/LibreOffice, recalcular una copia y comparar con cachés; si no, declarar que esa comprobación no se ejecutó. No alterar referencias para forzar OK.
