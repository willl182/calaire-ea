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
Fuente: [SOL_M5](global/SOL_M5.md), §§1–2.
:::

## Caso de estudio

El conjunto es sintético: tres ciclos con cero previo, seis niveles entre 20 y 180 nmol/mol y cero posterior. La etiqueta ppb del CSV es numéricamente equivalente; aquí se informa nmol/mol.

::: notes
No son datos operativos ni de un analizador real. Fuente: [SOL_M5](global/SOL_M5.md), §1.
:::

## Certificado simulado de la referencia

La referencia tiene pendiente $m=1.003$, intercepto $b=-0.4\ \mathrm{nmol/mol}$ e incertidumbre expandida $U(X)=0.5+0.01X\ \mathrm{nmol/mol}$, con $k=2$.

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §1.
:::

## Mantener separadas las magnitudes

Se conserva `lectura_ref`, se calcula el valor corregido $X$, y se obtiene $d=I_{UUT}-X$. La regresión produce además un residuo $e$: no es la misma diferencia.

::: notes
$d$ mide diferencia frente a referencia; $e$ mide distancia a la recta ajustada. Fuente: [SOL_M5](global/SOL_M5.md), §§1 y 2, paso 3.
:::

## Corrección de la lectura de referencia

\[
X=\frac{I_{ref}-b}{m}
=\frac{I_{ref}-(-0.4)}{1.003}
=\frac{I_{ref}+0.4}{1.003}.
\]

No se multiplica por la pendiente ni se sobrescribe la lectura original.

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 1.
:::

## Ejemplo a 20 nmol/mol · valor corregido

Para ciclo 1, nominal 20 nmol/mol, $I_{ref}=19.73$:

\[
X=\frac{19.73+0.4}{1.003}=20.069791\ \mathrm{nmol/mol}.
\]

::: notes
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
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 1.
:::

## La incertidumbre del certificado no modifica el límite

En el ejemplo de 20 nmol/mol:

\[
U(X)=0.5+0.01(20.069791)=0.700698\ \mathrm{nmol/mol},\quad k=2.
\]

La regla binaria del ejercicio no suma esta incertidumbre a los límites.

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 1.
:::

## Criterio de conformidad · puntos

- Si $X\le50$: $|d|\le1.5\ \mathrm{nmol/mol}$.
- Si $X>50$: $|100d/X|\le3.1\%$.

No se calculan porcentajes para puntos con $X\le50$, incluidos los ceros.

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §§1 y 2, paso 2.
:::

## Criterio de conformidad · ciclos

Cada pendiente debe estar entre 0.97 y 1.03; cada intercepto, entre −3 y +3 nmol/mol. Además, $s_m<0.0075$ y $s_b<1.00\ \mathrm{nmol/mol}$.

::: notes
Las desviaciones estándar son muestrales y se calculan con los coeficientes sin redondear. Fuente: [SOL_M5](global/SOL_M5.md), §§1 y 2, pasos 3 y 5.
:::

## Máximas diferencias absolutas por ciclo

- Ciclo 1: $1.361675\ \mathrm{nmol/mol}$, nivel 180.
- Ciclo 2: $0.609402\ \mathrm{nmol/mol}$, nivel 70.
- Ciclo 3: $1.129671\ \mathrm{nmol/mol}$, cero previo.

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 2.
:::

## Máximos para la decisión por puntos

En $X\le50$, el máximo es $1.129671\ \mathrm{nmol/mol}<1.5$. En $X>50$, el máximo relativo es $0.873963\%<3.1\%$.

::: notes
Los puntos se evaluaron sin redondeo previo. Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 2.
:::

## Modelo de regresión por ciclo

Se ajustan las ocho observaciones de cada ciclo, incluidos ceros y niveles:

\[
I_{UUT,i}=b_j+m_jX_i+e_i,
\qquad e_i=I_{UUT,i}-(b_j+m_jX_i).
\]

::: notes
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
Los tres ajustes incluyen ceros y niveles. Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.
:::

## Las pendientes e interceptos cumplen

Las pendientes 0.991209, 0.995917 y 0.992973 están entre 0.97 y 1.03. Los interceptos +0.593923, +0.206211 y +0.856651 nmol/mol están entre −3 y +3 nmol/mol.

::: notes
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
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.
:::

## Residuo y diferencia de conformidad

El residuo $e=I_{UUT}-\hat I_{UUT}$ mide distancia a la recta ajustada. La diferencia $d=I_{UUT}-X$ mide sesgo frente al valor corregido de referencia; no deben intercambiarse.

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.
:::

## Desviación residual: qué representa

\[
s_{res,j}=\sqrt{\frac{\sum_{i=1}^{8}e_{ij}^{2}}{8-2}}
\]

