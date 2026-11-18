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
**Discurso:** Voy a recorrer la solución como una cadena de decisiones, no como una lista de fórmulas aisladas. Primero fijaremos exactamente qué resultado queremos atribuir y con qué modelo. Después calcularemos la incertidumbre del valor de entrada, combinaremos las contribuciones y prepararemos el reporte. Al final veremos qué significa validar y seguir ese resultado, incluyendo la transferencia a NOx. La idea es que cada paso deje claro qué se conoce, qué se supone y qué evidencia hace falta.

Fuente: [SOL_M7](global/SOL_M7.md), §§1–8.
:::

## Hoja de ruta

1. Delimitar mensurando y modelo.
2. Evaluar la incertidumbre fotométrica de $x$.
3. Propagar componentes y covarianza.
4. Expandir, redondear y reportar.
5. Validar, delimitar y dar seguimiento.
6. Evaluar y cerrar el solucionario.

::: notes
**Discurso:** Esta es la ruta que seguiremos. Estamos en el paso uno cuando definimos el mensurando y la recta; en el dos calcularemos cuánto sabemos sobre el valor asignado. El paso tres combina ambas fuentes de información y conserva la covarianza. Luego pasaremos de incertidumbre estándar a expandida y a un resultado reportable. Finalmente revisaremos validación, alcance, QC, seguimiento y evaluación. Cada bloque empezará indicando dónde estamos para que puedan ubicar el cálculo dentro del argumento completo.

Fuente: [SOL_M7](global/SOL_M7.md), §§1–8.
:::

## Caso de estudio

Se atribuye un valor a KRISS-SRP5 mediante comparación previa al transporte con BIPM-SRP27, para un valor asignado de $100\ \mathrm{nmol\ mol^{-1}}$.

::: notes
**Discurso:** Estamos en el paso uno: delimitar el mensurando y el modelo. Empezamos con una comparación entre dos patrones de referencia estándar: KRISS-SRP5 y BIPM-SRP27. El valor asignado de entrada es cien nanomoles por mol y el alcance temporal es antes del transporte. Esta precisión importa porque no estamos describiendo cualquier medición de ozono: estamos resolviendo una atribución concreta bajo unas condiciones concretas. Con el caso fijado, ahora podemos nombrar el mensurando sin confundirlo con una medición de estación.

Fuente: [SOL_M7](global/SOL_M7.md), §1.
:::

## Mensurando delimitado

El mensurando es la fracción de cantidad de ozono en aire seco atribuida a KRISS-SRP5 en esa comparación, expresada en nmol mol⁻¹; no es una medición de estación ni posterior al transporte.

::: notes
**Discurso:** En este ejercicio, el mensurando es la fracción de cantidad de ozono en aire seco atribuida a KRISS-SRP5 al compararla con BIPM-SRP27, antes del transporte y para el nivel asignado indicado. Mantengo explícitos el gas, el patrón, el momento y la unidad. Si digo solamente “concentración”, pierdo información sobre qué resultado estoy evaluando y hasta dónde puedo generalizarlo. Con el mensurando delimitado, el siguiente paso es escribir el modelo que conecta la entrada con el resultado.

Fuente: [SOL_M7](global/SOL_M7.md), §1.
:::

## Paso 1 de la hoja de ruta: modelo publicado

\[
y=a_0+a_1x.
\]

La recta transforma el valor asignado $x$ mediante intercepto $a_0$ y pendiente $a_1$.

::: notes
**Discurso:** Estamos en el primer paso de la hoja de ruta: fijar el modelo. La solución usa la recta publicada, donde $x$ es el valor asignado por BIPM, $a_0$ es el intercepto y $a_1$ es la pendiente de la comparación. No estamos ajustando una recta nueva en este taller; usamos los parámetros publicados para transformar el valor de entrada en el valor atribuido. A continuación identificaremos los parámetros, sus incertidumbres y la sensibilidad del resultado a cada uno.

Fuente: [SOL_M7](global/SOL_M7.md), §1.
:::

## Parámetros y sensibilidades

Para $x=100\ \mathrm{nmol\ mol^{-1}}$: $a_0=0.41$, $u(a_0)=0.28$, $a_1=0.9971$ y $u(a_1)=0.0046$. Los coeficientes son $c_x=a_1$, $c_{a_0}=1$ y $c_{a_1}=x$.

