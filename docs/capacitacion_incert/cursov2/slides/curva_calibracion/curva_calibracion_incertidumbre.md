---
title: "Curva de calibración e incertidumbre"
subtitle: "GUM H.3 (mínimos cuadrados) y falta de ajuste EN, paso a paso y en Excel · HORIBA APOA-370"
author: "CALAIRE · Curso de incertidumbre O₃"
date: ""
---

## ¿Qué vamos a aprender?

Cuando calibramos un analizador obtenemos una **recta**: lo que marca el analizador frente a lo que entrega el calibrador. Esa recta no es perfecta. Hay dos formas de medir cuánta duda deja:

- **Método 1 · GUM H.3:** usa la dispersión de **todos** los puntos alrededor de la recta.
- **Método 2 · Falta de ajuste EN 14625:** usa **el nivel que peor se ajusta** a la recta.

Al final: la **incertidumbre del patrón según el gas** (fotómetro, cilindro diluido o GPT) y **cómo hacerlo en Excel**.

::: notes
Fuentes: GUM (JCGM 100:2008) Anexo H.3, pp. físicas 97–101; EN 14625:2012 Anexo A y E.3.2, ec. E.11.
:::

# Antes de empezar: las ideas básicas

## Idea 1 · La recta de calibración

Se generan concentraciones conocidas con el calibrador y se anota lo que marca el analizador. Con esos pares se traza la recta:

$$y = A + B\,X$$

- $X$ = lo que **entrega el calibrador** (el valor de referencia), en ppb
- $y$ = lo que **marca el analizador**, en ppb
- $A$ = **intercepto**: lo que marcaría el analizador con 0 ppb. Ideal: 0
- $B$ = **pendiente**: cuántos ppb sube la lectura por cada ppb que sube el calibrador. Ideal: 1

## Idea 2 · El residuo

El **residuo** es la distancia vertical entre un punto medido y la recta:

$$e_i = y_i - (A + B X_i)$$

- $i$ = número de la medición (de 1 a $n$)
- $n$ = cuántas mediciones hay en total
- Residuo **positivo**: el analizador marcó más de lo que dice la recta
- Residuo **negativo**: marcó menos

Los residuos son la materia prima de los dos métodos.

## Idea 3 · Incertidumbre estándar y expandida

- **Incertidumbre estándar, $u$:** la duda expresada como una desviación estándar. Es la que se combina en un presupuesto.
- **Incertidumbre expandida, $U$:** la estándar multiplicada por un factor $k$ para cubrir ~95 % de los casos.

$$U = k \cdot u \qquad\Rightarrow\qquad u = \frac{U}{k}$$

Con $k = 2$: para pasar de expandida a estándar se divide **una sola vez** entre 2.

## Idea 4 · Distribución normal y rectangular

- **Normal:** los valores se agrupan cerca del centro. Se usa cuando $u$ sale de datos (desviación estándar). → Método 1
- **Rectangular:** sólo sabemos que el error está entre $-a$ y $+a$, y cualquier valor ahí es igual de probable. Entonces:

$$u = \frac{a}{\sqrt3}$$

→ Método 2 (el residuo máximo hace de $a$)

# Glosario: definiciones

## Glosario 1a · Incertidumbre

| Símbolo | Término | Definición | Unidad |
|----------------|----------------------------|----------------------------------------|----------------|
| u | Incertidumbre estándar | Incertidumbre expresada como desviación estándar | ppb |
| U | Incertidumbre expandida | Incertidumbre estándar por el factor k: U = k·u | ppb |

::: notes
Fuentes: VIM 2.30 y 2.35, JCGM 200:2012 (Vocabulario Internacional de Metrología).
:::

## Glosario 1b · Cobertura y distribución

| Símbolo | Término | Definición | Unidad |
|----------------|----------------------------|----------------------------------------|----------------|
| k | Factor de cobertura | Multiplicador: U = k·u; k = 2 da ≈ 95 % si procede | — |
| a | Semiancho rectangular | Límite ±a de una distribución uniforme; u = a/√3 | ppb |

::: notes
Fuentes: VIM 2.38; GUM 4.3.7. k = 2 no garantiza 95 % para cualquier distribución ni con pocos grados de libertad.
:::

## Glosario 2a · Datos de calibración

| Símbolo | Término | Definición | Unidad |
|----------------|----------------------------|----------------------------------------|----------------|
| Xᵢ | Referencia | Concentración del calibrador, medición i | ppb |
| yᵢ | Indicación | Lectura del analizador, medición i | ppb |
| n | Observaciones | Número de pares (Xᵢ, yᵢ) del ajuste | — |
| X̄, ȳ | Medias aritméticas | X̄ = ΣXᵢ/n; ȳ = Σyᵢ/n | ppb |

::: notes
Fuente: GUM H.3 y hoja «1. LIN, CURV DE CAL Y SENSI». X es la variable independiente; y, la respuesta. i identifica cada observación.
:::

## Glosario 2b · Recta y ajuste

| Símbolo | Término | Definición | Unidad |
|----------------|----------------------------|----------------------------------------|----------------|
| B | Pendiente | B = Σ(Xᵢ − X̄)(yᵢ − ȳ) / Σ(Xᵢ − X̄)² | — |
| A | Intercepto | Valor ajustado en X = 0: A = ȳ − B·X̄ | ppb |
| R² | Coeficiente de determinación | Fracción de varianza de y explicada por la recta con intercepto | — |

::: notes
Fuente: mínimos cuadrados ordinarios, GUM H.3. B es la sensibilidad de la indicación frente a X; A es la ordenada en el origen.
:::

## Glosario 3a · Dispersión residual

| Símbolo | Término | Definición | Unidad |
|----------------|----------------------------|----------------------------------------|----------------|
| eᵢ | Residuo | eᵢ = yᵢ − (A + B·Xᵢ) | ppb |
| ν | Grados de libertad | Número de datos menos parámetros: ν = n − 2 | — |
| s² | Varianza residual | s² = Σeᵢ² / (n − 2) | ppb² |
| s | Desviación residual | Desviación estándar: raíz de s² | ppb |

::: notes
Fuente: GUM H.3. Se estiman dos parámetros, A y B, de los mismos datos; por eso se usa ν = n − 2.
:::

## Glosario 3b · Punto de evaluación

| Símbolo | Término | Definición | Unidad |
|----------------|----------------------------|----------------------------------------|----------------|
| t | Punto de evaluación | Concentración donde se evalúa u_c[b(t)] | ppb |
| t₀ | Origen de X | Referencia elegida en b(t) = y₁ + y₂·(t − t₀) | ppb |
| ŷ_c | Indicación ajustada | Predicción del nivel: ŷ_c = A + B·X̄_c | ppb |

::: notes
Fuente: GUM H.3. t₀ es una elección de parametrización, no otro dato medido; en el ejemplo se usa t₀ = X̄.
:::

## Glosario 4a · Parametrización GUM

| Símbolo | Término | Definición | Unidad |
|----------------|----------------------------|----------------------------------------|----------------|
| θᵢ | Desviación del origen | Distancia de Xᵢ a t₀: θᵢ = Xᵢ − t₀ | ppb |
| D | Determinante de ecuaciones normales | Determinante del ajuste: D = n·Σθᵢ² − (Σθᵢ)² | ppb² |
| b(t) | Función de calibración | Valor ajustado en t: b(t) = y₁ + y₂·(t − t₀) | ppb |

::: notes
Fuente: GUM H.3, ec. H.13. D es el determinante de la matriz [[n, Σθ], [Σθ, Σθ²]]. Con t₀ = X̄: D = n·Σ(Xᵢ − X̄)². Aparece al resolver las ecuaciones normales y en el denominador de las incertidumbres de los parámetros.
:::

## Glosario 4b · Parámetros de la recta

| Símbolo | Término | Definición | Unidad |
|----------------|----------------------------|----------------------------------------|----------------|
| y₁ | Parámetro de posición | Valor de la recta en t₀: y₁ = A + B·t₀ | ppb |
| y₂ | Parámetro de pendiente | Pendiente de la recta: y₂ = B | — |

::: notes
Fuente: GUM H.3. Elegir t₀ = X̄ permite escribir y₁ = ȳ y anula la correlación estimada de y₁ e y₂ en OLS.
:::

## Glosario 5a · Incertidumbres GUM

| Símbolo | Término | Definición | Unidad |
|----------------|----------------------------|----------------------------------------|----------------|
| u(y₁) | Incertidumbre estándar de posición | Raíz de u²(y₁) = s²·Σθᵢ² / D | ppb |
| u(y₂) | Incertidumbre estándar de pendiente | Raíz de u²(y₂) = n·s² / D | — |

::: notes
Fuente: GUM H.3, ec. H.13c y H.13d. Con t₀ = X̄ se simplifica a u(y₁) = s/√n y u(y₂) = s/√Σ(Xᵢ − X̄)².
:::

## Glosario 5b · Correlación y combinación

| Símbolo | Término | Definición | Unidad |
|----------------|----------------------------|----------------------------------------|----------------|
| r(y₁, y₂) | Coeficiente de correlación | Correlación de y₁ e y₂: r = −Σθᵢ / √(n·Σθᵢ²) | — |
| u_c[b(t)] | Incertidumbre estándar combinada | Desviación estándar de b(t) por propagación de y₁, y₂ y su covarianza | ppb |

::: notes
Fuente: GUM H.3, ec. H.13e y propagación de incertidumbre. r varía de −1 a +1. Definición operativa: u_c²[b(t)] = u²(y₁) + (t − t₀)²·u²(y₂) + 2(t − t₀)·u(y₁)·u(y₂)·r. Se saca la raíz para obtener u_c[b(t)]. Se muestra completa en el Paso 5.
:::

## Glosario 6a · Niveles y residuos EN

| Símbolo | Término | Definición | Unidad |
|----------------|----------------------------|----------------------------------------|----------------|
| c, N_c | Nivel y réplicas | c: nivel nominal; N_c: número de réplicas | ppb, — |
| X̄_c, ȳ_c | Medias del nivel | Promedios de X e y en el nivel c | ppb |
| r_c | Residuo del nivel | r_c = ȳ_c − (A + B·X̄_c) | ppb |

::: notes
Fuente: EN 14625:2012, Anexo A. Se usa la misma recta del ajuste de 50 observaciones del ejemplo.
:::

## Glosario 6b · Residuos relativos EN

| Símbolo | Término | Definición | Unidad |
|----------------|----------------------------|----------------------------------------|----------------|
| r_c,rel | Residuo relativo del nivel | r_c,rel = 100·r_c / X̄_c, sólo para c > 0 | % |
| r_max | Residuo relativo máximo | r_max = máx \|r_c,rel\| en los niveles c > 0 | % |

::: notes
Fuente: EN 14625:2012, Anexo A. En el nivel cero no se divide por la referencia; se revisa el residuo en ppb.
:::

## Glosario 7a · Incertidumbre EN

| Símbolo | Término | Definición | Unidad |
|----------------|----------------------------|----------------------------------------|----------------|
| l_h | Nivel de evaluación | Concentración de evaluación EN; aquí, 120 ppb | ppb |
| u_l,lh | Incertidumbre por falta de ajuste | Estándar rectangular: u_l,lh = (r_max/100)·l_h/√3 | ppb |

::: notes
Fuente: EN 14625:2012, E.3.2, ec. E.11. Se usa l_h = 120 ppb como nivel de evaluación horaria.
:::

## Glosario 7b · Patrón y certificado

| Símbolo | Término | Definición | Unidad |
|----------------|----------------------------|----------------------------------------|----------------|
| U_exp(x) | Expandida certificada | Incertidumbre de referencia en x, con k = 2 | ppb |
| u(X) | Estándar del patrón | Incertidumbre estándar de X; para fotómetro: U_exp(X)/k | ppb |
| x | Concentración | Punto donde se evalúa U_exp(x); aquí, x = X | ppb |

::: notes
Fuente: hoja «5. INCERTIDUMBRE», fórmula F79 e imagen del polinomio. No se dispone del certificado completo del fotómetro con número, emisor y fecha.
:::

## Glosario 8 · Incertidumbres relativas

| Símbolo | Término | Definición | Unidad |
|----------------|----------------------------|----------------------------------------|----------------|
| u(X)/x | Incertidumbre estándar relativa | Cociente estándar/referencia, x > 0; por 100 da el porcentaje | — |
| U_exp(x)/x | Incertidumbre expandida relativa | Cociente expandida/referencia, x > 0; por 100 da el porcentaje | — |

