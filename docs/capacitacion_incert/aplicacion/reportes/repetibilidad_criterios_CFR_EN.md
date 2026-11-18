# Repetibilidad: criterios de CFR y normas EN frente al formato del cliente

Fecha del análisis: 2026-10-21. Gases: O3, NO2, SO2 y CO.
Alcance: solo lectura de las fuentes del repo y de los cuatro libros del cliente. No se ha modificado ningún otro archivo ni ningún .xlsx, y no hay commit.

Convención: decimales con coma, como en el resto de los reportes del repo. Las páginas son las del PDF (verificadas con render o con el pie de página). Las cláusulas EN se citan por número de sección.

---

## Resumen

1. **Documentos con criterio de repetibilidad (o equivalente):**
   - **EN 14625, 14211, 14212 y 14626** (lab. §8.4.5): 20 mediciones individuales a cero y a c_t, ν = 19. Criterio de la Tabla 1 en unidades absolutas: O3 ≤1,0 / ≤3,0 nmol/mol; NO2 ≤1,0 / ≤3,0 nmol/mol; SO2 ≤1,0 / ≤3,0 nmol/mol; CO ≤0,3 / ≤0,4 µmol/mol (cero / c_t).
   - **EN, rutina (§9.3 y §9.5.1):** 10 mediciones a cero (§9.3) y a cero y span (§9.5.1), ν = 9, con criterios de acción en la Tabla 6 (cero: O3 ≥1,5 nmol/mol, NO2 y SO2 ≥1,0 nmol/mol, CO ≥0,5 µmol/mol; span: O3 ≥2,0 %, NO2 ≥0,75 %, SO2 ≥1,5 %, CO ≥3,0 % del span).
   - **40 CFR Part 53, Subparte B:** ruido (25 lecturas a cero y al 80 % URL, ν = 24; límite en ppm) y precisión (6 lecturas por nivel y día, 7 o 15 días, en % URL). Valores en la sección 1.
   - **QA Handbook App. D, O3, CO, NO2 y SO2:** no tiene ensayo de repetibilidad del analizador. Solo tiene precisión de QC de un punto (CV con 90 % CL), que no es repetibilidad.
2. **Hipótesis confirmadas:** QC de un punto (±7,1 % O3, ±10,1 % SO2 y CO, ±15,1 % NO2, cada 14 d; hay un criterio alternativo en ppb, lo mayor de los dos); App. D sin ensayo de repetibilidad; EN 8.4.5 con n = 20 y ν = 19; H1 con #DIV/0! en SO2 y CO; H3 aplica la banda al promedio y no compara s con ningún criterio; H3 de SO2 es copia exacta de H1.
3. **Hipótesis refutadas o corregidas:** H3 no usa porcentajes en cero (usa ppb o ppm absolutos); H3 de NO2, O3 y CO no es copia de H1; LIMITES sí registra la hora en la prueba de ruido; la norma EN de rutina usa n = 10, no solo n = 20; la banda de QC de NO2 en H3 es ±10,1 % y no ±15,1 %, y el propio informe del cliente dice ±15,1 %.
4. **¿Cumplirían los datos del cliente?** Con n = 10 y sin independencia demostrada, las cuatro series de H3 cumplen los criterios de rutina (Tabla 6) y los de precisión y ruido de Part 53. El criterio de tipo (Tabla 1, a c_t) no se puede evaluar, porque el cliente no midió a c_t. En cero, CO pasa como estimación puntual, pero su cota superior al 95 % (0,44 ppm) supera 0,3 µmol/mol.

---

## 0. Limitaciones de las fuentes

- **40 CFR Part 58, Apéndice A, no está en el repo.** Las fórmulas de la QC de un punto (d, CV y límites de confianza) no se pueden verificar en texto primario. Solo aparecen citadas en la plantilla de App. D del Handbook.
- Los apéndices de Part 50 (A-1, C, D, F) remiten a Part 53 para el desempeño de los analizadores. No definen un ensayo de repetibilidad propio.
- App. D: el texto del PDF de la plantilla AMTIC (`app_d_validation_template_version_03_2017_for_amtic_rev_1.pdf`) y el de `USEPA - Appendix D Air Quality Handbook.pdf` son el mismo documento (texto extraído idéntico).

---

## 1. Documento → ¿ensayo de repetibilidad?

