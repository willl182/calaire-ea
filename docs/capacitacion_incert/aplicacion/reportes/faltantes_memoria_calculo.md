# Especificación: faltantes de la memoria de cálculo en los planes de incertidumbre

**Ámbito:** `plan_incertidumbre_O3.md`, `plan_incertidumbre_NO2.md`, `plan_incertidumbre_SO2.md` y `plan_incertidumbre_CO.md`, en esta misma carpeta.
**Uso:** instrucciones de trabajo para agentes que completen los planes. Este documento no se cita desde los planes. Cada plan debe poder leerse solo.
**Referencias de método (solo lectura):** `cursov2/modulos/soluciones/SOL_M5.md` §7 (curva GUM, Anexo H.3, y falta de ajuste EN, Anexo A) y `cursov2/handout/handout_no_nox.md` línea 142 (tabla de componentes EN, con `u_{l,lh}`). Dataset de validación: `cursov2/datasets/dataset_verificacion_multipunto.csv`.
**Convención de unidades:** 1 ppb ≡ 1 nmol/mol (O3, NO2, SO2). 1 ppm ≡ 1 µmol/mol (CO). En el texto del plan se escribe la unidad del método; al citar una celda se usa la unidad del libro.
**Personas:** solo "Analista 1/2" o "analista". No escribir nombres.

---

## 1. Propósito y alcance

Cada plan tiene hoy un presupuesto (§5) con aritmética y celdas que deben corregirse (§4), pero no muestra el cálculo paso a paso. Esta especificación pide dos cosas para cada gas:

- **(A) Memoria de cálculo.** Un paso a paso, con celdas de origen, fórmula, sustitución numérica y resultado, que reproduzca el presupuesto de §5.
- **(B) Uso de la curva de calibración** por los dos métodos del curso (GUM H.3 y falta de ajuste EN Anexo A). Hoy ningún plan la usa.

**Dónde va cada cosa.** Todo el contenido se integra en el propio plan, sin archivo aparte:

| Sección del plan | Qué se añade o cambia |
|---|---|
| §2 Mensurando y modelo | Subsección nueva **2.x "Curva de calibración: dos métodos"** con las definiciones del método y el alcance de cada término. |
| §4 Correcciones al Excel | Filas nuevas para las celdas que la memoria necesita (regresiones, residuos, referencias, eficiencias, cuando aplique). |
| §5 Presupuesto | La tabla actual se mantiene. Se añade la subsección **§5bis Memoria de cálculo** inmediatamente después, y se indica explícitamente **qué término de curva entra** (variante A o B; §4.B.5). El resultado adoptado debe aparecer en §5. |
| §6 Hoja de ruta | Pasos nuevos: confirmar k y ν_eff, validar el método de curva, y resolver las discrepancias de §3 de esta especificación (las que apliquen a ese gas). |
| §7 Ejercicio | Ejercicios nuevos sobre la memoria y la curva, con el mismo formato de criterio de logro. |

**Criterio general:** el lector de un plan debe poder reproducir §5 solo con el plan abierto y el libro de Excel. No se exige leer `SOL_M5.md` ni el handout para seguir los pasos. Esos archivos solo pueden citarse como referencia normativa en texto.

**Datos que se asumen (verificar antes de calcular).** La especificación supone 3 curvas × 5 niveles (cero incluido) × 10 lecturas por curva y nivel, es decir, 150 pares referencia/respuesta por gas. Ver la discrepancia D2 en §3.

---

## 2. Formato obligatorio de cada paso de la "Memoria de cálculo"

Cada paso de §5bis sigue esta plantilla, en este orden:

1. **Entradas:** lista de celdas o rangos del libro, con su valor leído (no solo la referencia). Ejemplo: `H1!L41:M50` (10 pares, span de la curva 1).
2. **Fórmula:** expresión matemática del paso, con símbolos definidos en el propio plan.
3. **Sustitución:** la misma fórmula con los números reemplazados, con los valores de la lista 1.
4. **Resultado intermedio:** el valor con unidad y número de decimales declarado.
5. **Fórmula Excel equivalente:** la fórmula que se pondría en la copia corregida del libro, referenciando las celdas de la lista 1.

Reglas:

- Las cifras se dan con 3 decimales como mínimo en los pasos intermedios y con el número de decimales del resultado final en §5.
- Si un paso no se puede ejecutar porque falta un dato, se escribe `PENDIENTE: <dato>` y no se inventa valor.
- Cada celda citada debe existir en el libro. Si no existe, se registra como discrepancia (§3).