::: notes
Fuente: GUM, definición de incertidumbre relativa; hoja «5. INCERTIDUMBRE», H79/J79. No se puede calcular la relativa en x = 0. La conversión de un porcentaje expandido a fracción estándar divide entre k·100, no entre k·x.
:::


## Glosario 9 · Cilindro y caudales

| Símbolo | Término | Definición | Unidad |
|---|---|---|---|
| C_cil | Concentración certificada | Fracción molar del analito en el cilindro | ppm o ppb |
| Q_gas | Caudal de gas patrón | Flujo del cilindro, referido a condiciones declaradas | mL/min |
| Q_aire | Caudal de dilución | Flujo de aire cero, en la misma base que Q_gas | mL/min |
| f | Fracción de dilución | Q_gas/(Q_gas+Q_aire) = X/C_cil si el aire no aporta analito | — |
| Z | Concentración en aire cero | Analito residual del aire de dilución | ppm o ppb |

::: notes
Fuentes: modelo de dilución dinámica y GUM 5.1. Mantener unidades coherentes: 1ppm=1000ppb; 1L/min=1000mL/min. X y C_cil deben tener la misma unidad para formar f. Z aparece en las notas del modelo extendido X=C_cil·f+Z·(1−f).
:::

## Glosario 10 · Sensibilidades de dilución

| Símbolo | Término | Definición | Unidad |
|---|---|---|---|
| c_C | Sensibilidad al cilindro | Derivada ∂X/∂C_cil = f | — |
| c_g | Sensibilidad al caudal de gas | ∂X/∂Q_gas = C_cil·Q_aire/(Q_gas+Q_aire)² | ppb/(mL/min) |
| c_a | Sensibilidad al caudal de aire | ∂X/∂Q_aire = −C_cil·Q_gas/(Q_gas+Q_aire)² | ppb/(mL/min) |
| u_rel(X) | Estándar relativa del patrón | u(X)/X; multiplicar por 100 para expresarla en % | — |

::: notes
Fuente: derivadas del modelo y propagación GUM. Unidades de c_g/c_a para X en ppb; usar ppm/(mL/min) si se trabaja en ppm. Las sensibilidades relativas son 1, +(1−f) y −(1−f), respectivamente.
:::

## Glosario 11 · Certificados de cilindro y MFC

| Símbolo | Término | Definición | Unidad |
|---|---|---|---|
| U_cil,rel | Expandida relativa del cilindro | U(C_cil)/C_cil; en la ecuación se usa como fracción | — |
| U_g,rel | Expandida relativa de flujo gas | U(Q_gas)/Q_gas en la base declarada por el certificado | — |
| U_a,rel | Expandida relativa de flujo aire | U(Q_aire)/Q_aire en la base declarada por el certificado | — |
| k_cil | Cobertura del cilindro | Divisor de su incertidumbre expandida para obtener estándar | — |
| k_MFC | Cobertura de flujos | Factor del certificado de caudal; aquí 2 para ambos MFC | — |
| MFC | Controlador de flujo másico | Dispositivo que regula el caudal del gas o aire | — |

::: notes
Fuentes: GUM; libros del cliente hojas5 y O3 imágenes10/11. En las tablas, U_cil(%) es 100·U_cil,rel; U_MFC gas/aire del libro son análogos. Las imágenes MFC no aclaran si el % de U tiene base lectura o FE; la aplicación relativa es provisional y debe confirmarse. Si cada MFC tiene un k diferente, usar sus propios factores.
:::

## Glosario 12 · Sesgo y correlación

| Símbolo | Término | Definición | Unidad |
|---|---|---|---|
| FE, Q_FE | Fondo de escala | Máximo caudal de la escala usada en verificación | mL/min o L/min |
| δ_g, δ_a | Sesgos relativos residuales | Desviación del caudal real frente al indicado, dividida por éste | — |
| e_FE | Error de flujo en %FE | 100·(caudal referencia−indicado)/Q_FE | % |
| cov(A, B) | Covarianza | Medida conjunta de variación de A y B; entra con el signo del modelo | Producto de unidades |
| ρ | Correlación de entradas | cov(A,B)/[u(A)·u(B)] | — |

::: notes
Fuentes: GUM 5.2; imágenes10/11 del archivo O3. A/B en cov(A,B) son entradas genéricas, no intercepto/pendiente del ajuste. La opción rectangular del libro usa semianchos de sesgo en % del caudal de trabajo (no %FE); u_rel,sesgo=abs(sesgo%)/100/√3. Un sesgo conocido se corrige preferentemente, no se convierte sin justificación en una variable aleatoria de media cero.
:::

## Glosario 13 · Referencia GPT

| Símbolo | Término | Definición | Unidad |
|---|---|---|---|
| GPT | Titulación en fase gaseosa | Generación de NO₂ por reacción NO+O₃→NO₂+O₂ | — |
| N₀ | NO inicial | Concentración de NO previa a reacción, referida al flujo final | ppb |
| N_r | NO remanente | Concentración de NO que queda después de GPT | ppb |
| G | NO₂ formado por GPT | Incremento estequiométrico: G=N₀−N_r, o G=O bajo supuestos | ppb |
| O | O₃ añadido | Concentración de O₃ asignada en la mezcla final antes de reaccionar | ppb |
| I_mezcla | Impureza de NO₂ diluida | NO₂ preexistente aportado por el cilindro tras diluir | ppb |

::: notes
Fuentes: M6 y E04. X_NO2=G+I_mezcla, con las correcciones pertinentes de pérdidas y reacción. G=O exige O3 limitante, NO en exceso, reacción completa y diluciones conocidas. No asumir que N0 enlazado a una indicación es una referencia independiente trazable.
:::

## Glosario 14 · Canal NO₂ y convertidor

| Símbolo | Término | Definición | Unidad |
|---|---|---|---|
| X_NO₂ | Referencia de NO₂ | Concentración asignada a la mezcla de calibración | ppb |
| NOₓ, NO | Canales de indicación | Lecturas con convertidor y sin convertidor, respectivamente | ppb |
| D_can | Diferencial de canales | NOₓ−NO, después de las correcciones de blanco pertinentes | ppb |
| η | Eficiencia del convertidor | Fracción de NO₂ convertida a NO; no es su incertidumbre | — |
| Y | NO₂ corregido del analizador | D_can/η, sólo si la corrección no está ya aplicada | ppb |
| u(η) | Estándar de eficiencia | Incertidumbre de η por ajuste, asignación GPT y otros efectos | — |

::: notes
Fuentes: handout_no_nox §§2–4; M6 y SOL_M6. D_can no es el determinante D de GUM H.3. La selectividad y estabilidad del convertidor deben considerarse separadamente. La referencia X_NO2 y el resultado Y son mensurandos distintos.
:::

## Glosario 15 · Ajuste GPT y propagación

| Símbolo | Término | Definición | Unidad |
|---|---|---|---|
| b_GPT | Intercepto GPT | Término constante en respuesta = b_GPT+η·referencia | ppb |
| S_xx | Suma centrada de referencia | Σ(xᵢ−x̄)²; x es la referencia del ajuste GPT | ppb² |
| S_xy | Producto centrado | Σ(xᵢ−x̄)(yᵢ−ȳ); y es la respuesta del ajuste GPT | ppb² |
| s_GPT | Desviación residual GPT | Raíz de Σeᵢ²/(n−2) para el ajuste de dos parámetros | ppb |
| u_can² | Varianza propagada de canales | [u²(NOₓ)+u²(NO)−2cov(NOₓ,NO)]/η² | ppb² |
| u_η,Y² | Varianza de Y por eficiencia | (D_can/η²)²·u²(η), si η es independiente | ppb² |

::: notes
Fuentes: ajuste OLS GUM y modelo diferencial del handout_no_nox. En el ejemplo del cliente x/y son OUT/CONV (hoja1 V100:V104/Y100:Y104); su construcción no demuestra independencia ni trazabilidad. En un montaje válido se ajusta respuesta corregida frente a G asignado. S_xx/S_xy se escriben Sxx/Sxy en las operaciones; u_can es una contribución propagada, no incertidumbre de una lectura de NO aislada.
:::

# Los datos

## Los datos: verificación real del APOA-370

Archivo `FO-AM-132-02 … Ozono (O3) - 1FXNS3SH.xlsx`, hoja **«1. LIN, CURV DE CAL Y SENSI»**. Ejemplo resuelto: **curva 1 · Sofia Forero · 2024-02-21**.

- 5 niveles: 0, 100, 200, 300 y 400 ppb
- 10 repeticiones por nivel → **n = 50 parejas** (filas 41 a 50)
- **X** = salida del calibrador Environics 6103 (columnas D, F, H, J, L)
- **y** = respuesta del analizador (columnas E, G, I, K, M)
- Queremos la incertidumbre en $t = l_h = 120$ ppb

::: notes
1 ppb = 1 nmol/mol. El certificado del fotómetro no trae pendiente ni intercepto: la salida del calibrador se usa tal cual; el certificado sólo aporta la incertidumbre u(X). 120 ppb es el nivel de la evaluación horaria de EN 14625.
:::

## Paso 0 (común) · Ajustar la recta

**Mínimos cuadrados (OLS):** se busca la recta que hace **lo más pequeña posible** la suma de los residuos al cuadrado.

$$B=\frac{\sum (X_i-\bar X)(y_i-\bar y)}{\sum (X_i-\bar X)^2}\qquad A=\bar y - B\,\bar X$$

- $\sum$ = "sume para todas las mediciones"
- $\bar X$, $\bar y$ = promedios
- En Excel no hace falta esta fórmula: `PENDIENTE` e `INTERSECCION.EJE`

## Paso 0 · Cálculo 1: los promedios

Sume las 50 salidas del calibrador y las 50 lecturas del analizador, y divida entre $n = 50$:

$$\bar X = \frac{\sum X_i}{n} = \frac{10\,070.52}{50} = 201.4104\ \text{ppb}$$

$$\bar y = \frac{\sum y_i}{n} = \frac{10\,070.06}{50} = 201.4012\ \text{ppb}$$

::: notes
Sumas por nivel de X: 0 + 1013.57 + 2015.69 + 3025.20 + 4016.06 = 10 070.52. Sumas por nivel de y: 7.42 + 1012.95 + 2020.54 + 3024.54 + 4004.61 = 10 070.06. Tabla completa en el Anexo.
:::

## Paso 0 · Cálculo 2: una medición resuelta

Medición $i = 11$ (fila 41, nivel 100; las mediciones se numeran de 1 a 10 en el nivel 0, de 11 a 20 en el nivel 100, …, de 41 a 50 en el nivel 400): $X_{11} = 101.35$ ppb, $y_{11} = 100.10$ ppb

1. Distancia al promedio en X: $X_{11} - \bar X = 101.35 - 201.4104 = -100.0604$
2. Al cuadrado: $(-100.0604)^2 = 10\,012.0836$
3. Distancia al promedio en y: $y_{11} - \bar y = 100.10 - 201.4012 = -101.3012$
4. Producto: $(-100.0604) \times (-101.3012) = 10\,136.2386$

**Estos 4 pasos se hacen con cada una de las 50 parejas (X, y)**: 5 niveles × 10 repeticiones. Los resultados de cada medición están en el **Anexo**, y en el Cálculo 3 se suman.

## Paso 0 · Cálculo 3: sumas por nivel (ppb²)

| Nivel (ppb) | Σ(Xᵢ − X̄)² | Σ(Xᵢ − X̄)(yᵢ − ȳ) |
|---:|---:|---:|
| 0 | 405 661.4923 | 404 148.4974 |
| 100 | 100 107.7919 | 100 162.1573 |
| 200 | 0.5444 | 1.0013 |
| 300 | 102 239.0711 | 102 173.8425 |
| 400 | 400 786.8634 | 398 508.7950 |
| **Total** | **1 008 795.7632** | **1 004 994.2934** |

::: notes
Cada fila suma las 10 mediciones de ese nivel. El nivel 200 aporta casi nada porque está muy cerca de X̄ = 201.41. Valores fila por fila en el Anexo.
:::

## Paso 0 · Cálculo 4: pendiente e intercepto

Con los totales de la tabla:

$$B = \frac{\sum (X_i-\bar X)(y_i-\bar y)}{\sum (X_i-\bar X)^2} = \frac{1\,004\,994.2934}{1\,008\,795.7632} = 0.996232$$

$$A = \bar y - B\,\bar X = 201.4012 - 0.996232 \times 201.4104 = 201.4012 - 200.6514 = 0.7498\ \text{ppb}$$

## Paso 0 (común) · Resultado del ajuste

