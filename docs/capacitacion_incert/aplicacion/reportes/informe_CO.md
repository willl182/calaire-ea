# Informe de revisión — FO-AM-132-02, verificación de CO

## 1. Estructura

El libro contiene seis hojas visibles. No encontré nombres definidos ni reglas de validación de datos. Incluye comentarios en tres celdas de la primera hoja; los comentarios indican que ciertos valores de aceptación proceden del procedimiento interno PO-AM-011.

| Hoja | Rango con datos | Contenido y propósito |
|---|---:|---|
| `1. LIN, CURV DE CAL Y SENSI` | `A1:X169` | Identificación del equipo y de los elementos de calibración; tres curvas multipunto; promedios, desviaciones estándar, error y coeficiente de variación; cálculo de sensibilidad. |
| `2. LIMITES` | `A1:W75` | Datos de 25 lecturas de cero y span, sus cuadrados y el cálculo de desviación estándar y límite inferior detectable. |
| `3. PRECI. (REPETI), EXA Y VER` | `B1:Z77` | Diez repeticiones en cero, span y QC; exactitud, recuperación, veracidad y criterios de aceptación. |
| `4. PRECI. (PRECI INTERME)` | `B1:U106` | Datos de dos analistas para span y QC; estadística descriptiva y resultados de pruebas F y t. |
| `5. INCERTIDUMBRE` | `B1:W162` | Componentes tipo A y B, incertidumbre combinada y cálculo de la resolución/división de escala. |
| `6.INFORME` | `A1:O61` | Informe narrativo de verificación, referencia normativa, análisis y conclusiones. |

Las hojas 1–5 indican versión 2 en `T3` y numeración `0/5` a `4/5`; la hoja de informe indica versión 1 en `J3` y página `5/5`. La fecha del encabezado es el serial Excel `45029` —13-abr-2023—, mientras que las fechas de ensayos se interpretan como 21, 22, 23 y 25-sep-2026 (`U36`, `U73`, `U110`, `N29`, `L32`, `J32`, `Q32`, `B10`). Conviene resolver la discrepancia de versiones y confirmar la fecha del encabezado.

![Figura 1. Versión y fecha del encabezado de una hoja de cálculo](capturas/CO/CO_01_version_fecha.png)

*Figura 1. Hoja «1. LIN, CURV DE CAL Y SENSI» · celdas: `T2:T3`: la hoja consigna 13-abr-2023 y versión 2, anteriores a las fechas de ensayo de 2026.*

![Figura 2. Versión y fecha del encabezado del informe](capturas/CO/CO_02_version_informe.png)

*Figura 2. Hoja «6.INFORME» · celdas: `J2:J3`: la hoja de informe conserva la fecha 13-abr-2023 y declara versión 1, frente a versión 2 en las hojas de cálculo.*

## 2. Datos del equipo y la verificación

### Equipo y medios de calibración

- **Analizador:** HORIBA APMA-370, serie `9MJV3D5A`; técnica de fotometría infrarroja no dispersiva (`1. LIN, CURV DE CAL Y SENSI!I10:I14`; repetido en otras hojas).
- **Rango de operación declarado:** 0–50 ppm; fondo de escala 50 ppm; span 40 ppm; punto QC 5 ppm (`1. LIN, CURV DE CAL Y SENSI!T10:T14`).
- **Resolución:** 0,01 ppm (`5. INCERTIDUMBRE!I18`), aunque en la primera hoja se presenta como 0,01 ppb (`1. LIN, CURV DE CAL Y SENSI!T15`): las unidades no son consistentes.

![Figura 3. Resolución etiquetada en ppb](capturas/CO/CO_03_resolucion_ppb.png)

*Figura 3. Hoja «1. LIN, CURV DE CAL Y SENSI» · celdas: `T15`: la resolución 0,01 está rotulada en ppb.*

![Figura 4. Resolución consignada en ppm](capturas/CO/CO_04_resolucion_ppm.png)

*Figura 4. Hoja «5. INCERTIDUMBRE» · celdas: `I18`: el mismo incremento 0,01 se usa en ppm; hay que unificar la unidad.*

- **Generador de aire cero:** HORIBA ZNV-7, serie `905405` (`1. LIN, CURV DE CAL Y SENSI!F19:U19`).
- **Calibrador:** Sabio 4010M, serie `33400918` (`1. LIN, CURV DE CAL Y SENSI!F21:U21`).
- **Cilindro de CO:** número `EI0081409`, concentración declarada 2026 ppm, certificado `072722CA-1` (`1. LIN, CURV DE CAL Y SENSI!F23:U23`). La hoja de incertidumbre asigna 0,9 % de incertidumbre expandida al cilindro (`5. INCERTIDUMBRE!T14`).
- La hoja asigna al calibrador incertidumbres expandidas de 0,54 % para salida de aire y 0,42 % para salida de gas (`5. INCERTIDUMBRE!T15:T16`). No muestra certificados, cobertura de esos porcentajes ni fechas de vigencia. Tampoco contiene vencimiento del cilindro ni del calibrador.

### Curvas multipunto y condiciones

Se registran tres series de diez lecturas, cada una con puntos nominales de 0, 10, 20, 30 y 40 ppm:

| Serie / analista | Fecha | Lecturas promedio del calibrador (ppm) | Respuesta promedio del analizador (ppm) | Ambiente / shelter |
|---|---|---|---|---|
| 1 / analista 1 | 21-sep-2026 | 0; 10,005; 20,010; 30,004; 40,000 | 0,480; 10,107; 20,052; 30,064; 40,072 | 20 °C / 23,9 °C promedio |
| 2 / analista 2 | 22-sep-2026 | 0; 10,003; 19,992; 30,001; 40,001 | 0,628; 10,125; 20,188; 30,243; 40,129 | 20 °C / 21 °C promedio |
| 3 / analista 1 | 23-sep-2026 | 0; 10,004; 20,002; 30,004; 39,998 | 0,553; 10,139; 20,052; 30,142; 40,077 | 19 °C / 21 °C |

Datos: `1. LIN, CURV DE CAL Y SENSI!D43:M52`, `D80:M89` y `D117:M126`; los promedios aparecen en las filas 53, 90 y 127. La temperatura aprobada indicada es 20–30 °C (`1. LIN, CURV DE CAL Y SENSI!I15`). Una serie registra ambiente de 19 °C (`N117:N126`), fuera de ese intervalo si “temperatura” se refiere al ambiente del ensayo; debe aclararse si el criterio aplica al ambiente, al shelter o al equipo.

![Figura 5. Intervalo de temperatura aprobado](capturas/CO/CO_05_rango_temperatura.png)

*Figura 5. Hoja «1. LIN, CURV DE CAL Y SENSI» · celdas: `I15`: el criterio impreso establece 20–30 °C.*

![Figura 6. Temperatura ambiente de la tercera serie](capturas/CO/CO_06_temperatura_fuera_rango.png)

*Figura 6. Hoja «1. LIN, CURV DE CAL Y SENSI» · celdas: `N117:N126`: las diez lecturas de la serie registran 19 °C, por debajo del límite inferior indicado.*

En las tres curvas la respuesta promedio del analizador en cero es elevada —0,480, 0,628 y 0,553 ppm—, frente a 0 ppm teóricos. El formato no muestra un criterio de aceptación explícito para el intercepto. Aunque la linealidad resulta alta, ese resultado merece revisión metrológica antes de presentarse como evidencia de desempeño satisfactorio.

![Figura 7. Respuesta en cero y error indefinido de la primera curva](capturas/CO/CO_07_cero_div0_serie1.png)

*Figura 7. Hoja «1. LIN, CURV DE CAL Y SENSI» · celdas: `E53`, `D55`: la respuesta media en cero es 0,48 ppm y el error relativo divide entre cero.*

![Figura 8. Respuesta en cero y error indefinido de la segunda curva](capturas/CO/CO_08_cero_div0_serie2.png)

*Figura 8. Hoja «1. LIN, CURV DE CAL Y SENSI» · celdas: `E90`, `D92`: la respuesta media en cero es 0,628 ppm y el cálculo produce `#DIV/0!`.*

![Figura 9. Respuesta en cero y error indefinido de la tercera curva](capturas/CO/CO_09_cero_div0_serie3.png)

*Figura 9. Hoja «1. LIN, CURV DE CAL Y SENSI» · celdas: `E127`, `D129`: la respuesta media en cero es 0,553 ppm y el cálculo produce `#DIV/0!`.*

![Figura 10. Pendiente e intercepto de la primera curva](capturas/CO/CO_10_intercepto_curva1.png)

*Figura 10. Hoja «1. LIN, CURV DE CAL Y SENSI» · celdas: `T44:T45`: el intercepto calculado es 0,323 ppm y no aparece un criterio de aceptación asociado.*

![Figura 11. Intercepto de la segunda curva](capturas/CO/CO_11_intercepto_curva2.png)

*Figura 11. Hoja «1. LIN, CURV DE CAL Y SENSI» · celdas: `T82`: el intercepto calculado es 0,439 ppm, sin evaluación frente a un criterio explícito.*

![Figura 12. Intercepto de la tercera curva](capturas/CO/CO_12_intercepto_curva3.png)

*Figura 12. Hoja «1. LIN, CURV DE CAL Y SENSI» · celdas: `T119`: el intercepto calculado es 0,380 ppm, sin evaluación frente a un criterio explícito.*

### Ruido, repetibilidad y precisión intermedia

- En la prueba de límites hay 25 lecturas de cero y 25 de span (`2. LIMITES!L34:L58`, `N34:N58`). El cero incluye lecturas de −0,05 a 0,03 ppm; el span se registra alrededor de 0,04–0,041 ppm.
- La etiqueta dice “Span - 80% FE (0,4 ppm)” (`2. LIMITES!N33`), pero 80 % de un fondo de escala de 50 ppm sería 40 ppm, no 0,4 ppm. Además, las lecturas en las celdas son aproximadamente 0,04 ppm. Hay que confirmar cuál era el nivel realmente ensayado y si los valores tienen una escala o decimal incorrectos.

![Figura 13. Etiqueta de span y lecturas registradas](capturas/CO/CO_13_span_escala.png)

*Figura 13. Hoja «2. LIMITES» · celdas: `N33:N35`: la etiqueta indica 0,4 ppm, mientras los datos son 0,04 ppm; para 80 % de 50 ppm corresponderían 40 ppm.*

- En repetibilidad se registran diez lecturas para cero, span y QC (`3. PRECI. (REPETI), EXA Y VER!G38:P47`). Las concentraciones nominales son 0, 40 y 5 ppm (`G35`, `K35`, `O35`).

![Figura 14. Encabezados de repetibilidad con unidades incompatibles](capturas/CO/CO_14_unidades_repetibilidad.png)

