---
title: "Solución M3 — Ejercicio Sabio 2030"
subtitle: "Conversión y combinación de especificaciones como incertidumbres estándar"
lang: es-CO
slide-level: 2
aspectratio: 169
---

## Propósito del ejercicio

Convertir las especificaciones de ruido, deriva de cero, linealidad y generador en incertidumbres estándar comparables, y combinarlas sin duplicar efectos.

::: notes
Fuente: [SOL_M3](global/SOL_M3.md), §1. Cada diapositiva desarrolla una sola decisión o transformación del caso.
:::

---

## Información que debe acompañar cada fila

Cada componente debe registrar su clasificación Tipo A/B, PDF, tratamiento matemático, unidad, supuesto justificativo y posible cobertura por otra cifra.

::: notes
Esta trazabilidad evita convertir una especificación de manera automática sin saber qué representa.
:::

---

## Clasificación del caso

Las cuatro evaluaciones son Tipo B porque se obtienen de especificaciones documentales y no del análisis estadístico de observaciones realizadas en el ejercicio.

::: notes
Tipo B describe el método de evaluación; no significa que el efecto sea necesariamente sistemático.
:::

---

## Supuesto de combinación

El caso base adopta, con finalidad didáctica, independencia entre componentes y coeficientes de sensibilidad $c_i=1$.

::: notes
Si existieran correlaciones o coeficientes distintos de uno, el modelo de combinación tendría que modificarse.
:::

---

## Ruido de cero: dato original

La ficha informa un ruido de cero de $0.6\ \mathrm{ppb\ RMS}$.

::: notes
Fuente: [SOL_M3](global/SOL_M3.md), §2.1.
:::

---

## Ruido de cero: interpretación

Como supuesto didáctico explícito, el RMS se interpreta como la incertidumbre estándar del ruido de una indicación individual, siempre que definición, promedio y condiciones sean compatibles.

::: notes
El dato RMS por sí solo no prueba normalidad ni media cero; ambas condiciones deben verificarse en una aplicación real.
:::

---

## Ruido de cero: PDF

Se adopta una PDF normal centrada en cero únicamente como supuesto didáctico compatible con el uso del RMS.

::: notes
No se debe inferir automáticamente la forma de la distribución solo a partir de la etiqueta RMS.
:::

---

## Ruido de cero: conversión

Como el RMS ya se trata como una desviación estándar, el divisor es uno: 

\[
u_{\mathrm{ruido}}=\frac{0.6\ \text{ppb}}{1}=0.600\ \text{ppb}.
\]

::: notes
Resultado sin redondeo adicional: 0.6 ppb.
:::

---

## El ruido no usa divisor rectangular

No se divide el RMS por $\sqrt{3}$, porque la ficha no proporcionó un intervalo de límites equiprobables.

::: notes
Aplicar raíz de tres convertiría dos veces una cifra que aquí ya representa una desviación estándar.
:::

---

## El ruido no es la incertidumbre de una media

No se divide el RMS por $\sqrt{n}$, porque el mensurando del ejercicio es una indicación individual y no la media de $n$ observaciones independientes.

::: notes
Usar raíz de n cambiaría el resultado que se está modelando.
:::

---

## Deriva de cero: dato original

La especificación $\lvert\delta_{\mathrm{deriva}}\rvert<1.0\ \mathrm{ppb}$ en 24 h se representa mediante un intervalo simétrico de $-1.0$ a $+1.0\ \mathrm{ppb}$.

::: notes
Fuente: [SOL_M3](global/SOL_M3.md), §2.2.
:::

---

## Deriva de cero: PDF

Se propone una PDF rectangular porque solo se conocen límites finitos y no existe información que favorezca un valor dentro del intervalo.

::: notes
En esas condiciones, la uniforme es la distribución de máxima entropía sobre el soporte finito.
:::

---

## Deriva de cero: semiancho

El límite simétrico define directamente el semiancho $a_{\mathrm{deriva}}=1.0\ \mathrm{ppb}$.

::: notes
El intervalo temporal de 24 h es una condición de validez de esta fila.
:::

---

## Deriva de cero: conversión

Para una PDF rectangular:

\[
u_{\mathrm{deriva}}=\frac{1.0\ \text{ppb}}{\sqrt{3}}
=0.57735\ \text{ppb}\approx0.577\ \text{ppb}.
\]