- $n = 50$ mediciones
- $\bar X = 201.4104$ ppb, $\bar y = 201.4012$ ppb
- $\sum (X_i-\bar X)^2 = 1\,008\,795.76\ \text{ppb}^2$ (cuánto se reparten las X)
- Intercepto $A = 0.7498$ ppb (ideal 0)
- Pendiente $B = 0.996232$ (ideal 1)
- **Recta:** $y = 0.7498 + 0.996232\,X$

::: notes
La hoja original ajusta las 5 medias (T42 = 0.996242, T43 = 0.7476). Con las 50 observaciones el resultado es casi igual.
:::

## Paso 0 · Mire los residuos antes de calcular

![Residuos de la curva 1 del APOA-370. Puntos azules: cada medición; rombos naranja: media de cada nivel.](figuras/residuos.png)

::: notes
Si los rombos dibujan una curvatura sistemática, hay que revisar la adecuación de la recta. Aquí, sin contar el cero (−0.008 ppb), el patrón es −, +, +, −: con 5 niveles no demuestra curvatura, pero hay que vigilarlo. El nivel 100 tiene más dispersión (desviación estándar muestral 1.37947 ppb, G52) que el resto. Se conservaron las 50 parejas; el mayor residuo individual absoluto es 2.06122 ppb en M49. Fuente: hoja «1. LIN, CURV DE CAL Y SENSI», filas 41–50.
:::

# Método 1 · GUM H.3 (mínimos cuadrados)

## Método 1 · La idea en una frase

> Si los puntos están muy dispersos alrededor de la recta, la recta queda "floja": su intercepto y su pendiente pueden moverse. Calculamos cuánto se pueden mover y, con eso, cuánta duda tiene el valor de la recta en $t$.

Son 5 pasos: $s$ → $D$ → $u(y_1)$, $u(y_2)$ → $r$ → $u_c[b(t)]$.

## Método 1 · Paso 1a: residuo de una medición

Misma medición $i = 11$: $X_{11} = 101.35$, $y_{11} = 100.10$

1. Lo que dice la recta: $\hat y_{11} = A + B X_{11} = 0.7498 + 0.996232 \times 101.35 = 101.7179$ ppb
2. Residuo: $e_{11} = y_{11} - \hat y_{11} = 100.10 - 101.7179 = -1.6179$ ppb
3. Al cuadrado: $e_{11}^2 = (-1.6179)^2 = 2.6175\ \text{ppb}^2$

**Estos 3 pasos se hacen con cada una de las 50 parejas (X, y)**: 5 niveles × 10 repeticiones. Cada una da su propio $e_i^2$ (por ejemplo, $i = 12$ da 1.101). Los 50 valores están en el **Anexo**, columna $e_i^2$, y en el paso siguiente se suman.

## Método 1 · Paso 1b: suma de residuos al cuadrado

| Nivel (ppb) | Mediciones | Σeᵢ² (ppb²) |
|---:|---:|---:|
| 0 | 10 | 3.8682 |
| 100 | 10 | 14.9479 |
| 200 | 10 | 2.9104 |
| 300 | 10 | 9.6485 |
| 400 | 10 | 7.0139 |
| **Total** | **50** | **38.3890** |

::: notes
Valores fila por fila en el Anexo. El nivel 100 aporta casi el 40 % del total: es el más disperso.
:::

## Método 1 · Paso 1c: ¿cuánto se alejan los puntos? ($s$)

Con el total de la tabla anterior, $\sum e_i^2 = 38.3890$ ppb², y $n - 2 = 50 - 2 = 48$:

$$s^2=\frac{\sum e_i^2}{n-2}=\frac{38.3890}{48}=0.79977\ \text{ppb}^2$$

$$s = \sqrt{0.79977} = 0.8943\ \text{ppb}$$

- $s$ = **desviación estándar de los residuos**: en promedio, cada punto queda a unos 0.9 ppb de la recta
- $\sum e_i^2$ = suma de todos los residuos al cuadrado
- $n-2$ = **grados de libertad**: se restan 2 porque con los mismos datos ya calculamos $A$ y $B$

::: notes
En Excel: s = ERROR.TIPICO.XY(y; X). Supuestos: residuos independientes y de igual varianza; incertidumbre del eje X despreciable frente a la de y.
:::

## Método 1 · Paso 2: elegir $t_0$ y calcular $\theta_i$

La GUM describe la recta desde un **punto de referencia $t_0$** que elegimos nosotros:

$$\text{recta}(t) = y_1 + y_2\,(t - t_0)$$

- $y_1$ = valor de la recta **justo en $t_0$**
- $y_2$ = la pendiente (es la misma $B$)
- $\theta_i = X_i - t_0$ = **distancia** de cada punto a $t_0$

**Recomendado: $t_0 = \bar X$** (el centro de los datos). Así las distancias se compensan, $\sum\theta_i = 0$, y todo se simplifica.

::: notes
Es la misma recta que y = A + B·X, sólo escrita desde otro origen: y₁ = A + B·t₀. Con t₀ = X̄, y₁ = ȳ = 201.40 ppb.
:::

## Método 1 · Paso 2: ¿qué es $D$?

$$D = n\sum\theta_i^2-\Big(\sum\theta_i\Big)^2$$

**Definición:** $D$ es el **determinante de las ecuaciones normales** de mínimos cuadrados. Aparece al despejar $y_1$ y $y_2$ y queda en el denominador de sus incertidumbres.

**Qué indica:** qué tan repartidos están los niveles de calibración en el eje X.

- Niveles muy separados (0 a 400 ppb) → $D$ grande → la pendiente queda **bien sujeta**
- Niveles amontonados (190 a 210 ppb) → $D$ pequeño → la pendiente "baila"

Con $t_0 = \bar X$: $\theta_i = X_i - \bar X$, así que $\sum\theta_i^2 = \sum(X_i-\bar X)^2 = 1\,008\,795.76$ (total del Paso 0, Cálculo 3) y $\sum\theta_i = 0$:

$$D = 50 \times 1\,008\,795.76 - 0^2 = 50\,439\,788\ \text{ppb}^2$$

Es sólo un paso intermedio: va en el denominador del Paso 3.

## Método 1 · Paso 3: incertidumbre de $y_1$ y de la pendiente

$$u^2(y_1)=\frac{s^2\sum\theta_i^2}{D}\qquad u^2(y_2)=\frac{n\,s^2}{D}$$

(se calcula el cuadrado y luego se saca la raíz)

- $u(y_1) = 0.12647$ ppb → cuánto puede moverse la recta **en su centro**
- $u(y_2) = 0.00089039$ → cuánto puede cambiar la **pendiente**

Con $t_0=\bar X$ estas fórmulas se simplifican y **no hace falta calcular $D$**. Las 5 diapositivas siguientes muestran por qué.

## Método 1 · Atajo con $t_0=\bar X$ (1/5): ¿qué es $\bar X$?

$\bar X$ **se calcula** con los datos reales: es el promedio de las 50 salidas del calibrador usadas en la curva.

$$\bar X=\frac{\sum X_i}{n}=\frac{10\,070.52}{50}=201.4104\ \text{ppb}$$

- **No es una medición:** ninguna lectura se hizo a 201.41 ppb; resume dónde está el centro de los datos.
- **No es el nominal:** los nominales promedian 200, pero el calibrador entregó algo distinto (en el «nivel 100», 101.357 ppb en promedio).
- **Es sólo un origen elegido:** con cualquier $t_0$ el resultado es el mismo. Se elige $\bar X$ porque simplifica las fórmulas.

::: notes
Las Xᵢ son reales: columnas D, F, H, J y L, filas 41 a 50 de la hoja «1. LIN, CURV DE CAL Y SENSI». X̄ cambia con cada curva; en el libro de Excel está en Recta!N9. La diapositiva «Comprobación: ¿y si uso t₀ = 0?» muestra que el resultado final no depende de t₀.
:::

## Método 1 · Atajo con $t_0=\bar X$ (2/5): $D$ se simplifica

**Paso 1 · Las distancias se compensan.** Con $t_0=\bar X$, cada distancia es $\theta_i = X_i-\bar X$. Los puntos a la izquierda del promedio dan valores negativos y los de la derecha, positivos; por la definición del promedio, se anulan exactamente:

$$\sum\theta_i=\sum(X_i-\bar X)=\sum X_i - n\bar X = 10\,070.52 - 50\times201.4104 = 0$$

**Paso 2 · El segundo término de $D$ desaparece:**

$$D = n\sum\theta_i^2-\Big(\sum\theta_i\Big)^2 = n\sum\theta_i^2 - 0^2 = n\sum\theta_i^2$$

::: notes
Esto vale para cualquier conjunto de datos, no sólo para este: la suma de las desviaciones respecto de la media siempre es cero.
:::

## Método 1 · Atajo con $t_0=\bar X$ (3/5): $u(y_1)$ sin $D$

**Paso 3 · Reemplazar $D = n\sum\theta_i^2$ en $u(y_1)$.** $\sum\theta_i^2$ queda arriba y abajo, y se cancela:

$$u^2(y_1)=\frac{s^2\sum\theta_i^2}{n\sum\theta_i^2}=\frac{s^2}{n}$$

$$u(y_1)=\frac{s}{\sqrt n}=\frac{0.8943}{7.0711}=0.12647\ \text{ppb}$$

**Por qué tiene sentido:** la recta siempre pasa por $(\bar X,\bar y)$. En $t_0=\bar X$ su altura es **el promedio de las 50 lecturas**, y la incertidumbre de un promedio es $s/\sqrt n$.

::: notes
√50 = 7.0711. La recta pasa por (X̄, ȳ) porque A = ȳ − B·X̄: al evaluar en X = X̄ queda A + B·X̄ = ȳ. Con los datos: 0.7498 + 0.996232 × 201.4104 = 201.4012 = ȳ. Comprobación con la fórmula larga: u²(y₁) = 0.79977 × 1 008 795.76 / 50 439 788 = 0.015995 → 0.12647 ppb.
:::

## Método 1 · Atajo con $t_0=\bar X$ (4/5): $u(y_2)$ sin $D$

**Paso 4 · Reemplazar $D = n\sum\theta_i^2$ en $u(y_2)$.** Ahora se cancela $n$:

$$u^2(y_2)=\frac{n\,s^2}{n\sum\theta_i^2}=\frac{s^2}{\sum(X_i-\bar X)^2}$$

$$u(y_2)=\frac{s}{\sqrt{\sum(X_i-\bar X)^2}}=\frac{0.8943}{1004.39}=0.00089039$$

**Por qué tiene sentido:** la pendiente queda mejor sujeta cuanto **más repartidos** están los niveles. Niveles de 0 a 400 ppb dan un $\sum(X_i-\bar X)^2$ grande y una pendiente con poca incertidumbre.

::: notes
√1 008 795.76 = 1004.39. Si los 50 puntos estuvieran entre 190 y 210 ppb, Σ(X−X̄)² sería mucho menor y u(y₂) mucho mayor.
:::

## Método 1 · Atajo con $t_0=\bar X$ (5/5): la correlación también se anula

$$r(y_1,y_2)=-\frac{\sum\theta_i}{\sqrt{n\sum\theta_i^2}}=-\frac{0}{\sqrt{n\sum\theta_i^2}}=0$$

- Como $\sum\theta_i = 0$, **$r = 0$** y el tercer término del Paso 5 desaparece.
- La recta **gira sobre su centro**: mover el centro no arrastra la pendiente.
- Resultado: los mismos $u(y_1)$ y $u(y_2)$ que con la fórmula larga, **sin calcular $D$** (50 439 788 ppb²).

## Método 1 · Paso 4: la correlación $r$

$$r(y_1,y_2)=-\frac{\sum\theta_i}{\sqrt{n\sum\theta_i^2}}$$

**Definición:** coeficiente de correlación entre las estimaciones de $y_1$ y $y_2$, de −1 a +1.

**Qué indica:** si los datos hacen que la pendiente salga un poco alta, el valor en $t_0$ tiende a salir un poco bajo, y al revés. $r$ mide ese "arrastre" (de −1 a +1).

- Con $t_0=\bar X$: $\sum\theta_i=0$ ⇒ $r = 0$. **No hay arrastre**: la recta gira sobre su centro.
- Con $t_0=0$ (lo que reporta Excel): $r = -0.8172$ ⇒ **no** se puede ignorar.

## Método 1 · Paso 5: incertidumbre en $t$

$$u_c^2[b(t)]=u^2(y_1)+(t-t_0)^2u^2(y_2)+2(t-t_0)\,u(y_1)\,u(y_2)\,r$$

- 1er término: duda del centro de la recta
- 2º término: duda de la pendiente × distancia al centro
- 3er término: el arrastre (con $t_0=\bar X$ vale 0)