| Documento | ¿Ensayo de repetibilidad? | Qué trae | Cita |
|---|---|---|---|
| **40 CFR Part 53, Subparte B** | **Sí** (ruido y precisión; la palabra "repeatability" no aparece en la subparte) | Ruido, LDL, deriva, tiempos de respuesta, interferentes y precisión. Ruido: n = 25 a cero y al 80 % URL, ν = 24. Precisión: P20 y P80, n = 6 por nivel y día, ν = 5, 7 o 15 días. Ver tabla 1.1 | §53.23(b) (p. 29); §53.23(c) LDL (p. 29–30); §53.23(e)(1)(vi) definición de precisión (p. 32); §53.23(e)(2) días (p. 33); §53.23(e)(9) procedimiento (p. 34–35); §53.23(e)(10)(vi) fórmula (p. 37); Tabla B-1 (p. 39) |
| **40 CFR Part 50, Apéndice A-1** (SO2, UVF) | No propio | Remite a las prestaciones de Part 53, Subparte B | §2.3 |
| **40 CFR Part 50, Apéndice C** (CO, NDIR) | No propio | Remite a la designación según Part 53 | §2.3 |
| **40 CFR Part 50, Apéndice D** (O3, UV) | No propio del analizador | §4.3.1: la desviación estándar de las medidas del fotómetro UV de calibración no debe superar el mayor de 0,005 ppm o 3 % (es un criterio del patrón, no del analizador) | §4.3.1 |
| **40 CFR Part 50, Apéndice F** (NO2) | No propio | Remite a Part 53 | Sección de aplicabilidad y principio |
| **40 CFR Part 58, Apéndice A** | **No verificado** (no está en el repo) | Según App. D, define la QC de un punto y los límites de precisión y sesgo | Citado en App. D (ver §2) |
| **QA Handbook Vol. II** (EPA-454/B-17-001) | No | Sec. 10: criterios de QC de un punto (PDF p. 103–104). Sec. 18: algoritmo de precisión para pares colocados (PM, no gases). Apéndice I (glosario, PDF p. 293): la precisión de analizadores automáticos se evalúa comparando la concentración conocida con la respuesta. Sec. 3 (PDF p. 35): definición general de precisión como concordancia entre mediciones repetidas | Ver sección 2 |
| **QA Handbook Vol. II, Apéndice D** (rev. 1, 03/2017) | **No** | Solo criterios de QC de un punto (CV con 90 % CL, sesgo con 95 % CL), ruido y LDL anuales (valores en la tabla 1.2) y, para patrones de transferencia de O3, desviación estándar < 0,005 ppm o 3,0 % (p. 6) | Ver sección 2 |
| **EN 14625:2012** (O3) | **Sí** | Lab.: 20 mediciones individuales a cero y a c_t (umbral de alerta horario), s por la fórmula (4), ν = 19. Tabla 1: s_r,z ≤1,0 nmol/mol y s_r,ct ≤3,0 nmol/mol. Campo/rutina: 10 mediciones a cero y a span tras calibrar, Tabla 6 | §8.4.5; §9.3; §9.5.1; Tabla 1 (§8.2); Tabla 6 (§9.4.2); definición de medición independiente (§3.15–3.16, separación ≥4 tiempos de respuesta) |
| **EN 14211:2012** (NO2) | **Sí** | Igual que EN 14625. El c_t de §8.4.5 es NO 500 ± 50 nmol/mol. Tabla 1: ≤1,0 y ≤3,0 nmol/mol (NO y/o NO2). Tabla 6: cero ≥1,0 nmol/mol y span ≥0,75 % | §8.4.5; §9.5.1; Tabla 1; Tabla 6 |
| **EN 14212:2012** (SO2) | **Sí** | Igual. c_t cerca del valor límite horario. Tabla 1: ≤1,0 y ≤3,0 nmol/mol. Tabla 6: cero ≥1,0 nmol/mol y span ≥1,5 % | §8.4.5; §9.5.1; Tabla 1; Tabla 6 |
| **EN 14626:2012** (CO) | **Sí** | Igual. c_t cerca del valor límite de 8 h. Tabla 1: ≤0,3 y ≤0,4 µmol/mol. Tabla 6: cero ≥0,5 µmol/mol y span ≥3,0 % | §8.4.5; §9.5.1; Tabla 1; Tabla 6 |

