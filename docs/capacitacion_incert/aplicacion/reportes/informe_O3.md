# Informe de revisión metrológica — FO-AM-132-02, verificación de O₃

> **Alcance de la revisión:** lectura directa del contenido OOXML del libro, incluidas hojas, valores almacenados, fórmulas, nombres definidos, validaciones y comentarios. Se revisó el archivo sin modificarlo. Las fechas se interpretan como fechas Excel; conviene confirmarlas contra el registro original.

## 1. Estructura

El libro tiene **seis hojas visibles**, sin nombres definidos ni validaciones de datos detectadas. Los rangos indicados son los rangos usados de las hojas, no necesariamente el área impresa.

| Hoja | Rango | Propósito y contenido relevante |
|---|---:|---|
| `1. LIN, CURV DE CAL Y SENSI` | `B1:X168` | Identificación del analizador y calibradores; tres curvas multipunto, con diez lecturas por nivel en cada curva; promedios y desviaciones; regresión pendiente/intercepto/R²; cálculo de sensibilidad. Datos principales en `C10:U23`, curvas en filas `37:54`, `74:91`, `111:128` y sensibilidad en `J148:N154`. |
| `2. LIMITES` | `B1:W69` | Prueba de ruido/límite detectable con 25 lecturas de cero y 25 de span. Datos en `J31:O58`; fórmulas de cuadrados, desviación estándar y `LDLMAX`. |
| `3. PRECI. (REPETI), EXA Y VER` | `B1:Z76` | Diez repeticiones para cero, span de 400 ppb y QC de 80 ppb; porcentajes de error/recuperación y aceptación en `F32:R53`. |
| `4. PRECI. (PRECI INTERME)` | `B1:W103` | Dos bloques de diez resultados cada uno para span y QC; estadística descriptiva, prueba F y pruebas t. Rangos principales `G32:R50` y `H54:P100`. |
| `5. INCERTIDUMBRE` | `B1:W159` | Incertidumbre Tipo A en cuatro niveles, componentes Tipo B y resumen. Tipo A: `F33:Q40`; entradas Tipo B: `D45:T89`; resumen: `D95:T103`. |
| `6. INFORME` | `A1:O61` | Informe narrativo con objetivo, método, metodología, análisis, conclusiones y declaración de conformidad. La referencia metodológica y conclusiones están en `A14:I16` y `A38:B61`. |

Los comentarios en `U44`, `U81` y `U118` de la primera hoja indican que el criterio de aceptación de R² procede del procedimiento interno **PO-AM-011**. No aparecen vencimientos ni números de certificados para los calibradores o el fotómetro.

## 2. Datos del equipo y la verificación

### Analizador y equipos auxiliares

- **Analizador:** HORIBA, modelo **APOA-370**, serie **1FXNS3SH** (`1. LIN, CURV DE CAL Y SENSI!I10:I12`; repetido en otras hojas).
- Técnica consignada: espectrometría de absorción UV (`1. LIN, CURV DE CAL Y SENSI!I14`).
- Fondo de escala: **500 ppb**; span: **400 ppb**; QC: **80 ppb**; rango de operación: **0–500 ppb**; resolución consignada: **0,01 ppb** (`1. LIN, CURV DE CAL Y SENSI!T10:T14`).
- Rango de temperatura aprobado: **20–30 °C** (`1. LIN, CURV DE CAL Y SENSI!I15`). En las tres curvas la temperatura ambiente registrada es de 18–20 °C y la del shelter de 23–24 °C. La curva 2 registra 18 °C de ambiente, por debajo del rango aprobado; debe aclararse si el criterio de 20–30 °C aplica al ambiente, al shelter o al equipo (`1. LIN, CURV DE CAL Y SENSI!N41:O50`, `N78:O87`, `N115:O124`).

![Figura 1. Temperatura ambiente por debajo del rango aprobado](capturas/O3/O3_01_temperatura_fuera_rango.png)

*Figura 1. Hoja «1. LIN, CURV DE CAL Y SENSI» · celdas: N78:N87: la hoja declara 20–30 °C, pero las diez lecturas de ambiente de la curva 2 son 18 °C. Debe aclararse la condición medida y su aceptación frente al rango aprobado.*

- Generador de aire cero: **Sabio 1001**, serie **3071519** (`1. LIN, CURV DE CAL Y SENSI!F19:U19`).
- Calibrador/generador de ozono: **Environics 6103**, serie **9197** (`1. LIN, CURV DE CAL Y SENSI!F21:U21`).
- **No se identifican cilindros patrón**, algo coherente con generación dinámica de O₃, pero faltan los certificados, la incertidumbre y trazabilidad documentada del calibrador/generador, el fotómetro y el aire cero. Tampoco hay vencimientos o periodos de vigencia consignados.

