# M5 — Patrones de transferencia: calibración multipunto, deriva y verificación — material integrado

> Documento autocontenido: ficha y objetivos, páginas en orden, material técnico pertinente del handout, actividad y solucionario.

## 1. Ficha y objetivos

### 1. Ficha

- **Duración:** 68 min.
- **Posición en el curso:** módulo 5 del recorrido obligatorio; sigue al presupuesto de incertidumbre del analizador y precede al módulo obligatorio M6 sobre NO/NO₂/NOₓ. El taller integrador corresponde a M7.
- **Prerrequisitos:** M1–M4. La persona participante debe reconocer la cadena de trazabilidad del ozono, interpretar un modelo de medición, distinguir evaluaciones Tipo A y Tipo B, y comprender incertidumbre estándar, sensibilidad y presupuesto de incertidumbre.
- **Materiales:** proyector o pantalla; calculadora, hoja de cálculo o software estadístico; `cursov2/datasets/dataset_verificacion_multipunto.csv`; `cursov2/datasets/dataset_metadata.md`; certificado simulado incluido en el enunciado; hoja o archivo para registrar regresión, diferencias y residuos.
- **Fuentes principales:** USEPA P1016Y93, §§4–5 y App. A; USEPA, *SOP for Calibrators*, §12; CARB, *Performance Audits Using a Portable Ozone Transfer Standard*, v5, App. C, §§C.7–C.9; JCGM GUM-6:2020, §10.6; USEPA, *Quality Assurance Handbook for Air Pollution Measurement Systems*, vol. II, §12.4.
- **Idea fuerza:** verificar no es ajustar hasta obtener coincidencia; es conservar el estado encontrado y obtener evidencia de que la relación metrológica permanece aceptable bajo un criterio declarado.


### 2. Objetivos específicos

Al finalizar el módulo, la persona participante podrá:

1. **Distinguir** calibración, verificación, reverificación y ajuste, explicando qué evidencia se pierde cuando se interviene el instrumento antes de registrar su estado encontrado.
2. **Corregir** la indicación de una referencia mediante la pendiente y el intercepto de su certificado, conservando por separado los datos originales y los valores corregidos.
3. **Calcular e interpretar** diferencias por punto, pendiente, intercepto y residuos para cada ciclo de una comparación multipunto.
4. **Evaluar** la estabilidad entre tres ciclos mediante la dispersión de pendientes e interceptos y reconocer indicios de deriva, curvatura o estabilización insuficiente.
5. **Emitir y documentar** una decisión de conformidad según límites explícitos, identificando el requisito decisivo y una comprobación técnica previa a cualquier ajuste.
6. **Evaluar** qué componentes cubren la regresión, el residual y la repetición entre ciclos.
7. **Separar** datos de validación o verificación usados para conformidad de aquellos usados para cuantificar incertidumbre.
8. **Reconocer** incertidumbre de predicción, dependencia con nivel y ramas no cubiertas por el ajuste.


## 2. Páginas del módulo

## M5 — Página 01 — Bloque 0–8 min — Verificación, calibración y estado encontrado.

