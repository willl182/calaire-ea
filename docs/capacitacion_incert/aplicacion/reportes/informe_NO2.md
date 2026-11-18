# Informe de revisión — FO-AM-132-02, verificación automática de NO₂

## 1. Estructura

El libro tiene seis hojas. Las dimensiones indicadas son las del XML; contienen tablas, secciones de informe y áreas de cálculo.

| Hoja | Rango | Propósito y zonas relevantes |
|---|---:|---|
| **1. LIN, CURV DE CAL Y SENSI** | `B1:AS376` | Identificación del equipo y calibración. Curvas de los canales NO y NOx, mediciones multipunto con GPT y cálculo de sensibilidad. Bloques de ensayos en filas 32–105, 134–213 y 242–321; sensibilidad en filas 349–362. |
| **2. LIMITES** | `B1:X71` | Prueba de ruido y límite detectable. Lecturas de cero y span en filas 31–60; cálculos de desviación estándar y límite detectable en filas 59–60. |
| **3. PRECI. (REPETI), EXA Y VER** | `B1:Y78` | Repetibilidad, exactitud/veracidad para cero, span y control de calidad (QC); diez lecturas por punto en filas 33–54. |
| **4. PRECI. (PRECI INTERME)** | `B1:W104` | Precisión intermedia: dos analistas, diez lecturas por analista en span y QC; tablas de pruebas F y t en filas 55–101. |
| **5. INCERTIDUMBRE** | `B1:Y181` | Presupuesto de incertidumbre Tipo A y B. Tipo A en filas 34–42; componentes Tipo B en filas 45–114; resumen en filas 115–124. |
| **6. INFORME** | `A1:O61` | Informe narrativo de verificación: método, resultados, conclusiones y declaración de conformidad, filas 6–61. |

El libro no contiene nombres definidos ni validaciones de datos detectadas. Hay comentarios en `Hoja1!AE45`, `Hoja1!AE66`, `Hoja1!AE147` y `Hoja1!AE169`; indican que el criterio de aceptación proviene del procedimiento interno **PO-AM-011**.

## 2. Datos del equipo y la verificación

### Equipo, patrones y medios de calibración

- **Analizador:** HORIBA, modelo **APNA-370**, serie **1D1F3L0U**; técnica de quimioluminiscencia; resolución declarada **0,01 ppb**; fondo de escala **500 ppb**, span **400 ppb**, QC **80 ppb**, rango **0–500 ppb**. Aparece, por ejemplo, en `Hoja1!R10:R14` y se repite en las hojas 2–5.
- **Método indicado en hojas de cálculo:** “US EPA: RFNA-0506-157” (`Hoja1!R13`).
- **Generador de aire cero:** HORIBA ZNV-7, serie 905405 (`Hoja1!O19:AD19`).
- **Calibrador/dilutor:** Sabio 4010M, serie 9197 (`Hoja1!O21:AD21`).
- **Cilindro de NO:** botella EI0085279, concentración declarada **51,3 ppm**, certificado 080822CA-5 (`Hoja1!O23:AD23`). El formato no muestra fecha de vencimiento ni transcribe la incertidumbre certificada del cilindro en esa sección. En cambio, la hoja de incertidumbre introduce **1 %** (`Hoja5!T14`).

![Figura 1. Datos de identificación del cilindro](capturas/NO2/NO2_18_trazabilidad_cilindro.png)

*Figura 1. Hoja «1. LIN, CURV DE CAL Y SENSI» · O23:AD23: el formato registra identificación, concentración y certificado, pero no muestra vencimiento ni incertidumbre certificada del cilindro.*

- **Fotómetro y certificados del calibrador:** la hoja de incertidumbre utiliza incertidumbres asociadas, pero el archivo no adjunta certificados que permitan comprobar vigencia, cobertura, trazabilidad y alcance de esos valores (`Hoja5!T15:T17`).

![Figura 2. Valores de incertidumbre sin respaldo documental adjunto](capturas/NO2/NO2_06_datos_sin_certificados.png)

*Figura 2. Hoja «5. INCERTIDUMBRE» · T14:T17: se ingresan valores de incertidumbre (incluido 1 % para el cilindro), pero el libro no contiene los certificados que sustenten incertidumbre, cobertura y vigencia.*

### Fechas, analistas y condiciones

Las fechas están guardadas como números de serie de Excel. Convertidas al calendario:

- `Hoja1!X33`, `X135` y `X243`: **21, 22 y 23 de septiembre de 2026**.
- `Hoja2!N29` y `Hoja3!L31`: **25 de septiembre de 2026**.
- `Hoja4!J31` y `Q31`: **25 de septiembre de 2026**.
- La fecha de elaboración del informe, `Hoja6!B10`, también corresponde al **25 de septiembre de 2026**.
- La fecha del encabezado del formato, `Hoja1!AC3`, corresponde al **12 de abril de 2023**; parece ser una fecha de control documental, no la fecha del ensayo.

Nombres consignados: **Nicolas Galvis** y **Maycol Vásquez/Vasquez** (`Hoja1!R25`, `AC25`; `Hoja6!B11:B12`).

En los ensayos multipunto figuran temperaturas de ambiente/shelter de **23,2/25,8 °C**, **20/23 °C** y **18/22 °C** en distintos bloques de la Hoja1 (por ejemplo, `X40:Y40`, `X142:Y142` y `X250:Y250`). El rango de temperatura aprobado declarado es **20–30 °C** (`Hoja1!R15`). Por tanto, el bloque a 18 °C queda fuera del rango aprobado declarado y merece aclaración.

![Figura 3. Rango de temperatura aprobado](capturas/NO2/NO2_07_rango_aprobado.png)

*Figura 3. Hoja «1. LIN, CURV DE CAL Y SENSI» · R15: el formato declara un rango aprobado de 20–30 °C.*

![Figura 4. Temperatura fuera del rango aprobado](capturas/NO2/NO2_08_temperatura_fuera_rango.png)

*Figura 4. Hoja «1. LIN, CURV DE CAL Y SENSI» · X250:Y250: el ambiente se registró a 18 °C, por debajo del mínimo de 20 °C declarado en R15.*

### Lecturas disponibles

- **Curvas de calibración NO y NOx:** cinco niveles nominales, 0, 100, 200, 300 y 400 ppb, con diez lecturas por nivel y tres campañas. Ejemplos: `Hoja1!N40:W49`, `N142:W151`, `N250:W259` para NO; `O61:W70`, `O164:W173`, `O272:W281` para NOx.
- **Ensayo GPT/conversión:** lecturas de NO/NOx original y remanente, respuesta del analizador y cantidades calculadas para cinco niveles. Ejemplos: `Hoja1!E82:AM91`, `E190:AM199` y `E298:AM307`.
- **Ruido y límite detectable:** 25 lecturas de cero y span, con tiempos en intervalos de dos minutos (`Hoja2!J34:N58`). El cero está expresado con valores del orden de `10⁻⁵` y el span alrededor de `0,40`; el formato señala ppm en los encabezados de la prueba, pero no deja explícita la conversión a ppb en las celdas del resultado.

![Figura 5. Lecturas y resultados de ruido con unidad ambigua](capturas/NO2/NO2_13_ruido_unidad.png)

*Figura 5. Hoja «2. LIMITES» · L59:L60, N59:N60: las lecturas y sus desviaciones permanecen en la escala numérica de entrada; el libro no explicita la conversión ppm→ppb en los resultados.*

- **Repetibilidad/exactitud:** diez lecturas a cero, span y QC (`Hoja3!G37:P46`).
- **Precisión intermedia:** diez lecturas de cada uno de dos analistas para span y QC (`Hoja4!H37:R46`).

## 3. Cálculos que ya hace el formato

### Linealidad, error y conversión

| Celda(s) | Fórmula / cálculo | Significado |
|---|---|---|
| `Hoja1!AD43` | `SLOPE(AE38:AE42,AD38:AD42)` | Pendiente de respuesta frente a concentración teórica para el primer ensayo del canal NO. |
| `Hoja1!AD44` | `INTERCEPT(AE38:AE42,AD38:AD42)` | Intercepto de esa curva. |
| `Hoja1!AD45` | `RSQ(AE38:AE42,AD38:AD42)` | Coeficiente de determinación; `Hoja1!AE45` compara con `0,995`. |
| `Hoja1!P52`, `R52`, `T52`, `V52` | `(ABS(P50-Q50)/P50)*100` y fórmulas análogas | Error porcentual absoluto entre concentración suministrada y respuesta, por nivel. |
| `Hoja1!P53`, `R53`, `T53`, `V53` | `(Q51/Q50)*100` y fórmulas análogas | RSD porcentual de la respuesta por nivel. |
| `Hoja1!AD64:AE66`, `AD145:AE147`, `AD253:AE255` | `SLOPE`, `INTERCEPT`, `RSQ` y `IF(R²>=0.995,...)` | Curvas y aceptación programada para tres campañas del canal NOx/NO₂ indicado por la tabla. |
| `Hoja1!Y105`, `Y213`, `Y321` | `SLOPE(Y100:Y104,V100:V104)` y análogas | Pendientes de respuesta relativa usadas para eficiencia de conversión. |
| `Hoja1!X359:X362` | `AVERAGE(X356:AA358)`, `STDEVA(X356:AA358)`, suma y resta | Promedio de pendientes y dispersión para el resumen de sensibilidad. |