### Puntos, lecturas y fechas

- **Curvas multipunto:** cero y puntos nominales de 100, 200, 300 y 400 ppb. Cada curva tiene diez repeticiones por nivel (`1. LIN, CURV DE CAL Y SENSI!D41:M50`, `D78:M87`, `D115:M124`). Las concentraciones reales de salida del calibrador y respuestas del analizador se registran en pares de columnas; los valores de resumen se enlazan a las curvas (`S37:U41`, `S74:U78`, `S111:U115`).
  - Curva 1: fecha serial 45343 (**21-feb-2024**); pendiente 0,99624, intercepto 0,74763, R² 0,999993 (`1. LIN, CURV DE CAL Y SENSI!U34`, `T42:T44`).
  - Curva 2: fecha serial 45344 (**22-feb-2024**); pendiente 0,99863, intercepto 0,68357, R² 0,999996 (`U71`, `T79:T81`).
  - Curva 3: fecha serial 45345 (**23-feb-2024**); pendiente 1,00160, intercepto 0,09222, R² 0,999995 (`U108`, `T116:T118`).
- **Ruido/límite detectable:** 25 lecturas de cero y 25 de span cercanas a 0,4 ppm, a intervalos de dos minutos (`2. LIMITES!J32:O56`). La hoja usa unidades rotuladas en ppm en los encabezados, pero no rotula las unidades de los resultados estadísticos; la conversión a ppb debe quedar explícita al reutilizarla.

![Figura 2. Resultados estadísticos sin unidad explícita](capturas/O3/O3_02_unidad_limite_detectable.png)

*Figura 2. Hoja «2. LIMITES» · celdas: L57:L58, N57:N58: las estadísticas derivadas de lecturas en ppm no indican unidad. Debe rotularse la unidad de salida o explicitarse la conversión a ppb al trasladar el resultado al informe.*

- **Repetibilidad/exactitud/veracidad:** diez repeticiones de cero, span y QC (`3. PRECI. (REPETI), EXA Y VER!F32:R53`). Los resultados medios son aproximadamente 1,042 ppb para cero, 402,685 ppb para span y 79,993 ppb para QC (`F46:P46`).
- **Precisión intermedia:** dos conjuntos de diez observaciones para span y QC (`4. PRECI. (PRECI INTERME)!G36:K45`, `N36:R45`). Ambos bloques consignan analista “1” (`J29` y `Q29`) y la misma fecha serial 45344 (**22-feb-2024**, `J30`, `Q30`), pese a que el informe describe una comparación entre dos analistas.

![Figura 3. Identificadores iguales en ambos bloques](capturas/O3/O3_03_identificadores_precision_intermedia.png)

*Figura 3. Hoja «4. PRECI. (PRECI INTERME)» · celdas: J29, Q29, J30, Q30: los dos bloques están identificados como analista 1 y con fecha 22-feb-2024. Así no se documenta la variación entre analistas ni entre días que el informe atribuye al estudio.*

- El encabezado/documento muestra fecha serial 45029 (**13-abr-2023**) (`1. LIN, CURV DE CAL Y SENSI!T2`, equivalente en las demás hojas), mientras que los ensayos principales son de febrero de 2024. El informe indica fecha de elaboración serial 44981 (**24-feb-2023**, `6. INFORME!B10`). Las fechas y la edición del formato requieren conciliación documental.

![Figura 4. Fechas del formato y del ensayo](capturas/O3/O3_04_fechas_documentales.png)

*Figura 4. Hoja «1. LIN, CURV DE CAL Y SENSI» · celdas: T2, U34: el documento está fechado 13-abr-2023 y la curva 1, 21-feb-2024. Debe confirmarse la versión vigente del formato y la fecha real de elaboración/ejecución.*

- No se registran presión, humedad, condiciones de flujo, tiempos de estabilización ni identificación de ubicación de muestreo, salvo las temperaturas de ambiente y shelter en las curvas.

## 3. Cálculos que ya hace el formato

### Linealidad, curva y sensibilidad

