---
title: "Módulo 2"
subtitle: "Modelo de medición: fotometría UV y Beer–Lambert"
author: "Curso v2 — Evaluación de incertidumbre en analizadores de O₃ y NOx"
date: "2026"
lang: es
---

# Encuadre del módulo

## Propósito

Este módulo conecta la absorción UV observada por el fotómetro con la fracción molar de ozono mediante un modelo físico que permite identificar entradas, signos y contribuciones de incertidumbre.

::: notes
Duración total: 48 min. Exposición guiada: 36 min. Ejercicio: 12 min. Fuente: `modulos/M2_modelo_medicion.md`.
:::

## Idea fuerza

Una ecuación de medición no es solo una fórmula para obtener un número: representa cómo cada magnitud física influye en el resultado y permite convertir su incertidumbre a la unidad del mensurando.

::: notes
El módulo se sitúa después de M1 y antes de la clasificación sistemática Tipo A/Tipo B de M3.
:::

## Resultado de aprendizaje

Al finalizar, la persona participante podrá formular el modelo de Beer–Lambert, interpretar sus coeficientes de sensibilidad, comparar las contribuciones de temperatura y presión y declarar un mensurando con fronteras explícitas.

::: notes
Objetivos específicos resumidos de `modulos/M2_modelo_medicion.md`.
:::

## Ficha del módulo

M2 dura 48 minutos —36 de exposición y 12 de ejercicio—, se ubica después de M1 y requiere comprender la distinción entre mensurando, referencia, instrumento y cadena de trazabilidad.

::: notes
Materiales: presentación o pizarra, calculadora básica, hoja del ejercicio y extractos de 40 CFR 50 Appendix D, NISTIR 6963, JCGM GUM-6:2020 y handout teórico.
:::

## Objetivos específicos

Los seis objetivos siguientes expresan los desempeños observables que se esperan al completar la exposición y el ejercicio de M2.

## Objetivo específico 1

Explicar cómo la disminución de intensidad UV se relaciona con la cantidad de ozono mediante la ley de Beer–Lambert.

## Objetivo específico 2

Formular el modelo de fracción molar $x=-k_B T\ln(D)/(\sigma L P)$ e identificar el significado y las unidades de sus magnitudes de entrada.

## Objetivo específico 3

Derivar los coeficientes de sensibilidad respecto de \(L\), \(T\), \(P\), \(D\) y \(\sigma\).

## Objetivo específico 4

Clasificar fuentes físicas de incertidumbre como aproximadamente constantes o proporcionales a la fracción molar cuando el modelo y la evidencia lo sustenten.

## Objetivo específico 5

Calcular y comparar las contribuciones estándar asociadas a temperatura y presión en un punto de medición dado.

## Objetivo específico 6

Redactar una especificación completa del mensurando y declarar las fronteras del sistema de medición.

# De la absorción UV al mensurando

## El fotómetro observa intensidades

El fotómetro no observa directamente una fracción molar: registra una intensidad de referencia sin absorción, $I_0$, y una intensidad $I$ cuando el ozono está presente en el trayecto óptico.

::: notes
Minutaje orientativo: 0–10 min. Fuente: `paginas/M2_01_...md`.
:::

## El modelo construye el puente

El mensurando es la fracción molar atribuida al gas, las intensidades son las observaciones y la ley de Beer–Lambert es el modelo que las conecta.

::: notes
Handout teórico GUM–O₃, §§1.1 y 1.2.
:::

## «Concentración de ozono» es insuficiente

Una definición defendible debe declarar el tipo de magnitud, la matriz, el punto físico, la unidad, las condiciones, el procedimiento, el intervalo de promedio y las fronteras del sistema.

::: notes
QUAM cap. 5, pp. editoriales 12–13; handout §1.1.
:::

## Mensurando fotométrico de ejemplo

«Fracción molar de O₃ en aire seco dentro de la celda fotométrica, atribuida al volumen óptico efectivo, expresada en nmol/mol y obtenida mediante Beer–Lambert bajo T y P medidas».

::: notes
La redacción puede variar si el procedimiento declara otra matriz, punto o base de expresión.
:::

## Las fronteras cambian el presupuesto

La línea, el filtro, el acondicionamiento, el promedio y la representatividad espacial o temporal deben incluirse o excluirse expresamente, porque esa decisión determina qué fuentes pertenecen al resultado.

::: notes
Diferenciar el mensurando fotométrico dentro de la celda del resultado operacional de una estación.
:::

