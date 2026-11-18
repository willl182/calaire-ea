# Diseño implementable — memoria de cálculo M5

## 1. Contrato de implementación

Único producto de este diseño: `memoria_calculo_M5.xlsx`; no modificar SOL ni CSV. Fuentes leídas: `modulos/soluciones/SOL_M5.md` (incluido §7), `datasets/dataset_verificacion_multipunto.csv`, `datasets/dataset_metadata.md` y `_orquestacion/BRIEF.md`. Se inspeccionaron con `unzip -p` estilos, libro y primera hoja de M4 y estilos de M3. Se conserva de M4 la estructura de tablas, congelación y ausencia de cuadrícula; se aplica el código cromático obligatorio de M3, no los colores de entrada de M4.

Orden y nombres exactos de hojas:
1. `Parametros` A1:D23
2. `Datos` A1:Z25
3. `Ciclos` A1:V4
4. `Estabilidad` A1:F12
5. `Global` A1:F8
6. `Niveles_EN` A1:K8
7. `GUM_H3` A1:O3
8. `Contrastes` A1:F18
9. `Conformidad` A1:H10
10. `Cobertura` A1:E5
11. `Auditoria` A1:F11
12. `README` A1:B16

No hay celdas combinadas ni gráficos. Celdas no especificadas: vacías, sin fórmulas. Primera fila siempre encabezado. Fórmulas abajo escritas con `=` para lectura humana: dentro de `<f>` se elimina únicamente el `=` inicial. Funciones inglesas y separador coma, independientemente de la localización de Excel. No usar matrices dinámicas, macros, vínculos externos ni funciones `_xlfn`. Texto en inlineStr. Toda fórmula lleva caché calculada en Python a precisión completa; resultado de texto con `t="str"` y `<v>OK</v>` u otro texto; números sin `t` o `t="n"`. XML escapado, especialmente `<`, `>` y `&`. `calcMode="auto" fullCalcOnLoad="1" forceFullCalc="1"`. No calcular caches a partir de valores SOL redondeados.

Una plantilla de fila con índice `r` es una regla de expansión exacta: sustituir r por cada entero del intervalo indicado, manteniendo todos los `$`. No escribir literalmente r en Excel. Referencias a hojas se usan exactamente como aquí. Las entradas numéricas son valores, nunca fórmulas constantes. Las referencias SOL son valores independientes y no apuntan al resultado calculado. Un control de reproducción no es un criterio metrológico de aceptación.

## 2. Estilos y disposición

IDs siguientes son los índices cero-based de `cellXfs` del nuevo libro, no índices heredados de M3/M4. Fuente Calibri 11, texto `FF1F1F1F`, bordes finos `FFD9E1F2`, alineación vertical centrada. Todos los textos tienen wrapText. Encabezados altura 34; filas de cálculo 24; filas de texto 64 (README 76). Congelar A2 en cada hoja (`ySplit=1`, `topLeftCell=A2`); `showGridLines=0`. Filtro solo en Datos A1:Z25 y Auditoria A1:F11.

| ID | Uso | Fondo ARGB | Formato |
|---:|---|---|---|
|0|Etiqueta/texto general|FFFFFFFF|General|
|1|Encabezado, negrita blanca y centrado|FF1F4E78|General|
|2|Entrada numérica|FFFFF2CC|0.000000|
|3|Fórmula numérica|FFD9EAF7|0.000000|
|4|Control/decisión textual, negrita|FFE2F0D9|General|
|5|Evidencia, fuente y referencia SOL numérica/textual|FFE7E6E6|General|
|6|Entrada porcentual|FFFFF2CC|0.0000%|
|7|Fórmula porcentual|FFD9EAF7|0.0000%|
|8|Referencia SOL porcentual|FFE7E6E6|0.0000%|
|9|Entrada entera|FFFFF2CC|0|
|10|Fórmula entera|FFD9EAF7|0|
|11|Fórmula textual no decisoria|FFD9EAF7|General|
|12|Fórmula numérica de alta precisión|FFD9EAF7|0.000000000|

Formato condicional de todas las celdas de control: si texto igual a `REVISAR` o `NO CONFORME`, fondo `FFFCE4D6` y texto `FF9C0006`; no depender solo del color. Verde significa control, no certificación de trazabilidad.

Anchos: Datos A=25, B=9, C=16, D:I=16, J:P=18, Q=13, R:Z=18. Ciclos A=9, B:D=18, E=18, F:G=24, H:R=18, S:V=13. Tablas largas de controles: A=36, B:E=19, F=70. Parametros A=32, B=20, C=22, D=78. Niveles_EN A:B=12, C:I=20, J=18, K=60. GUM_H3 A=20, B:N=19, O=70. Conformidad A=42, B:D=20, E:F=16, G=22, H=70. Cobertura A:B=30, C:D=70, E=28. Auditoria A=18, B=65, C=65, D=75, E=24, F=60. README A=28, B=115.