| Celda(s) | Fórmula / resultado guardado | Significado |
|---|---|---|
| `1. LIN, CURV DE CAL Y SENSI!D51` | `AVERAGE(D41:D50)` | Promedio del punto cero de la curva 1; hay promedios equivalentes en las filas 88 y 125. |
| `1. LIN, CURV DE CAL Y SENSI!D52` | `STDEV(D41:D50)` | Desviación estándar de las repeticiones; análogo para los demás puntos y curvas. |
| `1. LIN, CURV DE CAL Y SENSI!T42` | `SLOPE(U37:U41,T37:T41)` | Pendiente de la curva 1: respuesta vs concentración de salida del calibrador. Fórmulas equivalentes en `T79` y `T116`. |
| `1. LIN, CURV DE CAL Y SENSI!T43` | `INTERCEPT(U37:U41,T37:T41)` | Intercepto de la regresión; fórmulas equivalentes en `T80` y `T117`. |
| `1. LIN, CURV DE CAL Y SENSI!T44` | `RSQ(U37:U41,T37:T41)` | R². `U44`: `IF(T44>=0.995,"CUMPLE","NO CUMPLE")`; criterios paralelos en `U81` y `U118`. |
| `1. LIN, CURV DE CAL Y SENSI!F53` | `(ABS(F51-G51)/F51)*100` | Error porcentual entre salida del calibrador y respuesta media; equivalentes en `H53`, `J53`, `L53` y curvas posteriores. |
| `1. LIN, CURV DE CAL Y SENSI!F54` | `(G52/G51)*100` | RSD porcentual calculado con desviación de la respuesta y promedio; equivalentes en otros niveles. |
| `1. LIN, CURV DE CAL Y SENSI!N151` | `AVERAGE(N148:Q150)` | Promedio de pendientes. |
| `1. LIN, CURV DE CAL Y SENSI!N152` | `STDEVA(N148:Q150)` | Desviación entre pendientes. |
| `1. LIN, CURV DE CAL Y SENSI!N153:N154` | `N151+N152`; `N151-N152` | Sensibilidad reportada como promedio más/menos una desviación. No es un intervalo de incertidumbre GUM ni sustituye la incertidumbre de pendiente. |

**Observación importante:** `1. LIN, CURV DE CAL Y SENSI!G51` y `G52` contienen fórmulas (`=AVERAGE(G41:G50)` y `=STDEV(G41:G50)`, respectivamente) y valores calculados. Estas celdas permiten auditar el promedio y la desviación estándar de las diez lecturas.

### Ruido/límite detectable

- `2. LIMITES!M32:O56`: cuadrados de lecturas (`+L32^2`, `+N32^2` y celdas análogas).
- `2. LIMITES!L57`: `SQRT(1/24*(SUM(M32:M56)-1/25*(SUM(L32:L56)^2)))`; desviación estándar de las 25 lecturas de cero.
- `2. LIMITES!L58`: `+L57*2`; `2. LIMITES!N57:N58` repiten el cálculo para span.
- Valores guardados: cero, `s=0,00003379 ppm` y `LDLMAX=0,00006758 ppm` (aprox. 0,0338 y 0,0676 ppb); span, `s=0,00047689 ppm` y `LDLMAX=0,00095379 ppm` (aprox. 0,477 y 0,954 ppb).
- El informe declara el límite detectable de cero como **0,06 ppb** (`6. INFORME!A47:B47`, `A56:B56`). El valor almacenado equivale a 0,0676 ppb, que redondeado a dos decimales es 0,07 ppb; la cifra del informe corresponde a un truncamiento, no a un redondeo.

### Repetibilidad, error, recuperación y criterios

- `3. PRECI. (REPETI), EXA Y VER!M36`: `ABS((K36-L36)/K36)*100`; error porcentual en span. `N36`: `(L36/K36)*100`; recuperación. Fórmulas equivalentes para las diez observaciones y el QC.
- `3. PRECI. (REPETI), EXA Y VER!K46:P46`: promedios de concentraciones patrón y respuesta.
- `3. PRECI. (REPETI), EXA Y VER!K52`: `(ABS(K46-L46)/K46)*100`; veracidad como error de la media. `K53`: `(L46/K46)*100`; recuperación media. Análogo en QC, `O52:O53`.
- `3. PRECI. (REPETI), EXA Y VER!K49`: `IF(AND(L46>=371.6,L46<=428.4),"CUMPLE","NO CUMPLE")`; aceptación del span por banda ±7,1 %. `O49` hace lo propio para QC, 74,32–85,68 ppb. El cero se evalúa por separado (`G49`, `IF(AND(H46>=-3.1,H46<=3.1),...)`).
- Los comentarios de `1. LIN, CURV DE CAL Y SENSI!U44`, `U81` y `U118` vinculan el criterio R²≥0,995 al procedimiento interno PO-AM-011. El informe cita además 40 CFR Part 50, Appendix D y el método equivalente **EQOA-0506-160**.

### Precisión intermedia y pruebas estadísticas

- En `4. PRECI. (PRECI INTERME)!H46:K47` y `O46:R47`: promedio y desviación estándar por bloque; `H48`, `J48`, `O48`, `Q48` calculan diferencias relativas, pero **sin multiplicar por 100**.
- `4. PRECI. (PRECI INTERME)!H49`, por ejemplo, usa `(I47/I46)*100`; el valor guardado es 0,1872, correspondiente a porcentaje. En cambio, las celdas de “% Error” se guardan como fracción. Las etiquetas y escalas no son uniformes.