## Transmitancia

\[
D=\frac{I}{I_0}.
\]

::: notes
$D$ es adimensional. Sin absorción, $I$ e $I_0$ son casi iguales y $D$ se aproxima a uno.
:::

## Ley de Beer–Lambert

\[
\frac{I}{I_0}=e^{-\alpha c l}.
\]

::: notes
40 CFR Part 50, Appendix D, §4.1. La notación reglamentaria usa el coeficiente de absorción $\alpha$, la concentración $c$ y la longitud $l$.
:::

## Concentración en la forma reglamentaria

\[
c(\mathrm{ppm})=-\frac{10^6}{\alpha l}\ln\!\left(\frac{I}{I_0}\right).
\]

::: notes
Federal Register, p. 70595, ecuación reglamentaria citada en `paginas/M2_01_...md`.
:::

## Lectura física de la transmitancia

Al aumentar el ozono disminuye $D$, el logaritmo se hace más negativo y el signo situado delante de la expresión produce una concentración positiva.

::: notes
Cuando $D\to1$, $\ln D\to0$ y la absorción se aproxima a cero.
:::

## Coeficiente de absorción

El valor reglamentario $\alpha=304.39\ \mathrm{atm^{-1}cm^{-1}}$ tiene incertidumbre estándar $0.94\ \mathrm{atm^{-1}cm^{-1}}$, equivalente a una incertidumbre relativa aproximada de $0.31\,\%$.

::: notes
EPA, regla final de 2023. El parámetro fija la escala: una variación relativa de $\alpha$ produce una variación relativa opuesta en el resultado.
:::

# Modelo de fracción molar

## Modelo maestro

\[
x=-\frac{k_B T\ln(D)}{\sigma L P}.
\]

::: notes
Minutaje orientativo: 10–21 min. Handout teórico GUM–O₃, §1.2. $x$ es una fracción molar adimensional, habitualmente expresada en nmol/mol.
:::

## Entradas ópticas

$D=I/I_0$ representa la transmitancia, $\sigma$ la sección eficaz de absorción por molécula y $L$ la longitud óptica efectiva.

::: notes
La definición y las unidades de $\sigma$ deben corresponder a la formulación molecular.
:::

## Entradas termodinámicas

$T$ representa la temperatura termodinámica del gas, $P$ la presión absoluta y $k_B$ la constante de Boltzmann que conecta energía térmica y escala molecular.

::: notes
En unidades SI, $k_BT/P$ tiene dimensión de volumen por molécula.
:::

## La temperatura actúa en el numerador

Si las demás entradas permanecen constantes, un aumento de temperatura produce un aumento proporcional de la fracción molar calculada.

::: notes
Esta lectura anticipa el signo positivo de $c_T$.
:::

## Presión, longitud y sección eficaz dividen

Si $P$, $L$ o $\sigma$ aumentan mientras la absorción observada permanece fija, la fracción molar calculada disminuye.

::: notes
Esta lectura anticipa sensibilidades negativas para las tres magnitudes.
:::

## La transmitancia es no lineal

La transmitancia entra dentro de un logaritmo, por lo que su sensibilidad no es simplemente proporcional y cambia de forma importante cuando $D$ se aproxima a uno.

::: notes
La baja absorción exige especial atención a resolución y estabilidad de $I/I_0$.
:::

## Temperatura en kelvin

El modelo requiere temperatura termodinámica; un valor en grados Celsius no puede insertarse directamente en el numerador.

::: notes
Por ejemplo, $25\ ^\circ\mathrm{C}$ debe convertirse a $298.15\ \mathrm{K}$.
:::

## Presión absoluta

La presión que entra al modelo debe ser absoluta y representar el gas en la región pertinente de la celda, no una presión manométrica ni una lectura tomada en un punto no representativo.

::: notes
También deben evaluarse las caídas de presión pertinentes.
:::

## Longitud óptica efectiva

$L$ debe representar el trayecto óptico efectivo y las correcciones aplicables por pérdidas, no solamente una dimensión nominal del instrumento.

::: notes
40 CFR Part 50, Appendix D, §4.5.3.10.
:::

## Coherencia de la sección eficaz

Si se utiliza $\sigma$ por molécula se aplica la forma molecular; si se utiliza $\alpha$ en $\mathrm{atm^{-1}cm^{-1}}$ debe conservarse la forma reglamentaria y sus conversiones.

