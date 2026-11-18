# M8 — Método de Monte Carlo y validación del marco GUM — material integrado

> Documento autocontenido: ficha y objetivos, páginas en orden, material técnico pertinente del handout, actividad y solucionario.

## 1. Ficha y objetivos

### 1. Ficha

- **Carácter:** **módulo opcional / material avanzado**.
- **Módulo:** M8 — Método de Monte Carlo y validación del marco GUM.
- **Duración adicional:** 30 min, fuera de jornada nominal de 9 h y del recorrido obligatorio de 462 min.
- **Posición:** último módulo del paquete, posterior al taller integrador M7 que cierra recorrido obligatorio.
- **Prerrequisitos:** reconocer mensurando, modelo de medición, magnitudes de entrada, incertidumbre estándar, coeficientes de sensibilidad, distribuciones normal, rectangular y triangular, incertidumbre expandida e intervalo de cobertura.
- **Materiales:** computador con R base; proyector o pantalla compartida; archivo `cursov2/scripts/demo_mcm_beer_lambert.R`; imagen `cursov2/scripts/demo_mcm_pdf_salida.png`; handout, §§5–6; pizarra o diapositiva para anotar los dos intervalos y la tolerancia.
- **Modalidad:** material avanzado opcional, desarrollado como exposición dialogada y demostración del facilitador de 10 min. No hay ejercicio individual ni instalación de software por parte de las personas participantes.
- **Idea fuerza:** Monte Carlo no sustituye el juicio metrológico: propaga numéricamente las distribuciones y dependencias asignadas al modelo, y permite comprobar si una aproximación coincide con esa propagación a la resolución requerida.

Fuente introductoria complementaria: Eurachem/CITAC QUAM 2012, App. E.3, pp. editoriales 108–114. Referencias técnicas principales permanecen JCGM 101 y JCGM 102.

**Advertencia QUAM:** MCM propaga modelo y distribuciones asignadas; no corrige omisiones, doble conteo, mensurando incompleto ni evidencia inadecuada.

La sesión usa una sola magnitud de salida para mostrar la lógica con claridad. JCGM 102:2011 extiende el método a cualquier número de magnitudes de salida, pero sus principios de muestreo, evaluación repetida, estabilidad y comparación sirven como marco verificable para la demostración escalar. Todo contraste debe conservar el mismo modelo, las mismas estimaciones, las mismas distribuciones, las mismas dependencias y la misma probabilidad de cobertura. Si los supuestos cambian entre cálculos, no se están validando métodos: se están comparando evaluaciones diferentes.


### 2. Objetivos específicos del material avanzado opcional

Si se desarrolla este módulo opcional, al finalizar la demostración del facilitador la persona participante podrá:

1. **Describir** en seis pasos el procedimiento de propagación mediante Monte Carlo, desde la asignación de distribuciones de entrada hasta la obtención de una estimación, una incertidumbre estándar y un intervalo de cobertura.
2. **Distinguir** la incertidumbre metrológica de la salida del error numérico de simulación y explicar por qué un número fijo de ensayos no garantiza por sí solo una tolerancia determinada.
3. **Interpretar** la tolerancia numérica \(\delta=0.05\) como media unidad en la última posición decimal elegida, sin tratarla como una nueva componente de incertidumbre ni como un límite instrumental.
4. **Comparar** los extremos de los intervalos obtenidos mediante el marco GUM y Monte Carlo y aplicar el criterio de concordancia definido para la demostración.
5. **Explicar** por qué el veredicto **VALIDACIÓN NO SATISFACTORIA** es un resultado intencional y específico del caso, no un error del programa ni una prueba de superioridad universal de Monte Carlo.


## 2. Páginas del módulo

## M8 — Página 01 — 0:00–0:03 — Apertura y propósito (3 min; acumulado: 3 min).