Resultados de curva que muestran las celdas:

- Primer ensayo NO: pendiente **1,00924**, intercepto **1,99746 ppb**, R² **0,999968** (`Hoja1!AD43:AE45`).
- Ensayos NO posteriores: pendientes **1,00078** y **1,00795** (`Hoja1!AD145`, `AD253`).
- El resumen de sensibilidad da **1,00599** y dispersión **0,00456** (`Hoja1!X359:X360`).
- Las pendientes de eficiencia mostradas son **0,99023**, **0,98986** y **0,98610** (`Hoja1!Y105`, `Y213`, `Y321`). Deben interpretarse según la definición exacta de las columnas y el criterio aplicable, no como una incertidumbre.

Las fórmulas de GPT reconstruyen respuestas a partir de lecturas originales/remanentes y la medición de NO₂. Por ejemplo, `Hoja1!J82 = E82-G82+I82` y `K82 = J82-(F82-H82)`. Hay fórmulas análogas por nivel y repetición. La intención parece ser estimar las cantidades asociadas a la conversión y compararlas con la respuesta del analizador.

### Ruido, repetibilidad y criterios de aceptación

| Celda(s) | Fórmula | Significado |
|---|---|---|
| `Hoja2!M34:M58`, `O34:O58` | `+L34^2` y `+N34^2` (copiadas por fila) | Cuadrados de lecturas de cero y span. |
| `Hoja2!L59` | `SQRT(1/24*(SUM(M34:M58)-1/25*(SUM(L34:L58)^2)))` | Desviación estándar del cero calculada a partir de 25 lecturas. |
| `Hoja2!N59` | Fórmula equivalente sobre span | Desviación estándar del span. |
| `Hoja2!L60`, `N60` | `+L59*2`, `+N59*2` | Límite calculado como dos veces la desviación estándar. |
| `Hoja3!M37:M46`, `Q37:Q46` | `ABS((K37-L37)/K37)*100`, análogas | Error porcentual individual para span y QC. |
| `Hoja3!N37:N46`, `R37:R46` | `(L37/K37)*100`, análogas | Recuperación porcentual individual. |
| `Hoja3!G50`, `K50`, `O50` | `IF(AND(...),"CUMPLE","NO CUMPLE")` | Aceptación de cero, span y QC contra límites numéricos. |

La hoja 3 calcula promedios, desviaciones estándar y RSD mediante `AVERAGE`, `STDEV` y cocientes como `L48/L47*100`. En precisión intermedia, la hoja 4 calcula estadísticas por analista y comparaciones de varianza y medias con pruebas F y t. Por ejemplo, `Hoja4!I74` selecciona la prueba t con varianzas desiguales o iguales, y `Hoja4!I100:I101` comparan el valor p (`I87`/`I89`) con el t crítico (`I88`/`I90`), en lugar de comparar el valor p con α o |t| con el t crítico.

![Figura 6. Decisión de prueba t compara magnitudes distintas](capturas/NO2/NO2_15_prueba_t.png)

*Figura 6. Hoja «4. PRECI. (PRECI INTERME)» · I100:I101: las fórmulas comparan p (I87/I89) con el t crítico (I88/I90), en vez de comparar |t| con t crítico o p con α; debe revisarse la conclusión.*

Los límites programados de la hoja 3 son **cero −3,1 a +3,1 ppb**, **span 359,6–440,4 ppb** y **QC 71,92–88,08 ppb** (`Hoja3!G50`, `K50`, `O50`). Para QC, ese intervalo equivale a ±10,1 % de 80 ppb, mientras que el texto del informe afirma **±15,1 %** (`Hoja6!B48`). Es una discrepancia que debe resolverse antes de reutilizar el criterio.

![Figura 7. Intervalo de aceptación QC programado](capturas/NO2/NO2_14_criterio_qc.png)