---

## 3. Discrepancias verificadas en los planes (resolver antes de dar por cerrada la memoria)

Estas incoherencias aparecen al leer los cuatro planes. Cada una debe resolverse o declararse en el plan correspondiente.

| Id | Gas | Discrepancia | Acción requerida |
|---|---|---|---|
| D1 | O3 | El texto de origen menciona `H1!M41:M124` para las 30 lecturas. Ese rango contiene también filas intercaladas de otros bloques. Las 30 lecturas de span están en **`H1!L41:M50`, `L78:M87` y `L115:M124`** (así lo usa el propio plan en §5). | Usar solo los tres bloques de 10 filas. Anotarlo en §5bis. |
| D2 | O3 | El resumen habla de "5 niveles". La hoja de ruta (§6, paso 6) habla de niveles "0, 80, 100–400" (6 niveles). | Contar en H1 los niveles por curva antes de calcular. Registrar la estructura real y adaptar el número de niveles de la falta de ajuste. No inventar niveles. |
| D3 | O3 | Se cita k = t₀,₉₇₅(12) = 2,18 con ν_eff = 13,0. Con la regla de §A.8 (ν_eff truncado hacia abajo), k = t₀,₉₇₅(13) = 2,160. | Aplicar la regla y corregir k, o documentar que ν_eff < 13 con más decimales. |
| D4 | NO2 | Se cita k = 2,78 (= t de 4 grados) con ν_eff = 5,0. Con la regla de §A.8, k = t₀,₉₇₅(5) = 2,571. | Aplicar la regla y corregir, o documentar. El cuadre con §5 debe reflejar el k adoptado. |
| D5 | CO | k = 2 con ν_eff ≈ 1,2·10³. La t de 1 200 grados es 1,962. | Usar el valor de la tabla t (o declarar el redondeo a 2 como aproximación). |
| D6 | NO2 y O3/SO2/CO | Celdas de los caudales del calibrador. NO2 cita `T17` (gas) y `T16` (aire). SO2 y CO citan `T16` y `T15`. | Confirmar en H5 cuál celda es el caudal de gas y cuál el de aire. Usar la asignación confirmada y anotarla. |
| D7 | NO2 | La definición de η del plan (`η = NO2_CONV / NO2_OUT`, con `NO2_CONV = NO2_OUT − ΔNOx`) no se contrasta con EN 14211 en el propio plan. | Copiar la fórmula exacta de la hoja, verificarla contra EN 14211 (**verificar en la norma**) y documentar el signo y la definición. |
| D8 | Todos | Doble conteo posible entre s_r (repetibilidad) y s_E (dentro de día, de los errores E). Y entre s_d (variación entre días) y u(b̂) = √(u_ref² + s_m²/3). | Documentarlo en §5bis con la regla de §4.A.7. Nunca sumar la repetibilidad dos veces. |
| D9 | Todos | En §5 la tabla de presupuesto es la variante A. No hay ninguna variante con curva. | Añadir la variante B (§4.B) y declarar cuál se adopta. |
| D10 | O3, NO2 | Los planes tratan la fila de fotómetro (O3) o de la dilución (NO2) con U/2 o U/200 según la celda. Hay una división doble documentada en §4 de cada plan. | Usar u = U/k con un único k, sin divisiones adicionales. |

---

## 4. Bloques comunes a los cuatro gases

Cada bloque es una lista de verificación. Marcar `[x]` solo cuando el paso esté escrito en el plan con sus cuatro elementos (entradas, fórmula, sustitución, resultado) y la fórmula Excel.

### 4.A. Presupuesto actual (memoria de §5)

**A.1 Entradas de span (10 lecturas por curva, 3 curvas).**
- [ ] Verificar que los tres bloques de span están en las filas indicadas en §3 (D1) para ese gas.
- [ ] Para cada curva k = 1, 2, 3: columna de referencia X_kj y columna de respuesta I_kj, j = 1..10.

**A.2 Repetibilidad agrupada (s_r).**
- Para cada curva: s_k = desviación típica muestral de I_kj (ν_k = 9).
- Agrupación: s_r² = Σ_k (n_k − 1)·s_k² / Σ_k (n_k − 1), con ν = Σ(n_k − 1) = 27.
- Excel: `=SQRT((DEVSQ(I1)+DEVSQ(I2)+DEVSQ(I3))/27)`, con I1, I2, I3 los rangos de las tres curvas (suponiendo n = 10 en cada una).
- [ ] Escrito con entradas, sustitución y resultado. Comprobar que ν = 27.

