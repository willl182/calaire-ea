---
title: "Solución M5 — Verificación multipunto, deriva y conformidad"
subtitle: "Caso sintético: corrección, regresión por ciclo, estabilidad y límites de interpretación"
lang: es-CO
slide-level: 2
aspectratio: 169
---

## Propósito del solucionario

Este solucionario corrige la referencia, evalúa 24 puntos en tres ciclos y aplica una regla de conformidad fijada antes del análisis. No construye un presupuesto completo.

::: notes
**Discurso:** Voy a resolver una verificación multipunto con datos sintéticos. La meta es decidir si los puntos y los tres ciclos cumplen una regla que ya está fijada, y entender qué evidencia aporta cada cálculo. No vamos a construir un presupuesto completo ni a tratar el resultado como una certificación universal. Primero corregiremos la referencia; después compararemos lecturas, ajustaremos cada ciclo, revisaremos estabilidad y cobertura, y terminaremos con la decisión y sus límites.
Fuente: [SOL_M5](global/SOL_M5.md), §§1–2.
:::

## Hoja de ruta

Seguiremos seis pasos: corregir la referencia; evaluar diferencias por punto; ajustar y revisar residuos por ciclo; estimar estabilidad y deriva corta; interpretar cobertura y diagnósticos; decidir conformidad y delimitar la conclusión.

::: notes
**Discurso:** Esta es la ruta que voy a seguir para que cada resultado tenga un lugar claro. Primero obtenemos el valor de referencia corregido. Luego evaluamos cada diferencia con el límite que corresponde a su concentración. En tercer lugar, ajustamos una recta por ciclo y distinguimos residuos de diferencias. Después medimos la variación entre ciclos y revisamos los ceros. Finalmente, interpretamos qué cubre la evidencia y aplicamos todos los criterios antes de concluir. Antes del paso uno, recordaremos los criterios ya fijados. Cada bloque anunciará el paso correspondiente.
Fuente: [SOL_M5](global/SOL_M5.md), §§1–2.
:::

## Caso de estudio

El conjunto es sintético: tres ciclos con cero previo, seis niveles entre 20 y 180 nmol/mol y cero posterior. La etiqueta ppb del CSV es numéricamente equivalente; aquí se informa nmol/mol.

::: notes
**Discurso:** Estamos en el caso de estudio, antes del paso uno de la hoja de ruta. Cada ciclo contiene ocho observaciones: un cero previo, seis niveles y un cero posterior. En total analizaremos 24 puntos. Los datos son sintéticos y no describen un analizador real. El archivo conserva la etiqueta ppb, que para esta fracción molar es numéricamente equivalente a nmol/mol; para mantener consistencia, presentaré todos los resultados en nmol/mol.
Fuente: [SOL_M5](global/SOL_M5.md), §1.
:::

## Certificado simulado de la referencia

La referencia tiene pendiente $m=1.003$, intercepto $b=-0.4\ \mathrm{nmol/mol}$ e incertidumbre expandida $U(X)=0.5+0.01X\ \mathrm{nmol/mol}$, con $k=2$.

::: notes
**Discurso:** El certificado simulado describe la relación de la referencia mediante una pendiente de 1.003 y un intercepto de menos 0.4 nmol por mol. También declara una incertidumbre expandida que depende del valor corregido y usa un factor de cobertura de dos. Esta información define cómo transformar la lectura de referencia en el valor X. Más adelante veremos que la incertidumbre del certificado se reporta, pero no cambia los límites binarios que el enunciado fijó para este ejercicio.
Fuente: [SOL_M5](global/SOL_M5.md), §1.
:::

## Criterio de conformidad · puntos

- Si $X\le50$: $|d|\le1.5\ \mathrm{nmol/mol}$.
- Si $X>50$: $|100d/X|\le3.1\%$.

No se calculan porcentajes para puntos con $X\le50$, incluidos los ceros.

::: notes
**Discurso:** Este es el criterio por punto que aplicaremos sin cambiarlo después de ver los resultados. Hasta 50 nmol por mol, incluido el umbral, comparamos la diferencia absoluta con 1.5. Por encima de 50, comparamos la diferencia relativa con 3.1 por ciento. Los ceros también se tratan en el régimen absoluto; no calculamos porcentajes para concentraciones cercanas a cero. A continuación están los criterios complementarios de pendiente, intercepto y estabilidad entre ciclos.
Fuente: [SOL_M5](global/SOL_M5.md), §§1 y 2, paso 2.
:::

## Criterio de conformidad · ciclos

Cada pendiente debe estar entre 0.97 y 1.03; cada intercepto, entre −3 y +3 nmol/mol. Además, $s_m<0.0075$ y $s_b<1.00\ \mathrm{nmol/mol}$.

::: notes
**Discurso:** La decisión no depende solo de los puntos individuales. Cada pendiente de ciclo debe quedar entre 0.97 y 1.03, y cada intercepto entre menos 3 y más 3 nmol por mol. Además, la desviación estándar muestral de las tres pendientes debe ser menor que 0.0075 y la de los interceptos menor que 1.00 nmol por mol. Se calcularán con valores sin redondear. Con estos criterios fijados, pasamos al paso uno.
Fuente: [SOL_M5](global/SOL_M5.md), §§1 y 2, pasos 3 y 5.
:::