![Figura 5. Fracción presentada bajo rótulo de porcentaje](capturas/O3/O3_05_fraccion_porcentaje.png)

*Figura 5. Hoja «4. PRECI. (PRECI INTERME)» · celdas: H48, J48, H49, J49: “% Error” se calcula como razón sin ×100 (0,00 mostrado), mientras el coeficiente de variación sí se expresa en porcentaje. Deben unificarse la escala y el formato numérico para evitar comparar magnitudes distintas.*

- La hoja presenta varianzas, F, grados de libertad, valores p y estadísticas t. Para span, `I65=101,87` supera `I67=3,179`, por lo que `I73` indica varianzas desiguales; para QC, `P65=2,506` no supera `P67=3,179`, por lo que `P73` indica varianzas iguales.

![Figura 6. Prueba F: varianzas desiguales para span](capturas/O3/O3_06_prueba_f_varianzas.png)

*Figura 6. Hoja «4. PRECI. (PRECI INTERME)» · celdas: I65, I67, I73: la prueba F clasifica span como varianzas desiguales. Esto contradice la conclusión narrativa de la hoja 6, que afirma que para ambas concentraciones se analizaron varianzas iguales; deben reconciliarse el resultado y el texto.*

- `4. PRECI. (PRECI INTERME)!I99:I100` y `P99:P100` redactan conclusiones con referencias no coherentes: `I99` compara un crítico t con un valor p y `I100` compara el crítico de dos colas con `I90`, que está vacío. La lógica no compara estadístico t con t crítico como describe la nota de la misma hoja. La etiqueta “una cola” también se usa donde se muestran y deciden resultados de dos colas.

![Figura 7. Comparación incoherente en las pruebas t](capturas/O3/O3_07_prueba_t_criterio.png)

*Figura 7. Hoja «4. PRECI. (PRECI INTERME)» · celdas: I87:I90, I99:I100: las decisiones se implementan con comparaciones entre valores p y críticos de t, y el bloque de span acepta la alternativa. Debe definirse una prueba y una regla de decisión coherentes (estadístico frente a crítico, o p frente a α), con colas correctamente identificadas.*

- El informe concluye que no hay diferencia significativa entre analistas, condiciones ambientales y días (`6. INFORME!A49:B49`), pero los campos visibles identifican ambos bloques como analista 1 y la misma fecha. Esa conclusión no queda respaldada por los identificadores consignados.

### Incertidumbre existente

- Tipo A: `5. INCERTIDUMBRE!N34` usa `H34/SQRT(K34)`; `Q34` divide por el punto (`N34/F34`). Se repite en puntos de 100, 200, 300 y 400 ppb (`F34:Q37`). Los datos se vinculan a la primera curva (`5. INCERTIDUMBRE!F34:H37` → hoja 1).

![Figura 8. Tipo A como incertidumbre de la media](capturas/O3/O3_08_tipo_a_y_normalizacion.png)

*Figura 8. Hoja «5. INCERTIDUMBRE» · celdas: N34, Q34 (apoyo: F34, H34, K34): N34 calcula s/√10 y Q34 lo normaliza por el punto. Esta estimación describe la media de diez repeticiones bajo condiciones compatibles; no equivale automáticamente a la incertidumbre de una lectura individual o de campo.*

- `5. INCERTIDUMBRE!Q38`: `SQRT(SUMSQ(Q34:S37))`; combina en cuadratura las contribuciones Tipo A normalizadas de los cuatro niveles. `Q40`: `Q38*T17*100`; expande con k=2 y convierte a porcentaje. Resultado guardado: **0,8651 %** (`Q40`).

![Figura 9. Combinación Tipo A de los cuatro niveles](capturas/O3/O3_09_tipo_a_combinacion_niveles.png)

*Figura 9. Hoja «5. INCERTIDUMBRE» · celdas: Q34:S37, Q38, Q40: Q38 combina en cuadratura las contribuciones relativas de Tipo A de los cuatro niveles; Q40 las expande con k=2 y las expresa en porcentaje.*

- Tipo B: se consignan incertidumbres expandidas de calibrador/salida de aire (0,54 %), calibrador/salida de gas (0,42 %) y fotómetro (0,62 %) en `5. INCERTIDUMBRE!T13:T15`. No se aportan certificados ni sus factores de cobertura. La resolución se transforma mediante `T87=I18/SQRT(6)`, donde `I18=0,01 ppb`, y se normaliza por 400 ppb (`T88`).

![Figura 10. Entradas Tipo B sin soporte documental](capturas/O3/O3_10_tipo_b_sin_soporte.png)

