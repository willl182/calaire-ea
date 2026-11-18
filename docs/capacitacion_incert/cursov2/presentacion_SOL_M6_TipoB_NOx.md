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
**Discurso:** Voy a resolver con ustedes un presupuesto Tipo B para una indicación de NOx de 100 nmol/mol. La meta no es solo obtener un valor combinado: también vamos a distinguir qué cifras salen correctamente de las reglas de conversión y cuáles están respaldadas por evidencia aplicable al equipo real. Primero fijaremos el caso y el modelo; después convertiremos y combinaremos cada entrada; por último, auditaremos los supuestos y veremos cómo construir un presupuesto defendible.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §§1–3.
:::

## Hoja de ruta

1. Delimitar el mensurando y el modelo.
2. Convertir las siete entradas a incertidumbres estándar.
3. Combinar, expandir y ordenar contribuciones.
4. Auditar evidencia, cobertura y reemplazos.
5. Evaluar nivel, comparar fichas y valorar la solución.

::: notes
**Discurso:** Esta es la ruta que seguiremos. En el primer paso dejaremos claro qué representa el caso y qué supuestos hacen posible el cálculo. En el segundo aplicaremos los divisores correspondientes a cada tipo de dato. En el tercero reuniremos las varianzas y leeremos el resultado. Luego pondremos a prueba la calidad documental de las entradas y propondremos cómo reemplazarlas. Cerraremos observando la dependencia con la concentración y los criterios para juzgar una respuesta.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §§1–8.
:::

## Caso de estudio

La indicación es 100 nmol/mol (100 ppb), la escala completa es 200 ppb, los coeficientes de sensibilidad son $c_i=1$ y se supone independencia con $gl=\infty$.

::: notes
**Discurso:** Estamos en el paso uno de la ruta. Empezamos por fijar el caso: la indicación es 100 nanomoles por mol, que numéricamente tratamos como 100 ppb, y la escala completa es 200 ppb. Para todas las entradas usaremos coeficientes de sensibilidad iguales a uno y supondremos independencia. También tomamos grados de libertad infinitos. Estas condiciones definen el ejercicio; no debemos confundirlas con una caracterización completa del instrumento instalado. Ahora traduciremos esos datos al modelo de propagación.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §1.
:::

## Delimitación documental

El APOA-370 es un analizador de O₃ por absorción UV, no una fuente instrumental NOx. Debe verificarse si el manual APNA-370 disponible corresponde al equipo instalado.

::: notes
**Discurso:** Antes de calcular, aclaro un límite importante: el APOA-370 es un equipo de ozono por absorción ultravioleta y no es una fuente instrumental para NOx. Hay disponible un manual APNA-370, pero el operador debe confirmar que corresponde al equipo instalado. Asimismo, los valores de humedad y convertidor del Anexo F de EN 14211 son ejemplos informativos, no especificaciones locales. Mantendremos esos valores para reproducir el caso didáctico y luego los auditaremos.
**Ojo:** No atribuyan al canal NOx una especificación del APOA-370.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §1.
:::

## Modelo de propagación

Para cada entrada expresada en ppb equivalentes,

\[
u_i(y)=|c_i|u(x_i),\qquad c_i=1.
\]

::: notes
**Discurso:** Paso uno de la hoja de ruta: ya delimitado el caso, aplicamos el modelo de propagación fila por fila. La incertidumbre estándar de salida de cada componente es el valor absoluto del coeficiente de sensibilidad multiplicado por la incertidumbre estándar de entrada. Aquí cada coeficiente vale uno, por lo que el número no cambia al propagarse. Aun así, conservaré explícitamente ese paso para que se vea qué representa cada columna y no se oculte la relación con el mensurando.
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
**Discurso:** Seguimos en el paso dos de la ruta. Para cada fila identificamos primero el dato y, si es un límite, su semiancho; luego lo convertimos a incertidumbre estándar, lo propagamos con el coeficiente de sensibilidad, elevamos al cuadrado y finalmente calculamos su participación porcentual. Un RMS ya es incertidumbre estándar en este ejercicio. Un límite rectangular se divide por raíz de tres y una incertidumbre expandida de certificado se divide por su factor de cobertura. Las participaciones se interpretan respecto de la varianza total.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.1.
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
**Discurso:** Comenzamos las conversiones con el ruido RMS. El valor de entrada es 0,30 ppb RMS y, al ser ya una desviación estándar, lo dividimos por uno: resulta una incertidumbre estándar de 0,3000 ppb. Como el coeficiente de sensibilidad es uno, esa misma cifra llega a la salida. Su varianza es 0,0900 ppb cuadrados y representa el 2,30 por ciento de la varianza total de referencia. La condición declarada es un promedio de 60 segundos; cambiar ese tiempo podría cambiar el ruido. Pasemos a la deriva de cero.
**Ojo:** No apliquen raíz de tres a un valor RMS.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 1.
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
**Discurso:** La segunda fila es la deriva de cero en 24 horas, con un límite bilateral de más o menos 1,0 ppb. Lo tratamos como rectangular y dividimos el semiancho por raíz de tres: obtenemos 0,5774 ppb. Al elevarlo al cuadrado, la varianza es 0,3333 ppb cuadrados; su participación resulta 8,51 por ciento. La condición temporal importa: esta cifra corresponde al periodo de 24 horas y no debe trasladarse a otro periodo sin justificación. Con esa varianza lista, seguimos con la deriva de span.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 2, y §3.
:::