## Paso 1 · Corregir la lectura de referencia

\[
X=\frac{I_{ref}-b}{m}
=\frac{I_{ref}-(-0.4)}{1.003}
=\frac{I_{ref}+0.4}{1.003}.
\]

No se multiplica por la pendiente ni se sobrescribe la lectura original.

::: notes
**Discurso:** Empezamos el paso uno: convertir cada lectura de referencia en el valor corregido X. Sustituimos el intercepto negativo en la ecuación del certificado, por eso restar menos 0.4 equivale a sumar 0.4; luego dividimos por la pendiente 1.003. No multiplicamos la lectura por la pendiente. También conservamos la columna original, porque necesitamos mantener la trazabilidad del dato observado y poder revisar la transformación.
**Ojo:** No aplicar la ecuación al revés ni sobrescribir la lectura de referencia.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 1.
:::

## Ejemplo a 20 nmol/mol · valor corregido

Para ciclo 1, nominal 20 nmol/mol, $I_{ref}=19.73$:

\[
X=\frac{19.73+0.4}{1.003}=20.069791\ \mathrm{nmol/mol}.
\]

::: notes
**Discurso:** Apliquemos la ecuación a un dato concreto. En el ciclo uno, para el nivel nominal de 20, la lectura de referencia es 19.73. Sumamos 0.4 y dividimos el resultado por 1.003; obtenemos X igual a 20.069791 nmol por mol. Ese X, y no la lectura nominal ni la lectura sin corregir, será la base para comparar el analizador bajo prueba. Con X calculado, ahora podemos obtener la diferencia de conformidad.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 1.
:::

## Ejemplo a 20 nmol/mol · diferencia y regla

\[
d=20.44-20.069791=+0.370209\ \mathrm{nmol/mol}
\]

Como $X\le50$, se aplica el límite absoluto:

\[
|d|=0.370209\le1.5\ \mathrm{nmol/mol}.
\]

::: notes
**Discurso:** La lectura del UUT es 20.44; al restarle el valor corregido X obtenemos una diferencia positiva de 0.370209 nmol por mol. Como X está por debajo o igual a 50, no expresamos esta diferencia como porcentaje: usamos directamente el límite absoluto de 1.5. El valor absoluto de la diferencia está por debajo del límite, así que este punto cumple. En el extremo alto, la regla cambia y usa porcentaje.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 1.
:::

## Ejemplo a 180 nmol/mol · valor y diferencia

Para ciclo 1:

\[
X=\frac{179.58+0.4}{1.003}=179.441675\ \mathrm{nmol/mol}
\]

\[
d=178.08-179.441675=-1.361675\ \mathrm{nmol/mol}.
\]

::: notes
**Discurso:** Veamos ahora un punto alto del ciclo uno. La lectura de referencia 179.58 se corrige con la misma operación y da X igual a 179.441675. La lectura del UUT es 178.08; al restar X resulta menos 1.361675 nmol por mol. El signo negativo indica que el UUT leyó por debajo de la referencia corregida. Como X supera 50, para juzgarlo usamos la diferencia relativa, no el límite absoluto de los niveles bajos.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 1.
:::

## Ejemplo a 180 nmol/mol · regla porcentual

Como $X>50$:

\[
\left|\frac{100d}{X}\right|
=\left|\frac{100(-1.361675)}{179.441675}\right|
=0.758840\%\le3.1\%.
\]

::: notes
**Discurso:** Convertimos la diferencia a porcentaje dividiendo d por X y multiplicando por cien; tomamos el valor absoluto para compararlo con el límite. El resultado es 0.758840 por ciento, menor que 3.1 por ciento, así que también cumple. Fíjense en que la magnitud absoluta de d no se compara aquí con 1.5. Ya vimos ambos regímenes de decisión; ahora aclaramos el papel de la incertidumbre declarada en el certificado.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 1.
:::

## La incertidumbre del certificado no modifica el límite

En el ejemplo de 20 nmol/mol:

\[
U(X)=0.5+0.01(20.069791)=0.700698\ \mathrm{nmol/mol},\quad k=2.
\]

La regla binaria del ejercicio no suma esta incertidumbre a los límites.

::: notes
**Discurso:** Para el punto de 20, la fórmula del certificado da una incertidumbre expandida de 0.700698 nmol por mol con k igual a dos. La reportamos porque caracteriza el valor de referencia, pero el ejercicio ordena aplicar una regla binaria previamente fijada y no añadir esta incertidumbre a los límites. En una evaluación real, el tratamiento del riesgo y la regla de decisión los define el sistema de calidad. Con esta distinción, resumimos los criterios que se aplicarán a todos los puntos y ciclos.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 1.
:::

## Paso 2 · Máximas diferencias absolutas por ciclo