*Figura 7. Hoja «3. PRECI. (REPETI), EXA Y VER» · O50: la fórmula aplica 71,92–88,08 ppb, equivalente a 80±10,1 %, y no el ±15,1 % narrado en Hoja6!B48.*

![Figura 8. Criterio QC descrito en el informe](capturas/NO2/NO2_17_texto_criterio_informe.png)

*Figura 8. Hoja «6. INFORME» · B48: el texto narrativo establece QC 80±15,1 %, en discrepancia con el límite programado en O50.*

### Cálculos de incertidumbre

- Tipo A: desviación estándar por punto y número de datos (`Hoja5!F37:F40`, `H37:H40`, `K37:K40`); incertidumbre estándar `H37/SQRT(K37)` (`Hoja5!N37:N40`); incertidumbre relativa `N37/F37` (`Hoja5!Q37:Q40`).
- Combinación Tipo A: `Hoja5!Q41 = SQRT(SUMSQ(Q37:S40))`. Resultado guardado: **0,00472082** como fracción relativa; `Hoja5!Q42 = Q41*T19*100` da **0,94416 %** con k=2.

![Figura 9. Resumen Tipo A sin transferencia al mensurando](capturas/NO2/NO2_05_tipo_a.png)

*Figura 9. Hoja «5. INCERTIDUMBRE» · Q41:Q42: la hoja combina dispersión relativa en cuatro puntos, pero no documenta a qué mensurando ni cómo se transfiere a otra concentración.*

![Figura 10. Doble división por 2 en la incertidumbre del fotómetro](capturas/NO2/NO2_19_doble_conversion_fotometro.png)

![Figura 10 (continuación). T15 toma J99](capturas/NO2/NO2_20_doble_conversion_enlace.png)

![Figura 10 (continuación). T118 vuelve a dividir entre 200](capturas/NO2/NO2_21_doble_conversion_resumen.png)

*Figura 10. Hoja «5. INCERTIDUMBRE» · F99, H99, J99 y T118:T122: H99 ya divide F99/E99 entre 2; J99 pasa esa incertidumbre estándar relativa a porcentaje. T15 enlaza J99 y T118 vuelve a dividir el valor por 200, aplicando otra vez el factor 2 además de la conversión porcentual. Para el fotómetro, T118 queda subestimada por un factor 2; las divisiones de los demás componentes deben evaluarse según su cobertura.*

- Fotómetro: la fórmula polinómica de `Hoja5!F99` da **0,989536** para el punto de 80 ppb; `H99=F99/(2*E99)` y `J99=H99*100` producen **0,61846 %** como incertidumbre estándar relativa expresada en porcentaje.
- Resumen Tipo B: incorpora fotómetro, incertidumbres expandidas de salida de gas y aire del calibrador, división de escala del analizador y cilindro (`Hoja5!R118:R122`). Los valores mostrados son **0,61846 %**, **0,42 %**, **0,54 %**, **0,002041 %** y **1 %**.
- `Hoja5!T118:T122` divide los valores porcentuales por 200. En el caso del fotómetro, H99 ya incorpora la división entre 2, por lo que T118 aplica una segunda división entre 2 y subestima esa contribución estándar por un factor 2.

![Figura 11. División de los componentes porcentuales entre 200](capturas/NO2/NO2_02_division_por_200.png)

*Figura 11. Hoja «5. INCERTIDUMBRE» · T118:T122: el formato divide los valores porcentuales entre 200 para obtener contribuciones estándar, suponiendo que son incertidumbres expandidas con k=2; en T118, el factor 2 ya está aplicado en H99 y el fotómetro queda dividido dos veces.*

- **Problema crítico:** `Hoja5!T123 = SUM(T117:U122)` suma linealmente componentes relativos. No hace combinación cuadrática. El valor almacenado es **0,0176233**. La hoja 6 lo trata como incertidumbre combinada relativa y calcula el expandido como `U = 2 × 0,0176 × C`, dando 3,52 % (`Hoja6!A59`). La suma lineal no corresponde a la combinación GUM de componentes independientes.
- `Hoja5!T124` contiene texto de fórmula (“U = 2 * µc * [ ]”), pero no se encontró una fórmula que calcule allí la incertidumbre expandida.

![Figura 12. Suma lineal y ausencia de fórmula para U expandida](capturas/NO2/NO2_01_combinacion_y_expandida.png)

*Figura 12. Hoja «5. INCERTIDUMBRE» · T123:T124: T123 suma linealmente las contribuciones en vez de combinarlas por cuadratura; T124 es texto fijo y no calcula la incertidumbre expandida.*