## Deriva de span: entrada del ejercicio

Se usa 1.5 % de la lectura de 100 ppb, límite rectangular:

\[
a_3=0.015(100)=1.5\ \mathrm{ppb}
\]

::: notes
**Discurso:** Ahora estamos en la tercera fila, la deriva de span. El ejercicio propone 1,5 por ciento de la lectura de 100 ppb. Multiplico 0,015 por 100 y obtengo un límite de 1,5 ppb. Por ahora no lo corrijo: el objetivo es reproducir el cálculo tal como fue planteado y después evaluar si esa base y ese periodo tienen sustento documental. Esta distinción entre calcular una entrada y validar su origen será central en la auditoría.
**Ojo:** No cambien lectura por escala completa al convertir esta entrada supuesta.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 3.
:::

## Deriva de span: estandarización

\[
u(x_3)=\frac{1.5}{\sqrt3}=0.8660\ \mathrm{ppb}
\]

\[
u_3^2=0.7500\ \mathrm{ppb^2};\qquad p_3=19.15\%
\]

::: notes
**Discurso:** Como el límite de 1,5 ppb se modela rectangular, lo divido por raíz de tres y obtengo 0,8660 ppb de incertidumbre estándar. La varianza correspondiente es 0,7500 ppb cuadrados y la participación es 19,15 por ciento. Este resultado es correcto bajo las hipótesis del ejercicio, pero no demuestra que el equipo tenga esa deriva en 24 horas. Más adelante compararemos el supuesto con las condiciones que declara la documentación disponible.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 3.
:::

## Linealidad sobre escala completa

La base es FS = 200 ppb:

\[
1\%\ \mathrm{FS}\to a_4=0.01(200)=2.0\ \mathrm{ppb}
\]

::: notes
**Discurso:** La siguiente entrada es linealidad y aquí la base sí es la escala completa: 200 ppb. El uno por ciento de 200 es un límite de 2,0 ppb. Fíjense en la diferencia con la deriva de span anterior, que estaba expresada como porcentaje de la lectura de 100 ppb. La misma cifra porcentual puede dar resultados distintos si cambia la base; por eso siempre nombramos explícitamente lectura o escala completa antes de multiplicar.
**Pregunta al grupo:** ¿Qué valor daría el uno por ciento si usáramos por error la lectura de 100 ppb?
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 4.
:::

## Incertidumbre de linealidad

\[
u(x_4)=\frac{2.0}{\sqrt3}=1.1547\ \mathrm{ppb}
\]

\[
u_4^2=1.3333\ \mathrm{ppb^2};\qquad p_4=34.04\%
\]