- Ciclo 1: $1.361675\ \mathrm{nmol/mol}$, nivel 180.
- Ciclo 2: $0.609402\ \mathrm{nmol/mol}$, nivel 70.
- Ciclo 3: $1.129671\ \mathrm{nmol/mol}$, cero previo.

::: notes
**Discurso:** Estamos en el paso dos de la ruta, la evaluación por punto. El mayor valor absoluto de d en el ciclo uno aparece en 180 y es 1.361675. En el ciclo dos, el máximo es 0.609402 en 70. En el ciclo tres, es 1.129671 en el cero previo. Estos máximos resumen cada ciclo, pero para decidir debemos compararlos con el límite que corresponda a cada concentración; el máximo de cero usa límite absoluto y los niveles altos usan porcentaje.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 2.
:::

## Máximos para la decisión por puntos

En $X\le50$, el máximo es $1.129671\ \mathrm{nmol/mol}<1.5$. En $X>50$, el máximo relativo es $0.873963\%<3.1\%$.

::: notes
**Discurso:** Al reunir todos los puntos de la zona baja, el máximo absoluto es 1.129671 nmol por mol, menor que 1.5. Para la zona alta, el máximo porcentaje es 0.873963 por ciento, menor que 3.1. Por tanto, todos los puntos cumplen su criterio correspondiente. La evaluación se hizo con cifras completas, sin redondear antes de comparar. Ahora pasamos a las rectas por ciclo, que responden preguntas distintas de la diferencia frente a la referencia.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 2.
:::

## Paso 3 · Modelo de regresión por ciclo

Se ajustan las ocho observaciones de cada ciclo, incluidos ceros y niveles:

\[
I_{UUT,i}=b_j+m_jX_i+e_i,
\qquad e_i=I_{UUT,i}-(b_j+m_jX_i).
\]

::: notes
**Discurso:** Entramos al paso tres: ajustar una regresión independiente para cada ciclo. En cada ajuste usamos las ocho observaciones, tanto los dos ceros como los seis niveles. La recta predice la lectura del UUT a partir del X corregido; el residuo e es la lectura observada menos esa predicción. Mantener separados los ciclos permite comparar sus pendientes e interceptos y evita ocultar cambios al mezclar todas las observaciones en una sola recta. Veamos los coeficientes obtenidos.
**Ojo:** No excluir los ceros ni reemplazar las tres regresiones por una regresión global.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.
:::

## Resultados de las tres regresiones

Interceptos y residuos en nmol/mol.

| Ciclo | Pendiente $m_j$ | Intercepto $b_j$ | $s_{res}$ |
|---:|---:|---:|---:|
| 1 | 0.991209 | +0.593923 | 0.368146 |
| 2 | 0.995917 | +0.206211 | 0.360195 |
| 3 | 0.992973 | +0.856651 | 0.522569 |

::: notes
**Discurso:** La pendiente del ciclo uno es 0.991209 y su intercepto 0.593923; en el ciclo dos son 0.995917 y 0.206211; y en el ciclo tres, 0.992973 y 0.856651. La desviación residual correspondiente es 0.368146, 0.360195 y 0.522569 nmol por mol. Los coeficientes describen escala y offset de cada ajuste; s residual describe la dispersión alrededor de esa recta. Primero comprobamos los rangos individuales de pendiente e intercepto.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.
:::

## Las pendientes e interceptos cumplen

Las pendientes 0.991209, 0.995917 y 0.992973 están entre 0.97 y 1.03. Los interceptos +0.593923, +0.206211 y +0.856651 nmol/mol están entre −3 y +3 nmol/mol.

::: notes
**Discurso:** Las tres pendientes caen dentro del intervalo permitido de 0.97 a 1.03. Los tres interceptos también quedan dentro de menos 3 a más 3 nmol por mol. Esto confirma los dos criterios individuales por ciclo, pero todavía no dice cuánto varían los ajustes entre sí ni cómo se comportan punto a punto respecto de la recta. Para interpretar el ajuste, revisamos ejemplos de residuos máximos y luego aclaramos la diferencia entre residuo y diferencia de conformidad.
Fuente: [SOL_M5](global/SOL_M5.md), §§1 y 2, paso 3.
:::

## Residuo máximo · ciclo 1

Para el nivel 140:

\[
\hat I_{UUT}=0.593922529+0.991208632(139.202392822)
=138.572535881\ \mathrm{nmol/mol}
\]

\[
e=139.20-138.572535881=+0.627464119\ \mathrm{nmol/mol}.
\]

::: notes
**Discurso:** Para el ciclo uno, el residuo de mayor magnitud está en el nivel nominal 140. Sustituimos X en la recta con intercepto 0.593922529 y pendiente 0.991208632; la lectura predicha es 138.572535881. La lectura observada es 139.20, así que observada menos predicha da un residuo positivo de 0.627464119 nmol por mol. Esto cuantifica la distancia a la recta, no la diferencia respecto de la referencia.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.
:::

## Residuo máximo · ciclo 2

Para el nivel nominal 70:

\[
\hat I_{UUT}=0.206210533+0.995916599(69.800598)
=69.721785\ \mathrm{nmol/mol}
\]