*Figura 10. Hoja «5. INCERTIDUMBRE» · celdas: T13:T15: las incertidumbres se incorporan como valores fijos (0,62 % de fotómetro, 0,54 % de salida de aire y 0,42 % de salida de gas del calibrador), sin fórmulas ni referencia visible a certificados o factores k. Debe documentarse el origen, la cobertura y el alcance antes de tratarlas como incertidumbres estándar.*

![Figura 11. División de la resolución entre raíz de seis](capturas/O3/O3_11_division_raiz6.png)

*Figura 11. Hoja «5. INCERTIDUMBRE» · celdas: I18, T87:T88: la resolución de 0,01 ppb se divide por √6 y luego se normaliza por 400 ppb. Para un indicador digital, lo habitual es usar u=q/√12, equivalente a una distribución rectangular de ±q/2; el uso de q/√6 requiere justificación explícita. También debe confirmarse que el divisor corresponde a la resolución del analizador y al mensurando.*

- En el resumen, `5. INCERTIDUMBRE!T97:T101` convierte los porcentajes expandidos a valores relativos dividiendo entre 200. La celda `T102` usa `SUM(T97:U101)` y guarda **0,012235**. El informe lo presenta como incertidumbre combinada relativa y luego calcula \(U=2 \times 0,0122 \times C_{\text{muestra}}\) (`6. INFORME!A59:B59`).

![Figura 12. Conversión entre 200 y suma lineal del presupuesto](capturas/O3/O3_12_divisor_200_suma_lineal.png)

*Figura 12. Hoja «5. INCERTIDUMBRE» · celdas: T97:T102 (apoyo: R97:R101): las contribuciones se dividen entre 200 sin que el libro documente el factor de cobertura/base. T102 = SUM(T97:U101) suma linealmente cuando debería combinar en cuadratura; el rango incluye la columna U, que está vacía y no altera el resultado. Debe reconstruirse cada contribución estándar con su k y punto de aplicación, y combinar contribuciones independientes en cuadratura (o declarar covarianzas).*

![Figura 13. Incertidumbre llamada combinada en el informe](capturas/O3/O3_13_incertidumbre_informe.png)

*Figura 13. Hoja «6. INFORME» · celdas: A59: el texto llama “incertidumbre combinada” a 0,0122 y después la multiplica por k=2. Debe aclararse si el valor es incertidumbre estándar relativa, justificar la cobertura y alinear la denominación con el presupuesto.*

### Norma o método citado

El informe cita **U.S. EPA, 40 CFR, Title 40, Part 50, Appendix D** y el método equivalente automatizado **EQOA-0506-160** (`6. INFORME!I16`, `A35`). También menciona **40 CFR Part 53** para el ensayo del límite detectable (`A47:B47`). El criterio de R² se atribuye a un procedimiento interno PO-AM-011 en comentarios. No se identifican EN 14625 ni normas ISO como referencia del método en este libro.

## 4. Brechas desde la óptica GUM

1. **El resumen no combina en cuadratura.** `5. INCERTIDUMBRE!T102` suma linealmente contribuciones relativas estándar; para componentes independientes correspondería suma cuadrática. Si hay correlaciones, debe incluirse covarianza, no una suma lineal automática.
2. **Conversión de incertidumbre expandida incompleta.** Las cifras 0,42 %, 0,54 % y 0,62 % se llaman expandidas, pero no se documentan certificados, \(k\), grados de libertad ni condiciones de calibración. Dividir por 200 (`T97:T101`) no es una conversión general válida a estándar: requiere el \(k\) real y una base de concentración coherente con el resultado.
3. **Base de normalización cuestionable.** El resumen divide por 200 aunque el ejercicio contiene niveles de 80 y 400 ppb. Una incertidumbre relativa puede depender del nivel; debe construirse el presupuesto para un mensurando definido y un punto concreto, o explicitar un modelo relativo.
4. **Tipo A representa incertidumbre de la media de una curva, no necesariamente la de una medición de campo.** El uso de \(s/\sqrt{10}\) solo es pertinente si el resultado declarado es esa media bajo condiciones compatibles. No cuantifica por sí mismo precisión intermedia, deriva ni incertidumbre de predicción.
5. **Cobertura parcial y posible doble conteo.** El Tipo A se limita a repetición de una curva y los Tipo B a calibrador/fotómetro/resolución. No se explicita si el certificado del calibrador ya incluye el fotómetro, ni se consideran estabilidad/deriva, precisión intermedia, falta de ajuste/residuos, presión, temperatura de celda, flujo, transmisión de línea, interferencias, cero, representatividad o incertidumbre de conversión a condiciones del mensurando.
6. **Faltan modelo de medición y coeficientes de sensibilidad.** El resumen usa contribuciones relativas de manera implícita, pero no declara el mensurando, la ecuación de medición aplicada, \(c_i\), unidades, ni qué efectos son aditivos o proporcionales. No se distingue incertidumbre del valor generado, del patrón y del analizador.
7. **Distribuciones y divisores no están justificados.** No se documentan PDFs para componentes Tipo B. La resolución se divide por \(\sqrt6\), equivalente a asumir dos cuantizaciones independientes con distribución rectangular; ese supuesto no se explica y no necesariamente corresponde a la resolución del analizador solamente.
8. **Cobertura \(k=2\) afirmada sin grados de libertad ni cobertura asociada demostrada.** El libro asocia \(k=2\) con 95 %, pero no calcula grados de libertad efectivos ni justifica el nivel para el presupuesto combinado.
9. **Inconsistencias de unidad y porcentaje.** La hoja 2 registra lecturas en escala ppm y resultados sin unidad explícita; la hoja 4 mezcla proporciones con porcentajes en celdas rotuladas “% Error” y “% Coeficiente de variación”.
10. **Regresión con solo cinco promedios.** Cada pendiente/R² se calcula con los promedios de cero y cuatro niveles, no con las diez observaciones por nivel. No hay incertidumbre de pendiente/intercepto, residuos, ponderación ni diagnóstico de falta de ajuste.

   ![Figura 14. Pendiente ajustada con cinco promedios](capturas/O3/O3_14_regresion_cinco_promedios.png)

   *Figura 14. Hoja «1. LIN, CURV DE CAL Y SENSI» · celdas: T37:U41, T42: la pendiente usa cinco pares de concentraciones y respuestas promedio. Para evaluar dispersión y falta de ajuste, deben analizarse los datos replicados/residuos además del resumen por nivel.*