::: notes
**Discurso:** Convertimos ahora el límite de linealidad de 2,0 ppb usando la distribución rectangular. Al dividir por raíz de tres obtenemos 1,1547 ppb; al elevarlo al cuadrado, la varianza es 1,3333 ppb cuadrados. Esta es la mayor participación individual: 34,04 por ciento. Más adelante veremos que ser la contribución dominante no significa automáticamente que sea la entrada más confiable: la magnitud y la calidad de la evidencia son preguntas distintas.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 4.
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
**Discurso:** Para la interferencia de agua usamos el límite de más o menos 0,60 ppb y lo convertimos como rectangular. La división por raíz de tres da 0,3464 ppb; su varianza es 0,1200 ppb cuadrados y participa con 3,06 por ciento. La aritmética es directa, pero el dato procede del Anexo F informativo de EN 14211 y no de una validación de la humedad o matriz del sitio. Por eso lo conservamos como supuesto y lo marcaremos para sustitución.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 5, y §5.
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
**Discurso:** La sexta fila representa el efecto equivalente del convertidor, con un límite supuesto de más o menos 1,20 ppb. Al tratarlo como rectangular y dividirlo por raíz de tres, la incertidumbre estándar es 0,6928 ppb. Su varianza es 0,4800 ppb cuadrados y su participación alcanza 12,26 por ciento. La cifra no procede del manual del equipo instalado; para defenderla habría que medir eficiencia y selectividad del convertidor y comprobar si el firmware ya corrige ese efecto.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 6, y §5.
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
**Discurso:** Cerramos las conversiones con el gas de calibración. El supuesto indica una incertidumbre expandida de 1,8 ppb con factor de cobertura dos. Para obtener la incertidumbre estándar dividimos 1,8 por 2 y resulta 0,9000 ppb. La varianza es 0,8100 ppb cuadrados y la participación, 20,68 por ciento. La conversión es correcta, pero el número debe sustituirse por el certificado real vigente y hay que revisar qué componentes ya incluye.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §2.2, fila 7, y §5.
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
**Discurso:** Paso tres de la hoja de ruta: reunimos las siete conversiones y las ordenamos por su contribución a la varianza. En los cinco primeros lugares aparecen linealidad con 34,0 por ciento, certificado de gas con 20,7 y deriva de span supuesta con 19,1; siguen convertidor y deriva de cero. El orden nos dice qué términos pesan más numéricamente en este modelo. Todavía no nos dice si sus datos son pertinentes, trazables o independientes; eso lo resolveremos en la auditoría.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §3.
:::

## Presupuesto: puestos 6–7

- **6. H₂O SUPUESTO:** $u_i=0.3464$ ppb; 3.1 %.
- **7. Ruido RMS:** $u_i=0.3000$ ppb; 2.3 %.
- Suma de varianzas: **3.9167 ppb²**.

::: notes
**Discurso:** Completamos el ranking con H₂O, que aporta 3,1 por ciento, y el ruido RMS, que aporta 2,3 por ciento. Al sumar las siete varianzas obtenemos 3,9167 ppb cuadrados. Esta suma es la base del cálculo combinado que viene enseguida. Insisto en que el ranking es matemático: no demuestra la validez de cada entrada ni la independencia entre ellas. Esa cautela evita confundir una tabla ordenada con una evaluación documental completa.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §3.
:::

## Combinación de varianzas

\[
\sum_i u_i^2=0.0900+0.3333+0.7500+1.3333+0.1200+0.4800+0.8100
=3.9167\ \mathrm{ppb^2}
\]

Se suman varianzas y se extrae la raíz una sola vez.

::: notes
**Discurso:** Ahora escribimos la combinación completa: sumamos 0,0900, 0,3333, 0,7500, 1,3333, 0,1200, 0,4800 y 0,8100 ppb cuadrados. El resultado redondeado es 3,9167 ppb cuadrados. Bajo la hipótesis de independencia se suman las varianzas; no sumamos directamente las incertidumbres estándar. En la siguiente diapositiva extraeremos la raíz cuadrada una sola vez para obtener la incertidumbre estándar combinada.
**Ojo:** Sumar linealmente los siete valores $u_i$ no corresponde al modelo planteado.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §4.
:::

## Incertidumbre estándar combinada

\[
u_c=\sqrt{3.9167}=1.979\ \mathrm{ppb}\approx1.98\ \mathrm{ppb}
\]

::: notes
**Discurso:** Aplicamos la raíz cuadrada a la suma de varianzas, 3,9167, y obtenemos 1,979 ppb, que reportamos como 1,98 ppb. Si quieren seguir el cálculo en la memoria (memoria_calculo_M6.xlsx, hoja TipoB_NOx), ahí están las mismas entradas y la combinación. Este es el resultado estándar combinado para el caso sintético, condicionado a las entradas y a la independencia asumida. A partir de aquí expandimos con el factor de cobertura definido por los grados de libertad del ejercicio.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §4.
:::

## Incertidumbre expandida

Con $gl=\infty$ y $k=2$:

\[
U=2u_c=3.958\ \mathrm{ppb}\approx4.0\ \mathrm{ppb}
\]

::: notes
**Discurso:** Con grados de libertad infinitos usamos el factor de cobertura dos. Multiplico dos por la incertidumbre combinada, 1,979 ppb, y obtengo 3,958 ppb, que redondeamos a 4,0 ppb. Este es el intervalo expandido bajo la convención adoptada en el ejercicio; no es una garantía independiente de la calidad de las entradas. A continuación expresaremos esa incertidumbre expandida como porcentaje de la indicación de 100 ppb.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §4.
:::

## Incertidumbre relativa

Respecto de la indicación de 100 nmol/mol:

\[
W=100\frac{U}{y}=100\frac{3.958}{100}=3.96\%\approx4.0\%
\]