- **Sesión:** M8
- **Fuente:** [`modulos/M8_opcional_monte_carlo.md`](../modulos/M8_opcional_monte_carlo.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

**0:00–0:03 — Apertura y propósito (3 min; acumulado: 3 min).**

Comenzar con esta pregunta: “Si una simulación contiene dos millones de evaluaciones, ¿eso garantiza que representa adecuadamente la medición?”. Recoger dos o tres respuestas y cerrar con una afirmación dictable: “Una gran cantidad de evaluaciones puede reducir el error numérico, pero no corrige un mensurando mal definido, un modelo incompleto, una distribución injustificada ni una dependencia omitida”.

Presentar tres métodos complementarios descritos por QUAM cap. 8 y App. E: derivadas analíticas, hoja de cálculo por perturbación y Monte Carlo. Derivadas ofrecen propagación eficiente cuando aproximación local es adecuada; perturbación comprueba sensibilidades sin derivación simbólica; MCM representa numéricamente distribución de salida. No existe jerarquía universal: elección depende de modelo, PDFs, dependencias, cobertura y propósito.


## M8 — Página 02 — 0:03–0:08 — Procedimiento de propagación (5 min; acumulado: 8 min).

- **Sesión:** M8
- **Fuente:** [`modulos/M8_opcional_monte_carlo.md`](../modulos/M8_opcional_monte_carlo.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

**0:03–0:08 — Procedimiento de propagación (5 min; acumulado: 8 min).**

Dictar el procedimiento en seis pasos. Primero, definir la magnitud de salida y el modelo de medición. Segundo, asignar distribuciones a las magnitudes de entrada y representar sus dependencias mediante una distribución conjunta cuando corresponda. Tercero, generar un conjunto de valores de entrada compatible con esa información. Cuarto, evaluar el modelo con el conjunto generado. Quinto, repetir la generación y la evaluación hasta alcanzar estabilidad numérica suficiente. Sexto, resumir la distribución de salida mediante una estimación, una incertidumbre estándar y un intervalo o una región de cobertura.

**Elemento técnico incorporado en este punto:**

##### Elemento técnico del handout — §5.1
##### 5.1 Cuándo usar MCM

El MCM propaga las PDFs completas a través del modelo. Resulta preferible cuando:

- el modelo es fuertemente no lineal en la región de incertidumbre;
- las PDFs de entrada o de salida son asimétricas;
- existen límites físicos o truncamientos importantes;
- las incertidumbres son grandes respecto a la escala de no linealidad;
- las derivadas son difíciles de calcular, discontinuas o numéricamente inestables;
- se necesita un intervalo de cobertura no simétrico.

El MCM no es metrológicamente superior por definición. El GUF es válido y eficiente en la mayoría de los casos lineales o aproximadamente lineales, con incertidumbres moderadas y una salida aproximadamente normal o t. La elección depende de la aptitud para el propósito y de la validación.

##### Elemento técnico del handout — §5.2
##### 5.2 Procedimiento general

1. Definir el modelo \(Y=f(\mathbf X)\).
2. Asignar la PDF conjunta de las entradas, incluidas sus dependencias.
3. Generar un vector \(\mathbf x_r\) de entradas para cada ensayo \(r\).
4. Evaluar \(y_r=f(\mathbf x_r)\).
5. Repetir el proceso hasta alcanzar la estabilidad numérica requerida.
6. Ordenar \(y_r\) para representar la función de distribución de la salida.
7. Calcular la estimación, la incertidumbre estándar y el intervalo de cobertura.

Para \(M\) valores, la estimación de la salida y la varianza de la PDF de salida son

\[
\hat y=\frac{1}{M}\sum_{r=1}^{M}y_r,
\]

\[
u^2(y)=s_y^2=\frac{1}{M-1}
\sum_{r=1}^{M}(y_r-\hat y)^2.
\]

Esta segunda expresión estima la incertidumbre metrológica asociada a la distribución de salida; no es la incertidumbre numérica de la media de Monte Carlo. Para ensayos independientes, el error estándar numérico de \(\hat y\) es aproximadamente \(s_y/\sqrt M\). Las estadísticas de los extremos requieren una evaluación propia, normalmente por bloques dentro del procedimiento adaptativo. La forma centrada de la varianza debe preferirse a la diferencia entre la media de los cuadrados y el cuadrado de la media, que puede sufrir cancelación numérica.

##### Elemento técnico del handout — §5.3
##### 5.3 Muestreo de PDFs

El muestreo debe corresponder a las distribuciones asignadas. JCGM 101 gobierna el caso de una salida; JCGM 102 extiende la propagación a múltiples salidas y conserva las covarianzas entre ellas. El desarrollo de regiones multivariantes queda fuera del alcance de este handout:

- rectangular: transformación lineal de \(U\sim R(0,1)\);
- normal: generador normal validado de biblioteca científica;
- t: \(Z/\sqrt{W/\nu}\), con \(Z\sim N(0,1)\), \(W\sim\chi^2(\nu)\) independientes;
- arcoseno: transformación trigonométrica equivalente;
- distribuciones empíricas: remuestreo o inversión de la CDF, si esta representa la información disponible;
- entradas normales correlacionadas: factorización de Cholesky u otro método matricial estable a partir de una matriz de covarianza válida.

Puede usarse cualquier generador de números pseudoaleatorios validado, con periodo, calidad y reproducibilidad adecuados. Deben registrarse software, versión, algoritmo relevante y, cuando la reproducibilidad lo requiera, la semilla. La calidad del modelo y de las PDFs suele importar más que la elección entre generadores modernos validados.

JCGM 102:2011, §7.1.2, sitúa el núcleo del método en las extracciones repetidas de las distribuciones de entrada, o de su distribución conjunta, y en la evaluación de la magnitud de salida. El procedimiento paso a paso se presenta en §7.1.7. Para valores simulados \(y_1,\ldots,y_M\), la media aproxima la esperanza de la salida y la desviación estándar aproxima la incertidumbre estándar asociada a su distribución. Esta desviación caracteriza la dispersión atribuida al mensurando; no es el error numérico de la media simulada.

Explicar también los intervalos. Un intervalo de colas iguales deja la misma probabilidad a cada lado. Un intervalo más corto busca, entre los intervalos que contienen la probabilidad estipulada, el de menor anchura. Ante una salida asimétrica, ambos pueden diferir. Por eso el informe debe declarar la probabilidad y el método de construcción del intervalo.


## M8 — Página 03 — 0:08–0:13 — Número de ensayos, estabilidad y tolerancia (5 min; acumulado: 13 min).

- **Sesión:** M8
- **Fuente:** [`modulos/M8_opcional_monte_carlo.md`](../modulos/M8_opcional_monte_carlo.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

**0:08–0:13 — Número de ensayos, estabilidad y tolerancia (5 min; acumulado: 13 min).**

JCGM 102:2011, §§7.2.1–7.2.2, advierte que un número de ensayos fijado de antemano no garantiza resultados con una tolerancia prescrita. La cantidad necesaria depende de la forma de la distribución de salida, de la probabilidad de cobertura y del carácter aleatorio del cálculo. Por esa razón, §7.8 desarrolla un procedimiento adaptativo.

La tolerancia se vincula con las cifras significativas consideradas útiles. JCGM 102:2011, §7.8.2.1, define la tolerancia numérica como media unidad en la última posición decimal significativa seleccionada. Si el resultado se examina a una décima de la unidad de salida, media unidad en esa posición es \(\delta=0.05\). Frase dictable: “Delta no es una incertidumbre adicional ni un criterio de aceptación del instrumento; es la resolución con la que se juzgan la estabilidad del cálculo y la concordancia entre resultados”.

**Elemento técnico incorporado en este punto:**

##### Elemento técnico del handout — §5.4
##### 5.4 Procedimiento adaptativo

El número de ensayos no debe fijarse como un requisito universal. JCGM 101 describe un procedimiento adaptativo para alcanzar la tolerancia numérica asociada a las cifras significativas requeridas.

Un esquema práctico es el siguiente:

1. Elegir la probabilidad de cobertura \(p\) y la tolerancia numérica \(\delta\).
2. Ejecutar secuencias o bloques de tamaño suficiente para estimar estabilidad de \(y\), \(u(y)\) y extremos del intervalo.
3. Tras cada conjunto de bloques, calcular dispersión de estimaciones obtenidas entre bloques.
4. Exigir que la incertidumbre numérica de cada magnitud informada sea menor que \(\delta\); el criterio habitual del procedimiento adaptativo usa dos veces la desviación estándar asociada a cada estimación.
5. Aumentar el número de ensayos y repetir el proceso hasta cumplir el criterio simultáneamente para la estimación, la incertidumbre estándar y ambos extremos.

La tolerancia \(\delta\) se liga a la resolución con la que se informará la incertidumbre. Si \(u(y)=0.37\) nmol/mol se informará con dos cifras significativas, la última cifra ocupa las centésimas; una tolerancia numérica del orden de media unidad en la última posición, 0.005 nmol/mol, es razonable. La definición exacta debe seguir el procedimiento de JCGM 101 y la política de redondeo.

La ventaja adaptativa consiste en que usa los ensayos necesarios para el problema. Las distribuciones regulares pueden estabilizarse con menos ensayos; las colas, los cuantiles extremos o los intervalos cortos pueden requerir más. El resultado debe mostrar que el error numérico de la simulación es despreciable frente a la incertidumbre metrológica.

##### Elemento técnico del handout — §5.5
##### 5.5 Intervalos de cobertura

Con los valores ordenados

\[
y_{(1)}\le y_{(2)}\le\cdots\le y_{(M)},
\]

el intervalo probabilísticamente simétrico usa cuantiles de colas iguales, aproximadamente \((1-p)/2\) y \((1+p)/2\).

El intervalo de cobertura más corto selecciona, entre todos los intervalos que contienen una fracción \(p\), aquel que tiene la menor anchura. Si \(q\approx pM\), se buscan índices \(r\) que minimicen

\[
y_{(r+q)}-y_{(r)}.
\]

Para una distribución simétrica y unimodal, ambos intervalos suelen ser parecidos. Para una distribución sesgada, el intervalo más corto puede ser claramente asimétrico respecto a la media. El tipo de intervalo debe declararse; los extremos sin un método especificado son ambiguos.

El intervalo más corto no siempre es único, especialmente con distribuciones multimodales o discretas. En tales casos deben informarse el criterio y las limitaciones, y puede ser más útil presentar los cuantiles o la representación completa.

---

El script trabaja en bloques de 50 000 ensayos. Después de varios bloques calcula la dispersión de la media, la desviación estándar y los extremos del intervalo. Declara estabilidad cuando dos veces cada dispersión es menor o igual que \(\delta\). La lógica corresponde al uso de aplicaciones sucesivas y pruebas de estabilidad de JCGM 102:2011, §7.8.3, pasos g) a n), adaptada aquí a una salida y al control directo de los extremos. Destacar que la media puede parecer estable antes que los límites de cobertura; detenerse solo al estabilizar la media sería insuficiente.


## M8 — Página 04 — 0:13–0:23 — Demostración en vivo (10 min; acumulado: 23 min).

- **Sesión:** M8
- **Fuente:** [`modulos/M8_opcional_monte_carlo.md`](../modulos/M8_opcional_monte_carlo.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

**0:13–0:23 — Demostración en vivo (10 min; acumulado: 23 min).**

Proyectar y ejecutar `Rscript cursov2/scripts/demo_mcm_beer_lambert.R`. Durante los primeros 2 min, mostrar el modelo no lineal y las cinco entradas: coeficiente de absorción con distribución normal; longitud, temperatura y presión con distribuciones rectangulares; cociente de intensidades con distribución triangular simétrica. Preguntar cuál entrada domina el presupuesto. Se espera identificar el cociente de intensidades, cuya contribución estándar es cercana a 0.707 unidades de salida, seguido por el coeficiente de absorción, con aproximadamente 0.310.

Antes de ejecutar, preguntar: “Si misma simulación usa PDF injustificada u omite correlación, ¿más ensayos arreglan evaluación?”. Respuesta: no; solo estabilizan propagación del supuesto equivocado.

Durante los minutos 2–4, mostrar el cálculo mediante la ley de propagación: valor nominal 100.000000; incertidumbre estándar combinada aproximada 0.789731; incertidumbre expandida aproximada 1.579462 con factor 2; intervalo aproximado [98.420538, 101.579462]. Preguntar si el factor 2 garantiza, por definición, el mismo intervalo que la propagación empírica de 95 %. La respuesta esperada es “no; la concordancia debe comprobarse para este caso”.

Durante los minutos 4–7, dejar avanzar el procedimiento por bloques. La semilla fija permite reproducir la secuencia. La ejecución verificada alcanza estabilidad en el bloque 37, con 1 850 000 ensayos. La media esperada es 100.000934; la desviación estándar, 0.789424; y el intervalo de cobertura más corto de 95 %, [98.492630, 101.520573]. Aclarar que los últimos dígitos pertenecen a esta ejecución reproducible, no son constantes universales.

Durante los minutos 7–9, comparar extremos. La diferencia inferior es aproximadamente 0.072092 y la superior 0.058889. Ambas superan \(\delta=0.05\). Antes de mostrar el veredicto, preguntar: “Si las incertidumbres estándar son casi iguales, ¿la validación será necesariamente satisfactoria?”. La respuesta es “no”, porque el criterio examina la cobertura y no solamente una medida global de dispersión.

Durante los minutos 9 y 10, mostrar la gráfica y revelar **VALIDACIÓN NO SATISFACTORIA**. Explicar que la simulación sí se estabilizó, el programa terminó y la salida fue producida correctamente. El resultado es intencional: la concordancia estipulada no se alcanzó a la resolución seleccionada.


## M8 — Página 05 — 0:23–0:26 — Interpretación metrológica (3 min; acumulado: 26 min).

- **Sesión:** M8
- **Fuente:** [`modulos/M8_opcional_monte_carlo.md`](../modulos/M8_opcional_monte_carlo.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

**0:23–0:26 — Interpretación metrológica (3 min; acumulado: 26 min).**

JCGM 102:2011, §8.1, recomienda comparar el marco GUM y Monte Carlo cuando existan dudas acerca de las condiciones de aplicación de la aproximación. El objetivo de §8.3 es determinar si los resultados concuerdan dentro de tolerancias numéricas estipuladas. La nota 1 de §8.3 limita la validación a la probabilidad y a la región de cobertura especificadas; la nota 2 permite formular la prueba mediante los parámetros que definen otro tipo de región. Para esta salida escalar, los parámetros comparados son los extremos del intervalo.

**Elemento técnico incorporado en este punto:**

##### Elemento técnico del handout — §6.1
##### 6.1 Propósito

La validación determina si la aproximación GUF produce un intervalo indistinguible, a la resolución requerida, del obtenido por propagación de distribuciones. No busca declarar un ganador universal.

La aplicación correcta usa el mismo modelo, las mismas estimaciones, incertidumbres, PDFs y correlaciones. Comparar presupuestos diferentes no valida el método; solo compara los supuestos.

##### Elemento técnico del handout — §6.2
##### 6.2 Procedimiento

1. Aplicar GUF y obtener estimación \(y_{GUF}\), incertidumbre \(u_{GUF}\), grados efectivos y cobertura de probabilidad \(p\).
2. Formar el intervalo GUF \([y_{GUF}-U_p,\ y_{GUF}+U_p]\), o la aproximación correspondiente.
3. Aplicar un MCM estabilizado con la misma \(p\), obteniendo \([y_{low},y_{high}]\).
4. Definir la tolerancia numérica \(\delta\) según las cifras significativas de la incertidumbre informada.
5. Calcular

\[
d_{low}=\left|(y_{GUF}-U_p)-y_{low}\right|,
\]

\[
d_{high}=\left|(y_{GUF}+U_p)-y_{high}\right|.
\]

6. Considerar validado el GUF para la aplicación y la resolución si

\[
d_{low}\le\delta
\quad\text{y}\quad
d_{high}\le\delta.
\]

Si alguna diferencia excede \(\delta\), GUF no queda validado para ese modelo, esa información y ese criterio de informe. Entonces se informa el resultado del MCM o se mejora la aproximación, por ejemplo con términos de orden superior.

##### Elemento técnico del handout — §6.3
##### 6.3 Interpretación

La validación es específica. Un cambio de concentración, de amplitud de las incertidumbres, de calibración, de PDF o de régimen operativo puede alterar la no linealidad. Para Beer–Lambert, el comportamiento cerca de la transmitancia unitaria puede diferir del observado a una mayor absorción. Conviene validar en puntos que cubran el intervalo de uso, no solo en el punto medio.

Una diferencia pequeña entre las incertidumbres estándar no garantiza la igualdad de los intervalos. El MCM puede mostrar un sesgo de salida y asimetría aunque la desviación estándar sea similar. Por eso, la validación usa los extremos de cobertura.

---

Alerta QUAM App. F, pp. editoriales 121–125: cerca de cero pueden aparecer distribuciones truncadas o asimétricas, intervalos simétricos físicamente problemáticos e incertidumbre relativa alta. Detección, cuantificación, estimación y decisión no son equivalentes.

Como 0.072 y 0.059 son mayores que 0.05, la validación es no satisfactoria. Esto significa que, para este modelo, estas distribuciones, esta probabilidad, este tipo de intervalo y esta resolución, la aproximación comparada no reproduce los límites obtenidos mediante Monte Carlo. Puede informarse el resultado de Monte Carlo o estudiarse una aproximación mejorada. No debe extrapolarse la conclusión a otros niveles, amplitudes de incertidumbre o regímenes de operación.


## M8 — Página 06 — 0:26–0:30 — Síntesis y enlace (4 min; acumulado: 30 min).

- **Sesión:** M8
- **Fuente:** [`modulos/M8_opcional_monte_carlo.md`](../modulos/M8_opcional_monte_carlo.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

**0:26–0:30 — Síntesis y enlace (4 min; acumulado: 30 min).**

Aclarar dos controles distintos: comparación GUF–MCM comprueba propagación bajo supuestos compartidos; contraste del presupuesto con QC, verificaciones o intercomparaciones comprueba suficiencia empírica. Uno no sustituye otro.

Pedir al grupo que complete oralmente tres frases: “Monte Carlo propaga…”, “Delta representa…” y “Validación no satisfactoria significa…”. Respuestas esperadas: distribuciones completas mediante evaluaciones repetidas; una tolerancia asociada a la resolución numérica; y falta de concordancia bajo condiciones estipuladas, no fallo informático. Concluir que estabilidad numérica y validación son pruebas distintas.

**Referencias verificadas:** JCGM 102:2011, *Evaluation of measurement data — Supplement 2 to the “Guide to the expression of uncertainty in measurement” — Extension to any number of output quantities*, primera edición, 2011, también ISO/IEC Guide 98-3:2008/Suppl.2:2011: §§7.1.2 y 7.1.7, fundamento y procedimiento; §§7.2.1–7.2.2, número de ensayos; §7.8.2.1, tolerancia; §7.8.3, procedimiento adaptativo; §§8.1–8.3, validación. JCGM 101:2008 es la referencia para una sola salida; JCGM 102:2011 remite a su procedimiento escalar en §7.8.3, nota 3. Complementan estas fuentes `cursov2/handout/handout_teorico_gum_o3.md`, §§5–6, y `cursov2/scripts/demo_mcm_beer_lambert.R`.


#### 3. Elementos técnicos del handout

### 5. Propagación mediante método de Monte Carlo

#### 5.1 Cuándo usar MCM

El MCM propaga las PDFs completas a través del modelo. Resulta preferible cuando:

- el modelo es fuertemente no lineal en la región de incertidumbre;
- las PDFs de entrada o de salida son asimétricas;
- existen límites físicos o truncamientos importantes;
- las incertidumbres son grandes respecto a la escala de no linealidad;
- las derivadas son difíciles de calcular, discontinuas o numéricamente inestables;
- se necesita un intervalo de cobertura no simétrico.

El MCM no es metrológicamente superior por definición. El GUF es válido y eficiente en la mayoría de los casos lineales o aproximadamente lineales, con incertidumbres moderadas y una salida aproximadamente normal o t. La elección depende de la aptitud para el propósito y de la validación.

#### 5.2 Procedimiento general

1. Definir el modelo \(Y=f(\mathbf X)\).
2. Asignar la PDF conjunta de las entradas, incluidas sus dependencias.
3. Generar un vector \(\mathbf x_r\) de entradas para cada ensayo \(r\).
4. Evaluar \(y_r=f(\mathbf x_r)\).
5. Repetir el proceso hasta alcanzar la estabilidad numérica requerida.
6. Ordenar \(y_r\) para representar la función de distribución de la salida.
7. Calcular la estimación, la incertidumbre estándar y el intervalo de cobertura.

Para \(M\) valores, la estimación de la salida y la varianza de la PDF de salida son

\[
\hat y=\frac{1}{M}\sum_{r=1}^{M}y_r,
\]

\[
u^2(y)=s_y^2=\frac{1}{M-1}
\sum_{r=1}^{M}(y_r-\hat y)^2.
\]

Esta segunda expresión estima la incertidumbre metrológica asociada a la distribución de salida; no es la incertidumbre numérica de la media de Monte Carlo. Para ensayos independientes, el error estándar numérico de \(\hat y\) es aproximadamente \(s_y/\sqrt M\). Las estadísticas de los extremos requieren una evaluación propia, normalmente por bloques dentro del procedimiento adaptativo. La forma centrada de la varianza debe preferirse a la diferencia entre la media de los cuadrados y el cuadrado de la media, que puede sufrir cancelación numérica.

#### 5.3 Muestreo de PDFs

El muestreo debe corresponder a las distribuciones asignadas. JCGM 101 gobierna el caso de una salida; JCGM 102 extiende la propagación a múltiples salidas y conserva las covarianzas entre ellas. El desarrollo de regiones multivariantes queda fuera del alcance de este handout:

- rectangular: transformación lineal de \(U\sim R(0,1)\);
- normal: generador normal validado de biblioteca científica;
- t: \(Z/\sqrt{W/\nu}\), con \(Z\sim N(0,1)\), \(W\sim\chi^2(\nu)\) independientes;
- arcoseno: transformación trigonométrica equivalente;
- distribuciones empíricas: remuestreo o inversión de la CDF, si esta representa la información disponible;
- entradas normales correlacionadas: factorización de Cholesky u otro método matricial estable a partir de una matriz de covarianza válida.

Puede usarse cualquier generador de números pseudoaleatorios validado, con periodo, calidad y reproducibilidad adecuados. Deben registrarse software, versión, algoritmo relevante y, cuando la reproducibilidad lo requiera, la semilla. La calidad del modelo y de las PDFs suele importar más que la elección entre generadores modernos validados.

#### 5.4 Procedimiento adaptativo

El número de ensayos no debe fijarse como un requisito universal. JCGM 101 describe un procedimiento adaptativo para alcanzar la tolerancia numérica asociada a las cifras significativas requeridas.

Un esquema práctico es el siguiente:

1. Elegir la probabilidad de cobertura \(p\) y la tolerancia numérica \(\delta\).
2. Ejecutar secuencias o bloques de tamaño suficiente para estimar estabilidad de \(y\), \(u(y)\) y extremos del intervalo.
3. Tras cada conjunto de bloques, calcular dispersión de estimaciones obtenidas entre bloques.
4. Exigir que la incertidumbre numérica de cada magnitud informada sea menor que \(\delta\); el criterio habitual del procedimiento adaptativo usa dos veces la desviación estándar asociada a cada estimación.
5. Aumentar el número de ensayos y repetir el proceso hasta cumplir el criterio simultáneamente para la estimación, la incertidumbre estándar y ambos extremos.

La tolerancia \(\delta\) se liga a la resolución con la que se informará la incertidumbre. Si \(u(y)=0.37\) nmol/mol se informará con dos cifras significativas, la última cifra ocupa las centésimas; una tolerancia numérica del orden de media unidad en la última posición, 0.005 nmol/mol, es razonable. La definición exacta debe seguir el procedimiento de JCGM 101 y la política de redondeo.

La ventaja adaptativa consiste en que usa los ensayos necesarios para el problema. Las distribuciones regulares pueden estabilizarse con menos ensayos; las colas, los cuantiles extremos o los intervalos cortos pueden requerir más. El resultado debe mostrar que el error numérico de la simulación es despreciable frente a la incertidumbre metrológica.

#### 5.5 Intervalos de cobertura

Con los valores ordenados

\[
y_{(1)}\le y_{(2)}\le\cdots\le y_{(M)},
\]

el intervalo probabilísticamente simétrico usa cuantiles de colas iguales, aproximadamente \((1-p)/2\) y \((1+p)/2\).

El intervalo de cobertura más corto selecciona, entre todos los intervalos que contienen una fracción \(p\), aquel que tiene la menor anchura. Si \(q\approx pM\), se buscan índices \(r\) que minimicen

\[
y_{(r+q)}-y_{(r)}.
\]

Para una distribución simétrica y unimodal, ambos intervalos suelen ser parecidos. Para una distribución sesgada, el intervalo más corto puede ser claramente asimétrico respecto a la media. El tipo de intervalo debe declararse; los extremos sin un método especificado son ambiguos.

El intervalo más corto no siempre es único, especialmente con distribuciones multimodales o discretas. En tales casos deben informarse el criterio y las limitaciones, y puede ser más útil presentar los cuantiles o la representación completa.

---


### 6. Validación GUF–MCM mediante tolerancia \(\delta\)

#### 6.1 Propósito

La validación determina si la aproximación GUF produce un intervalo indistinguible, a la resolución requerida, del obtenido por propagación de distribuciones. No busca declarar un ganador universal.

La aplicación correcta usa el mismo modelo, las mismas estimaciones, incertidumbres, PDFs y correlaciones. Comparar presupuestos diferentes no valida el método; solo compara los supuestos.

#### 6.2 Procedimiento

1. Aplicar GUF y obtener estimación \(y_{GUF}\), incertidumbre \(u_{GUF}\), grados efectivos y cobertura de probabilidad \(p\).
2. Formar el intervalo GUF \([y_{GUF}-U_p,\ y_{GUF}+U_p]\), o la aproximación correspondiente.
3. Aplicar un MCM estabilizado con la misma \(p\), obteniendo \([y_{low},y_{high}]\).
4. Definir la tolerancia numérica \(\delta\) según las cifras significativas de la incertidumbre informada.
5. Calcular

\[
d_{low}=\left|(y_{GUF}-U_p)-y_{low}\right|,
\]

\[
d_{high}=\left|(y_{GUF}+U_p)-y_{high}\right|.
\]

6. Considerar validado el GUF para la aplicación y la resolución si

\[
d_{low}\le\delta
\quad\text{y}\quad
d_{high}\le\delta.
\]

Si alguna diferencia excede \(\delta\), GUF no queda validado para ese modelo, esa información y ese criterio de informe. Entonces se informa el resultado del MCM o se mejora la aproximación, por ejemplo con términos de orden superior.

#### 6.3 Interpretación

La validación es específica. Un cambio de concentración, de amplitud de las incertidumbres, de calibración, de PDF o de régimen operativo puede alterar la no linealidad. Para Beer–Lambert, el comportamiento cerca de la transmitancia unitaria puede diferir del observado a una mayor absorción. Conviene validar en puntos que cubran el intervalo de uso, no solo en el punto medio.

Una diferencia pequeña entre las incertidumbres estándar no garantiza la igualdad de los intervalos. El MCM puede mostrar un sesgo de salida y asimetría aunque la desviación estándar sea similar. Por eso, la validación usa los extremos de cobertura.

---
## 4. Ejercicio / actividad

### 4. Demostración opcional del facilitador

**Tipo:** demostración en vivo guiada; no es un ejercicio individual.

**Duración:** 10 min, integrada en el bloque 0:13–0:23 de la sección 3.

**Enunciado listo para presentar:** “Observaremos dos propagaciones de la misma información de entrada a través del mismo modelo. Antes de cada salida, anticipen qué resultado esperan y justifiquen su respuesta. Al final decidiremos si los límites de cobertura concuerdan dentro de \(\delta=0.05\), sin convertir la comparación en una clasificación universal de métodos”.

**Datos y archivo:** usar `cursov2/scripts/demo_mcm_beer_lambert.R`, sin editarlo. Proyectar las distribuciones de entrada, el presupuesto, la evolución por bloques, los intervalos y el gráfico `cursov2/scripts/demo_mcm_pdf_salida.png`. El facilitador ejecuta; el grupo responde oralmente a las preguntas del bloque de demostración.

**Resultado esperado en una línea:** con diferencias aproximadas de 0.072 y 0.059 frente a \(\delta=0.05\), el veredicto intencional es **VALIDACIÓN NO SATISFACTORIA**, aunque la simulación haya alcanzado estabilidad numérica.


## 5. Solucionario

> Este módulo es material avanzado opcional y no tiene ejercicio individual ni solucionario. La actividad consiste en la demostración guiada del facilitador descrita en la sección anterior.


## 6. Cierre, errores frecuentes y transición

### 5. Errores frecuentes y preguntas típicas

1. **“¿Más ensayos corrigen una distribución de entrada mal elegida?”** No. Más ensayos reducen el error numérico, pero propagan con mayor precisión el supuesto equivocado.
2. **“¿Delta es otra componente del presupuesto?”** No. Es una tolerancia numérica ligada a la posición decimal con la que se juzgan estabilidad y concordancia.
3. **“¿Incertidumbres estándar casi iguales garantizan intervalos iguales?”** No. Dos distribuciones pueden tener dispersión semejante y límites de cobertura diferentes.
4. **“¿VALIDACIÓN NO SATISFACTORIA significa que el script falló?”** No. El script se estabiliza y termina correctamente; el veredicto indica que los resultados comparados no concuerdan dentro de la tolerancia estipulada.
5. **“¿El resultado demuestra que Monte Carlo siempre debe reemplazar al marco GUM?”** No. La conclusión solo vale para el modelo, las entradas, la cobertura, el intervalo y la resolución evaluados.


### 6. Cierre del material avanzado opcional

Monte Carlo aporta una representación numérica de la distribución de salida, mientras el marco GUM conserva su utilidad cuando sus aproximaciones son adecuadas; la validación permite comprobar esa adecuación para un caso definido. El veredicto no satisfactorio de la demostración enseña a separar estabilidad computacional de concordancia metrológica, sin proclamar un ganador universal. Este módulo no añade entregables ni requisitos al curso obligatorio, cerrado previamente con taller integrador M7.

**Enlace con la práctica:** en la práctica de laboratorio (contenido aparte del curso), `practica/E16_mcm_covarianza.md` aplica este mismo procedimiento al modelo diferencial `NO2=(NOx-NO)/η`, usando la covarianza medida en `practica/E03_covarianza_no_nox.md` y la distribución de eficiencia de `practica/E04_gpt_eficiencia_convertidor.md` como entradas reales en lugar del ejemplo Beer–Lambert.