\[
e=70.41-\hat I_{UUT}=+0.688215\ \mathrm{nmol/mol}.
\]

::: notes
**Discurso:** En el ciclo dos, el residuo máximo aparece en el nivel nominal 70. La recta predice 69.721785 nmol por mol a partir de X igual a 69.800598; la lectura observada es 70.41. Al restar predicción a observación obtenemos más 0.688215. La operación es la misma que en el primer ciclo, aunque cambian los coeficientes. Revisemos el tercer caso y después reuniremos la interpretación.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.
:::

## Residuo máximo · ciclo 3

Para el cero posterior:

\[
\hat I_{UUT}=0.856650509+0.992973448(0.468594217)
=1.321952125\ \mathrm{nmol/mol}
\]

\[
e=0.39-1.321952125=-0.931952125\ \mathrm{nmol/mol}.
\]

::: notes
**Discurso:** En el ciclo tres, el residuo de mayor magnitud está en el cero posterior. La recta predice 1.321952125 nmol por mol para X igual a 0.468594217, mientras que la observación es 0.39. Observación menos predicción da menos 0.931952125. El signo muestra que la lectura quedó por debajo de la recta. Junto con los dos ejemplos anteriores, ya podemos separar con claridad el residuo del sesgo frente a referencia.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.
:::

## Residuo y diferencia de conformidad

El residuo $e=I_{UUT}-\hat I_{UUT}$ mide distancia a la recta ajustada. La diferencia $d=I_{UUT}-X$ mide sesgo frente al valor corregido de referencia; no deben intercambiarse.

::: notes
**Discurso:** Hago explícita una distinción esencial. El residuo e resta a la lectura observada la lectura predicha por la recta del ciclo; describe ajuste local alrededor del modelo. La diferencia d resta a la lectura del UUT el valor de referencia corregido X; es la magnitud que usamos en la decisión por punto. No son intercambiables, aunque ambas se expresen en nmol por mol. Con esa diferencia conceptual clara, interpretamos ahora la dispersión residual.
**Ojo:** No usar los residuos de la regresión como si fueran las diferencias de conformidad.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.
:::

## Desviación residual: qué representa

\[
s_{res,j}=\sqrt{\frac{\sum_{i=1}^{8}e_{ij}^{2}}{8-2}}
\]

Se estiman dos parámetros. $s_{res}$ describe dispersión del ajuste dentro del ciclo; no es un criterio de conformidad del ejercicio.

::: notes
**Discurso:** La desviación residual se calcula sumando los cuadrados de los ocho residuos, dividiendo por seis y sacando raíz. El divisor es ocho menos dos porque estimamos dos parámetros: pendiente e intercepto. Así obtenemos una medida de dispersión alrededor de la recta para cada ciclo. El ejercicio no fija un umbral de aceptación para esta cifra, por lo que no debemos convertirla en un criterio adicional ni confundirla con la estabilidad entre ciclos.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.
:::

## Paso 4 · Estabilidad entre ciclos · pendientes

La media muestral de pendientes es $\bar m=0.993366226$ y su desviación estándar:

\[
s_m=0.002378<0.0075.
\]

::: notes
**Discurso:** Pasamos al paso cuatro: comparar los ciclos entre sí. La media de las tres pendientes es 0.993366226. Su desviación estándar muestral es 0.002378, menor que el límite de 0.0075, así que la condición de estabilidad para pendiente se cumple. La desviación muestral usa n menos uno, es decir, dos en este caso. Ahora hacemos la misma evaluación para los interceptos.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.
:::

## Estabilidad entre ciclos · interceptos

La media muestral de interceptos es $\bar b=0.552261190\ \mathrm{nmol/mol}$ y su desviación estándar:

\[
s_b=0.327215\ \mathrm{nmol/mol}<1.00\ \mathrm{nmol/mol}.
\]

::: notes
**Discurso:** La media de los interceptos es 0.552261190 nmol por mol y su desviación estándar muestral es 0.327215, también por debajo del límite de 1.00. Por tanto, la condición de estabilidad del intercepto se cumple. Estas dispersiones resumen los tres ciclos, pero conviene mirar también los cambios sucesivos y los ceros previo y posterior para detectar señales cortas que una desviación global podría ocultar.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.
:::

## Cambios de un ciclo al siguiente

- Pendiente: $m_2-m_1=+0.004708$; $m_3-m_2=-0.002943$.
- Intercepto: $b_2-b_1=-0.387712$; $b_3-b_2=+0.650440\ \mathrm{nmol/mol}$.

No hay una secuencia monotónica limpia.

::: notes
**Discurso:** De un ciclo al siguiente, la pendiente primero sube 0.004708 y después baja 0.002943. El intercepto baja 0.387712 nmol por mol y luego sube 0.650440. No vemos una secuencia monotónica limpia. Esto no demuestra que no exista deriva: con tres estimaciones ruidosas, la señal pequeña puede quedar enmascarada. Para observar la variación aditiva dentro de cada ciclo, comparemos ahora los ceros previo y posterior.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.
:::