Con $t=120$: $t - \bar X = -81.41$ ppb

1. Primer término: $u^2(y_1) = 0.12647^2 = 0.015995$
2. Distancia al centro, al cuadrado: $(t-\bar X)^2 = (-81.4104)^2 = 6627.65$
3. Pendiente al cuadrado: $u^2(y_2) = 0.00089039^2 = 7.9280 \times 10^{-7}$
4. Segundo término: $6627.65 \times 7.9280\times10^{-7} = 0.005254$
5. Suma: $u_c^2 = 0.015995 + 0.005254 + 0 = 0.021250\ \text{ppb}^2$
6. Raíz: **$u_c[b(120)] = \sqrt{0.021250} = 0.1458$ ppb**

::: notes
Cálculo sin redondear: 0.0159954150 + 0.0052543869 = 0.0212498019 ppb²; raíz = 0.1457731178 ppb. Fuente: ajuste OLS de las 50 parejas de la curva 1; GUM H.3.
:::

## Método 1 · La incertidumbre tiene forma de embudo

![Incertidumbre de la recta según la concentración: mínima en el centro de los datos.](figuras/embudo.png)

::: notes
Como un balancín: la recta gira alrededor de X̄. Cerca del centro casi no se mueve; en los extremos se mueve más. 0.126 ppb a 200; 0.146 a 120; 0.155 a 100; 0.217 a 400 ppb.
:::

## Método 1 · Comprobación: ¿y si uso $t_0 = 0$?

| Origen t₀ | u(y₁) | u(y₂) | r | 3er término | u_c[b(120)] |
|---|---:|---:|---:|---:|---:|
| X̄ = 201.41 | 0.1265 | 0.000890 | 0 | 0 | **0.1458** |
| 0 | 0.2194 | 0.000890 | −0.8172 | −0.0383 | **0.1458** |

::: notes
Con t₀ = 0: 0.048156 + 0.011416 − 0.038323 = 0.021250. Mismo resultado: cambiar el origen cambia cómo se reparte la duda entre los términos, no la duda total. Si usa los errores típicos de Excel (t₀ = 0) y olvida r, obtiene 0.244 ppb: casi el doble.
:::

## Método 1 · ¿Qué incluye y qué no?

**Incluye:** la duda de la **recta** en $t$ por la dispersión de los puntos de calibración.

**No incluye** (van como filas separadas del presupuesto):

- la incertidumbre del patrón → **curva del certificado**
- la dispersión de una lectura individual futura
- deriva, temperatura, presión, interferentes

## Método 1 · Resumen en 5 pasos

1. Residuos → $s = \sqrt{\sum e_i^2/(n-2)}$: cuánto se alejan los puntos
2. Elegir $t_0=\bar X$ → distancias $\theta_i$ y $D$: qué tan repartidos están
3. $u(y_1)=s/\sqrt n$ y $u(y_2)=s/\sqrt{\sum(X_i-\bar X)^2}$
4. $r = 0$ porque centramos en $\bar X$
5. $u_c[b(t)]=\sqrt{u^2(y_1)+(t-\bar X)^2u^2(y_2)}$ → **0.146 ppb** a 120 ppb

# Método 2 · Falta de ajuste (EN 14625)

## Método 2 · La idea en una frase

> Promediamos las 10 repeticiones de cada nivel, vemos cuánto se separa cada promedio de la recta y tomamos **el peor valor absoluto relativo**. Suponemos un error rectangular entre **−a y +a**, no entre 0 y a.

Son 5 pasos: diseño → promedios → residuos → $r_{max}$ → $u_{l,lh}$.

## Método 2 · Paso 1: ¿el ensayo sirve?

El Anexo A de EN 14625 pide:

- **al menos 6 niveles**, incluido el cero → aquí hay **5** ✘
- **al menos 5 repeticiones** por nivel → aquí hay **10** ✔
- niveles repartidos en el intervalo de trabajo

Con 5 niveles el cálculo es **ilustrativo**. Para un ensayo conforme, agregue un nivel (por ejemplo 50 o 450 ppb).

::: notes
EN 14625:2012 Anexo A, pp. 50–51.
:::

## Método 2 · Paso 2: promedio de cada nivel

- Use **la misma recta** del Paso 0: $y = 0.7498 + 0.996232\,X$. No la recalcule con los promedios.
- Para cada nivel $c$ calcule:
  - $\bar X_c$ = promedio de las 10 salidas del calibrador
  - $\bar y_c$ = promedio de las 10 lecturas del analizador
  - $\hat y_c = A + B\bar X_c$ = lo que **dice la recta** para ese nivel
- En la hoja 1 los promedios ya están en la **fila 51**

## Método 2 · Paso 2: un nivel resuelto (100 ppb)

1. Promedio del calibrador: $\bar X_{100} = \frac{101.35 + 100.98 + \dots + 101.80}{10} = \frac{1013.57}{10} = 101.357$ ppb
2. Promedio del analizador: $\bar y_{100} = \frac{100.10 + 100.30 + \dots + 102.32}{10} = \frac{1012.95}{10} = 101.295$ ppb
3. Lo que dice la recta: $\hat y_{100} = 0.7498 + 0.996232 \times 101.357 = 101.725$ ppb

Se repite para los niveles 0, 200, 300 y 400.

::: notes
Los 10 valores de cada nivel están en el Anexo. En la hoja: F51 = PROMEDIO(F41:F50) y G51 = PROMEDIO(G41:G50).
:::

## Método 2 · Paso 2: tabla de promedios (ppb)

| Nivel c | X̄_c (fila 51) | ȳ_c (fila 51) | Recta: A + B·X̄_c |
|---:|---:|---:|---:|
| 0 | 0.000 | 0.742 | 0.750 |
| 100 | 101.357 | 101.295 | 101.725 |
| 200 | 201.569 | 202.054 | 201.559 |
| 300 | 302.520 | 302.454 | 302.130 |
| 400 | 401.606 | 400.461 | 400.842 |

::: notes
X̄_c: D51, F51, H51, J51, L51. ȳ_c: E51, G51, I51, K51, M51.
:::

## Método 2 · Paso 3: residuo de cada nivel

$$r_c=\bar y_c-(A+B\bar X_c)\qquad r_{c,rel}=100\,\frac{r_c}{\bar X_c}\ (\%)$$

- $r_c$ = cuánto se separa **el promedio** del nivel de la recta, en ppb
- $r_{c,rel}$ = lo mismo en **porcentaje** de la concentración
- En el cero **no** se calcula el %: se dividiría entre 0. Se revisa en ppb.

Ejemplo, nivel 100: $r_c = 101.295 - 101.725 = -0.430$ ppb → $100 \times (-0.430)/101.357 = -0.424\ \%$

## Método 2 · Paso 3: tabla de residuos

| Nivel (ppb) | r_c (ppb) | r_c,rel (%) |
|---:|---:|---:|
| 0 | −0.008 | no aplica |
| 100 | −0.430 | **−0.424** |
| 200 | +0.495 | +0.245 |
| 300 | +0.324 | +0.107 |
| 400 | −0.381 | −0.095 |

## Método 2 · Paso 4: el peor nivel ($r_{max}$)

$$r_{max}=\max_{c>0}\,|r_{c,rel}|=0.424\ \%\quad(\text{nivel }100)$$

- $|\ |$ = valor absoluto: se ignora el signo
- $\max_{c>0}$ = el mayor de todos los niveles, sin contar el cero

Criterio numérico: $r_{max}\le 4\ \%$ → **no supera el límite**.

El 4 % es para **aceptar o rechazar**, no para el presupuesto: en la fórmula va el 0.424 % **observado**. Esto **no acredita conformidad del ensayo**: faltó el sexto nivel.

## Método 2 · Paso 5: incertidumbre por falta de ajuste

$$u_{l,lh}=\frac{r_{max}}{100}\cdot\frac{l_h}{\sqrt3}$$

- $r_{max}/100$ convierte el % a fracción: 0.00424
- $\times\, l_h$ lo pasa a ppb en la concentración de interés: $0.00424 \times 120 = 0.509$ ppb
- $\div \sqrt3$ porque se trata como **rectangular** (Idea 4)

$$u_{l,lh}=\frac{0.509}{1.7321}=0.294\ \text{ppb}$$

::: notes
EN 14625 E.3.2, ec. E.11, p. 64. Valor exacto: 0.424079/100 × 120/√3 = 0.2938 ppb.
:::

## Método 2 · Resumen en 5 pasos

1. Diseño: ≥ 6 niveles con cero, ≥ 5 repeticiones
2. Misma recta → promedios $\bar X_c$, $\bar y_c$ por nivel
3. $r_c$ en ppb y $r_{c,rel}$ en % (el cero aparte)
4. $r_{max}$ = el mayor $|r_{c,rel}|$; verificar ≤ 4 %
5. $u_{l,lh}=(r_{max}/100)\cdot l_h/\sqrt3$ → **0.294 ppb** a 120 ppb

# Incertidumbre del patrón según el gas

## La referencia cambia con el gas

- **O₃:** no hay cilindro de ozono. El Environics 6103 lo genera y su **fotómetro** asigna la concentración de referencia.
- **SO₂, CO y NO:** un **cilindro certificado** se mezcla con aire cero. La referencia depende de la concentración del cilindro y de los **dos caudales**.
- **NO₂:** se genera por **GPT**, haciendo reaccionar NO con O₃. Además hay que evaluar la medición de NO y el convertidor del analizador.

**La recta se calcula igual; el modelo de u(X) no es el mismo.**

::: notes
Fuentes: libros FO-AM-132-02 de O3, SO2, CO y NO2, hojas 1 y 5; M6, E04 y handout_no_nox. En O3, hoja 5 F79 contiene la incertidumbre del fotómetro, no una corrección. En cilindro, usar certificados y condiciones de dilución vigentes. Los porcentajes de MFC de los distintos libros no demuestran por sí solos que corresponda el mismo certificado/equipo.
:::

## O₃ · ¿Qué dice el certificado?

Hoja **«5. INCERTIDUMBRE»**, celda `F79`:

$$U_{exp}(x) = 1.3\times10^{-8}x^3 - 5.8\times10^{-6}x^2 + 5.0\times10^{-3}x + 0.62\ \text{ppb}$$

- $x$ = concentración que genera el calibrador (válida de 0 a 500 ppb)
- $U_{exp}$ = incertidumbre **expandida** ($k=2$) del valor de referencia
- **No** es una corrección: no trae pendiente ni intercepto
- Por eso la salida del calibrador se usa **tal cual** como $X$

::: notes
El archivo no contiene el certificado del fotómetro (número, emisor, fecha); sólo el polinomio pegado como imagen. Las imágenes de Ambientalia (CAL_9197_6103_2402313) son verificaciones de los MFC del calibrador.
:::

## La curva del certificado

![Incertidumbre expandida del certificado del fotómetro según la concentración.](figuras/certificado.png)

## Cómo usar la curva: 3 pasos

1. Ponga la concentración en el polinomio: $U_{exp}(120) = 1.159$ ppb
2. Pase a estándar dividiendo **una sola vez** entre $k=2$: $u(X) = 0.579$ ppb
3. Si la quiere en %: $u(X)/x = 0.579/120 = 0.483\ \%$

El % **cambia con la concentración**: 0.62 % a 80 ppb, 0.54 % a 100, 0.32 % a 400. Use siempre la concentración del resultado.

## Inconsistencia en la hoja: T101 no corresponde al certificado

- A **80 ppb**, `H79 = F79/(2·80) = 0.0061846`: incertidumbre **estándar relativa** en fracción; `J79 = 0.61846` la expresa en %.
- `T13 = 0.62` está escrito a mano, sin enlace, bajo «Incert. **exp** fotómetro (%)». **Su origen no se puede demostrar.**
- `R101 = T13`; `T101 = R101/200 = 0.0031` → **0.31 %**.
- El certificado da **0.61846 %** a 80 ppb: aproximadamente el doble del valor usado.

::: notes
Fuente: hoja «5. INCERTIDUMBRE», E79/F79/H79/J79, N13/T13, R101/T101. U_exp(80) = 0.989536 ppb; u(X) = 0.494768 ppb. El divisor 200 = 2 × 100 convierte un porcentaje expandido a fracción estándar; el 100 no acredita una concentración de referencia de 100 ppb. En T99 y la fila de gas se aplica la misma conversión a los porcentajes expandidos de los MFC (0.54 % y 0.42 %, Ambientalia). El problema comprobado es el valor y la trazabilidad de T13, no el divisor por sí solo.
:::

## T13: dos lecturas posibles