![Figura 13. Declaración de incertidumbre en la hoja de informe](capturas/NO2/NO2_16_referencia_informe_a59.png)

*Figura 13. Hoja «6. INFORME» · A59: se declara una incertidumbre combinada de 0,0176 y una incertidumbre expandida U=3,52 %.*

### Norma y método citados

- En `Hoja6!I16`, el informe cita **U.S. EPA 40 CFR, Parte 50, Apéndice F**, quimioluminiscencia en fase gaseosa y método de referencia automático **RFNA-0506-157**.
- El informe también dice que el cálculo del límite detectable sigue **40 CFR Part 53** (`Hoja6!B47`).
- Se citan procedimientos internos **PO-TM-015** (`Hoja6!I14`), **PO-AM-005** (`Hoja6!B61`) y **PO-AM-011** (comentarios de aceptación en Hoja1).
- No se detectaron citas a EN 14625/14211/14212/14626 ni a un protocolo colombiano en las secciones inspeccionadas. Conviene comprobar la versión y aplicabilidad de cada referencia con el procedimiento controlado del cliente; el formulario no demuestra por sí solo conformidad normativa.

## 4. Brechas desde la óptica GUM

1. **La combinación final está mal planteada.** `Hoja5!T123` suma linealmente incertidumbres estándar relativas. Para componentes no correlacionados correspondería raíz de suma de cuadrados; si hay correlaciones, deben incorporarse covarianzas justificadas.
2. **La incertidumbre expandida no está sustentada documentalmente.** Se usa k=2 (`Hoja5!T19`) sin grados de libertad efectivos, nivel de confianza calculado ni evidencia de que todos los certificados usen esa cobertura. Tampoco está implementada una fórmula verificable para `Hoja5!T124`.

   ![Figura 14. Factor de cobertura fijado sin justificación visible](capturas/NO2/NO2_03_factor_cobertura.png)

   *Figura 14. Hoja «5. INCERTIDUMBRE» · T19: k=2 es un valor fijo; no se muestran grados de libertad efectivos ni evidencia de cobertura para los certificados.*

3. **Unidades ambiguas o mezcladas.** El ensayo de ruido usa lecturas con escala de ppm (0 y 0,40 ppm), pero el libro también presenta resolución, niveles y resultados en ppb. La conversión no aparece explícita en las celdas de cálculo del límite detectable (`Hoja2!L59:L60`, `N59:N60`).
4. **División de escala cuestionable.** El formulario usa `resolución/SQRT(6)` (`Hoja5!T89`), indicando una incertidumbre digital. La elección del intervalo/distribución y su divisor debe justificarse con el modo de redondeo y el manual del APNA-370; no se basta con nombrar √6.

   ![Figura 15. Resolución dividida por raíz de seis](capturas/NO2/NO2_04_resolucion_raiz6.png)

   *Figura 15. Hoja «5. INCERTIDUMBRE» · T89:T91: T89 calcula la contribución con resolución/√6; el divisor y la distribución requieren justificación para el modelo de redondeo del analizador.*

5. **Tipo A incompleto como modelo de medición.** Se emplean desviaciones de una campaña y cuatro puntos, pero no se documenta si la variación representa repetibilidad, deriva, incertidumbre de regresión o variación del calibrador. Tampoco se muestra cómo se transfiere ese término a una muestra de concentración cualquiera.
6. **Fuentes potencialmente omitidas:** estabilidad del cero y span, deriva entre calibraciones, incertidumbre del dilutor/caudales y mezcla, efectos de presión/temperatura, humedad, línea de muestreo y pérdidas, interferencias, eficiencia/estabilidad del convertidor, sesgo/residuales de calibración y variabilidad entre días/analistas. Algunas pueden estar ya contenidas en datos empíricos; el formato no demuestra ni delimita ese solapamiento.
7. **Covarianza no modelada.** NO, NOx y NO₂ calculado provienen de canales/operaciones relacionados (`Hoja1!J82:K82` y fórmulas análogas); las incertidumbres de esos términos no deben asumirse independientes automáticamente.

   ![Figura 16. Operaciones de canales relacionados](capturas/NO2/NO2_12_covarianza_canales.png)

   *Figura 16. Hoja «1. LIN, CURV DE CAL Y SENSI» · J82:K82: NO y NOx/NO₂ calculado comparten lecturas; el presupuesto no explicita el tratamiento de covarianzas.*