## 3. Hoja Parametros

Encabezados A:D: Parámetro | Valor de entrada | Unidad | Fuente / alcance. A, C, D son valores textuales, estilo 5; B entradas estilo 2 salvo porcentajes/enteros indicados. Filas y valores B:

|Fila|A|B (valor)|C|D|
|---:|---|---:|---|---|
|2|m_cert|1.003|1|SOL §1; certificado simulado|
|3|b_cert|-0.4|nmol/mol|SOL §1|
|4|U_constante|0.5|nmol/mol|SOL §1|
|5|U_proporcional|0.01|fracción|SOL §1; estilo 6|
|6|k_cert|2|1|SOL §1; estilo 9|
|7|Umbral_X|50|nmol/mol|SOL §1|
|8|Límite_absoluto|1.5|nmol/mol|SOL §1|
|9|Límite_relativo|0.031|fracción|SOL §1; estilo 6|
|10|m_mínimo|0.97|1|SOL §1|
|11|m_máximo|1.03|1|SOL §1|
|12|b_mínimo|-3|nmol/mol|SOL §1|
|13|b_máximo|3|nmol/mol|SOL §1|
|14|Límite_s_m|0.0075|1|SOL §1; estricto menor|
|15|Límite_s_b|1|nmol/mol|SOL §1; estricto menor|
|16|t_evaluación|120|nmol/mol|SOL §7|
|17|Curvatura_inyectada|-0.0000185|(nmol/mol)^-1|SOL paso 6; metadata|
|18|m_base|0.995|1|metadata|
|19|offset_base|0.30|nmol/mol|metadata|
|20|deriva_cero|0.15|nmol/mol por ciclo|metadata|
|21|deriva_pendiente|0.0008|por ciclo|metadata|
|22|ruido_RMS|0.25|nmol/mol|metadata|
|23|ruido_proporcional|0.0015|fracción|metadata; estilo 6|

## 4. Hoja Datos

A:I reproducen las nueve columnas CSV en su orden original: timestamp, ciclo, punto, nivel_nominal, lectura_ref, lectura_uut, T_celda_K, P_celda_kPa, flujo_L_min. Fila Excel = número de registro CSV + 1 (sin contar cabecera): 24 registros en filas 2:25. No ordenar por nominal: conservar orden ciclo/cero_pre/niveles/cero_post. A,C estilo 5; B,D estilo 9; E:I estilo 2. Se leen del CSV, no se transcriben ni regeneran.

Columnas derivadas y fórmula de fila 2 (extender a 25 salvo S:T):

|Col|Encabezado|Fórmula exacta en fila 2|Estilo|
|---|---|---|---:|
|J|X corregido|`=(E2-Parametros!$B$3)/Parametros!$B$2`|3|
|K|d UUT-X|`=F2-J2`|3|
|L|d relativo|`=IF(J2>Parametros!$B$7,K2/J2,"")`|7|
|M|abs(d)|`=ABS(K2)`|3|
|N|abs(d) relativo|`=IF(J2>Parametros!$B$7,ABS(L2),"")`|7|
|O|abs(d) tramo bajo|`=IF(J2<=Parametros!$B$7,M2,"")`|3|
|P|U certificado|`=Parametros!$B$4+Parametros!$B$5*J2`|3|
|Q|Cumple punto|`=IF(J2<=Parametros!$B$7,IF(M2<=Parametros!$B$8,"OK","REVISAR"),IF(N2<=Parametros!$B$9,"OK","REVISAR"))`|4|
|R|u certificado|`=P2/Parametros!$B$6`|3|
|S|UUT predicho ciclo|ver abajo|3|
|T|residuo ciclo|`=F2-S2`|3|
|U|abs(residuo ciclo)|`=ABS(T2)`|3|
|V|UUT predicho global|`=Global!$B$3+Global!$B$2*J2`|3|
|W|residuo global|`=F2-V2`|3|
|X|abs(residuo global)|`=ABS(W2)`|3|
|Y|theta origen cero|`=J2-GUM_H3!$B$2`|3|
|Z|theta origen centrado|`=J2-GUM_H3!$B$3`|3|

S2 `=Ciclos!$C$2+Ciclos!$B$2*J2`, copiar a S9. S10 `=Ciclos!$C$3+Ciclos!$B$3*J10`, copiar a S17. S18 `=Ciclos!$C$4+Ciclos!$B$4*J18`, copiar a S25. No circularidad: los coeficientes se ajustan exclusivamente con F y J, nunca con S o T. Porcentajes de cero/tramo bajo son cadena vacía, no cero. No multiplicar por 100 los valores almacenados.

