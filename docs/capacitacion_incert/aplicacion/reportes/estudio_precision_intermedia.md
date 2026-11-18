# Estudio de precisión intermedia para analizadores automáticos (O3, NO2, SO2, CO)

**Qué es, por qué el estudio actual no la demuestra y cómo diseñar y analizar uno correcto**

**Convenciones.** H1 = `1. LIN, CURV DE CAL Y SENSI`, H3 = `3. PRECI. (REPETI), EXA Y VER`, H4 = `4. PRECI. (PRECI INTERME)`, H5 = `5. INCERTIDUMBRE`, H6 = `6. INFORME`. 1 ppb ≡ 1 nmol/mol; 1 ppm ≡ 1 µmol/mol (CO). En el texto se usan nmol/mol y µmol/mol; al citar una celda se respeta la unidad del libro. Las personas se identifican como Analista 1 y Analista 2. Símbolos como en los planes y en el curso (M3–M5): s_r (repetibilidad de la indicación), s_E (dispersión de los errores dentro de la ocasión), s_m (desviación típica de las medias de ocasión), s_d (componente entre ocasiones), b̂ (sesgo estimado), u_ref (referencia), u_q (resolución), k = t₀,₉₇₅(⌊ν_eff⌋).

**Fuentes y verificación.** Las cuatro hojas H4, así como H1, H3, H5 y H6, se leyeron directamente del XML de los libros (`python -I`, `zipfile`, `xml.etree`; fórmula `<f>` y valor `<v>`). Los libros no se modificaron. Todos los estadísticos de la §2 se recalcularon de forma independiente; los scripts están en `/tmp/claude-1000/-home-w421-w421-calaire-ea/ae2d125b-972b-40ca-afd6-1f4f75dca720/scratchpad/opus_pi/` (`xl.py`, `dump.py`, `dup.py`, `dup3.py`, `stats_h4.py`, `h1anova.py`, `temps.py`, `synth.py`, `example.py`). Se usaron también los planes `plan_incertidumbre_{O3,NO2,SO2,CO}.md`, `revision_planes.md`, los módulos M3–M5 de cursov2 y sus soluciones, los PDF `docs_add/BS EN 14625_2012.pdf`, `docs_add/BS EN 14211_2012.pdf`, `docs_add/BS EN 14212_2012 .pdf`, `docs_add/BS EN 14626_2012 .pdf` y la GUM (`ISO_IEC Guide 98-3_2008 …pdf`). Las afirmaciones y citas SO₂/CO de EN 14212/14626 que antes estaban pendientes de verificación se cotejaron con el texto y las tablas pertinentes en los PDF; el diseño propio de precisión intermedia sigue siendo una propuesta del laboratorio, no un requisito atribuido a esas normas.

---

## Resumen ejecutivo

- **La hoja H4 de los cuatro gases no constituye un estudio de precisión intermedia.** Contiene dos series de diez lecturas, a span y QC, tomadas **el mismo día** (O3, NO2, CO) o con fecha falsa (SO2). En O3 corresponden **al mismo analista**. En NO2 una serie **está copiada de H3**, y en SO2 las dos series **están copiadas de las curvas 2 y 3 de H1**. En ningún caso se registran temperatura, hora ni número de calibración.
- **Las decisiones de las pruebas t no dependen de los datos.** En 14 de las 16 celdas de decisión la fórmula compara un valor p con un t crítico, de modo que siempre devuelve "se acepta la hipótesis nula". En las dos restantes (span de O3) siempre devuelve "alterna". Así resultan dos conclusiones falsas de "sin diferencia": el QC de O3 (t = −6,10; p = 9,1·10⁻⁶) y el span de SO2 (t = 8,53; p = 3,5·10⁻⁶).
- **La prueba F interpreta mal los casos con F < 1.** Cuando F < 1, la hoja lo compara con el crítico **inferior** (0,3146) y declara "varianzas desiguales" justo cuando son parecidas: span de NO2, QC de SO2 y QC de CO, con p bilateral entre 0,33 y 0,72.
- **Una prueba t entre dos series no da una incertidumbre.** Solo da un sí o un no sobre la diferencia de medias, con ν = 1 para cualquier componente que se intente extraer (k = 12,7). Además, ningún valor de H4 entra en H5: el presupuesto actual no usa la precisión intermedia.
- **Hoy, la única variación entre días disponible sale de las tres curvas de H1** (s_d con ν = 2). Si dominara el presupuesto, k sería t₀,₉₇₅(2) = 4,30 y la incertidumbre relativa de la propia s sería de alrededor del 50 %.
- **Diseño propuesto:** diseño anidado y escalonado con 2 analistas × 6 días distintos cada uno (12 ocasiones; mínimo 10) × 3 presentaciones independientes por nivel, en cero, QC y span, con aleatorización y registro de condiciones. El análisis se hace con un ANOVA de un factor (ocasión), complementado con un ANOVA anidado analista/día, y ν(s_d) se obtiene por Satterthwaite (≥ 8).
- **Temperatura:** se registra y se analiza como covariable dentro del estudio de precisión intermedia, que es obligatorio. La sensibilidad b_st se determina **en un ensayo aparte**, solo para la parte del intervalo de operación declarado (20–30 °C) que el estudio no cubra, cuidando de no contarla dos veces (§5).

---

## 1. Conceptos

### 1.1 Tres condiciones de precisión

| Condición | Qué se mantiene | Qué cambia | Estimador habitual | Referencia |
|---|---|---|---|---|
| **Repetibilidad** | Procedimiento, operador, analizador, condiciones y lugar; periodo corto | Solo la repetición | s_r | JCGM 200 (VIM 3) 2.20–2.21; EN 14625:2012 §3.27 ("laboratory repeatability conditions") y §8.4.5 |
| **Precisión intermedia** | Procedimiento, lugar y, normalmente, el mismo analizador | Uno o varios factores: **tiempo (día), analista, calibración, equipo auxiliar o cilindro, condiciones ambientales** | s_I = √(s_r² + s_día² + s_analista² + …) | VIM 3 2.22–2.23; ISO 5725-3 (notación s_I(T), s_I(TO), s_I(TOC)…, *verificar en la norma*) |
| **Reproducibilidad** | Procedimiento | Laboratorio, operador y sistema de medición | s_R | VIM 3 2.24–2.25; ISO 5725-2 |
| *Reproducibilidad en campo (EN)* | Procedimiento, estación y periodo | **Dos analizadores idénticos** midiendo aire ambiente a la vez | s_r,f | EN 14625:2012 §3.28 y §8.5.5 (Tabla 1, n.º 10) |

La precisión intermedia **no es un único número**: depende de qué factores se hayan variado. Por eso un informe que diga "precisión intermedia" sin indicar los factores carece de información. La reproducibilidad de campo de las normas EN es otra magnitud (dos analizadores en paralelo durante meses) y no sustituye al estudio de banco del laboratorio.

### 1.2 Factores y lo que captura cada uno

| Factor | Cómo se hace variar | Qué efecto incluye | Nota |
|---|---|---|---|
| Día (tiempo) | Ocasiones en días naturales distintos, con arranque y estabilización propios | Deriva corta, estado del sistema, ambiente diario | El factor más importante en los datos del cliente (§2.6) |
| Analista | Analista 1 y 2, cada uno con su propia preparación | Conexiones, tiempos de espera, lectura, criterio de estabilidad | Con solo dos analistas, su componente propia tiene ν = 1 (§4.3) |
| Calibración o ajuste | Incluir ≥ 2 eventos de calibración rutinaria dentro del estudio | Variación del factor de calibración entre ajustes | Solo si el uso real del analizador incluye recalibraciones |
| Equipo auxiliar o cilindro | Cambio de cilindro o lote, de generador de aire cero o de dilutor (si es lo habitual) | Componentes no cubiertas por un solo montaje | La incertidumbre del certificado **no** se cubre: sigue siendo Tipo B |
| Instrumento | Otro analizador del mismo modelo | Diferencias entre unidades | Fuera de la precisión intermedia de *un* analizador (reproducibilidad) |
| Condiciones ambientales | Variación natural de la temperatura de la caseta, la presión y la humedad, **registrada** | Sensibilidad ambiental dentro del intervalo realmente recorrido | Ver §5 |

### 1.3 Por qué importa para la incertidumbre

Para una ocasión i (día y analista) y una presentación j, el error de la indicación se modela así:

E_ij = Y_ij − X_ij = b + δ_i + ε_ij, con δ_i ~ (0, σ_d²) y ε_ij ~ (0, σ_r²)

donde b es el sesgo verdadero, δ_i el efecto de la ocasión y ε_ij el ruido dentro de la ocasión. Una lectura individual tomada **en un día nuevo** (la situación de uso) se aparta de la media de caracterización b̂ con varianza:

Var(E_nuevo − b̂) = σ_r² + σ_d² + Var(b̂), con Var(b̂) = σ_d²/p + σ_r²/(p·n) (+ u_ref², que es común a todas las ocasiones).