- **(a) Si T13 procede de J79:** 0.62 % ya sería estándar; dividirlo otra vez entre 2 sería una **doble división por k**.
- **(b) Si procede del término constante del polinomio:** 0.62 es **ppb**, no %; se mezclarían unidades y se usaría U_exp(0), no U_exp del punto evaluado.
- **Ninguna procedencia está probada.** En ambas lecturas, T101 no corresponde al certificado a 80 ppb.
- **Corrección propuesta:** enlazar `T101 = H79` a 80 ppb. A 120 ppb, recalcular: 0.00482893 en fracción (**0.482893 %**).

::: notes
Fuente: fórmulas y valores de la hoja «5. INCERTIDUMBRE». Si se conserva T101 = R101/200 y R101 = T13, T13 debe enlazarse a 2*J79 (porcentaje expandido), siempre evaluando E79 en la concentración pertinente. No se modifica el libro del cliente. No se puede concluir como hecho ni la doble división por k de la presentación anterior ni su negación categórica del agente de cálculo.
:::

## Cilindro + dilución · ¿Qué concentración llega?

$$X=C_{cil}\,\frac{Q_{gas}}{Q_{gas}+Q_{aire}}=C_{cil}\,f$$

- Se toma una **pequeña parte de gas** del cilindro y se completa con aire cero.
- $f$ es la fracción del caudal total que viene del cilindro.
- Más gas → **sube X**; más aire → **baja X**.
- Use la misma unidad de caudal en ambos términos y la misma base de presión y temperatura.

::: notes
Fuente: modelo de dilución dinámica, propagación GUM 5.1; hojas 5 de SO2/CO/NO2. Modelo mínimo con aire cero sin analito, mezcla homogénea, caudales referidos a condiciones coherentes y ausencia de pérdidas/reacciones. Si el aire aporta concentración Z, X=C_cil·f+Z·(1−f). Impurezas, estabilidad, pérdidas y covarianzas se agregan si hay evidencia; no están cuantificadas en estos ejemplos.
:::

## Dilución · Sensibilidades en lenguaje simple

$$c_C=f\qquad c_g=\frac{C_{cil}Q_{aire}}{(Q_{gas}+Q_{aire})^2}\qquad c_a=-\frac{C_{cil}Q_{gas}}{(Q_{gas}+Q_{aire})^2}$$

- **Cilindro:** un cambio de 1 % en su concentración cambia X en **1 %**.
- **Gas:** un cambio de 1 % en su caudal cambia X en **+(1−f) %**.
- **Aire:** un cambio de 1 % en su caudal cambia X en **−(1−f) %**.
- Al combinar entradas independientes, los signos desaparecen al elevar al cuadrado; con correlación, **sí importan**.

::: notes
Fuente: derivadas parciales del modelo X=C_cil·Q_gas/(Q_gas+Q_aire); c_C=∂X/∂C_cil, c_g=∂X/∂Q_gas, c_a=∂X/∂Q_aire. Las sensibilidades relativas son 1, +(1−f), −(1−f). Una escala de flujo común puede cancelarse parcialmente en la razón; no asumir independencia sin comprobarla.
:::

## Dilución · Combinar las incertidumbres

Con las **U relativas expresadas como fracciones**, no como porcentajes:

$$u_{rel}^2(X)=\left(\frac{U_{cil,rel}}{k_{cil}}\right)^2+(1-f)^2\left[\left(\frac{U_{g,rel}}{k_{MFC}}\right)^2+\left(\frac{U_{a,rel}}{k_{MFC}}\right)^2\right]$$

1. Cada U se divide entre su **propio k**.
2. Cada contribución se eleva al cuadrado y se suma.
3. Luego la raíz da $u_{rel}(X)$; finalmente **$u(X)=X\,u_{rel}(X)$**.

::: notes
Fuente: ley de propagación GUM, entradas independientes. Si U_cil se ingresa como número porcentual (1.5), primero dividir entre 100. U_g,rel y U_a,rel designan las incertidumbres expandidas relativas de los caudales, no sus errores de verificación. Supuesto didáctico: 0.42 % y 0.54 % relativos al caudal de trabajo; las imágenes no explicitan esa base. Confirmar si son relativos a lectura o fondo de escala; si son %FE, convertir a u(Q) absoluto y dividir por el caudal real antes de usar la fórmula. No confundir con la columna de error %FE, cuya base sí se declara.
:::

## SO₂ · Paso 1: leer las entradas

| Entrada | Valor usado | Origen en el archivo SO2, hoja 5 |
|---|---:|---|
| C_cil | 20.2 ppm = 20200 ppb | T13 |
| U_cil,rel | 1.5 % expandida | T14 |
| U_g,rel | 0.42 % expandida | T16 |
| U_a,rel | 0.54 % expandida | T15 |
| k_cil, k_MFC | 2, provisional para cilindro | T18; MFC: imágenes O3 |
| X de evaluación | 120 ppb | Elección didáctica, no lectura SO₂ |

::: notes
Fuente directa: FO-AM-132-02 Verificación Aire automático Dioxido de azufre (SO2) - 12LN5R3M.xlsx, «5. INCERTIDUMBRE» T13:T18. Imagen O3 xl/media/image10.png: MFC alta 0–10 L/min, U=0.54%, k=2; image11.png: baja 0–100 cm³/min, U=0.42%, k=2; Ambientalia CAL_9197_6103_2402313. El k=2 del cilindro requiere el certificado 110322CA-3 (identificado en hoja1 U23), no basta T18. Base relativa de U_MFC asumida según diapositiva anterior. Sin sesgo ni impurezas en el cálculo base; no se afirma que sean nulos en el ensayo.
:::

## SO₂ · Paso 2: calcular la dilución

1. Misma unidad: $20.2\times1000=20200$ ppb.
2. Fracción de gas: $f=120/20200=0.005940594$.
3. Peso de los caudales: $1-f=1-0.005940594=0.994059406$.

Para ilustrar el montaje, **elegimos** un caudal total de 5000 mL/min:

- $Q_{gas}=5000\times0.005940594=29.70297$ mL/min.
- $Q_{aire}=5000-29.70297=4970.29703$ mL/min.
- Comprobación: $20200\times29.70297/5000=120$ ppb.

::: notes
Fuente: C_cil de SO2 hoja5 T13. X=120 ppb y caudal total=5000 mL/min son elecciones pedagógicas, no registros del cliente; los caudales son valores derivados. Equivalencia 1 ppm=1000 ppb. Referir ambos flujos a las mismas condiciones. Estos valores no prueban capacidad, estabilidad ni corrección real del dilutor.
:::

## SO₂ · Paso 3: pasar cada U a estándar

1. Cilindro: $1.5/100/2=0.0075$ → **0.75 % estándar**.
2. MFC gas: $0.42/100/2=0.0021$ → **0.21 % estándar**.
3. MFC aire: $0.54/100/2=0.0027$ → **0.27 % estándar**.

Ahora se aplica la sensibilidad de los caudales:

- Gas: $0.994059406\times0.0021=0.002087525$.
- Aire: $0.994059406\times0.0027=0.002683960$.

::: notes
Fuente: SO2 hoja5 T14:T16; cobertura y base bajo los supuestos declarados en el Paso 1. Son fracciones relativas estándar. El cilindro tiene sensibilidad relativa 1, no se multiplica por 1−f. Se usan cifras sin redondear en el cálculo independiente.
:::

## SO₂ · Paso 4: cuadrados, suma y raíz

1. Cilindro: $0.0075^2=0.0000562500$.
2. Gas: $0.002087525^2=0.00000435776$.
3. Aire: $0.002683960^2=0.00000720364$.
4. Suma: $u_{rel}^2=0.00006781140$.
5. Raíz: $u_{rel}=0.008234768$ → **0.823477 %**.
6. A concentración: $u(X)=120\times0.008234768=$ **0.98817 ppb**.

Es la incertidumbre **del patrón diluido**, no el presupuesto completo del analizador SO₂.

::: notes
Fuente: cálculo del modelo con los datos SO2 verificados y supuestos de los pasos anteriores. Valor sin redondear: 0.9881721526 ppb; si se expresa expandida con k=2, 1.9763443052 ppb. No incluye sesgo, cero, pérdidas, deriva ni incertidumbre de la curva del analizador.
:::

## SO₂ / CO / NO · El mismo modelo, otras entradas

| Gas | C_cil (ppm) | U_cil (%) | X ilustrativo | u_rel(X) (%) | u(X) |
|---|---:|---:|---:|---:|---:|
| SO₂ | 20.2 | 1.5 | 120 ppb | 0.82348 | 0.98817 ppb |
| CO | 2026 | 0.9 | 5 ppm | 0.56473 | 0.028237 ppm |
| NO | 51.3 | 1.0 | 104 ppb | 0.60541 | 0.62963 ppb |

::: notes
Fuentes directas: respectivos archivos SO2, CO y NO2, «5. INCERTIDUMBRE» T13/T14. NO es el cilindro registrado en el libro NO2, certificado 080822CA-5 (hoja1 AD23). MFC comunes al ejemplo: U_g=0.42%, U_a=0.54%, k=2; SO2/CO T15:T16, NO2 T16:T17. k cilindro=2 provisional, independencia, base relativa y sesgo omitido: supuestos, no evidencia del ensayo. X de cada fila es una elección didáctica; no comparar u absolutas sin considerar gas, concentración y unidad. Para CO, f=5/2026; NO, f=104/51300; primero unificar unidades.
:::

## NO₂ · GPT: crear una cantidad por reacción

$$\mathrm{NO+O_3\longrightarrow NO_2+O_2}$$

1. Se diluye el cilindro de **NO**, obteniendo $N_0$.
2. Se añade O₃; cada molécula de O₃ que reacciona consume **una de NO** y forma **una de NO₂**.
3. Con NO en exceso y reacción completa, el NO₂ formado es **$G=N_0-N_r$**.
4. Otra ruta es asignar **$G=O$**, el O₃ añadido, con el fotómetro y las diluciones pertinentes.

**Elegir una ruta de referencia; la otra puede verificarla, no sumarse otra vez.**

::: notes
Fuentes: M6, handout_no_nox §§4 y auditoría; E04, modelo GPT. N0 y Nr deben expresarse en la misma base de caudal final; si la adición de O3 cambia caudal, corregir N0 por esa dilución. G es incremento de NO2, no incluye la impureza previa I_mezcla. Modelo de referencia X_NO2=G+I_mezcla (más correcciones por reacción incompleta o pérdidas si procede). O es O3 añadido a la mezcla final, no la concentración antes de diluir. Evitar usar el mismo analizador bajo prueba como única referencia sin trazabilidad independiente.
:::

## NO₂ · Modelo de referencia e incertidumbre

Para la ruta de **disminución de NO**:

$$N_0=C_{cil}f\qquad G=N_0-N_r\qquad X_{NO_2}=G+I_{mezcla}$$

$$u^2(G)=u^2(N_0)+u^2(N_r)-2\operatorname{cov}(N_0,N_r)$$

- $u(N_0)$: cilindro de NO + dilución; $u(N_r)$: medición trazable de NO remanente.
- Añadir impureza de NO₂, aire cero, mezcla, residencia, pérdidas y correcciones pertinentes.
- Ruta **O₃**: usar $u(O)$, fotómetro y dilución final; comprobar reacción completa y NO en exceso.

::: notes
Fuentes: GUM propagación de diferencias; M6/SOL_M6, handout_no_nox §§2,4; E04. Para X=G+I_mezcla, u²(X)=u²(G)+u²(I_mezcla)+2cov(G,I_mezcla), más efectos modelados. Las dos rutas comparten fuentes y no son componentes independientes que deban sumarse. El fotómetro puede entrar como asignador de O o como control de estequiometría/eficiencia GPT; no añadir su U arbitrariamente si ya se propagó la misma asignación. El convertidor del analizador no define la cantidad generada G: modifica la respuesta del canal NO₂.
:::

## NO₂ del cliente · Sí hay datos GPT

| Lectura de la primera repetición, nivel 100 | Valor (ppb) | Hoja 1, celda |
|---|---:|---|
| NO original, N₀ indicado | 102.84 | L82 (=Q40) |
| NO remanente, N_r indicado | 1.06 | N82 |
| NOₓ original | 103.47 | M82 (=Q61) |
| NOₓ remanente | 99.81 | O82 |
| NO₂ indicado tras GPT | 98.75 | P82 |
| Blanco NO₂ del bloque cero | 1.09 | I82 |