## 5. Hoja Ciclos

Cabeceras A:V: Ciclo | m | b | s_res | Máx abs(e) | Punto máx e | Punto máx d | Máx abs(d) | Cero previo | Cero posterior | Cambio cero | SSE | s_res explícito | Valor SOL m | Valor SOL b | Valor SOL s | Valor SOL máx e | Valor SOL máx d | Control m | Control b | Control s | Control máximos.

Filas 2,3,4: A=1,2,3 (valor). Bloques Datos respectivos 2:9, 10:17, 18:25. A estilo 9; B:E,H:M fórmulas estilo 3; F:G estilo 11; N:R estilo 5; S:V estilo 4. Fórmulas fila 2, expandir a filas 3 y 4 cambiando el bloque completo y la fila local:

- B2 `=SLOPE(Datos!F2:F9,Datos!J2:J9)`
- C2 `=INTERCEPT(Datos!F2:F9,Datos!J2:J9)`
- D2 `=STEYX(Datos!F2:F9,Datos!J2:J9)`
- E2 `=MAX(Datos!U2:U9)`
- F2 `=INDEX(Datos!C2:C9,MATCH(E2,Datos!U2:U9,0))&" "&INDEX(Datos!D2:D9,MATCH(E2,Datos!U2:U9,0))`
- G2 `=INDEX(Datos!C2:C9,MATCH(H2,Datos!M2:M9,0))&" "&INDEX(Datos!D2:D9,MATCH(H2,Datos!M2:M9,0))`
- H2 `=MAX(Datos!M2:M9)`
- I2 `=Datos!F2`; J2 `=Datos!F9`; K2 `=J2-I2`
- L2 `=SUMSQ(Datos!T2:T9)`
- M2 `=SQRT(L2/(COUNT(Datos!F2:F9)-2))`
- S2 `=IF(ABS(B2-N2)<=0.0000005,"OK","REVISAR")`
- T2 `=IF(ABS(C2-O2)<=0.0000005,"OK","REVISAR")`
- U2 `=IF(AND(ABS(D2-P2)<=0.0000015,ABS(M2-D2)<=0.0000000001),"OK","REVISAR")`
- V2 `=IF(AND(ABS(E2-Q2)<=0.0000005,ABS(H2-R2)<=0.0000005),"OK","REVISAR")`

I3/J3 apuntan a Datos F10/F17; I4/J4 F18/F25. En igualdad de máximos MATCH elige el primero.

|Fila|N: Valor SOL m|O: Valor SOL b|P: Valor SOL s|Q: Valor SOL máx e|R: Valor SOL máx d|
|---:|---:|---:|---:|---:|---:|
|2|0.991209|0.593923|0.368146|0.627464|1.361675|
|3|0.995917|0.206211|0.360195|0.688215|0.609402|
|4|0.992973|0.856651|0.522569|0.931952|1.129671|

Fuente de N:R: SOL §2 paso 3. Tolerancia de s 1.5e-6 permite la discrepancia de último dígito BRIEF 0.522570 / SOL 0.522569, sin cambiar ninguna fuente. Máximos esperados F2:F4: `nivel 140`, `nivel 70`, `cero_post 0`; G2:G4: `nivel 180`, `nivel 70`, `cero_pre 0`.

## 6. Tablas de reproducción: Estabilidad, Global y Contrastes

En estas tres hojas A:F = Magnitud | Calculado | Valor SOL | Tolerancia absoluta | Control | Fuente / alcance. A,F texto estilo 5; B fórmula estilo 3 salvo indicación; C referencia independiente estilo 5; D entrada estilo 2; E estilo 4. Para toda fila r ocupada: E_r `=IF(ABS(B_r-C_r)<=D_r,"OK","REVISAR")` (sustituir los subíndices por referencias normales, por ejemplo E2 `=IF(ABS(B2-C2)<=D2,"OK","REVISAR")`). Todas las cifras C y D de las tablas siguientes son valores, no fórmulas. Fuentes F como se indica.

### Estabilidad A1:F12 — SOL §2 paso 5

|r|A|B fórmula|C|D|
|---:|---|---|---:|---:|
|2|Media m|`=AVERAGE(Ciclos!B2:B4)`|0.993366226|0.000000001|
|3|s_m muestral|`=STDEV(Ciclos!B2:B4)`|0.002378|0.0000005|
|4|Media b|`=AVERAGE(Ciclos!C2:C4)`|0.552261190|0.000000001|
|5|s_b muestral|`=STDEV(Ciclos!C2:C4)`|0.327215|0.0000005|
|6|m2-m1|`=Ciclos!B3-Ciclos!B2`|0.004708|0.0000005|
|7|m3-m2|`=Ciclos!B4-Ciclos!B3`|-0.002943|0.0000005|
|8|b2-b1|`=Ciclos!C3-Ciclos!C2`|-0.387712|0.0000005|
|9|b3-b2|`=Ciclos!C4-Ciclos!C3`|0.650440|0.0000005|
|10|Cero post-pre ciclo 1|`=Ciclos!K2`|-0.03|0.000000001|
|11|Cero post-pre ciclo 2|`=Ciclos!K3`|0.17|0.000000001|
|12|Cero post-pre ciclo 3|`=Ciclos!K4`|-0.63|0.000000001|