*Figura 14. Hoja «3. PRECI. (REPETI), EXA Y VER» · celdas: `G35:O37`: cero, span y QC están rotulados en ppb, mientras los niveles y las lecturas corresponden a ppm.*

- Para precisión intermedia hay diez lecturas por analista para span y QC (`4. PRECI. (PRECI INTERME)!H38:R47`). La hoja consigna la misma fecha para ambos analistas (`J32`, `Q32`); no se documentan aquí distintos días o condiciones ambientales, aunque el informe narrativo los menciona.

![Figura 15. Fecha de ensayo asignada a ambos analistas](capturas/CO/CO_15_fecha_analistas.png)

*Figura 15. Hoja «4. PRECI. (PRECI INTERME)» · celdas: `J32`, `Q32`: ambas columnas registran 25-sep-2026; no acreditan fechas distintas.*

## 3. Cálculos que ya hace el formato

### Curva, error y sensibilidad

En la hoja 1, las fórmulas se repiten para las tres series:

| Celda(s) | Fórmula | Significado |
|---|---|---|
| `D53:M53`; `D90:M90`; `D127:M127` | `AVERAGE(rango)` | Promedios de las diez lecturas por punto; las celdas de esos rangos contienen fórmulas. |
| `D54:M54`; `D91:M91`; `D128:M128` | `STDEV(rango)` | Desviación estándar muestral de las lecturas; las celdas de esos rangos contienen fórmulas. |
| `F55`, `H55`, `J55`, `L55` (y filas 92, 129) | `ABS(F53-G53)/F53` (análogas para los demás puntos) | Error relativo entre promedio del calibrador y respuesta del analizador. El resultado se muestra como porcentaje; la fórmula no multiplica por 100 y depende del formato de celda. |
| `D55` (análogas `D92`, `D129`) | `ABS(D53-E53)/D53` | Error en cero. Produce `#DIV/0!` porque el punto de referencia es cero. |
| `D56`, `F56`…; `D93`, `F93`… | `(desv.est. respuesta/promedio respuesta)*100` | Coeficiente de variación. |
| `T44` (serie 1), `T81` (serie 2), `T118` (serie 3) | `SLOPE(U39:U43,T39:T43)` (rangos análogos) | Pendiente de respuesta del analizador (`y`) frente a salida del calibrador (`x`). |
| `T45`, `T82`, `T119` | `INTERCEPT(U39:U43,T39:T43)` | Intercepto de la regresión lineal. |
| `T46`, `T83`, `T120` | `RSQ(U39:U43,T39:T43)` | Coeficiente de determinación \(R^2\). |
| `U46`, `U83`, `U120` | `IF(T46>=0.995,"CUMPLE","NO CUMPLE")` | Verifica \(R^2 \ge 0,995\). Comentarios en estas celdas atribuyen ese criterio al procedimiento interno PO-AM-011. |
| `N153` | `AVERAGE(N150:Q152)` | Promedio de las tres pendientes. |
| `N154` | `STDEVA(N150:Q152)` | Desviación de las pendientes. |
| `N155`, `N156` | `N153+N154`; `N153-N154` | Presenta sensibilidad como promedio ± una desviación estándar. |

Resultados: pendientes 0,99142; 0,99120; 0,99054; interceptos 0,3229; 0,4392; 0,3801 ppm; \(R^2\) 0,999936; 0,999899; 0,999918 (`1. LIN, CURV DE CAL Y SENSI!T44:U46`, `T81:U83`, `T118:U120`). El informe también menciona el criterio de pendiente 1 ± 0,05, pero no se ve una fórmula que evalúe la pendiente contra ese intervalo (`6.INFORME!A45:B46`).

![Figura 16. Criterio de pendiente citado sin evaluación](capturas/CO/CO_16_criterio_pendiente.png)

*Figura 16. Hoja «6.INFORME» · celdas: `B45:B46`: el criterio 1 ± 0,05 se cita, pero no aparece evaluado.*

### Ruido y detección

| Celda | Fórmula | Significado |
|---|---|---|
| `M34:M58`, `O34:O58` | `+L34^2`, `+N34^2` (análogas) | Cuadrados de las lecturas de cero y span. |
| `L59`, `N59` | `SQRT(1/24*(SUM(M34:M58)-1/25*(SUM(L34:L58)^2)))` y análoga para span | Desviación estándar muestral para 25 lecturas. |
| `L60`, `N60` | `+L59*2`, `+N59*2` | Límite inferior detectable calculado como \(2s\). |

El resultado de cero es 0,03894 ppm (reportado como 0,04 ppm); el del span es 0,000245 ppm (`2. LIMITES!L59:N60`). El informe atribuye el procedimiento a CFR Part 53 y menciona 25 mediciones durante 48 minutos, cada dos minutos (`6.INFORME!A47:B47`). Los registros horarios en `K34:K58` muestran intervalos de 2 minutos.

![Figura 17. Marcas horarias de la prueba de límites](capturas/CO/CO_17_intervalos_limites.png)

*Figura 17. Hoja «2. LIMITES» · celdas: `K34:K58`: las marcas avanzan cada 2 minutos entre 00:00 y 00:48.*

### Exactitud, recuperación y aceptación

