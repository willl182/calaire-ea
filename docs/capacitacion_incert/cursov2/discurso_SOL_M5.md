# Discurso — Solución M5 — Verificación multipunto, deriva y conformidad

Guion del presentador para `presentacion_SOL_M5.md` (una sección por diapositiva).

## 1. Propósito del solucionario

**Discurso:** Voy a resolver una verificación multipunto con datos sintéticos. La meta es decidir si los puntos y los tres ciclos cumplen una regla que ya está fijada, y entender qué evidencia aporta cada cálculo. No vamos a construir un presupuesto completo ni a tratar el resultado como una certificación universal. Primero corregiremos la referencia; después compararemos lecturas, ajustaremos cada ciclo, revisaremos estabilidad y cobertura, y terminaremos con la decisión y sus límites.
Fuente: [SOL_M5](global/SOL_M5.md), §§1–2.

## 2. Hoja de ruta

**Discurso:** Esta es la ruta que voy a seguir para que cada resultado tenga un lugar claro. Primero obtenemos el valor de referencia corregido. Luego evaluamos cada diferencia con el límite que corresponde a su concentración. En tercer lugar, ajustamos una recta por ciclo y distinguimos residuos de diferencias. Después medimos la variación entre ciclos y revisamos los ceros. Finalmente, interpretamos qué cubre la evidencia y aplicamos todos los criterios antes de concluir. Antes del paso uno, recordaremos los criterios ya fijados. Cada bloque anunciará el paso correspondiente.
Fuente: [SOL_M5](global/SOL_M5.md), §§1–2.

## 3. Caso de estudio

**Discurso:** Estamos en el caso de estudio, antes del paso uno de la hoja de ruta. Cada ciclo contiene ocho observaciones: un cero previo, seis niveles y un cero posterior. En total analizaremos 24 puntos. Los datos son sintéticos y no describen un analizador real. El archivo conserva la etiqueta ppb, que para esta fracción molar es numéricamente equivalente a nmol/mol; para mantener consistencia, presentaré todos los resultados en nmol/mol.
Fuente: [SOL_M5](global/SOL_M5.md), §1.

## 4. Certificado simulado de la referencia

**Discurso:** El certificado simulado describe la relación de la referencia mediante una pendiente de 1.003 y un intercepto de menos 0.4 nmol por mol. También declara una incertidumbre expandida que depende del valor corregido y usa un factor de cobertura de dos. Esta información define cómo transformar la lectura de referencia en el valor X. Más adelante veremos que la incertidumbre del certificado se reporta, pero no cambia los límites binarios que el enunciado fijó para este ejercicio.
Fuente: [SOL_M5](global/SOL_M5.md), §1.

## 5. Criterio de conformidad · puntos

**Discurso:** Este es el criterio por punto que aplicaremos sin cambiarlo después de ver los resultados. Hasta 50 nmol por mol, incluido el umbral, comparamos la diferencia absoluta con 1.5. Por encima de 50, comparamos la diferencia relativa con 3.1 por ciento. Los ceros también se tratan en el régimen absoluto; no calculamos porcentajes para concentraciones cercanas a cero. A continuación están los criterios complementarios de pendiente, intercepto y estabilidad entre ciclos.
Fuente: [SOL_M5](global/SOL_M5.md), §§1 y 2, paso 2.

## 6. Criterio de conformidad · ciclos

**Discurso:** La decisión no depende solo de los puntos individuales. Cada pendiente de ciclo debe quedar entre 0.97 y 1.03, y cada intercepto entre menos 3 y más 3 nmol por mol. Además, la desviación estándar muestral de las tres pendientes debe ser menor que 0.0075 y la de los interceptos menor que 1.00 nmol por mol. Se calcularán con valores sin redondear. Con estos criterios fijados, pasamos al paso uno.
Fuente: [SOL_M5](global/SOL_M5.md), §§1 y 2, pasos 3 y 5.

## 7. Paso 1 · Corregir la lectura de referencia