11. **Estudio de precisión intermedia no trazable a los factores declarados.** Analista y fecha no diferencian ambos bloques; por ello no se demuestra la variación entre analistas/días que afirma el informe.
12. **Criterios y reporte requieren revisión.** Algunas decisiones estadísticas comparan valores p con valores críticos t; las etiquetas de cola y la nota son inconsistentes. Además, el texto final llama “incertidumbre combinada” a 0,0122 y también la expande como \(U=2u_c\), sin aclarar que 0,0122 sería, de ser correcto, una incertidumbre estándar relativa.
13. **Faltan trazabilidad y vigencia.** No se documentan referencias de certificados, entidad emisora, fechas de calibración, vigencia, incertidumbre certificada y condiciones/alcance de los equipos de calibración.

## 5. Aplicación en la capacitación

### Uso por módulo

| Módulo | Aplicación posible del formato |
|---|---|
| **M1 — Trazabilidad** | Dibujar la cadena declarada: Environics 6103/calibrador-fotómetro → generador de ozono → APOA-370. Marcar vacíos: certificados, incertidumbre, trazabilidad, vigencia y alcance. Contrastar por qué el ozono se genera dinámicamente y no se trata como un cilindro patrón estable. |
| **M2 — Modelo de medición** | Usar el principio de absorción UV consignado (`1. LIN, CURV DE CAL Y SENSI!I14`) para definir mensurando y fronteras. Preguntar qué información del libro permitiría cuantificar temperatura/presión de la celda: no hay presión ni temperatura de celda identificadas; las temperaturas ambientales no sustituyen esas entradas. |
| **M3 — GUM** | Comparar desviación estándar, incertidumbre de la media y resolución. Ejercicio con desviación del nivel de 100 ppb (`1. LIN, CURV DE CAL Y SENSI!G52=1,3795 ppb`) y \(n=10\): distinguir \(s\) de \(s/\sqrt n=0,4362\) ppb. Revisar la suma lineal de `5. INCERTIDUMBRE!T102` frente a combinación cuadrática y solicitar cobertura documental de cada valor Tipo B. |
| **M4 — Presupuesto del analizador** | Auditar el presupuesto de `5. INCERTIDUMBRE!D95:T103`: qué se incluye, cuál es el denominador, qué significa cada porcentaje y qué falta. El caso real es útil como auditoría crítica, no como presupuesto validado. Contrastar con el caso documental Tipo B del curso, cuya salida esperada es \(u_c=1,75\) ppb y \(U=3,50\) ppb bajo sus supuestos didácticos. |
| **M5 — Patrones de transferencia** | Recalcular diferencias por punto a partir de medias de salida y respuesta; ajustar regresión y revisar residuos por curva. Contrastar las tres pendientes (0,99624; 0,99863; 1,00160) y los interceptos (0,748; 0,684; 0,092 ppb) con la variación entre curvas. No presentar el R² elevado como evidencia suficiente de ausencia de sesgo o falta de ajuste. |
| **M6 — NO/NO₂/NOₓ** | Transferir el método de auditoría de trazabilidad, modelo, fuentes Tipo A/B y decisión de conformidad al sistema NOx. El APOA-370 es de O₃, no un analizador NOx; usarlo solo como contraste de método óptico frente a quimioluminiscencia y medición diferencial. |
| **M7 — Taller integrador** | Usar una versión anonimizada como caso de validación de datos e informe: reconciliar fechas, revisar identidad de analistas, distinguir criterio de aceptación de incertidumbre y redactar límites de alcance. No sustituye el caso BIPM/KRISS previsto como ejercicio central del taller. |