| Celda(s) | Fórmula | Significado |
|---|---|---|
| `M38`, `Q38` (y filas siguientes) | `ABS((K38-L38)/K38)*100`; `ABS((O38-P38)/O38)*100` | Error porcentual por lectura en span y QC. |
| `N38`, `R38` (y filas siguientes) | `(L38/K38)*100`; `(P38/O38)*100` | Recuperación porcentual por lectura. |
| `G48:H48`, `K48:L48`, `O48:P48` | `AVERAGE(rango)` | Promedios de lectura de referencia y respuesta; las celdas citadas contienen fórmulas. |
| `G51`, `K51`, `O51` | `IF(AND(H48>=-0.41,H48<=0.41),...)`; rangos 35,96–44,04 ppm y 4,495–5,505 ppm para span/QC | Criterios de aceptación. |
| `K54`, `O54`; `K55`, `O55` | Error absoluto porcentual y recuperación porcentual sobre los promedios | Veracidad para span y QC. |

Los resultados de veracidad son 0,1849 % de error y 100,1849 % de recuperación para span; 1,6403 % y 101,6403 % para QC (`3. PRECI. (REPETI), EXA Y VER!K54:O55`). Las bandas corresponden a ±10,1 % alrededor de 40 y 5 ppm. La hoja de informe declara los mismos límites de recuperación 89,9–110,1 % (`6.INFORME!A48:B48`).

### Precisión intermedia

La hoja 4 contiene promedios y desviaciones estándar por analista, además de resultados de pruebas F y t (`4. PRECI. (PRECI INTERME)!H48:R52`, `H63:J92`, `O63:Q92`). Los resultados estadísticos de las tablas de pruebas F y t están almacenados como valores, no como fórmulas en el XML; no parecen recalcularse a partir de los datos de las filas 38–47.

![Figura 18. Estadísticos F almacenados como valores](capturas/CO/CO_18_fijos_prueba_F.png)

*Figura 18. Hoja «4. PRECI. (PRECI INTERME)» · celdas: `I67`, `I69`, `P67`, `P69`: los estadísticos y críticos F son valores fijos, no fórmulas recalculadas desde las lecturas.*

- Span: \(F=2,0767\), \(F_{\text{crítico}}=3,1789\); la hoja elige t con varianzas iguales (`I67`, `I69`, `I75`). Esto coincide con la nota de decisión que indica varianzas iguales si \(F<F_{\text{crítico}}\), pero contradice la explicación del informe.
- QC: \(F=0,7826\), \(F_{\text{crítico}}=0,3146\); la hoja elige varianzas desiguales (`P67`, `P69`, `P75`). Sin embargo, 0,3146 es el crítico inferior (recíproco de 3,1789): para una prueba bilateral, el cociente 0,7826 cae entre ambos críticos y no indica varianzas distintas. La fórmula `P75` compara con el crítico inferior como si fuera el superior; la conclusión narrativa de varianzas iguales coincide con la decisión bilateral correcta.

![Figura 19. Decisiones F de span y QC](capturas/CO/CO_19_decision_prueba_F.png)

*Figura 19. Hoja «4. PRECI. (PRECI INTERME)» · celdas: `P75` (error) e `I75` (planteamiento correcto, como referencia); `I67`, `I69`, `P67`, `P69` (contexto): span queda con varianzas iguales; para QC la fórmula usa el crítico inferior como umbral superior y selecciona incorrectamente varianzas desiguales.*

- En la tabla, `I91` y `P90` contienen los valores p de dos colas (0,365 y 0,302), mientras que `I92` y `P91` contienen los t críticos; esos cuatro resultados son valores fijos. Las fórmulas de decisión sí existen: `I102 = IF(I91<=I92,...)` y `P102 = IF(P90<=P91,...)`. Comparan el valor p con el t crítico, que son magnitudes distintas; por tanto, la decisión está mal planteada. Con \(\alpha=0,05\) establecido previamente, ambos valores p indicarían “no hay evidencia de diferencia significativa” si se compararan con ese nivel de significación. El criterio correcto para una prueba de dos colas es comparar \(|t|\) con el t crítico, o bien el valor p con el nivel de significación \(\alpha\).

![Figura 20. Valor p y t crítico para span](capturas/CO/CO_20_prueba_t_span.png)

*Figura 20. Hoja «4. PRECI. (PRECI INTERME)» · celdas: `I102` (rojo); `I91:I92` (contexto amarillo): la fórmula de decisión compara p con t crítico.*

![Figura 21. Valor p y t crítico para QC](capturas/CO/CO_21_prueba_t_qc.png)

*Figura 21. Hoja «4. PRECI. (PRECI INTERME)» · celdas: `P102` (rojo); `P90:P91` (contexto amarillo): la fórmula de decisión compara p con t crítico.*

- El relato del informe describe lo contrario de los resultados de las pruebas F de la hoja (`6.INFORME!A49:B49`): afirma varianzas desiguales para span y iguales para QC.

![Figura 22. Narrativa sobre varianzas en el informe](capturas/CO/CO_22_varianzas_informe.png)

*Figura 22. Hoja «6.INFORME» · celdas: `B49`: la narración contradice los resultados de las pruebas F.*

### Cálculo de incertidumbre

La hoja 5 presenta para cada nivel una desviación estándar, \(s/\sqrt{n}\) y su cociente relativo respecto del punto (`5. INCERTIDUMBRE!F36:Q39`). Por ejemplo, para 40 ppm:

- `N39 = H39/SQRT(K39)`: \(s/\sqrt{10}=0,02607\) ppm.
- `Q39 = N39/F39`: incertidumbre estándar relativa \(0,02607/40=0,0006517\), equivalente a 0,06517 %.

