# M7 — Taller integrador: presupuesto, validación y reporte — material integrado

> Documento autocontenido: ficha y objetivos, páginas en orden, material técnico pertinente del handout, actividad y solucionario.

## 1. Ficha y objetivos

### 1. Ficha

- **Duración:** 85 min.
- **Posición en el curso:** módulo 7 de 7 del recorrido obligatorio; cierre integrador de la jornada de 9 h. M6 NOx se desarrolla antes del taller. M8 Monte Carlo queda como material avanzado opcional fuera de la jornada.
- **Prerrequisitos:** M1–M6; definición de mensurando; evaluaciones Tipo A y Tipo B; conversión a incertidumbres estándar; coeficientes de sensibilidad; ley de propagación GUM; dependencia y covarianza; incertidumbre combinada y expandida; lectura básica de regresión lineal; modelo diferencial NO₂ = NOx − NO visto en M6.
- **Materiales:** `cursov2/casos/extracto_kriss_2024.md`; BIPM.QM-K1 protocol v2.1, App. 1; presupuesto parcialmente resuelto; computador con calculadora u hoja de cálculo; lista combinada GUM §7 + QUAM cap. 9; tres filas EPA de M7-05 y ficha de seguimiento de M7-06 (E08/E02 y dataset sintético multipunto).
- **Modalidad:** trabajo en equipos de dos o tres personas, seguido de revisión cruzada.
- **Entregable:** presupuesto completado, declaración de resultado, propuesta de validación externa, frase de alcance, respuesta breve de transferencia a NOx y una fila de validación de datos; ficha de seguimiento contrastada en el cierre.
- **Relación con la práctica de laboratorio:** este taller y su entregable son **independientes** de la práctica instrumental, que es contenido aparte y no cuenta dentro de las 9 h del curso. El ejercicio con el caso KRISS/BIPM descrito aquí conserva íntegro su rol de cierre evaluado del curso. `practica/E15_presupuesto_hibrido.md` es un **entregable separado y adicional** de la práctica, que aplica el mismo método a evidencia propia; ninguno reemplaza al otro y cada uno se evalúa por su cuenta.
- **Nivel de trabajo:** 100 nmol mol⁻¹.
- **Fuentes de los datos:** resultados públicos de BIPM y KRISS para el presupuesto; supuestos didácticos explícitos para validación EPA; ejemplos ilustrativos E08 y dataset sintético de `datasets/` para seguimiento. No se emplean datos operativos de organizaciones, redes o esquemas externos.

El mensurando es la fracción de cantidad de sustancia de ozono en aire seco, expresada en mol mol⁻¹ o sus múltiplos. Aunque el valor numérico en nmol mol⁻¹ coincide con ppb, el protocolo indica que ppb y ppbv no son unidades recomendadas (BIPM.QM-K1 protocol v2.1, §4, p. 3). Durante el taller se utiliza **nmol mol⁻¹**.

El Apéndice 1 del protocolo comienza en la página 21 de 25. La tabla del presupuesto ocupa las pp. 21–22, la expresión simplificada se deriva en las pp. 22–23 y los términos de covarianza se desarrollan en las pp. 24–25.


### 2. Objetivos específicos

Al finalizar los 85 minutos, cada participante podrá:

1. **Reconocer** las contribuciones del presupuesto fotométrico de BIPM-SRP27 y relacionarlas con la expresión simplificada de \(u(x)\).
2. **Completar** un presupuesto parcialmente resuelto para la relación KRISS-SRP5/BIPM-SRP27 a 100 nmol mol⁻¹.
3. **Propagar** \(u(x)\), \(u(a_0)\), \(u(a_1)\) y la covarianza entre intercepto y pendiente, conservando el signo del término cruzado.
4. **Calcular** \(u_c(y)\) y \(U=2u_c(y)\), justificando brevemente el uso didáctico de \(k=2\).
5. **Completar** flujo QUAM/GUM: especificar, identificar, cuantificar, depurar, combinar, expandir, informar y revisar.
6. **Interpretar y redactar** resultado auditable conforme a GUM §7 y QUAM cap. 9, con mensurando, modelo, estimación, unidad, cobertura, fuentes, condiciones, alcance y limitaciones.
7. **Proponer** validación externa del presupuesto, transferir brevemente el método a NOx y distinguir incertidumbre, criterio de calidad y evidencia de validez; relacionar controles y tendencias con revisión del modelo.


## 2. Páginas del módulo

## M7 — Página 01 — Bloque 1 — Encuadre del caso y flujo maestro — 0–10 min (acumulado: 10 min)

