# Plan para una estimación de incertidumbre de NO2

**Analizador:** HORIBA APNA-370, serie 1D1F3L0U (quimioluminiscencia con convertidor, 0–500 nmol/mol, resolución 0,01). **Calibrador/dilutor:** Sabio 4010M, serie "9197" (ver §4). **Aire cero:** HORIBA ZNV-7, serie 905405. **Cilindro de NO:** EI0085279, 51,3 µmol/mol, certificado 080822CA-5.
**Fuente de verdad:** `FO-AM-132-02 … Dioxido de nitrogeno (NO2) - 1D1F3L0U.xlsx`, leído en XML (fórmula y valor). Los recálculos son propios.
**Convenciones:** H1 = `1. LIN, CURV DE CAL Y SENSI`; H2 = `2. LIMITES`; H3 = `3. PRECI. (REPETI), EXA Y VER`; H4 = `4. PRECI. (PRECI INTERME)`; H5 = `5. INCERTIDUMBRE`; H6 = `6. INFORME`. Son alias de lectura, no nombres definidos del libro. 1 ppb ≡ 1 nmol/mol; 1 ppm ≡ 1 µmol/mol. Personas: Analista 1/2.

---

## 1. Resumen ejecutivo

**Diagnóstico.** El libro contiene lo necesario para un presupuesto defendible de NO2 a nivel de span: tres curvas NO/NOx y tres ensayos GPT completos con NO y NOx original/remanente (21–23/09/2026). Pero H5 no usa esos datos de NO2 y la aritmética del presupuesto es incorrecta:

1. **Suma lineal.** `H5!T123 = SUM(T117:U122)` = 0,017623, de donde salen el "0,0176" y el "U = 2·0,0176·C = 3,52 %" de `H6!A59`. Con RSS de las mismas filas daría 1,66 %.
2. **El Tipo A no es de NO2.** `H5!F37 = H1!P50` y `H37 = H1!Q51` son el **canal NO** de la curva 1. Además, `Q41` combina cuatro niveles.
3. **Doble división del fotómetro.** `T15 = J99` = F99/(2·80)·100 = 0,618 % ya es estándar, y `T118 = R118/200` lo divide otra vez. De todos modos, el fotómetro no interviene en la asignación GPT del NO2 (§2.3).
4. **Referencias erróneas en las curvas NOx.** `H1!AE63 = V71`, `AE166 = V174` y `AE274 = V282` toman la referencia en lugar de la respuesta (W). Con la curva 1 corregida, pendiente 1,01745 en lugar de 0,99935, intercepto 1,472 en lugar de 3,287 y R² 0,999981 en lugar de 0,999761.
5. **La referencia GPT se calcula con NO sin corregir.** `NO2[OUT] = NO_ORG − NO_REM + NO2_imp` usa las lecturas brutas del canal NO (`H1!L82 = Q40`, …), que ese día leía +1,5 % a 400 nmol/mol (`H1!AD43` = 1,00924).
6. **Precisión intermedia no demostrada.** H3 y la serie del Analista 1 en H4 son **los mismos datos** (`H3!L37:L46 = H4!I37:I46`), y las dos series de H4 tienen la misma fecha (25/09/2026). La selección F de span es errónea (§4).
7. **QC unipunto.** `H3!O50` aplica a la media `P47` una banda ±10,1 %; QA Handbook App. D p. 11 distingue QC ±15,1 % o ±1,5 ppb (lo que resulte mayor) de la deriva de span ±10,1 %. Se documenta la fórmula/cambio de banda en §4; es criterio operativo, no incertidumbre, y el Excel original permanece intacto.

**Resultado adoptado: variante A (§5), a ≈400 nmol/mol, lectura individual en un día nuevo de banco frente a la referencia GPT corregida:** u_c = 5,54 nmol/mol; ν_eff = 4,96 (⌊ν_eff⌋ = 4); k = t₀,₉₇₅(4) = 2,776445; **U = 15 nmol/mol (3,8 %; 15,368438 y 3,842110 % sin redondear)**. El antiguo «ν_eff = 5,0» era un redondeo de 4,96: se usa t(4), no t(5) = 2,570582 (D4). Domina la variación entre días (60,2 %; errores diarios +0,034/−5,349/−8,474 nmol/mol). El sesgo a 400 (−4,597) no es significativo; a 200 (−3,671; |b̂|/u = 2,82) sí lo es. **Curvas por canal a 400** (informativas, no se suman para NO2): NO u_c[y(400)] = 0,318797 y u_l = 0,846687; NOx 0,430093 y 1,659640 nmol/mol. **Variante B** sobre la diferencia GPT única: entra u_l = 1,915655 y U_B = 6,1 nmol/mol, solo como sensibilidad de la respuesta media ajustada (referencia compartida, pendiente de validar). Memoria completa en §5bis, incluidas η y la covarianza NO/NOx.

### Tabla de brechas

| Requisito del curso (M6 y §2 del checklist) | Estado | Evidencia en celda |
|---|---|---|
| Equipo, técnica, intervalo | Cumple | `H1!R10:R14`, `AC10:AC14` |
| Mensurando (NO2 directo o NOx − NO, corregido por η o no; promedio) | Falta | `H6!A55` mezcla NO/NO2/NOx |
| Modelo diferencial y tratamiento de η | Parcial | `H1!J82:K82`… (GPT); `Y105`, `Y213`, `Y321` (pendientes de eficiencia); no llega a H5 |
| Covarianza NO/NOx | Falta | No se calcula. Los datos la muestran (§2.2) |
| Trazabilidad (cilindro, dilutor) con U y k | Parcial | `H5!T13:T17`; sin certificados ni k |
| Conversión U → u | Falla | `H5!J99` → `T15` → `T118` |
| Tipo A del mensurando y por nivel | Falla | `H5!F37:Q41` (canal NO, cuatro niveles combinados) |
| Variación entre días | Falta | Hay tres GPT (`H1!X33`, `X135`, `X243`), pero no se usan |
| Resolución | Falla | `H5!T89 = I18/SQRT(6)` |
| Combinación cuadrática, ν_eff, k | Falla | `H5!T123`, `T19 = 2` |
| Regresiones | Falla | `H1!AE63`, `AE166`, `AE274` |
| Pruebas F/t | Falla | `H4!I74`, `I100:I101`, `P100:P101` |
| Ambiente | Parcial | Curva 3 a 18 °C (`H1!X250`) frente a "20–30 °C" (`R15`) |
| Criterio de QC coherente | Falla | `H3!O50` evalúa la media (`P47`) con banda 71,92–88,08 ppb (±10,1 %); App. D p. 11 da ±15,1 % o ±1,5 ppb, lo que resulte mayor. ±10,1 % es deriva de span, no QC unipunto. La corrección afecta la decisión operativa de QC, no el presupuesto de incertidumbre. |

---

## 2. Mensurando y modelo de medición

### 2.1 Mensurando

- **Etapa 1 (este plan):** fracción molar de NO2, en nmol/mol, en el gas GPT entregado al puerto de muestra del APNA-370, dada por **una lectura individual** del canal NO2 (NOx − NO calculado por el equipo), en las condiciones de verificación, a ≈400 nmol/mol.
- **Etapa 2:** promedio horario de campo. Añade línea (residencia y NO + O3 en la línea), convertidor en matriz real, deriva, humedad, interferentes y promediación.

### 2.2 Modelo físico (quimioluminiscencia; cubierto por el curso, M6)

NO + O3 → NO2* → NO2 + hν. El canal NO mide directamente; el canal NOx pasa por el convertidor (eficiencia η). Si el equipo no aplica η internamente:

x_NO2 = (x_NOx − x_NO)/η

Las sensibilidades son c_NOx = 1/η, c_NO = −1/η y c_η = −x_NO2/η, y

u²(x_NO2) = [u²(NOx) + u²(NO) − 2·r·u(NOx)·u(NO)]/η² + (x_NO2/η)²·u²(η)

La expresión anterior **supone η independiente de los canales**. Si se estima con las mismas mediciones GPT, deben añadirse los términos cruzados con η; no desaparecen por usar s(AK). **No se corrige dos veces:** si el firmware ya aplica η, solo entra la incertidumbre residual de esa corrección. En el presupuesto A no se aplica una corrección explícita por η: su efecto empírico se evalúa mediante errores y variación entre jornadas.

**La covarianza es real en estos datos** (día 1 a 400, `H1!AI82:AJ91`): r = 0,641864 y s(AK) = 0,288685 nmol/mol, frente a 0,474497 si NO y NOx fuesen independientes. Por eso §5 usa la dispersión de la diferencia por lectura (`AK`), que ya incorpora la covarianza (identidad para los tres días en §5bis A.1b).

Además de la eficiencia, hay que caracterizar la **selectividad** del convertidor de molibdeno: responde a otras especies NOy (HNO3, PAN), lo que sesga positivamente en campo. También la extinción por H2O/CO2 de la quimioluminiscencia (conocimiento general; **verificar en el manual y en EN 14211**).

### 2.3 Asignación del valor de referencia (GPT)

Según la fórmula del libro (`H1!J82`, `Q82`, …), NO2_OUT = NO_ORG − NO_REM + NO2_imp, donde las tres magnitudes las mide **el propio canal NO**. Por tanto:

- La trazabilidad del NO2 llega por la **escala del canal NO**: cilindro de NO × dilución (`H5!T13:T17`). El fotómetro solo genera O3; su valor no entra en NO2_OUT. Se excluye (**SUPUESTO S2**).
- NO_ORG y NO_REM deben expresarse en concentración calibrada. Como la diferencia anula el intercepto, basta dividir ΔNO por la pendiente del canal NO del día (`AD43`, `AD145`, `AD253`). Contrastar con el procedimiento de **40 CFR 50 App. F** citado en `H6!I16`: **verificar en la norma**.
- `AM` contiene **NO2_CONV en ppb**, no η. η_libro = media(AM)/media(AL) (cociente de medias) da 0,986875/0,990754/0,988231 a 400 y 0,973672/0,986060/0,988538 a 200 (media(Y)/media(X)). El nivel cero no se usa para eficiencia.
- **Contraste normativo (EN 14211:2012, consultada en `docs_add/BS EN 14211_2012.pdf`):** §8.4.14, ecuación (17), E_c = 100[1 − (C_NOx,init − C_NOx,fin)/(C_NO,init − C_NO,fin)], ambas diferencias inicial menos final, cada C promedio de cuatro mediciones. El libro (`AM82=AL82-(AH82-AJ82)`, `AL82=AG82-AI82+I82`) tiene el mismo signo, pero añade al denominador `I82` (indicación en cero tratada como impureza): **no son fórmulas idénticas** (§5bis A.1a).
- Criterios: ≥ 98 % en aprobación de tipo (tabla 1) y < 95 % como criterio de acción del control periódico anual (tabla 6, §9.6.3); no intercambiar contextos. El 97,367 % (día 1, 200) es una alerta, no un dictamen: el ensayo del libro no sigue la secuencia de §8.4.14 (cuatro mediciones, estabilización, purga, niveles relativos al rango de certificación). **PENDIENTE D7:** impureza, escalas, configuración interna. 40 CFR 50 App. F: **verificar en la norma**.

### 2.4 Modelo operacional del presupuesto (común a los cuatro gases)

C = I − b̂ + δ_r + δ_d + δ_q, con u²(C) = s_r² + s_d² + u²(b̂) + u_q² y u²(b̂) = u_ref² + s_m²/3. I es la indicación NO2 (`AK`); E = I − NO2_OUT,corr conserva el signo; b̂ es la media de los tres errores medios diarios. s_r es la desviación de una lectura agrupada de tres jornadas de diez lecturas (ν = 27). s_E es la desviación de E dentro de día; s_m, la desviación de las tres medias diarias (ν = 2); s_d² = max(0,s_m²−s_E²/10) es la estimación ANOVA entre días (ν = 2 asignado). u_q = q/√12. Las sensibilidades son +1 salvo c_b̂ = −1. Se interpreta s_d²+s_m²/3 como **variación de un día nuevo más incertidumbre de la media de caracterización**, no como incertidumbre de la media de los mismos tres días.

**El efecto de η queda dentro de b̂ y de s_d**, por lo que no se añade una fila de convertidor. Si se corrige por η hay que introducir u(η), las dependencias correspondientes y reestimar el sesgo, sin aplicar dos veces la corrección del firmware. Si |b̂| > 2u(b̂), ajustar o corregir; de lo contrario se adopta corrección cero conservando u(b̂), sin añadir b̂². No se suma s_E como segunda repetibilidad.

### 2.5 Curva de calibración: dos métodos

**Datos.** H1 tiene cinco niveles nominales 0/100/200/300/400 ppb × diez pares × tres días: **150 pares por canal (NO y NOx)**, con X = NO entregado por dilución (NOx se ensaya con NO) e Y = indicación del canal. Precondición: en copia controlada **AE63 = W71, AE166 = W174, AE274 = W282** (el original apunta a V); §5bis recalcula desde las lecturas W. QC = 80 no es un sexto nivel. Los bloques GPT también tienen los cinco niveles y permiten una curva única de la diferencia NO2.

**GUM (estructura del Anexo H.3 de JCGM 100).** OLS sin ponderar Y = a + bX: b = Sxy/Sxx, a = Ȳ − bX̄, s = √[Σ(Y−a−bX)²/(n−2)], u(b) = s/√Sxx, u(a) = s√[ΣX²/(nSxx)], r(a,b) = −X̄√n/√ΣX². En t₀ = 400 nmol/mol:

u_G² ≡ u²[y(t₀)] = s²[1/n+(t₀−X̄)²/Sxx] = u(a)²+t₀²u(b)²+2t₀r(a,b)u(a)u(b).

Al centrar X la correlación de parámetros es cero y u_G no cambia. **u_G es la incertidumbre de la respuesta media ajustada**, no la de una lectura individual ni la de la inversión X = (I−a)/b. **SUPUESTO S7:** X fijo, residuos independientes de varianza común; u_ref se agrega aparte, sin dividir por √150.

**Falta de ajuste EN (adaptación de EN 14211:2012, §8.4.6/Anexo A y E.11).** Con la misma recta, por nominal c: r_c = Ȳ_c − (a + bX̄_c); para c > 0, r_c,rel = 100r_c/X̄_c; r_max = max|r_c,rel| sin el cero; u_l = (r_max/100)·t₀/√3, con el residuo medido. La norma pide al menos seis niveles incluido cero y cinco repeticiones; aquí hay cinco niveles y diez repeticiones: **desviación declarada**, no ensayo EN conforme.

**Selección.** A (adoptada): presupuesto de §2.4 para una lectura en día nuevo, sin término de curva. B: u_c,B² = max(u_G, u_l)² + u_ref² + u_q², sin s_r, s_d ni u(b̂) y sin sumar u_G y u_l; el máximo es una regla propuesta pendiente de aprobación. **Las curvas por canal solo informan y no se suman para NO2** (no hay covarianza cruzada de sus parámetros); la B del mensurando se calcula sobre una única curva de la diferencia `AK` frente a NO2_OUT,corr.

Referencias de método: JCGM 100:2008, Anexo H.3; SOL_M5 §7 y handout NO/NOx del curso (las ecuaciones se reproducen aquí). JCGM 101 no se ejecutó.

### 2.6 Qué no cubre el curso / normas

El curso cubre GPT, eficiencia, selectividad, covarianza NO/NOx y la forma de laboratorio de EN 14211 (con 2·u_r² por los dos canales); ese factor no se añade a s(AK), que ya es la dispersión de la diferencia emparejada. Las especificaciones del manual APNA-370 (±1 % FS de reproducibilidad, linealidad y deriva diaria, según el checklist) son control y **no se suman** a las componentes empíricas. De EN 14211:2012 solo se contrastaron §8.4.14, tablas 1 y 6/§9.6.3, §8.4.6/Anexo A y E.11. En 40 CFR Part 50 App. F se verificaron §§1.5.10 y 2.4.10 (eficiencia del convertidor >96 %; PDF pp. 97 y 103); Part 53 se cotejó para rango, ruido y LDL (§53.20, p. 26; §53.23(b), p. 29; §53.23(c), p. 30; tabla B-1, p. 39). No se encontró en el repositorio el texto primario de 40 CFR Part 58 App. A; el QA Handbook lo resume pero no lo reproduce íntegramente, así que su fórmula y aplicabilidad siguen **pendientes de verificar en el texto vigente**. El cotejo de la plantilla de validación del QA Handbook no reemplaza el texto reglamentario ni constituye un presupuesto GUM.

#### Cotejo con la plantilla EPA de validación de NO₂/NOx/NO

Criterios de la tabla “NO2, NOx, NO Validation Template” del *QA Handbook, Volume II, Appendix D*, rev. 1 (03/2017), pp. impresas 11–13/54. La tabla se titula NO₂ y no presenta tablas separadas para NO o NOx. “Crítico”, “operacional” y “sistemático” son categorías de validación del Handbook, no una declaración de que todas las filas sean requisitos CFR.

| Categoría | Control, aceptación y frecuencia | Referencia en Appendix D |
|---|---|---|
| Crítico | QC de un punto, analizador único: cada 14 días; diferencia <±15,1 % o <±1,5 ppb, lo que sea más amplio; rango de concentración indicado 0,005–0,08 ppm. La plantilla lo describe como recomendación basada en DQO. | p. 11, fila “One Point QC Check” |
| Crítico | Cero/span cada 14 días: cero <±3,1 ppb a 24 h y <±5,1 ppb para >24 h–14 días; span <±10,1 %. La plantilla lo atribuye al QA Handbook/recomendación relacionada con DQO. | p. 11, fila “Zero/span check” |
| Crítico | Eficiencia del convertidor: evaluación cada 14 días y durante calibraciones multipunto, span y auditoría; requisito citado de 40 CFR 50 App. F §§1.5.10 y 2.4.10: >96 %. El intervalo 96–104,1 % está identificado expresamente como recomendación, no como requisito reglamentario. | p. 11, fila “Converter Efficiency” |
| Operacional | Verificación/calibración al recibir, ajustar, reparar, instalar o mover; luego cada 182 días si cero/span manual es quincenal, o cada 365 días si cero/span continuo es diario. Multipunto de cero y cuatro puntos ascendentes; todos <±2,1 % o <±1,5 ppb de la recta de mejor ajuste (lo más amplio); pendiente 1±0,05, recomendación. En la instalación/movimiento se listan además tiempo de residencia del instrumento <2 min y parámetro dinámico >2,75 ppm·min. | p. 12, fila “Verification/Calibration” |
| Operacional | Evaluación anual de desempeño: todos los sitios cada 365 días/una vez por año calendario; niveles 3–10 <±15,1 %; niveles 1–2 <±1,5 ppb o <±15,1 %. NPAP: 20 % de los sitios por año calendario; niveles 1–2 <±1,5 ppb y los demás <±15,1 %. | p. 11, filas “Annual Performance Evaluation” y “Federal Audits (NPAP)” |
| Operacional | Estándares gaseosos: cilindros trazables a NIST; 50–100 ppm NO en N₂ con <1 ppm NO₂; proveedor participante en el programa EPA de verificación de gases. Aire cero anual, por debajo del LDL. Dilución: anual o tras falla QC/PE; <±2,1 %, recomendación basada en el requisito de SO₂, no criterio CFR específico de NO₂. Ruido anual <0,005 ppm y LDL anual <0,01 ppm; la prueba LDL se recomienda. | p. 12, filas “Gaseous Standards”, “Zero Air”, “Gas Dilution Systems”, “Noise” y “Lower detectable level” |
| Sistemático | Precisión con QC de un punto: CV con límite de confianza del 90 % <15,1 %; sesgo: límite de confianza del 95 % <±15,1 %. Cálculo anual y cuando corresponda a estimaciones de valor de diseño. | p. 13, filas “Precision” y “Bias” |
| Sistemático | Unidades de reporte ppb; redondeo a una décima con dígitos siguientes truncados para los cálculos de promedios/NAAQS; completitud anual ≥75 % de horas y, para estándar horario, secuencia de tres años completos, cuatro trimestres por año, ≥75 % de días de muestreo por trimestre y ≥75 % de horas por día. Verificación anual de tiempo de residencia de muestra <20 s. | pp. 12–13, filas correspondientes |

La introducción del Appendix D (pp. 2–3) establece que los incumplimientos críticos normalmente invalidan los datos salvo justificación documentada; los operacionales los vuelven sospechosos hasta investigación y evaluación de evidencia QC; los sistemáticos afectan principalmente interpretación/incertidumbre, no invalidan por sí mismos cada observación. En el texto primario cotejado se verificaron 40 CFR Part 50 App. F §§1.5.10 y 2.4.10 (eficiencia >96 %, PDF pp. 97 y 103) y 40 CFR Part 53 §53.20 (rango, PDF p. 26), §53.23(b) (ruido, p. 29), §53.23(c) (LDL, p. 30) y tabla B-1 (p. 39). Part 50 App. F §§1.3.1–1.3.2 y 40 CFR Part 58 App. A §§2.6.1, 3.1–3.1.3 y 4 deben cotejarse en el texto primario vigente antes de concluir aplicabilidad; este último no está en el repositorio y el QA Handbook no lo reproduce íntegramente. Los criterios de control no se suman al presupuesto de incertidumbre; el impacto de una falla QC sobre validez, corrección y regla de decisión queda pendiente del procedimiento QA aprobado y de las obligaciones aplicables.

---

## 3. Evidencia que debe conseguir el cliente

**Imprescindible**

| Evidencia | Para qué |
|---|---|
| Certificado del cilindro EI0085279 (valor, U, **k**, fecha, vigencia el 21–23/09/2026 —el código 080822CA-5 sugiere emisión en 2022—, impureza de NO2) | u_ref (19 % de la varianza) |
| Certificados de los MFC del 4010M (caudal, U, k, intervalo) y **serie real** del equipo | Sensibilidad de la dilución; aclarar la serie "9197" |
| Manual y configuración del APNA-370: ¿aplica η el firmware? Tipo de convertidor, temperatura, tiempo de integración | Evitar la doble corrección y definir la lectura individual |
| Registros GPT originales: secuencia, tiempos de estabilización, O3 generado, NO residual | Validez del GPT (NO residual suficiente) y causa del error del día 3 (−8,5 nmol/mol) |
| Analistas y fechas reales de H3/H4, y registros que demuestren que son series distintas | Hoy H3 = H4 (Analista 1) |
| Temperatura de referencia para "20–30 °C" | Validez de la curva 3 (18 °C) |

**Recomendable:** ensayo de selectividad del convertidor; ensayo de residencia de la línea (NO + O3); historial de cero/span y de η a lo largo del año; comparación interlaboratorio.

---

## 4. Correcciones al Excel (copia controlada; no modificar el original)

| Prio. | Celda | Problema verificado | Corrección |
|---|---|---|---|
| 1 | `H5!T123` | `=SUM(T117:U122)` | `=SQRT(SUMSQ(...))` sobre filas estándar y depuradas del mismo nivel |
| 1 | `H5!F37:Q41`, `T117` | Tipo A del canal NO y de cuatro niveles | Usar E de NO2 por GPT por nivel, con s_r, s_d y u(b̂) (§5) |
| 1 | `H5!T15`, `T118` | J99 (estándar) tratado como expandido y fotómetro ajeno al GPT | Eliminar la fila del fotómetro del presupuesto de NO2 (S2) |
| 1 | `H5!T119:T122`; `H5!T14`, `N16/T16`, `N17/T17` | Cilindro y MFC sumados como % de concentración; asignación gas/aire no uniforme entre libros (D6) | En **este libro** `T16` = 0,540 % es **aire** y `T17` = 0,420 % es **gas** (U relativas, no caudales); `T14` = 1,000 % es el cilindro. u_rel,ref = √[(U_cil/k)² + (c·U_g/k)² + (c·U_a/k)²], c = 1 − X̄/C_cil = 0,992162, k_cert = 2 SUPUESTO: U/(100·k) **una sola vez** (D10) |
| 1 | `H1!AE63`, `AE166`, `AE274` | `=V71`, `=V174`, `=V282` | `=W71`, `=W174`, `=W282`. Volver a evaluar las pendientes y la linealidad del NOx |
| 1 | `H1!Q82:AL91` y bloques 190, 298 | NO2_OUT con NO bruto | NO2_OUT,corr = (NO_ORG − NO_REM)/b_NO,día + NO2_imp |
| 1 | `H6!A59` | "3,52 %" | Declarar nivel, u_c, ν_eff, k, U y alcance |
| 2 | `H1!AD64:AD66`, `AD167:AD169`, `AD275:AD277` | Resúmenes NOx dependen de AE63/166/274 erróneas | Después de corregir a W, recalcular SLOPE/INTERCEPT/RSQ de los cinco puntos medios por día; AE63/166/274 **son respuestas a 400, no pendientes**. Para incertidumbre global usar los 150 pares individuales, no cinco medias (§5bis B.1) |
| 2 | `H1!AG82:AM91`, `AG190:AM199`, `AG298:AM307` | No hay identidad de covarianza ni errores corregidos documentados | Crear auxiliares Xcorr=(AG−AI)/b_NO+I, E=AK−Xcorr; verificar AK=AJ−AI por fila, CORREL, COVARIANCE.S e identidad de varianzas. No sobrescribir la indicación AK ni propagar los canales como independientes |
| 2 | `H1!AL82:AM91` y días 2–3; `X82:Y91` (200) | AM/Y es NO2 convertido, no η; el cociente del libro no es idéntico a EN (17) | Conservar `eta_libro=AVERAGE(AM)/AVERAGE(AL)` y crear `eta_EN=1-(AVERAGE(AH)-AVERAGE(AJ))/(AVERAGE(AG)-AVERAGE(AI))`; con escalas calibradas, dividir **cada** diferencia por su pendiente diaria (D7) |
| 2 | Nuevos auxiliares en copia controlada | H5 no calcula ANOVA, u(b̂), Welch–Satterthwaite ni curvas de 150 pares | Crear los nombres de §5bis A.2–A.8 (X̄ = 402,079522 ppb) y B.1–B.5 (por canal y diferencia GPT; residuos sin cero); validar antes con B.6. No sumar s_E, η, s_res ni u_l a A |
| 2 | `H5!T89:T91` | `I18/SQRT(6)`; `/400` | `=I18/SQRT(12)` en nmol/mol |
| 2 | `H5!T19` | k = 2 fijo; ν_eff anterior redondeado a 5,0 | `=T.INV.2T(0.05,INT(nu_eff))`; usar 4,960978846 → 4 → 2,776445105, no truncar 5,0 ya redondeado (D4) |
| 2 | `H1!Y100` | `=I92` (respuesta NO2) cuando el resto de la columna es NO2_CONV | `=K92`, o excluir el nivel cero de la pendiente de η |
| 2 | `H1!E94` | % error en cero (61 %) | Error absoluto en nmol/mol |
| 2 | `H4!I74` | F = 0,690 < 1 comparado con el crítico **inferior** 0,315 → "desiguales". Es erróneo: p = 0,29 | Comparar el p bilateral de `F.TEST` con α, o usar Welch sin pre-test |
| 2 | `H4!I100:I101`, `P100:P101` | Comparan p (`I87`, `I89`, `P88`, `P90`) con t crítico. Las conclusiones coinciden por azar (t = 0,68 y −1,02) | `=IF(p_bilateral<0.05,…)` |
| 2 | H3 / H4 | `H3!L37:L46 = H4!I37:I46` y `P = K` (datos duplicados); misma fecha en H4 (`J31 = Q31`) | Repetir con datos independientes. Retirar de `H6!B49` "días y condiciones" |
| 2 | `H3!O50`, `H6!B48` | `O50` usa `=IF(AND(P47>=71.92,P47<=88.08),"CUMPLE","NO CUMPLE")`: evalúa la media de diez lecturas `P47=81.207 ppb` dentro de 80±10,1 %. QA Handbook App. D NO₂ establece QC unipunto cada 14 días: ±15,1 % o ±1,5 ppb, lo que resulte mayor (p. 11); ±10,1 % es deriva de span. | En copia controlada, sustituir la fórmula de `H3!O50` por `=IF(ABS(P47-80)<=MAX(0.151*80,1.5),"CUMPLE","NO CUMPLE")` (media de QC respecto al objetivo de 80 ppb); equivale a banda 67,92–92,08 ppb. El resultado actual 81,207 ppb cumple con ambas bandas; los promedios 88,08–92,08 o 67,92–71,92 ppb pasarían de NO CUMPLE a CUMPLE. `H6!B48` debe decir el criterio completo ±15,1 % o ±1,5 ppb, el que sea mayor. Es criterio operativo de QC, no componente ni criterio de incertidumbre. La plantilla lo presenta como recomendación basada en DQO; aplicabilidad legal se confirma en Part 58 App. A. No modificar el Excel ni recalcular U. Cita: QA Handbook Vol. II, App. D, rev. 1, p. 11. |
| 3 | `H1!AD21`, `H5!T25` | Serie 9197 del 4010M igual a la del Environics 6103 de los libros de O3/SO2; el libro de CO da 33400918 | Confirmar con la etiqueta y el certificado |
| 3 | `H2!L59:N60` | Valores en ppm sin conversión | ×1000: 2s₀ = 0,050 nmol/mol |

