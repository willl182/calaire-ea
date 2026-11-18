# M4 — Presupuesto de incertidumbre del analizador O₃ — material integrado

> Documento autocontenido: ficha y objetivos, páginas en orden, material técnico pertinente del handout, actividad y solucionario.

## 1. Ficha y objetivos

### 1 Ficha

**Duración:** 1 h 22 min (82 min).

**Posición en la jornada:** cuarto módulo, después de M3 — Conceptos GUM: Tipo A/B, PDFs y combinación. Precede a M5 — Patrones de transferencia: calibración multipunto, deriva y verificación.

**Propósito:** construir y auditar un presupuesto documental Tipo B como primera iteración para un analizador de ozono a 120 nmol/mol, a partir de especificaciones de fabricante y otras fuentes documentales, y definir un plan de sustitución por evidencia experimental hasta obtener un presupuesto híbrido.

**Prerrequisitos:**

- distinguir evaluación Tipo A y Tipo B;
- convertir límites e incertidumbres expandidas a incertidumbres estándar;
- reconocer distribuciones normal y rectangular;
- aplicar combinación en cuadratura para componentes independientes;
- interpretar coeficientes de sensibilidad y participación en la varianza.

**Materiales:**

1. `cursov2/plantillas/plantilla_presupuesto.R`, caso 1;
2. Thermo Fisher Scientific, *Model 49i Instruction Manual*, Table 1-1 y cap. 4;
3. HORIBA, *APOA-370 Operation Manual*, §10.2;
4. `cursov2/handout/handout_teorico_gum_o3.md`, §§3.1–3.3 y 4.2–4.4;
5. `docs_add/BS EN 14625_2012.pdf`, anexos informativos F/G: F.1–F.2, p. física 77; F.4, p. 84; G.1–G.3, pp. 85–87 y 92–93; G.4, p. 94 (comparación laboratorio/campo y horaria/8 h en M4-05);
6. calculadora o entorno R y una hoja para registrar fuente, interpretación, PDF, divisor, alcance de evidencia y contribución;
7. Eurachem/CITAC QUAM 2012, cap. 6, pp. editoriales 14–15; App. C, p. editorial 101; App. D, pp. editoriales 102–103; App. E.5, pp. editoriales 117–120; App. F, pp. editoriales 121–125; App. G, pp. editoriales 126–131.

**Distribución del tiempo:** exposición, 43 min; ejercicio central, 31 min; errores frecuentes y preguntas, 4 min; cierre y transición, 4 min. Total: 82 min.


### 2 Objetivos específicos

Al finalizar el módulo, el participante podrá:

1. **identificar** en una ficha técnica al menos cuatro especificaciones relevantes para un presupuesto de incertidumbre;
2. **convertir** ruido RMS, límites bilaterales e incertidumbre expandida en incertidumbres estándar con una PDF justificada;
3. **calcular** la incertidumbre estándar combinada de un presupuesto Tipo B con componentes independientes;
4. **ordenar** las fuentes según su contribución a la varianza e indicar cuáles requieren evidencia experimental propia;
5. **comparar** especificaciones del Thermo 49i y del APOA-370 sin equiparar magnitudes, periodos o condiciones diferentes;
6. **construir** un diagrama causal depurado y enlazar cada fila con un mecanismo;
7. **marcar** la cobertura de cada dato global y la calidad metrológica de su evidencia;
8. **expresar** incertidumbre como función del nivel y diseñar una versión híbrida futura con QC.


## 2. Páginas del módulo

## M4 — Página 01 — 3.0 Del proceso al presupuesto — 0:00 a 0:06; acumulado 0:06 (6 min)