### Global A1:F8 — SOL §2 paso 4 y §7, diagnóstico opcional

|r|A|B fórmula|C|D|
|---:|---|---|---:|---:|
|2|m global|`=SLOPE(Datos!F2:F25,Datos!J2:J25)`|0.993370|0.0000005|
|3|b global|`=INTERCEPT(Datos!F2:F25,Datos!J2:J25)`|0.552141|0.0000005|
|4|s global|`=STEYX(Datos!F2:F25,Datos!J2:J25)`|0.453232|0.0000005|
|5|Máx abs e global|`=MAX(Datos!X2:X25)`|0.737749|0.0000005|
|6|n individual|`=COUNT(Datos!J2:J25)`|24|0|
|7|X media|`=AVERAGE(Datos!J2:J25)`|68.717597|0.0000005|
|8|s² global|`=SUMSQ(Datos!W2:W25)/(B6-2)`|0.205419|0.0000005|

B6 estilo 10; B7 y B8 estilo 12. No usar siete medias para estimar B2:B4.

### Contrastes A1:F18 — ejemplos SOL §2 y resultados §7

|r|A|B fórmula|C|D|F fuente|
|---:|---|---|---:|---:|---|
|2|X ciclo1 nominal20|`=Datos!J3`|20.069791|0.0000005|§2 paso 1|
|3|d ciclo1 nominal20|`=Datos!K3`|0.370209|0.0000005|§2 paso 1|
|4|U ciclo1 nominal20|`=Datos!P3`|0.700698|0.0000005|§2 paso 1|
|5|X ciclo1 nominal180|`=Datos!J8`|179.441675|0.0000005|§2 paso 1|
|6|d ciclo1 nominal180|`=Datos!K8`|-1.361675|0.0000005|§2 paso 1|
|7|abs relativo ciclo1 nominal180|`=Datos!N8`|0.00758840|0.000000005|§2 paso 1; B estilo7 C estilo8|
|8|Predicción ciclo1 nominal140|`=Datos!S7`|138.572535881|0.000000002|§2 paso 3|
|9|Residuo ciclo1 nominal140|`=Datos!T7`|0.627464119|0.000000002|§2 paso 3|
|10|Predicción ciclo2 nominal70|`=Datos!S13`|69.721785|0.0000005|§2 paso 3|
|11|Residuo ciclo3 cero_post|`=Datos!T25`|-0.931952125|0.000000002|§2 paso 3|
|12|Curvatura teórica a180|`=Parametros!B17*180^2`|-0.5994|0.000000001|§2 paso 6; 180 es coordenada fija de evaluación|
|13|u GUM origen cero|`=GUM_H3!N2`|0.119879|0.0000005|§7|
|14|u GUM centrado|`=GUM_H3!N3`|0.119879|0.0000005|§7|
|15|r máximo EN fracción|`=MAX(Niveles_EN!I2:I8)`|0.00235886767|0.00000000001|§7; B estilo7 C estilo8|
|16|u EN a120|`=B15*Parametros!B16/SQRT(3)`|0.163427|0.0000005|§7; no sumar a u GUM|
|17|X medio nominal70|`=Niveles_EN!C5`|69.980060|0.0000005|§7|
|18|Residuo medio nominal70|`=Niveles_EN!F5`|0.165074|0.0000005|§7|

## 7. Hoja Niveles_EN A1:K8

Cabeceras: A Nominal | B n | C X media | D UUT media | E Predicción media | F Residuo medio | G Valor SOL residuo | H Control residuo | I abs relativo positivo | J Tolerancia | K Alcance.

A2:A8 valores 0,20,40,70,100,140,180 (estilo 9). G2:G8 valores independientes −0.0880, −0.0430, 0.0437, 0.1651, 0.0602, 0.2241, −0.2742 (SOL §2 paso4, estilo5). J2:J8=0.00005 (valor estilo2). K2:K8 texto estilo5: `SOL §7; adaptación demostrativa, no test EN conforme`. H estilo4, I estilo7, B estilo10, C:F estilo3.