::: notes
Fuente directa: FO-AM-132-02 Verificación Aire automático Dioxido de nitrogeno (NO2) - 1D1F3L0U.xlsx, «1. LIN, CURV DE CAL Y SENSI» filas 79–82. «Original» y «remanente» son las etiquetas del archivo; las originales enlazan a lecturas del analizador, no a un certificado de concentración generada. O82−N82=99.81−1.06=98.75=P82. Hay 10 repeticiones por nivel y 3 bloques GPT: 82–91, 190–199, 298–307. No se han modificado fórmulas ni datos del cliente.
:::

## NO₂ · Paso 1: reconstruir la operación del cliente

Con los datos anteriores:

1. Disminución indicada de NO: $102.84-1.06=$ **101.78 ppb**.
2. Respuesta calculada por el formato: $Q82=102.84-1.06+1.09=$ **102.87 ppb**.
3. Pérdida indicada del canal NOₓ: $103.47-99.81=$ **3.66 ppb**.
4. Cantidad «CONV» del formato: $R82=102.87-3.66=$ **99.21 ppb**.

**No confundir** 101.78 (disminución NO), 102.87 («OUT») y 99.21 («CONV»).

::: notes
Fuente: NO2 hoja1 Q82=L82−N82+I82; R82=Q82−(M82−O82). Los resultados calculados reproducen el formato; no validan por sí solos la asignación de referencia GPT ni el significado metrológico de OUT/CONV. G=101.78 es una reconstrucción a partir de indicaciones. El ejemplo de incertidumbre siguiente requiere asumir lecturas corregidas/trazables y una base de caudal común, aspectos que el libro no demuestra.
:::

## NO₂ · Paso 2: ¿el montaje está bien documentado?

- El remanente es **$100\times1.06/102.84=1.03$ %** del NO inicial: titulación muy profunda.
- E04 recomienda un exceso holgado: 450 ppb de NO y 160 ppb GPT → **$450-160=290$ ppb** remanentes.
- Faltan en el bloque: caudales GPT, O₃ asignado, residencia, impureza y certificados de las lecturas de NO.
- Por eso no se puede declarar una **u(X_NO₂) final** sólo con estas celdas.

::: notes
Fuentes: NO2 hoja1 L82/N82 y exploración de sus seis hojas; M6 advertencia D4; E04, rediseño y lista de registros. El libro sí dispone de GPT/eficiencia, pero no de evidencia suficiente para cerrar su presupuesto. E04 exige en su práctica NO residual >250 ppb y >20% del inicial; son controles de ese diseño, no un nuevo límite universal atribuido a EN. El remanente tan bajo puede amplificar problemas de mezcla, O3 en exceso y reacción incompleta; no se afirma cuál ocurrió.
:::

## NO₂ · Paso 3: u(N₀), ejemplo condicionado

Usamos el cilindro **51.3 ppm = 51300 ppb**, U = **1 %**, y $N_0=102.84$ ppb como valor de trabajo:

1. $f=102.84/51300=0.002004678$; $1-f=0.997995322$.
2. Cilindro estándar: $1/100/2=0.005$.
3. Gas: $0.997995322\times0.42/100/2=0.002095790$.
4. Aire: $0.997995322\times0.54/100/2=0.002694587$.
5. $u_{rel}^2=0.005^2+0.002095790^2+0.002694587^2=0.00003665314$.
6. Raíz y concentración: $u(N_0)=102.84\times0.006054183=$ **0.62261 ppb**.

::: notes
Fuentes: NO2 hoja5 T13=51.3, T14=1%, T16/T17=0.54/0.42%, T19=2; hoja1 L82=102.84. Certificado de NO 080822CA-5, hoja1 AD23. Supuesto: N0 es una concentración de mezcla asignada y corregida independiente, no sólo la indicación enlazada por L82; se utiliza su valor numérico para demostrar el modelo. k_cil=2, U_MFC relativas, independencia y ausencia de términos adicionales son provisionales. No se ha observado el caudal real. Es un ejemplo condicionado, no incertidumbre validada de L82.
:::

## NO₂ · Paso 4: propagar la diferencia

**Entradas didácticas que faltan en el archivo:** $u(N_r)=0.20$ ppb y covarianza = 0. No representan certificados del cliente.

1. Referencia reconstruida: $G=102.84-1.06=101.78$ ppb.
2. Varianza: $u^2(G)=0.622612^2+0.20^2-0=0.4276460$ ppb².
3. Raíz: $u(G)=\sqrt{0.4276460}=$ **0.65395 ppb**.
4. Relativa: $100\times0.653946/101.78=$ **0.64251 %**.

Aquí se toma $I_{mezcla}=0$ **sólo para ilustrar**. La incertidumbre de impureza y de condiciones GPT sigue pendiente.

::: notes
Fuentes: cálculo independiente con NO2 hoja1 L82/N82; u(N0) del paso anterior. u(Nr)=0.20 ppb, cov=0 e I_mezcla=0 son supuestos pedagógicos explícitos; no son datos del cliente ni prueba de impureza nula. u²(G)=0.4276459871 ppb². No equivale al presupuesto completo de X_NO2. Si N0/Nr se miden con el mismo canal, separar escala común y ruido y estimar covarianza; el supuesto cero es sólo demostrativo. En la ruta O3 se reemplaza esta asignación por u(O), no se suma de nuevo como si fuera independiente.
:::

## NO₂ · Convertidor: otra parte de la cadena

El detector mide NO; el convertidor transforma una fracción $\eta$ del NO₂ en NO:

$$D_{can}=NO_x-NO\qquad Y=\frac{D_{can}}{\eta}$$

- $Y$ es NO₂ del **analizador**, no el NO₂ generado $G$.
- Sólo se divide entre $\eta$ si el firmware **no lo corrigió ya**.
- Eficiencia no es incertidumbre: **$1-\eta$ no es $u(\eta)$**.
- Un ensayo GPT permite ajustar respuesta frente a referencia; la pendiente estima $\eta$ sólo si el modelo y la trazabilidad son adecuados.

::: notes
Fuentes: M6, SOL_M6 §§1–4; handout_no_nox §§2–4; E04. Para datos corregidos de blanco/impureza, ajustar R=b+ηG. Selectividad frente a otras especies NOy y estabilidad son efectos distintos de eficiencia. D_can es el diferencial; no es el determinante D del ajuste GUM.
:::

## Convertidor del cliente · Datos para la pendiente

| Nivel nominal (ppb) | «OUT», V100:V104 (ppb) | «CONV», Y100:Y104 (ppb) |
|---:|---:|---:|
| 0 | 2.342 | 1.454 |
| 100 | 105.013 | 99.905 |
| 200 | 204.304 | 198.925 |
| 300 | 305.958 | 299.903 |
| 400 | 407.237 | 401.892 |

::: notes
Fuente directa: NO2 hoja1 V100:V104 y Y100:Y104, fórmulas hacia medias fila92; Y105=SLOPE(Y100:Y104,V100:V104). Advertencia: Y100 enlaza I92=1.454, no K92=3.157, aunque en los niveles siguientes se enlaza R92/Y92/AF92/AM92 («CONV»). Se reproduce el resultado del archivo sin corregir ese criterio de cero. OUT combina lecturas originales, remanentes y blanco: no se demuestra una referencia independiente del analizador. Por tanto la pendiente siguiente es diagnóstica, no un certificado de eficiencia trazable.
:::

## Convertidor · Paso 1: reproducir la pendiente

Con los cinco pares de la tabla, tratados como un ajuste OLS:

1. Medias: $\bar x=204.9708$; $\bar y=200.4158$ ppb.
2. Sumas centradas: $S_{xx}=102160.4672$; $S_{xy}=101161.9824$ ppb².
3. Pendiente: $\eta=S_{xy}/S_{xx}=101161.9824/102160.4672=$ **0.9902263**.
4. Intercepto: $b_{GPT}=200.4158-0.9902263\times204.9708=$ **−2.55168 ppb**.

Coincide con **Y105 = 0.9902263**; eso no demuestra por sí solo conformidad del convertidor.

::: notes
Fuente: NO2 hoja1 V100:V104/Y100:Y105 y recálculo independiente. Sxx=Σ(x−x̄)²; Sxy=Σ(x−x̄)(y−ȳ). El intercepto y la construcción del cero requieren revisión. OLS supone eje x sin incertidumbre dominante, igual varianza y errores independientes, no comprobados aquí. Las fuentes compartidas OUT/CONV pueden sesgar la interpretación de la pendiente como eficiencia. EN 14211 exige capacidad ≥0.98 según E04; comparar el número no valida el montaje ni la decisión sin procedimiento y trazabilidad.
:::

## Convertidor · Paso 2: estimar u(η), no 1−η

Ejercicio OLS condicionado sobre esas cinco medias:

1. Residuos: **1.68657, −1.52996, −0.83052, −0.51298, 1.18689** ppb.
2. Cuadrados sumados: $\sum e_i^2=7.546892$ ppb².
3. Varianza residual: $7.546892/(5-2)=2.515631$ ppb²; raíz: $s_{GPT}=1.586074$ ppb.
4. Error estándar de pendiente: $1.586074/\sqrt{102160.4672}=$ **0.00496229**.
5. Si asignación GPT aporta **0.0040** (supuesto), $u^2(\eta)=0.00496229^2+0.0040^2=0.00004062431$; raíz: **0.00637372**.

::: notes
Fuentes: NO2 hoja1 tabla de cinco medias, cálculo independiente; E04 separa error estándar de pendiente y asignación GPT. 0.0040 se toma como supuesto pedagógico inspirado en E04, no como certificado ni evidencia del cliente. Sólo puede sumarse si representa una fuente independiente no contenida ya en los residuos; con OUT/CONV compartidos, esta simplificación no está demostrada. Este u(η) es un ejemplo numérico, no la incertidumbre validada de Y105. No sustituye ajuste con incertidumbre en ambos ejes, réplicas y ensayos entre días.
:::

## NO₂ · Paso 5: efecto de η en el resultado

Ejemplo con blanco restado y **sin corrección previa de firmware**:

1. Diferencial: $D_{can}=(99.81-1.06)-1.09=97.66$ ppb.
2. Corrección: $Y=97.66/0.9902263=$ **98.62392 ppb**.
3. Sensibilidades: $1/\eta=1.009870$; $-D_{can}/\eta^2=-99.59735$ ppb.
4. Con $u(NO_x)=0.30$, $u(NO)=0.20$ ppb y cov = 0 (supuestos): $u_{can}^2=(0.30^2+0.20^2)/0.9902263^2=0.1325789$ ppb².
5. Convertidor: $u_{\eta,Y}^2=(99.59735\times0.00637372)^2=0.4029782$ ppb².
6. Suma y raíz: $u(Y)=\sqrt{0.1325789+0.4029782}=$ **0.73182 ppb**.

::: notes
Fuentes: NO2 hoja1 O82/N82/P82/I82 y pendiente Y105; u(η) condicionado de la diapositiva anterior. u(NO_x)=0.30 y u(NO)=0.20 ppb son entradas didácticas, no certificados del cliente. Aquí 0.30 incluye, por supuesto, incertidumbre del canal NOx y del blanco restado; se asumen independientes del canal NO y de η para ilustrar. Cifras sin redondear en script; puede haber variación de última cifra en la operación mostrada. Fórmula completa: u²(Y)=[u²(NO_x)+u²(NO)−2cov(NO_x,NO)]/η²+(D_can/η²)²u²(η), si η es independiente; si comparte fuentes añadir términos cruzados. No sumar 0.65395 del patrón a este valor sin un modelo de calibración y sus correlaciones; tampoco añadir u_EC EN para el mismo convertidor. No es un presupuesto final del cliente ni un cálculo de NO2 de la hoja APOA O3.
:::

## Mismos métodos de curva · Norma según el gas

| Gas | Norma EN de referencia | Nivel l_h para este material |
|---|---|---|
| O₃ | EN 14625 | 120 ppb, ejemplo horario |
| SO₂ | EN 14212 | Editable; no se asigna 120 ppb por analogía |
| CO | EN 14626 | Editable; conservar unidad ppm |
| NO / NO₂ | EN 14211 | 104 ppb, ejemplo horario NO₂ |

::: notes
Fuentes: EN 14625 E.11 y material de curso O3; handout_no_nox, final de §8, EN 14211:2012 Anexo A y E.11: diseño ≥6 niveles con cero, ≥5 repeticiones, criterio y fórmula equivalentes al caso O3. l_h=104 nmol/mol de ejemplos NO2 informativos no se asigna automáticamente al canal NO. No se localizó un l_h específico SO2/CO en el material consultado: debe seleccionarse de la edición normativa/procedimiento aplicable y documentarse. Los cálculos OLS GUM H.3 y u_l,lh=(r_max/100)·l_h/√3 conservan su forma, pero u(X), unidad, diseño y aplicabilidad se verifican para cada gas. El libro APOA conserva EN14625 y 120 ppb; selector de patrón no transforma sus datos ni su norma en los de otro gas.
:::

