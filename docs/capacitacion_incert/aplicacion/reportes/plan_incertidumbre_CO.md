# Plan para una estimación de incertidumbre de CO

**Analizador:** HORIBA APMA-370, serie 9MJV3D5A (NDIR, 0–50 µmol/mol, resolución 0,01 µmol/mol). **Calibrador/dilutor:** Sabio 4010M, serie 33400918. **Aire cero:** HORIBA ZNV-7, serie 905405. **Cilindro de CO:** EI0081409, 2026 µmol/mol según el libro (SUPUESTO S2; certificado pendiente), certificado declarado 072722CA-1.
**Fuente de verdad:** `FO-AM-132-02 … Monoxido de carbono (CO) - 9MJV3D5A.xlsx`, leído en XML (fórmula y valor). Los recálculos son propios.
**Convenciones:** H1 = `1. LIN, CURV DE CAL Y SENSI`; H2 = `2. LIMITES`; H3 = `3. PRECI. (REPETI), EXA Y VER`; H4 = `4. PRECI. (PRECI INTERME)`; H5 = `5. INCERTIDUMBRE`; H6 = `6.INFORME`. 1 ppm ≡ 1 µmol/mol; 1 ppb ≡ 1 nmol/mol, no intercambiables numéricamente con ppm. En el texto se usa µmol/mol y, al citar una celda, la unidad del libro (ppm, salvo rótulo erróneo identificado). Personas: Analista 1/2.

---

## 1. Resumen ejecutivo

**Diagnóstico.** El analizador de CO muestra el desempeño más estable de los cuatro gases. A 10–40 µmol/mol, el error de las tres curvas (21–23/09/2026) es de +0,04 a +0,24 µmol/mol, con s por lectura ≤ 0,32. La incertidumbre a nivel de span queda dominada por la referencia (cilindro + dilución). El cálculo del libro, sin embargo, no es defendible:

1. **Suma lineal.** `H5!T104 = SUM(T99:U103)` = 0,011069. `H6!A59` declara "0,0112" y "2,24 %", aunque el valor calculado redondea a 0,0111 (2,21 %). Con RSS de las mismas filas daría 1,18 %.
2. **Tipo A.** `H5!Q40` combina las incertidumbres relativas de 10, 20, 30 y 40 µmol/mol de la curva 1.
3. **Resolución.** `H5!T89 = I18/SQRT(6)`, luego /40, ×2 y /200, en lugar de q/√12.
4. **Desplazamiento de cero.** La respuesta media de cero en las curvas es 0,480, 0,628 y 0,553 µmol/mol (`H1!E53`, `E90`, `E127`), por encima del propio criterio de cero de ±0,41 (`H3!G51`). Para el nivel de QC (5 µmol/mol) supone un 10 %. El presupuesto local de span no caracteriza ese término aditivo; **impide extrapolar el resultado a niveles bajos**.
5. **Unidades incoherentes** en H1, H2 y H3 (§4). El valor del cilindro, 2026 ppm, está confirmado como dato transcrito en `H1!N23`, `H5!T13` y `N26`; coincide con el año de los ensayos, pero **su valor certificado sigue PENDIENTE**.
6. **Precisión intermedia.** Las dos series de H4 tienen la misma fecha (`J32 = Q32` = 25/09/2026) y la selección F de QC es errónea.

**Resultado adoptado, provisional (§5, variante A), a 40 µmol/mol, lectura individual en banco en un día nuevo:** u_c = 0,244 µmol/mol; ν_eff = 1216,31 → 1216; k = 1,961917; **U = 0,48 µmol/mol (1,20 %)**, con supuestos de certificados y representatividad aún abiertos. La referencia aporta el 84,64 % de la varianza; b̂ = +0,092933 µmol/mol no es significativo. **Sensibilidad de curva B:** u_G(40) = 0,028618 y u_l = 0,396056 µmol/mol; entra el mayor, u_l, y resulta u_c,B = 0,455254, U_B = 0,892281 ≈ 0,89 µmol/mol (2,23 %). B no es la incertidumbre de predicción de una lectura individual. Se mantiene A por coherencia con el mensurando; B revela falta de ajuste que requiere validación antes de usar la curva. La memoria completa, incluidos ambos métodos, está en §5bis.

### Tabla de brechas

| Requisito del curso (marco transferible) | Estado | Evidencia en celda |
|---|---|---|
| Equipo, técnica, intervalo | Cumple | `H1!I10:I14`, `T10:T14` |
| Mensurando (punto, promedio de 1 h u 8 h, base seca/húmeda) | Falta | `H6!B14` genérico |
| Modelo NDIR y de dilución | Falta | `H5!D97:T105` sin ecuación |
| Trazabilidad (cilindro, MFC) con U y k | Parcial | `H5!T13:T16`; valor del cilindro por confirmar |
| Tipo A por nivel y entre días | Falla | `H5!F36:Q40` |
| Cero tratado en unidades absolutas | Falla | `H1!D55`, `D92`, `D129` = #DIV/0! |
| Resolución | Falla | `H5!T89` |
| Combinación, ν_eff, k | Falla | `H5!T104`, `T18 = 2` |
| Unidades | Falla | `H1!N15` "(ppb)"; `H3!G36`, `K36`, `O36` "(ppb)"; `H2!N33` "(0,4 ppm)" con lecturas de 0,040 |
| Regresión y residuos | Parcial | `H1!T44:T46`, …; residuo en cero +0,16 a +0,19 en las tres curvas |
| Pruebas F/t | Falla | `H4!P75`; `I101:I102`, `P101:P102` comparan p con t crítico |
| Ambiente | Parcial | Curva 3 a 19 °C (`H1!N117`) frente a "20–30" |
| Coherencia del informe | Falla | `H6!A59` 0,0112 frente a `H5!T104` 0,01107 |

---

## 2. Mensurando y modelo de medición

### 2.1 Mensurando

- **Etapa 1 (este plan):** fracción molar de CO, en µmol/mol, en el gas de ensayo entregado al puerto de muestra del APMA-370, dada por **una lectura individual** en las condiciones de verificación, a 40 µmol/mol.
- **Etapa 2:** promedio de campo (el periodo, 1 h u 8 h, lo define la regulación aplicable). Añade H2O, CO2, deriva del cero, T/P de la celda, línea y promediación.

### 2.2 Modelo físico (NDIR; conocimiento general, contrastado con EN 14626:2012 §5.2 y §7.2, pp. 11 y 14; arquitectura concreta, verificar en el manual)

Absorción IR en la banda de CO (≈ 4,6 µm), con Beer–Lambert en el IR:

x = −(k_B·T)/(σ_eff·L·P) · ln(I/I_ref)

El principio NDIR por absorción IR sí está respaldado para el método por 40 CFR Part 50 App. C §2.1 (PDF p. 1) y EN 14626:2012 §5.2 (p. 11). **SUPUESTO / verificar en el manual del APMA-370:** la afirmación de que la respuesta se linealiza por firmware y que el instrumento usa modulación con gas de referencia. No se encontró en el repositorio un manual del APMA-370 que permita atribuirle esas características; no se presentan como hechos confirmados. La expresión Beer–Lambert anterior describe el modelo ideal, no la implementación interna verificada.

- **Interferencia de H2O y CO2**, por solapamiento de bandas. Se compensa mediante filtro, modulación o corrección, y queda una incertidumbre residual.
- **Deriva del cero** y de la fuente o el detector.
- T y P de la celda.
- Residual de linealización.
- Calidad del aire cero (CO residual).

EN 14626:2012 identifica vapor de agua como interferente principal y también trata CO₂ e hidrocarburos (§7.2, p. 14). En la prueba de aprobación de tipo se ensayan por separado, en cero y c_t, H₂O 19 mmol/mol (criterio ≤1,0 µmol/mol), CO₂ 500 µmol/mol (≤0,5), NO 1 µmol/mol (≤0,5) y N₂O 50 nmol/mol (≤0,5); se corrige la dilución del interferente (§8.4.11, p. 26; Tabla 1, pp. 16–17). El APMA-370, la compensación de firmware y sus coeficientes residuales no quedan verificados por la norma: confirmar arquitectura/configuración con manual y datos del equipo.

### 2.3 Valor de referencia (dilución dinámica)

X = C_cil · Q_g/(Q_g + Q_a), con r = X/C_cil. A 40 µmol/mol, r = 40/2026 = 0,0197 y la sensibilidad relativa a los caudales es c = 0,980. A eso se suma el CO residual del aire cero. Las U relativas consignadas para los MFC permiten modelar u_ref bajo los supuestos de §5bis A.4; **no prueban** la calibración/medición efectiva de los caudales ni su conformidad con ±2 % de Appendix C.

### 2.4 Modelo operacional del presupuesto (común a los cuatro gases)

C = I − b̂ + δ_r + δ_d + δ_q, con u²(C) = s_r² + s_d² + u²(b̂) + u_q² y u²(b̂) = u_ref² + s_m²/3. Para el día k y lectura j, X_kj es la referencia e I_kj la indicación; E_kj = I_kj − X_kj **con signo**. s_r es la desviación agrupada de las indicaciones dentro de cada día (ν = 27); s_E es la desviación agrupada de los errores dentro del día; s_m es la desviación de las tres medias diarias de E (ν = 2); s_d = √max(0; s_m² − s_E²/10) representa un día nuevo (ν = 2, aproximación). u_ref es la incertidumbre de la referencia en la media de span y u_q = q/√12 la resolución. Las δ son efectos residuales de esperanza cero y sensibilidad 1. Para b̂ la sensibilidad es −1; el signo no cambia su contribución cuadrática.

**Regla de sesgo:** si |b̂| > 2·u(b̂), ajustar o corregir; si no, adoptar corrección 0 conservando u(b̂). **Sin doble conteo:** s_E se usa solo para descontar el ruido dentro del día al estimar s_d, no como otra fila. s_d² + s_m²/3 representa la variación del día nuevo más la incertidumbre de la media de los tres días de calibración; no dos estimaciones independientes de la misma repetibilidad. Su combinación y los grados efectivos son una aproximación de componentes de varianza, condicionada a independencia y representatividad (SUPUESTO). Si no se acepta esta interpretación, no aprobar A: revisar el mensurando y evaluar B con sus limitaciones. Las especificaciones del manual sirven como control y **no se suman** a las componentes empíricas.

### 2.5 Curva de calibración: dos métodos

Se usan **los 150 pares individuales**, tres jornadas × cinco niveles (0, 10, 20, 30, 40 ppm) × diez lecturas, no solo quince medias. Se incluyen las treinta lecturas de cero. OLS sin ponderar: y_i = a + b·X_i + e_i; X es referencia, y indicación, a intercepto (µmol/mol), b pendiente (adimensional). Se trata X como fijo **solo en el ajuste** y se supone varianza residual homogénea e independencia (SUPUESTO); u_ref se incorpora después como fuente común, no se reduce por √150.

