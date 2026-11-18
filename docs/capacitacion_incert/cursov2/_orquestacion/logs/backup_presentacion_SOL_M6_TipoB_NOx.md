---
title: "Solución M6-TipoB — Presupuesto del analizador NOx"
subtitle: "Caso a 100 nmol/mol: cálculo, auditoría documental y comparación"
lang: es-CO
slide-level: 2
aspectratio: 169
---

## Propósito del solucionario

Este solucionario convierte siete entradas del analizador NOx en incertidumbres estándar, las combina bajo independencia y separa el ranking matemático de la calidad de la evidencia.

::: notes
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §§1–3.
:::

## Caso de estudio

La indicación es 100 nmol/mol (100 ppb), la escala completa es 200 ppb, los coeficientes de sensibilidad son $c_i=1$ y se supone independencia con $gl=\infty$.

::: notes
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §1.
:::

## Delimitación documental

El APOA-370 es un analizador de O₃ por absorción UV, no una fuente instrumental NOx. Debe verificarse si el manual APNA-370 disponible corresponde al equipo instalado.

::: notes
Los valores de H₂O y convertidor del Anexo F de EN 14211 son ejemplos informativos, no especificaciones locales. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §1.
:::

## Modelo de propagación

Para cada entrada expresada en ppb equivalentes,

\[
u_i(y)=|c_i|u(x_i),\qquad c_i=1.
\]

::: notes
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.1.
:::

## Cadena de cálculo de cada fila

\[
\boxed{\text{dato}\to a_i\to u(x_i)\to u_i(y)\to u_i^2\to p_i}
\]

- RMS: divisor 1; límite rectangular: $\sqrt3$.
- Certificado expandido: divisor $k$.
- $p_i=100u_i^2/u_c^2$.

::: notes
Todas las entradas están en ppb equivalentes y $c_i=1$; se conserva cada paso aunque $u_i(y)=u(x_i)$ numéricamente. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.1.
:::

## Ruido RMS

Para 0.30 ppb RMS, normal y divisor 1:

\[
u(x_1)=0.30/1=0.3000\ \mathrm{ppb},\quad u_1(y)=0.3000\ \mathrm{ppb}
\]

\[
u_1^2=0.0900\ \mathrm{ppb^2};\qquad p_1=2.30\%
\]

::: notes
Se conserva la condición de ruido RMS a 60 s. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 1.
:::

## Deriva de cero en 24 horas

El límite bilateral ±1.0 ppb se modela rectangular:

\[
u(x_2)=\frac{1.0}{\sqrt3}=0.5774\ \mathrm{ppb}
\]

\[
u_2^2=0.3333\ \mathrm{ppb^2};\qquad p_2=8.51\%
\]

::: notes
La correspondencia documental genérica conserva el periodo de 24 h. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 2, y §3.
:::

## Deriva de span: entrada del ejercicio

Se usa 1.5 % de la lectura de 100 ppb, límite rectangular:

\[
a_3=0.015(100)=1.5\ \mathrm{ppb}
\]

::: notes
Es una entrada SUPUESTO del ejercicio; se conserva sin corregir para reproducir el caso. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 3.
:::

## Deriva de span: estandarización

\[
u(x_3)=\frac{1.5}{\sqrt3}=0.8660\ \mathrm{ppb}
\]

\[
u_3^2=0.7500\ \mathrm{ppb^2};\qquad p_3=19.15\%
\]

::: notes
El valor es cálculo didáctico, no deriva verificada del equipo. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 3.
:::

## Linealidad sobre escala completa

La base es FS = 200 ppb:

\[
1\%\ \mathrm{FS}\to a_4=0.01(200)=2.0\ \mathrm{ppb}
\]

::: notes
No se aplica el porcentaje a la indicación de 100 ppb. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 4.
:::

## Incertidumbre de linealidad

\[
u(x_4)=\frac{2.0}{\sqrt3}=1.1547\ \mathrm{ppb}
\]

\[
u_4^2=1.3333\ \mathrm{ppb^2};\qquad p_4=34.04\%
\]

::: notes
La linealidad aporta la mayor fracción de varianza del presupuesto calculado. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 4.
:::

## Interferencia de H₂O

El límite ±0.60 ppb se conserva como rectangular:

\[
u(x_5)=\frac{0.60}{\sqrt3}=0.3464\ \mathrm{ppb}
\]

\[
u_5^2=0.1200\ \mathrm{ppb^2};\qquad p_5=3.06\%
\]

