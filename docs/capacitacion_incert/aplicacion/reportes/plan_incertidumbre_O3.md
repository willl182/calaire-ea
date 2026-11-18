# Plan para una estimación de incertidumbre de O3

**Analizador:** HORIBA APOA-370, serie 1FXNS3SH (absorción UV, 0–500 nmol/mol, resolución 0,01). **Generador/calibrador:** Environics 6103, serie 9197, con fotómetro. **Aire cero:** Sabio 1001, serie 3071519.
**Fuente de verdad:** `FO-AM-132-02 … Ozono (O3) - 1FXNS3SH.xlsx`. Las celdas citadas se leyeron en el XML del libro (fórmula y valor almacenado). Los recálculos son propios.
**Convenciones:** H1 = `1. LIN, CURV DE CAL Y SENSI`, H2 = `2. LIMITES`, H3 = `3. PRECI. (REPETI), EXA Y VER`, H4 = `4. PRECI. (PRECI INTERME)`, H5 = `5. INCERTIDUMBRE`, H6 = `6. INFORME`. 1 ppb ≡ 1 nmol/mol. En el texto se usa nmol/mol y, al citar una celda, la unidad del libro. Las personas aparecen como Analista 1/2.

---

## 1. Resumen ejecutivo

**Diagnóstico.** Los datos experimentales (tres curvas de 5 niveles × 10 lecturas, ruido, span/QC y dos series de "precisión intermedia") permiten construir una incertidumbre defendible a nivel de span en banco. El cálculo actual de H5, en cambio, no es defendible:

1. **Suma lineal.** `H5!T102 = SUM(T97:U101)` = 0,012235, del que salen el "0,0122" y el "U = 2·0,0122·C = 2,44 %" de `H6!A59`. Con raíz de suma de cuadrados de esas mismas filas daría 1,27 %.
2. **Doble división del fotómetro.** `H5!F79` (polinomio del certificado, U en ppb) se divide por 2 en `H79` (`=F79/(2*E79)`) y da `J79` = 0,618 % estándar. `T13` = 0,62 coincide con ese valor ya estándar, y aun así `T101 = R101/200` lo vuelve a dividir por 2.
3. **Fuentes que no corresponden al O3.** Las salidas de gas (0,42 %) y aire (0,54 %) del calibrador (`T98:T99`) no intervienen en la asignación fotométrica del valor. Sumarlas al fotómetro es doble conteo o, directamente, una fuente ajena.
4. **Tipo A mal planteado.** `Q38 = SQRT(SUMSQ(Q34:S37))` combina incertidumbres relativas de 100, 200, 300 y 400 nmol/mol como si fueran fuentes de un mismo resultado, usando solo la curva 1. Omite la variación entre días, que es la mayor fuente observada a 400 nmol/mol.
5. **Resolución.** `T87 = I18/SQRT(6)` y se normaliza siempre a 400 (`T88`). Para una indicación redondeada corresponde q/√12.
6. **Precisión intermedia no demostrada.** Las dos series de H4 tienen el mismo analista (`J29 = Q29 = 1`) y la misma fecha (`J30 = Q30` = 22/02/2024). Además, la decisión t de QC es errónea (§4).

**Resultado adoptado: variante A (§5), a 400 nmol/mol, lectura individual en un día nuevo de banco:** u_c = 1,89 nmol/mol; ν_eff = 12,96 (⌊ν_eff⌋ = 12); k = t₀,₉₇₅(12) = 2,178813; **U = 4,1 nmol/mol (1,0 %; 4,122048 y 1,030512 % sin redondear)**. El sesgo medio (+0,091633 nmol/mol) no es significativo. Dominan la referencia (fotómetro, 44,7 %) y la variación entre días (37,1 %). El antiguo «ν_eff = 13,0» era un redondeo de 12,96: se usa t(12), no t(13) (D3). **Curva:** u_c[y(400)] = 0,105002 y u_l = 0,793790 nmol/mol; en la variante B entra el mayor, u_l, y B da U_B = 2,9 nmol/mol, solo como sensibilidad de la **respuesta media ajustada**, no como incertidumbre de una lectura individual ni de un dato horario de campo. Memoria completa en §5bis.

### Tabla de brechas

| Requisito del curso | Estado | Evidencia en celda |
|---|---|---|
| Equipo, técnica, intervalo, resolución | Cumple | `H1!I10:I14`, `T10:T14` |
| Mensurando (punto físico, promedio, base seca/húmeda) | Falta | `H6!B14` "medición directa en campo", sin promedio ni fronteras |
| Modelo de medición y c_i | Falta | `H5!D95:T103`: lista de filas sin ecuación |
| Trazabilidad: U y k de certificados | Parcial | `H5!T13:T15` (%) y `F79` (polinomio); faltan certificados, k y vigencias |
| Conversión U → u | Falla | `H79`/`J79` y luego `T101` (/200): doble división |
| Tipo A por nivel, s frente a s/√n | Parcial | `H5!N34:N37` = s/√10 por nivel; `Q38` combina niveles |
| Variación entre días / deriva | Falta | Las tres curvas (`H1!U34`, `U71`, `U108`: 21, 22 y 23/02/2024) no se usan |
| Divisor de resolución | Falla | `H5!T87 = I18/SQRT(6)` |
| Combinación cuadrática | Falla | `H5!T102 = SUM(...)` |
| Doble conteo | Falla | `T98:T99` junto con `T101` |
| ν_eff, k | Falta | `H5!T17 = 2` fijo |
| Regresión y residuos | Parcial | `H1!T42:T44`, `T79:T81`, `T116:T118`: solo pendiente, intercepto y R² |
| Pruebas F/t | Falla | `H4!P99:P100` (conclusión de QC errónea), `I100` remite a la celda vacía `I90` |
| Condiciones ambientales | Parcial | Ambiente a 19 y 18 °C (`H1!N41`, `N78`) frente al rango "20–30 °C" (`I15`) |
| Regla de decisión | Falta | `H3!G49:O49`: bandas fijas sin relación con U |
| Coherencia del informe | Falla | `H6!B10` = 24/02/2023, anterior a los ensayos de 2024 |

---

## 2. Mensurando y modelo de medición

### 2.1 Mensurando (dos etapas)

- **Etapa 1 (banco, este plan):** fracción molar de O3, en nmol/mol, en el gas de ensayo entregado al puerto de muestra del APOA-370, dada por **una lectura individual** del analizador en las condiciones de verificación del laboratorio, a nivel de span (≈400 nmol/mol). Quedan fuera la línea externa y la representatividad del sitio.
- **Etapa 2 (campo):** promedio horario en el punto de muestreo. Añade línea/filtro, condiciones de caseta, deriva entre verificaciones, interferencias y promediación. No se puede extrapolar desde la etapa 1 dividiendo por √n.

### 2.2 Modelo físico (UV, Beer–Lambert; cubierto por el curso, M2)

x = −(k_B·T)/(σ·L·P) · ln(I/I₀). Las sensibilidades relativas son c_T = +x/T, c_P = −x/P, c_L = −x/L y c_σ = −x/σ. Para el analizador intervienen la **T y P del gas en la celda** (no la del ambiente de H1), la longitud óptica, la sección eficaz adoptada y la referencia sin O3 (depurador). El APOA-370 compensa T y P internamente. Por eso, en banco, sus efectos residuales quedan dentro de la dispersión observada siempre que T y P de la celda estén dentro del rango compensado (**verificar en el manual**). En campo deben acotarse con datos de T/P de la celda.

### 2.3 Modelo operacional del presupuesto (común a los cuatro gases)

C = I − b̂ + δ_r + δ_d + δ_q

- I: lectura del analizador.
- b̂: sesgo a nivel de span, estimado como la media de los errores diarios E = Ī − X_ref de las tres curvas de H1.
- δ_r: repetibilidad. δ_d: variación entre días. δ_q: resolución.

Las contribuciones son u²(C) = s_r² + s_d² + u²(b̂) + u_q², con u²(b̂) = u_ref² + s_m²/3, donde:

- s_r: desviación típica de una lectura, agrupada de las tres curvas (ν = 27).
- s_m: desviación típica de los tres errores medios diarios. s_d² = s_m² − s_E²/10, el componente entre días de un ANOVA de un factor (ν = 2).
- u_ref: incertidumbre estándar del valor de referencia.
- u_q = q/√12.

Las sensibilidades tienen módulo 1: c_I = c_δr = c_δd = c_δq = +1 y **c_b̂ = −1** (modelo aditivo en nmol/mol). El signo no cambia una varianza individual; sí importaría si se propagasen covarianzas. **Regla de sesgo:** si |b̂| > 2·u(b̂), ajustar el analizador o corregir. Si no, se adopta corrección 0 y se conserva u(b̂).

**Valor de referencia del O3.** Se interpreta la columna "salida calibrador" de H1 como el valor medido por el **fotómetro** del 6103, no como una consigna (**SUPUESTO S2**, pendiente de confirmar con el diagrama y el procedimiento). u_ref = U_fot(X̄_span)/k_cert con el polinomio escrito en `H5!F79` y k_cert = 2 (**SUPUESTO S1**). Los caudales de aire y gas no entran en esta asignación fotométrica bajo S2; si S2 falla, hay que rehacer el modelo, no añadirlos sin más.

### 2.4 Curva de calibración: dos métodos

**Datos y alcance.** Se reúnen los 150 pares individuales de H1: tres días × cinco niveles nominales **0, 100, 200, 300 y 400 ppb** × diez lecturas. Los 80 ppb son QC en otras hojas, no un sexto nivel de estas curvas. x_i = referencia fotométrica; y_i = indicación. El ajuste OLS sin ponderar es y = a + bX. Se trata X como fijo para estimar la incertidumbre estadística de la recta; u_ref se incorpora después como contribución común de calibración, no dividida por √150. **SUPUESTO S6:** residuos independientes, de varianza común; debe comprobarse la heterocedasticidad y la agrupación por día antes de un uso operativo de la curva.

**Método GUM (estructura del Anexo H.3 de JCGM 100).** Con n = 150, X̄_curva = Σx_i/n, ȳ = Σy_i/n, Sxx = Σ(x_i−X̄_curva)² y Sxy = Σ(x_i−X̄_curva)(y_i−ȳ):