::: notes
**Discurso:** Para obtener la incertidumbre relativa, dividimos la incertidumbre expandida de 3,958 ppb por la indicación de 100 ppb y multiplicamos por cien. El resultado es 3,96 por ciento, aproximadamente 4,0 por ciento. Es una forma útil de comunicar el caso a este nivel de concentración. Cerca de cero, en cambio, el porcentaje puede dejar de ser un resumen adecuado; más adelante volveremos sobre esa limitación al examinar la dependencia con el nivel.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §4.
:::

## Resultado final del caso

\[
\boxed{u_c=1.98\ \mathrm{ppb},\qquad U(k=2)=4.0\ \mathrm{ppb},\qquad W=4.0\%}
\]

Ranking: linealidad 34.0 %, certificado 20.7 % y deriva span SUPUESTO 19.1 %.

::: notes
**Discurso:** Ya podemos resumir el cálculo reproducible: incertidumbre estándar combinada de 1,98 ppb, incertidumbre expandida de 4,0 ppb con factor dos e incertidumbre relativa de 4,0 por ciento. El ranking empieza con linealidad, certificado de gas y deriva de span supuesta. Este resultado responde al modelo sintético planteado; no debemos presentarlo todavía como incertidumbre defendible del sistema real. El paso siguiente es separar el peso numérico de la solidez documental de cada fila.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §§3–4.
:::

## El ranking no valida la evidencia

Linealidad domina la varianza, pero el certificado y la deriva de span también pesan. La magnitud de una contribución no demuestra que su valor esté sustentado.

::: notes
**Discurso:** Antes de pasar a la auditoría, detengámonos en la lectura del ranking. La linealidad es la mayor contribución calculada, pero el certificado supuesto y la deriva de span también tienen peso considerable. La participación responde a cuánto aporta un valor dado; no responde a cómo se obtuvo ese valor ni a si describe el instrumento y las condiciones relevantes. Por eso no debemos priorizar la revisión documental únicamente por el tamaño de la contribución: también importa la calidad de la fuente.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §§3 y 5.
:::

## Auditoría: deriva de span

El caso usa 1.5 % de lectura en 24 h; la referencia indicada expresa deriva como porcentaje de FS en un periodo más largo. Lectura y FS, así como 24 h y semana/mes, no son intercambiables.

::: notes
**Discurso:** Paso cuatro de la hoja de ruta: auditamos la deriva de span, el supuesto documental más evidente. El caso usa 1,5 por ciento de la lectura en 24 horas, mientras que la referencia indicada expresa la deriva como porcentaje de escala completa y en un periodo más largo, típicamente semana o mes según la versión. No son magnitudes intercambiables: cambian tanto la base como el periodo. Conservamos la entrada para reproducir el ejercicio; para un presupuesto real la reemplazamos con historial de verificaciones o un modelo temporal justificado.
**Ojo:** No conviertan una especificación semanal en diaria cambiando solo la etiqueta.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Auditoría: H₂O

El límite de 0.60 ppb parafrasea el Anexo F informativo de EN 14211; no está caracterizada la matriz local ni la humedad real.

::: notes
**Discurso:** Revisemos ahora la humedad. El límite de 0,60 ppb se tomó del Anexo F informativo de EN 14211, pero no caracteriza la matriz local ni la humedad real que recibe el analizador. En este ejercicio lo mantenemos como supuesto rectangular para no alterar la solución. Para hacerlo defendible, necesitamos un ensayo de interferencia en la matriz del sitio o datos de validación local. También debemos comprobar que no estemos contando dos veces un efecto que ya aparezca en la reproducibilidad.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Auditoría: convertidor

El efecto de 1.20 ppb no procede del manual local; el convertidor real requiere evaluación de eficiencia y selectividad.

::: notes
**Discurso:** La cifra de 1,20 ppb para el convertidor tampoco procede del manual local del equipo instalado. Para sustituirla, medimos la eficiencia de conversión mediante GPT y estimamos su incertidumbre a partir de la regresión; además evaluamos selectividad y estabilidad. Revisamos también si el firmware ya aplica una corrección, porque sumar un efecto ya corregido o contado en otra parte produciría doble conteo. Así convertimos una fila didáctica en una componente sustentada por mediciones del sistema real.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Auditoría: certificado de gas

El par $U=1.8$ ppb, $k=2$ es un supuesto, no un dato de tabla del equipo.

