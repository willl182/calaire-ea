## Módulo 3: conceptos GUM

Evaluar una incertidumbre exige identificar el efecto y su evidencia, decidir el método Tipo A o B, representar la información mediante una distribución, convertirla a incertidumbre estándar, revisar su cobertura y combinarla sin duplicaciones.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §§1–2. Bloque temporal: apertura, incluida en 0–9 min.
:::

## Objetivo 1 — Distinguir Tipo A y Tipo B

Al finalizar podremos distinguir las evaluaciones Tipo A y Tipo B según el método empleado, sin confundir esta clasificación con el comportamiento aleatorio o sistemático de los efectos.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §2, objetivo 1. Bloque temporal: apertura, incluida en 0–9 min.
:::

## Objetivo 2 — Interpretar lectura y media

Al finalizar podremos diferenciar la desviación estándar de una lectura, $s$, de la incertidumbre estándar de una media, $s/\sqrt n$, según el resultado definido y las condiciones de observación.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §2, objetivo 2. Bloque temporal: apertura, incluida en 0–9 min.
:::

## Objetivo 3 — Convertir información a estándar

Al finalizar podremos convertir una desviación estándar o la raíz de la media de los cuadrados (RMS), una incertidumbre expandida y límites de especificación mediante distribuciones normal, rectangular o triangular cuando la información disponible lo justifique.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §2, objetivo 3. Bloque temporal: apertura, incluida en 0–9 min.
:::

## Objetivo 4 — Expresar y combinar contribuciones

Al finalizar podremos expresar cada contribución en la unidad del resultado y combinarlas en cuadratura cuando el modelo y la evidencia permitan adoptar independencia.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §2, objetivo 4. Bloque temporal: apertura, incluida en 0–9 min.
:::

## Objetivo 5 — Detectar doble conteo

Al finalizar podremos reconocer cuándo dos filas representan el mismo efecto o cuándo una cifra global ya cubre otra contribución dentro de un presupuesto de incertidumbre de una medición de ozono.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §2, objetivo 5. Bloque temporal: apertura, incluida en 0–9 min.
:::

## Una secuencia para construir el presupuesto

La ruta del módulo será: identificar efecto y evidencia; decidir Tipo A o Tipo B; asignar una función de densidad de probabilidad (PDF) defendible; convertirla a incertidumbre estándar y a la unidad del resultado; declarar qué cubre cada cifra; depurar duplicados; y combinar cuando la independencia sea razonable.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §§1 y 6. Bloque temporal: apertura, incluida en 0–9 min.
:::

## Sección 3.1 — Tipo A y Tipo B {.separador}

Clasificaremos la evaluación de incertidumbre según la evidencia y el método empleados.

::: notes
Fuente: [Página M3-01](../../paginas/M3_01_3_1_tipo_a_y_tipo_b_0_00_a_0_09_acumulado_0_09_9_min.md). Separador de sección; tiempo incluido en el bloque 0–9 min.
:::

## Tipo A describe un método estadístico

Una evaluación Tipo A obtiene la incertidumbre mediante el análisis estadístico de observaciones pertinentes, como una serie de lecturas de ozono o verificaciones repetidas realizadas bajo condiciones definidas.