::: notes
**Discurso:** Sustituiremos cien como valor de $x$. El intercepto es 0.41, con incertidumbre estándar 0.28; la pendiente es 0.9971, con incertidumbre estándar 0.0046. Las sensibilidades salen directamente de la recta: cambiar $x$ afecta a $y$ según la pendiente; cambiar el intercepto se transmite con coeficiente uno; cambiar la pendiente se multiplica por $x$. Estos coeficientes nos dicen cómo llevar cada incertidumbre al resultado. Falta una relación entre los dos parámetros que no podemos ignorar.

Fuente: [SOL_M7](global/SOL_M7.md), §1.
:::

## La covarianza tiene signo

\[
\operatorname{cov}(a_0,a_1)=-3.47\times10^{-4}\ \mathrm{nmol\ mol^{-1}}.
\]

Intercepto y pendiente proceden de la misma regresión; su dependencia entra como término cruzado.

::: notes
**Discurso:** El intercepto y la pendiente vienen de la misma regresión, así que pueden variar de manera relacionada. La covarianza publicada es negativa: menos 3.47 por diez elevado a menos cuatro, en las unidades indicadas. Más adelante aparecerá multiplicada por dos veces $x$. Por eso el signo negativo reducirá la varianza combinada; no se trata de una incertidumbre independiente que se pueda sumar como otra magnitud positiva. Con el modelo ya caracterizado, pasamos al paso dos: cuantificar la incertidumbre del valor de entrada.

Fuente: [SOL_M7](global/SOL_M7.md), §1.
:::

## Paso 2 de la hoja de ruta: incertidumbre fotométrica de $x$

El presupuesto publicado de BIPM-SRP27 se resume en

\[
u(x)=\sqrt{0.28^2+(2.92\times10^{-3}x)^2}\ \mathrm{nmol\ mol^{-1}}.
\]

::: notes
**Discurso:** Entramos al segundo paso de la hoja de ruta. El valor $x$ no es exacto: BIPM-SRP27 tiene una incertidumbre fotométrica publicada. Usamos la expresión resumida que combina un término constante y otro proporcional al nivel. Como ambos aparecen al cuadrado dentro de la raíz, no se suman linealmente. Esta fórmula ya representa el presupuesto resumido, así que no volveremos a agregar por separado sus componentes. Ahora la evaluamos en el nivel de cien nanomoles por mol.

Fuente: [SOL_M7](global/SOL_M7.md), §2.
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
**Discurso:** Sustituyo cien en el término proporcional: 0.00292 por cien da 0.292. Elevo al cuadrado ese resultado y también 0.28; obtengo 0.085264 y 0.078400. Al sumarlos y extraer la raíz cuadrada, la incertidumbre estándar de $x$ es 0.404554 nanomoles por mol. Este valor es la entrada que llevaremos a la propagación de la recta. En la memoria de cálculo, está documentado en la hoja M7_Presupuesto.

Fuente: [SOL_M7](global/SOL_M7.md), §2.
:::

## Componentes del presupuesto fotométrico

El término constante procede principalmente del cociente de intensidades $D$; los términos relativos de longitud óptica, presión y temperatura crecen con $x$.

::: notes
**Discurso:** Interpretemos de dónde viene la forma de la expresión. El término constante procede principalmente del cociente de intensidades, mientras que los efectos relativos de longitud óptica, presión y temperatura crecen con el nivel $x$. Para este ejercicio no hace falta reconstruir cada partida: el resultado publicado ya está resumido en la fórmula anterior. Por eso, si vuelvo a sumar longitud óptica, presión, temperatura y $D$, contaría dos veces los mismos efectos. El siguiente detalle aclara otra decisión específica de esta comparación.

Fuente: [SOL_M7](global/SOL_M7.md), §2.
:::

## Sección eficaz común

Para esta comparación entre fotómetros que usan el mismo valor convencional, la incertidumbre de la sección eficaz común se fija en cero; eso no significa que sea cero en todo presupuesto fotométrico.

::: notes
**Discurso:** En esta comparación, ambos fotómetros usan el mismo valor convencional de la sección eficaz, por lo que esa contribución común se fija en cero para el cálculo comparativo. No interpreten esa decisión como una afirmación universal: en otro presupuesto, con otra convención o con fuentes no comunes, la contribución podría tener que evaluarse. Cerramos así el presupuesto de entrada. Ahora estamos listos para combinarlo con la regresión y obtener primero la estimación y luego su incertidumbre.

Fuente: [SOL_M7](global/SOL_M7.md), §2.
:::

## Paso 3 de la hoja de ruta: estimación de la recta