### Ejercicios concretos con datos del formato

1. **Auditoría de regresión:** usar las cinco medias de la primera curva (`1. LIN, CURV DE CAL Y SENSI!S37:U41`), reproducir pendiente, intercepto y R²; luego calcular residuos y comparar la dispersión con las lecturas repetidas.
2. **Tipo A: lectura frente a media:** a 100 ppb, partir de \(s=1,3795\) ppb (`G52`) y \(n=10\). Calcular \(s/\sqrt{n}=0,4362\) ppb, discutir cuándo es aplicable y por qué no debe usarse automáticamente como incertidumbre de un dato individual.
3. **Unidades del límite detectable:** convertir el resultado de cero de ppm a ppb y conciliar `2. LIMITES!L58` con el texto de `6. INFORME!A47:B47`. Contrastar con el valor de span de la misma hoja.
4. **Pruebas de precisión intermedia:** verificar la selección de prueba F y pruebas t; identificar por qué no se puede concluir “diferencia entre analistas/días” con ambos bloques etiquetados como analista 1 y la misma fecha.
5. **Decisión de conformidad:** comparar los promedios de span y QC con las bandas aplicadas, y separar claramente el criterio de aceptación de una declaración de incertidumbre GUM.

### Esbozo de presupuesto de incertidumbre — ejemplo provisional a 100 ppb

La tabla siguiente **no es un presupuesto defendible listo para reportar**. Ilustra lo que se puede reconstruir de la hoja y las decisiones pendientes. Se adopta, solo para visualizar contribuciones, \(c_i=1\) en unidades de ppb. Los valores de calibrador y fotómetro se convierten condicionalmente suponiendo que los porcentajes consignados son \(U\) con \(k=2\), interpretación que el archivo no documenta.

| Fuente | Valor disponible y origen | Distribución | Divisor | \(u(x_i)\) ilustrativa (ppb) | \(c_i\) | Contribución \(|c_i|u(x_i)\) (ppb) |
|---|---|---|---:|---:|---:|---:|
| Repetición de respuesta a ~100 ppb | \(s=1,3795\) ppb, \(n=10\), `1. LIN, CURV DE CAL Y SENSI!G52` | Normal, provisional | \(\sqrt{10}\), **solo si el resultado es la media** | 0,4362 | 1 | 0,4362 |
| Salida de gas del calibrador | 0,42 % en `5. INCERTIDUMBRE!T15` | Pendiente de certificado; normal solo bajo supuesto \(U,k=2\) | 2, condicional | 0,21 | 1 | 0,21 |
| Salida de aire/calibración | 0,54 % en `5. INCERTIDUMBRE!T14` | Pendiente de certificado; normal solo bajo supuesto \(U,k=2\) | 2, condicional | 0,27 | 1 | 0,27 |
| Fotómetro | 0,62 % en `5. INCERTIDUMBRE!T13` | Pendiente de certificado; normal solo bajo supuesto \(U,k=2\) | 2, condicional | 0,31 | 1 | 0,31 |
| Resolución del analizador | 0,01 ppb en `1. LIN, CURV DE CAL Y SENSI!T14` | Rectangular, supuesto | \(\sqrt6\), tal como presupone la hoja | 0,0041 | 1 | 0,0041 |
| Deriva/estabilidad entre verificaciones | No cuantificada | No asignable con los datos | — | No calculable | 1 | No calculable |
| Temperatura y presión de celda | No registradas como entradas de celda | No asignable | — | No calculable | Depende del modelo | No calculable |
| Falta de ajuste, línea y muestreo | Sin residuos documentados ni pruebas específicas | No asignable | — | No calculable | Depende del modelo | No calculable |

**Uso numérico prudente:** las cuatro primeras filas, bajo esos supuestos no verificados y usando \(s/\sqrt{10}\), producirían una combinación cuadrática aproximada de **0,64 ppb**; no debe reportarse como incertidumbre del método. Si el resultado es una lectura individual, debe revisarse la pertinencia de usar \(s\) y no \(s/\sqrt n\). Tampoco se puede decidir si calibrador de gas, salida de aire y fotómetro son componentes independientes o si algunos ya están incluidos en un mismo certificado. La principal enseñanza es reconstruir el modelo y la cobertura antes de combinar.

## 6. Datos sensibles e identificadores a anonimizar