::: notes
La entrada procede del Anexo F informativo de EN 14211 y no tiene validación local; se marca SUPUESTO. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 5, y §5.
:::

## Eficiencia del convertidor

El efecto equivalente ±1.20 ppb se modela rectangular:

\[
u(x_6)=\frac{1.20}{\sqrt3}=0.6928\ \mathrm{ppb}
\]

\[
u_6^2=0.4800\ \mathrm{ppb^2};\qquad p_6=12.26\%
\]

::: notes
La cifra es SUPUESTO y no procede del manual del equipo instalado. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 6, y §5.
:::

## Certificado del gas de calibración

Para el supuesto $U=1.8$ ppb y $k=2$:

\[
u(x_7)=U/k=1.8/2=0.9000\ \mathrm{ppb}
\]

\[
u_7^2=0.8100\ \mathrm{ppb^2};\qquad p_7=20.68\%
\]

::: notes
La conversión es correcta, pero el certificado real debe reemplazar el valor supuesto. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 7, y §5.
:::

## Presupuesto en orden de contribución

| Puesto | Componente | $u_i(y)$ (ppb) | Varianza % |
|---:|---|---:|---:|
| 1 | Linealidad | 1.1547 | 34.0 |
| 2 | Certificado gas | 0.9000 | 20.7 |
| 3 | Deriva span SUPUESTO | 0.8660 | 19.1 |
| 4 | Convertidor SUPUESTO | 0.6928 | 12.3 |
| 5 | Deriva de cero | 0.5774 | 8.5 |

::: notes
Porcentajes mostrados según la tabla de ranking del SOL. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §3.
:::

## Presupuesto: puestos 6–7

- **6. H₂O SUPUESTO:** $u_i=0.3464$ ppb; 3.1 %.
- **7. Ruido RMS:** $u_i=0.3000$ ppb; 2.3 %.
- Suma de varianzas: **3.9167 ppb²**.

::: notes
El ranking es matemático; no demuestra validez, pertinencia ni independencia de las entradas. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §3.
:::

## Combinación de varianzas

\[
\sum_i u_i^2=0.0900+0.3333+0.7500+1.3333+0.1200+0.4800+0.8100
=3.9167\ \mathrm{ppb^2}
\]

Se suman varianzas y se extrae la raíz una sola vez.

::: notes
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §4.
:::

## Incertidumbre estándar combinada

\[
u_c=\sqrt{3.9167}=1.979\ \mathrm{ppb}\approx1.98\ \mathrm{ppb}
\]

::: notes
El desarrollo usa las siete contribuciones sin redondear prematuramente. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §4.
:::

## Incertidumbre expandida

Con $gl=\infty$ y $k=2$:

\[
U=2u_c=3.958\ \mathrm{ppb}\approx4.0\ \mathrm{ppb}
\]

::: notes
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §4.
:::

## Incertidumbre relativa

Respecto de la indicación de 100 nmol/mol:

\[
W=100\frac{U}{y}=100\frac{3.958}{100}=3.96\%\approx4.0\%
\]

::: notes
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §4.
:::

## El ranking no valida la evidencia

Linealidad domina la varianza, pero el certificado y la deriva de span también pesan. La magnitud de una contribución no demuestra que su valor esté sustentado.

::: notes
La deriva de span es el supuesto documental más evidente pese a ocupar el tercer puesto. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §§3 y 5.
:::

## Auditoría: deriva de span

El caso usa 1.5 % de lectura en 24 h; la referencia indicada expresa deriva como porcentaje de FS en un periodo más largo. Lectura y FS, así como 24 h y semana/mes, no son intercambiables.

::: notes
Se conserva el dato para reproducir el ejercicio. Reemplazo: historial de verificaciones de span o modelo temporal justificado; no renombrar “por semana” como “por 24 h”. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Auditoría: H₂O

El límite de 0.60 ppb parafrasea el Anexo F informativo de EN 14211; no está caracterizada la matriz local ni la humedad real.

::: notes
Mantenerlo solo como supuesto rectangular. Acción: ensayo de interferencia H₂O en matriz real y revisión de solapamiento con reproducibilidad. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Auditoría: convertidor

El efecto de 1.20 ppb no procede del manual local; el convertidor real requiere evaluación de eficiencia y selectividad.

::: notes
Medir eficiencia $\eta_c$ por GPT y su incertidumbre por regresión; verificar si el firmware ya corrige el efecto. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Auditoría: certificado de gas