\[
y=0.41+0.9971(100)=100.120\ \mathrm{nmol\ mol^{-1}}.
\]

Es la estimación intermedia antes del redondeo exigido para el reporte.

::: notes
**Discurso:** Empezamos el tercer paso con la estimación central. Multiplico la pendiente, 0.9971, por cien y sumo el intercepto, 0.41. El resultado intermedio es 100.120 nanomoles por mol. Todavía no lo redondeo para el reporte: primero completaré toda la incertidumbre y solo al final aplicaré la regla de cifras significativas. Este orden evita que el redondeo altere la combinación. La ecuación siguiente reúne las cuatro piezas que contribuyen a la varianza.

Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Propagación completa

\[
u_c^2(y)=a_1^2u^2(x)+u^2(a_0)+x^2u^2(a_1)+2x\operatorname{cov}(a_0,a_1).
\]

La incertidumbre de $x$, ambos parámetros y su covarianza participan en el resultado.

::: notes
**Discurso:** Esta es la propagación completa para la recta. El primer término lleva la incertidumbre de $x$ mediante la pendiente. El segundo corresponde al intercepto; el tercero, a la pendiente amplificada por el valor de $x$. El cuarto es el término cruzado de covarianza, que conserva su signo. Vamos a calcular cada término por separado y luego sumarlos sin redondear prematuramente. Así podremos ver qué contribución domina y cuánto modifica la covarianza el total.

Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Término de $x$

\[
(a_1u(x))^2=(0.9971)^2(0.404554)^2=0.162716.
\]

El coeficiente de sensibilidad de $x$ es la pendiente $a_1$.

::: notes
**Discurso:** Para el primer término, multiplico la incertidumbre de $x$, 0.404554, por la pendiente 0.9971 y elevo el producto al cuadrado. Obtengo 0.162716 en unidades de concentración al cuadrado. La pendiente es el coeficiente de sensibilidad porque el modelo cambia casi uno a uno cuando cambia $x$. Esta es la contribución de la entrada fotométrica al presupuesto de la atribución. Ahora calculamos el término del intercepto, cuya sensibilidad es simplemente uno.

Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Término del intercepto

\[
(c_{a_0}u(a_0))^2=(1\times0.28)^2=0.078400.
\]

::: notes
**Discurso:** El coeficiente de sensibilidad del intercepto es uno. Por eso, elevamos 0.28 al cuadrado y obtenemos 0.078400. Es una contribución positiva a la varianza, como lo son los términos de incertidumbre individuales. La presentamos aparte para que se vea su origen y no se confunda con el intercepto usado en la estimación central. A continuación calculamos la incertidumbre de la pendiente, que resulta ser la mayor contribución positiva.

Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Término de la pendiente

\[
(c_{a_1}u(a_1))^2=(100\times0.0046)^2=0.211600.
\]

Es la mayor contribución positiva a la varianza combinada.

::: notes
**Discurso:** Para la pendiente, su sensibilidad es $x$, que vale cien. Multiplico cien por la incertidumbre 0.0046 y elevo al cuadrado; el resultado es 0.211600. Entre las contribuciones positivas, esta es la mayor, porque la incertidumbre pequeña de la pendiente queda amplificada por el nivel de concentración. Sin embargo, aún falta incorporar la covarianza con el intercepto. No la sumamos como una cuarta incertidumbre independiente: entra con su propio término cruzado.

Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Término cruzado de covarianza

\[
2x\operatorname{cov}(a_0,a_1)=2(100)(-3.47\times10^{-4})=-0.069400.
\]

La covarianza negativa reduce la varianza; no es una incertidumbre independiente.

::: notes
**Discurso:** Sustituyo dos veces cien y la covarianza negativa publicada, menos 3.47 por diez elevado a menos cuatro. El producto es menos 0.069400. La covarianza reduce la varianza combinada en esa cantidad; si se pierde el signo, el resultado cambia y se representa mal la dependencia de los parámetros. Con los cuatro términos calculados, el siguiente paso es sumarlos conservando todos los dígitos mostrados.

**Ojo:** No conviertan la covarianza en una incertidumbre positiva ni la sumen como si fuera independiente.

Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Suma de términos

\[
0.162716+0.078400+0.211600-0.069400
=0.383316\ (\mathrm{nmol\ mol^{-1}})^2.
\]

No se redondean las contribuciones antes de completar la combinación.