Es la estructura que ya usan los cuatro planes: u² = s_r² + s_d² + u_ref² + s_m²/p + u_q², con p = 3 hoy. Si solo se mide la repetibilidad (H3), σ_d desaparece del presupuesto y la incertidumbre de una lectura en otro día queda **subestimada**. En los datos del cliente la diferencia no es pequeña: a span, s_d es 2,6 veces s_r en O3 (1,153 frente a 0,444 nmol/mol) y 2,5 veces en SO2 (9,342 frente a 3,779 nmol/mol) (`plan_incertidumbre_O3.md` §5, `plan_incertidumbre_SO2.md` §5).

La GUM trata este caso en su ejemplo H.5 (análisis de varianza, J = 10 días × K = 5 observaciones). En H.5.2.5 califica de **"imprudente"** dejar fuera el efecto entre días solo porque no resulta significativo, porque puede subestimar la incertidumbre (H.5.2.5–H.5.2.6). Una prueba de hipótesis no sustituye a la estimación de la componente.

---

## 2. Diagnóstico del estudio actual

### 2.1 Qué hace la hoja H4 (igual en los cuatro libros)

1. Dos series ("Analista 1" y "Analista 2") de 10 lecturas a span (400 nmol/mol; CO 40 µmol/mol) y a QC (80 nmol/mol; CO 5 µmol/mol), con "salida calibrador" y "respuesta analizador".
2. Media, desviación típica, "% Error" y CV de cada serie. En O3, SO2 y CO, "% Error" = `ABS(H46-I46)/H46` no se multiplica por 100, de modo que 0,0032 significa 0,32 % (NO2 sí multiplica por 100).
3. **Prueba F** (salida estática de la herramienta *Análisis de datos*) para elegir entre la t de varianzas iguales y la de varianzas desiguales.
4. **Prueba t** sobre las **respuestas** (no sobre los errores) y celdas "HIPÓTESIS" con fórmulas `IF`.
5. H6!B49 resume lo anterior como "precisión intermedia … ejecutadas por dos analistas", y H6!A57 concluye que el método "es repetible y reproducible en las condiciones aplicadas en campo".
6. **Ninguna celda de H5 hace referencia a H4.** Se revisaron las fórmulas de H5 en los cuatro libros y ninguna apunta a `'4. PRECI. (PRECI INTERME)'`. El resultado de H4 no llega al presupuesto.

### 2.2 Qué factores varían de verdad (evidencia de celdas)

| Gas | Analista de cada serie | Fecha de cada serie | Origen real de los datos | Temperatura u otras condiciones en H4 | Factores que varían de verdad |
|---|---|---|---|---|---|
| **O3** | `J29` = 1, `Q29` = 1 (**los dos son Analista 1**) | `J30` = `Q30` = 45344 = 22/02/2024 | Datos propios (no se hallaron copias en H1/H3) | Ninguno | **Ninguno**: mismo analista, mismo día. Son dos series de repetibilidad |
| **NO2** | `J30` = 1, `Q30` = 2 | `J31` = `Q31` = 46290 = 25/09/2026 | **Serie 1 copiada de H3**: `H4!H37:H46 = H3!K37:K46`, `I37:I46 = L37:L46`, `J37:J46 = O37:O46`, `K37:K46 = P37:P46` (H3: Analista 1, 25/09/2026) | Ninguno | Solo el analista, el mismo día. Además, las columnas son **canal NO** (`H36` "[NO] salida calibrador"), no NO2 por GPT |
| **SO2** | `J31` = 1, `Q31` = 2 | `J32` = `Q32` = 45391 = 09/04/2024 | **Las dos series de span están copiadas de H1**: serie 1 = curva 2 (`H4!H38:I47 = H1!L80:M89`, H1 `U72` = Analista 2, `U73` = 06/02/2024); serie 2 = curva 3 (`H4!O38:P47 = H1!L117:M126`, `U109` = Analista 2, `U110` = 07/02/2024). El QC no está copiado | Ninguno | En el span, **dos días distintos con el mismo analista** etiquetados como "dos analistas, mismo día". La cronología del libro es incoherente (H3, también del 09/04, está copiada de la curva 1 del 05/04: `H3!K38:L47 = H1!L43:M52`) |
| **CO** | `J31` = 1, `Q31` = 2 | `J32` = `Q32` = 46290 = 25/09/2026 | Datos propios | Ninguno | Solo el analista, el mismo día |

Las duplicaciones se buscaron automáticamente (`dup.py`, `dup2.py`, `dup3.py`): para cada bloque de 10 valores de H4 se buscaron secuencias idénticas en cualquier columna de H1 y H3. Solo aparecieron las coincidencias de la tabla (más las columnas de índice 1…10, que no cuentan).

**Observación adicional en O3.** En la serie 2 de span, la respuesta del analizador varía menos que la salida del calibrador: s = 0,075 frente a 0,343 nmol/mol (`H4!P47`, `O47`). Esto indica que la columna "salida calibrador" no es la referencia que el analizador ve lectura a lectura, o que las lecturas no son simultáneas. *Verificar con los registros originales.*

### 2.3 La prueba F

La herramienta de Excel calcula F = s₁²/s₂² en el orden de las columnas. Si F < 1, informa la cola **inferior** y el crítico **inferior** F₀,₀₅(9, 9) = 0,3146. La regla de la hoja, `IF(F > crítico, "desiguales", "iguales")`, solo tiene sentido si F > 1. Con F < 1 se invierte: declara "desiguales" cuando 0,3146 < F < 1 (varianzas parecidas) y declararía "iguales" si F < 0,3146 (varianzas muy distintas).

| Gas / nivel | F (celda) | Crítico usado | Decisión del libro | p bilateral (recalculado) | Decisión correcta (α = 0,05) |
|---|---|---|---|---|---|
| O3 span | 101,87 (`I65`) | 3,179 | desiguales | 1,1·10⁻⁷ | desiguales ✔ |
| O3 QC | 2,506 (`P65`) | 3,179 | iguales | 0,187 | no se detecta diferencia ✔ |
| NO2 span | **0,690** (`I66`) | **0,3146** (`I68`) | **desiguales** (`I74`) | 0,589 | no se detecta diferencia ✘ |
| NO2 QC | 2,792 (`P66`) | 3,179 | iguales | 0,142 | ✔ |
| SO2 span | 7,376 (`I67`) | 3,179 | desiguales | 0,0065 | desiguales ✔ |
| SO2 QC | **0,512** (`P67`) | **0,3146** (`P69`) | **desiguales** (`P75`) | 0,333 | no se detecta diferencia ✘ |
| CO span | 2,077 (`I67`) | 3,179 | iguales | 0,291 | ✔ |
| CO QC | **0,783** (`P67`) | **0,3146** (`P69`) | **desiguales** (`P75`) | 0,721 | no se detecta diferencia ✘ |

Hay además un problema de fondo. **El pre-test F para elegir la t no es buena práctica.** Altera el nivel de significación de la prueba t y la F es muy sensible a la falta de normalidad. Con dos muestras independientes se usa directamente la t de Welch (varianzas desiguales), que en Excel es `T.TEST(r1, r2, 2, 3)`, sin pre-test.

### 2.4 La prueba t: decisiones que no dependen de los datos

La herramienta de Excel produce tablas con **número de filas distinto** según la variante: la de varianzas iguales tiene una fila más ("Varianza agrupada"). Las fórmulas `IF` de "HIPÓTESIS" usan las mismas posiciones relativas en ambas variantes y acaban comparando magnitudes distintas:

| Gas / nivel | Celda y fórmula | Qué compara en realidad | Resultado posible |
|---|---|---|---|
| O3 span | `I99 = IF(I87<=I88,…)` | t crítico (1,833) ≤ p bilateral | **Siempre "alterna"** |
| O3 span | `I100 = IF(I89<=I90,…)` | t crítico ≤ celda vacía `I90` (= 0) | **Siempre "alterna"** |
| O3 QC | `P99 = IF(P87<=P88,…)`, `P100 = IF(P89<=P90,…)` | p ≤ t crítico | **Siempre "nula"** |
| NO2 span / QC | `I100`, `I101`, `P100`, `P101` | p ≤ t crítico | **Siempre "nula"** |
| SO2 span / QC | `I100`, `I101`, `P101`, `P102` | p ≤ t crítico | **Siempre "nula"** |
| CO span / QC | `I101`, `I102`, `P101`, `P102` | p ≤ t crítico | **Siempre "nula"** |

Como p ≤ 1 y el t crítico es mayor que 1,7, la comparación "p ≤ t crítico" es verdadera con cualquier conjunto de datos. Resultado frente a los estadísticos reales (valores de las celdas de Excel; p bilateral):

