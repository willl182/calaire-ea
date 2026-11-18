# M3 — Conceptos GUM: evidencia, Tipo A/B, PDFs y combinación — material integrado

> Documento autocontenido: ficha y objetivos, páginas en orden, material técnico pertinente del handout, actividad y solucionario.

## 1. Ficha y objetivos

### 1 Ficha

- **Duración total:** 54 min: 38 min de exposición guiada, 12 min de ejercicio, 2 min de errores frecuentes y 2 min de cierre.
- **Posición en la jornada:** tercer módulo; antecede M4, donde se construye un presupuesto Tipo B para un analizador de ozono.
- **Prerrequisitos:** M1, especialmente la distinción entre incertidumbre del analizador, del patrón y del valor transferido; M2, especialmente el modelo de medición y la identificación de entradas y salida.
- **Materiales:** proyección o copia de la ficha Sabio Model 2030; tabla del ejercicio; calculadora; pizarra; handout teórico, en especial §§2.1–2.4, 3.1–3.3 y 4.1–4.4. Para autocorrelación, PDFs menos habituales y covarianza, véanse las secciones avanzadas del handout.
- **Fuentes principales:** JCGM 100:2008 / ISO/IEC Guide 98-3:2008, §§2.3, 3.2–3.3, 4.2–4.3 y 5.1–5.2; Eurachem/CITAC QUAM 2012, cap. 7, pp. editoriales 16–25, cap. 8, pp. editoriales 26–29, App. E.1, pp. editoriales 104–105, y App. G, pp. editoriales 126–131; Sabio Environmental, *Model 2030 Portable Ozone Transfer Standard*, ficha técnica de una página, 28 nov. 2023.
- **Idea fuerza:** identificar efecto y evidencia; decidir A/B; asignar PDF; convertir a estándar; declarar qué cubre; depurar duplicados; combinar.


### 2 Objetivos específicos

Al finalizar el módulo, la persona participante podrá:

1. **distinguir** evaluaciones Tipo A y Tipo B según el método empleado, sin confundirlas con efectos aleatorios y sistemáticos;
2. **diferenciar** la desviación estándar de una lectura, \(s\), de la incertidumbre estándar de una media, \(s/\sqrt n\);
3. **convertir** una desviación estándar o RMS, una incertidumbre expandida y límites de especificación mediante PDFs normal, rectangular o triangular cuando la información lo justifique;
4. **expresar** las contribuciones en la unidad del resultado y combinarlas en cuadratura cuando se adopta independencia;
5. **detectar** doble conteo en un presupuesto de incertidumbre de una medición de O₃.


## 2. Páginas del módulo

## M3 — Página 01 — 3.1 Tipo A y Tipo B — 0:00 a 0:09; acumulado 0:09 (9 min)