La fórmula de “incertidumbre combinada” tipo A (`Q40 = SQRT(SUMSQ(Q36:S39)`) combina los relativos de los cuatro niveles (10, 20, 30 y 40 ppm), no solo los componentes de un resultado a una concentración concreta. Después, `Q42 = Q40*T18*100` aplica \(k=2\) y expresa el resultado en porcentaje.

![Figura 23. Incertidumbre tipo A agregada entre niveles](capturas/CO/CO_23_tipoA_niveles.png)

*Figura 23. Hoja «5. INCERTIDUMBRE» · celdas: `Q36:Q40`, `Q42`: Q40 combina los cuatro niveles en un solo resultado y lo expande; no identifica una concentración individual.*

Para tipo B, la hoja divide cada incertidumbre expandida porcentual entre 200, equivalente a dividir por \(k=2\) y convertir de porcentaje a fracción (`T99:T103`). La incertidumbre combinada total se calcula como:

![Figura 24. Conversión de U porcentual a u estándar](capturas/CO/CO_24_division_200.png)

*Figura 24. Hoja «5. INCERTIDUMBRE» · celdas: `R99:T103`: se aplica división por 200 a cada porcentaje expandido, lo que presupone k=2 no documentado en el libro.*

- `T104 = SUM(T99:U103)`: suma lineal de cinco contribuciones estándar relativas.
- `T105` es texto, no fórmula: “U = 2 * µc * [ ]”.

![Figura 25. Suma lineal y expresión expandida incompleta](capturas/CO/CO_25_suma_lineal_expansion.png)

*Figura 25. Hoja «5. INCERTIDUMBRE» · celdas: `T104:T105`: T104 suma linealmente las contribuciones y T105 conserva un marcador vacío en vez de un cálculo.*

El valor de `T104` es 0,0110688; el informe declara 0,0112 —cifra que no corresponde al redondeo de `T104`, que sería 0,0111— y declara una incertidumbre expandida de 2,24 % del valor medido (`6.INFORME!A50:B50`, `A59`). El cálculo de combinación y la omisión del valor expandido calculado en la tabla requieren revisión (ver sección 4).

![Figura 26. Valores de incertidumbre declarados en el informe](capturas/CO/CO_26_incertidumbre_informe.png)

*Figura 26. Hoja «6.INFORME» · celdas: `A59`, `B50`: se consignan 0,0112 y 2,24 %.*

### Referencias normativas y método citado

El libro cita **U.S. EPA, 40 CFR, Título 40, Parte 50, Apéndice C**, método automático de referencia `RFCA-0506-158` (`6.INFORME!I16`). También menciona **CFR Part 53** para el límite de detección (`6.INFORME!A47:B47`). No cita EN 14625/14211/14212/14626 ni ISO como referencias del procedimiento. Los criterios de \(R^2\) remiten al procedimiento interno PO-AM-011 (comentarios de `1. LIN, CURV DE CAL Y SENSI!U46`, `U83`, `U120`); el informe menciona además PO-AM-005 (`6.INFORME!A61`).

## 4. Brechas desde la óptica GUM

1. **Mensurando y modelo insuficientemente definidos.** El formato presenta una respuesta de concentración directa, pero no define claramente si se estima la indicación del analizador, su error respecto del patrón, o la concentración corregida que se reportaría en campo. Falta explicitar el modelo, las correcciones aplicadas y los coeficientes de sensibilidad. El M2 del curso puede ayudar a construir ese modelo para CO; no debe trasladarse sin más el modelo físico de O₃.

2. **Combinación de incertidumbres no conforme al modelo habitual GUM.** `T104` suma linealmente las contribuciones independientes; para contribuciones estándar no correlacionadas, corresponde normalmente la suma cuadrática. Si se usan exactamente las contribuciones relativas consignadas en `T99:T103`, su combinación cuadrática es aproximadamente 0,005894 (≈0,0059), no 0,01107; con \(k=2\), sería aproximadamente 1,18 %, sujeto a validar las fuentes, coberturas e independencia. No se puede sustituir el valor declarado sin confirmar esas premisas.

3. **Componentes tipo A agregados entre concentraciones.** `Q40` combina los cuatro niveles de verificación en un solo número. Para reportar incertidumbre a una concentración concreta, debe estimarse la contribución apropiada para ese nivel o definir y justificar un modelo de dependencia con la concentración.

4. **Resolución: divisor y unidades por revisar.** La fórmula `T89=I18/SQRT(6)` produce 0,004082 ppm. Si 0,01 ppm es el incremento de resolución de un indicador digital y se supone redondeo uniforme dentro de ±0,005 ppm, el divisor habitual sería \(\sqrt{12}\) aplicado al incremento, es decir \(u=q/\sqrt{12}\), no \(q/\sqrt6\). Hay que confirmar qué representa exactamente “división de escala” y justificar su distribución y límites. En el libro, esta contribución llega al resumen por la cadena `T89` → `T90 = T89/40` (relativa a 40 ppm) → `T91 = T90·T18·100` (0,0204 %, expandida) → `T17` → `R102` → `T102 = R102/200` (0,000102); es decir, equivale a 0,00408 ppm referida al span de 40 ppm, la misma cifra usada en el presupuesto de la sección 5. Además, la primera hoja declara la resolución en ppb (`T15`) y la hoja de incertidumbre en ppm (`I18`).