::: notes
**Discurso:** El certificado también requiere evidencia: el par de 1,8 ppb y factor dos es una entrada supuesta, no una especificación de una tabla del analizador. Para reemplazarlo solicitamos el certificado vigente y comprobamos el mensurando, el nivel, la trazabilidad, la vigencia y el factor de cobertura. Leemos además su alcance para saber si incorpora repetibilidad, presión u otros efectos que ya aparezcan en el presupuesto. Así evitamos sumar dos veces una misma fuente de variación. Con las siete conversiones listas, pasemos al presupuesto.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Filas con correspondencia documental

Ruido RMS, deriva de cero y linealidad tienen correspondencia genérica si se conservan sus condiciones: RMS a 60 s, deriva a 24 h y linealidad de ±1 % FS.

::: notes
**Discurso:** No todas las filas tienen el mismo estado. Ruido RMS, deriva de cero y linealidad cuentan con correspondencia documental genérica, siempre que conservemos sus condiciones: ruido a 60 segundos, deriva de cero a 24 horas y linealidad de más o menos uno por ciento de la escala completa. Esta correspondencia no equivale por sí sola a validar el mensurando del sitio. Es una base mejor documentada, pero todavía debemos verificar que las condiciones y el instrumento sean pertinentes.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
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
**Discurso:** Para organizar la cobertura, leamos el diagrama causal desde el mensurando: NOx a la entrada del analizador, promediado durante 60 segundos, a 100 nmol/mol y en escala 200, sin corrección externa del convertidor. La respuesta instrumental incluye ruido y linealidad; la estabilidad incluye deriva de cero y de span; la matriz aporta la humedad; la conversión química aporta la eficiencia del convertidor, y la referencia es el certificado del gas. Este mapa ayuda a detectar causas omitidas o duplicadas.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §6.
:::

## Cobertura y reemplazos: filas verificadas

- **Ruido RMS:** verificado a 60 s; reemplazar con precisión intermedia QC o covarianza medida E03.
- **Deriva de cero:** verificada a 24 h; reemplazar con QC de ceros E08 (≥7 d).
- **Linealidad:** verificada en FS; GPT multipunto E04 y residual.

::: notes
**Discurso:** Al traducir el diagrama en un plan de mejora, cada reemplazo debe cubrir el mismo efecto que la fila retirada. Para el ruido podemos usar precisión intermedia de control de calidad o covarianza medida en E03. Para la deriva de cero, un control de ceros de al menos siete días, como E08, aporta evidencia temporal. Para linealidad, un GPT multipunto y el análisis de residuales, como E04, permiten evaluar la respuesta en el rango. No se trata de cambiar nombres, sino de conservar la cobertura del presupuesto.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §6.
:::

## Cobertura y reemplazos: evidencia pendiente

- **Deriva span:** supuesto/extrapolada; usar historial del sistema real.
- **H₂O:** faltante; ensayo en matriz real.
- **Convertidor:** faltante; GPT de eficiencia y selectividad E04/E05.
- **Certificado:** faltante; certificado real E14.

::: notes
**Discurso:** Para las filas pendientes, sustituimos la deriva de span con el historial del sistema real; H₂O con un ensayo de interferencia en la matriz; el convertidor con GPT de eficiencia y selectividad; y el certificado supuesto con el certificado vigente, por ejemplo mediante la actividad E14. El enunciado pide elegir tres reemplazos concretos, pero cualquiera que elijamos debe retirar o ajustar la fila que ya queda cubierta y comprobar que no se solape con otras componentes. Esa verificación nos conduce al presupuesto híbrido.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §6.
:::

## Presupuesto híbrido sin doble conteo

\[
u_c^2=u_{PI}^2+u_{patron}^2+u_{\text{externas no cubiertas}}^2
\]

No se vuelven a sumar ruido, deriva, operador o ambiente si ya están incluidos en $u_{PI}$.

::: notes
**Discurso:** Una estructura híbrida combina la incertidumbre de precisión intermedia, la del patrón y las contribuciones externas que no estén cubiertas por esas dos. La ecuación expresa esa suma de varianzas. La regla práctica es revisar el alcance de cada término: si ruido, deriva, operador o ambiente ya están representados en la precisión intermedia, no los volvemos a sumar por separado. El siguiente bloque cambia la pregunta: ya no es solo qué fuentes entran, sino cómo varía su importancia cuando cambia la concentración.
**Ojo:** Verifiquen solapamientos antes de sumar componentes.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §6.
:::

## Dependencia con el nivel

Un modelo cualitativo es

\[
u(c)=\sqrt{u_0^2+(u_r c)^2}.
\]

El componente constante y el proporcional cambian de peso con la concentración.