**Discurso:** Empezamos el paso uno: convertir cada lectura de referencia en el valor corregido X. Sustituimos el intercepto negativo en la ecuación del certificado, por eso restar menos 0.4 equivale a sumar 0.4; luego dividimos por la pendiente 1.003. No multiplicamos la lectura por la pendiente. También conservamos la columna original, porque necesitamos mantener la trazabilidad del dato observado y poder revisar la transformación.
**Ojo:** No aplicar la ecuación al revés ni sobrescribir la lectura de referencia.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 1.

## 8. Ejemplo a 20 nmol/mol · valor corregido

**Discurso:** Apliquemos la ecuación a un dato concreto. En el ciclo uno, para el nivel nominal de 20, la lectura de referencia es 19.73. Sumamos 0.4 y dividimos el resultado por 1.003; obtenemos X igual a 20.069791 nmol por mol. Ese X, y no la lectura nominal ni la lectura sin corregir, será la base para comparar el analizador bajo prueba. Con X calculado, ahora podemos obtener la diferencia de conformidad.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 1.

## 9. Ejemplo a 20 nmol/mol · diferencia y regla

**Discurso:** La lectura del UUT es 20.44; al restarle el valor corregido X obtenemos una diferencia positiva de 0.370209 nmol por mol. Como X está por debajo o igual a 50, no expresamos esta diferencia como porcentaje: usamos directamente el límite absoluto de 1.5. El valor absoluto de la diferencia está por debajo del límite, así que este punto cumple. En el extremo alto, la regla cambia y usa porcentaje.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 1.

## 10. Ejemplo a 180 nmol/mol · valor y diferencia

**Discurso:** Veamos ahora un punto alto del ciclo uno. La lectura de referencia 179.58 se corrige con la misma operación y da X igual a 179.441675. La lectura del UUT es 178.08; al restar X resulta menos 1.361675 nmol por mol. El signo negativo indica que el UUT leyó por debajo de la referencia corregida. Como X supera 50, para juzgarlo usamos la diferencia relativa, no el límite absoluto de los niveles bajos.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 1.

## 11. Ejemplo a 180 nmol/mol · regla porcentual

**Discurso:** Convertimos la diferencia a porcentaje dividiendo d por X y multiplicando por cien; tomamos el valor absoluto para compararlo con el límite. El resultado es 0.758840 por ciento, menor que 3.1 por ciento, así que también cumple. Fíjense en que la magnitud absoluta de d no se compara aquí con 1.5. Ya vimos ambos regímenes de decisión; ahora aclaramos el papel de la incertidumbre declarada en el certificado.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 1.

## 12. La incertidumbre del certificado no modifica el límite

**Discurso:** Para el punto de 20, la fórmula del certificado da una incertidumbre expandida de 0.700698 nmol por mol con k igual a dos. La reportamos porque caracteriza el valor de referencia, pero el ejercicio ordena aplicar una regla binaria previamente fijada y no añadir esta incertidumbre a los límites. En una evaluación real, el tratamiento del riesgo y la regla de decisión los define el sistema de calidad. Con esta distinción, resumimos los criterios que se aplicarán a todos los puntos y ciclos.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 1.

## 13. Paso 2 · Máximas diferencias absolutas por ciclo

**Discurso:** Estamos en el paso dos de la ruta, la evaluación por punto. El mayor valor absoluto de d en el ciclo uno aparece en 180 y es 1.361675. En el ciclo dos, el máximo es 0.609402 en 70. En el ciclo tres, es 1.129671 en el cero previo. Estos máximos resumen cada ciclo, pero para decidir debemos compararlos con el límite que corresponda a cada concentración; el máximo de cero usa límite absoluto y los niveles altos usan porcentaje.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 2.

## 14. Máximos para la decisión por puntos