### 1.1 Part 53, tabla B-1 (p. 39), por gas

| Parámetro | Unidad | SO2 (std / bajo) | O3 (std / bajo) | CO (std / bajo) | NO2 (std) |
|---|---|---|---|---|---|
| Ruido S0 (cero) y S80 (80 % URL) | ppm | 0,001 / 0,0005 | 0,0025 / 0,001 | 0,2 / 0,1 | 0,005 |
| LDL | ppm | 0,002 / 0,001 | 0,005 / 0,002 | 0,4 / 0,2 | 0,010 |
| Precisión P20 y P80 (% URL, desviación típica) | % URL | 2 / 2 | 2 / 2 | 1,0 / 1,0 | 4 (P20) y 6 (P80) |

- Ruido: 25 lecturas a intervalos de 2 min, durante 60 min, a cero y al 80 % URL (§53.23(b)(2)(iii) y (vii)). S0 y S80 deben cumplir el mismo límite.
- Precisión: P = (1/URL)·√{(1/5)·[ΣPi² − (1/6)(ΣPi)²]}·100 %, con 6 lecturas por nivel y día (fórmula en la p. 37). Cada día tiene su P20 y su P80, y ambos deben cumplir (§53.23(e)(10)(vi)(C)). Notar que mide variación con tensión y temperatura cambiantes entre días (Tabla B-4), así que se parece más a precisión intermedia que a repetibilidad pura.

### 1.2 QA Handbook, App. D: criterios numéricos por gas

| Gas | QC de un punto (por chequeo, 14 d) | Precisión (CV, 90 % CL) | Sesgo (95 % CL) | Cero 24 h | Span | Ruido std / bajo (anual) |
|---|---|---|---|---|---|---|
| O3 | ±7,1 % o ±1,5 ppb, lo mayor (p. 5) | 7,1 % (p. 7) | ±7,1 % (p. 7) | ±3,1 ppb (p. 5) | ±7,1 % (p. 5) | 0,0025 / 0,001 ppm (p. 6) |
| CO | ±10,1 % (p. 8) | 10,1 % (p. 9) | ±10,1 % (p. 9) | ±0,41 ppm (p. 8) | ±10,1 % (p. 8) | 0,2 / 0,1 ppm (p. 9) |
| NO2 | ±15,1 % o ±1,5 ppb, lo mayor (p. 11) | 15,1 % (p. 13) | ±15,1 % (p. 13) | ±3,1 ppb (p. 11) | ±10,1 % (p. 11) | 0,005 ppm (p. 12) |
| SO2 | ±10,1 % o ±1,5 ppb, lo mayor (p. 14) | 10,1 % (p. 15) | ±10,1 % (p. 15) | ±3,1 ppb / ±5,1 ppb (p. 14) | ±10,1 % (p. 14) | 0,001 / 0,0005 ppm (p. 15) |

---

## 2. QC de un punto frente a "precisión" y "sesgo" de la EPA

### 2.1 Lo verificado

- **Límites de la QC de un punto:** el criterio es "percent difference" con un alternativo en ppb, lo mayor (Handbook Sec. 10, PDF p. 103; App. D p. 5, 8, 11, 14). Frecuencia cada 14 días. Rangos de QC: 0,005–0,08 ppm para O3, SO2 y NO2, y 0,5–5 ppm para CO (Sec. 10).
- **Precisión y sesgo:** App. D los reporta como "Precision (using 1-point QC checks)", con CV al 90 % CL, y "Bias (using 1-point QC checks)", con sesgo al 95 % CL. Calculados anualmente o cuando se necesita para valores de diseño. Se remiten a 40 CFR 58 App. A §3.1.1, §4(b), §4.1.2 (precisión) y §4.1.3 (sesgo). Ver tabla 1.2.
- **Definición operativa del Handbook (Apéndice I, PDF p. 293):** la precisión de analizadores automáticos se evalúa comparando la concentración conocida con la respuesta. Es decir, el dato de QC de un punto es en sí una medida de sesgo puntual.

### 2.2 Lo no verificado

- **Fórmula de d:** las fuentes del repo dicen "percent difference", pero no escriben la fórmula. La forma (medido − referencia)/referencia × 100 es plausible y coincide con el uso, pero no se ha leído en texto primario.
- **Fórmulas de CV, límite superior de 90 % y límite de sesgo de 95 %:** no están en el repo (solo en App. A §4, que no tenemos).

