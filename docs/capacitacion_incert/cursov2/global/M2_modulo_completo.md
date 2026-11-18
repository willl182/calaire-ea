# M2 — Modelo de medición: fotometría UV y Beer–Lambert — material integrado

> Documento autocontenido: ficha y objetivos, páginas en orden, material técnico pertinente del handout, actividad y solucionario.

## 1. Ficha y objetivos

### 1. Ficha

**Título:** M2 — Modelo de medición: fotometría UV y Beer–Lambert  
**Duración total:** 48 min  
**Distribución:** exposición guiada, 36 min; ejercicio de sensibilidad y especificación del mensurando, 12 min.  
**Posición en la jornada:** segundo módulo del curso, inmediatamente después de M1 y antes de la introducción sistemática a los conceptos GUM de M3.  
**Prerrequisito:** M1, en particular la distinción entre mensurando, referencia, instrumento y cadena de trazabilidad.  
**Materiales:** diapositiva o pizarra para las ecuaciones; calculadora básica; hoja del ejercicio; extractos de 40 CFR 50 Appendix D, NISTIR 6963, JCGM GUM-6:2020 y handout teórico del curso.

**Idea fuerza del módulo:** una ecuación de medición no es solo una fórmula para obtener un número. Es una representación física que permite identificar qué magnitudes influyen, en qué dirección lo hacen y cuánto aporta la incertidumbre de cada una. En fotometría UV, la temperatura, la presión, la longitud óptica y el coeficiente de absorción producen dependencias proporcionales a la fracción molar; el cociente de intensidades entra mediante un logaritmo y requiere especial atención cuando la transmitancia se aproxima a uno.


### 2. Objetivos específicos

Al finalizar el módulo, la persona participante podrá:

1. **Explicar** cómo la disminución de intensidad UV se relaciona con la cantidad de ozono mediante la ley de Beer–Lambert.
2. **Formular** el modelo de fracción molar \(x=-k_BT\ln(D)/(\sigma LP)\), identificando el significado y las unidades de sus magnitudes de entrada.
3. **Derivar** los coeficientes de sensibilidad respecto de \(L\), \(T\), \(P\), \(D\) y \(\sigma\).
4. **Clasificar** fuentes físicas de incertidumbre como aproximadamente constantes o proporcionales a la fracción molar, cuando el modelo y la evidencia sustenten esa clasificación.
5. **Calcular y comparar** las contribuciones estándar asociadas a temperatura y presión en un punto de medición dado.
6. **Redactar** una especificación completa del mensurando y declarar las fronteras del sistema de medición.


## 2. Páginas del módulo

## M2 — Página 01 — 3.1 Subbloque 1 — De la absorción UV al mensurando (0–10 min; acumulado: 10 min)