- **Sesión:** M3
- **Fuente:** [`modulos/M3_conceptos_gum.md`](../modulos/M3_conceptos_gum.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.1 Tipo A y Tipo B — 0:00 a 0:09; acumulado 0:09 (9 min)

**Idea fuerza:** Tipo A y Tipo B describen cómo se evaluó una incertidumbre, no si el efecto es aleatorio o sistemático.

**Guion dictable:**

«En una red de calidad del aire recibimos información de varias formas: una serie de lecturas de O₃, una especificación del fabricante, un certificado de calibración o datos históricos de verificaciones. El GUM llama **Tipo A** a la evaluación basada en análisis estadístico de observaciones y **Tipo B** a la evaluación basada en otra información.»

«Tipo A no significa “aleatorio” y Tipo B no significa “sistemático”. Por ejemplo, la dispersión de verificaciones repetidas puede servir para evaluar mediante un método Tipo A la incertidumbre asociada a un efecto que luego tratamos como corrección. A la inversa, el ruido puede evaluarse mediante un método Tipo B si solo disponemos del RMS declarado por el fabricante.»

«La incertidumbre estándar es una desviación estándar que representa la dispersión de valores razonablemente atribuibles a una magnitud. No reemplaza una corrección conocida. Si existe un sesgo significativo y corregible, se corrige; después se evalúa la incertidumbre que permanece.»

Antes de clasificar, seleccione evidencia pertinente. QUAM cap. 7 propone considerar certificados o patrones estrechamente pertinentes; validación o estudios colaborativos; QC interno y precisión intermedia; comparaciones o ensayos de aptitud; experimentos específicos; especificaciones o literatura; modelos físicos; y juicio técnico documentado. No es una jerarquía absoluta: la evidencia elegida debe coincidir con el mensurando, intervalo, condiciones y procedimiento.

Use esta decisión operativa:

1. ¿La cifra procede del análisis estadístico de observaciones pertinentes? **Tipo A**.
2. ¿Procede de certificado, especificación, resolución, experiencia previa o literatura? **Tipo B**.
3. ¿No está claro el origen? No se asigna el tipo por intuición: se documenta la duda y se busca la fuente.

**Conexión posterior:** M4 usa manuales y un certificado, por lo que su presupuesto es principalmente Tipo B. M5 calcula desviaciones estándar entre ciclos, una evaluación Tipo A. M7 exige reconocer ambos métodos sin inferirlos de la forma de la PDF.

**Referencia integrada:** JCGM 100:2008, §§2.3.1–2.3.3 y 4.2–4.3. Eurachem/CITAC QUAM 2012, cap. 7, pp. editoriales 16–25 (PDF pp. 22–31), especialmente selección de datos disponibles. Handout teórico, §2 — Evaluación Tipo A (introducción) y §3.1 — De información disponible a distribución.


## M3 — Página 02 — 3.2 Tipo A: qué representan \(s\) y \(s/\sqrt n\) — 0:09 a 0:18; acumulado 0:18 (9 min)

- **Sesión:** M3
- **Fuente:** [`modulos/M3_conceptos_gum.md`](../modulos/M3_conceptos_gum.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.2 Tipo A: qué representan \(s\) y \(s/\sqrt n\) — 0:09 a 0:18; acumulado 0:18 (9 min)

**Idea fuerza:** \(s\) describe la dispersión de las observaciones; \(s/\sqrt n\) describe la incertidumbre de su media bajo condiciones específicas.

**Guion dictable:**

«Supongamos que hacemos \(n\) lecturas de O₃ bajo condiciones estables. La media resume la serie y la desviación estándar experimental \(s\) describe cuánto se dispersan las lecturas individuales alrededor de esa media.»

\[
\bar{x}=\frac{1}{n}\sum_{j=1}^{n}x_j,
\qquad
s(x)=\sqrt{\frac{\sum_{j=1}^{n}(x_j-\bar{x})^2}{n-1}}.
\]

«Si el mensurando es **la media de esas \(n\) observaciones** y las observaciones pueden tratarse como independientes, la incertidumbre estándar de la media es:»

\[
u(\bar{x})=\frac{s(x)}{\sqrt n}.
\]

«No se divide por \(\sqrt n\) por el solo hecho de tener muchos datos. Primero se pregunta: ¿el resultado que se informará es una lectura o el promedio definido por el procedimiento? Segundo: ¿la serie es estable y aporta observaciones aproximadamente independientes?»

Distinga el alcance temporal y organizacional del dato: **repetibilidad de lectura** bajo condiciones cercanas; **precisión intermedia** entre días, ciclos, operadores o condiciones internas; **reproducibilidad** entre laboratorios o equipos; e **incertidumbre de la media** de observaciones independientes. No son cifras intercambiables.

Ejemplo verbal sintético (no son datos de equipo): cinco verificaciones independientes de cero tienen \(s=0.40\) nmol mol⁻¹ para una verificación; para su media, \(u(\bar{x})=0.40/\sqrt5\approx0.18\) nmol mol⁻¹, bajo los supuestos indicados.

«Solo disminuye con \(s/\sqrt n\) el componente asociado a observaciones independientes que se promedian. Un patrón común, deriva, sesgo o corrección compartida no desaparece al aumentar \(n\).»

«Los analizadores pueden aplicar filtros digitales y las lecturas cercanas pueden estar autocorrelacionadas. En ese caso, registrar cada segundo no garantiza \(n\) datos independientes. Para este módulo basta la alerta: no usar automáticamente \(s/\sqrt n\). El cálculo con tamaño efectivo, bloques o series temporales queda en el handout avanzado (ver Handout teórico, §2.4 — Autocorrelación y tamaño de muestra efectivo).»

**Conexión posterior:** M5 usa la desviación estándar muestral de pendientes e interceptos entre tres ciclos; no calcula automáticamente la incertidumbre de una media. En el mismo ejemplo sintético, \(n=5\) da \(\nu=n-1=4\); \(k=2\) no garantiza 95 %. Solo si domina el componente Tipo A de observaciones normales independientes, \(t_{0.975,4}\approx2.776\) orienta un intervalo bilateral de 95 % para la media; no trasladar ese factor a un presupuesto mixto. M7 conserva \(k=2\) didáctico; Welch–Satterthwaite queda como ampliación.

**Referencia integrada:** JCGM 100:2008 / ISO/IEC Guide 98-3:2008, §§4.2.1–4.2.7; para cobertura, §§G.3.2–G.4.1, pp. físicas 80–81 del PDF local `docs_add/ISO_IEC Guide 98-3_2008 Uncertainty of measurement -- Part 3_ Guide to the expression of uncertainty in measurement (GUM_1995) - libgen.li.pdf`, y tabla G.2, p. física 86 (2.78 redondeado para 95 %, \(\nu=4\)). Eurachem/CITAC QUAM 2012, §§7.7–7.9, pp. editoriales 18–22 (PDF pp. 24–28), para precisión, sesgo y uso de datos experimentales. Handout teórico, §2.1 — Media, desviación estándar e incertidumbre de la media, y §2.2 — Grados de libertad; desarrollo de autocorrelación en §2.4.


## M3 — Página 03 — 3.3 Tipo B y PDFs que reaparecen en el curso — 0:18 a 0:29; acumulado 0:29 (11 min)

- **Sesión:** M3
- **Fuente:** [`modulos/M3_conceptos_gum.md`](../modulos/M3_conceptos_gum.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.3 Tipo B y PDFs que reaparecen en el curso — 0:18 a 0:29; acumulado 0:29 (11 min)

**Idea fuerza:** el divisor depende del significado de la información, no del nombre del componente.

**Guion dictable:**

«En Tipo B preguntamos qué afirma realmente la fuente. Para cada PDF deben quedar dos campos explícitos: **qué información factual se conoce** y **por qué la forma seleccionada la representa**. No se elige triangular porque produzca menor incertidumbre. QUAM App. E.1 y App. G reúnen conversiones y fuentes comunes como certificados, resolución, T/P y repetibilidad (App. E.1, pp. editoriales 104–105, PDF pp. 110–111; App. G, pp. editoriales 126–131, PDF pp. 132–137). ¿Entrega una desviación estándar, una incertidumbre expandida o solamente límites? La respuesta determina el tratamiento.»

##### Normal: desviación estándar, RMS o incertidumbre expandida documentada

- Si una fuente entrega una desviación estándar compatible con el mensurando, esa cifra ya es una incertidumbre estándar.
- Un ruido RMS puede conservarse como incertidumbre estándar cuando su definición, tiempo de promedio y condiciones son compatibles; no recibe por costumbre un divisor adicional.
- Si un certificado declara incertidumbre expandida \(U\) y factor de cobertura \(k\):

\[
u=\frac{U}{k}.
\]

«No se supone \(k=2\) si el certificado declara otro factor o no informa cómo se obtuvo. La palabra “normal” tampoco convierte por sí sola una fuente en Tipo A: la clasificación depende del método de evaluación.»

##### Rectangular: solo se conocen límites y no se favorecen valores internos

Si el efecto puede estar entre \(-a\) y \(+a\), y la información disponible no favorece ninguna zona del intervalo:

\[
u=\frac{a}{\sqrt3}.
\]

Ejemplos del contexto O₃: deriva declarada como límite, linealidad \(\pm1\%\) de escala completa o error de redondeo dentro de medio incremento digital, siempre que esa interpretación corresponda a la fuente.

«Antes de dividir, convierta el límite a la unidad del resultado. En una escala completa de 200 ppb, \(\pm1\%\) FS significa \(a=2\) ppb. En un punto seleccionado de 120 ppb, \(\pm1\%\) del setpoint significa \(a=1.2\) ppb. No son la misma especificación.»

##### Triangular: los valores cercanos al centro son más plausibles

Si existen límites \(-a\) y \(+a\), pero además hay fundamento para considerar más probables los valores cercanos al centro:

\[
u=\frac{a}{\sqrt6}.
\]

«La triangular no se elige para obtener un valor menor que con la rectangular. Se usa solo cuando la evidencia o el mecanismo justifican ese mayor peso central. Reaparece en M7, donde el presupuesto publicado del fotómetro asigna una PDF triangular a la repetibilidad del cociente de intensidades; allí se respeta la distribución publicada.»

Resumen para la pizarra:

| Información disponible | Tratamiento habitual, si está justificado |
|---|---|
| Desviación estándar o RMS compatible | \(u=s\) o \(u=\mathrm{RMS}\) |
| Incertidumbre expandida con \(k\) | \(u=U/k\) |
| Límites \(\pm a\), valores igualmente plausibles | rectangular: \(u=a/\sqrt3\) |
| Límites \(\pm a\), centro más plausible | triangular: \(u=a/\sqrt6\) |

«Las PDFs arcoseno y trapezoidal no se necesitan para resolver M4, M5 ni el ejercicio principal de M7. Se mencionan para reconocer que existen; sus mecanismos, fórmulas y ejemplos quedan en el handout avanzado (Handout teórico, §3.6 — Distribución arcoseno o en U, y §3.7 — Trapecio curvilíneo para límites inexactos).»

**Referencia integrada:** JCGM 100:2008, §§4.3.1–4.3.9. Handout teórico, §3.1 — De información disponible a distribución, §3.2 — Distribución rectangular, §3.3 — Distribución normal y §3.4 — Distribución triangular; ejemplo desarrollado en §3.8.


## M3 — Página 04 — 3.4 Contribuciones, combinación cuadrática y doble conteo — 0:29 a 0:38; acumulado 0:38 (9 min)

- **Sesión:** M3
- **Fuente:** [`modulos/M3_conceptos_gum.md`](../modulos/M3_conceptos_gum.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.4 Contribuciones, combinación cuadrática y doble conteo — 0:29 a 0:38; acumulado 0:38 (9 min)

**Idea fuerza:** primero se expresan todas las contribuciones en la unidad del resultado; después se combinan una sola vez.

**Guion dictable:**

«Una incertidumbre de entrada no entra al presupuesto solo por estar expresada como desviación estándar. Debemos saber cuánto cambia el resultado cuando cambia esa entrada. Para un modelo \(Y=f(X_1,\ldots,X_N)\), el coeficiente de sensibilidad es:»

\[
c_i=\frac{\partial f}{\partial X_i},
\qquad
u_i(y)=|c_i|u(x_i).
\]

«En muchos presupuestos operativos de O₃, las entradas ya se convierten a ppb o nmol mol⁻¹ equivalentes y entonces \(c_i=1\). En M7, en cambio, la sensibilidad de la pendiente de una recta es el nivel \(x\); por eso su contribución aumenta para el nivel alto.»

Si las contribuciones pueden tratarse como independientes:

\[
u_c(y)=\sqrt{\sum_i [c_i u(x_i)]^2}.
\]

Ejemplo breve para la pizarra: si dos contribuciones independientes son 0.6 y 0.8 nmol mol⁻¹,

\[
u_c=\sqrt{0.6^2+0.8^2}=1.0\ \mathrm{nmol\ mol^{-1}},
\]

no 1.4 nmol mol⁻¹.

«La combinación cuadrática no corrige un modelo incompleto. Una cifra global debe declarar su **cobertura**. Por ejemplo, la precisión intermedia obtenida durante meses puede cubrir ruido, recalibración, operador, parte del ambiente y variación del equipo. Esas ramas no se añaden otra vez sin demostrar qué fracción queda fuera. La incertidumbre del patrón o las pérdidas de línea pueden permanecer externas y sumarse si no están cubiertas.»

«La combinación cuadrática no corrige un modelo incompleto. Antes de calcular, revise el **doble conteo**: cada fila debe representar un efecto identificable y aparecer una sola vez. Si un certificado ya incluye repetibilidad o condiciones ambientales, no se agregan otra vez sin una desagregación coherente. Si la repetibilidad observada ya contiene la resolución, una fila adicional de resolución puede duplicar parte de la variación.»

Use esta lista por fila:

1. ¿Qué mecanismo representa?
2. ¿Qué evidencia lo cuantifica?
3. ¿Qué periodo y condiciones cubre?
4. ¿Cómo se convierte a incertidumbre estándar y a la unidad de salida?
5. ¿Qué ramas ya están cubiertas por esa cifra?
6. ¿Qué dependencia existe con otras entradas?

«La fórmula anterior supone independencia. Las entradas que comparten patrón, calibración o datos pueden requerir covarianza. Como el cálculo explícito de covarianza aparece recién en M7, aquí queda como alerta: no imponer independencia si se conoce una fuente compartida. El desarrollo y los términos cruzados se consultan en el handout avanzado (Handout teórico, §4.2 — Ley de propagación de incertidumbre) y se trabajan en M7.»

**Referencia integrada:** JCGM 100:2008, §§5.1–5.2 y advertencia de doble conteo en §4.3.10. Eurachem/CITAC QUAM 2012, caps. 7–8, pp. editoriales 16–29 (PDF pp. 22–35), y ejemplo A4, pp. editoriales 60–71 (PDF pp. 66–77), para agrupación de precisión, sesgo y fuentes externas. Handout teórico, §4.1 — Coeficientes de sensibilidad, §4.2 — Ley de propagación de incertidumbre y §4.3 — Doble conteo: GUM §4.3.10.


#### 3. Elementos técnicos del handout

#### 1.3 Error e incertidumbre no son sinónimos

El **error de medición** es la diferencia entre el valor medido y el valor de referencia. En general, un error concreto no se conoce exactamente. Puede descomponerse conceptualmente en componentes sistemáticos y aleatorios, pero esa clasificación describe el comportamiento de los efectos, no los métodos Tipo A y Tipo B.

La **incertidumbre de medición** es un parámetro no negativo que caracteriza la dispersión de los valores atribuidos al mensurando a partir de la información usada. No es equivocación, tolerancia, especificación del fabricante ni límite máximo permisible. Tampoco demuestra por sí sola ausencia de sesgo.

La regla fundamental es que un efecto sistemático significativo y conocido debe corregirse cuando sea viable. La incertidumbre asociada a la corrección permanece en el presupuesto. No resulta correcto convertir automáticamente un error conocido en una distribución simétrica centrada en cero para evitar la corrección. Solo si la corrección no es practicable y la decisión está justificada puede modelarse el efecto residual de forma explícita, informando el supuesto y el posible sesgo.

La evaluación **Tipo A** usa el análisis estadístico de los valores medidos (JCGM 100 §§2.3.2 y 4.2). La evaluación **Tipo B** usa otros conocimientos: certificados, especificaciones, resolución, datos previos, literatura, experiencia, límites físicos o juicio experto (JCGM 100 §§2.3.3 y 4.3). “Tipo A” no significa aleatorio y “Tipo B” no significa sistemático. Una misma fuente puede evaluarse por cualquiera de ambos métodos, según la información disponible.


#### 1.4 Incertidumbre estándar, combinada y expandida

La **incertidumbre estándar** se expresa como una desviación estándar. Para la entrada \(X_i\), se denota \(u(x_i)\). Tras la propagación, la incertidumbre estándar de salida es \(u_c(y)\), frecuentemente abreviada como \(u(y)\).

La **incertidumbre expandida** es

\[
U=k\,u_c(y),
\]

donde \(k\) es el factor de cobertura. El valor \(k=2\) suele aproximar una probabilidad de cobertura de 95 % bajo una distribución aproximadamente normal y con grados de libertad suficientes, pero no es una regla universal. Con pocos grados de libertad se usa un factor de la distribución \(t\), y con una salida asimétrica conviene informar los extremos directos del intervalo en vez de forzar la forma \(y\pm U\).


### 2. Evaluación Tipo A

#### 2.1 Media, desviación estándar e incertidumbre de la media

Para \(n\) observaciones \(x_1,\ldots,x_n\) obtenidas bajo condiciones de repetibilidad, la estimación de la expectativa es la media aritmética:

\[
\bar{x}=\frac{1}{n}\sum_{j=1}^{n}x_j.
\]

La desviación estándar experimental de las observaciones es

\[
s(x)=\sqrt{\frac{1}{n-1}\sum_{j=1}^{n}(x_j-\bar{x})^2}.
\]

Si las observaciones son independientes y representan la misma distribución estable, la incertidumbre estándar de la media es

\[
u(\bar{x})=s(\bar{x})=\frac{s(x)}{\sqrt{n}}.
\]

No debe confundirse \(s(x)\), la dispersión de una lectura, con \(s(\bar{x})\), la incertidumbre del promedio. La elección depende del mensurando. Si el resultado es una lectura individual futura, dividir por \(\sqrt n\) puede ser incorrecto. Si el resultado es el promedio de las \(n\) observaciones, la división resulta adecuada bajo independencia.

Ejemplo: diez lecturas de 80 nmol/mol presentan \(s=0.60\) nmol/mol. Para el promedio de diez lecturas independientes,

\[
u(\bar{x})=0.60/\sqrt{10}=0.19\ \text{nmol/mol}.
\]

Para una lectura individual bajo las mismas condiciones, el componente de repetibilidad sigue siendo 0.60 nmol/mol.

#### 2.2 Grados de libertad

Para una estimación de la varianza basada en \(n\) observaciones independientes, los grados de libertad suelen ser

\[
\nu=n-1.
\]

Los grados de libertad reflejan la cantidad de información usada para estimar la incertidumbre, no el número de cifras ni el número de componentes. Son necesarios al seleccionar el factor de cobertura y al calcular los grados efectivos mediante Welch–Satterthwaite.

Para una evaluación Tipo B, los grados de libertad pueden considerarse infinitos si la incertidumbre se conoce con alta fiabilidad y no depende de una muestra finita. Si el conocimiento es débil, el GUM permite asignar grados de libertad finitos mediante un juicio sobre la fiabilidad de \(u(x_i)\), pero la asignación debe documentarse y no debe convertirse en una precisión ficticia.

#### 2.3 Papel de la distribución t

Hay dos usos relacionados, pero distintos:

1. En el GUF clásico, \(s/\sqrt n\) es la incertidumbre estándar de la media y la distribución \(t\) se usa para determinar el factor de cobertura cuando la varianza se estima con pocos grados de libertad.
2. En la propagación de distribuciones, bajo los supuestos de observaciones normales, una media desconocida y una varianza desconocida, puede asignarse una distribución \(t\) desplazada y escalada:

\[
X=\bar{x}+\frac{s}{\sqrt n}T_\nu,\qquad \nu=n-1.
\]

Para \(\nu>2\), la varianza de \(T_\nu\) es \(\nu/(\nu-2)\). Por tanto, la varianza de esta distribución asignada a \(X\) es

\[
V(X)=\frac{s^2}{n}\frac{\nu}{\nu-2}
=\frac{s^2}{n}\frac{n-1}{n-3},\qquad n>3.
\]

Esto explica el factor que aparece en algunas guías. No debe mezclarse sin explicación con la fórmula Tipo A del GUM \(s^2/n\). Se trata de representaciones con supuestos y objetivos distintos.

#### 2.4 Autocorrelación y tamaño de muestra efectivo

Las lecturas secuenciales de los analizadores suelen estar autocorrelacionadas por los filtros digitales, el tiempo de residencia, el control térmico, la respuesta de la celda o la estabilidad del generador. Si los datos no son independientes, \(s/\sqrt n\) subestima la incertidumbre de la media.

La forma general usa la función de autocorrelación muestral \(\rho_k\):

\[
\operatorname{Var}(\bar{x})\approx
\frac{s^2}{n}\left[1+2\sum_{k=1}^{K}
\left(1-\frac{k}{n}\right)\rho_k\right].
\]

Puede definirse un tamaño efectivo de muestra

\[
n_{\mathrm{eff}}=
\frac{n}{1+2\sum_{k=1}^{K}(1-k/n)\rho_k},
\]

y entonces

\[
u(\bar{x})\approx\frac{s}{\sqrt{n_{\mathrm{eff}}}}.
\]

Para una aproximación AR(1) con autocorrelación de retardo 1 \(\rho\) y una serie suficientemente larga,

\[
n_{\mathrm{eff}}\approx n\frac{1-\rho}{1+\rho}.
\]

Ejemplo: \(n=60\), \(s=0.50\) nmol/mol y \(\rho=0.70\). Entonces

\[
n_{\mathrm{eff}}\approx60\frac{0.30}{1.70}=10.6,
\qquad
u(\bar{x})\approx0.50/\sqrt{10.6}=0.154\ \text{nmol/mol}.
\]

Ignorar la autocorrelación daría 0.065 nmol/mol, menos de la mitad. El resultado muestra por qué una alta frecuencia de adquisición no equivale a una cantidad igual de información independiente.

Antes de aplicar una corrección, conviene revisar la estabilidad, la tendencia, el tiempo de calentamiento y los cambios de régimen. La autocorrelación no corrige la deriva. Si la serie contiene una tendencia, primero debe modelarse o restringirse a un tramo estacionario defendible. Las alternativas incluyen los promedios por bloques, los modelos de series temporales y los diseños con réplicas independientes.

---


### 3. Evaluación Tipo B y asignación de PDFs

#### 3.1 De la información disponible a una distribución

La evaluación Tipo B comienza con información real: límites, una estimación y una desviación estándar, un certificado con incertidumbre expandida, la resolución, el historial, una especificación o un mecanismo físico. La PDF debe representar ese conocimiento, no una preferencia de software.

El principio de máxima entropía selecciona la distribución menos informativa compatible con las restricciones conocidas. No implica usar siempre una distribución rectangular. Si solo se conocen límites estrictos y no hay razón para favorecer determinados valores, la distribución rectangular es la elección natural. Si se conocen la media y la varianza sin límites, la distribución normal maximiza la entropía bajo esas restricciones. Si el mecanismo es sinusoidal y tiene una fase desconocida, la distribución arcoseno surge del mecanismo, no de la comodidad.

#### 3.2 Distribución rectangular

Para \(X\in[a,b]\) con densidad uniforme:

\[
E(X)=\frac{a+b}{2},\qquad
u^2(X)=\frac{(b-a)^2}{12}.
\]

Si la especificación se expresa como \(x\pm a\), el semiancho es \(a\) y

\[
u(x)=\frac{a}{\sqrt3}.
\]

Los usos típicos comprenden la resolución, una tolerancia garantizada, una deriva acotada o un efecto ambiental conocido solo entre límites. Debe confirmarse que los límites correspondan a la variable modelada y a las condiciones de uso. Una especificación “±1 % de lectura + 0.5 nmol/mol” no se convierte en único número sin evaluar concentración.

#### 3.3 Distribución normal

Para \(X\sim N(\mu,\sigma^2)\):

\[
E(X)=\mu,\qquad u(X)=\sigma.
\]

Se usa cuando la estimación y la incertidumbre estándar están disponibles y la forma normal resulta defendible por la información o el mecanismo. Si el certificado informa \(x\pm U\) con un factor \(k\), la conversión usual es

\[
u(x)=\frac{U}{k},
\]

si el certificado define claramente \(U\), \(k\) y la distribución. No debe dividirse por 2 por costumbre cuando el certificado informa un intervalo, una tolerancia o un límite distinto de la incertidumbre expandida.

#### 3.4 Distribución triangular

Para \(X\) con límites \(a\) y \(b\) y máximo de densidad en el centro \((a+b)/2\):

\[
E(X)=\frac{a+b}{2},\qquad
u^2(X)=\frac{(b-a)^2}{24}.
\]

Si la información se expresa como \(x\pm a\), el semiancho es \(a\) y

\[
u(x)=\frac{a}{\sqrt6},
\]

que es menor que el valor de la distribución rectangular, \(a/\sqrt3\), porque los valores centrales son más probables que los extremos.

Su uso está justificado cuando la evidencia o el mecanismo indican que los valores cercanos al centro son más plausibles dentro de límites conocidos: por ejemplo, ante la suma de dos efectos rectangulares comparables o una repetibilidad publicada con esa PDF en un presupuesto de referencia. No se elige una distribución triangular para obtener un número menor; se elige cuando el conocimiento respalda un mayor peso central. Ante la duda entre una distribución rectangular y una triangular, la rectangular es la opción menos informativa compatible únicamente con los límites.

El muestreo puede realizarse con \(U_1,U_2\sim R(0,1)\) independientes:

\[
X=a+\frac{b-a}{2}\,(U_1+U_2).
\]

#### 3.5 Distribución t desplazada y escalada

Para la información Tipo A con pocos grados de libertad, puede asignarse

\[
X=x_0+s_0T_\nu.
\]

Los parámetros \(x_0\), \(s_0\) y \(\nu\) deben conservarse. \(s_0\) es un parámetro de escala, no una desviación estándar. Para \(\nu>2\), la incertidumbre estándar es \(u(X)=s_0\sqrt{\nu/(\nu-2)}\), y la conversión inversa es \(s_0=u(X)\sqrt{(\nu-2)/\nu}\). La distribución tiene colas más pesadas que la normal. Su media existe para \(\nu>1\) y varianza para \(\nu>2\).

El procedimiento de muestreo estándar, claro y validable, es el siguiente:

1. Generar \(Z\sim N(0,1)\).
2. Generar \(W\sim\chi^2(\nu)\), que sea independiente de \(Z\).
3. Calcular

\[
T_\nu=\frac{Z}{\sqrt{W/\nu}};
\]

4. Transformar el resultado mediante \(X=x_0+s_0T_\nu\).

Este método sustituye algoritmos de aceptación-rechazo dudosos o incompletos. En el software científico, debe preferirse una implementación probada de una biblioteca estadística.

#### 3.6 Distribución arcoseno o en U

Si la variable sigue un ciclo sinusoidal entre \(a\) y \(b\) y la fase de observación es uniforme, la PDF es

\[
g(x)=\frac{1}{\pi\sqrt{(x-a)(b-x)}},\qquad a<x<b.
\]

Los momentos son:

\[
E(X)=\frac{a+b}{2},\qquad
u^2(X)=\frac{(b-a)^2}{8}.
\]

Para \(x_0\pm a\), \(u=a/\sqrt2\), que es mayor que el valor de la distribución rectangular, \(a/\sqrt3\), porque los valores cercanos a los extremos son más probables. Un ejemplo válido exige evidencia de un ciclo aproximadamente sinusoidal y una fase no controlada, como una oscilación térmica estable. No debe asignarse una distribución arcoseno solo porque los datos “suben y bajan”.

El muestreo puede realizarse con \(U\sim R(0,1)\):

\[
X=\frac{a+b}{2}+\frac{b-a}{2}\sin\left[2\pi\left(U-\frac12\right)\right].
\]

#### 3.7 Trapecio curvilíneo para límites inexactos

Cuando los límites inferior y superior de un intervalo rectangular no se conocen exactamente, puede modelarse la distribución obtenida al promediar distribuciones rectangulares cuyos límites tienen incertidumbre. Para la construcción específica usada en JCGM 101, con límites centrales \(a,b\) y una inexactitud simétrica parametrizada por \(d\), la forma curvilínea tiene

\[
E(X)=\frac{a+b}{2},\qquad
u^2(X)=\frac{(b-a)^2}{12}+\frac{d^2}{9}.
\]

El segundo término representa el desconocimiento adicional de los límites bajo esa construcción concreta. El parámetro \(d\) no es un semiancho genérico reutilizable con cualquier modelo de límites. Debe usarse solo cuando los supuestos definidos en la implementación de JCGM 101 coincidan con la información disponible. Como JCGM 101 no está en el corpus local, no se cita una cláusula ni se pretende derivar aquí la fórmula. El redondeo digital ordinario con un paso conocido suele requerir una distribución rectangular, no un trapecio curvilíneo.

#### 3.8 Ejemplo Tipo B con especificación genérica

Suponga un ejemplo didáctico con una especificación de cero de ±0.4 nmol/mol, sin información adicional. Un ensayo independiente muestra el efecto térmico residual \(\Delta_T=A\sin\Phi\), con una amplitud \(A=0.8\) nmol/mol. El instante de medición no está sincronizado con el ciclo, por lo que la fase se modela como \(\Phi\sim R(0,2\pi)\).

- Cero, rectangular: \(u_0=0.4/\sqrt3=0.231\) nmol/mol.
- Efecto térmico sinusoidal, arcoseno: \(u_T=A/\sqrt2=0.566\) nmol/mol.

Si ambos efectos son independientes y entran aditivamente, la contribución combinada parcial es

\[
\sqrt{0.231^2+0.566^2}=0.611\ \text{nmol/mol}.
\]

La conclusión depende de las PDFs justificadas. Asignar una distribución rectangular a ambos efectos daría 0.516 nmol/mol; la diferencia no proviene de un “método conservador”, sino de un conocimiento distinto sobre los mecanismos.

---


#### 4.1 Coeficientes de sensibilidad

Para el modelo \(Y=f(X_1,\ldots,X_N)\), el coeficiente de sensibilidad de la entrada \(X_i\) es

\[
c_i=\left.\frac{\partial f}{\partial X_i}\right|_{x_1,\ldots,x_N}.
\]

La contribución estándar es

\[
u_i(y)=|c_i|u(x_i).
\]

El coeficiente convierte la unidad de la entrada en la unidad de salida. También muestra cuán sensible es el resultado a cambios pequeños. Puede calcularse analíticamente o mediante una diferencia numérica controlada. La derivada numérica debe probar su estabilidad frente al tamaño del paso.

Para el modelo simplificado de Beer–Lambert, si \(x\propto T/(\sigma LP)\), las sensibilidades relativas son

\[
\frac{c_T}{x}=\frac{1}{T},\quad
\frac{c_P}{x}=-\frac{1}{P},\quad
\frac{c_L}{x}=-\frac{1}{L},\quad
\frac{c_\sigma}{x}=-\frac{1}{\sigma}.
\]

Por tanto, para entradas independientes y parte multiplicativa,

\[
\left(\frac{u_c(x)}{x}\right)^2
\approx
\left(\frac{u(T)}{T}\right)^2+
\left(\frac{u(P)}{P}\right)^2+
\left(\frac{u(L)}{L}\right)^2+
\left(\frac{u(\sigma)}{\sigma}\right)^2+
\cdots.
\]

El término de transmitancia requiere la derivada de \(\ln D\) y puede dominar cerca de \(D=1\), lo que corresponde a una baja absorción.


#### 4.2 Ley de propagación de incertidumbre

Para las entradas independientes, se aplica:

\[
u_c^2(y)=\sum_{i=1}^{N}c_i^2u^2(x_i).
\]

Para las entradas correlacionadas, se aplica la siguiente expresión (JCGM 100 §5.2):

\[
u_c^2(y)=
\sum_{i=1}^{N}c_i^2u^2(x_i)
+2\sum_{i=1}^{N-1}\sum_{j=i+1}^{N}
c_ic_j u(x_i,x_j),
\]

donde \(u(x_i,x_j)\) es la covarianza. Con coeficiente de correlación \(r_{ij}\):

\[
u(x_i,x_j)=r_{ij}u(x_i)u(x_j).
\]

La forma matricial es:

\[
u_c^2(y)=\mathbf{c}^\mathsf{T}\mathbf{U}_x\mathbf{c}.
\]

La correlación puede aumentar o reducir la incertidumbre, según los signos de la sensibilidad y de la covarianza. No debe fijarse en cero por falta de cálculo si las entradas comparten una calibración, un sensor, una corrección o datos. La falta de información sobre la correlación es un problema del modelo que debe investigarse o tratarse mediante un análisis de sensibilidad.


#### 4.3 Doble conteo: GUM §4.3.10

GUM §4.3.10 advierte que debe evitarse contar dos veces el mismo componente. El riesgo aparece al incorporar simultáneamente:

- incertidumbre de certificado y otra especificación ya incluida en ese certificado;
- repetibilidad observada y resolución, cuando resolución ya se manifiesta plenamente en dispersión;
- deriva dentro de periodo de calibración y datos de reproducibilidad que ya incluyen esa deriva;
- incertidumbre de patrón en cada punto y matriz de calibración que ya fue ajustada usando ese patrón;
- una corrección y un efecto residual definidos sobre el mismo fenómeno.

La prevención exige un mapa de las fuentes y el linaje de cada dato. Para cada componente deben responderse tres preguntas:

1. ¿Qué efecto físico representa?
2. ¿Dónde aparece en el modelo?
3. ¿Está contenido total o parcialmente en otra estimación?

Ejemplo: el certificado del patrón informa una incertidumbre expandida que incluye la repetibilidad interna, la presión, la temperatura y la fotometría. El presupuesto de transferencia debe incorporar la incertidumbre certificada como un conjunto, salvo que el certificado permita una desagregación coherente. Agregar nuevamente presión y temperatura internas del patrón duplicaría componentes.
## 4. Ejercicio / actividad

### 4 Ejercicio/actividad — 0:38 a 0:50; acumulado 0:50 (12 min)

#### Conversión y combinación de especificaciones del Sabio Model 2030

**Organización:** parejas; 9 min de trabajo y 3 min de puesta en común.

**Enunciado listo para entregar:** A partir de la ficha Sabio Model 2030, complete la tabla. Para cada componente, indique el método Tipo A/B, la PDF o interpretación, el límite absoluto cuando corresponda y la incertidumbre estándar en ppb. Luego combine las cuatro contribuciones en cuadratura, suponiendo independencia y \(c_i=1\). Finalmente, escriba una advertencia de una línea sobre posible doble conteo o falta de evidencia y responda la pregunta de cobertura.

**Datos:**

- ruido de cero: **0.6 ppb RMS**;
- deriva límite de cero: **<1.0 ppb/24 h**;
- linealidad: **±1 % de escala completa (FS)**;
- exactitud del generador: **±1 % del punto seleccionado (setpoint)**;
- rango asignado: **0–200 ppb**;
- punto seleccionado: **120 ppb**.

| Componente | Información original | Tipo A/B | PDF o interpretación | Conversión a \(u\) estándar | \(u\) (ppb) | ¿Cubierta por otra cifra? |
|---|---|---|---|---|---:|---|
| Ruido | 0.6 ppb RMS |  |  |  |  |  |
| Deriva de cero | <1.0 ppb/24 h |  |  |  |  |  |
| Linealidad | ±1 % FS; FS = 200 ppb |  |  |  |  |  |
| Generador | ±1 % setpoint; setpoint = 120 ppb |  |  |  |  |  |

\[
u_c=\sqrt{u_{ruido}^2+u_{deriva}^2+u_{linealidad}^2+u_{generador}^2}.
\]

**Pregunta final:** si se dispusiera de una cifra de precisión intermedia de verificaciones que incluyera ruido y deriva, ¿qué filas no podrían mantenerse automáticamente? No recalcule el total para ese escenario; identifique cobertura y evidencia faltante.

**Supuestos didácticos:** trate el RMS como incertidumbre estándar bajo condiciones compatibles; trate los tres límites como rectangulares; use las especificaciones como evaluaciones Tipo B. La independencia se adopta solo para practicar la combinación y debe revisarse en un presupuesto real.

**Resultado esperado:** cuatro conversiones justificadas, un total combinado con unidad y una advertencia como: «Antes de aceptar el total, debe comprobarse si ruido, linealidad o exactitud del generador se solapan y si las condiciones de la ficha corresponden al uso real». No se exige incertidumbre expandida ni covarianza.


## 5. Solucionario

## Solución M3 — Ejercicio Sabio 2030

### 1. Enunciado resumido

Convierta en incertidumbres estándar las especificaciones de ruido, deriva de cero, linealidad y generador del Sabio Model 2030. Para cada componente, indique Tipo A/B, PDF, tratamiento, unidad, supuesto justificativo y posible cobertura por otra cifra. Combine las cuatro componentes para caso base. Después evalúe, sin recalcular, qué filas no pueden mantenerse automáticamente si precisión intermedia incluye ruido y deriva.

### 2. Solución paso a paso

#### 1. Ruido de cero

**Información original:**

\[
0.6\ \text{ppb RMS}
\]

1. Como **supuesto didáctico explícito**, el valor RMS se interpreta como incertidumbre estándar del ruido de una indicación individual, únicamente si definición, promedio y condiciones son compatibles.
2. El ejercicio adopta una **PDF normal centrada en cero como supuesto didáctico**; el dato RMS por sí solo no demuestra normalidad ni media cero. En un caso real debe verificarse definición y evidencia antes de asignar la forma.
3. Como el dato ya representa una desviación estándar, no se aplica divisor adicional:

\[
u_{\mathrm{ruido}}=0.6\ \text{ppb}.
\]

No se divide por \(\sqrt{3}\), porque no se proporcionó un intervalo de límites equiprobables. Tampoco se divide por \(\sqrt{n}\), porque el ejercicio caracteriza una indicación individual y no la media de \(n\) observaciones independientes.

#### 2. Deriva de cero

**Información original:**

\[
|\delta_{\mathrm{deriva}}|<1.0\ \text{ppb en 24 h}.
\]

1. El límite se representa mediante el intervalo simétrico:

\[
-1.0\ \text{ppb}\leq \delta_{\mathrm{deriva}}\leq +1.0\ \text{ppb}.
\]

2. Se propone una **PDF rectangular**. Esta elección se justifica por máxima entropía: si solo se conocen límites finitos y no existe información que favorezca algún valor dentro del intervalo, la distribución uniforme es la PDF de máxima entropía sobre ese soporte.
3. El semiancho es:

\[
a_{\mathrm{deriva}}=1.0\ \text{ppb}.
\]

4. La incertidumbre estándar de una PDF rectangular es:

\[
u_{\mathrm{deriva}}=\frac{a_{\mathrm{deriva}}}{\sqrt{3}}
=\frac{1.0\ \text{ppb}}{\sqrt{3}}
=0.57735\ \text{ppb}
\approx 0.577\ \text{ppb}.
\]

El intervalo temporal de 24 h forma parte de la condición de validez de esta componente; el valor calculado corresponde al límite especificado para ese periodo.

#### 3. Linealidad

**Información original:**

\[
\pm1\ \%\ \mathrm{FS},
\qquad
\mathrm{FS}=200\ \text{ppb}.
\]

1. La especificación está referida a la escala completa, no al punto seleccionado.
2. Se convierte el porcentaje a fracción adimensional:

\[
1\ \%=\frac{1}{100}=0.01.
\]

3. El semiancho absoluto del intervalo de linealidad es:

\[
a_{\mathrm{lin}}=0.01\times 200\ \text{ppb}=2.0\ \text{ppb}.
\]

Por tanto:

\[
-2.0\ \text{ppb}\leq \delta_{\mathrm{lin}}\leq +2.0\ \text{ppb}.
\]

4. Se propone una **PDF rectangular**. Por máxima entropía, la distribución uniforme es la elección que añade menos información no disponible cuando solo se conocen los límites y ningún valor interno es más plausible que otro.
5. La incertidumbre estándar es:

\[
u_{\mathrm{lin}}=\frac{a_{\mathrm{lin}}}{\sqrt{3}}
=\frac{2.0\ \text{ppb}}{\sqrt{3}}
=1.15470\ \text{ppb}
\approx 1.155\ \text{ppb}.
\]

#### 4. Exactitud del generador

**Información original:**

\[
\pm1\ \%\ \text{del setpoint},
\qquad
C_{\mathrm{set}}=120\ \text{ppb}.
\]

1. La especificación se aplica al punto seleccionado de \(120\ \text{ppb}\), no a la escala completa.
2. Se convierte el porcentaje a fracción adimensional:

\[
1\ \%=0.01.
\]

3. El semiancho absoluto es:

\[
a_{\mathrm{gen}}=0.01\times120\ \text{ppb}=1.20\ \text{ppb}.
\]

Por tanto:

\[
-1.20\ \text{ppb}\leq \delta_{\mathrm{gen}}\leq +1.20\ \text{ppb}.
\]

4. Se propone una **PDF rectangular**. Esta es la PDF de máxima entropía cuando la información disponible se limita a un intervalo finito y no permite asignar mayor plausibilidad a posiciones particulares dentro de él.
5. La incertidumbre estándar es:

\[
u_{\mathrm{gen}}=\frac{a_{\mathrm{gen}}}{\sqrt{3}}
=\frac{1.20\ \text{ppb}}{\sqrt{3}}
=0.69282\ \text{ppb}
\approx 0.693\ \text{ppb}.
\]

#### 5. Combinación del caso base

Bajo supuesto didáctico de independencia y \(c_i=1\):

\[
\begin{aligned}
u_c&=\sqrt{0.600^2+0.57735^2+1.15470^2+0.69282^2}\\
&=\sqrt{2.50667}\ \text{ppb}\\
&=1.583\ \text{ppb}.
\end{aligned}
\]

Este total corresponde solo a cuatro filas documentales del caso base. No demuestra por sí solo ausencia de solapamiento.

#### 6. Cobertura por precisión intermedia hipotética

| Fila | ¿Puede quedar cubierta? | Decisión |
|---|---|---|
| Ruido | Sí, si precisión intermedia incluye dispersión de lecturas bajo mismo promedio y condiciones | No mantener automáticamente; documentar cobertura |
| Deriva de cero | Sí, si verificaciones abarcan periodo y cambios de cero pertinentes | No mantener automáticamente; documentar cobertura temporal |
| Linealidad | No necesariamente | Mantener solo si precisión intermedia no incorpora falta de ajuste en intervalo completo |
| Generador | No necesariamente; depende de si patrón/generación formó parte del QC | Revisar certificado, montaje y diseño del QC |

No se recalcula total híbrido porque no se entrega valor numérico de precisión intermedia ni cobertura completa. Regla correcta: sustituir filas cubiertas y sumar solo fuentes externas o no representadas.

### 3. Resultado final destacado

| Componente | Información original | Tipo A/B | PDF propuesta y justificación por información disponible | Conversión a incertidumbre estándar | Incertidumbre estándar | ¿Cubierta por otra cifra? |
|---|---|---|---|---|---:|---|
| Ruido de cero | \(0.6\ \text{ppb RMS}\) | Tipo B | Normal adoptada como supuesto didáctico; RMS compatible | RMS se trata como incertidumbre estándar; divisor \(1\) | \(0.600\ \text{ppb}\) | Sí, si cifra global incluye mismo ruido y promedio |
| Deriva de cero | \(<1.0\ \text{ppb}/24\ \text{h}\) | Tipo B | Rectangular: solo se conocen límites y no se favorecen valores internos | \(1.0\ \text{ppb}/\sqrt{3}\) | \(0.577\ \text{ppb}\) | Sí, si cifra global cubre deriva y periodo |
| Linealidad | \(\pm1\ \%\ \mathrm{FS}\), \(\mathrm{FS}=200\ \text{ppb}\) | Tipo B | Rectangular: solo se conoce intervalo finito | \((0.01\times200\ \text{ppb})/\sqrt{3}\) | \(1.155\ \text{ppb}\) | No automáticamente |
| Generador | \(\pm1\ \%\) del setpoint, setpoint \(=120\ \text{ppb}\) | Tipo B | Rectangular: solo se conoce intervalo finito | \((0.01\times120\ \text{ppb})/\sqrt{3}\) | \(0.693\ \text{ppb}\) | Depende de diseño de QC |

> **Resultado final destacado:** \(u_{\mathrm{ruido}}=0.600\ \text{ppb}\), \(u_{\mathrm{deriva}}=0.577\ \text{ppb}\), \(u_{\mathrm{linealidad}}=1.155\ \text{ppb}\) y \(u_{\mathrm{generador}}=0.693\ \text{ppb}\). Las cuatro componentes quedan expresadas como incertidumbres estándar y producen \(u_c\approx1.583\ \text{ppb}\) para caso base. Ante precisión intermedia que incluya ruido y deriva, esas filas no se mantienen automáticamente; no se calcula nuevo total sin dato y cobertura.

### 4. Criterios de valoración

#### Completa

- Identifica el ruido RMS como incertidumbre estándar de \(0.6\ \text{ppb}\), sin dividirlo por \(\sqrt{3}\) ni por \(\sqrt{n}\).
- Clasifica las cuatro evaluaciones como Tipo B; adopta normal para ruido solo como supuesto didáctico compatible y rectangular para los tres límites por la información disponible.
- Usa exactamente \(\mathrm{FS}=200\ \text{ppb}\) para la linealidad y el setpoint de \(120\ \text{ppb}\) para el generador.
- Presenta explícitamente los semianchos, divisores, operaciones, resultados y unidades.
- Obtiene, con redondeo coherente, \(0.600\), \(0.577\), \(1.155\) y \(0.693\ \text{ppb}\), y \(u_c\approx1.583\ \text{ppb}\) para caso base.
- Identifica ruido y deriva como filas potencialmente cubiertas por precisión intermedia y evita recalcular escenario sin datos.

#### Parcial

- El procedimiento conceptual es correcto, pero existe un error aritmético menor, una unidad omitida o una justificación incompleta de máxima entropía.
- Confunde de forma aislada escala completa y setpoint, pero muestra correctamente cómo convertir un límite porcentual rectangular a incertidumbre estándar.
- Presenta resultados correctos sin hacer explícito uno de los pasos intermedios requeridos.

#### Incorrecta

- Divide el valor RMS por \(\sqrt{3}\) o por \(\sqrt{n}\) sin fundamento.
- Usa un valor de escala completa distinto de \(200\ \text{ppb}\), aplica la linealidad al setpoint o aplica la especificación del generador a la escala completa.
- Trata los límites como incertidumbres estándar sin convertirlos, asigna PDFs sin justificación compatible con la información disponible o mezcla unidades.
- Omite combinación del caso base o recalcula escenario hipotético sin valor ni cobertura de precisión intermedia.

### 5. Errores esperables del participante y notas para el instructor

- Recalcar que RMS se acepta aquí como desviación estándar del ruido de una indicación individual bajo las condiciones de la ficha; no es un límite rectangular.
- Hacer que las personas participantes distingan verbalmente \(1\ \%\) de escala completa, que produce \(2.0\ \text{ppb}\), de \(1\ \%\) del setpoint, que produce \(1.20\ \text{ppb}\).
- Señalar que máxima entropía no significa elegir siempre una PDF rectangular: con media y varianza conocidas y soporte no acotado, conduce a la normal; con solo límites finitos y ausencia de preferencias internas, conduce a la uniforme.
- Mantener trazabilidad de las cuatro componentes; combinar solo caso base. Escenario con precisión intermedia se resuelve por lógica de cobertura, no inventando total.
- Aceptar pequeñas diferencias por redondeo si los valores sin redondear y las unidades son correctos.


## 6. Cierre, errores frecuentes y transición

### 5 Errores frecuentes y preguntas típicas — 0:50 a 0:52; acumulado 0:52 (2 min)

1. **“Tipo A significa aleatorio y Tipo B sistemático”.** No; clasifican el método de evaluación.
2. **Dividir todo por \(\sqrt3\).** Solo se usa para límites modelados con PDF rectangular; un RMS compatible ya puede ser una incertidumbre estándar.
3. **Dividir por \(\sqrt n\) sin definir el resultado.** Solo corresponde a la media de \(n\) observaciones aproximadamente independientes bajo condiciones estables.
4. **Confundir 1 % FS con 1 % de la lectura.** FS se aplica a la escala completa; el porcentaje del setpoint se aplica al valor seleccionado.
5. **Sumar incertidumbres estándar linealmente.** Las contribuciones independientes se combinan en cuadratura.
6. **Agregar todas las cifras disponibles.** Primero se revisa si dos filas describen el mismo efecto o si una ya está incluida en el certificado.
7. **Tomar una prueba de sesgo no significativa como prueba de sesgo cero.** Ausencia de significancia no demuestra ausencia de sesgo.
8. **Dividir una precisión global en fuentes ficticiamente independientes.** Mantenga agrupación y cobertura observadas.
9. **Elegir la especificación más conservadora sin comprobar pertinencia.** Conservadurismo no corrige incompatibilidad de condiciones.
10. **Incluir una falla o equivocación como incertidumbre.** Investigue y controle operación inválida.


### 6 Cierre y transición — 0:52 a 0:54; acumulado 0:54 (2 min)

Pida al grupo repetir la secuencia en voz alta: **identificar efecto y evidencia; decidir A/B; asignar PDF; convertir a estándar; declarar qué cubre; depurar duplicados; combinar si la independencia es defendible**.

En M4 se aplicará esta secuencia a ruido RMS, límites rectangulares e incertidumbre expandida de un certificado en un presupuesto Tipo B de un analizador de O₃. M5 reutilizará la desviación estándar para comparar ciclos. M7 retomará la triangular publicada, las sensibilidades del modelo y, ya de forma explícita, la covarianza.

**Enlace con la práctica:** en la práctica de laboratorio (contenido aparte del curso), `practica/E01_ruido_cero.md` convierte esta distinción en evidencia propia: la serie de 1 s y las medias de 1 min de cero permiten comparar directamente `s` con `s/√n_ef`, calcular la autocorrelación descrita en §3.2 y obtener un `u₀` experimental que M4 y E15 usan como término absoluto.

