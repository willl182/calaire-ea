# Informe de revisión metrológica — FO-AM-132-02, verificación de SO₂

## 1. Estructura

El libro contiene seis hojas visibles, sin nombres definidos ni validaciones de datos detectadas. Incluye comentarios en tres celdas de aceptación. Las medias y desviaciones estándar de las tres curvas y los resultados por lectura de repetibilidad/exactitud son fórmulas. En cambio, H55:H56 de la primera hoja y el bloque H62:P102 de precisión intermedia contienen resultados fijos; esos valores no se actualizan si cambian los datos de entrada.

| Hoja | Propósito y rangos relevantes |
|---|---|
| **1. LIN, CURV DE CAL Y SENSI** | Identificación del analizador y calibradores (`C10:T23`); tres curvas multipunto de cero, 100, 200, 300 y 400 ppb, con diez lecturas por punto (`D43:O52`, `D80:O89`, `D117:O126`); pendientes, interceptos y R² (`T44:U46`, `T81:U83`, `T118:U120`); sensibilidad resumida (`J150:N156`). |
| **2. LIMITES** | Prueba de ruido y límite detectable: 25 lecturas de cero y 25 de span (`J34:O58`); desviación estándar y LDLMAX (`J59:N60`). |
| **3. PRECI. (REPETI), EXA Y VER** | Repetibilidad/exactitud para cero, span 400 ppb y QC 80 ppb, diez lecturas por nivel (`G38:R47`); promedios, desviaciones, criterios y veracidad (`G48:R55`). |
| **4. PRECI. (PRECI INTERME)** | Comparación de dos analistas en span y QC, diez lecturas por analista y nivel (`G38:R47`); pruebas F y t y decisiones asociadas (`H62:P102`). |
| **5. INCERTIDUMBRE** | Presupuesto declarado: Tipo A (`F35:Q42`), componentes Tipo B y cálculo asociado a resolución (`D47:T91`), resumen (`D97:T105`). |
| **6. INFORME** | Identificación del método, referencias y explicación/conclusiones de linealidad, detección, precisión e incertidumbre (`A8:J61`). |

## 2. Datos del equipo y la verificación

### Analizador y configuración

- Analizador **HORIBA APSA-370**, serie **12LN5R3M**, técnica de fluorescencia UV (`1. LIN…!I10:I14`).
- Método declarado: **U.S. EPA EQSA-0506-159** (`1. LIN…!I13`).
- Fondo de escala 500 ppb; span 400 ppb; QC 80 ppb; rango designado 0–500 ppb (`1. LIN…!T10:T14`).
- Resolución declarada 0,01 ppb y límite de detección declarado de 0,5 ppb (`INCERTIDUMBRE!I17:I18`), frente al LDLMAX calculado de 0,03 ppb que presenta el informe (`INFORME!B47`).
- Rango aprobado de temperatura 20–30 °C (`1. LIN…!I15`; también `INCERTIDUMBRE!I15`).

### Patrones y equipos de calibración

- Generador de aire cero: **Sabio 1001**, serie **3071519** (`1. LIN…!F19:U19`).
- Calibrador: **Environics 6103**, serie **9197** (`1. LIN…!F21:U21`).
- Cilindro de SO₂: botella **EI0085086**, concentración declarada **20,2 ppm**, certificado **110322CA-3** (`1. LIN…!F23:U23`).
- La hoja de incertidumbre registra incertidumbres expandidas de cilindro **1,5 %**, salida de aire del calibrador **0,54 %**, salida de gas **0,42 %** y división de escala del analizador **0,92 %** (`INCERTIDUMBRE!T14:T17`); factor de cobertura declarado **k = 2** (`INCERTIDUMBRE!T18`).
- **No aparecen** emisor/organismo de los certificados, fecha de emisión o vencimiento, incertidumbres absolutas, factores de cobertura específicos de cada certificado ni evidencia documental de la cadena de trazabilidad. El número de certificado y la concentración del cilindro por sí solos no demuestran su vigencia o trazabilidad.

![Figura 1. LD declarado en la hoja de incertidumbre](capturas/SO2/SO2_01_ld_declarado.png)

*Figura 1. Hoja «5. INCERTIDUMBRE» · I17: el LD declarado es 0,5 ppb, frente a 0,03 ppb que el informe presenta como LDLMAX en «6. INFORME»!B47.*

![Figura 2. Datos de identificación del patrón de SO₂](capturas/SO2/SO2_02_trazabilidad.png)

*Figura 2. Hoja «1. LIN, CURV DE CAL Y SENSI» · F23, N23, U23: el libro consigna botella, concentración y número de certificado, pero no emisor, vigencia, incertidumbre absoluta ni factor de cobertura; esa evidencia externa debe solicitarse.*