## Ceros observados del UUT

Valores en nmol/mol.

| Ciclo | Cero previo | Cero posterior | Posterior − previo |
|---:|---:|---:|---:|
| 1 | 0.56 | 0.53 | −0.03 |
| 2 | 0.30 | 0.47 | +0.17 |
| 3 | 1.02 | 0.39 | −0.63 |

::: notes
**Discurso:** Los ceros del primer ciclo cambian menos 0.03 nmol por mol; los del segundo, más 0.17; y los del tercero, menos 0.63. El mayor cambio absoluto se observa en el tercer ciclo. Estos pares ayudan a revisar estabilidad de cero durante la verificación, pero no estiman por sí solos una deriva histórica ni describen pendiente o interferencias. Interpretemos el valor de menos 0.63 con ese alcance acotado.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.
:::

## El cambio de cero del ciclo 3

El cambio de −0.63 nmol/mol es el mayor indicio de variación dentro de un ciclo. No es un criterio adicional de rechazo, pero motiva revisar estabilidad, aire cero, fugas, tiempos y montaje antes de ajustar.

::: notes
**Discurso:** El cambio de menos 0.63 es el mayor indicio de variación intraciclo en los ceros. No es un criterio de rechazo adicional, porque el enunciado no fijó un límite para ese cambio. Sí es una señal práctica para revisar estabilidad, aire cero, posibles fugas, tiempos de respuesta y condiciones del montaje. Antes de ajustar el instrumento, verificamos primero esas condiciones. Y recordemos que tres ciclos no bastan para describir la historia de deriva de meses.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.
:::

## Tres ciclos no estiman la deriva histórica

La deriva pequeña puede quedar enmascarada por ruido, distribución de puntos y falta de ajuste. Tres ciclos permiten comprobar estabilidad durante esta verificación, pero no estimar con firmeza una deriva entre meses.

::: notes
**Discurso:** Los coeficientes observados pueden verse afectados por ruido, por cómo se distribuyen los puntos y por falta de ajuste lineal, especialmente en el extremo alto. Por eso, estos tres ciclos permiten hablar de estabilidad durante la verificación realizada, pero no estimar con firmeza una deriva entre meses. Esta limitación nos prepara para distinguir el ajuste global, que es complementario, de los resultados por ciclo que sí exige el ejercicio.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.
:::

## Paso 5 · Diagnóstico global · uso complementario

El ajuste de las 24 observaciones es $I_{UUT}=0.552141+0.993370X$, con $s_{res}=0.453232\ \mathrm{nmol/mol}$ y residuo máximo $0.737749\ \mathrm{nmol/mol}$. No sustituye los ajustes por ciclo.

::: notes
**Discurso:** Entramos al paso cinco, el de interpretación y diagnósticos. Como complemento, se ajustaron juntas las 24 observaciones y se obtuvo una pendiente de 0.993370, un intercepto de 0.552141 nmol por mol, una desviación residual de 0.453232 y un residuo máximo de 0.737749. Este resumen global sirve para observar patrones generales, pero no reemplaza las regresiones individuales por ciclo. Veamos qué sugiere el extremo alto y qué no permite afirmar.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 4.
:::

## El extremo alto sugiere revisar

El residuo global medio a 180 nmol/mol es −0.2742 nmol/mol, tras medias positivas entre 40 y 140. Sugiere posible falta de ajuste en el extremo alto, pero no demuestra curvatura ni deriva histórica.

::: notes
**Discurso:** El residuo medio global a 180 es menos 0.2742 nmol por mol, después de valores medios positivos entre 40 y 140. Ese patrón sugiere que vale la pena revisar el extremo alto, pero no demuestra curvatura ni deriva histórica. Los residuos a 180 no mantienen el mismo signo en los tres ciclos, y ese nivel es además el último punto ascendente de cada ciclo, así que no podemos separar nivel y orden de medición. Por eso lo tratamos como señal para vigilar, no como causa probada.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 4.
:::

## Contraste con los efectos sintéticos

Los metadatos inyectan pendiente base 0.9950, offset +0.30 nmol/mol, deriva de cero +0.15 por ciclo, deriva de pendiente +0.0008 por ciclo, curvatura $-1.85\times10^{-5}$ y ruido 0.25 nmol/mol RMS más 0.15 % proporcional.

::: notes
**Discurso:** Como conocemos el diseño sintético, podemos contrastar el ajuste con los efectos que se inyectaron: pendiente base 0.9950, offset 0.30, deriva de cero y de pendiente por ciclo, curvatura negativa y ruido aleatorio con una parte proporcional. En datos reales no tendríamos necesariamente esa información de diseño. Aquí sirve para comprobar si el análisis recupera razonablemente las señales, manteniendo claro que no todas serán identificables con solo tres ciclos.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 6.
:::

## La curvatura inyectada no se identifica de forma única

A 180 nmol/mol, la curvatura teórica aporta

\[
-1.85\times10^{-5}(180)^2=-0.5994\ \mathrm{nmol/mol}.
\]