Antes de usar capturas, tablas o el archivo en clase, anonimizar:

- **Identificación del cliente/equipo:** HORIBA APOA-370, serie `1FXNS3SH`; series del generador Sabio `3071519` y calibrador Environics `9197` (`1. LIN, CURV DE CAL Y SENSI!I10:U21`).
- **Personas:** nombres de analistas en `1. LIN, CURV DE CAL Y SENSI!I23:T23`, repetidos en otras hojas; también autor/nombre visible en comentarios.
- **Organización, sede y dirección:** nombre “Laboratorio S.G.I. S.A.S” y dirección en `6. INFORME!A9:B9`; ubicación y sede en `A26:I27`.
- **Procedimientos internos y criterios propietarios:** PO-TM-013 (`6. INFORME!I14`), PO-AM-005 (`A61`) y PO-AM-011 en comentarios de la hoja 1.
- **Fechas de ejecución/elaboración** (`T2`, `U34`, `U71`, `U108`, etc.) si pueden vincularse a registros operativos o auditorías.
- **Datos de respuesta del analizador y resultados de conformidad:** lecturas multipunto, QC, span, estadísticas y conclusiones del informe, si el cliente los considera información de desempeño confidencial.

Para capacitación, conviene reemplazar los identificadores por etiquetas genéricas —“Analizador O₃ A”, “Generador B”, “Calibrador C”, “Operador 1/2”— y conservar las lecturas solo con autorización del cliente y con la fecha/ubicación desasociadas.

## Anexo — Índice de capturas

| Figura | Hoja | Celdas | Error ilustrado | Archivo |
|---:|---|---|---|---|
| 1 | `1. LIN, CURV DE CAL Y SENSI` | `N78:N87` | Lecturas de temperatura ambiente por debajo del rango aprobado | `capturas/O3/O3_01_temperatura_fuera_rango.png` |
| 2 | `2. LIMITES` | `L57:L58`, `N57:N58` | Resultados estadísticos sin unidad explícita frente a entradas en ppm | `capturas/O3/O3_02_unidad_limite_detectable.png` |
| 3 | `4. PRECI. (PRECI INTERME)` | `J29`, `Q29`, `J30`, `Q30` | Identidad de analista y fecha iguales en ambos bloques | `capturas/O3/O3_03_identificadores_precision_intermedia.png` |
| 4 | `1. LIN, CURV DE CAL Y SENSI` | `T2`, `U34` | Fecha del formato anterior a la fecha de la curva | `capturas/O3/O3_04_fechas_documentales.png` |
| 5 | `4. PRECI. (PRECI INTERME)` | `H48`, `J48`, `H49`, `J49` | Fracción rotulada como porcentaje; escalas no uniformes | `capturas/O3/O3_05_fraccion_porcentaje.png` |
| 6 | `4. PRECI. (PRECI INTERME)` | `I65`, `I67`, `I73` | Prueba F clasifica span con varianzas desiguales, contrario al texto del informe | `capturas/O3/O3_06_prueba_f_varianzas.png` |
| 7 | `4. PRECI. (PRECI INTERME)` | `I87:I90`, `I99:I100` | Comparación entre p y valores críticos t; decisión estadística incoherente | `capturas/O3/O3_07_prueba_t_criterio.png` |
| 8 | `5. INCERTIDUMBRE` | `N34`, `Q34` | Tipo A de la media usado como componente relativo de un nivel | `capturas/O3/O3_08_tipo_a_y_normalizacion.png` |
| 9 | `5. INCERTIDUMBRE` | `Q34:S37`, `Q38`, `Q40` | Combinación Tipo A en cuadratura de los cuatro niveles | `capturas/O3/O3_09_tipo_a_combinacion_niveles.png` |
| 10 | `5. INCERTIDUMBRE` | `T13:T15` | Incertidumbres Tipo B como entradas fijas sin soporte documental visible | `capturas/O3/O3_10_tipo_b_sin_soporte.png` |
| 11 | `5. INCERTIDUMBRE` | `I18`, `T87:T88` | Resolución dividida por √6 y normalizada por 400 ppb; divisor sin justificar | `capturas/O3/O3_11_division_raiz6.png` |
| 12 | `5. INCERTIDUMBRE` | `T97:T102` | División entre 200 y suma lineal de contribuciones; incluye columna U vacía | `capturas/O3/O3_12_divisor_200_suma_lineal.png` |
| 13 | `6. INFORME` | `A59` | 0,0122 llamado combinado y después expandido por k=2 | `capturas/O3/O3_13_incertidumbre_informe.png` |
| 14 | `1. LIN, CURV DE CAL Y SENSI` | `T37:U41`, `T42` | Pendiente calculada con cinco promedios | `capturas/O3/O3_14_regresion_cinco_promedios.png` |