| Gas / nivel | t (celda) | p bilateral (celda) | Conclusión del libro | ¿Es correcta? | t de Welch sobre **errores** E = Y − X (recalculado) |
|---|---|---|---|---|---|
| O3 span | 3,282 (`I85`) | 0,0095 (`I88`) | alterna | Sí, por azar | t = 2,21; ν = 11,2; p = 0,049 |
| **O3 QC** | **−6,105** (`P86`) | **9,1·10⁻⁶** (`P89`) | **nula** | **No** | t = −3,49; ν = 15,0; p = 0,0033 |
| NO2 span | 0,679 (`I86`) | 0,506 (`I89`) | nula | Sí, por azar | t = 0,64; p = 0,53 |
| NO2 QC | −1,016 (`P87`) | 0,323 (`P90`) | nula | Sí, por azar | t = 0,65; p = 0,52 |
| **SO2 span** | **8,527** (`I87`) | **3,5·10⁻⁶** (`I90`) | **nula** | **No** | t = 8,03; ν = 11,7; p = 4·10⁻⁶ |
| SO2 QC | −1,291 (`P87`) | 0,215 (`P90`) | nula | Sí, por azar | t = −0,98; p = 0,34 |
| CO span | −0,928 (`I88`) | 0,365 (`I91`) | nula | Sí, por azar | t = −1,11; p = 0,28 |
| CO QC | −1,063 (`P87`) | 0,302 (`P90`) | nula | Sí, por azar | t = −1,41; p = 0,18 |

Otros defectos de la prueba t:

- **Colas.** No hay una hipótesis direccional previa (no se espera que un analista lea más alto que el otro), así que corresponde la prueba **bilateral**. La fila "una cola" no debe usarse.
- **Variable equivocada.** Se comparan respuestas, pero la salida del calibrador también cambia entre series (por ejemplo, QC de O3: 80,111 frente a 80,417 nmol/mol, `J46`/`Q46`). Hay que comparar **errores** E = Y − X. En el QC de O3, un tercio de la diferencia de respuestas se debe a la referencia (t pasa de −6,10 a −3,49).
- **Seudorreplicación.** Las diez lecturas consecutivas de una serie no son diez ocasiones independientes. La prueba t trata la serie como si lo fueran y los grados de libertad (18) son ficticios para cualquier conclusión sobre el analista o el día.
- **Confusión de factores.** Aunque las dos series sean de analistas distintos, la diferencia mezcla analista, momento del día, estabilización y montaje. No se puede atribuir a ninguno.
- **Salida estática.** Las tablas F y t son valores pegados (`I61:Q90` sin fórmulas). Si cambian los datos, los estadísticos no se actualizan.

**Corrección mínima de las celdas (en una copia):** `=IF(T.TEST(rango1,rango2,2,3)<0.05,"Diferencia significativa","No se detecta diferencia")`, aplicada a columnas auxiliares de error. Corregir la fórmula no convierte H4 en un estudio de precisión intermedia (§2.5).

### 2.5 Por qué una prueba t entre "dos analistas" no estima una componente de varianza

1. **Responde otra pregunta.** La prueba t decide si dos medias difieren. La GUM necesita una **desviación típica** con sus grados de libertad. "No significativo" no significa "componente nula" (GUM H.5.2.5).
2. **Con dos series, la componente entre series tiene ν ≈ 1 o menos.** Si se hace un ANOVA de un factor con las dos series de H4 (sobre errores), se obtiene s_entre² = (MS_entre − MS_dentro)/10:
   - O3 span: MS_entre = 2,657; MS_dentro = 0,545 → s_entre = 0,46 nmol/mol, con ν de Satterthwaite = 0,6.
   - O3 QC: s_entre = 0,43 nmol/mol.
   - SO2 span (en realidad, dos días): s_entre = 9,2 nmol/mol.
   - NO2 span: MS_entre = 0,138 < MS_dentro = 0,340, así que **la estimación sale negativa** y se toma 0 (§4.4).
   
   Con ν = 1, k = t₀,₉₇₅(1) = 12,71, que es inutilizable.
3. **El resultado depende de la potencia.** Con 10 lecturas correlacionadas por serie, la prueba detecta diferencias grandes (SO2), pero una varianza entre días moderada puede pasar inadvertida y quedar fuera del presupuesto, que es justo el error que advierte la GUM.
4. **Seudorreplicación en sentido contrario.** En el ejemplo sintético de §4.7, la t de Welch con 15 lecturas por analista da p = 0,047 ("hay efecto de analista"). El ANOVA anidado correcto da, en cambio, F_A = 1,38 con p = 0,27: la diferencia se explica por los días. La t sobre lecturas puede crear un efecto de analista que no existe o hacer desaparecer uno que existe.

### 2.6 Consecuencias para el presupuesto

Como H4 no aporta nada utilizable, los planes obtienen la variación entre ocasiones de las **tres curvas de H1** (ANOVA de un factor sobre los errores a span, n = 10 por curva). Recalculado aquí (`h1anova.py`):

| Gas | Errores medios por curva | s_E | s_m | s_d | ν nominal | ν de Satterthwaite | Resultado del plan (variante A) |
|---|---|---|---|---|---|---|---|
| O3 | −1,145 / +0,247 / +1,173 nmol/mol | 0,563 | 1,167 | **1,153** | 2 | 1,9 | u_c = 1,89; ν_eff = 12,96 → k = 2,18; U = 4,1 nmol/mol |
| SO2 | −0,493 / +17,771 / +4,645 nmol/mol | 3,798 | 9,419 | **9,342** | 2 | 1,9 | u_c = 11,9; ν_eff = 4,74 → k = 2,78; U = 33 nmol/mol |
| NO2 | +0,03 / −5,35 / −8,47 nmol/mol (del plan) | 0,849 | 4,304 | **4,295** | 2 | — | u_c = 5,54; ν_eff = 4,96 → k = 2,78; U = 15,4 nmol/mol |
| CO | 0,072 / 0,128 / 0,079 µmol/mol | 0,095 | 0,031 | 0,005 | 2 | ≈ 0 | U = 0,48 µmol/mol (domina la referencia) |

Consecuencias:

- **k está inflado por falta de ocasiones.** Si s_d dominara el presupuesto, ν_eff → 2 y k = t₀,₉₇₅(2) = **4,30**. Con ν = 8, k = 2,31: U es 1,87 veces menor para la misma s_d. En SO2 y NO2 ya ocurre en parte (k = 2,78 por ν_eff ≈ 5).
- **La propia s_d es muy incierta.** La incertidumbre relativa de una desviación típica es aproximadamente 1/√(2ν): **50 % con ν = 2**, 25 % con ν = 8 y 24 % con ν = 9. Con tres ocasiones, s_d = 9,3 nmol/mol en SO2 es compatible con valores de la mitad o del doble.
- **Las tres ocasiones no son independientes ni representativas.** En O3, la ocasión 1 es del Analista 1 y las ocasiones 2 y 3 del Analista 2 (`H1!U33`, `U70`, `U107`), de modo que analista y día están confundidos. En SO2 hay dos meses entre ocasiones y la cronología no cuadra (§2.2).
- **El presupuesto actual de H5 no incluye ninguna componente entre días**, y el informe declara reproducibilidad sin evidencia (H6!B49, A57).

---

## 3. Diseño correcto propuesto

### 3.1 Objetivo y mensurando

Estimar, **para un analizador concreto en banco**, la dispersión del error de una **lectura individual** E = Y − X_ref en una **ocasión nueva**, a los niveles en los que se declara la incertidumbre: span (≈ 80 % de la escala: 400 nmol/mol; CO 40 µmol/mol), QC (80 nmol/mol; CO 5 µmol/mol) y cero. El cero es **obligatorio en CO**, porque los ceros de las curvas (0,480, 0,628 y 0,553 µmol/mol en `H1!E53`, `E90`, `E127`) superan el criterio propio de ±0,41 (`H3!G51`). En O3, SO2 y NO2 es recomendable, porque domina el error relativo a concentraciones bajas. En **NO2** el estudio debe hacerse **sobre NO2 por GPT** (NO2 = NOx − NO, con el convertidor), registrando además el canal NO. Las series actuales de H4 son del canal NO.

### 3.2 Estructura: diseño anidado y escalonado (recomendado)

- **Ocasión** = un día natural distinto + un analista + una preparación completa del sistema (encendido o verificación de estabilidad, conexión, purga y secuencia de niveles). Cada ocasión es la unidad de réplica del estudio.
- **2 analistas × 6 ocasiones cada uno = 12 ocasiones** (mínimo absoluto: 2 × 5 = 10, que cumple el "≥ 9 ocasiones independientes" de §6 de los planes).
- **Día anidado en analista:** cada día trabaja un solo analista. Así cada ocasión es independiente y el factor analista se puede estimar a la vez.
- **n = 3 presentaciones independientes por nivel y ocasión**, que con 3 niveles son 9 presentaciones por ocasión. Más presentaciones apenas mejoran ν(s_d) (§3.7); lo que cuenta es el número de ocasiones.
- **Calendario ilustrativo** (se reparte en 4 a 6 semanas, sin agrupar a un analista en una sola semana):

| Semana | Lun | Mar | Mié | Jue | Vie |
|---|---|---|---|---|---|
| 1 | A2 | — | A1 | A1 | — |
| 2 | — | A2 | — | A1 | A2 |
| 3 | A1 | — | A2 | — | A1 |
| 4 | A2 | A1 | — | A2 | — |

- **Calibración:** si en uso real el analizador se ajusta periódicamente, el estudio debe abarcar **≥ 2 calibraciones o ajustes rutinarios** (anotar el número de calibración vigente en cada ocasión) y **no** hacer ajustes extraordinarios entre ocasiones. Si la incertidumbre se declara "inmediatamente después de calibrar", el estudio se hace en esa condición y el alcance se limita a ella.