- **GUM, Anexo H.3, adaptación a recta media:** X̄ e ȳ son medias de todos los pares; Sxx = Σ(X_i−X̄)², Sxy = Σ(X_i−X̄)(y_i−ȳ), b = Sxy/Sxx, a = ȳ−bX̄ y s_res = √[Σe_i²/(n−2)]. u(b) = s_res/√Sxx; u(a) = s_res√[ΣX_i²/(nSxx)]; r(a,b) = −X̄√n/√ΣX_i². En t₀ = 40 µmol/mol, u_y² = s_res²[1/n+(t₀−X̄)²/Sxx] = u(a)²+t₀²u(b)²+2t₀r(a,b)u(a)u(b). Centrar X anula la covarianza sin cambiar u_G. **u_G es incertidumbre de la respuesta media ajustada**, no de una lectura futura; para esta última hay dispersión residual adicional. No se aplica aquí una calibración inversa (I−a)/b ni sus sensibilidades.
- **Falta de ajuste y relación con EN 14626:2012:** para el ensayo normativo, §8.4.6 (p. 23) pide seis o más concentraciones incluyendo cero, distribuidas entre 0–95 % del rango de certificación, en secuencia 80 %, 40 %, 0 %, 60 %, 20 % y 95 %, con ≥5 mediciones individuales por nivel; esperar ≥4 tiempos de respuesta tras cambios y mantener la incertidumbre relativa de las razones de dilución <1,5 %. Annex A.1–A.2 (pp. 48–49) incluye todos los puntos en la recta y evalúa los residuos medios de cada nivel; la separación entre residuo de cero r_z y máximo relativo r_max procede de los criterios de Tabla 1 (3a y 3b). El criterio de Tabla 1 es r_max ≤4,0 % y r_z ≤0,50 µmol/mol (pp. 16–17). La fórmula EN de la componente estándar de falta de ajuste sí existe: E.11 (p. 62), con r_max, límite de 8 h y divisor √3. En E.11 entra l_8h, el límite de 8 h, no c_t; la norma no da su valor numérico (remite a la Directiva 2008/50/CE; con el factor de §10 de la norma, 1 mg/m³ = 0,86 µmol/mol, 10 mg/m³ serían ≈8,6 µmol/mol, a confirmar). Aquí se usa c_t=40 µmol/mol: el u_l del plan es impacto pendiente (§5bis C) y no se recalcula. El diseño local de cinco niveles para análisis de sensibilidad solamente; ni el cálculo ni el r_z=0,172931 demuestran conformidad. El cero bruto (0,480–0,628 µmol/mol) no es el residuo de regresión r_z ni, por sí mismo, demuestra incumplimiento EN.
- **Variantes locales, no filas acumulables:** A usa s_r, s_d, u(b̂), u_q; B usa u_curva=max(u_G;u_l), más u_ref y u_q. La regla max y el no añadir otros términos son decisiones de modelo pendientes de aprobación, no prescripciones de EN 14626. El presupuesto de aprobación de tipo de EN lista repetibilidad, falta de ajuste y demás influencias (Annex E.2–E.4, pp. 56–60; Tabla E.2 en p. 59) y combina las componentes estándar en cuadratura (E.3); usa k=2 (E.4, p. 60). Sus U/ν no validan el presupuesto A/B de esta lectura local a 40 µmol/mol. Si se busca afirmar conformidad con EN, definir primero el mensurando normativo y reconstruir ese presupuesto; no recalcular ni sustituir U en este plan hasta que el responsable apruebe el modelo. La regla max sigue siendo una sensibilidad local, no identidad GUM.

La curva se estudia para interpolar **dentro del intervalo ensayado hasta el punto de reporte de 40 µmol/mol** (extremo superior nominal), no para extrapolar fuera de ese intervalo ni trasladar U(40) a niveles bajos no verificados (1 y 5 µmol/mol). El cero revela un término aditivo. La elección provisional de A y la sensibilidad B se justifican en §5; §5bis permite reproducir ambos métodos sin otra guía.

### 2.6 Alcance normativo y criterios de desempeño EN 14626:2012

Criterios clave de aprobación de tipo: repetibilidad s_r,z ≤0,3 µmol/mol en cero y s_r ≤0,4 µmol/mol en c_t, con 20 mediciones por nivel (§8.4.5, p. 22; Tabla 1, pp. 16–17); falta de ajuste r_max ≤4,0 % y residuo en cero r_z ≤0,50 µmol/mol, bajo el diseño de §2.5 (Tabla 1; §8.4.6, p. 23; Annex A, pp. 48–49). Influencias: presión b_gp≤0,70 µmol/mol/kPa; temperatura de gas b_gt≤0,30 µmol/mol/°C; temperatura ambiente b_st≤0,30 µmol/mol/K; tensión b_V≤0,30 µmol/mol/V (Tabla 1, pp. 16–17; §§8.4.7–8.4.10, pp. 23–25). Interferentes y concentraciones están en §2.2. Otros criterios de Tabla 1 incluyen promediación ≤7 %, reproducibilidad de campo ≤5 % del promedio de 3 meses, deriva de 12 h en cero/span ≤0,10/0,60 µmol/mol, deriva de largo plazo ≤0,50 µmol/mol en cero y ≤5 % del máximo del rango en span, tiempo de respuesta de subida/bajada ≤180 s (diferencia ≤10 s), diferencia de puertos ≤1 %, disponibilidad >90 % y periodo desatendido de 3 meses (o el menor del fabricante, no menor de 2 semanas) (Tabla 1, pp. 16–17; §§8.4.3–8.4.4, 8.4.13, pp. 21–26).

La temperatura normal de ensayo es 20–23 °C, estabilidad ±2 °C (Tabla 2, p. 19), y no establece el rango general 20–30 °C mencionado en el libro: confirmar ese rango en certificado/manual aplicable. La incertidumbre expandida del gas de prueba debe ser ≤3 % en ensayo de laboratorio y ≤5 % en campo (§8.4.2.3, p. 19; §8.5.3, p. 30).

Para aprobación de tipo, Annex E.2–E.4 (pp. 56–60) enumera las componentes de laboratorio (incluida repetibilidad, falta de ajuste, condiciones ambientales, interferentes, promedio, puerto y gas de calibración), las combina en cuadratura y fija k=2. La extensión laboratorio-campo añade reproducibilidad de campo y deriva de largo plazo (Tabla E.5, p. 70; E.28, p. 71); Annex F trata el uso de campo de 8 h (pp. 75–82). Esto no es la incertidumbre de la lectura individual a 40 µmol/mol estimada provisionalmente aquí. Las variantes A/B y k obtenido por Welch–Satterthwaite son decisiones locales de modelo, no prescripciones EN; su impacto no se recalcula en este documento (§5bis C).

La referencia del libro a 40 CFR Part 50, App. C (`H6!I16`) corresponde al método FRM de CO por NDIR y su procedimiento de calibración; 40 CFR Part 53 determina designación FRM/FEM y requisitos de detección, mientras que 40 CFR Part 58, App. A cubre QA/QC del monitoreo. No son intercambiables con EN 14626 ni se aplican automáticamente a una verificación de banco sin definir el alcance regulatorio. Los criterios operativos del QA Handbook que siguen son plantillas y recomendaciones; no convertirlos todos en límites reglamentarios. Ver también el registro `verificacion_EPA_CO.md`.

### 2.7 Contraste con EPA: CO (40 CFR Part 50, Appendix C; QA Handbook Vol. II, Appendix D)

**Principio y calibración.** Appendix C describe NDIR: absorción IR por CO, con filtro de gas CO y trayectoria óptica diferencial; configuraciones ópticas y compensaciones adicionales pueden reducir interferencias de H₂O/CO₂ y deriva. La técnica permite distintas arquitecturas, por lo que no confirma que el APMA-370 use una arquitectura concreta (40 CFR Part 50, App. C §§2.1–2.2 y 3.1, PDF pp. 1–2). La afirmación de que el firmware linealiza una respuesta no lineal y de que el equipo emplea modulación con referencia debe permanecer como **verificar en el manual/datos del APMA-370**; Appendix C no lo especifica.

Appendix C §4.1 admite calibración dinámica multipunto por dilución cuantitativa de un cilindro certificado con aire cero o con varios cilindros certificados (PDF p. 2). En el método de dilución, los caudales de gas y dilución deben mantenerse y medirse dentro de ±2 %, con trazabilidad NIST; se requiere mezcla adecuada y manifold inerte, sin caída de presión significativa y próximo a presión atmosférica (§§4.2.1–4.2.5, pp. 2–3). El gas patrón debe ser trazable a SRM NIST (§4.3.1, p. 3); el aire cero debe estar libre de contaminantes y contener <0,1 ppm CO (§4.3.2, p. 3). El procedimiento estabiliza y ajusta cero, genera aproximadamente 80 % del URL para ajustar span y luego recomienda al menos tres puntos adicionales equiespaciados en el resto de escala; se ajusta recta y ningún punto debe desviarse >2 % de la concentración máxima ensayada (§§4.4.5–4.4.7, p. 4). La alternativa de múltiples cilindros no requiere dilución (§§4.5.1–4.5.3, p. 4).

El diseño de este libro (0, 10, 20, 30 y 40 µmol/mol frente a rango 0–50 µmol/mol) es **compatible en número/distribución de puntos** con cero, un punto de span a 80 % URL y cuatro puntos ascendentes equiespaciados; numéricamente 1 ppm = 1 µmol/mol. Pero los registros disponibles no prueban estabilidad, gases/aire cero conformes, trazabilidad/calibración de caudales, mezclado, caudal total, presión del manifold ni la prueba de desviación de la recta; la consistencia integral del procedimiento del cliente queda **pendiente**. Las incertidumbres de los MFC en el libro no demuestran por sí mismas el criterio de exactitud/operación de Appendix C.

**Criterios de calidad y frecuencias del QA Handbook.** La tabla CO de Appendix D distingue criterios críticos, operativos y sistemáticos; Appendix C §4.6 remite a Appendix D para frecuencia mínima y criterios, aunque en el texto de CFR figura “page 5 of 30” (remisión editorial antigua; la plantilla CO de la revisión 1 suministrada está en p. 8 de 54).