### 2.3 Veredicto sobre la hipótesis

| Afirmación | Veredicto |
|---|---|
| d = (medido − referencia)/referencia × 100 | No verificada (ver 2.2) |
| ±7,1 % O3; ±10,1 % SO2 y CO; ±15,1 % NO2 | **Confirmada**, pero el criterio es dual: lo mayor entre el porcentaje y 1,5 ppb (O3, SO2 y NO2). El formato del cliente omite el alternativo en ppb |
| Cada 14 días | **Confirmada** (App. D, Sec. 10) |
| Es una verificación de sesgo en un punto | **Confirmada** (es "percent difference" en un nivel) |
| "Precisión" = límite superior (90 %) del CV de la serie de QC | **Parcialmente confirmada**. App. D lo llama "CV < X % at 90 % CL, calculated annually". El cálculo exacto no se verifica |
| "Sesgo" = límite superior de la serie | **Parcialmente confirmada**. App. D: "95 % CL < ±X %". No se verifica si es unilateral o bilateral |
| Se parece más a precisión intermedia + sesgo que a repetibilidad | **Plausible, no verificada.** El CV se calcula con chequeos repetidos a lo largo de un año, no en una sesión, y el Handbook define la precisión de analizadores a partir de la comparación con concentración conocida. Es coherente con lo que dice App. D, pero la fórmula está en App. A |
| "Precisión" definida como repetibilidad (Sec. 3, PDF p. 35: concordancia entre mediciones repetidas) | Esa es la definición general del Handbook. La métrica EPA de gases (Apéndice I) es otra. No conviene confundirlas |

---

## 3. Lo que hace el cliente (H3 y H1, 4 libros)

Los libros están en `aplicacion/*.xlsx`. Se leyeron con zipfile y xml.etree. Las columnas de H3 son: zero (G = nominal 0; H = respuesta), span (K = calibrador; L = respuesta; nominal 400 ppb, o 40 ppm en CO), QC (O = calibrador; P = respuesta; nominal 80 ppb, o 5 ppm en CO). Las filas de datos son 10 (36–45 en O3; 38–47 en SO2 y CO; 37–46 en NO2).

### 3.1 Tabla de celdas por gas

| Libro (gas) | Datos (H3) | Resumen y fórmulas | Criterio (fila 49–51) | Observaciones |
|---|---|---|---|---|
| **O3** (1FXNS3SH) | H36:H45 (cero), K36:K45 / L36:L45 (span), O36:O45 / P36:P45 (QC) | Medias en fila 46 (`AVERAGE`). Desv. típica en fila 47 (`STDEV`), **excepto H47, que es un valor fijo** (0,0428952; coincide con el cálculo). RSD en K48 y O48 (`L47/L46*100`, `P47/P46*100`) | G49: `=SI(Y(H46>=-3,1;H46<=3,1);…)` (ppb absolutos). K49: 371,6–428,4 **fijos** (±7,1 % de 400). O49: 74,32–85,68 **fijos** (±7,1 % de 80). Veracidad en K52:K53 y O52:O53 | Medias 1,042 ppb (cero), 402,685 ppb (span), 79,993 ppb (QC). Sin #DIV/0! en H1 |
| **SO2** (12LN5R3M) | H38:H47; K38:K47; L38:L47; O38:O47; P38:P47 | Media fila 48; desv. típica fila 49 (fórmulas); CV de span en K50 (`L49/L48*100`) | G51: ±5,1 ppb. K51: 359,6–440,4 **fijos** (±10,1 %). O51: 71,92–88,08 **fijos** (±10,1 %) | **H3 zero y span son copias exactas de H1** (ver 3.2). H1: D55, D92 y D129 = #DIV/0! |
| **NO2** (1D1F3L0U) | H37:H46; K37:K46; L37:L46; O37:O46; P37:P46 | Medias fila 47. **L47, P47 y H48 son valores fijos** (coinciden con el cálculo). RSD en K49 (`L48/L47*100`) | G50: ±3,1 ppb. K50: 359,6–440,4 (±10,1 %). O50: 71,92–88,08 (±10,1 %) | **La banda de QC es ±10,1 %**, pero App. D fija ±15,1 % y el texto del propio libro (INFORME B48) dice «80 ppb ± 15,1 %». Inconsistencia interna. Los rótulos dicen "[NO]" y no "[NO2]". No es copia de H1 |
| **CO** (9MJV3D5A) | H38:H47; K38:K47; L38:L47; O38:O47; P38:P47 | Media fila 48; desv. típica fila 49; CV en K50 | G51: ±0,41 ppm. K51: 35,96–44,04 (±10,1 %). O51: 4,495–5,505 (±10,1 %) | Rótulos mezclados: "ppb" en F35 y K35, y "ppm" en T10 y en las celdas de datos. H1: D55, D92 y D129 = #DIV/0! |