El par $U=1.8$ ppb, $k=2$ es un supuesto, no un dato de tabla del equipo.

::: notes
Solicitar certificado vigente con mensurando, nivel, trazabilidad, vigencia, factor de cobertura y alcance; comprobar si incluye repetibilidad o presión. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Filas con correspondencia documental

Ruido RMS, deriva de cero y linealidad tienen correspondencia genérica si se conservan sus condiciones: RMS a 60 s, deriva a 24 h y linealidad de ±1 % FS.

::: notes
La correspondencia documental no sustituye la comprobación de pertinencia al mensurando. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Diagrama causal del mensurando

```text
NOx a la entrada del analizador; 60 s; 100 nmol/mol; escala 200
├─ Respuesta instrumental: ruido, linealidad
├─ Estabilidad: deriva de cero, deriva de span
├─ Matriz/interferencias: H₂O
├─ Conversión química: eficiencia del convertidor
└─ Referencia: certificado del gas
```

::: notes
El mensurando del ejemplo no incluye corrección externa del convertidor. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §6.
:::

## Cobertura y reemplazos: filas verificadas

- **Ruido RMS:** verificado a 60 s; reemplazar con precisión intermedia QC o covarianza medida E03.
- **Deriva de cero:** verificada a 24 h; reemplazar con QC de ceros E08 (≥7 d).
- **Linealidad:** verificada en FS; GPT multipunto E04 y residual.

::: notes
Los reemplazos deben cubrir el mismo efecto que la fila retirada. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §6.
:::

## Cobertura y reemplazos: evidencia pendiente

- **Deriva span:** supuesto/extrapolada; usar historial del sistema real.
- **H₂O:** faltante; ensayo en matriz real.
- **Convertidor:** faltante; GPT de eficiencia y selectividad E04/E05.
- **Certificado:** faltante; certificado real E14.

::: notes
Un plan válido elige tres reemplazos y evita duplicar componentes incluidos en $u_{PI}$. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §6.
:::

## Presupuesto híbrido sin doble conteo

\[
u_c^2=u_{PI}^2+u_{patron}^2+u_{\text{externas no cubiertas}}^2
\]

No se vuelven a sumar ruido, deriva, operador o ambiente si ya están incluidos en $u_{PI}$.

::: notes
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §6.
:::

## Dependencia con el nivel

Un modelo cualitativo es

\[
u(c)=\sqrt{u_0^2+(u_r c)^2}.
\]

El componente constante y el proporcional cambian de peso con la concentración.

::: notes
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §7.
:::

## Nivel bajo: 10 nmol/mol

A 10 nmol/mol domina cualitativamente $u_0$, asociado con cero, ruido y resolución.

::: notes
Cerca de cero no conviene usar $W$ como único resumen; un intervalo simétrico puede incluir valores no físicos. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §7.
:::

## Nivel intermedio: 100 nmol/mol

A 100 nmol/mol pueden ser relevantes tanto los términos absolutos como los proporcionales al nivel.

::: notes
La distribución efectiva depende de las entradas y de su evidencia; no se infiere aquí un cruce numérico. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §7.
:::

## Nivel alto: 180 nmol/mol

A 180 nmol/mol domina cualitativamente $u_r c$, asociado con span, pendiente y patrón relativo.

::: notes
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §7.
:::

## Comparación prudente con O₃ M4

Ambos casos usan 1 % FS: límite 2.0 ppb y $u=1.15$ ppb. Ruido: O₃ 0.25 frente a NOx 0.30 ppb RMS; no son equivalentes sin revisar promedio y matriz.

::: notes
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §8.
:::

## Comparación: deriva y límites

La deriva de cero O₃ (<1 ppb/24 h) y NOx (1 ppb/24 h) solo es comparable conservando el periodo. La deriva de span de ambos ejemplos está supuesta, no debe equipararse a especificación real.

::: notes
No formar total cruzado O₃+NOx ni usar APOA-370 como fuente NOx. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §8.
:::

## Limitaciones documentales del caso

- Deriva de span: lectura en 24 h frente a FS por periodo largo.
- H₂O y convertidor: valores del Anexo F sin validación local.
- Certificado: entrada supuesta.

::: notes
El equipo instalado debe confirmarse; el APOA-370 no sustenta el canal NOx. No se corrigen las entradas del ejercicio: se identifican para sustituirlas con evidencia. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §§1 y 5.
:::

## Comparativa de fichas: alcance