El signo y orden de magnitud son compatibles con el patrón global; el ruido impide recuperarlo exactamente en cada ciclo.

::: notes
**Discurso:** Si evaluamos la curvatura inyectada a 180 nmol por mol, el término cuadrático aporta menos 0.5994 nmol por mol. El signo y el orden de magnitud son compatibles con el patrón residual global y con algunas diferencias observadas en el extremo alto. Sin embargo, el ruido impide recuperar exactamente ese valor en cada ciclo. Este contraste explica el conjunto sintético; no prueba que curvatura y deriva puedan separarse de forma única usando solo estos datos.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 6.
:::

## Matriz de cobertura · residuos y ciclos

| Evidencia | Qué cubre | Qué no cubre |
|---|---|---|
| Residuos por ciclo | Dispersión y falta de ajuste local | Patrón, meses, montaje futuro |
| Tres ciclos | Estabilidad corta | Deriva histórica, otros operadores |

::: notes
**Discurso:** Seguimos en el paso cinco y revisamos la cobertura de la evidencia. Los residuos por ciclo describen dispersión y falta de ajuste local bajo las condiciones y puntos ensayados; no cubren automáticamente la incertidumbre del patrón, meses de estabilidad ni un montaje futuro. Tres ciclos informan sobre estabilidad corta, pero no sobre deriva histórica ni sobre otros operadores. La matriz evita atribuir a cada dato un alcance que no tiene. Veamos las otras dos fuentes.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 7.
:::

## Matriz de cobertura · certificado y ceros

| Evidencia | Qué cubre | Qué no cubre |
|---|---|---|
| Certificado | Valor corregido y $U(X)$ | Montaje local no declarado |
| Ceros pre/post | Cambio aditivo corto | Pendiente, interferencias |

::: notes
**Discurso:** El certificado cubre el valor corregido de referencia y la incertidumbre que declara, pero no necesariamente pérdidas o efectos del montaje local. Los ceros previo y posterior informan sobre cambios aditivos cortos, no sobre pendiente ni interferencias. En conjunto, cada fuente responde una pregunta específica. La matriz es una guía de alcance, no una lista de componentes que podamos sumar sin revisar dependencias y solapamientos.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 7.
:::

## La matriz no es un presupuesto

La matriz describe la cobertura de la evidencia; no implica independencia entre fuentes. Residual, repetibilidad y precisión intermedia pueden solaparse; OLS no incluye automáticamente la incertidumbre del patrón.

::: notes
**Discurso:** Es importante no convertir esta matriz en un presupuesto de incertidumbre. Residual, repetibilidad y precisión intermedia pueden describir parte de la misma variación, así que sumarlas como independientes podría contar el mismo efecto varias veces. Además, la regresión OLS no incorpora automáticamente la incertidumbre del patrón. La matriz delimita qué sabemos y qué no; no demuestra por sí sola trazabilidad completa. Ahora sí, con las evidencias ordenadas, aplicamos conjuntamente los criterios de conformidad.
**Ojo:** No sumar contribuciones sin revisar independencia y solapamiento.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 7.
:::

## Paso 6 · Decisión por puntos

| Requisito | Resultado | Decisión |
|---|---:|:---:|
| $X\le50$: máximo $\lvert d\rvert$ ≤ 1.5 | 1.129671 nmol/mol | Cumple |
| $X>50$: máximo porcentual ≤ 3.1 % | 0.873963 % | Cumple |

::: notes
**Discurso:** Llegamos al paso seis, la decisión final. Para los puntos hasta 50, el máximo absoluto fue 1.129671 nmol por mol, menor que 1.5; para los puntos altos, el máximo porcentual fue 0.873963 por ciento, menor que 3.1. Ambos criterios por punto cumplen. Falta confirmar en el mismo cuadro de decisión que las pendientes, los interceptos y su estabilidad entre ciclos también cumplen.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 8.
:::

## Decisión por ciclos

Interceptos y $s_b$ en nmol/mol.

| Requisito | Resultado | Decisión |
|---|---:|:---:|
| Pendientes 0.97–1.03 | 0.991209; 0.995917; 0.992973 | Cumple |
| Interceptos −3 a +3 | +0.593923; +0.206211; +0.856651 | Cumple |
| $s_m<0.0075$; $s_b<1.00$ | 0.002378; 0.327215 | Cumple |

::: notes
**Discurso:** Las pendientes de los tres ciclos están dentro de 0.97 a 1.03 y los interceptos dentro de menos 3 a más 3. La desviación estándar de pendientes, 0.002378, es menor que 0.0075; la de interceptos, 0.327215, es menor que 1.00. Por tanto, todos los criterios por ciclo y de estabilidad también cumplen. La decisión es conforme según la regla del ejercicio, pero debemos expresar el alcance sin generalizar más allá de estos puntos y condiciones.
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 8.
:::

## Limitaciones de la conclusión

La conformidad es la decisión binaria del ejercicio para 24 puntos y tres ciclos. No demuestra ausencia de sesgo o deriva histórica fuera del intervalo, las condiciones, el montaje y el periodo ensayados.