- **Sesión:** M5
- **Fuente:** [`modulos/M5_patrones_transferencia.md`](../modulos/M5_patrones_transferencia.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

**Bloque 0–8 min — Verificación, calibración y estado encontrado.**

Comience con una pregunta: “Si ajustamos el instrumento antes de comparar, ¿qué sabemos sobre su desempeño durante el periodo anterior?”. Recoja dos o tres respuestas y establezca la distinción. La **calibración** determina una relación entre indicaciones y valores de referencia, junto con información para interpretar el resultado. La **verificación** aporta evidencia de que se cumplen requisitos especificados. La **reverificación** comprueba que la relación previamente establecida continúa siendo válida. El **ajuste** modifica la respuesta del instrumento y, por ello, no debe confundirse con la observación independiente de su desempeño.

**Elemento técnico incorporado en este punto:**

##### Elemento técnico del handout — §1.5
##### 1.5 Trazabilidad metrológica

La trazabilidad metrológica es la propiedad de un resultado por la cual este puede relacionarse con una referencia mediante una cadena documentada e ininterrumpida de calibraciones, cada una de las cuales contribuye a la incertidumbre. En los sistemas de ozono, la cadena típica enlaza una referencia UV de orden superior, un patrón de transferencia y un analizador.

La trazabilidad exige más que un certificado vigente. Requiere:

1. mensurando compatible en cada nivel;
2. procedimiento de transferencia definido;
3. incertidumbres incorporadas en cada enlace;
4. control de estabilidad entre calibraciones;
5. identificación de correcciones, unidades y condiciones;
6. evidencia de competencia y validez de calibraciones.

Si el mismo patrón, la misma sección eficaz, el mismo sensor de presión o la misma función de calibración intervienen en varios resultados, existe una fuente común. Esa dependencia debe conservarse como covarianza, especialmente al comparar puntos o calcular diferencias.

---

Un patrón de transferencia lleva un valor de referencia desde un sistema de mayor jerarquía hasta otro instrumento o lugar. Su utilidad depende de una relación documentada, de una incertidumbre adecuada al propósito y de la estabilidad entre calibraciones. Un certificado vigente no elimina la necesidad de controlar lo ocurrido desde su emisión.

Lea y explique esta cita exacta: “A candidate transfer standard must pass all the requirements below before being used for O3 measurement activities.” La frase exige evidencia previa y criterios, no confianza basada únicamente en que el equipo entrega valores plausibles (USEPA, *Transfer Standards for the Calibration of Air Monitoring Analyzers for Ozone*, P1016Y93, §4.1, p. física 33).


## M5 — Página 02 — Bloque 8–18 min — Diseño de una comparación multipunto.

- **Sesión:** M5
- **Fuente:** [`modulos/M5_patrones_transferencia.md`](../modulos/M5_patrones_transferencia.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

**Bloque 8–18 min — Diseño de una comparación multipunto.**

Explique que un diseño útil separa **nivel**, **ciclo** y **tiempo**. Cada ciclo incluye el cero y varios niveles distribuidos en el intervalo de uso. El cero identifica desplazamientos aditivos; los niveles bajos permiten evaluar diferencias absolutas; los niveles medios sostienen la estimación de la relación; y los niveles altos revelan diferencias proporcionales o curvatura. Repetir ciclos permite distinguir estabilidad de una secuencia aislada.

P1016Y93 establece para la verificación un mínimo de tres ciclos estables, cada uno con cero y al menos seis concentraciones superiores a cero. Su apéndice indica exactamente: “A verification consists of three (3) testing cycles (performed independently) in which the candidate standard’s measurements are compared to those of the bench standard” (P1016Y93, §4.4.1 y App. A, pp. físicas 37 y 59).

Presente los controles del montaje: calentamiento, acondicionamiento de líneas, aire cero, longitud y material de tubería, ausencia de fugas, flujo excedente, presión, temperatura y criterio de estabilidad. CARB advierte: “Incorrect venting of bypass flow will affect the total flow presented to the station and may introduce ambient air into the test path” (CARB, v5, App. C, §C.7.2, p. física 12). Una discrepancia puede originarse en el patrón, el equipo evaluado o la instalación; no debe atribuirse automáticamente a uno de ellos.

La pertinencia de datos de desempeño depende del intervalo, matriz o composición, T/P/humedad, operadores y días, equipos, mantenimiento y recalibración, estabilidad del patrón y procedimiento de cálculo. Una dispersión pequeña obtenida en un único día no representa precisión intermedia anual. Esta revisión aplica QUAM cap. 7, pp. editoriales 16–25 (PDF pp. 22–31).

El registro mínimo por punto comprende fecha y hora, ciclo, nivel nominal, indicaciones de referencia y equipo evaluado, temperatura, presión, flujo, configuración, tiempo de estabilización e incidencias. El SOP de calibradores aporta una regla operativa: “It is recommended to wait for a good stability (less than 1 ppb change in 5 minutes) before calibrating the point instead of calibrating the point consecutively until the point becomes stable” (USEPA, *SOP for Calibrators*, §12.3.3.1.7, p. física 10). La cifra pertenece a ese procedimiento; el principio transferible consiste en demostrar estabilidad antes de registrar o ajustar.


## M5 — Página 03 — Bloque 18–28 min — Corrección por certificado, regresión y residuos.

- **Sesión:** M5
- **Fuente:** [`modulos/M5_patrones_transferencia.md`](../modulos/M5_patrones_transferencia.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

**Bloque 18–28 min — Corrección por certificado, regresión y residuos.**

Corrija primero la referencia según el certificado simulado:

\[
X=\frac{I_{ref}-b}{m},
\]

Conserve columnas distintas para indicación original, \(X\) corregida, diferencia y predicción; nunca sobrescriba los datos.

Para cada ciclo se ajusta

\[
y_i=b_0+m_0X_i+e_i,
\]

La pendiente \(m_0\) informa del efecto proporcional, el intercepto \(b_0\) del aditivo y el residuo \(e_i\) de lo no explicado. \(R^2\) no cuantifica incertidumbre.

**GUM H.3 — recta media.** Se adapta su ejemplo de corrección de termómetro a la respuesta del UUT: \(t=X\), \(b(t)=y_1+y_2(t-t_0)\). OLS supone residuos independientes de igual varianza y eje \(X\) de incertidumbre despreciable; no incorpora automáticamente el certificado ni dependencias compartidas. Con \(\theta_k=t_k-t_0\), \(e_k=y_k-b(t_k)\):

\[
s^2=\frac{\sum e_k^2}{n-2},\quad D=n\sum\theta_k^2-(\sum\theta_k)^2,\quad
u^2(y_1)=\frac{s^2\sum\theta_k^2}{D},\quad
u^2(y_2)=\frac{ns^2}{D},\quad
r(y_1,y_2)=-\frac{\sum\theta_k}{\sqrt{n\sum\theta_k^2}}.
\]

Para \(b(t)=y_1+y_2(t-t_0)\),

\[
u_c^2[b(t)]=u^2(y_1)+(t-t_0)^2u^2(y_2)+2(t-t_0)u(y_1)u(y_2)r(y_1,y_2).
\]

Al centrar \(t_0=\bar t\), \(\sum\theta_k=0\), \(r=0\) y desaparece solo el término cruzado. La dispersión de una lectura individual se modela aparte.

**EN — falta de ajuste.** Ajuste con todos los puntos, incluido cero; calcule \(r_c=\bar y_c-(A+Bc)\), \(r_{c,rel}=100r_c/c\) para \(c>0\), \(r_{max}=\max|r_{c,rel}|\) y

\[
u_{l,lh}=\frac{r_{max}}{100}\frac{l_h}{\sqrt3}.
\]

Es una contribución rectangular de desempeño, no la covarianza de la recta media. El cero se evalúa aparte en nmol/mol; 4 % es criterio, no dato automático. Annex A pide al menos seis niveles incluido cero y cinco réplicas por nivel: el CSV de tres ciclos solo ilustra el cálculo. Para el mismo efecto **no sume GUM y EN**; documente objetivo y cobertura. SOL_M5, §7, desarrolla el ejemplo; handout, «Curva de calibración», amplía supuestos sin añadir actividad.

**Fuentes:** GUM H.3, pp. físicas 97–101; EN 14625 Annex A, pp. 50–51, Tabla 1, pp. 19–20 y E.3.2/E.11, p. 64; EN 14211 Annex A, pp. 55–56 y E.3.2/E.11, p. 70.

**Apoyo opcional de lectura — no añade actividad.** Selección de residuos de [SOL_M5, §2, paso 3](../modulos/soluciones/SOL_M5.md), calculada con el [CSV sintético existente](../datasets/dataset_verificacion_multipunto.csv): OLS sin ponderar, ocho filas por ciclo, ambos ceros incluidos; \(X=(I_{ref}+0.4)/1.003\), \(e=y-(b_0+m_0X)\). Residuos en nmol/mol; cifras conservadas del cálculo existente.

| Orden en ciclo | Nominal (nmol/mol) | Ciclo 1 | Ciclo 2 | Ciclo 3 |
|---:|:---|---:|---:|---:|
| 1 | 0 previo | −0.1624 | −0.1147 | +0.2722 |
| 5 | 100 | +0.0739 | −0.3661 | +0.4728 |
| 7 | 180 | −0.3781 | +0.1068 | −0.5497 |
| 8 | 0 posterior | +0.2029 | +0.2042 | −0.9320 |

Compare niveles y ciclos: 180 nmol/mol no conserva el mismo signo; destaca el cero posterior del ciclo 3. El CSV tiene `timestamp` **simulado**; aquí se usa orden, no tiempo real. Nivel y orden ascendente se confunden: los patrones orientan la investigación, pero no demuestran curvatura ni deriva histórica. Mantenga todos los requisitos de conformidad: una relación casi perfectamente lineal puede conservar una pendiente inaceptable, un intercepto importante o diferencias por punto fuera del límite.

**Consulta opcional del handout — fuera del libreto de 10 min:**

##### Elemento técnico del handout — §2.1
##### 2.1 Media, desviación estándar e incertidumbre de la media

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

##### Elemento técnico del handout — §2.4
##### 2.4 Autocorrelación y tamaño de muestra efectivo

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

## M5 — Página 04 — Bloque 28–38 min — Estabilidad, deriva y decisión de ajustar.

- **Sesión:** M5
- **Fuente:** [`modulos/M5_patrones_transferencia.md`](../modulos/M5_patrones_transferencia.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

**Bloque 28–38 min — Estabilidad, deriva y decisión de ajustar.**

Compare tres escalas temporales: variación dentro de un punto, diferencias entre ciclos y cambio entre verificaciones separadas. La deriva puede actuar sobre cero, pendiente, dispersión o varios elementos a la vez. La desviación estándar de las pendientes y de los interceptos entre ciclos proporciona una comprobación sencilla de estabilidad durante la verificación, pero no sustituye la historia de calibraciones.

**Elemento técnico incorporado en este punto:**

##### Elemento técnico del handout — §2.1
##### 2.1 Media, desviación estándar e incertidumbre de la media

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

##### Elemento técnico del handout — §2.2
##### 2.2 Grados de libertad

Para una estimación de la varianza basada en \(n\) observaciones independientes, los grados de libertad suelen ser

\[
\nu=n-1.
\]

Los grados de libertad reflejan la cantidad de información usada para estimar la incertidumbre, no el número de cifras ni el número de componentes. Son necesarios al seleccionar el factor de cobertura y al calcular los grados efectivos mediante Welch–Satterthwaite.

Para una evaluación Tipo B, los grados de libertad pueden considerarse infinitos si la incertidumbre se conoce con alta fiabilidad y no depende de una muestra finita. Si el conocimiento es débil, el GUM permite asignar grados de libertad finitos mediante un juicio sobre la fiabilidad de \(u(x_i)\), pero la asignación debe documentarse y no debe convertirse en una precisión ficticia.

JCGM GUM-6 declara: “Whenever the standard is used, it is necessary to update its value and standard uncertainty reflecting the possible change in the measurement standard since it was last calibrated” (JCGM GUM-6:2020, §10.6.1). La historia temporal puede justificar un modelo de deriva y una predicción al tiempo de uso; esa predicción también posee incertidumbre y puede constituir extrapolación.

Use enfoque híbrido de QUAM: QC histórico puede estimar precisión intermedia; auditorías o comparaciones independientes pueden estimar sesgo; incertidumbre del patrón, pérdidas de línea y ramas no cubiertas se añaden aparte. Una prueba de sesgo no significativa no demuestra sesgo cero. Fuente: QUAM §§7.7–7.9, pp. editoriales 18–22 (PDF pp. 24–28), y ejemplo A4, pp. editoriales 60–71 (PDF pp. 66–77).

Explique por qué ajustar con frecuencia puede empeorar la evidencia. La USEPA señala: “Performing frequent adjustments to provide the ‘most accurate data possible’ can sometimes be self-defeating and result in additional measurement uncertainty” (*Quality Assurance Handbook*, vol. II, §12.4). Si una verificación cumple, se conserva el estado y se documenta. Si falla, primero se revisan referencia, certificado, aire cero, tubería, flujo, presión, temperatura, estabilización, factores internos y mantenimiento. Solo después se decide repetir, reparar, ajustar o recalibrar conforme al procedimiento autorizado.


## M5 — Página 05 — Bloque 60–68 min — Puesta en común y síntesis posterior al ejercicio.

- **Sesión:** M5
- **Fuente:** [`modulos/M5_patrones_transferencia.md`](../modulos/M5_patrones_transferencia.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

**Bloque 60–68 min — Puesta en común y síntesis posterior al ejercicio.**

Solicite a dos grupos que comuniquen únicamente cuatro elementos: decisión, requisito decisivo, patrón de residuos y comprobación previa al ajuste. Contraste datos, criterio, interpretación y acción: los datos muestran; el criterio clasifica; la interpretación propone causas; el procedimiento autoriza acciones. Una causa posible no debe escribirse como hecho confirmado.

Cierre el bloque con la secuencia de baja fricción: **corregir la referencia, conservar los originales, evaluar todos los puntos y ciclos, inspeccionar residuos, aplicar el criterio predefinido y documentar antes de intervenir**. P1016Y93 resume el deber documental: “Ensure all documentation is complete and all records are saved to the appropriate data storage system” (§5.1, p. física 40).


#### 3. Elementos técnicos del handout

#### Curva de calibración: dos métodos

Para una regresión lineal OLS con residuos independientes de igual varianza y eje de referencia de incertidumbre despreciable, GUM H.3 (ejemplo de correcciones de un termómetro) parametriza la recta como \(b(t)=y_1+y_2(t-t_0)\), con \(\theta_k=t_k-t_0\), residuos \(e_k=y_k-b(t_k)\),

\[
s^2=\frac{\sum e_k^2}{n-2},\quad D=n\sum\theta_k^2-(\sum\theta_k)^2,
\]
\[
u^2(y_1)=\frac{s^2\sum\theta_k^2}{D},\quad u^2(y_2)=\frac{ns^2}{D},\quad
r(y_1,y_2)=-\frac{\sum\theta_k}{\sqrt{n\sum\theta_k^2}}.
\]

La incertidumbre estándar de la respuesta de la **recta media** es

\[
u_c^2[b(t)]=u^2(y_1)+(t-t_0)^2u^2(y_2)+2(t-t_0)u(y_1)u(y_2)r(y_1,y_2).
\]

Con \(t_0=\bar t\), \(\sum\theta_k=0\), por lo que \(r=0\) y desaparece el término cruzado; la incertidumbre de la recta no desaparece. Esta ecuación no incluye por sí sola la dispersión de una lectura individual, que se modela aparte según el mensurando.

EN 14625 y EN 14211 ajustan la recta con todos los puntos, incluido cero, y calculan residuos de las medias por nivel: \(r_c=\bar y_c-(A+Bc)\), \(r_{c,rel}=100r_c/c\) para \(c>0\), \(r_{max}=\max|r_{c,rel}|\); el residuo en cero se evalúa aparte en nmol/mol. Annex A especifica al menos seis niveles **incluido cero** y cinco repeticiones por nivel. Para el presupuesto, \(u_{l,lh}=(r_{max}/100)l_h/\sqrt3\), contribución rectangular; el criterio de aceptación \(4\%\) no es un dato automático. GUM H.3 cuantifica parámetros/covarianza de la recta media; EN caracteriza falta de ajuste en su evaluación de desempeño. No se suman como dos filas del mismo efecto; solo cabe combinar efectos distintos, sin solapamiento demostrado. El ejemplo sintético reproducible está en SOL_M5, §7. (GUM H.3, pp. físicas 97–101; EN 14625, Annex A, pp. 50–51, Tabla 1, pp. 19–20 y E.3.2, ecuación E.11, p. 64; EN 14211, Annex A, pp. 55–56 y E.3.2, ecuación E.11, p. 70.)

#### 1.5 Trazabilidad metrológica

La trazabilidad metrológica es la propiedad de un resultado por la cual este puede relacionarse con una referencia mediante una cadena documentada e ininterrumpida de calibraciones, cada una de las cuales contribuye a la incertidumbre. En los sistemas de ozono, la cadena típica enlaza una referencia UV de orden superior, un patrón de transferencia y un analizador.

La trazabilidad exige más que un certificado vigente. Requiere:

1. mensurando compatible en cada nivel;
2. procedimiento de transferencia definido;
3. incertidumbres incorporadas en cada enlace;
4. control de estabilidad entre calibraciones;
5. identificación de correcciones, unidades y condiciones;
6. evidencia de competencia y validez de calibraciones.

Si el mismo patrón, la misma sección eficaz, el mismo sensor de presión o la misma función de calibración intervienen en varios resultados, existe una fuente común. Esa dependencia debe conservarse como covarianza, especialmente al comparar puntos o calcular diferencias.

---


#### 4.4 Presupuesto y contribuciones

El presupuesto debe incluir cada entrada, su estimación, la unidad, la PDF o el método, el divisor, la incertidumbre estándar, los grados de libertad, la sensibilidad, la contribución y el origen. La participación en la varianza de un componente independiente es

\[
p_i=100\frac{c_i^2u^2(x_i)}{u_c^2(y)}\ \%.
\]

Con correlaciones, el reparto simple puede ser engañoso porque los términos cruzados no pertenecen exclusivamente a una entrada. Deben informarse por separado o distribuirse con convención explícita.

La clasificación de las contribuciones orienta la mejora. Reducir un componente pequeño no cambia el resultado. Pero un componente omitido no aparece en la clasificación: la revisión física del modelo sigue siendo indispensable.


#### 7.1 Contenido mínimo

JCGM 100 §7 exige información suficiente para comprender el resultado y repetir la evaluación cuando sea necesario. La síntesis siguiente combina el contenido de §7 con la organización didáctica de este handout. El informe basado en GUM/GUF debe incluir:

1. la definición completa del mensurando;
2. la estimación \(y\) y su unidad;
3. el modelo de medición y la relación funcional;
4. las correcciones aplicadas y las constantes usadas;
5. las fuentes de incertidumbre y el método Tipo A o Tipo B;
6. los datos, certificados, especificaciones y referencias de origen;
7. las PDFs asignadas, sus parámetros y su justificación;
8. las incertidumbres estándar y los grados de libertad;
9. los coeficientes de sensibilidad y las covarianzas o correlaciones;
10. el método de propagación: GUF, MCM u otro;
11. la incertidumbre estándar combinada;
12. la incertidumbre expandida, el factor de cobertura y la probabilidad, si corresponden;
13. los extremos y el tipo de intervalo de cobertura;
14. las reglas de redondeo;
15. el análisis de la validez del modelo, sus limitaciones y sus condiciones de uso.

Como información adicional requerida para la transparencia de la implementación del MCM, se debe agregar:

- el software y su versión;
- el generador pseudoaleatorio o la biblioteca utilizada;
- el manejo de las dependencias;
- el criterio adaptativo y \(\delta\);
- el número final de ensayos;
- la evidencia de estabilización;
- el método del intervalo: probabilísticamente simétrico o más corto.


#### 7.2 Forma de expresar el resultado

Caso aproximadamente simétrico:

> Fracción molar de ozono: \(y=80.4\ \text{nmol/mol}\). Incertidumbre estándar combinada: \(u_c=0.62\ \text{nmol/mol}\). Incertidumbre expandida: \(U=1.3\ \text{nmol/mol}\), con \(k=2.09\), correspondiente a probabilidad de cobertura aproximada de 95 % y \(\nu_{eff}=19\). Resultado: \((80.4\pm1.3)\ \text{nmol/mol}\).

Caso asimétrico MCM:

> Fracción molar de ozono estimada: \(80.5\ \text{nmol/mol}\). Incertidumbre estándar: \(0.65\ \text{nmol/mol}\). Intervalo de cobertura más corto de 95 %: [79.4, 81.9] nmol/mol, obtenido mediante MCM adaptativo con tolerancia numérica \(\delta=0.01\ \text{nmol/mol}\).

No debe escribirse “95 % de confianza” sin aclarar el marco estadístico. En el GUM se habla de una probabilidad de cobertura basada en la información disponible. Tampoco debe informarse \(k=2\) y “95 %” como una equivalencia exacta cuando la distribución o los grados de libertad no la sustentan.
## 4. Ejercicio / actividad

### 4. Ejercicio/actividad

**Duración total: 22 min (acumulado: 38–60 min).**

**Enunciado.** Trabajen en parejas con `cursov2/datasets/dataset_verificacion_multipunto.csv`. El archivo contiene tres ciclos de verificación. Cada ciclo presenta cero previo, seis niveles cercanos a 20, 40, 70, 100, 140 y 180 ppb, y cero posterior. Las columnas relevantes son `ciclo`, `punto`, `nivel_nominal`, `lectura_ref`, `lectura_uut`, `T_celda_K`, `P_celda_kPa` y `flujo_L_min`.

El certificado simulado de la referencia establece:

- pendiente \(m=1.003\);
- intercepto \(b=-0.4\ \text{ppb}\);
- corrección \(X=(\text{lectura\_ref}-b)/m\);
- incertidumbre expandida \(U(X)=0.5\ \text{ppb}+0.01X\), con \(k=2\).

**Trabajo de cálculo, 8 min (38–46 min).** Conserven `lectura_ref` y creen una columna para \(X\). Para cada fila calculen \(d=\text{lectura\_uut}-X\). Para cada ciclo ajusten `lectura_uut = intercepto + pendiente × X` usando ceros y niveles, calculen residuos y registren pendiente, intercepto, residuo de mayor magnitud, cero previo y cero posterior. No calculen diferencia porcentual cuando \(X=0\).

**Trabajo de evaluación, 14 min (46–60 min).** Apliquen el siguiente **criterio de conformidad didáctico, fijado antes del análisis**:

- para cada punto con \(X\le50\ \text{ppb}\): \(|d|\le1.5\ \text{ppb}\);
- para cada punto con \(X>50\ \text{ppb}\): \(|100d/X|\le3.1\%\);
- pendiente de cada ciclo entre 0.97 y 1.03;
- intercepto de cada ciclo entre −3 y +3 ppb;
- desviación estándar de las tres pendientes menor que 0.0075;
- desviación estándar de los tres interceptos menor que 1.00 ppb.

Los límites reproducen con finalidad formativa P1016Y93 §4.4.1 y App. A. La incertidumbre expandida del certificado no se sumará a los límites: el ejercicio usa una regla binaria simple. Para un uso real, el sistema de calidad debe definir la regla de decisión y el tratamiento del riesgo.

Entreguen una tabla de tres filas, una por ciclo, con pendiente, intercepto, máxima diferencia y máxima magnitud de residuo. Añadan una **matriz de cobertura**:

| Dato | Fuente que puede cuantificar | Qué cubre | Qué no cubre |
|---|---|---|---|
| Residuos dentro de ciclo | Regresión | Dispersión/falta de ajuste local | Patrón, largo plazo |
| Variación entre ciclos | Tres ciclos | Estabilidad corta | Deriva entre meses |
| Certificado | Calibración superior | Valor de referencia declarado | Montaje local si no está incluido |
| Ceros pre/post | Verificación | Cambio aditivo corto | Pendiente o interferencias |

Para cada fila confirme o corrija la cobertura propuesta según condiciones reales. No construya un presupuesto completo en este módulo. Añadan una conclusión de máximo 100 palabras: **conforme** o **no conforme**, requisito decisivo, patrón visible en los residuos y una comprobación técnica previa a cualquier ajuste. No se solicita solución numérica desarrollada.

**Resultado esperado:** decisión de conformidad trazable, sustentada en valores de referencia corregidos, requisitos por punto y por ciclo, estabilidad entre ciclos e inspección de residuos.

**Bloque 60–68 min — Puesta en común y síntesis posterior al ejercicio.**

Solicite a dos grupos que comuniquen únicamente cuatro elementos: decisión, requisito decisivo, patrón de residuos y comprobación previa al ajuste. Contraste datos, criterio, interpretación y acción: los datos muestran; el criterio clasifica; la interpretación propone causas; el procedimiento autoriza acciones. Una causa posible no debe escribirse como hecho confirmado.

Cierre el bloque con la secuencia de baja fricción: **corregir la referencia, conservar los originales, evaluar todos los puntos y ciclos, inspeccionar residuos, aplicar el criterio predefinido y documentar antes de intervenir**. P1016Y93 resume el deber documental: “Ensure all documentation is complete and all records are saved to the appropriate data storage system” (§5.1, p. física 40).


## 5. Solucionario

## Solución M5 — Verificación multipunto, deriva y conformidad

### 1. Enunciado del ejercicio

Trabajar con el archivo **sintético** `dataset_verificacion_multipunto.csv`, no con datos operativos. Contiene tres ciclos de verificación; cada ciclo incluye cero previo, seis niveles cercanos a 20, 40, 70, 100, 140 y 180 nmol/mol, y cero posterior. Las columnas relevantes son `ciclo`, `punto`, `nivel_nominal`, `lectura_ref`, `lectura_uut`, `T_celda_K`, `P_celda_kPa` y `flujo_L_min`. El CSV conserva la etiqueta `ppb`, numéricamente equivalente a nmol/mol para esta fracción molar; aquí se usa nmol/mol.

El certificado simulado de la referencia establece:

- pendiente \(m=1.003\);
- intercepto \(b=-0.4\ \text{nmol/mol}\);
- corrección \(X=(\text{lectura\_ref}-b)/m\);
- incertidumbre expandida \(U(X)=0.5\ \text{nmol/mol}+0.01X\), con \(k=2\).

Conserven `lectura_ref`, creen una columna para \(X\), calculen en cada fila \(d=\text{lectura\_uut}-X\), y ajusten por ciclo `lectura_uut = intercepto + pendiente × X` usando ceros y niveles. Calculen residuos, pendiente, intercepto, residuo máximo, cero previo y cero posterior. No calculen diferencias porcentuales para \(X\le50\ \text{nmol/mol}\).

Apliquen el siguiente **criterio de conformidad, fijado antes del análisis**:

- para cada punto con \(X\le50\ \text{nmol/mol}\): \(|d|\le1.5\ \text{nmol/mol}\);
- para cada punto con \(X>50\ \text{nmol/mol}\): \(|100d/X|\le3.1\%\);
- pendiente de cada ciclo entre 0.97 y 1.03;
- intercepto de cada ciclo entre −3 y +3 nmol/mol;
- desviación estándar de las tres pendientes menor que 0.0075;
- desviación estándar de los tres interceptos menor que 1.00 nmol/mol.

No construyan un presupuesto completo.

#### Matriz de cobertura solicitada

| Dato | Fuente que puede cuantificar | Qué cubre | Qué no cubre |
|---|---|---|---|
| Residuos dentro de ciclo | Regresión | Dispersión/falta de ajuste local | Patrón, largo plazo |
| Variación entre ciclos | Tres ciclos | Estabilidad corta | Deriva entre meses |
| Certificado | Calibración superior | Valor de referencia declarado | Montaje local si no está incluido |
| Ceros pre/post | Verificación | Cambio aditivo corto | Pendiente o interferencias |

> Los límites se usan con finalidad formativa según el enunciado del módulo; no constituyen por sí mismos obligaciones locales. Para un uso real, el sistema de calidad debe definir la regla de decisión y el tratamiento del riesgo.

### 2. Solución paso a paso

#### Paso 1. Corregir la lectura de referencia

La ecuación correcta del certificado es:

\[
X=\frac{I_{ref}-b}{m}
 =\frac{I_{ref}-(-0.4)}{1.003}
 =\frac{I_{ref}+0.4}{1.003}.
\]

No se multiplica `lectura_ref` por la pendiente ni se suma el intercepto después de dividir. Tampoco se reemplaza la columna original.

Ejemplo, ciclo 1, nivel nominal 20 nmol/mol:

\[
X=\frac{19.73+0.4}{1.003}=20.069791\ \text{nmol/mol},
\]

\[
d=20.44-20.069791=+0.370209\ \text{nmol/mol}.
\]

Como \(X\le 50\ \text{nmol/mol}\), se usa el límite absoluto:

\[
|d|=0.370209\ \text{nmol/mol}\le1.5\ \text{nmol/mol}.
\]

Ejemplo para un nivel alto, ciclo 1, nominal 180 nmol/mol:

\[
X=\frac{179.58+0.4}{1.003}=179.441675\ \text{nmol/mol},
\]

\[
d=178.08-179.441675=-1.361675\ \text{nmol/mol},
\]

\[
\left|\frac{100d}{X}\right|
=\left|\frac{100(-1.361675)}{179.441675}\right|
=0.758840\%\le3.1\%.
\]

La incertidumbre expandida del certificado se puede calcular, por ejemplo en el primer caso, como

\[
U(X)=0.5+0.01(20.069791)=0.700698\ \text{nmol/mol},\quad k=2,
\]

pero el enunciado establece una regla binaria: esta incertidumbre **no se suma a los límites**.

#### Paso 2. Valores corregidos y diferencias

Los resultados siguientes se muestran redondeados; la evaluación se hizo sin redondeo previo.

| Ciclo | Punto | Nominal (nmol/mol) | \(X\) (nmol/mol) | UUT (nmol/mol) | \(d=UUT-X\) (nmol/mol) | Resultado aplicable | Cumple |
|---:|:---|---:|---:|---:|---:|:---|:---:|
| 1 | cero_pre | 0 | 0.1296 | 0.56 | +0.4304 | abs(d) = 0.4304 nmol/mol ≤ 1.5 nmol/mol | Sí |
| 1 | nivel | 20 | 20.0698 | 20.44 | +0.3702 | abs(d) = 0.3702 nmol/mol ≤ 1.5 nmol/mol | Sí |
| 1 | nivel | 40 | 39.9103 | 40.27 | +0.3597 | abs(d) = 0.3597 nmol/mol ≤ 1.5 nmol/mol | Sí |
| 1 | nivel | 70 | 70.4487 | 69.99 | −0.4587 | 0.6510 % | Sí |
| 1 | nivel | 100 | 99.8903 | 99.68 | −0.2103 | 0.2106 % | Sí |
| 1 | nivel | 140 | 139.2024 | 139.20 | −0.0024 | 0.0017 % | Sí |
| 1 | nivel | 180 | 179.4417 | 178.08 | −1.3617 | 0.7588 % | Sí |
| 1 | cero_post | 0 | −0.2692 | 0.53 | +0.7992 | abs(d) = 0.7992 nmol/mol ≤ 1.5 nmol/mol | Sí |
| 2 | cero_pre | 0 | 0.2094 | 0.30 | +0.0906 | abs(d) = 0.0906 nmol/mol ≤ 1.5 nmol/mol | Sí |
| 2 | nivel | 20 | 20.0897 | 20.09 | +0.0003 | abs(d) = 0.0003 nmol/mol ≤ 1.5 nmol/mol | Sí |
| 2 | nivel | 40 | 40.0399 | 39.81 | −0.2299 | abs(d) = 0.2299 nmol/mol ≤ 1.5 nmol/mol | Sí |
| 2 | nivel | 70 | 69.8006 | 70.41 | +0.6094 | 0.8731 % | Sí |
| 2 | nivel | 100 | 100.2493 | 99.68 | −0.5693 | 0.5678 % | Sí |
| 2 | nivel | 140 | 140.3789 | 139.89 | −0.4889 | 0.3482 % | Sí |
| 2 | nivel | 180 | 179.7109 | 179.29 | −0.4209 | 0.2342 % | Sí |
| 2 | cero_post | 0 | 0.0598 | 0.47 | +0.4102 | abs(d) = 0.4102 nmol/mol ≤ 1.5 nmol/mol | Sí |
| 3 | cero_pre | 0 | −0.1097 | 1.02 | +1.1297 | abs(d) = 1.1297 nmol/mol ≤ 1.5 nmol/mol | Sí |
| 3 | nivel | 20 | 19.8106 | 20.57 | +0.7594 | abs(d) = 0.7594 nmol/mol ≤ 1.5 nmol/mol | Sí |
| 3 | nivel | 40 | 40.2592 | 41.12 | +0.8608 | abs(d) = 0.8608 nmol/mol ≤ 1.5 nmol/mol | Sí |
| 3 | nivel | 70 | 69.6909 | 70.30 | +0.6091 | 0.8740 % | Sí |
| 3 | nivel | 100 | 99.6810 | 100.31 | +0.6290 | 0.6311 % | Sí |
| 3 | nivel | 140 | 139.8405 | 139.88 | +0.0395 | 0.0283 % | Sí |
| 3 | nivel | 180 | 180.2193 | 179.26 | −0.9593 | 0.5323 % | Sí |
| 3 | cero_post | 0 | 0.4686 | 0.39 | −0.0786 | abs(d) = 0.0786 nmol/mol ≤ 1.5 nmol/mol | Sí |

No se calcula una diferencia porcentual para los puntos de cero. Aunque la corrección produce valores de \(X\) pequeños que no son exactamente cero, esos puntos pertenecen al intervalo \(X\le50\ \text{nmol/mol}\) y se evalúan en nmol/mol.

Máximas diferencias absolutas, considerando ceros y niveles:

- ciclo 1: \(\max|d|=1.361675\ \text{nmol/mol}\), nivel 180;
- ciclo 2: \(\max|d|=0.609402\ \text{nmol/mol}\), nivel 70;
- ciclo 3: \(\max|d|=1.129671\ \text{nmol/mol}\), cero previo.

Para la comprobación por puntos, el máximo bajo \(X\le50\) es \(1.129671\ \text{nmol/mol}<1.5\ \text{nmol/mol}\). Para \(X>50\), el máximo es \(0.873963\%<3.1\%\).

#### Paso 3. Regresión por ciclo, usando ceros y niveles

En cada ciclo se ajustan las ocho observaciones:

\[
I_{UUT,i}=b_j+m_jX_i+e_i,
\qquad
e_i=I_{UUT,i}-(b_j+m_jX_i).
\]

Resultados:

| Ciclo | Pendiente \(m_j\) | Intercepto \(b_j\) (nmol/mol) | \(s_{res}\) (nmol/mol) | Máx. abs(e) (nmol/mol) | Punto de máx. abs(e) | Máx. abs(d) (nmol/mol) |
|---:|---:|---:|---:|---:|:---|:---|
| 1 | 0.991209 | +0.593923 | 0.368146 | 0.627464 | nivel 140 | 1.361675 |
| 2 | 0.995917 | +0.206211 | 0.360195 | 0.688215 | nivel 70 | 0.609402 |
| 3 | 0.992973 | +0.856651 | 0.522569 | 0.931952 | cero posterior | 1.129671 |

Ejemplo explícito del residuo máximo del ciclo 1:

\[
\hat I_{UUT}=0.593922529+0.991208632(139.202392822)
=138.572535881\ \text{nmol/mol},
\]

\[
e=139.20-138.572535881=+0.627464119\ \text{nmol/mol}.
\]

Ejemplo del residuo máximo del ciclo 3:

\[
\hat I_{UUT}=0.856650509+0.992973448(0.468594217)
=1.321952125\ \text{nmol/mol},
\]

\[
e=0.39-1.321952125=-0.931952125\ \text{nmol/mol}.
\]

Residuos por ciclo:

| Nominal (nmol/mol) | Ciclo 1 (nmol/mol) | Ciclo 2 (nmol/mol) | Ciclo 3 (nmol/mol) |
|---:|---:|---:|---:|
| cero previo | −0.1624 | −0.1147 | +0.2722 |
| 20 | −0.0473 | −0.1239 | +0.0420 |
| 40 | +0.1167 | −0.2726 | +0.2870 |
| 70 | −0.4332 | +0.6882 | +0.2421 |
| 100 | +0.0739 | −0.3661 | +0.4728 |
| 140 | +0.6275 | −0.1219 | +0.1655 |
| 180 | −0.3781 | +0.1068 | −0.5497 |
| cero posterior | +0.2029 | +0.2042 | −0.9320 |

Las tres pendientes cumplen \(0.97\le m_j\le1.03\), y los tres interceptos cumplen \(-3\le b_j\le+3\ \text{nmol/mol}\).

##### Cálculo explícito de la predicción y el residuo en cada ciclo

Para cualquier fila, una vez obtenidos los coeficientes del ciclo, se calcula primero la lectura predicha y después el residuo:

\[
\hat I_{UUT}=b_j+m_jX,
\qquad e=I_{UUT}-\hat I_{UUT}.
\]

Por ejemplo, para el ciclo 2 y el nivel nominal de 70 nmol/mol:

\[
\hat I_{UUT}=0.206210533+0.995916599(69.800598)=69.721785\ \text{nmol/mol},
\]

\[
e=70.41-\hat I_{UUT}=+0.688215\ \text{nmol/mol}.
\]

El residuo no es la diferencia de conformidad \(d=I_{UUT}-X\): el primero mide la distancia a la recta ajustada y el segundo el sesgo frente al valor de referencia corregido.

##### Comprobación explícita de la dispersión entre ciclos

La desviación estándar informada es muestral, por lo que se divide entre \(n-1=2\). Para las pendientes:

\[
s_m=\sqrt{\frac{(0.991208632-0.993366226)^2+(0.995916599-0.993366226)^2+(0.992973448-0.993366226)^2}{2}}
=0.002378<0.0075.
\]

Para los interceptos:

\[
s_b=\sqrt{\frac{(0.593922529-0.552261190)^2+(0.206210533-0.552261190)^2+(0.856650509-0.552261190)^2}{2}}
=0.327215\ \text{nmol/mol}<1.00\ \text{nmol/mol}.
\]

Estas comprobaciones usan los coeficientes sin redondear; los valores mostrados solo sirven para reproducir el cálculo aproximadamente.

##### Cálculo explícito de la desviación estándar residual

Para cada ciclo, la desviación estándar residual se calcula como

\[
s_{res,j}=\sqrt{\frac{\sum_{i=1}^{8}e_{ij}^{2}}{8-2}},
\]

porque se estiman dos parámetros (pendiente e intercepto). Así se obtienen:

- ciclo 1: \(s_{res,1}=0.368146\ \text{nmol/mol}\);
- ciclo 2: \(s_{res,2}=0.360195\ \text{nmol/mol}\);
- ciclo 3: \(s_{res,3}=0.522569\ \text{nmol/mol}\).

Por ejemplo, para el ciclo 1, la suma de cuadrados de los ocho residuos es aproximadamente
\(\text{SSE}_1=6(0.368146)^2\approx0.813189\ (\mathrm{nmol/mol})^2\), y por tanto
\(s_{res,1}=\sqrt{\text{SSE}_1/6}=0.368146\ \text{nmol/mol}\). Esta dispersión describe el ajuste dentro de cada ciclo; no es un criterio de conformidad fijado en el ejercicio.

#### Paso 4. Diagnóstico opcional: regresión global

Como diagnóstico complementario no exigido en el entregable, pueden reunirse las 24 observaciones, sin sustituir las regresiones por ciclo:

\[
I_{UUT}=0.552141+0.993370X.
\]

Resultados globales:

- pendiente: \(0.993370\);
- intercepto: \(+0.552141\ \text{nmol/mol}\);
- desviación estándar residual: \(0.453232\ \text{nmol/mol}\);
- residuo de mayor magnitud: \(0.737749\ \text{nmol/mol}\).

Los residuos globales medios por nivel nominal son:

| Nominal (nmol/mol) | Residuo global medio (nmol/mol) |
|---:|---:|
| 0 | −0.0880 |
| 20 | −0.0430 |
| 40 | +0.0437 |
| 70 | +0.1651 |
| 100 | +0.0602 |
| 140 | +0.2241 |
| 180 | −0.2742 |

El residuo global medio negativo a 180 nmol/mol, tras valores medios positivos entre 40 y 140 nmol/mol, **sugiere posible falta de ajuste en el extremo alto**, no la demuestra. Los residuos por ciclo a 180 no conservan el signo y nivel/orden ascendente se confunden: tampoco demuestran curvatura ni deriva histórica. Se vigilan nivel alto, montaje y estabilización antes de intervenir, en coherencia con M5-03.

#### Paso 5. Estabilidad y deriva entre ciclos

Se usa la desviación estándar muestral.

Promedio de pendientes:

\[
\bar m=\frac{0.991208632+0.995916599+0.992973448}{3}
=0.993366226.
\]

Dispersión de pendientes:

\[
s_m=\sqrt{\frac{\sum_{j=1}^{3}(m_j-\bar m)^2}{3-1}}
=0.002378<0.0075.
\]

Promedio de interceptos:

\[
\bar b=\frac{0.593922529+0.206210533+0.856650509}{3}
=0.552261190\ \text{nmol/mol}.
\]

Dispersión de interceptos:

\[
s_b=\sqrt{\frac{\sum_{j=1}^{3}(b_j-\bar b)^2}{3-1}}
=0.327215\ \text{nmol/mol}<1.00\ \text{nmol/mol}.
\]

Cambios observados de un ciclo al siguiente:

- pendiente: \(m_2-m_1=+0.004708\); \(m_3-m_2=-0.002943\);
- intercepto: \(b_2-b_1=-0.387712\ \text{nmol/mol}\); \(b_3-b_2=+0.650440\ \text{nmol/mol}\).

No hay una secuencia monotónica limpia en los coeficientes estimados. La deriva pequeña queda parcialmente enmascarada por el ruido, la distribución de puntos y la falta de ajuste lineal de nivel alto. Por eso, tres ciclos permiten comprobar estabilidad durante esta verificación, pero no estimar con firmeza una deriva histórica.

Ceros observados del UUT:

| Ciclo | Cero previo (nmol/mol) | Cero posterior (nmol/mol) | Posterior − previo (nmol/mol) |
|---:|---:|---:|---:|
| 1 | 0.56 | 0.53 | −0.03 |
| 2 | 0.30 | 0.47 | +0.17 |
| 3 | 1.02 | 0.39 | −0.63 |

El cambio de −0.63 nmol/mol del ciclo 3 es el mayor indicio de variación dentro de un ciclo. No es un requisito de rechazo adicional porque el ejercicio no fijó un límite para este cambio, pero obliga a revisar estabilidad, aire cero, fugas, tiempos y condiciones del montaje antes de ajustar.

#### Paso 6. Contraste con los efectos inyectados

Los metadatos indican que el conjunto sintético contiene:

- UUT base con pendiente 0.9950 y offset +0.30 nmol/mol;
- deriva de cero de +0.15 nmol/mol por ciclo;
- deriva de pendiente de +0.0008 por ciclo;
- curvatura de \(-1.85\times10^{-5}\ (\mathrm{nmol/mol})^{-1}\), aproximadamente −0.6 nmol/mol a 180 nmol/mol;
- ruido de 0.25 nmol/mol RMS y componente proporcional de 0.15 %.

El ajuste global recupera razonablemente la escala central: pendiente 0.993370, cercana a 0.9950, e intercepto +0.552 nmol/mol, del mismo orden que el offset base más la evolución simulada del cero. Las pendientes por ciclo no aumentan de forma monotónica pese a la deriva inyectada de +0.0008/ciclo; esto ilustra que una deriva pequeña no necesariamente se reconoce directamente en solo tres estimaciones ruidosas.

La señal más coherente con la curvatura inyectada está en el extremo alto: el residuo global medio a 180 nmol/mol es −0.274 nmol/mol y los ciclos 1 y 3 presentan diferencias de −1.362 y −0.959 nmol/mol en ese nivel. El efecto teórico de curvatura a 180 nmol/mol es

\[
-1.85\times10^{-5}(180)^2=-0.5994\ \text{nmol/mol},
\]

compatible en signo y orden de magnitud con el patrón residual global, aunque el ruido impide recuperar exactamente ese valor en cada ciclo. El contraste explica el diseño sintético conocido; no demuestra que curvatura y deriva puedan identificarse de manera única a partir de estos datos.

#### Paso 7. Matriz de cobertura

| Dato | Fuente que cuantifica | Qué cubre | Qué no cubre |
|---|---|---|---|
| Residuos dentro de ciclo | Regresión OLS por ciclo | Dispersión y falta de ajuste local bajo puntos/condiciones ensayados | Incertidumbre del patrón, estabilidad de meses, montaje futuro |
| Variación entre ciclos | Tres ciclos independientes | Estabilidad corta durante verificación | Deriva histórica entre meses, otros operadores/equipos |
| Certificado | Calibración superior | Valor corregido de referencia y \(U(X)\) declarada | Pérdidas o montaje local salvo declaración explícita |
| Ceros pre/post | Verificación actual | Cambio aditivo corto y estabilidad de cero dentro de ciclo | Pendiente, interferencias, deriva histórica completa |

Matriz no autoriza sumar cuatro cifras como independientes. Residual, repetibilidad y precisión intermedia pueden solaparse. Incertidumbre del patrón no queda incluida automáticamente en OLS.

**Límite de interpretación:** la matriz describe la cobertura de la evidencia del ejercicio; no convierte automáticamente cada componente en una contribución independiente de incertidumbre ni demuestra trazabilidad completa del resultado.

#### Paso 8. Conformidad razonada

| Requisito | Resultado observado | Decisión |
|:---|:---|:---:|
| Para cada punto con \(X\le50\): \(|d|\le1.5\) nmol/mol | máximo 1.129671 nmol/mol | Cumple |
| Para cada punto con \(X>50\): \(|100d/X|\le3.1\%\) | máximo 0.873963 % | Cumple |
| Pendiente de cada ciclo entre 0.97 y 1.03 | 0.991209; 0.995917; 0.992973 | Cumple |
| Intercepto de cada ciclo entre −3 y +3 nmol/mol | +0.593923; +0.206211; +0.856651 nmol/mol | Cumple |
| \(s\) de pendientes menor que 0.0075 | 0.002378 | Cumple |
| \(s\) de interceptos menor que 1.00 nmol/mol | 0.327215 nmol/mol | Cumple |

### 3. Código R reproducible usado

Ejecutar desde la raíz de `docs/capacitacion_incert/cursov2` o adaptar `archivo` a una ruta absoluta:

```r
archivo <- "datasets/dataset_verificacion_multipunto.csv"
d <- read.csv(archivo, stringsAsFactors = FALSE)

m_cert <- 1.003
b_cert <- -0.4

d$X <- (d$lectura_ref - b_cert) / m_cert
d$diferencia <- d$lectura_uut - d$X

# El porcentaje se informa solo para niveles altos; no para ceros.
d$porcentaje <- ifelse(
  d$X > 50,
  100 * d$diferencia / d$X,
  NA_real_
)

d$cumple_punto <- ifelse(
  d$X <= 50,
  abs(d$diferencia) <= 1.5,
  abs(d$porcentaje) <= 3.1
)

# Regresiones solicitadas: incluyen ceros y niveles.
indices <- split(seq_len(nrow(d)), d$ciclo)
ajustes <- lapply(indices, function(i) {
  lm(lectura_uut ~ X, data = d[i, ])
})

d$residuo_ciclo <- NA_real_
for (nm in names(indices)) {
  d$residuo_ciclo[indices[[nm]]] <- residuals(ajustes[[nm]])
}

resumen_ciclos <- do.call(rbind, lapply(names(ajustes), function(nm) {
  i <- indices[[nm]]
  z <- d[i, ]
  fit <- ajustes[[nm]]
  k_d <- which.max(abs(z$diferencia))
  k_e <- which.max(abs(residuals(fit)))

  data.frame(
    ciclo = as.integer(nm),
    intercepto = unname(coef(fit)[1]),
    pendiente = unname(coef(fit)[2]),
    s_residual = summary(fit)$sigma,
    maxima_diferencia = max(abs(z$diferencia)),
    punto_max_d = paste(z$punto[k_d], z$nivel_nominal[k_d]),
    maximo_residuo = max(abs(residuals(fit))),
    punto_max_residuo = paste(z$punto[k_e], z$nivel_nominal[k_e]),
    cero_pre = z$lectura_uut[z$punto == "cero_pre"][1],
    cero_post = z$lectura_uut[z$punto == "cero_post"][1],
    cambio_cero = z$lectura_uut[z$punto == "cero_post"][1] -
      z$lectura_uut[z$punto == "cero_pre"][1]
  )
}))

ajuste_global <- lm(lectura_uut ~ X, data = d)

sd_pendientes <- sd(resumen_ciclos$pendiente)
sd_interceptos <- sd(resumen_ciclos$intercepto)

print(d[, c("ciclo", "punto", "nivel_nominal", "lectura_ref",
            "X", "lectura_uut", "diferencia", "porcentaje",
            "residuo_ciclo", "cumple_punto")], digits = 10)
print(resumen_ciclos, digits = 10)
print(summary(ajuste_global), digits = 10)
cat("SD pendientes:", sd_pendientes, "\n")
cat("SD interceptos:", sd_interceptos, "nmol/mol\n")

residuos_medios <- aggregate(
  residuals(ajuste_global),
  by = list(nivel_nominal = d$nivel_nominal),
  FUN = mean
)
print(residuos_medios, digits = 10)
```

### 4. Resultado final

> **CONFORME según la regla binaria del ejercicio.** Cumplen todos los puntos, las pendientes e interceptos de los tres ciclos y las dos condiciones de estabilidad entre ciclos. No se justifica ajustar: se conserva el estado encontrado. El patrón global sugiere revisar el extremo alto, sin demostrar curvatura; destaca el cambio de cero del ciclo 3, −0.63 nmol/mol. Antes de intervenir se comprueban estabilización, aire cero, fugas, tubería, flujo, presión, temperatura y aplicación del certificado.
>
> **Alcance de la conclusión:** esta conformidad es la decisión binaria definida por el ejercicio para los 24 puntos y tres ciclos ensayados. No equivale a demostrar ausencia de sesgo o deriva histórica fuera de este intervalo, condiciones, montaje y periodo.

### 5. Rúbrica corta

- **Completa:** corrige con \(X=(I_{ref}+0.4)/1.003\), conserva `lectura_ref`, calcula diferencias en las 24 filas, usa ceros y niveles en las regresiones por ciclo, informa residuos, estabilidad, falta de ajuste alto, completa matriz de cobertura y concluye conforme con comprobaciones previas al ajuste. Ajuste global es opcional.
- **Parcial:** llega a la decisión correcta, pero omite alguna operación, los ceros, la deriva, matriz de cobertura o análisis de residuos.
- **Incorrecta:** usa `lectura_ref` sin corregir, aplica la ecuación del certificado al revés, excluye los ceros de las regresiones solicitadas, calcula porcentajes para decidir en cero, modifica límites con la incertidumbre o decide usando solo pendiente o \(R^2\).

### 6. Errores esperables

1. Usar \(X=mI_{ref}+b\) en vez de \(X=(I_{ref}-b)/m\).
2. Sobrescribir `lectura_ref` y perder el dato original.
3. Ajustar solo los seis niveles, aunque el enunciado pide usar ceros y niveles.
4. Mezclar los tres ciclos en una única regresión y omitir los ajustes individuales.
5. Aplicar 3.1 % a puntos con \(X\le50\ \text{nmol/mol}\), especialmente a los ceros.
6. Comparar la diferencia en nmol/mol de 180 nmol/mol con el límite de 1.5 nmol/mol, en lugar de usar el porcentaje.
7. Redondear pendientes e interceptos antes de calcular residuos o desviaciones estándar.
8. Usar desviación estándar poblacional en vez de muestral.
9. Concluir que un \(R^2\) muy alto elimina la necesidad de revisar residuos.
10. Confundir variación de cero dentro de un ciclo con una estimación completa de deriva histórica.
11. Declarar demostrada una causa solo porque los residuos sugieren curvatura.
12. Ajustar el instrumento antes de verificar montaje, estabilidad, referencia y condiciones ambientales.
13. Usar límites de conformidad como incertidumbre estándar.
14. Sumar residual, repetibilidad y precisión intermedia sin revisar solapamiento.
15. Suponer que incertidumbre del patrón está incluida automáticamente en regresión OLS.
16. Extrapolar función fuera del intervalo calibrado.

### 7. Ejemplo resuelto: curva GUM y falta de ajuste EN

Este cálculo usa las **24 observaciones sintéticas** de `dataset_verificacion_multipunto.csv`; para cada fila se corrigió la referencia con la ecuación ya definida, \(X=(I_{ref}+0.4)/1.003\), y se ajustó OLS sin ponderar `lectura_uut` frente a \(X\), agrupando los tres ciclos. No representa datos de un analizador real. La recta obtenida es \(y=0.552141+0.993370X\), con \(n=24\), \(\bar X=68.717597\) nmol/mol y \(s^2=\sum e_i^2/(n-2)=0.205419\ (\mathrm{nmol/mol})^2\).

Se adapta la estructura de GUM H.3 tomando \(t=X\) y \(b(t)\) como respuesta ajustada del UUT (en el ejemplo original del GUM es una corrección de termómetro; aquí no es el intercepto del certificado). Se suponen residuos independientes de igual varianza y se trata \(X\) como fijo solo para este cálculo OLS. Con \(\theta_i=X_i-t_0\), \(D=n\sum\theta_i^2-(\sum\theta_i)^2\), \(u^2(y_1)=s^2\sum\theta_i^2/D\), \(u^2(y_2)=ns^2/D\) y \(r=-\sum\theta_i/\sqrt{n\sum\theta_i^2}\). A \(t=120\) nmol/mol:

| Origen \(t_0\) (nmol/mol) | \(D\) ((nmol/mol)²) | \(u(y_1)\) (nmol/mol) | \(u(y_2)\) (adimensional) | \(r(y_1,y_2)\) | término cruzado en \(u_c^2[b(120)]\) | \(u_c[b(120)]\) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 2 230 917.8235 | 0.137820 | 0.00148657 | −0.741207 | −0.0364459 (nmol/mol)² | 0.119879 nmol/mol |
| \(\bar X=68.717597\) | 2 230 917.8235 | 0.092516 | 0.00148657 | 0 | 0 | 0.119879 nmol/mol |

La covarianza depende de la parametrización: al centrar el origen se anula el término cruzado, no la incertidumbre de la recta media. El resultado no incluye por sí solo la dispersión de una lectura individual, incertidumbre del patrón, ni otros efectos no modelados.

Para ilustrar el método EN, se conserva el ajuste de las **24 observaciones individuales**, no se vuelve a ajustar sobre siete medias. Después se agrupa por nivel nominal: tres observaciones por nivel positivo y seis de cero (previo/posterior). Para cada grupo se evalúa \(r_c=\bar y_c-(A+B\bar X_c)\) y, solo para niveles positivos, \(r_{c,rel}=100r_c/\bar X_c\); \(r_{max}=\max|r_{c,rel}|\). En el nominal 70 nmol/mol, \(\bar X_c=69.980060\) nmol/mol y \(r_c=+0.165074\) nmol/mol, de donde \(r_{max}=0.235886767\%\). El residuo medio en cero es −0.088024 nmol/mol y no se divide por su concentración cercana a cero. Annex A usa réplicas a una misma concentración y al menos cinco por nivel (al menos seis niveles, incluido cero); aquí las referencias varían ligeramente y solo hay tres observaciones por nivel positivo. Es una **adaptación demostrativa**, no un test EN conforme ni un valor para un equipo real. Para \(l_h=120\) nmol/mol:

\[
u_{l,lh}=\frac{0.235886767}{100}\frac{120}{\sqrt3}=0.163427\ \mathrm{nmol/mol}\approx0.1634\ \mathrm{nmol/mol}.
\]

El término rectangular EN (0.1634 nmol/mol) y la incertidumbre GUM de la recta media (0.1199 nmol/mol) tienen alcances distintos. El criterio EN \(r_{max}\le4\%\) no se usa como dato: se empleó el máximo absoluto de estos residuos relativos. No se suman como dos filas del mismo efecto de curva; solo caben contribuciones distintas sin solapamiento demostrado. Fuentes: GUM Annex H.3, pp. físicas 97–101; EN 14625 Annex A, pp. 50–51, Tabla 1, pp. 19–20 y E.3.2, ecuación E.11, p. 64; EN 14211 Annex A, pp. 55–56 y E.3.2, ecuación E.11, p. 70.

## 6. Cierre, errores frecuentes y transición

### 5. Errores frecuentes y preguntas típicas

1. **¿Puedo usar `lectura_ref` directamente?** No. Debe aplicarse la ecuación del certificado y conservar tanto la indicación original como el valor corregido.
2. **¿Una pendiente aceptable demuestra conformidad?** No. También deben cumplir intercepto, diferencias por punto, estabilidad entre ciclos y cualquier otro requisito declarado.
3. **¿Un coeficiente de determinación cercano a uno elimina la necesidad de revisar residuos?** No. Puede coexistir con sesgo proporcional, desplazamiento o curvatura sistemática.
4. **¿Si un punto falla debo ajustar inmediatamente?** No. Primero se revisan estabilidad, montaje, aire cero, flujo, presión, tubería, certificado, transcripción y estado de ambos instrumentos.
5. **¿La deriva es simplemente la diferencia entre cero previo y cero posterior?** No. Esa diferencia es un diagnóstico de corto plazo; la deriva también puede afectar la pendiente y requiere una historia temporal para caracterizarse.

Errores frecuentes adicionales: usar límites de conformidad como incertidumbre estándar; tratar residual, repetibilidad y precisión intermedia como independientes sin revisar inclusión; reducir un componente común al aumentar puntos; usar regresión fuera del intervalo calibrado; asumir que incertidumbre del patrón está incluida en OLS; sobrescribir datos originales, mezclar niveles de ciclos distintos en una única regresión, calcular porcentajes cerca de cero, eliminar un punto sin causa técnica documentada, redondear antes de decidir y presentar una hipótesis causal como conclusión comprobada.


### 6. Cierre y transición

Una verificación defendible conserva el estado encontrado, aplica las correcciones vigentes, evalúa puntos, regresión, residuos y estabilidad, y documenta la decisión antes de cualquier intervención. El módulo M6 transfiere esta disciplina a NO/NO₂/NOₓ; el taller integrador M7 cierra el recorrido obligatorio con un presupuesto y un informe auditables. Monte Carlo queda como M8 opcional y material avanzado.

**Enlace con la práctica:** en la práctica de laboratorio (contenido aparte del curso), `practica/E02_verificacion_multipunto.md` ejecuta exactamente este diseño de tres ciclos (ascendente, descendente, pseudoaleatorio) con instrumento real, produce `u_pred`, `s_pooled`/ANOVA y la matriz de cobertura que este módulo describe de forma documental. `practica/E11_tiempo_respuesta.md` valida además la espera mínima usada antes de registrar cada punto.