Se estiman dos parámetros. $s_{res}$ describe dispersión del ajuste dentro del ciclo; no es un criterio de conformidad del ejercicio.

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 3.
:::

## Estabilidad entre ciclos · pendientes

La media muestral de pendientes es $\bar m=0.993366226$ y su desviación estándar:

\[
s_m=0.002378<0.0075.
\]

::: notes
Se usa $n-1=2$ en la varianza muestral. Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.
:::

## Estabilidad entre ciclos · interceptos

La media muestral de interceptos es $\bar b=0.552261190\ \mathrm{nmol/mol}$ y su desviación estándar:

\[
s_b=0.327215\ \mathrm{nmol/mol}<1.00\ \mathrm{nmol/mol}.
\]

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.
:::

## Cambios de un ciclo al siguiente

- Pendiente: $m_2-m_1=+0.004708$; $m_3-m_2=-0.002943$.
- Intercepto: $b_2-b_1=-0.387712$; $b_3-b_2=+0.650440\ \mathrm{nmol/mol}$.

No hay una secuencia monotónica limpia.

::: notes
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
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.
:::

## El cambio de cero del ciclo 3

El cambio de −0.63 nmol/mol es el mayor indicio de variación dentro de un ciclo. No es un criterio adicional de rechazo, pero motiva revisar estabilidad, aire cero, fugas, tiempos y montaje antes de ajustar.

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.
:::

## Tres ciclos no estiman la deriva histórica

La deriva pequeña puede quedar enmascarada por ruido, distribución de puntos y falta de ajuste. Tres ciclos permiten comprobar estabilidad durante esta verificación, pero no estimar con firmeza una deriva entre meses.

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 5.
:::

## Diagnóstico global · uso complementario

El ajuste de las 24 observaciones es $I_{UUT}=0.552141+0.993370X$, con $s_{res}=0.453232\ \mathrm{nmol/mol}$ y residuo máximo $0.737749\ \mathrm{nmol/mol}$. No sustituye los ajustes por ciclo.

::: notes
Es diagnóstico complementario, no requisito del entregable. Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 4.
:::

## El extremo alto sugiere revisar

El residuo global medio a 180 nmol/mol es −0.2742 nmol/mol, tras medias positivas entre 40 y 140. Sugiere posible falta de ajuste en el extremo alto, pero no demuestra curvatura ni deriva histórica.

::: notes
Los residuos a 180 nmol/mol no conservan el signo entre ciclos, y el efecto del nivel se confunde con el orden ascendente de medición. Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 4.
:::

## Contraste con los efectos sintéticos

Los metadatos inyectan pendiente base 0.9950, offset +0.30 nmol/mol, deriva de cero +0.15 por ciclo, deriva de pendiente +0.0008 por ciclo, curvatura $-1.85\times10^{-5}$ y ruido 0.25 nmol/mol RMS más 0.15 % proporcional.

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 6.
:::

## La curvatura inyectada no se identifica de forma única

A 180 nmol/mol, la curvatura teórica aporta

\[
-1.85\times10^{-5}(180)^2=-0.5994\ \mathrm{nmol/mol}.
\]

El signo y orden de magnitud son compatibles con el patrón global; el ruido impide recuperarlo exactamente en cada ciclo.

::: notes
El contraste explica el diseño sintético conocido, no prueba identificación única a partir de los datos. Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 6.
:::

## Matriz de cobertura · residuos y ciclos

| Evidencia | Qué cubre | Qué no cubre |
|---|---|---|
| Residuos por ciclo | Dispersión y falta de ajuste local | Patrón, meses, montaje futuro |
| Tres ciclos | Estabilidad corta | Deriva histórica, otros operadores |

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 7.
:::

## Matriz de cobertura · certificado y ceros

| Evidencia | Qué cubre | Qué no cubre |
|---|---|---|
| Certificado | Valor corregido y $U(X)$ | Montaje local no declarado |
| Ceros pre/post | Cambio aditivo corto | Pendiente, interferencias |

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 7.
:::

## La matriz no es un presupuesto

La matriz describe la cobertura de la evidencia; no implica independencia entre fuentes. Residual, repetibilidad y precisión intermedia pueden solaparse; OLS no incluye automáticamente la incertidumbre del patrón.

::: notes
No se suman las cifras como cuatro contribuciones independientes ni se concluye trazabilidad completa. Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 7.
:::

## Decisión por puntos

| Requisito | Resultado | Decisión |
|---|---:|:---:|
| $X\le50$: máximo $\lvert d\rvert$ ≤ 1.5 | 1.129671 nmol/mol | Cumple |
| $X>50$: máximo porcentual ≤ 3.1 % | 0.873963 % | Cumple |