## Atención 1 · Sesgo de los MFC no es U

- Verificación Ambientalia: errores alta **+0.76 a +1.50 % FE**; baja **+0.34 a +2.68 % FE**. Están **separados** de U = 0.54 % y 0.42 %.
- Si no se corrigieron los caudales, el sesgo se transmite a X. **El archivo no prueba si se corrigieron.**
- Opción preferida: corregir cada caudal con signo y propagar la incertidumbre de la corrección.
- Opción didáctica: usar un límite residual ±sesgo y **u = sesgo/√3**; no corregir y contabilizar el mismo efecto otra vez.

::: notes
Fuentes: O3 xl/media/image10.png e image11.png, CAL_9197_6103_2402313. %FE no es %lectura: e_rel(%)=e_FE(%)·Q_FE/Q_trabajo. Ejemplo baja a lectura19.98 mL/min: diferencia+0.87 mL/min; 100·0.87/19.98=4.354% de lectura, no0.87%. Confirmar convención de signo: la imagen registra referencia−lectura. Si Q_real≈Q_ind·(1+δ), cambio relativo X≈(1−f)(δ_g−δ_a). Un sesgo conocido debe corregirse cuando sea posible (GUM); tratarlo como rectangular exige justificar que sólo se conoce un límite residual simétrico. En el libro, los sesgos opcionales se ingresan como % del caudal de trabajo, por defecto 0 significa no evaluado, no prueba de ausencia.
:::

## Atención 2 · O₃: ¿se están sumando dos veces?

La hoja del cliente combina **fotómetro + MFC aire + MFC gas**.

- **Si** el 6103 regula y asigna O₃ mediante su fotómetro, los caudales no definen X mediante el modelo del cilindro.
- Sumarlos de nuevo podría **contar dos veces** efectos incluidos en la asignación fotométrica.
- **Pendiente:** comprobar en el manual del 6103 la arquitectura, el modo usado y el alcance del certificado.

No se afirma que el doble conteo esté demostrado.

::: notes
Fuente: O3 hoja5 resumen TipoB y F79; hipótesis de arquitectura de medida que requiere manual y procedimiento. Considerar dilución posterior al fotómetro, estabilidad o variaciones de flujo sólo si afectan al mensurando y no están incluidas. El selector del libro alterna modelos; no suma automáticamente certificado fotométrico y dilución de cilindro. Para APOA queda Fotómetro (O₃).
:::

## Atención 3 · Verificar k antes de dividir

- La conversión **porcentaje expandido → fracción estándar** es **U(%) / (100·k)**.
- **/200 sólo vale con k = 2**; la celda global de la hoja no certifica la cobertura del cilindro.
- Las imágenes de MFC sí dicen **k = 2**; todavía hay que confirmar la **base del porcentaje** y su aplicabilidad al dilutor usado.
- En el fotómetro: $U_{exp}(X)/k$ da ppb; para relativa se divide después entre X, no entre 100.

::: notes
Fuentes: GUM 6.2 y certificados/entradas inspeccionados. SO2/CO hoja5 T18 y NO2 T19 usan k=2 global; solicitar certificados de cilindros para validarlo individualmente. Imágenes O3 Ambientalia son del Environics6103; CO y NO2 identifican Sabio4010M: no trasladar su evidencia de calibración sin comprobar equipo, vigencia y alcance. En NO2 T15 enlaza J99 (estándar relativa en%), luego T118 divide/200: allí el enlace sí permite demostrar doble conversión, a diferencia del origen incierto de T13 O3 que se conserva con su redacción prudente.
:::

# Las 3 curvas del cliente

## Identificación de las 3 curvas

| Curva | Analista | Fecha | Filas de datos |
|---|---|---|---|
| 1 | Sofia Forero | 2024-02-21 | 41–50 |
| 2 | Maycol Vasquez | 2024-02-22 | 78–87 |
| 3 | Maycol Vasquez | 2024-02-23 | 115–124 |

::: notes
HORIBA APOA-370, serie 1FXNS3SH. Cada curva contiene 50 parejas: 5 niveles × 10 repeticiones. Fuente: hoja «1. LIN, CURV DE CAL Y SENSI». Códigos de analista en U33/U70/U107, nombres en I23/T23; fechas U34/U71/U108 (seriales Excel 45343/45344/45345). X: D/F/H/J/L; y: E/G/I/K/M. Medias: filas 51/88/125. Se verificaron los 150 pares originales; no se excluyó ningún dato.
:::

## Las 3 curvas · Comparación a 120 ppb

| Magnitud (unidad) | Curva 1 | Curva 2 | Curva 3 |
|----------------------------------------|------------------:|------------------:|------------------:|
| A (ppb) | 0.7498 | 0.6847 | 0.0924 |
| B (—) | 0.996232 | 0.998627 | 1.001599 |
| s (ppb) | 0.8943 | 0.5308 | 0.4536 |
| u_c[b(120)] (ppb) | 0.1458 | 0.0864 | 0.0738 |
| r_max (%) | 0.4241 | 0.5083 | 0.1824 |
| u_l,lh (ppb) | 0.2938 | 0.3522 | 0.1263 |

::: notes
Fuente: recálculo independiente OLS no ponderado de las 50 parejas por curva, GUM H.3 con t₀ = X̄ y EN 14625 E.11 con l_h = 120 ppb. r_max se obtiene de los residuos relativos de las medias de nivel respecto de esa misma recta. Todas las incertidumbres de la tabla son estándar. El patrón es común: U_exp(120) = 1.158944 ppb y u(X) = 0.579472 ppb. La hoja calcula sus A/B sobre cinco medias: pequeñas diferencias respecto al ajuste individual son esperables y no son errores de lectura.
:::

## Las 3 curvas · Conclusiones verificadas

- **Curva 1: mayor s** (0.8943 ppb) y mayor incertidumbre GUM. Lecturas del nivel 100: 100–104 ppb.
- **Curva 2: mayor r_max** (0.5083 %, nivel 100), aunque s es menor. GUM y EN no ordenan igual.
- **Curva 3: menores s y r_max**; peor nivel relativo: 300.
- **Ninguna supera 4 %**. Sólo 5 niveles: no acredita conformidad EN.
- **Revisar igual varianza OLS**, sobre todo en curva 1. No se eliminaron puntos.

::: notes
Fuente: hoja «1. LIN, CURV DE CAL Y SENSI», filas 41–50/78–87/115–124, y recálculo independiente. Curva 1: desviaciones estándar muestrales por nivel 0.65554, 1.37947, 0.10731, 0.26209 y 0.36186 ppb; por eso no se afirma homocedasticidad demostrada. Curvas 2 y 3: mayor dispersión de y en nivel 400, con desviaciones estándar muestrales 0.53562 y 0.41521 ppb. Mayores residuos individuales absolutos: 2.06122 ppb (M49), 2.06500 ppb (G82), 1.35790 ppb (M124). No bastan por sí solos para declarar valores atípicos ni diferencias estadísticamente significativas entre días o analistas. EN 14625:2012, Anexo A (diseño ≥ 6 niveles); aquí se ilustra el cálculo sobre el diseño disponible.
:::

# Comparación y decisiones

## Resultados lado a lado (u en ppb a 120)

| Contribución | Curva 1 | Curva 2 | Curva 3 |
|---|---:|---:|---:|
| GUM H.3: recta | 0.1458 | 0.0864 | 0.0738 |
| EN: falta de ajuste | 0.2938 | 0.3522 | 0.1263 |
| Patrón O₃: fotómetro | 0.5795 | 0.5795 | 0.5795 |

::: notes
Incertidumbres estándar en ppb, evaluadas a 120 ppb. La curva 1 es el ejemplo desarrollado paso a paso. Fuente: datos y polinomio del libro del cliente, recálculo independiente. GUM usa la dispersión de todos los puntos (s); EN, el peor nivel (r_max); el patrón, U_exp(120)/2 = 0.579472 ppb. GUM y EN no se suman automáticamente como contribuciones independientes: son evaluaciones alternativas de la curva según el modelo y el uso. El patrón es otro efecto y se considera aparte, evitando contabilizarlo dos veces. En las tres curvas es la mayor de estas tres contribuciones; esto no equivale a un presupuesto completo del analizador.
:::

## ¿Cuál uso?

- **Corrijo lecturas con la recta** (y = A + B X) → **Método 1, GUM H.3**
- **Armo el presupuesto según EN 14625** → **Método 2, $u_{l,lh}$**
- **No los sume**: miden la misma cosa (la curva) de dos maneras
- **Siempre aparte:** la incertidumbre del patrón **según el gas**, sin duplicar fuentes
- **Antes de todo:** grafique los residuos

# Paso a paso en Excel

## El libro del ejercicio

Archivo `ejercicio_curva_calibracion_APOA370.xlsx` (misma carpeta que esta presentación). Todo está hecho con fórmulas:

- **Datos:** las 50 mediciones de las 3 curvas. En `C4` se elige la curva y en `C6` la concentración $t$
- **Recta:** Paso 0, fila por fila, con las sumas que dan $A$ y $B$
- **M1_GUM:** Método 1 paso a paso, con $t_0 = \bar X$ y $t_0 = 0$ lado a lado
- **M2_EN:** Método 2, con la tabla de promedios y residuos por nivel
- **Patrón:** selector **Fotómetro (O₃)** / **Cilindro + dilución**; calcula $u(X)$ según el tipo elegido. Para el APOA queda seleccionado **Fotómetro (O₃)**.
- **Resumen:** toma $u(X)$ del modo seleccionado y muestra las tres contribuciones.

::: notes
El selector no cambia gas, unidad, mediciones ni norma de la curva APOA: la rama cilindro es una demostración del modelo de patrón. Cambiar sus entradas documentadas si se estudia otro gas. Sesgos opcionales en % del caudal de trabajo; por defecto 0 no demuestra ausencia. El libro no implementa GPT/convertidor NO2. Las diapositivas siguientes muestran cómo armar el caso O3 desde cero con funciones Excel2007.
:::

## Excel · Paso 1: preparar los datos

Cree una hoja nueva `CURVA` y ponga las 50 parejas en dos columnas:

- `A1` escriba **X** y `B1` escriba **Y**
- En `A2` enlace `='1. LIN, CURV DE CAL Y SENSI'!D41` y en `B2` enlace `='1. LIN, CURV DE CAL Y SENSI'!E41`; copie hasta la fila 11.
- Para el nivel 100, enlace **F41/G41** en A12/B12; copie diez filas.
- Repita para 200, 300 y 400 con **H/I, J/K y L/M**; cada bloque tiene diez parejas.
- Al terminar, A2:B51 contiene las **50 observaciones**, no sólo las cinco medias.

Compatible con **Excel 2007** y posteriores; no requiere funciones de matrices dinámicas.

::: notes
Fuentes: archivo O3, hoja «1. LIN, CURV DE CAL Y SENSI», filas 41–50. Conserve la fuente de cada dato copiado. Las fórmulas de las diapositivas siguientes usan ";" como separador (configuración regional en español); el generador XLSX usa nombres en inglés y coma conforme a OOXML.
:::

## Excel · Paso 2a: ajustar la recta

| Celda | Qué es | Fórmula | Resultado |
|----------|----------------|----------------------------------------------------|----------------------:|
| E2 | n | `=CONTAR(A2:A51)` | 50 |
| E3 | B | `=PENDIENTE(B2:B51;A2:A51)` | 0.996232 |
| E4 | A | `=INTERSECCION.EJE(B2:B51;A2:A51)` | 0.7498 |

::: notes
A es el intercepto y B la pendiente. Fórmulas y resultados para las 50 observaciones de la curva 1.
:::

## Excel · Paso 2b: dispersión y centrado

| Celda | Qué es | Fórmula | Resultado |
|----------|----------------|----------------------------------------------------|----------------------:|
| E5 | s | `=ERROR.TIPICO.XY(B2:B51;A2:A51)` | 0.8943 |
| E6 | X̄ | `=PROMEDIO(A2:A51)` | 201.4104 |
| E7 | Σ(Xᵢ − X̄)² | `=DESVIA2(A2:A51)` | 1 008 795.76 |

::: notes
Para graficar residuos: en C2 escriba =B2-($E$4+$E$3*A2) y copie hasta C51; luego un gráfico de dispersión de C contra A. Comprobación: =SUMA.CUADRADOS(C2:C51)/(E2-2) debe dar E5^2 = 0.79977.
:::