::: notes
**Discurso:** Ahora sumo las contribuciones: 0.162716 más 0.078400 más 0.211600, y resto 0.069400, porque la covarianza es negativa. La varianza combinada es 0.383316 nanomoles por mol al cuadrado. Mantener los términos sin redondeos intermedios hace que el resultado sea reproducible y coherente con los datos de entrada. Para volver de varianza a incertidumbre estándar, tomamos ahora la raíz cuadrada.

Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Incertidumbre estándar combinada

\[
u_c(y)=\sqrt{0.383316}=0.619125\ \mathrm{nmol\ mol^{-1}}.
\]

::: notes
**Discurso:** La raíz cuadrada de 0.383316 es 0.619125 nanomoles por mol. Esa es la incertidumbre estándar combinada de la atribución, antes de expandirla. No la confundimos con la incertidumbre del valor de entrada, que era 0.404554: aquí ya están incluidos el valor de entrada, el intercepto, la pendiente y la covarianza. En la memoria de cálculo, la combinación queda en la hoja M7_Presupuesto. Ahora pasamos al cuarto paso: elegir y justificar la incertidumbre expandida.

Fuente: [SOL_M7](global/SOL_M7.md), §3.
:::

## Paso 4 de la hoja de ruta: incertidumbre expandida

Para el ejercicio obligatorio se adopta explícitamente $k=2$:

\[
U=ku_c(y)=2(0.619125)=1.23825\ \mathrm{nmol\ mol^{-1}}.
\]

::: notes
**Discurso:** Entramos al cuarto paso. Para el ejercicio obligatorio adoptamos explícitamente un factor de cobertura $k=2$. Multiplico dos por 0.619125 y obtengo 1.23825 nanomoles por mol de incertidumbre expandida. Este número es todavía intermedio; después aplicaremos el redondeo de reporte. También debemos explicar qué significa aquí $k=2$ y, sobre todo, qué no significa, porque no es un factor publicado por las fuentes del caso.

Fuente: [SOL_M7](global/SOL_M7.md), §4.
:::

## Interpretación de $k=2$

Se usa como aproximación convencional a una cobertura de aproximadamente 95 %. No es un factor publicado por KRISS o BIPM: faltan grados de libertad documentados para todas las entradas.

::: notes
**Discurso:** En este taller, $k=2$ se usa como aproximación convencional a una cobertura de alrededor del 95 por ciento. Es una decisión declarada para resolver el ejercicio, no un valor que KRISS o BIPM hayan publicado para este presupuesto. No tenemos grados de libertad documentados para todas las entradas, así que no podemos presentar una cobertura más rigurosa como si estuviera demostrada. Esta limitación también explica por qué Welch–Satterthwaite queda como material avanzado opcional.

Fuente: [SOL_M7](global/SOL_M7.md), §§4–5.
:::

## Redondeo para el reporte

$y=100.12$ nmol/mol y $U\approx1.24$ nmol/mol son cifras intermedias. Se redondea $U$ a dos cifras significativas y la estimación a la misma posición decimal.

::: notes
**Discurso:** Antes de escribir el resultado, aplicamos una regla coherente de redondeo. La incertidumbre expandida intermedia es aproximadamente 1.24; la redondeamos a dos cifras significativas, es decir, 1.2. La estimación debe terminar en la misma posición decimal, así que 100.120 pasa a 100.1. No redondeamos cada contribución antes de combinarlas; el redondeo se hace al final para presentar el resultado con precisión compatible con su incertidumbre.

Fuente: [SOL_M7](global/SOL_M7.md), §4.
:::

## Resultado reportado

\[
\boxed{y=(100.1\pm1.2)\ \mathrm{nmol/mol}}
\]

con $u_c=0.619\ \mathrm{nmol/mol}$, $k=2$, $U=1.2\ \mathrm{nmol/mol}$ y cobertura aproximada de 95 % bajo la convención declarada.

::: notes
**Discurso:** El resultado reportado es 100.1 más o menos 1.2 nanomoles por mol. El valor después del signo más o menos es la incertidumbre expandida, no la incertidumbre estándar. Por eso acompañamos el resultado con $u_c=0.619$, $k=2$, $U=1.2$ y la cobertura aproximada del 95 por ciento bajo la convención declarada. Ya tenemos el número; ahora lo expresaremos con suficiente contexto para que otro equipo entienda cómo se obtuvo y qué cubre.

Fuente: [SOL_M7](global/SOL_M7.md), §4.
:::

## Declaración conforme a GUM §7