**Alternativa factorial (cruzada):** los dos analistas trabajan el mismo día (2 × 5 días). Permite separar analista, día e interacción, pero dentro de un día las dos series comparten montaje, estabilización y ambiente, así que **no son ocasiones independientes**. ν(s_día) = días − 1 = 4 (insuficiente) y el número de días debería subir a ≥ 9. Solo conviene si se quiere estudiar específicamente la interacción analista × día.

### 3.3 Aleatorización

- Sortear **antes del estudio** qué analista trabaja cada día, por bloques (por ejemplo, 3 A1 y 3 A2 por cada mitad del calendario).
- Sortear en cada ocasión el **orden de las 9 presentaciones** (3 × cero, 3 × QC, 3 × span), sin repetir el mismo nivel tres veces seguidas. Anotar la secuencia en la planilla antes de empezar.
- Variar la **hora de inicio** entre ocasiones (mañana o tarde) para que el efecto de la hora no se confunda con el del analista.

### 3.4 Registro de condiciones (en cada presentación)

Fecha y hora de inicio y fin; analista; número de ocasión; nivel nominal; X_ref (salida o lectura del calibrador o fotómetro) e Y (indicación), promediados en la misma ventana; **temperatura de la caseta** (aire que rodea el analizador; *surrounding temperature*, EN 14625 §3.37) medida con termómetro calibrado y no copiada de un valor fijo; **temperatura de la celda o del gas** y **presión** de la celda (de los diagnósticos del analizador); **humedad** relativa de la sala; **número de calibración o ajuste vigente** y fecha; **cilindro** (número, certificado, presión de cabeza) o **lote**; equipos auxiliares (generador de aire cero, dilutor o calibrador, fotómetro, con su serie); caudales; tiempo de estabilización empleado; incidencias. En NO2, también la eficiencia del convertidor vigente y la secuencia GPT.

Hoy H1 registra una única temperatura "Ambiente" y otra "Shelter" por curva, **repetida en las diez filas** (por ejemplo, O3 `H1!N41:N50` = 19 y `O41:O50` = 23). Eso no es un registro de variación. En CO, `H1!O51` = 32 °C frente a 23 °C en el resto del bloque, probablemente una errata.

### 3.5 Reglas de independencia

1. **Entre ocasiones:** días naturales distintos; preparación completa del sistema en cada una; sin reutilizar lecturas de H1/H3 ni de otra ocasión; **prohibido copiar bloques entre hojas** (la plantilla debe conservar los datos crudos con hora).
2. **Dentro de la ocasión:** cada presentación es un cambio de nivel desde otro nivel. Se registra tras esperar el tiempo de estabilización validado y separada de la anterior por **≥4 tiempos de respuesta**. EN 14625:2012 §3.15 denomina a esto "independent measurement"; en EN 14212:2012 y EN 14626:2012 la definición equivalente es §3.14. En las tres normas, la medición individual promediada durante un tiempo de respuesta se define en §3.16 (EN 14625) y §3.15 (EN 14212/14626). Las lecturas de 1 minuto consecutivas **no** son réplicas independientes. (EN 14212/14626: §3.14–3.15, p. 8; EN 14625: §3.15–3.16).
3. **Sin ajustes** del analizador dentro de una ocasión ni entre presentaciones.
4. **Sin descartes sin causa técnica documentada.** Los atípicos se investigan (gráfico de medias por ocasión; pruebas de Cochran y Grubbs como en ISO 5725-2, *verificar en la norma*) y se informan; no se eliminan solo por ser estadísticamente atípicos.
5. **Las ocasiones deben ser simultáneamente independientes y representativas:** no concentrar el estudio en días de condiciones excepcionalmente estables.

### 3.6 Tamaño de muestra justificado por los grados de libertad

La componente entre ocasiones se estima como diferencia de cuadrados medios, y su ν (Satterthwaite, §4.2) es siempre **menor que p − 1**. ν esperado de s_d según el número de ocasiones p, para n = 3 y n = 5 y distintos cocientes σ_d/σ_r:

| σ_d/σ_r | n | p = 3 | p = 5 | p = 8 | p = 10 | p = 12 | p = 15 |
|---|---|---|---|---|---|---|---|
| 0,5 | 3 | 0,3 | 0,6 | 1,1 | 1,4 | 1,8 | 2,2 |
| 1,0 | 3 | 1,1 | 2,2 | 3,8 | 4,9 | 6,0 | 7,7 |
| 2,5 (O3, SO2) | 3 | 1,8 | 3,6 | 6,3 | **8,1** | **9,9** | 12,6 |
| 2,5 | 5 | 1,9 | 3,8 | 6,6 | 8,4 | 10,3 | 13,1 |

Lectura de la tabla:

- Con los cocientes observados en O3 y SO2 (≈ 2,5), **10 ocasiones dan ν ≈ 8 y 12 dan ν ≈ 10**. Por eso se recomiendan 12, con 10 como mínimo. En NO2 (cociente ≈ 13), ν se acerca a p − 1.
- Si σ_d es pequeña frente a σ_r, su ν es bajo, pero entonces apenas pesa en u_c y ν_eff no se resiente. **El criterio "ν(s_d) ≥ 8" se aplica cuando s_d es la componente dominante**, que es lo que ocurre en O3, NO2 y SO2.
- Pasar de n = 3 a n = 5 casi no cambia ν(s_d). Conviene invertir en ocasiones, no en lecturas.
- **Regla de aceptación:** ν de Satterthwaite de s_d ≥ 8. Si sale menor y s_d aporta más del 30 % de u_c², se añaden ocasiones hasta cumplirla.

---

## 4. Análisis

### 4.1 Preparación

1. Calcular E_ij = Y_ij − X_ij por presentación y nivel. Cada nivel se analiza por separado; no se mezclan niveles en un mismo ANOVA.
2. Graficar E frente a ocasión (con color por analista) y frente a la temperatura de la caseta. Revisar atípicos según §3.5.
3. Calcular también s_r de la **indicación** Y dentro de la ocasión (desviación agrupada). Es la que entra en el presupuesto, como en los planes; s_E solo se usa para descontar el ruido en el ANOVA.

### 4.2 ANOVA de un factor (ocasiones), análisis principal

Con p ocasiones y n presentaciones por ocasión (diseño equilibrado), Ē_i es la media de la ocasión i y Ē la media general:

- SS_dentro = Σ_i Σ_j (E_ij − Ē_i)²; ν_dentro = p(n − 1); **MS_dentro = s_E²**
- SS_entre = n · Σ_i (Ē_i − Ē)²; ν_entre = p − 1; **MS_entre = n · s_m²**
- **s_d² = (MS_entre − MS_dentro)/n**, la componente entre ocasiones (día y analista juntos)
- **s_I² = s_r² + s_d²**, la precisión intermedia de una lectura individual
- Grados de libertad de s_d² (Satterthwaite):

  ν(s_d) = (MS_entre − MS_dentro)² / [MS_entre²/(p − 1) + MS_dentro²/(p(n − 1))]

- Grados de libertad de s_I² (si se usa como una sola fila), con s_I² = MS_entre/n + (1 − 1/n)·MS_dentro cuando s_r = s_E:

  ν(s_I) = s_I⁴ / [(MS_entre/n)²/(p − 1) + ((1 − 1/n)·MS_dentro)²/(p(n − 1))]

- Prueba de existencia del efecto: F = MS_entre/MS_dentro con (p − 1, p(n − 1)) gl. Es solo informativa: **la componente se incluye aunque F no sea significativa** (GUM H.5.2.5).
- **Diseño desequilibrado** (si se pierde alguna presentación): se sustituye n por n₀ = [N − Σ n_i²/N]/(p − 1), con N = Σ n_i, o se usa REML.

### 4.3 ANOVA anidado (analista / día(analista)), análisis diagnóstico

Con a analistas, b días por analista y n presentaciones:

| Fuente | SS | ν | E[MS] |
|---|---|---|---|
| Analista | SS_A = b·n·Σ_i (Ē_i·· − Ē)² | a − 1 | σ_r² + n·σ_día² + b·n·σ_A² |
| Día(analista) | SS_D = n·Σ_i Σ_k (Ē_ik· − Ē_i··)² | a(b − 1) | σ_r² + n·σ_día² |
| Residual | SS_E = Σ (E_ikj − Ē_ik·)² | a·b(n − 1) | σ_r² |

- s_r² = MS_E; **s_día² = (MS_D − MS_E)/n**; **s_analista² = (MS_A − MS_D)/(b·n)**
- **s_I² = s_r² + s_día² + s_analista²**
  = MS_A/(b·n) + MS_D·(1/n − 1/(b·n)) + MS_E·(1 − 1/n), con ν por Satterthwaite sobre esa combinación lineal: ν = (Σ c_k·MS_k)² / Σ (c_k·MS_k)²/ν_k.