| Criterio CO | Clase en plantilla | Frecuencia / aceptación | Base y aplicación |
|---|---|---|---|
| QC de un punto, un analizador | Crítico | Cada 14 días; diferencia porcentual <±10,1 %; rango QC 0,5–5 ppm | QA Handbook Vol. II, App. D, p. 8; cita 40 CFR Part 58 App. A §3.1.1; el umbral/rango se identifica como recomendación basada en DQO, no como límite literal de CFR. |
| Deriva de cero/span | Crítico | Cada 14 días; deriva cero <±0,41 ppm en 24 h y <±0,61 ppm entre >24 h y 14 días; span <±10,1 % | QA Handbook Vol. II, App. D, p. 8; referencia a QA Handbook §12.3 y recomendación. El ±0,41 ppm del libro coincide con el límite de deriva de cero a 24 h, no con el QC de un punto. |
| Evaluación anual de desempeño, analizador individual | Operativo | Cada sitio, cada 365 días y una vez/año calendario; niveles de auditoría 3–10 <±15,1 %; niveles 1–2 <0,031 ppm o <±15,1 % | QA Handbook Vol. II, App. D, p. 8; 40 CFR Part 58 App. A §3.1.2; recomendación AMTIC para tres concentraciones sin contar cero. |
| Auditoría federal (NPAP) | Operativo | 20 % de sitios por año calendario; niveles 1–2 <0,031 ppm; otros niveles <±15,1 % | QA Handbook Vol. II, App. D, p. 8; 40 CFR Part 58 App. A §3.1.3 y NPAP QAPP/SOP. |
| Verificación/calibración multipunto | Operativo | Al recibir, ajustar, reparar, instalar o mover; cada 182 días (2/año) si cero/span manual quincenal; anual si cero/span continuo diario. Cero + 4 puntos ascendentes; puntos <±2,1 % o <0,03 ppm de la recta de mejor ajuste, lo que sea mayor; pendiente 1±0,05 | QA Handbook Vol. II, App. D, p. 8; procedimiento de 40 CFR Part 50 App. C §4. La pendiente y tolerancias de la plantilla están marcadas como recomendación, no criterio literal de Appendix C. |
| Cilindros y aire cero | Operativo | Todos los cilindros: trazabilidad NIST. Aire cero: verificación anual, CO <0,1 ppm | QA Handbook Vol. II, App. D, p. 9; 40 CFR Part 50 App. C §§4.3.1–4.3.2. |
| Dilutor/generador de gas | Operativo | Anual o tras fallo de QC de un punto/evaluación; exactitud <±2,1 % | QA Handbook Vol. II, App. D, p. 9. La propia plantilla atribuye este valor a una recomendación basada en SO₂, 40 CFR Part 50 App. A-1 §4.1.2: **no presentarlo como requisito CO de Appendix C**; verificar contra procedimiento, certificados y QA plan aplicables. |
| Ruido y LDL (FRM/FEM) | Operativo | Anual; ruido <0,2 ppm (rango estándar) o <0,1 ppm (rango bajo); LDL <0,4 ppm (estándar) o <0,2 ppm (bajo) | QA Handbook Vol. II, App. D, p. 9; remite a 40 CFR Part 53 §§53.23(b)–(c) y §53.20, Tabla B-1. Appendix D recomienda hacer la prueba; confirmar clase/rango y aplicabilidad FRM/FEM antes de usar límites. No derivar el LDL del presupuesto de incertidumbre. |
| Precisión (QC de un punto) | Sistemático | Calcular anualmente y cuando corresponda a estimaciones de valor de diseño; límite de confianza 90 % para CV <10,1 % | QA Handbook Vol. II, App. D, pp. 9–10; 40 CFR Part 58 App. A §§3.1.1, 4(b), 4.1.2. |
| Sesgo (QC de un punto) | Sistemático | Calcular anualmente y cuando corresponda a estimaciones de valor de diseño; límite de confianza 95 % <±10,1 % | QA Handbook Vol. II, App. D, p. 10; 40 CFR Part 58 App. A §§3.1.1, 4(b), 4.1.3. |

**Discrepancia con el formato del cliente.** Para CO, el ±10,1 % corresponde al QC de un punto quincenal (y al criterio de sesgo de la plantilla); ±15,1 % aparece en la evaluación anual de desempeño para ciertos niveles de auditoría, no reemplaza el QC de un punto. El criterio absoluto ±0,41 ppm es deriva de cero de 24 h. Por tanto, cualquier rótulo del formato que asigne ±15,1 % al QC de un punto está **corregido** a ±10,1 %; mantener ±15,1 % únicamente para la auditoría/niveles donde aplica. Los porcentajes ±7,1 % de O₃ (p. 5) y ±15,1 % de NO₂ (p. 11) no son criterios de QC transferibles a CO; la tabla CO suministrada especifica ±10,1 %.

El plan actual solo tiene curvas de banco y no contiene comprobaciones quincenales, auditorías de sitio, verificaciones anuales, ruido/LDL ni los cálculos de precisión/sesgo de monitoreo. No declarar cumplimiento regulatorio ni reinterpretar el U de 40 µmol/mol como conformidad con esos MQO. **Impacto pendiente, sin recalcular:** decidir si el uso es FRM/FEM o contractual/regulatorio, comprobar procedimiento/rango y criterio de aceptación del cliente, y completar QC, auditorías y registros con su frecuencia; una eventual desviación del cero o de calibración puede afectar la validez de lecturas y la regla de decisión en niveles bajos.

---

## 3. Evidencia que debe conseguir el cliente

**Imprescindible**

| Evidencia | Para qué |
|---|---|
| Certificado del cilindro EI0081409: **valor real** (¿2026 µmol/mol?), U, **k**, fecha y vigencia. El código 072722CA-1 sugiere una fecha de 2022 | u_ref (84,64 % de la varianza en A); estabilidad a 4 años |
| Certificados de los MFC del 4010M (U, k, caudales usados) | Sensibilidades de la dilución |
| Registro del cero: procedimiento, aire cero (ZNV-7: eficiencia del oxidador de CO) y ajustes de cero durante los ensayos | Explicar 0,48–0,63 µmol/mol de cero |
| Configuración del APMA-370: rango, integración, compensaciones de H2O, CO2 y T/P | Definir la lectura y las fuentes residuales |
| Unidades originales de las lecturas de span de H2 (0,040) | Corregir el ruido de span |
| Fechas y analistas reales de H4 | Precisión intermedia |

**Recomendable:** ensayo de H2O/CO2 (aire húmedo y CO2 ambiente); historial de deriva del cero; verificación a 0, 1 y 5 µmol/mol para el intervalo bajo; comparación interlaboratorio.

---

## 4. Correcciones al Excel (copia controlada; no modificar el original)

| Prio. | Celda | Problema verificado | Corrección |
|---|---|---|---|
| 1 | `H5!T104` | `=SUM(T99:U103)` | `=SQRT(SUMSQ(...))` sobre filas estándar y depuradas del mismo nivel |
| 1 | `H5!F36:Q40`, `T99` | Cuatro niveles combinados, solo la curva 1 | Por nivel: s_r, s_d y u(b̂) (§5) |
| 1 | `H5!T100:T103` | Cilindro y MFC sumados linealmente como %; valores ya divididos por 200 (un k = 2 y la conversión de %) | Partir de las U originales de `T14:T16`: u_rel,ref = √[(U_cil/k)² + (c·U_g/k)² + (c·U_a/k)²], con c = 0,980257 y los k de certificado (U/(100·k) una sola vez); resolución desde `I18`, no desde `T102`. No volver a dividir una contribución estándar por 2 |
| 1 | `H6!A59` | "0,0112" y "2,24 %" (el valor calculado es 0,01107) | Declarar nivel, u_c, ν_eff, k, U y alcance |
| 1 | `H5!T13`, `N26`; `H1!N23` | 2026 µmol/mol (coincide con el año) | Confirmar con el certificado |
| 1 | `H5!N15:T16`, `R100:R101` | D6: riesgo de intercambiar las salidas del calibrador | Confirmado por rótulos y enlaces: `N16` gas → `T16` = 0,42 %, `R100=T16`; `N15` aire → `T15` = 0,54 %, `R101=T15`. Son **U relativas de caudales**, no valores Q_g/Q_a; los caudales reales están PENDIENTES |
| 1 | `H1!D43:M52`, `D80:M89`, `D117:M126` | La memoria necesita los 150 pares, no un rango continuo de span ni las quince medias | Construir los vectores propuestos de §5bis A.1; span solo `L43:M52`, `L80:M89`, `L117:M126`. No usar filas intercaladas |
| 1 | `H1!T44:T46`, `T81:T83`, `T118:T120` | Regresiones separadas de cinco medias; no dan s_res ni u(a)/u(b) del ajuste global | Conservarlas como diagnóstico diario; calcular OLS sobre 150 pares, covarianza y residuos por nivel (§5bis B.1–B.4) |
| 1 | `H1!E53`, `E90`, `E127`; `H3!G51` | El cero no entra como porcentaje. El ±0,41 ppm es el umbral local de `G51`; QA Handbook App. D CO p. 8 lo identifica como deriva de cero a 24 h (`<+0,41 ppm`), no como criterio genérico de aceptación de una lectura de cero. Los ensayos no demuestran una prueba de deriva de 24 h. | Recalcular medias 0,480 / 0,628 / 0,553 ppm; registrar error absoluto y residuo de curva 0,172931 ppm. Mantener separados cero puntual, deriva a 24 h y límite local; no declarar incumplimiento de la prueba de deriva a partir de estas medias sin duración/procedimiento comparables. |
| 2 | `H5!T89:T91` | `I18/SQRT(6)`, `/40` fijo | `=I18/SQRT(12)` en µmol/mol |
| 2 | `H1!D55`, `D92`, `D129` | #DIV/0! | Error absoluto del cero (+0,48 / +0,63 / +0,55) y evaluarlo con el criterio de cero |
| 2 | `H1!N15`; `H3!G36`, `K36`, `O36` | Rótulos "(ppb)" en un libro en ppm | Cambiar a µmol/mol |
| 2 | `H2!N33:N58`, `N59:N60` | Rótulo "(0,4 ppm)" y lecturas de 0,040 para un span de 40 µmol/mol | Confirmar la escala original. Si es ×1000, s_span ≈ 0,12 µmol/mol |
| 2 | `H2!L60`; `H6!B47` | 2s₀ = 0,039 µmol/mol frente a 0,02 declarado (`H5!I17`) | Explicar la definición (2σ del fabricante); no sumar el LD al presupuesto |
| 2 | `H4!P75` | F = 0,783 < 1 comparado con el crítico **inferior** 0,315 → "desiguales"; erróneo | p bilateral de `F.TEST` frente a α, o Welch directo |
| 2 | `H4!I101:I102`, `P101:P102` | Comparan p con t crítico (conclusiones correctas por azar: p = 0,365 y 0,302) | `=IF(p_bilateral<0.05,…)` |
| 2 | `H4!J32:Q32`, `H6!B49` | Misma fecha para las dos series | Retirar la conclusión "días y condiciones"; repetir el estudio |
| 2 | `H1!U46`, `U83`, `U120` | R²≥0,995 es el único control automatizado de curva | Añadir residuo de cada nivel, cero absoluto y falta de ajuste; R² alto no demuestra ausencia de término aditivo |
| 2 | `H5!T18` | k = 2 fijo; no es la t exacta | `=T.INV.2T(0.05,INT(nu_A))` = 1,961917; ν_A = 1216,307804 (D5) |
| 3 | `H1!M52` | 40,30, lectura atípica (resto 40,01–40,07) | Investigar con el registro; no eliminar sin causa |


---

## 5. Presupuesto modelo con los datos disponibles

**Variante A adoptada provisionalmente:** lectura individual a 40 µmol/mol en banco, para un día nuevo representado por las tres jornadas. Datos: `H1!L43:M52`, `L80:M89` y `L117:M126`. Se conserva esta interpretación local por coherencia con el mensurando y para no confundir la recta media con una lectura individual. No se usa como certificación de todo el intervalo ni del campo; falta aprobación del responsable.

| Dato (recalculado) | Curva 1 | Curva 2 | Curva 3 |
|---|---:|---:|---:|
| X_ref medio (µmol/mol) | 40,000000 | 40,001000 | 39,998200 |
| Ī analizador (µmol/mol) | 40,072000 | 40,129000 | 40,077000 |
| s(I) por lectura (µmol/mol) | 0,082435 | 0,133953 | 0,040565 |
| Ē = media de I−X (µmol/mol) | +0,072000 | +0,128000 | +0,078800 |