- b = Sxy/Sxx; a = ȳ−bX̄_curva; e_i = y_i−(a+bx_i); s_res = √[Σe_i²/(n−2)].
- u(b) = s_res/√Sxx; u(a) = s_res·√[Σx_i²/(n·Sxx)].
- r(a,b) = −X̄_curva·√n/√Σx_i²; cov(a,b) = r·u(a)·u(b).
- En t₀ = 400 nmol/mol, u_G ≡ u_c[y(t₀)] = s_res·√[1/n+(t₀−X̄_curva)²/Sxx]. Equivale a √[u(a)²+t₀²u(b)²+2t₀·r·u(a)·u(b)]. Al centrar X en su media, la correlación de los parámetros centrados es cero y u_G no cambia.

u_G describe la **respuesta media de la recta**, no el intervalo de predicción de una observación nueva. La dispersión entre días y la repetibilidad influyen en s_res, pero se atenúan por el factor de estimación de la media; eso **no** demuestra que u_G cubra una lectura individual en un día nuevo. Tampoco es la incertidumbre de la inversión X = (I−a)/b; esa inversión requeriría otro modelo y propagación.

**Método de falta de ajuste EN (adaptación al diseño disponible).** Se conserva la recta de los 150 pares; no se vuelve a ajustar sobre cinco medias. Por nivel nominal c se obtiene r_c = ȳ_c−(a+bX̄_c). Para c ≠ 0, r_c,rel = 100r_c/X̄_c; en cero solo se da r_0 absoluto. r_max = max|r_c,rel| excluye el cero; u_l = (r_max/100)·t₀/√3. Se usa el residuo observado, no un límite de aceptación. El diseño disponible tiene cinco niveles y diez repeticiones por día/nivel: cumple el número de repeticiones, pero **falta un sexto nivel incluido cero** respecto del diseño de al menos seis niveles y cinco repeticiones descrito para Anexo A en la referencia de método. Además, X varía ligeramente dentro de cada nivel positivo. Es una adaptación, **no una declaración de ensayo EN conforme**; verificar edición y requisitos directamente en EN 14625 antes de aprobarla.

**Selección y no duplicación.** Variante A: s_r²+s_d²+u_ref²+s_m²/3+u_q², para lectura individual en día nuevo. Variante B: u_c,B² = max(u_G,u_l)²+u_ref²+u_q², solo como sensibilidad de la curva media en este plan. En B **no** se añaden s_r, s_d ni u(b̂), ni se suman u_G y u_l. El máximo es una **regla de selección propuesta, pendiente de aprobación**, no una identidad GUM ni una prescripción normativa. §5 adopta A por coherencia con el mensurando de §2.1. Si no se acepta la interpretación predictiva de A, se detiene su aprobación; B no se convierte automáticamente en presupuesto de lectura individual. §5bis muestra las operaciones y la validación numérica de ambos métodos.

Referencias de método: JCGM 100:2008, Anexo H.3; ejemplo resuelto de curva y falta de ajuste del curso (SOL_M5 §7) y tabla de componentes EN del handout NO/NOx (solo para distinguir efectos, no para trasladar factores de canales NO/NOx al O3). Las ecuaciones necesarias se reproducen aquí; no se requiere abrir esos materiales. JCGM 101 no se ha aplicado: este plan usa propagación analítica, no simulación Monte Carlo.

### 2.5 Qué no cubre el curso / qué verificar en normas

El curso cubre el O3 por UV (M1–M5): Beer–Lambert, cadena SRP → patrón de transferencia → analizador, y especificaciones del APOA-370. Según el checklist (manual, §10.2), la reproducibilidad y la linealidad son ±1 % FS y la deriva ±1 % FS/día. Esas cifras sirven como cota de control, **no se suman** a las componentes empíricas (doble conteo).

Hay que verificar en los textos el procedimiento de incertidumbre de **EN 14625** (estructura u_r, u_l, u_gp, u_gt, u_H2O, u_int, u_av, u_cg, según el curso), **40 CFR 53** (citado para LD en `H6!B47`) y **40 CFR 58 App. A** si se usan sus tolerancias de QC. Se cotejó parcialmente **40 CFR Part 50 App. D**: véase abajo §4.5.5.6 y §5.1, sin inferir por ello aplicabilidad al uso local. El curso no desarrolla la regla de decisión con bandas de guarda.

#### Cotejo con la plantilla EPA de validación de ozono

La tabla siguiente transcribe criterios de la plantilla “Ozone Validation Template” del *QA Handbook, Volume II, Appendix D*, rev. 1 (03/2017), páginas impresas 5–7/54. Las categorías son las del Handbook: “crítico”, “operacional” y “sistemático”; no convierten automáticamente cada umbral en obligación CFR. Las notas de referencia de cada fila deben distinguirse de recomendaciones de EPA/QA Workgroup. La plantilla tampoco es por sí sola un método de presupuesto de incertidumbre.

| Categoría | Control, aceptación y frecuencia | Referencia en Appendix D |
|---|---|---|
| Crítico | QC de un punto, analizador único: cada 14 días; diferencia <±7,1 % o <±1,5 ppb, lo que resulte más amplio. La plantilla lo caracteriza como recomendación basada en el DQO; rango de concentración de QC 0,005–0,08 ppm. | p. 5, fila “One Point QC Check” |
| Crítico | Cero/span cada 14 días: deriva de cero <±3,1 ppb a 24 h y <±5,1 ppb para >24 h–14 días; deriva de span <±7,1 %. Se atribuye al QA Handbook/recomendación relacionada con DQO. | p. 5, fila “Zero/span check” |
| Operacional | Verificación/calibración: al recibir/ajustar/reparar/instalar/mover y, después, cada 182 días si el cero/span manual es quincenal o cada 365 días si el cero/span continuo se ejecuta a diario. Calibración multipunto de cero y cuatro puntos ascendentes; cada punto <±2,1 % o <±1,5 ppb respecto de la recta de mejor ajuste (lo más amplio); pendiente 1±0,05, expresamente recomendada. | pp. 5–6, fila “Verification/Calibration” |
| Operacional | Evaluación anual de desempeño: todos los sitios cada 365 días/una vez por año calendario; niveles 3–10 <±15,1 %, niveles 1–2 <±1,5 ppb o <±15,1 %. NPAP: 20 % de sitios por año calendario; niveles 1–2 <±1,5 ppb y otros niveles <±10,1 %. | p. 5, filas “Annual Performance Evaluation” y “Federal Audits (NPAP)” |
| Operacional | Aire cero: anual, concentraciones debajo del LDL (la plantilla cita 40 CFR 50 App. D §4.1, pero identifica la aceptación como recomendación). Ruido anual: <0,0025 ppm (rango estándar), <0,001 ppm (rango bajo); LDL anual: <0,005 ppm y <0,002 ppm, respectivamente; la propia plantilla recomienda realizar la prueba LDL. | pp. 5–6, filas “Zero Air”, “Noise” y “Lower detectable limit” |
| Sistemático | Precisión de QC de un punto: CV con límite de confianza del 90 % <7,1 %; sesgo: límite de confianza del 95 % <±7,1 %. Cálculo anual y cuando corresponda a estimaciones de valor de diseño. | p. 7, filas “Precision” y “Bias” |
| Sistemático | Tiempo de residencia de muestra <20 s, verificado anualmente; la plantilla también lista unidades, redondeo, completitud estacional, sonda y emplazamiento. | pp. 6–7, filas correspondientes |

La introducción de Appendix D (pp. 2–3) explica que el incumplimiento de criterios críticos normalmente requiere invalidar las observaciones salvo justificación documentada; los operacionales hacen que los datos sean sospechosos hasta investigarlos y ponderar otra evidencia QC; los sistemáticos suelen afectar la interpretación o la incertidumbre de decisiones de logro/no logro, no invalidar por sí solos una muestra. Cotejo primario disponible: 40 CFR Part 50, App. D §4.5.5.6 requiere comprobar que ningún punto se desvíe más de 2 % de la concentración máxima ensayada (PDF p. 85); §5.1 remite frecuencia mínima, aceptación y acciones a Appendix D del QA Handbook (PDF p. 85). Esa remisión no convierte la plantilla en 40 CFR ni debe confundirse con ella. El QA Handbook, App. D, p. 3 advierte que una exigencia operacional o sistemática impuesta expresamente por CFR conserva su carácter obligatorio y que el incumplimiento puede invalidar datos. El Handbook resume límites de confianza para precisión/sesgo, pero no reproduce las fórmulas de 40 CFR Part 58 App. A §4(b), §§4.1.2–4.1.3; verificar el texto primario y la aplicabilidad antes de usarlos. Los límites de control no se incorporan ni se suman al presupuesto U; cualquier consecuencia sobre validez de datos o regla de decisión queda sujeta al procedimiento QA aprobado.

---

## 3. Evidencia que debe conseguir el cliente

**Imprescindible**

| Evidencia | Para qué |
|---|---|
| Certificado del fotómetro del 6103: polinomio U(C), unidades, **k**, intervalo, fecha, trazabilidad (SRP) | Confirmar `H5!F79` (u_ref domina el presupuesto) |
| Diagrama de flujo del 6103: dónde mide el fotómetro respecto de la salida | Justificar la exclusión de los caudales (S2) |
| Configuración del APOA-370: rango, tiempo de integración, compensación T/P, firmware, resolución de salida | Definir la lectura individual y q |
| Registros originales de H1, H3 y H4 con hora, operador y estado de estabilización | Independencia de lecturas y conciliación de analistas y fechas |
| Identidad real del analista y fecha de las dos series de H4 | Sin ella no hay precisión intermedia |
| Historial de cero/span entre verificaciones (≥ 1 intervalo de uso) | Deriva para la etapa 2 |
| Temperatura de caseta/sala a la que aplica "20–30 °C" | Decidir si las curvas 1–2 son válidas |

**Recomendable:** T y P de la celda durante los ensayos; ensayo de línea/filtro (con y sin línea, a bajo nivel); comparación con otra referencia o un ensayo de aptitud; historial de mantenimiento (lámpara, depurador).

---

## 4. Correcciones al Excel (copia controlada; no modificar el original)