### Curvas multipunto y condiciones

Las curvas registran cero, 100, 200, 300 y 400 ppb, con diez lecturas por nivel. El calibrador entrega valores cercanos, pero no idénticos, a los niveles nominales.

- Curva 1: fecha **2024-04-05** (`1. LIN…!U36`); ambiente 20 °C y shelter 24 °C (`1. LIN…!N43:O52`). Promedios de salida/respuesta del calibrador: 100,280/98,237; 200,292/205,128; 300,937/310,925; 400,221/399,728 ppb (`1. LIN…!F53:M53`).
- Curva 2: fecha **2024-02-06** (`1. LIN…!U73`); ambiente 19 °C y shelter 21 °C (`1. LIN…!N80:O89`). Promedios: 100,525/113,672; 200,102/217,670; 301,475/328,096; 400,175/417,946 ppb (`1. LIN…!F90:M90`).
- Curva 3: fecha **2024-02-07** (`1. LIN…!U110`); ambiente 18 °C y shelter 22 °C (`1. LIN…!N117:O126`). Promedios: 99,984/104,081; 200,507/200,561; 300,072/306,283; 399,546/404,191 ppb (`1. LIN…!F127:M127`).

Las fechas son conversiones de los números seriales de Excel. Hay una discrepancia de secuencia: las curvas 2 y 3 son anteriores a la curva 1. Además, las temperaturas ambiente registradas de 18–19 °C están por debajo del rango aprobado declarado de 20–30 °C. No se identifica con claridad si el rango aprobado se refiere a ambiente, shelter o a otra ubicación de medición.

![Figura 3. Fecha registrada para la curva 1](capturas/SO2/SO2_03_fecha_curva1.png)

*Figura 3. Hoja «1. LIN, CURV DE CAL Y SENSI» · U36: la curva 1 figura el 05/04/2024, después de las curvas 2 y 3 de febrero; la secuencia requiere aclaración.*

![Figura 4. Fecha registrada para la curva 2](capturas/SO2/SO2_04_fecha_curva2.png)

*Figura 4. Hoja «1. LIN, CURV DE CAL Y SENSI» · U73: la curva 2 figura el 06/02/2024, antes de la curva 1 de abril; la secuencia requiere aclaración.*

![Figura 5. Fecha registrada para la curva 3](capturas/SO2/SO2_05_fecha_curva3.png)

*Figura 5. Hoja «1. LIN, CURV DE CAL Y SENSI» · U110: la curva 3 figura el 07/02/2024, antes de la curva 1 de abril; la secuencia requiere aclaración.*

![Figura 6. Temperatura ambiente de la curva 2](capturas/SO2/SO2_06_temperatura_curva2.png)

*Figura 6. Hoja «1. LIN, CURV DE CAL Y SENSI» · N80 (rango aprobado en I15): se registran 19 °C de ambiente, por debajo de los 20–30 °C aprobados; no se evalúa el efecto.*

![Figura 7. Temperatura ambiente de la curva 3](capturas/SO2/SO2_07_temperatura_curva3.png)

*Figura 7. Hoja «1. LIN, CURV DE CAL Y SENSI» · N117 (rango aprobado en I15): se registran 18 °C de ambiente, por debajo de los 20–30 °C aprobados; no se evalúa el efecto.*

### Repetibilidad, veracidad y precisión intermedia

- En `3. PRECI…!G38:R47`, para span el promedio de salida del calibrador es 400,221 ppb y la respuesta promedio 399,728 ppb; error relativo promedio 0,123 % y recuperación 99,877 % (`3. PRECI…!K48:L48`, `K54:K55`).
- Para QC, los promedios son 80,082 y 77,857 ppb; error relativo promedio 2,778 % y recuperación 97,222 % (`3. PRECI…!O48:P48`, `O54:O55`).
- Para el cero, la respuesta promedio es 0,807 ppb (`3. PRECI…!H48`).
- La precisión intermedia compara diez resultados por analista en cada nivel. En span, las respuestas medias son 417,946 y 404,191 ppb; en QC, 81,100 y 82,079 ppb (`4. PRECI…!I48:K48`, `O48:R48`). Ambas series están fechadas **2024-04-09** (`4. PRECI…!J32`, `Q32`); por tanto, estos datos no sustentan por sí solos variación entre días. La hoja no presenta condiciones ambientales de estas series.

![Figura 8. Fechas de las series de precisión intermedia](capturas/SO2/SO2_08_fecha_analistas.png)

*Figura 8. Hoja «4. PRECI. (PRECI INTERME)» · J32, Q32: ambas series están fechadas el 09/04/2024; no sustentan por sí solas variación entre días.*

### Ruido y LDLMAX

