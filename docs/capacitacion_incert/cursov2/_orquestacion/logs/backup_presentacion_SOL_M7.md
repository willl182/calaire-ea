---
title: "Solución M7 — Taller integrador: presupuesto y reporte de incertidumbre"
subtitle: "Comparación de SRP a 100 nmol/mol: propagación, validación y reporte"
lang: es-CO
slide-level: 2
aspectratio: 169
---

## Propósito del solucionario

El taller integra definición del mensurando, modelo de medición, presupuesto fotométrico, propagación con covarianza, reporte GUM y seguimiento de la validez de resultados.

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §§1–8.
:::

## Caso de estudio

Se atribuye un valor a KRISS-SRP5 mediante comparación previa al transporte con BIPM-SRP27, para un valor asignado de $100\ \mathrm{nmol\ mol^{-1}}$.

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §1.
:::

## Mensurando delimitado

El mensurando es la fracción de cantidad de ozono en aire seco atribuida a KRISS-SRP5 en esa comparación, expresada en nmol mol⁻¹; no es una medición de estación ni posterior al transporte.

::: notes
La delimitación forma parte de la definición, no es solo una etiqueta del resultado. Fuente: [SOL_M7](global/SOL_M7.md), §1.
:::

## Modelo publicado

\[
y=a_0+a_1x.
\]

La recta transforma el valor asignado $x$ mediante intercepto $a_0$ y pendiente $a_1$.

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §1.
:::

## Parámetros y sensibilidades

Para $x=100\ \mathrm{nmol\ mol^{-1}}$: $a_0=0.41$, $u(a_0)=0.28$, $a_1=0.9971$ y $u(a_1)=0.0046$. Los coeficientes son $c_x=a_1$, $c_{a_0}=1$ y $c_{a_1}=x$.

::: notes
Todas las magnitudes de concentración se expresan en nmol mol⁻¹. Fuente: [SOL_M7](global/SOL_M7.md), §1.
:::

## La covarianza tiene signo

\[
\operatorname{cov}(a_0,a_1)=-3.47\times10^{-4}\ \mathrm{nmol\ mol^{-1}}.
\]

Intercepto y pendiente proceden de la misma regresión; su dependencia entra como término cruzado.

::: notes
Fuentes: KRISS report, §14.1, ecuaciones 9–10, p. 9. Fuente: [SOL_M7](global/SOL_M7.md), §1.
:::

## Incertidumbre fotométrica de $x$

El presupuesto publicado de BIPM-SRP27 se resume en

\[
u(x)=\sqrt{0.28^2+(2.92\times10^{-3}x)^2}\ \mathrm{nmol\ mol^{-1}}.
\]

::: notes
La expresión resumida ya reúne las contribuciones fotométricas indicadas. Fuente: [SOL_M7](global/SOL_M7.md), §2.
:::

## Evaluación a 100 nmol/mol

\[
\begin{aligned}
u(x)&=\sqrt{0.28^2+(0.00292\times100)^2}\\
&=\sqrt{0.078400+0.085264}\\
&=0.404554\ \mathrm{nmol\ mol^{-1}}.
\end{aligned}
\]

::: notes
Fuente: BIPM.QM-K1 protocol v2.1, App. 1, ecuación 14, p. 23. Fuente: [SOL_M7](global/SOL_M7.md), §2.
:::

## Componentes del presupuesto fotométrico

El término constante procede principalmente del cociente de intensidades $D$; los términos relativos de longitud óptica, presión y temperatura crecen con $x$.

::: notes
No se vuelven a sumar por separado $L_{opt}$, $P$, $T$ y $D$ al usar la expresión combinada. Fuente: [SOL_M7](global/SOL_M7.md), §2.
:::

## Sección eficaz común

Para esta comparación entre fotómetros que usan el mismo valor convencional, la incertidumbre de la sección eficaz común se fija en cero; eso no significa que sea cero en todo presupuesto fotométrico.

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §2.
:::