::: notes
El libro de cálculo conserva más cifras que las presentadas en pantalla.
:::

---

## Linealidad: dato original

La linealidad es $\pm1\ \%\ \mathrm{FS}$ y la escala completa del caso es $\mathrm{FS}=200\ \mathrm{ppb}$.

::: notes
Fuente: [SOL_M3](global/SOL_M3.md), §2.3.
:::

---

## Linealidad: referencia correcta

La especificación de linealidad se aplica a la escala completa de $200\ \mathrm{ppb}$, no al setpoint seleccionado.

::: notes
Esta distinción es una de las decisiones centrales del ejercicio.
:::

---

## Linealidad: semiancho absoluto

Al convertir $1\ \%=0.01$, el semiancho es:

\[
a_{\mathrm{lin}}=0.01\times200\ \text{ppb}=2.0\ \text{ppb}.
\]

::: notes
El intervalo equivalente va de -2.0 a +2.0 ppb.
:::

---

## Linealidad: conversión

Con una PDF rectangular:

\[
u_{\mathrm{lin}}=\frac{2.0\ \text{ppb}}{\sqrt{3}}
=1.15470\ \text{ppb}\approx1.155\ \text{ppb}.
\]

::: notes
La PDF rectangular se justifica por la disponibilidad exclusiva de límites finitos.
:::

---

## Generador: dato original

La exactitud del generador es $\pm1\ \%$ del setpoint y el punto seleccionado es $C_{\mathrm{set}}=120\ \mathrm{ppb}$.

::: notes
Fuente: [SOL_M3](global/SOL_M3.md), §2.4.
:::

---

## Generador: referencia correcta

La especificación del generador se aplica al setpoint de $120\ \mathrm{ppb}$, no a la escala completa del analizador.

::: notes
No intercambiar esta referencia con la utilizada para la linealidad.
:::

---

## Generador: semiancho absoluto

Al convertir $1\ \%=0.01$, el semiancho es:

\[
a_{\mathrm{gen}}=0.01\times120\ \text{ppb}=1.20\ \text{ppb}.
\]

::: notes
El intervalo equivalente va de -1.20 a +1.20 ppb.
:::

---

## Generador: conversión

Con una PDF rectangular:

\[
u_{\mathrm{gen}}=\frac{1.20\ \text{ppb}}{\sqrt{3}}
=0.69282\ \text{ppb}\approx0.693\ \text{ppb}.
\]

::: notes
La PDF uniforme añade la mínima información no disponible cuando solo se conocen los límites.
:::

---

## Escala completa y setpoint no son intercambiables

El mismo $1\ \%$ produce $2.0\ \mathrm{ppb}$ para la linealidad sobre $200\ \mathrm{ppb\ FS}$, pero $1.20\ \mathrm{ppb}$ para el generador sobre $120\ \mathrm{ppb}$.

::: notes
Esta comparación permite detectar rápidamente una referencia porcentual mal aplicada.
:::

---

## Combinación cuadrática

Con independencia y $c_i=1$, la incertidumbre estándar combinada se obtiene mediante:

\[
u_c=\sqrt{\sum_i u_i^2}.
\]

::: notes
Fuente: [SOL_M3](global/SOL_M3.md), §2.5.
:::

---

## Suma de varianzas del caso base

Las cuatro contribuciones producen:

\[
0.600^2+0.57735^2+1.15470^2+0.69282^2
=2.50667\ \text{ppb}^2.
\]

::: notes
Las hojas `Caso_base` y `Verificacion` de la memoria de cálculo reproducen esta operación con fórmulas.
:::

---

## Resultado combinado

La raíz de la suma de varianzas es:

\[
u_c=\sqrt{2.50667}\ \text{ppb}=1.58325\ \text{ppb}
\approx1.583\ \text{ppb}.
\]

::: notes
El valor visible se redondea a tres decimales; el cálculo conserva precisión interna.
:::

---

## Alcance del resultado

El total de $1.583\ \mathrm{ppb}$ corresponde solo a las cuatro filas documentales del caso base y no demuestra por sí mismo que estén libres de solapamiento.

::: notes
Combinar correctamente exige revisar qué efecto cubre cada cifra.
:::

---

## Precisión intermedia: pregunta de cobertura

Si una cifra de precisión intermedia incluye ruido y deriva, esas filas no pueden mantenerse automáticamente junto con ella.

::: notes
Fuente: [SOL_M3](global/SOL_M3.md), §2.6.
:::