Las bandas de la fila 49–51 se aplican a la **media de 10 lecturas**. El criterio de EPA se aplica a **un chequeo**. El cliente usa como bandas los límites de deriva de cero y de span de App. D, no criterios de repetibilidad.

### 3.2 Hipótesis verificadas

| Hipótesis | Veredicto | Evidencia |
|---|---|---|
| Toma 10 lecturas seguidas en una sesión, promedia y aplica la banda al promedio | **Confirmada en lo que se refiere a la banda.** "Seguidas" y "una sesión" no se pueden verificar en el libro: H3 no tiene hora, y solo hay una fecha por hoja | G49, K49, O49 usan promedios (H46, L46, P46) |
| Con esos mismos datos declara repetibilidad, exactitud y veracidad | **Confirmada** | Título de H3 (F27); columnas I/M/Q; filas 52–53 (veracidad). INFORME B48 y A57 concluyen "repetibles y reproducibles" con esos datos |
| Calcula s o RSD, pero la decisión es la banda sobre el promedio | **Confirmada** | Filas 47–48 (s y RSD) sin ningún criterio asociado |
| O3: K49 371,6–428,4; O49 74,32–85,68; G49 ±3,1; medias en K46:P46 | **Confirmada.** Las bandas son constantes escritas en la fórmula, no referencias a T11 (400) ni a T12 (80) | Ver 3.1 |
| No compara s_r con un criterio | **Confirmada** | No hay ninguna celda que compare una desviación típica con un límite |
| No declara ν | **Confirmada** | No hay n ni ν en H3 |
| No registra la hora de cada lectura | **Confirmada en H3, pero incorrecta en el libro entero.** LIMITES (hoja 2) sí tiene una columna **Hora** en la prueba de ruido (25 lecturas a intervalos de 2 min, K34:K58), y el cálculo usa n − 1 = 24 correctamente | Ver 3.3 |
| En cero usa porcentajes | **Refutada para H3.** Usa ppb o ppm absolutos (G49, G50, G51). **Sí hay porcentajes en cero en H1** (% error y CV en D55–D56), y son inválidos | G49, G50, G51; H1 D55:D56 |
| H1 da #DIV/0! en D55, D92 y D129 de SO2 y CO | **Confirmada.** Fórmula `ABS(D53-E53)/D53` con D = 0 nominal. O3 y NO2 no tienen errores | Escaneo de los 4 libros |
| En SO2 y NO2, los datos de H3 son copias de H1 | **Confirmada en SO2; refutada en NO2.** SO2: H3 H38:H47 = H1 E43:E52; H3 K38:K47 = H1 L43:L52; H3 L38:L47 = H1 M43:M52 (valores idénticos, en orden). NO2: ninguna serie de 10 valores de H3 coincide con H1 (H1 tiene bloques NO y NOx con valores distintos) | Comparación exacta |

Para completar: O3 y CO tampoco son copias de H1 (sus series de cero y de span difieren).

### 3.3 Otras observaciones

