---
title: "Solución M4 — Presupuesto Tipo B del analizador"
subtitle: "Caso a 120 nmol/mol: cálculo, auditoría documental y comparación"
lang: es-CO
slide-level: 2
aspectratio: 169
---

## Propósito del solucionario

Este solucionario convierte siete entradas documentales del analizador Thermo 49i en incertidumbres estándar, las combina bajo independencia y audita qué cifras son defendibles.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §§1–2.
:::

## Caso de estudio

El punto de indicación es $y=120\ \mathrm{ppb}$, la escala completa es $200\ \mathrm{ppb}$, los coeficientes de sensibilidad son unitarios y las entradas se consideran independientes.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §1.
:::

## El mensurando delimita el presupuesto

El mensurando didáctico es la fracción molar de $\mathrm{O_3}$ en aire seco a la salida del acondicionamiento y dentro de la celda, promediada durante 60 s y atribuida mediante calibración vigente.

::: notes
La línea externa y la representatividad espacial/temporal quedan fuera de las fronteras del caso. Fuente: [SOL_M4](global/SOL_M4.md), §2.6.
:::

## Modelo de propagación

Para cada entrada expresada en ppb equivalentes, $u_i(y)=|c_i|u(x_i)$ y, en este caso, $c_i=1$.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §1.
:::

## Cadena de cálculo de cada fila

\[
\boxed{\text{dato}\to a_i\to u(x_i)\to u_i(y)\to u_i^2(y)\to p_i}
\]

- $a_i$: semiancho, si aplica.
- $u(x_i)$: entrada convertida a incertidumbre estándar.
- $u_i(y)=|c_i|u(x_i)$: contribución al mensurando.
- $p_i=100u_i^2/\sum_j u_j^2$: porcentaje de varianza.

::: notes
La igualdad numérica entre u(x_i) y u_i(y) no permite omitir el paso: ocurre porque todas las entradas ya están en ppb equivalentes y c_i=1. Fuente: [SOL_M4](global/SOL_M4.md), §2.2.
:::

## Conversión de una cifra RMS

\[
0.25\ \mathrm{ppb\ RMS}
\to u(x_1)=\frac{0.25}{1}=0.2500\ \mathrm{ppb}
\]

\[
u_1(y)=|1|(0.2500)=0.2500\ \mathrm{ppb}
\]

\[
u_1^2=0.0625\ \mathrm{ppb^2};\qquad
p_1=100\frac{0.0625}{3.0632}=2.04\%
\]

::: notes
La compatibilidad exige conservar el promedio de 60 s y las condiciones de operación. Fuente: [SOL_M4](global/SOL_M4.md), §2.2.
:::

## Conversión de un límite rectangular

Para un límite bilateral $\pm a$ sin información que favorezca valores internos, la PDF rectangular da $u=a/\sqrt{3}$.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §1.
:::

## Deriva de cero en 24 horas

El límite bilateral define $a_2=1.0\ \mathrm{ppb}$:

\[
u(x_2)=\frac{1.0}{\sqrt3}=0.5774\ \mathrm{ppb}
\]

\[
u_2(y)=|1|(0.5774)=0.5774\ \mathrm{ppb}
\]

\[
u_2^2=\frac{1.0^2}{3}=0.3333\ \mathrm{ppb^2};\qquad
p_2=100\frac{0.3333}{3.0632}=10.88\%
\]

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §2.2.
:::

## Deriva de span precargada

Primero se convierte el porcentaje en un límite absoluto:

\[
1\%\ \text{de la lectura}
\to a_3=\frac{1}{100}(120)=1.2\ \mathrm{ppb}.
\]

::: notes
Esta entrada se conserva para reproducir el caso, aunque su periodo debe auditarse contra el manual. Fuente: [SOL_M4](global/SOL_M4.md), §2.2.
:::

## Incertidumbre de la deriva de span

El límite se estandariza y luego se propaga:

