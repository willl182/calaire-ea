# Módulo 1 — Metrología del ozono y cadena de trazabilidad — material integrado

> Documento autocontenido: ficha y objetivos, páginas en orden, material técnico pertinente del handout, actividad y solucionario.

## 1. Ficha y objetivos

### 1. Ficha

- **Duración total:** 35 min, distribuidos en 27 min de exposición y 8 min de actividad.
- **Posición en la jornada:** primer módulo del curso; establece el vocabulario y la arquitectura metrológica que se utilizarán en los módulos posteriores.
- **Prerrequisitos:** experiencia básica en operación, calibración o verificación de analizadores de gases. No se requiere conocimiento previo de la familia GUM.
- **Materiales:** presentación o pizarra, hojas en blanco, lápices o marcadores de tres colores y, cuando estén disponibles, certificados o registros de calibración que permitan reconocer los enlaces de una cadena real.
- **Tema central:** inestabilidad del ozono, generación dinámica *in situ*, jerarquía SRP de Nivel 1 → patrón de transferencia de Nivel 2 o 3 → analizador, y separación entre la incertidumbre del patrón, la del analizador y la del valor transferido.


### 2. Objetivos específicos

Al finalizar el módulo, la persona participante podrá:

1. **Explicar** por qué la inestabilidad y reactividad del ozono exigen su generación dinámica *in situ* en lugar de su conservación en cilindros certificados.
2. **Ordenar** los elementos de una cadena de trazabilidad de ozono desde el SRP de Nivel 1 hasta el analizador.
3. **Distinguir** la incertidumbre del patrón, la incertidumbre propia del analizador y la incertidumbre del valor transferido durante una calibración.
4. **Identificar** la evidencia documental y los datos metrológicos requeridos en cada enlace de la cadena.
5. **Dibujar** la cadena de trazabilidad aplicable a un resultado de su propia organización y señalar los vacíos que deban confirmarse.


## 2. Páginas del módulo

## M1 — Página 01 — 3.1 Qué significa trazabilidad — 0 a 4 min