- La hoja 2 contiene 25 lecturas de cero y 25 de span; los tiempos avanzan en incrementos de dos minutos en la columna `K`.
- Para cero: desviación estándar 0,00001435 ppm y LDLMAX 0,00002871 ppm, equivalentes a unos **0,0287 ppb** (`LIMITES!L59:L60`), que el informe redondea a 0,03 ppb (`INFORME!B47`).
- Para span: desviación estándar 0,0002869 ppm y LDLMAX 0,0005739 ppm (`LIMITES!N59:N60`); no se explica qué uso se da a este segundo resultado.
- Las unidades de las lecturas de ruido se presentan como ppm y son compatibles con la conversión del LDLMAX a ppb, pero conviene explicitar las conversiones en el formato.

![Figura 9. LDLMAX del ensayo de span](capturas/SO2/SO2_09_ldl_span.png)

*Figura 9. Hoja «2. LIMITES» · N59:N60: segundo LDLMAX, calculado para span; no se explica qué uso se da a este resultado.*

![Figura 10. Unidades del LDLMAX en la hoja de límites](capturas/SO2/SO2_10_ldl_conversion.png)

*Figura 10. Hoja «2. LIMITES» · L59:L60 y 6. INFORME · B47: el LDLMAX se calcula en ppm y el informe lo expresa como 0,03 ppb; la conversión es compatible, pero no se explicita en el formato.*

## 3. Cálculos que ya hace el formato

### Fórmulas principales

| Celda | Fórmula | Significado / observación |
|---|---|---|
| `1. LIN…!T44`, `T81`, `T118` | `SLOPE(U39:U43,T39:T43)`; `SLOPE(U76:U80,T76:T80)`; `SLOPE(U113:U117,T113:T117)` | Pendiente de cada regresión respuesta del analizador vs. salida del calibrador. Resultados: 1,00947; 1,04604; 1,00979. |
| `1. LIN…!T45`, `T82`, `T119` | `INTERCEPT(U39:U43,T39:T43)`; análogas para cada curva | Interceptos: 0,723; 6,095; 1,204 ppb. |
| `1. LIN…!T46`, `T83`, `T120` | `RSQ(…,…)` | R²: 0,999169; 0,998892; 0,999823. |
| `1. LIN…!U46`, `U83`, `U120` | `IF(T46>=0.995,"CUMPLE","NO CUMPLE")` y análogas | Verifica R² ≥ 0,995. Las tres curvas cumplen. |
| `1. LIN…!D53`, `E53`, `F53` | `AVERAGE(D43:D52)`, `AVERAGE(E43:E52)`, `AVERAGE(F43:F52)` | Promedios de los diez datos del primer nivel/canal; los bloques `D53:O54`, `D90:O91` y `D127:O128` contienen fórmulas de promedio y desviación estándar muestral. |
| `1. LIN…!D54`, `E54`, etc. | `STDEV(D43:D52)` y análogas | Desviaciones estándar muestrales calculadas con fórmulas en las tres curvas. |
| `1. LIN…!F55`, `J55`, `L55` | `ABS(F53-G53)/F53`, etc. | Error relativo absoluto entre promedio de salida del calibrador y respuesta del analizador. En cero, `D55=ABS(D53-E53)/D53` produce `#DIV/0!`; el porcentaje relativo no es apropiado con referencia cero. |
| `1. LIN…!F56`, `J56`, `L56` | `(G54/G53)*100`, etc. | Coeficiente de variación porcentual de la respuesta del analizador. |
| `1. LIN…!N153:N156` | `AVERAGE(N150:Q152)`; `STDEVA(N150:Q152)`; suma/resta de ambas | Media de pendientes, desviación y media ± desviación como sensibilidad. Resultados 1,02176; 0,02102; 1,04279 y 1,00074. |
| `LIMITES!M34:M58`, `O34:O58` | `+L34^2`, `+N34^2` | Eleva cada lectura al cuadrado para calcular la desviación estándar. |
| `LIMITES!L59`, `N59` | `SQRT(1/24*(SUM(M34:M58)-1/25*(SUM(L34:L58)^2)))` y análoga | Desviación estándar muestral de 25 lecturas. |
| `LIMITES!L60`, `N60` | `+L59*2`, `+N59*2` | LDLMAX = 2 × desviación estándar. |
| `3. PRECI…!M38`, `N38`, `Q38`, `R38` | `ABS((K38-L38)/K38)*100`; `(L38/K38)*100`; análogas para QC | Error absoluto porcentual y recuperación por lectura; las columnas `M`, `N`, `Q` y `R` (filas 38–47) contienen fórmulas; `O38:P47` son lecturas ingresadas. |
| `3. PRECI…!G51`, `K51`, `O51` | `IF(AND(H48>=-5.1,H48<=5.1),"CUMPLE","NO CUMPLE")`; pruebas análogas para span/QC | Compara promedios con rangos ±5,1 ppb para cero, 359,6–440,4 ppb para span y 71,92–88,08 ppb para QC. Todos aparecen como “CUMPLE”. |
| `4. PRECI…!I75`, `P75` | `IF(I67>I69, "Prueba T con varianzas desiguales", "Prueba T con varianzas iguales")` y análoga | Selección de prueba t según comparación de F con F crítico. Para QC, la lógica aplicada no coincide con la interpretación narrada en el informe. |
| `4. PRECI…!I100:I101`, `P101:P102` | `IF(I88<=I89,...)`, `IF(I90<=I91,...)`, análogas | Comparan un **p-valor** con un **t crítico**. Son magnitudes distintas; la decisión no implementa correctamente ni la comparación \(|t|\) vs. \(t_\mathrm{crítico}\), ni p-valor vs. nivel α. |
| `INCERTIDUMBRE!N36:N39` | `H36/SQRT(K36)` y análogas | Incertidumbre estándar del promedio en cada nivel, usando desviación estándar/√10. |
| `INCERTIDUMBRE!Q36:Q39` | `N36/F36` y análogas | Incertidumbre estándar relativa por nivel. |
| `INCERTIDUMBRE!Q40` | `SQRT(SUMSQ(Q36:S39))` | Combina en cuadratura las cuatro incertidumbres relativas Tipo A; las celdas R:S del rango están vacías. Resultado: 0,007494. |
| `INCERTIDUMBRE!Q42` | `Q40*T18*100` | Expande esa incertidumbre relativa con k = 2 y la expresa en porcentaje: 1,4987 %. |
| `INCERTIDUMBRE!T89:T91` | `I18/SQRT(6)`; `T89/400`; `T90*T18*100` | Estimación asociada a resolución declarada: 0,00408 ppb estándar; 0,00204 % expandida al nivel de 400 ppb. |
| `INCERTIDUMBRE!T99:T103` | `R99/200`, etc. | Divide las incertidumbres expandidas porcentuales entre 2 × 100 para obtener valores relativos estándar. |
| `INCERTIDUMBRE!T104` | `SUM(T99:U103)` | **Suma linealmente** las incertidumbres estándar relativas Tipo A y B. Resultado 0,024394. No es la combinación GUM en cuadratura bajo hipótesis de independencia. |
| `INFORME!J4` y encabezados de hojas | `CONCATENATE(_xlfn.SHEET()-1,"/",_xlfn.SHEETS()-1)` | Numeración de páginas; la función `_xlfn` puede ser incompatible con algunas aplicaciones/versiones. |

