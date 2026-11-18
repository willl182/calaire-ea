---
title: "Thermo 49i-PS frente al Sabio 2030"
subtitle: "Comparación documental sencilla a 120 ppb"
lang: es-CO
slide-level: 2
aspectratio: 169
---

## Propósito de la comparación

Comparar el ejercicio Sabio 2030 con el Thermo Scientific 49i-PS usando una escala completa de 200 ppb, un punto de 120 ppb y reglas comunes de conversión a incertidumbre estándar.

::: notes
El resultado es un ejercicio documental exploratorio y no reemplaza el presupuesto de incertidumbre certificado del patrón.
:::

## El 49i-PS integra fotómetro y ozonizador

El 49i-PS es un estándar primario UV de doble celda con ozonizador interno, diseñado para calibrar analizadores de ozono y patrones de transferencia.

::: notes
Fuentes: [página oficial del 49i-PS](https://www.thermofisher.com/order/catalog/product/49IPS) y [manual oficial](https://assets.thermofisher.com/TFS-Assets/LSG/manuals/EPM-manual-Model%2049ips.pdf), capítulo 1.
:::

## Condiciones comunes del ejercicio

\[
FS=200\ \mathrm{ppb},\qquad
C_{\mathrm{set}}=120\ \mathrm{ppb},\qquad
c_i=1.
\]

Los límites se tratan como rectangulares y las filas como independientes únicamente con propósito didáctico.

::: notes
La pertinencia, correlación y cobertura deben comprobarse antes de usar el resultado metrológicamente.
:::

## Datos documentales del 49i-PS

- Ruido: 0.25 ppb RMS, promedio de 60 s.
- Deriva de cero: menor que 1.0 ppb en 24 h.
- Linealidad: ±1 % de escala completa.
- Ozonizador: estabilidad de ±4 ppb o ±1 % de la lectura, la mayor.

::: notes
Fuentes: [ficha técnica oficial](https://documents.thermofisher.com/TFS-Assets/LSG/Specification-Sheets/EPM-49iPS-Datasheet.pdf) y [manual oficial](https://assets.thermofisher.com/TFS-Assets/LSG/manuals/EPM-manual-Model%2049ips.pdf), Table 1-1.
:::

## 49i-PS · ruido de cero

El valor RMS se conserva como incertidumbre estándar:

\[
u_{\mathrm{ruido}}=0.250\ \mathrm{ppb}.
\]

::: notes
No se divide por raíz de tres ni se suma además el límite detectable de 0.5 ppb.
:::

## 49i-PS · deriva de cero

El límite de 1.0 ppb en 24 h se representa mediante una PDF rectangular:

\[
u_{\mathrm{cero}}=\frac{1.0}{\sqrt3}=0.577\ \mathrm{ppb}.
\]

::: notes
El periodo de 24 h forma parte de la condición de esta fila.
:::

## 49i-PS · linealidad

El 1 % de la escala completa de 200 ppb define un semiancho de 2.0 ppb:

\[
u_{\mathrm{linealidad}}
=\frac{0.01(200)}{\sqrt3}
=1.155\ \mathrm{ppb}.
\]

::: notes
La especificación se aplica a FS y no al punto de 120 ppb.
:::

## 49i-PS · estabilidad del ozonizador

A 120 ppb, el límite mínimo de 4 ppb supera al 1 % de la lectura:

\[
a_{\mathrm{estabilidad}}=\max(4,1.2)=4\ \mathrm{ppb}.
\]

::: notes
Fuente: [manual oficial del 49i-PS](https://assets.thermofisher.com/TFS-Assets/LSG/manuals/EPM-manual-Model%2049ips.pdf), especificaciones del ozonizador.
:::

## Conversión de la estabilidad

Si la estabilidad se usa provisionalmente como límite rectangular:

\[
u_{\mathrm{estabilidad}}
=\frac{4}{\sqrt3}
=2.309\ \mathrm{ppb}.
\]

::: notes
Estabilidad del ozonizador y exactitud de la concentración asignada no son magnitudes idénticas.
:::

## Subtotal exploratorio del 49i-PS

\[
u_c=\sqrt{0.250^2+0.577^2+1.155^2+2.309^2}
=2.658\ \mathrm{ppb}.
\]

Con $k=2$, $U=5.315\ \mathrm{ppb}$ y $U/120=4.43\ \%$.

::: notes
La estabilidad aporta aproximadamente 75.5 % de la varianza de este escenario.
:::

## Caso base del Sabio 2030

\[
u_c=\sqrt{0.600^2+0.577^2+1.155^2+0.693^2}
=1.583\ \mathrm{ppb}.
\]

Con $k=2$, $U=3.166\ \mathrm{ppb}$ y $U/120=2.64\ \%$.

::: notes
Fuente: [SOL_M3](global/SOL_M3.md). La cuarta fila es la exactitud del generador: ±1 % del setpoint de 120 ppb.
:::

## Comparación de las cuatro filas

| Componente | Sabio 2030 | Thermo 49i-PS |
|---|---:|---:|
| Ruido RMS | 0.600 | 0.250 |
| Deriva de cero, 24 h | 0.577 | 0.577 |
| Linealidad, 1 % FS | 1.155 | 1.155 |
| Generador o estabilidad | 0.693 | 2.309 |
| **Subtotal, ppb** | **1.583** | **2.658** |

::: notes
La última fila es una aproximación comparativa: exactitud del generador en Sabio frente a estabilidad del ozonizador en el 49i-PS.
:::

## La cuarta fila no es homóloga

El Sabio declara exactitud del generador respecto del setpoint; el 49i-PS declara estabilidad del ozonizador. La coincidencia de posición en la tabla no significa que ambas cifras describan el mismo efecto.

::: notes
La tabla sirve para practicar conversiones, no para concluir cuál equipo es superior.
:::

## Alternativa basada en la lectura fotométrica

Si la calibración usa la lectura simultánea del fotómetro y no el setpoint nominal, la estabilidad del ozonizador no se agrega automáticamente como error independiente:

\[
u_{c,\mathrm{fotómetro}}
=\sqrt{0.250^2+0.577^2+1.155^2}
=1.315\ \mathrm{ppb}.
\]

::: notes
Con $k=2$, este subtotal produce $U=2.630\ \mathrm{ppb}$, equivalente a 2.19 % de 120 ppb.
:::

## Tres resultados para interpretar

| Escenario | uc (ppb) | U, k=2 (ppb) | U/120 |
|---|---:|---:|---:|
| Sabio 2030 | 1.583 | 3.166 | 2.64 % |
| 49i-PS, fotómetro | 1.315 | 2.630 | 2.19 % |
| 49i-PS, con estabilidad | 2.658 | 5.315 | 4.43 % |

::: notes
Los dos resultados del 49i-PS responden a definiciones de uso diferentes; no son alternativas para escoger por conveniencia.
:::

## Datos que no se suman automáticamente

El límite detectable de 0.5 ppb y la precisión declarada de 1.0 ppb no se añaden: el primero puede solaparse con el RMS y la segunda carece en la ficha de definición estadística, promedio y cobertura suficientes.

::: notes
La deriva de span menor que 1 % por mes también requiere aclarar la base porcentual y la cobertura antes de combinarla con la estabilidad.
:::

## Alcance del resultado

La ficha permite un cálculo exploratorio, pero el presupuesto defendible del estándar primario requiere certificado y contribuciones fotométricas como absorción, longitud óptica, temperatura, presión, señal y calidad del aire cero.

::: notes
No usar estos subtotales como incertidumbre certificada del 49i-PS.
:::

## Conclusión

El 49i-PS presenta menor subtotal fotométrico que el Sabio, pero el escenario que incorpora la estabilidad mínima de ±4 ppb produce un total mayor. La interpretación depende de si se usa la lectura medida o solo el setpoint generado.

::: notes
Mensaje central: documentar el mensurando y la forma de uso antes de decidir qué filas pertenecen al presupuesto.
:::