- Prueba del analista: F_A = MS_A/MS_D con (a − 1, a(b − 1)) gl. **No** se compara con MS_E: esa es la seudorreplicación de §2.5.
- **Uso:** con a = 2, s_analista² tiene ν ≤ 1 y no sirve como fila del presupuesto. El ANOVA anidado sirve para **diagnosticar**. Si F_A es significativa, hay una diferencia sistemática de procedimiento entre analistas: se investiga y se corrige (formación, procedimiento) y se repite el tramo afectado. No basta con absorberla en el presupuesto. Si F_A no es significativa, el presupuesto se basa en el ANOVA de un factor por ocasiones (§4.2), donde la variación entre analistas ya forma parte de s_d. Para estimar s_analista como componente propia hacen falta ≥ 3 analistas.

### 4.4 Componente estimada negativa

Si MS_entre < MS_dentro (o MS_A < MS_D), la diferencia es negativa. Ocurre a menudo cuando la componente verdadera es pequeña y hay pocos grados de libertad; con las dos series de NO2 en H4 pasa a span (§2.5). Regla:

1. Se informa el valor obtenido y la expresión "estimación por debajo de cero"; **no se toma la raíz del valor absoluto**.
2. Se toma **s_d² = 0** en el presupuesto, conservando s_r, y se declara que la variación entre ocasiones no es distinguible del ruido con ese estudio. Es la misma regla de truncamiento de los planes (A.3).
3. Si el estudio tiene menos ocasiones de las requeridas, el cero **no prueba** que no haya efecto. Se amplía el estudio o se usa como cota prudente s_d² = MS_entre/n, documentándolo.
4. En el ANOVA anidado, si s_analista² < 0 se toma 0 y se reagrupan día y analista en un solo factor "ocasión" (§4.2).

### 4.5 Cómo entra en el presupuesto sin doble conteo

Con el estudio nuevo, la variante A de los planes queda así, para cada nivel:

**u_c² = s_r² + s_d² + u²(b̂) + u_q²**, con u²(b̂) = u_ref² + MS_entre/(p·n) = u_ref² + s_m²/p

**ν_eff** = u_c⁴ / [s_r⁴/ν(s_r) + s_d⁴/ν(s_d) + (s_m²/p)²/(p − 1)], con ν infinito para u_ref y u_q; **k = t₀,₉₇₅(⌊ν_eff⌋)**.

| Regla | Motivo |
|---|---|
| s_r **una sola vez**: la del estudio (o la de H3 si se demuestra equivalente), nunca las dos | s_I ya contiene la repetibilidad |
| s_E no se suma a s_r | Solo sirve para descontar el ruido en el ANOVA (planes, A.7) |
| No se añaden la deriva diaria, la "reproducibilidad ±1 % FS" ni el ruido del manual si el estudio abarca días y recalibraciones | Ya están cubiertos (M4 §80; SOL_M3 §6; SOL_M3_plus) |
| **u_ref sí se añade siempre** | El certificado del patrón es común a todas las ocasiones: no aparece en la dispersión, aunque se cambie de cilindro |
| Variante A (errores a span) **o** variante B (curva), nunca las dos | En A no se suman u_G ni u_l; en B no se suman s_r, s_d ni u(b̂) (planes, §2.4) |
| Un estudio a span no cubre la linealidad en otros niveles | Por eso hay presupuestos separados para QC y cero |
| Temperatura: u_st solo por la parte del intervalo no cubierta | §5.4 |
| Sesgo: corregir o ajustar si \|b̂\| > 2·u(b̂); si no, b_apl = 0 y se conserva u(b̂) | Regla común de los planes |

### 4.6 Fórmulas Excel

Las fórmulas se escriben con separador `,` (Excel en inglés). **En Excel en español el separador de argumentos es `;`** y los nombres cambian: AVERAGE → PROMEDIO, AVERAGEIFS → PROMEDIO.SI.CONJUNTO, COUNT → CONTAR, COUNTIFS → CONTAR.SI.CONJUNTO, SUM → SUMA, DEVSQ → DESVIA2, SUMXMY2 → SUMAXMENOSY2, SQRT → RAIZ, IF → SI, TRUNC → TRUNCAR, T.INV.2T → INV.T.2C, F.DIST.RT → DISTR.F.CD, T.TEST → PRUEBA.T.N, STDEV.S → DESVEST.M. Ejemplo: `=SQRT(MAX(0,(B5-B4)/B3))` se escribe `=RAIZ(MAX(0;(B5-B4)/B3))`.

**Disposición (un nivel por hoja; p = 10, n = 3, filas 2:31):** A = Ocasión (1…p), B = Analista ("A1"/"A2"), C = Fecha, D = Presentación (1…n), F = X_ref, G = Y, H = E.

| Celda | Contenido | Fórmula |
|---|---|---|
| H2 | Error | `=G2-F2` |
| I2 | Media de su ocasión | `=AVERAGEIFS($H$2:$H$31,$A$2:$A$31,A2)` |
| J2 | Cuadrado del desvío dentro de la ocasión | `=(H2-I2)^2` |
| K2 | Desvío de Y dentro de la ocasión | `=(G2-AVERAGEIFS($G$2:$G$31,$A$2:$A$31,A2))^2` |
| M2:M11 | Ocasiones 1…p | (números) |
| N2 | Ē_i | `=AVERAGEIFS($H$2:$H$31,$A$2:$A$31,M2)` |
| O2 | Analista de la ocasión | `=INDEX($B$2:$B$31,MATCH(M2,$A$2:$A$31,0))` |
| P2 | Media del analista | `=AVERAGEIFS($H$2:$H$31,$B$2:$B$31,O2)` |
| R2 | p | `=COUNT(M2:M11)` |
| R3 | n (verificar que es igual en todas las ocasiones) | `=COUNTIFS($A$2:$A$31,M2)` |
| R4 | MS_dentro = s_E² | `=SUM(J2:J31)/(R2*(R3-1))` |
| R5 | MS_entre | `=R3*DEVSQ(N2:N11)/(R2-1)` |
| R6 | s_d² (truncada) | `=MAX(0,(R5-R4)/R3)` |
| R7 | ν(s_d), Satterthwaite | `=IF(R5>R4,(R5-R4)^2/(R5^2/(R2-1)+R4^2/(R2*(R3-1))),0)` |
| R8 | s_r² de la indicación | `=SUM(K2:K31)/(R2*(R3-1))` |
| R9 | s_I | `=SQRT(R8+R6)` |
| R10 | b̂ | `=AVERAGE(H2:H31)` |
| R11 | s_m²/p | `=R5/(R2*R3)` |
| R12 | u_ref (de la cadena de referencia; entrada) | (valor) |
| R13 | u_q | `=0.01/SQRT(12)` |
| R14 | u_c | `=SQRT(R8+R6+R12^2+R11+R13^2)` |
| R15 | ν_eff | `=R14^4/(R8^2/(R2*(R3-1))+IF(R6>0,R6^2/R7,0)+R11^2/(R2-1))` |
| R16 | k | `=T.INV.2T(0.05,TRUNC(R15))` |
| R17 | U | `=R16*R14` |
| R18 | p del efecto de ocasión | `=F.DIST.RT(R5/R4,R2-1,R2*(R3-1))` |
| R19 | MS_A (anidado; a = 2, b = p/2) | `=(R2/2)*R3*DEVSQ(INDEX(P2:P11,MATCH("A1",O2:O11,0)),INDEX(P2:P11,MATCH("A2",O2:O11,0)))/(2-1)` |
| R20 | MS_D(A) | `=R3*SUMXMY2(N2:N11,P2:P11)/(2*(R2/2-1))` |
| R21 | p del analista (F_A = MS_A/MS_D) | `=F.DIST.RT(R19/R20,1,2*(R2/2-1))` |

Para comprobar MS_entre y MS_dentro puede usarse *Datos → Análisis de datos → Análisis de varianza de un factor* (con las ocasiones en columnas). Su salida es estática y solo sirve de verificación, no sustituye a las fórmulas. En R: `aov(E ~ factor(ocasion))` y `lme4::lmer(E ~ 1 + (1|analista/dia))`.

### 4.7 Ejemplo numérico resuelto (DATOS SINTÉTICOS)

> **Datos sintéticos, generados para este documento (`synth.py`, semilla 18). No son mediciones del cliente.** Se simuló un analizador de O3 a span (400 nmol/mol) con magnitudes parecidas a las reales de O3 (σ_r ≈ 0,45; σ_día ≈ 0,85; σ_A ≈ 0,35 nmol/mol). Por simplicidad se supone que la salida de referencia es estable dentro de cada ocasión, de modo que s_r(Y) = s_E. Para u_ref se usa, solo como ilustración, el valor del plan de O3 (1,264515 nmol/mol).

**Datos: E = Y − X_ref (nmol/mol), 2 analistas × 5 días × 3 presentaciones (p = 10 ocasiones)**