**Discurso:** Al reunir todos los puntos de la zona baja, el máximo absoluto es 1.129671 nmol por mol, menor que 1.5. Para la zona alta, el máximo porcentaje es 0.873963 por ciento, menor que 3.1. Por tanto, todos los puntos cumplen su criterio correspondiente. La evaluación se hizo con cifras completas, sin redondear antes de comparar. Ahora pasamos a las rectas por ciclo, que responden preguntas distintas de la diferencia frente a la referencia.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 2.

## 15. Paso 3 · Modelo de regresión por ciclo

**Discurso:** Entramos al paso tres: ajustar una regresión independiente para cada ciclo. En cada ajuste usamos las ocho observaciones, tanto los dos ceros como los seis niveles. La recta predice la lectura del UUT a partir del X corregido; el residuo e es la lectura observada menos esa predicción. Mantener separados los ciclos permite comparar sus pendientes e interceptos y evita ocultar cambios al mezclar todas las observaciones en una sola recta. Veamos los coeficientes obtenidos.
**Ojo:** No excluir los ceros ni reemplazar las tres regresiones por una regresión global.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.

## 16. Resultados de las tres regresiones

**Discurso:** La pendiente del ciclo uno es 0.991209 y su intercepto 0.593923; en el ciclo dos son 0.995917 y 0.206211; y en el ciclo tres, 0.992973 y 0.856651. La desviación residual correspondiente es 0.368146, 0.360195 y 0.522569 nmol por mol. Los coeficientes describen escala y offset de cada ajuste; s residual describe la dispersión alrededor de esa recta. Primero comprobamos los rangos individuales de pendiente e intercepto.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.

## 17. Las pendientes e interceptos cumplen

**Discurso:** Las tres pendientes caen dentro del intervalo permitido de 0.97 a 1.03. Los tres interceptos también quedan dentro de menos 3 a más 3 nmol por mol. Esto confirma los dos criterios individuales por ciclo, pero todavía no dice cuánto varían los ajustes entre sí ni cómo se comportan punto a punto respecto de la recta. Para interpretar el ajuste, revisamos ejemplos de residuos máximos y luego aclaramos la diferencia entre residuo y diferencia de conformidad.
Fuente: [SOL_M5](global/SOL_M5.md), §§1 y 2, paso 3.

## 18. Residuo máximo · ciclo 1

**Discurso:** Para el ciclo uno, el residuo de mayor magnitud está en el nivel nominal 140. Sustituimos X en la recta con intercepto 0.593922529 y pendiente 0.991208632; la lectura predicha es 138.572535881. La lectura observada es 139.20, así que observada menos predicha da un residuo positivo de 0.627464119 nmol por mol. Esto cuantifica la distancia a la recta, no la diferencia respecto de la referencia.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.

## 19. Residuo máximo · ciclo 2

**Discurso:** En el ciclo dos, el residuo máximo aparece en el nivel nominal 70. La recta predice 69.721785 nmol por mol a partir de X igual a 69.800598; la lectura observada es 70.41. Al restar predicción a observación obtenemos más 0.688215. La operación es la misma que en el primer ciclo, aunque cambian los coeficientes. Revisemos el tercer caso y después reuniremos la interpretación.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.

## 20. Residuo máximo · ciclo 3

**Discurso:** En el ciclo tres, el residuo de mayor magnitud está en el cero posterior. La recta predice 1.321952125 nmol por mol para X igual a 0.468594217, mientras que la observación es 0.39. Observación menos predicción da menos 0.931952125. El signo muestra que la lectura quedó por debajo de la recta. Junto con los dos ejemplos anteriores, ya podemos separar con claridad el residuo del sesgo frente a referencia.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.

## 21. Residuo y diferencia de conformidad

**Discurso:** Hago explícita una distinción esencial. El residuo e resta a la lectura observada la lectura predicha por la recta del ciclo; describe ajuste local alrededor del modelo. La diferencia d resta a la lectura del UUT el valor de referencia corregido X; es la magnitud que usamos en la decisión por punto. No son intercambiables, aunque ambas se expresen en nmol por mol. Con esa diferencia conceptual clara, interpretamos ahora la dispersión residual.
**Ojo:** No usar los residuos de la regresión como si fueran las diferencias de conformidad.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.