![Figura 11. Función _xlfn.SHEET en el informe](capturas/SO2/SO2_11_xlfn_sheet.png)

*Figura 11. Hoja «6. INFORME» · J4: la fórmula de numeración contiene `_xlfn.SHEET`, que puede ser incompatible con algunas aplicaciones/versiones.*

![Figura 12. Error porcentual del cero en la curva 1](capturas/SO2/SO2_12_cero_curva1.png)

*Figura 12. Hoja «1. LIN, CURV DE CAL Y SENSI» · D55: la fórmula divide por el promedio de cero (0) y produce `#DIV/0!`; use una diferencia absoluta o criterio absoluto.*

![Figura 13. Error porcentual del cero en la curva 2](capturas/SO2/SO2_13_cero_curva2.png)

*Figura 13. Hoja «1. LIN, CURV DE CAL Y SENSI» · D92: la fórmula divide por el promedio de cero (0) y produce `#DIV/0!`; use una diferencia absoluta o criterio absoluto.*

![Figura 14. Error porcentual del cero en la curva 3](capturas/SO2/SO2_14_cero_curva3.png)

*Figura 14. Hoja «1. LIN, CURV DE CAL Y SENSI» · D129: la fórmula divide por el promedio de cero (0) y produce `#DIV/0!`; use una diferencia absoluta o criterio absoluto.*

![Figura 15. Resultados fijos en la tabla de curva](capturas/SO2/SO2_15_resultados_fijos.png)

*Figura 15. Hoja «1. LIN, CURV DE CAL Y SENSI» · H55:H56: los resultados de error y coeficiente de variación del punto P3 son valores fijos (200,37 y 200,35), no fórmulas; deberían calcularse a partir de las medias y desviación estándar correspondientes.*

![Figura 16. Selección de prueba F para QC](capturas/SO2/SO2_16_decision_F_QC.png)

*Figura 16. Hoja «4. PRECI. (PRECI INTERME)» · P67, P69, P75: para QC, P75 selecciona varianzas desiguales, en contradicción con lo narrado en `6. INFORME!B49` (varianzas iguales); la comparación de F con el valor crítico también requiere revisar sus magnitudes.*