::: notes
**Discurso:** Paso cinco de la hoja de ruta: examinamos la dependencia con el nivel mediante un modelo cualitativo. El término constante, representado por $u_0$, agrupa efectos como cero, ruido o resolución; el término proporcional, $u_r c$, crece con la concentración y puede representar span, pendiente o patrón relativo. Al combinar ambos términos en cuadratura, entendemos por qué una misma configuración no tiene necesariamente la misma incertidumbre relativa en todo el rango. No calcularemos aquí un punto de cruce numérico.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §7.
:::

## Nivel bajo: 10 nmol/mol

A 10 nmol/mol domina cualitativamente $u_0$, asociado con cero, ruido y resolución.

::: notes
**Discurso:** A 10 nmol por mol estamos cerca del extremo bajo y domina cualitativamente el componente absoluto $u_0$, relacionado con cero, ruido y resolución. En esta región, dividir por una concentración pequeña puede hacer que el porcentaje relativo crezca mucho. Por eso no conviene usar $W$ como único resumen cerca de cero; además, un intervalo simétrico podría incluir valores de concentración físicamente no posibles. Hay que comunicar el contexto y la forma apropiada del resultado.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §7.
:::

## Nivel intermedio: 100 nmol/mol

A 100 nmol/mol pueden ser relevantes tanto los términos absolutos como los proporcionales al nivel.

::: notes
**Discurso:** En el nivel intermedio de 100 nmol por mol pueden contribuir de manera relevante tanto los términos absolutos como los proporcionales a la concentración. El presupuesto que calculamos se refiere precisamente a este nivel y a las entradas declaradas. No podemos deducir de la fórmula un cruce exacto entre ambos comportamientos sin datos adicionales. Lo importante es mantener explícitas las condiciones y revisar que las entradas representen el rango de operación y el promedio que realmente se reporta.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §7.
:::

## Nivel alto: 180 nmol/mol

A 180 nmol/mol domina cualitativamente $u_r c$, asociado con span, pendiente y patrón relativo.

::: notes
**Discurso:** A 180 nmol por mol, más cerca de la escala completa de 200 ppb, domina cualitativamente el término proporcional $u_r c$. Esto dirige nuestra atención al span, la pendiente de respuesta y la incertidumbre relativa del patrón. La recomendación práctica es verificar estas contribuciones en el rango alto, no extrapolar sin evidencia el resultado obtenido a 100 ppb. Con esto queda cubierta la dependencia con el nivel; ahora haremos una comparación prudente con el caso de ozono.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §7.
:::

## Comparación prudente con O₃ M4

Ambos casos usan 1 % FS: límite 2.0 ppb y $u=1.15$ ppb. Ruido: O₃ 0.25 frente a NOx 0.30 ppb RMS; no son equivalentes sin revisar promedio y matriz.

::: notes
**Discurso:** Comparamos ahora con O₃ M4 solo donde la comparación tiene sentido. Ambos ejemplos usan uno por ciento de escala completa; con FS de 200 ppb eso da un límite de 2,0 ppb y una incertidumbre estándar de 1,15 ppb si se trata como rectangular. El ruido RMS es 0,25 ppb para O₃ y 0,30 para NOx, pero no podemos declararlos equivalentes sin revisar tiempo de promedio y matriz. La comparación exige conservar las condiciones de cada medición.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §8.
:::

## Comparación: deriva y límites

La deriva de cero O₃ (<1 ppb/24 h) y NOx (1 ppb/24 h) solo es comparable conservando el periodo. La deriva de span de ambos ejemplos está supuesta, no debe equipararse a especificación real.

::: notes
**Discurso:** La deriva de cero de O₃, menor que 1 ppb en 24 horas, y la de NOx, de 1 ppb en 24 horas, son homólogas solo si conservamos ese periodo. En cambio, la deriva de span usada en ambos ejemplos es supuesta y no debe confundirse con la especificación real de un equipo. No formamos un total cruzado entre ozono y NOx ni usamos el APOA-370 como fuente para el canal NOx. La comparación sirve para aprender a respetar alcance y condiciones.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §8.
:::

## Limitaciones documentales del caso

- Deriva de span: lectura en 24 h frente a FS por periodo largo.
- H₂O y convertidor: valores del Anexo F sin validación local.
- Certificado: entrada supuesta.

::: notes
**Discurso:** Recapitulemos las principales limitaciones antes de pasar a las fichas. La deriva de span combina una base de lectura y un periodo de 24 horas que no coinciden con la referencia de escala completa y periodo largo. Los valores de humedad y convertidor vienen de un ejemplo informativo sin validación local. El certificado también es supuesto. Por tanto, el número final es reproducible bajo las hipótesis del ejercicio, pero todavía necesita fuentes y mediciones propias para convertirse en una estimación defendible del sistema instalado.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §§1 y 5.
:::