Resultados derivados: s_r = 0,093781 (ν=27); s_E = 0,095151; s_m = 0,030558; s_d = 0,005333 (ν=2); b̂ = +0,092933; X̄_span = 39,999733 µmol/mol. El cálculo no redondea previamente la lectura `H1!L120` = **40,002 ppm**.

**Supuestos (no son evidencia certificada)**

- **S1, SUPUESTO:** cilindro, U = 0,9 % (`H5!T14`), k_cert=2; MFC gas U=0,42 % (`T16`), aire U=0,54 % (`T15`), ambos k_cert=2, porcentajes relativos al caudal y fuentes independientes. La asignación gas/aire sí está verificada en los rótulos. u_rel,ref = 0,561182 %, u_ref = 0,224471 µmol/mol. Falta confirmar certificados, covarianzas y vigencias.
- **S2, SUPUESTO:** C_cil=2026 ppm, dato confirmado en el libro (`H1!N23`, `H5!T13`, `N26`), **PENDIENTE de confirmación con el certificado**. Si difiere, no basta cambiar c: revisar los valores generados de referencia y recalcular toda la verificación.
- **S3, SUPUESTO:** lecturas independientes y homogéneas dentro de cada jornada. Se conservan todas, incluidas `H1!M52`=40,30 y `M84`=40,50 ppm. La resolución se retiene como redondeo de la lectura reportada; revisar su posible inclusión en la dispersión observada antes de la aprobación, sin añadir otra fila de cuantización.
- **S4, SUPUESTO:** tres días representan la variación entre días, con la interpretación de predicción de §2.4. La separación ANOVA y Welch–Satterthwaite son aproximadas; las estimaciones de componentes pueden depender de los mismos datos.
- **S5, SUPUESTO:** ν=∞ para las componentes Tipo B; los certificados no indican aquí otros grados de libertad.

| Fuente | Valor y origen | Tipo / distribución | Divisor | u(x_i) µmol/mol | c_i | \|c_i\|·u | % var. | ν |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Repetibilidad (1 lectura) | s_r agrupada | A, normal | 1 | 0,093781 | 1 | 0,093781 | 14,774 | 27 |
| Variación entre días | s_d (ANOVA) | A, normal | 1 | 0,005333 | 1 | 0,005333 | 0,048 | 2 |
| Referencia: cilindro + dilución (parte de u(b̂)) | 0,561182 % × X̄_span (S1) | B, normal (SUPUESTO) | k_cert=2 en cada U original | 0,224471 | −1 | 0,224471 | 84,642 | ∞ |
| Estimación del sesgo b̂ (parte estadística) | s_m/√3; referencia separada arriba | A, normal | √3 | 0,017643 | −1 | 0,017643 | 0,523 | 2 |
| Resolución | q=0,010 ppm (`H5!I18`) | B, rectangular | √12 | 0,002887 | 1 | 0,002887 | 0,014 | ∞ |

- **u_c,A = √0,059530303216 = 0,243988326 ≈ 0,244 µmol/mol.**
- **ν_eff,A = 1216,307804; ⌊ν_eff,A⌋=1216; k_A=t₀,₉₇₅(1216)=1,961916776.**
- **U_A = 0,478684790 ≈ 0,48 µmol/mol (1,20 % a 40 µmol/mol)**, cobertura convencional aproximada 95 % bajo S1–S5. Usar k=2 solo como redondeo daría 0,487977≈0,49 µmol/mol, no la t adoptada.

**Sesgo:** b̂=+0,092933, u(b̂)=0,225164 µmol/mol, |b̂|/u(b̂)=0,412737<2: no significativo con esta regla, corrección adoptada 0 conservando u(b̂). No sumar b̂² automáticamente ni duplicar u_ref: la tabla separa u_ref y s_m/√3, cuya RSS es u(b̂).

**Variante B, sensibilidad no adoptada:** u(a)=0,028621 µmol/mol; u(b)=0,001168398; r(a,b)=-0,816522591; u_G(40)=0,028618 µmol/mol; r_max=1,714972149 % y u_l=0,396056 µmol/mol. **El término de curva seleccionado en B es u_curva=max(u_G;u_l)=u_l**, no su suma. Con u_ref y u_q, u_c,B=0,455254 µmol/mol, ν_eff,B=∞ bajo el criterio Tipo B adoptado, k_B=1,959964 (límite normal), **U_B=0,892281≈0,89 µmol/mol (2,23 %)**. En A no entra ninguna fila de curva. B incluye el cero en el ajuste y descubre falta de ajuste, pero ni elimina el cero real ni corrige el analizador. Se muestra para comparar decisiones, no como sustitución automática de la predicción individual. Al dominar un término rectangular, k_B no garantiza por sí solo cobertura exacta del 95 %: validar distribución/Monte Carlo conforme al alcance de JCGM 101 si se propone adoptar B.

**Nota de cuadre:** se corrigen s_d=0,0055 → 0,005333 y s_m/√3=0,0177 → 0,017643 al conservar todos los decimales, incluido L120. u_c sigue redondeando a 0,244; ν_eff deja de ser solo «≈1200» y k cambia de 2 a 1,961917, por lo que U cambia de 0,49 a 0,48. Memoria y control de discrepancias en §5bis.

**Lectura del resultado**

- A 40 µmol/mol domina el certificado del cilindro y de los MFC. Es una estimación provisional: confirmar U, k, independencia y vigencia antes de declararla aprobada.
- **No extrapolar a niveles bajos:** el cero de las curvas (+0,48 a +0,63) y su residuo absoluto global (+0,172931) muestran un término aditivo. A 5 µmol/mol puede dominar. Hace falta un presupuesto por nivel, por ejemplo u(c)=√(u₀²+(u_r·c)²), con u₀ estimada, no inventada.
- **Fuera del presupuesto (no nulos):** H2O/CO2 residuales, deriva del cero entre verificaciones, T/P de la celda en campo, CO del aire cero, línea y promediación. La curva no demuestra su cobertura.

---

## 5bis. Memoria de cálculo

### Convenciones de reproducción y fórmulas Excel

Recálculo con Python en modo aislado (`python -I`), solo biblioteca estándar: `zipfile`, `xml.etree.ElementTree`, `statistics` y `math`. Se leen `xl/workbook.xml`, sus relaciones, `sharedStrings.xml` y cada hoja con `<f>` y `<v>`; no se confunde una fórmula compartida sin texto con un dato fijo. Ejemplo: `H1!E90` y `E127` heredan `AVERAGE(E80:E89)` y `AVERAGE(E117:E126)` de sus anclas `D90` y `D127`; `H5!T101:T103` heredan `R101/200`, `R102/200`, `R103/200` de `T100`. Se recalculan estadísticas desde lecturas, no desde cachés. Intermedios con 6 decimales salvo indicación, cálculos internos sin redondeo; varianzas en (µmol/mol)². Los redondeos mostrados no se reintroducen en el cálculo.

Las fórmulas usan nombres de funciones ingleses, punto decimal y coma separadora; localizar funciones y sustituir separadores según Excel. H1/H5 son abreviaturas de las hojas definidas al inicio, **no nombres reales de pestañas**. En una copia controlada se proponen nombres de cálculo (no existen aún en el original): `ref_1`, `ind_1` = `H1!L43:L52`, `M43:M52`; `ref_2`, `ind_2` = `L80:L89`, `M80:M89`; `ref_3`, `ind_3` = `L117:L126`, `M117:M126`. Usar el nombre real de H1 al definirlos. `err_1=ind_1-ref_1`, análogamente 2/3; `em_1=AVERAGE(err_1)`, análogamente 2/3. Los demás nombres son resultados definidos en cada paso (p. ej., `sr`, `sm`, `uref`, `uc_A`), no celdas existentes ni datos nuevos. No se asignan direcciones ficticias a resultados.

### A.1 Entradas: estructura real y 150 pares

**Entradas.** `H1!D43:M52`, `D80:M89`, `D117:M126`, diez filas por curva. Cada tabla da **X / I** leído en ppm, con los pares de columnas exactos D/E (cero), F/G (10), H/I (20), J/K (30), L/M (40). Las filas se leen literalmente; se conserva 40,002 en L120.

**Curva 1.**

| Fila H1 | D/E, 0 | F/G, 10 | H/I, 20 | J/K, 30 | L/M, 40 |
|---:|---:|---:|---:|---:|---:|
| 43 | 0,000 / 0,350 | 10,000 / 10,100 | 20,010 / 20,060 | 30,000 / 30,100 | 39,980 / 40,070 |
| 44 | 0,000 / 0,400 | 10,010 / 10,090 | 20,000 / 20,010 | 29,990 / 30,120 | 40,010 / 40,040 |
| 45 | 0,000 / 0,300 | 10,020 / 10,060 | 20,020 / 20,060 | 30,010 / 30,100 | 40,000 / 40,020 |
| 46 | 0,000 / 0,400 | 9,980 / 10,100 | 20,020 / 20,000 | 29,980 / 30,010 | 40,010 / 40,060 |
| 47 | 0,000 / 0,600 | 10,020 / 10,200 | 20,000 / 20,100 | 29,990 / 30,060 | 39,990 / 40,060 |
| 48 | 0,000 / 0,600 | 9,990 / 10,120 | 20,000 / 20,100 | 30,010 / 30,010 | 40,000 / 40,060 |
| 49 | 0,000 / 0,650 | 10,010 / 10,060 | 20,050 / 20,080 | 29,990 / 30,100 | 40,000 / 40,040 |
| 50 | 0,000 / 0,450 | 10,000 / 10,110 | 20,000 / 20,010 | 30,000 / 30,120 | 40,010 / 40,060 |
| 51 | 0,000 / 0,500 | 10,020 / 10,140 | 19,980 / 20,010 | 30,010 / 30,000 | 40,000 / 40,010 |
| 52 | 0,000 / 0,550 | 10,000 / 10,090 | 20,020 / 20,090 | 30,060 / 30,020 | 40,000 / 40,300 |

**Curva 2.**

| Fila H1 | D/E, 0 | F/G, 10 | H/I, 20 | J/K, 30 | L/M, 40 |
|---:|---:|---:|---:|---:|---:|
| 80 | 0,000 / 0,600 | 10,020 / 10,020 | 19,980 / 20,070 | 30,010 / 30,110 | 40,000 / 40,040 |
| 81 | 0,000 / 0,610 | 9,980 / 10,700 | 20,000 / 20,400 | 29,980 / 30,030 | 40,010 / 40,080 |
| 82 | 0,000 / 0,660 | 10,020 / 10,020 | 19,980 / 20,100 | 30,000 / 30,900 | 40,010 / 40,070 |
| 83 | 0,000 / 0,690 | 10,010 / 10,110 | 20,000 / 20,060 | 30,010 / 30,110 | 39,990 / 40,100 |
| 84 | 0,000 / 0,630 | 10,010 / 10,020 | 19,980 / 20,030 | 30,000 / 30,020 | 40,000 / 40,500 |
| 85 | 0,000 / 0,500 | 9,980 / 10,050 | 20,010 / 20,140 | 29,990 / 30,120 | 40,010 / 40,070 |
| 86 | 0,000 / 0,690 | 10,020 / 10,020 | 19,980 / 20,060 | 30,010 / 30,090 | 40,010 / 40,060 |
| 87 | 0,000 / 0,670 | 9,980 / 10,050 | 20,000 / 20,800 | 30,010 / 30,800 | 39,980 / 40,130 |
| 88 | 0,000 / 0,580 | 10,020 / 10,120 | 20,010 / 20,090 | 30,000 / 30,110 | 40,010 / 40,100 |
| 89 | 0,000 / 0,650 | 9,990 / 10,140 | 19,980 / 20,130 | 30,000 / 30,140 | 39,990 / 40,140 |