| Prioridad | Celda | Problema verificado | Corrección |
|---|---|---|---|
| 1 | `H5!T102` | `=SUM(T97:U101)`: suma lineal | Combinar con `=SQRT(SUMSQ(...))` sobre filas estándar y del mismo nivel, ya depuradas (las de esta tabla) |
| 1 | `H5!T13`, `R101`, `T101` | `T13` = 0,620 % coincide por redondeo con `J79` = 0,618460 % **estándar** a 80 ppb, aunque el rótulo dice expandida; `R101=T13`, `T101=R101/200` = 0,003100 lo divide otra vez por 2 | Reevaluar el polinomio en X̄_span; `T13=100*U_fot(Xbar_span)/(k_cert*Xbar_span)` (rótulo «estándar, %»); `R101=T13`; `T101=R101/100` si se conserva escala relativa. En presupuesto absoluto usar `=U_fot(Xbar_span)/k_cert`. **Una sola división por k_cert**; no usar 0,620 fijo |
| 1 | `H5!T98:T99` | Caudales de gas y aire en un presupuesto fotométrico | Eliminar, salvo que el diagrama demuestre que intervienen (S2) |
| 1 | `H5!Q38`, `Q40`, `T97` | Combina 4 niveles (Q34:Q37) solo de la curva 1 | Un presupuesto por nivel: s_r agrupada, s_d de las 3 curvas y u(b̂) (§5) |
| 1 | `H6!A59` | "U = 2·0,0122·C = 2,44 %" | Declarar nivel, u_c, ν_eff, k, U y alcance (banco) |
| 2 | `H5!T87:T89` | `I18/SQRT(6)`; `/400` fijo; luego ×k y /200 | `=I18/SQRT(12)` en nmol/mol; relativizar al nivel evaluado |
| 2 | `H5!T17` | k = 2 fijo | `=T.INV.2T(0.05,INT(nu_eff))`, con ν_eff sin redondear: 12,961102 → 12 → 2,178813 (§5bis A.8) |
| 2 | `H4!P99`, `P100` | Comparan p con t crítico desplazado una fila (`P87<=P88`, `P89<=P90`). Concluyen "nula" con t = −6,10 y p bilateral = 9,1·10⁻⁶ | `=IF(P89<0.05,"Diferencia significativa","No se rechaza H0")`. Las medias 80,40 y 81,35 nmol/mol **sí** difieren |
| 2 | `H4!I99`, `I100` | `I99` compara t crítico con p; `I100` compara con `I90` vacía. El resultado ("alterna") es correcto por azar (t = 3,28, p = 0,0095) | Igual que la anterior; documentar α y colas |
| 2 | `H4!I61:Q90` | Salidas estáticas de la herramienta de análisis | Usar fórmulas `T.TEST`/`F.TEST`. Para muestras independientes, preferir Welch sin pre-test F |
| 2 | `H4!J29:Q30`, `H6!B49`, `A57` | Mismo analista y fecha en ambas series. El informe afirma "repetibles y reproducibles" | Reetiquetar como "dos series, mismo día". Repetir el estudio con dos analistas y días distintos |
| 2 | `H1!D41:M50`, `D78:M87`, `D115:M124` | Regresiones `T42:T44`, `T79:T81`, `T116:T118` usan cinco medias por día; no hay ajuste global ni incertidumbres de sus parámetros | Conservar esos diagnósticos y añadir, en copia controlada, los 150 pares X_all/Y_all de §5bis B.1, `SLOPE`, `INTERCEPT`, `STEYX`, u(a), u(b), r y u_G; no sustituir los 150 datos por cinco medias |
| 2 | `H1!L41:M50`, `L78:M87`, `L115:M124` | El rango continuo M41:M124 mezcla niveles, resúmenes y separadores | Usar solo los tres bloques para span; crear errores E1/E2/E3 **con signo**, estadísticas agrupadas y ANOVA según §5bis A.1–A.3 |
| 2 | `H5!F79`, `H79`, `J79` | Polinomio evaluado solo en `E79=80`; H79 ya es estándar relativa, no U | Conservar el ejemplo a 80; crear `U_fot(Xbar_span)` con los coeficientes exactos de F79 y k_cert documentado. No usar el valor almacenado F79=0,989536 para 400 ppb |
| 2 | `H5!T14:T15`, `R98:T99` | Asignación de caudales no uniforme entre libros | En **este libro**: aire `T14=0,540 %`; gas `T15=0,420 %`. `T16` es resolución y `T17` es k, no caudales. Excluir T98:T99 bajo S2 (D6) |
| 3 | `H1!F53:L53` | % error con valor absoluto | Conservar el error con signo (E = Ī − X) en nmol/mol. Porcentaje solo si X > 0 |
| 3 | `H1!N151:N154` | Media ± s de pendientes rotulada "sensibilidad" | Rotular como dispersión entre curvas. No es un intervalo GUM |
| 3 | Nuevo en copia controlada, sin dirección original | No hay tabla global de residuos por nivel | Crear nivel nominal, X̄_c, ȳ_c, r_c, r_c,rel y máximo absoluto, con cero excluido del porcentaje. §5bis B.4 da cinco niveles reales y u_l; documentar la desviación del diseño EN |
| 3 | `H2!L57:N58` | Resultados en ppm (`L31` "(0 ppm)") sin conversión | ×1000 explícito: s₀ = 0,0338 nmol/mol; 2s₀ = 0,0676 nmol/mol |
| 3 | `H6!B47`, `A56` | "0,06 ppb" (truncado) junto a un LD declarado de 0,5 ppb (`H5!I17`) | Redondear a 0,07 nmol/mol. Explicar la diferencia de definición frente al 0,5 del fabricante (2σ). No sumar el LD al presupuesto |
| 3 | `H6!B10` | 44981 = 24/02/2023, anterior a los ensayos (21–23/02/2024) | Corregir la fecha de elaboración |
| 3 | `H5!N100` | Rótulo "Analizador APSA - 370" (copiado de SO2) | Corregir a APOA-370 |

Las fórmulas de `H1!F51:M52` existen como **fórmulas compartidas** (`t="shared"`). No faltan.

---

## 5. Presupuesto modelo con los datos disponibles

**Alcance y elección:** se adopta la **variante A**, lectura individual a nivel de span en un **día nuevo de banco** comparable con los días 21–23/02/2024. Datos: `H1!L41:M50`, `L78:M87` y `L115:M124` (referencia y respuesta). La combinación s_d²+s_m²/3 representa variación del día nuevo más incertidumbre de la media de tres días; no son dos predicciones del mismo día. El término de curva que entra en este presupuesto adoptado es **ninguno**: no se añaden u_G, s_res ni u_l a A. La variante B se cuantifica al final de esta sección como sensibilidad de distinto alcance, no como presupuesto de la lectura individual.

| Dato (recalculado) | Curva 1 | Curva 2 | Curva 3 |
|---|---:|---:|---:|
| X_ref medio (nmol/mol) | 401,606 | 400,268 | 400,410 |
| Ī analizador | 400,461 | 400,515 | 401,583 |
| s(I) por lectura | 0,362 | 0,536 | 0,415 |
| E = Ī − X | −1,145 | +0,247 | +1,173 |

Resultados derivados: s_r agrupada = 0,444 (ν = 27); s_E agrupada = 0,563; s_m = 1,167; s_d = √(1,167² − 0,563²/10) = 1,153 (ν = 2); b̂ = +0,092; X̄ = 400,76 nmol/mol.

**Supuestos**

- **SUPUESTO S1:** el polinomio de `H5!F79` es U del fotómetro, en nmol/mol, con k_cert = 2 (sugerido por `H79`). En X̄_span = 400,761333: U_fot = 2,529030 nmol/mol. **PENDIENTE:** certificado, k e intervalo que incluya este nivel.
- **SUPUESTO S2:** la salida calibrador es asignación fotométrica en el punto pertinente; los caudales no intervienen. **PENDIENTE:** diagrama y procedimiento.
- **SUPUESTO S3:** las lecturas dentro de cada curva son independientes (sin intervalos de tiempo registrados).
- **SUPUESTO S4:** tres días representan un día nuevo del mismo régimen de banco; la estimación entre días usa ν = 2.
- **SUPUESTO S5:** ν = ∞ para las componentes Tipo B, por falta de información sobre su fiabilidad; no se deduce automáticamente de ser Tipo B.
- **SUPUESTO S6 (solo curva):** OLS con X fijo, independencia y varianza residual común; u_ref común al nivel se incorpora por separado. La validación aritmética no demuestra estos supuestos.

| Fuente | Valor y origen | Tipo / distribución | Divisor | u(x_i) nmol/mol | c_i | \|c_i\|·u | % var. | ν |
|---|---|---|---:|---:|---:|---:|---:|---:|
| Repetibilidad (1 lectura) | s_r, `H1!M41:M50`, `M78:M87`, `M115:M124` | A, normal | 1 | 0,444 | +1 | 0,444 | 5,5 | 27 |
| Variación entre días | s_d (ANOVA), 3 curvas | A, normal | 1 | 1,153 | +1 | 1,153 | 37,1 | 2 |
| Referencia (fotómetro, parte de u(b̂)) | U = 2,529030, polinomio `H5!F79` a 400,761333 | B, normal (S1) | 2 | 1,265 | −1 | 1,265 | 44,7 | ∞ |
| Estimación del sesgo b̂ (parte estadística) | s_m = 1,166774 | A, normal | √3 | 0,674 | −1 | 0,674 | 12,7 | 2 |
| Resolución | q = 0,010, `H1!T14` | B, rectangular | √12 | 0,002887 | +1 | 0,002887 | 0,0 | ∞ |

Las dos filas del sesgo descomponen **una sola** u²(b̂) = u_ref²+s_m²/3; no se añade otra fila u(b̂). Los coeficientes negativos corresponden a −b̂; para las varianzas se usan sus cuadrados.

- **u_c** = √3,579201627 = 1,891877804 → **1,89 nmol/mol**.
- **ν_eff** = u_c⁴ / Σ(u_i⁴/ν_i) = **12,961102**; a dos decimales **12,96**; entero inferior **12**.
- **k** = t₀,₉₇₅(12) = **2,178813** (2,18 si se muestra a dos decimales).
- **U** = 2,178812830·1,891877804 = 4,122047632 → **4,1 nmol/mol (1,0 % a 400 nmol/mol)**; relativo sin redondeo: 1,030512 %. Cobertura nominal aproximada del 95 %, condicionada a los supuestos y a la aproximación de §5bis A.8.