![Figura 27. Divisor empleado para la resolución](capturas/CO/CO_27_resolucion_raiz6.png)

*Figura 27. Hoja «5. INCERTIDUMBRE» · celdas: `T89`: la fórmula usa q/√6; bajo redondeo uniforme en ±q/2, el divisor habitual es √12.*

![Figura 28. Incremento q usado en el presupuesto](capturas/CO/CO_28_resolucion_base.png)

*Figura 28. Hoja «5. INCERTIDUMBRE» · celdas: `I18`: el incremento de resolución usado en el cálculo es 0,01 ppm; su distribución y límites requieren justificación.*

5. **Coeficientes de sensibilidad, cobertura y correlaciones no explícitos.** La tabla resume porcentajes, pero no documenta un modelo de medición, sensibilidad de cada entrada, grados de libertad, distribuciones, covarianzas o justificación de independencia. En el presupuesto didáctico de la sección 5 se toma sensibilidad unitaria para contribuciones expresadas en ppm; es una simplificación, no algo acreditado por el archivo.

6. **Cobertura de las incertidumbres de calibrador y cilindro no demostrada.** Los valores 0,54 %, 0,42 % y 0,9 % se denominan expandidos, pero no se identifica el certificado, el \(k\) de cada certificado (la hoja solo declara un factor general \(k=2\) en `T18`, sin vincularlo a `T14:T16`), el nivel de confianza, el rango, ni si ya incluyen repetibilidad, estabilidad, correcciones o contribuciones comunes. Dividir entre 200 supone que los porcentajes son incertidumbres expandidas relativas con \(k=2\), supuesto que debe confirmarse.

![Figura 29. Porcentajes de incertidumbre tipo B sin trazabilidad documental visible](capturas/CO/CO_29_inc_tiposB_sin_respaldo.png)

*Figura 29. Hoja «5. INCERTIDUMBRE» · celdas: `T14:T16`: los porcentajes están ingresados como valores fijos; la hoja no identifica en estas celdas certificado ni vigencia, ni vincula estos valores con el factor general k = 2 de `T18`.*

7. **Posible doble conteo.** El tipo A se deriva de las series de verificación; puede incluir variación de calibrador y analizador. El presupuesto agrega por separado incertidumbres del calibrador y del cilindro sin demostrar qué variabilidad ya está incluida en las mediciones ni separar calibración del patrón de la dispersión observada.

8. **Cero e intercepto no tratados apropiadamente.** El porcentaje de error en cero divide por cero y produce `#DIV/0!` (`1. LIN, CURV DE CAL Y SENSI!D55`, `D92`, `D129`). Las respuestas medias en cero de 0,48–0,63 ppm e interceptos de 0,32–0,44 ppm no se comparan con un criterio explícito en el análisis multipunto.

9. **Criterios y registros con inconsistencias.** Hay unidades mezcladas en encabezados que dicen ppb y valores en ppm (por ejemplo, `3. PRECI. (REPETI), EXA Y VER!G35:O37`). El span aparece como 400 ppb en el informe, pero como 40 ppm en las tablas (`6.INFORME!A48:B48`). También hay discrepancias sobre selección de pruebas F y el criterio de temperatura de 19 °C.

![Figura 30. Span descrito en la hoja de informe](capturas/CO/CO_30_span_informe.png)

*Figura 30. Hoja «6.INFORME» · celdas: `B48`: el relato denomina el punto “Span (400 ppb)”, aunque las tablas usan un nivel de 40 ppm; debe confirmarse y unificarse la unidad.*

10. **Alcance de la incertidumbre.** La incertidumbre se presenta como porcentaje de la lectura, pero no identifica el nivel al que aplica, el modelo de corrección, el rango validado o si pretende cubrir medición ambiental en operación. La estimación basada en una verificación no demuestra por sí sola que cubra deriva, muestreo, variación entre días ni desempeño de largo plazo.

## 5. Aplicación en la capacitación

Los módulos revisados están orientados principalmente a O₃ y NOₓ; son transferibles los razonamientos GUM, pero no las ecuaciones físicas, los datos ni los criterios numéricos de esos gases.

| Módulo | Aplicación concreta de este formato |
|---|---|
| **M1 — Trazabilidad** | Dibujar la cadena cilindro certificado → calibrador → analizador, usando el número de cilindro y certificado como datos de ejemplo. Ejercicio: listar la evidencia faltante —incertidumbre certificada, correcciones, fechas de calibración/vencimiento y alcance— y distinguir lo declarado en una hoja de lo respaldado por certificado. |
| **M2 — Modelo de medición** | Definir el mensurando para una verificación a 40 ppm. Partir de salida del calibrador y respuesta del APMA-370; discutir cero/intercepto, error, pendiente y si se aplicará una corrección. Comparar qué cambia si se reporta indicación directa frente a concentración corregida. |
| **M3 — Conceptos GUM** | Con `5. INCERTIDUMBRE!F39:H39`, calcular \(s/\sqrt n=0,08244/\sqrt{10}=0,02607\) ppm y su relativo a 40 ppm: 0,06517 %. Convertir los valores expandidos de 0,54 %, 0,42 % y 0,9 % a incertidumbres estándar, dejando explícita la hipótesis \(k=2\). Contrastar suma lineal con combinación cuadrática. |
| **M4 — Presupuesto del analizador** | Auditar la tabla de incertidumbre de la hoja 5. Identificar unidades, distribución, divisor, cobertura, sensibilidad y posible doble conteo para cada término. Señalar que el valor de resolución debe revisarse y que el presupuesto actual mezcla componentes de varios niveles de concentración. |
| **M5 — Patrones de transferencia** | Usar las tres curvas (`1. LIN, CURV DE CAL Y SENSI!S39:U43`, `S76:U80`, `S113:U117`) para calcular pendientes, interceptos y residuos. Ejercicio: comprobar \(R^2\), evaluar la deriva del cero entre series y proponer un criterio de aceptación predefinido para intercepto y error por punto, sin presentar como requisito CO los límites didácticos de otros gases. |
| **M6 — NO/NO₂/NOₓ** | Comparación metodológica: explicar que las fuentes específicas de NOₓ —convertidor, eficiencia o canales diferenciales— no aplican a CO; usar el ejemplo para mostrar que en CO también hay que modelar dependencias y entradas comunes (por ejemplo, calibrador compartido), en vez de asumir independencia automáticamente. |
| **M7 — Taller** | Revisar de extremo a extremo datos, modelo, presupuesto, conformidad y declaración. Ejercicios: calcular el presupuesto ilustrativo a 40 ppm que sigue; corregir la lógica de pruebas t; separar “cumple el criterio” de “incertidumbre estimada”; redactar una conclusión con limitaciones. |

