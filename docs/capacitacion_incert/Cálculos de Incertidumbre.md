Entiendo que las fórmulas pueden parecer intimidantes, pero el proceso se basa en dos lógicas distintas: una es estadística (los datos de la curva) y la otra se basa en límites máximos permitidos (el error residual).

Aquí tienes el detalle paso a paso para realizar ambos cálculos:

### 1\. Incertidumbre de los parámetros (Mínimos Cuadrados)

Este método se usa cuando quieres saber cuánta duda hay en el valor que "predice" tu recta de calibración (\$y \= a \+ bx\$). Según el ejemplo **H.3** de la Guía GUM 1, 2:

* **Paso 1: Obtener los datos del ajuste.** Al hacer la regresión lineal, el software (o el cálculo manual) debe darte no solo la pendiente (\$y\_2\$) e intercepto (\$y\_1\$), sino también sus **incertidumbres estándar** (\$u(y\_1), u(y\_2)\$) y el **coeficiente de correlación** (\$r\$) entre ellos 3, 4\.  
* **Paso 2: Elegir el punto de interés.** Define a qué temperatura o concentración (\$t\$) quieres calcular la incertidumbre.  
* **Paso 3: Aplicar la fórmula.**  
* \$\$u\_c^2b(t) \= u^2(y\_1) \+ (t-t\_0)^2 u^2(y\_2) \+ 2(t-t\_0)u(y\_1)u(y\_2)r(y\_1, y\_2)\$\$  
* **El truco para simplificar:** Si en tu modelo usas como referencia (\$t\_0\$) el promedio de los datos que usaste para calibrar (\$\\bar{t}\$), el último término (el de la correlación) se vuelve **cero** 5, 6\. La fórmula queda así de fácil:  
* \$\$u\_c^2b(t) \= u^2(y\_1) \+ (t-\\bar{t})^2 u^2(y\_2)\$\$

### 2\. Incertidumbre por "Falta de Ajuste" (Lack of Fit)

Este es el método estándar para analizadores de gases (como \$NO\_x\$ o \$SO\_2\$) según las normas **EN 14211** o **EN 14212** 7, 8\.

* **Paso 1: Encontrar el residuo máximo (\$r\_{max}\$).** Durante la prueba de linealidad (donde mides varios puntos), calcula qué tanto se aleja el promedio de tus mediciones de lo que dice la recta ideal. El alejamiento más grande (en porcentaje) es tu \$r\_{max}\$ 9, 10\.  
* **Paso 2: Definir el nivel (\$l\_h\$).** Es el valor de concentración donde estás evaluando (ej. el límite horario) 11, 12\.  
* **Paso 3: Calcular.** La fórmula asume que ese error máximo sigue una **distribución rectangular** (por eso se divide por \$\\sqrt{3}\$):  
* \$\$u\_{l,lh} \= \\frac{r\_{max}}{100} \\cdot \\frac{l\_h}{\\sqrt{3}}\$\$

**Diferencia clave:** El primer método usa la variabilidad estadística de los datos, mientras que el segundo usa el "peor escenario" de error observado.

Para debes calcularl las incertidumbres manualmente usando las fórmulas del método de **mínimos cuadrados** detalladas en el **Anexo H.3** de la Guía GUM 1, 2\.

Aquí tienes los pasos y las fórmulas para obtenerlas:

### 1\. Calcular la varianza residual (\$s^2\$)

Primero necesitas saber qué tan bien se ajustan los puntos a la recta. Es la "incertidumbre global" del ajuste 3, 4:

\$\$s^2 \= \\frac{\\sum (b\_k \- \\text{valor predicho})^2}{n \- 2}\$\$

Donde \$n\$ es el número de puntos de calibración y \$(b\_k \- \\text{valor predicho})\$ son los residuos (la distancia vertical de cada punto a la recta) 3\.

### 2\. Calcular el denominador común (\$D\$)

Este valor depende solo de tus valores de referencia (ej. concentraciones o temperaturas mallas) 3:

\$\$D \= n \\sum (t\_k \- \\bar{t})^2\$\$

Donde \$\\bar{t}\$ es el promedio de tus valores de referencia 3\.

### 3\. Obtener las incertidumbres estándar

Ahora ya puedes sacar la "duda" de la pendiente y el intercepto:

* **Incertidumbre de la pendiente (\$s(y\_2)\$):**  
* \$\$s(y\_2) \= \\sqrt{\\frac{n \\cdot s^2}{D}} \\tag{H.13d}\$\$  
* **Incertidumbre del intercepto (\$s(y\_1)\$):**  
* \$\$s(y\_1) \= \\sqrt{\\frac{s^2 \\cdot \\sum \\theta\_k^2}{D}} \\tag{H.13c}\$\$  
* *(Donde \$\\theta\_k\$ es la distancia de cada punto al valor de referencia \$t\_0\$ que hayas elegido)* 3\.

### 4\. El coeficiente de correlación (\$r\$)

No olvides calcular este valor, ya que es indispensable si luego vas a combinar estas incertidumbres 2, 5:

\$\$r(y\_1, y\_2) \= \-\\frac{\\sum \\theta\_k}{\\sqrt{n \\sum \\theta\_k^2}} \\tag{H.13e}\$\$