Fórmulas en fila 2, copiar hasta fila 8:
- B2 `=COUNTIF(Datos!$D$2:$D$25,A2)`
- C2 `=SUMIF(Datos!$D$2:$D$25,A2,Datos!$J$2:$J$25)/B2`
- D2 `=SUMIF(Datos!$D$2:$D$25,A2,Datos!$F$2:$F$25)/B2`
- E2 `=Global!$B$3+Global!$B$2*C2`
- F2 `=D2-E2`
- H2 `=IF(ABS(F2-G2)<=J2,"OK","REVISAR")`
- I2 `=IF(A2>0,ABS(F2/C2),"")`

B2 esperado 6; B3:B8 esperado 3. La media en cero combina ambos ceros de cada ciclo. El ajuste de E usa las 24 observaciones; C y D son agrupaciones posteriores. I no es el sesgo d/X de Datos. El máximo relativo EN no participa en la decisión binaria del enunciado.

## 8. Hoja GUM_H3 A1:O3

Cabeceras: A Parametrización | B t0 | C n | D suma theta | E suma theta² | F D | G s² | H u(y1) | I u(y2) | J r | K delta_t | L término cruzado | M varianza recta media | N u recta media | O Alcance.

A2 valor `Origen cero`; B2 valor 0 (estilo2). A3 valor `Origen centrado`; B3 fórmula `=Global!B7` estilo3. O2:O3 texto estilo5 `SOL §7; OLS con X fijo, residuos independientes e igual varianza; excluye patrón y lectura individual`. Otras fórmulas estilo12, salvo C estilo10. Fórmulas fila2:

- C2 `=Global!B6`
- D2 `=SUM(Datos!Y2:Y25)`
- E2 `=SUMSQ(Datos!Y2:Y25)`
- F2 `=C2*E2-D2^2`
- G2 `=Global!B8`
- H2 `=SQRT(G2*E2/F2)`
- I2 `=SQRT(C2*G2/F2)`
- J2 `=-D2/SQRT(C2*E2)`
- K2 `=Parametros!$B$16-B2`
- L2 `=2*K2*J2*H2*I2`
- M2 `=H2^2+K2^2*I2^2+L2`
- N2 `=SQRT(M2)`

Fila3: mismas fórmulas con referencias locales de fila3 y fuentes Global sin cambio; D3 `=SUM(Datos!Z2:Z25)`, E3 `=SUMSQ(Datos!Z2:Z25)`. Referencias Datos permanecen filas2:25, no desplazarlas. Residuo numérico de centrado cercano a cero se conserva, no imponer r=0.

Controles de H.3 se alojan en Auditoria fila10 y Contrastes13:14, con referencias independientes. Valores SOL adicionales para Auditoria10: F2/F3=2230917.8235 ±0.0001; H2=0.137820 ±0.0000005; H3=0.092516 ±0.0000005; I2/I3=0.00148657 ±0.000000005; J2=−0.741207 ±0.0000005; J3=0 ±1e−12; L2=−0.0364459 ±0.00000005; L3=0 ±1e−12. Estas son tolerancias de reproducción y redondeo, no incertidumbres.

## 9. Hoja Conformidad A1:H10

A:H = Requisito | Observado | Límite inferior | Límite superior | Decisión | Control SOL | Valor SOL | Fuente / alcance.

A,H valores texto estilo5; B fórmulas estilo3 excepto porcentaje fila3 estilo7; C:D entradas estilo2 (D3 estilo6); E:F fórmulas estilo4; G referencias independientes estilo5. No se usa tolerancia numérica para decisiones textuales: igualdad exacta con G. Filas 2:7 G=`OK`; G8=`CONFORME`. F_r `=IF(E_r=G_r,"OK","REVISAR")` para r2:8.

|Fila|A|B fórmula|C valor|D valor|E fórmula|
|---:|---|---|---|---|---|
|2|Puntos X<=50|`=MAX(Datos!O2:O25)`|vacío|1.5|`=IF(B2<=Parametros!B8,"OK","REVISAR")`|
|3|Puntos X>50|`=MAX(Datos!N2:N25)`|vacío|0.031|`=IF(B3<=Parametros!B9,"OK","REVISAR")`|
|4|Pendientes por ciclo|`=MIN(Ciclos!B2:B4)`|0.97|1.03|`=IF(AND(MIN(Ciclos!B2:B4)>=Parametros!B10,MAX(Ciclos!B2:B4)<=Parametros!B11),"OK","REVISAR")`|
|5|Interceptos por ciclo|`=MIN(Ciclos!C2:C4)`|-3|3|`=IF(AND(MIN(Ciclos!C2:C4)>=Parametros!B12,MAX(Ciclos!C2:C4)<=Parametros!B13),"OK","REVISAR")`|
|6|s pendientes, estricto|`=Estabilidad!B3`|vacío|0.0075|`=IF(B6<Parametros!B14,"OK","REVISAR")`|
|7|s interceptos, estricto|`=Estabilidad!B5`|vacío|1|`=IF(B7<Parametros!B15,"OK","REVISAR")`|
|8|Decisión binaria|vacío|vacío|vacío|`=IF(AND(COUNTIF(E2:E7,"OK")=6,COUNTIF(Datos!Q2:Q25,"OK")=24),"CONFORME","NO CONFORME")`|