8. **Errores en referencias de fórmula de la curva NOx.** En tres campañas, el valor de respuesta del punto de 400 ppb copia el valor del patrón (salida del calibrador, columna V): `Hoja1!AE63 = V71`, `AE166 = V174` y `AE274 = V282`. Por los datos del bloque, esas celdas deberían referir al promedio de respuesta de 400 ppb (columna W, no V). La regresión y R² resultantes de esas series son, por ello, sospechosos. Afecta asimismo a las conclusiones narrativas de linealidad.

   ![Figura 17. Referencia incorrecta en la primera curva NOx](capturas/NO2/NO2_09_error_curva_nox_1.png)

   *Figura 17. Hoja «1. LIN, CURV DE CAL Y SENSI» · AE63: se enlaza V71 (promedio del patrón) en vez de W71 (promedio de respuesta del analizador).*

   ![Figura 18. Referencia incorrecta en la segunda curva NOx](capturas/NO2/NO2_10_error_curva_nox_2.png)

   *Figura 18. Hoja «1. LIN, CURV DE CAL Y SENSI» · AE166: se enlaza V174 en vez de W174, por lo que el punto de 400 ppb usa el valor del patrón y no la respuesta.*

   ![Figura 19. Referencia incorrecta en la tercera curva NOx](capturas/NO2/NO2_11_error_curva_nox_3.png)

   *Figura 19. Hoja «1. LIN, CURV DE CAL Y SENSI» · AE274: se enlaza V282 en vez de W282, por lo que el punto de 400 ppb usa el valor del patrón y no la respuesta.*

9. **Criterios narrativos y calculados no coinciden.** La diferencia entre QC ±10,1 % en la fórmula y ±15,1 % en el informe debe aclararse; las pruebas de aceptación deberían apuntar a un criterio controlado, no depender de valores embebidos sin trazabilidad.
10. **No hay presupuesto completo por mensurando.** No se identifica claramente si el resultado de interés es NO₂ directo, NO₂ calculado por diferencia de canales, o concentración corregida por eficiencia. Tampoco se documentan coeficientes de sensibilidad ni contribuciones absolutas en ppb a niveles representativos.

## 5. Aplicación en la capacitación

### Uso de los datos por módulo

| Módulo | Aplicación propuesta con este caso |
|---|---|
| **M1 — Trazabilidad** | Reconstruir cadena documental del patrón de NO y del calibrador: botella, concentración, certificado, vigencia, incertidumbre y trazabilidad. Señalar lo que el archivo no prueba: vencimiento y detalle de certificado. |
| **M2 — Modelo de medición** | Definir mensurando y dibujar el modelo de NO₂ calculado a partir de NO/NOx, lecturas originales/remanentes y respuesta (`Hoja1!E82:K82`). Aclarar dónde se aplica la eficiencia del convertidor y si el equipo ya corrige internamente. |
| **M3 — Conceptos GUM** | Auditar `Hoja5!T123`: convertir U expandidas a incertidumbres estándar, distinguir porcentaje relativo de ppb, combinar por RSS y discutir covarianzas entre canales. |
| **M4 — Presupuesto del analizador** | Usar la resolución 0,01 ppb, la dispersión Tipo A y los componentes de incertidumbre del calibrador para construir un presupuesto provisional y señalar fuentes sin evidencia. |
| **M5 — Patrones y verificación multipunto** | Trabajar con 0, 100, 200, 300 y 400 ppb y diez repeticiones; calcular error/RSD por punto y verificar regresiones. Investigar primero las referencias incorrectas en AE63/AE166/AE274. |
| **M6 — NO/NO₂/NOx por quimioluminiscencia** | Ejercicio central: seguir el cálculo con GPT, eficiencia del convertidor y relación NO–NOx–NO₂. Evaluar el posible doble conteo de correcciones y la correlación entre canales. |
| **M7 — Taller integrador** | Elaborar modelo, presupuesto GUM, combinación, incertidumbre expandida y reporte de conformidad para una concentración elegida; separar incertidumbre de límites de aceptación. |

### Ejercicios concretos