---

## 5. Presupuesto modelo con los datos disponibles

**Alcance y elección:** se adopta la **variante A**: lectura individual del canal NO2 en un **día nuevo de banco**, a ≈400 nmol/mol, frente a NO2_OUT corregido por la pendiente NO del día. Datos: `H1!AG82:AM91`, `AG190:AM199`, `AG298:AM307` e `I` de las mismas filas (impureza). **Ningún término de curva entra en A** (ni u_G, u_l, s_res ni otra fila de η); B se informa como sensibilidad de la respuesta media.

| Dato (recalculado) | Día 1 | Día 2 | Día 3 |
|---|---:|---:|---:|
| b_NO (pendiente del canal NO) | 1,00924 | 1,00078 | 1,00795 |
| NO2_OUT del libro (`AL`) | 407,237 | 400,823 | 405,391 |
| NO2_OUT,corr | 403,521 | 400,513 | 402,204 |
| NO2 indicado (`AK`), media | 403,555 | 395,164 | 393,730 |
| s(AK) por lectura | 0,289 | 0,427 | 0,275 |
| E = AK − OUT,corr | +0,034 | −5,349 | −8,474 |
| η = AM/AL | 0,987 | 0,991 | 0,988 |

Resultados derivados: s_r agrupada = 0,337 (ν = 27); s_E agrupada = 0,849; s_m = 4,304; s_d = 4,295 (ν = 2); b̂ = −4,60; X̄ = 402,08 nmol/mol.

**Supuestos**

- **SUPUESTO S1:** las U relativas de `H5!T14=1,000 %` (cilindro), **T17=0,420 % (gas)** y **T16=0,540 % (aire)** tienen k_cert=2; deben confirmarlo los certificados. Se tratan como contribuciones independientes. `T13=51,300 ppm` equivale a 51300,000 ppb. c=0,992162193; u_rel,ref=0,604295574 % y u_ref=2,429748753 nmol/mol a X̄=402,079521812, sin otra división por 2.
- **SUPUESTO S2:** la referencia GPT depende de la escala NO, cilindro y dilución, no del valor del fotómetro; confirmar procedimiento y diagrama.
- **SUPUESTO S3:** lecturas independientes dentro de día; integración, tiempos y estabilización pendientes.
- **SUPUESTO S4:** los tres días representan un día nuevo del mismo régimen; ν(s_d)=2 es una asignación aproximada.
- **SUPUESTO S5:** ν=∞ para las componentes Tipo B por falta de información de fiabilidad; no es una consecuencia automática de ser Tipo B.
- **SUPUESTO S6:** NO2_imp = columna `I` (indicación de cero) tal cual; su trazabilidad, la incertidumbre de la pendiente NO y la dependencia referencia/indicación no están separadas: §5 es **condicional**.
- **SUPUESTO S7 (curva):** X fijo, OLS homocedástico y residuos independientes; no demostrado (la referencia GPT comparte mediciones con la respuesta).

| Fuente | Valor y origen | Tipo / distribución | Divisor | u(x_i) nmol/mol | c_i | \|c_i\|·u | % var. | ν |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Repetibilidad (1 lectura, incluye la covarianza NO/NOx) | s_r agrupada, `AK` | A, normal | 1 | 0,337 | 1 | 0,337 | 0,4 | 27 |
| Variación entre días (incluye la variación de η) | s_d (ANOVA) | A, normal | 1 | 4,295 | 1 | 4,295 | 60,2 | 2 |
| Referencia: cilindro + dilución (parte de u(b̂)) | 0,604295574 % × 402,079521812 (S1) | B, normal | 2 (en cada U, una vez) | 2,430 | −1 | 2,430 | 19,3 | ∞ |
| Estimación del sesgo b̂ (parte estadística) | s_m/√3 | A, normal | √3 | 2,485 | −1 | 2,485 | 20,1 | 2 |
| Resolución | q = 0,01 | B, rectangular | √12 | 0,0029 | 1 | 0,0029 | 0,0 | ∞ |

Las dos filas del sesgo descomponen **una sola** u²(b̂)=u_ref²+s_m²/3; no se vuelve a sumar u(b̂). El signo −1 proviene de −b̂ y se eleva al cuadrado al combinar varianzas.

- **u_c** = √30,639473931 = 5,535293 → **5,54 nmol/mol**.
- **ν_eff = 4,96** (sin redondear 4,960979); ⌊ν_eff⌋ = **4**.
- **k** = t₀,₉₇₅(4) = **2,776445**.
- **U = 15 nmol/mol (3,8 % a 400 nmol/mol)**; sin redondear 15,368438 nmol/mol (3,842110 %). Cobertura aproximada del 95 %, condicionada a S1–S6 y a la aproximación de A.8.

**Sesgo:** b̂=−4,596521812, u(b̂)=3,475231265 y |b̂|/u=1,322652066<2: no significativo según la regla a 400; **corrección adoptada cero**, conservando u(b̂). No se añade b̂²: se elimina la antigua cifra u_c'=7,2 que aplicaba una combinación ajena al modelo. A 200, b̂=−3,670882289, u(b̂)=1,301192811 y razón=2,821167053>2: investigar ganancia relativa NOx/NO y η, ajustar o corregir y reestimar. No basta con ampliar U ni extrapolar la decisión de 400.

**Sensibilidad B, no adoptada.** Por canal: NO u_c[y(400)] = 0,318797 y u_l = 0,846687; NOx 0,430093 y 1,659640 nmol/mol; no se suman para NO2. Sobre la **diferencia GPT única**: u_c[y(400)] = 0,330582 y u_l = 1,915655; entra max = u_l. Con u_ref y u_q: **u_c,B = 3,094095 nmol/mol; ν_eff,B = ∞ (S5); k_B = 1,959964; U_B = 6,064314 ≈ 6,1 nmol/mol**, sin s_r, s_d ni u(b̂). Es sensibilidad de la respuesta media ajustada con referencia compartida, no incertidumbre de una lectura individual; la regla del máximo requiere aprobación.

**Sensibilidad a la referencia:** con AL del libro sin corregir, b̂ = −7,000667, u_c = 5,388611, ν_eff = 5,129431 → 5, k = 2,570582 y U = 13,851866 ≈ 14 nmol/mol. No es el presupuesto adoptado: la corrección por pendiente cambia el sesgo y, al cruzar el entero 5, también k.

**Lectura del resultado**

- Domina la **variación entre días**, sobre todo por el día 3: primero explicarla; más jornadas reestiman s_d y sus grados de libertad, pero no autorizan dividir U por √n.
- **Fuera del presupuesto (no nulos):** selectividad del convertidor, H2O/CO2, residencia y formación de NO2 en la línea, deriva entre verificaciones, aire cero (impureza de NO2) y promediación horaria.

---

## 5bis. Memoria de cálculo

Cálculos con `python -I` y biblioteca estándar (`zipfile`, `xml.etree.ElementTree`, `statistics`, `math`), leyendo fórmulas y valores XML sin modificar el libro; precisión completa, seis a nueve decimales en las tablas. §5 da u_c con tres cifras y U con dos cifras significativas (regla común a los cuatro gases). La reproducción con Excel no depende de ningún script.

**Convención Excel:** funciones en inglés, punto decimal y coma entre argumentos; adaptar separadores y nombres a la instalación. H1/H5 son los alias definidos al inicio: `H1!AG82` representa `'1. LIN, CURV DE CAL Y SENSI'!AG82`. Todos los nombres siguientes son **auxiliares propuestos para una copia controlada**, no celdas ni nombres existentes: `Xcorr_1`, `Ispan_1`, `E_1` son vectores de diez filas calculados en A.1; análogos 2/3; `sr`, `sm`, `sd`, `uref`, `uq`, `bias`, etc. son resultados del paso indicado. No se atribuyen direcciones originales a auxiliares nuevos. t0=`H5!T11`=400,000 ppb; q=`H5!I18`=0,010 ppb; `k_cert=2` es SUPUESTO S1, no lectura del certificado.

### A.1 Entradas verificadas: GPT, eficiencia y referencia corregida

**1. Entradas.** Solo las 30 lecturas GPT a 400, filas 82:91, 190:199 y 298:307 (no un rango continuo). Encabezados `AG81:AM81`: NO_ORG (enlazado a la respuesta NO de la curva, p. ej. `AG82=W40`), NOx_ORG, NO_REM, NOx_REM, NO2 indicado, NO2_OUT, NO2_CONV; `AM` **no almacena η**. `I` es la indicación NO2 a cero, usada por el libro como impureza (no certificada). Valores (ppb) y referencia corregida:

| Día / fila H1 | AG NO_ORG | AH NOx_ORG | AI NO_REM | AJ NOx_REM | AK indicado | I impureza asumida | Xcorr calculado |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 / 82 | 406.310 | 408.950 | 0.740 | 404.170 | 403.430 | 1.090 | 402.946389 |
| 1 / 83 | 406.710 | 409.290 | 0.110 | 404.000 | 403.890 | 1.390 | 404.266958 |
| 1 / 84 | 406.090 | 408.850 | 0.030 | 403.940 | 403.910 | 1.030 | 403.371903 |
| 1 / 85 | 405.910 | 409.940 | 0.900 | 404.640 | 403.740 | 1.630 | 402.931517 |
| 1 / 86 | 405.080 | 409.670 | 0.320 | 404.150 | 403.830 | 1.600 | 402.653806 |
| 1 / 87 | 406.620 | 409.500 | 1.000 | 404.160 | 403.160 | 1.990 | 403.895931 |
| 1 / 88 | 406.520 | 409.990 | 0.880 | 404.590 | 403.710 | 1.470 | 403.395748 |
| 1 / 89 | 406.940 | 409.780 | 0.620 | 403.890 | 403.270 | 1.620 | 404.219522 |
| 1 / 90 | 406.700 | 409.150 | 1.010 | 404.320 | 403.310 | 1.040 | 403.015291 |
| 1 / 91 | 406.940 | 409.870 | 0.380 | 403.680 | 403.300 | 1.680 | 404.517324 |
| 2 / 190 | 401.040 | 400.650 | 1.610 | 396.040 | 394.430 | 1.070 | 400.189567 |
| 2 / 191 | 400.150 | 400.330 | 1.120 | 396.640 | 395.520 | 1.510 | 400.229878 |
| 2 / 192 | 400.170 | 399.680 | 1.120 | 396.030 | 394.910 | 1.980 | 400.719863 |
| 2 / 193 | 399.430 | 400.060 | 1.040 | 396.710 | 395.670 | 1.930 | 400.010376 |
| 2 / 194 | 400.220 | 399.830 | 1.100 | 396.700 | 395.600 | 1.230 | 400.039808 |
| 2 / 195 | 400.080 | 399.740 | 1.600 | 397.280 | 395.680 | 1.260 | 399.430306 |
| 2 / 196 | 400.420 | 400.990 | 1.520 | 396.500 | 394.980 | 1.440 | 400.029979 |
| 2 / 197 | 401.760 | 400.110 | 1.050 | 396.020 | 394.970 | 1.960 | 402.358572 |
| 2 / 198 | 400.610 | 400.160 | 1.710 | 396.760 | 395.050 | 1.890 | 400.479979 |
| 2 / 199 | 401.230 | 400.210 | 1.190 | 396.020 | 394.830 | 1.910 | 401.639093 |
| 3 / 298 | 405.560 | 399.500 | 1.750 | 395.160 | 393.410 | 1.690 | 402.313873 |
| 3 / 299 | 405.190 | 399.070 | 1.360 | 395.380 | 394.020 | 1.890 | 402.533716 |
| 3 / 300 | 405.740 | 399.770 | 1.860 | 396.060 | 394.200 | 1.400 | 402.093321 |
| 3 / 301 | 405.150 | 400.000 | 1.570 | 395.150 | 393.580 | 1.210 | 401.605688 |
| 3 / 302 | 405.010 | 399.980 | 1.140 | 394.590 | 393.450 | 1.270 | 401.953400 |
| 3 / 303 | 405.180 | 400.170 | 1.340 | 395.330 | 393.990 | 1.540 | 402.193637 |
| 3 / 304 | 405.570 | 400.670 | 1.550 | 395.200 | 393.650 | 1.550 | 402.382217 |
| 3 / 305 | 405.060 | 400.170 | 1.410 | 395.170 | 393.760 | 1.090 | 401.555136 |
| 3 / 306 | 405.900 | 399.790 | 1.500 | 395.310 | 393.810 | 1.710 | 402.919218 |
| 3 / 307 | 405.100 | 400.630 | 1.260 | 394.690 | 393.430 | 1.840 | 402.493637 |

Pendientes NO diarias (cinco medias): `AD43=1.009241138835988` (`SLOPE(AE38:AE42,AD38:AD42)`), `AD145=1.000777793774428`, `AD253=1.007952912228520`. No son las pendientes globales de B.1; su incertidumbre no se agrega como fila (PENDIENTE, S6).

**2. Fórmula de referencia:** Xcorr_kj=(NO_ORG_kj−NO_REM_kj)/b_NO,k+I_cero,kj. Como b_NO,k es constante durante cada jornada, X̄corr_k=(NŌ_ORG,k−NŌ_REM,k)/b_NO,k+Ī_cero,k; X̄_span=ΣX̄corr_k/3.

**3. Sustitución:** primera fila Xcorr_82=(406.310−0.740)/1.009241138835988+1.090=402.946389314 ppb. Medias por día:

- Día 1: (406.382−0.599)/1.009241138835988+1.454=**403.521438975** ppb.
- Día 2: (400.511−1.306)/1.000777793774428+1.618=**400.512742153** ppb.
- Día 3: (405.346−1.474)/1.007952912228520+1.519=**402.204384307** ppb.

**4. Resultado:** N_span=10+10+10=30; X̄_span=(403.521438975+400.512742153+402.204384307)/3=**402.079521812 ppb**. Las medias AL del libro son 407.237/400.823/405.391 ppb; no se usan como referencia adoptada.

**5. Excel:** crear `Xcorr_1=(H1!AG82:AG91-H1!AI82:AI91)/H1!AD43+H1!I82:I91`, `Ispan_1=H1!AK82:AK91`; análogos Xcorr_2/Ispan_2 en 190:199 con AD145 y Xcorr_3/Ispan_3 en 298:307 con AD253. Por fila: `=(H1!AG82-H1!AI82)/H1!AD43+H1!I82` y rellenar hasta 91, con pendiente absoluta en la implementación. `=AVERAGE(Xcorr_1,Xcorr_2,Xcorr_3)` → Xbar_span. N_span: `=COUNT(Xcorr_1)+COUNT(Xcorr_2)+COUNT(Xcorr_3)`.

#### A.1a Eficiencia GPT a 200 y 400, fórmula exacta y contraste EN (D7)

**1. Entradas.** Fórmulas originales: `AL82=AG82-AI82+I82` y `AM82=AL82-(AH82-AJ82)`; a 200, `X82=S82-U82+I82` y `Y82=X82-(T82-V82)`. Se comprobaron también sus valores almacenados en las treinta filas por nivel. Para 200 se leen S:T:U:V e I, filas 82:91/190:199/298:307; para 400, AG:AH:AI:AJ e I, ya transcritos. Las medias de los diez valores son:

| Día / nominal ppb | NO_ORG | NOx_ORG | NO_REM | NOx_REM | I_cero | OUT bruto | CONV bruto |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 / 200 | 203.345 | 205.504 | 0.495 | 200.125 | 1.454 | 204.304 | 198.925 |
| 1 / 400 | 406.382 | 409.499 | 0.599 | 404.154 | 1.454 | 407.237 | 401.892 |
| 2 / 200 | 200.043 | 199.901 | 1.019 | 197.104 | 1.618 | 200.642 | 197.845 |
| 2 / 400 | 400.511 | 400.176 | 1.306 | 396.470 | 1.618 | 400.823 | 397.117 |
| 3 / 200 | 201.514 | 199.972 | 1.230 | 197.659 | 1.519 | 201.803 | 199.490 |
| 3 / 400 | 405.346 | 399.975 | 1.474 | 395.204 | 1.519 | 405.391 | 400.620 |

**2. Fórmulas.** ΔNO=NO_ORG−NO_REM y ΔNOx=NOx_ORG−NOx_REM son ambas inicial menos final. η_libro=CONV/OUT=1−ΔNOx/(ΔNO+I_cero). Por lectura se usa su propio numerador y denominador; por jornada se adopta **cociente de medias**, η_libro,k=CONV̄_k/OUT̄_k. No es media(CONV/OUT). EN 14211:2012 §8.4.14 (17), consultada directamente, define **η_EN=1−ΔNOx/ΔNO**, sin I_cero. Para comparar escalas calibradas, η_EN,esc=1−(ΔNOx/b_NOx,k)/(ΔNO/b_NO,k), con b_NOx de las cinco medias corregidas de B.1. No se cambia solo el denominador a OUT,corr conservando ΔNOx bruto.

**3. Sustitución y 4. resultados.** La primera lectura de cada ensayo y los cocientes de medias quedan explícitos:

| Día / nivel | Primera lectura: CONV/OUT, ppb/ppb → η | Cociente de medias CONV̄/OUT̄ → η_libro | η_EN bruta | η_EN,esc |
|---|---|---|---:|---:|
| 1 / 200 | 197.010/202.820 → 0.971353910 | 198.925/204.304 → **0.973671587** | 0.973482869 | 0.973696859 |
| 1 / 400 | 401.880/406.660 → 0.988245709 | 401.892/407.237 → **0.986874965** | 0.986827935 | 0.986934232 |
| 2 / 200 | 197.700/199.840 → 0.989291433 | 197.845/200.642 → **0.986059748** | 0.985946419 | 0.985891711 |
| 2 / 400 | 395.890/400.500 → 0.988489388 | 397.117/400.823 → **0.990754024** | 0.990716549 | 0.990680411 |
| 3 / 200 | 199.580/201.760 → 0.989195083 | 199.490/201.803 → **0.988538327** | 0.988451399 | 0.988358181 |
| 3 / 400 | 401.160/405.500 → 0.989297164 | 400.620/405.391 → **0.988231115** | 0.988186851 | 0.988091498 |

Ejemplo completo día 1 a 400: ΔNO=406.382−0.599=405.783; ΔNOx=409.499−404.154=5.345; OUT=405.783+1.454=407.237; CONV=407.237−5.345=401.892; η_libro=401.892/407.237. La norma da 1−5.345/405.783=0.986827935. En escalas calibradas: 1−(5.345/1.017451860285964)/(405.783/1.009241138835988)=0.986934232. A 200, día 1: 1−(205.504−200.125)/(203.345−0.495)=0.973482869. Cada otra fila sustituye sus cuatro medias en las mismas diferencias. Para cada lectura restante se aplican exactamente las expresiones por fila de las entradas; no se asigna a las diez lecturas el cociente diario.

**5. Excel:** `=H1!AM82/H1!AL82` por lectura, rellenar hasta 91; por jornada `=AVERAGE(H1!AM82:AM91)/AVERAGE(H1!AL82:AL91)`; día 2 sustituir 82:91 por 190:199 y día 3 por 298:307. A 200 usar Y/X. EN bruta día 1/400: `=1-(AVERAGE(H1!AH82:AH91)-AVERAGE(H1!AJ82:AJ91))/(AVERAGE(H1!AG82:AG91)-AVERAGE(H1!AI82:AI91))`. Versión de escalas: dividir el numerador por b_NOx_dia y el denominador por H1!AD43; análogamente los otros días. Las tres b_NOx_dia se calculan después de AE63/166/274=W71/W174/W282, no con los valores erróneos del original.

**Alcance normativo:** se verificaron la ecuación (17) y el signo, **no la equivalencia de la impureza ni la conformidad del ensayo** (criterios 98 %/95 % y secuencia en §2.3). No se estima u(η) como 1−η ni se corrige η dos veces; en A su efecto queda dentro de b̂ y s_d.

#### A.1b Covarianza emparejada NO/NOx a 400

**1. Entradas:** los vectores AI/AJ/AK de las treinta filas transcritas en A.1. Se verificó exactamente `AK=AJ−AI` por fila; AK son valores numéricos almacenados, no una fórmula que el lector deba suponer. Las medias AI/AJ son 0.599/404.154, 1.306/396.470 y 1.474/395.204 ppb.

**2. Fórmula:** cov(NO,NOx)=Σ_j(AI_j−AĪ)(AJ_j−AJ̄)/9; r=cov/[s(AI)s(AJ)]. Identidad: s(AK)²=s(AI)²+s(AJ)²−2cov. Sin covarianza: s_indep=√[s(AI)²+s(AJ)²].

**3. Sustitución y 4. resultados:** por día, las varianzas se calculan sobre diez parejas, ν=9:

| Día / filas | s(AI), ppb | s(AJ), ppb | cov, ppb² | r | s(AI)²+s(AJ)²−2cov, ppb² | s(AK)², ppb² | s(AK), ppb | s_indep, ppb |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 / 82:91 | 0.366407484 | 0.301485212 | 0.070904444 | 0.641864132 | 0.083338889 | 0.083338889 | 0.288684757 | 0.474497395 |
| 2 / 190:199 | 0.268584768 | 0.429987080 | 0.037488889 | 0.324612906 | 0.182048889 | 0.182048889 | 0.426671875 | 0.506977975 |
| 3 / 298:307 | 0.219403231 | 0.399727685 | 0.066204444 | 0.754883440 | 0.075511111 | 0.075511111 | 0.274792851 | 0.455982456 |

Día 1: s(AK)=√[0.366407484²+0.301485212²−2·0.641864132·0.366407484·0.301485212]=0.288684757 ppb; días 2/3 sustituyen los valores de su fila. Con precisión completa la diferencia entre ambos lados es menor que 10⁻¹³ ppb² en los tres días. **Se usa s(AK)**: no se suman s(NO) y s(NOx) como fuentes independientes ni se vuelve a añadir cov al presupuesto. Esta comprobación incorpora la covarianza de la diferencia, no toda la dependencia entre NO2 y su referencia GPT compartida.

**5. Excel:** `=STDEV.S(H1!AI82:AI91)`, `=STDEV.S(H1!AJ82:AJ91)`, `=CORREL(H1!AI82:AI91,H1!AJ82:AJ91)`, `=COVARIANCE.S(H1!AI82:AI91,H1!AJ82:AJ91)`; `=VAR.S(H1!AI82:AI91)+VAR.S(H1!AJ82:AJ91)-2*COVARIANCE.S(H1!AI82:AI91,H1!AJ82:AJ91)` debe coincidir con `=VAR.S(H1!AK82:AK91)`. Repetir 190:199 y 298:307. Verificación por fila `=H1!AK82-(H1!AJ82-H1!AI82)` →0.

### A.2 Repetibilidad agrupada de una lectura

1. **Entradas:** `Ispan_1=H1!AK82:AK91`, `Ispan_2=AK190:AK199`, `Ispan_3=AK298:AK307`, con todos los valores en A.1. Medias 403.555000/395.164000/393.730000 ppb; sumas de cuadrados respecto de cada media 0.750050000/1.638440000/0.679600000 ppb².
2. **Fórmula:** s_k=√[Σ(I_kj−Ī_k)²/9]; s_r²=Σ_k9s_k²/27; ν_r=3·9.
3. **Sustitución:** s_1=√(0.750050000/9)=0.288684757; s_2=√(1.638440000/9)=0.426671875; s_3=√(0.679600000/9)=0.274792851; s_r=√[(0.750050000+1.638440000+0.679600000)/27].
4. **Resultado:** **s_r²=0.113632963 ppb²; s_r=0.337094887 ppb; ν=27**. No se divide por √30: el mensurando es una lectura.
5. **Excel:** `=STDEV.S(Ispan_1)` y análogas; `=SQRT((DEVSQ(Ispan_1)+DEVSQ(Ispan_2)+DEVSQ(Ispan_3))/27)` → sr.