**Curva 3.**

| Fila H1 | D/E, 0 | F/G, 10 | H/I, 20 | J/K, 30 | L/M, 40 |
|---:|---:|---:|---:|---:|---:|
| 117 | 0,000 / 0,610 | 10,000 / 10,800 | 20,010 / 20,080 | 30,000 / 30,050 | 40,010 / 40,150 |
| 118 | 0,000 / 0,500 | 9,990 / 10,040 | 20,010 / 20,040 | 30,020 / 30,050 | 40,000 / 40,060 |
| 119 | 0,000 / 0,590 | 10,010 / 10,060 | 20,020 / 20,060 | 30,010 / 30,130 | 39,980 / 40,110 |
| 120 | 0,000 / 0,600 | 10,000 / 10,090 | 19,980 / 20,020 | 30,020 / 30,800 | 40,002 / 40,020 |
| 121 | 0,000 / 0,560 | 10,010 / 10,010 | 20,000 / 20,010 | 30,010 / 30,060 | 39,980 / 40,040 |
| 122 | 0,000 / 0,510 | 10,010 / 10,110 | 19,970 / 20,100 | 30,010 / 30,030 | 40,000 / 40,060 |
| 123 | 0,000 / 0,530 | 10,000 / 10,060 | 20,000 / 20,100 | 30,000 / 30,040 | 40,010 / 40,070 |
| 124 | 0,000 / 0,560 | 10,010 / 10,070 | 20,020 / 20,020 | 29,990 / 30,080 | 40,020 / 40,070 |
| 125 | 0,000 / 0,500 | 10,000 / 10,120 | 20,000 / 20,080 | 30,000 / 30,080 | 40,010 / 40,130 |
| 126 | 0,000 / 0,570 | 10,010 / 10,030 | 20,010 / 20,010 | 29,980 / 30,100 | 39,970 / 40,060 |

**Fórmula:** n=Σ_kΣ_c n_kc; n_span=Σ_k n_k,40. **Sustitución:** n=3×5×10=150, n_span=3×10=30. **Resultado:** cinco niveles reales, 150 pares, 30 pares de span. No hay un sexto nivel oculto. Los bloques de span son solo L/M en las tres tablas, nunca L43:M126 completo.

**Excel equivalente:** `=COUNT(ref_1)+COUNT(ref_2)+COUNT(ref_3)` devuelve 30. Para la curva, proponer los vectores siguientes en Excel 365 (o copiar los mismos bloques a una tabla auxiliar en ese orden en una copia controlada; no cambiar el original):

```excel
Curva_X = VSTACK('1. LIN, CURV DE CAL Y SENSI'!D43:D52,'1. LIN, CURV DE CAL Y SENSI'!F43:F52,'1. LIN, CURV DE CAL Y SENSI'!H43:H52,'1. LIN, CURV DE CAL Y SENSI'!J43:J52,'1. LIN, CURV DE CAL Y SENSI'!L43:L52,'1. LIN, CURV DE CAL Y SENSI'!D80:D89,'1. LIN, CURV DE CAL Y SENSI'!F80:F89,'1. LIN, CURV DE CAL Y SENSI'!H80:H89,'1. LIN, CURV DE CAL Y SENSI'!J80:J89,'1. LIN, CURV DE CAL Y SENSI'!L80:L89,'1. LIN, CURV DE CAL Y SENSI'!D117:D126,'1. LIN, CURV DE CAL Y SENSI'!F117:F126,'1. LIN, CURV DE CAL Y SENSI'!H117:H126,'1. LIN, CURV DE CAL Y SENSI'!J117:J126,'1. LIN, CURV DE CAL Y SENSI'!L117:L126)
Curva_Y = VSTACK('1. LIN, CURV DE CAL Y SENSI'!E43:E52,'1. LIN, CURV DE CAL Y SENSI'!G43:G52,'1. LIN, CURV DE CAL Y SENSI'!I43:I52,'1. LIN, CURV DE CAL Y SENSI'!K43:K52,'1. LIN, CURV DE CAL Y SENSI'!M43:M52,'1. LIN, CURV DE CAL Y SENSI'!E80:E89,'1. LIN, CURV DE CAL Y SENSI'!G80:G89,'1. LIN, CURV DE CAL Y SENSI'!I80:I89,'1. LIN, CURV DE CAL Y SENSI'!K80:K89,'1. LIN, CURV DE CAL Y SENSI'!M80:M89,'1. LIN, CURV DE CAL Y SENSI'!E117:E126,'1. LIN, CURV DE CAL Y SENSI'!G117:G126,'1. LIN, CURV DE CAL Y SENSI'!I117:I126,'1. LIN, CURV DE CAL Y SENSI'!K117:K126,'1. LIN, CURV DE CAL Y SENSI'!M117:M126)
Nivel_CO = 10*MOD(INT((SEQUENCE(150)-1)/10),5)
n_CO = COUNT(Curva_X)
```

Cada nombre se define con `=` en el administrador de nombres. `Nivel_CO` etiqueta nominalmente los datos, **no reemplaza Curva_X por nominales**. Conservar el orden día → nivel → lectura. En las fórmulas por nivel se usa SUMPRODUCT, compatible con vectores calculados; si se materializan como rangos, AVERAGEIFS es equivalente.

### A.2 Repetibilidad agrupada

1. **Entradas:** `ind_1=H1!M43:M52`, `ind_2=M80:M89`, `ind_3=M117:M126`, valores en §5bis A.1. Sus medias son 40,072000 / 40,129000 / 40,077000 ppm y sumas de cuadrados respecto a cada media: 0,061160 / 0,161490 / 0,014810 ppm².
2. **Fórmula:** s_k²=Σ_j(I_kj−Ī_k)²/(10−1); s_r²=Σ_k(10−1)s_k²/[3(10−1)].
3. **Sustitución:** s_1=√(0,061160/9)=0,082435; s_2=√(0,161490/9)=0,133953; s_3=√(0,014810/9)=0,040565. s_r²=(0,061160+0,161490+0,014810)/27=0,008794814815.
4. **Resultado:** s_r=0,093780674 µmol/mol, **ν=27**. Es por lectura, no s_r/√30.
5. **Excel:** `=STDEV.S(ind_1)` y análogos; `sr=SQRT((DEVSQ(ind_1)+DEVSQ(ind_2)+DEVSQ(ind_3))/27)`.

### A.3 Errores con signo y variación entre días

1. **Entradas:** pares `H1!L43:M52`, `L80:M89`, `L117:M126` de §5bis A.1; errores I−X por fila, en ppm:

| Curva / filas | E_kj en orden de fila |
|---|---|
| 1 / 43–52 | 0,090; 0,030; 0,020; 0,050; 0,070; 0,060; 0,040; 0,050; 0,010; 0,300 |
| 2 / 80–89 | 0,040; 0,070; 0,060; 0,110; 0,500; 0,060; 0,050; 0,150; 0,090; 0,150 |
| 3 / 117–126 | 0,140; 0,060; 0,130; 0,018; 0,060; 0,060; 0,060; 0,050; 0,120; 0,090 |

2. **Fórmula:** Ē_k=ΣE_kj/10; b̂=ΣĒ_k/3; s_E²=Σ(E_kj−Ē_k)²/27; s_m²=Σ(Ē_k−b̂)²/2; s_d²=max(0; s_m²−s_E²/10).
3. **Sustitución:** Ē=(0,720000/10;1,280000/10;0,788000/10)=(0,072000;0,128000;0,078800). b̂=(0,072000+0,128000+0,078800)/3=0,092933333. s_E²=(0,062760+0,167560+0,014129600)/27=0,009053688889. s_m²=[(0,072000−0,092933333333)²+(0,128000−0,092933333333)²+(0,078800−0,092933333333)²]/2=0,000933813333. s_d²=0,000933813333−0,009053688889/10=0,000028444444.
4. **Resultado:** s_E=0,095150874, s_m=0,030558359, s_d=0,005333333 µmol/mol. Varianza estimada **positiva**, no se truncó a cero; si fuese negativa se adoptaría s_d=0 y se declararía. ν(s_m)=ν(s_d)=2 para el cálculo aproximado.
5. **Excel:** `err_1=ind_1-ref_1` (análogos 2/3), `em_1=AVERAGE(err_1)` (análogos), `bias_CO=AVERAGE(em_1,em_2,em_3)`; `sE2=(DEVSQ(err_1)+DEVSQ(err_2)+DEVSQ(err_3))/27`; `sm=STDEV.S(em_1,em_2,em_3)`; `sd=SQRT(MAX(0,sm^2-sE2/10))`.

### A.4 Referencia, cilindro y dilución (D6)

1. **Entradas:** `H5!T13=2026` ppm y `T14=0,900` %; `N16` dice «salida de gas» y `T16=0,420` %; `N15` dice «salida de aire» y `T15=0,540` %. Los enlaces `R100=T16`, `R101=T15` confirman la asignación. k_cert=2 para los tres **SUPUESTO S1**, no certificado leído. `H1!L43:L52`, `L80:L89`, `L117:L126`: medias 40,000000 / 40,001000 / 39,998200 ppm; X̄_span=39,999733333333 ppm. **PENDIENTE:** valores reales de Q_g/Q_a y certificados. Las T15/T16 son U, no caudales.
2. **Fórmula:** X=C_cil Q_g/(Q_g+Q_a); sensibilidades relativas del gas c=1−X/C_cil y del aire −c. u_rel,ref=√[(U_cil/k_cert)²+(cU_g/k_cert)²+(cU_a/k_cert)²], con U en fracción; u_ref=X̄_span u_rel,ref.
3. **Sustitución:** X̄_span=(40,000000+40,001000+39,998200)/3=39,999733333333. c=1−39,999733333333/2026=0,980256794998. u_rel,ref=√[(0,009/2)²+(0,980256794998×0,0042/2)²+(0,980256794998×0,0054/2)²]=0,005611824088. u_ref=39,999733333333×0,005611824088=0,224471467.
4. **Resultado:** c=0,980256795, u_rel,ref=0,561182409 %, **u_ref=0,224471467 µmol/mol**. Una sola división por k; no usar T100:T103 y volver a dividir. La referencia común no se reduce por el número de lecturas. El fotómetro de O3 no interviene. Este cálculo propaga las U relativas declaradas, pero no acredita que Q_g/Q_a se midieran/controlaran con exactitud ±2 %, ni la trazabilidad/calibración de los caudales, el mezclado, el flujo/manifold, el aire cero o la linealidad exigidos por el procedimiento aplicable; esos elementos permanecen pendientes de registros y SOP.
5. **Excel:** `xbar_span=AVERAGE(ref_1,ref_2,ref_3)`; `sens_Q=1-xbar_span/'5. INCERTIDUMBRE'!T13`; `uref=xbar_span*SQRT(('5. INCERTIDUMBRE'!T14/100/2)^2+(sens_Q*'5. INCERTIDUMBRE'!T16/100/2)^2+(sens_Q*'5. INCERTIDUMBRE'!T15/100/2)^2)`. Sustituir cada 2 por su k certificado cuando esté disponible.