::: notes
No sustituir automáticamente parámetros expresados sobre bases incompatibles.
:::

## Modelo físico y resultado operacional

Beer–Lambert representa el núcleo físico de la celda, mientras un resultado de red puede incorporar muestreo, acondicionamiento, correcciones y promedios definidos por el procedimiento.

::: notes
QUAM distingue modelos físicos racionales de mensurandos definidos operacionalmente.
:::

## Extensión ilustrativa del modelo

\[
x_{\mathrm{resultado}}=x_{BL}\,f_{\mathrm{linea}}\,f_h+b_0.
\]

::: notes
$f_{\mathrm{linea}}$ y $f_h$ son factores nominalmente cercanos a uno; $b_0$ es una corrección aditiva. Solo se incluyen si pertenecen al mensurando y no están cubiertos en otra evaluación.
:::

# Coeficientes de sensibilidad

## Definición general

\[
c_i=\left.\frac{\partial f}{\partial X_i}\right|_{x_1,\ldots,x_N}.
\]

::: notes
Minutaje orientativo: 21–29 min. Handout teórico GUM–O₃, §4.1.
:::

## Función del coeficiente

El coeficiente de sensibilidad convierte la incertidumbre de una entrada, expresada en su unidad, en una contribución expresada en la unidad del mensurando.

::: notes
También muestra la dirección y magnitud local de la respuesta del modelo.
:::

## Sensibilidades de temperatura y presión

\[
c_T=\frac{\partial x}{\partial T}=\frac{x}{T},
\qquad
c_P=\frac{\partial x}{\partial P}=-\frac{x}{P}.
\]

::: notes
Las demás entradas se mantienen constantes durante cada derivación parcial.
:::

## Sensibilidades de longitud y sección eficaz

\[
c_L=-\frac{x}{L},
\qquad
c_{\sigma}=-\frac{x}{\sigma}.
\]

::: notes
Ambas entradas aparecen en el denominador del modelo maestro.
:::

## Sensibilidad de la transmitancia

\[
c_D=-\frac{k_B T}{\sigma LPD}=\frac{x}{D\ln D}.
\]

::: notes
Como $0<D<1$, $\ln D<0$ y $c_D$ es negativo.
:::

## Contribución estándar

\[
u_i(x)=|c_i|\,u(q_i).
\]

::: notes
El valor absoluto permite comparar magnitudes de contribuciones individuales; el signo se conserva para interpretar el modelo y tratar covarianzas.
:::

## El signo de temperatura

$c_T$ es positivo porque aumentar $T$, manteniendo fijas las demás entradas, aumenta el valor calculado de $x$.

::: notes
El signo describe dirección, no una «incertidumbre positiva».
:::

## El signo de presión

$c_P$ es negativo porque aumentar $P$, manteniendo fija la absorción observada, disminuye el valor calculado de $x$.

::: notes
La incertidumbre estándar y la magnitud de la contribución nunca son negativas.
:::

## Sensibilidades relativas unitarias

Para $T$, $P$, $L$ y $\sigma$, un cambio relativo pequeño de $1\,\%$ produce aproximadamente un cambio relativo de $1\,\%$ en $x$, con el signo correspondiente.

::: notes
Handout §4.1: $c_T/x=1/T$, $c_P/x=-1/P$, $c_L/x=-1/L$ y $c_\sigma/x=-1/\sigma$.
:::

## Baja absorción y sensibilidad de D

Cuando $D$ se aproxima a uno, $\ln D$ se aproxima a cero y la magnitud de $c_D$ puede crecer, haciendo más importantes la resolución y la estabilidad del cociente de intensidades.

::: notes
NISTIR 6963, §11; handout §4.1.
:::

# Fuentes físicas y presupuesto

## Recorrer ecuación y proceso

La identificación de fuentes debe combinar las entradas explícitas del modelo, las operaciones de generación y medición, las influencias externas y una depuración final de efectos ya cubiertos.

::: notes
Minutaje orientativo: 29–36 min. QUAM cap. 6, App. C y App. D.
:::

## Pérdidas de ozono

Las pérdidas en líneas, conexiones o superficies reducen el ozono que llega a la celda; una pérdida conocida se corrige y la incertidumbre de la corrección permanece en el presupuesto.

::: notes
NISTIR 6963, §§7–8; 40 CFR Part 50, Appendix D, §4.5.3.10.
:::

## Representatividad de temperatura

Un sensor exacto ubicado en un punto no representativo no garantiza que la temperatura utilizada describa el gas dentro de la región pertinente de la celda.