\[
u(x_3)=\frac{1.2}{\sqrt3}=0.6928\ \mathrm{ppb}
\]

\[
u_3(y)=|1|(0.6928)=0.6928\ \mathrm{ppb}
\]

\[
u_3^2=\frac{1.2^2}{3}=0.4800\ \mathrm{ppb^2};\qquad
p_3=100\frac{0.4800}{3.0632}=15.67\%
\]

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §2.2.
:::

## Linealidad respecto de escala completa

La base es la escala completa, no la indicación:

\[
1\%\ \mathrm{FS}
\to a_4=\frac{1}{100}(200)=2.0\ \mathrm{ppb}.
\]

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §2.2.
:::

## Incertidumbre de linealidad

El límite se estandariza y luego se propaga:

\[
u(x_4)=\frac{2.0}{\sqrt3}=1.1547\ \mathrm{ppb}
\]

\[
u_4(y)=|1|(1.1547)=1.1547\ \mathrm{ppb}
\]

\[
u_4^2=\frac{2.0^2}{3}=1.3333\ \mathrm{ppb^2};\qquad
p_4=100\frac{1.3333}{3.0632}=43.53\%
\]

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §2.2.
:::

## Efecto de presión

El dato ya es un límite equivalente en ppb; se estandariza y se propaga:

\[
u(x_5)=\frac{0.36}{\sqrt3}=0.2078\ \mathrm{ppb}
\]

\[
u_5(y)=|1|(0.2078)=0.2078\ \mathrm{ppb}
\]

\[
u_5^2=\frac{0.36^2}{3}=0.0432\ \mathrm{ppb^2};\qquad
p_5=100\frac{0.0432}{3.0632}=1.41\%
\]

::: notes
La cifra se conserva para ejecutar el caso, pero requiere una fuente adicional. Fuente: [SOL_M4](global/SOL_M4.md), §2.2.
:::

## Resolución del indicador

Primera transformación: del incremento al semiancho de redondeo.

\[
\Delta=0.1\ \mathrm{ppb}
\to a_6=\frac{\Delta}{2}=\frac{0.1}{2}=0.05\ \mathrm{ppb}.
\]

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §2.2.
:::

## Incertidumbre de resolución

Segunda transformación: del semiancho a incertidumbre estándar.

\[
u(x_6)=\frac{0.05}{\sqrt3}=\frac{0.1}{2\sqrt3}
=0.0289\ \mathrm{ppb}
\]

\[
u_6(y)=|1|(0.0289)=0.0289\ \mathrm{ppb}
\]

\[
u_6^2=0.000833\ \mathrm{ppb^2};\qquad
p_6=100\frac{0.000833}{3.0632}=0.027\%
\]

::: notes
La resolución debe verificarse y no confundirse con ruido, sensibilidad mínima o límite de detección. Fuente: [SOL_M4](global/SOL_M4.md), §2.2.
:::

## Certificado de calibración

Se recupera la incertidumbre estándar con el factor declarado:

\[
U=1.8\ \mathrm{ppb},\ k=2
\to u(x_7)=\frac{U}{k}=\frac{1.8}{2}=0.9000\ \mathrm{ppb}
\]

\[
u_7(y)=|1|(0.9000)=0.9000\ \mathrm{ppb}
\]

\[
u_7^2=0.8100\ \mathrm{ppb^2};\qquad
p_7=100\frac{0.8100}{3.0632}=26.44\%
\]

::: notes
No se divide por dos por costumbre: se usa el factor de cobertura del certificado. La fuente real queda pendiente. Fuente: [SOL_M4](global/SOL_M4.md), §§1 y 2.2.
:::

## Varianzas de las siete entradas

\[
S_A=0.0625+0.3333+0.4800+1.3333\approx2.2092\ \mathrm{ppb^2}
\]

\[
S_B=0.0432+0.0008+0.8100\approx0.8540\ \mathrm{ppb^2}
\]