- **Sesión:** M7
- **Fuente:** [`modulos/M7_taller.md`](../modulos/M7_taller.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### Bloque 1 — Encuadre del caso y flujo maestro — 0–10 min (acumulado: 10 min)

**Idea fuerza:** la incertidumbre es parte del resultado; no es una cifra añadida al final.

El docente muestra flujo maestro común de QUAM/GUM: **especificar, identificar, cuantificar, depurar, combinar, expandir, informar y revisar**. Caso KRISS es principalmente bottom-up; revisión final debe preguntar cómo contrastar orden de magnitud mediante QC, comparación independiente u otra evidencia experimental. QUAM organiza evaluación práctica en caps. 4–9; taller usa cap. 9, pp. editoriales 30–32, para cierre documental.

El docente presenta el único entregable y explica que la tabla ya contiene datos y operaciones de arranque. El trabajo del equipo consiste en completar celdas, comprobar coherencia y explicar qué domina el resultado, no en transcribir un presupuesto desde cero.

En 2024, KRISS comparó su patrón nacional KRISS-SRP5 con BIPM-SRP27 mediante el patrón de transferencia KRISS-SRP3. Se realizó una comparación KRISS-SRP5/KRISS-SRP3 antes del transporte, una comparación KRISS-SRP3/BIPM-SRP27 en BIPM y otra comparación después del transporte para examinar estabilidad (KRISS report, §8, p. 3, citado en `cursov2/casos/extracto_kriss_2024.md`, §1).

**Párrafo dictable:** “Una evaluación es defendible cuando otra persona puede identificar el mensurando, reconstruir el modelo, seguir cada contribución y comprender el intervalo informado.”


## M7 — Página 02 — Bloque 2 — Mensurando y modelo — 10–20 min (acumulado: 20 min)

- **Sesión:** M7
- **Fuente:** [`modulos/M7_taller.md`](../modulos/M7_taller.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### Bloque 2 — Mensurando y modelo — 10–20 min (acumulado: 20 min)

**Idea fuerza:** antes de combinar incertidumbres, debe definirse qué resultado se estima y mediante qué relación.

Checklist QUAM cap. 5 para este caso: especie; matriz/base seca; unidad; punto físico del sistema; intervalo de trabajo; relación entre `x` e `y`; alcance de comparación; correcciones y dependencias. Cada equipo debe comprobar ocho elementos antes de calcular.

La relación publicada es

\[
y=a_0+a_1x,
\]

con \(a_0=0.41\ \mathrm{nmol\ mol^{-1}}\), \(u(a_0)=0.28\ \mathrm{nmol\ mol^{-1}}\), \(a_1=0.9971\), \(u(a_1)=0.0046\) y \(\operatorname{cov}(a_0,a_1)=-3.47\times10^{-4}\ \mathrm{nmol\ mol^{-1}}\) (KRISS report, §14.1, ecuaciones 9–10, p. 9).

**Elemento técnico incorporado en este punto:**

##### Elemento técnico del handout — §1.1
##### 1.1 Mensurando y resultado de medición

**Mensurando** es la magnitud que se desea medir. La definición debe ser suficientemente detallada para que el resultado tenga una interpretación inequívoca. En ozono, expresiones como “concentración de ozono” suelen ser insuficientes. Conviene especificar, al menos:

- tipo de magnitud: fracción de cantidad de sustancia, concentración másica u otra;
- matriz gaseosa y condiciones relevantes;
- intervalo temporal o regla de promedio;
- ubicación o punto del sistema al que se refiere;
- condiciones de temperatura y presión, si el resultado se convierte entre bases;
- correcciones aplicadas;
- estado operativo del analizador o patrón.

Ejemplo de definición útil:

> Fracción de cantidad de sustancia de ozono en aire sintético suministrado al puerto de muestra del analizador, promediada durante 10 min después de estabilización, expresada en nmol/mol y corregida mediante función de calibración vigente.

La definición determina qué efectos entran en el modelo. Si el mensurando se refiere a un valor instantáneo, la repetibilidad temporal y la respuesta dinámica tienen un papel distinto que si se refiere a un promedio horario. Si el resultado está corregido a condiciones de referencia, la temperatura y la presión pueden aparecer explícitamente. Si el analizador entrega directamente la fracción molar mediante fotometría UV interna, parte de esos efectos puede estar incorporada en la función de indicación, pero sigue siendo necesario evaluar su influencia residual.

El resultado completo incluye la estimación del mensurando y la declaración de incertidumbre. Una forma compacta es

\[
Y = y \pm U,
\]

acompañada por la unidad, el factor de cobertura o la probabilidad de cobertura, el método para obtener el intervalo y la definición del mensurando. El símbolo \(Y\) representa la magnitud de salida; \(y\), la estimación asignada.

##### Elemento técnico del handout — §1.2
##### 1.2 Modelo de medición

El modelo expresa la relación entre la magnitud de salida y las entradas:

\[
Y=f(X_1,X_2,\ldots,X_N).
\]

Las entradas pueden ser magnitudes medidas directamente, correcciones, parámetros de calibración, constantes físicas o efectos cuya mejor estimación sea cero pero cuya incertidumbre no sea cero. JCGM GUM-6:2020 enfatiza la especificación del mensurando, la identificación de los efectos, la aptitud del modelo para el propósito, la deriva, los efectos compartidos y la validación.

Como ejemplo bajo supuestos explícitos, la fotometría UV basada en Beer–Lambert puede escribirse

\[
x_{O_3}=
-\frac{k_B T}{\sigma LP}\ln(D)
=-\frac{RT}{\sigma LPN_A}\ln(D),
\]

donde \(x_{O_3}\) es la fracción molar, \(\sigma\) es la sección eficaz por molécula, \(L\) es la longitud óptica efectiva, \(P\) es la presión absoluta, \(T\) es la temperatura termodinámica y \(D=I/I_0\) es la transmitancia adimensional. \(k_B=R/N_A\), por lo que ambas formas son equivalentes. En unidades SI, \(k_BT/P\) tiene dimensión de volumen por molécula y \(\sigma L\), de volumen, de modo que el resultado es adimensional. Si \(\sigma\) se expresa sobre una base molar, la ecuación debe reformularse. Los factores adicionales dependen del diseño óptico, del número de celdas y de la convención de señal. La ecuación exacta debe corresponder al instrumento y al procedimiento; no debe copiarse una versión genérica sin revisar las unidades, la geometría y la definición de \(D\).

Como parametrización puramente ilustrativa para calibración frente a patrón de transferencia puede escribirse

\[
y=\frac{I-b}{m}+\Delta_{drift}+\Delta_{env}+\Delta_{int}.
\]

Aquí, \(I\) es la indicación; \(m\) y \(b\) son la pendiente y el intercepto; y los términos \(\Delta\) representan correcciones residuales expresadas en la unidad de salida. La repetibilidad se incorpora normalmente mediante la incertidumbre de \(I\) o del promedio, no como una corrección física independiente. En un sistema real, la deriva, el ambiente y las interferencias pueden actuar sobre \(I\), \(m\), \(b\), la escala completa o el tiempo, y pueden estar correlacionados. El modelo debe ubicar cada efecto donde actúa físicamente. Cuando la mejor estimación de un efecto residual es cero, su incertidumbre todavía puede contribuir.

El modelo puede ser teórico, empírico o híbrido. En una cadena patrón primario–patrón de transferencia–analizador, el modelo suele ser multietapa. Los parámetros compartidos entre puntos de calibración generan correlación. Tratarlos como observaciones independientes produce incertidumbres incoherentes.

##### Elemento técnico del handout — §4.1
##### 4.1 Coeficientes de sensibilidad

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

Para el valor \(x\) asignado por BIPM-SRP27, los coeficientes de sensibilidad son \(c_x=a_1\), \(c_{a_0}=1\) y \(c_{a_1}=x\). El docente distingue el presupuesto fotométrico que produce \(u(x)\) de la propagación posterior hacia \(y\).

**Párrafo dictable:** “La incertidumbre del valor de referencia, las incertidumbres de la regresión y su covarianza cumplen funciones distintas; el modelo conserva esa diferencia.”


## M7 — Página 03 — Bloque 3 — Presupuesto fotométrico de BIPM-SRP27 — 20–34 min (acumulado: 34 min)

- **Sesión:** M7
- **Fuente:** [`modulos/M7_taller.md`](../modulos/M7_taller.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### Bloque 3 — Presupuesto fotométrico de BIPM-SRP27 — 20–34 min (acumulado: 34 min)

**Idea fuerza:** la fotometría UV combina una contribución absoluta y contribuciones proporcionales a la fracción de ozono.

**Elemento técnico incorporado en este punto:**

##### Elemento técnico del handout — §3.2
##### 3.2 Distribución rectangular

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

##### Elemento técnico del handout — §3.3
##### 3.3 Distribución normal

Para \(X\sim N(\mu,\sigma^2)\):

\[
E(X)=\mu,\qquad u(X)=\sigma.
\]

Se usa cuando la estimación y la incertidumbre estándar están disponibles y la forma normal resulta defendible por la información o el mecanismo. Si el certificado informa \(x\pm U\) con un factor \(k\), la conversión usual es

\[
u(x)=\frac{U}{k},
\]

si el certificado define claramente \(U\), \(k\) y la distribución. No debe dividirse por 2 por costumbre cuando el certificado informa un intervalo, una tolerancia o un límite distinto de la incertidumbre expandida.

##### Elemento técnico del handout — §3.4
##### 3.4 Distribución triangular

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

##### Elemento técnico del handout — §4.4
##### 4.4 Presupuesto y contribuciones

El presupuesto debe incluir cada entrada, su estimación, la unidad, la PDF o el método, el divisor, la incertidumbre estándar, los grados de libertad, la sensibilidad, la contribución y el origen. La participación en la varianza de un componente independiente es

\[
p_i=100\frac{c_i^2u^2(x_i)}{u_c^2(y)}\ \%.
\]

Con correlaciones, el reparto simple puede ser engañoso porque los términos cruzados no pertenecen exclusivamente a una entrada. Deben informarse por separado o distribuirse con convención explícita.

La clasificación de las contribuciones orienta la mejora. Reducir un componente pequeño no cambia el resultado. Pero un componente omitido no aparece en la clasificación: la revisión física del modelo sigue siendo indispensable.

El presupuesto se declara aplicable a BIPM-SRP27 y BIPM-SRP28 entre 0 y 500 nmol mol⁻¹ (BIPM.QM-K1 protocol v2.1, App. 1 §1, p. 21).

| Componente | Fuentes publicadas | Distribuciones publicadas | Incertidumbre estándar combinada | Contribución a \(u(x)\) |
|---|---|---|---:|---:|
| Longitud óptica \(L_{opt}\) | escala, repetibilidad, sesgo | rectangular, normal, rectangular | 0.52 cm | \(2.89\times10^{-3}x\) |
| Presión \(P\) | manómetro, diferencia entre celdas | rectangular, rectangular | 0.034 kPa | \(3.37\times10^{-4}x\) |
| Temperatura \(T\) | sonda, sesgo residual | rectangular, rectangular | 0.07 K | \(2.29\times10^{-4}x\) |
| Cociente de intensidades \(D\) | resolución, repetibilidad | rectangular, triangular | \(1.4\times10^{-5}\) | 0.28 nmol mol⁻¹ |
| Sección eficaz \(\sigma\) | valor convencional CCQM.O3.2019 | no indicada | \(0.35\times10^{-19}\ \mathrm{cm^2\ molecule^{-1}}\) | “–” en esta comparación |

Fuente: BIPM.QM-K1 protocol v2.1, App. 1 §1, pp. 21–22. Al comparar fotómetros UV que usan el mismo valor de sección eficaz, su incertidumbre común puede fijarse en cero; debe incluirse al comparar métodos o valores diferentes, o al evaluar el método completo (protocolo §4.1, p. 3).

La expresión simplificada publicada es

\[
u(x)=\sqrt{(0.28)^2+\left(2.92\times10^{-3}x\right)^2},
\]

con \(x\) en nmol mol⁻¹ (App. 1 §2, ecuación 14, p. 23). A 100 nmol mol⁻¹, el participante debe comprobar que \(u(x)\approx0.405\ \mathrm{nmol\ mol^{-1}}\).

Etiquetas de lectura: `D` aporta término absoluto; `L`, `P` y `T` aportan términos proporcionales; `σ` es común y se cancela solo bajo condiciones declaradas de comparación. Forma se conecta con QUAM App. E.5 y ejemplo A6:

\[
u(x)=\sqrt{u_0^2+(u_r x)^2}.
\]

No reutilizar expresión resumida y filas que ya contiene: produciría doble conteo.


## M7 — Página 04 — Bloque 4 — Covarianza y cobertura — 34–48 min (acumulado: 48 min)

- **Sesión:** M7
- **Fuente:** [`modulos/M7_taller.md`](../modulos/M7_taller.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### Bloque 4 — Covarianza y cobertura — 34–48 min (acumulado: 48 min)

**Idea fuerza:** dependencia y cobertura son decisiones visibles del modelo y del informe.

El protocolo señala que las mediciones realizadas con el mismo SRP a distintas fracciones están correlacionadas y desarrolla la covarianza fotométrica en el App. 1 §3, pp. 24–25. En este ejercicio de un solo nivel no se construye una matriz entre niveles; se conserva la covarianza publicada entre \(a_0\) y \(a_1\):

\[
u_c^2(y)=a_1^2u^2(x)+u^2(a_0)+x^2u^2(a_1)+2x\operatorname{cov}(a_0,a_1).
\]

**Elemento técnico incorporado en este punto:**

##### Elemento técnico del handout — §4.2
##### 4.2 Ley de propagación de incertidumbre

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

##### Elemento técnico del handout — §4.3
##### 4.3 Doble conteo: GUM §4.3.10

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

QUAM cap. 8 recomienda representar entradas que comparten patrón, calibración o datos como dependientes cuando corresponda. Covarianza es término cruzado del modelo, no nueva fila positiva. Si se usa valor absoluto o se agrega como componente independiente, cambia modelo y varianza.

El signo negativo no se elimina ni se reemplaza por valor absoluto. Para el ejercicio obligatorio se fija **\(k=2\)** como aproximación convencional a una cobertura de aproximadamente 95 %, adecuada para practicar construcción e interpretación del presupuesto cuando no se dispone de grados de libertad documentados para todas las entradas. Debe declararse que esta elección no sustituye una evaluación de cobertura más detallada cuando el uso previsto la exija.

**Material avanzado opcional, fuera de la actividad de 24 min:** revisar JCGM 100:2008, Anexo G.4, y `handout_teorico_gum_o3.md`, §4.5, para estudiar Welch–Satterthwaite y la selección de un cuantil t cuando existan grados de libertad sustentados. No se asignan grados de libertad ficticios ni se calcula \(\nu_{eff}\) en el entregable obligatorio.


## M7 — Página 05 — Bloque 5 — Trabajo de equipos — 48–72 min (acumulado: 72 min)

- **Sesión:** M7
- **Fuente:** [`modulos/M7_taller.md`](../modulos/M7_taller.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### Bloque 5 — Trabajo de equipos — 48–72 min (acumulado: 72 min)

Los equipos desarrollan la actividad de la sección 4 durante 24 min: lectura hasta el minuto 2; presupuesto hasta el 11; interpretación e informe hasta el 14; validación externa y alcance hasta el 16; transferencia a NOx hasta el 18; una fila EPA hasta el 22; revisión interna hasta el 24. El docente comprueba modelo, unidades, signo de covarianza, \(u_c\), \(U\) y redondeo. Se compactan lectura y discusión para incluir la tarjeta; no se reconstruye la regresión ni se realizan mediciones.

#### Tarjeta breve — Validar datos no es calcular incertidumbre

Fuente: `USEPA - Appendix D Air Quality Handbook.pdf`, revisión 1, marzo de 2017, plantillas Ozone (p. física 5) y NO₂/NOx/NO (p. física 11), **Critical Criteria**. Selección de tres filas; las unidades ppb se conservan al leer la guía.

| Control | Frecuencia de la plantilla | Criterio de la plantilla | Procedencia indicada en la fila |
|---|---|---|---|
| O₃, QC de un punto | Cada 14 días | Magnitud de diferencia <7.1 % o <1.5 ppb, el límite mayor | Control/frecuencia: remisión a 40 CFR Part 58, App. A, §3.1; criterio: recomendación basada en DQO (§2.3.1.2) |
| NO₂/NOx/NO, QC de un punto | Cada 14 días | Magnitud de diferencia <15.1 % o <1.5 ppb, el límite mayor | Control/frecuencia: remisión a 40 CFR Part 58, App. A, §3.1.1; criterio: recomendación basada en DQO (§2.3.1.5) |
| NO₂, eficiencia del convertidor | Durante calibraciones multipunto, span y auditoría; cada 14 días | >96 %; la banda 96–104.1 % es recomendación | Control y >96 %: remisión a 40 CFR Part 50, App. F, §§1.5.10 y 2.4.10; frecuencia y banda: recomendación |

**Consigna, una fila por equipo (4 min):** identifique control, frecuencia y criterio; complete **evidencia / acción / periodo de datos potencialmente afectado** y señale qué parte remite al CFR y cuál es recomendación. Supuestos didácticos, no mediciones: falla el QC de O₃; falta el QC de NO₂ en plazo; la eficiencia supera 96 %, pero rebasa 104.1 %. Use `t₀` = último control satisfactorio pertinente, `t₁` = hallazgo y `t₂` = restablecimiento comprobado; indique qué evidencia permitiría acotar el intervalo.

**Tratamiento según la guía:** las tres filas son criterios críticos; los datos afectados se invalidan salvo justificación convincente y documentada (introducción, p. física 2). `t₀–t₂` es una ventana inicial de investigación, no una regla automática de invalidación; acótela con evidencia y considere el vencimiento si falta un control. La omisión de un chequeo exigido por CFR puede justificar invalidar datos asociados aun si se clasifica como operacional o sistemático (p. física 3).

Son referencias estadounidenses de 2017, sin comprobación de vigencia actual ni obligación local. En operación real, frecuencia, criterio, regla de decisión y tratamiento del periodo proceden del procedimiento aplicable. Un límite de QC no es \(u_c\) ni \(U\); una falla exige investigar validez, no aumentar \(U\) para aceptar datos.


## M7 — Página 06 — Bloque 6 — Revisión cruzada y cierre — 72–85 min (acumulado: 85 min)

- **Sesión:** M7
- **Fuente:** [`modulos/M7_taller.md`](../modulos/M7_taller.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### Bloque 6 — Revisión cruzada y cierre — 72–85 min (acumulado: 85 min)

**Elemento técnico incorporado en este punto:**

##### Elemento técnico del handout — §7.1
##### 7.1 Contenido mínimo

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

##### Elemento técnico del handout — §7.2
##### 7.2 Forma de expresar el resultado

Caso aproximadamente simétrico:

> Fracción molar de ozono: \(y=80.4\ \text{nmol/mol}\). Incertidumbre estándar combinada: \(u_c=0.62\ \text{nmol/mol}\). Incertidumbre expandida: \(U=1.3\ \text{nmol/mol}\), con \(k=2.09\), correspondiente a probabilidad de cobertura aproximada de 95 % y \(\nu_{eff}=19\). Resultado: \((80.4\pm1.3)\ \text{nmol/mol}\).

Caso asimétrico MCM:

> Fracción molar de ozono estimada: \(80.5\ \text{nmol/mol}\). Incertidumbre estándar: \(0.65\ \text{nmol/mol}\). Intervalo de cobertura más corto de 95 %: [79.4, 81.9] nmol/mol, obtenido mediante MCM adaptativo con tolerancia numérica \(\delta=0.01\ \text{nmol/mol}\).

No debe escribirse “95 % de confianza” sin aclarar el marco estadístico. En el GUM se habla de una probabilidad de cobertura basada en la información disponible. Tampoco debe informarse \(k=2\) y “95 %” como una equivalencia exacta cuando la distribución o los grados de libertad no la sustentan.

##### Elemento técnico del handout — §7.3
##### 7.3 Redondeo

Los cálculos intermedios conservan una precisión suficiente. El redondeo se realiza al final. La práctica habitual es la siguiente:

- informar la incertidumbre con una o dos cifras significativas, según la política y la estabilidad;
- redondear la estimación a la misma posición decimal que la incertidumbre;
- evitar más dígitos de los justificados;
- no redondear los componentes antes de la combinación.

Si la decisión depende de un límite, la regla de decisión y el riesgo deben documentarse por separado. La incertidumbre no sustituye el criterio de conformidad.

##### Elemento técnico del handout — §7.4
##### 7.4 Lista de comprobación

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

**Distribución de los 13 min:** revisión cruzada (6), contraste de la tarjeta EPA (3), ficha de seguimiento (3) y cierre (1). Sustituye parte de la lectura de la lista; no añade actividad instrumental.

Cada equipo intercambia presupuesto e informe. Lista combinada GUM §7 + QUAM cap. 9, agrupada para la revisión:

1. mensurando inequívoco, resultado y unidad;
2. modelo, fuentes, correcciones, método y referencias;
3. \(u_c\) y \(U\) distinguidas, \(k\) y cobertura aproximada;
4. condiciones, alcance y asimetría, si aplica;
5. redondeo coherente y regla de decisión, si se declara conformidad;
6. dependencias, covarianzas con signo y ausencia de doble conteo.

No usar “95 % de confianza” sin marco. Redondear `U` a una o dos cifras significativas y resultado a misma posición. Separar resultado metrológico de decisión de conformidad. En la tarjeta EPA, contrastar **evidencia, acción y periodo afectado**, sin confundir remisión al CFR, recomendación de guía e incertidumbre del resultado; consultar SOL_M7, §6.

#### Ficha breve — Del control a la revisión del presupuesto

Respaldo: `BS EN ISO_IEC 17025_2017.pdf`, §7.6 (contribuciones significativas; §7.6.3, nota 2, factores críticos bajo control) y §7.7.1 (registro que permita detectar tendencias), p. física 21; continuación de §7.7.1 y acciones de §7.7.3, p. física 22. Para laboratorios dentro de su alcance, la norma exige seguimiento planificado y revisado; no fija aquí frecuencias ni límites universales. **Frecuencia, criterio y regla de decisión: procedimiento aplicable**, identificado por versión en la ficha.

| Control | Criterio | Registro | Tendencia | Acción | Motivo para revisar modelo o incertidumbre |
|---|---|---|---|---|---|
| Cero/span, ejemplo ilustrativo E08 | Procedimiento aplicable, para el periodo y política de corrección | Ceros día 0/24 h/7 d: 0.20/0.75/1.65 nmol/mol; span corregido: 150.20/149.85/148.90 nmol/mol | Cero aumenta; respuesta de span disminuye | Investigar aun si cumple límites; conservar estado encontrado y evaluar periodo desde último control pertinente hasta restablecimiento comprobado | Revisar intervalo de corrección, término absoluto de cero y relativo de span; no duplicar efectos incluidos en precisión intermedia |
| Verificación E02 con `dataset_verificacion_multipunto.csv` **sintético** | Procedimiento aplicable: diferencias, residuos y estabilidad entre ciclos | A nominal 100, ciclos 1–3: `d=UUT−X≈−0.210/−0.569/+0.629 nmol/mol`; `X=(lectura_ref+0.4)/1.003` | Estas tres diferencias no muestran deriva monótona; revisar también todos los niveles y residuos | Conservar datos y corrección del certificado; continuar seguimiento; investigar estructura residual si aparece | Curvatura o cambio persistente exigirían revisar rango/modelo y pendiente; tres ciclos conformes no validan estabilidad anual |

Las cifras E08 son ilustrativas; las del dataset son sintéticas (ppb en el CSV, numéricamente equivalentes a nmol/mol). No son datos del caso KRISS ni validación independiente si se reutilizan para estimar componentes. Registrar también fecha, equipo, procedimiento/versión, responsable, periodo de datos evaluado y decisión. Un control fuera de criterio exige actuar para evitar informar resultados incorrectos; una tendencia dentro de límites justifica investigar, no invalidar automáticamente ni aumentar `U` para aceptar datos.

**Párrafo dictable:** “El presupuesto cuantifica incertidumbre; el control aporta evidencia de validez. Si cambian las condiciones o aparece una tendencia, investigamos su causa y el periodo afectado antes de mantener o revisar el modelo y sus componentes.”


#### 3. Elementos técnicos del handout

#### 1.1 Mensurando y resultado de medición

**Mensurando** es la magnitud que se desea medir. La definición debe ser suficientemente detallada para que el resultado tenga una interpretación inequívoca. En ozono, expresiones como “concentración de ozono” suelen ser insuficientes. Conviene especificar, al menos:

- tipo de magnitud: fracción de cantidad de sustancia, concentración másica u otra;
- matriz gaseosa y condiciones relevantes;
- intervalo temporal o regla de promedio;
- ubicación o punto del sistema al que se refiere;
- condiciones de temperatura y presión, si el resultado se convierte entre bases;
- correcciones aplicadas;
- estado operativo del analizador o patrón.

Ejemplo de definición útil:

> Fracción de cantidad de sustancia de ozono en aire sintético suministrado al puerto de muestra del analizador, promediada durante 10 min después de estabilización, expresada en nmol/mol y corregida mediante función de calibración vigente.

La definición determina qué efectos entran en el modelo. Si el mensurando se refiere a un valor instantáneo, la repetibilidad temporal y la respuesta dinámica tienen un papel distinto que si se refiere a un promedio horario. Si el resultado está corregido a condiciones de referencia, la temperatura y la presión pueden aparecer explícitamente. Si el analizador entrega directamente la fracción molar mediante fotometría UV interna, parte de esos efectos puede estar incorporada en la función de indicación, pero sigue siendo necesario evaluar su influencia residual.

El resultado completo incluye la estimación del mensurando y la declaración de incertidumbre. Una forma compacta es

\[
Y = y \pm U,
\]

acompañada por la unidad, el factor de cobertura o la probabilidad de cobertura, el método para obtener el intervalo y la definición del mensurando. El símbolo \(Y\) representa la magnitud de salida; \(y\), la estimación asignada.


#### 1.2 Modelo de medición

El modelo expresa la relación entre la magnitud de salida y las entradas:

\[
Y=f(X_1,X_2,\ldots,X_N).
\]

Las entradas pueden ser magnitudes medidas directamente, correcciones, parámetros de calibración, constantes físicas o efectos cuya mejor estimación sea cero pero cuya incertidumbre no sea cero. JCGM GUM-6:2020 enfatiza la especificación del mensurando, la identificación de los efectos, la aptitud del modelo para el propósito, la deriva, los efectos compartidos y la validación.

Como ejemplo bajo supuestos explícitos, la fotometría UV basada en Beer–Lambert puede escribirse

\[
x_{O_3}=
-\frac{k_B T}{\sigma LP}\ln(D)
=-\frac{RT}{\sigma LPN_A}\ln(D),
\]

donde \(x_{O_3}\) es la fracción molar, \(\sigma\) es la sección eficaz por molécula, \(L\) es la longitud óptica efectiva, \(P\) es la presión absoluta, \(T\) es la temperatura termodinámica y \(D=I/I_0\) es la transmitancia adimensional. \(k_B=R/N_A\), por lo que ambas formas son equivalentes. En unidades SI, \(k_BT/P\) tiene dimensión de volumen por molécula y \(\sigma L\), de volumen, de modo que el resultado es adimensional. Si \(\sigma\) se expresa sobre una base molar, la ecuación debe reformularse. Los factores adicionales dependen del diseño óptico, del número de celdas y de la convención de señal. La ecuación exacta debe corresponder al instrumento y al procedimiento; no debe copiarse una versión genérica sin revisar las unidades, la geometría y la definición de \(D\).

Como parametrización puramente ilustrativa para calibración frente a patrón de transferencia puede escribirse

\[
y=\frac{I-b}{m}+\Delta_{drift}+\Delta_{env}+\Delta_{int}.
\]

Aquí, \(I\) es la indicación; \(m\) y \(b\) son la pendiente y el intercepto; y los términos \(\Delta\) representan correcciones residuales expresadas en la unidad de salida. La repetibilidad se incorpora normalmente mediante la incertidumbre de \(I\) o del promedio, no como una corrección física independiente. En un sistema real, la deriva, el ambiente y las interferencias pueden actuar sobre \(I\), \(m\), \(b\), la escala completa o el tiempo, y pueden estar correlacionados. El modelo debe ubicar cada efecto donde actúa físicamente. Cuando la mejor estimación de un efecto residual es cero, su incertidumbre todavía puede contribuir.

El modelo puede ser teórico, empírico o híbrido. En una cadena patrón primario–patrón de transferencia–analizador, el modelo suele ser multietapa. Los parámetros compartidos entre puntos de calibración generan correlación. Tratarlos como observaciones independientes produce incertidumbres incoherentes.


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

### 4. Ejercicio/actividad

#### Enunciado completo

Informe la relación previa al transporte entre KRISS-SRP5 y BIPM-SRP27 para un valor asignado \(x=100\ \mathrm{nmol\ mol^{-1}}\). Complete las celdas marcadas **[completar]**, calcule \(u_c(y)\) y \(U\) con \(k=2\), interprete el presupuesto y redacte una declaración conforme a GUM §7.

Datos:

- \(u(x)=\sqrt{(0.28)^2+(2.92\times10^{-3}x)^2}\ \mathrm{nmol\ mol^{-1}}\).
- \(a_0=0.41\ \mathrm{nmol\ mol^{-1}}\); \(u(a_0)=0.28\ \mathrm{nmol\ mol^{-1}}\).
- \(a_1=0.9971\); \(u(a_1)=0.0046\).
- \(\operatorname{cov}(a_0,a_1)=-3.47\times10^{-4}\ \mathrm{nmol\ mol^{-1}}\).
- \(c_x=a_1\), \(c_{a_0}=1\), \(c_{a_1}=x\).
- \(k=2\), cobertura aproximada de 95 % bajo la convención declarada.

Presupuesto parcialmente resuelto:

| Componente | Origen | Estimación | \(u\) estándar | \(c_i\) | Contribución o término en \(u_c^2\) |
|---|---|---:|---:|---:|---:|
| Valor \(x\) | BIPM App. 1, ec. 14 | 100 nmol mol⁻¹ | **[completar]** | 0.9971 | \((0.9971\,u(x))^2\) |
| Intercepto \(a_0\) | KRISS §14.1 | 0.41 nmol mol⁻¹ | 0.28 nmol mol⁻¹ | 1 | 0.078400 |
| Pendiente \(a_1\) | KRISS §14.1 | 0.9971 | 0.0046 | 100 nmol mol⁻¹ | **[completar]** |
| Covarianza \(a_0,a_1\) | KRISS §14.1 | \(-3.47\times10^{-4}\) nmol mol⁻¹ | no aplica | \(2x\) | **[completar con signo]** |
| **Combinación** | modelo | \(y=0.41+0.9971(100)\) | — | — | \(u_c^2=\) **[completar]** |

Complete además:

1. \(y=\) **[completar]** nmol mol⁻¹.
2. \(u_c(y)=\) **[completar]** nmol mol⁻¹.
3. \(U=2u_c(y)=\) **[completar]** nmol mol⁻¹.
4. Identifique la mayor contribución positiva y explique en una frase el efecto de la covarianza negativa.
5. Redacte el resultado con una o dos cifras significativas en \(U\) y la estimación redondeada a la misma posición decimal.
6. Proponga una **validación externa** capaz de comprobar orden de magnitud del presupuesto: comparación posterior al transporte, QC histórico, otra SRP, repetición independiente o evaluación en segundo nivel.
7. Escriba una frase de **alcance** que indique dónde no aplica resultado.
8. **Transferencia a NOx, máximo 50 palabras:** para modelo \(c_{NO_2}=(c_{NO_x}-c_{NO})/\eta_c\), indique mensurando, una dependencia que debe tratarse y un dato externo útil para validar presupuesto.
9. **Validación de datos O₃/NOx, una fila por equipo:** use la tarjeta de M7-05, basada en `USEPA - Appendix D Air Quality Handbook.pdf`, plantillas Ozone y NO₂/NOx/NO, criterios críticos, pp. físicas 5 y 11. Identifique control, frecuencia, criterio, evidencia, acción y periodo potencialmente afectado; separe remisión al CFR de recomendación de la guía. Son referencias estadounidenses de marzo de 2017 para el ejercicio, no obligaciones locales ni sustituto del presupuesto GUM.

#### Tiempo

**24 min reales:** 2 min para leer y ubicar datos; 9 min para completar y comprobar el presupuesto; 3 min para interpretar y redactar; 2 min para validación externa y alcance; 2 min para transferencia a NOx; 4 min para una fila EPA; 2 min para revisión interna. La tarjeta sustituye parte de la lectura y discusión, no añade tiempo ni mediciones.

#### Resultado esperado

**Una línea:** presupuesto e informe GUM §7 con \(y\), \(u_c(y)\), \(k=2\), \(U\), cobertura, covarianza y fuentes; una fila EPA resuelta y ficha contrastada de forma formativa, sin alterar la rúbrica de 10 puntos.

Estructura de apoyo:

> La fracción de cantidad de sustancia de ozono en aire seco atribuida a KRISS-SRP5 al compararla, antes del transporte, con BIPM-SRP27 para \(x=100\ \mathrm{nmol\ mol^{-1}}\) fue \(y=[valor]\ \mathrm{nmol\ mol^{-1}}\). La incertidumbre estándar combinada fue \(u_c=[valor]\ \mathrm{nmol\ mol^{-1}}\), incluida la covarianza publicada entre intercepto y pendiente. La incertidumbre expandida fue \(U=[valor]\ \mathrm{nmol\ mol^{-1}}\), obtenida con \(k=2\), para una cobertura aproximada de 95 % bajo la convención declarada. La evaluación aplicó propagación GUM al modelo \(y=a_0+a_1x\) y el presupuesto fotométrico de BIPM-SRP27 del App. 1.


## 5. Solucionario

## Solución M7 — Taller integrador: presupuesto y reporte de incertidumbre

### 1. Alcance, mensurando y modelo

El mensurando es la **fracción de cantidad de ozono en aire seco atribuida a KRISS-SRP5 al compararla, antes del transporte, con BIPM-SRP27 para un valor asignado de 100 nmol mol⁻¹**, expresada en nmol mol⁻¹.

Modelo publicado:

\[
y=a_0+a_1x.
\]

Datos:

- \(x=100\ \mathrm{nmol\ mol^{-1}}\);
- \(a_0=0.41\ \mathrm{nmol\ mol^{-1}}\), \(u(a_0)=0.28\ \mathrm{nmol\ mol^{-1}}\);
- \(a_1=0.9971\), \(u(a_1)=0.0046\);
- \(\operatorname{cov}(a_0,a_1)=-3.47\times10^{-4}\ \mathrm{nmol\ mol^{-1}}\);
- \(c_x=a_1\), \(c_{a_0}=1\), \(c_{a_1}=x\).

Fuentes: KRISS report, §14.1, ecuaciones 9–10, p. 9; BIPM.QM-K1 protocol v2.1, App. 1, ecuación 14, p. 23.

### 2. Presupuesto fotométrico de BIPM-SRP27

La expresión publicada es

\[
u(x)=\sqrt{0.28^2+(2.92\times10^{-3}x)^2}\ \mathrm{nmol\ mol^{-1}}.
\]

Para \(x=100\ \mathrm{nmol\ mol^{-1}}\):

\[
\begin{aligned}
u(x)&=\sqrt{0.28^2+(0.00292\times100)^2}\\
&=\sqrt{0.078400+0.085264}\\
&=0.404554\ \mathrm{nmol\ mol^{-1}}.
\end{aligned}
\]

El término constante procede principalmente del cociente de intensidades \(D\). Las contribuciones relativas de longitud óptica, presión y temperatura crecen con \(x\). La incertidumbre de la sección eficaz común se fija en cero para esta comparación entre fotómetros que emplean el mismo valor convencional; no es cero en todo presupuesto fotométrico posible.

### 3. Presupuesto completado

Estimación:

\[
y=0.41+0.9971(100)=100.120\ \mathrm{nmol\ mol^{-1}}.
\]

Propagación:

\[
u_c^2(y)=a_1^2u^2(x)+u^2(a_0)+x^2u^2(a_1)+2x\operatorname{cov}(a_0,a_1).
\]

| Componente | Origen | Estimación | \(u\) estándar | \(c_i\) | Contribución o término en \(u_c^2\) |
|---|---|---:|---:|---:|---:|
| Valor \(x\) | BIPM App. 1, ec. 14 | 100 nmol mol⁻¹ | 0.404554 nmol mol⁻¹ | 0.9971 | 0.162716 |
| Intercepto \(a_0\) | KRISS §14.1 | 0.41 nmol mol⁻¹ | 0.28 nmol mol⁻¹ | 1 | 0.078400 |
| Pendiente \(a_1\) | KRISS §14.1 | 0.9971 | 0.0046 | 100 nmol mol⁻¹ | 0.211600 |
| Covarianza \(a_0,a_1\) | KRISS §14.1 | \(-3.47\times10^{-4}\) nmol mol⁻¹ | no aplica | \(2x\) | −0.069400 |
| **Combinación** | modelo | 100.120 nmol mol⁻¹ | — | — | **0.383316** |

Comprobación numérica:

\[
\begin{aligned}
u_c^2(y)
&=(0.9971)^2(0.404554)^2+(0.28)^2+(100\times0.0046)^2\\
&\quad+2(100)(-3.47\times10^{-4})\\
&=0.162716+0.078400+0.211600-0.069400\\
&=0.383316\ (\mathrm{nmol\ mol^{-1}})^2,
\end{aligned}
\]

\[
u_c(y)=\sqrt{0.383316}=0.619125\ \mathrm{nmol\ mol^{-1}}.
\]

La mayor contribución positiva a la varianza es la asociada a la pendiente \(a_1\). La covarianza negativa reduce la varianza combinada en \(0.069400\ (\mathrm{nmol\ mol^{-1}})^2\); conservar su signo es indispensable.

### 4. Incertidumbre expandida y reporte

Para el ejercicio obligatorio se usa

\[
k=2,
\]

como aproximación convencional a una cobertura de aproximadamente 95 %. La elección es explícita porque las fuentes utilizadas no proporcionan grados de libertad documentados para todas las entradas y el objetivo del taller es construir e interpretar el presupuesto. No debe presentarse \(k=2\) como factor publicado por KRISS o BIPM.

\[
U=ku_c(y)=2(0.619125)=1.23825\ \mathrm{nmol\ mol^{-1}}.
\]

Con redondeo final:

\[
y=(100.12\pm1.24)\ \mathrm{nmol\ mol^{-1}},
\]

con \(u_c=0.619\ \mathrm{nmol\ mol^{-1}}\), \(k=2\), \(U=1.24\ \mathrm{nmol\ mol^{-1}}\) y cobertura aproximada de 95 % bajo la convención declarada.

#### Declaración conforme a GUM §7

La fracción de cantidad de ozono en aire seco atribuida a KRISS-SRP5 al compararla, antes del transporte, con BIPM-SRP27 para un valor asignado de \(100\ \mathrm{nmol\ mol^{-1}}\) fue \(y=100.12\ \mathrm{nmol\ mol^{-1}}\). El resultado se obtuvo mediante el modelo \(y=a_0+a_1x\), con los parámetros de la regresión previa publicados por KRISS y la incertidumbre de \(x\) del presupuesto fotométrico de BIPM-SRP27. La incertidumbre estándar combinada fue \(u_c=0.619\ \mathrm{nmol\ mol^{-1}}\), incluida la covarianza publicada \(\operatorname{cov}(a_0,a_1)=-3.47\times10^{-4}\ \mathrm{nmol\ mol^{-1}}\). La incertidumbre expandida fue \(U=1.24\ \mathrm{nmol\ mol^{-1}}\), obtenida con \(k=2\), para una cobertura aproximada de 95 % bajo la convención declarada. El resultado se expresa como \((100.12\pm1.24)\ \mathrm{nmol\ mol^{-1}}\), donde el valor después de ± es la incertidumbre expandida. Los parámetros y la covarianza proceden del informe KRISS, §14.1, ecuaciones 9–10, p. 9; \(u(x)\) procede del protocolo BIPM.QM-K1 v2.1, App. 1, ecuación 14, p. 23.

### 5. Material avanzado opcional: Welch–Satterthwaite

Welch–Satterthwaite no forma parte del ejercicio obligatorio. Puede estudiarse con JCGM 100:2008, Anexo G.4, y `handout_teorico_gum_o3.md`, §4.5, cuando se disponga de grados de libertad sustentados para las contribuciones relevantes. No corresponde inventar grados de libertad para reproducir una selección de \(k\); si una aplicación exige una cobertura más rigurosa, deben documentarse la información estadística, el cálculo de \(\nu_{eff}\) y el cuantil utilizado.

### 6. Validación externa, alcance y transferencia a NOx

#### Validación externa propuesta

Respuesta válida: repetir comparación después del transporte y contrastar diferencia observada con incertidumbre declarada; usar serie QC histórica bajo condiciones representativas; comparar contra otra SRP o patrón independiente; o repetir evaluación en segundo nivel. Dato debe ser independiente de entradas ya usadas y cubrir condiciones pertinentes. Concordancia razonable apoya orden de magnitud; no prueba presupuesto completo por sí sola.

#### Alcance

Ejemplo: “Resultado aplica a comparación previa al transporte entre KRISS-SRP5 y BIPM-SRP27, a 100 nmol mol⁻¹, bajo modelo y condiciones documentados; no representa por sí solo incertidumbre de medición de estación, línea de muestreo ni otros niveles.”

#### Transferencia a NOx

Respuesta modelo, 45 palabras: “Mensurando: fracción molar de NO₂ calculada en aire de muestra mediante \(c_{NO_2}=(c_{NO_x}-c_{NO})/\eta_c\). Canales NO y NOx comparten calibración y pueden estar correlacionados. Validación externa: GPT independiente o comparación con método selectivo, bajo condiciones representativas de línea y convertidor.”

Debe reconocerse covarianza como término cruzado, incertidumbre de eficiencia y riesgo de doble corrección si software ya aplica \(\eta_c\).

#### Tarjeta de validación O₃/NOx — Respuestas orientativas

Fuente verificada: `USEPA - Appendix D Air Quality Handbook.pdf`, revisión 1, marzo de 2017, plantillas Ozone y NO₂/NOx/NO, **Critical Criteria**, pp. físicas 5 y 11; introducción, pp. físicas 2–4. Se resuelve **una fila por equipo** y se contrastan las tres en el cierre. Los fallos son supuestos didácticos, no mediciones.

| Control, frecuencia y criterio de la plantilla | Evidencia que debe solicitarse | Acción justificada | Periodo de datos potencialmente afectado |
|---|---|---|---|
| QC O₃: cada 14 días; magnitud de diferencia <7.1 % o <1.5 ppb, el límite mayor. Control/frecuencia remiten a Part 58, App. A, §3.1; criterio recomendado con base en DQO §2.3.1.2 | Error calculado, nivel y trazabilidad del patrón, cero/span, alarmas y mantenimiento | Ante falla, distinguir problema del analizador de problema del sistema de comprobación; corregir causa y demostrar restablecimiento | Investigar inicialmente `t₀–t₂`; acotar con controles independientes y cronología. Un control satisfactorio posterior no valida retrospectivamente el periodo |
| QC NO₂/NOx/NO: cada 14 días; magnitud de diferencia <15.1 % o <1.5 ppb, el límite mayor. Control/frecuencia remiten a Part 58, App. A, §3.1.1; criterio recomendado con base en DQO §2.3.1.5 | Último control, vencimiento, registro de omisión y comprobaciones complementarias | Realizar el control omitido, documentar no conformidad y evaluar datos asociados; la omisión no demuestra por sí sola falla instrumental | Señalar vencimiento–`t₂`; ampliar hacia `t₀` si hay indicios previos. No limitar la revisión al instante del hallazgo `t₁` |
| Eficiencia NO₂: durante multipunto, span y auditoría; cada 14 días. Control y >96 % remiten a Part 50, App. F, §§1.5.10 y 2.4.10; frecuencia y banda 96–104.1 % son recomendaciones | Cálculo y datos originales de eficiencia, trazabilidad/estabilidad del ensayo, caudales y respuesta NO/NOx | Si supera 104.1 %, satisface >96 % tal como lo cita la plantilla, pero falla la banda recomendada: investigar sesgo o ensayo, sin atribuir automáticamente deterioro al convertidor | Investigar `t₀–t₂` del control pertinente; delimitar resultados dependientes de conversión. No invalidar automáticamente todos los canales |

`t₀` es el último control satisfactorio pertinente, `t₁` el hallazgo y `t₂` el restablecimiento comprobado. Las tres filas son críticas: la guía plantea invalidar los datos afectados salvo justificación convincente y documentada (p. física 2). La omisión de un chequeo requerido por CFR puede justificar invalidación aun en categorías operacional/sistemática (p. física 3). **Ventana de investigación no equivale a ventana universal de invalidación**; conservar/rechazar datos requiere evidencia y decisión documentadas, no aceptación por defecto. No redondear ni truncar resultados para forzar aceptación (p. física 4).

Las remisiones al CFR son las de esta guía estadounidense de 2017; no verifican su vigencia actual ni crean obligación local. Frecuencias, criterios y tratamiento real del periodo remiten al procedimiento aplicable. Los indicadores agregados de precisión/sesgo de las pp. físicas 7 y 13 no son el criterio de aceptación de un QC individual. Ningún límite de QC equivale a \(u_c\) o \(U\).

#### Ficha de seguimiento — Lectura esperada

Respaldo: `BS EN ISO_IEC 17025_2017.pdf`, §§7.6 y 7.7.1, p. física 21; continuación de §7.7.1 y acciones de §7.7.3, p. física 22. La norma vincula contribuciones significativas y seguimiento con detección de tendencias; la ficha de M7-06/E15 no prescribe frecuencias ni criterios universales.

- **E08, ejemplo ilustrativo:** los ceros 0.20/0.75/1.65 nmol/mol crecen y el span corregido 150.20/149.85/148.90 nmol/mol disminuye. Investigar aun dentro de límites, conservar estado encontrado, condiciones e intervenciones y evaluar periodo afectado. Revisar si correcciones y términos de deriva de cero/span siguen sustentados; no sumarlos si `s_PI` ya cubre los mismos efectos.
- **E02/dataset sintético:** aplicar el certificado simulado `X=(lectura_ref+0.4)/1.003`. A nominal 100, las diferencias de ciclos 1–3 son aproximadamente −0.210/−0.569/+0.629 nmol/mol, sin deriva monótona en esos tres puntos; revisar también residuos y todos los niveles. No inventar una falla del dataset conforme ni extrapolar a un año. Curvatura o cambio persistente, si aparecen, motivan revisar rango/modelo, pendiente y residual antes de recalcular.
- **Registro y decisión:** identificar control, criterio/procedimiento y versión, equipo, fecha, responsable, datos originales, tendencia, acción, periodo y motivo para mantener/revisar modelo o incertidumbre. Si el control sale de criterio, prevenir el reporte de resultados incorrectos; si solo hay tendencia, investigar sin invalidación automática. Aumentar `U` no convierte un dato inválido en válido; datos usados para estimar componentes no son validación independiente.

### 7. Rúbrica corta

| Criterio | Puntaje |
|---|---:|
| Define mensurando, unidad, nivel, alcance y modelo | 1.5 |
| Calcula \(u(x)\) y completa celdas sin doble conteo | 1.5 |
| Propaga \(a_0\), \(a_1\), \(u(x)\) y covarianza con signo | 2.0 |
| Calcula \(u_c\), aplica \(k=2\), obtiene \(U\) y redondea | 1.5 |
| Presenta reporte coherente con GUM §7 y QUAM cap. 9 | 1.5 |
| Propone validación externa pertinente | 1.0 |
| Transfiere método a NOx: mensurando, dependencia y validación | 1.0 |
| **Total** | **10** |

La tarjeta EPA y la ficha se contrastan de forma formativa dentro de los tiempos de M7-05/M7-06, sin añadir puntaje ni sustituir el presupuesto evaluado.

### 8. Errores esperables y cierre

- Clasificar una fuente como Tipo A o Tipo B únicamente por su distribución.
- Llamar al mensurando solo “concentración” o cambiar de unidad sin documentarlo.
- Sumar \(0.28\) y \(2.92\times10^{-3}x\) linealmente.
- Usar la expresión resumida de \(u(x)\) y volver a agregar \(L_{opt}\), \(P\), \(T\) y \(D\).
- Incluir la incertidumbre de \(\sigma\) aunque ambos fotómetros usan el mismo valor convencional, o afirmar que siempre es cero.
- Eliminar el signo negativo de la covarianza o tratarla como incertidumbre independiente.
- Omitir \(u(x)\) y calcular solo la incertidumbre de la recta condicionada a un \(x\) exacto.
- Atribuir \(k=2\) al protocolo BIPM o al informe KRISS.
- Afirmar que \(k=2\) resulta de Welch–Satterthwaite sin calcular grados efectivos sustentados.
- Redondear contribuciones antes de terminar la combinación.
- Informar únicamente \(U\) sin \(u_c\), \(k\), cobertura, modelo y fuentes.

El cierre conecta mensurando, fotometría UV, SRP, propagación, covarianza y reporte. La secuencia transferible es: definir, modelar, documentar, propagar, revisar, interpretar y reportar.


## 6. Cierre, errores frecuentes y transición

### 5. Errores frecuentes y preguntas típicas

1. **¿Tipo A significa “aleatorio” y Tipo B significa “sistemático”?**  
   No. Tipo A y Tipo B describen el método usado para evaluar la incertidumbre, no la naturaleza aleatoria o sistemática del efecto.

2. **¿Por qué no se toma el valor absoluto de la covarianza negativa?**  
   Porque su signo expresa cómo varían conjuntamente intercepto y pendiente. Cambiarlo altera el modelo y la varianza propagada.

3. **¿Se puede sumar directamente 0.28 y \(2.92\times10^{-3}x\)?**  
   No. Son contribuciones estándar independientes en la expresión publicada y se combinan en cuadratura.

4. **¿Por qué aquí se fija \(k=2\)?**  
   Porque el taller prioriza completar e interpretar un presupuesto con información publicada y no dispone de grados de libertad documentados para todas las entradas. Es una aproximación convencional declarada, no un factor oficial de KRISS o BIPM.

5. **¿Cuándo se usaría Welch–Satterthwaite?**  
   Cuando existan grados de libertad sustentados y el uso requiera estimar \(\nu_{eff}\) para seleccionar el factor de cobertura. Se deja como ampliación avanzada opcional.

Errores que deben corregirse antes de entregar: describir el mensurando solo como “concentración”; mezclar nmol mol⁻¹ con otras unidades sin conversión; redondear componentes antes de combinar; omitir \(u_c\) e informar solo \(U\); declarar “95 % de confianza” sin explicar el marco; contar dos veces una contribución ya incluida; tratar la covarianza como fuente independiente; atribuir \(k=2\) al informe del BIPM o de KRISS.


### 6. Cierre y transición

El taller cierra el curso conectando presupuesto, validación de datos y seguimiento de validez, sin confundirlos. M7-06 distribuye los 13 min en revisión cruzada (6), contraste de filas EPA (3), ficha control/criterio/registro/tendencia/acción/motivo de revisión (3) y cierre (1). La ficha usa E08 y el dataset sintético multipunto con la corrección de E02; frecuencias y criterios remiten al procedimiento aplicable. Respaldo: `BS EN ISO_IEC 17025_2017.pdf`, §§7.6 y 7.7.1, p. física 21; continuación de §7.7 y acciones de §7.7.3, p. física 22. La aplicación exige considerar el alcance del laboratorio; no prescribe un calendario universal. Secuencia transferible: definir, modelar, documentar, propagar, revisar e informar sin copiar componentes ajenos al proceso real.