**Sesgo:** b̂ = +0,091633 nmol/mol, u(b̂) = 1,432755 y |b̂|/u(b̂) = 0,063956 < 2. No significativo según la regla adoptada: **corrección 0**, conservando u(b̂). No se suma b̂² al presupuesto ni se cambia u_c por omitir la corrección. Se retira la cifra anterior «sin corrección, 1,894», que suponía esa suma no prevista por el modelo.

**Sensibilidad, variante B (no adoptada para lectura individual).** GUM: u(a) = 0,105565311 nmol/mol; u(b) = 0,000429639576; r(a,b) = −0,817245746; u_G[400] = 0,105002350 nmol/mol. Falta de ajuste: r_max = 0,343721288 % (nivel 100); u_l = 0,793790312 nmol/mol. En B entra **max(u_G,u_l) = u_l**, no su suma. Con u_ref = 1,264515243 y u_q = 0,002886751: **u_c,B = 1,493020493 nmol/mol**, ν_eff,B = ∞ bajo S5, k_B = 1,959963985 (límite normal), **U_B = 2,926266394 ≈ 2,9 nmol/mol** (95 % aproximado). La referencia aporta aproximadamente 72 % de la varianza B; u_l domina solo la parte de curva. No se añaden s_r, s_d ni u(b̂) a B. La regla del máximo y los supuestos OLS quedan pendientes de aprobación; este menor valor no demuestra cobertura predictiva individual.

**Lectura del resultado**

- A 400 nmol/mol, el fotómetro y la variación entre días suman el 82 % de la varianza. Para reducir U hay que exigir un certificado con menor U o caracterizar más días; añadir decimales no sirve.
- El valor no redondeado de 1,030512 % es menor que el 2,44 % del formato porque se elimina la suma lineal y las fuentes ajenas, aunque se incluye la variación entre días que el formato omitía. Es una estimación condicionada a S1–S5, no una cobertura validada experimentalmente. Respecto de la versión anterior no cambian u_c = 1,89 ni U = 4,1; se precisa ν_eff = 12,961102 y la contribución entre días pasa de 37,2 % a 37,1 %.
- **No extrapolar a otros niveles:** a 80 nmol/mol, U_fot = 0,99 (k = 2) ya equivale a 1,24 % relativo. Para todo el intervalo, repetir el cálculo por nivel y ajustar u(c) = √(u₀² + (u_r·c)²) si los residuos lo permiten.
- **Fuera del presupuesto (no se consideran nulos):** deriva entre verificaciones, T/P de la celda en campo, línea y filtro, humedad e interferencias, promediación horaria y aire cero. Bloquean la etapa 2.

---

## 5bis. Memoria de cálculo

Se calculó con Python aislado (`python -I`), biblioteca estándar, leyendo `xl/workbook.xml`, sus relaciones, `sharedStrings.xml` y las celdas `<f>`/`<v>` de las hojas; no se modificó el libro. Los coeficientes del polinomio se tomaron de la **fórmula**, no del valor almacenado. Los cálculos conservan precisión completa; se muestran seis o más decimales intermedios, y §5 redondea u_c a tres cifras y U a dos cifras significativas (misma regla en los cuatro gases). La reproducción con Excel no depende de ningún script.

**Convención Excel de esta memoria.** Se muestran nombres de funciones en inglés, punto decimal y coma de argumentos; en instalaciones locales puede requerirse `;` y traducción de funciones. H1/H5 son los alias de hojas definidos al inicio; por ejemplo `H1!L41:L50` significa `'1. LIN, CURV DE CAL Y SENSI'!L41:L50`. Los siguientes son **nombres auxiliares propuestos para una copia controlada**, no celdas o nombres existentes en el original: `X_span_1`, `I_span_1` = H1!L41:L50 / M41:M50; `X_span_2`, `I_span_2` = L78:L87 / M78:M87; `X_span_3`, `I_span_3` = L115:L124 / M115:M124. `E_1=I_span_1-X_span_1` y análogos `E_2/E_3`, como matrices de diez errores o columnas auxiliares. Los nombres de resultados (`sr`, `sd`, `uref`, etc.) se asignan al resultado del paso correspondiente, no a una dirección inventada. `t0=H5!T11=400.000` ppb; `q=H1!T14=0.010` ppb; `k_cert=2.000` es **SUPUESTO S1**, no lectura de certificado.

### A.1 Entradas verificadas: span y estructura real (D1, D2)

1. **Entradas.** Encabezados de H1: `D39/F39/H39/J39/L39` = 0/100/200/300/400 ppb, y equivalentes de curvas 2–3. Las lecturas están en los pares D:E (cero), F:G (100), H:I (200), J:K (300), L:M (400). Las tablas siguientes transcriben **todos los pares (X; I)**, en ppb, leídos del XML; la columna «fila H1» identifica la fila exacta. La última columna son los únicos 30 pares usados en A.2–A.9.

| Fila H1, curva 1 | D:E, 0 | F:G, 100 | H:I, 200 | J:K, 300 | L:M, 400 |
|---:|---:|---:|---:|---:|---:|
| 41 | (0.000; −0.500) | (101.350; 100.100) | (201.900; 202.100) | (301.100; 302.490) | (401.490; 400.810) |
| 42 | (0.000; 1.000) | (100.980; 100.300) | (201.400; 202.010) | (301.500; 302.200) | (401.360; 400.900) |
| 43 | (0.000; 1.100) | (101.130; 100.510) | (201.450; 202.050) | (302.750; 302.690) | (401.530; 400.070) |
| 44 | (0.000; 1.070) | (101.690; 102.420) | (201.720; 202.000) | (303.150; 302.870) | (401.650; 400.100) |
| 45 | (0.000; 1.030) | (101.540; 100.000) | (201.600; 201.970) | (303.780; 302.240) | (400.560; 400.190) |
| 46 | (0.000; −0.500) | (101.200; 100.350) | (201.430; 202.000) | (301.690; 302.400) | (402.470; 400.790) |
| 47 | (0.000; 1.010) | (100.980; 100.520) | (201.690; 202.010) | (302.510; 302.250) | (401.160; 400.800) |
| 48 | (0.000; 1.100) | (101.100; 102.430) | (201.360; 202.060) | (303.300; 302.290) | (401.360; 400.700) |
| 49 | (0.000; 1.080) | (101.800; 104.000) | (201.710; 202.000) | (301.970; 302.860) | (402.980; 400.150) |
| 50 | (0.000; 1.030) | (101.800; 102.320) | (201.430; 202.340) | (303.450; 302.250) | (401.500; 400.100) |

| Fila H1, curva 2 | D:E, 0 | F:G, 100 | H:I, 200 | J:K, 300 | L:M, 400 |
|---:|---:|---:|---:|---:|---:|
| 78 | (0.000; 1.000) | (101.100; 101.230) | (200.600; 201.100) | (300.140; 300.230) | (400.110; 400.219) |
| 79 | (0.000; 1.080) | (100.700; 101.300) | (201.010; 201.150) | (300.320; 300.550) | (400.190; 400.260) |
| 80 | (0.000; 1.050) | (101.900; 101.150) | (200.740; 201.100) | (299.690; 300.590) | (400.200; 400.240) |
| 81 | (0.000; 1.080) | (99.910; 101.450) | (200.360; 201.250) | (300.470; 300.540) | (399.970; 400.350) |
| 82 | (0.000; 1.090) | (101.720; 100.200) | (200.530; 201.350) | (300.130; 300.580) | (400.690; 401.720) |
| 83 | (0.000; 1.000) | (101.400; 101.220) | (200.700; 201.000) | (300.320; 300.570) | (400.130; 400.220) |
| 84 | (0.000; 1.020) | (101.710; 101.300) | (201.100; 201.150) | (300.120; 300.540) | (400.220; 400.260) |
| 85 | (0.000; 1.050) | (100.400; 101.100) | (200.850; 201.120) | (300.410; 300.550) | (400.170; 400.240) |
| 86 | (0.000; 1.070) | (100.690; 101.400) | (200.410; 201.260) | (300.570; 300.600) | (400.100; 400.340) |
| 87 | (0.000; 1.090) | (101.400; 100.900) | (201.150; 201.300) | (300.300; 300.540) | (400.900; 401.300) |

| Fila H1, curva 3 | D:E, 0 | F:G, 100 | H:I, 200 | J:K, 300 | L:M, 400 |
|---:|---:|---:|---:|---:|---:|
| 115 | (0.000; 0.150) | (101.690; 101.790) | (200.980; 201.520) | (299.980; 300.000) | (400.250; 401.160) |
| 116 | (0.000; 0.900) | (101.050; 101.320) | (201.100; 201.120) | (300.080; 300.100) | (400.190; 401.270) |
| 117 | (0.000; 0.190) | (101.100; 101.150) | (200.740; 201.590) | (300.100; 300.120) | (400.700; 401.590) |
| 118 | (0.000; 0.200) | (101.120; 101.170) | (200.830; 200.820) | (299.990; 300.010) | (400.650; 401.200) |
| 119 | (0.000; 0.090) | (101.200; 101.290) | (201.400; 201.500) | (300.010; 300.060) | (400.360; 402.120) |
| 120 | (0.000; 0.140) | (101.250; 101.360) | (200.930; 201.380) | (300.000; 300.020) | (400.590; 401.610) |
| 121 | (0.000; 0.911) | (101.360; 101.780) | (201.110; 201.170) | (299.970; 300.000) | (400.620; 401.720) |
| 122 | (0.000; 0.200) | (101.280; 101.390) | (201.300; 201.580) | (300.010; 300.100) | (400.360; 401.950) |
| 123 | (0.000; 0.200) | (101.100; 101.190) | (200.900; 201.830) | (300.010; 300.010) | (400.280; 401.020) |
| 124 | (0.000; 0.100) | (100.900; 101.170) | (200.700; 201.510) | (300.070; 300.050) | (400.100; 402.190) |