::: notes
Considerar calibración, resolución, estabilidad y diferencia sensor–gas.
:::

## Representatividad de presión

La lectura de presión debe ser absoluta, corresponder a la celda y considerar las caídas de presión que afecten la condición real del gas.

::: notes
Calibración, resolución y estabilidad solo son fuentes separadas si no están contenidas en una estimación agregada.
:::

## Resolución de la transmitancia

La resolución digital, el ruido óptico, la estabilidad de la fuente, la detección electrónica y el cálculo de $I/I_0$ influyen en $D$ y pueden dominar cerca de cero.

::: notes
La no linealidad de $\ln D$ explica por qué una resolución fija de señal puede volverse crítica a baja absorción.
:::

## Resolución con distribución rectangular

Si una resolución solo establece límites equiprobables de semiancho $a$, su incertidumbre estándar se representa como $u=a/\sqrt{3}$.

::: notes
Handout teórico GUM–O₃, §3.2. Confirmar que los límites corresponden a la variable realmente modelada.
:::

## Componentes proporcionales

Incertidumbres relativas aproximadamente constantes de $\sigma$, $L$, $T$ y $P$ producen contribuciones que aumentan proporcionalmente con la fracción molar.

::: notes
La clasificación depende del modelo y de la evidencia.
:::

## Componentes aproximadamente constantes

La resolución, el ruido de señal, el cero residual o una pérdida expresada como cantidad fija pueden aportar una magnitud casi constante dentro de un intervalo definido.

::: notes
No imponer esta clasificación por conveniencia fuera del intervalo donde sea defendible.
:::

## Ejemplo de componente proporcional

La incertidumbre relativa de $0.31\,\%$ del coeficiente de absorción aporta aproximadamente $0.31\,\%$ del valor medido.

::: notes
A $100\ \mathrm{nmol/mol}$ equivaldría aproximadamente a $0.31\ \mathrm{nmol/mol}$ antes de combinar con otras contribuciones.
:::

## Información mínima de una fila

Cada componente del presupuesto debe identificar entrada, estimación, unidad, método o distribución, incertidumbre estándar, sensibilidad, contribución y fuente documental.

::: notes
Handout teórico GUM–O₃, §4.4. Los grados de libertad y divisores se añadirán cuando correspondan en módulos posteriores.
:::

## El presupuesto representa mecanismos

Copiar especificaciones sin conectar cada cifra con un efecto físico, una entrada del modelo y una evidencia no produce una evaluación defendible.

::: notes
La revisión física del modelo sigue siendo necesaria aunque los cálculos sean correctos.
:::

# Comprobaciones antes de la actividad

## Celsius no entra directamente

La ecuación requiere temperatura termodinámica en kelvin; usar $25$ en lugar de $298.15$ cambia por completo el cálculo de sensibilidad.

::: notes
Error frecuente 1 del módulo.
:::

## Presión negativa no significa incertidumbre negativa

El signo de $c_P$ expresa la dirección de respuesta del modelo, mientras $u_P(x)=|c_P|u(P)$ es una magnitud no negativa.

::: notes
Error frecuente 2 del módulo.
:::

## La longitud nominal puede no ser la efectiva

El modelo necesita el trayecto óptico efectivo, incluidas las correcciones que el diseño y el procedimiento establezcan.

::: notes
Error frecuente 3 del módulo.
:::

## Las entradas no se comparan directamente

No es válido comparar $u(T)$ en kelvin con $u(P)$ en kilopascales; primero deben multiplicarse por sus sensibilidades y expresarse en nmol/mol.

::: notes
Error frecuente 4 del módulo.
:::

## El mensurando necesita fronteras

Una respuesta que solo diga «concentración de ozono» no permite decidir si la línea, el filtro, el acondicionamiento y la representatividad pertenecen al resultado.

::: notes
Error frecuente 5 del módulo.
:::

## No todo efecto es proporcional

Los efectos de escala suelen crecer con el valor, mientras resolución, ruido y cero pueden comportarse como componentes aproximadamente constantes en un intervalo limitado.

::: notes
Error frecuente 6 del módulo.
:::

# Ejercicio

## Sensibilidad a temperatura y presión

Para una medición de $100\ \mathrm{nmol/mol}$, calcule las sensibilidades y contribuciones estándar de temperatura y presión, interprete sus signos y compare sus magnitudes.