C:D son evidencia congelada de límites originales del SOL, no segunda configuración: H2:H7 `SOL §1 y §2 paso8; límites activos en Parametros`. H4/H5 añadir `B muestra mínimo; decisión comprueba mínimo y máximo`. Auditoria9 comprueba concordancia de límites. No sumarle U a ningún límite.

Fila9 A=`Máximo bajo: reproducción SOL`; B `=B2`; G valor1.129671; D valor0.0000005; F9 `=IF(ABS(B9-G9)<=D9,"OK","REVISAR")`; H=`SOL §2 paso8; D es tolerancia, no límite`. C,E vacías.
Fila10 A=`Máximo alto: reproducción SOL`; B `=B3` estilo7; G valor0.00873963 estilo8; D valor0.000000005; F10 `=IF(ABS(B10-G10)<=D10,"OK","REVISAR")`; H igual fuente. C,E vacías.

H8: `SOL §4: conservar estado encontrado. Revisar extremo alto, estabilización, aire cero, fugas, tubería, flujo, presión, temperatura y aplicación del certificado antes de ajustar. No prueba ausencia de deriva histórica.`

## 10. Hoja Cobertura A1:E5

Cabeceras: Dato | Fuente que cuantifica | Qué cubre | Qué no cubre | Advertencia. Todas las celdas de cuerpo son valores textuales estilo5. Filas2:5:

- 2: Residuos dentro de ciclo | Regresión OLS por ciclo | Dispersión y falta de ajuste local bajo puntos/condiciones ensayados | Incertidumbre del patrón, estabilidad de meses, montaje futuro | SOL §2 paso7; no sumar solapamientos.
- 3: Variación entre ciclos | Tres ciclos independientes | Estabilidad corta durante verificación | Deriva histórica entre meses, otros operadores/equipos | SOL §2 paso7; no sumar solapamientos.
- 4: Certificado | Calibración superior simulada | Valor corregido X y U(X) declarada | Pérdidas o montaje local salvo declaración explícita | SOL §2 paso7; patrón no incluido automáticamente en OLS.
- 5: Ceros pre/post | Verificación actual | Cambio aditivo corto y estabilidad dentro del ciclo | Pendiente, interferencias y deriva histórica completa | SOL §2 paso7; sin límite de rechazo adicional.

## 11. Hoja Auditoria A1:F11

A:F = ID | Riesgo / comprobación | Evidencia / referencia independiente | Tratamiento / alcance | Estado | Fuente. A:D,F valores estilo5 salvo detalle siguiente; E estilo4. Riesgos documentales E2:E6 son valores `REVISAR` deliberados y no alteran Conformidad. Los controles técnicos E7:E11 son fórmulas. No ocultar advertencias para obtener una hoja completamente verde.

|Fila|A|B|C|D|E|F|
|---:|---|---|---|---|---|---|
|2|M5-24-vs-7|Riesgo BRIEF: 24 observaciones vs siete medias|SOL §7 leído distingue expresamente ajuste individual n=24 de agrupación posterior en siete niveles|Conservar ambos; no afirmar contradicción actual. Riesgo mitigado por Global n=24 y Niveles_EN n=6/3. No ajustar sobre medias.|REVISAR|BRIEF riesgos; SOL §7|
|3|D7|CSV etiqueta ppb|Equivalencia numérica ppb=nmol/mol para fracción molar|Mostrar nmol/mol sin transformar números; conservar cabeceras CSV|REVISAR|dataset_metadata.md D7|
|4|D8|Dataset enteramente conforme|No ejercita rechazo con datos iniciales|No fabricar observaciones ni regenerar CSV; rama NO CONFORME implementada|REVISAR|dataset_metadata.md D8|
|5|OLS-EN|Alcance de GUM y adaptación EN|X tratado fijo; tres réplicas positivas, referencias ligeramente diferentes; EN exige al menos cinco|No test EN conforme; no sumar u EN y u GUM como mismo efecto; patrón y lectura individual excluidos|REVISAR|SOL §7|
|6|REDONDEO|s residual ciclo3 difiere en último dígito|SOL 0.522569; BRIEF 0.522570|Referencia operativa SOL; tolerancia 1.5e-6; no corregir fuente|REVISAR|SOL §2 paso3; BRIEF|
|7|ESTRUCTURA|Integridad de filas/ciclos/ceros|24 filas, ocho por ciclo y un cero de cada tipo por ciclo|La validación del generador debe además comprobar la secuencia nominal completa|fórmula abajo|CSV; SOL §1|
|8|REPRODUCCION|Controles numéricos independientes|Se espera OK en todas las tablas de reproducción|No confundir con conformidad metrológica|fórmula abajo|SOL completo|
|9|LIMITES|Coherencia límites visibles y activos|Límites de Conformidad copiados del SOL|Si Parametros cambia, advertir diferencia frente al ejercicio|fórmula abajo|SOL §1|
|10|GUM-H3|Parámetros y covarianza H.3|D=2230917.8235; u1=0.137820/0.092516; u2=0.00148657; r=-0.741207/0; cruzado=-0.0364459/0|Tolerancias detalladas en §8 del diseño; invariancia de u recta al centrar|fórmula abajo|SOL §7|
|11|EN-GRUPOS|Agrupación sin cambiar ajuste|Cero n=6; positivos n=3; ajuste n=24|Se mantiene solo adaptación demostrativa|fórmula abajo|SOL §7|