| Ocasión | Analista | Día | E₁ | E₂ | E₃ | Ē_i |
|---|---|---|---|---|---|---|
| 1 | A1 | 1 | 1,16 | 1,71 | 1,62 | 1,496667 |
| 2 | A1 | 2 | 0,57 | 0,09 | −0,14 | 0,173333 |
| 3 | A1 | 3 | 0,64 | 0,30 | 1,72 | 0,886667 |
| 4 | A1 | 4 | −1,28 | −0,44 | −0,14 | −0,620000 |
| 5 | A1 | 5 | 0,52 | −0,01 | 0,78 | 0,430000 |
| 6 | A2 | 1 | 1,98 | 2,07 | 2,65 | 2,233333 |
| 7 | A2 | 2 | −0,94 | −0,49 | −1,18 | −0,870000 |
| 8 | A2 | 3 | 0,81 | 0,64 | 0,73 | 0,726667 |
| 9 | A2 | 4 | 1,89 | 1,84 | 1,73 | 1,820000 |
| 10 | A2 | 5 | 3,00 | 2,86 | 2,54 | 2,800000 |

Media general b̂ = 0,907667. Medias por analista: A1 = 0,473333; A2 = 1,342000.

**Paso 1: ANOVA de un factor (ocasiones).**

| Fuente | SS | ν | MS | F | p |
|---|---|---|---|---|---|
| Entre ocasiones | 38,436203 | 9 | 4,270689 | 26,63 | < 10⁻⁶ |
| Dentro | 3,207533 | 20 | 0,160377 | | |

- s_r² = s_E² = 0,160377 → **s_r = 0,4005 nmol/mol** (ν = 20)
- s_d² = (4,270689 − 0,160377)/3 = 1,370104 → **s_d = 1,1705 nmol/mol**
- ν(s_d) = (4,270689 − 0,160377)² / (4,270689²/9 + 0,160377²/20) = **8,33** ≥ 8 ✔
- **s_I = √(0,160377 + 1,370104) = 1,2371 nmol/mol**, con ν(s_I) = 10,4
- s_m = √(4,270689/3) = 1,1931; s_m²/p = 0,142356

**Paso 2: ANOVA anidado (diagnóstico).**

| Fuente | SS | ν | MS | F | p |
|---|---|---|---|---|---|
| Analista | 5,659363 | 1 | 5,659363 | F_A = MS_A/MS_D = 1,38 | 0,27 |
| Día(analista) | 32,776840 | 8 | 4,097105 | F_D = MS_D/MS_E = 25,55 | < 10⁻⁶ |
| Residual | 3,207533 | 20 | 0,160377 | | |

- s_día² = (4,097105 − 0,160377)/3 = 1,312243 → s_día = 1,1455 (ν ≈ 7,4)
- s_analista² = (5,659363 − 4,097105)/15 = 0,104151 → s_analista = 0,3227 (**ν ≈ 0,07**: inutilizable con dos analistas)
- s_I (anidado) = √(0,160377 + 1,312243 + 0,104151) = 1,2557 nmol/mol (ν ≈ 8,5), prácticamente igual al del paso 1.
- **Conclusión:** el efecto de analista no es significativo frente a la variación entre días (p = 0,27) y la variación dominante es la del día. El presupuesto se basa en el paso 1. *Contraste:* una t de Welch con las 15 lecturas de cada analista da t = −2,10 y p = 0,047, es decir, un "efecto de analista" falso por seudorreplicación (§2.5).

**Paso 3: presupuesto a span (lectura individual, ocasión nueva).**

| Componente | Valor (nmol/mol) | u² | ν | % de u_c² |
|---|---|---|---|---|
| s_r (indicación) | 0,4005 | 0,160377 | 20 | 4,9 |
| s_d (entre ocasiones) | 1,1705 | 1,370104 | 8,33 | 41,9 |
| u_ref (referencia; ilustrativa) | 1,2645 | 1,598999 | ∞ | 48,9 |
| s_m/√p (media de 10 ocasiones) | 0,3773 | 0,142356 | 9 | 4,4 |
| u_q = 0,01/√12 | 0,0029 | 0,000008 | ∞ | 0,0 |
| **u_c** | **1,8088** | 3,271844 | | 100 |

- ν_eff = 3,271844² / (0,160377²/20 + 1,370104²/8,33 + 0,142356²/9) = **46,8** → ⌊ν_eff⌋ = 46 → **k = t₀,₉₇₅(46) = 2,013**
- **U = 2,013 × 1,8088 = 3,64 → 3,6 nmol/mol (0,91 %)**
- Sesgo: b̂ = 0,908 frente a 2·u(b̂) = 2·√(1,598999 + 0,142356) = 2,639. No es significativo: b_apl = 0 y u(b̂) se conserva en u_c.

**Comparación con la situación actual (datos reales de O3, 3 ocasiones).** Con s_r = 0,444 y s_d = 1,153 (ν = 2), el plan de O3 obtiene ν_eff = 12,96, k = 2,18 y U = 4,1 nmol/mol. Con magnitudes parecidas y 10 ocasiones: s_m²/p baja de 0,454 a 0,142 nmol²/mol², ν_eff sube a 47, k baja a 2,01 y U baja a 3,6 nmol/mol. Además, s_d queda estimada con ν ≈ 8 en lugar de 2. **Más ocasiones no "esconden" la variación entre días: la miden mejor y reducen la penalización por ignorancia.**

---

## 5. Relación con la temperatura

### 5.1 Qué hay hoy

- H4 no registra temperatura. H1 registra una temperatura "Ambiente" y otra "Shelter" por curva, constantes en las diez filas. Valores de la caseta: O3 23, 24 y 23 °C; SO2 24, 21 y 22 °C; CO 23, 21 y 21 °C (más `O51` = 32, probable errata); NO2 25,8, 23 y 22 °C. Ambiente: entre 18 y 23,2 °C.
- El rango declarado es "20–30 °C" (por ejemplo, O3 `H1!I15`, NO2 `H1!R15`) y no se indica si se refiere al ambiente o a la caseta. Los datos de la caseta cubren a lo sumo de 21 a 26 °C, y varias curvas tienen un ambiente de 18–19 °C, fuera del rango.

### 5.2 Las dos opciones

| | **A. Temperatura como factor dentro de la precisión intermedia** (variación natural registrada) | **B. Ensayo de sensibilidad aparte** (coeficiente b_st → u_st, estructura EN) |
|---|---|---|
| Qué es | Las ocasiones se reparten en días con la temperatura que haya; se registra y su efecto queda dentro de s_d | Se fuerza el analizador a temperaturas extremas y se mide el cambio de la indicación a cero y a span |
| A favor | No requiere equipo especial; representa las condiciones reales; incluye interacciones con otros factores; no hay riesgo de doble conteo si no se añade nada más | Cuantifica el efecto aunque el estudio no recorra el rango; separa una causa física con su propio coeficiente; permite extrapolar a otras estaciones o rangos; es la estructura de EN 14625 y EN 14211 |
| En contra | Solo cubre el intervalo realmente recorrido (aquí unos pocos °C); con 10–12 ocasiones no puede estimar b_st (la temperatura está confundida con el día); un estudio en una época estable subestima | Requiere cámara climática o control de la caseta con estabilización; mide la sensibilidad en condiciones artificiales; si además se mantiene s_d, parte del efecto se cuenta dos veces |
| Cuándo es suficiente | Si el intervalo de uso declarado está cubierto por el estudio | Si el intervalo de uso supera el del estudio, o si la covariable muestra tendencia |

### 5.3 Estructura normativa de temperatura (pruebas de aprobación de tipo)

- **EN 14625:2012 (O₃):** §8.4.9, Tabla 1 n.º 6 y el Anexo E/F describen el ensayo y tratamiento para la temperatura ambiente; sus cifras se mantienen aquí como referencia O₃, no se transfieren a SO₂/CO.
- **EN 14211:2012 (NO/NO₂):** §8.4.9 y Tabla 1 n.º 6 tratan temperatura ambiente; sus valores se mantienen para NO₂, no se transfieren a SO₂/CO.
- **EN 14212:2012 (SO₂):** el ensayo de temperatura ambiente está en §8.4.9, con ecuación (11), pp. 25–26; tres puntos: 0 °C, T_S,0 según Tabla 2 y 30 °C, en cámara climática. Para cada extremo se usa T_S,0→extremo→T_S,0; se miden tres veces individualmente a cero y span en cada punto, con estabilización; las lecturas T_S,0 se promedian para corregir deriva y se reporta el mayor coeficiente. Límite: **b_st ≤1,0 nmol/mol/K** (Tabla 1, pp. 17–18). La temperatura del gas se evalúa aparte en §8.4.8, ecuación (10), p. 25: 0 y 30 °C, tres mediciones a 70–80 % del rango y estabilidad en la entrada ≥30 min; **b_gt≤1,0 nmol/mol/°C** (Tabla 1).
- **EN 14626:2012 (CO):** el procedimiento equivalente está en §8.4.9, pp. 24–25 (no EN 14625): 0 °C, T_S,0 de Tabla 2 y 30 °C; retornos a T_S,0 desde cada extremo; tres mediciones individuales a cero y span en cada punto tras estabilización; promediar T_S,0 y reportar el mayor resultado. Límite **b_st≤0,30 µmol/mol/K** (Tabla 1, p. 17). La temperatura de gas se evalúa por separado en §8.4.8, p. 24; criterio **b_gt≤0,30 µmol/mol/°C** (Tabla 1, p. 16).
- **Presupuesto normativo:** las normas EN enumeran u_st y u_gt como componentes distintas de la incertidumbre de aprobación de tipo. Sus anexos de incertidumbre no son reemplazables por el análisis de covariable propuesto en §5.4. No usar fórmulas transcritas de otra norma/gas; para estimaciones locales se debe documentar de forma independiente la transformación del coeficiente a la distribución real de temperatura.
- Estas pruebas EN son de **aprobación de tipo**. Los diseños de precisión intermedia y la opción de registrar temperatura como covariable son decisiones propuestas para el laboratorio, no obligaciones de estas normas. Un ensayo local (p. ej. caseta a 20, 25 y 30 °C) caracteriza el equipo/alcance ensayado; no equivale a la secuencia EN ni a una aprobación de tipo.