Fracción de ozono en aire seco de KRISS-SRP5 frente a BIPM-SRP27, antes del transporte y a $100\ \mathrm{nmol/mol}$: $y=100.1\ \mathrm{nmol/mol}$, $u_c=0.619\ \mathrm{nmol/mol}$ y $U=1.2\ \mathrm{nmol/mol}$ ($k=2$; cobertura aproximada de 95 %).

::: notes
**Discurso:** Al formular la declaración conforme a GUM, repito el mensurando y las condiciones: ozono en aire seco, comparación KRISS-SRP5 frente a BIPM-SRP27, antes del transporte y a cien nanomoles por mol. Informo la estimación, la incertidumbre estándar combinada y la expandida, además de $k$ y la cobertura aproximada. La declaración completa también identifica el modelo, la covarianza y las fuentes. Esto permite interpretar el intervalo después del más o menos sin perder su trazabilidad documental.

Fuente: [SOL_M7](global/SOL_M7.md), §4.
:::

## Welch–Satterthwaite: material opcional

El método no forma parte del ejercicio obligatorio. Solo procede cuando existan grados de libertad sustentados para las contribuciones relevantes; no se inventan para justificar un factor de cobertura.

::: notes
**Discurso:** Antes de la validación, aclaro el material avanzado. Welch–Satterthwaite no es requisito del ejercicio y no debemos inventar grados de libertad para obtener un factor de cobertura. Si una aplicación necesita una cobertura más rigurosa, habrá que documentar la información estadística de las contribuciones, calcular los grados efectivos y usar el cuantil correspondiente. Esta cautela es consistente con la elección explícita de $k=2$ que acabamos de reportar. Con el reporte cerrado, pasamos al paso cinco de la hoja de ruta: validar el resultado.

Fuente: [SOL_M7](global/SOL_M7.md), §5.
:::

## Paso 5 de la hoja de ruta: validación externa

Puede repetirse la comparación después del transporte, usar una serie QC histórica representativa, comparar con otra SRP o patrón independiente, o evaluar un segundo nivel.

::: notes
**Discurso:** Una validación externa puede consistir en repetir la comparación después del transporte, revisar una serie histórica de control de calidad bajo condiciones representativas, comparar con otra SRP o patrón independiente, o evaluar un segundo nivel. La evidencia debe ser independiente de las entradas que ya usamos y cubrir condiciones relevantes. Si concuerda, apoya el orden de magnitud, pero no demuestra por sí sola que todo el presupuesto esté completo. Con esa evidencia clara, delimitamos después el alcance del resultado.

Fuente: [SOL_M7](global/SOL_M7.md), §6.
:::

## Alcance del resultado

Aplica a la comparación previa al transporte entre KRISS-SRP5 y BIPM-SRP27, a $100\ \mathrm{nmol\ mol^{-1}}$, bajo el modelo y condiciones documentados; no representa por sí solo incertidumbre de estación, línea de muestreo ni otros niveles.

::: notes
**Discurso:** Con la validación identificada, delimitamos el alcance: el resultado se limita a esta comparación previa al transporte, a este nivel y bajo el modelo y las condiciones documentadas. No es, por sí solo, la incertidumbre de una estación, de una línea de muestreo o de otro nivel de concentración. La delimitación impide trasladar un resultado válido a un contexto que no evaluamos. Con el alcance establecido, transferimos el razonamiento a otro mensurando: el NOx.

Fuente: [SOL_M7](global/SOL_M7.md), §6, Alcance.
:::

## Transferencia a NOx

El mensurando puede ser $c_{NO_2}=(c_{NO_x}-c_{NO})/\eta_c$. Los canales comparten calibración y pueden estar correlacionados; una validación externa podría usar GPT independiente o método selectivo.

::: notes
**Discurso:** Para transferir el método a NOx, primero definimos el mensurando como la concentración de dióxido de nitrógeno calculada a partir de NOx y NO, dividida por la eficiencia del convertidor. Los canales pueden compartir calibración y estar correlacionados, así que la propagación debe incluir la dependencia cuando corresponda. También debemos incluir la incertidumbre de la eficiencia y verificar si el software ya la corrige, para evitar doble corrección. La validación podría usar un GPT independiente o un método selectivo bajo condiciones representativas.

Fuente: [SOL_M7](global/SOL_M7.md), §6, Transferencia a NOx.
:::

## Tarjeta O₃/NOx: alcance

La tarjeta EPA propone controles para O₃, NO₂/NOx/NO y eficiencia de conversión. Se resuelve una fila por equipo y se contrastan las tres; los fallos son supuestos didácticos, no mediciones.