- **H1 de SO2 y CO:** el CV de cero (D56 = 23,4 % en SO2 y 24,7 % en CO) no tiene sentido como criterio, porque el cero tiene media casi nula. El criterio de cero debe ser en unidades absolutas.
- **LIMITES (hoja 2), prueba de ruido:** las fórmulas `SQRT(1/24*(ΣM − (ΣL)²/25))` son correctas (n − 1 = 24). Resultados: O3 S0 = 3,38e-5 ppm y S80 = 4,77e-4 ppm; SO2 S0 = 1,44e-5 ppm y S80 = 2,87e-4 ppm; NO2 S0 = 2,50e-5 ppm y S80 = 5,92e-4 ppm; CO S0 = 0,0195 ppm. Los S0 cumplen Part 53 (tabla B-1); los S80 de O3, SO2 y NO2 también. LDLMAX = 2·S es una convención del cliente. Part 53 define LDL como BL − BZ, debiendo ser ≥ 2·S0 (§53.23(c)(2)(iv)).
- **CO, prueba de ruido al 80 %:** la columna N (N34:N58) tiene valores de 0,04 ppm. La etiqueta dice "0,4 ppm" y el 80 % de 50 ppm URL son 40 ppm. El nivel de la prueba no es el 80 % URL. Hay que revisarlo.
- **Rótulos de unidades:** CO mezcla "ppb" y "ppm" (ver 3.1). NO2 usa "[NO]".
- **Bandas de cero:** coinciden con los límites de deriva de App. D (3,1 ppb; 5,1 ppb; 0,41 ppm), no con repetibilidad.

---

## 4. Criterio de repetibilidad aplicable por gas y comparación con los datos

### 4.1 Criterios

| Gas | Tabla 1 (tipo, n = 20, a cero y a c_t) | Tabla 6 (rutina, n = 10, cero y span) | Part 53 (ruido, n = 25; precisión, % URL) |
|---|---|---|---|
| O3 (EN 14625) | cero ≤1,0 nmol/mol; c_t ≤3,0 nmol/mol | cero ≥1,5 nmol/mol; span ≥2,0 % del span | ruido ≤0,0025 ppm (std), 0,001 (bajo); P20 y P80 ≤2 % URL |
| NO2 (EN 14211) | cero ≤1,0; c_t ≤3,0 nmol/mol (NO a 500 ± 50) | cero ≥1,0 nmol/mol; span ≥0,75 % | ruido ≤0,005 ppm; P20 ≤4 %, P80 ≤6 % URL |
| SO2 (EN 14212) | cero ≤1,0; c_t ≤3,0 nmol/mol | cero ≥1,0 nmol/mol; span ≥1,5 % | ruido ≤0,001 ppm (std), 0,0005 (bajo); P20 y P80 ≤2 % URL |
| CO (EN 14626) | cero ≤0,3 µmol/mol; c_t ≤0,4 µmol/mol | cero ≥0,5 µmol/mol; span ≥3,0 % | ruido ≤0,2 ppm (std), 0,1 (bajo); P20 y P80 ≤1,0 % URL |

Notas:
- Tabla 1 es un criterio de **aprobación de tipo** a c_t. Tabla 6 (con "≥") es un **criterio de acción** de rutina en el cero y en el span, aplicado con n = 10.
- En los criterios de tipo, el c_t es el nivel de valor límite. El span del cliente (400 ppb) no es c_t. Si se aplica la cifra absoluta de 3,0 ppb a un span de 400 ppb, es una comparación improcedente. Se incluye solo para ver el orden de magnitud.

### 4.2 Datos del cliente (H3, n = 10)

| Gas | Cero: media | Cero: s (IC 95 %) | Cero: Tabla 1 / Tabla 6 / ruido Part 53 | Span: s | Span: % del span / % URL | Span: Tabla 6 / P80 Part 53 |
|---|---|---|---|---|---|---|
| O3 | 1,042 ppb | 0,0429 ppb (0,030–0,078) | 1,0 / ≥1,5 / 2,5 ppb: cumple | 0,307 ppb | 0,077 % / 0,061 % | ≥2,0 %: cumple; ≤2 % URL: cumple |
| SO2 | 0,807 ppb | 0,189 ppb (0,13–0,34) | 1,0 / ≥1,0 / 1 ppb: cumple | 4,10 ppb | 1,03 % / 0,82 % | ≥1,5 %: cumple (1,03 % < 1,5 %); ≤2 % URL: cumple. La cifra absoluta de Tabla 1 (3,0 ppb) **no aplica al span** |
| NO2 | 0,558 ppb | 0,310 ppb (0,21–0,57) | 1,0 / ≥1,0 / 5 ppb: cumple | 0,595 ppb | 0,149 % / 0,119 % | ≥0,75 %: cumple; ≤6 % URL: cumple |
| CO | 0,136 ppm | 0,239 ppm (0,16–0,44) | 0,3 / ≥0,5 / 0,2 ppm: **0,239 > 0,2** (si se leyeran como ruido) | 0,0301 ppm | 0,075 % / 0,060 % | ≥3,0 %: cumple; ≤1,0 % URL: cumple |