\[
\sum_i u_i^2=S_A+S_B=3.0632\ \mathrm{ppb^2}
\]

Se suman varianzas; la raíz se extrae una sola vez al calcular $u_c$.

::: notes
Los valores se calculan sin redondear en la hoja de cálculo. Fuente: [SOL_M4](global/SOL_M4.md), §2.3.
:::

## Ranking matemático del presupuesto

La contribución dominante es linealidad (43.5 %); siguen certificado (26.4 %) y deriva de span (15.7 %).

::: notes
El ranking ordena solamente las filas incluidas; no demuestra pertinencia ni calidad documental. Fuente: [SOL_M4](global/SOL_M4.md), §2.3.
:::

## Ranking completo · puestos 1–4

1. **Linealidad:** $u_i=1.1547\ \mathrm{ppb}$; 43.5 % de la varianza.
2. **Certificado:** $u_i=0.9000\ \mathrm{ppb}$; 26.4 %.
3. **Deriva de span:** $u_i=0.6928\ \mathrm{ppb}$; 15.7 %.
4. **Deriva de cero:** $u_i=0.5774\ \mathrm{ppb}$; 10.9 %.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §2.3.
:::

## Ranking completo · puestos 5–7

- **5. Ruido RMS:** $u_i=0.2500\ \mathrm{ppb}$; 2.0 % de la varianza.
- **6. Efecto de presión:** $u_i=0.2078\ \mathrm{ppb}$; 1.4 %.
- **7. Resolución:** $u_i=0.0289\ \mathrm{ppb}$; 0.03 %.

::: notes
El orden y los porcentajes se calculan con los valores sin redondear. Fuente: [SOL_M4](global/SOL_M4.md), §2.3.
:::

## Combinación en cuadratura

Bajo independencia, la incertidumbre estándar combinada es

\[
u_c(y)=\sqrt{\sum_i u_i^2(y)}=\sqrt{3.0632\ \mathrm{ppb^2}}=1.7502\ \mathrm{ppb}.
\]

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §2.4.
:::

## Incertidumbre expandida

Con grados de libertad infinitos y $k=2$,

\[
U=ku_c=2(1.7502)=3.5004\ \mathrm{ppb}\approx3.5\ \mathrm{ppb}.
\]

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §2.4.
:::

## Incertidumbre relativa

Respecto de la indicación de 120 ppb,

\[
W=100\frac{U}{y}=100\frac{3.5004}{120}=2.917\%\approx2.9\%.
\]

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §2.4.
:::

## La magnitud no valida la evidencia

Una fila puede dominar la varianza y seguir siendo un supuesto; primero se clasifica la participación matemática y después la calidad de la evidencia.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §§2.3 y 2.5.
:::

## Auditoría: deriva de span

La entrada usa 1 % de 120 ppb en 24 h, pero la especificación real indicada para el 49i es menor que 1 % por mes, incluidos los transductores.

::: notes
Decisión didáctica: conservar la fila para reproducir el caso y marcarla como supuesto mal periodizado. Acción: sustituirla por verificaciones de span o un modelo temporal respaldado. Fuente: [SOL_M4](global/SOL_M4.md), §2.5.
:::

## Auditoría: presión

El equivalente de 0.36 ppb no procede de la Table 1-1 citada; faltan el intervalo de presión, el coeficiente de influencia y las condiciones de conversión.

::: notes
Decisión didáctica: mantener el límite rectangular solo para ejecutar el caso. Acción: documentar manual, estudio o ensayo y revisar si el efecto ya está incluido en la calibración. Fuente: [SOL_M4](global/SOL_M4.md), §2.5.
:::

## Auditoría: resolución

La cifra de 0.1 ppb tampoco procede de la Table 1-1; debe confirmarse que sea el incremento digital antes de modelar el redondeo entre $-0.05$ y $+0.05\ \mathrm{ppb}$.