1. **Regresión y auditoría de fórmula:** con las medias del primer bloque, revisar la regresión NO (`Hoja1!AD43:AE45`), comparar pendiente/intercepto/R² y detectar que en el quinto punto NOx la respuesta `Hoja1!AE63` toma `V71` (patrón) en lugar de `W71` (respuesta del analizador); `AD63 = V71` es correcto. Recalcular la curva con respuesta de 400 ppb desde el promedio de W61:W70.
2. **Error y repetibilidad en span/QC:** a partir de las diez lecturas de `Hoja3!K37:L46` y `O37:P46`, reproducir promedio, desviación estándar, error y recuperación. El libro obtiene promedios **400,389 ppb** de calibrador y **401,194 ppb** de respuesta para span; para QC, **80,211 ppb** y **81,207 ppb** (`Hoja3!K47:L47`, `O47:P47`).
3. **Límite detectable y unidades:** reproducir `Hoja2!L59:L60`. El resultado mostrado es `0,00002502` y `0,00005004` en la escala original. Si esa escala es ppm, la conversión de `0,00005004 ppm` da aproximadamente **0,0500 ppb**, coherente con el texto del informe, pero la unidad/conversión debe hacerse explícita.
4. **Discrepancia de criterio QC:** comparar 71,92–88,08 ppb programado con el criterio narrativo de 80 ±15,1 % en `Hoja6!B48`; calcular cuál sería el intervalo de cada criterio y solicitar confirmación documental.
5. **Efecto de cambiar suma lineal por combinación GUM:** rehacer el resumen de incertidumbre con las cinco componentes estándar relativas Tipo B y Tipo A, usando RSS provisionalmente y coeficientes de sensibilidad unitarios, explícitamente como hipótesis didáctica.

### Esbozo provisional de presupuesto a 400 ppb

Se muestra en **fracción relativa**. \(c_i=1\) es una hipótesis provisional para componentes relativos; no sustituye el modelo formal del mensurando. Para el fotómetro, J99 ya expresa en porcentaje la incertidumbre estándar relativa obtenida en H99; para los demás porcentajes se supone provisionalmente que son incertidumbres expandidas con k=2.

| Fuente | Valor en formato | Distribución asumida para el ejercicio | Divisor aplicado | \(u_i\) estándar relativo | \(c_i\) | \(|c_i|u_i\) |
|---|---:|---|---:|---:|---:|---:|
| Variabilidad Tipo A multipunto (`Hoja5!Q41`) | 0,94416 % expandida | Normal empírica | Ya combina la dispersión de puntos; no volver a dividir | 0,0047208 | 1 | 0,0047208 |
| Fotómetro (`Hoja5!J99`) | 0,61846 % estándar | Normal, provisional | Ya incluye ÷2 en H99; ÷100 para fracción | 0,0061846 | 1 | 0,0061846 |
| Calibrador, salida de gas (`Hoja5!R119`) | 0,42 % expandida | Normal, provisional | 2 | 0,0021000 | 1 | 0,0021000 |
| Calibrador, salida de aire (`Hoja5!R120`) | 0,54 % expandida | Normal, provisional | 2 | 0,0027000 | 1 | 0,0027000 |
| Resolución/división del analizador (`Hoja5!T91`) | 0,002041 % expandida | Según el modelo de resolución confirmado | 2 para pasar de U a u; el divisor √6 ya se usó antes | 0,0000102 | 1 | 0,0000102 |
| Cilindro patrón (`Hoja5!R122`) | 1 % expandida ingresada | Normal, provisional | 2 | 0,0050000 | 1 | 0,0050000 |

Bajo la hipótesis de independencia y corrigiendo la doble división del fotómetro, la combinación por RSS de estos valores es aproximadamente \(u_c=0,00986\), equivalente a **0,986 % relativo**. Con k=2, la incertidumbre expandida sería aproximadamente **1,97 %**, o **7,89 ppb a 400 ppb**. Es un cálculo didáctico condicionado: antes de usarlo como resultado válido se deben comprobar certificados, cobertura, unidad, modelo de conversión y correlaciones. La suma lineal del formato da un resultado mayor y no es la combinación estándar GUM para componentes independientes.

## 6. Datos sensibles e identificadores a anonimizar

Antes de usar capturas, tablas o el archivo en el curso, anonimizar:

- **Serie del analizador** `1D1F3L0U`, números de serie del generador/calibrador `905405` y `9197`, número de botella `EI0085279` y certificado `080822CA-5`.
- **Nombres de analistas** en hojas 1–6.
- **Nombre y dirección del laboratorio**: “Laboratorio S.G.I. S.A.S Carrera 32B # 22B-29” (`Hoja6!B9`).
- Nombres de autoría de comentarios incrustados en la hoja y cualquier identificador del sistema documental, conservando solo los campos técnicos necesarios.
- Revisar también si el nombre del archivo, metadatos o capturas muestran al cliente. Mantener los valores técnicos anonimizados solo si el cliente autoriza su uso pedagógico.