## Estimación de la recta

\[
y=0.41+0.9971(100)=100.120\ \mathrm{nmol\ mol^{-1}}.
\]

Es la estimación intermedia antes del redondeo exigido para el reporte.

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Propagación completa

\[
u_c^2(y)=a_1^2u^2(x)+u^2(a_0)+x^2u^2(a_1)+2x\operatorname{cov}(a_0,a_1).
\]

La incertidumbre de $x$, ambos parámetros y su covarianza participan en el resultado.

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Término de $x$

\[
(a_1u(x))^2=(0.9971)^2(0.404554)^2=0.162716.
\]

El coeficiente de sensibilidad de $x$ es la pendiente $a_1$.

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Término del intercepto

\[
(c_{a_0}u(a_0))^2=(1\times0.28)^2=0.078400.
\]

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Término de la pendiente

\[
(c_{a_1}u(a_1))^2=(100\times0.0046)^2=0.211600.
\]

Es la mayor contribución positiva a la varianza combinada.

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Término cruzado de covarianza

\[
2x\operatorname{cov}(a_0,a_1)=2(100)(-3.47\times10^{-4})=-0.069400.
\]

La covarianza negativa reduce la varianza; no es una incertidumbre independiente.

::: notes
Conservar el signo publicado es indispensable. Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Suma de términos

\[
0.162716+0.078400+0.211600-0.069400
=0.383316\ (\mathrm{nmol\ mol^{-1}})^2.
\]

No se redondean las contribuciones antes de completar la combinación.

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Incertidumbre estándar combinada

\[
u_c(y)=\sqrt{0.383316}=0.619125\ \mathrm{nmol\ mol^{-1}}.
\]

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Incertidumbre expandida

Para el ejercicio obligatorio se adopta explícitamente $k=2$:

\[
U=ku_c(y)=2(0.619125)=1.23825\ \mathrm{nmol\ mol^{-1}}.
\]

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §4.
:::

## Interpretación de $k=2$

Se usa como aproximación convencional a una cobertura de aproximadamente 95 %. No es un factor publicado por KRISS o BIPM: faltan grados de libertad documentados para todas las entradas.

::: notes
No se debe atribuir $k=2$ a Welch–Satterthwaite sin grados efectivos sustentados. Fuente: [SOL_M7](global/SOL_M7.md), §§4–5.
:::

## Redondeo para el reporte

$y=100.12$ nmol/mol y $U\approx1.24$ nmol/mol son cifras intermedias. Se redondea $U$ a dos cifras significativas y la estimación a la misma posición decimal.

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §4.
:::

## Resultado reportado

\[
\boxed{y=(100.1\pm1.2)\ \mathrm{nmol/mol}}
\]

con $u_c=0.619\ \mathrm{nmol/mol}$, $k=2$, $U=1.2\ \mathrm{nmol/mol}$ y cobertura aproximada de 95 % bajo la convención declarada.

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §4.
:::

## Declaración conforme a GUM §7

Fracción de ozono en aire seco de KRISS-SRP5 frente a BIPM-SRP27, antes del transporte y a $100\ \mathrm{nmol/mol}$: $y=100.1\ \mathrm{nmol/mol}$, $u_c=0.619\ \mathrm{nmol/mol}$ y $U=1.2\ \mathrm{nmol/mol}$ ($k=2$; cobertura aproximada de 95 %).

::: notes
La declaración completa identifica modelo, fuentes y covarianza; el intervalo después de ± es incertidumbre expandida. Fuente: [SOL_M7](global/SOL_M7.md), §4.
:::

## Alcance del resultado

Aplica a la comparación previa al transporte entre KRISS-SRP5 y BIPM-SRP27, a $100\ \mathrm{nmol\ mol^{-1}}$, bajo el modelo y condiciones documentados; no representa por sí solo incertidumbre de estación, línea de muestreo ni otros niveles.

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §6, Alcance.
:::

## Welch–Satterthwaite: material opcional