::: notes
**Discurso:** Seguimos en el paso cinco con la tarjeta de validación O₃/NOx. La usamos para practicar cómo pedir evidencia, justificar una acción y delimitar un periodo potencialmente afectado. Se responde una fila por equipo y luego se comparan las tres situaciones. Los fallos que aparecerán son escenarios didácticos, no datos medidos. La fuente es una guía estadounidense de 2017; por eso describiremos sus criterios como referencias de esa plantilla y no como obligaciones locales universales. Empezamos con ozono.

Fuente: [SOL_M7](global/SOL_M7.md), §6.
:::

## QC de ozono

Cada 14 días: diferencia menor que 7.1 % o 1.5 ppb, lo que resulte mayor. Ante falla, distinguir analizador y sistema de comprobación, corregir la causa y demostrar restablecimiento.

::: notes
**Discurso:** Para el QC de ozono, la plantilla indica una comprobación cada catorce días y un criterio de diferencia menor que 7.1 por ciento o 1.5 partes por mil millones, tomando el límite mayor. Si falla, no concluimos de inmediato que el analizador es la causa: pedimos el error calculado, el nivel, la trazabilidad del patrón, los resultados de cero y span, las alarmas y el mantenimiento. Después corregimos la causa y demostramos que el sistema volvió a estar bajo control.

Fuente: [SOL_M7](global/SOL_M7.md), §6, tarjeta O₃/NOx.
:::

## QC de NO₂/NOx/NO

Cada 14 días: diferencia menor que 15.1 % o 1.5 ppb, lo que resulte mayor. Si se omite el control, documentar la no conformidad y evaluar los datos asociados; la omisión no prueba por sí sola falla instrumental.

::: notes
**Discurso:** Para NO₂, NOx y NO, la plantilla indica cada catorce días y una diferencia menor que 15.1 por ciento o 1.5 partes por mil millones, el límite que resulte mayor. Si se omitió el control, documentamos la no conformidad y evaluamos los datos relacionados; la omisión no demuestra por sí sola que el instrumento falló. Reconstruimos el periodo desde el vencimiento hasta el restablecimiento y ampliamos la revisión hacia el último control satisfactorio si hay indicios previos. Luego revisamos la eficiencia de conversión.

Fuente: [SOL_M7](global/SOL_M7.md), §6, tarjeta O₃/NOx.
:::

## Eficiencia de NO₂

La plantilla indica control durante multipunto, span y auditoría, y cada 14 días. Cita $>96\%$; la banda recomendada es 96–104.1 %. Superar 104.1 % exige investigar, no atribuir automáticamente deterioro al convertidor.

::: notes
**Discurso:** La eficiencia se controla durante multipunto, span y auditoría, y cada catorce días, según la plantilla. Esta cita un criterio mayor que 96 por ciento y una banda recomendada de 96 a 104.1 por ciento. Si el resultado supera 104.1, satisface el umbral mayor que 96, pero queda fuera de la banda recomendada: investigamos posible sesgo o problema del ensayo, sin atribuir automáticamente el resultado a deterioro del convertidor. Para decidir qué datos revisar, necesitamos una cronología clara.

Fuente: [SOL_M7](global/SOL_M7.md), §6, tarjeta O₃/NOx.
:::

## Investigar no es invalidar automáticamente

$t_0$ es el último control satisfactorio pertinente, $t_1$ el hallazgo y $t_2$ el restablecimiento. La ventana investigada no equivale a una ventana universal de invalidación: conservar o rechazar requiere evidencia y decisión documentadas.

::: notes
**Discurso:** Llamamos $t_0$ al último control satisfactorio pertinente, $t_1$ al momento del hallazgo y $t_2$ al restablecimiento comprobado. La ventana entre esos puntos orienta la investigación, pero no es una regla automática para invalidar todos los datos. La guía propone invalidar los datos afectados salvo una justificación convincente y documentada; una omisión requerida también puede ser relevante. La decisión debe apoyarse en evidencia, y nunca debemos truncar o redondear valores para forzar que pasen un criterio.

**Ojo:** Una ventana de investigación no equivale por sí sola a una ventana universal de invalidación.

Fuente: [SOL_M7](global/SOL_M7.md), §6, tarjeta O₃/NOx.
:::

## Limitaciones de los criterios de QC

Las remisiones al CFR corresponden a la guía estadounidense de 2017; no verifican vigencia actual ni crean obligación local. Las frecuencias y el tratamiento real dependen del procedimiento aplicable; ningún límite de QC equivale a $u_c$ o $U$.