![Figura 17. Decisión de la prueba t para span](capturas/SO2/SO2_17_decision_t_span.png)

*Figura 17. Hoja «4. PRECI. (PRECI INTERME)» · I87, I90:I91, I100:I101: ambas decisiones comparan p-valor con t crítico y aceptan H₀; sin embargo, |t| = 8,527 supera 2,201 y p = 0,0000035, por lo que las decisiones almacenadas son incorrectas.*

![Figura 18. Cálculo y combinación de Tipo A](capturas/SO2/SO2_18_tipoA.png)

*Figura 18. Hoja «5. INCERTIDUMBRE» · N36:N39, Q36:Q40: se calcula s/√10 en cuatro concentraciones y se combinan incertidumbres relativas; falta justificar que representen un mismo mensurando y su ponderación.*

![Figura 19. Divisor aplicado a la resolución](capturas/SO2/SO2_19_resolucion_raiz6.png)

*Figura 19. Hoja «5. INCERTIDUMBRE» · T89:T91: T89 usa resolución/√6; para una distribución rectangular de redondeo digital de ancho q suele corresponder q/√12, con el modelo y divisor debidamente justificados.*

![Figura 20. Incertidumbre de resolución en el resumen](capturas/SO2/SO2_20_resolucion_resumen.png)

*Figura 20. Hoja «5. INCERTIDUMBRE» · T17:T18: el resumen declara 0,92 % para la división de escala del analizador, mientras que la propia hoja calcula 0,00204 % expandido (`5. INCERTIDUMBRE!T91`); no se explica la discrepancia.*

![Figura 21. Conversión de incertidumbre expandida a estándar](capturas/SO2/SO2_21_division_200.png)

*Figura 21. Hoja «5. INCERTIDUMBRE» · T99:T103: las incertidumbres expandidas porcentuales se dividen por 200, lo que supone k = 2 y conversión porcentual; el k y cobertura de cada certificado deben confirmarse.*

![Figura 22. Suma lineal de incertidumbres estándar](capturas/SO2/SO2_22_suma_lineal.png)

*Figura 22. Hoja «5. INCERTIDUMBRE» · T104: suma linealmente los componentes estándar; bajo independencia, la combinación GUM es cuadrática (y las covarianzas deben tratarse cuando correspondan).*

### Referencias normativas y criterios citados

- El informe cita **U.S. EPA 40 CFR, Título 40, Parte 50, Apéndice A-1** y el método equivalente automático **EQSA-0506-159** (`INFORME!I16`, `B16`).
- El método de LDLMAX se atribuye a **40 CFR Parte 53** (`INFORME!B47`).
- Los criterios de R² ≥ 0,995 se asocian mediante comentarios a **PO-AM-011** (`1. LIN…!U46`, `U83`, `U120`).
- El informe también menciona **PO-TM-042** como código de procedimiento (`INFORME!I14`) y **PO-AM-005** para conformidad (`INFORME!A61`).
- No se encontraron referencias a EN 14625/14211/14212/14626, ISO ni a un protocolo colombiano en las celdas examinadas. El informe narra tolerancias de ±10,1 % para span/QC (`INFORME!B48`); las hojas implementan los rangos equivalentes. Conviene confirmar la cláusula exacta y versión de la referencia antes de enseñar o reutilizar esos límites.

![Figura 23. Tolerancia indicada en el informe](capturas/SO2/SO2_23_tolerancia.png)

*Figura 23. Hoja «6. INFORME» · B48: el informe declara una tolerancia de ±10,1 % para span/QC; conviene confirmar la cláusula exacta y versión de la referencia.*

## 4. Brechas y problemas desde la óptica GUM