### Esbozo de presupuesto ilustrativo a 40 ppm

Este presupuesto preliminar usa el nivel de 40 ppm de la primera curva. La respuesta media del analizador allí es 40,072 ppm (`1. LIN, CURV DE CAL Y SENSI!M53`); se expresa la incertidumbre en torno a una concentración de referencia aproximada de 40 ppm. Se supone, solo para el ejercicio, que las incertidumbres porcentuales de tipo B son expandidas con \(k=2\), que sus componentes son independientes y que el modelo tiene sensibilidad unitaria para los términos absolutos. Hay que validar esos supuestos antes de considerarlo presupuesto del método.

| Fuente | Valor usado | Distribución / divisor asumido | \(u\) estándar | Coef. sensibilidad | Contribución estándar |
|---|---:|---|---:|---:|---:|
| Repetibilidad tipo A a 40 ppm (`5. INCERTIDUMBRE!H39`, `K39`, `N39`) | \(s=0,08244\) ppm; \(n=10\) | Normal/t; \(s/\sqrt{n}\) | 0,02607 ppm | 1 | 0,02607 ppm |
| Calibrador, salida de gas (`5. INCERTIDUMBRE!T16`, `T100`) | \(U_\text{rel}=0,42\%\) | Expandida / \(k=2\) | \(40(0,42\%/2)=0,0840\) ppm | 1 | 0,0840 ppm |
| Calibrador, salida de aire (`5. INCERTIDUMBRE!T15`, `T101`) | \(U_\text{rel}=0,54\%\) | Expandida / \(k=2\) | \(40(0,54\%/2)=0,1080\) ppm | 1 | 0,1080 ppm |
| Resolución del analizador (`5. INCERTIDUMBRE!I18`, `T89`) | \(q=0,01\) ppm | El archivo usa \(\sqrt6\); requiere justificación | 0,00408 ppm según el archivo | 1 | 0,00408 ppm |
| Cilindro de referencia (`5. INCERTIDUMBRE!T14`, `T103`) | \(U_\text{rel}=0,9\%\) | Expandida / \(k=2\) | \(40(0,9\%/2)=0,1800\) ppm | 1 | 0,1800 ppm |

Con combinación cuadrática bajo esas hipótesis: \(u_c \approx 0,2276\) ppm; \(U(k=2)\approx0,4553\) ppm, equivalente a aproximadamente 1,14 % expandido respecto de 40 ppm. Es un cálculo didáctico: no sustituye la incertidumbre de calibración documentada ni resuelve los problemas de cobertura, correlación, posible doble conteo o selección del punto.

## 6. Datos sensibles e identificadores a anonimizar

Antes de usar el material fuera del equipo autorizado del cliente, anonimizar:

- Personas: nombres de analistas en `1. LIN, CURV DE CAL Y SENSI!I25:T25` y hojas repetidas; nombres del informe en `6.INFORME!B11:B12`.
- Cliente y ubicación: nombre de laboratorio y dirección en `6.INFORME!B9`.
- Identificadores del equipo, cilindro y certificado: serie del analizador `9MJV3D5A`, serie del generador, serie del calibrador, número de cilindro y número de certificado en las celdas de identificación citadas arriba.
- Números de procedimientos internos (`PO-TM-006`, `PO-AM-005`, `PO-AM-011`) y metadatos documentales si el cliente los considera internos.
- Fechas exactas de la campaña, si pueden identificar una operación o ubicación. Para ejercicios se pueden conservar valores metrológicos representativos y reemplazar fechas por “día 1/2/3”.

Los datos numéricos de desempeño —curvas, lecturas, desviaciones e incertidumbres— también deben desasociarse de la marca, el serial y el cliente antes de compartirlos como caso de capacitación.

## Anexo — Índice de capturas