## 22. Desviación residual: qué representa

**Discurso:** La desviación residual se calcula sumando los cuadrados de los ocho residuos, dividiendo por seis y sacando raíz. El divisor es ocho menos dos porque estimamos dos parámetros: pendiente e intercepto. Así obtenemos una medida de dispersión alrededor de la recta para cada ciclo. El ejercicio no fija un umbral de aceptación para esta cifra, por lo que no debemos convertirla en un criterio adicional ni confundirla con la estabilidad entre ciclos.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.

## 23. Paso 4 · Estabilidad entre ciclos · pendientes

**Discurso:** Pasamos al paso cuatro: comparar los ciclos entre sí. La media de las tres pendientes es 0.993366226. Su desviación estándar muestral es 0.002378, menor que el límite de 0.0075, así que la condición de estabilidad para pendiente se cumple. La desviación muestral usa n menos uno, es decir, dos en este caso. Ahora hacemos la misma evaluación para los interceptos.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.

## 24. Estabilidad entre ciclos · interceptos

**Discurso:** La media de los interceptos es 0.552261190 nmol por mol y su desviación estándar muestral es 0.327215, también por debajo del límite de 1.00. Por tanto, la condición de estabilidad del intercepto se cumple. Estas dispersiones resumen los tres ciclos, pero conviene mirar también los cambios sucesivos y los ceros previo y posterior para detectar señales cortas que una desviación global podría ocultar.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.

## 25. Cambios de un ciclo al siguiente

**Discurso:** De un ciclo al siguiente, la pendiente primero sube 0.004708 y después baja 0.002943. El intercepto baja 0.387712 nmol por mol y luego sube 0.650440. No vemos una secuencia monotónica limpia. Esto no demuestra que no exista deriva: con tres estimaciones ruidosas, la señal pequeña puede quedar enmascarada. Para observar la variación aditiva dentro de cada ciclo, comparemos ahora los ceros previo y posterior.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.

## 26. Ceros observados del UUT

**Discurso:** Los ceros del primer ciclo cambian menos 0.03 nmol por mol; los del segundo, más 0.17; y los del tercero, menos 0.63. El mayor cambio absoluto se observa en el tercer ciclo. Estos pares ayudan a revisar estabilidad de cero durante la verificación, pero no estiman por sí solos una deriva histórica ni describen pendiente o interferencias. Interpretemos el valor de menos 0.63 con ese alcance acotado.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.

## 27. El cambio de cero del ciclo 3

**Discurso:** El cambio de menos 0.63 es el mayor indicio de variación intraciclo en los ceros. No es un criterio de rechazo adicional, porque el enunciado no fijó un límite para ese cambio. Sí es una señal práctica para revisar estabilidad, aire cero, posibles fugas, tiempos de respuesta y condiciones del montaje. Antes de ajustar el instrumento, verificamos primero esas condiciones. Y recordemos que tres ciclos no bastan para describir la historia de deriva de meses.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.

## 28. Tres ciclos no estiman la deriva histórica

**Discurso:** Los coeficientes observados pueden verse afectados por ruido, por cómo se distribuyen los puntos y por falta de ajuste lineal, especialmente en el extremo alto. Por eso, estos tres ciclos permiten hablar de estabilidad durante la verificación realizada, pero no estimar con firmeza una deriva entre meses. Esta limitación nos prepara para distinguir el ajuste global, que es complementario, de los resultados por ciclo que sí exige el ejercicio.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.

## 29. Paso 5 · Diagnóstico global · uso complementario

**Discurso:** Entramos al paso cinco, el de interpretación y diagnósticos. Como complemento, se ajustaron juntas las 24 observaciones y se obtuvo una pendiente de 0.993370, un intercepto de 0.552141 nmol por mol, una desviación residual de 0.453232 y un residuo máximo de 0.737749. Este resumen global sirve para observar patrones generales, pero no reemplaza las regresiones individuales por ciclo. Veamos qué sugiere el extremo alto y qué no permite afirmar.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 4.