## Anexo — Índice de capturas

| Figura | Hoja | Celdas | Error ilustrado | Archivo |
|---:|---|---|---|---|
| 1 | 1. LIN, CURV DE CAL Y SENSI | O23:AD23 | Falta vencimiento e incertidumbre certificada del cilindro | `capturas/NO2/NO2_18_trazabilidad_cilindro.png` |
| 2 | 5. INCERTIDUMBRE | T14:T17 | Valores de incertidumbre sin certificados adjuntos para verificar cobertura/vigencia | `capturas/NO2/NO2_06_datos_sin_certificados.png` |
| 3 | 1. LIN, CURV DE CAL Y SENSI | R15 | Rango de temperatura aprobado de 20–30 °C | `capturas/NO2/NO2_07_rango_aprobado.png` |
| 4 | 1. LIN, CURV DE CAL Y SENSI | X250:Y250 | Ensayo registrado a 18 °C, fuera del rango aprobado | `capturas/NO2/NO2_08_temperatura_fuera_rango.png` |
| 5 | 2. LIMITES | L59:L60, N59:N60 | Unidad ppm/ppb y conversión no explícitas en los resultados | `capturas/NO2/NO2_13_ruido_unidad.png` |
| 6 | 4. PRECI. (PRECI INTERME) | I100:I101 | Comparación de p con t crítico en las decisiones de prueba t | `capturas/NO2/NO2_15_prueba_t.png` |
| 7 | 3. PRECI. (REPETI), EXA Y VER | O50 | Intervalo QC programado 80±10,1 % | `capturas/NO2/NO2_14_criterio_qc.png` |
| 8 | 6. INFORME | B48 | Criterio QC narrado como 80±15,1 % | `capturas/NO2/NO2_17_texto_criterio_informe.png` |
| 9 | 5. INCERTIDUMBRE | Q41:Q42 | Tipo A combinado entre cuatro puntos sin transferencia explícita al mensurando | `capturas/NO2/NO2_05_tipo_a.png` |
| 10 | 5. INCERTIDUMBRE | F99, H99, J99, T15, T118 | Doble división del componente del fotómetro; J99 ya incluye ÷2 y T118 vuelve a dividir por 200 | `capturas/NO2/NO2_19_doble_conversion_fotometro.png`, `capturas/NO2/NO2_20_doble_conversion_enlace.png`, `capturas/NO2/NO2_21_doble_conversion_resumen.png` |
| 11 | 5. INCERTIDUMBRE | T118:T122 | Conversión de valores porcentuales por 200; doble división confirmada para el fotómetro en T118 | `capturas/NO2/NO2_02_division_por_200.png` |
| 12 | 5. INCERTIDUMBRE | T123:T124 | Suma lineal y ausencia de fórmula para incertidumbre expandida | `capturas/NO2/NO2_01_combinacion_y_expandida.png` |
| 13 | 6. INFORME | A59 | Incertidumbre combinada declarada de 0,0176 y expandida U=3,52 % | `capturas/NO2/NO2_16_referencia_informe_a59.png` |
| 14 | 5. INCERTIDUMBRE | T19 | k=2 fijo sin sustento de cobertura ni grados de libertad | `capturas/NO2/NO2_03_factor_cobertura.png` |
| 15 | 5. INCERTIDUMBRE | T89:T91 | Uso de resolución/√6 sin justificación | `capturas/NO2/NO2_04_resolucion_raiz6.png` |
| 16 | 1. LIN, CURV DE CAL Y SENSI | J82:K82 | Covarianza entre operaciones de NO/NOx no modelada | `capturas/NO2/NO2_12_covarianza_canales.png` |
| 17 | 1. LIN, CURV DE CAL Y SENSI | AE63, V71, W71 | Primera campaña: respuesta enlazada al patrón y no a W71 | `capturas/NO2/NO2_09_error_curva_nox_1.png` |
| 18 | 1. LIN, CURV DE CAL Y SENSI | AE166, V174, W174 | Segunda campaña: respuesta enlazada al patrón y no a W174 | `capturas/NO2/NO2_10_error_curva_nox_2.png` |
| 19 | 1. LIN, CURV DE CAL Y SENSI | AE274, V282, W282 | Tercera campaña: respuesta enlazada al patrón y no a W282 | `capturas/NO2/NO2_11_error_curva_nox_3.png` |