## Excel · Paso 3: Método 1, GUM H.3

| Celda | Qué es | Fórmula | Resultado |
|----------|----------------|----------------------------------------------------|----------------------:|
| E8 | u(y₁) en X̄ | `=E5/RAIZ(E2)` | 0.12647 |
| E9 | u(y₂) | `=E5/RAIZ(E7)` | 0.00089039 |
| E10 | t (ppb) | `120` | 120 |
| E11 | u_c[b(t)] | `=RAIZ(E8^2+(E10-E6)^2*E9^2)` | **0.1458** |

::: notes
Cambie E10 para ver la incertidumbre en otro punto: 100 → 0.155; 200 → 0.126; 400 → 0.217 ppb. No hace falta calcular D ni r: al centrar en X̄, D se cancela y r = 0.
:::

## Excel · Paso 4a: traer las medias

| Col. | Qué es | Fórmula en fila 3 |
|----------|--------------------|----------------------------------------------------------------------|
| I | X̄_c | `='1. LIN, CURV DE CAL Y SENSI'!F51` |
| J | ȳ_c | `='1. LIN, CURV DE CAL Y SENSI'!G51` |

::: notes
Prepare H2:L6, una fila por nivel. La fila 3 corresponde al nivel 100 ppb. Fila 2 = cero (D51, E51). Filas 4 a 6: niveles 200, 300 y 400 con H51/I51, J51/K51 y L51/M51. Se importan las medias del cliente, previamente contrastadas contra las diez réplicas.
:::

## Excel · Paso 4b: calcular los residuos

| Col. | Qué es | Fórmula en fila 3 |
|----------|--------------------|----------------------------------------------------------------------|
| H | Nivel | `100` |
| K | r_c | `=J3-($E$4+$E$3*I3)` |
| L | r_c,rel (%) | `=100*K3/I3` |

::: notes
Copie K y L para los niveles no nulos. En la fila 2, nivel cero, calcule K2 pero deje L2 vacía. Resultados de L3:L6: −0.424, +0.245, +0.107, −0.095 %.
:::

## Excel · Paso 5a: falta de ajuste

| Celda | Qué es | Fórmula | Resultado |
|----------|----------------|----------------------------------------------------|----------------------:|
| E13 | r_max (%) | `=MAX(MAX(L3:L6);-MIN(L3:L6))` | 0.424 |
| E14 | ≤ 4 % | `=SI(E13<=4;"SÍ";"NO")` | SÍ |
| E15 | u_l,lh | `=E13/100*E10/RAIZ(3)` | **0.294** |

::: notes
E13 toma el mayor valor sin signo sin usar fórmulas matriciales. E14 sólo evalúa el límite numérico: no acredita conformidad del ensayo EN, que requiere al menos seis niveles. E15 usa E10 como l_h (120 ppb).
:::

## Excel · Paso 5b: certificado a 120 ppb

| Celda | Qué es | Fórmula | Resultado |
|----------|----------------|----------------------------------------------------|----------------------:|
| E17 | U_exp (ppb) | `=1.3E-8*E10^3-5.8E-6*E10^2+5E-3*E10+0.62` | 1.159 |
| E18 | u(X) (ppb) | `=E17/2` | **0.579** |

::: notes
E17 es la fórmula de 5. INCERTIDUMBRE!F79, pero en la concentración del resultado (E10 = 120 ppb) y no en el punto fijo de 80 ppb. U_exp(120) = 1.158944 ppb; u(X) = 0.579472 ppb.
:::

## Errores frecuentes

| Error | Corrección |
|---|---|
| "R² = 0.99999, no hay incertidumbre" | R² no mide incertidumbre |
| Errores típicos de Excel sin r | Centrar en X̄ o incluir r |
| Usar 4 % como r_max | Usar el r_max observado |
| Calcular % en el nivel cero | Revisar el cero en ppb |
| Dividir dos veces entre k | Expandida ÷ k una sola vez |
| Sumar GUM + EN | Elegir uno según el uso |

# Anexo · Tabla de cálculo completa (curva 1)

## Anexo · Cómo leer la tabla

Cada fila es una medición $i$ de la curva 1, con $\bar X = 201.4104$, $\bar y = 201.4012$, $A = 0.7498$ y $B = 0.996232$:

- $(X_i-\bar X)^2$ y $(X_i-\bar X)(y_i-\bar y)$ → Paso 0, Cálculo 3 (pendiente $B$)
- $\hat y_i = A + B X_i$ → lo que dice la recta
- $e_i = y_i - \hat y_i$ y $e_i^2$ → Método 1, Paso 1b ($s$)

La última fila de cada tabla suma el nivel; los cinco niveles dan los totales de las diapositivas.

## Anexo · Nivel 0 ppb (filas 41–50, columnas D y E)

| i | Xᵢ | yᵢ | (Xᵢ−X̄)² | (Xᵢ−X̄)(yᵢ−ȳ) | ŷᵢ | eᵢ | eᵢ² |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0.00 | −0.50 | 40 566.15 | 40 665.00 | 0.750 | −1.250 | 1.562 |
| 2 | 0.00 | 1.00 | 40 566.15 | 40 362.89 | 0.750 | 0.250 | 0.063 |
| 3 | 0.00 | 1.10 | 40 566.15 | 40 342.74 | 0.750 | 0.350 | 0.123 |
| 4 | 0.00 | 1.07 | 40 566.15 | 40 348.79 | 0.750 | 0.320 | 0.103 |
| 5 | 0.00 | 1.03 | 40 566.15 | 40 356.84 | 0.750 | 0.280 | 0.079 |
| 6 | 0.00 | −0.50 | 40 566.15 | 40 665.00 | 0.750 | −1.250 | 1.562 |
| 7 | 0.00 | 1.01 | 40 566.15 | 40 360.87 | 0.750 | 0.260 | 0.068 |
| 8 | 0.00 | 1.10 | 40 566.15 | 40 342.74 | 0.750 | 0.350 | 0.123 |
| 9 | 0.00 | 1.08 | 40 566.15 | 40 346.77 | 0.750 | 0.330 | 0.109 |
| 10 | 0.00 | 1.03 | 40 566.15 | 40 356.84 | 0.750 | 0.280 | 0.079 |
| **Σ** | | | **405 661.49** | **404 148.50** | | | **3.868** |

## Anexo · Nivel 100 ppb (filas 41–50, columnas F y G)

| i | Xᵢ | yᵢ | (Xᵢ−X̄)² | (Xᵢ−X̄)(yᵢ−ȳ) | ŷᵢ | eᵢ | eᵢ² |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 11 | 101.35 | 100.10 | 10 012.08 | 10 136.24 | 101.718 | −1.618 | 2.617 |
| 12 | 100.98 | 100.30 | 10 086.27 | 10 153.63 | 101.349 | −1.049 | 1.101 |
| 13 | 101.13 | 100.51 | 10 056.16 | 10 117.41 | 101.499 | −0.989 | 0.978 |
| 14 | 101.69 | 102.42 | 9 944.16 | 9 870.44 | 102.057 | 0.363 | 0.132 |
| 15 | 101.54 | 100.00 | 9 974.10 | 10 126.98 | 101.907 | −1.907 | 3.637 |
| 16 | 101.20 | 100.35 | 10 042.12 | 10 126.38 | 101.568 | −1.218 | 1.485 |
| 17 | 100.98 | 100.52 | 10 086.27 | 10 131.54 | 101.349 | −0.829 | 0.688 |
| 18 | 101.10 | 102.43 | 10 062.18 | 9 927.84 | 101.469 | 0.961 | 0.924 |
| 19 | 101.80 | 104.00 | 9 922.23 | 9 702.17 | 102.166 | 1.834 | 3.363 |
| 20 | 101.80 | 102.32 | 9 922.23 | 9 869.52 | 102.166 | 0.154 | 0.024 |
| **Σ** | | | **100 107.79** | **100 162.16** | | | **14.948** |

## Anexo · Nivel 200 ppb (filas 41–50, columnas H y I)

| i | Xᵢ | yᵢ | (Xᵢ−X̄)² | (Xᵢ−X̄)(yᵢ−ȳ) | ŷᵢ | eᵢ | eᵢ² |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 21 | 201.90 | 202.10 | 0.24 | 0.34 | 201.889 | 0.211 | 0.045 |
| 22 | 201.40 | 202.01 | 0.00 | −0.01 | 201.391 | 0.619 | 0.383 |
| 23 | 201.45 | 202.05 | 0.00 | 0.03 | 201.441 | 0.609 | 0.371 |
| 24 | 201.72 | 202.00 | 0.10 | 0.19 | 201.710 | 0.290 | 0.084 |
| 25 | 201.60 | 201.97 | 0.04 | 0.11 | 201.590 | 0.380 | 0.144 |
| 26 | 201.43 | 202.00 | 0.00 | 0.01 | 201.421 | 0.579 | 0.336 |
| 27 | 201.69 | 202.01 | 0.08 | 0.17 | 201.680 | 0.330 | 0.109 |
| 28 | 201.36 | 202.06 | 0.00 | −0.03 | 201.351 | 0.709 | 0.503 |
| 29 | 201.71 | 202.00 | 0.09 | 0.18 | 201.700 | 0.300 | 0.090 |
| 30 | 201.43 | 202.34 | 0.00 | 0.02 | 201.421 | 0.919 | 0.845 |
| **Σ** | | | **0.54** | **1.00** | | | **2.910** |

## Anexo · Nivel 300 ppb (filas 41–50, columnas J y K)

| i | Xᵢ | yᵢ | (Xᵢ−X̄)² | (Xᵢ−X̄)(yᵢ−ȳ) | ŷᵢ | eᵢ | eᵢ² |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 31 | 301.10 | 302.49 | 9 938.02 | 10 077.50 | 300.715 | 1.775 | 3.150 |
| 32 | 301.50 | 302.20 | 10 017.93 | 10 088.91 | 301.114 | 1.086 | 1.180 |
| 33 | 302.75 | 302.69 | 10 269.71 | 10 264.57 | 302.359 | 0.331 | 0.110 |
| 34 | 303.15 | 302.87 | 10 350.95 | 10 323.40 | 302.757 | 0.113 | 0.013 |
| 35 | 303.78 | 302.24 | 10 479.54 | 10 322.83 | 303.385 | −1.145 | 1.311 |
| 36 | 301.69 | 302.40 | 10 056.00 | 10 128.12 | 301.303 | 1.097 | 1.204 |
| 37 | 302.51 | 302.25 | 10 221.13 | 10 195.77 | 302.120 | 0.130 | 0.017 |
| 38 | 303.30 | 302.29 | 10 381.49 | 10 279.52 | 302.907 | −0.617 | 0.381 |
| 39 | 301.97 | 302.86 | 10 112.23 | 10 202.66 | 301.582 | 1.278 | 1.634 |
| 40 | 303.45 | 302.25 | 10 412.08 | 10 290.57 | 303.056 | −0.806 | 0.650 |
| **Σ** | | | **102 239.07** | **102 173.84** | | | **9.649** |

## Anexo · Nivel 400 ppb (filas 41–50, columnas L y M)

| i | Xᵢ | yᵢ | (Xᵢ−X̄)² | (Xᵢ−X̄)(yᵢ−ȳ) | ŷᵢ | eᵢ | eᵢ² |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 41 | 401.49 | 400.81 | 40 031.85 | 39 897.63 | 400.727 | 0.083 | 0.007 |
| 42 | 401.36 | 400.90 | 39 979.84 | 39 889.71 | 400.597 | 0.303 | 0.092 |
| 43 | 401.53 | 400.07 | 40 047.85 | 39 757.52 | 400.767 | −0.697 | 0.485 |
| 44 | 401.65 | 400.10 | 40 095.90 | 39 787.37 | 400.886 | −0.786 | 0.618 |
| 45 | 400.56 | 400.19 | 39 660.56 | 39 588.71 | 399.800 | 0.390 | 0.152 |
| 46 | 402.47 | 400.79 | 40 424.96 | 40 089.03 | 401.703 | −0.913 | 0.834 |
| 47 | 401.16 | 400.80 | 39 899.90 | 39 829.83 | 400.398 | 0.402 | 0.162 |
| 48 | 401.36 | 400.70 | 39 979.84 | 39 849.72 | 400.597 | 0.103 | 0.011 |
| 49 | 402.98 | 400.15 | 40 630.30 | 40 061.72 | 402.211 | −2.061 | 4.249 |
| 50 | 401.50 | 400.10 | 40 035.85 | 39 757.56 | 400.737 | −0.637 | 0.406 |
| **Σ** | | | **400 786.86** | **398 508.80** | | | **7.014** |