- **Sesión:** M4
- **Fuente:** [`modulos/M4_presupuesto_analizador.md`](../modulos/M4_presupuesto_analizador.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.0 Del proceso al presupuesto — 0:00 a 0:06; acumulado 0:06 (6 min)

**Idea fuerza:** una tabla defendible se deriva del mensurando, el modelo y el proceso; no de una lista genérica.

**Guion dictable:** escriba primero el mensurando y sus fronteras. Dibuje ramas de referencia/patrón, generación, transporte, condiciones, respuesta instrumental, selectividad, calibración/modelo y datos. Ubique las especificaciones disponibles, marque vacíos, detecte solapamientos y decida qué dato hace falta. Desagregue hasta poder estimar, pero reagrupe lo cubierto por cifras globales y elimine duplicados.

Este recorrido aplica QUAM cap. 6, pp. editoriales 14–15 (PDF pp. 20–21), App. C, p. editorial 101 (PDF p. 107), y App. D, pp. editoriales 102–103 (PDF pp. 108–109).


## M4 — Página 02 — 3.1 Del dato documental a la fila del presupuesto — 0:06 a 0:16; acumulado 0:16 (10 min)

- **Sesión:** M4
- **Fuente:** [`modulos/M4_presupuesto_analizador.md`](../modulos/M4_presupuesto_analizador.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.1 Del dato documental a la fila del presupuesto — 0:06 a 0:16; acumulado 0:16 (10 min)

**Idea fuerza:** una especificación no es automáticamente una incertidumbre estándar; primero hay que establecer qué representa.

**Guion dictable:**

“En este módulo evaluaremos la indicación de un analizador de ozono a 120 nmol/mol. Para el cálculo didáctico trataremos numéricamente 120 nmol/mol como 120 ppb. El presupuesto será Tipo B porque parte de manuales, un certificado supuesto y límites documentales, no de una serie experimental obtenida durante la clase.”

“Cada fila debe contestar siete preguntas: ¿qué efecto físico representa?, ¿qué cifra informa la fuente?, ¿en qué unidad?, ¿es RMS, límite, incertidumbre estándar o incertidumbre expandida?, ¿qué distribución representa el conocimiento disponible?, ¿está ya incluida en otra fila?, ¿cuál es el alcance o cobertura de la evidencia? Si falta una respuesta, la fila todavía no es defendible.”

Presente las conversiones que se usarán:

\[
u(x)=a/\sqrt3
\]

para un efecto limitado entre \(-a\) y \(+a\), con PDF rectangular;

\[
u(x)=U/k
\]

cuando un certificado declara incertidumbre expandida \(U\) y factor de cobertura \(k\); y conservación directa de una cifra RMS como incertidumbre estándar cuando el significado, el tiempo de promedio y las condiciones son compatibles.

“Tipo B no significa sistemático. Es el método de evaluación basado en información distinta del análisis estadístico de observaciones actuales. Tampoco debemos asignar rectangular por costumbre: la PDF debe corresponder al contenido real de la fuente.”

Añada una columna obligatoria **alcance/cobertura de evidencia**. Un RMS a 60 s cubre dispersión para ese promedio y condiciones; deriva 24 h es un límite temporal, no precisión de meses; un certificado debe revisarse para saber si integra repetibilidad, T/P, regresión o estabilidad; y resolución puede estar contenida en repetibilidad observada.

**Referencias verificadas:** handout, §§3.1–3.3: asignación de PDFs, distribución rectangular y normal. JCGM 100:2008, §§4.3 y 5.1, según la síntesis del handout.


## M4 — Página 03 — 3.2 Combinación, clasificación y doble conteo — 0:16 a 0:26; acumulado 0:26 (10 min)

- **Sesión:** M4
- **Fuente:** [`modulos/M4_presupuesto_analizador.md`](../modulos/M4_presupuesto_analizador.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.2 Combinación, clasificación y doble conteo — 0:16 a 0:26; acumulado 0:26 (10 min)

**Idea fuerza:** la clasificación orienta prioridades, pero solo después de verificar el modelo y el origen de los datos.

**Guion dictable:**

“En el caso didáctico todas las entradas se expresan directamente en ppb equivalentes. Por eso el coeficiente de sensibilidad es uno. Supondremos independencia para practicar la combinación, aunque en una evaluación real esta hipótesis debe revisarse.”

Escriba:

\[
u_c(y)=\sqrt{\sum_i[c_i u(x_i)]^2},
\qquad
p_i=100\frac{[c_i u(x_i)]^2}{u_c^2(y)}.
\]

“La primera expresión combina las contribuciones estándar independientes. La segunda calcula la participación de cada componente en la varianza. Un porcentaje alto sugiere dónde conviene mejorar la evidencia o el desempeño. Sin embargo, una fuente omitida nunca aparecerá en la clasificación y una fila duplicada parecerá más importante de lo que realmente es.”

“Debemos vigilar especialmente el doble conteo. Si el certificado de calibración ya incorpora repetibilidad, presión o temperatura internas, no se agregan otra vez sin una desagregación coherente. Tampoco se suman como independientes ruido, detección y repetibilidad solo porque las tres cifras aparecen en un manual: pueden describir aspectos solapados.”

“Use dos clasificaciones simultáneas. La primera es participación matemática en la varianza. La segunda es calidad metrológica de evidencia: **verificada, extrapolada, supuesto o faltante**. Un porcentaje pequeño no legitima una fila sin fuente, y un porcentaje grande no confirma que esté bien modelada.”

“Para cada componente anotaremos su linaje: manual, certificado, ensayo propio o supuesto didáctico. La trazabilidad documental no es una columna decorativa; permite descubrir interpretaciones incorrectas antes de aceptar el total.”

**Referencias verificadas:** handout, §4.2, ley de propagación; §4.3, doble conteo; §4.4, presupuesto y contribuciones. JCGM 100:2008, §§5.1–5.2 y advertencia de §4.3.10, según el handout.


## M4 — Página 04 — 3.3 Lectura crítica del Thermo 49i — 0:26 a 0:35; acumulado 0:35 (9 min)

- **Sesión:** M4
- **Fuente:** [`modulos/M4_presupuesto_analizador.md`](../modulos/M4_presupuesto_analizador.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.3 Lectura crítica del Thermo 49i — 0:26 a 0:35; acumulado 0:35 (9 min)

**Idea fuerza:** deben conservarse literalmente la base temporal, la escala y las condiciones de cada especificación.

**Guion dictable:**

“La Table 1-1 del Model 49i informa ruido de cero de 0.25 ppb RMS con promedio de 60 s; límite inferior detectable de 0.5 ppb; deriva de cero menor que 1 ppb en 24 horas y menor que 2 ppb en 7 días; deriva de span menor que 1 % por mes, incluyendo deriva de transductores; y linealidad de más o menos 1 % de escala completa. Las especificaciones de desempeño se basan en operación entre 20 °C y 30 °C.”

“Si seleccionamos una escala completa de 200 ppb, la linealidad de 1 % equivale a un límite de 2 ppb. Si solo conocemos ese límite y admitimos valores igualmente posibles dentro de él, usamos rectangular. La deriva de cero de 24 horas puede tratarse de manera análoga. El ruido RMS se conserva como incertidumbre estándar solo para el promedio de 60 segundos declarado.”

“Ahora auditemos la plantilla. El caso 1 rotula una deriva de span de 1 % en 24 horas. La Table 1-1 no respalda ese periodo: dice menos de 1 % por mes. Además, la tabla no aclara en esa fila si el porcentaje se aplica a lectura o a escala completa. Ejecutaremos la plantilla sin modificarla porque el objetivo incluye auditar un caso precargado, pero esa fila debe quedar marcada como supuesto no verificado.”

“La cifra de presión equivalente de 0.36 ppb, la resolución de 0.1 ppb y el certificado con 1.8 ppb y factor dos tampoco aparecen en Table 1-1. Pueden ser entradas válidas si existe otra fuente, pero no deben atribuirse a esa tabla.”

“El capítulo 4 aporta el contexto para reemplazar especificaciones por evidencia. Solicita la misma fuente de aire cero para el fotómetro y el ozonizador, describe una calibración multipunto, propone span cercano al 80 % del límite superior, recomienda al menos otros cinco niveles y establece verificaciones periódicas de cero y span. Por ello, falta de ajuste y deriva deben terminar respaldadas por datos del sistema real.”

**Referencias exactas verificadas:** Thermo Fisher Scientific, *Model 49i Instruction Manual*, Table 1-1, página impresa 1-3, página 25 del PDF. Cap. 4: equipo y aire cero, pp. impresas 4-1–4-2, PDF 137–138; linealidad, pp. 4-5–4-6, PDF 141–142; calibración multipunto, pp. 4-8–4-11, PDF 144–147; verificaciones periódicas, pp. 4-11–4-12, PDF 147–148.


## M4 — Página 05 — 3.4 Comparación con APOA-370 y presupuestos de laboratorio/campo — 0:35 a 0:43; acumulado 0:43 (8 min)

- **Sesión:** M4
- **Fuente:** [`modulos/M4_presupuesto_analizador.md`](../modulos/M4_presupuesto_analizador.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.4 Comparación con APOA-370 y presupuestos de laboratorio/campo — 0:35 a 0:43; acumulado 0:43 (8 min)

**Idea fuerza:** la comparación solo es válida entre componentes homólogos bajo igual escala, periodo y condición de operación.

**Guion dictable:**

“El APOA-370 declara sensibilidad mínima 0.5 nmol/mol a dos sigma para intervalos ≤0.2 µmol/mol; reproducibilidad y linealidad ±1 % de escala completa; y derivas de cero/span ±1 % por día y ±2 % por semana, sobre escala completa. A FS 200 nmol/mol, 1 % es un límite de 2 nmol/mol; dos sigma se divide por dos si se acepta la interpretación normal. No formamos un total: faltan condiciones y revisión de solapamientos.”

“Las interferencias declaradas son humedad al 2.5 %, ±2.5 nmol/mol; tolueno a 1 µmol/mol, ±2.5 nmol/mol; SO₂ a 0.2 µmol/mol, ±4 % FS. Como la lista genérica de QUAM App. G, son comprobaciones de pertinencia, no filas que se suman automáticamente.”

“Ahora sí cotejamos el PDF EN 14625:2012. F.2 conserva el enfoque de laboratorio de E.5, pero usa influencias reales cuando es posible y considera reproducibilidad de campo, deriva y aire cero. Se selecciona la mayor entre repetibilidad al nivel y reproducibilidad: no se suman ambas. F/G son anexos informativos.”

| Qué cambia | F: horario, 120 nmol/mol | G: 8 h, 60 nmol/mol |
|---|---|---|
| Datos y aleatoriedad | Condiciones del sitio y evaluación horaria | G.4 usa 6 horas válidas; repetibilidad/reproducibilidad se reducen según G.3, bajo sus supuestos, no por contar lecturas correlacionadas |
| Nivel y respuesta | Promediación instrumental, falta de ajuste, influencias, gas y puertos al nivel horario | Se recalculan al nuevo nivel; promediación instrumental no es ruido dividido por √6 |
| Persistencia | Deriva de cero y gas cero presentes | Siguen presentes: en ambas tablas, u=0.32 y 0.60 nmol/mol; la deriva span depende del nivel, no desaparece al promediar |

“G.1 demuestra aptitud para un objetivo de desempeño bajo los supuestos del ejemplo; no evalúa automáticamente cada promedio real de 8 h. Hay que revisar horas válidas, dependencias, condiciones y calibración propias. No copiamos esos presupuestos como incertidumbre de nuestro equipo ni convertimos el objetivo europeo en obligación local. Para la matriz compacta de qué estimar y qué evidencia reunir en un analizador O₃, consulte el handout teórico GUM–O₃, sección «Qué estimar en un analizador de O₃».”

La tabla de `plantilla_presupuesto.R` enumera el caso EN de laboratorio con valores reconstruidos didácticos; la evaluación de campo requiere sustituirlos por evidencia del sitio y no es el presupuesto del 49i ni del patrón de transferencia.

**Pregunta de representatividad, dentro del bloque:** ¿un presupuesto de O₃ en celda, aire seco y promedio de 60 s demuestra la incertidumbre de la concentración en el lugar y periodo ambiental de interés? Distinga frontera instrumental, línea externa y cobertura espacial/temporal; más repeticiones en celda no resuelven esas diferencias. Respuesta en `SOL_M4.md`, §2.6.

**Referencias:** HORIBA, *APOA-370 Operation Manual*, §10.2, p. impresa 92/PDF 104 (referencia existente). Contraste verificado en `BS EN 14625_2012.pdf`: F.1–F.2, p. física 77; F.4, p. 84; G.1–G.3, pp. 85–87; G.3, ecuaciones G.17–G.22, pp. 92–93; G.4, p. 94.

#### 3. Elementos técnicos del handout

#### Qué estimar en un analizador de O₃

Alcance: presupuesto del analizador O₃; no incluye presupuestos propios del SRP/fotómetro primario ni del patrón de transferencia. Sí incluye la incertidumbre del gas/patrón de calibración cuando es una entrada del analizador. Las filas aplicables dependen del mensurando y deben estimarse con datos del equipo/sitio, no copiarse de los ejemplos EN.

| Componente | Estimación/evidencia a revisar | Laboratorio y campo |
|---|---|---|
| \(u_{r,z},u_{r,lh}\): repetibilidad en cero y a \(l_h\) | Ensayos repetidos del analizador al cero y nivel de evaluación, con promedio y periodo definidos; distinguir lectura individual de promedio. | Laboratorio: repetibilidad al umbral; campo: usar la mayor entre esa repetibilidad y la reproducibilidad de campo (\(u_{r,C}=\max(u_{r,lh},u_{r,f})\)), no sumarlas automáticamente. |
| \(u_{l,lh}\): falta de ajuste | Réplicas por nivel, medias, residuos relativos y \(r_{max}\); usar \(u_{l,lh}=(r_{max}/100)l_h/\sqrt3\). | Evaluación de laboratorio/desempeño; conservar aparte el test y el criterio de aceptación. |
| \(u_{cg}\): gas/patrón de calibración | Certificado vigente, concentración, incertidumbre, factor de cobertura y procedimiento de calibración; comprobar qué incluye. | Entrada del analizador en laboratorio y campo; no es el presupuesto del patrón de transferencia. |
| \(u_{gp},u_{gt},u_{st},u_V\): presión y temperatura del gas, temperatura ambiente y tensión | Ensayos de sensibilidad/rango con registros del montaje; especificación del fabricante solo si corresponde a la condición y base usadas. | Laboratorio: condiciones controladas; campo: condiciones reales y evidencia del sitio. |
| \(u_{H_2O},u_{int}\): humedad e interferentes | Ensayos propios con matriz pertinente; fichas o literatura sirven para seleccionar ensayos, no sustituyen caracterización local. | Evaluar cuando sean pertinentes al equipo y al aire muestreado; evitar doble conteo con otras filas. |
| \(u_{av}\): promediación | Ensayo del sistema de adquisición/filtro para el periodo del resultado; series autocorrelacionadas, no asumir reducción \(1/\sqrt n\). | Debe corresponder al promedio real (horario o 8 h). |
| \(u_{\Delta sc}\): diferencia de puertos | Comparación de la respuesta por los puertos de muestra y calibración. | Laboratorio y campo, cuando sea pertinente al montaje; no cubre automáticamente pérdidas en la línea externa. |
| \(u_{zg}\): gas cero | Ensayo/certificado de composición e impurezas del aire cero usado en la calibración. | Término adicional de operación real en F/G; sustituir supuestos por evidencia del sitio. |
| Reproducibilidad y deriva de campo | Historial del analizador, verificaciones/calibraciones entre operadores, condiciones y periodos; cuantificar cambios de cero/span. | Componentes de campo según el modelo; no sumar reproducibilidad y repetibilidad si cubren las mismas variaciones. |

En laboratorio, EN 14625 expresa la combinación como suma de varianzas independientes aplicables: \(u_c^2=u_{r,z}^2+u_{r,lh}^2+u_{l,lh}^2+u_{gp}^2+u_{gt}^2+u_{st}^2+u_V^2+u_{H_2O}^2+u_{int}^2+u_{av}^2+u_{\Delta sc}^2+u_{cg}^2\). En campo se conserva \(u_{r,z}\), se sustituye \(u_{r,lh}\) por \(u_{r,C}\) y se agregan derivas de cero/span a largo plazo; la operación real de F/G añade \(u_{zg}\), usando evidencia del sitio. F/G son informativos y no crean obligaciones locales. Sus ejemplos usan \(l_h=120\) nmol/mol para la alerta horaria y \(l_{8h}=60\) nmol/mol para el objetivo de 8 h, no valores por defecto del equipo. (EN 14625:2012, E.3, ecuación E.3 y Tablas E.2–E.3, pp. físicas 61–62; E.3.2, ecuaciones E.6–E.27, pp. 63–69; E.5.1–E.5.2, Tabla E.5 y ecuación E.28, pp. 71–74; F.2, ecuación F.1, pp. 77–78; G.2, ecuación G.1, p. 85; ejemplos F.4/G.4, pp. 84/94.)

### 4. Propagación mediante marco GUM clásico (GUF)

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

#### 4.4 Presupuesto y contribuciones

El presupuesto debe incluir cada entrada, su estimación, la unidad, la PDF o el método, el divisor, la incertidumbre estándar, los grados de libertad, la sensibilidad, la contribución y el origen. La participación en la varianza de un componente independiente es

\[
p_i=100\frac{c_i^2u^2(x_i)}{u_c^2(y)}\ \%.
\]

Con correlaciones, el reparto simple puede ser engañoso porque los términos cruzados no pertenecen exclusivamente a una entrada. Deben informarse por separado o distribuirse con convención explícita.

La clasificación de las contribuciones orienta la mejora. Reducir un componente pequeño no cambia el resultado. Pero un componente omitido no aparece en la clasificación: la revisión física del modelo sigue siendo indispensable.

#### 4.5 Welch–Satterthwaite y factor de cobertura

Cuando la incertidumbre combinada depende de componentes con grados de libertad finitos, los grados efectivos se aproximan mediante Welch–Satterthwaite (JCGM 100, Anexo G.4) por

\[
\nu_{\mathrm{eff}}=
\frac{u_c^4(y)}{
\displaystyle\sum_{i=1}^{N}
\frac{u_i^4(y)}{\nu_i}},
\]

para la forma usual con componentes independientes. Los componentes con \(\nu_i=\infty\) aportan cero al denominador. El resultado suele truncarse hacia abajo de manera conservadora al consultar los cuantiles.

Para una probabilidad bilateral \(p\), el factor se obtiene de la distribución \(t\):

\[
k=t_{(1+p)/2,\nu_{\mathrm{eff}}}.
\]

Ejemplo: dos contribuciones independientes, \(u_1=0.50\) nmol/mol con \(\nu_1=9\), y \(u_2=0.30\) nmol/mol con \(\nu_2=\infty\):

\[
u_c=\sqrt{0.50^2+0.30^2}=0.583\ \text{nmol/mol},
\]

\[
\nu_{\mathrm{eff}}=
\frac{0.583^4}{0.50^4/9}\approx16.6.
\]

Para 95 %, \(k\) es cercano a 2.12, no exactamente 2. La incertidumbre expandida es aproximadamente 1.24 nmol/mol.

Welch–Satterthwaite es una aproximación asociada a las condiciones del GUF y a una distribución t efectiva. Si la salida es fuertemente asimétrica o el modelo no es lineal, un intervalo obtenido mediante MCM puede ser más apropiado.

---


### 7. Informe según GUM §7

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

#### 7.3 Redondeo

Los cálculos intermedios conservan una precisión suficiente. El redondeo se realiza al final. La práctica habitual es la siguiente:

- informar la incertidumbre con una o dos cifras significativas, según la política y la estabilidad;
- redondear la estimación a la misma posición decimal que la incertidumbre;
- evitar más dígitos de los justificados;
- no redondear los componentes antes de la combinación.

Si la decisión depende de un límite, la regla de decisión y el riesgo deben documentarse por separado. La incertidumbre no sustituye el criterio de conformidad.

#### 7.4 Lista de comprobación

Antes de aprobar el informe:

- ¿El mensurando está especificado sin ambigüedad?
- ¿El modelo representa la operación real y las etapas de transferencia?
- ¿Los efectos conocidos se corrigieron cuando correspondía?
- ¿Los datos Tipo A son estables e independientes, o se trató la autocorrelación?
- ¿Las PDFs Tipo B corresponden a la información disponible?
- ¿Se incluyeron las correlaciones por fuentes compartidas?
- ¿Se evitó el doble conteo según GUM §4.3.10?
- ¿El factor de cobertura corresponde a los grados y a la distribución?
- ¿El MCM, si se usó, alcanzó la tolerancia adaptativa?
- ¿Están declarados el intervalo y la probabilidad?
- ¿La trazabilidad y las fuentes pueden auditarse?

---
## 4. Ejercicio / actividad

### 4 Ejercicio/actividad

#### Presupuesto Tipo B del Thermo 49i y comparación con APOA-370 — 0:43 a 1:14; acumulado 1:14 (31 min)

**Apoyo en el handout:** ver Handout teórico, §3.8 — Ejemplo Tipo B con especificación genérica, como modelo de conversión de una especificación a incertidumbre estándar, y §4.4 — Presupuesto y contribuciones, para la estructura de la tabla y la clasificación.

**Organización:** parejas; una persona opera la plantilla y la otra verifica manual y trazabilidad. Intercambian funciones a mitad del ejercicio.

**Datos del caso 1 a 120 nmol/mol:** ruido RMS 0.25 ppb, normal con divisor 1; deriva de cero en 24 h con límite 1.0 ppb, rectangular; deriva de span precargada como 1 % de 120 ppb, rectangular, pero marcada para auditoría frente al periodo mensual del manual; linealidad 1 % de escala completa de 200 ppb, rectangular; efecto de presión equivalente 0.36 ppb, rectangular y con fuente pendiente; resolución 0.1 ppb tratada como semiancho 0.05 ppb, rectangular y con fuente pendiente; certificado de calibración con \(U=1.8\) ppb y \(k=2\), con fuente pendiente. Use \(c_i=1\), independencia y grados de libertad infinitos para este ejercicio Tipo B.

**Secuencia de trabajo:**

1. **0:43–0:49:** registre cada componente, valor, unidad, PDF, divisor, fuente declarada y alcance/cobertura de evidencia.
2. **0:49–0:57:** convierta las entradas a incertidumbres estándar y ejecute el caso 1 de `plantilla_presupuesto.R`.
3. **0:57–1:03:** compruebe combinación en cuadratura y ordene componentes por contribución, sin confundir clasificación matemática con validez metrológica.
4. **1:03–1:09:** audite las filas contra Thermo Table 1-1: clasifique como verificada, interpretación no respaldada o fuente adicional requerida.
5. **1:09–1:14:** compare semicuantitativamente con APOA-370 a escala completa de 200 ppb. Incluya linealidad, reproducibilidad, deriva diaria de cero y span y detección a dos sigma; no calcule un total del APOA ni sume posibles componentes solapados.

**Productos:**

1. tabla completa del caso 1, total combinado, incertidumbre expandida, clasificación matemática y clasificación de evidencia;
2. diagrama causal de una página, con cada fila enlazada a una rama y cada vacío marcado;
3. auditoría de procedencia y párrafo de comparación prudente con APOA-370;
4. plan de reemplazo de tres filas por evidencia propia, ejecutado en la práctica de laboratorio con protocolos concretos: ruido/deriva mediante `practica/E01_ruido_cero.md` y `practica/E08_deriva_cero_span.md` (E08 debe iniciarse ≥7 días antes, ver `practica/P0_agenda_practica.md`), linealidad/falta de ajuste mediante verificación multipunto y residual en `practica/E02_verificacion_multipunto.md`, y pérdidas de línea mediante `practica/E06_transmision_linea.md`; la presión mediante calibración del sensor y diferencia sensor–celda queda documentada como vacío en `practica/E14_recorrido_documental.md` cuando no exista puerto de acceso aprobado;
5. dos salidas conceptuales, sin recalcular: presupuesto actual bottom-up documental y futuro presupuesto híbrido con \(u_{PI}\), patrón y fuentes externas no cubiertas.

Para el presupuesto híbrido use como regla: si la precisión intermedia ya contiene día, operador, recalibración, ambiente y equipo, no añada esas ramas otra vez. Documente cobertura y conserve solo mecanismos externos o no representados (QUAM cap. 7, pp. editoriales 16–25; ejemplo A4, pp. editoriales 60–71; PDF pp. 22–31 y 66–77).

**Resultado esperado, en una línea:** el caso 1 ejecutado sin modificar debe dar aproximadamente \(u_c=1.75\) ppb, \(U=3.50\) ppb con \(k=2\) exacto (\(gl=\infty\)) y \(W=2.9\%\), acompañado de la advertencia de que la deriva de span está mal periodizada frente al manual y tres entradas requieren una fuente adicional.


## 5. Solucionario

## Solución M4 — Presupuesto Tipo B del analizador a 120 nmol/mol

### 1. Enunciado resumido

Construya el presupuesto Tipo B del analizador 49i para una indicación de 120 nmol/mol, usando numéricamente 120 ppb, escala completa de 200 ppb, coeficientes de sensibilidad unitarios e independencia entre componentes. Calcule el total, ordene las contribuciones, audite las filas marcadas como **SUPUESTO**, construya diagrama causal, clasifique cobertura/calidad de evidencia, proponga reemplazo de tres filas, describa presupuesto híbrido y evalúe cualitativamente dependencia con nivel. Realice comparación con APOA-370 sin formar total para este último.

### 2. Solución paso a paso

#### 1. Modelo y conversiones

Para cada componente expresado directamente en ppb equivalentes:

\[
u_i(y)=|c_i|u(x_i), \qquad c_i=1.
\]

Las conversiones aplicables son:

- cifra RMS tratada como incertidumbre estándar: \(u=x\);
- límite bilateral \(\pm a\), con PDF rectangular: \(u=a/\sqrt{3}\);
- incertidumbre expandida de certificado: \(u=U/k\).

La combinación de componentes independientes y la participación en la varianza son:

\[
u_c(y)=\sqrt{\sum_i u_i^2(y)},
\qquad
p_i=100\frac{u_i^2(y)}{u_c^2(y)}.
\]

#### 2. Conversión de cada entrada

1. **Ruido RMS**

   \[
   u_1=0.25\ \text{ppb}.
   \]

2. **Deriva de cero en 24 h**, límite de 1.0 ppb, rectangular

   \[
   u_2=\frac{1.0}{\sqrt3}=0.5774\ \text{ppb}.
   \]

3. **Deriva de span en 24 h**, entrada precargada como 1 % de la lectura de 120 ppb, rectangular

   \[
   a_3=0.01(120\ \text{ppb})=1.2\ \text{ppb},
   \]

   \[
   u_3=\frac{1.2}{\sqrt3}=0.6928\ \text{ppb}.
   \]

4. **Linealidad**, 1 % de la escala completa de 200 ppb, rectangular

   \[
   a_4=0.01(200\ \text{ppb})=2.0\ \text{ppb},
   \]

   \[
   u_4=\frac{2.0}{\sqrt3}=1.1547\ \text{ppb}.
   \]

5. **Efecto de presión**, límite equivalente de 0.36 ppb, rectangular

   \[
   u_5=\frac{0.36}{\sqrt3}=0.2078\ \text{ppb}.
   \]

6. **Resolución**, incremento de 0.1 ppb tratado como intervalo de redondeo, con semiancho de 0.05 ppb y PDF rectangular

   \[
   a_6=\frac{0.1}{2}=0.05\ \text{ppb},
   \]

   \[
   u_6=\frac{0.05}{\sqrt3}=0.0289\ \text{ppb}.
   \]

7. **Certificado de calibración**, \(U=1.8\) ppb y \(k=2\)

   \[
   u_7=\frac{U}{k}=\frac{1.8}{2}=0.9000\ \text{ppb}.
   \]

#### 3. Presupuesto, contribuciones y ranking

| Ranking | Componente | Dato de entrada | PDF y divisor | \(u_i(y)\) (ppb) | \(u_i^2\) (ppb²) | Varianza (%) |
|---:|---|---:|---|---:|---:|---:|
| 1 | Linealidad | 2.0 ppb | rectangular, \(\sqrt3\) | 1.1547 | 1.3333 | **43.5** |
| 2 | Certificado de calibración | \(U=1.8\) ppb, \(k=2\) | incertidumbre expandida, divisor \(k=2\) | 0.9000 | 0.8100 | **26.4** |
| 3 | Deriva de span 24 h | 1.2 ppb | rectangular, \(\sqrt3\) | 0.6928 | 0.4800 | **15.7** |
| 4 | Deriva de cero 24 h | 1.0 ppb | rectangular, \(\sqrt3\) | 0.5774 | 0.3333 | 10.9 |
| 5 | Ruido RMS | 0.25 ppb | normal, 1 | 0.2500 | 0.0625 | 2.0 |
| 6 | Efecto de presión | 0.36 ppb | rectangular, \(\sqrt3\) | 0.2078 | 0.0432 | 1.4 |
| 7 | Resolución | semiancho 0.05 ppb | rectangular, \(\sqrt3\) | 0.0289 | 0.0008 | 0.03 |
|  | **Suma** |  |  |  | **3.0632** | **100.0** |

El ranking es matemático: ordena las contribuciones incluidas, pero no demuestra que una entrada sea válida, pertinente o independiente.

#### 4. Incertidumbre estándar combinada, expandida y relativa

Sustituyendo en la combinación cuadrática:

\[
\begin{aligned}
u_c
&=\sqrt{0.25^2+
\left(\frac{1.0}{\sqrt3}\right)^2+
\left(\frac{1.2}{\sqrt3}\right)^2+
\left(\frac{2.0}{\sqrt3}\right)^2+
\left(\frac{0.36}{\sqrt3}\right)^2+
\left(\frac{0.05}{\sqrt3}\right)^2+
\left(\frac{1.8}{2}\right)^2}\\
&=\sqrt{3.0632\ \text{ppb}^2}\\
&=1.7502\ \text{ppb}\approx1.75\ \text{ppb}.
\end{aligned}
\]

Con grados de libertad infinitos, el factor de cobertura al nivel previsto es aproximadamente \(k=2\):

\[
U=ku_c=2(1.7502\ \text{ppb})=3.5004\ \text{ppb}\approx3.5\ \text{ppb}.
\]

La incertidumbre expandida relativa respecto de 120 ppb es:

\[
W=100\frac{U}{y}
=100\frac{3.5004\ \text{ppb}}{120\ \text{ppb}}
=2.917\%\approx2.9\%.
\]

#### 5. Auditoría de las filas **SUPUESTO**

| Fila | Auditoría | Decisión para el ejercicio | Acción necesaria para un presupuesto defendible |
|---|---|---|---|
| Deriva de span 24 h | **Interpretación no respaldada.** La entrada usa 1 % de 120 ppb en 24 h, pero la especificación real del 49i es menor que 1 % **por mes**, incluyendo la deriva de transductores. También debe declararse con claridad si el porcentaje se aplica a la lectura o a la escala completa. | Se conserva sin modificar para reproducir el caso 1 y se marca como supuesto didáctico. | Sustituirla por el periodo correcto mediante un modelo temporal justificado o, preferiblemente, por datos de verificaciones de span del sistema real. No convertir “por mes” en “por 24 h” solo cambiando la etiqueta. |
| Efecto de presión | **Fuente adicional requerida.** El equivalente de 0.36 ppb no procede de la Table 1-1 citada. Falta documentar el cambio de presión considerado y el coeficiente que lo convierte a ppb. | Se mantiene como límite rectangular de 0.36 ppb únicamente para ejecutar el caso. | Aportar manual, estudio o ensayo que documente el intervalo de presión, la función de influencia, las condiciones y la posible inclusión del efecto en la calibración. |
| Resolución | **Fuente adicional requerida.** La cifra de 0.1 ppb no procede de la Table 1-1 citada. Además, debe confirmarse que representa el incremento digital; solo entonces es coherente usar un error de redondeo entre \(-0.05\) y \(+0.05\) ppb. | Se usa semiancho de 0.05 ppb y PDF rectangular. | Verificar la resolución en la documentación aplicable y evitar confundir resolución, ruido, sensibilidad mínima y límite de detección. Revisar solapamiento con otros componentes. |
| Certificado de calibración | **Fuente adicional requerida.** \(U=1.8\) ppb con \(k=2\) es una entrada supuesta y no una especificación de la Table 1-1. | Se convierte correctamente a \(u=0.9\) ppb. | Consultar el certificado real: mensurando, nivel, vigencia, trazabilidad, factor de cobertura y alcance. Confirmar si ya incorpora repetibilidad, presión, temperatura u otros efectos para impedir doble conteo. |

La deriva de cero, la linealidad y el ruido sí encuentran correspondencia en la Table 1-1, siempre que se conserven sus condiciones: deriva de cero en 24 h; linealidad de ±1 % de escala completa; y ruido de 0.25 ppb RMS para promedio de 60 s y condiciones compatibles.

#### 6. Diagrama causal, cobertura y plan de reemplazo

Diagrama mínimo defendible:

```text
Mensurando: fracción molar de O3 en aire seco a la salida del sistema de acondicionamiento y dentro de la celda del analizador, expresada en nmol/mol, promediada durante 60 s y atribuida mediante calibración vigente; línea externa y representatividad espacial/temporal quedan excluidas
├─ Respuesta instrumental: ruido, resolución, linealidad
├─ Estabilidad: deriva de cero, deriva de span
├─ Condiciones: presión
└─ Referencia/calibración: certificado
```

**Representatividad (pregunta M4-05):** no. El presupuesto cubre la concentración en celda, en aire seco y promediada durante 60 s; no demuestra por sí solo la incertidumbre en el lugar y periodo ambiental de interés. La línea externa puede perder O₃ o modificar la muestra; la ubicación y los intervalos observados pueden no representar ese lugar/periodo. Se requiere evidencia de transmisión, selección del punto y cobertura temporal, ampliando modelo y presupuesto cuando corresponda. Más repeticiones solo reducen el componente aleatorio compatible e independiente: no corrigen pérdidas ni selección inadecuada del muestreo. La representatividad ambiental completa queda fuera del alcance instrumental de este caso.

Cada fila se enlaza a una rama; los vacíos se marcan. Clasificación de calidad:

| Fila | Calidad actual | Cobertura principal | Reemplazo recomendado |
|---|---|---|---|
| Ruido RMS | Verificada para 60 s | Dispersión a promedio declarado | Precisión intermedia de QC bajo promedio real |
| Deriva de cero | Verificada para 24 h | Cambio aditivo corto | QC de ceros entre días/ciclos |
| Deriva de span | Supuesto/extrapolada | No demostrada a 24 h | Historia de verificaciones de span |
| Linealidad | Verificada como límite FS | Falta de ajuste limitada documentalmente | Verificación multipunto y residual |
| Presión | Faltante | No demostrada | Calibración sensor + diferencia sensor–celda |
| Resolución | Faltante | Incremento digital supuesto | Documento/ensayo y revisión contra repetibilidad |
| Certificado | Faltante | Valor de referencia supuesto | Certificado real y declaración de cobertura |

Plan válido selecciona tres reemplazos y explica qué filas se retiran para evitar doble conteo. Presupuesto híbrido futuro puede escribirse conceptualmente como

\[
u_c^2=u_{PI}^2+u_{patron}^2+u_{\text{externas no cubiertas}}^2,
\]

sin sumar nuevamente ruido, deriva, operador o ambiente si ya están incluidos en \(u_{PI}\).

#### 7. Dependencia con nivel

Para

\[
u(c)=\sqrt{u_0^2+(u_r c)^2},
\]

respuesta cualitativa esperada:

- 10 nmol mol⁻¹: término constante \(u_0\) probablemente domina;
- 120 nmol mol⁻¹: ambos pueden ser relevantes, según valores;
- 180 nmol mol⁻¹: término proporcional \(u_r c\) gana peso y puede dominar.

Sin valores de \(u_0\) y \(u_r\), no se afirma cruce numérico. Cerca de cero no se usa incertidumbre relativa como resumen único y se revisan límites físicos.

#### 8. Comparación prudente con el APOA-370

A una escala completa de 200 ppb, la linealidad del 49i y la del APOA-370 se expresan como ±1 % de escala completa; en ambos casos el límite numérico es:

\[
0.01(200\ \text{ppb})=2\ \text{ppb}.
\]

El APOA-370 también declara reproducibilidad de ±1 % de escala completa, equivalente a un límite de ±2 ppb en esa escala. Esta magnitud no debe sumarse automáticamente con linealidad o sensibilidad mínima porque podría existir solapamiento entre los efectos descritos.

Para deriva diaria, el APOA-370 declara ±1 % de escala completa por día tanto para cero como para span, es decir, ±2 ppb/día a 200 ppb de escala completa. Por su parte, el 49i declara deriva de cero menor que 1 ppb en 24 h y deriva de span menor que 1 % por mes. Por ello, la fila didáctica “deriva de span 24 h” no es homóloga a la especificación real del 49i ni debe presentarse como comparación diaria válida.

La sensibilidad mínima del APOA-370 es 0.5 ppb expresada como \(2\sigma\) para intervalos de 0.2 ppm o menores. Bajo una interpretación normal:

\[
1\sigma=\frac{0.5\ \text{ppb}}{2}=0.25\ \text{ppb}.
\]

Ese valor coincide numéricamente con el ruido de 0.25 ppb RMS del 49i, pero las denominaciones y condiciones no son idénticas: el 49i vincula su ruido a un promedio de 60 s. La coincidencia numérica no autoriza a declarar equivalencia metrológica. No se calcula un total del APOA-370 porque la ficha no resuelve pertinencia, independencia, correlaciones ni posibles solapamientos.

### 3. Resultado final destacado

> **Caso 1 a 120 nmol/mol:** \(u_c=1.75\ \text{ppb}\); \(U(k=2)=3.5\ \text{ppb}\); \(W=2.9\%\). El ranking comienza con **linealidad, 43.5 % de la varianza**; **certificado, 26.4 %**; y **deriva de span, 15.7 %**. La deriva de span de 24 h es un supuesto incompatible con el periodo real de **1 % por mes**; presión, resolución y certificado requieren fuente adicional.

### 4. Criterios de valoración

#### Respuesta completa

- muestra las fórmulas de conversión, combinación, expansión y porcentaje relativo;
- sustituye los siete componentes con valores y unidades correctos;
- obtiene \(u_c\approx1.75\) ppb, \(U(k=2)\approx3.5\) ppb y \(W\approx2.9\%\);
- presenta el ranking completo e identifica 43.5 %, 26.4 % y 15.7 % para los tres componentes dominantes;
- audita explícitamente las cuatro filas **SUPUESTO**, incluida la diferencia entre 24 h y 1 % por mes;
- compara linealidad, reproducibilidad, derivas diarias y sensibilidad mínima del APOA-370 sin calcular un total ni equiparar condiciones distintas;
- entrega diagrama causal, cobertura/calidad de evidencia, reemplazo de tres filas, estructura híbrida y dominancia cualitativa a 10, 120 y 180 nmol mol⁻¹.

#### Respuesta parcial

- aplica correctamente la combinación, pero omite sustituciones, unidades, ranking completo o alguna fila de auditoría;
- obtiene valores cercanos por redondeo, pero no justifica la PDF o el divisor de una o más entradas;
- compara ambos analizadores, pero no conserva claramente escala, periodo, condición o significado de \(2\sigma\);
- reconoce que existen supuestos, pero no indica qué evidencia hace falta para reemplazarlos.

#### Respuesta incorrecta

- suma linealmente las incertidumbres estándar o trata todos los límites como incertidumbres estándar;
- usa 1 % de 120 ppb para la linealidad que está especificada respecto de la escala completa de 200 ppb;
- presenta la deriva de span del 49i como 1 % por 24 h sin advertir que la especificación real es por mes;
- atribuye presión, resolución o certificado a la Table 1-1;
- suma las especificaciones del APOA-370 para producir un total o declara equivalencia solo por coincidencia numérica;
- omite unidades o confunde incertidumbre estándar \(u_c\) con incertidumbre expandida \(U\).

### 5. Errores esperables del participante y notas para el instructor

- La plantilla del caso 1 se resuelve **sin corregir sus entradas** para que el cálculo reproducible y la auditoría documental sean actividades separadas.
- Antes de aceptar el ranking, pedir al participante que identifique procedencia, periodo, escala, PDF y posible doble conteo de cada fila.
- Destacar que “mayor contribución” no significa “entrada mejor sustentada”: la deriva de span ocupa el tercer lugar y, al mismo tiempo, es la fila con el problema documental más evidente.
- Aceptar pequeñas diferencias por redondeo, siempre que la suma de varianzas sea aproximadamente 3.0632 ppb² y los resultados redondeados coincidan.
- Para la comparación, exigir lenguaje prudente: una cifra de \(2\sigma\), una cifra RMS, reproducibilidad, linealidad y detección no son intercambiables sin revisar definiciones y condiciones.


## 6. Cierre, errores frecuentes y transición

### 5 Errores frecuentes y preguntas típicas

#### 1:14 a 1:18; acumulado 1:18 (4 min)

**Errores frecuentes:**

- tratar todo límite como incertidumbre estándar sin aplicar divisor;
- leer “1 %” sin indicar si corresponde a lectura o escala completa;
- cambiar “por mes” a “por día” para acomodar la plantilla;
- sumar detección, ruido y reproducibilidad como componentes independientes sin revisar solapamiento;
- atribuir al manual cifras que proceden de un certificado, supuesto o cálculo auxiliar;
- interpretar el primer lugar de la clasificación como prueba de que la fuente está correctamente modelada.

**Preguntas típicas y respuestas cortas:**

1. **¿RMS siempre equivale a incertidumbre estándar?** Solo cuando la definición, el promedio y las condiciones son compatibles con el mensurando.
2. **¿Una especificación “±a” siempre usa rectangular?** No; rectangular es defendible cuando solo se conocen límites y no hay información que favorezca valores internos.
3. **¿Puede usarse la deriva mensual para un resultado diario?** Solo mediante un modelo temporal explícito y evidencia; no cambiando la etiqueta.
4. **¿El componente mayor es siempre el primero que debe reducirse?** No; primero se verifica que sea válido, independiente y pertinente.
5. **¿Por qué no calculamos una incertidumbre total del APOA-370?** Porque la ficha no define por sí sola un presupuesto completo ni resuelve solapamientos y condiciones de uso.


### 6 Dependencia con el nivel y cierre

#### 1:18 a 1:22; acumulado 1:22 (4 min)

QUAM App. E.5 y ejemplo A6 expresan una incertidumbre dependiente del nivel como

\[
u(c)=\sqrt{u_0^2+(u_r c)^2},
\]

donde \(u_0\) reúne términos absolutos como cero, ruido, resolución o residual, y \(u_r c\) reúne escala, patrón, pendiente y T/P relativas. Sin recalcular el caso 1, identifique cualitativamente qué término dominaría a 10, 120 y 180 nmol mol⁻¹. Cerca de cero suele dominar el término constante; a niveles altos, el proporcional. Fuente: QUAM App. E.5, pp. editoriales 117–120 (PDF pp. 123–126), y ejemplo A6, pp. editoriales 81–88 (PDF pp. 87–94).

Para el ejercicio de esta sección, `k=2` es un valor exacto convencional (grados de libertad efectivos infinitos, `gl=Inf`), no una aproximación "≈2"; Welch–Satterthwaite queda para material avanzado cuando existan grados de libertad finitos documentados.

**Enlace con la práctica:** el presupuesto híbrido cualitativo descrito aquí se calcula con datos reales en `practica/E15_presupuesto_hibrido.md`, que integra E01/E09 (u₀), E02 (u_r y residual), E06 (transmisión) y E08 (deriva) sin doble conteo. Ese experimento pertenece a la práctica de laboratorio —contenido aparte del curso— y es independiente del ejercicio documental de este módulo: ninguno reemplaza al otro.

> **Alerta cerca de cero.** La incertidumbre relativa puede crecer sin límite útil, un intervalo simétrico puede incluir valores físicamente imposibles y detección, cuantificación, estimación y decisión no son equivalentes. El análisis numérico queda para material avanzado. Fuente: QUAM App. F, pp. editoriales 121–125 (PDF pp. 127–131).

#### Cierre

Un presupuesto defendible comienza con lectura crítica, definición del efecto y trazabilidad de cada entrada; el cálculo y la clasificación vienen después. El caso mostró qué puede obtenerse de especificaciones y, sobre todo, qué debe reemplazarse con calibraciones y verificaciones propias. En M5 se desarrollará esa evidencia mediante calibración multipunto, análisis de falta de ajuste, deriva y verificación de patrones de transferencia.