## 30. El extremo alto sugiere revisar

**Discurso:** El residuo medio global a 180 es menos 0.2742 nmol por mol, después de valores medios positivos entre 40 y 140. Ese patrón sugiere que vale la pena revisar el extremo alto, pero no demuestra curvatura ni deriva histórica. Los residuos a 180 no mantienen el mismo signo en los tres ciclos, y ese nivel es además el último punto ascendente de cada ciclo, así que no podemos separar nivel y orden de medición. Por eso lo tratamos como señal para vigilar, no como causa probada.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 4.

## 31. Contraste con los efectos sintéticos

**Discurso:** Como conocemos el diseño sintético, podemos contrastar el ajuste con los efectos que se inyectaron: pendiente base 0.9950, offset 0.30, deriva de cero y de pendiente por ciclo, curvatura negativa y ruido aleatorio con una parte proporcional. En datos reales no tendríamos necesariamente esa información de diseño. Aquí sirve para comprobar si el análisis recupera razonablemente las señales, manteniendo claro que no todas serán identificables con solo tres ciclos.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 6.

## 32. La curvatura inyectada no se identifica de forma única

**Discurso:** Si evaluamos la curvatura inyectada a 180 nmol por mol, el término cuadrático aporta menos 0.5994 nmol por mol. El signo y el orden de magnitud son compatibles con el patrón residual global y con algunas diferencias observadas en el extremo alto. Sin embargo, el ruido impide recuperar exactamente ese valor en cada ciclo. Este contraste explica el conjunto sintético; no prueba que curvatura y deriva puedan separarse de forma única usando solo estos datos.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 6.

## 33. Matriz de cobertura · residuos y ciclos

**Discurso:** Seguimos en el paso cinco y revisamos la cobertura de la evidencia. Los residuos por ciclo describen dispersión y falta de ajuste local bajo las condiciones y puntos ensayados; no cubren automáticamente la incertidumbre del patrón, meses de estabilidad ni un montaje futuro. Tres ciclos informan sobre estabilidad corta, pero no sobre deriva histórica ni sobre otros operadores. La matriz evita atribuir a cada dato un alcance que no tiene. Veamos las otras dos fuentes.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 7.

## 34. Matriz de cobertura · certificado y ceros

**Discurso:** El certificado cubre el valor corregido de referencia y la incertidumbre que declara, pero no necesariamente pérdidas o efectos del montaje local. Los ceros previo y posterior informan sobre cambios aditivos cortos, no sobre pendiente ni interferencias. En conjunto, cada fuente responde una pregunta específica. La matriz es una guía de alcance, no una lista de componentes que podamos sumar sin revisar dependencias y solapamientos.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 7.

## 35. La matriz no es un presupuesto

**Discurso:** Es importante no convertir esta matriz en un presupuesto de incertidumbre. Residual, repetibilidad y precisión intermedia pueden describir parte de la misma variación, así que sumarlas como independientes podría contar el mismo efecto varias veces. Además, la regresión OLS no incorpora automáticamente la incertidumbre del patrón. La matriz delimita qué sabemos y qué no; no demuestra por sí sola trazabilidad completa. Ahora sí, con las evidencias ordenadas, aplicamos conjuntamente los criterios de conformidad.
**Ojo:** No sumar contribuciones sin revisar independencia y solapamiento.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 7.

## 36. Paso 6 · Decisión por puntos

**Discurso:** Llegamos al paso seis, la decisión final. Para los puntos hasta 50, el máximo absoluto fue 1.129671 nmol por mol, menor que 1.5; para los puntos altos, el máximo porcentual fue 0.873963 por ciento, menor que 3.1. Ambos criterios por punto cumplen. Falta confirmar en el mismo cuadro de decisión que las pendientes, los interceptos y su estabilidad entre ciclos también cumplen.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 8.