E7:
`=IF(AND(COUNTA(Datos!A2:A25)=24,COUNTIF(Datos!B2:B25,1)=8,COUNTIF(Datos!B2:B25,2)=8,COUNTIF(Datos!B2:B25,3)=8,COUNTIFS(Datos!B2:B25,1,Datos!C2:C25,"cero_pre")=1,COUNTIFS(Datos!B2:B25,1,Datos!C2:C25,"cero_post")=1,COUNTIFS(Datos!B2:B25,2,Datos!C2:C25,"cero_pre")=1,COUNTIFS(Datos!B2:B25,2,Datos!C2:C25,"cero_post")=1,COUNTIFS(Datos!B2:B25,3,Datos!C2:C25,"cero_pre")=1,COUNTIFS(Datos!B2:B25,3,Datos!C2:C25,"cero_post")=1),"OK","REVISAR")`

E8:
`=IF(AND(COUNTIF(Ciclos!S2:V4,"OK")=12,COUNTIF(Estabilidad!E2:E12,"OK")=11,COUNTIF(Global!E2:E8,"OK")=7,COUNTIF(Contrastes!E2:E18,"OK")=17,COUNTIF(Niveles_EN!H2:H8,"OK")=7,COUNTIF(Conformidad!F2:F10,"OK")=9),"OK","REVISAR")`

E9:
`=IF(AND(Conformidad!D2=Parametros!B8,Conformidad!D3=Parametros!B9,Conformidad!C4=Parametros!B10,Conformidad!D4=Parametros!B11,Conformidad!C5=Parametros!B12,Conformidad!D5=Parametros!B13,Conformidad!D6=Parametros!B14,Conformidad!D7=Parametros!B15),"OK","REVISAR")`

E10:
`=IF(AND(ABS(GUM_H3!F2-2230917.8235)<=0.0001,ABS(GUM_H3!F3-2230917.8235)<=0.0001,ABS(GUM_H3!H2-0.137820)<=0.0000005,ABS(GUM_H3!H3-0.092516)<=0.0000005,ABS(GUM_H3!I2-0.00148657)<=0.000000005,ABS(GUM_H3!I3-0.00148657)<=0.000000005,ABS(GUM_H3!J2+0.741207)<=0.0000005,ABS(GUM_H3!J3)<=0.000000000001,ABS(GUM_H3!L2+0.0364459)<=0.00000005,ABS(GUM_H3!L3)<=0.000000000001,ABS(GUM_H3!N2-GUM_H3!N3)<=0.000000000001),"OK","REVISAR")`

Los literales E10 son referencias SOL independientes, documentadas en C10, no resultados calculados; se permiten constantes de verificación en esta fórmula. No se permiten constantes que suplanten cálculos.

E11:
`=IF(AND(Global!B6=24,Niveles_EN!B2=6,COUNTIF(Niveles_EN!B3:B8,3)=6,SUM(Niveles_EN!B2:B8)=24),"OK","REVISAR")`

Los riesgos BRIEF de M6 (D4, D6, filas Anexo F y deriva APNA) no pertenecen a las fuentes ni cálculos M5; se consignan como fuera de alcance en README, no como defectos de este libro.

## 12. Hoja README A1:B16

A1=`Tema`; B1=`Instrucciones y alcance`. A2:A16 etiquetas, B2:B16 textos, todos valores estilo5:

|Fila|A|B|
|---:|---|---|
|2|Propósito|Reproducción didáctica de SOL_M5 con datos sintéticos; no datos de instrumento real, certificado real ni presupuesto completo.|
|3|Fuentes|modulos/soluciones/SOL_M5.md; datasets/dataset_verificacion_multipunto.csv; datasets/dataset_metadata.md; _orquestacion/BRIEF.md.|
|4|Recorrido|Parametros → Datos → Ciclos → Estabilidad; Global, Niveles_EN y GUM_H3 son diagnósticos; Contrastes reproduce ejemplos; Conformidad decide. Cobertura y Auditoria delimitan alcance.|
|5|Colores|Amarillo: entrada/valor; azul: fórmula; verde: control/decisión; gris: evidencia, fuente o referencia SOL. REVISAR se destaca también en naranja/rojo.|
|6|Edición|Editar solo entradas amarillas. Referencias SOL grises son evidencia congelada. No redondear antes de calcular. Modificar datos puede activar REVISAR aunque la regla siga siendo conforme.|
|7|Unidades|nmol/mol, numéricamente equivalente a ppb para fracción molar. Temperatura K, presión kPa, flujo L/min; sin corrección ambiental no solicitada.|
|8|Porcentajes|Se guardan fracciones: 0.031 se muestra 3.1000 %. No calcular porcentajes para X<=50 ni residuos EN relativos en cero.|
|9|Regresión|OLS UUT contra X corregido; ocho observaciones por ciclo, incluidos ambos ceros. Ajuste global usa 24 observaciones, no siete medias.|
|10|Decisión|Regla binaria predefinida del ejercicio; U certificado no se suma al límite. s_m y s_b usan desviación muestral y límites estrictos. Cambio de cero y s_res no añaden requisitos de rechazo.|
|11|Resultado esperado|CONFORME. Conservar estado encontrado y comprobar montaje/estabilización antes de ajustar. No demuestra ausencia de sesgo o deriva histórica.|
|12|Controles|OK/REVISAR compara cálculo con referencia SOL independiente y tolerancia absoluta. No es una segunda regla de conformidad. Riesgos documentales de Auditoria pueden permanecer REVISAR.|
|13|GUM y EN|u recta media a120 ≈0.119879 nmol/mol; adaptación EN ≈0.163427 nmol/mol. No sumar como dos estimaciones del mismo efecto. No test EN conforme ni incertidumbre de lectura individual.|
|14|Recalcular|Fórmulas reales con cachés Python; Excel recalcula al abrir. Bibliotecas que no recalculan muestran cachés. Cambios posteriores requieren motor de hoja de cálculo.|
|15|Riesgos de otros módulos|D4/D6/Anexo F y deriva APNA del BRIEF corresponden a M6/TipoB, fuera del alcance M5. Para M5 consultar Auditoria y notas D7/D8.|
|16|Límites de cobertura|Residual, repetibilidad y precisión intermedia pueden solaparse. OLS no incorpora automáticamente incertidumbre del patrón. No extrapolar fuera de intervalo, condiciones, montaje y periodo ensayados.|

## 13. Validación exigida al implementador

1. Leer CSV con biblioteca estándar; validar columnas y 24 registros numéricos finitos. Secuencia exacta por ciclo: `(cero_pre,0),(nivel,20),(nivel,40),(nivel,70),(nivel,100),(nivel,140),(nivel,180),(cero_post,0)`. Abortar con diagnóstico si cambia la estructura; no encajar silenciosamente datos nuevos en rangos fijos.
2. Calcular OLS independiente en Python (medias, Sxx, Sxy; pendiente Sxy/Sxx; intercepto ymedia−m*xmedia; SSE y raíz SSE/(n−2)). Calcular desviaciones entre ciclos con divisor2. Usar esos valores completos para cachés de fórmulas y controles; no usar coeficientes publicados como sustitutos.
3. Todos los controles técnicos previstos deben ser OK con CSV original, incluida Auditoria7:11; Auditoria2:6 permanecen REVISAR como avisos documentales. Conformidad E8 debe ser CONFORME. Si un control numérico falla, no ampliar tolerancias automáticamente: informar diferencia real.
4. Verificar máximos bajo≈1.129671 y alto≈0.00873963 en fracción; tres bloques de regresión; diferencia post−pre ciclo3=−0.63; EN fracción≈0.00235886767; invarianza GUM al centrar.
5. Validar ZIP y XML de cada parte; ninguna celda de entrada contiene `<f>`; cada fórmula tiene `<v>`; referencias SOL independientes; porcentajes fraccionarios; nombres/rangos exactos; sin errores Excel ni referencias circulares.
6. Pruebas de sensibilidad en memoria, sin modificar fuentes ni el entregable base: provocar fallo de punto cambiando una lectura UUT y comprobar NO CONFORME; fijar temporalmente el límite activo de s_m al valor calculado sin redondear de Estabilidad!B3 y comprobar REVISAR por igualdad (el criterio es estricto); comprobar que referencias SOL y controles de reproducción no se actualizan a sí mismos. No exigir que toda edición mantenga OK de reproducción.