::: notes
Acción: verificar documentación y revisar solapamiento con repetibilidad y ruido. Fuente: [SOL_M4](global/SOL_M4.md), §2.5.
:::

## Auditoría: certificado

El par $U=1.8\ \mathrm{ppb}, k=2$ es supuesto; el certificado real debe declarar mensurando, nivel, vigencia, trazabilidad, cobertura y alcance.

::: notes
También hay que comprobar si ya incorpora repetibilidad, presión, temperatura u otros efectos para evitar doble conteo. Fuente: [SOL_M4](global/SOL_M4.md), §2.5.
:::

## Filas con correspondencia documental

Ruido RMS, deriva de cero y linealidad encuentran correspondencia en la Table 1-1 si se conservan sus condiciones: promedio de 60 s, 24 h y 1 % de escala completa, respectivamente.

::: notes
La correspondencia de una especificación no elimina la necesidad de verificar su pertinencia al mensurando. Fuente: [SOL_M4](global/SOL_M4.md), §2.5.
:::

## Diagrama causal mínimo

```text
Mensurando: O3 en aire seco dentro de la celda, promedio 60 s
├─ Respuesta instrumental: ruido, resolución, linealidad
├─ Estabilidad: deriva de cero, deriva de span
├─ Condiciones: presión
└─ Referencia/calibración: certificado
```

::: notes
Cada fila debe enlazarse con una rama; las ramas sin evidencia se marcan como vacíos. Línea externa y representatividad espacial/temporal quedan excluidas. Fuente: [SOL_M4](global/SOL_M4.md), §2.6.
:::

## Calidad y cobertura · evidencia verificada

- **Ruido RMS:** verificada; reemplazo por precisión intermedia bajo el promedio real.
- **Deriva de cero:** verificada; reemplazo por QC de ceros entre días o ciclos.
- **Linealidad:** verificada; reemplazo por verificación multipunto y residual.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §2.6.
:::

## Calidad y cobertura · evidencia por completar

- **Deriva de span:** supuesto o extrapolada; usar historia de verificaciones de span.
- **Presión:** faltante; calibrar el sensor y evaluar la diferencia sensor–celda.
- **Resolución:** faltante; documentar o ensayar y revisar contra repetibilidad.
- **Certificado:** faltante; usar el certificado real y declarar su cobertura.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §2.6.
:::

## Reemplazo de tres filas

Un plan defendible puede reemplazar deriva de span con verificaciones periódicas, linealidad con una verificación multipunto y presión con calibración del sensor y diferencia sensor–celda; cada reemplazo debe retirar la fila documental que cubría el mismo efecto.

::: notes
El objetivo es reemplazar evidencia, no sumar automáticamente una nueva fila. Fuente: [SOL_M4](global/SOL_M4.md), §2.6.
:::

## Presupuesto híbrido sin doble conteo

La estructura futura es

\[
u_c^2=u_{PI}^2+u_{patrón}^2+u_{\text{externas no cubiertas}}^2.
\]

No se vuelven a sumar ruido, deriva, operador o ambiente si ya están incluidos en $u_{PI}$.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §2.6.
:::

## Dependencia con el nivel

Un modelo cualitativo útil es

\[
u(c)=\sqrt{u_0^2+(u_r c)^2},
\]

donde $u_0$ agrupa términos absolutos y $u_r c$ términos proporcionales al nivel.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §2.7.
:::

## Nivel bajo: 10 nmol/mol

A 10 nmol/mol probablemente domina el término constante $u_0$, asociado con cero, ruido, resolución o residual.

::: notes
Sin valores de $u_0$ y $u_r$ no se afirma un cruce numérico. Fuente: [SOL_M4](global/SOL_M4.md), §2.7.
:::

## Nivel intermedio: 120 nmol/mol

A 120 nmol/mol ambos términos pueden ser relevantes; el predominio depende de los valores obtenidos en la evidencia real.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §2.7.
:::

## Nivel alto: 180 nmol/mol