El método no forma parte del ejercicio obligatorio. Solo procede cuando existan grados de libertad sustentados para las contribuciones relevantes; no se inventan para justificar un factor de cobertura.

::: notes
Si se requiere cobertura más rigurosa, documentar información estadística, calcular $\nu_{eff}$ y usar el cuantil correspondiente. Fuente: [SOL_M7](global/SOL_M7.md), §5.
:::

## Validación externa pertinente

Puede repetirse la comparación después del transporte, usar una serie QC histórica representativa, comparar con otra SRP o patrón independiente, o evaluar un segundo nivel.

::: notes
El dato debe ser independiente de las entradas ya usadas y cubrir condiciones pertinentes. Concordancia apoya el orden de magnitud, pero no prueba por sí sola el presupuesto completo. Fuente: [SOL_M7](global/SOL_M7.md), §6.
:::

## Transferencia a NOx

El mensurando puede ser $c_{NO_2}=(c_{NO_x}-c_{NO})/\eta_c$. Los canales comparten calibración y pueden estar correlacionados; una validación externa podría usar GPT independiente o método selectivo.

::: notes
Reconocer covarianza, incertidumbre de eficiencia y posible doble corrección si el software ya aplica $\eta_c$. Fuente: [SOL_M7](global/SOL_M7.md), §6, Transferencia a NOx.
:::

## Tarjeta O₃/NOx: alcance

La tarjeta EPA propone controles para O₃, NO₂/NOx/NO y eficiencia de conversión. Se resuelve una fila por equipo y se contrastan las tres; los fallos son supuestos didácticos, no mediciones.

::: notes
Fuente verificada en SOL: USEPA, Appendix D Air Quality Handbook, revisión 1, marzo de 2017, plantillas Ozone y NO₂/NOx/NO. Fuente: [SOL_M7](global/SOL_M7.md), §6.
:::

## QC de ozono

Cada 14 días: diferencia menor que 7.1 % o 1.5 ppb, lo que resulte mayor. Ante falla, distinguir analizador y sistema de comprobación, corregir la causa y demostrar restablecimiento.

::: notes
Solicitar error, nivel, trazabilidad del patrón, cero/span, alarmas y mantenimiento. Criterio según la plantilla de SOL. Fuente: [SOL_M7](global/SOL_M7.md), §6, tarjeta O₃/NOx.
:::

## QC de NO₂/NOx/NO

Cada 14 días: diferencia menor que 15.1 % o 1.5 ppb, lo que resulte mayor. Si se omite el control, documentar la no conformidad y evaluar los datos asociados; la omisión no prueba por sí sola falla instrumental.

::: notes
Revisar vencimiento–$t_2$ y ampliar hacia $t_0$ si hay indicios previos. Fuente: [SOL_M7](global/SOL_M7.md), §6, tarjeta O₃/NOx.
:::

## Eficiencia de NO₂

La plantilla indica control durante multipunto, span y auditoría, y cada 14 días. Cita $>96\%$; la banda recomendada es 96–104.1 %. Superar 104.1 % exige investigar, no atribuir automáticamente deterioro al convertidor.

::: notes
Solicitar datos originales, estabilidad del ensayo, caudales y respuesta NO/NOx. Fuente: [SOL_M7](global/SOL_M7.md), §6, tarjeta O₃/NOx.
:::

## Investigar no es invalidar automáticamente

$t_0$ es el último control satisfactorio pertinente, $t_1$ el hallazgo y $t_2$ el restablecimiento. La ventana investigada no equivale a una ventana universal de invalidación: conservar o rechazar requiere evidencia y decisión documentadas.

::: notes
La guía plantea invalidar datos afectados salvo justificación convincente; una omisión requerida puede justificarlo. No redondear ni truncar para forzar aceptación. Fuente: [SOL_M7](global/SOL_M7.md), §6, tarjeta O₃/NOx.
:::

## Limitaciones de los criterios de QC