- **Sesión:** M1
- **Fuente:** [`modulos/M1_trazabilidad.md`](../modulos/M1_trazabilidad.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.1 Qué significa trazabilidad — 0 a 4 min

**Duración del subbloque:** 4 min. **Minutaje acumulado:** 4 min.

**Idea fuerza:** un resultado de ozono es trazable cuando puede relacionarse con una referencia reconocida mediante una cadena documentada e ininterrumpida de calibraciones, cada una con una contribución de incertidumbre.

**Guion dictable:**

En este módulo vamos a construir una imagen sencilla pero rigurosa de la trazabilidad metrológica del ozono. Al terminar, cada persona podrá dibujar una cadena que comience en una referencia de orden superior, continúe por uno o más patrones de transferencia y llegue al analizador que produce el resultado de rutina. También podrá indicar qué incertidumbre corresponde a cada etapa.

La trazabilidad no es una etiqueta adherida al instrumento ni una propiedad que se obtiene únicamente por tener un certificado vigente. Es una propiedad del **resultado de medición**. Ese resultado debe poder relacionarse con una referencia mediante una secuencia documentada y sin interrupciones de calibraciones. En cada calibración se compara, asigna o transfiere un valor, y cada una incorpora incertidumbre. Por eso la pregunta precisa no es «¿este equipo es trazable?», sino «¿este resultado, obtenido bajo estas condiciones y con esta calibración, conserva una cadena demostrable hasta la referencia?».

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

Un certificado puede ser una evidencia importante, pero no reemplaza el análisis de la cadena. También deben conocerse el mensurando, el intervalo, el procedimiento aplicado, las condiciones de medición, la incertidumbre declarada y la estabilidad entre calibraciones. QUAM recalca que la trazabilidad y la incertidumbre deben sostener cada enlace: un certificado cuyo mensurando no sea compatible, cuyo alcance no cubra el uso o cuya estabilidad no esté demostrada no establece por sí solo la trazabilidad del resultado.

**Referencias exactas:** JCGM GUM-1:2023, §§2.5 y 3.1–3.5, páginas impresas 2–4; Eurachem/CITAC QUAM 2012, §3.3, p. editorial 9 (PDF p. 15); USEPA, *Quality Assurance Handbook for Air Pollution Measurement Systems, Volume II*, §12.1, páginas impresas 3–4 del capítulo (PDF 118–119); *Handout teórico GUM–O₃*, §1.5.


## M1 — Página 02 — 3.2 Por qué el ozono exige generación dinámica — 4 a 9 min

- **Sesión:** M1
- **Fuente:** [`modulos/M1_trazabilidad.md`](../modulos/M1_trazabilidad.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.2 Por qué el ozono exige generación dinámica — 4 a 9 min

**Duración del subbloque:** 5 min. **Minutaje acumulado:** 9 min.

**Idea fuerza:** debido a su inestabilidad y reactividad, el ozono de referencia se genera dinámicamente *in situ* y su valor se asigna mediante fotometría UV; no se conserva como un gas estable en cilindros certificados.

**Guion dictable:**

El ozono presenta una dificultad metrológica particular: es una especie reactiva e inestable. Puede descomponerse y también perderse por interacción con superficies, impurezas, humedad o componentes del sistema de conducción. Por ello no puede tratarse como un gas estable cuya fracción de cantidad de sustancia permanece certificada durante un periodo prolongado dentro de un cilindro.

La consecuencia técnica es que la referencia de ozono debe producirse cuando se necesita. Se parte de aire cero adecuado, se genera ozono de manera controlada y se forma una mezcla dinámica. El valor no queda definido únicamente por el ajuste del generador. Se determina mediante un fotómetro UV de referencia que mide la absorción y aplica el principio de Beer–Lambert con las magnitudes y correcciones correspondientes. El generador suministra el ozono; el sistema fotométrico asigna el valor de referencia.

Esta afirmación debe comunicarse con precisión. La ausencia de cilindros certificados de ozono es una consecuencia técnica de la inestabilidad del gas, de la generación dinámica descrita por la EPA y del diseño de los sistemas fotométricos de referencia. No debe atribuirse como cita literal a NISTIR 6963. Ese informe describe el diseño, la operación y la caracterización de los fotómetros patrón de referencia y permite comprender cómo se realiza y mantiene una referencia de orden superior.

La generación dinámica introduce condiciones que deben controlarse: calidad del aire cero, estabilidad del generador, pérdidas en líneas, tiempo de estabilización, presión, temperatura y respuesta fotométrica. La trazabilidad no se conserva por el nombre del instrumento, sino por el control documentado de estas condiciones y de su incertidumbre.

**Referencias exactas:** USEPA, *Quality Assurance Handbook for Air Pollution Measurement Systems, Volume II*, §§12.1.1 y 12.1.2, páginas impresas 4–6 del capítulo (PDF 119–121); NISTIR 6963, §§1–3 y 11–12, páginas impresas 7 y 14–15.


## M1 — Página 03 — 3.3 La cadena documentada e ininterrumpida — 9 a 14 min

- **Sesión:** M1
- **Fuente:** [`modulos/M1_trazabilidad.md`](../modulos/M1_trazabilidad.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.3 La cadena documentada e ininterrumpida — 9 a 14 min

**Duración del subbloque:** 5 min. **Minutaje acumulado:** 14 min.

**Idea fuerza:** «ininterrumpida» significa que no hay saltos sin evidencia entre el resultado y la referencia; no significa que todos los analizadores deban compararse directamente con el nivel más alto.

**Guion dictable:**

Pensemos en la trazabilidad como una cadena de afirmaciones respaldadas. El analizador indica un valor porque fue calibrado o verificado frente a un patrón. Ese patrón posee una función de respuesta establecida mediante comparación con otro patrón de mayor jerarquía. La secuencia continúa hasta una referencia reconocida. Para que sea ininterrumpida, cada comparación debe estar identificada, documentada y acompañada por su incertidumbre.

Una cadena puede tener varios enlaces y seguir siendo válida. No es necesario ni normalmente conveniente llevar cada analizador al fotómetro primario. Los patrones de transferencia permiten diseminar la referencia sin perder el vínculo metrológico. Para cada enlace debe ser posible responder: qué magnitud se transfirió; en qué intervalo; mediante qué procedimiento; bajo qué condiciones; con qué resultado e incertidumbre; durante qué periodo se considera válida la relación; y qué controles demuestran estabilidad entre calibraciones.

La compatibilidad del mensurando es crítica. No basta con que todos los documentos empleen la palabra «ozono». Deben ser coherentes la magnitud y la unidad, la matriz gaseosa, las condiciones de referencia, el intervalo de concentración, el modo de promedio, las correcciones y el punto físico al que se atribuye el valor. Una conversión o corrección no documentada puede romper la interpretación de la cadena aunque todos los instrumentos tengan certificado.

También debemos separar trazabilidad y aptitud para el propósito. Un resultado puede tener una cadena documentada y, aun así, una incertidumbre demasiado grande para el uso previsto. La trazabilidad hace auditable el linaje del valor; la aptitud exige además juzgar si el desempeño y la incertidumbre son suficientes.

**Referencias exactas:** JCGM GUM-1:2023, §§3.1–3.5, 4.4 y 4.7, páginas impresas 3–6; USEPA, *Quality Assurance Handbook for Air Pollution Measurement Systems, Volume II*, §12.1, páginas impresas 3–6 del capítulo (PDF 118–121), en particular la definición de cadena ininterrumpida; *Handout teórico GUM–O₃*, §1.5.


## M1 — Página 04 — 3.4 Jerarquía SRP, patrones de transferencia y analizador — 14 a 20 min

- **Sesión:** M1
- **Fuente:** [`modulos/M1_trazabilidad.md`](../modulos/M1_trazabilidad.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.4 Jerarquía SRP, patrones de transferencia y analizador — 14 a 20 min

**Duración del subbloque:** 6 min. **Minutaje acumulado:** 20 min.

**Idea fuerza:** la jerarquía evita comparaciones directas innecesarias con el patrón primario, pero cada descenso de nivel debe conservar el valor, la incertidumbre y la evidencia de estabilidad.

**Guion dictable:**

En la parte superior situamos el **SRP de Nivel 1**, un fotómetro patrón que materializa la referencia de ozono mediante fotometría UV. Su función es proporcionar valores de orden superior con caracterización metrológica rigurosa. La EPA describe la trazabilidad del ozono hacia un fotómetro UV primario y define el patrón primario como el patrón designado o ampliamente reconocido por poseer las más altas cualidades metrológicas disponibles en el contexto establecido.

El siguiente enlace es el **patrón de transferencia de Nivel 2**. Se calibra por comparación frente al SRP de Nivel 1 y permite trasladar la referencia a otros laboratorios o instalaciones. En una cadena más extensa puede existir un **patrón de transferencia de Nivel 3**, calibrado frente al Nivel 2 y utilizado para atender analizadores de rutina. La designación del nivel expresa su posición en la cadena; no sustituye el certificado, la función de calibración ni la demostración de estabilidad.

Finalmente aparece el **analizador**. Este recibe ozono generado y asignado por el patrón de transferencia aplicable. La comparación puede producir una función de calibración, ajustes, correcciones o evidencia de desempeño. El resultado posterior conserva trazabilidad solo si el analizador se usa dentro de las condiciones y el intervalo cubiertos, se controlan los cambios relevantes y se mantiene vigente la cadena.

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

La secuencia puede verbalizarse así: el SRP de Nivel 1 asigna valores al patrón de Nivel 2; el Nivel 2 puede asignarlos a un Nivel 3; y el patrón aplicable asigna valores de calibración al analizador. Cada flecha representa una comparación documentada. Sobre ella deben poder escribirse una fecha, un procedimiento, un intervalo, un resultado y una incertidumbre.

**Referencias exactas:** USEPA, *Quality Assurance Handbook for Air Pollution Measurement Systems, Volume II*, §12.1, páginas impresas 3–6 del capítulo (PDF 118–121), especialmente las definiciones de patrón primario y patrón de transferencia y la trazabilidad hacia un fotómetro UV primario; NISTIR 6963, §§1–3 y 11–12, páginas impresas 7 y 14–15.


## M1 — Página 05 — 3.5 Tres incertidumbres que no deben confundirse — 20 a 27 min

- **Sesión:** M1
- **Fuente:** [`modulos/M1_trazabilidad.md`](../modulos/M1_trazabilidad.md)
- **Tipo:** página/diapositiva del libreto

### Libreto

#### 3.5 Tres incertidumbres que no deben confundirse — 20 a 27 min

**Duración del subbloque:** 7 min. **Minutaje acumulado:** 27 min.

**Idea fuerza:** la incertidumbre del analizador, la incertidumbre del patrón y la incertidumbre del valor transferido responden a preguntas distintas y deben ubicarse en el enlace correcto.

**Guion dictable:**

La **incertidumbre del patrón** acompaña al valor que el patrón de transferencia proporciona bajo condiciones definidas. Puede incluir la incertidumbre recibida del nivel superior y componentes propios, como estabilidad, repetibilidad, resolución, efectos ambientales o deriva, según el modelo y el certificado. No debe reconstruirse improvisadamente si el certificado ya integra esos componentes, porque podrían contarse dos veces.

La **incertidumbre propia del analizador** describe las contribuciones de su indicación y comportamiento: repetibilidad, resolución, ajuste de la función de calibración, deriva, influencias ambientales, respuesta temporal u otros efectos pertinentes. No desaparece porque el patrón tenga alta calidad. Un patrón con incertidumbre pequeña puede revelar la variabilidad del analizador; no convierte al analizador en igualmente preciso.

La **incertidumbre del valor transferido** corresponde a la comparación concreta entre patrón y analizador. Puede integrar la incertidumbre del valor suministrado por el patrón y las contribuciones del proceso de transferencia: estabilidad durante la comparación, pérdidas en el sistema, aire cero, repetibilidad de los puntos, regresión, resolución y condiciones operativas. Acompaña al valor o a la función asignada al analizador durante la calibración.

**Elemento técnico incorporado en este punto:**

##### Elemento técnico del handout — §1.3
##### 1.3 Error e incertidumbre no son sinónimos

El **error de medición** es la diferencia entre el valor medido y el valor de referencia. En general, un error concreto no se conoce exactamente. Puede descomponerse conceptualmente en componentes sistemáticos y aleatorios, pero esa clasificación describe el comportamiento de los efectos, no los métodos Tipo A y Tipo B.

La **incertidumbre de medición** es un parámetro no negativo que caracteriza la dispersión de los valores atribuidos al mensurando a partir de la información usada. No es equivocación, tolerancia, especificación del fabricante ni límite máximo permisible. Tampoco demuestra por sí sola ausencia de sesgo.

La regla fundamental es que un efecto sistemático significativo y conocido debe corregirse cuando sea viable. La incertidumbre asociada a la corrección permanece en el presupuesto. No resulta correcto convertir automáticamente un error conocido en una distribución simétrica centrada en cero para evitar la corrección. Solo si la corrección no es practicable y la decisión está justificada puede modelarse el efecto residual de forma explícita, informando el supuesto y el posible sesgo.

La evaluación **Tipo A** usa el análisis estadístico de los valores medidos (JCGM 100 §§2.3.2 y 4.2). La evaluación **Tipo B** usa otros conocimientos: certificados, especificaciones, resolución, datos previos, literatura, experiencia, límites físicos o juicio experto (JCGM 100 §§2.3.3 y 4.3). “Tipo A” no significa aleatorio y “Tipo B” no significa sistemático. Una misma fuente puede evaluarse por cualquiera de ambos métodos, según la información disponible.

##### Elemento técnico del handout — §1.4
##### 1.4 Incertidumbre estándar, combinada y expandida

La **incertidumbre estándar** se expresa como una desviación estándar. Para la entrada \(X_i\), se denota \(u(x_i)\). Tras la propagación, la incertidumbre estándar de salida es \(u_c(y)\), frecuentemente abreviada como \(u(y)\).

La **incertidumbre expandida** es

\[
U=k\,u_c(y),
\]

donde \(k\) es el factor de cobertura. El valor \(k=2\) suele aproximar una probabilidad de cobertura de 95 % bajo una distribución aproximadamente normal y con grados de libertad suficientes, pero no es una regla universal. Con pocos grados de libertad se usa un factor de la distribución \(t\), y con una salida asimétrica conviene informar los extremos directos del intervalo en vez de forzar la forma \(y\pm U\).

Para evitar confusiones, preguntemos: «¿de quién es el resultado y en qué etapa se produce?». Si hablamos del valor entregado por el patrón, evaluamos el patrón. Si hablamos de una lectura posterior del analizador, evaluamos el analizador con su calibración vigente. Si hablamos del valor asignado durante la calibración, evaluamos la transferencia. Cuando un valor pasa por varios niveles, la incertidumbre recibida no se borra: se propaga y se combina con las nuevas contribuciones.

> **QUAM: error, corrección, incertidumbre y falla no son sinónimos.** Un error conocido y significativo se corrige cuando es posible; la incertidumbre asociada a la corrección permanece. Una fuga accidental, una transcripción errónea o un equipo averiado son fallas que deben investigarse y controlarse, no componentes que se agregan al presupuesto para normalizar operación inválida. La evaluación puede incluir la incertidumbre residual dentro de condiciones válidas, pero no una fuga catastrófica hipotética. QUAM cap. 2, pp. editoriales 4–6 (PDF pp. 10–12).

Como anticipo, el ejemplo A3 de QUAM ilustra una cadena en etapas. Para componentes comunes y correlaciones, la referencia pertinente es QUAM cap. 8, p. editorial 27 (PDF p. 33), junto con el ejemplo A5, pp. editoriales 72–80 (PDF pp. 78–86); en M5 se retomará esta idea para la cadena SRP–patrón de transferencia–analizador.

**Referencias exactas:** JCGM GUM-1:2023, §§2.5, 4.4, 4.7 y 5.3, páginas impresas 2 y 5–7; Eurachem/CITAC QUAM 2012, cap. 2, pp. editoriales 4–6 (PDF pp. 10–12), cap. 8, p. editorial 27 (PDF p. 33), y ejemplo A5, pp. editoriales 72–80 (PDF pp. 78–86); *Handout teórico GUM–O₃*, §1.5; USEPA, *Quality Assurance Handbook for Air Pollution Measurement Systems, Volume II*, §12.1, páginas impresas 3–6 del capítulo (PDF 118–121).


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
## 4. Ejercicio / actividad

### 4. Ejercicio/actividad

**Nombre:** dibujar la cadena propia. **Tiempo:** 8 min, del minuto 27 al 35. **Minutaje acumulado:** 35 min.

**Enunciado completo:** dibuje, de arriba hacia abajo, la cadena que respalda un resultado de ozono de su organización. Use cuatro minutos para construirla y cuatro minutos para revisarla. Si desconoce un dato, escriba «por confirmar» en vez de inferirlo. Ubique el SRP de Nivel 1, el patrón de transferencia de Nivel 2, el patrón de Nivel 3 si existe y el analizador. Una los elementos con flechas. Sobre cada flecha anote la evidencia de comparación, su fecha o vigencia, el intervalo cubierto y la incertidumbre declarada. Junto a cada instrumento indique quién controla su estabilidad y qué verificación se realiza entre calibraciones. Marque con tres colores o símbolos diferentes la incertidumbre del patrón, las contribuciones del analizador y las contribuciones de la transferencia. Añada `C` junto a cada corrección aplicada y su evidencia, y `F` junto a cada condición que sea una falla o un control operativo, no una contribución de incertidumbre. Revise si existe una flecha sin evidencia o incertidumbre y si la magnitud, unidad e intervalo son compatibles.

**Datos de entrada:** nombres o identificadores de los instrumentos; nivel asignado a cada patrón; certificados, informes o registros disponibles; fecha o vigencia; intervalo de medición; incertidumbre declarada; verificaciones de estabilidad; magnitud y unidad. Cuando no haya documentación disponible durante la sesión, se utilizará la información recordada y se marcará explícitamente como pendiente de confirmación.

**Preguntas de revisión:**

1. ¿Qué valor se corrige en cada enlace y cuál es la evidencia de esa corrección?
2. ¿La incertidumbre del certificado ya incluye estabilidad o repetibilidad?
3. ¿Algún componente propuesto es en realidad una falla que debe prevenirse?

**Resultado esperado:** un diagrama de una línea de trazabilidad, desde el SRP de Nivel 1 hasta el analizador, con cada enlace documentado, las correcciones `C`, las fallas o controles `F` y los vacíos señalados como acciones de seguimiento.

**Referencia para revisar el resultado:** JCGM GUM-1:2023, §§3.1–3.5, 4.4, 4.7 y 5.3, páginas impresas 3–7; USEPA, *Quality Assurance Handbook for Air Pollution Measurement Systems, Volume II*, §12.1, páginas impresas 3–6 del capítulo (PDF 118–121); *Handout teórico GUM–O₃*, §1.5.


## 5. Solucionario

## SOL_M1 — Cadena de trazabilidad del resultado de ozono

### 1. Enunciado resumido

Dibujar, de arriba hacia abajo, cadena documentada que respalda un resultado de ozono: SRP de Nivel 1, patrón de transferencia de Nivel 2, patrón de Nivel 3 cuando exista y analizador. Cada enlace debe mostrar evidencia, vigencia, intervalo e incertidumbre. Cada instrumento debe mostrar control de estabilidad. Deben marcarse `C` para correcciones aplicadas y `F` para fallas o controles operativos que no pertenecen al presupuesto. Datos desconocidos se marcan **«por confirmar»**, nunca se inventan.

### 2. Solución paso a paso

Actividad no tiene solución numérica única. Solución correcta es diagrama completo, coherente y auditable. Modelo mínimo:

```text
SRP de Nivel 1
  Identificación: ____________________
  Referencia/realización: fotometría UV
  Intervalo: _________________________
  Incertidumbre del valor: ___________
  Estabilidad controlada por: ________
  Verificación entre calibraciones: __
                 │
                 │ Comparación documentada N1–N2
                 │ Evidencia: ___________________
                 │ Fecha/vigencia: ______________
                 │ Intervalo: ___________________
                 │ Incertidumbre de transferencia: ______
                 ▼
Patrón de transferencia de Nivel 2
  Identificación: ____________________
  Función o resultado de calibración: __________
  Incertidumbre del patrón: ____________________
  Estabilidad controlada por: __________________
  Verificación entre calibraciones: ____________
                 │
                 │ Comparación documentada N2–N3
                 │ Evidencia: ___________________
                 │ Fecha/vigencia: ______________
                 │ Intervalo: ___________________
                 │ Incertidumbre de transferencia: ______
                 ▼
Patrón de transferencia de Nivel 3 [si existe]
  Identificación: ____________________
  Función o resultado de calibración: __________
  Incertidumbre del patrón: ____________________
  Estabilidad controlada por: __________________
  Verificación entre calibraciones: ____________
                 │
                 │ Calibración/transferencia al analizador
                 │ Evidencia: ___________________
                 │ Fecha/vigencia: ______________
                 │ Intervalo: ___________________
                 │ Incertidumbre del valor transferido: __
                 ▼
Analizador
  Identificación: ____________________
  Resultado y unidad: _______________
  Intervalo y condiciones: __________
  Incertidumbre propia: _____________
  Estabilidad controlada por: _______
  Verificación entre calibraciones: __
```

Si organización no usa Nivel 3, enlace válido es:

```text
SRP Nivel 1 — comparación documentada — Nivel 2 — calibración documentada — analizador
```

No debe agregarse Nivel 3 ficticio.

#### 2.1 Ubicar niveles

1. Parte superior: **SRP de Nivel 1**, referencia UV de orden superior.
2. Segundo nivel: **patrón de transferencia de Nivel 2**, calibrado frente al Nivel 1.
3. Tercer nivel, solo si existe: **patrón de transferencia de Nivel 3**, calibrado frente al Nivel 2.
4. Parte inferior: **analizador** que produce resultado de rutina.

Orden correcto conserva jerarquía. Patrón de nivel inferior no puede aparecer como referencia de nivel superior sin evidencia adicional.

#### 2.2 Documentar cada flecha

Cada flecha representa comparación o calibración. Debe incluir:

- certificado, informe, procedimiento o registro que prueba comparación;
- fecha y vigencia;
- magnitud y unidad transferidas;
- intervalo cubierto;
- resultado, función de calibración o corrección aplicable;
- incertidumbre declarada de comparación o valor transferido;
- condiciones pertinentes: matriz gaseosa, temperatura, presión, promedio y configuración.

Flecha sin evidencia o sin incertidumbre identifica vacío. Acción correcta: escribir **«por confirmar»** y registrar seguimiento.

#### 2.3 Separar tres clases de incertidumbre

Usar colores o símbolos distintos:

- **P — incertidumbre del patrón:** acompaña valor entregado por patrón. Incluye incertidumbre recibida desde nivel superior y componentes propias ya integradas por certificado o evaluación aplicable.
- **A — incertidumbre propia del analizador:** repetibilidad, resolución, función de calibración, deriva, influencias ambientales y otros efectos de indicación.
- **T — incertidumbre de transferencia:** comparación concreta entre patrón y analizador o entre patrones; puede incluir estabilidad durante comparación, pérdidas, aire cero, repetibilidad de puntos, regresión y condiciones operativas.

Ubicación correcta:

```text
[Patrón: P] ── [comparación: T] ── [Analizador: A]
```

Incertidumbre de patrón no reemplaza incertidumbre del analizador. Incertidumbre recibida tampoco desaparece al bajar de nivel.

#### 2.4 Marcar correcciones y fallas

- **`C` — corrección aplicada:** indique valor corregido, ecuación o procedimiento y evidencia. Incertidumbre de corrección permanece en enlace correspondiente.
- **`F` — falla o control operativo:** fuga accidental, transcripción errónea, equipo averiado u otra condición de operación inválida. Se investiga y previene; no se incorpora como componente para normalizar falla.

Ejemplo:

```text
Nivel 2 ── C: función vigente y evidencia del certificado ── Analizador
           F: prueba de fugas; si falla, detener e investigar
```

Respuestas esperadas a preguntas de revisión:

1. valor corregido debe identificarse en cada enlace; si no existe corrección, indicarlo;
2. cobertura de estabilidad o repetibilidad se obtiene del certificado, no se supone;
3. cualquier fuga catastrófica, transcripción errónea o avería propuesta como componente debe reclasificarse `F`.

#### 2.5 Mostrar control de estabilidad

Junto a cada patrón y analizador debe aparecer:

1. responsable o función que controla estabilidad;
2. verificación realizada entre calibraciones;
3. frecuencia o criterio de aceptación;
4. registro donde queda evidencia;
5. acción ante resultado fuera de control.

Si alguno falta, marcarlo **«por confirmar»**.

#### 2.6 Comprobar compatibilidad metrológica

Revisión final de cada enlace:

- misma magnitud o conversión documentada;
- unidades compatibles;
- misma matriz gaseosa o efecto de matriz evaluado;
- intervalo del instrumento inferior cubierto por calibración superior;
- condiciones de referencia y promedio compatibles;
- valor atribuido al mismo punto físico del sistema;
- calibración vigente y estabilidad demostrada.

Certificados aislados no bastan si existe salto entre ellos.

### 3. Resultado final

> **Resultado esperado:** diagrama continuo desde SRP de Nivel 1 hasta analizador, con Nivel 2 y Nivel 3 cuando corresponda; identificación de instrumentos; evidencia, fecha, intervalo e incertidumbre sobre cada flecha; controles de estabilidad junto a cada instrumento; separación visible entre incertidumbre del patrón, del analizador y de transferencia; correcciones `C`; fallas o controles `F`; vacíos marcados «por confirmar».

### 4. Criterios de valoración

#### Logro completo

- Ordena correctamente Nivel 1, Nivel 2, Nivel 3 si existe y analizador.
- Representa cada comparación mediante flecha documentada.
- Incluye evidencia, fecha o vigencia, intervalo e incertidumbre en cada enlace.
- Identifica responsable y verificación de estabilidad de cada instrumento.
- Distingue incertidumbres P, A y T sin duplicarlas ni intercambiarlas.
- Comprueba magnitud, unidad, intervalo y condiciones.
- Marca correcciones `C`, fallas o controles `F` y datos faltantes como «por confirmar».

#### Logro parcial

- Cadena y niveles correctos, pero falta uno o más datos documentales.
- Reconoce incertidumbres, pero ubica alguna de forma ambigua.
- Incluye controles de estabilidad sin responsable, frecuencia o evidencia.
- Detecta vacíos, pero no los marca como acciones de seguimiento.

#### No logrado

- Presenta certificado como prueba suficiente sin construir cadena.
- Omite nivel existente o inventa nivel no documentado.
- Deja flechas sin evidencia e incertidumbre y no marca vacíos.
- Asigna incertidumbre del patrón como incertidumbre total del analizador.
- Usa magnitudes, unidades o intervalos incompatibles sin corrección documentada.

### 5. Errores esperables del participante

- Dibujar analizador conectado directamente al Nivel 1 por creer que cadena ininterrumpida exige comparación directa.
- Confundir generador con referencia que asigna valor; generador produce mezcla, sistema fotométrico asigna valor.
- Escribir solo nombres de equipos, sin documentos, vigencias, intervalos ni incertidumbres.
- Copiar incertidumbre certificada del patrón junto al analizador como si fueran iguales.
- Sumar nuevamente componentes ya integradas en incertidumbre certificada del patrón.
- Omitir estabilidad entre calibraciones.
- Usar «trazable» como propiedad permanente del instrumento y no del resultado bajo condiciones definidas.
- Inferir datos faltantes. Corrección: escribir «por confirmar».
- Aceptar misma palabra «ozono» como prueba de compatibilidad, sin revisar magnitud, unidad, matriz, promedio y condiciones de referencia.


## 6. Cierre, errores frecuentes y transición

### 5. Errores frecuentes y preguntas típicas

1. **«El instrumento tiene certificado, entonces cualquier resultado que produzca es trazable».** No necesariamente. El resultado debe estar dentro del alcance, intervalo, condiciones y vigencia de la calibración, y la estabilidad debe mantenerse entre calibraciones.

2. **«Cadena ininterrumpida significa comparación directa de cada analizador con el SRP».** No. Puede haber patrones de transferencia de Nivel 2 y 3, siempre que cada enlace esté documentado y aporte su incertidumbre.

3. **«El generador define por sí solo el valor de ozono».** No. El generador produce la mezcla dinámica; el valor de referencia se asigna mediante el sistema fotométrico y el procedimiento correspondiente.

4. **«La incertidumbre certificada del patrón es también la incertidumbre del analizador».** No. La incertidumbre del patrón es una entrada; el analizador y la transferencia añaden contribuciones propias.

5. **«NISTIR 6963 afirma literalmente que no existen cilindros certificados de ozono».** No debe atribuirse así. La conclusión se explica como consecuencia técnica de la inestabilidad, la generación dinámica descrita por la EPA §12.1.1/12.1.2 y el diseño de los SRP documentado en NISTIR 6963.

6. **«Agreguemos posibles fugas catastróficas al presupuesto».** No. Las fugas accidentales se previenen, detectan e investigan; solo se evalúa incertidumbre residual bajo operación válida.

7. **«No corrijamos el sesgo porque ya está incluido como incertidumbre».** Incorrecto cuando el sesgo conocido es significativo y la corrección es viable. Se aplica la corrección y se conserva su incertidumbre.


### 6. Cierre y transición al M2

El ozono se genera dinámicamente porque es inestable; el SRP de Nivel 1 encabeza la jerarquía, los patrones de Nivel 2 o 3 diseminan el valor y cada enlace conserva y añade incertidumbre. En el M2 pasaremos de la arquitectura de esta cadena al modelo físico que permite asignar el valor mediante fotometría UV y la relación de Beer–Lambert.