::: notes
**Discurso:** La conclusión se limita a los 24 puntos y tres ciclos que acabamos de evaluar. No demuestra que no exista sesgo o deriva histórica fuera del intervalo, bajo otras condiciones, con otro montaje o en otro periodo. Además, los límites son formativos y no sustituyen las obligaciones ni la regla de decisión de un sistema de calidad real. Con este alcance explícito, la clasificación del caso es conforme y no hay una razón numérica para ajustar.
Fuente: [SOL_M5](global/SOL_M5.md), §§1 y 4.
:::

## Antes de intervenir

No se justifica ajustar: se conserva el estado encontrado. Antes de intervenir, revisar estabilización, aire cero, fugas, tubería, flujo, presión, temperatura y aplicación del certificado.

::: notes
**Discurso:** El resultado binario es conforme, así que no se justifica ajustar el instrumento; conservamos el estado encontrado. Si hay una señal que merece seguimiento, es el patrón del extremo alto y el cambio de cero del ciclo tres. Antes de intervenir, revisaría estabilización, aire cero, fugas, tubería, flujo, presión, temperatura y que el certificado se haya aplicado correctamente. Esta secuencia evita corregir el instrumento por una señal que podría provenir del montaje o de las condiciones.
Fuente: [SOL_M5](global/SOL_M5.md), §4.
:::

## Criterio de respuesta completa

Debe corregir $X$, preservar la lectura original, evaluar las 24 diferencias, ajustar por ciclo con ceros y niveles, informar residuos y estabilidad, completar cobertura y concluir conforme con verificaciones previas al ajuste.

::: notes
**Discurso:** Para evaluar una respuesta completa, comprobaría que se corrigió X con la ecuación apropiada sin perder la lectura original, que se calcularon las 24 diferencias y que cada ciclo se ajustó incluyendo ceros y niveles. También debe informar residuos y estabilidad, completar la matriz de cobertura y concluir conforme con las verificaciones previas a cualquier ajuste. El ajuste global puede incluirse como complemento, pero no es requisito. Veamos qué entendemos por respuesta parcial y por errores que cambian la decisión.
Fuente: [SOL_M5](global/SOL_M5.md), §5.
:::

## Criterio de respuesta parcial

Es parcial si llega a la decisión correcta, pero omite operaciones, ceros, deriva, matriz de cobertura o análisis de residuos.

::: notes
**Discurso:** Consideraría parcial una solución que llega a conforme, pero deja incompleto algún razonamiento importante: puede omitir operaciones, excluir la discusión de ceros o deriva, no presentar la matriz de cobertura o no analizar residuos. La decisión correcta es necesaria, pero el solucionario busca que el grupo justifique cómo llegó a ella y reconozca los límites de los datos. A continuación repasamos errores que sí podrían conducir a una decisión equivocada.
Fuente: [SOL_M5](global/SOL_M5.md), §5.
:::

## Errores que cambian la decisión

Es incorrecto usar la referencia sin corregir, invertir la ecuación, excluir ceros de las regresiones, aplicar porcentajes al cero, sumar incertidumbre a los límites o decidir solo por pendiente o $R^2$.

::: notes
**Discurso:** Estos errores pueden alterar el resultado o la interpretación: usar la referencia sin corregir, invertir la ecuación, excluir los ceros de las regresiones, aplicar un porcentaje al cero, modificar los límites con la incertidumbre o decidir solo por la pendiente o por un R cuadrado alto. Cada uno omite una parte de la regla que fijamos antes del análisis. También hay errores más sutiles de interpretación que no cambian necesariamente el número, pero sí exageran lo que podemos afirmar.
**Ojo:** Un R cuadrado alto no reemplaza la revisión de residuos.
Fuente: [SOL_M5](global/SOL_M5.md), §5.
:::

## Errores de interpretación frecuentes

No redondear antes de obtener residuos o desviaciones; no confundir variación intraciclo con deriva histórica; no declarar demostrada una causa por el patrón residual; no sumar fuentes solapadas ni extrapolar fuera del intervalo.

::: notes
**Discurso:** Mantengamos las cifras sin redondear durante los cálculos y redondeemos solo al presentar. No confundamos el cambio de cero dentro de un ciclo con deriva histórica, ni declaremos demostrada una causa solo porque un patrón residual la sugiera. Tampoco sumemos fuentes que se solapan ni extrapolemos la recta fuera del intervalo medido. Con estos cuidados cerramos la evaluación del caso principal. El solucionario añade una ilustración GUM y EN, cuyo alcance también debe quedar muy claro.
Fuente: [SOL_M5](global/SOL_M5.md), §6.
:::

## Ejemplo GUM y EN · alcance del ejemplo

El ejemplo adicional usa las 24 observaciones sintéticas. La adaptación GUM estima incertidumbre de la recta media; el cálculo EN ilustra falta de ajuste con grupos que no cumplen el diseño normativo de réplicas.