### 5.4 Recomendación

1. **Hacer siempre la opción A** como parte del estudio de §3: registrar la temperatura de la caseta y de la celda en cada presentación y **analizarla como covariable**. Hacer una regresión de Ē_i frente a T̄_i (10–12 puntos) y graficar los residuos. Una pendiente significativa indica que la temperatura es una causa relevante: se investiga y se pasa al punto 2. Una pendiente no significativa **no demuestra** b_st = 0 (con un intervalo de pocos °C la potencia es muy baja).
2. **Hacer la opción B (ensayo de sensibilidad aparte) cuando el intervalo de operación declarado no esté cubierto por el estudio**, que es el caso actual (20–30 °C declarado frente a 21–26 °C observados). Diseño mínimo: tres temperaturas de la caseta (inferior, de referencia y superior del intervalo declarado), con la secuencia de EN 14625 §8.4.9 (T₀, T₁, T₀, T₀, T₂, T₀), estabilización completa en cada temperatura y ≥ 3 mediciones independientes a cero y a span. Se calcula b_st como en la norma (*verificar en la norma*).
3. **Para no contar dos veces el efecto**, hay dos alternativas (hay que elegir una y documentarla):
   - (a) **Restringir el alcance** de la incertidumbre al intervalo de temperatura cubierto por el estudio y no añadir u_st.
   - (b) **Añadir solo la parte no cubierta**, según esta propuesta del laboratorio (no es una fórmula EN): u_T,extra = |b_st| · √[max(0, ΔT_op² − ΔT_PI²)/12], con ΔT_op el ancho del intervalo declarado y ΔT_PI el recorrido durante el estudio, suponiendo distribución rectangular. Si se prefiere usar la forma EN de u_st para todo el intervalo, se declara que se **acepta un solapamiento conservador** con s_d.
4. Aclarar en el procedimiento **a qué temperatura se refiere** el rango "20–30 °C" (caseta o ambiente) y rechazar ocasiones fuera de él, o incluirlas de forma explícita en el estudio.

**Recomendación final:** el estudio de precisión intermedia con temperatura registrada es el instrumento principal y obligatorio. El ensayo de sensibilidad b_st es un complemento **aparte**, necesario mientras el intervalo declarado supere el recorrido en el estudio. Si se integra con la regla 3, no se cuenta dos veces.

---

## 6. Plantilla de registro y checklist de aceptación

### 6.1 Plantilla de registro (una fila por presentación)

| Columna | Contenido | Unidad / formato |
|---|---|---|
| ID_estudio | Código del estudio y gas | texto |
| Ocasión | 1…p | entero |
| Analista | A1 / A2 | texto |
| Fecha | dd/mm/aaaa | fecha |
| Hora_inicio / Hora_fin | de la ventana promediada | hh:mm |
| Orden | posición de la presentación en la secuencia sorteada | entero |
| Nivel | Cero / QC / Span | texto |
| C_nominal | 0 / 80 / 400 (CO: 0 / 5 / 40) | nmol/mol (µmol/mol) |
| X_ref | salida o lectura de referencia (media de la ventana) | nmol/mol (µmol/mol) |
| Y_ind | indicación del analizador (media de la ventana) | nmol/mol (µmol/mol) |
| E | Y_ind − X_ref (fórmula) | nmol/mol (µmol/mol) |
| s_ventana / N_ventana | desviación típica y número de lecturas en la ventana | — |
| T_caseta | temperatura del aire que rodea el analizador (termómetro calibrado, ID) | °C |
| T_celda / T_gas | diagnóstico del analizador | °C |
| P_celda | diagnóstico del analizador | kPa |
| HR_sala | humedad relativa | % |
| N_calibración | número y fecha del ajuste vigente | texto |
| Cilindro / lote | n.º de botella, certificado, presión de cabeza | texto |
| Equipos auxiliares | generador de aire cero, dilutor o calibrador, fotómetro (serie) | texto |
| Caudales | dilución y aire | mL/min |
| t_estab | tiempo de espera antes de la ventana | min |
| η_conv (solo NO2) | eficiencia del convertidor vigente | % |
| Incidencias | cualquier desviación; atípicos y su causa | texto |
| Firma | analista y revisor | — |

### 6.2 Checklist de aceptación del estudio

| N.º | Criterio | Cumple |
|---|---|---|
| 1 | Plan aprobado **antes** de empezar: niveles, p, n, calendario y secuencias sorteadas | ☐ |
| 2 | ≥ 10 ocasiones (recomendadas 12) en días distintos; cada analista en ≥ 5 días; un solo analista por día | ☐ |
| 3 | n ≥ 3 presentaciones independientes por nivel y ocasión, separadas por ≥ 4 tiempos de respuesta, sin ajustes | ☐ |
| 4 | Niveles: span y QC en todos los gases; cero en CO (y recomendado en el resto); NO2 por GPT | ☐ |
| 5 | Si el uso incluye recalibraciones, el estudio abarca ≥ 2 calibraciones rutinarias, registradas | ☐ |
| 6 | Registro completo de condiciones (§6.1) con valores medidos, no copiados; hora en cada presentación | ☐ |
| 7 | Ningún bloque de datos coincide con otra hoja o estudio (comprobación automática de duplicados) | ☐ |
| 8 | Fechas y analistas coherentes con los registros originales y con H1/H3 | ☐ |
| 9 | Análisis sobre **errores** E, por nivel; ANOVA de un factor con s_r, s_d, s_I y ν de Satterthwaite | ☐ |
| 10 | ν(s_d) ≥ 8 cuando s_d aporta > 30 % de u_c²; si no, se amplía el estudio | ☐ |
| 11 | Componente negativa tratada según §4.4 (s_d² = 0 declarado; sin valor absoluto) | ☐ |
| 12 | ANOVA anidado: F_A = MS_A/MS_D informado; si es significativo, investigado y corregido | ☐ |
| 13 | Pruebas de hipótesis, si se usan: bilaterales, con `p < α` o `\|t\| > t_crít`, Welch sin pre-test F, fórmulas vivas | ☐ |
| 14 | Temperatura: covariable analizada; intervalo cubierto declarado; b_st aparte si el intervalo declarado lo supera; regla de no doble conteo elegida (§5.4) | ☐ |
| 15 | Presupuesto: s_r una sola vez; s_E no sumada; u_ref añadida; variante A o B, no las dos; k = t₀,₉₇₅(⌊ν_eff⌋) | ☐ |
| 16 | Atípicos: investigados y documentados; ninguno eliminado sin causa técnica | ☐ |
| 17 | Informe (H6): describe los factores variados, el número de ocasiones, s_I y ν, y el alcance (banco, intervalo de temperatura, analizador concreto); no afirma "reproducibilidad en campo" | ☐ |
| 18 | Revisión independiente del cálculo (recálculo en una copia o en R) | ☐ |

---

### Anexo: reproducción de los cálculos

Scripts en `/tmp/claude-1000/-home-w421-w421-calaire-ea/ae2d125b-972b-40ca-afd6-1f4f75dca720/scratchpad/opus_pi/`:

- `xl.py`: lector de XLSX (XML).
- `dump.py`: volcado de las hojas.
- `dup.py`, `dup2.py`, `dup3.py`: búsqueda de bloques duplicados entre H4, H3 y H1.
- `stats_h4.py`: F, t de Student y de Welch, y ANOVA de dos series, sobre respuestas y errores.
- `h1anova.py`: ANOVA de las tres curvas.
- `temps.py`: temperaturas de H1.
- `synth.py`, `example.py`: ejemplo sintético y presupuesto.

Todos se ejecutan con `python -I` y la biblioteca estándar.

## 7. Criterios EPA: precisión de banco frente a QA de red

Se cotejó la plantilla del *QA Handbook Volume II*, Appendix D, rev. 1 (03/2017), PDF pp. 5–15. Sus resultados anuales de precisión/sesgo se estiman con controles QC unipunto del programa de monitoreo; no son el ANOVA de ocasiones de este estudio, no reemplazan la GUM ni se obtienen con la prueba t de dos series H4. La guía separa criterios **críticos**, **operativos** y **sistemáticos**; los valores no se convierten automáticamente en criterios contractuales o de banco.

