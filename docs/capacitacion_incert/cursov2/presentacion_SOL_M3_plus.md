---
title: "Solución M3+ — Thermo 49i y HORIBA APOA-370"
subtitle: "Conversión documental, subtotales didácticos y control de cobertura"
lang: es-CO
slide-level: 2
aspectratio: 169
---

## Propósito del ejercicio

Convertir especificaciones documentales del Thermo Scientific Model 49i y del HORIBA APOA-370 en incertidumbres estándar, conservando interpretación, divisor, unidad, periodo y posibles solapamientos.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §1.
:::

## Marco común de los dos ejemplos

Se adopta un rango de 0 a $0.2\ \mathrm{ppm}$, equivalente a 0–$200\ \mathrm{ppb}$, con coeficientes de sensibilidad unitarios e independencia como supuesto didáctico.

::: notes
La independencia debe comprobarse o sustituirse con evidencia del sistema real. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §§1 y 3.
:::

## Los dos equipos son analizadores

El Model 49i y el APOA-370 miden ozono; ninguno genera por sí mismo la concentración de referencia aplicada durante una verificación.

::: notes
Esta distinción fija la frontera del subtotal documental. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §1.
:::

## Qué incluye el subtotal documental

El subtotal del analizador puede incluir ruido o sensibilidad, deriva de cero, linealidad y, cuando se incorpora, deriva de span.

::: notes
Es un ejercicio de conversión y no una incertidumbre completa de medición. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §1.
:::

## La ausencia de información no vale cero

La exactitud del generador debe proceder de su certificado o especificación; si esa evidencia no existe, la fila queda pendiente y no se asigna $u_{\mathrm{gen}}=0$.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §§1 y 6.
:::

## Cuándo interviene el punto seleccionado

El punto de trabajo solo entra en una especificación proporcional al setpoint; no interviene en límites expresados como porcentaje de escala completa.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §1.
:::

## Fuente documental del Model 49i

La ficha oficial aporta cifras generales y la Table 1-1 del manual completa condiciones como tiempo de promedio, periodo de deriva y referencia a escala completa.