::: notes
**Discurso:** Como extensión, el solucionario usa los mismos datos para ilustrar dos tratamientos de la falta de ajuste. La adaptación de GUM estima la incertidumbre de la recta media; el cálculo basado en EN ilustra un término de falta de ajuste, pero los grupos no cumplen el diseño normativo de réplicas. No es un test EN conforme ni una afirmación sobre un equipo real. Voy a presentar ambos como ejemplos metodológicos, separados de la decisión binaria ya tomada.
Fuente: [SOL_M5](global/SOL_M5.md), §7.
:::

## Incertidumbre GUM de la recta media

A 120 nmol/mol, $u_c[b(120)]=0.119879\ \mathrm{nmol/mol}$ tanto con origen 0 como centrado en $\bar X=68.717597$. Centrar anula el término cruzado, pero no cambia la incertidumbre de la recta media.

::: notes
**Discurso:** A 120 nmol por mol, la incertidumbre estándar combinada de la recta media es 0.119879 nmol por mol, tanto si el origen se toma en cero como si se centra en la media de X, 68.717597. Al centrar, se anula el término cruzado entre parámetros, pero la incertidumbre total de la recta media no cambia. Este valor no incluye la dispersión de una lectura individual, la incertidumbre del patrón ni efectos que el modelo no contemple.
Fuente: [SOL_M5](global/SOL_M5.md), §7.
:::

## Falta de ajuste EN · adaptación demostrativa

El máximo relativo observado es $r_{max}=0.235886767\%$. A $l_h=120\ \mathrm{nmol/mol}$:

\[
u_{l,lh}=\frac{0.235886767}{100}\frac{120}{\sqrt3}=0.163427\ \mathrm{nmol/mol}\approx0.1634\ \mathrm{nmol/mol}.
\]

::: notes
**Discurso:** Para la ilustración EN, el máximo residual relativo observado es 0.235886767 por ciento. Al convertirlo al nivel de interés de 120 y dividir por la raíz de tres, obtenemos 0.163427, aproximadamente 0.1634 nmol por mol. Esta cifra depende de una adaptación: hay tres observaciones por nivel positivo, las referencias varían ligeramente y el diseño citado requiere más réplicas. Por eso no la presento como resultado de un ensayo normativo conforme.
Fuente: [SOL_M5](global/SOL_M5.md), §7.
:::

## No sumar dos estimaciones del mismo efecto

La incertidumbre GUM de la recta media (0.1199 nmol/mol) y el término rectangular EN (0.1634 nmol/mol) tienen alcances distintos. No se suman como dos filas de curvatura sin demostrar que cubren efectos distintos.

::: notes
**Discurso:** La estimación GUM de 0.1199 y el término rectangular EN de 0.1634 tienen alcances distintos, aunque ambos se relacionen con el comportamiento de la curva. No debemos incorporarlos como dos contribuciones independientes de curvatura sin demostrar que representan efectos diferentes. Tampoco se usa aquí el criterio EN de cuatro por ciento como dato: se calculó el máximo observado en este conjunto sintético. Con esto terminamos la extensión y volvemos a la conclusión central.
**Ojo:** No sumar dos estimaciones del mismo efecto sin justificar independencia y alcance.
Fuente: [SOL_M5](global/SOL_M5.md), §7.
:::

## Síntesis

- Corregir la referencia: $X=(I_{ref}+0.4)/1.003$; conservar el dato original.
- Evaluar $d$: absoluto hasta 50 nmol/mol, porcentual por encima.
- Ajustar cada ciclo con ceros y niveles; el residuo $e$ no es $d$.
- Revisar estabilidad y cobertura; no extrapolar.
- Conforme en los puntos y ciclos ensayados.

::: notes
**Discurso:** Recorramos la cadena completa. Primero corregimos la referencia con X igual a la lectura más 0.4, dividida por 1.003, y preservamos el dato original. Después calculamos d y aplicamos el límite absoluto hasta 50 o el porcentual por encima. Ajustamos cada ciclo incluyendo ceros y niveles; los residuos describen la recta, mientras d compara con la referencia. Revisamos estabilidad corta y cobertura sin atribuirles alcance histórico. Finalmente, todos los criterios cumplen: el caso es conforme en los puntos y ciclos ensayados, sin justificar un ajuste.
Fuente: [SOL_M5](global/SOL_M5.md), §§2, 4 y 7.
:::

## Resultado final del caso

**CONFORME** según la regla binaria del ejercicio.

Cumplen los puntos, pendientes, interceptos y condiciones de estabilidad entre ciclos. Se conserva el estado; el extremo alto se vigila sin afirmar curvatura demostrada.

::: notes
**Discurso:** La decisión final es conforme según la regla binaria del ejercicio: cumplen los puntos, las pendientes, los interceptos y las dos condiciones de estabilidad entre ciclos. Conservamos el estado encontrado y no ajustamos. Mantenemos vigilancia sobre el extremo alto, pero no afirmamos que la curvatura esté demostrada. La conclusión queda deliberadamente acotada a los datos y condiciones ensayados. Gracias. Esa es la cadena de razonamiento que permite presentar este solucionario de principio a fin.
Fuente: [SOL_M5](global/SOL_M5.md), §4.
:::