::: notes
**Discurso:** Hay que mantener el alcance de estas referencias. Las remisiones al Código de Regulaciones Federales pertenecen a una guía estadounidense de 2017; aquí no verificamos su vigencia actual ni establecemos obligaciones locales. En la práctica, las frecuencias y el tratamiento de datos dependen del procedimiento aplicable. Además, un límite de aceptación de QC no es una incertidumbre estándar ni expandida. Los indicadores agregados de precisión o sesgo tampoco sustituyen el criterio de una comprobación individual. Pasamos ahora al seguimiento de tendencias.

Fuente: [SOL_M7](global/SOL_M7.md), §6, tarjeta O₃/NOx.
:::

## Seguimiento: tendencia ilustrativa E08

Los ceros 0.20/0.75/1.65 nmol/mol crecen y el span corregido 150.20/149.85/148.90 nmol/mol disminuye. Investigar incluso dentro de límites, documentar estado e intervenciones y evaluar el periodo afectado.

::: notes
**Discurso:** En el ejemplo E08, los valores de cero suben de 0.20 a 0.75 y luego a 1.65 nanomoles por mol, mientras el span corregido baja de 150.20 a 149.85 y 148.90. Aunque cada punto pudiera seguir dentro de límites, la tendencia merece investigación. Registramos el estado encontrado, las condiciones y las intervenciones, y evaluamos qué periodo pudo verse afectado. También comprobamos si los términos de deriva de cero y span siguen justificados; no los sumamos de nuevo si $s_{PI}$ ya representa esos mismos efectos.

Fuente: [SOL_M7](global/SOL_M7.md), §6, Ficha de seguimiento.
:::

## Seguimiento: dataset E02

Con el certificado simulado $X=(lectura_{ref}+0.4)/1.003$, a nominal 100 las diferencias de ciclos 1–3 son aproximadamente $-0.210/-0.569/+0.629\ \mathrm{nmol\ mol^{-1}}$: no hay deriva monótona en esos tres puntos.

::: notes
**Discurso:** En E02 aplicamos el certificado simulado con la transformación indicada. Para el nominal cien, las diferencias de los ciclos uno, dos y tres son aproximadamente menos 0.210, menos 0.569 y más 0.629 nanomoles por mol. En esos tres puntos no observamos una deriva monótona. Eso no demuestra que todo esté perfecto: revisamos los residuos y todos los niveles. Pero tampoco inventamos una falla ni extrapolamos tres ciclos a un año. Si aparece curvatura o un cambio persistente, reconsideramos rango, modelo, pendiente y residual.

Fuente: [SOL_M7](global/SOL_M7.md), §6, Ficha de seguimiento.
:::

## Registro y decisión

Registrar control, criterio y versión, equipo, fecha, responsable, datos originales, tendencia, acción, periodo y motivo para mantener o revisar el modelo. Una tendencia sola no invalida automáticamente.

::: notes
**Discurso:** Para que la decisión sea auditable, registramos qué control aplicamos, con qué criterio y versión, a qué equipo, en qué fecha y quién lo realizó. Conservamos los datos originales, describimos la tendencia y la acción tomada, delimitamos el periodo y explicamos por qué mantenemos o revisamos el modelo y la incertidumbre. Si el control falla, prevenimos que se reporten resultados incorrectos. Si solo hay una tendencia, investigamos sin invalidación automática. Aumentar $U$ no vuelve válido un dato inválido, y los mismos datos usados para estimar componentes no son validación independiente.

Fuente: [SOL_M7](global/SOL_M7.md), §6, Ficha de seguimiento.
:::

## Paso 6 de la hoja de ruta: rúbrica de evaluación

- **1.5:** mensurando, unidad, nivel, alcance y modelo.
- **1.5:** $u(x)$ y celdas sin doble conteo.
- **2.0:** propagación de $a_0$, $a_1$, $u(x)$ y covarianza con signo.

::: notes
**Discurso:** Entramos al último paso: evaluar y cerrar. La primera parte de la rúbrica asigna 1.5 puntos a definir bien el mensurando, la unidad, el nivel, el alcance y el modelo. Otros 1.5 puntos corresponden a calcular $u(x)$ y completar el presupuesto sin doble conteo. La propagación aporta 2 puntos, incluyendo $a_0$, $a_1$, $u(x)$ y la covarianza con su signo. Así se reconoce tanto el resultado numérico como el razonamiento que lo sostiene. Veamos los criterios restantes.