2. **Fórmula:** N_span = Σn_k; n_curva = días·niveles·repeticiones; X̄_span = ΣX_kj/N_span. Cada bloque tiene diez referencias y diez respuestas, no veinte pares.
3. **Sustitución:** N_span = 10+10+10 = 30; n_curva = 3·5·10 = 150; X̄_span = (10·401.606+10·400.268+10·400.410)/30.
4. **Resultado:** 30 pares de span; 150 pares totales; **X̄_span = 400.761333333 ppb**. No usar `H1!M41:M124` continuo: incluye otras lecturas y resúmenes. D2 queda resuelta en cinco niveles; QC=80 no pertenece a esta regresión.
5. **Excel:** `=COUNT(X_span_1)+COUNT(X_span_2)+COUNT(X_span_3)`; `=AVERAGE(X_span_1,X_span_2,X_span_3)`; `=COUNT(X_all)` para los 150 pares construidos en B.1.

### A.2 Repetibilidad agrupada de la indicación

1. **Entradas:** las diez respuestas de `H1!M41:M50`, `M78:M87`, `M115:M124` transcritas en A.1. Sus medias son 400.461000, 400.514900 y 401.583000 ppb. En particular **M78=400.219**, no 400.220: se conserva el tercer decimal de origen.
2. **Fórmula:** s_k = √[Σ_j(I_kj−Ī_k)²/(10−1)]; s_r² = Σ_k 9s_k²/27; ν_r = 3·9.
3. **Sustitución:** s_1 = √(1.178490000/9); s_2 = √(2.582040900/9); s_3 = √(1.551610000/9); s_r = √[(1.178490000+2.582040900+1.551610000)/27]. Las sumas son las desviaciones cuadráticas de los vectores de A.1 respecto de sus medias, no de 400 nominal.
4. **Resultado:** s_1=0.361860931, s_2=0.535624340, s_3=0.415212128 ppb; **s_r²=0.196745959 ppb²**, **s_r=0.443560547 ppb; ν=27**. Es incertidumbre de una lectura, no s_r/√30.
5. **Excel:** `=STDEV.S(I_span_1)` y análogas; `=SQRT((DEVSQ(I_span_1)+DEVSQ(I_span_2)+DEVSQ(I_span_3))/27)` → `sr`.

### A.3 Errores con signo y variación entre días (ANOVA)

1. **Entradas:** los 30 pares de span de A.1. Los errores E_kj=I_kj−X_kj (ppb), en orden de fila, son:

| Vector y celdas de origen | Diez errores, ppb | Media Ē_k | Σ(E_kj−Ē_k)², ppb² |
|---|---|---:|---:|
| E_1 = `H1!M41:M50−L41:L50` | −0.680; −0.460; −1.460; −1.550; −0.370; −1.680; −0.360; −0.660; −2.830; −1.400 | −1.145000 | 5.591250000 |
| E_2 = `H1!M78:M87−L78:L87` | +0.109; +0.070; +0.040; +0.380; +1.030; +0.090; +0.040; +0.070; +0.240; +0.400 | +0.246900 | 0.846284900 |
| E_3 = `H1!M115:M124−L115:L124` | +0.910; +1.080; +0.890; +0.550; +1.760; +1.020; +1.100; +1.590; +0.740; +2.090 | +1.173000 | 2.121610000 |

2. **Fórmula:** Ē_k=ΣE_kj/10; b̂=ΣĒ_k/3; s_E²=Σ(E_kj−Ē_k)²/27; s_m²=Σ(Ē_k−b̂)²/2; s_d²=max(0,s_m²−s_E²/10).
3. **Sustitución:** b̂=(−1.145000+0.246900+1.173000)/3; s_E²=(5.591250000+0.846284900+2.121610000)/27; s_m²=[(−1.145000−0.091633333)²+(0.246900−0.091633333)²+(1.173000−0.091633333)²]/2; s_d²=1.361361803−0.317005367/10=1.329661267.
4. **Resultado:** **b̂=+0.091633333 ppb**; s_E=0.563032296 ppb, s_m=1.166774101 ppb (ν=2), **s_d=1.153109391 ppb** (ν=2 asignado). La varianza entre días es positiva; **no se activó el truncamiento a cero**. Si fuera negativa, se declararía «estimación por debajo de cero» y se usaría s_d=0, no raíz de valor absoluto.
5. **Excel:** `=I_span_1-X_span_1` → E_1 (y análogos); `=AVERAGE(E_1)` → Emean_1; `=AVERAGE(Emean_1,Emean_2,Emean_3)` → bias; `=(DEVSQ(E_1)+DEVSQ(E_2)+DEVSQ(E_3))/27` → sE2; `=STDEV.S(Emean_1,Emean_2,Emean_3)` → sm; `=SQRT(MAX(0,sm^2-sE2/10))` → sd.

### A.4 Incertidumbre estándar fotométrica (D6, D10)

1. **Entradas:** X̄_span=400.761333333 ppb de A.1; `H5!E79=80.000` ppb; `F79` tiene valor almacenado **0.989536 ppb** y fórmula exacta:

```excel
=(((1.3*(10^(-8)))*(E79^(3)))+((-5.8)*(10^(-6))*(E79^(2)))+((5*(10^(-3))*E79))+(0.62))
```

Se leen los coeficientes 1.3·10⁻⁸, −5.8·10⁻⁶, 5·10⁻³ y 0.620. `H79=F79/(2*E79)=0.006184600` (estándar relativa); `J79=H79*100=0.618460 %`; `T13=0.620 %`, `R101=T13=0.620 %`, `T101=R101/200=0.003100`. k_cert=2.000 es **SUPUESTO S1**; `H5!T17=2.000` es el k del formato, no evidencia del certificado. Para D6, `N14/T14` identifica aire, **0.540 %**, y `N15/T15` gas, **0.420 %**; `T16=0.002041241 %` es división de escala y `T17=2.000` es k. No hay celdas de caudal volumétrico identificadas aquí: son incertidumbres de las salidas, no Q_g/Q_a medidos.

2. **Fórmula:** U_fot(x)=1.3·10⁻⁸x³−5.8·10⁻⁶x²+0.005x+0.620; u_ref=U_fot(X̄_span)/k_cert. Para auditar el ejemplo original: u_rel,80=U_fot(80)/(2·80); pasar de porcentaje estándar a fracción estándar requiere /100, **no /200**.
3. **Sustitución:** U_fot(400.761333333)=1.3·10⁻⁸·400.761333333³−5.8·10⁻⁶·400.761333333²+0.005·400.761333333+0.620=2.529030486; u_ref=2.529030486/2.000. A 80: 0.989536/(2·80)=0.006184600; 0.618460/100=0.006184600, sin otra división por 2. `T13=0.620` es su redondeo, no un U certificado independiente.
4. **Resultado:** **u_ref=1.264515243 ppb**, ν=∞ bajo S5. En 400.000 nominal el polinomio da **U_fot=2.524000 ppb**; no confundirlo con 2.529030 en la media real de span. Se evalúa una sola vez en el nivel de reporte real, no en cada lectura. Las salidas `T98:T99` se excluyen bajo S2; su identificación queda resuelta, su pertinencia depende del diagrama pendiente.
5. **Excel:** `=AVERAGE(X_span_1,X_span_2,X_span_3)` → Xbar_span; `=(1.3E-8*Xbar_span^3-5.8E-6*Xbar_span^2+0.005*Xbar_span+0.62)/k_cert` → uref. Si se mantiene resumen relativo: T13 `=100*uref/Xbar_span`, R101 `=T13`, T101 `=R101/100`. Estas fórmulas sustituyen la doble división, no la repiten.

### A.5 Resolución

1. **Entradas:** `H1!T14=0.010 ppb` (coincide con `H5!I18=0.010`); distribución rectangular para redondeo de ancho q.
2. **Fórmula:** u_q=q/√12, ν=∞ bajo S5.
3. **Sustitución:** u_q=0.010/√12.
4. **Resultado:** **u_q=0.002886751 ppb**; u_q²=0.000008333 ppb². No q/√6 y no una división adicional por 400 en el presupuesto absoluto.
5. **Excel:** `=q/SQRT(12)` → uq; en la copia, `H5!T87=I18/SQRT(12)`.

### A.6 Sesgo y decisión de corrección

1. **Entradas:** b̂=+0.091633333 ppb y s_m²=1.361361803 ppb² de A.3, u_ref=1.264515243 ppb de A.4; se conservan sus rangos originales definidos en A.1–A.4.
2. **Fórmula:** u²(b̂)=u_ref²+s_m²/3; R_b=|b̂|/u(b̂). Si R_b>2, ajustar o corregir; si no, corrección adoptada cero conservando u(b̂).
3. **Sustitución:** s_m/√3=1.166774101/√3=0.673637341; u(b̂)=√[1.264515243²+1.361361803/3]=1.432754713; R_b=|0.091633333|/1.432754713=0.063956051.
4. **Resultado:** **corrección adoptada 0.000 ppb**; u(b̂)=1.432754713 ppb. Sesgo no significativo según la regla, no «sesgo inexistente». No se añade |b̂|, b̂² ni otra componente por decisión de no corregir.
5. **Excel:** `=SQRT(uref^2+sm^2/3)` → ubias; `=ABS(bias)/ubias` → ratio_bias; `=IF(ratio_bias>2,-bias,0)` → corrección (si se decide corregir en vez de ajustar).

### A.7 Combinación y control del doble conteo (D8, D9)

1. **Entradas:** s_r²=0.196745959; s_d²=1.329661267; u_ref²=1.598998800; s_m²/3=0.453787268; u_q²=0.000008333, en ppb². Proceden de A.2–A.6, no de componentes relativos de niveles distintos de H5.
2. **Fórmula:** u_c,A²=s_r²+s_d²+u(b̂)²+u_q²=s_r²+s_d²+u_ref²+s_m²/3+u_q².
3. **Sustitución:** u_c,A=√[0.443560547²+1.153109391²+1.264515243²+0.673637341²+0.002886751²]=√3.579201627.
4. **Resultado:** **u_c,A=1.891877804 ppb → 1.89 nmol/mol**. Fracciones de varianza, respectivamente: 5.496923 %, 37.149661 %, 44.674734 %, 12.678449 %, 0.000233 %; redondeadas como §5.
5. **Excel:** `=SQRT(sr^2+sd^2+ubias^2+uq^2)` → uc_A; equivalente `=SQRT(sr^2+sd^2+uref^2+sm^2/3+uq^2)`. Nunca ambas expresiones sumadas.