::: notes
Fuentes: [Página M3-01](../../paginas/M3_01_3_1_tipo_a_y_tipo_b_0_00_a_0_09_acumulado_0_09_9_min.md) y [handout, §2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 0–9 min.
:::

## Tipo B usa otra información disponible

Una evaluación Tipo B se apoya en información distinta del análisis estadístico de observaciones, como certificados, especificaciones, resolución, datos previos, literatura, experiencia, límites físicos o juicio técnico documentado.

::: notes
Fuentes: [Página M3-01](../../paginas/M3_01_3_1_tipo_a_y_tipo_b_0_00_a_0_09_acumulado_0_09_9_min.md) y [handout, §3.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 0–9 min.
:::

## El tipo no describe el comportamiento

Tipo A no significa aleatorio y Tipo B no significa sistemático: el ruido puede evaluarse con un RMS del fabricante mediante Tipo B, mientras un efecto tratado como corrección puede estudiarse estadísticamente mediante Tipo A.

::: notes
Fuente: [Página M3-01](../../paginas/M3_01_3_1_tipo_a_y_tipo_b_0_00_a_0_09_acumulado_0_09_9_min.md). Bloque temporal: 0–9 min.
:::

## La PDF tampoco determina el tipo

Una distribución normal puede proceder de datos estadísticos o de un certificado, de modo que la forma de la PDF no permite inferir por sí sola si la evaluación fue Tipo A o Tipo B.

::: notes
Fuentes: [Página M3-01](../../paginas/M3_01_3_1_tipo_a_y_tipo_b_0_00_a_0_09_acumulado_0_09_9_min.md) y [Página M3-03](../../paginas/M3_03_3_3_tipo_b_y_pdfs_que_reaparecen_en_el_curso_0_18_a_0_29_acumulado_0_29_11_min.md). Bloque temporal: 0–9 min.
:::

## La evidencia debe ser pertinente

Antes de clasificar una cifra hay que comprobar que su mensurando, intervalo, condiciones y procedimiento coincidan con el uso previsto; elegir una especificación más conservadora no compensa la incompatibilidad de la evidencia.

::: notes
Fuentes: [Página M3-01](../../paginas/M3_01_3_1_tipo_a_y_tipo_b_0_00_a_0_09_acumulado_0_09_9_min.md) y [Módulo 3](../../modulos/M3_conceptos_gum.md), §5, error 9. Bloque temporal: 0–9 min.
:::

## Las fuentes disponibles son diversas

Certificados, validación, estudios colaborativos, control interno, precisión intermedia, comparaciones, experimentos específicos, especificaciones, literatura y modelos físicos pueden aportar evidencia; su utilidad depende de la correspondencia con el mensurando y las condiciones.

::: notes
Fuente: [Página M3-01](../../paginas/M3_01_3_1_tipo_a_y_tipo_b_0_00_a_0_09_acumulado_0_09_9_min.md). Bloque temporal: 0–9 min.
:::

## Una corrección conocida se aplica

La incertidumbre representa dispersión y no reemplaza una corrección: si existe un sesgo significativo y corregible, se corrige el resultado y se conserva en el presupuesto la incertidumbre asociada a esa corrección.

::: notes
Fuentes: [Página M3-01](../../paginas/M3_01_3_1_tipo_a_y_tipo_b_0_00_a_0_09_acumulado_0_09_9_min.md) y [handout, §1.3](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 0–9 min.
:::

## El origen debe quedar documentado

Si la cifra procede del análisis estadístico de observaciones pertinentes se clasifica Tipo A; si procede de otra información se clasifica Tipo B; y si su origen no está claro, se registra la duda y se busca la fuente.

::: notes
Fuente: [Página M3-01](../../paginas/M3_01_3_1_tipo_a_y_tipo_b_0_00_a_0_09_acumulado_0_09_9_min.md). Bloque temporal: 0–9 min.
:::

## Sección 3.2 — Tipo A: lectura y media {.separador}

Distinguiremos la dispersión de las lecturas de la incertidumbre de su media.

::: notes
Fuente: [Página M3-02](../../paginas/M3_02_3_2_tipo_a_que_representan_s_y_s_sqrt_n_0_09_a_0_18_acumulado_0_18_9_min.md). Separador de sección; tiempo incluido en el bloque 9–18 min.
:::

## La media resume las observaciones

Para $n$ observaciones, la media aritmética $\bar{x}=\sum_{j=1}^{n}x_j/n$ estima el valor central de la serie bajo las condiciones en que fue obtenida.

::: notes
Fuentes: [Página M3-02](../../paginas/M3_02_3_2_tipo_a_que_representan_s_y_s_sqrt_n_0_09_a_0_18_acumulado_0_18_9_min.md) y [handout, §2.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 9–18 min.
:::

## La desviación describe la dispersión

La desviación estándar experimental $s(x)=\sqrt{\sum_{j=1}^{n}(x_j-\bar{x})^2/(n-1)}$ cuantifica cuánto se dispersan las observaciones individuales alrededor de su media.

::: notes
Fuentes: [Página M3-02](../../paginas/M3_02_3_2_tipo_a_que_representan_s_y_s_sqrt_n_0_09_a_0_18_acumulado_0_18_9_min.md) y [handout, §2.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 9–18 min.
:::

## El mensurando decide cuál dispersión usar

Si el resultado es una lectura individual futura, $s$ puede representar su componente de repetibilidad; dividirla por $\sqrt n$ cambiaría el resultado modelado y podría subestimar su incertidumbre.

::: notes
Fuente: [Página M3-02](../../paginas/M3_02_3_2_tipo_a_que_representan_s_y_s_sqrt_n_0_09_a_0_18_acumulado_0_18_9_min.md). Bloque temporal: 9–18 min.
:::

## La media tiene su propia incertidumbre

Si el resultado definido es la media de $n$ observaciones estables y aproximadamente independientes, su incertidumbre estándar es $u(\bar{x})=s(x)/\sqrt n$.

::: notes
Fuentes: [Página M3-02](../../paginas/M3_02_3_2_tipo_a_que_representan_s_y_s_sqrt_n_0_09_a_0_18_acumulado_0_18_9_min.md) y [handout, §2.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 9–18 min.
:::

## Dividir por la raíz de n exige dos preguntas

Antes de aplicar $s/\sqrt n$ se debe confirmar que el resultado informado sea realmente el promedio y que las observaciones provengan de una serie estable con información aproximadamente independiente.

::: notes
Fuente: [Página M3-02](../../paginas/M3_02_3_2_tipo_a_que_representan_s_y_s_sqrt_n_0_09_a_0_18_acumulado_0_18_9_min.md). Bloque temporal: 9–18 min.
:::

## Un promedio reduce una componente específica

En un ejemplo sintético (no son datos de equipo), cinco verificaciones independientes de cero presentan $s=0.40\ \mathrm{nmol\ mol^{-1}}$; su media tiene $u(\bar{x})=0.40/\sqrt5\approx0.18\ \mathrm{nmol\ mol^{-1}}$ bajo los supuestos establecidos.

::: notes
Fuente: [Página M3-02](../../paginas/M3_02_3_2_tipo_a_que_representan_s_y_s_sqrt_n_0_09_a_0_18_acumulado_0_18_9_min.md). Bloque temporal: 9–18 min.
:::

## Aumentar la muestra no elimina fuentes comunes

El promedio reduce la dispersión de observaciones independientes, pero un patrón común, una deriva, un sesgo o una corrección compartida no desaparecen por registrar más lecturas.

::: notes
Fuente: [Página M3-02](../../paginas/M3_02_3_2_tipo_a_que_representan_s_y_s_sqrt_n_0_09_a_0_18_acumulado_0_18_9_min.md). Bloque temporal: 9–18 min.
:::

## El alcance temporal cambia la evidencia

La repetibilidad describe condiciones cercanas, la precisión intermedia incorpora variación entre días, ciclos, operadores o condiciones internas, y la reproducibilidad amplía el alcance a laboratorios o equipos; estas cifras no son intercambiables.

::: notes
Fuente: [Página M3-02](../../paginas/M3_02_3_2_tipo_a_que_representan_s_y_s_sqrt_n_0_09_a_0_18_acumulado_0_18_9_min.md). Bloque temporal: 9–18 min.
:::

## La autocorrelación reduce información efectiva

Filtros digitales, tiempo de residencia y estabilidad del generador pueden producir autocorrelación positiva entre lecturas cercanas; por ello registrar cada segundo no garantiza observaciones independientes y puede implicar un tamaño efectivo $n_{\mathrm{ef}}<n$.

::: notes
Fuentes: [Página M3-02](../../paginas/M3_02_3_2_tipo_a_que_representan_s_y_s_sqrt_n_0_09_a_0_18_acumulado_0_18_9_min.md) y [handout, §2.4](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 9–18 min.
:::

## Los grados de libertad miden información

Para una varianza estimada con $n$ observaciones independientes suelen corresponder $\nu=n-1$ grados de libertad; este número refleja la información usada para estimar la incertidumbre y no la cantidad de componentes.

::: notes
Fuentes: [Página M3-02](../../paginas/M3_02_3_2_tipo_a_que_representan_s_y_s_sqrt_n_0_09_a_0_18_acumulado_0_18_9_min.md) y [handout, §2.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 9–18 min; orientación breve.
:::

## Pocos grados afectan la cobertura

En el mismo ejemplo sintético, $n=5$ da $\nu=4$; $k=2$ no garantiza 95 %. Solo si domina el componente Tipo A de observaciones normales independientes, $t_{0.975,4}\approx2.776$ orienta un intervalo bilateral de 95 % para la media. No trasladar ese factor a un presupuesto mixto ni confundirlo con el cálculo de $s/\sqrt n$.

::: notes
Fuentes: [Página M3-02](../../paginas/M3_02_3_2_tipo_a_que_representan_s_y_s_sqrt_n_0_09_a_0_18_acumulado_0_18_9_min.md) y [handout, §2.3](../../handout/handout_teorico_gum_o3.md). ISO/IEC Guide 98-3:2008 (PDF local `docs_add/ISO_IEC Guide 98-3_2008 Uncertainty of measurement -- Part 3_ Guide to the expression of uncertainty in measurement (GUM_1995) - libgen.li.pdf`), §§G.3.2–G.4.1, pp. físicas 80–81, y tabla G.2, p. física 86 (2.78 redondeado para 95 %, ν=4). Bloque temporal: 9–18 min; orientación breve.
:::

## Sección 3.3 — Tipo B y distribuciones {.separador}

Convertiremos la información disponible en incertidumbres estándar mediante distribuciones justificadas.

::: notes
Fuente: [Página M3-03](../../paginas/M3_03_3_3_tipo_b_y_pdfs_que_reaparecen_en_el_curso_0_18_a_0_29_acumulado_0_29_11_min.md). Separador de sección; tiempo incluido en el bloque 18–29 min.
:::

## La PDF representa conocimiento disponible

En una evaluación Tipo B se pregunta qué afirma realmente la fuente y por qué una distribución representa esa información; la PDF no se elige por costumbre ni por producir una incertidumbre menor.

::: notes
Fuentes: [Página M3-03](../../paginas/M3_03_3_3_tipo_b_y_pdfs_que_reaparecen_en_el_curso_0_18_a_0_29_acumulado_0_29_11_min.md) y [handout, §3.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 18–29 min.
:::

## Máxima entropía depende de lo conocido

Con solo límites finitos y sin preferencia interna, máxima entropía conduce a una distribución uniforme; con media y varianza conocidas y soporte no acotado, conduce a una normal, por lo que no significa elegir siempre rectangular.

::: notes
Fuentes: [handout, §3.1](../../handout/handout_teorico_gum_o3.md) y [SOL_M3, §5](../../modulos/soluciones/SOL_M3.md). Bloque temporal: 18–29 min.
:::

## Una desviación estándar ya es estándar

Cuando una fuente entrega una desviación estándar compatible con el mensurando, el promedio temporal y las condiciones de uso, esa cifra puede emplearse directamente como incertidumbre estándar sin divisor adicional.

::: notes
Fuente: [Página M3-03](../../paginas/M3_03_3_3_tipo_b_y_pdfs_que_reaparecen_en_el_curso_0_18_a_0_29_acumulado_0_29_11_min.md). Bloque temporal: 18–29 min.
:::

## Un RMS requiere interpretar su definición

Un ruido RMS puede conservarse como incertidumbre estándar cuando su definición, tiempo de promedio y condiciones son compatibles; el rótulo RMS no demuestra por sí solo normalidad, media cero ni pertinencia para otro resultado.

::: notes
Fuentes: [Página M3-03](../../paginas/M3_03_3_3_tipo_b_y_pdfs_que_reaparecen_en_el_curso_0_18_a_0_29_acumulado_0_29_11_min.md) y [SOL_M3, §2.1](../../modulos/soluciones/SOL_M3.md). Bloque temporal: 18–29 min.
:::

## El factor de cobertura del certificado

Si un certificado informa una incertidumbre expandida $U$ y su factor de cobertura $k$, la incertidumbre estándar se obtiene como $u=U/k$; no se supone automáticamente que $k=2$.

::: notes
Fuentes: [Página M3-03](../../paginas/M3_03_3_3_tipo_b_y_pdfs_que_reaparecen_en_el_curso_0_18_a_0_29_acumulado_0_29_11_min.md) y [handout, §§1.4 y 3.3](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 18–29 min.
:::

## Un límite simétrico define un semiancho

Una especificación expresada como $x\pm a$ establece un intervalo con semiancho $a$; antes de asignar una PDF, se convierte ese límite a la unidad de la magnitud de salida.

::: notes
Fuentes: [Página M3-03](../../paginas/M3_03_3_3_tipo_b_y_pdfs_que_reaparecen_en_el_curso_0_18_a_0_29_acumulado_0_29_11_min.md) y [handout, §3.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 18–29 min.
:::

## La rectangular representa límites sin preferencia

Si solo se sabe que el efecto está entre $-a$ y $+a$ y no hay razón para favorecer valores internos, la PDF rectangular produce $u=a/\sqrt3$.

::: notes
Fuentes: [Página M3-03](../../paginas/M3_03_3_3_tipo_b_y_pdfs_que_reaparecen_en_el_curso_0_18_a_0_29_acumulado_0_29_11_min.md) y [handout, §3.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 18–29 min.
:::

## La triangular necesita peso central defendible

Si existen límites $-a$ y $+a$ y hay fundamento para considerar más plausibles los valores cercanos al centro, la PDF triangular produce $u=a/\sqrt6$.

::: notes
Fuentes: [Página M3-03](../../paginas/M3_03_3_3_tipo_b_y_pdfs_que_reaparecen_en_el_curso_0_18_a_0_29_acumulado_0_29_11_min.md) y [handout, §3.4](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 18–29 min.
:::

## Triangular no significa más conveniente

La distribución triangular no se selecciona para reducir el valor de $u$ frente a una rectangular; debe existir evidencia o un mecanismo que justifique la mayor plausibilidad cerca del centro.

::: notes
Fuente: [Página M3-03](../../paginas/M3_03_3_3_tipo_b_y_pdfs_que_reaparecen_en_el_curso_0_18_a_0_29_acumulado_0_29_11_min.md). Bloque temporal: 18–29 min.
:::

## Otras PDFs responden a otros mecanismos

Las distribuciones arcoseno y trapezoidal permiten representar mecanismos o límites menos habituales, pero no son necesarias para el ejercicio principal; sus condiciones y fórmulas quedan como ampliación en el handout.

::: notes
Fuentes: [Página M3-03](../../paginas/M3_03_3_3_tipo_b_y_pdfs_que_reaparecen_en_el_curso_0_18_a_0_29_acumulado_0_29_11_min.md) y [handout, §§3.6–3.7](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 18–29 min.
:::

## Sección 3.4 — Contribuciones y combinación {.separador}

Revisaremos la cobertura de cada contribución antes de combinar y evitaremos contar dos veces un mismo efecto.

::: notes
Fuente: [Página M3-04](../../paginas/M3_04_3_4_contribuciones_combinacion_cuadratica_y_doble_conteo_0_29_a_0_38_acumulado_0_38_9_min.md). Separador de sección; tiempo incluido en el bloque 29–38 min.
:::

## La sensibilidad conecta entrada y salida

Para un modelo $Y=f(X_1,\ldots,X_N)$, el coeficiente $c_i=\partial f/\partial X_i$ describe cuánto cambia el resultado ante un cambio pequeño en la entrada $X_i$.

::: notes
Fuentes: [Página M3-04](../../paginas/M3_04_3_4_contribuciones_combinacion_cuadratica_y_doble_conteo_0_29_a_0_38_acumulado_0_38_9_min.md) y [handout, §4.1](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 29–38 min.
:::

## Cada entrada produce una contribución

La contribución estándar de una entrada al resultado es $u_i(y)=|c_i|u(x_i)$, que debe quedar expresada en la misma unidad de la magnitud de salida antes de combinarse.

::: notes
Fuentes: [Página M3-04](../../paginas/M3_04_3_4_contribuciones_combinacion_cuadratica_y_doble_conteo_0_29_a_0_38_acumulado_0_38_9_min.md) y [handout, §§4.1 y 4.4](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 29–38 min.
:::

## Algunas entradas ya están en unidad de salida

Cuando una fuente se convierte directamente a ppb o $\mathrm{nmol\ mol^{-1}}$ equivalentes y afecta al resultado en relación uno a uno, puede emplearse $c_i=1$; esta elección pertenece al modelo.

::: notes
Fuente: [Página M3-04](../../paginas/M3_04_3_4_contribuciones_combinacion_cuadratica_y_doble_conteo_0_29_a_0_38_acumulado_0_38_9_min.md). Bloque temporal: 29–38 min.
:::

## La independencia permite combinar en cuadratura

Si las contribuciones pueden tratarse como independientes, la incertidumbre estándar combinada es $u_c(y)=\sqrt{\sum_i[c_i u(x_i)]^2}$.

::: notes
Fuentes: [Página M3-04](../../paginas/M3_04_3_4_contribuciones_combinacion_cuadratica_y_doble_conteo_0_29_a_0_38_acumulado_0_38_9_min.md) y [handout, §4.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 29–38 min.
:::

## La cuadratura no es una suma lineal

Dos contribuciones independientes de $0.6$ y $0.8\ \mathrm{nmol\ mol^{-1}}$ producen $u_c=\sqrt{0.6^2+0.8^2}=1.0\ \mathrm{nmol\ mol^{-1}}$, no $1.4\ \mathrm{nmol\ mol^{-1}}$.

::: notes
Fuente: [Página M3-04](../../paginas/M3_04_3_4_contribuciones_combinacion_cuadratica_y_doble_conteo_0_29_a_0_38_acumulado_0_38_9_min.md). Bloque temporal: 29–38 min.
:::

## Una cifra global debe declarar cobertura

Una precisión intermedia obtenida durante meses puede cubrir ruido, recalibración, operador, ambiente y variación del equipo; su alcance se conserva como evidencia observada y no se divide en fuentes ficticiamente independientes.

::: notes
Fuentes: [Página M3-04](../../paginas/M3_04_3_4_contribuciones_combinacion_cuadratica_y_doble_conteo_0_29_a_0_38_acumulado_0_38_9_min.md), [handout, §4.3](../../handout/handout_teorico_gum_o3.md) y [Módulo 3](../../modulos/M3_conceptos_gum.md), §5, error 8. Bloque temporal: 29–38 min.
:::

## Cada efecto aparece una sola vez

El doble conteo ocurre cuando dos filas representan el mismo mecanismo o cuando se agrega una contribución que ya está incluida en una cifra global, un certificado o una dispersión observada.

::: notes
Fuentes: [Página M3-04](../../paginas/M3_04_3_4_contribuciones_combinacion_cuadratica_y_doble_conteo_0_29_a_0_38_acumulado_0_38_9_min.md) y [handout, §4.3](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 29–38 min.
:::

## Audite el mecanismo y su evidencia

Para cada fila identifique el mecanismo representado, la evidencia que lo cuantifica, el periodo y las condiciones cubiertas, la conversión a estándar y a unidad de salida, y las ramas incluidas en la cifra.

::: notes
Fuente: [Página M3-04](../../paginas/M3_04_3_4_contribuciones_combinacion_cuadratica_y_doble_conteo_0_29_a_0_38_acumulado_0_38_9_min.md). Bloque temporal: 29–38 min.
:::

## Una fila auditable conserva su transformación

Cada fila del presupuesto debe mostrar la entrada, su estimación y unidad, el origen de la evidencia, el método Tipo A o B, la PDF y su justificación, la incertidumbre estándar, la sensibilidad y la contribución al resultado.

::: notes
Fuentes: [Página M3-04](../../paginas/M3_04_3_4_contribuciones_combinacion_cuadratica_y_doble_conteo_0_29_a_0_38_acumulado_0_38_9_min.md) y [handout, §4.4](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 29–38 min.
:::

## Una fuente común crea dependencia

Entradas que comparten patrón, calibración o datos pueden requerir covarianza; la independencia no se impone cuando se conoce una fuente común, aunque el cálculo explícito de términos cruzados se reserve para M7.

::: notes
Fuentes: [Página M3-04](../../paginas/M3_04_3_4_contribuciones_combinacion_cuadratica_y_doble_conteo_0_29_a_0_38_acumulado_0_38_9_min.md) y [handout, §4.2](../../handout/handout_teorico_gum_o3.md). Bloque temporal: 29–38 min.
:::

## Ejercicio — Caso Sabio Model 2030 {.separador}

Aplicaremos la secuencia de evaluación a cuatro especificaciones y revisaremos su posible solapamiento.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md). Separador de sección; tiempo incluido en el bloque 38–50 min.
:::

## Ejercicio — Convertir especificaciones Sabio

En parejas, trabajen nueve minutos y reserven tres para la puesta en común: convertirán cuatro especificaciones del Sabio Model 2030 a incertidumbres estándar y combinarán el caso base.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §4. Bloque temporal: ejercicio, 38–50 min.
:::

## Ejercicio — Complete los campos por componente

Para cada componente indique información original, método Tipo A o B, PDF o interpretación, límite absoluto cuando corresponda, conversión a incertidumbre estándar, valor en ppb y posible cobertura por otra cifra.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §4. Bloque temporal: trabajo, 38–47 min.
:::

## Ejercicio — Ruido de cero

Evalúe el ruido de cero informado como $0.6\ \mathrm{ppb\ RMS}$ y decida si necesita un divisor, qué interpretación probabilística adopta y a qué clase corresponde por el origen de la evidencia.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §4. Bloque temporal: trabajo, 38–47 min.
:::

## Ejercicio — Deriva de cero

Evalúe la deriva de cero declarada como menor que $1.0\ \mathrm{ppb}$ en 24 horas, explicite el intervalo modelado, seleccione la PDF y convierta su semiancho a incertidumbre estándar.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §4. Bloque temporal: trabajo, 38–47 min.
:::

## Ejercicio — Linealidad

En este ejercicio, la escala completa (FS) es el máximo del rango asignado de $0$ a $200\ \mathrm{ppb}$. La linealidad está limitada a $\pm1\ \%$ de esos $200\ \mathrm{ppb}$; convierta ese porcentaje en límite absoluto y luego en incertidumbre estándar.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §4. Bloque temporal: trabajo, 38–47 min.
:::

## Ejercicio — Exactitud del generador

En este ejercicio, el punto seleccionado (setpoint) es la concentración programada en el generador: $120\ \mathrm{ppb}$. Su exactitud está limitada a $\pm1\ \%$ de ese valor; obtenga el límite absoluto y conviértalo a incertidumbre estándar.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §4. Bloque temporal: trabajo, 38–47 min.
:::

## Ejercicio — Combine el caso base

Suponga independencia y $c_i=1$ para calcular $u_c=\sqrt{u_{ruido}^2+u_{deriva}^2+u_{linealidad}^2+u_{generador}^2}$, conservando la unidad y el significado del total.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §4. Bloque temporal: trabajo, 38–47 min.
:::

## Ejercicio — Adopte los supuestos didácticos

Trate el RMS como incertidumbre estándar bajo condiciones compatibles, adopte normal centrada en cero solo como supuesto, modele los tres límites con PDFs rectangulares y clasifique las cuatro cifras como Tipo B por provenir de especificaciones.

::: notes
Fuentes: [Módulo 3](../../modulos/M3_conceptos_gum.md), §4, y [SOL_M3](../../modulos/soluciones/SOL_M3.md), §2. Bloque temporal: trabajo, 38–47 min.
:::

## Ejercicio — Revise cobertura y evidencia

Escriba una advertencia sobre solapamiento o falta de evidencia y determine qué filas no podrían mantenerse automáticamente si una precisión intermedia de verificaciones incluyera ruido y deriva; no recalcule ese escenario.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §4. Bloque temporal: puesta en común, 47–50 min.
:::

## Solucionario — Resolución del caso Sabio {.separador}

Contrastaremos las conversiones y la combinación del caso base con los supuestos y la evidencia disponibles.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md). Separador de sección; tiempo incluido en el bloque 47–50 min; consulta posterior.
:::

## Solucionario — Las cuatro cifras son Tipo B

Ruido, deriva, linealidad y exactitud del generador se evalúan mediante Tipo B porque proceden de una ficha técnica; esta clasificación se mantiene aunque se adopten PDFs diferentes.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §§2 y 3. Bloque temporal: solución del ejercicio, 47–50 min; consulta posterior.
:::

## Solucionario — El RMS se conserva como estándar

Bajo el supuesto didáctico de compatibilidad, el ruido RMS representa una indicación individual y se toma como $u_{ruido}=0.600\ \mathrm{ppb}$, sin dividir por $\sqrt3$ ni por $\sqrt n$.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §2.1. Bloque temporal: solución del ejercicio, 47–50 min; consulta posterior.
:::

## Solucionario — Normal es un supuesto del ruido

La PDF normal centrada en cero se adopta para el ruido como supuesto didáctico; el dato RMS, aislado, no demuestra esa forma ni una media cero y debe verificarse en un caso real.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §2.1. Bloque temporal: solución del ejercicio, 47–50 min; consulta posterior.
:::

## Solucionario — La deriva conserva sus 24 horas

El límite de deriva se modela como $-1.0$ a $+1.0\ \mathrm{ppb}$ durante 24 horas; con PDF rectangular, $u_{deriva}=1.0/\sqrt3\approx0.57735\ \mathrm{ppb}$.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §2.2. Bloque temporal: solución del ejercicio, 47–50 min; consulta posterior.
:::

## Solucionario — La linealidad usa FS

El límite absoluto de linealidad es $a_{lin}=0.01(200)=2.0\ \mathrm{ppb}$ porque la base es la escala completa; con PDF rectangular, $u_{lin}=2.0/\sqrt3\approx1.15470\ \mathrm{ppb}$.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §2.3. Bloque temporal: solución del ejercicio, 47–50 min; consulta posterior.
:::

## Solucionario — El generador usa el setpoint

El límite absoluto del generador es $a_{gen}=0.01(120)=1.20\ \mathrm{ppb}$ porque la base es el punto seleccionado; con PDF rectangular, $u_{gen}=1.20/\sqrt3\approx0.69282\ \mathrm{ppb}$.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §2.4. Bloque temporal: solución del ejercicio, 47–50 min; consulta posterior.
:::

## Solucionario — Las cuatro contribuciones

El caso base reúne $u_{ruido}=0.600$, $u_{deriva}=0.577$, $u_{linealidad}=1.155$ y $u_{generador}=0.693\ \mathrm{ppb}$, todas expresadas como incertidumbres estándar en la unidad del resultado.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §3. Bloque temporal: solución del ejercicio, 47–50 min; consulta posterior.
:::

## Solucionario — La varianza combinada

Con independencia y $c_i=1$, la suma sin redondeos intermedios es $0.6^2+1^2/3+2^2/3+1.2^2/3\approx2.50667\ \mathrm{ppb^2}$.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §2.5. Bloque temporal: solución del ejercicio, 47–50 min; consulta posterior.
:::

## Solucionario — El total del caso base

La incertidumbre estándar combinada es $u_c=\sqrt{2.50667}\approx1.583\ \mathrm{ppb}$ y corresponde únicamente a las cuatro filas documentales incluidas en este caso base.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §§2.5 y 3. Bloque temporal: solución del ejercicio, 47–50 min; consulta posterior.
:::

## Solucionario — Ruido bajo precisión intermedia

La fila de ruido no se mantiene automáticamente si la precisión intermedia incluye la dispersión de lecturas con el mismo promedio y condiciones; primero se documenta la cobertura compartida.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §2.6. Bloque temporal: solución del ejercicio, 47–50 min; consulta posterior.
:::

## Solucionario — Deriva bajo precisión intermedia

La deriva tampoco se mantiene automáticamente si las verificaciones abarcan el periodo y los cambios de cero pertinentes; la decisión requiere comprobar la cobertura temporal de la cifra global.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §2.6. Bloque temporal: solución del ejercicio, 47–50 min; consulta posterior.
:::

## Solucionario — Linealidad bajo cobertura global

La linealidad no queda cubierta necesariamente por una precisión intermedia y solo se conserva como fila separada si esa cifra global no incorpora la falta de ajuste en el intervalo completo.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §2.6. Bloque temporal: solución del ejercicio, 47–50 min; consulta posterior.
:::

## Solucionario — El generador depende del diseño

La exactitud del generador puede permanecer externa o estar incorporada según si el patrón y la generación formaron parte del control; deben revisarse el certificado, el montaje y el diseño de las verificaciones.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §2.6. Bloque temporal: solución del ejercicio, 47–50 min; consulta posterior.
:::

## Solucionario — No invente un total híbrido

El escenario con precisión intermedia se resuelve sustituyendo las filas cubiertas y sumando solo fuentes externas o no representadas; sin valor numérico ni cobertura completa, no puede recalcularse otro total.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §2.6. Bloque temporal: solución del ejercicio, 47–50 min; consulta posterior.
:::

## Solucionario — Una respuesta completa

La respuesta completa identifica los cuatro Tipos B, justifica normal solo para el RMS didáctico y rectangular para los tres límites, muestra semianchos y divisores, conserva unidades, obtiene $u_c\approx1.583\ \mathrm{ppb}$ y analiza cobertura sin duplicar.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §4, criterio «Completa». Bloque temporal: consulta posterior al ejercicio.
:::

## Solucionario — Una respuesta parcial

La respuesta es parcial si el procedimiento conceptual es correcto pero presenta un error aritmético menor, omite una unidad o una justificación, o confunde de forma aislada FS y setpoint conservando el método de conversión.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §4, criterio «Parcial». Bloque temporal: consulta posterior al ejercicio.
:::

## Solucionario — Una respuesta incorrecta

La respuesta es incorrecta si divide el RMS sin fundamento, intercambia FS y setpoint, trata límites como incertidumbres estándar, mezcla unidades, omite la combinación o calcula el escenario hipotético con datos inexistentes.

::: notes
Fuente: [SOL_M3](../../modulos/soluciones/SOL_M3.md), §4, criterio «Incorrecta». Bloque temporal: consulta posterior al ejercicio.
:::

## Sección 5 — Errores frecuentes {.separador}

Revisaremos las decisiones que pueden invalidar una evaluación de incertidumbre.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md). Separador de sección; tiempo incluido en el bloque 50–52 min.
:::

## Ausencia de significancia no demuestra cero

Que una prueba no detecte un sesgo significativo no demuestra que el sesgo sea cero; la conclusión depende de la potencia, los datos y el umbral, y la evidencia disponible aún debe interpretarse.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §5, error 7. Bloque temporal: errores frecuentes, 50–52 min.
:::

## Una falla no es una contribución

Una fuga, avería, transcripción errónea u otra operación inválida debe prevenirse, detectarse e investigarse; incluirla como incertidumbre normalizaría una equivocación en lugar de controlar su causa.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §5, error 10. Bloque temporal: errores frecuentes, 50–52 min.
:::

## No aplique un divisor por costumbre

Dividir todo por $\sqrt3$ confunde una desviación estándar con un límite rectangular, mientras dividir por $\sqrt n$ sin definir una media independiente cambia el mensurando y puede subestimar la incertidumbre.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §5, errores 2 y 3. Bloque temporal: errores frecuentes, 50–52 min.
:::

## No intercambie FS y setpoint

Un porcentaje de escala completa se aplica al valor FS y un porcentaje del setpoint al nivel seleccionado; confundir sus bases modifica el semiancho y toda la contribución resultante.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §5, error 4. Bloque temporal: errores frecuentes, 50–52 min.
:::

## No combine antes de depurar

Sumar linealmente las incertidumbres, imponer independencia o agregar toda cifra disponible son decisiones injustificadas si antes no se revisan el modelo, la cobertura y las fuentes compartidas.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §5, errores 5, 6 y 8. Bloque temporal: errores frecuentes, 50–52 min.
:::

## Sección 6 — Cierre y transición {.separador}

Retomaremos la secuencia de evaluación para aplicarla al presupuesto del siguiente módulo.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md). Separador de sección; tiempo incluido en el bloque 52–54 min.
:::

## La secuencia cierra el módulo

Identifique efecto y evidencia; decida Tipo A o B; asigne la PDF; convierta a estándar; declare cobertura; depure duplicados; y combine únicamente cuando la independencia sea defendible.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §6. Bloque temporal: cierre, 52–54 min.
:::

## M4 aplicará esta secuencia

El siguiente módulo construirá un presupuesto Tipo B para un analizador de ozono con ruido RMS, límites rectangulares e incertidumbre expandida de certificado; M5 retomará $s$ y M7 incorporará triangular, sensibilidades y covarianza.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §6. Bloque temporal: cierre, 52–54 min.
:::

## La práctica E01 genera evidencia propia

Como actividad aparte del curso, E01 compara $s$ con $s/\sqrt{n_{\mathrm{ef}}}$ usando lecturas de cero, estudia autocorrelación y obtiene una contribución experimental que puede reutilizarse en presupuestos posteriores.

::: notes
Fuente: [Módulo 3](../../modulos/M3_conceptos_gum.md), §6, enlace con la práctica. Bloque temporal: cierre, 52–54 min.
:::