A 180 nmol/mol el término proporcional $u_r c$ gana peso y puede dominar; cerca de cero no se debe usar la incertidumbre relativa como único resumen.

::: notes
También deben revisarse los límites físicos y la plausibilidad del intervalo simétrico. Fuente: [SOL_M4](global/SOL_M4.md), §2.7.
:::

## APOA-370: linealidad y reproducibilidad

A escala completa de 200 ppb, el 1 % FS del 49i y del APOA-370 equivale al mismo límite numérico de ±2 ppb; el APOA-370 además declara reproducibilidad de ±1 % FS.

::: notes
La coincidencia numérica no prueba equivalencia de condiciones ni independencia. Fuente: [SOL_M4](global/SOL_M4.md), §2.8.
:::

## APOA-370: deriva diaria

El APOA-370 declara ±1 % FS por día para cero y span, equivalente a ±2 ppb/día en una escala de 200 ppb.

::: notes
El 49i declara deriva de cero menor que 1 ppb en 24 h y deriva de span menor que 1 % por mes; los periodos no son homólogos. Fuente: [SOL_M4](global/SOL_M4.md), §2.8.
:::

## APOA-370: sensibilidad mínima

El APOA-370 declara 0.5 ppb como $2\sigma$, que bajo una interpretación normal equivale a $1\sigma=0.25\ \mathrm{ppb}$, numéricamente igual al ruido RMS del 49i.

::: notes
El 49i vincula su ruido a un promedio de 60 s; por tanto, la coincidencia no autoriza equivalencia metrológica. Fuente: [SOL_M4](global/SOL_M4.md), §2.8.
:::

## Comparar no significa sumar

No se calcula un total del APOA-370 porque su ficha no resuelve pertinencia, independencia, correlaciones ni solapamiento entre sensibilidad, ruido, reproducibilidad y deriva.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §2.8.
:::

## Resultado final del caso

\[
\boxed{u_c=1.75\ \mathrm{ppb},\qquad U(k=2)=3.5\ \mathrm{ppb},\qquad W=2.9\%}
\]

El ranking comienza con linealidad (43.5 %), certificado (26.4 %) y deriva de span (15.7 %), pero la deriva de span está mal periodizada y tres entradas requieren fuente adicional.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §3.
:::

## Criterio de una respuesta completa

Una respuesta completa muestra conversiones, unidades, combinación, ranking, auditoría de las cuatro filas supuesto, comparación prudente con APOA-370, diagrama causal, cobertura, tres reemplazos, presupuesto híbrido y dependencia cualitativa con el nivel.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §4.
:::

## Criterio de una respuesta parcial

La respuesta es parcial si combina correctamente pero omite sustituciones, unidades, ranking o auditoría; redondea de forma razonable sin justificar alguna PDF; o compara equipos sin conservar escala, periodo, condición o significado de $2\sigma$.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §4, respuesta parcial.
:::

## Criterio de una respuesta incorrecta

Es incorrecta si suma linealmente, usa 1 % de 120 ppb para la linealidad, cambia la deriva mensual a 24 h, atribuye supuestos a la Table 1-1, calcula un total del APOA-370 o confunde $u_c$ con $U$.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §4, respuesta incorrecta.
:::

## Notas para la evaluación

- Separar el cálculo reproducible de la auditoría documental.
- Exigir procedencia, periodo, escala, PDF y posible doble conteo por fila.
- No equiparar $2\sigma$, RMS, reproducibilidad, linealidad y detección.
- Aceptar redondeos si la suma de varianzas es cercana a $3.0632\ \mathrm{ppb^2}$.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §5, notas para el instructor.
:::

## Mensaje de cierre

El cálculo produce un número, pero la trazabilidad de cada entrada determina si ese número puede defenderse; la evidencia experimental debe reemplazar los supuestos antes de usar el presupuesto como resultado metrológico.

::: notes
Fuente: [SOL_M4](global/SOL_M4.md), §§2.5–2.8.
:::