Las remisiones al CFR corresponden a la guía estadounidense de 2017; no verifican vigencia actual ni crean obligación local. Las frecuencias y el tratamiento real dependen del procedimiento aplicable; ningún límite de QC equivale a $u_c$ o $U$.

::: notes
Los indicadores agregados de precisión/sesgo no son criterios de aceptación de un QC individual. Fuente: [SOL_M7](global/SOL_M7.md), §6, tarjeta O₃/NOx.
:::

## Seguimiento: tendencia ilustrativa E08

Los ceros 0.20/0.75/1.65 nmol/mol crecen y el span corregido 150.20/149.85/148.90 nmol/mol disminuye. Investigar incluso dentro de límites, documentar estado e intervenciones y evaluar el periodo afectado.

::: notes
Revisar si deriva de cero/span sigue sustentada; no sumar esos efectos si $s_{PI}$ ya los cubre. Fuente: [SOL_M7](global/SOL_M7.md), §6, Ficha de seguimiento.
:::

## Seguimiento: dataset E02

Con el certificado simulado $X=(lectura_{ref}+0.4)/1.003$, a nominal 100 las diferencias de ciclos 1–3 son aproximadamente $-0.210/-0.569/+0.629\ \mathrm{nmol\ mol^{-1}}$: no hay deriva monótona en esos tres puntos.

::: notes
Revisar residuos y todos los niveles; no inventar falla ni extrapolar a un año. Curvatura o cambio persistente motivan revisar rango, modelo, pendiente y residual. Fuente: [SOL_M7](global/SOL_M7.md), §6, Ficha de seguimiento.
:::

## Registro y decisión

Registrar control, criterio y versión, equipo, fecha, responsable, datos originales, tendencia, acción, periodo y motivo para mantener o revisar el modelo. Una tendencia sola no invalida automáticamente.

::: notes
Si el control sale de criterio, prevenir el reporte incorrecto. Aumentar $U$ no vuelve válido un dato inválido; los datos usados para estimar componentes no son validación independiente. Fuente: [SOL_M7](global/SOL_M7.md), §6, Ficha de seguimiento.
:::

## Rúbrica: definición y presupuesto

- **1.5:** mensurando, unidad, nivel, alcance y modelo.
- **1.5:** $u(x)$ y celdas sin doble conteo.
- **2.0:** propagación de $a_0$, $a_1$, $u(x)$ y covarianza con signo.

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §7.
:::

## Rúbrica: reporte y transferencia

- **1.5:** $u_c$, $k=2$, $U$ y redondeo.
- **1.5:** reporte GUM §7 y QUAM cap. 9.
- **1.0:** validación externa pertinente.
- **1.0:** transferencia a NOx: mensurando, dependencia y validación.

::: notes
Total: 10 puntos. La tarjeta EPA y la ficha son formativas, sin puntaje adicional. Fuente: [SOL_M7](global/SOL_M7.md), §7.
:::

## Errores esperables: modelo y combinación

Errores frecuentes: llamar al mensurando solo “concentración”; sumar linealmente los términos fotométricos; volver a agregar componentes ya resumidos; omitir $u(x)$; o eliminar el signo negativo de la covarianza.

::: notes
También es incorrecto tratar la covarianza como incertidumbre independiente o afirmar que la sección eficaz común siempre es cero. Fuente: [SOL_M7](global/SOL_M7.md), §8.
:::

## Errores esperables: cobertura y reporte

No atribuir $k=2$ a KRISS/BIPM ni a Welch–Satterthwaite sin grados efectivos sustentados; no redondear antes de combinar ni informar solo $U$ sin $u_c$, cobertura, modelo y fuentes.

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §8.
:::

## Mensaje de cierre

La secuencia transferible es definir, modelar, documentar, propagar, revisar, interpretar y reportar: un resultado defendible conecta mensurando, fotometría UV, SRP, covarianza y evidencia de seguimiento.

::: notes
Fuente: [SOL_M7](global/SOL_M7.md), §8.
:::