::: notes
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
Fuente: [SOL_M5](global/SOL_M5.md), §2, paso 8.
:::

## Limitaciones de la conclusión

La conformidad es la decisión binaria del ejercicio para 24 puntos y tres ciclos. No demuestra ausencia de sesgo o deriva histórica fuera del intervalo, las condiciones, el montaje y el periodo ensayados.

::: notes
Los límites son formativos, no obligaciones locales; el sistema de calidad real define regla de decisión y tratamiento del riesgo. Fuente: [SOL_M5](global/SOL_M5.md), §§1 y 4.
:::

## Antes de intervenir

No se justifica ajustar: se conserva el estado encontrado. Antes de intervenir, revisar estabilización, aire cero, fugas, tubería, flujo, presión, temperatura y aplicación del certificado.

::: notes
El patrón global aconseja vigilar el extremo alto; el cambio de cero del ciclo 3 fue −0.63 nmol/mol. Fuente: [SOL_M5](global/SOL_M5.md), §4.
:::

## Criterio de respuesta completa

Debe corregir $X$, preservar la lectura original, evaluar las 24 diferencias, ajustar por ciclo con ceros y niveles, informar residuos y estabilidad, completar cobertura y concluir conforme con verificaciones previas al ajuste.

::: notes
El ajuste global es opcional. Fuente: [SOL_M5](global/SOL_M5.md), §5.
:::

## Criterio de respuesta parcial

Es parcial si llega a la decisión correcta, pero omite operaciones, ceros, deriva, matriz de cobertura o análisis de residuos.

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §5.
:::

## Errores que cambian la decisión

Es incorrecto usar la referencia sin corregir, invertir la ecuación, excluir ceros de las regresiones, aplicar porcentajes al cero, sumar incertidumbre a los límites o decidir solo por pendiente o $R^2$.

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §5.
:::

## Errores de interpretación frecuentes

No redondear antes de obtener residuos o desviaciones; no confundir variación intraciclo con deriva histórica; no declarar demostrada una causa por el patrón residual; no sumar fuentes solapadas ni extrapolar fuera del intervalo.

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §6.
:::

## GUM y EN · alcance del ejemplo

El ejemplo adicional usa las 24 observaciones sintéticas. La adaptación GUM estima incertidumbre de la recta media; el cálculo EN ilustra falta de ajuste con grupos que no cumplen el diseño normativo de réplicas.

::: notes
El código R se omite. La adaptación EN no es un test conforme ni representa un equipo real. Fuente: [SOL_M5](global/SOL_M5.md), §7.
:::

## Incertidumbre GUM de la recta media

A 120 nmol/mol, $u_c[b(120)]=0.119879\ \mathrm{nmol/mol}$ tanto con origen 0 como centrado en $\bar X=68.717597$. Centrar anula el término cruzado, pero no cambia la incertidumbre de la recta media.

::: notes
El resultado no incluye dispersión individual, incertidumbre del patrón ni efectos no modelados. Fuente: [SOL_M5](global/SOL_M5.md), §7.
:::

## Falta de ajuste EN · adaptación demostrativa

El máximo relativo observado es $r_{max}=0.235886767\%$. A $l_h=120\ \mathrm{nmol/mol}$:

\[
u_{l,lh}=\frac{0.235886767}{100}\frac{120}{\sqrt3}=0.163427\ \mathrm{nmol/mol}\approx0.1634\ \mathrm{nmol/mol}.
\]

::: notes
Hay tres observaciones por nivel positivo, no las cinco mínimas citadas; referencias varían ligeramente. Fuente: [SOL_M5](global/SOL_M5.md), §7.
:::

## No sumar dos estimaciones del mismo efecto

La incertidumbre GUM de la recta media (0.1199 nmol/mol) y el término rectangular EN (0.1634 nmol/mol) tienen alcances distintos. No se suman como dos filas de curvatura sin demostrar que cubren efectos distintos.

::: notes
El criterio EN $r_{max}\le4\%$ no se usa como dato. Fuente: [SOL_M5](global/SOL_M5.md), §7.
:::

## Resultado final del caso

\[
**CONFORME** según la regla binaria del ejercicio.
\]

Cumplen los puntos, pendientes, interceptos y condiciones de estabilidad entre ciclos. Se conserva el estado; el extremo alto se vigila sin afirmar curvatura demostrada.

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §4.
:::

## Mensaje de cierre

Una verificación multipunto permite decidir sobre los puntos y ciclos ensayados, no probar estabilidad histórica. Separar diferencia, residuo y cobertura evita convertir una conformidad acotada en una afirmación metrológica más amplia.

::: notes
Fuente: [SOL_M5](global/SOL_M5.md), §§2, 4 y 7.
:::