| Gas | QC unipunto (cada 14 días) | Cero/span (cada 14 días) | Precisión/sesgo de red (anual/cuando corresponda a valor de diseño) | Cita QA Handbook App. D |
|---|---|---|---|---|
| O3 | ±7,1 % o ±1,5 ppb, lo que sea mayor | Cero ≤3,1 ppb/24 h y ≤5,1 ppb para >24 h–14 d; span ≤7,1 % | CV <7,1 % al 90 % CL; sesgo <±7,1 % al 95 % CL | QC/drift p. 5; CV/sesgo p. 7 |
| NO2 | ±15,1 % o ±1,5 ppb, lo que sea mayor | Cero ≤3,1 ppb/24 h y ≤5,1 ppb para >24 h–14 d; span ≤10,1 % | CV <15,1 % al 90 % CL; sesgo <±15,1 % al 95 % CL | p. 11; precisión/sesgo p. 13 |
| SO2 | ±10,1 % o ±1,5 ppb, lo que sea mayor | Cero ≤3,1 ppb/24 h y ≤5,1 ppb para >24 h–14 d; span ≤10,1 % | CV <10,1 % al 90 % CL; sesgo <±10,1 % al 95 % CL | p. 14; precisión p. 15 y sesgo p. 16 |
| CO | ±10,1 % | Cero ≤0,41 ppm/24 h y ≤0,61 ppm para >24 h–14 d; span ≤10,1 % | CV <10,1 % al 90 % CL; sesgo <±10,1 % al 95 % CL | QC/drift p. 8; precisión p. 9 y sesgo p. 10 |

Los porcentajes del QC de un punto de la hoja cliente (O3 ±7,1 %; NO2 ±10,1 %; SO2 y CO ±10,1 %) no deben confundirse con sesgo ni precisión anual. O3 coincide en porcentaje, pero el criterio EPA incluye alternativa absoluta ±1,5 ppb; SO2 también tiene esa alternativa. En NO2, la plantilla EPA indica ±15,1 % o ±1,5 ppb, lo que sea mayor: ±10,1 % del formato cliente es más estricto en porcentaje, pero no es el valor de QC EPA; los documentos cliente también reflejan conflicto ±10,1/±15,1 %, que se debe resolver por fuente. En CO, ±10,1 % coincide. La selección de un criterio más estricto requiere documentar origen, unidad, nivel de QC y regla de decisión; no se infiere una conformidad EPA ni se cambia retroactivamente la decisión de los datos sin aprobación. La plantilla da rango QC 0,005–0,08 ppm (5–80 ppb) para O3/NO2/SO2 y 0,5–5 ppm (= 0,5–5 µmol/mol) para CO; el QC del cliente, 5 µmol/mol (= 5 ppm), está en el límite superior del rango CO indicado y requiere verificar propósito/rango antes de aplicar el MQO.

### 7.1 Verificación EPA distinta de este estudio

El Appendix D también recomienda/indica en su bloque operativo una verificación multipunto con **cero y cuatro puntos ascendentes**, al instalar/recibir/ajustar/reparar/mover y después cada 182 días si el cero/span manual se revisa quincenalmente, o cada 365 días si se ejecuta continuamente a diario. Los puntos deben quedar dentro de <2,1 % o del límite absoluto aplicable respecto de la recta (O3/NO2/SO2: 1,5 ppb; CO: 0,03 ppm), lo que sea mayor; pendiente 1±0,05 se identifica como recomendación (O3 p. 5, CO p. 8, NO2 p. 12, SO2 p. 14). Evaluación anual por sitio: niveles 3–10 <15,1 %; niveles 1–2 <15,1 % o <1,5 ppb (O3/NO2/SO2), o <0,031 ppm (CO). Auditoría NPAP: 20 % de sitios por año; niveles 1–2 <1,5 ppb (O3/NO2/SO2) o <0,031 ppm (CO), otros niveles <10,1 % para O3 y <15,1 % para NO2/SO2/CO (O3 p. 5; CO pp. 8–9; NO2 p. 11; SO2 p. 14). Estas actividades son verificaciones/auditorías del programa, no ocasiones de precisión intermedia: no se incorporan como observaciones H4 ni reemplazan E1.

LDL y ruido se listan anualmente: O3 LDL <0,005 ppm estándar/<0,002 ppm bajo y ruido <0,0025/<0,001 ppm (p. 6); CO <0,4/<0,2 ppm LDL y <0,2/<0,1 ppm ruido (p. 9); NO2 <0,01 ppm LDL y <0,005 ppm ruido (p. 12); SO2 <0,002/<0,001 ppm LDL y <0,001/<0,0005 ppm ruido (p. 15). El Handbook recomienda realizar la prueba de LDL para confirmar el límite y obtener información de ruido. Estos umbrales no son un componente de U por sí mismos; el límite de detección, el ruido de E0 y s_r siguen siendo magnitudes distintas.

### 7.2 Consecuencia para el diseño y el cálculo

1. **Mantener dos evaluaciones separadas:** (a) E1 para s_r, s_d, s_I, sesgo y u de una lectura en banco en ocasión nueva; (b) análisis anual de precisión/sesgo a partir del historial QC si el alcance es monitoreo regulatorio EPA. El historial QC requerido no está reconstruido en el estudio actual.
2. **No comparar como idénticos** el residuo de multipunto EPA (respecto de recta, tolerancia 2,1 % o límite absoluto) con r_max/r_z EN (4 % y 5 ppb para gases en ppb; criterio de CO de EN en su unidad). EPA es más exigente en porcentaje que el 4 % EN, aunque los límites absolutos y las definiciones difieren; la aceptación se fijará en el protocolo antes de usar E3.
3. La verificación rutinaria EPA **cada 14 días** no equivale al control propuesto en E1 cada ocasión, a E4 de 24 h ni a las ventanas del estudio. Obtener los registros reales de cero, QC, span, auditoría, calibración y mantenimiento; si cambian datos incluidos, periodo representado o correcciones, evaluar el impacto en u_c y en la regla de decisión. No recalcular U ni añadir una fila de incertidumbre sin modelo.
4. El criterio CO ±0,41 µmol/mol citado en los planes es **deriva de cero de 24 h** según Appendix D (0,41 ppm = 0,41 µmol/mol), pero su interpretación como “criterio del libro” no lo convierte en límite de QC ni en criterio de cero bruto. El QC CO es ±10,1 %; el aire cero EPA es <0,1 ppm CO (QA Handbook p. 9; 40 CFR Part 50 App. C §4.3.2, PDF p. 3). El residuo EN r_z ≤0,50 µmol/mol es una magnitud distinta.
5. Para NO2, el Appendix D lista eficiencia del convertidor >96 % y nota que el intervalo 96–104,1 % es recomendación, citando 40 CFR Part 50 Appendix F (p. 11). El procedimiento CFR no está entre las fuentes verificadas; no evaluar la eficiencia histórica por esa mención aislada: **verificar en 40 CFR Part 50 Appendix F y aprobación de tipo**. Tampoco confundirla con la precisión/sesgo de red.
6. Para O3, la tabla remite a **40 CFR Part 50 Appendix D** para calibración, método que no está en las fuentes disponibles. La tabla resumida del QA Handbook no basta para declarar verificado ese apéndice regulatorio: mantener “verificar en 40 CFR Part 50 Appendix D”. El QA Handbook Appendix D citado en esta sección es otro documento.

### 7.3 Referencia CFR para calibración SO2/CO

40 CFR Part 50 App. A-1 especifica método UVF de fluorescencia ultravioleta para SO2 (§§1.1–2.1, PDF p. 1); exige patrón de transferencia ≥10 ppm en N2 trazable a SRM NIST, controles/mediciones de flujo ±2 %, aire cero sin respuesta detectable y <0,1 ppm aromáticos, span próximo al 80 % URL, puntos adicionales y linealidad con desviación ≤2 % del máximo ensayado (§§4.1–4.2.9, PDF pp. 2–4). App. C especifica método NDIR para CO (§§1.1–2.1, PDF p. 1); permite calibración dinámica por dilución de un cilindro o cilindros múltiples, flujos ±2 % trazables, cero <0,1 ppm CO y consideración de CO2 en el patrón para analizadores sensibles; requiere span próximo al 80 % URL, sugiere ≥3 puntos equiespaciados adicionales y desviación ≤2 % del máximo (§§4.1–4.4.7, PDF pp. 2–4). Estos criterios son de método de referencia; no son umbrales para estimar s_I. La secuencia ejecutada y los certificados/caudales del cliente no se pueden declarar consistentes con ellos sin SOP y evidencia primaria (A02, A05, C09); revisar los detalles y comparación EN en `propuesta_diseno_experimental.md` §14.1 y `verificacion_EPA_TRANSV.md`.

**Impactos pendientes:** decisión sobre la aplicabilidad regulatoria/contractual de los MQO; recuperación de registros QC, cero/span, auditoría, LDL, ruido y calibración; definición de cuál tolerancia de QC se aplica a NO2 y de la regla con incertidumbre; y validación del criterio de linealidad por rango. Si cualquiera de estos criterios restringe los datos o cambia el intervalo de uso, corrección o declaración de conformidad, revisar el presupuesto/regla; aquí no se han recalculado U ni presupuestos.