::: notes
Tiempo total: 12 min. Dos minutos para especificar mensurando; cinco para cálculo; tres para comparación; dos para puesta en común.
:::

## Datos de entrada

\[
x=100\ \mathrm{nmol/mol},\quad T=298.15\ \mathrm{K},\quad P=101.325\ \mathrm{kPa},\quad u(T)=0.15\ \mathrm{K},\quad u(P)=0.05\ \mathrm{kPa}.
\]

::: notes
Todas las cifras son incertidumbres estándar en las unidades declaradas.
:::

## Sensibilidades requeridas

\[
c_T=\frac{x}{T},
\qquad
c_P=-\frac{x}{P}.
\]

::: notes
Reportar $c_T$ en nmol mol⁻¹ K⁻¹ y $c_P$ en nmol mol⁻¹ kPa⁻¹.
:::

## Contribuciones requeridas

\[
u_T(x)=|c_T|u(T),
\qquad
u_P(x)=|c_P|u(P).
\]

::: notes
Reportar ambas contribuciones en nmol/mol.
:::

## Interpretar los signos

Explique por qué la sensibilidad a temperatura es positiva y la sensibilidad a presión es negativa sin describir ninguna de las dos incertidumbres como negativa.

::: notes
Relacionar cada signo con la posición de la entrada en el modelo.
:::

## Comparar las magnitudes

Determine cuál contribución es mayor y juzgue si la diferencia es relevante después de expresar ambas en la unidad del mensurando.

::: notes
No comparar directamente 0.15 K con 0.05 kPa.
:::

## Completar el mensurando

Complete la frase: «fracción molar de O₃ en ___, atribuida al punto ___, expresada en ___, obtenida mediante ___ y promediada durante ___; línea, filtro, acondicionamiento y representatividad quedan incluidos o excluidos».

::: notes
Aceptar otras fronteras si están declaradas y modeladas de manera coherente.
:::

## Revisar T y P

Indique si los valores de temperatura y presión representan el sensor, el gas real dentro de la celda o ambos, y registre la evidencia o el vacío correspondiente.

::: notes
La ubicación y representatividad de los sensores forman parte del modelo.
:::

## Añadir una fuente

Proponga una fuente que no aparezca explícita en la ecuación básica y ubíquela como factor unitario, término aditivo u otra entrada del modelo sin duplicar un efecto ya cubierto.

::: notes
Ejemplos posibles: transmisión de línea, humedad residual o cero residual.
:::

# Solucionario

## Modelo de partida

\[
x=-\frac{k_B T\ln(D)}{\sigma L P}.
\]

::: notes
Fuente: `modulos/soluciones/SOL_M2.md`.
:::

## Derivada respecto de T

\[
\frac{\partial x}{\partial T}=-\frac{k_B\ln(D)}{\sigma LP}=\frac{x}{T}.
\]

::: notes
Durante la derivación se mantienen constantes $P$, $D$, $\sigma$ y $L$.
:::

## Derivada respecto de P

\[
\frac{\partial x}{\partial P}=\frac{k_BT\ln(D)}{\sigma LP^2}=-\frac{x}{P}.
\]

::: notes
El signo negativo surge porque la presión se encuentra en el denominador.
:::

## Cálculo de la sensibilidad a T

\[
c_T=\frac{100\ \mathrm{nmol/mol}}{298.15\ \mathrm{K}}=0.33540\ \mathrm{nmol\,mol^{-1}\,K^{-1}}.
\]

::: notes
Resultado redondeado: $c_T\approx+0.335\ \mathrm{nmol\,mol^{-1}\,K^{-1}}$.
:::

## Interpretación de cT

El signo positivo indica que, si las demás entradas permanecen constantes, una temperatura mayor produce una fracción molar calculada mayor.

::: notes
El coeficiente conserva la dirección física de la respuesta.
:::

## Cálculo de la sensibilidad a P

\[
c_P=-\frac{100\ \mathrm{nmol/mol}}{101.325\ \mathrm{kPa}}=-0.98692\ \mathrm{nmol\,mol^{-1}\,kPa^{-1}}.
\]

::: notes
Resultado redondeado: $c_P\approx-0.987\ \mathrm{nmol\,mol^{-1}\,kPa^{-1}}$.
:::

## Interpretación de cP

El signo negativo indica que, si las demás entradas permanecen constantes, una presión mayor produce una fracción molar calculada menor.

::: notes
El signo no convierte la incertidumbre en una cantidad negativa.
:::