1. **La incertidumbre total se suma linealmente.** `INCERTIDUMBRE!T104` suma los componentes estándar, en lugar de combinarlos en cuadratura con covarianzas justificadas. Si se asumieran independientes, la suma lineal no es la combinación estándar GUM.
2. **El presupuesto no documenta completamente su modelo de medición.** No define con precisión el mensurando, el resultado de interés (lectura individual, promedio, concentración corregida), las ecuaciones ni las sensibilidades. Tampoco muestra correcciones por sesgo/intercepto ni corrección del valor de referencia.
3. **Cobertura de Tipo A y uso de √n.** La hoja usa desviación estándar/√10, apropiado para la incertidumbre de una media bajo condiciones justificadas, pero no necesariamente para una medición ambiental individual. Se combinan resultados relativos de cuatro niveles (`Q36:Q39`) sin explicar por qué representan un único mensurando ni cómo se ponderan.
4. **Patrón y calibrador insuficientemente caracterizados.** Los porcentajes se etiquetan como expandidos, pero no se indica en la hoja el k/ν ni distribución de cada certificado. No se documentan vencimientos, trazabilidad, deriva del cilindro, preparación de mezcla, incertidumbre de flujo o relación entre incertidumbre de aire y gas.
5. **Distribuciones, divisores y grados de libertad.** El libro no presenta una asignación explícita de distribuciones/divisores ni grados de libertad para cada contribución. La conversión de una incertidumbre expandida a estándar dividiendo por 2 solo es defendible si el k y cobertura declarados corresponden al certificado y al caso.
6. **Posible inconsistencia de resolución.** `INCERTIDUMBRE!T89` supone una distribución rectangular digital mediante √6, pero luego el resumen usa 0,92 % (`T17`), no el resultado calculado de 0,00204 % expandida en `T91`. No se explica por qué se usan cifras diferentes ni si el 0,92 % representa otra especificación.
7. **Temperatura fuera del rango declarado.** Las curvas de febrero muestran ambiente de 18 y 19 °C frente al rango aprobado declarado de 20–30 °C. La hoja no evalúa el efecto ni aclara qué temperatura se compara con el rango.
8. **Pruebas estadísticas de precisión intermedia mal implementadas/inconsistentes.** Las celdas de decisión comparan p-valor con t crítico. Además, en QC `P67=0,512` y `P69=0,315`, y la fórmula `P75` selecciona varianzas desiguales, mientras el informe dice que se usaron varianzas iguales (`INFORME!B49`). En span, el estadístico t reportado es 8,527 frente a un crítico de dos colas 2,201 (`4. PRECI…!I87`, `I91`), lo que indica diferencia estadísticamente significativa; sin embargo, la decisión almacenada en `I101` acepta la hipótesis nula por la comparación incorrecta de p-valor con t crítico.
9. **Ceros y errores porcentuales.** Las fórmulas de error relativo en cero dividen por cero (`1. LIN…!D55`, `D92`, `D129`). Esos errores aparecen como `#DIV/0!`; para cero debe evaluarse una diferencia absoluta o un criterio absoluto.
10. **Resultados fijos en cálculos seleccionados.** H55:H56 de `1. LIN…` y el bloque H62:P102 de `4. PRECI…` contienen resultados almacenados como valores y no fórmulas. Si cambian los datos de entrada, esos resultados no se recalculan automáticamente.
11. **Incertidumbre de regresión y falta de ajuste.** No hay contribuciones explícitas por incertidumbre del patrón en cada nivel, pendiente/intercepto, falta de ajuste, deriva entre curvas, estabilidad temporal, interferencias, humedad/presión/caudal ni condiciones de muestreo. R² alto no sustituye la evaluación de residuos ni la incertidumbre.
12. **Incertidumbre combinada reportada de forma ambigua.** `INFORME!B50` llama “incertidumbre combinada” al valor 0,0244; `INFORME!A59` indica U = 2 × 0,0244 × C. Con la fórmula actual, 0,0244 resulta de suma lineal, no de combinación GUM. La celda `INCERTIDUMBRE!T105` contiene solo un texto incompleto para la expresión final.

![Figura 24. Incertidumbre combinada y expresión de U en el informe](capturas/SO2/SO2_24_informe_incertidumbre.png)

*Figura 24. Hoja «6. INFORME» · B50, A59: 0,0244 se denomina “incertidumbre combinada” y se usa en U = 2 × 0,0244 × C; el valor procede de la suma lineal actual del presupuesto.*

![Figura 25. Expresión final incompleta del presupuesto](capturas/SO2/SO2_25_formula_final.png)

*Figura 25. Hoja «5. INCERTIDUMBRE» · T104:T105: T105 deja sin completar la concentración en «U = 2 × µc × [ ]» y T104 corresponde a una suma lineal, no a una combinación GUM.*

## 5. Aplicación en la capacitación

El curso se centra principalmente en O₃; los principios GUM son transferibles, pero el modelo, los límites y el método de SO₂ deben mantenerse específicos. **No trasladar automáticamente los límites ni el modelo de O₃ a SO₂.**