### A.5 Resolución

1. **Entradas:** `H5!I18=0,010` ppm; `H1!T15=0,010` con rótulo erróneo ppb en `N15` (no T14, que contiene el rango «0–50»). Se adopta la unidad coherente de H5, pendiente conciliación formal.
2. **Fórmula:** u_q=q/√12, rectangular de ancho q.
3. **Sustitución:** 0,010/√12=0,002886751346.
4. **Resultado:** u_q=0,002886751 µmol/mol, ν=∞ (SUPUESTO). No usar √6 ni dividir por 40 para combinar contribuciones absolutas.
5. **Excel:** `uq='5. INCERTIDUMBRE'!I18/SQRT(12)`.

### A.6 Sesgo, incertidumbre y corrección adoptada

1. **Entradas:** errores de `H1!L43:M52`, `L80:M89`, `L117:M126`: Ē=0,072000 / 0,128000 / 0,078800 ppm; s_m²=0,000933813333 ppm² (§5bis A.3). `H5!T13:T16` con valores de §5bis A.4 → u_ref=0,224471467033 ppm.
2. **Fórmula:** u²(b̂)=u_ref²+s_m²/3; razón z=|b̂|/u(b̂). Corregir o ajustar si z>2; si no, corrección 0 conservando u(b̂).
3. **Sustitución:** u(b̂)=√[(0,224471467033)²+0,000933813333/3]=0,225163741804. z=0,092933333333/0,225163741804=0,412736671.
4. **Resultado:** b̂=+0,092933333 µmol/mol; s_m/√3=0,017642877, u(b̂)=0,225163742 µmol/mol; z<2, **corrección adoptada=0**, no significativa al nivel de span. Esta decisión no absuelve el cero ni valida toda la curva.
5. **Excel:** `ubias=SQRT(uref^2+sm^2/3)`; `=ABS(bias_CO)/ubias`; `=IF(ABS(bias_CO)>2*ubias,-bias_CO,0)` para la corrección a sumar a I.

### A.7 Combinación y control del doble conteo (D8)

1. **Entradas:** los bloques de span de §5bis A.1 → s_r²=0,008794814815, s_d²=0,000028444444, s_m²/3=0,000311271111; `H5!T13:T16` → u_ref=0,224471467033; `H5!I18=0,010` → u_q=0,002886751346 ppm.
2. **Fórmula:** u_c,A²=s_r²+s_d²+u(b̂)²+u_q²=s_r²+s_d²+u_ref²+s_m²/3+u_q².
3. **Sustitución:** u_c,A²=0,008794814815+0,000028444444+(0,224471467033)²+0,000311271111+(0,002886751346)²=0,059530303216.
4. **Resultado:** u_c,A=0,243988325982 µmol/mol. s_E² contiene dispersión ya presente en s_r², pero **no se suma**: solo sirve al descuento ANOVA. s_m²/3 contiene s_d²/3; se conserva junto con s_d² solo por interpretar «día nuevo + incertidumbre de la media de calibración», no como fuentes experimentales independientes. La aproximación de ν se documenta abajo. Si no se aprueba esa interpretación, revisar A y B, sin sumar ambas ni sus filas. No sumar u_ref de nuevo si se usa ubias.
5. **Excel:** `uc_A=SQRT(sr^2+sd^2+ubias^2+uq^2)`; equivalente `=SQRT(sr^2+sd^2+uref^2+sm^2/3+uq^2)`.

### A.8 Welch–Satterthwaite, t y U (D5)

1. **Entradas:** s_r=0,093780673994 (ν=27); s_d=0,005333333333 (ν=2); s_m/√3=0,017642877064 (ν=2), de los treinta pares de span. u_ref=0,224471467033 y u_q=0,002886751346 ppm de `H5!T13:T16`, `I18`, ambos ν=∞ (SUPUESTO). u_c,A²=0,059530303216.
2. **Fórmula:** D= s_r⁴/27+s_d⁴/2+(s_m/√3)⁴/2; ν_eff=u_c,A⁴/D. Truncar ν′=⌊ν_eff⌋; k=t₀,₉₇₅(ν′); U=k u_c,A. Se desagrega u(b̂) en referencia y media, no se asigna ν=2 a toda u(b̂).
3. **Sustitución:** D=(0,093780673994)⁴/27+(0,005333333333)⁴/2+(0,017642877064)⁴/2=0,000002913618567 ppm⁴; ν_eff=(0,059530303216)²/0,000002913618567=1216,307804; ν′=1216. k=t₀,₉₇₅(1216)=1,961916775735; U=1,961916775735×0,243988325982=0,478684789828.
4. **Resultado:** ν_eff=1216,31, k=1,961916776, **U=0,478684790≈0,48 µmol/mol**, 1,196712≈1,20 % de 40. No existe la regla «ν≥50 implica k exactamente 2». k=2 es solo una aproximación; la t(1200) es aproximadamente 1,961943, y aquí se usa 1216.
5. **Excel:** `nu_A=uc_A^4/(sr^4/27+sd^4/2+(sm/SQRT(3))^4/2)`; `k_A=T.INV.2T(0.05,INT(nu_A))`; `U_A=k_A*uc_A`; `=100*U_A/40`.

### A.9 Cuadre con §5

1. **Entradas:** resultados de §5bis A.2–A.8 originados en las celdas anteriores; valores históricos de §5: s_d=0,0055, u_c=0,244, ν_eff≈1200, k=2, U=0,49.
2. **Fórmula:** comparar redondeos de u_c y U calculados con la declaración de §5; U=t₀,₉₇₅(⌊ν_eff⌋)u_c, no 2u_c por defecto.
3. **Sustitución:** ROUND(0,243988325982;3)=0,244; ROUND(0,478684789828;2)=0,48; 2×0,243988325982=0,487976651964→0,49 solo con k aproximado.
4. **Resultado:** resumen, §5, §6 y ejercicio actualizados. El pequeño cambio de componentes procede de no redondear lecturas/medias antes del ANOVA, en especial L120=40,002; la diferencia de U se debe principalmente a la t exacta.
5. **Excel:** `=ROUND(uc_A,3)` y `=ROUND(U_A,2)`; control `=ABS(U_A-k_A*uc_A)<1E-12`. Discrepancias D1–D10 en §5bis C.

### B.1 Ajuste OLS global de CO

1. **Entradas:** 150 pares de `H1!D43:M52`, `D80:M89`, `D117:M126`, valores completos en §5bis A.1. Curva_X/Curva_Y, con ΣX=3000,242000, Σy=3030,510000, ΣX²=90008,785804. t₀=40,000 µmol/mol.
2. **Fórmula:** X̄=ΣX/n; ȳ=Σy/n; Sxx=Σ(X−X̄)²; Sxy=Σ(X−X̄)(y−ȳ); b=Sxy/Sxx; a=ȳ−bX̄; e_i=y_i−(a+bX_i); s_res²=Σe_i²/(n−2).
3. **Sustitución:** X̄=3000,242000/150=20,001613333333; ȳ=3030,510000/150=20,203400000000; Sxx=90008,785804−150×(20,001613333333)²=29999,105413573332; Sxy=29730,711917199998; b=29730,711917199998/29999,105413573332=0,991053283334; a=20,203400−0,991053283334×20,001613333333=0,380735434026. Σe_i²=6,061104606243; s_res=√(6,061104606243/148)=0,202369487576. Por ejemplo, el par D43/E43 es (0,000;0,350) y e=0,350−0,380735434026=-0,030735434026.
4. **Resultado:** y=0,380735434026+0,991053283334X; **s_res=0,202369488 µmol/mol**, ν=148; s_res²=0,040953409502. Incluye el cero y la dispersión interjornada, no se toma s de las regresiones de cinco medias.
5. **Excel:** `xbar_curva=AVERAGE(Curva_X)`; `ybar_curva=AVERAGE(Curva_Y)`; `Sxx=DEVSQ(Curva_X)`; `Sxy=SUMPRODUCT(Curva_X-xbar_curva,Curva_Y-ybar_curva)`; `b=SLOPE(Curva_Y,Curva_X)`; `a=INTERCEPT(Curva_Y,Curva_X)`; `s_res=STEYX(Curva_Y,Curva_X)`; `=SUMPRODUCT((Curva_Y-a-b*Curva_X)^2)` para Σe².

### B.2 Incertidumbres de parámetros y covarianza

1. **Entradas:** los mismos 150 pares de §5bis A.1 → n=150, X̄=20,001613333333, ΣX²=90008,785804, Sxx=29999,105413573332 y s_res=0,202369487576 µmol/mol (§5bis B.1).
2. **Fórmula:** u(b)=s_res/√Sxx; u(a)=s_res√[ΣX²/(nSxx)]; r_ab=−X̄√n/√ΣX²; cov(a,b)=r_ab u(a)u(b).
3. **Sustitución:** u(b)=0,202369487576/√29999,105413573332=0,001168398201959; u(a)=0,202369487576√[90008,785804/(150×29999,105413573332)]=0,028621191010534; r_ab=−20,001613333333√150/√90008,785804=-0,816522591472021; cov=-0,816522591472021×0,028621191010534×0,001168398201959=-0,000027305289616.
4. **Resultado:** **u(a)=0,028621191 µmol/mol; u(b)=0,001168398202; r_ab=-0,816522591472**; cov(a,b)=-0,000027305289616 µmol/mol. Correlación negativa fuerte, no omitirla. Con z=X−X̄, Σz=0, r(a_c,b)=0 y u(a_c)=s_res/√150=0,016523399469 µmol/mol.
5. **Excel:** `u_b=s_res/SQRT(Sxx)`; `u_a=s_res*SQRT(SUMSQ(Curva_X)/(n_CO*Sxx))`; `r_ab=-xbar_curva*SQRT(n_CO)/SQRT(SUMSQ(Curva_X))`; `cov_ab=r_ab*u_a*u_b`. Control centrado `=-SUM(Curva_X-xbar_curva)/SQRT(n_CO*SUMSQ(Curva_X-xbar_curva))` ≈0 por precisión numérica.

### B.3 Respuesta ajustada e incertidumbre en t₀=40

1. **Entradas:** mismos rangos de §5bis A.1; n=150, X̄=20,001613333333, Sxx=29999,105413573332, s_res²=0,040953409502; u(a), u(b), r_ab con 15 decimales en §5bis B.2. t₀=40 µmol/mol (`H5!T11=40` ppm).
2. **Fórmula:** y(t₀)=a+bt₀; u_y²=s_res²[1/n+(t₀−X̄)²/Sxx]. Equivalente: u_y²=u(a)²+t₀²u(b)²+2t₀r_ab u(a)u(b).
3. **Sustitución centrada:** y(40)=0,380735434026+0,991053283334×40=40,022866767380. u_G=√[0,040953409502(1/150+(40−20,001613333333)²/29999,105413573332)]=0,028618112777382.
   **Sustitución con covarianza:** u_G=√[(0,028621191010534)²+40²(0,001168398201959)²+2×40×(-0,816522591472021)×0,028621191010534×0,001168398201959]=0,028618112777382.