## Contribución de temperatura

\[
u_T(x)=|0.33540|\,(0.15)=0.05031\ \mathrm{nmol/mol}.
\]

::: notes
Resultado redondeado: $u_T(x)\approx0.0503\ \mathrm{nmol/mol}$.
:::

## Contribución de presión

\[
u_P(x)=|-0.98692|\,(0.05)=0.04935\ \mathrm{nmol/mol}.
\]

::: notes
Resultado redondeado: $u_P(x)\approx0.0494\ \mathrm{nmol/mol}$.
:::

## Diferencia entre contribuciones

\[
0.05031-0.04935=0.00096\ \mathrm{nmol/mol}.
\]

::: notes
La contribución de temperatura es ligeramente mayor.
:::

## Razón entre contribuciones

\[
\frac{u_T(x)}{u_P(x)}=\frac{0.05031}{0.04935}\approx1.0195.
\]

::: notes
Temperatura supera a presión en aproximadamente 2.0 %.
:::

## Comparación correcta

Aunque $|c_P|>|c_T|$, la menor incertidumbre de presión compensa esa sensibilidad y ambas contribuciones resultan prácticamente iguales en la unidad del mensurando.

::: notes
La diferencia de aproximadamente $0.0010\ \mathrm{nmol/mol}$ no es relevante para este ejemplo.
:::

## Mensurando resuelto

«Fracción molar de O₃ en aire seco dentro de la celda fotométrica, atribuida al volumen óptico efectivo, expresada en nmol/mol, obtenida mediante Beer–Lambert con T y P medidas y promediada durante el intervalo definido por el procedimiento».

::: notes
Línea y filtro aguas arriba quedan excluidos en este ejemplo; otra frontera es válida si se declara y modela coherentemente.
:::

## Fronteras resueltas

El acondicionamiento interno pertinente queda incluido, mientras la representatividad espacial y temporal del aire ambiente queda fuera del mensurando fotométrico definido para la celda.

::: notes
La frontera debe mantenerse coherente en todo el presupuesto.
:::

## Representatividad de T y P

T y P deben describir las condiciones reales del gas en la región pertinente; si solo se conoce la lectura del sensor, la diferencia sensor–gas se registra como vacío o componente por evaluar.

::: notes
La calibración del sensor no demuestra por sí sola representatividad espacial.
:::

## Fuente adicional multiplicativa

Una pérdida residual en la línea puede representarse mediante un factor $f_{\mathrm{linea}}$ nominalmente cercano a uno cuando la línea forme parte del mensurando.

::: notes
No añadir este factor si la línea está excluida o el efecto ya está cubierto.
:::

## Fuente adicional aditiva

Una corrección residual de cero puede representarse mediante un término $b_0$ expresado en la unidad de salida.

::: notes
La mejor estimación puede ser cero y conservar una incertidumbre no nula.
:::

## Resultado final

\[
\boxed{c_T=+0.335,\quad c_P=-0.987,\quad u_T(x)=0.0503,\quad u_P(x)=0.0494}
\]

::: notes
Unidades: sensibilidades en nmol mol⁻¹ por unidad de entrada; contribuciones en nmol/mol. Las contribuciones son casi iguales.
:::

## Respuesta completa

La respuesta completa deriva ambas sensibilidades, usa kelvin y presión absoluta, conserva unidades, calcula ambas contribuciones, interpreta los signos y declara mensurando, fronteras y una fuente adicional sin duplicación.

::: notes
Criterios de valoración de `SOL_M2.md`.
:::

## Respuesta parcial

La respuesta es parcial si el método es correcto pero existe un error aritmético menor, una unidad incompleta o falta la interpretación de uno de los signos o de una frontera.

::: notes
Aceptar pequeñas diferencias por redondeo cuando el procedimiento sea correcto.
:::

## Respuesta incorrecta

La respuesta es incorrecta si usa Celsius directamente, asigna $c_P>0$, informa una incertidumbre negativa o compara $u(T)$ con $u(P)$ sin convertirlas a la unidad del mensurando.

::: notes
También es incorrecto obtener resultados incompatibles sin un procedimiento recuperable.
:::

## Síntesis y transición

El modelo físico convierte entradas y sus incertidumbres en contribuciones comparables; en M3 esta estructura permitirá asignar evaluaciones Tipo A o Tipo B y comenzar un presupuesto defendible.

::: notes
Cierre del módulo integrado después de resolver la actividad.
:::