**A.3 Error por lectura y variación entre días (s_d por ANOVA de un factor).**
- Error por lectura: E_kj = I_kj − X_kj (con signo, en la unidad del libro).
- Media diaria: Ē_k = (1/10)·Σ_j E_kj.
- Sesgo estimado: b̂ = (Ē_1 + Ē_2 + Ē_3)/3 (media de las tres medias diarias, porque cada día tiene 10 lecturas).
- s_E² (dentro de día, por lectura de E): s_E² = Σ_k Σ_j (E_kj − Ē_k)² / 27. Excel: `=(DEVSQ(E1)+DEVSQ(E2)+DEVSQ(E3))/27`.
- s_m = desviación típica de las tres medias diarias, ν = 2. Excel: `=STDEV.S(Ē1,Ē2,Ē3)`.
- s_d² = s_m² − s_E²/10. Si el resultado es negativo, se toma s_d = 0 y se declara en el plan (la varianza se estimó por debajo de cero).
- [ ] Escrito, incluido el signo de E (no valor absoluto) y la declaración del caso negativo.

**A.4 Incertidumbre estándar del valor de referencia (u_ref).**
- Regla: u_ref = U_ref / k_cert, con k_cert del certificado (si no se conoce, se declara como supuesto y se usa 2 para el cálculo y se marca como supuesto).
- Evaluar en el nivel de reporte X̄ (no en cada X_kj).
- Caso con calibrador y dilución dinámica: u_rel,ref = √[(U_cil/k)² + (c·U_g/k)² + (c·U_a/k)²], con c = 1 − X̄/C_cil. Esa c es la sensibilidad del caudal de gas (c) y del caudal de aire (−c) en X = C_cil·Q_g/(Q_g + Q_a). Luego u_ref = u_rel,ref · X̄.
- Caso fotómetro (O3): u_ref = U_fot(X̄)/k, con U_fot el polinomio del certificado evaluado en X̄ (se copia la fórmula de la celda del polinomio y se evalúa, no se lee el valor almacenado de la celda).
- Excel (dilución): `=X_bar*SQRT((Ucil/k)^2+((1-X_bar/Ccil)*Ug/k)^2+((1-X_bar/Ccil)*Ua/k)^2)`.
- [ ] Escrito con su fuente (certificado o celda) y su k.

**A.5 Resolución (u_q).**
- u_q = q / √12 (distribución rectangular de ancho q). Nunca q/√6 ni dividir por 400.
- q = resolución de la indicación en la unidad del libro (ver celda de resolución de cada plan).
- Excel: `=q/SQRT(12)`.
- [ ] Escrito.

**A.6 Sesgo y su incertidumbre.**
- C = I − b̂ + δ_r + δ_d + δ_q (el modelo del plan, c_i = 1).
- u²(b̂) = u_ref² + s_m²/3.
- Regla de decisión: si |b̂| > 2·u(b̂), se ajusta o corrige el analizador y se declara. Si no, se adopta corrección 0, se conserva u(b̂) y se declara que el sesgo no es significativo.
- [ ] Escrito con la razón |b̂|/u(b̂) y la decisión.

**A.7 Combinación (variante A).**
- u_c² = s_r² + s_d² + u(b̂)² + u_q².
- Dependencias a declarar en el plan (D8): s_E² contiene s_r²; s_m²/3 contiene s_d²/3. El plan debe dejar escrito que la suma s_d² + s_m²/3 se interpreta como incertidumbre de predicción para un día nuevo (variación del día) más incertidumbre de la media de tres días. Si el laboratorio no acepta esa interpretación, se usa la variante B.
- Excel: `=SQRT(sr^2+sd^2+ubias^2+uq^2)`.
- [ ] Escrito.