| Figura | Hoja | Celdas | Error ilustrado | Archivo |
|---:|---|---|---|---|
| 1 | `1. LIN, CURV DE CAL Y SENSI` | `T2:T3` | Fecha documental 2023 y versión 2 anteriores a ensayos de 2026 | `CO_01_version_fecha.png` |
| 2 | `6.INFORME` | `J2:J3` | Fecha documental 2023 y versión 1 frente a versión 2 de las hojas de cálculo | `CO_02_version_informe.png` |
| 3 | `1. LIN, CURV DE CAL Y SENSI` | `T15` | Resolución 0,01 rotulada en ppb | `CO_03_resolucion_ppb.png` |
| 4 | `5. INCERTIDUMBRE` | `I18` | Resolución 0,01 consignada en ppm | `CO_04_resolucion_ppm.png` |
| 5 | `1. LIN, CURV DE CAL Y SENSI` | `I15` | Intervalo de temperatura aprobado: 20–30 °C | `CO_05_rango_temperatura.png` |
| 6 | `1. LIN, CURV DE CAL Y SENSI` | `N117:N126` | Temperatura de 19 °C en la tercera serie | `CO_06_temperatura_fuera_rango.png` |
| 7 | `1. LIN, CURV DE CAL Y SENSI` | `E53`, `D55` | Cero alto y error porcentual `#DIV/0!` en curva 1 | `CO_07_cero_div0_serie1.png` |
| 8 | `1. LIN, CURV DE CAL Y SENSI` | `E90`, `D92` | Cero alto y error porcentual `#DIV/0!` en curva 2 | `CO_08_cero_div0_serie2.png` |
| 9 | `1. LIN, CURV DE CAL Y SENSI` | `E127`, `D129` | Cero alto y error porcentual `#DIV/0!` en curva 3 | `CO_09_cero_div0_serie3.png` |
| 10 | `1. LIN, CURV DE CAL Y SENSI` | `T44:T45` | Intercepto 0,323 ppm sin criterio explícito | `CO_10_intercepto_curva1.png` |
| 11 | `1. LIN, CURV DE CAL Y SENSI` | `T82` | Intercepto 0,439 ppm sin criterio explícito | `CO_11_intercepto_curva2.png` |
| 12 | `1. LIN, CURV DE CAL Y SENSI` | `T119` | Intercepto 0,380 ppm sin criterio explícito | `CO_12_intercepto_curva3.png` |
| 13 | `2. LIMITES` | `N33:N35` | Etiqueta 0,4 ppm y lecturas 0,04 ppm no compatibles con 80 % de FE=50 ppm | `CO_13_span_escala.png` |
| 14 | `3. PRECI. (REPETI), EXA Y VER` | `G35:O37` | Cero, span y QC rotulados en ppb con niveles/lecturas en ppm | `CO_14_unidades_repetibilidad.png` |
| 15 | `4. PRECI. (PRECI INTERME)` | `J32`, `Q32` | Misma fecha registrada para ambos analistas | `CO_15_fecha_analistas.png` |
| 16 | `6.INFORME` | `B45:B46` | Criterio de pendiente 1 ± 0,05 citado pero sin evaluación | `CO_16_criterio_pendiente.png` |
| 17 | `2. LIMITES` | `K34:K58` | Marcas horarias; intervalo del protocolo requiere confirmación de ejecución | `CO_17_intervalos_limites.png` |
| 18 | `4. PRECI. (PRECI INTERME)` | `I67`, `I69`, `P67`, `P69` | Estadísticos y críticos F guardados como valores fijos | `CO_18_fijos_prueba_F.png` |
| 19 | `4. PRECI. (PRECI INTERME)` | `I67`, `I69`, `I75`, `P67`, `P69`, `P75` | Para QC, P75 compara F con el crítico inferior y elige varianzas desiguales incorrectamente | `CO_19_decision_prueba_F.png` |
| 20 | `4. PRECI. (PRECI INTERME)` | `I91:I92`, `I102` | Comparación incorrecta entre valor p y t crítico para span | `CO_20_prueba_t_span.png` |
| 21 | `4. PRECI. (PRECI INTERME)` | `P90:P91`, `P102` | Comparación incorrecta entre valor p y t crítico para QC | `CO_21_prueba_t_qc.png` |
| 22 | `6.INFORME` | `B49` | Narrativa sobre varianzas contradice las decisiones de las pruebas F | `CO_22_varianzas_informe.png` |
| 23 | `5. INCERTIDUMBRE` | `Q36:Q40`, `Q42` | Incertidumbre tipo A agrega varios niveles en un único resultado | `CO_23_tipoA_niveles.png` |
| 24 | `5. INCERTIDUMBRE` | `R99:T103` | División de incertidumbres expandidas por 200 sin k documentado | `CO_24_division_200.png` |
| 25 | `5. INCERTIDUMBRE` | `T104:T105` | Suma lineal y expresión expandida incompleta | `CO_25_suma_lineal_expansion.png` |
| 26 | `6.INFORME` | `A59`, `B50` | Se consignan 0,0112 y 2,24 % | `CO_26_incertidumbre_informe.png` |
| 27 | `5. INCERTIDUMBRE` | `T89` | Divisor de resolución \(\sqrt6\) sin justificación | `CO_27_resolucion_raiz6.png` |
| 28 | `5. INCERTIDUMBRE` | `I18` | Incremento q empleado en el presupuesto, unidad ppm | `CO_28_resolucion_base.png` |
| 29 | `5. INCERTIDUMBRE` | `T14:T16` | Porcentajes tipo B fijos sin certificado, k ni vigencia visibles | `CO_29_inc_tiposB_sin_respaldo.png` |
| 30 | `6.INFORME` | `B48` | Span referido como 400 ppb frente a 40 ppm en las tablas | `CO_30_span_informe.png` |