4. **Resultado:** **u_c[y(40)]≡u_G=0,028618113 µmol/mol** (ν=148); diferencia de ambas rutas con precisión completa=3.469e-18 µmol/mol <10⁻⁹. Tras centrar X se obtiene exactamente la misma incertidumbre; no añadir s_r/s_d a esta fila como si fuesen nuevas fuentes de curva. u_G no se etiqueta como u_c,A ni como incertidumbre de lectura futura.
5. **Excel:** `u_G=s_res*SQRT(1/n_CO+(40-xbar_curva)^2/Sxx)`; `=SQRT(u_a^2+40^2*u_b^2+2*40*r_ab*u_a*u_b)`; control `=ABS(u_G-SQRT(u_a^2+40^2*u_b^2+2*40*r_ab*u_a*u_b))<1E-9`.

### B.4 Falta de ajuste EN adaptada y cero

1. **Entradas:** los 150 pares de §5bis A.1; por cada nominal hay 30 pares de las tres jornadas. Referencias/indicaciones: cero D/E, 10 F/G, 20 H/I, 30 J/K, 40 L/M, siempre filas 43:52, 80:89, 117:126. a=0,380735434026, b=0,991053283334 de OLS, **sin reajustar sobre cinco medias**. Para comprobar el cero, `H1!E53=0,480`, `E90=0,628`, `E127=0,553` ppm; `H3!G51` contiene `IF(AND(H48>=-0.41,H48<=0.41),"CUMPLE","NO CUMPLE")`.
2. **Fórmula:** X̄_c=ΣX_c/30; ȳ_c=Σy_c/30; r_c=ȳ_c−(a+bX̄_c). Para c≠0, r_c,rel=100r_c/X̄_c; r_max=max|r_c,rel|. Cero: r_0 absoluto, no porcentaje. u_l=(r_max/100)×40/√3.
3. **Sustitución:** cada fila usa los valores leídos y la misma a/b; la columna r_c es la resta de las dos columnas anteriores. Por ejemplo, c=10: X̄_10=300,120000/30=10,004000; ȳ_10=303,710000/30=10,123666667; r_10=10,123666667−(0,380735434026+0,991053283334×10,004000)=-0,171565813831; r_10,rel=100×(-0,171565813831)/10,004000=-1,714972149451 %.

| Nominal ppm | n | X̄_c ppm | ȳ_c ppm | a+bX̄_c ppm | r_c ppm | r_c,rel % |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 30 | 0,000000000 | 0,553666667 | 0,380735434 | 0,172931233 | No se calcula |
| 10 | 30 | 10,004000000 | 10,123666667 | 10,295232480 | -0,171565814 | -1,714972149 |
| 20 | 30 | 20,001333333 | 20,097333333 | 20,203122505 | -0,105789172 | -0,528910598 |
| 30 | 30 | 30,003000000 | 30,149666667 | 30,115307094 | 0,034359573 | 0,114520457 |
| 40 | 30 | 39,999733333 | 40,092666667 | 40,022602487 | 0,070064180 | 0,175161618 |

   r_max=max(1,714972149;0,528910598;0,114520457;0,175161618)=1,714972149451 %, alcanzado en 10 ppm. u_l=(1,714972149451/100)×40/√3=0,396055852855.
4. **Resultado:** **r_max=1,714972149 %; u_l=0,396055853 µmol/mol**, ν=∞ por criterio rectangular Tipo B (SUPUESTO). Cero: error bruto medio=(0,480+0,628+0,553)/3=0,553666667 ppm; residuo ajustado r_0=0,172931233 ppm. Son magnitudes diferentes: el residuo pequeño tras ajustar no significa que el cero bruto cumpla. Las tres medias brutas superan ±0,41 del criterio interno del libro; no se atribuye este límite a EN ni se declara una no conformidad formal sin homologar las condiciones de ensayo. **Desviación EN:** cinco niveles, no los seis mínimos del método enseñado; diez repeticiones por día sí exceden cinco, pero las concentraciones de referencia no son idénticas. Se requiere un ensayo de diseño conforme y verificar EN 14626 antes de afirmar cumplimiento.
5. **Excel:** para nominal c, `xc=SUMPRODUCT((Nivel_CO=c)*Curva_X)/SUMPRODUCT(--(Nivel_CO=c))` y `yc=SUMPRODUCT((Nivel_CO=c)*Curva_Y)/SUMPRODUCT(--(Nivel_CO=c))`; `res_c=yc-(a+b*xc)`; `=IF(c=0,"cero: solo absoluto",100*res_c/xc)`. Con datos materializados, `=AVERAGEIFS(Curva_Y,Nivel_CO,c)-(a+b*AVERAGEIFS(Curva_X,Nivel_CO,c))`. Definir `rel_10`, `rel_20`, `rel_30`, `rel_40` con las cuatro filas positivas; `rmax=MAX(ABS(rel_10),ABS(rel_20),ABS(rel_30),ABS(rel_40))`; `u_l=rmax/100*40/SQRT(3)`. Para cero diario, `=AVERAGE('1. LIN, CURV DE CAL Y SENSI'!E43:E52)` y análogos; `=ABS(AVERAGE('1. LIN, CURV DE CAL Y SENSI'!E43:E52))>0.41` es solo alerta contra el criterio interno, no prueba EN.

### B.5 Selección del término de curva y sensibilidad de presupuesto

1. **Entradas:** rangos globales de §5bis A.1 → u_G=0,028618112777 (ν=148), u_l=0,396055852855 ppm; `H5!T13:T16` → u_ref=0,224471467033 ppm; `H5!I18=0,010` → u_q=0,002886751346 ppm.
2. **Fórmula:** u_curva=max(u_G;u_l); u_c,B²=u_curva²+u_ref²+u_q². No sumar s_r, s_d ni u(b̂): los datos que los originan ya están en la evaluación de curva. Si domina u_G, ν_eff,B=u_c,B⁴/[u_y⁴/(150−2)]; si domina u_l, las tres fuentes son Tipo B con ν=∞ bajo el SUPUESTO adoptado y k tiende al cuantil normal 1,959964. **El máximo no garantiza equivalencia entre alcances ni sustituye la dispersión de lectura futura.**
3. **Sustitución:** max(0,028618112777;0,396055852855)=0,396055852855. u_c,B=√[(0,396055852855)²+(0,224471467033)²+(0,002886751346)²]=√0,207256011426=0,455253787932. D_B=0 bajo ν=∞; k_B=1,959963984540; U_B=1,959963984540×0,455253787932=0,892281028172.
4. **Resultado:** B selecciona **u_l**, u_c,B=0,455253788 µmol/mol; ν_eff,B=∞, U_B=0,892281028≈0,89 µmol/mol. **En el presupuesto adoptado A no entra término de curva**: se mantiene u_c,A=0,243988326, ν_eff,A=1216,31, k_A=1,961916776, U_A≈0,48 µmol/mol. Ambas decisiones son provisionales hasta revisar certificados, cero, niveles y alcance. Para usar B en una lectura individual o para invertir la curva se necesita reformular/validar el modelo, no sumar mecánicamente filas descartadas. La cobertura de B con un rectangular dominante requiere comprobación de distribución, por ejemplo JCGM 101, no solo asignar k≈2.
5. **Excel:** `u_curva=MAX(u_G,u_l)`; `uc_B=SQRT(u_curva^2+uref^2+uq^2)`; `nu_B=IF(u_l>=u_G,"infinito",uc_B^4/(u_G^4/(n_CO-2)))`; `k_B=IF(u_l>=u_G,NORM.S.INV(0.975),T.INV.2T(0.05,INT(nu_B)))`; `U_B=k_B*uc_B`.

### B.6 Validación previa de la implementación

1. **Entradas de prueba (no son mediciones CO):** 24 filas del dataset sintético del curso, con columnas I_ref e I_UUT. Para no depender de abrir otra guía, los pares originales se reproducen aquí, agrupados en el orden de sus ocho observaciones por ciclo:

| Ciclo | Nominal | I_ref | I_UUT |
|---:|---:|---:|---:|
| 1 | 0 | -0,270 | 0,560 |
| 1 | 20 | 19,730 | 20,440 |
| 1 | 40 | 39,630 | 40,270 |
| 1 | 70 | 70,260 | 69,990 |
| 1 | 100 | 99,790 | 99,680 |
| 1 | 140 | 139,220 | 139,200 |
| 1 | 180 | 179,580 | 178,080 |
| 1 | 0 | -0,670 | 0,530 |
| 2 | 0 | -0,190 | 0,300 |
| 2 | 20 | 19,750 | 20,090 |
| 2 | 40 | 39,760 | 39,810 |
| 2 | 70 | 69,610 | 70,410 |
| 2 | 100 | 100,150 | 99,680 |
| 2 | 140 | 140,400 | 139,890 |
| 2 | 180 | 179,850 | 179,290 |
| 2 | 0 | -0,340 | 0,470 |
| 3 | 0 | -0,510 | 1,020 |
| 3 | 20 | 19,470 | 20,570 |
| 3 | 40 | 39,980 | 41,120 |
| 3 | 70 | 69,500 | 70,300 |
| 3 | 100 | 99,580 | 100,310 |
| 3 | 140 | 139,860 | 139,880 |
| 3 | 180 | 180,360 | 179,260 |
| 3 | 0 | 0,070 | 0,390 |

2. **Fórmula:** X=(I_ref+0,400)/1,003; OLS y u_G/u_l de §2.5, con t₀=120 nmol/mol. Son unidades del ejemplo, **no ppm de CO**.
3. **Sustitución:** primera X=(−0,270+0,400)/1,003=0,129611167; n=24, X̄=68,717597208375, ȳ=68,814166666667, Sxx=92954,909312442, a=0,552140957847, b=0,993370380833, s²=0,205419431835. u_G(120)=√[0,205419431835×(1/24+(120−68,717597208375)²/92954,909312442)]=0,119878603577. En nominal 70, X̄_70=69,980059820538, ȳ_70=70,233333333333 y r_70=ȳ_70−(0,552140957847+0,993370380833X̄_70)=0,165073700834; r_max=100×r_70/X̄_70=0,235886767256 %. u_l=(0,235886767256/100)×120/√3=0,163427146288.
4. **Resultado:** **validación ejecutada y satisfactoria:** u_G=0,119878604≈0,120 nmol/mol; u_l=0,163427146≈0,163 nmol/mol; r_max=0,235886767 %. Las dos expresiones de u_G difieren 2.776e-17, menor que 10⁻⁹. Se usaron los 24 pares; los ceros no entran al máximo relativo. Este dataset tiene siete niveles pero solo tres observaciones positivas por nivel: es validación numérica, no ensayo EN conforme.
5. **Excel equivalente:** definir nombres propuestos `val_Iref`, `val_Y`, `val_nivel` con los valores de esta tabla en una copia; `val_X=(val_Iref+0.4)/1.003`; `=STEYX(val_Y,val_X)*SQRT(1/COUNT(val_X)+(120-AVERAGE(val_X))^2/DEVSQ(val_X))`. Para cada nominal c, `val_xc=SUMPRODUCT((val_nivel=c)*val_X)/SUMPRODUCT(--(val_nivel=c))`, `val_yc` análogo con val_Y, `val_rc=val_yc-(INTERCEPT(val_Y,val_X)+SLOPE(val_Y,val_X)*val_xc)`; para c≠0 `=100*val_rc/val_xc`; `=MAX(ABS(val_rel_20),ABS(val_rel_40),ABS(val_rel_70),ABS(val_rel_100),ABS(val_rel_140),ABS(val_rel_180))/100*120/SQRT(3)`. `val_rel_…` son los seis resultados por nivel, no celdas del libro.