**A.8 Grados de libertad efectivos y k (Welch–Satterthwaite).**
- Términos (u_i, ν_i): s_r (27), s_d (2), u_ref (∞), s_m/√3 (2), u_q (∞).
- ν_eff = u_c⁴ / Σ(u_i⁴/ν_i). Los términos con ν = ∞ aportan 0 al denominador.
- Regla: ν_eff se trunca hacia abajo: ν_eff' = ⌊ν_eff⌋.
- k = t₀,₉₇₅(ν_eff') con la tabla t de dos colas al 95 %. Excel: `=T.INV.2T(0.05; INT(nu_eff))`.
- U = k·u_c.
- [ ] Escrito con ν_eff sin truncar (dos decimales), ν_eff', k y U.
- [ ] Comprobación: el k del plan coincide con T.INV.2T(0.05; ν_eff'). Si no coincide, ver D3, D4, D5.

**A.9 Cuadre con §5.**
- [ ] La memoria reproduce los valores de §5 del plan con la tolerancia de redondeo de 1 en el último dígito. Si no los reproduce, se escribe la discrepancia en §5bis y se corrige §5 o la memoria. No se deja un cuadre sin explicar.

### 4.B. Curva de calibración: dos métodos del curso

Los dos métodos responden a preguntas distintas. **No se suman como dos filas del mismo efecto.** El método GUM describe la incertidumbre del valor ajustado de la recta en un nivel. El método EN describe la falta de ajuste del modelo lineal entre niveles. Ambos usan los mismos datos, por lo que su solapamiento se controla por la regla de §4.B.5.

**Datos.** Todas las lecturas de las tres curvas, juntas: n pares (x_i = referencia de la lectura, y_i = respuesta). Con 5 niveles × 10 lecturas × 3 curvas, n = 150 (verificar, D2).

**B.1 Ajuste por mínimos cuadrados (OLS sin ponderar).**
- Modelo: y = a + b·X.
- Pendiente: b = Sxy/Sxx. Intercepto: a = ȳ − b·X̄.
- Sxx = Σ(X_i − X̄)². Sxy = Σ(X_i − X̄)(y_i − ȳ).
- Error estándar residual: s = √(Σ e_i²/(n−2)), con e_i = y_i − (a + b·X_i). Corresponde a s_res.
- Excel: `=SLOPE(y;x)`, `=INTERCEPT(y;x)`, `=STEYX(y;x)`, `=DEVSQ(x)`, `=AVERAGE(x)`.
- [ ] Escrito con n, X̄, ȳ, Sxx, a, b y s con la sustitución.

**B.2 Incertidumbres de los parámetros y su covarianza.**
- u(b) = s/√Sxx.
- u(a) = s·√(Σx_i²/(n·Sxx)). Excel: `=STEYX(y;x)*SQRT(SUMSQ(x)/(COUNT(x)*DEVSQ(x)))`.
- r(a,b) = −X̄·√n / √(Σx_i²). Excel: `=-AVERAGE(x)*SQRT(COUNT(x))/SQRT(SUMSQ(x))`.
- Comprobación: con X centrado, r = 0; el resultado final no cambia.
- [ ] Escrito con u(a), u(b), r(a,b).

**B.3 Incertidumbre de la respuesta ajustada en el nivel de reporte (u_c[y(t₀)]).**
- t₀ = nivel de reporte del plan (O3 400, NO2 400, SO2 400, CO 40, en la unidad del libro).
- Forma centrada (recomendada, sin covarianza): u²(y(t₀)) = s²·(1/n + (t₀ − X̄)²/Sxx).
- Forma equivalente con covarianza: u²(y(t₀)) = u²(a) + t₀²·u²(b) + 2·t₀·r(a,b)·u(a)·u(b).
- Excel (centrada): `=STEYX(y;x)*SQRT(1/COUNT(x)+(t0-AVERAGE(x))^2/DEVSQ(x))`.
- Comprobación obligatoria: ambas formas dan el mismo valor (diferencia < 1e-9).
- [ ] Escrito con las dos formas y la comprobación.

**B.4 Falta de ajuste (método EN, Anexo A, ecuación E.11).**
- Para cada nivel nominal c: ȳ_c = media de las respuestas del nivel; X̄_c = media de las referencias del nivel (las tres curvas juntas).
- Residuo del nivel: r_c = ȳ_c − (a + b·X̄_c), en la unidad del libro.
- Para c ≠ 0: r_c,rel = 100·r_c / X̄_c (%). **Nivel cero:** solo residuo absoluto r_0, no se divide por concentración; **no entra en r_max**.
- r_max = máximo de |r_c,rel| sobre los niveles c ≠ 0.
- u_l = (r_max/100)·t₀/√3 (en la unidad del libro). Es el término rectangular de E.11, con l_h = t₀.
- Excel por nivel: `=AVERAGEIFS(y;nivel;c)-(a+b*AVERAGEIFS(x;nivel;c))`, luego `=100*r_c/AVERAGEIFS(x;nivel;c)`. Columna de nivel con el valor nominal de cada lectura.
- Declaración obligatoria de desviación: EN Anexo A pide al menos 6 niveles (incluido cero) y 5 repeticiones por nivel. Con 5 niveles, la desviación debe declararse en el plan. Con 10 repeticiones por curva se cumple la cifra de repeticiones.
- [ ] Escrito con la tabla de residuos por nivel, r_max, u_l y la declaración de desviación.

**B.5 Qué término entra al presupuesto (regla propuesta; pendiente de aprobación por el responsable del plan).**
- **Variante A (la de §5 actual):** s_r, s_d, u(b̂), u_q (y u_ref). No usa la curva para el término de ajuste.
- **Variante B (curva):** u_c² = u²(y(t₀)) [B.3] + u_ref² + u_q². Aquí la curva ajustada incluye la repetibilidad y la variación entre días como residuos. **No se suman s_r, s_d ni u(b̂)**, porque ya están dentro de s y de u(y(t₀)).
- **Término de falta de ajuste:** en la variante B, el término de curva adoptado es `max(u(y(t₀)); u_l)`, es decir, el mayor de los dos, nunca la suma. Justificación: ambos describen el mismo error de modelo en t₀ y su solapamiento no está demostrado (SOL_M5 §7 advierte que no se suman como dos filas del mismo efecto).
- El plan declara cuál variante adopta en §5. La otra se muestra como sensibilidad (una línea con su U).
- Grados de libertad en la variante B: ν = n − 2 para u(y(t₀)); u_ref y u_q con ν = ∞; u_l con ν = ∞ (criterio de tipo B), salvo que se justifique otra cosa.
- [ ] Variante adoptada escrita en §5 con la razón.

**B.6 Validación del método (obligatoria antes de usar la curva en un plan).**
- Ejecutar B.1–B.4 sobre `cursov2/datasets/dataset_verificacion_multipunto.csv` con la misma transformación de referencia de SOL_M5 §7, X = (I_ref + 0,4)/1,003, y los mismos 24 pares.
- Resultados esperados: u_c[y(120)] ≈ **0,120 nmol/mol** (SOL_M5 da 0,119879) y u_l ≈ **0,163 nmol/mol** (SOL_M5 da 0,163427, con r_max = 0,235887 % y l_h = 120).
- Si no se reproducen, la implementación está mal. No se usa en el plan. Anotar la validación en §5bis.
- [ ] Validación ejecutada y anotada con los valores obtenidos.

---

## 5. Faltantes específicos por gas

En cada subsección: datos de entrada, cambios concretos y valores objetivo de cuadre con §5 del plan. Los valores objetivo son los de §5 del plan respectivo y no se recalculan aquí.

### 5.1 O3 (`plan_incertidumbre_O3.md`)

**Datos.**
- Span: `H1!L41:M50` (curva 1), `L78:M87` (curva 2), `L115:M124` (curva 3). No usar `M41:M124` completo (D1).
- Nivel de reporte: t₀ = 400 nmol/mol; X̄ de referencia en §5 = 400,76 nmol/mol.
- Resolución q = 0,01 nmol/mol (`H1!T14`).
- Certificado del fotómetro: polinomio `H5!F79`, evaluado en X̄ = 400,76 con k = 2 como supuesto S1 (declarar; el certificado debe confirmarlo).

**Cambios en el plan.**
- §2: subsección 2.x "Curva de calibración" con B.1–B.4. Mantener la distinción entre etapa 1 (banco) y etapa 2 (campo).
- §4: añadir una fila para `H5!T101` (dividir por 2 otra vez: D10) y, según la memoria, para `H5!T13` (valor ya estándar). Las demás filas de §4 ya existen.
- §5: presentar las variantes A y B, y el término adoptado. Fuentes excluidas: `H5!T98:T99` (salidas de gas y aire del calibrador, supuesto S2; no entran en la medición fotométrica).
- §5bis: pasos A.1–A.9 con los datos de 5.1. Cuadre objetivo: u_c = 1,89, ν_eff = 13,0, k = 2,18 (corregir según D3 a 2,160 si ν_eff ≥ 13), U = 4,1 nmol/mol.
- §6: añadir el paso "validar la curva con el dataset de SOL_M5" y el paso "confirmar el certificado del fotómetro (k e intervalo)".
- §7: añadir un ejercicio de cálculo de B.1–B.4 con los datos del plan.

**Checklist O3.**
- [ ] D1 resuelto (rango de span).
- [ ] D2 resuelto (número de niveles real).
- [ ] D3 resuelto (k).
- [ ] D10 resuelto (una sola división del fotómetro).
- [ ] Sección 2.x y §5bis escritas.
- [ ] Variante adoptada declarada.

### 5.2 NO2 (`plan_incertidumbre_NO2.md`)

**Datos.**
- Bloques GPT (un día cada uno): `H1!AG82:AM91` (día 1), `AG190:AM199` (día 2), `AG298:AM307` (día 3). Columnas según el plan: `AI` = NO residual (NO_REM), `AJ` = NOx residual (NOx_REM), `AK` = NO2 indicado por lectura, `AL` = NO2_OUT del libro, `AM` = η = AM/AL. Verificar encabezados de cada columna antes de usarlos.
- Pendientes del canal NO por día: `H1!AD43`, `AD145`, `AD253`.
- Canal NOx (curvas de H1): pendientes en `H1!AE63`, `AE166`, `AE274`. **Precondición:** en la copia corregida, `AE63 = W71`, `AE166 = W174`, `AE274 = W282` (plan NO2 §4). Si la celda sigue apuntando a V, el cálculo no es válido. Valores de cuadre para la curva 1 corregida: pendiente ≈ 1,01745, intercepto ≈ 1,472, R² ≈ 0,999981 (del plan §1).
- Cilindro de NO: `H5!T14` (U = 1 %, k = 2). MFC: confirmar D6; según el plan, gas `T17` (U = 0,42 %, k = 2) y aire `T16` (U = 0,54 %, k = 2). c = 1 − X̄/C_cil con C_cil = 51,3 µmol/mol en el cilindro (ver certificado 080822CA-5; verificar la unidad).
- Nivel de reporte: t₀ = 400 nmol/mol; X̄ de NO2_OUT = 402,08 nmol/mol (plan §5).

**Paso 1: eficiencia del convertidor η (GPT).**
- η = AM/AL por lectura y por día, según la definición del plan. Antes de usarla, verificar la fórmula copiada de la hoja y su signo (D7). Referencia de norma: EN 14211 (**verificar en la norma**).
- Niveles de η: 200 y 400 nmol/mol. En el nivel cero, η no tiene sentido y no se usa.
- Tabla: η por día y nivel, con la sustitución para cada celda.
- Criterio de alerta: si η < criterio de EN 14211 (**verificar en la norma**), se declara. No se corrige η dos veces (el firmware y la corrección de §2.4 del plan).
- Excel: `=AM82/AL82` por lectura, o `=AVERAGE(AM82:AM91)/AVERAGE(AL82:AL91)` por día.

**Paso 2: covarianza NO/NOx.**
- r = CORREL(AI82:AI91; AJ82:AJ91) en el día 1 (y repetir en día 2 y 3).
- Desviación de la diferencia por lectura: s(AK) = STDEV.S(AK82:AK91).
- Comprobación de identidad: s(AK)² = s(AI)² + s(AJ)² − 2·r·s(AI)·s(AJ) (si AK = AJ − AI con la misma escala). Si la identidad no se cumple, se revisa AK antes de usarlo.
- Regla: la incertidumbre de NO2 por lectura usa s(AK), que contiene la covarianza. No se suman s(NO) y s(NOx) como independientes.
- [ ] Escrito con r, s(AI), s(AJ), s(AK) y la comprobación.

**Paso 3: referencia NO2_OUT corregida.**
- NO2_OUT,corr = (NO_ORG − NO_REM)/b_NO,día + NO2_imp (plan NO2 §4). Se usa la pendiente del canal NO de cada día, no la lectura cruda de NO.
- Valores de referencia del plan (contrastar): b_NO = 1,00924 / 1,00078 / 1,00795; NO2_OUT,corr = 403,521 / 400,513 / 402,204 (días 1–3).
- [ ] Escrito por día con la sustitución.

**Paso 4: incertidumbre de la referencia.**
- Cilindro + dilución con c = 1 − X̄/C_cil. Solo cilindro y MFC; el fotómetro (O3) no interviene (S2).
- Excel: igual que A.4, con las celdas de NO2.
- [ ] Escrito.

**Paso 5: presupuesto (variante A) y curva por canal (variante B).**
- Variante A: la memoria de §5 del plan (A.2–A.8) sobre la diferencia por lectura AK, con E = AK − NO2_OUT,corr por lectura.
- Variante B (por canal, para informar): ajustar y = I_NO vs X_NO, e y = I_NOx vs X_NOx, con B.1–B.4 cada una. Presentar u_c[y(t₀)] y u_l por canal.
- Para el mensurando NO2 no se suman las dos curvas por canal: si se quiere la variante B para NO2, ajustar la diferencia AK frente a NO2_OUT,corr por lectura (una sola curva), así no hay covarianza entre canales que modelar. Se declara cuál se usa.
- **Limitación:** las curvas por canal necesitan varios niveles. Si los bloques GPT solo tienen 200–400 nmol/mol, la variante B por canal no se puede hacer con los datos de GPT; usar las curvas de H1 y declararlo (verificar niveles, D2).
- Cuadre objetivo variante A (§5 del plan): u_c = 5,54; ν_eff = 5,0; k = 2,78 (corregir según D4 a 2,571); U = 15,4 nmol/mol (3,8 %).

**Checklist NO2.**
- [ ] Precondición `AE63/166/274` verificada (`W71/W174/W282`).
- [ ] Definición de η verificada (D7).
- [ ] MFC confirmados (D6).
- [ ] D4 resuelto (k).
- [ ] Covarianza NO/NOx calculada con la identidad comprobada.
- [ ] Variante B por canal o por diferencia, y su limitación de niveles escrita.
- [ ] Sección 2.x, §4 (filas nuevas), §5bis, §6 y §7 añadidas en el propio plan.

### 5.3 SO2 (`plan_incertidumbre_SO2.md`)

**Datos.**
- Bloques de span: `H1!L43:M52` (curva 1, 05/04/2024), `L80:M89` (curva 2, 06/02/2024), `L117:M126` (curva 3, 07/02/2024). Las fechas no son consecutivas; declararlo.
- Nivel de reporte: t₀ = 400 nmol/mol; X̄ = 399,98 nmol/mol (plan §5).
- Cilindro: `H5!T14`, U = 1,5 %, k = 2 (supuesto S1). MFC: confirmar D6; según el plan, `T16` (gas, U = 0,42 %) y `T15` (aire, U = 0,54 %), k = 2. c = 1 − X̄/C_cil con C_cil = 20,2 µmol/mol (ver certificado 110322CA-3).
- Resolución q = 0,01 nmol/mol (`H1!T14`-equivalente; verificar la celda de resolución de SO2).
- **Excluir** `H5!T17` (0,92 %). Su origen no está documentado (S2 del plan). Mantenerlo excluido hasta que se documente.

**Cambios en el plan.**
- §2: subsección 2.x con B.1–B.4. La interpretación de la falta de ajuste es crítica: los residuos de la curva 2 llegan a 6,7 nmol/mol, por lo que u_l debe dominar frente a una curva sin sesgo. Documentarlo.
- §4: añadir filas para la memoria (si no están) y para `H1!U46`, `U83`, `U120` (R² como único criterio, ya en §4 del plan).
- §5: variante A (la actual) y variante B. Declarar cuál se adopta y el motivo (la variante B refleja la falta de ajuste y no la dispersión de un solo día).
- §5bis: pasos A.1–A.9 y B.1–B.6. Cuadre objetivo variante A: u_c = 11,9; ν_eff = 4,7; k = 2,78 (correcto, ⌊4,7⌋ = 4); U = 33 nmol/mol (8,3 %).
- §6: el paso de diagnóstico del analizador va primero; la memoria no es aprobable hasta que el analizador esté estable (ver §1 del plan).
- §7: ejercicio de la falta de ajuste con los residuos de la curva 2.

**Checklist SO2.**
- [ ] Fechas de las tres curvas declaradas como no consecutivas.
- [ ] `H5!T17` excluido o documentado (S2).
- [ ] D6 confirmado (MFC).
- [ ] Variante adoptada declarada.
- [ ] Sección 2.x, §4, §5bis, §6 y §7 añadidas en el plan.

### 5.4 CO (`plan_incertidumbre_CO.md`)

**Datos.**
- Bloques de span: `H1!L43:M52` (curva 1), `L80:M89` (curva 2), `L117:M126` (curva 3). Unidades: µmol/mol (1 ppm ≡ 1 µmol/mol).
- Nivel de reporte: t₀ = 40 µmol/mol; X̄ = 40,000 µmol/mol (plan §5).
- Cilindro: `H5!T14`, U = 0,9 %, k = 2 (supuesto S1). Valor del cilindro: 2026 µmol/mol (confirmar; ver §1 y §3 del plan). MFC: D6 (`T16`, `T15`). c = 1 − X̄/C_cil ≈ 0,980.
- Resolución q = 0,01 µmol/mol.
- **Cero:** la respuesta media de cero es 0,480, 0,628 y 0,553 µmol/mol (`H1!E53`, `E90`, `E127`). Incluir el cero en B.1 y B.3, y en B.4 solo como residuo absoluto (no entra en r_max).

**Cambios en el plan.**
- §2: subsección 2.x con B.1–B.4. Declarar que la curva es válida para interpolar en 40 µmol/mol y no para extrapolar a niveles bajos (el cero tiene un término aditivo).
- §4: filas para la memoria, y corrección de rótulos (D6 y unidades en §4 del plan).
- §5: variante A y variante B. Declarar la adoptada. La variante B es la que captura el término de cero.
- §5bis: pasos A.1–A.9 y B.1–B.6. Cuadre objetivo variante A: u_c = 0,244; ν_eff ≈ 1,2·10³; k = 2 (declarar la aproximación; t(1200) = 1,962, D5); U = 0,49 µmol/mol (1,22 %).
- §6: el paso de cero ("investigar el cero") va antes de extrapolar.
- §7: ejercicio de cero y de residuo absoluto frente al criterio de cero.

**Checklist CO.**
- [ ] D5 resuelto (k con tabla t o redondeo declarado).
- [ ] D6 confirmado (MFC).
- [ ] Valor del cilindro confirmado (2026 µmol/mol).
- [ ] Cero incluido en la curva y fuera de r_max.
- [ ] Sección 2.x, §4, §5bis, §6 y §7 añadidas en el plan.

---

## 6. Criterios de aceptación

Un plan está completo cuando cumple todo lo siguiente:

1. **Ubicación.** La memoria está en §5bis del propio plan, inmediatamente después de §5. La subsección de curva está en §2. Las filas nuevas están en §4. Los pasos nuevos están en §6 y §7. No hay ningún archivo aparte.
2. **Autonomía.** Un lector con el plan y el libro puede reproducir §5 sin abrir `SOL_M5.md` ni el handout. Solo se citan como referencia normativa.
3. **Cuadre.** Los números finales de la memoria coinciden con §5 con el redondeo de la última cifra. Si no coinciden, se escribe la discrepancia en §5bis con su causa, y se corrige §5 o la memoria. No se deja un cuadre sin explicar.
4. **Método de curva validado.** B.6 reproduce 0,120 nmol/mol (u_c[y(120)]) y 0,163 nmol/mol (u_l) con el dataset de SOL_M5 §7. Anotado en §5bis.
5. **Variante declarada.** §5 indica la variante adoptada (A o B) y la razón. La otra aparece como sensibilidad.
6. **Sin doble conteo.** La repetibilidad (s_r) y la variación entre días (s_d) no se suman dos veces. Ni u_c[y(t₀)] se suma con s_r o s_d en la variante B. Ni u_l se suma con u_c[y(t₀)] (regla B.5).
7. **Unidades y redondeo.** Las unidades son las del gas (ppb ≡ nmol/mol; ppm ≡ µmol/mol para CO). Las cifras intermedias tienen 3 decimales como mínimo.
8. **Discrepancias.** D1–D10 resueltas o declaradas en el plan que corresponda.
9. **Sin nombres de personas.** Solo "Analista 1/2" o "analista".
10. **Sin resultados inventados.** Cada valor intermedio sale de una celda o de una sustitución escrita. Lo que falte se marca `PENDIENTE`.

---

## 7. Notas finales para el agente que ejecute esta especificación

- Esta especificación indica qué calcular y desde qué celdas. No contiene resultados. Los valores de cuadre son los de §5 de cada plan, a modo de contraste.
- Antes de escribir cualquier número, leer las celdas del libro (valor y fórmula). No copiar valores de los planes como si fueran entradas.
- Si una celda citada no existe o no contiene lo que dice la especificación, es una discrepancia nueva: registrarla en §5bis del plan, no corregirla en silencio.
- Los puntos marcados como "verificar en la norma" (EN 14211, EN 14625, EN 14212, EN 14626, 40 CFR 50/53/58) no se resuelven en el plan sin comprobación directa en el texto normativo.