- **M1 — Trazabilidad:** reconstruir la cadena cilindro EI0085086 → Environics 6103 → HORIBA APSA-370. Usar certificado 110322CA-3 y concentraciones 20,2 ppm / 400 ppb; identificar qué datos faltan para demostrar vigencia, trazabilidad y cobertura.
- **M2 — Modelo de medición:** definir mensurando como concentración de SO₂ indicada bajo condiciones especificadas; distinguir corrección de la salida del calibrador, respuesta del analizador y resultado ambiental. El modelo de O₃ del curso no es aplicable a fluorescencia UV de SO₂.
- **M3 — Conceptos GUM:** convertir la desviación estándar de span de 4,101 ppb a incertidumbre estándar de la media (1,297 ppb para n = 10); comparar con la incertidumbre de una lectura individual y discutir distribución, divisores, cobertura y correlaciones.
- **M4 — Presupuesto:** hacer un mapa causal con certificado del cilindro, calibrador, repetibilidad, resolución, cero, deriva y condiciones ambientales. Auditar el 0,92 % contra el cálculo de resolución de `INCERTIDUMBRE!T89:T91`.
- **M5 — Patrones y verificación multipunto:** analizar las curvas de 100–400 ppb; reproducir regresión, residuos y sesgo. Ejercicio: a 400 ppb, comparar 400,221 ppb de referencia con 399,728 ppb de respuesta; calcular diferencia −0,493 ppb, error absoluto relativo 0,123 % y recuperación 99,877 %. Mantener la decisión de conformidad separada del presupuesto.
- **M6 — NOx:** no aplicar su modelo de quimioluminiscencia a SO₂. Puede usarse solo para contrastar cómo cambia el modelo y cómo se tratan dependencias/covarianzas.
- **M7 — Taller:** rehacer el presupuesto, verificar la regla de decisión y redactar el resultado con unidad, cobertura, condiciones, límites y fuentes no evaluadas.

### Esbozo didáctico de presupuesto a 400 ppb

Ejemplo **provisional** para el promedio de diez lecturas de span. Supone que las incertidumbres porcentuales etiquetadas como expandidas usan k = 2, que las contribuciones se aplican proporcionalmente a 400 ppb y que son independientes. Esos supuestos deben verificarse antes de presentar el resultado como incertidumbre válida. Para los cuatro componentes Tipo B se toma sensibilidad \(c_i=1\) en el modelo de concentración.

| Fuente | Valor de entrada del formato | Distribución / divisor | \(u(x_i)\) a 400 ppb | \(c_i\) | Contribución \(|c_i|u(x_i)\) |
|---|---:|---|---:|---:|---:|
| Repetibilidad del span, curva 1 (`1. LIN…!M54`, `INCERTIDUMBRE!N39`) | s = 4,1006 ppb; n = 10 | Tipo A, s/√n | 1,2967 ppb | 1 | 1,2967 ppb |
| Salida de gas del calibrador (`INCERTIDUMBRE!T16`) | Urel = 0,42 % | Expandida/k=2; divisor efectivo 2 | 0,840 ppb | 1 | 0,840 ppb |
| Salida de aire del calibrador (`INCERTIDUMBRE!T15`) | Urel = 0,54 % | Expandida/k=2; divisor efectivo 2 | 1,080 ppb | 1 | 1,080 ppb |
| División de escala del analizador (`INCERTIDUMBRE!T17`) | Urel = 0,92 % | Expandida/k=2; divisor efectivo 2, **por confirmar** | 1,840 ppb | 1 | 1,840 ppb |
| Cilindro de referencia (`INCERTIDUMBRE!T14`) | Urel = 1,5 % | Expandida/k=2; divisor efectivo 2 | 3,000 ppb | 1 | 3,000 ppb |

Con independencia provisional, la combinación cuadrática de estas contribuciones es aproximadamente **3,99 ppb**; con k = 2, **U ≈ 7,98 ppb** (≈ 2,0 % de 400 ppb). No es una incertidumbre final: debe comprobarse si Tipo A describe un promedio o una lectura individual, si el 0,92 % corresponde realmente a resolución, y si hay solapamiento o correlación entre certificado, calibrador y repetibilidad. No sumar simultáneamente esta estimación Tipo A por nivel y el Tipo A agrupado de `INCERTIDUMBRE!Q40`, pues podrían contar la misma variabilidad.

## 6. Datos sensibles/identificadores que conviene anonimizar

Antes de usar el archivo o transcribir ejercicios en el curso, sustituir o retirar:

- Nombre y ubicación del laboratorio, dirección y sede (`INFORME!B9`, `G26:I27`).
- Nombres de analistas (`1. LIN…!I25`, `T25`; `INFORME!B11:B12`).
- Marca/modelo y, especialmente, serie del analizador (`1. LIN…!I10:I12`), además de las series del generador y calibrador (`1. LIN…!U19`, `U21`).
- Número de botella y certificado del cilindro (`1. LIN…!F23`, `U23`).
- Nombre de la autora visible en los comentarios de `1. LIN…!U46`, `U83`, `U120`.
- Cualquier dato de identificación de cliente incluido en el nombre del archivo o en metadatos del documento, si se va a distribuir una copia.

Los valores de concentración y resultados pueden conservarse para fines didácticos si se elimina el vínculo con el cliente/equipo real.

## Anexo — Índice de capturas