**Regla de no duplicación.** s_E² es dispersión de los errores e incluye la variabilidad de la indicación y de X (y su covarianza); **no es otra fuente independiente** de s_r². Solo se usa para separar la variación entre días: no se suma s_E a A. Por otro lado, s_m²/3 contiene variación entre días dividida por tres. Se retienen s_d² y s_m²/3 **solo** bajo la interpretación de predicción para un día nuevo, independiente de los días de caracterización: dispersión del nuevo día más incertidumbre de la media con que se estimó su corrección. No sería la combinación adecuada para reportar únicamente la media de los mismos tres días. Esta interpretación no vuelve independientes a los estimadores de ambas varianzas; véase la salvedad de A.8. Si no se acepta, **PENDIENTE:** reformular/validar el modelo antes de aprobarlo; B se presenta para curva media, no como sustitución automática de predicción individual. En B no se vuelven a sumar s_r, s_d ni u(b̂).

### A.8 Grados efectivos, truncamiento, k y expansión (D3)

1. **Entradas:** (s_r;ν)=(0.443560547;27), (s_d;ν)=(1.153109391;2), (u_ref;ν)=(1.264515243;∞), (s_m/√3;ν)=(0.673637341;2), (u_q;ν)=(0.002886751;∞). u_c,A²=3.579201627 ppb² de A.7. No se asigna un único ν=2 a u(b̂), que contiene referencia Tipo B.
2. **Fórmula:** D_WS=s_r⁴/27+s_d⁴/2+(s_m/√3)⁴/2; ν_eff=u_c,A⁴/D_WS; ν'=⌊ν_eff⌋; k=t₀,₉₇₅(ν'); U_A=k·u_c,A.
3. **Sustitución:** D_WS=0.443560547⁴/27+1.153109391⁴/2+0.673637341⁴/2=0.988394650 ppb⁴; ν_eff=3.579201627²/0.988394650=12.961102418; ν'=12; k=t₀,₉₇₅(12)=2.178812830; U_A=2.178812830·1.891877804=4.122047632; U_A,%=100·4.122047632/400.000=1.030511908 %.
4. **Resultado:** **ν_eff=12.96**, entero inferior **12**, **k=2.178813**, **U=4.1 nmol/mol**. D3: el antiguo «13,0» era redondeo de 12.961102418; **no** se trunca 13.0 después de redondear. t(13)=2.160368656 solo correspondería si ν_eff≥13, lo que no ocurre. El k retenido 2.18 era correcto, su explicación estaba incompleta.
5. **Excel:** `=uc_A^4/(sr^4/27+sd^4/2+(sm/SQRT(3))^4/2)` → nu_eff; `=INT(nu_eff)` → nu_int; `=T.INV.2T(0.05,nu_int)` → k_A; `=k_A*uc_A` → U_A; `=100*U_A/t0` → U_A_pct.

**Límite estadístico:** se aplica la asignación de ν y la aproximación Welch–Satterthwaite declarada en este plan. s_d y s_m proceden de las mismas tres medias; su dependencia de estimación no desaparece por separar las fuentes físicas. Por tanto ν_eff y la cobertura t son **aproximados**, no una prueba de cobertura real del 95 %. Con más días debe revisarse con un modelo de efectos aleatorios y/o simulación de la predicción; no se ha ejecutado JCGM 101 ni se afirma que la t sea exacta para una varianza estimada por diferencia.

### A.9 Cuadre y cambios respecto del presupuesto anterior

1. **Entradas:** A.7–A.8: u_c,A=1.891877804 ppb, ν_eff=12.961102418, k=2.178812830, U_A=4.122047632 ppb. Valores adoptados en §5: 1.89 ppb, 12.96, 2.178813 y 4.1 ppb.
2. **Fórmula:** mostrar u_c a dos decimales, ν_eff a dos, k a seis y U a uno; contrastar sin recalcular con los valores ya redondeados.
3. **Sustitución:** round(1.891877804,2)=1.89; round(12.961102418,2)=12.96; round(2.178812830,6)=2.178813; round(4.122047632,1)=4.1.
4. **Resultado:** **cuadre exacto al redondeo de §5**. Se mantiene U=4.1; se elimina el rango continuo incorrecto, se precisa ν_eff antes de truncar, se corrige 37.2→37.1 % y se elimina la suma de b̂² no prevista. Para t₀ nominal 400 se conserva u_ref evaluada en X̄_span=400.761333, como en A.4; no se ha cambiado silenciosamente de nivel.
5. **Excel:** `=ROUND(uc_A,2)`, `=ROUND(nu_eff,2)`, `=ROUND(k_A,6)`, `=ROUND(U_A,1)`; mantener **nu_eff sin redondear** como argumento de INT.

### B.1 Ajuste global OLS de los 150 pares

1. **Entradas:** todos los valores de A.1, incluidos los 30 ceros. Construir `X_all` apilando, en este orden, `H1!D41:D50`, `F41:F50`, `H41:H50`, `J41:J50`, `L41:L50`, luego D/F/H/J/L en filas 78:87 y luego 115:124; `Y_all` son los rangos E/G/I/K/M correspondientes. Crear `nivel_all` con 10 veces 0, 10 veces 100, 10 veces 200, 10 veces 300 y 10 veces 400, repitiendo el ciclo tres veces. Estos nombres/matrices **se crean en la copia**, no existen en el original. n=150, Σx=30120.410000 ppb, Σy=30161.070000 ppb, Σx²=9055765.369300 ppb². No reutilizar las cinco medias `T37:U41` como si fueran 150 pares.
2. **Fórmula:** X̄_curva=Σx/n; ȳ=Σy/n; Sxx=Σx²−(Σx)²/n; Sxy=Σ(x−X̄_curva)(y−ȳ); b=Sxy/Sxx; a=ȳ−bX̄_curva; s_res=√[Σ(y−a−bx)²/(n−2)].
3. **Sustitución:** X̄_curva=30120.410000/150=200.802733333; ȳ=30161.070000/150=201.073800000; Sxx=9055765.369300−30120.410000²/150=3007504.712179333; Sxy=3003915.608332000; b=3003915.608332000/3007504.712179333=0.998806617382; a=201.073800000−0.998806617382·200.802733333=0.510701158291; SSE=Σ[y−(0.510701158291+0.998806617382x)]²=82.163057187412; s_res=√(82.163057187412/148).
4. **Resultado:** **n=150; a=0.510701158 ppb; b=0.998806617382; s_res=0.745087775 ppb; ν_res=148**. X̄_curva=200.802733333 ppb no es X̄_span=400.761333333 ppb. En t₀=400 la respuesta ajustada es a+b·400=400.033348111 ppb, no una corrección que ya se haya aplicado al analizador.
5. **Excel:** crear matrices con `VSTACK` (o copiar las columnas en ese orden en una tabla auxiliar):

```excel
X_all = VSTACK(H1!D41:D50,H1!F41:F50,H1!H41:H50,H1!J41:J50,H1!L41:L50,H1!D78:D87,H1!F78:F87,H1!H78:H87,H1!J78:J87,H1!L78:L87,H1!D115:D124,H1!F115:F124,H1!H115:H124,H1!J115:J124,H1!L115:L124)
Y_all = VSTACK(H1!E41:E50,H1!G41:G50,H1!I41:I50,H1!K41:K50,H1!M41:M50,H1!E78:E87,H1!G78:G87,H1!I78:I87,H1!K78:K87,H1!M78:M87,H1!E115:E124,H1!G115:G124,H1!I115:I124,H1!K115:K124,H1!M115:M124)
=COUNT(X_all)
=AVERAGE(X_all)
=AVERAGE(Y_all)
=DEVSQ(X_all)
=SUMPRODUCT(X_all-AVERAGE(X_all),Y_all-AVERAGE(Y_all))
=SLOPE(Y_all,X_all)
=INTERCEPT(Y_all,X_all)
=STEYX(Y_all,X_all)
```

Los tres últimos resultados se denominan `b_fit`, `a_fit`, `s_fit`; `Sxx=DEVSQ(X_all)`. Las expresiones `X_all = ...` son definiciones de nombre, no sintaxis para escribir igualdad en una celda; reemplazar H1 por su nombre completo entre comillas simples. `nivel_all` puede generarse con `=100*INT(MOD(SEQUENCE(150,1,0,1),50)/10)` o en columna auxiliar. Para SSE: `=SUMPRODUCT((Y_all-a_fit-b_fit*X_all)^2)`. Si se usan nombres de matrices dinámicas en vez de rangos físicos, para medias por nivel se da en B.4 la alternativa `FILTER` a `AVERAGEIFS`.

### B.2 Incertidumbres de parámetros y correlación