## 37. Decisión por ciclos

**Discurso:** Las pendientes de los tres ciclos están dentro de 0.97 a 1.03 y los interceptos dentro de menos 3 a más 3. La desviación estándar de pendientes, 0.002378, es menor que 0.0075; la de interceptos, 0.327215, es menor que 1.00. Por tanto, todos los criterios por ciclo y de estabilidad también cumplen. La decisión es conforme según la regla del ejercicio, pero debemos expresar el alcance sin generalizar más allá de estos puntos y condiciones.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 8.

## 38. Limitaciones de la conclusión

**Discurso:** La conclusión se limita a los 24 puntos y tres ciclos que acabamos de evaluar. No demuestra que no exista sesgo o deriva histórica fuera del intervalo, bajo otras condiciones, con otro montaje o en otro periodo. Además, los límites son formativos y no sustituyen las obligaciones ni la regla de decisión de un sistema de calidad real. Con este alcance explícito, la clasificación del caso es conforme y no hay una razón numérica para ajustar.
Fuente: [SOL_M5](global/SOL_M5.md), §§1 y 4.

## 39. Antes de intervenir

**Discurso:** El resultado binario es conforme, así que no se justifica ajustar el instrumento; conservamos el estado encontrado. Si hay una señal que merece seguimiento, es el patrón del extremo alto y el cambio de cero del ciclo tres. Antes de intervenir, revisaría estabilización, aire cero, fugas, tubería, flujo, presión, temperatura y que el certificado se haya aplicado correctamente. Esta secuencia evita corregir el instrumento por una señal que podría provenir del montaje o de las condiciones.
Fuente: [SOL_M5](global/SOL_M5.md), §4.

## 40. Criterio de respuesta completa

**Discurso:** Para evaluar una respuesta completa, comprobaría que se corrigió X con la ecuación apropiada sin perder la lectura original, que se calcularon las 24 diferencias y que cada ciclo se ajustó incluyendo ceros y niveles. También debe informar residuos y estabilidad, completar la matriz de cobertura y concluir conforme con las verificaciones previas a cualquier ajuste. El ajuste global puede incluirse como complemento, pero no es requisito. Veamos qué entendemos por respuesta parcial y por errores que cambian la decisión.
Fuente: [SOL_M5](global/SOL_M5.md), §5.

## 41. Criterio de respuesta parcial

**Discurso:** Consideraría parcial una solución que llega a conforme, pero deja incompleto algún razonamiento importante: puede omitir operaciones, excluir la discusión de ceros o deriva, no presentar la matriz de cobertura o no analizar residuos. La decisión correcta es necesaria, pero el solucionario busca que el grupo justifique cómo llegó a ella y reconozca los límites de los datos. A continuación repasamos errores que sí podrían conducir a una decisión equivocada.
Fuente: [SOL_M5](global/SOL_M5.md), §5.

## 42. Errores que cambian la decisión

**Discurso:** Estos errores pueden alterar el resultado o la interpretación: usar la referencia sin corregir, invertir la ecuación, excluir los ceros de las regresiones, aplicar un porcentaje al cero, modificar los límites con la incertidumbre o decidir solo por la pendiente o por un R cuadrado alto. Cada uno omite una parte de la regla que fijamos antes del análisis. También hay errores más sutiles de interpretación que no cambian necesariamente el número, pero sí exageran lo que podemos afirmar.
**Ojo:** Un R cuadrado alto no reemplaza la revisión de residuos.
Fuente: [SOL_M5](global/SOL_M5.md), §5.

## 43. Errores de interpretación frecuentes

**Discurso:** Mantengamos las cifras sin redondear durante los cálculos y redondeemos solo al presentar. No confundamos el cambio de cero dentro de un ciclo con deriva histórica, ni declaremos demostrada una causa solo porque un patrón residual la sugiera. Tampoco sumemos fuentes que se solapan ni extrapolemos la recta fuera del intervalo medido. Con estos cuidados cerramos la evaluación del caso principal. El solucionario añade una ilustración GUM y EN, cuyo alcance también debe quedar muy claro.
Fuente: [SOL_M5](global/SOL_M5.md), §6.