## Comparativa de fichas: alcance

La comparación considera APNA-370, Thermo 42i y Teledyne T200 a FS 200 ppb y $y=100$ ppb. El certificado $U=1.8$, $k=2$ se conserva como supuesto común.

::: notes
**Discurso:** Paso cinco de la ruta: la comparativa siguiente pone lado a lado tres fichas: APNA-370, Thermo 42i y Teledyne T200, todas llevadas para este ejercicio a escala completa de 200 ppb y lectura de 100 ppb. Mantenemos un certificado común supuesto de 1,8 ppb con factor dos para aislar el aporte del analizador. No es un total del caso sintético ni una atribución del certificado a las tablas de los equipos. La sensibilidad mínima o LDL se muestra solo como información, no como incertidumbre estándar directa.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Comparativa: ruido y cero

| Fila | APNA-370 | Thermo 42i | Teledyne T200 |
|---|---:|---:|---:|
| Reproducibilidad/ruido | 2.0 → 1.155 | 0.20 → 0.200 | <0.1 → 0.100 |
| Deriva de cero | 2.0 → 1.155 | <0.40 → 0.231 | <0.5 → 0.289 |

::: notes
**Discurso:** En esta tabla cada par indica el límite de entrada y la incertidumbre estándar convertida, en ppb. Para deriva de cero, la conversión rectangular produce 1,155 ppb en APNA, 0,231 en Thermo y 0,289 en T200. En la fila superior hay una precaución: APNA declara reproducibilidad, mientras que las otras cifras se presentan como ruido; compartir una columna no las vuelve conceptos idénticos. Leamos la tabla como comparación de especificaciones, no como equivalencia automática de cobertura.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Comparativa: span y linealidad

| Fila | APNA-370 | Thermo 42i | Teledyne T200 |
|---|---:|---:|---:|
| Deriva de span | 2.0 → 1.155 | 2.0 → 1.155 | 1.0 → 0.577 |
| Linealidad | 2.0 → 1.155 | 2.0 → 1.155 | 2.0 → 1.155 |

::: notes
**Discurso:** En span, APNA y Thermo usan aquí un límite de 2,0 ppb, que convertido da 1,155 ppb; T200 usa 1,0 ppb y da 0,577 ppb. T200 declara medio por ciento de escala completa, frente a uno por ciento en los otros dos. Para linealidad, los tres valores comparados son 2,0 ppb y su conversión rectangular es 1,155 ppb. La lectura debe seguir las condiciones especificadas en cada ficha.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Comparativa: totales separados

\[
u_{c,APNA}=2.479\ \mathrm{ppb};\qquad
u_{c,42i}=1.890\ \mathrm{ppb};\qquad
u_{c,T200}=1.603\ \mathrm{ppb}.
\]

Son presupuestos separados: cuatro filas de analizador más el certificado común supuesto (cinco filas en total).

::: notes
**Discurso:** Al combinar por separado las cuatro filas del analizador y el certificado común supuesto, obtenemos 2,479 ppb para APNA, 1,890 para Thermo 42i y 1,603 para T200. Sus incertidumbres expandidas son, respectivamente, 4,957, 3,78 y 3,21 ppb; las relativas, 4,96, 3,78 y 3,21 por ciento. T200 resulta menor en este ejercicio principalmente por el límite de span más bajo. Son tres presupuestos alternativos, no componentes que debamos sumar entre sí.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Precauciones de la comparativa

APNA y 42i comparten span 1 % FS/día; T200 declara 0.5 % FS/día. LDL es informativo, no una incertidumbre estándar directa; reproducibilidad APNA no equivale a ruido RMS.

::: notes
**Discurso:** Antes de cerrar la comparación, conserven tres cautelas. APNA y 42i aparecen con span de uno por ciento de escala completa por día, mientras que T200 declara medio por ciento por día. El manual APNA también indica dos por ciento de escala completa por semana bajo una condición de cambio de temperatura ambiente dentro de cinco grados. El LDL no se convierte directamente en incertidumbre estándar, y la reproducibilidad de APNA no equivale al ruido RMS. Tampoco sumamos fichas entre sí ni mezclamos O₃ con NOx.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §5.
:::

## Criterio de una respuesta completa

Debe presentar conversiones y siete filas con PDF, divisor, $u_i$, $u_i^2$ y $p_i$; obtener $u_c\approx1.98$, $U\approx4.0$ y $W\approx4.0\%$; además, auditar supuestos, cobertura, reemplazos y dependencia con el nivel.