- El cero de CO: s = 0,239 ppm cumple la Tabla 1 (0,3) como estimación puntual, pero su cota superior al 95 % (0,44) la supera. Sin la lectura de 0,80 ppm, s bajaría a 0,055 ppm. No se excluye nada, porque el libro no tiene criterio de exclusión.
- Los intervalos de confianza de s con ν = 9 son χ²: [s·√(9/19,02); s·√(9/2,70)].

### 4.3 Conclusión sobre el cumplimiento

- **Con n = 10 y sin independencia demostrada, sí cumplirían** los criterios de rutina (Tabla 6) y los de precisión y ruido de Part 53. Esto es un resultado aproximado: n = 10 da una incertidumbre grande sobre s.
- **Los criterios de tipo (Tabla 1 a c_t) no se pueden evaluar** con estos datos, porque el cliente no midió a c_t.
- **Independencia:** H3 no tiene hora, ni intervalos, ni tiempo de respuesta (τ) medido. Por tanto no se puede demostrar que las 10 lecturas sean independientes (EN §3.15–3.16). Las 10 lecturas miden ruido de corto plazo en una ventana, no repetibilidad.

---

## 5. Diseño mínimo correcto del ensayo de repetibilidad

### 5.1 Qué decide

Dos decisiones distintas, cada una con su criterio:

- **Rutina (verificación periódica de cero y span):** EN §9.3 y §9.5.1 con n = 10 (a cero, y a cero y span), ν = 9, y criterios de acción de Tabla 6.
- **Aprobación o caracterización (inicial o tras cambios):** EN §8.4.5 con n = 20 a cero y a c_t, ν = 19, y criterios de Tabla 1. Alternativa: Part 53 si se busca la designación FRM/FEM (ruido n = 25 y precisión P20/P80).

### 5.2 Niveles, n e independencia

- **Niveles:** cero (aire cero verificado); span ≈80 % URL (400 ppb de 500 para O3, SO2 y NO2; 40 ppm de 50 para CO); c_t para el ensayo de tipo (nivel de valor límite según EN 14625, 14211, 14212 y 14626; F-00 fija el valor).
- **n:** 10 (ν = 9) para rutina; 20 (ν = 19) para tipo. Ver F-00 para el número de ocasiones.
- **Independencia:** la norma (§3.15–3.16) exige que cada medición individual esté separada de la anterior por al menos cuatro tiempos de respuesta. Antes de la primera medición, esperar un tiempo de respuesta. Con el T90 del APOA-370 que cita E0 §3.2 (≤120 s, provisional, sin verificar aquí), cuatro tiempos son ≥8 min. Por tanto, un muestreo de 2 min (como en Part 53) **no es independiente** salvo que τ ≤ 30 s. Es un punto que hay que verificar con E0.
- **Registro:** hora de cada lectura (hh:mm:ss), nivel nominal, referencia, lectura del analizador, analista, fecha y condiciones. No se admiten ajustes manuales durante la serie. No hay exclusiones sin desviación aprobada.

### 5.3 Cálculo en Excel (interfaz en español)

Disposición: A = Nº; B = hora; C = nivel nominal; D = lectura del analizador; E = Δt respecto a la lectura anterior. Filas 5–14 para n = 10. Ej.: `τ` en s en la celda G2.

| Magnitud | Fórmula (interfaz en español) | Notas |
|---|---|---|
| n | `=CONTAR(D5:D14)` | |
| ν | `=CONTAR(D5:D14)-1` | |
| Media | `=PROMEDIO(D5:D14)` | |
| s_r | `=DESVEST.M(D5:D14)` | Mismo estimador que `STDEV` del libro |
| CV % (no en cero) | `=DESVEST.M(D5:D14)/PROMEDIO(D5:D14)*100` | |
| s en % del span | `=DESVEST.M(D5:D14)/400*100` | Usar 40 para CO |
| s en % URL | `=DESVEST.M(D5:D14)/500*100` | Usar 50 ppm para CO |
| IC 95 % inferior de s | `=DESVEST.M(D5:D14)*RAIZ(ν/INV.CHI(0,975;ν))` | ν en una celda |
| IC 95 % superior de s | `=DESVEST.M(D5:D14)*RAIZ(ν/INV.CHI(0,025;ν))` | |
| Independencia | `=SI(MIN(E6:E14)>=4*G2/86400;"OK";"NO INDEPENDIENTE")` | Δt en fracción de día |
| Criterio de tipo (≤) | `=SI(s_r<=L_tipo;"CUMPLE";"NO CUMPLE")` | L_tipo de tabla 1 |
| Criterio de acción (≥, rutina) | `=SI(s_r<L_acción;"CUMPLE";"ACCIÓN")` | L_acción de tabla 6; en span, en % |