1. **Entradas:** los 150 pares y resultados B.1: s=0.745087774565 ppb, Sxx=3007504.712179333 ppb², Σx²=9055765.369300 ppb², n=150, X̄_curva=200.802733333 ppb.
2. **Fórmula:** u(b)=s/√Sxx; u(a)=s√[Σx²/(nSxx)]; r=−X̄_curva√n/√Σx²; cov(a,b)=r·u(a)·u(b). Al centrar x'=x−X̄_curva: Σx'=0, r'=0, u(a')=s/√n; la pendiente no cambia.
3. **Sustitución:** u(b)=0.745087774565/√3007504.712179333; u(a)=0.745087774565√[9055765.369300/(150·3007504.712179333)]; r=−200.802733333√150/√9055765.369300; cov=−0.817245746435·0.105565310779·0.000429639576; u(a')=0.745087774565/√150.
4. **Resultado:** **u(a)=0.105565310779 ppb; u(b)=0.000429639576; r=−0.817245746435**; cov(a,b)=−0.000037066210 ppb; u(a')=0.060836162042 ppb y r'=0.000000. La pendiente y su incertidumbre son adimensionales.
5. **Excel:** `=s_fit/SQRT(DEVSQ(X_all))` → ub_fit; `=s_fit*SQRT(SUMSQ(X_all)/(COUNT(X_all)*DEVSQ(X_all)))` → ua_fit; `=-AVERAGE(X_all)*SQRT(COUNT(X_all))/SQRT(SUMSQ(X_all))` → rho_ab; `=rho_ab*ua_fit*ub_fit` → cov_ab; `=s_fit/SQRT(COUNT(X_all))` para el intercepto centrado.

### B.3 GUM H.3: respuesta ajustada en t₀ y comprobación de covarianza

1. **Entradas:** `H5!T11=400.000 ppb` → t0; n=150, X̄_curva=200.802733333 ppb, Sxx=3007504.712179333 ppb²; s=0.745087774565 ppb, u(a)=0.105565310779 ppb, u(b)=0.000429639576, r=−0.817245746435 de B.1–B.2.
2. **Fórmula:** u_G=s√[1/n+(t₀−X̄_curva)²/Sxx]; u_G,cov=√[u(a)²+t₀²u(b)²+2t₀r·u(a)·u(b)]; Δ=|u_G−u_G,cov|. Con parametrización centrada r'=0 y u_G²=u(a')²+(t₀−X̄_curva)²u(b)².
3. **Sustitución:** u_G=0.745087774565√[1/150+(400.000−200.802733333)²/3007504.712179333]; u_G,cov=√[0.105565310779²+400.000²·0.000429639576²+2·400.000·(−0.817245746435)·0.105565310779·0.000429639576]. El término cruzado es **−0.029652967783 ppb²** y no se omite. Centrada: √[0.060836162042²+(400.000−200.802733333)²·0.000429639576²].
4. **Resultado:** ambas formas dan **u_c[y(400)] = u_G = 0.105002349959 ppb**, ν=148. En la ejecución con precisión completa **Δ=5.551115·10⁻¹⁷ ppb < 10⁻⁹**; la forma centrada da el mismo resultado. El valor mostrado a doce decimales no debe usarse para juzgar el umbral de 10⁻⁹ con aritmética previamente redondeada.
5. **Excel:** `=s_fit*SQRT(1/COUNT(X_all)+(t0-AVERAGE(X_all))^2/DEVSQ(X_all))` → u_G; `=SQRT(ua_fit^2+t0^2*ub_fit^2+2*t0*rho_ab*ua_fit*ub_fit)` → u_G_cov; `=ABS(u_G-u_G_cov)<1E-9` debe dar TRUE. La forma centrada usa `=SQRT((s_fit/SQRT(COUNT(X_all)))^2+(t0-AVERAGE(X_all))^2*ub_fit^2)`.

### B.4 Falta de ajuste: residuos de nivel y término rectangular

1. **Entradas:** pares de A.1, X_all/Y_all/nivel_all de B.1 (30 pares por cada nominal), a=0.510701158291 ppb, b=0.998806617382; t₀=400.000 ppb. Medias obtenidas de los rangos D:E, F:G, H:I, J:K y L:M de los tres días, sin cambiar la recta global.
2. **Fórmula:** X̄_c=Σ_c x/30; ȳ_c=Σ_c y/30; r_c=ȳ_c−(a+bX̄_c); r_c,rel=100r_c/X̄_c para c>0. r_max=max_c>0|r_c,rel|; u_l=(r_max/100)t₀/√3. En c=0 se omite la división.
3. **Sustitución y resultados por nivel:** cada residuo es la respuesta media de la tabla menos **(0.510701158291+0.998806617382·X̄_c)**. Para el porcentaje se multiplica el residuo por 100 y se divide por el X̄_c de su propia fila:

| Nominal, ppb | n_c | X̄_c, ppb | ȳ_c, ppb | r_c, ppb | 100·r_c/X̄_c, % |
|---:|---:|---:|---:|---:|---:|
| 0 | 30 | 0.000000000 | 0.701033333 | +0.190332175 | No se define; excluido de r_max |
| 100 | 30 | 101.218333333 | 101.260333333 | −0.347908959 | −0.343721288 |
| 200 | 30 | 201.104333333 | 201.544666667 | +0.169626591 | +0.084347556 |
| 300 | 30 | 300.929666667 | 301.010000000 | −0.071243591 | −0.023674499 |
| 400 | 30 | 400.761333333 | 400.852966667 | +0.059193784 | +0.014770333 |

Ejemplo limitante: r_100=101.260333333−(0.510701158291+0.998806617382·101.218333333)=−0.347908958659 ppb; r_100,rel=100·(−0.347908958659)/101.218333333=−0.343721287638 %. Así r_max=max(0.343721287638,0.084347556342,0.023674499188,0.014770333193)=0.343721287638 %; u_l=(0.343721287638/100)·400.000/√3.

4. **Resultado:** **r_max=0.343721287638 %**, nivel nominal 100; **u_l=0.793790311777 ppb**, rectangular; ν_l=∞ bajo S5. Cero: r_0=+0.190332175 ppb, no porcentaje. **Desviación declarada:** cinco niveles, no los al menos seis incluido cero descritos para Anexo A; diez repeticiones por día/nivel sí superan cinco, pero no reparan el nivel faltante. Las referencias positivas tampoco son exactamente constantes dentro del grupo. Resultado adaptado de falta de ajuste, no ensayo EN conforme; confirmar requisitos directamente en EN 14625 antes de la aprobación.
5. **Excel:** si X_all/Y_all/nivel_all son rangos físicos, `=AVERAGEIFS(X_all,nivel_all,nivel_c)` y `=AVERAGEIFS(Y_all,nivel_all,nivel_c)` → Xmean_c/Ymean_c. Si son matrices de VSTACK, usar `=AVERAGE(FILTER(X_all,nivel_all=nivel_c))` y análoga para Y_all. `nivel_c` es el nominal de la fila. Luego `=Ymean_c-(a_fit+b_fit*Xmean_c)` → residual_c; `=IF(nivel_c=0,"",100*residual_c/Xmean_c)` → residual_pct_c. Con `residual_pct_pos` como rango/matriz de las **cuatro** filas positivas: `=MAX(ABS(residual_pct_pos))` → rmax; `=(rmax/100)*t0/SQRT(3)` → ul. Esta tabla se crea en copia controlada; no se atribuye a celdas inexistentes del original.

### B.5 Selección del término de curva y presupuesto de sensibilidad B

1. **Entradas:** u_G=0.105002349959 ppb (ν=148), u_l=0.793790311777 ppb (ν=∞ bajo S5), u_ref=1.264515243048 ppb y u_q=0.002886751346 ppb (ambas ν=∞). Proceden de B.3–B.4 y A.4–A.5, con los mismos datos de origen.
2. **Fórmula:** u_curva=max(u_G,u_l); u_c,B=√[u_curva²+u_ref²+u_q²]. Si gana u_G: ν_eff,B=u_c,B⁴/[u_G⁴/(n−2)], truncando para la t. Si gana u_l: todos los términos retenidos tienen ν=∞ bajo S5, por lo que se usa el límite normal k_B=Φ⁻¹(0.975), **no INT(∞)**. U_B=k_B·u_c,B.
3. **Sustitución:** u_curva=max(0.105002349959,0.793790311777)=0.793790311777; u_c,B=√[0.793790311777²+1.264515243048²+0.002886751346²]=1.493020492928; el denominador de Welch es 0 por S5; ν_eff,B=∞; k_B=1.959963984540; U_B=1.959963984540·1.493020492928=2.926266394320.
4. **Resultado:** **B entra con u_l**, nunca u_l+u_G ni √(u_l²+u_G²); **u_c,B=1.493020493 ppb; ν_eff,B=∞; k_B=1.959963985; U_B≈2.9 nmol/mol**. Es cobertura **aproximada** del esquema de curva media; una combinación normal/rectangular no es exactamente normal. No se suman u(b̂), s_r o s_d: u_ref ya está aparte y los mismos residuos sustentan la curva. **Se adopta A** para el mensurando individual y B queda como sensibilidad; el máximo y su interpretación requieren aprobación. Una aplicación futura de curva a lecturas nuevas deberá añadir/modelar la predicción individual o por día e inversión, según el mensurando, sin duplicar efectos.
5. **Excel:** `=MAX(u_G,ul)` → ucurva; `=SQRT(ucurva^2+uref^2+uq^2)` → uc_B. En este caso `=NORM.S.INV(0.975)` → k_B; `=k_B*uc_B` → U_B. Si gana GUM, sustituir k_B por `=T.INV.2T(0.05,INT(uc_B^4/(u_G^4/(COUNT(X_all)-2))))`. La bifurcación evita intentar evaluar una t con grados infinitos.

### B.6 Validación independiente de la implementación

1. **Entradas:** se ejecutaron las mismas funciones OLS, covarianza y residuos sobre los **24 pares** del conjunto sintético de validación del curso. No son celdas del libro O3. Para que esta comprobación sea autocontenida, los vectores originales se transcriben aquí; cada bloque sigue nominales 0/20/40/70/100/140/180/0 (ceros previo y posterior):

| Ciclo | I_ref, ppb | I_UUT, ppb |
|---:|---|---|
| 1 | −0.270; 19.730; 39.630; 70.260; 99.790; 139.220; 179.580; −0.670 | 0.560; 20.440; 40.270; 69.990; 99.680; 139.200; 178.080; 0.530 |
| 2 | −0.190; 19.750; 39.760; 69.610; 100.150; 140.400; 179.850; −0.340 | 0.300; 20.090; 39.810; 70.410; 99.680; 139.890; 179.290; 0.470 |
| 3 | −0.510; 19.470; 39.980; 69.500; 99.580; 139.860; 180.360; 0.070 | 1.020; 20.570; 41.120; 70.300; 100.310; 139.880; 179.260; 0.390 |

2. **Fórmula:** X=(I_ref+0.400)/1.003; Y=I_UUT; aplicar B.1–B.4 con n=24 y t₀=120.000 ppb. Agrupar nominales positivos de tres en tres y los seis ceros juntos, sin dividir estos por X̄_0 aunque sea ligeramente distinto de cero.
3. **Sustitución:** primera referencia X=(−0.270+0.400)/1.003=0.129611167 ppb; X̄=68.717597208 ppb, Sxx=92954.909312442 ppb², a=0.552140957847 ppb, b=0.993370380833, s=√(4.519227500365/22)=0.453232205205 ppb. u_G[120]=0.453232205205√[1/24+(120.000−68.717597208)²/92954.909312442]. En nominal 70: r_70=70.233333333−(0.552140957847+0.993370380833·69.980059821)=0.165073700834 ppb; r_max=100·0.165073700834/69.980059821=0.235886767256 %; u_l=(0.235886767256/100)·120.000/√3.
4. **Resultado:** **u_G[120]=0.119878603577 ≈0.120 ppb; u_l=0.163427146288 ≈0.163 ppb**. u(a)=0.137820344720 ppb, u(b)=0.001486567371, r=−0.741206517929. La forma con covarianza reproduce u_G con Δ=5.551115·10⁻¹⁷ ppb. La implementación reproduce los valores objetivo; esta validación aritmética no prueba los supuestos del equipo ni conformidad EN del conjunto sintético (tres positivos por nivel).
5. **Excel:** copiar esos 24 pares a rangos auxiliares de validación `Iref_val/Y_val`, crear `X_val=(Iref_val+0.4)/1.003` y sus nominales; `=STEYX(Y_val,X_val)*SQRT(1/COUNT(X_val)+(120-AVERAGE(X_val))^2/DEVSQ(X_val))` → 0.119878604. Aplicar las fórmulas B.2/B.4 a X_val/Y_val; `=(0.235886767256/100)*120/SQRT(3)` → 0.163427146 (el máximo se obtiene de los residuos, no se introduce como dato operativo).

### C. Registro de discrepancias y pendientes

| Id | Resolución para O3 |
|---|---|
| D1 | Resuelto: solo L41:M50, L78:M87 y L115:M124 para 30 pares de span; no M41:M124 continuo. |
| D2 | Resuelto: 0/100/200/300/400, cinco niveles × tres curvas × diez pares = 150. 80 es QC ajeno. Falta un sexto nivel para el diseño EN descrito. |
| D3 | Resuelto: ν_eff sin redondear 12.961102418 <13; truncar a 12 y k=2.178812830, no t(13). |
| D4, D5 | No aplican: corresponden a NO2 y CO; no se modifican otros planes. |
| D6 | Identificación resuelta: aire T14, gas T15 en H5; T16 resolución y T17 k. No hay Q_g/Q_a medidos en estas celdas. Excluidos bajo S2; diagrama pendiente. |
| D7 | No aplica al O3: no hay convertidor NO/NOx ni η que propagar. |
| D8 | Resuelto en el modelo declarado: no sumar s_E a s_r, no sumar u_ref dos veces; s_d²+s_m²/3 solo para predicción de día nuevo. Dependencia de sus estimadores y ν aproximados, explicitada en A.8. Validación experimental pendiente. |
| D9 | Resuelto: A adoptada para lectura individual; B con max(u_G,u_l) cuantificada como sensibilidad de curva media, sin suma de repetibilidad/variación/sesgo. Aprobación del método B pendiente. |
| D10 | Resuelto aritméticamente: U_fot/k_cert una vez. H79/J79 ya estándar; T101 debe dividir el porcentaje estándar por 100, no 200. Certificado que confirme S1 pendiente. |

**Cierre documental PENDIENTE:** certificado real (k, intervalo, trazabilidad y vigencia); diagrama del fotómetro/salida; independencia, integración y estabilización de las lecturas; validez de temperaturas; representatividad de tres días y revisión del modelo predictivo; aprobación de la regla del máximo y diseño de un ensayo de al menos seis niveles para uso EN. Las influencias y la deriva de campo siguen fuera: no se les asigna cero por falta de datos.

---

## 6. Hoja de ruta

| # | Paso | Criterio de "terminado" |
|---:|---|---|
| 1 | Conciliar registros: fechas (`H6!B10`), analistas de H4 y temperatura aplicable | Hoja de conciliación firmada y discrepancias resueltas o declaradas |
| 2 | Confirmar certificado del fotómetro y diagrama del 6103 | U(C), unidades, **k_cert**, vigencia e intervalo que cubra X̄_span=400,761333 confirmados; trazabilidad y punto de asignación documentados. S1 y S2 cerrados; no aplicar otra división por k |
| 3 | Aprobar el mensurando (etapa 1 y etapa 2) | Ficha con especie, unidad, punto, promedio y fronteras |
| 4 | Corregir copia de H5 y conciliar §5 con §5bis | Reproduce A: u_c=1,891877804, ν_eff=12,961102418 → 12, k=2,178812830, U=4,122047632 → 4,1 nmol/mol; confirma regla de truncamiento antes de redondear y una sola división U/k; revisión independiente y registro D1/D3/D6/D8/D10 |
| 5 | Corregir H4 y las conclusiones de H6 | La prueba t de QC informa diferencia significativa; el texto no afirma reproducibilidad no demostrada |
| 6 | Presupuesto por los niveles reales 0, 100, 200, 300, 400; tratar QC=80 en estudio separado | D2 resuelta: 150 pares, cinco niveles de H1, sin inventar un sexto. u_c y U por nivel, cero en unidades absolutas; u(c) validada con residuos y certificado pertinente |
| 7 | Estudio de precisión intermedia real | ≥ 9 ocasiones independientes (día/analista; p. ej., Analista 1 y 2 en ≥ 5 días distintos cada uno) a span y QC. ANOVA con ν(s_d) = ocasiones − 1 ≥ 8 |
| 8 | Deriva e influencias de campo | Historial de cero/span, T/P de celda y ensayo de línea; cada fuente cuantificada o excluida con justificación |
| 9 | Regla de decisión | Procedimiento con aceptación que considere U (bandas de guarda o regla simple documentada) |
| 10 | Validación y mantenimiento | Comparación independiente compatible con U; disparadores de revisión (cambio de certificado, rango, mantenimiento) |
| 11 | Validar cálculo de curva con los 24 pares de comprobación de §5bis B.6 (dataset de SOL_M5) | Validación aritmética ejecutada: u_G[120]=0,119878604 y u_l=0,163427146 nmol/mol, r_max=0,235886767 %; un segundo analista reproduce, incluidas ambas formas de covarianza con diferencia <10⁻⁹ |
| 12 | Validar y aprobar el uso de curva y la frontera de cada variante | Reproduce B.1–B.5 con 150 pares; u_G[400]=0,105002350, r_max=0,343721288 %, u_l=0,793790312; B entra con u_l y queda sensibilidad (U_B=2,926266394). Regla del máximo aprobada o sustituida justificadamente; no presentar B como predicción individual ni sumar A+B (D8/D9) |
| 13 | Resolver desviación del diseño EN y limitaciones estadísticas | Al menos seis niveles incluido cero y cinco repeticiones por nivel según diseño confirmado en la edición aplicable; ensayo nuevo sin atribuir nivel 80 a H1. Evaluar heterocedasticidad/agrupación por día y cobertura predictiva de A con más días; no cerrar los supuestos por validar solo la aritmética |

---

## 7. Ejercicio de capacitación (datos anonimizados: "Analizador A", "Referencia R", Día 1–3)

1. **(15 min) Mensurando.** Redactar las definiciones de la etapa 1 y la etapa 2, y explicar por qué no comparten presupuesto.
2. **(20 min) Fotómetro.** A partir de la fórmula `H5!F79`, obtener U_fot(80)=0,989536, U_fot(400)=2,524000 y U_fot(400,761333)=2,529030 nmol/mol. Demostrar la doble división J79/T13 → T101. **Criterio de logro:** aplica una sola U/k, u_ref=1,264515 nmol/mol a la media real y marca k_cert como SUPUESTO pendiente de certificado.
3. **(25 min) ANOVA.** Con los 30 pares de span, obtener s_r=0,443561, s_E=0,563032, s_m=1,166774 y s_d=1,153109 nmol/mol. **Criterio de logro:** usa los tres bloques correctos, conserva M78=400,219 y el signo del error; no suma s_E como otra repetibilidad y explica cuándo truncar s_d² a cero.
4. **(20 min) Presupuesto y k.** Reproducir §5: u_c=1,891878, ν_eff=12,961102, ⌊ν_eff⌋=12, k=2,178813 y U=4,122048 → 4,1 nmol/mol. **Criterio de logro:** no usa 13 a partir de 13,0 redondeado; explica por qué s_d² y s_m²/3 responden a día nuevo y media de caracterización, y por qué la cobertura es aproximada.
5. **(15 min) Pruebas t.** Recalcular t para QC (−6,10) y explicar por qué el libro concluyó "sin diferencia".
6. **(10 min) Discusión.** ¿Qué pasa con U si el certificado del fotómetro baja a la mitad? ¿Y con 10 días de datos? **Criterio de logro:** distingue reducir la incertidumbre de estimación de la media y reducir la variación física de un día nuevo; no divide todo U por √n.
7. **(20 min) Auditar la memoria A.1–A.9.** Reconstruir X̄_span, errores, u(b̂), porcentajes de varianza y resultado con fórmulas Excel. **Criterio de logro:** cuadra §5 al último dígito, justifica corrección cero sin añadir b̂², reconoce aire=T14/gas=T15 de H5 y su exclusión condicional, y documenta cualquier PENDIENTE.
8. **(30 min) Curva GUM H.3, B.1–B.3.** Ajustar los 150 pares, calcular a, b, s_res, u(a), u(b), r y u_G[400] en formas centrada y con covarianza. **Criterio de logro:** u(a)=0,105565311 nmol/mol, u(b)=0,000429639576, r=−0,817245746 y u_G=0,105002350 nmol/mol; diferencia entre formas <10⁻⁹ con precisión completa; no confunde recta media con lectura individual ni invierte la curva sin nuevo modelo.
9. **(20 min) Falta de ajuste y elección, B.4–B.5.** Construir las cinco medias de nivel, residuos y r_max; calcular u_l y la sensibilidad B. **Criterio de logro:** r_max=0,343721288 % en 100, u_l=0,793790312 nmol/mol, máximo(u_G,u_l)=u_l, u_c,B=1,493020493 y U_B=2,926266394 nmol/mol. Cero solo absoluto; declara el sexto nivel faltante y no suma u_l+u_G, ni A+B; mantiene A para el mensurando individual.
10. **(15 min) Validar implementación, B.6.** Repetir ambas rutas con los 24 pares transcritos de validación, X=(I_ref+0,4)/1,003 y t₀=120. **Criterio de logro:** reproduce u_G=0,119878604, r_max=0,235886767 % y u_l=0,163427146 nmol/mol; no interpreta esta coincidencia aritmética como demostración de conformidad EN o de independencia de las lecturas O3.

**Criterio de logro global:** reproduce la memoria y ambos métodos de curva, identifica las fuentes ajenas al O3 y el doble conteo, distingue variantes A/B y sus alcances, y no presenta U de banco ni U de la curva media como U de campo. Los ejercicios de curva no autorizan aprobar datos pendientes de certificado o condiciones de ensayo.