### C. Registro de discrepancias y pendientes

| Discrepancia | Resolución en CO |
|---|---|
| D1/D2 | Descritas originalmente para O3, no se trasladan sus filas: CO usa span L43:M52 / L80:M89 / L117:M126. Verificados cinco niveles y 150 pares; falta sexto nivel para el diseño EN adaptado |
| D3/D4 | No aplican a CO; no se toman k ni ν de otros gases |
| D5 | Resuelta: ν_eff=1216,307804, ν′=1216, k=1,961917; no k=2 exacto |
| D6 | Resuelta asignación: T16 gas, T15 aire, confirmados N16/N15 y R100/R101. Caudales reales y certificados pendientes |
| D7 | No aplica: CO no tiene GPT ni convertidor NO2→NO |
| D8 | Resuelta contabilidad de A/B en §2.4 y §5bis A.7 y B.5; interpretación estadística pendiente de aprobación |
| D9 | B calculada y explícita como sensibilidad; A adoptada provisional para lectura individual |
| D10 | El caso fotómetro/NO2 no aplica; en CO también se evita dividir dos veces por k. T100:T103 ya contienen /200; no se reutilizan como U originales |
| Nueva: resolución | H1!T14 no es q: es rango. q está en H5!I18 y H1!T15; rótulo ppb pendiente de corrección controlada |
| Nueva: cilindro | 2026 confirmado **solo en el libro**, no por certificado; S2 abierto |
| Nueva: alcance de B | Recta media ≠ predicción individual; cinco niveles, varianza no homogénea por comprobar y cero desplazado impiden aprobación automática |

**Referencias de método (no necesarias para reproducir esta memoria):** JCGM 100:2008, Anexo H.3 (propagación de la recta con covarianza); JCGM 101 (validación por propagación de distribuciones si se ejecuta); ejemplo numérico del curso SOL_M5 §7 y tabla de componentes del handout NO/NOx. Los ejemplos EN del curso proceden de otros gases: no se trasladan sus cláusulas, factores de dos canales ni límites como obligación de CO. EN 14626 y manual APMA-370: **PENDIENTE verificar texto normativo y arquitectura**.

---

## 6. Hoja de ruta

| # | Paso | Criterio de "terminado" |
|---:|---|---|
| 1 | Confirmar certificado del cilindro (valor, U, k, vigencia) y MFC; contrastar Q_g/Q_a reales | S1/S2 cerrados; distinguir 2026 transcrito de valor certificado; mantener T16=gas, T15=aire y revisar correlaciones (D6) |
| 2 | Investigar el cero (aire cero, ajuste, modulación); antes de usar la curva o extrapolar | Causa documentada; medias 0,480/0,628/0,553 ppm y residuo global 0,172931 ppm diferenciados; cero corregido/aceptado con criterio aplicable verificado |
| 3 | Conciliar unidades H1/H2/H3, escala de H2 y fechas/Analista 1/2 de H4 | Libro coherente en µmol/mol; q en H5!I18/H1!T15, no T14; registro de conciliación |
| 4 | Aprobar mensurando de etapas 1 y 2, periodo de promedio e interpretación día nuevo | Ficha firmada; precisión de lectura individual distinta de recta media; regla de corrección documentada |
| 5 | Validar implementación de la curva con los 24 pares de §5bis B.6 | u_G(120)=0,119878604 y u_l=0,163427146 nmol/mol; ambas expresiones GUM difieren <10⁻⁹ |
| 6 | Reproducir los 150 pares; si se requiere ensayo EN de falta de ajuste, ejecutar el diseño de §8.4.6 por separado | Los datos actuales tienen cinco niveles y no acreditan conformidad: EN requiere ≥6 entre 0–95 % del rango, secuencia 80, 40, 0, 60, 20, 95 %, ≥5 mediciones individuales por nivel, ≥4 tiempos de respuesta tras cambios y U relativa de dilución <1,5 % (§8.4.6, p. 23). Criterios: r_max≤4,0 % y r_z≤0,50 µmol/mol (Tabla 1, pp. 16–17). Revisar a la vez incertidumbre del gas de ensayo ≤3 % (lab) y estabilidad; no sumar ni reemplazar U del plan con estos criterios |
| 7 | Corregir copia H5/H6 y revisar presupuesto A y sensibilidad B (§4/§5bis); resolver D5/D8/D9 y confirmar ν/k | Revisión independiente: u_c,A=0,243988326; ν=1216,307804 → 1216; k=1,961916776; U=0,478684790≈0,48 µmol/mol. No dividir U/k dos veces ni duplicar s_E, s_r, s_d o curva; B: u_c=0,455253788, U≈0,89, con alcance diferenciado y regla max pendiente de aprobación |
| 8 | Presupuesto por nivel (0, 1, 5, 10–40), sin extrapolar U(40) | Tabla u_c/U; término absoluto de cero estimado; calibración directa/inversa y lectura/media definidos; no usar 0,48 para QC sin estudio |
| 9 | Precisión intermedia real y deriva | ≥ 9 ocasiones independientes (día/analista; p. ej., Analista 1 y 2 en ≥ 5 días distintos cada uno); ν(s_d) = ocasiones − 1 ≥ 8; historial de cero/span y estudio de atípicos sin eliminarlos sin causa |
| 10 | H2O/CO2, T/P y línea | Cuantificados o excluidos con justificación de etapa 2; certificado y ensayo del aire cero |
| 11 | Aprobar la lectura individual del plan y distinguirla del presupuesto EN de aprobación de tipo/campo | Las variantes A/B son locales; Annex E combina en cuadratura las componentes especificadas y usa k=2; Annex F evalúa campo a 8 h. Determinar si se requiere uno de esos alcances antes de cambiar el modelo; registrar el impacto potencial en U pendiente, sin recalcularlo aquí |

---

## 7. Ejercicio de capacitación (datos anonimizados: "Analizador C", Día 1–3)

1. **(15 min) Dilución y trazabilidad.** Con T13=2026, T14=0,900 %, T16=0,420 % (gas) y T15=0,540 % (aire), derivar las sensibilidades ±c y u_ref. **Criterio de logro:** c=0,980256795, u_rel,ref=0,561182409 %, u_ref=0,224471467 µmol/mol; k_cert=2 marcado SUPUESTO y asignación D6 justificada por rótulos, sin inventar Q_g/Q_a.
2. **(20 min) Memoria y ANOVA.** A partir de los treinta pares L/M, producir los errores con signo, s_r, s_E, s_m y s_d; conservar L120=40,002. **Criterio de logro:** s_r=0,093780674, s_E=0,095150874, s_m=0,030558359, s_d=0,005333333 µmol/mol, ν(s_r)=27; explicar por qué s_E no es otra fila y cómo se trunca una varianza negativa si ocurriera. Comparar conceptualmente con otros gases, sin trasladar sus valores.
3. **(20 min) Presupuesto y cobertura.** Reproducir §5bis A.6–A.9 y la decisión de sesgo, sin redondear intermedios. **Criterio de logro:** b̂=0,092933333, razón=0,412736671<2, corrección 0 conservando u(b̂); u_c=0,243988326, ν=1216,307804, ν′=1216, k=1,961916776, U=0,478684790≈0,48 µmol/mol (1,20 %). Explicar por qué con k=2 resultaba 0,49; contrastar con el 2,24 % declarado y el RSS de filas originales, sin llamarles el mismo presupuesto.
4. **(20 min) Cero absoluto y residuo.** Comparar 0,480/0,628/0,553 ppm con ±0,41, calcular su peso relativo en 5 µmol/mol y separar el cero bruto del residuo ajustado. **Criterio de logro:** 9,600/12,560/11,060 % como magnitud relativa ilustrativa en QC, nunca porcentaje de error en cero; residuo global r_0=0,172931233 µmol/mol, cero excluido de r_max; explicar por qué una recta no corrige automáticamente el cero ni demuestra conformidad EN.
5. **(15 min) Auditoría del libro.** Corregir en propuesta los rótulos H1/H2/H3, escala de H2 y lógica F/t de H4. **Criterio de logro:** no confundir p con t crítico ni fecha repetida con días distintos; no alterar el original; q=0,010 ppm, no 0,010 ppb.
6. **(10 min) Interferentes.** Diseñar ensayo para la matriz local y contrastarlo con EN 14626 §8.4.11. **Criterio de logro:** considerar por separado H₂O 19 mmol/mol (≤1,0 µmol/mol), CO₂ 500 µmol/mol, NO 1 µmol/mol y N₂O 50 nmol/mol (cada uno ≤0,5 µmol/mol), en cero y c_t, corrigiendo dilución; explicar que los límites son de aprobación de tipo, no resultados del APMA-370 ni datos para sumar automáticamente.
7. **(15 min) Validación numérica del método.** Ejecutar sobre las 24 filas de §5bis B.6 la transformación X=(I_ref+0,400)/1,003 y ambos métodos. **Criterio de logro:** u_G(120)=0,119878604 y u_l=0,163427146 nmol/mol, r_max=0,235886767 %; distinguir dataset sintético de CO.
8. **(30 min) GUM H.3 en CO.** Ajustar los 150 pares con cero, calcular u(a), u(b), r_ab y u_G(40) por las dos formas y centrando X. **Criterio de logro:** a=0,380735434 µmol/mol, b=0,991053283, s_res=0,202369488 µmol/mol, u(a)=0,028621191 µmol/mol, u(b)=0,001168398202, r_ab=−0,816522591, u_G=0,028618113 µmol/mol; diferencia de las dos formas <10⁻⁹ usando precisión completa; no confundir respuesta media con lectura futura.
9. **(25 min) Falta de ajuste y selección.** Obtener la tabla de cinco residuos y el presupuesto B sin duplicar términos; justificar la variante adoptada. **Criterio de logro:** r_max=1,714972149 % en 10 ppm, u_l=0,396055853 µmol/mol; en B entra max(u_G;u_l)=u_l, u_c,B=0,455253788 y U_B=0,892281028≈0,89 µmol/mol bajo su convención de k; en A no entra curva. Declarar cinco frente a seis niveles, regla max pendiente de aprobación y límite de cobertura del rectangular; no sumar s_r/s_d/u(b̂) a B.

**Criterio de logro global:** reproduce §5 y §5bis con el plan y el Excel, explica por qué domina la referencia en A pero la falta de ajuste en B, identifica lo pendiente de certificados/norma y por qué el resultado de span no vale para QC ni campo. Los ejercicios no autorizan cerrar los SUPUESTOS ni emitir un resultado acreditado.