### A.3 Errores con signo, medias y ANOVA entre días

1. **Entradas:** Ispan_k y Xcorr_k de A.1. E_kj=Ispan_kj−Xcorr_kj. Se obtienen estos vectores en ppb, por orden de fila:

| Vector | Diez errores E, ppb | Ē_k, ppb | DEVSQ(E), ppb² |
|---|---|---:|---:|
| E_1 | +0.483610686; −0.376958096; +0.538097382; +0.808483033; +1.176193903; −0.735931488; +0.314251642; −0.949521923; +0.294709468; −1.217324357 | +0.033561025 | 5.802012375 |
| E_2 | −5.759567285; −4.709878161; −5.809862617; −4.340375562; −4.439808214; −3.750305615; −5.049979196; −7.388572483; −5.429979196; −6.809093200 | −5.348742153 | 11.576911742 |
| E_3 | −8.903873497; −8.513715694; −7.893321186; −8.025688235; −8.503400088; −8.203636793; −8.732216563; −7.795135923; −9.109218302; −9.063636793 | −8.474384307 | 2.077205102 |

2. **Fórmula:** Ē_k=ΣE_kj/10; b̂=ΣĒ_k/3; s_E²=Σ_kΣ_j(E_kj−Ē_k)²/27; s_m²=Σ_k(Ē_k−b̂)²/2; s_d²=max(0,s_m²−s_E²/10).
3. **Sustitución:** b̂=(0.033561025−5.348742153−8.474384307)/3=−4.596521812; s_E²=(5.802012375+11.576911742+2.077205102)/27=0.720597378; s_m²=[(0.033561025+4.596521812)²+(−5.348742153+4.596521812)²+(−8.474384307+4.596521812)²]/2=18.520660026; s_d²=18.520660026−0.720597378/10=18.448600288.
4. **Resultado:** **b̂=−4.596521812 ppb**, s_E=0.848880073 ppb; s_m=4.303563643 ppb (ν=2); **s_d=4.295183382 ppb** (ν=2 asignado). No se activa truncamiento a cero. Si s_m²−s_E²/10 fuera negativo, declarar «varianza estimada por debajo de cero» y usar s_d=0, nunca √|varianza|.
5. **Excel:** `=Ispan_1-Xcorr_1` → E_1 (y análogos); `=AVERAGE(E_1)` → Emean_1; `=AVERAGE(Emean_1,Emean_2,Emean_3)` → bias; `=(DEVSQ(E_1)+DEVSQ(E_2)+DEVSQ(E_3))/27` → s_E_sq; `=STDEV.S(Emean_1,Emean_2,Emean_3)` → sm; `=SQRT(MAX(0,sm^2-s_E_sq/10))` → sd.

### A.4 Incertidumbre estándar de la referencia: cilindro y dilución (D6/D10)

1. **Entradas:** X̄_span=402.079521812 ppb de A.1; `H5!T13=51.300 ppm`, `N13` confirma ppm → C_cil=51300.000 ppb; `T14=1.000 %` U del cilindro; `N17/T17` gas U_g=0.420 %; `N16/T16` aire U_a=0.540 %. **No son caudales Q_g/Q_a**, sino sus incertidumbres relativas. k_cert=2.000 SUPUESTO S1, pendiente de certificado.
2. **Fórmula:** X=C_cil Q_g/(Q_g+Q_a); sensibilidades relativas +1 para C_cil, +c para Q_g y −c para Q_a, con c=1−X̄_span/C_cil. Para U en fracción: u_rel,ref=√[(U_cil/k)²+(cU_g/k)²+(cU_a/k)²]; u_ref=X̄_span u_rel,ref. Las tres contribuciones se suponen independientes; si los MFC comparten errores de certificado se requiere covarianza.
3. **Sustitución:** c=1−402.079521812/51300.000=0.992162193. u_rel,ref=√[(0.010/2)²+(0.992162193·0.00420/2)²+(0.992162193·0.00540/2)²]=0.006042955738; u_ref=402.079521812·0.006042955738.
4. **Resultado:** **u_rel,ref=0.604295574 %; u_ref=2.429748753 ppb**, ν=∞ bajo S5; evaluada una vez a X̄_span, no promedio de incertidumbres independientes por lectura. La escala común no disminuye por √30. Fotómetro excluido bajo S2.
5. **Excel:** `=1-Xbar_span/(1000*H5!T13)` → c_dil; `=Xbar_span*SQRT((H5!T14/(100*k_cert))^2+(c_dil*H5!T17/(100*k_cert))^2+(c_dil*H5!T16/(100*k_cert))^2)` → uref.

**Auditoría de doble división (D10):** `H5!F99=0.989536 ppb`; `H99=F99/(2*E99)=0.006184600` ya es estándar relativa a 80 ppb; `J99=100*H99=0.618460 %`; `T15=J99`; `T118=R118/200=0.003092300` divide otra vez por 2 (lo correcto sería /100). **Para NO2 el fotómetro se elimina** (S2). T14/T16/T17 sí son expandidas: /200 aplica %→fracción y k = 2 una sola vez.

### A.5 Resolución

1. **Entradas:** `H5!I18=0.010 ppb`, ancho q de redondeo rectangular de una indicación.
2. **Fórmula:** u_q=q/√12, ν=∞ bajo S5.
3. **Sustitución:** 0.010/√12.
4. **Resultado:** **u_q=0.002886751 ppb**, u_q²=0.000008333 ppb². No q/√6 ni otra división por 400.
5. **Excel:** `=H5!I18/SQRT(12)` → uq; en la copia, T89 `=I18/SQRT(12)`.

### A.6 Sesgo y decisión de corrección

1. **Entradas:** b̂=−4.596521812 ppb, s_m²=18.520660026 ppb² (A.3), u_ref=2.429748753 ppb (A.4), con sus rangos de origen identificados.
2. **Fórmula:** u²(b̂)=u_ref²+s_m²/3; R_b=|b̂|/u(b̂). Si R_b>2 ajustar o corregir; si no, corrección cero y conservar u(b̂).
3. **Sustitución:** s_m/√3=4.303563643/√3=2.484663628 ppb; u(b̂)=√[2.429748753²+18.520660026/3]=3.475231265 ppb; R_b=4.596521812/3.475231265=1.322652066.
4. **Resultado:** **corrección adoptada 0.000 ppb**, sesgo no significativo según la regla, no «sesgo inexistente». No se añade b̂² a u_c². A 200 la decisión difiere (ver A.9).
5. **Excel:** `=SQRT(uref^2+sm^2/3)` → ubias; `=ABS(bias)/ubias` → ratio_bias; `=IF(ratio_bias>2,-bias,0)` → corrección si se elige corregir en lugar de ajustar.

### A.7 Combinación y control de dependencias (D8/D9)

1. **Entradas:** varianzas A.2–A.6: s_r²=0.113632963; s_d²=18.448600288; u_ref²=5.903679005; s_m²/3=6.173553342; u_q²=0.000008333 ppb².
2. **Fórmula:** u_c,A²=s_r²+s_d²+u(b̂)²+u_q²=s_r²+s_d²+u_ref²+s_m²/3+u_q².
3. **Sustitución:** u_c,A=√[0.337094887²+4.295183382²+2.429748753²+2.484663628²+0.002886751²]=√30.639473931.
4. **Resultado:** **u_c,A=5.535293482 ppb →5.54 nmol/mol**. Fracciones de varianza en el mismo orden: 0.370871/60.211870/19.268213/20.149019/0.000027 %, redondeadas a 0,4/60,2/19,3/20,1/0,0 % en §5.
5. **Excel:** `=SQRT(sr^2+sd^2+ubias^2+uq^2)` → uc_A; equivalente `=SQRT(sr^2+sd^2+uref^2+sm^2/3+uq^2)`, no sumar ambas expresiones.

**No duplicación (D8):** s_E² se usa solo para separar s_d y **no se suma** a s_r. s_m²/3 contiene s_d²/3; s_d² + s_m²/3 se conserva solo como predicción de un día nuevo (dispersión del día más incertidumbre de la media de caracterización), no para la media de los mismos tres días. Ni η, ni s_res, ni u_G/u_l entran en A; en B se omiten s_r, s_d y u(b̂) y u_ref entra una vez. Si no se aprueba la interpretación predictiva: **PENDIENTE** reformular el modelo; B no pasa automáticamente a lectura individual.

### A.8 Welch–Satterthwaite, truncamiento y expansión (D4)

1. **Entradas:** (s_r;ν)=(0.337094887;27), (s_d;ν)=(4.295183382;2), (u_ref;ν)=(2.429748753;∞), (s_m/√3;ν)=(2.484663628;2), (u_q;ν)=(0.002886751;∞). u_c,A²=30.639473931 ppb². No asignar ν=2 a toda u(b̂), que contiene referencia Tipo B.
2. **Fórmula:** D_WS=s_r⁴/27+s_d⁴/2+(s_m/√3)⁴/2; ν_eff=u_c,A⁴/D_WS; ν'=⌊ν_eff⌋; k=t₀,₉₇₅(ν'); U_A=k u_c,A.
3. **Sustitución:** D_WS=0.337094887⁴/27+4.295183382⁴/2+2.484663628⁴/2=189.232284964 ppb⁴; ν_eff=30.639473931²/189.232284964=4.960978846; ν'=4; k=t₀,₉₇₅(4)=2.776445105; U_A=2.776445105·5.535293482=15.368438494 ppb; 100U_A/400.000=3.842109623 %.
4. **Resultado:** **ν_eff=4.96 → 4; k=2.776445105; U=15.368 → 15 nmol/mol (3.8 %)**. D4: el antiguo 5,0 era redondeo; se trunca el valor completo (t(4)), no el redondeado (t(5)=2.570581836).
5. **Excel:** `=uc_A^4/(sr^4/27+sd^4/2+(sm/SQRT(3))^4/2)` → nu_eff; `=INT(nu_eff)` → nu_int; `=T.INV.2T(0.05,nu_int)` → k_A; `=k_A*uc_A` → U_A; `=100*U_A/t0` → U_A_pct.

**Límite estadístico:** con ν asignados, Welch–Satterthwaite es aproximado (s_d² por diferencia de varianzas; s_d y s_m comparten tres medias). No se ejecutó JCGM 101; con más jornadas, modelo de efectos aleatorios.

### A.9 Cuadre con §5, cambios y control a 200

1. **Entradas:** A.7–A.8: u_c=5.535293482 ppb, ν_eff=4.960978846, k=2.776445105, U=15.368438494 ppb; §5 muestra 5.54/4.96/2.776445/15. Para el control a 200: `H1!S82:Y91`, `S190:Y199`, `S298:Y307`, I de las mismas filas y pendientes NO diarias. De ellos X̄corr=201.052215622 ppb, Ī=197.381333333 ppb, s_m²=0.639945991 ppb²; se calcula como en A.1–A.4, no trasladando u_ref de 400.
2. **Fórmula:** redondear solo al presentar; a 200 b̂=Ī−X̄corr, u_ref=X̄corr·u_rel,ref y u(b̂)=√[u_ref²+s_m²/3], R=|b̂|/u(b̂).
3. **Sustitución:** round(5.535293482,2)=5.54; round(4.960978846,2)=4.96; round(15.368438494,0)=15 (dos cifras significativas). A 200, c=1−201.052215622/51300=0.996080853; u_rel,ref=√[(0.010/2)²+(c·0.00420/2)²+(c·0.00540/2)²]=0.006050493507; u_ref=1.216465125; b̂=197.381333333−201.052215622=−3.670882289; u(b̂)=√[1.216465125²+0.639945991/3]=1.301192811; R=2.821167053.
4. **Resultado:** **cuadre al último dígito de §5**. Respecto de la versión anterior se precisa ν_eff, se corrige 20,2→20,1 %, se retira la suma de b̂² y U se publica con dos cifras (15, antes 15,4). A 200 el sesgo sí es significativo: investigar, ajustar o corregir antes de aprobar; no extrapolar la corrección cero de 400.
5. **Excel:** `=ROUND(uc_A,2)`, `=ROUND(nu_eff,2)`, `=ROUND(U_A,0)`; no usar ROUND antes de INT. A 200 crear Xcorr con S−U e I, indicación W; usar las fórmulas A.3/A.4/A.6 sobre esos rangos. Ejemplo primera fila: `=(H1!S82-H1!U82)/H1!AD43+H1!I82`; error `=H1!W82-Xcorr200_primero`. No se modifica el presupuesto de 400 al diagnosticar otro nivel.

### B.1 Ajustes OLS por canal: 150 pares NO y 150 NOx

**1. Entradas.** Cada pareja de columnas es referencia/indicación: **N:O (0), P:Q (100), R:S (200), T:U (300), V:W (400)**. Para NO usar filas **40:49, 142:151, 250:259**; para NOx, **61:70, 164:173, 272:281**. Las referencias NOx enlazan a las referencias NO de la misma jornada. El siguiente cuadro transcribe los valores individuales en formato **(X; I_NO; I_NOx)**, ppb; las dos filas indicadas corresponden a ensayos distintos, no son parejas simultáneas para estimar correlación cruzada de curvas:

| Día / fila NO / fila NOx | 0 | 100 | 200 | 300 | 400 |
|---|---|---|---|---|---|
| 1 / 40 / 61 | (0.000; 1.070; 1.370) | (100.340; 102.840; 103.470) | (200.120; 202.350; 205.910) | (300.060; 304.110; 305.680) | (400.490; 406.310; 408.950) |
| 1 / 41 / 62 | (0.000; 1.610; 1.550) | (100.180; 103.700; 104.530) | (200.770; 203.670; 204.030) | (300.920; 305.650; 306.390) | (400.480; 406.710; 409.290) |
| 1 / 42 / 63 | (0.000; 1.630; 1.310) | (100.600; 104.670; 104.940) | (200.550; 203.530; 205.460) | (300.110; 304.030; 305.920) | (400.040; 406.090; 408.850) |
| 1 / 43 / 64 | (0.000; 1.070; 1.540) | (100.040; 104.680; 104.920) | (200.330; 203.230; 205.720) | (300.220; 304.540; 305.690) | (400.390; 405.910; 409.940) |
| 1 / 44 / 65 | (0.000; 1.400; 0.970) | (100.610; 104.100; 104.340) | (200.280; 203.210; 205.850) | (300.590; 304.480; 305.210) | (400.550; 405.080; 409.670) |
| 1 / 45 / 66 | (0.000; 1.810; 0.950) | (100.450; 105.110; 104.580) | (200.110; 203.860; 205.320) | (300.430; 305.760; 306.890) | (400.940; 406.620; 409.500) |
| 1 / 46 / 67 | (0.000; 1.820; 0.740) | (100.360; 108.270; 103.900) | (200.850; 203.530; 205.620) | (300.660; 305.180; 306.830) | (400.680; 406.520; 409.990) |
| 1 / 47 / 68 | (0.000; 1.890; 1.330) | (100.890; 105.990; 104.220) | (200.760; 203.050; 205.460) | (300.570; 305.990; 306.290) | (400.530; 406.940; 409.780) |
| 1 / 48 / 69 | (0.000; 1.130; 1.340) | (100.950; 104.860; 104.000) | (200.470; 203.520; 205.840) | (300.910; 305.560; 306.100) | (400.130; 406.700; 409.150) |
| 1 / 49 / 70 | (0.000; 1.260; 1.100) | (100.980; 104.510; 105.260) | (200.460; 203.500; 205.830) | (300.090; 305.480; 306.080) | (400.120; 406.940; 409.870) |
| 2 / 142 / 164 | (0.000; 0.870; 1.340) | (100.280; 98.890; 99.140) | (200.030; 200.110; 199.410) | (300.390; 300.230; 299.420) | (400.600; 401.040; 400.650) |
| 2 / 143 / 165 | (0.000; 0.830; 1.080) | (100.830; 98.250; 99.430) | (200.030; 200.290; 200.910) | (300.810; 300.070; 300.810) | (400.880; 400.150; 400.330) |
| 2 / 144 / 166 | (0.000; 0.260; 1.260) | (100.790; 97.830; 99.500) | (200.760; 200.340; 200.220) | (300.750; 301.130; 300.220) | (400.940; 400.170; 399.680) |
| 2 / 145 / 167 | (0.000; 0.720; 1.360) | (100.440; 99.020; 99.610) | (200.940; 200.270; 200.530) | (300.350; 300.990; 299.510) | (400.830; 399.430; 400.060) |
| 2 / 146 / 168 | (0.000; 0.280; 1.060) | (100.090; 98.420; 99.460) | (200.280; 199.450; 199.020) | (300.130; 300.130; 300.040) | (400.170; 400.220; 399.830) |
| 2 / 147 / 169 | (0.000; 0.530; 1.910) | (100.910; 97.930; 100.580) | (200.840; 199.820; 199.020) | (300.910; 300.590; 299.080) | (400.200; 400.080; 399.740) |
| 2 / 148 / 170 | (0.000; 0.050; 1.650) | (100.760; 98.580; 99.630) | (200.440; 199.950; 200.170) | (300.770; 300.360; 300.230) | (400.260; 400.420; 400.990) |
| 2 / 149 / 171 | (0.000; 1.610; 1.570) | (100.190; 98.710; 99.010) | (200.700; 199.990; 199.370) | (300.740; 301.090; 299.470) | (400.500; 401.760; 400.110) |
| 2 / 150 / 172 | (0.000; 0.340; 1.310) | (100.080; 98.100; 98.950) | (200.010; 200.010; 199.700) | (300.590; 300.220; 299.870) | (400.160; 400.610; 400.160) |
| 2 / 151 / 173 | (0.000; 1.120; 1.560) | (100.390; 98.220; 99.310) | (200.780; 200.200; 200.660) | (300.900; 300.800; 300.460) | (400.080; 401.230; 400.210) |
| 3 / 250 / 272 | (0.000; 0.800; 1.030) | (100.870; 102.490; 97.890) | (200.200; 201.640; 199.810) | (300.200; 303.500; 299.870) | (400.590; 405.560; 399.500) |
| 3 / 251 / 273 | (0.000; 0.740; 0.060) | (100.820; 102.140; 98.350) | (200.720; 201.420; 200.620) | (300.140; 303.430; 299.690) | (400.330; 405.190; 399.070) |
| 3 / 252 / 274 | (0.000; 1.110; 0.610) | (100.010; 102.280; 97.500) | (200.180; 202.000; 199.360) | (300.270; 303.940; 300.250) | (400.500; 405.740; 399.770) |
| 3 / 253 / 275 | (0.000; 1.200; 0.130) | (99.990; 102.830; 97.630) | (200.590; 201.330; 199.110) | (300.760; 303.240; 299.480) | (400.570; 405.150; 400.000) |
| 3 / 254 / 276 | (0.000; 0.840; 0.270) | (100.600; 102.170; 97.910) | (200.930; 201.450; 199.570) | (300.900; 303.730; 300.030) | (400.020; 405.010; 399.980) |
| 3 / 255 / 277 | (0.000; 1.080; 1.040) | (100.100; 102.110; 98.450) | (200.850; 201.520; 200.850) | (300.800; 293.500; 300.060) | (400.260; 405.180; 400.170) |
| 3 / 256 / 278 | (0.000; 0.500; 0.320) | (100.120; 102.840; 97.900) | (200.700; 201.860; 200.460) | (300.890; 303.760; 300.290) | (400.930; 405.570; 400.670) |
| 3 / 257 / 279 | (0.000; 1.050; 0.750) | (100.860; 102.390; 98.620) | (200.830; 201.310; 199.870) | (300.910; 303.160; 300.360) | (400.990; 405.060; 400.170) |
| 3 / 258 / 280 | (0.000; 0.170; 0.290) | (101.080; 102.110; 98.970) | (200.350; 201.300; 200.300) | (300.530; 303.640; 300.130) | (400.650; 405.900; 399.790) |
| 3 / 259 / 281 | (0.000; 1.540; 0.110) | (101.360; 102.830; 97.930) | (200.590; 201.310; 199.770) | (300.180; 303.160; 299.690) | (400.320; 405.100; 400.630) |

**Dato a investigar, no eliminado:** `H1!U255=293.500 ppb` (con `T255=300.800`) se conserva; influye en s_res del NO.

**Precondición NOx (recalculada, original sin modificar):** `AE63=V71=400.435`, `AE166=V174=400.462`, `AE274=V282=400.516` son referencias; las respuestas correctas son **W71=409.499, W174=400.176, W282=399.975 ppb**. Con ellas:

| Día | Rango de cinco puntos NOx corregidos | b_NOx diario (adimensional) | a_NOx, ppb | R² |
|---|---|---:|---:|---:|
| 1 | AD59:AE63, con AE63=W71 | 1.017451860286 | 1.472192746 | 0.999980858 |
| 2 | AD162:AE166, con AE166=W174 | 0.996897098705 | 0.383254310 | 0.999972814 |
| 3 | AD270:AE274, con AE274=W282 | 0.999882054295 | −0.724557807 | 0.999955071 |

Son pendientes **diarias de cinco medias**, distintas de la recta global siguiente.

**2. Fórmula:** n=3·5·10; X̄=Σx/n; Ȳ=Σy/n; Sxx=Σx²−(Σx)²/n; Sxy=Σ(x−X̄)(y−Ȳ); b=Sxy/Sxx; a=Ȳ−bX̄; SSE=Σ(y−a−bx)²; s=√[SSE/(n−2)].

**3. Sustitución:** ambos canales tienen Σx=30062.030000 ppb, Σx²=9030610.139100 ppb²; X̄=30062.030000/150=200.413533333 ppb; Sxx=9030610.139100−30062.030000²/150=3005772.487627333 ppb².

- NO: Ȳ=30340.060000/150=202.267066667; Sxy=3023761.188754667; b=3023761.188754667/3005772.487627333=1.005984718139; a=202.267066667−1.005984718139·200.413533333=0.654114825; s=√(755.117721406/148).
- NOx: Ȳ=30261.150000/150=201.741000000; Sxy=3020006.573870000; b=3020006.573870000/3005772.487627333=1.004735583382; a=201.741000000−1.004735583382·200.413533333=0.378391669; s=√(1374.388335064/148).

**4. Resultado:** **n=150 por canal; ν_res=148**. NO: a=0.654114825 ppb, b=1.005984718139, **s=2.258793210 ppb**. NOx: a=0.378391669 ppb, b=1.004735583382, **s=3.047360771 ppb**. No se ajustó una recta a solo cinco medias globales; se usaron los 150 pares, incluidos ceros.

**5. Excel:** crear `X_NO/Y_NO` apilando los quince rangos por columna y día, sin encabezados ni resúmenes:

```excel
X_NO = VSTACK(H1!N40:N49,H1!P40:P49,H1!R40:R49,H1!T40:T49,H1!V40:V49,H1!N142:N151,H1!P142:P151,H1!R142:R151,H1!T142:T151,H1!V142:V151,H1!N250:N259,H1!P250:P259,H1!R250:R259,H1!T250:T259,H1!V250:V259)
Y_NO = VSTACK(H1!O40:O49,H1!Q40:Q49,H1!S40:S49,H1!U40:U49,H1!W40:W49,H1!O142:O151,H1!Q142:Q151,H1!S142:S151,H1!U142:U151,H1!W142:W151,H1!O250:O259,H1!Q250:Q259,H1!S250:S259,H1!U250:U259,H1!W250:W259)
X_NOx = VSTACK(H1!N61:N70,H1!P61:P70,H1!R61:R70,H1!T61:T70,H1!V61:V70,H1!N164:N173,H1!P164:P173,H1!R164:R173,H1!T164:T173,H1!V164:V173,H1!N272:N281,H1!P272:P281,H1!R272:R281,H1!T272:T281,H1!V272:V281)
Y_NOx = VSTACK(H1!O61:O70,H1!Q61:Q70,H1!S61:S70,H1!U61:U70,H1!W61:W70,H1!O164:O173,H1!Q164:Q173,H1!S164:S173,H1!U164:U173,H1!W164:W173,H1!O272:O281,H1!Q272:Q281,H1!S272:S281,H1!U272:U281,H1!W272:W281)
```

Las expresiones `nombre = ...` son definiciones de nombre en la copia controlada. Para cada canal, con X/Y = X_NO/Y_NO o X_NOx/Y_NOx: `=DEVSQ(X)` → Sxx; `=SUMPRODUCT(X-AVERAGE(X),Y-AVERAGE(Y))` → Sxy; `=SLOPE(Y,X)` → b_fit; `=INTERCEPT(Y,X)` → a_fit; `=STEYX(Y,X)` → s_fit; `=SUMPRODUCT((Y-a_fit-b_fit*X)^2)` → SSE; `nivel_all=100*INT(MOD(SEQUENCE(150,1,0,1),50)/10)`.

### B.2 Incertidumbres de parámetros y covarianza