Fuente: [SOL_M7](global/SOL_M7.md), §7.
:::

## Rúbrica: reporte y transferencia

- **1.5:** $u_c$, $k=2$, $U$ y redondeo.
- **1.5:** reporte GUM §7 y QUAM cap. 9.
- **1.0:** validación externa pertinente.
- **1.0:** transferencia a NOx: mensurando, dependencia y validación.

::: notes
**Discurso:** Los puntos restantes valoran el cálculo de $u_c$, la aplicación declarada de $k=2$, la incertidumbre expandida y el redondeo; luego, la calidad del reporte conforme a GUM y QUAM. También se evalúan la pertinencia de la validación externa y la transferencia a NOx, incluyendo mensurando, dependencia y validación. El total es diez puntos. La tarjeta EPA y la ficha de seguimiento se usan de manera formativa, sin puntaje adicional y sin sustituir el presupuesto evaluado.

Fuente: [SOL_M7](global/SOL_M7.md), §7.
:::

## Errores esperables: modelo y combinación

Errores frecuentes: llamar al mensurando solo “concentración”; sumar linealmente los términos fotométricos; volver a agregar componentes ya resumidos; omitir $u(x)$; o eliminar el signo negativo de la covarianza.

::: notes
**Discurso:** Antes del cierre, repasemos los errores que cambian el significado del resultado. El primero es dejar el mensurando como “concentración” sin especificar gas, patrón, nivel ni alcance. También es incorrecto sumar linealmente los términos fotométricos, volver a agregar componentes que ya están resumidos u omitir la incertidumbre de $x$. Finalmente, hay que conservar el signo negativo de la covarianza y tratarla como término cruzado. Una comprobación útil es preguntarse si cada término corresponde a una fuente distinta y si ya está incluido en otra expresión.

Fuente: [SOL_M7](global/SOL_M7.md), §8.
:::

## Errores esperables: cobertura y reporte

No atribuir $k=2$ a KRISS/BIPM ni a Welch–Satterthwaite sin grados efectivos sustentados; no redondear antes de combinar ni informar solo $U$ sin $u_c$, cobertura, modelo y fuentes.

::: notes
**Discurso:** En la cobertura, no atribuyan $k=2$ a KRISS o BIPM ni digan que sale de Welch–Satterthwaite sin grados efectivos sustentados. En el cálculo, no redondeen cada contribución antes de terminar la combinación. Y en el informe, no presenten únicamente $U$: incluyan también $u_c$, el factor de cobertura, la cobertura declarada, el modelo y las fuentes. Con estos controles evitamos que un número aparentemente claro oculte supuestos no documentados. Terminemos recorriendo la secuencia completa del ejercicio.

Fuente: [SOL_M7](global/SOL_M7.md), §8.
:::

## Síntesis

- Definir el mensurando, el alcance y el modelo.
- Evaluar la incertidumbre fotométrica de $x$.
- Propagar componentes y covarianza con signo.
- Expandir, redondear y reportar con supuestos explícitos.
- Validar y seguir el resultado con evidencia pertinente.

::: notes
**Discurso:** Sinteticemos la cadena completa. Primero definimos qué atribuimos, en qué condiciones y con qué modelo. Después evaluamos la incertidumbre fotométrica de la entrada. Propagamos esa incertidumbre junto con las de intercepto y pendiente, conservando la covarianza. Luego expandimos con una convención explícita, redondeamos y reportamos con contexto. Finalmente, validamos y seguimos el resultado usando evidencia independiente y decisiones documentadas. Ese orden hace que el resultado sea interpretable, reproducible y limitado a lo que realmente se evaluó.

Fuente: [SOL_M7](global/SOL_M7.md), §8.
:::

## Mensaje de cierre

La secuencia transferible es definir, modelar, documentar, propagar, revisar, interpretar y reportar: un resultado defendible conecta mensurando, fotometría UV, SRP, covarianza y evidencia de seguimiento.

::: notes
**Discurso:** Me quedo con una secuencia transferible: definir, modelar, documentar, propagar, revisar, interpretar y reportar. En este caso, el resultado defendible conecta el mensurando de ozono, el valor fotométrico de BIPM, la comparación SRP, la covarianza de la regresión y la evidencia de seguimiento. Si ustedes pueden explicar cada eslabón y señalar qué evidencia lo respalda, no solo obtuvieron un número: construyeron un resultado metrológico cuyo alcance y limitaciones se pueden comunicar con claridad.

Fuente: [SOL_M7](global/SOL_M7.md), §8.
:::