- **Sesión:** M2
- **Fuente:** [`modulos/M2_modelo_medicion.md`](../modulos/M2_modelo_medicion.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.1 Subbloque 1 — De la absorción UV al mensurando (0–10 min; acumulado: 10 min)

**Idea fuerza:** el fotómetro no observa directamente una fracción molar; observa una disminución de intensidad y la convierte mediante un modelo físico.

**Guion dictable:** Comencemos por separar tres elementos. El mensurando es la fracción molar de ozono que queremos atribuir al gas. Las observaciones primarias son dos intensidades ópticas: \(I_0\), obtenida para una condición de referencia sin absorción de ozono, e \(I\), obtenida cuando el ozono está presente en el trayecto óptico. El puente entre ambas observaciones y el mensurando es la ley de Beer–Lambert.

Antes de modelar, debe especificarse qué resultado se atribuirá. «Concentración de ozono» es insuficiente. Una formulación adecuada para el caso fotométrico es: «fracción molar de O₃ en aire seco dentro de la celda fotométrica, en nmol mol⁻¹, atribuida mediante Beer–Lambert bajo T y P medidas». QUAM establece una declaración inequívoca del mensurando y un modelo coherente con ella (QUAM cap. 5, pp. editoriales 12–13; PDF pp. 18–19).

Para un resultado de estación debe declararse, no presuponerse, si el mensurando incluye línea, filtro, acondicionamiento, intervalo de promedio y representatividad espacial o temporal. Esas fronteras determinan qué fuentes pertenecen al presupuesto fotométrico y cuáles pertenecen al resultado operativo de red.

La transmitancia se define como

\[
D=\frac{I}{I_0}.
\]

La formulación reglamentaria expresa

\[
\text{Transmittance}=\frac{I}{I_0}=e^{-\alpha c l},
\]

y, al despejar la concentración expresada en partes por millón,

\[
c(\text{ppm})=-\frac{10^6}{\alpha l}\ln\left(\frac{I}{I_0}\right).
\]

La lectura física es directa. Sin absorción, \(I\) e \(I_0\) son casi iguales, \(D\) se aproxima a uno y \(\ln D\) se aproxima a cero. Al aumentar la cantidad de ozono en el camino óptico, disminuye \(D\), el logaritmo se hace más negativo y el signo negativo situado delante de la expresión produce una concentración positiva.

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

La regla final de la EPA de 2023 adopta para el coeficiente de absorción del ozono el valor \(304.39\ \text{atm}^{-1}\text{cm}^{-1}\), con incertidumbre estándar \(0.94\ \text{atm}^{-1}\text{cm}^{-1}\). La incertidumbre estándar relativa correspondiente es aproximadamente \(0.31\,\%\). Este parámetro fija la escala de la medición: una variación relativa en el coeficiente produce una variación relativa de igual magnitud y signo contrario en el resultado calculado.

**Referencia exacta del bloque:** Eurachem/CITAC QUAM 2012, cap. 5, pp. editoriales 12–13 (PDF pp. 18–19); EPA, final rule 2023; **40 CFR Part 50, Appendix D, §4.1**; *Federal Register*, página **70595**, página **1 del PDF**, ecuaciones \(\text{Transmittance}=I/I_0=e^{-\alpha c l}\) y \(c(\text{ppm})=-10^6(\alpha l)^{-1}\ln(I/I_0)\). NISTIR 6963, **§3, página impresa 7**, para el principio de fotometría UV.


## M2 — Página 02 — 3.2 Subbloque 2 — Modelo de fracción molar y condiciones físicas (10–21 min; acumulado: 21 min)

- **Sesión:** M2
- **Fuente:** [`modulos/M2_modelo_medicion.md`](../modulos/M2_modelo_medicion.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.2 Subbloque 2 — Modelo de fracción molar y condiciones físicas (10–21 min; acumulado: 21 min)

**Idea fuerza:** temperatura y presión conectan la absorción observada con el número de moléculas y, por tanto, con la fracción molar.

**Guion dictable:** Para trabajar con fracción molar emplearemos como contenido maestro el modelo

\[
x=-\frac{k_B T\ln(D)}{\sigma L P},
\]

donde \(x\) es la fracción molar, \(k_B\) es la constante de Boltzmann, \(T\) es la temperatura termodinámica del gas, \(P\) es la presión absoluta, \(\sigma\) es la sección eficaz de absorción por molécula, \(L\) es la longitud óptica efectiva y \(D=I/I_0\) es la transmitancia.

Leamos el modelo antes de calcular. La temperatura aparece en el numerador: manteniendo fijas las demás magnitudes de entrada, una temperatura mayor produce una fracción molar calculada mayor. Presión, longitud óptica y sección eficaz aparecen en el denominador: si cualquiera aumenta mientras la absorción observada permanece fija, la fracción molar calculada disminuye. La transmitancia está dentro de un logaritmo y, por ello, su comportamiento no es simplemente proporcional.

El modelo obliga a revisar las unidades y la realización de cada magnitud. \(T\) debe ser temperatura termodinámica, no un valor Celsius insertado directamente. \(P\) debe ser presión absoluta, no manométrica. \(L\) debe representar el trayecto óptico efectivo y no solo una dimensión nominal. La definición y las unidades de \(\sigma\) deben ser compatibles con la formulación molecular. Si se usa el coeficiente \(\alpha\) en \(\text{atm}^{-1}\text{cm}^{-1}\), corresponde emplear la forma reglamentaria y las conversiones pertinentes, no sustituirlo automáticamente en la ecuación molecular.

QUAM distingue entre un **modelo físico racional**, que busca representar una relación física independiente del procedimiento, y un **resultado operacional**, cuya definición puede incorporar muestreo, acondicionamiento y promedio. Beer–Lambert es el núcleo físico; un resultado de red puede requerir factores o términos adicionales. Por ejemplo, sin imponerlos al modelo maestro:

\[
x_{resultado}=x_{BL}\,f_{linea}\,f_h+b_0,
\]

donde `f_linea` representa una corrección residual de transmisión, `f_h` una corrección residual de humedad y `b_0` una corrección aditiva de cero. Cada término se conserva solo si corresponde al mensurando y al sistema declarados, con su evidencia e incertidumbre.

La ecuación (4) de la regulación hace visibles correcciones equivalentes mediante los factores \(T/273\) y \(760/P\), junto con una corrección de longitud asociada a pérdidas de ozono. Esa escritura y el modelo basado en \(k_B\) representan la misma necesidad física: relacionar la absorción con las condiciones del gas y con el camino efectivo de las moléculas que llegan a la celda.

**Referencia exacta del bloque:** **40 CFR Part 50, Appendix D, §4.5.3.10**; *Federal Register*, página **70599**, página **5 del PDF**, ecuación (4), incluidos \(T/273\), \(760/P\) y la corrección de \(L\) por pérdidas. Handout teórico, **§1.2**, modelo de medición. JCGM GUM-6:2020, **§§5.5–5.9 y 6.1–6.7, páginas impresas 4–9**, para especificación y construcción del modelo. Eurachem/CITAC QUAM 2012, caps. 4–5, pp. editoriales 10–13 (PDF pp. 16–19), para flujo de evaluación, modelos racionales y mensurandos operacionales; ejemplo A5, pp. editoriales 72–80 (PDF pp. 78–86).


## M2 — Página 03 — 3.3 Subbloque 3 — Coeficientes de sensibilidad (21–29 min; acumulado: 29 min)

- **Sesión:** M2
- **Fuente:** [`modulos/M2_modelo_medicion.md`](../modulos/M2_modelo_medicion.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.3 Subbloque 3 — Coeficientes de sensibilidad (21–29 min; acumulado: 29 min)

**Idea fuerza:** una derivada convierte la incertidumbre de una magnitud de entrada, expresada en su unidad, en una contribución expresada en la unidad del mensurando.

**Guion dictable:** Para el modelo \(x=f(T,P,L,\sigma,D)\), cada coeficiente de sensibilidad es una derivada parcial evaluada a partir de las mejores estimaciones disponibles. Las derivadas son

\[
c_T=\frac{\partial x}{\partial T}=\frac{x}{T},
\qquad
c_P=\frac{\partial x}{\partial P}=-\frac{x}{P},
\]

\[
c_L=\frac{\partial x}{\partial L}=-\frac{x}{L},
\qquad
c_\sigma=\frac{\partial x}{\partial \sigma}=-\frac{x}{\sigma},
\]

\[
c_D=\frac{\partial x}{\partial D}
=-\frac{k_B T}{\sigma LPD}
=\frac{x}{D\ln D}.
\]

**Elemento técnico incorporado en este punto:**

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

Los signos tienen interpretación física. \(c_T\) es positivo porque un incremento de temperatura incrementa el valor calculado de \(x\). Los coeficientes de presión, longitud y sección eficaz son negativos porque esas magnitudes dividen la expresión. Como \(0<D<1\), \(\ln D\) es negativo; por ello \(c_D\) también es negativo: una transmitancia mayor representa menor absorción y conduce a una fracción molar menor.

La contribución estándar de una magnitud de entrada \(q_i\) se calcula como

\[
u_i(x)=|c_i|u(q_i).
\]

El signo no debe borrarse del razonamiento, porque permite interpretar la respuesta del modelo y resulta necesario al considerar covarianzas. No obstante, para comparar magnitudes de contribuciones independientes se usa el valor absoluto y, al combinar varianzas, cada contribución aparece al cuadrado.

Las sensibilidades relativas de \(T\), \(P\), \(L\) y \(\sigma\) tienen magnitud uno. Un cambio relativo pequeño de uno por ciento en cualquiera produce, en primera aproximación, un cambio relativo de uno por ciento en \(x\), con el signo correspondiente. La sensibilidad a \(D\) contiene \(1/(D\ln D)\). Cuando \(D\) se aproxima a uno, \(\ln D\) se aproxima a cero y la sensibilidad puede crecer; por eso la resolución y estabilidad del cociente de intensidades adquieren especial importancia a baja absorción.

**Referencia exacta del bloque:** Handout teórico, **§4.1**, coeficientes de sensibilidad. JCGM GUM-6:2020, **§§7.1–7.2, páginas impresas 9–10**, evaluación del modelo y sensibilidades. NISTIR 6963, **§11, páginas impresas 14–15**, ecuaciones y presupuesto de incertidumbre.


## M2 — Página 04 — 3.4 Subbloque 4 — Fuentes físicas y componentes constantes o proporcionales (29–36 min; acumulado: 36 min)

- **Sesión:** M2
- **Fuente:** [`modulos/M2_modelo_medicion.md`](../modulos/M2_modelo_medicion.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.4 Subbloque 4 — Fuentes físicas y componentes constantes o proporcionales (29–36 min; acumulado: 36 min)

**Idea fuerza:** el presupuesto debe representar mecanismos físicos; copiar especificaciones sin conectarlas con el modelo no basta.

**Guion dictable:** Para identificar fuentes sin copiar listas, QUAM propone recorrer tanto la ecuación como el proceso y depurar duplicados. Organice el análisis en cuatro grupos: **entradas explícitas** \(T, P, L, \sigma, D\); **operaciones** de generación, transporte, acondicionamiento, lectura y procesamiento; **fuentes externas** como ambiente, interferentes, estabilidad y calibración; y **depuración** de efectos ya cubiertos por otra cifra. Esta estructura procede de QUAM cap. 6, pp. editoriales 14–15 (PDF pp. 20–21), App. C, p. editorial 101 (PDF p. 107), y App. D, pp. editoriales 102–103 (PDF pp. 108–109).

Conectemos cada término con la realización práctica. Primero, las pérdidas de ozono en líneas, conexiones o superficies hacen que la cantidad que llega a la celda sea menor que la presente aguas arriba. La regulación incorpora una corrección asociada a la longitud o al factor de pérdida. Los materiales de las líneas deben seleccionarse y acondicionarse para minimizar reactividad. Una pérdida conocida debe corregirse; la incertidumbre de esa corrección permanece en el presupuesto.

Segundo, los gradientes de temperatura importan porque el valor introducido en la ecuación debe representar el gas en la región pertinente. Un sensor exacto situado en un punto no representativo no elimina la deficiencia del modelo. Deben considerarse calibración, resolución, estabilidad y diferencia entre la temperatura indicada y la temperatura efectiva de la celda.

Tercero, la exactitud de presión influye de manera inversa. Debe verificarse que la presión sea absoluta, que el punto de medición represente la celda y que no se omitan caídas de presión. Calibración, resolución y estabilidad del sensor son fuentes separadas solamente si representan efectos que no están contenidos en una estimación agregada.

Cuarto, la resolución del cociente de intensidades afecta \(D\). Intervienen resolución digital, ruido óptico, estabilidad de la fuente, detección electrónica y cálculo de \(I/I_0\). Debido a la función logarítmica, una resolución fija de señal puede comportarse aproximadamente como una contribución constante en unidades de fracción molar dentro de un intervalo limitado y puede dominar cerca de cero.

**Elemento técnico incorporado en este punto:**

##### Elemento técnico del handout — §4.4
##### 4.4 Presupuesto y contribuciones

El presupuesto debe incluir cada entrada, su estimación, la unidad, la PDF o el método, el divisor, la incertidumbre estándar, los grados de libertad, la sensibilidad, la contribución y el origen. La participación en la varianza de un componente independiente es

\[
p_i=100\frac{c_i^2u^2(x_i)}{u_c^2(y)}\ \%.
\]

Con correlaciones, el reparto simple puede ser engañoso porque los términos cruzados no pertenecen exclusivamente a una entrada. Deben informarse por separado o distribuirse con convención explícita.

La clasificación de las contribuciones orienta la mejora. Reducir un componente pequeño no cambia el resultado. Pero un componente omitido no aparece en la clasificación: la revisión física del modelo sigue siendo indispensable.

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

Conviene distinguir componentes proporcionales y constantes. Incertidumbres relativas aproximadamente constantes de \(\sigma\), \(L\), \(T\) y \(P\) producen contribuciones que aumentan con \(x\). Por ejemplo, la incertidumbre relativa de \(0.31\,\%\) del coeficiente de absorción aporta aproximadamente \(0.31\,\%\) del valor medido. En cambio, resolución, ruido de señal, corrección residual de cero o una pérdida expresada como cantidad fija pueden aportar una magnitud casi constante. Esta clasificación depende del modelo y de la evidencia y no debe imponerse por conveniencia.

**Referencia exacta del bloque:** NISTIR 6963, **§§7–8, páginas impresas 9–10**, materiales y líneas; **§11, páginas impresas 14–15**, presupuesto. **40 CFR Part 50, Appendix D, §4.5.3.10** y *Federal Register*, página **70599**, página **5 del PDF**, corrección de longitud por pérdidas. JCGM GUM-6:2020, **§§5.5–5.9, páginas impresas 4–6**, identificación y representación de efectos. Eurachem/CITAC QUAM 2012, cap. 6, pp. editoriales 14–15 (PDF pp. 20–21), App. C, p. editorial 101 (PDF p. 107), y App. D, pp. editoriales 102–103 (PDF pp. 108–109).


#### 3. Elementos técnicos del handout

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
## 4. Ejercicio / actividad

### 4. Ejercicio/actividad

**Título:** Sensibilidad de la fracción molar a temperatura y presión  
**Tiempo:** 12 min, del minuto 36 al 48.  
**Organización sugerida:** 2 min para especificar mensurando y fronteras; 5 min de cálculo individual; 3 min de comparación en parejas; 2 min de puesta en común.

**Enunciado completo:** Para una medición de fracción molar, calcule los coeficientes de sensibilidad respecto de temperatura y presión y sus contribuciones estándar. Interprete el signo de cada coeficiente y compare las magnitudes obtenidas. La comparación debe hacerse después de convertir ambas incertidumbres de entrada a la unidad del mensurando.

**Datos de entrada:**

- \(x=100\ \text{nmol/mol}\)
- \(T=298.15\ \text{K}\)
- \(P=101.325\ \text{kPa}\)
- \(u(T)=0.15\ \text{K}\)
- \(u(P)=0.05\ \text{kPa}\)
- \(c_T=x/T\)
- \(c_P=-x/P\)
- \(u_T(x)=|c_T|u(T)\)
- \(u_P(x)=|c_P|u(P)\)

**Tareas:**

1. Calcule \(c_T\) en \(\text{nmol mol}^{-1}\text{K}^{-1}\).
2. Calcule \(c_P\) en \(\text{nmol mol}^{-1}\text{kPa}^{-1}\).
3. Calcule \(u_T(x)\) y \(u_P(x)\) en \(\text{nmol/mol}\).
4. Explique por qué \(c_T\) es positivo y \(c_P\) es negativo.
5. Indique cuál contribución es mayor y si la diferencia es relevante para este ejemplo.
6. Complete esta frase: «fracción molar de O₃ en ________, atribuida al punto ________, expresada en ________, obtenida mediante ________ y promediada durante ________; línea, filtro, acondicionamiento y representatividad quedan [incluidos/excluidos]».
7. Indique si los valores de T y P representan el sensor, el gas real dentro de la celda o ambos; anote la evidencia o el vacío.
8. Añada una fuente que no aparezca explícita en la ecuación básica e indique si entraría como factor unitario, término aditivo u otra entrada del modelo.

**Recurso opcional para comprobar sensibilidades:** QUAM App. E.2 propone perturbar una entrada en \(u(x_i)\), recalcular la salida y comparar el cambio con \(|c_i|u(x_i)\). Esta comprobación por hoja de cálculo ayuda cuando las derivadas son menos accesibles, pero no reemplaza la derivación principal (QUAM App. E.2, pp. editoriales 106–107; PDF pp. 112–113).

**Resultado esperado, en una línea:** \(c_T\approx0.335\ \text{nmol mol}^{-1}\text{K}^{-1}\), \(c_P\approx-0.987\ \text{nmol mol}^{-1}\text{kPa}^{-1}\), \(u_T\approx0.0503\ \text{nmol/mol}\), \(u_P\approx0.0494\ \text{nmol/mol}\); las magnitudes son similares.


## 5. Solucionario

## SOL_M2 — Sensibilidad de la fracción molar a temperatura y presión

### 1. Enunciado resumido

Para una medición de ozono de \(x=100\ \text{nmol/mol}\), calcular los coeficientes de sensibilidad y las contribuciones estándar debidas a temperatura y presión. Interpretar sus signos y comparar ambas contribuciones después de expresarlas en la unidad del mensurando. Además, completar especificación del mensurando, aclarar representatividad de T/P y ubicar una fuente no explícita en ecuación básica.

### 2. Solución paso a paso

#### 2.1 Modelo y derivadas

El modelo de Beer–Lambert expresado como fracción molar es

\[
x=-\frac{k_B T\ln(D)}{\sigma L P}.
\]

Para derivar respecto de \(T\), se mantienen constantes \(P\), \(D\), \(\sigma\) y \(L\):

\[
\frac{\partial x}{\partial T}
=-\frac{k_B\ln(D)}{\sigma LP}.
\]

Como

\[
x=-\frac{k_BT\ln(D)}{\sigma LP},
\]

se obtiene

\[
c_T=\frac{\partial x}{\partial T}=\frac{x}{T}.
\]

Para derivar respecto de \(P\):

\[
\frac{\partial x}{\partial P}
=\frac{k_BT\ln(D)}{\sigma L P^2}
=-\frac{x}{P}.
\]

Por tanto,

\[
c_P=\frac{\partial x}{\partial P}=-\frac{x}{P}.
\]

#### 2.2 Coeficiente de sensibilidad a temperatura

Datos:

\[
x=100\ \text{nmol/mol},\qquad T=298.15\ \text{K}.
\]

Sustitución:

\[
c_T=\frac{x}{T}
=\frac{100\ \text{nmol/mol}}{298.15\ \text{K}}
=0.33540\ \text{nmol mol}^{-1}\text{K}^{-1}.
\]

Redondeando:

\[
\boxed{c_T\approx +0.335\ \text{nmol mol}^{-1}\text{K}^{-1}}.
\]

El signo es positivo: si aumenta \(T\) y los demás inputs permanecen constantes, aumenta proporcionalmente la fracción molar calculada.

#### 2.3 Coeficiente de sensibilidad a presión

Datos:

\[
x=100\ \text{nmol/mol},\qquad P=101.325\ \text{kPa}.
\]

Sustitución:

\[
c_P=-\frac{x}{P}
=-\frac{100\ \text{nmol/mol}}{101.325\ \text{kPa}}
=-0.98692\ \text{nmol mol}^{-1}\text{kPa}^{-1}.
\]

Redondeando:

\[
\boxed{c_P\approx -0.987\ \text{nmol mol}^{-1}\text{kPa}^{-1}}.
\]

El signo es negativo: si aumenta \(P\) y los demás inputs permanecen constantes, disminuye la fracción molar calculada porque la presión aparece en el denominador del modelo.

#### 2.4 Contribución estándar de temperatura

La contribución se expresa en la unidad del mensurando:

\[
u_T(x)=|c_T|u(T).
\]

Con \(u(T)=0.15\ \text{K}\):

\[
\begin{aligned}
u_T(x)
&=\left|0.33540\ \text{nmol mol}^{-1}\text{K}^{-1}\right|
  (0.15\ \text{K})\\
&=0.05031\ \text{nmol/mol}.
\end{aligned}
\]

Por tanto,

\[
\boxed{u_T(x)\approx0.0503\ \text{nmol/mol}}.
\]

#### 2.5 Contribución estándar de presión

\[
u_P(x)=|c_P|u(P).
\]

Con \(u(P)=0.05\ \text{kPa}\):

\[
\begin{aligned}
u_P(x)
&=\left|-0.98692\ \text{nmol mol}^{-1}\text{kPa}^{-1}\right|
  (0.05\ \text{kPa})\\
&=0.04935\ \text{nmol/mol}.
\end{aligned}
\]

Por tanto,

\[
\boxed{u_P(x)\approx0.0494\ \text{nmol/mol}}.
\]

#### 2.6 Comparación de magnitudes

La contribución de temperatura es ligeramente mayor:

\[
0.05031-0.04935=0.00096\ \text{nmol/mol}.
\]

La razón entre ambas es

\[
\frac{u_T(x)}{u_P(x)}
=\frac{0.05031}{0.04935}
\approx1.0195.
\]

La contribución de temperatura supera la de presión en aproximadamente

\[
(1.0195-1)\times100\%\approx2.0\%.
\]

Esta diferencia es pequeña para el ejemplo. Ambas contribuciones son, a efectos prácticos, de magnitud similar. Aunque \(|c_P|>|c_T|\), la incertidumbre de presión es menor en su propia unidad; solo después de aplicar cada coeficiente puede hacerse una comparación válida.

#### 2.7 Especificación del mensurando y fronteras

Una respuesta completa puede ser:

> Fracción molar de O₃ en aire seco dentro de celda fotométrica, atribuida al volumen óptico efectivo, expresada en nmol mol⁻¹, obtenida mediante modelo Beer–Lambert con T y P medidas y promediada durante intervalo definido por procedimiento; línea y filtro aguas arriba quedan excluidos del mensurando fotométrico, mientras acondicionamiento interno pertinente queda incluido. Representatividad espacial y temporal de aire ambiente queda excluida.

Otra frontera puede ser válida si se declara y se modela de forma coherente. «Concentración de ozono» sin matriz, punto, unidad, procedimiento, promedio y alcance es insuficiente.

T y P deben representar condiciones reales del gas dentro de región pertinente de celda. Lectura de sensor solo sirve si ubicación, calibración y representatividad están demostradas. Si solo se conoce indicación del sensor, diferencia sensor–gas debe registrarse como vacío o componente.

Ejemplos de fuente no explícita:

- pérdida residual en línea como factor `f_linea` nominalmente cercano a uno;
- humedad residual como factor `f_h`;
- corrección de cero como término aditivo `b_0`.

No deben añadirse si quedan fuera del mensurando o ya están cubiertas por otra evaluación.

### 3. Resultado final

> **Resultado:** \(c_T=+0.335\ \text{nmol mol}^{-1}\text{K}^{-1}\), \(c_P=-0.987\ \text{nmol mol}^{-1}\text{kPa}^{-1}\), \(u_T(x)=0.0503\ \text{nmol/mol}\) y \(u_P(x)=0.0494\ \text{nmol/mol}\). Temperatura produce aumento y presión produce disminución del resultado calculado. Las contribuciones estándar son casi iguales; diferencia de aproximadamente \(0.0010\ \text{nmol/mol}\) no es relevante. Especificación y fronteras deben indicar celda, matriz, unidad, T/P, promedio e inclusión o exclusión de línea, filtro, acondicionamiento y representatividad.

### 4. Criterios de valoración

#### Respuesta completa

- Presenta o deriva correctamente \(c_T=x/T\) y \(c_P=-x/P\).
- Sustituye \(T\) en kelvin y \(P\) como presión absoluta en kilopascales.
- Obtiene valores compatibles con \(+0.335\ \text{nmol mol}^{-1}\text{K}^{-1}\) y \(-0.987\ \text{nmol mol}^{-1}\text{kPa}^{-1}\).
- Calcula \(u_T(x)\approx0.0503\ \text{nmol/mol}\) y \(u_P(x)\approx0.0494\ \text{nmol/mol}\), mostrando cancelación de unidades.
- Explica correctamente ambos signos y concluye que las contribuciones tienen magnitudes similares.
- Completa mensurando y fronteras, explica qué representan T/P y ubica fuente no explícita sin duplicarla.

#### Respuesta parcial

- Usa fórmulas correctas, pero presenta error aritmético menor, redondeo deficiente o alguna unidad incompleta.
- Calcula bien coeficientes o contribuciones, pero no ambos.
- Identifica cuál contribución es mayor, pero no explica por qué la diferencia es pequeña.
- Omite interpretación de uno de los signos sin alterar los resultados numéricos.

#### Respuesta incorrecta

- Usa grados Celsius directamente en el denominador de \(c_T\).
- Trata presión como proporcional positiva y obtiene \(c_P>0\).
- Reporta una «incertidumbre negativa» por conservar el signo de \(c_P\) en la contribución.
- Compara \(u(T)=0.15\ \text{K}\) con \(u(P)=0.05\ \text{kPa}\) sin convertirlas a \(\text{nmol/mol}\).
- Obtiene resultados incompatibles por fórmula, conversión o unidades, sin procedimiento recuperable.

### 5. Errores esperables del participante y notas para el instructor

- Error esperable: usar \(25\ ^\circ\text{C}\) en vez de \(298.15\ \text{K}\). Reforzar que el modelo requiere temperatura termodinámica.
- Error esperable: interpretar signo negativo de \(c_P\) como incertidumbre negativa. Separar dirección de respuesta del modelo y magnitud no negativa de la contribución estándar.
- Error esperable: concluir que presión domina porque \(|c_P|\) es numéricamente mayor. Los coeficientes tienen unidades distintas; comparación válida exige multiplicar por incertidumbres correspondientes.
- Aceptar pequeñas diferencias por redondeo, por ejemplo \(0.050\) y \(0.049\ \text{nmol/mol}\), si procedimiento y unidades son correctos.
- Variante útil: pedir cambios estimados para incrementos positivos \(\Delta T\) y \(\Delta P\). Temperatura debe producir \(\Delta x>0\); presión, \(\Delta x<0\).
- No es necesario combinar \(u_T(x)\) y \(u_P(x)\): ejercicio pide calcular y comparar contribuciones individuales.


## 6. Cierre, errores frecuentes y transición

### 5. Errores frecuentes y preguntas típicas

1. **¿Se puede usar temperatura en grados Celsius dentro del modelo?** No. La ecuación requiere temperatura termodinámica expresada en kelvin.
2. **¿El signo negativo de \(c_P\) significa incertidumbre negativa?** No. El signo indica la dirección del cambio de \(x\); la incertidumbre estándar y la magnitud de la contribución son no negativas.
3. **¿El valor nominal de la longitud de la celda siempre es \(L\)?** No necesariamente. Debe representar la longitud óptica efectiva y considerar la corrección aplicable por pérdidas.
4. **¿La mayor incertidumbre numérica de entrada produce siempre la mayor contribución?** No. Primero debe multiplicarse cada incertidumbre por su coeficiente de sensibilidad y comparar en la unidad de salida.
5. **¿Basta escribir “concentración de ozono” como mensurando?** No. Deben declararse especie, matriz, punto físico, unidad, condiciones, procedimiento, promedio y fronteras pertinentes.
6. **¿Todos los efectos son proporcionales a la fracción molar?** No. Los efectos de escala suelen ser proporcionales, mientras que la resolución, el ruido o el cero pueden comportarse aproximadamente como componentes constantes en un intervalo definido.


### 6. Cierre y transición al M3

El modelo físico nos permitió identificar magnitudes de entrada, signos y factores de conversión hacia la fracción molar. En M3 se usará esta estructura para asignar incertidumbres estándar a las magnitudes de entrada, distinguir evaluaciones Tipo A y Tipo B y comenzar a construir un presupuesto de incertidumbre defendible.