## 44. Ejemplo GUM y EN · alcance del ejemplo

**Discurso:** Como extensión, el solucionario usa los mismos datos para ilustrar dos tratamientos de la falta de ajuste. La adaptación de GUM estima la incertidumbre de la recta media; el cálculo basado en EN ilustra un término de falta de ajuste, pero los grupos no cumplen el diseño normativo de réplicas. No es un test EN conforme ni una afirmación sobre un equipo real. Voy a presentar ambos como ejemplos metodológicos, separados de la decisión binaria ya tomada.
Fuente: [SOL_M5](global/SOL_M5.md), §7.

## 45. Incertidumbre GUM de la recta media

**Discurso:** A 120 nmol por mol, la incertidumbre estándar combinada de la recta media es 0.119879 nmol por mol, tanto si el origen se toma en cero como si se centra en la media de X, 68.717597. Al centrar, se anula el término cruzado entre parámetros, pero la incertidumbre total de la recta media no cambia. Este valor no incluye la dispersión de una lectura individual, la incertidumbre del patrón ni efectos que el modelo no contemple.
Fuente: [SOL_M5](global/SOL_M5.md), §7.

## 46. Falta de ajuste EN · adaptación demostrativa

**Discurso:** Para la ilustración EN, el máximo residual relativo observado es 0.235886767 por ciento. Al convertirlo al nivel de interés de 120 y dividir por la raíz de tres, obtenemos 0.163427, aproximadamente 0.1634 nmol por mol. Esta cifra depende de una adaptación: hay tres observaciones por nivel positivo, las referencias varían ligeramente y el diseño citado requiere más réplicas. Por eso no la presento como resultado de un ensayo normativo conforme.
Fuente: [SOL_M5](global/SOL_M5.md), §7.

## 47. No sumar dos estimaciones del mismo efecto

**Discurso:** La estimación GUM de 0.1199 y el término rectangular EN de 0.1634 tienen alcances distintos, aunque ambos se relacionen con el comportamiento de la curva. No debemos incorporarlos como dos contribuciones independientes de curvatura sin demostrar que representan efectos diferentes. Tampoco se usa aquí el criterio EN de cuatro por ciento como dato: se calculó el máximo observado en este conjunto sintético. Con esto terminamos la extensión y volvemos a la conclusión central.
**Ojo:** No sumar dos estimaciones del mismo efecto sin justificar independencia y alcance.
Fuente: [SOL_M5](global/SOL_M5.md), §7.

## 48. Síntesis

**Discurso:** Recorramos la cadena completa. Primero corregimos la referencia con X igual a la lectura más 0.4, dividida por 1.003, y preservamos el dato original. Después calculamos d y aplicamos el límite absoluto hasta 50 o el porcentual por encima. Ajustamos cada ciclo incluyendo ceros y niveles; los residuos describen la recta, mientras d compara con la referencia. Revisamos estabilidad corta y cobertura sin atribuirles alcance histórico. Finalmente, todos los criterios cumplen: el caso es conforme en los puntos y ciclos ensayados, sin justificar un ajuste.
Fuente: [SOL_M5](global/SOL_M5.md), §§2, 4 y 7.

## 49. Resultado final del caso

**Discurso:** La decisión final es conforme según la regla binaria del ejercicio: cumplen los puntos, las pendientes, los interceptos y las dos condiciones de estabilidad entre ciclos. Conservamos el estado encontrado y no ajustamos. Mantenemos vigilancia sobre el extremo alto, pero no afirmamos que la curvatura esté demostrada. La conclusión queda deliberadamente acotada a los datos y condiciones ensayados. Gracias. Esa es la cadena de razonamiento que permite presentar este solucionario de principio a fin.
Fuente: [SOL_M5](global/SOL_M5.md), §4.