En el libro original las funciones se guardan en inglés (`STDEV`, `AVERAGE`, `COUNT`, `IF`, `SQRT`, `CHISQ.INV`). En la interfaz en español se ven como `DESVEST`, `PROMEDIO`, `CONTAR`, `SI`, `RAIZ` e `INV.CHI`, con `;` como separador.

### 5.4 Reglas de decisión

1. Un criterio por magnitud: no se mezcla Tabla 1 (a c_t, absoluto) con Tabla 6 (en span, relativo).
2. Se informa n, ν, IC 95 % de s, fecha, hora, analista y referencia de cada lectura. Sin ν no hay decisión.
3. Si Δt < 4τ, el resultado se etiqueta como "ruido de corto plazo", no como repetibilidad EN.
4. El CV de cero no se usa como criterio (ver 3.3). El cero se evalúa en unidades absolutas.
5. Para los incumplimientos, se registra acción y no se excluyen lecturas.

### 5.5 Contradicciones con E0 (`propuesta_diseno_experimental.md`)

- **Contradicción 1 (independencia):** E0 §4 (fila "Ruido") pide "20 mediciones individuales consecutivas (ventanas τ)". La definición EN (§3.15–3.16) exige separar cada medición por ≥4 tiempos de respuesta. E0 §3.2 también pide ≥4τ entre ventanas. Son incompatibles: "consecutivas, ventanas τ" no cumple la definición. Hay que corregirlo a "separadas ≥4τ", o llamar "ruido" a la serie consecutiva.
- **Contradicción 2 (c_t de NO2):** E0 §2.3 define c_t para NO2 como "límite horario". EN 14211 §8.4.5 fija c_t = NO 500 ± 50 nmol/mol, porque no hay valor límite para NO. Es una diferencia real. Hay que decidir cuál aplicar y citarla.
- **Hueco 1 (rutina):** E0 no incluye los criterios de Tabla 6 (n = 10 a cero y span, con acción en % del span). Es el criterio que más se parece al formato del cliente y al uso de rutina.
- **Hueco 2 (Part 53):** E0 no menciona el ruido Part 53 (n = 25, 2 min) ni la precisión P20/P80. El cliente ya tiene la prueba de ruido en LIMITES.
- **Coherente:** E0 §2.3 (tabla 1 por gas) coincide con las cifras de EN que se verificaron aquí. Las fórmulas de s (N − 1) y el uso de ν son coherentes.

---

## Anexo: cifras del análisis

- **Zero O3, n = 10:** media 1,042; s = 0,0429 (ν = 9). CI 95 %: [0,0295; 0,0783].
- **Span O3:** media 402,685; s = 0,3066; 0,077 % del span y 0,061 % URL. CI 95 %: [0,211; 0,56].
- **Zero SO2:** media 0,807; s = 0,1885. CI 95 %: [0,130; 0,344].
- **Span SO2:** media 399,728; s = 4,101; 1,03 % del span y 0,82 % URL. CI 95 %: [2,82; 7,49].
- **Zero NO2:** media 0,558; s = 0,3095. CI 95 %: [0,213; 0,565].
- **Span NO2:** media 401,194; s = 0,5947; 0,149 % del span y 0,119 % URL. CI 95 %: [0,409; 1,09].
- **Zero CO:** media 0,136; s = 0,2389. CI 95 %: [0,164; 0,436].
- **Span CO:** media 40,098; s = 0,03011; 0,075 % del span y 0,060 % URL. CI 95 %: [0,0207; 0,055].
- **Chi-cuadrado (ν = 9):** χ²(0,025) = 2,700 y χ²(0,975) = 19,023.