La comparación considera APNA-370, Thermo 42i y Teledyne T200 a FS 200 ppb y $y=100$ ppb. El certificado $U=1.8$, $k=2$ se conserva como supuesto común.

::: notes
No es un total del caso sintético ni una atribución del certificado a una tabla del equipo. Sensibilidad mínima/LDL no se usa como $u$ directa. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Comparativa: ruido y cero

| Fila | APNA-370 | Thermo 42i | Teledyne T200 |
|---|---:|---:|---:|
| Reproducibilidad/ruido | 2.0 → 1.155 | 0.20 → 0.200 | <0.1 → 0.100 |
| Deriva de cero | 2.0 → 1.155 | <0.40 → 0.231 | <0.5 → 0.289 |

::: notes
Cada par muestra límite → $u_i$ en ppb, con las conversiones de la tabla original. APNA declara reproducibilidad, no ruido RMS. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Comparativa: span y linealidad

| Fila | APNA-370 | Thermo 42i | Teledyne T200 |
|---|---:|---:|---:|
| Deriva de span | 2.0 → 1.155 | 2.0 → 1.155 | 1.0 → 0.577 |
| Linealidad | 2.0 → 1.155 | 2.0 → 1.155 | 2.0 → 1.155 |

::: notes
Cada par muestra límite → $u_i$ en ppb. T200 declara span <0.5 % FS, la mitad del 1 % FS de APNA y Thermo. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Comparativa: totales separados

\[
u_{c,APNA}=2.479\ \mathrm{ppb};\qquad
u_{c,42i}=1.890\ \mathrm{ppb};\qquad
u_{c,T200}=1.603\ \mathrm{ppb}.
\]

Son presupuestos separados: cuatro filas de analizador más el certificado común supuesto (cinco filas en total).

::: notes
$U$ respectivos: 4.957, 3.78 y 3.21 ppb; $W$: 4.96 %, 3.78 % y 3.21 %. T200 resulta menor por span <0.5 % FS frente a 1 % FS de los otros. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Precauciones de la comparativa

APNA y 42i comparten span 1 % FS/día; T200 declara 0.5 % FS/día. LDL es informativo, no una incertidumbre estándar directa; reproducibilidad APNA no equivale a ruido RMS.

::: notes
No sumar fichas entre sí ni sumar O₃ y NOx. El manual APNA especifica ±2.0 % FS/semana con cambio de temperatura ambiente dentro de 5 °C. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Resultado final del caso

\[
\boxed{u_c=1.98\ \mathrm{ppb},\qquad U(k=2)=4.0\ \mathrm{ppb},\qquad W=4.0\%}
\]

Ranking: linealidad 34.0 %, certificado 20.7 % y deriva span SUPUESTO 19.1 %.

::: notes
Tres filas requieren fuente adicional; deriva span es el supuesto documental más evidente, aunque sea la tercera contribución. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §3.
:::

## Criterio de una respuesta completa

Debe presentar conversiones y siete filas con PDF, divisor, $u_i$, $u_i^2$ y $p_i$; obtener $u_c\approx1.98$, $U\approx4.0$ y $W\approx4.0\%$; además, auditar supuestos, cobertura, reemplazos y dependencia con el nivel.

::: notes
La auditoría de deriva span debe distinguir lectura de FS y 24 h del periodo de referencia. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §4.
:::

## Criterio de una respuesta parcial

Es parcial si la combinación es correcta, pero omite participaciones, la auditoría de H₂O/convertidor o confunde FS con lectura.

::: notes
También se valora el diagrama causal, los reemplazos concretos y la prevención del doble conteo. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §4.
:::

## Criterio de una respuesta incorrecta

Es incorrecta si suma linealmente, omite $\sqrt3$ en límites, cambia lectura por FS sin justificar, presenta la deriva como verificada, suma equipos o atribuye H₂O/convertidor al manual local.

::: notes
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §4.
:::

## Notas para la evaluación

- Exigir que cada porcentaje declare base y periodo.
- La contribución mayor no es necesariamente la mejor sustentada.
- Aceptar redondeos si $\sum u_i^2\approx3.92$ y los resultados coinciden.
- No tratar LDL como $u$ directa.

::: notes
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §6, notas para instructor.
:::

## Mensaje de cierre

El presupuesto reproducible entrega un número; solo la trazabilidad, las condiciones y la cobertura de cada entrada permiten defenderlo como incertidumbre del sistema NOx real.

::: notes
Resolver primero el caso sin corregir entradas y después sustituir supuestos con evidencia del equipo instalado. Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §§5–6.
:::