::: notes
Fuentes enlazadas en [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §2.1.
:::

## Model 49i · ruido y deriva de cero

El ruido de cero es $0.25\ \mathrm{ppb\ RMS}$ con promedio de 60 s; la deriva de cero es menor que $1\ \mathrm{ppb}$ en 24 h y menor que $2\ \mathrm{ppb}$ en siete días.

::: notes
Los periodos son condiciones de validez distintas. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §2.1.
:::

## Model 49i · span y linealidad

La deriva de span es menor que 1 % por mes, incluidos los transductores, y la linealidad es $\pm1\ \%$ de escala completa.

::: notes
La deriva mensual no debe presentarse como diaria. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §2.1.
:::

## Por qué se excluye “precision: 1 ppb”

La ficha no define suficientemente el estadístico, las condiciones ni la cobertura de esa cifra; sumarla podría duplicar ruido u otra medida de dispersión.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §2.1.
:::

## Fuente documental del APOA-370

El ejercicio usa exclusivamente la sección 10.2 del manual indicado, cuya versión declara $0.5\ \mathrm{ppb}$ como $2\sigma$ y las derivas porcentuales aquí analizadas.

::: notes
No mezclar especificaciones de páginas regionales o versiones distintas. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §2.2.
:::

## APOA-370 · rango, detección y respuesta

Para rangos de $0.2\ \mathrm{ppm}$ o menores, el manual declara sensibilidad mínima de $0.5\ \mathrm{ppb}\ (2\sigma)$, reproducibilidad de $\pm1\ \%\ \mathrm{FS}$ y linealidad de $\pm1\ \%\ \mathrm{FS}$.

::: notes
La reproducibilidad se excluye del subtotal hasta definir su cobertura. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §2.2.
:::

## APOA-370 · derivas documentales

Las derivas de cero y span son $\pm1\ \%\ \mathrm{FS}$ por día y $\pm2\ \%\ \mathrm{FS}$ por semana, con cambio de temperatura ambiente dentro de $5\ ^\circ\mathrm{C}$.

::: notes
El caso emplea la especificación diaria; la semanal no se suma para el mismo intervalo. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §2.2.
:::

## Los conteos internos no son concentración

La tolerancia de cero de $\pm3500$ conteos no se convierte a ppb porque falta una función documentada que relacione conteos con concentración.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §2.2.
:::

## SPAN CONC. no es exactitud

El parámetro `SPAN CONC.` registra la concentración nominal del gas aplicado en el analizador; no demuestra la exactitud del generador externo.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §§2.2 y 5.1.
:::

## Clasificación de las entradas

Las conversiones basadas en fichas y manuales son evaluaciones Tipo B: la clasificación depende del método documental, no del carácter aleatorio o sistemático del efecto.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §3.
:::

## Regla 1 · valor RMS

Cuando el RMS es compatible con una desviación estándar del resultado:

\[
u=x_{\mathrm{RMS}}.
\]

::: notes
No se aplica un divisor adicional. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §3.
:::

## Regla 2 · valor declarado como dos sigma

Bajo interpretación normal y centrada:

\[
u=\frac{x_{2\sigma}}{2}.
\]

::: notes
La relación debe estar declarada; no se infiere de cualquier límite de detección. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §3.
:::

## Regla 3 · límite bilateral

Para un límite $\pm a$ representado mediante una PDF rectangular:

\[
u=\frac{a}{\sqrt3}.
\]

::: notes
La PDF se justifica cuando solo se conocen los límites y no se favorecen valores internos. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §3.
:::

## Regla 4 · combinación didáctica

Bajo independencia y $c_i=1$:

\[
u_c=\sqrt{\sum_i u_i^2}.
\]

::: notes
La combinación no demuestra por sí sola ausencia de correlación o doble conteo. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §3.
:::

## Ruido y detección describen cosas distintas

El ruido caracteriza dispersión de indicaciones bajo condiciones definidas; el límite de detección es un umbral de desempeño y no constituye automáticamente un intervalo de error.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §3.1.
:::

## Un límite de detección no es rectangular

No se modela automáticamente con PDF rectangular ni se divide por $\sqrt3$; solo puede aportar una dispersión provisional si existe una relación documental explícita $L=k\sigma$.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §3.1.
:::

## Si existe un RMS pertinente

Se usa directamente como $u_{\mathrm{ruido}}$ y no se añade además el límite de detección que representa la misma dispersión.

::: notes
Primera rama de la decisión documental. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §3.1.
:::

## Si no existe un RMS pertinente

Si el límite está definido como $k\sigma$, puede usarse $L/k$ provisionalmente; si no existe esa relación, se declara el vacío y se mide el ruido mediante Tipo A.

::: notes
Segunda rama de la decisión documental. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §3.1.
:::

## Aplicación al Thermo 49C

Con ruido de cero de $0.5\ \mathrm{ppb\ RMS}$ y límite detectable de $1.0\ \mathrm{ppb}$, se usa $u_{\mathrm{ruido}}=0.5\ \mathrm{ppb}$ y no se agrega el límite como otra fila.

::: notes
El manual no etiqueta expresamente el límite como $2\sigma$. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §3.1.
:::

## Aplicación al Thermo 49i

Con ruido de cero de $0.25\ \mathrm{ppb\ RMS}$ y límite detectable de $0.5\ \mathrm{ppb}$, se usa $u_{\mathrm{ruido}}=0.25\ \mathrm{ppb}$ y no se agrega otra fila.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §3.1.
:::

## Aplicación provisional al APOA-370

Como no se declara un RMS y sí $0.5\ \mathrm{ppb}\ (2\sigma)$, el ejercicio usa provisionalmente:

\[
u=0.5/2=0.25\ \mathrm{ppb}.
\]

::: notes
Esta igualdad numérica no vuelve equivalentes las magnitudes. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §3.1.
:::

## Cómo medir el ruido faltante

Se alimenta aire cero estable, se usa el mismo tiempo de promedio del mensurando y se calcula la desviación estándar de las indicaciones:

\[
s=\sqrt{\frac{\sum_{i=1}^{n}(x_i-\bar{x})^2}{n-1}}.
\]

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §3.1.
:::

## Indicación individual frente a media

Para una indicación individual, $u_{\mathrm{ruido}}=s$; para la media de la serie con autocorrelación, se usa $u(\bar{x})=s/\sqrt{n_{\mathrm{ef}}}$.

::: notes
No sustituir automáticamente $n_{\mathrm{ef}}$ por $n$. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §3.1.
:::

## Desplazamiento y dispersión se separan

La media de cero $\bar{x}$ y la dispersión $s$ son efectos distintos; el RMS respecto de cero puede incluir simultáneamente desplazamiento y ruido.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §3.1.
:::

## Ejemplo A · datos del Model 49i

El caso usa FS de $200\ \mathrm{ppb}$, punto de trabajo de $120\ \mathrm{ppb}$, ruido RMS de $0.25\ \mathrm{ppb}$, deriva de cero de $1\ \mathrm{ppb}/24\ \mathrm{h}$ y límites de 1 % FS para linealidad y span mensual.

::: notes
La exactitud del generador no fue suministrada. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §4.1.
:::

## El punto de 120 ppb no entra en estas filas

Las cuatro conversiones del analizador usan cifras absolutas o porcentajes de FS; ninguna está expresada como porcentaje del punto seleccionado.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §4.1.
:::

## Model 49i · ruido de cero

El RMS para una indicación con promedio de 60 s se conserva como incertidumbre estándar:

\[
u_{\mathrm{ruido},49i}=0.25\ \mathrm{ppb}.
\]

::: notes
No se divide por raíz de tres ni por raíz de n. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §4.2.
:::

## Model 49i · deriva de cero

El límite de semiancho $1\ \mathrm{ppb}$ en 24 h produce:

\[
u_{\mathrm{cero},49i}=\frac{1}{\sqrt3}=0.57735\ \mathrm{ppb}\approx0.577\ \mathrm{ppb}.
\]

::: notes
La componente no representa automáticamente una semana ni un mes. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §4.3.
:::

## Model 49i · semiancho de linealidad

Como el límite es 1 % de FS:

\[
a_{\mathrm{lin},49i}=0.01(200\ \mathrm{ppb})=2.0\ \mathrm{ppb}.
\]

::: notes
No se usa 1 % de 120 ppb. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §4.4.
:::

## Model 49i · incertidumbre de linealidad

Con PDF rectangular:

\[
u_{\mathrm{lin},49i}=\frac{2.0}{\sqrt3}=1.15470\ \mathrm{ppb}\approx1.155\ \mathrm{ppb}.
\]

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §4.4.
:::

## Model 49i · semiancho de deriva de span

Para el mismo rango y conservando el periodo mensual:

\[
a_{\mathrm{span},49i}=0.01(200\ \mathrm{ppb})=2.0\ \mathrm{ppb}.
\]

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §4.5.
:::

## Model 49i · incertidumbre de span

Con PDF rectangular:

\[
u_{\mathrm{span},49i}=\frac{2.0}{\sqrt3}=1.15470\ \mathrm{ppb}\approx1.155\ \mathrm{ppb}.
\]

::: notes
La cifra incluye transductores. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §4.5.
:::

## Una deriva mensual no se divide entre 30

Convertir el límite mensual en uno diario requiere un modelo temporal o datos de verificaciones; cambiar el periodo mediante una división automática no está respaldado.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §4.5.
:::

## Model 49i · subtotal documental

\[
u_{\mathrm{analizador},49i}
=\sqrt{0.25^2+0.57735^2+1.15470^2+1.15470^2}
=1.750\ \mathrm{ppb}.
\]

::: notes
La suma de varianzas es $3.0625\ \mathrm{ppb^2}$. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §4.6.
:::

## Alcance del subtotal del Model 49i

El valor no incluye generador o patrón, certificado de calibración, aire cero, línea, ambiente ni cobertura demostrada mediante datos propios.

::: notes
Es un subtotal didáctico y no una incertidumbre completa. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §4.6.
:::

## Model 49i · resumen de las cuatro filas

- **Ruido:** $0.250\ \mathrm{ppb}$, normal compatible, promedio de 60 s.
- **Deriva de cero:** $0.577\ \mathrm{ppb}$, rectangular, 24 h.
- **Linealidad:** $1.155\ \mathrm{ppb}$, rectangular, 1 % FS.
- **Deriva de span:** $1.155\ \mathrm{ppb}$, rectangular, un mes.

::: notes
Todas son evaluaciones Tipo B. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §4.7.
:::

## Model 49i · fila pendiente

El generador externo no es evaluable con la información suministrada; requiere certificado o especificación de la fuente y no pertenece al analizador.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §4.7.
:::

## Ejemplo B · datos del APOA-370

El caso usa FS de $200\ \mathrm{ppb}$, `SPAN CONC.` de $90\ \mathrm{ppb}$, sensibilidad mínima de $0.5\ \mathrm{ppb}\ (2\sigma)$ y límites diarios de 1 % FS para deriva de cero y span, además de 1 % FS de linealidad.

::: notes
La exactitud del generador externo no fue suministrada. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §5.1.
:::

## El punto de 90 ppb tampoco define la exactitud

`SPAN CONC. = 0.0900 ppm` es una entrada nominal del menú; no demuestra que la fuente produzca $90\ \mathrm{ppb}$ con una exactitud determinada.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §5.1.
:::

## APOA-370 · sensibilidad mínima

Solo para practicar la conversión y bajo interpretación normal:

\[
u_{\mathrm{sens},APOA}=\frac{0.5\ \mathrm{ppb}}{2}=0.250\ \mathrm{ppb}.
\]

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §5.2.
:::

## La sensibilidad es una alternativa provisional

La conversión no demuestra un ruido RMS documental de $0.25\ \mathrm{ppb}$; deben verificarse el origen de $2\sigma$, el promedio, la condición de cero y la posible cobertura por repetibilidad.

::: notes
La alternativa estricta es omitir la fila y medir el ruido. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §5.2.
:::

## APOA-370 · semiancho de deriva de cero

Con FS de $200\ \mathrm{ppb}$:

\[
a_{\mathrm{cero},APOA}=0.01(200\ \mathrm{ppb})=2.0\ \mathrm{ppb}.
\]

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §5.3.
:::

## APOA-370 · incertidumbre de deriva de cero

\[
u_{\mathrm{cero},APOA}=\frac{2.0}{\sqrt3}=1.15470\ \mathrm{ppb}\approx1.155\ \mathrm{ppb}.
\]

::: notes
Corresponde a un día y a un cambio ambiental dentro de 5 °C. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §5.3.
:::

## No se suman las derivas diaria y semanal

Los límites describen intervalos de uso diferentes; para el mismo periodo se selecciona la especificación pertinente y no se agregan ambas filas.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §5.3.
:::

## APOA-370 · linealidad

\[
u_{\mathrm{lin},APOA}=\frac{0.01(200\ \mathrm{ppb})}{\sqrt3}
=1.15470\ \mathrm{ppb}\approx1.155\ \mathrm{ppb}.
\]

::: notes
Se usa FS y no el punto de 90 ppb. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §5.4.
:::

## APOA-370 · deriva de span diaria

\[
u_{\mathrm{span},APOA}=\frac{0.01(200\ \mathrm{ppb})}{\sqrt3}
=1.15470\ \mathrm{ppb}\approx1.155\ \mathrm{ppb}.
\]

::: notes
Describe estabilidad del analizador frente a una entrada span; no es exactitud del generador. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §5.5.
:::

## APOA-370 · subtotal de tres filas

Con sensibilidad, deriva de cero y linealidad:

\[
u_{\mathrm{subtotal},APOA,3}
=\sqrt{0.25^2+1.15470^2+1.15470^2}
=1.652\ \mathrm{ppb}.
\]

::: notes
La suma de varianzas es $2.72917\ \mathrm{ppb^2}$. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §5.6.
:::

## APOA-370 · subtotal paralelo de cuatro filas

Al incorporar la deriva de span diaria:

\[
u_{\mathrm{analizador},APOA,4}
=\sqrt{0.25^2+3(1.15470^2)}
=2.016\ \mathrm{ppb}.
\]

::: notes
La suma de varianzas es $4.0625\ \mathrm{ppb^2}$. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §5.6.
:::

## APOA-370 · enfoque documental estricto

Si se omite la aproximación derivada de la sensibilidad mínima:

\[
u_{\mathrm{analizador},APOA,\mathrm{sin\ aproximación}}
=\sqrt{3(1.15470^2)}=2.000\ \mathrm{ppb}.
\]

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §5.6.
:::

## El total más cercano no decide el enfoque

La diferencia entre $2.000$ y $2.016\ \mathrm{ppb}$ no determina cuál tratamiento es correcto; la decisión depende de definición y pertinencia de la evidencia.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §5.6.
:::

## APOA-370 · resumen de las cuatro filas

- **Sensibilidad provisional:** $0.250\ \mathrm{ppb}$, interpretación normal de $2\sigma$.
- **Deriva de cero:** $1.155\ \mathrm{ppb}$, rectangular, un día.
- **Linealidad:** $1.155\ \mathrm{ppb}$, rectangular, 1 % FS.
- **Deriva de span:** $1.155\ \mathrm{ppb}$, rectangular, un día.

::: notes
Todas son evaluaciones Tipo B; la primera es explícitamente provisional. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §5.7.
:::

## APOA-370 · fila pendiente

El generador externo no es evaluable con la información suministrada y `SPAN CONC.` no reemplaza su certificado o especificación.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §§5.7 y 6.
:::

## Cómo incorporar el generador

Si la fuente declara un límite $\pm g\ \%$ del setpoint y una PDF rectangular es justificable:

\[
u_{\mathrm{gen}}=\frac{(g/100)C_{\mathrm{set}}}{\sqrt3}.
\]

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §6.
:::

## Sistema con Model 49i

Después de revisar independencia y cobertura:

\[
u_{\mathrm{sistema},49i}
=\sqrt{(1.750\ \mathrm{ppb})^2+u_{\mathrm{gen}}^2+u_{\mathrm{otras}}^2}.
\]

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §6.
:::

## Sistema con APOA-370

Después de revisar independencia y cobertura:

\[
u_{\mathrm{sistema},APOA}
=\sqrt{(2.016\ \mathrm{ppb})^2+u_{\mathrm{gen}}^2+u_{\mathrm{otras}}^2}.
\]

::: notes
El subtotal elegido debe estar documentado. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §6.
:::

## Aquí sí intervienen 120 y 90 ppb

Los setpoints solo entran si la especificación real del generador está expresada respecto de ellos; el intervalo configurable de `SPAN CONC.` no es esa evidencia.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §6.
:::

## Comparación · primera cifra

El 49i aporta ruido RMS de $0.25\ \mathrm{ppb}$ a 60 s; el APOA aporta $0.5\ \mathrm{ppb}\ (2\sigma)$. Ambos producen provisionalmente $0.25\ \mathrm{ppb}$, pero no describen magnitudes equivalentes.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §7.
:::

## Comparación · deriva de cero

El 49i declara menos de $1\ \mathrm{ppb}$ en 24 h; el APOA declara $\pm2\ \mathrm{ppb}$ por día a 200 ppb FS. Solo se comparan conservando condiciones y significado del límite.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §7.
:::

## Comparación · linealidad

Ambos límites de 1 % FS equivalen numéricamente a $\pm2\ \mathrm{ppb}$ en la escala de 200 ppb; la coincidencia no prueba comportamiento idéntico.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §7.
:::

## Comparación · deriva de span

El 49i usa un límite mensual y el APOA uno diario; sus periodos son diferentes y no deben presentarse como homólogos.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §7.
:::

## Comparación · subtotales

El subtotal de cuatro filas es $1.750\ \mathrm{ppb}$ para el 49i y $2.016\ \mathrm{ppb}$ para el APOA; son valores didácticos y no bastan para escoger equipo.

::: notes
Ninguno incluye generador integrado. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §7.
:::

## Cobertura · ruido o sensibilidad

Si la precisión intermedia incluye la misma dispersión y el mismo promedio, la fila de ruido o sensibilidad no se mantiene automáticamente.

::: notes
La cobertura debe demostrarse. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §7.
:::

## Cobertura · derivas

Las filas de deriva de cero y span se retiran cuando la precisión intermedia cubre los periodos y cambios pertinentes.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §7.
:::

## Cobertura · linealidad

La linealidad se conserva únicamente si la precisión intermedia no incorpora la respuesta multipunto ni la falta de ajuste en el intervalo.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §7.
:::

## Cobertura · patrón y reproducibilidad

El patrón o generador se mantiene si es externo y no está cubierto; la reproducibilidad del APOA no se añade sin definir qué efectos representa.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §7.
:::

## Presupuesto híbrido

\[
u_c^2=u_{PI}^2+u_{\mathrm{patrón/generador}}^2
+u_{\mathrm{externas\ no\ cubiertas}}^2.
\]

::: notes
No se suman de nuevo los efectos ya incluidos en precisión intermedia. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §7.
:::

## Resultado final · Model 49i

Con FS de 200 ppb: ruido $0.250$, deriva de cero $0.577$, linealidad $1.155$ y deriva de span mensual $1.155\ \mathrm{ppb}$; subtotal didáctico $1.750\ \mathrm{ppb}$.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §8.
:::

## Resultado final · APOA-370

Con FS de 200 ppb: sensibilidad provisional $0.250$ y tres límites de $1.155\ \mathrm{ppb}$; subtotal de tres filas $1.652\ \mathrm{ppb}$ y subtotal paralelo de cuatro filas $2.016\ \mathrm{ppb}$.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §8.
:::

## Resultado pendiente · generador

Ningún subtotal incluye la exactitud del generador; esa fila permanece pendiente hasta contar con evidencia de la fuente externa.

::: notes
Ausencia de dato no significa incertidumbre cero. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §8.
:::

## Tabla final · subtotales de los analizadores

| Entrada | Thermo 49i | APOA-370 |
|---|---:|---:|
| Ruido o sensibilidad | 0.250 (RMS, 60 s) | 0.250 (2σ, provisional) |
| Deriva de cero | 0.577 (24 h) | 1.155 (día) |
| Linealidad | 1.155 (1 % FS) | 1.155 (1 % FS) |
| Deriva de span | 1.155 (mes) | 1.155 (día) |
| **Subtotal de cuatro filas** | **1.750 ppb** | **2.016 ppb** |

::: notes
Subtotal documental didáctico. No incluye generador o patrón externo, certificado, línea, aire cero ni ambiente; tampoco demuestra independencia o ausencia de doble conteo. Las diferencias de periodo y significado impiden usarlo por sí solo para escoger equipo. Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §8.1.
:::

## Respuesta completa · conversiones

Una respuesta completa clasifica las entradas documentales como Tipo B, distingue RMS, $2\sigma$ y límite rectangular, y aplica los divisores 1, 2 y $\sqrt3$, respectivamente.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §9.
:::

## Respuesta completa · escala y tiempo

Usa FS de $200\ \mathrm{ppb}$ para los porcentajes y conserva 24 h, día, semana y mes como condiciones diferentes, sin aplicar FS a 120 o 90 ppb.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §9.
:::

## Respuesta completa · fronteras y cobertura

Reconoce que los analizadores no son generadores, no convierte conteos ni `SPAN CONC.`, evita sumar detección y ruido, y presenta los subtotales con advertencias sobre cobertura, correlación y doble conteo.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §9.
:::

## Criterio de una respuesta parcial

Es parcial si la mayoría de conversiones es correcta pero falta una condición, unidad o supuesto; se confunde sensibilidad con RMS; o se reconoce el vacío del generador sin explicar cómo incorporarlo.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §9.
:::

## Error crítico · divisor o referencia

Es incorrecto dividir el RMS por $\sqrt3$, tratar $0.5\ \mathrm{ppb}\ (2\sigma)$ como $u=0.5\ \mathrm{ppb}$ o calcular linealidad con el punto en vez de FS.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §9.
:::

## Error crítico · periodo o generador

Es incorrecto convertir automáticamente una deriva mensual en diaria, atribuir generación al analizador o usar `SPAN CONC.` como prueba de exactitud del gas.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §9.
:::

## Error crítico · cobertura documental

Es incorrecto tratar detección como intervalo rectangular, mezclar versiones del manual o sumar ruido, sensibilidad, reproducibilidad y precisión intermedia sin auditar cobertura.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §9.
:::

## Nota para el instructor · igualdad numérica

La igualdad $0.5/2=0.25\ \mathrm{ppb}$ no vuelve equivalentes la sensibilidad mínima del APOA y el ruido RMS de 60 s del 49i.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §10.
:::

## Nota para el instructor · escala alternativa

Al repetir con FS de $100\ \mathrm{ppb}$, las filas porcentuales se reducen a la mitad y las filas absolutas permanecen iguales.

::: notes
Actividad de extensión propuesta en [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §10.
:::

## Nota para el instructor · reproducibilidad

La reproducibilidad del APOA queda fuera del subtotal porque incluirla exige definir el resultado y demostrar que aporta una componente no cubierta.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §10.
:::

## Cierre

Las fichas permiten practicar conversiones, pero un presupuesto defendible exige mensurando, evidencia del patrón, condiciones reales y mapa de cobertura; los subtotales no demuestran superioridad metrológica.

::: notes
Fuente: [SOL_M3+](modulos/soluciones/SOL_M3_plus.md), §10.
:::