1. **Entradas:** pares y estadísticas B.1: n=150, X̄=200.413533333 ppb, Sxx=3005772.487627333 ppb², Σx²=9030610.139100 ppb²; s_NO=2.258793210158 ppb y s_NOx=3.047360771118 ppb.
2. **Fórmula:** u(b)=s/√Sxx; u(a)=s√[Σx²/(nSxx)]; r_ab=−X̄√n/√Σx²; cov_ab=r_ab u(a)u(b). Con x'=x−X̄, r'_ab=0 y u(a')=s/√n.
3. **Sustitución:** NO: u(b)=2.258793210158/√3005772.487627333; u(a)=2.258793210158√[9030610.139100/(150·3005772.487627333)]. NOx: sustituir s=3.047360771118 en ambas expresiones. Para los dos, r_ab=−200.413533333√150/√9030610.139100=−0.816796987774. cov_NO=−0.816796987774·0.319676961367·0.001302862011; cov_NOx=−0.816796987774·0.431279422622·0.001757704320.
4. **Resultado:**

| Canal | u(a), ppb | u(b), adimensional | r(a,b) | cov(a,b), ppb |
|---|---:|---:|---:|---:|
| NO | 0.319676961367 | 0.001302862011 | −0.816796987774 | −0.000340191836 |
| NOx | 0.431279422622 | 0.001757704320 | −0.816796987774 | −0.000619182517 |

Esta es la **covarianza intercepto/pendiente de cada recta**, distinta de la covarianza de señales NO/NOx de A.1b. Centrar X hace cero la primera, no la covarianza física entre canales.

5. **Excel:** para cada X/Y: `=s_fit/SQRT(DEVSQ(X))` → ub_fit; `=s_fit*SQRT(SUMSQ(X)/(COUNT(X)*DEVSQ(X)))` → ua_fit; `=-AVERAGE(X)*SQRT(COUNT(X))/SQRT(SUMSQ(X))` → rho_ab; `=rho_ab*ua_fit*ub_fit` → cov_ab. Parametrización centrada: `=s_fit/SQRT(COUNT(X))` para u(a'); r'=0 por Σ(X−X̄)=0.

### B.3 GUM H.3: u_c[y(400)] y comprobación de las dos formas

1. **Entradas:** t₀=`H5!T11`=400.000 ppb; n/X̄/Sxx de B.1; s, u(a), u(b), r_ab de B.1–B.2 para cada canal.
2. **Fórmula:** u_G=s√[1/n+(t₀−X̄)²/Sxx]; u_G,cov=√[u(a)²+t₀²u(b)²+2t₀r_ab u(a)u(b)]. Δ=|u_G−u_G,cov|. La versión centrada usa u(a')²+(t₀−X̄)²u(b)² y r'=0.
3. **Sustitución:**
   - NO centrada: 2.258793210158√[1/150+(400−200.413533333)²/3005772.487627333]. Con covarianza: √[0.319676961367²+400²·0.001302862011²+2·400·(−0.816796987774)·0.319676961367·0.001302862011]. Término cruzado=−0.272153468759 ppb².
   - NOx centrada: 3.047360771118√[1/150+(400−200.413533333)²/3005772.487627333]. Con covarianza: √[0.431279422622²+400²·0.001757704320²+2·400·(−0.816796987774)·0.431279422622·0.001757704320]. Término cruzado=−0.495346013219 ppb².
4. **Resultado:** **NO u_G[400]=0.318797424857 ppb; NOx u_G[400]=0.430092831018 ppb**, ν=148 en ambos. Las dos formas, calculadas sin redondeo, dan **Δ=0.000000000 ppb <10⁻⁹** en esta ejecución. No juzgar ese umbral sustituyendo parámetros previamente redondeados a pocos decimales. Son incertidumbres de la respuesta media ajustada, no de una lectura nueva ni de la inversión de la curva.
5. **Excel:** `=s_fit*SQRT(1/COUNT(X)+(t0-AVERAGE(X))^2/DEVSQ(X))` → uG; `=SQRT(ua_fit^2+t0^2*ub_fit^2+2*t0*rho_ab*ua_fit*ub_fit)` → uG_cov; `=ABS(uG-uG_cov)<1E-9` → TRUE para cada canal. Centrada: `=SQRT((s_fit/SQRT(COUNT(X)))^2+(t0-AVERAGE(X))^2*ub_fit^2)`.

### B.4 Falta de ajuste EN: residuos por nivel de cada canal

1. **Entradas:** todos los pares de B.1 y sus nominales; 30 valores por nivel/canal. NO: a=0.654114825164 ppb, b=1.005984718139; NOx: a=0.378391668673 ppb, b=1.004735583382; t₀=400.000 ppb.
2. **Fórmula:** X̄_c=Σ_c x/30; Ȳ_c=Σ_c y/30; r_c=Ȳ_c−(a+bX̄_c); r_c,rel=100r_c/X̄_c solo para c>0. r_max=max_c>0|r_c,rel|; u_l=(r_max/100)t₀/√3.
3. **Sustitución y resultados de nivel:** cada residuo de la tabla es Ȳ_c menos la recta de **su canal** evaluada en el X̄_c de la fila, sin reajustar las cinco medias.

| Nominal ppb | X̄_c, ppb | Ȳ_NO, ppb | r_NO, ppb | r_NO,rel % | Ȳ_NOx, ppb | r_NOx, ppb | r_NOx,rel % |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0.000000000 | 1.011000000 | +0.356885175 | No definido | 1.030333333 | +0.651941665 | No definido |
| 100 | 100.532333333 | 101.895666667 | +0.107560829 | +0.106991279 | 100.664333333 | −0.722470916 | −0.718645327 |
| 200 | 200.515000000 | 201.634000000 | −0.735140583 | −0.366626229 | 201.792333333 | −0.050613837 | −0.025241921 |
| 300 | 300.549333333 | 302.715000000 | −0.287151205 | −0.095542120 | 302.001333333 | −0.349668097 | −0.116342995 |
| 400 | 400.471000000 | 404.079666667 | +0.557845784 | +0.139297423 | 403.216666667 | +0.470811185 | +0.117564364 |

- NO limitante: r_200=201.634−(0.654114825164+1.005984718139·200.515)=−0.735140583 ppb; r_200,rel=100·(−0.735140583)/200.515=−0.366626229 %. r_max=max(0.106991279,0.366626229,0.095542120,0.139297423)=0.366626229 %; u_l=(0.366626228828/100)·400/√3.
- NOx limitante: r_100=100.664333333−(0.378391668673+1.004735583382·100.532333333)=−0.722470916 ppb; r_100,rel=100·(−0.722470916)/100.532333333=−0.718645327 %. r_max=max(0.718645327,0.025241921,0.116342995,0.117564364)=0.718645327 %; u_l=(0.718645327141/100)·400/√3.

4. **Resultado:** **NO u_l=0.846687007623 ppb**, r_max=0.366626228828 % en 200; **NOx u_l=1.659640292308 ppb**, r_max=0.718645327141 % en 100; distribución rectangular y ν_l=∞ bajo S5. Cero se informa solo en unidades absolutas y no entra en r_max. **Desviación:** cinco niveles frente a al menos seis incluido cero; diez repeticiones por día/nivel cumplen el número mínimo de cinco, pero no subsanan el nivel faltante. X varía dentro de nominal. Se verificaron en EN 14211:2012 Anexo A el diseño de niveles/repeticiones y en E.11 la forma u_l; este cálculo sigue siendo una adaptación, no un ensayo EN conforme.
5. **Excel:** con rangos físicos `=AVERAGEIFS(X,nivel_all,nivel_c)` y análoga para Y; si se usan matrices VSTACK, `=AVERAGE(FILTER(X,nivel_all=nivel_c))` y análoga. Luego `=Ymean_c-(a_fit+b_fit*Xmean_c)` → residual_c; `=IF(nivel_c=0,"",100*residual_c/Xmean_c)` → residual_pct_c; `=MAX(ABS(residual_pct_pos))` sobre **cuatro** filas positivas → rmax; `=(rmax/100)*t0/SQRT(3)` → ul. Calcular una tabla por canal; no usar las respuestas corregidas de un canal con la recta del otro.

### B.5 Variante de curva: selección y sensibilidad del mensurando NO2

**1. Entradas y alcance.** Por canal ganaría u_l (NO 0.846687008; NOx 1.659640292 ppb), pero **los canales no se suman para NO2**: sus curvas no son mediciones emparejadas y no hay covarianza de sus parámetros. B del mensurando usa **una sola curva de la diferencia GPT**: Y_dif = I/P/W/AD/AK y X_dif = (NO_ORG − NO_REM)/b_NO,día + I_cero con E−G, L−N, S−U, Z−AB, AG−AI (nominales 0/100/200/300/400), filas 82:91, 190:199, 298:307.

Primeros pares (X_dif; Y) del día 1 por nominal: (1.367436174; 1.090), (101.938049176; 98.750), (200.972854788; 199.480), (301.890263008; 299.320), (402.946389314; 403.430) ppb; el resto se obtiene con la misma fórmula por fila (los 30 de span están en A.1).

**2. Fórmulas.** Aplicar B.1–B.4 a X_dif/Y_dif con n=150; u_curva=max(u_G,dif,u_l,dif); u_c,B=√[u_curva²+u_ref²+u_q²]. Si gana u_G, ν_eff,B=u_c,B⁴/[u_G⁴/(n−2)] y k_B=t con el entero inferior. Si gana u_l, todos los términos retenidos tienen ν=∞ bajo S5 y k_B=Φ⁻¹(0.975), no INT(∞). U_B=k_B u_c,B. No sumar s_r, s_d o u(b̂), ni u_G y u_l.

**3. Sustitución OLS y GUM:** Σx=30235.421038595 ppb, Σy=29737.960000000 ppb, Σx²=9095428.180074003 ppb²; X̄=30235.421038595/150=201.569473591 ppb; Ȳ=29737.960000000/150=198.253066667 ppb; Sxx=9095428.180074003−30235.421038595²/150=3000890.277533290 ppb²; Sxy=2971902.447024383 ppb². b=2971902.447024383/3000890.277533290=0.990340256448; a=198.253066667−0.990340256448·201.569473591=−1.369297501 ppb; s=√(817.382265010/148)=2.350075135 ppb. u(b)=2.350075135/√3000890.277533290=0.001356615233; u(a)=2.350075135√[9095428.180074003/(150·3000890.277533290)]=0.334058583 ppb; r_ab=−201.569473591√150/√9095428.180074003=−0.818575641; cov_ab=−0.000370969445 ppb.

u_G,dif=2.350075135386√[1/150+(400−201.569473591)²/3000890.277533290]=**0.330581855493 ppb**. La forma √[0.334058582704²+400²·0.001356615233²+2·400·(−0.818575640708)·0.334058582704·0.001356615233] da el mismo resultado con precisión completa: Δ=1.110223·10⁻¹⁶ ppb<10⁻⁹.

**Sustitución de falta de ajuste y resultados de nivel:** r_c=Ȳ_c−(−1.369297501152+0.990340256448·X̄_c); r_c,rel=100r_c/X̄_c solo si el nominal es positivo:

| Nominal ppb | X̄_c, ppb | Ȳ_c, ppb | r_c, ppb | r_c,rel % |
|---:|---:|---:|---:|---:|
| 0 | 2.039446682 | 1.530333333 | +0.879884685 | Excluido |
| 100 | 101.343564976 | 98.154666667 | −0.840647960 | −0.829503047 |
| 200 | 201.052215622 | 197.381333333 | −0.359471944 | −0.178795316 |
| 300 | 301.332618862 | 296.716000000 | −0.336525539 | −0.111679094 |
| 400 | 402.079521812 | 397.483000000 | +0.656760758 | +0.163341011 |

En 100: 98.154666667−(−1.369297501152+0.990340256448·101.343564976)=−0.840647960; 100·(−0.840647960)/101.343564976=−0.829503047 %. r_max=max(0.829503047,0.178795316,0.111679094,0.163341011)=0.829503047 %; u_l,dif=(0.829503047342/100)·400/√3=**1.915655230705 ppb**.

**Sustitución de combinación:** u_curva=max(0.330581855493,1.915655230705)=1.915655230705 ppb; u_c,B=√[1.915655230705²+2.429748753456²+0.002886751346²]=3.094094746640 ppb; denominador de Welch=0 bajo S5, ν_eff,B=∞; k_B=1.959963984540; U_B=1.959963984540·3.094094746640=6.064314268169 ppb.

**4. Resultado y elección:** **B entra con u_l,dif; u_c,B=3.094094747; U_B=6.064314268 → 6.1 nmol/mol**, sensibilidad no adoptada; se adopta A por el mensurando individual. **Limitación:** X_dif no es una referencia externa independiente (contiene NO_REM y, en cero, la propia indicación I como impureza; X̄_cero = 2,039 ppb). OLS con X fijo es aquí una sensibilidad aritmética bajo S6/S7, no una calibración GPT validada. Falta un sexto nivel EN; la regla del máximo está pendiente de aprobación.

**5. Excel:** para día 1 construir `X_dif_1=VSTACK((H1!E82:E91-H1!G82:G91)/H1!AD43+H1!I82:I91,(H1!L82:L91-H1!N82:N91)/H1!AD43+H1!I82:I91,(H1!S82:S91-H1!U82:U91)/H1!AD43+H1!I82:I91,(H1!Z82:Z91-H1!AB82:AB91)/H1!AD43+H1!I82:I91,Xcorr_1)`; `Y_dif_1=VSTACK(H1!I82:I91,H1!P82:P91,H1!W82:W91,H1!AD82:AD91,H1!AK82:AK91)`. Crear día 2 sustituyendo filas por 190:199, AD43 por AD145 y Xcorr_1 por Xcorr_2; día 3 por 298:307, AD253, Xcorr_3. `X_dif=VSTACK(X_dif_1,X_dif_2,X_dif_3)` y análogo Y_dif. Aplicar fórmulas B.1–B.4, incluido `ABS(uG-uG_cov)<1E-9`, con nivel_all en el mismo orden. `=MAX(uG_dif,ul_dif)` → ucurva; `=SQRT(ucurva^2+uref^2+uq^2)` → uc_B; en este caso `=NORM.S.INV(0.975)` → k_B; `=k_B*uc_B` → U_B. Si ganara GUM, usar `=T.INV.2T(0.05,INT(uc_B^4/(uG_dif^4/(COUNT(X_dif)-2))))` en lugar del límite normal. Las fórmulas en copia controlada no autorizan cambiar el original.

### B.6 Validación independiente de ambos métodos

1. **Entradas:** se ejecutaron las mismas funciones de ajuste, covarianza y residuos sobre los **24 pares** de `dataset_verificacion_multipunto.csv` del curso, con columnas lectura_ref/lectura_uut. No son datos del libro NO2. Para reproducir esta comprobación solo con el plan, cada ciclo sigue nominales **0/20/40/70/100/140/180/0** (ceros antes y después):

| Ciclo | I_ref, ppb | I_UUT, ppb |
|---:|---|---|
| 1 | −0.270; 19.730; 39.630; 70.260; 99.790; 139.220; 179.580; −0.670 | 0.560; 20.440; 40.270; 69.990; 99.680; 139.200; 178.080; 0.530 |
| 2 | −0.190; 19.750; 39.760; 69.610; 100.150; 140.400; 179.850; −0.340 | 0.300; 20.090; 39.810; 70.410; 99.680; 139.890; 179.290; 0.470 |
| 3 | −0.510; 19.470; 39.980; 69.500; 99.580; 139.860; 180.360; 0.070 | 1.020; 20.570; 41.120; 70.300; 100.310; 139.880; 179.260; 0.390 |

2. **Fórmula:** X=(I_ref+0.400)/1.003; Y=I_UUT; aplicar B.1–B.4 con n=24 y t₀=120.000 ppb; agrupar los seis ceros y excluirlos del porcentaje aunque su X̄ no sea exactamente cero.
3. **Sustitución:** primera X=(−0.270+0.400)/1.003=0.129611167 ppb. X̄=68.717597208 ppb, Sxx=92954.909312442 ppb²; a=0.552140957847 ppb, b=0.993370380833, s=√(4.519227500365/22)=0.453232205205 ppb; u_G=0.453232205205√[1/24+(120−68.717597208)²/92954.909312442]. En nominal 70: r_70=70.233333333−(0.552140957847+0.993370380833·69.980059821)=0.165073700834 ppb; r_max=100·0.165073700834/69.980059821=0.235886767256 %; u_l=(0.235886767256/100)·120/√3.
4. **Resultado:** **u_G[120]=0.119878603577 ≈0.120 ppb; u_l=0.163427146288 ≈0.163 ppb**. u(a)=0.137820344720 ppb, u(b)=0.001486567371 y r=−0.741206517929. Ambas formas de u_G difieren 2.775558·10⁻¹⁷ ppb<10⁻⁹. Validación aritmética satisfactoria antes de usar los resultados de NO/NOx; no demuestra supuestos OLS ni conformidad EN del conjunto sintético (solo tres repeticiones por nivel positivo).
5. **Excel:** transcribir los vectores a auxiliares `Iref_val/Y_val`, crear `X_val=(Iref_val+0.4)/1.003` y nominales; `=STEYX(Y_val,X_val)*SQRT(1/COUNT(X_val)+(120-AVERAGE(X_val))^2/DEVSQ(X_val))` →0.119878604. Aplicar B.2 y B.4 a estos rangos: r_max debe salir de sus residuos; `=(0.235886767256/100)*120/SQRT(3)` reproduce 0.163427146. No introducir ese máximo como dato de las curvas NO2.

### C. Registro de discrepancias y pendientes

| Id | Resolución para NO2 |
|---|---|
| D1 | De O3; aquí el span GPT usa solo 82:91, 190:199 y 298:307. |
| D2 | Cinco niveles 0–400 × diez lecturas × tres días: 150 pares por canal y 150 GPT. QC = 80 es ajeno. Falta el sexto nivel EN. |
| D3, D5 | De O3 y CO; no aplican. |
| D4 | Resuelto: ν_eff = 4,960979 < 5 → 4; k = t(4) = 2,776445, no t(5). |
| D6 | Resuelto: `T16` aire 0,540 %, `T17` gas 0,420 % (U relativas, no caudales); `T13` = 51,3 ppm, `T14` = 1 %. k reales y correlaciones PENDIENTES. |
| D7 | Fórmula y signo contrastados con EN 14211:2012 §8.4.14 (17): el cociente del libro incluye I_cero en el denominador y no es idéntico; AM/Y es CONV, no η. Impureza, escalas, secuencia GPT, firmware y conformidad PENDIENTES. |
| D8 | s_E no se suma a s_r; u_ref una vez; η dentro de b̂ y s_d; s_d² + s_m²/3 solo para día nuevo. Dependencia referencia GPT/indicación no separada (S6). |
| D9 | A adoptada; curvas por canal informativas, sin sumarse; B de la diferencia única (U_B ≈ 6,1) solo sensibilidad. Regla del máximo pendiente de aprobación. |
| D10 | Una sola U/k en cilindro y MFC. `J99`/`T15` ya estándar y `T118` lo divide otra vez; el fotómetro se excluye, no se «repara». |
| N1 | AE63/166/274 son respuestas medias a 400, no pendientes (las pendientes NOx están en AD64/167/275); recalculadas desde W71/174/282, original intacto. |
| N2 | AM = NO2_CONV en ppb, no η; se declara el cociente de medias. |
| N3 | `U255` = 293,500 ppb se conserva hasta revisar el registro. I_cero no certificado y mediciones compartidas limitan A y sobre todo B. |

**Cierre documental PENDIENTE:** certificados (U, k, vigencia, correlaciones); impureza real; incertidumbre de las pendientes NO y propagación correlacionada de la referencia; firmware de η y secuencia GPT; independencia y estabilización de lecturas; validez a 18 °C; representatividad de tres días; U255; regla del máximo; ensayo de seis niveles. No se declara conformidad ni presupuesto horario de campo.

---

## 6. Hoja de ruta

| # | Paso | Criterio de "terminado" |
|---:|---|---|
| 1 | Conciliar registros: serie del dilutor, analistas y fechas de H3/H4, temperatura | Discrepancias resueltas o declaradas por escrito |
| 2 | Certificados del cilindro y MFC, diagrama GPT y firmware de η | U, k, vigencias y correlaciones confirmados; cilindro 51,3 ppm=51300 ppb; T16 aire/T17 gas ratificados; una sola división U/k (D6/D10); S1/S2 cerrados |
| 3 | Aprobar mensurando y fronteras (NO2 indicado; η aplicado o no; etapas 1 y 2) | Ficha firmada; A para lectura individual en día nuevo, no promedio horario ni solo recta media |
| 4 | Corregir **copia controlada** de H1 (`AE63=W71`, `AE166=W174`, `AE274=W282`, Xcorr, `Y100`) | Respuestas NOx 409,499/400,176/399,975 ppb; pendientes diarias 1,017451860/0,996897099/0,999882054; tabla GPT conserva bruto y corregido distinguibles; no modificar original |
| 5 | Corregir H5/H6 y conciliar §5 con §5bis A.1–A.9 | Reproduce u_c=5,535293482→5,54; ν_eff=4,960978846→4; k=2,776445105; U=15,368438494→15 nmol/mol. Revisión independiente sin truncar el 5,0 redondeado (D4); no añade b̂² ni duplica s_E/s_r, η o referencia |
| 6 | Investigar sesgo a 200, variación del día 3 y dato U255=293,500 | Causas documentadas (ganancia relativa, η, GPT); a 200 R=2,821>2 exige ajuste/corrección y reestimación; no corregir U255 sin registro original |
| 7 | Presupuesto por los **cinco niveles reales 0/100/200/300/400**; QC=80 aparte | No inventar sexto nivel en H1; u_c/U por nivel, cero absoluto y modelo u(c) validado. No aplicar decisión de sesgo de 400 a 200 |
| 8 | Precisión intermedia real, deriva y modelo predictivo | ≥ 9 ocasiones independientes (día/analista; p. ej., Analista 1 y 2 en ≥ 5 días distintos cada uno); ν(s_d) = ocasiones − 1 ≥ 8; historial de η y cobertura de día nuevo revisada; dependencia s_m/s_d y referencia GPT modeladas (D8) |
| 9 | Selectividad, línea e interferentes | Cuantificados o excluidos justificadamente para etapa 2; no asignar cero a lo no medido |
| 10 | Regla de decisión, comparación externa y mantenimiento | Procedimiento aprobado; disparadores por cambio de certificado, firmware, convertidor o rango |
| 11 | Cerrar contraste GPT/eficiencia y covarianza | Reproduce η_libro y η_EN de A.1a sin confundir impureza; verifica secuencia EN 14211:2012 §8.4.14, configuración interna y contexto 98 %/95 %, no doble corrección; identidades de varianza A.1b reproducidas; D7 pendiente hasta justificar equivalencia |
| 12 | Validar ambos métodos con dataset de SOL_M5 (§5bis B.6) | Validación aritmética ejecutada: 24 pares, u_G[120]=0,119878604 y u_l=0,163427146 nmol/mol, r_max=0,235886767 %; un segundo analista reproduce ambas formas con Δ<10⁻⁹ |
| 13 | Revisar y aprobar el uso de curva por canal y variante B | Reproduce NO u_G/u_l=0,318797425/0,846687008 y NOx=0,430092831/1,659640292; B diferencia U_B=6,064314268 solo sensibilidad. Regla del máximo, heterocedasticidad y agrupación por día evaluadas; no sumar curvas NO/NOx ni A+B (D9) |
| 14 | Resolver la desviación de diseño EN y referencia GPT compartida | Ensayo de al menos seis niveles incluido cero y cinco repeticiones según edición aplicable; impureza y pendientes NO con incertidumbre y dependencias justificadas. No cerrar S6/S7 ni conformidad por coincidir solo la aritmética |
| 15 | Alinear QC unipunto de `H3!O50` en copia controlada y el criterio narrado en `H6!B48` | Aplicar `=IF(ABS(P47-80)<=MAX(0.151*80,1.5),"CUMPLE","NO CUMPLE")` a la media de diez lecturas; reportar banda 67,92–92,08 ppb, actual 81,207 ppb (cumple) y que 67,92–71,92 / 88,08–92,08 pasan de NO CUMPLE a CUMPLE. La fuente es QA Handbook App. D p. 11; confirmar aplicabilidad en 40 CFR Part 58 App. A. No modificar el Excel original; es QC operativo, no incertidumbre |

---

## 7. Ejercicio de capacitación (datos anonimizados: "Analizador N", Día 1–3)

1. **(15 min) Mensurando y trazabilidad.** Explicar por qué el fotómetro no entra en NO2_OUT y el cilindro sí. **Criterio de logro:** distingue lectura individual, recta media y dato horario; identifica S1/S2 y no confunde caudales con sus U.
2. **(20 min) Covarianza NO/NOx (A.1b).** **Criterio de logro:** día 1 cov = 0,070904 ppb², r = 0,641864, s(AK) = 0,288685 frente a 0,474497 sin covarianza; identidad en los tres días; no añade otra fila de cov.
3. **(20 min) Resúmenes NOx con AE63/166/274 = W.** **Criterio de logro:** b = 1,017452/0,996897/0,999882 y, día 1, a = 1,472193 ppb, R² = 0,999981; distingue ordenadas a 400, pendientes diarias y recta global.
4. **(30 min) Memoria A y k (A.1–A.9).** **Criterio de logro:** X̄ = 402,079522; s_r = 0,337095; s_E = 0,848880; s_m = 4,303564; s_d = 4,295183; u_c = 5,535293; ν_eff = 4,960979 → 4; k = 2,776445; U = 15,368438 → 15 nmol/mol. No usa t(5) desde el 5,0 redondeado.
5. **(25 min) Eficiencia GPT (A.1a).** **Criterio de logro:** η_libro a 400 = 0,986875/0,990754/0,988231 y a 200 = 0,973672/0,986060/0,988538; AM es CONV; explica la diferencia con EN (17) y los contextos 98 %/95 %; no aplica η dos veces ni declara conformidad.
6. **(15 min) Sesgo según nivel.** **Criterio de logro:** a 200 b̂ = −3,670882, u(b̂) = 1,301193, R = 2,821 > 2; a 400 R = 1,323 < 2; corrección cero no significa sesgo inexistente.
7. **(15 min) Dilución y D6/D10 (A.4).** **Criterio de logro:** aire = T16, gas = T17; 51,3 ppm = 51300 ppb; c = 0,992162, u_ref = 2,429749 nmol/mol; U/k una sola vez; elimina el fotómetro.
8. **(30 min) Curva GUM por canal (B.1–B.3).** **Criterio de logro:** u_c[y(400)] NO = 0,318797 y NOx = 0,430093 nmol/mol, Δ < 10⁻⁹ entre formas; conserva U255; no interpreta la recta como lectura individual.
9. **(25 min) Falta de ajuste y B (B.4–B.5).** **Criterio de logro:** NO r_max = 0,366626 % (200), u_l = 0,846687; NOx r_max = 0,718645 % (100), u_l = 1,659640; diferencia u_c[y(400)] = 0,330582, u_l = 1,915655, U_B = 6,064314. Cero solo absoluto, sexto nivel faltante declarado, no suma canales ni A+B.
10. **(15 min) Validación (B.6).** **Criterio de logro:** u_c[y(120)] = 0,119879, r_max = 0,235887 %, u_l = 0,163427 nmol/mol; no lo toma como prueba de conformidad EN.

**Criterio de logro global:** reproduce A.1–A.9 y B.1–B.6, cuadra §5 al redondeo, justifica exclusiones y dependencias, no duplica repetibilidad/η/referencia ni suma A+B; reconoce todos los PENDIENTES de C y no presenta U de banco ni U de la recta media como U horario de campo.