---

## Cobertura del ruido

El ruido puede quedar cubierto si la precisión intermedia incluye la dispersión de lecturas obtenidas con el mismo promedio y bajo condiciones compatibles.

::: notes
La decisión correcta es documentar la cobertura y no conservar la fila automáticamente.
:::

---

## Cobertura de la deriva

La deriva de cero puede quedar cubierta si las verificaciones abarcan el periodo de 24 h y los cambios de cero pertinentes.

::: notes
La cobertura temporal debe demostrarse, no suponerse.
:::

---

## Cobertura de la linealidad

La linealidad se mantiene solo si la precisión intermedia no incorpora la falta de ajuste a lo largo del intervalo completo.

::: notes
Una cifra global no cubre necesariamente la linealidad por el solo hecho de incluir repetición y tiempo.
:::

---

## Cobertura del generador

La cobertura del generador depende de que el patrón, la generación y el montaje hayan formado parte del diseño del control de calidad.

::: notes
La revisión debe incluir el certificado y las condiciones del montaje.
:::

---

## Regla para un escenario híbrido

Se sustituye cada fila demostrablemente cubierta por la cifra global y se suman únicamente las fuentes externas o no representadas.

::: notes
La hoja `Cobertura_PI` implementa esta regla, pero no entrega total mientras falten datos o decisiones.
:::

---

## No se inventa un nuevo total

Sin un valor numérico de precisión intermedia y sin cobertura completa no se recalcula el escenario híbrido.

::: notes
En la memoria de cálculo, la celda del total híbrido permanece vacía hasta completar ambos requisitos.
:::

---

## Resultado final del caso base

Las incertidumbres estándar son $0.600$, $0.577$, $1.155$ y $0.693\ \mathrm{ppb}$, con $u_c\approx1.583\ \mathrm{ppb}$.

::: notes
Orden: ruido, deriva de cero, linealidad y generador.
:::

---

## Evidencia de una solución completa

Una solución completa conserva unidades y operaciones, usa $200\ \mathrm{ppb}$ para FS y $120\ \mathrm{ppb}$ para el setpoint, justifica las PDF y revisa doble conteo antes de combinar.

::: notes
Fuente: [SOL_M3](global/SOL_M3.md), §4, criterios de valoración.
:::

---

## Criterio de una respuesta parcial

La respuesta es parcial si el procedimiento es correcto pero contiene un error aritmético menor, omite una unidad o justificación, confunde de forma aislada FS y setpoint, o no muestra uno de los pasos intermedios.

::: notes
Fuente: [SOL_M3](global/SOL_M3.md), §4, respuesta parcial.
:::

---

## Criterio de una respuesta incorrecta

Es incorrecta si convierte mal el RMS o los límites, usa una escala distinta de $200\ \mathrm{ppb}$, mezcla unidades, omite la combinación base o inventa un total para el escenario de precisión intermedia.

::: notes
Fuente: [SOL_M3](global/SOL_M3.md), §4, respuesta incorrecta.
:::

---

## Error crítico: convertir dos veces

Dividir el RMS por $\sqrt{3}$ o por $\sqrt{n}$ sin fundamento subestima la componente de ruido y contradice el mensurando definido.

::: notes
Fuente: [SOL_M3](global/SOL_M3.md), §§4–5.
:::

---

## Error crítico: cambiar la referencia porcentual

Aplicar la linealidad al setpoint o la exactitud del generador a la escala completa altera los semianchos y conduce a un presupuesto incorrecto.

::: notes
La memoria de cálculo mantiene entradas separadas y referencias de celda explícitas para prevenir esta confusión.
:::

---

## Notas para la evaluación

- Exigir la distinción verbal entre porcentaje de FS y porcentaje del setpoint.
- Recordar que máxima entropía no conduce siempre a una PDF rectangular.
- Resolver el escenario con precisión intermedia mediante cobertura, sin inventar un total.
- Aceptar diferencias pequeñas de redondeo si valores y unidades son coherentes.

::: notes
Fuente: [SOL_M3](global/SOL_M3.md), §5, notas para el instructor.
:::

---

## Cierre

La conversión matemática es necesaria, pero la validez del presupuesto depende de interpretar cada cifra, documentar sus condiciones y evitar que el mismo efecto aparezca dos veces.

::: notes
Mensaje final para discusión y enlace con presupuestos posteriores.
:::