| Figura | Hoja | Celdas | Error ilustrado | Archivo |
|---:|---|---|---|---|
| 1 | 5. INCERTIDUMBRE; 6. INFORME | I17; B47 | LD declarado de 0,5 ppb frente a LDLMAX de 0,03 ppb | `capturas/SO2/SO2_01_ld_declarado.png` |
| 2 | 1. LIN, CURV DE CAL Y SENSI | F23, N23, U23 | Datos de trazabilidad del cilindro incompletos | `capturas/SO2/SO2_02_trazabilidad.png` |
| 3 | 1. LIN, CURV DE CAL Y SENSI | U36 | Fecha de curva 1 posterior a curvas 2 y 3 | `capturas/SO2/SO2_03_fecha_curva1.png` |
| 4 | 1. LIN, CURV DE CAL Y SENSI | U73 | Fecha de curva 2 anterior a curva 1 | `capturas/SO2/SO2_04_fecha_curva2.png` |
| 5 | 1. LIN, CURV DE CAL Y SENSI | U110 | Fecha de curva 3 anterior a curva 1 | `capturas/SO2/SO2_05_fecha_curva3.png` |
| 6 | 1. LIN, CURV DE CAL Y SENSI | N80; I15 | Temperatura de 19 °C bajo rango aprobado | `capturas/SO2/SO2_06_temperatura_curva2.png` |
| 7 | 1. LIN, CURV DE CAL Y SENSI | N117; I15 | Temperatura de 18 °C bajo rango aprobado | `capturas/SO2/SO2_07_temperatura_curva3.png` |
| 8 | 4. PRECI. (PRECI INTERME) | J32, Q32 | Ambas series de precisión intermedia tienen la misma fecha | `capturas/SO2/SO2_08_fecha_analistas.png` |
| 9 | 2. LIMITES | N59:N60 | Segundo LDLMAX calculado para span | `capturas/SO2/SO2_09_ldl_span.png` |
| 10 | 2. LIMITES; 6. INFORME | L59:L60; B47 | Conversión ppm→ppb no explícita en el formato | `capturas/SO2/SO2_10_ldl_conversion.png` |
| 11 | 6. INFORME | J4 | Fórmula con `_xlfn.SHEET` en la numeración | `capturas/SO2/SO2_11_xlfn_sheet.png` |
| 12 | 1. LIN, CURV DE CAL Y SENSI | D55 | División por cero en error relativo del cero, curva 1 | `capturas/SO2/SO2_12_cero_curva1.png` |
| 13 | 1. LIN, CURV DE CAL Y SENSI | D92 | División por cero en error relativo del cero, curva 2 | `capturas/SO2/SO2_13_cero_curva2.png` |
| 14 | 1. LIN, CURV DE CAL Y SENSI | D129 | División por cero en error relativo del cero, curva 3 | `capturas/SO2/SO2_14_cero_curva3.png` |
| 15 | 1. LIN, CURV DE CAL Y SENSI | H55:H56 | Resultados fijos sin fórmula en el punto P3 | `capturas/SO2/SO2_15_resultados_fijos.png` |
| 16 | 4. PRECI. (PRECI INTERME) | P67, P69, P75; INFORME!B49 | Selección QC de varianzas desiguales contradice el informe | `capturas/SO2/SO2_16_decision_F_QC.png` |
| 17 | 4. PRECI. (PRECI INTERME) | I87, I90:I91, I100:I101 | Comparación p-valor/t crítico produce decisiones erróneas en span | `capturas/SO2/SO2_17_decision_t_span.png` |
| 18 | 5. INCERTIDUMBRE | N36:N39, Q36:Q40 | √10 y combinación de niveles sin justificar | `capturas/SO2/SO2_18_tipoA.png` |
| 19 | 5. INCERTIDUMBRE | T89:T91 | Resolución dividida por √6 | `capturas/SO2/SO2_19_resolucion_raiz6.png` |
| 20 | 5. INCERTIDUMBRE | T17:T18 | Diferencia entre el 0,92 % declarado y el 0,00204 % calculado | `capturas/SO2/SO2_20_resolucion_resumen.png` |
| 21 | 5. INCERTIDUMBRE | T99:T103 | División entre 200 supone k=2 | `capturas/SO2/SO2_21_division_200.png` |
| 22 | 5. INCERTIDUMBRE | T104 | Suma lineal en lugar de cuadratura | `capturas/SO2/SO2_22_suma_lineal.png` |
| 23 | 6. INFORME | B48 | Tolerancia declarada de ±10,1 % para span/QC | `capturas/SO2/SO2_23_tolerancia.png` |
| 24 | 6. INFORME | B50; A59 | 0,0244 llamado incertidumbre combinada y usado para obtener U | `capturas/SO2/SO2_24_informe_incertidumbre.png` |
| 25 | 5. INCERTIDUMBRE | T104:T105 | Suma lineal y expresión de incertidumbre incompleta | `capturas/SO2/SO2_25_formula_final.png` |