::: notes
**Discurso:** Al evaluar una respuesta completa, verifico primero que estén las siete filas con distribución, divisor, incertidumbre estándar, varianza y participación. Después compruebo los resultados: $u_c$ cercano a 1,98 ppb, $U$ cercano a 4,0 ppb y $W$ cercano a 4,0 por ciento. La parte metrológica no termina en los números: también espero la auditoría de supuestos, el diagrama de cobertura, reemplazos concretos y una explicación de cómo cambia la dominancia con el nivel. La deriva de span debe distinguir lectura de FS y 24 horas del periodo de referencia.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §4.
:::

## Criterio de una respuesta parcial

Es parcial si la combinación es correcta, pero omite participaciones, la auditoría de H₂O/convertidor o confunde FS con lectura.

::: notes
**Discurso:** Considero parcial una solución que combine correctamente las incertidumbres, pero deje fuera participaciones importantes, no audite H₂O o el convertidor, o confunda escala completa con lectura. También revisaré si propone reemplazos que cubren los mismos efectos y si evita el doble conteo. Esta categoría reconoce que el cálculo puede estar bien encaminado, aunque todavía falte conectar el resultado con la evidencia y el mensurando real.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §4.
:::

## Criterio de una respuesta incorrecta

Es incorrecta si suma linealmente, omite $\sqrt3$ en límites, cambia lectura por FS sin justificar, presenta la deriva como verificada, suma equipos o atribuye H₂O/convertidor al manual local.

::: notes
**Discurso:** Marco como incorrecta una solución que sume linealmente las incertidumbres estándar, no aplique raíz de tres a límites rectangulares, cambie sin justificar la base de lectura por escala completa o presente como verificada la deriva supuesta. También es un error sumar fichas de equipos entre sí o atribuir las cifras de humedad y convertidor al manual local. Estos criterios nos ayudan a localizar fallos de modelo, conversión y trazabilidad, no solo errores aritméticos.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §4.
:::

## Notas para la evaluación

- Exigir que cada porcentaje declare base y periodo.
- La contribución mayor no es necesariamente la mejor sustentada.
- Aceptar redondeos si $\sum u_i^2\approx3.92$ y los resultados coinciden.
- No tratar LDL como $u$ directa.

::: notes
**Discurso:** En la revisión de las respuestas, pidan que todo porcentaje indique su base y su periodo. Recuerden que la contribución mayor no tiene por qué ser la mejor sustentada. Acepten redondeos razonables si la suma de varianzas está cerca de 3,92 ppb cuadrados y los resultados finales coinciden. Por último, no acepten el LDL como incertidumbre estándar directa. Con estas comprobaciones pueden separar una respuesta numéricamente consistente de otra que además sea metrológicamente defendible.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §6, notas para instructor.
:::

## Síntesis

- Definir el mensurando y convertir cada entrada según su distribución.
- Sumar varianzas: $3.9167\ \mathrm{ppb^2}$; obtener $u_c=1.98\ \mathrm{ppb}$.
- Expandir: $U(k=2)=4.0\ \mathrm{ppb}$ y $W=4.0\%$ a 100 nmol/mol.
- Ordenar contribuciones, auditar supuestos y reemplazarlos con evidencia sin doble conteo.

::: notes
**Discurso:** Para cerrar, recorramos la cadena completa. Definimos el mensurando y las hipótesis; convertimos ruido, límites rectangulares y certificado a incertidumbres estándar; propagamos y sumamos las siete varianzas para obtener 3,9167 ppb cuadrados; extraemos la raíz y llegamos a $u_c=1,98$ ppb. Con factor dos reportamos $U=4,0$ ppb y, a 100 nmol/mol, $W=4,0$ por ciento. El ranking orienta, pero la auditoría revela qué supuestos necesitan evidencia. Reemplazamos esas filas con mediciones y documentos pertinentes, cuidando la cobertura y evitando doble conteo. Ese es el paso del resultado reproducible al presupuesto defendible.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §§1–8.
:::

## Mensaje de cierre

El presupuesto reproducible entrega un número; solo la trazabilidad, las condiciones y la cobertura de cada entrada permiten defenderlo como incertidumbre del sistema NOx real.

::: notes
**Discurso:** La idea final es sencilla: un cálculo reproducible nos entrega un número, pero solo podemos defenderlo como incertidumbre del sistema NOx real cuando cada entrada tiene trazabilidad, condiciones compatibles y cobertura adecuada. En este ejercicio aprendimos a mantener separadas esas dos tareas: primero resolvimos sin corregir los datos y después identificamos cómo sustituir los supuestos. Con esa disciplina, el presupuesto deja de ser solo una operación matemática y se convierte en una descripción verificable del proceso de medición.
Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §§5–6.
:::
