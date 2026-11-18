# Verificación de SO2 y CO contra EN 14212:2012 y EN 14626:2012

**Fecha:** 2026-10-21
**Alcance:** `plan_incertidumbre_SO2.md`, `plan_incertidumbre_CO.md`, `estudio_precision_intermedia.md` (auditoría de las ediciones previas y resolución de los "verificar") e `informe_pendientes.md` (solo lo referente a SO2/CO y a EN 14212/14626). `propuesta_diseno_experimental.md` no se ha tocado.
**Fuentes:** `BS EN 14212:2012` (SO2, fluorescencia UV) y `BS EN 14626:2012` (CO, NDIR), PDF en `docs_add/` y texto extraído revisado con `pdftotext`. Para EN 14625 y EN 14211 (solo para las citas de §5.3 del estudio) se usaron los PDF del repositorio.

**Convenciones de cita.** "p." es el número de página impreso al pie de la norma. En ambas normas coincide con el índice del PDF menos 2. Los números de tabla y de cláusula son los de la norma. La paráfrasis sustituye a cualquier párrafo literal. Las unidades de los coeficientes de temperatura se escriben en la norma como nmol/mol/°C (EN 14212, Tabla 1) o µmol/mol/K (EN 14626, Tabla 1); para diferencias de temperatura son equivalentes.

**Cambios aplicados en esta tarea** (todos los demás textos de los planes permanecen igual):
- Plan SO2, líneas 53, 73, 85, 102 y 106: cita de interferentes (§7.3 y §5.2), páginas de Annex E (pp. 56–60), fuente del criterio de cero y aclaración de que 400 nmol/mol no es el límite horario.
- Plan CO, líneas 49, 80, 81, 89 y 91: página de §5.2 (p. 11), fuente de la separación r_z / r_max, aclaración de que c_t = 40 µmol/mol no es el límite de 8 h, página de §8.5.3 (p. 30), páginas de Annex E (pp. 56–60) y de Annex F (pp. 75–82).
- Estudio, línea 435: página de §8.4.8 (p. 24).
- Informe pendientes, líneas 52 (A06), 80 (C09) y 164 (estructura EN): verificación resuelta con cláusulas.
- Pendientes que no son de norma y se dejan abiertos: arquitectura y eficiencia del kicker del APSA-370 y de la compensación del APMA-370 (manual del fabricante), e ISO 5725-2 (no hay PDF en el repositorio).

---

## (a) Auditoría de afirmaciones

Origen: **previa** = edición del agente anterior, **pre** = texto preexistente en el ámbito de la verificación, **nueva** = añadido en esta tarea.
Resultado: **Confirmada** (el dato y la cita son correctos), **Corregida** (el dato era correcto pero la cita, la página o la fuente eran incorrectas, o el dato estaba mal), **No está en la norma** (criterio local, regulatorio o dato del libro, no normativo).

### A1. Plan SO2 (`plan_incertidumbre_SO2.md`)

| # | Origen | Afirmación original (resumen) | Resultado | Cita en la norma / corrección |
|---|---|---|---|---|
| E-01 | previa | §2.2: coeficientes de interferencia "no se citan aquí, verificar en EN 14212". Después: EN 14212 identifica vapor de agua, aromáticos y NO en §5.2 | Corregida | EN 14212 §5.2 (p. 12) solo trata el depurador de hidrocarburos aromáticos. Vapor de agua, aromáticos y NO se citan en §7.3 (p. 15), donde el filtro óptico reduce esas interferencias. Corregido. |
| E-02 | previa | Trampas selectivas que no retienen SO2; depurador de H2S si hay altas concentraciones | Confirmada | EN 14212 §7.2 (p. 15) |
| E-03 | previa | §8.4.11: H2O 19 mmol/mol (≤10 nmol/mol), H2S 200 (≤5), NH3 200 (≤5), NO 500 (≤5), NO2 200 (≤5), m-xileno 1 µmol/mol (≤10 nmol/mol); mezcla con U ≤5 %; corrección por dilución | Confirmada | §8.4.11 (pp. 27–28; U ≤5 % y dilución en p. 27); Tabla 1 (pp. 17–18, en cero y c_t) |
| E-04 | previa | §3 (control del solapamiento): Annex E.2–E.4 (pp. 59–61) enumera las componentes, combina en cuadratura y usa k=2 | Corregida | Annex E.2 empieza en p. 56; Tabla E.2 en p. 59; E.3 (suma cuadrática) y E.4 (k = 2) en p. 60. Rango correcto: pp. 56–60. Contenido confirmado. |
| E-05 | previa | §3 (alcance normativo): falta de ajuste con ≥6 niveles incluido cero, 0–95 %, secuencia 80/40/0/60/20/95 %, ≥5 mediciones por nivel, ≥4 tiempos de respuesta, incertidumbre de diluciones <1,5 % | Confirmada | §8.4.6 (p. 24); Annex A.1 (p. 49) |
| E-06 | previa | Annex A.1–A.2 (pp. 49–50): ajuste de la recta y residuos promedio por nivel | Confirmada | Annex A.1 (p. 49) y A.2 (pp. 49–50) |
| E-07 | previa | El cero se informa en valor absoluto y no como porcentaje (cita: Annex A) | Corregida | El criterio absoluto del cero está en Tabla 1, p. 17 (residuo de cero r_z ≤5,0 nmol/mol), y el r_max se refiere a niveles superiores a cero (Tabla 1, 3a). El texto del Annex A no lo dice; la cita se cambia a Tabla 1. |
| E-08 | previa | u_l,lh = r_max·l_h/(100√3) (Annex E.3.2, E.11, p. 62) | Confirmada | E.11 (p. 62) |
| E-09 | previa | "Sustituirlo por 400 nmol/mol solo procede si ese es el límite del alcance" | Corregida | La norma no da el valor numérico del límite horario (remite a la Directiva 2008/50/CE). El 400 nmol/mol del plan no es el límite horario. Con el factor de conversión de la norma (§10: 1 µg/m³ = 0,376 nmol/mol), 350 µg/m³ equivalen a ≈132 nmol/mol; valor a confirmar en la Directiva. Impacto pendiente (sección c). |
| E-10 | previa | §2.6: repetibilidad ≤1,0 nmol/mol en cero y ≤3,0 nmol/mol en c_t (§8.4.5, pp. 23–24) | Confirmada | §8.4.5 (20 medidas, pp. 23–24); Tabla 1 (p. 17) |
| E-11 | previa | §2.6: r_max ≤4,0 % y residuo de cero ≤5,0 nmol/mol (§8.4.6, p. 24; Tabla 1, pp. 17–18) | Confirmada | §8.4.6 (p. 24); Tabla 1 (p. 17, 3a y 3b) |
| E-12 | previa | §2.6: b_gp ≤2,0 nmol/mol/kPa; b_gt ≤1,0; b_st ≤1,0; b_V ≤0,3 (Tabla 1; §§8.4.7–8.4.10, pp. 24–26) | Confirmada | Tabla 1 (p. 17); §8.4.7 (pp. 24–25); §8.4.8 (p. 25); §8.4.9 (pp. 25–26); §8.4.10 (p. 26) |
| E-13 | previa | §2.6: promediación ≤7 %; interferentes y diferencia de puerto en §§8.4.11–8.4.13 (pp. 27–29) | Confirmada | Tabla 1 (items 9 y 18, p. 18); §§8.4.11–8.4.13 (pp. 27–29) |
| E-14 | previa | §2.6: deriva de 12 h, cero ≤2,0 y span ≤6,0 nmol/mol; subida/bajada ≤180 s y diferencia ≤10 s (§§8.4.3–8.4.4, pp. 21–23) | Confirmada | Tabla 1 (pp. 17–18); §8.4.3 (p. 21); §8.4.4 (p. 23) |
| E-15 | previa | §2.6: condiciones de laboratorio 20–23 °C con ±2 °C; no es un rango general 20–30 °C | Confirmada | Tabla 2 (p. 20). El valor de 30 °C aparece solo en el ensayo de §8.4.9. |
| E-16 | previa | §2.6: 40 CFR 50 App. A-1, 40 CFR 53 y 40 CFR 58 App. A, "solo si el alcance regulatorio lo requiere" | No está en la norma | Referencias regulatorias fuera de EN 14212. El plan ya advierte que no se infiere conformidad EN. |
| E-17 | previa | §2.6: Annex E.2–E.4 (pp. 59–61): componentes de laboratorio, RSS, k=2 | Corregida | Rango correcto: pp. 56–60. Componentes confirmadas en Tabla E.2 (p. 59) y Tabla E.3 (u_cg, p. 59). |
| E-18 | previa | "La regla max(u_G,u_l) y la exclusión de componentes no proceden de EN" | Confirmada | Annex E combina componentes en cuadratura (E.3, p. 60); no contiene regla max. |
| E-19 | previa | Tabla de acciones, fila 6: ensayo EN de falta de ajuste (6 niveles, secuencia, ≥5, ≥4, <1,5 %) | Confirmada | §8.4.6 (p. 24) |
| E-20 | previa | Tabla de acciones, fila 11: EN combina los componentes en RSS y usa k=2 | Confirmada | E.3 (p. 60) y E.4 (p. 60) |
| E-21 | previa | Tabla de aplicabilidad: "EN 14212 verificada: §8.4.6 y Annex A; Annex E" | Confirmada | §8.4.6 (p. 24); Annex A (pp. 49–50); Annex E (pp. 56–60) |
| E-22 | previa | Desviación del diseño EN 14212: ≥6 niveles, 0–95 %, secuencia, ≥5 mediciones, ≥4 tiempos, <1,5 %; r_max ≤4,0 % y residuo de cero ≤5,0 nmol/mol | Confirmada | §8.4.6 (p. 24); Tabla 1 (pp. 17–18) |

### A2. Plan CO (`plan_incertidumbre_CO.md`)

| # | Origen | Afirmación original (resumen) | Resultado | Cita en la norma / corrección |
|---|---|---|---|---|
| C-01 | previa | §2.2: EN 14626 §5.2 y §7.2, "pp. 12 y 14" | Corregida | §5.2 está en p. 11; §7.2 en p. 14. Corregido. |
| C-02 | previa | EN 14626 identifica el vapor de agua como interferente principal y trata CO2 e hidrocarburos (§7.2, p. 14) | Confirmada | §7.2.2–7.2.4 (p. 14) |
| C-03 | previa | Interferentes en cero y c_t: H2O 19 mmol/mol (≤1,0 µmol/mol), CO2 500 µmol/mol (≤0,5), NO 1 µmol/mol (≤0,5), N2O 50 nmol/mol (≤0,5); corrección de dilución (§8.4.11, p. 26; Tabla 1, pp. 16–17) | Confirmada | Tabla 1 (items 8a–8d, p. 17); §8.4.11 (p. 26) |
| C-04 | previa | §8.4.6 (p. 23): ≥6 niveles incl. cero, 0–95 %, secuencia 80/40/0/60/20/95 %, ≥5 mediciones por nivel, ≥4 tiempos de respuesta, <1,5 % | Confirmada | §8.4.6 (p. 23) |
| C-05 | previa | Annex A.1–A.2 (pp. 48–49) "separa residuo de cero r_z del máximo relativo r_max" | Corregida | Annex A (pp. 48–49) incluye el cero en la recta y en los residuos. La separación r_z / r_max la fija Tabla 1 (3a y 3b, p. 16). |
| C-06 | previa | Tabla 1: r_max ≤4,0 % y r_z ≤0,50 µmol/mol (pp. 16–17) | Confirmada | Tabla 1 (p. 16) |
| C-07 | previa | E.11 (p. 62): u_l con r_max, límite de 8 h y divisor √3 | Confirmada | E.11 (p. 62), u_l = r_max·l_8h/(100√3) |
| C-08 | previa | "Aquí se usa c_t = 40 µmol/mol" para el cálculo de u_l | Corregida (texto); impacto pendiente | En E.11 entra l_8h (límite de 8 h), no c_t. La norma no da su valor numérico (remite a la Directiva 2008/50/CE). Con el factor de §10 (1 mg/m³ = 0,86 µmol/mol), 10 mg/m³ equivalen a ≈8,6 µmol/mol; valor a confirmar. Impacto pendiente (sección c). |
| C-09 | previa | Annex E.2, Tabla E.2, pp. 59–60; cuadratura (E.3); k=2 (E.4, p. 60) | Corregida (páginas) | Rango correcto: pp. 56–60 (E.2 desde p. 56; Tabla E.2, p. 59; E.3, p. 59; E.4, p. 60). Contenido confirmado. |
| C-10 | previa | Regla max y no sumar términos: decisiones locales, no prescripciones de EN 14626 | Confirmada | La norma no contiene esa regla (Annex E). |
| C-11 | previa | §8.4.5 (p. 22): s_r,z ≤0,3 µmol/mol y s_r ≤0,4 µmol/mol con 20 mediciones por nivel | Confirmada | §8.4.5 (p. 22); Tabla 1 (p. 16) |
| C-12 | previa | Influencias: b_gp ≤0,70 µmol/mol/kPa; b_gt ≤0,30; b_st ≤0,30; b_V ≤0,30 (Tabla 1, pp. 16–17; §§8.4.7–8.4.10) | Confirmada | Tabla 1 (pp. 16–17); §8.4.7 (p. 23); §8.4.8 (p. 24); §8.4.9 (pp. 24–25); §8.4.10 (pp. 25–26). La norma escribe K; equivalente para diferencias. |
| C-13 | previa | Otros criterios: promediación ≤7 %; reproducibilidad de campo ≤5 %; deriva 12 h 0,10/0,60; largo plazo 0,50 y 5 %; subida/bajada ≤180 s, diferencia ≤10 s; puertos ≤1 %; disponibilidad >90 %; 3 meses (no menos de 2 semanas) | Confirmada | Tabla 1 (pp. 16–17) |
| C-14 | previa | Tabla 2 (p. 19): 20–23 °C con ±2 °C | Confirmada | Tabla 2 (p. 19) |
| C-15 | previa | §8.4.2.3 (p. 19): incertidumbre expandida del gas de ensayo ≤3 % en laboratorio | Confirmada | §8.4.2.3 (p. 19) |
| C-16 | previa | "≤5 % en campo (§8.5.3, p. 29)" | Corregida | El límite de 5 % está en §8.5.3, p. 30. |
| C-17 | previa | Annex E.2–E.4 (pp. 59–60), con sus componentes de laboratorio | Corregida (páginas) | Rango correcto: pp. 56–60 |
| C-18 | previa | Extensión laboratorio-campo: Tabla E.5/E.28, pp. 70–71 | Confirmada | Tabla E.5 (p. 70); E.5 (pp. 69–70); E.28 (p. 71) |
| C-19 | previa | Annex F, uso de campo a 8 h (pp. 75–79) | Corregida | Annex F ocupa pp. 75–82; Anexo G empieza en p. 83. |
| C-20 | previa | Tabla de acciones, fila 6: ≥6 niveles, secuencia, ≥5, ≥4, <1,5 %; r_max ≤4 %, r_z ≤0,50; gas de ensayo ≤3 % en laboratorio | Confirmada | §8.4.6 (p. 23); Tabla 1 (pp. 16–17); §8.4.2.3 (p. 19) |
| C-21 | previa | Tabla de acciones, fila 11: Annex E combina en cuadratura con k=2; Annex F evalúa campo a 8 h | Confirmada | E.3 y E.4 (pp. 59–60); Annex F (p. 75) |
| C-22 | previa | Interferentes, ítem 6: H2O 19 (≤1,0), CO2 500 (≤0,5), NO 1 (≤0,5), N2O 50 nmol/mol (≤0,5), en cero y c_t, con corrección de dilución | Confirmada | Tabla 1 (pp. 16–17); §8.4.11 (p. 26) |
| C-23 | pre | §2.2: "arquitectura concreta del NDIR, verificar en el manual" (APMA-370) | No está en la norma | La norma describe los tipos de analizador (Annex C, informativo) pero no el APMA-370. Pendiente del manual. |
| C-24 | previa | El cero bruto medio (0,480–0,628 µmol/mol) no es el residuo de regresión r_z ni demuestra incumplimiento EN | No está en la norma | Cálculo propio. Es coherente con Annex A (el residuo se calcula sobre la recta ajustada, no sobre el valor bruto). |
| C-25 | previa | "No establece el rango general 20–30 °C mencionado en el libro" | Confirmada | Tabla 2 (p. 19) fija 20–23 °C. El valor de 30 °C aparece solo en §8.4.8 y §8.4.9 como punto de ensayo. |

### A3. Estudio de precisión intermedia (`estudio_precision_intermedia.md`)

| # | Origen | Afirmación original (resumen) | Resultado | Cita en la norma / corrección |
|---|---|---|---|---|
| S-01 | previa | "Fuentes": se consultaron los PDF de EN 14212 y EN 14626 | Confirmada | Los PDF están en `docs_add/` y se han revisado sus textos en esta tarea. |
| S-02 | previa | §3.14 "independent measurement" en EN 14212/14626 y §3.15 "individual measurement"; EN 14625 §3.15 y §3.16 | Confirmada | EN 14212 y EN 14626 §3.14–3.15 (p. 8). EN 14625 §3.15–3.16 (PDF del repositorio). |
| S-03 | previa | Independencia: ≥4 tiempos de respuesta entre presentaciones | Confirmada | §3.14 (EN 14212/14626) |
| S-04 | previa | EN 14625 §8.4.9 y Tabla 1 nº 6: b_st ≤1,0 nmol/mol/K (O3, referencia) | Confirmada | EN 14625, Tabla 1 nº 6 (PDF). Fuera de SO2/CO; no se re-audita el detalle. |
| S-05 | previa | EN 14211 Tabla 1 nº 6: b_st ≤3,0 nmol/mol/K (NO2, referencia) | Confirmada | EN 14211, Tabla 1 nº 6 (PDF). Fuera de SO2/CO. |
| S-06 | previa | SO2 §5.3: §8.4.9, ecuación (11), pp. 25–26; 0 °C, T_S,0 (Tabla 2) y 30 °C en cámara; T_S,0→extremo→T_S,0; 3 medidas; promedio de T_S,0; se reporta el mayor; b_st ≤1,0 (Tabla 1, pp. 17–18) | Confirmada | §8.4.9 (pp. 25–26; ecuación 11 en p. 26); Tabla 2 (p. 20); Tabla 1 (p. 17) |
| S-07 | previa | SO2 §5.3: §8.4.8, ecuación (10), p. 25; 0 y 30 °C; 70–80 %; 3 medidas; ≥30 min de estabilidad en la entrada; b_gt ≤1,0 nmol/mol/°C | Confirmada | §8.4.8 (p. 25; ecuación 10); Tabla 1 (p. 17) |
| S-08 | previa | CO §5.3: §8.4.9, pp. 24–25; 0 °C, T_S,0 y 30 °C; retornos a T_S,0; 3 medidas a cero y span; promedio de T_S,0; se reporta el mayor; b_st ≤0,30 (Tabla 1, p. 17) | Confirmada | §8.4.9 (pp. 24–25); Tabla 1 (p. 17) |
| S-09 | previa | CO §5.3: "§8.4.8, pp. 23–24" | Corregida | §8.4.8 empieza y termina en p. 24. |
| S-10 | previa | CO §5.3: b_gt ≤0,30 µmol/mol/°C (Tabla 1, p. 16) | Confirmada | Tabla 1 (p. 16) |
| S-11 | previa | EN enumera u_st y u_gt como componentes distintas de la aprobación de tipo | Confirmada | Tabla E.2, nºs 5 y 6 (EN 14212 p. 59; EN 14626 p. 59) |
| S-12 | previa | Las pruebas EN son de aprobación de tipo; una caseta local a 20, 25 y 30 °C no equivale | Confirmada | §8.4.1 (p. 19 EN 14212; p. 18 EN 14626) y E.1.1 (p. 56) |
| S-13 | previa | SO2 desviación del diseño: ≥6 niveles, 0–95 %, secuencia, ≥5 mediciones, ≥4 tiempos, <1,5 %; r_max ≤4,0 % y residuo de cero ≤5,0 nmol/mol | Confirmada | §8.4.6 (p. 24); Tabla 1 (p. 17) |
| S-14 | previa | Aplicabilidad SO2: "EN 14212 verificada: §8.4.6, Annex A y Annex E" | Confirmada | §8.4.6 (p. 24); Annex A (pp. 49–50); Annex E (pp. 56–60) |
| S-15 | previa | Criterio de ν ≥8 entre ocasiones con ≥9 ocasiones independientes | No está en la norma | Criterio estadístico local (plan). |

### A4. Informe de pendientes (`informe_pendientes.md`), verificaciones resueltas en esta tarea

| # | Origen | Afirmación / pendiente (resumen) | Resultado | Cita en la norma / corrección |
|---|---|---|---|---|
| I-01 | nueva | A06: identificar las ediciones aplicables de EN 14212 y EN 14626 | Confirmada | En el repositorio: BS EN 14212:2012 y BS EN 14626:2012. Queda por confirmar que esas ediciones son las exigibles. |
| I-02 | nueva | C09: "verificar en la norma el aplicable a SO2/CO" (seis niveles) | Confirmada | EN 14212 §8.4.6 (p. 24); EN 14626 §8.4.6 (p. 23) |
| I-03 | nueva | Sección de fuentes: "para SO2 y CO se debe verificar la correspondencia con EN 14212/EN 14626" | Confirmada | Correspondencia contrastada en los planes (secciones a y b). Pendiente solo el diseño real del equipo (manual y certificado). |

**Pendientes no resueltos por falta de norma (fuera de alcance):**
- Plan SO2 §2.2 y plan CO §2.2: eficiencia del depurador de hidrocarburos aromáticos y arquitectura del analizador. Requieren manual del fabricante.
- Estudio, línea 215 (Cochran y Grubbs, ISO 5725-2): sin PDF en el repositorio.
- Informe pendientes, vía 2 de temperatura (línea 139): texto genérico para todos los gases, no específico de SO2/CO.

**Recuento de la auditoría (filas A1 a A4):** 65 afirmaciones; 48 confirmadas, 13 corregidas, 4 no están en la norma. Entre las ediciones previas (61 filas): 45 confirmadas, 13 corregidas (5 SO2, 7 CO, 1 estudio) y 3 no están en la norma.

---

## (b) Criterios de desempeño que aplican a la incertidumbre

Límites tomados de Tabla 1 de cada norma. EN 14212 = SO2, EN 14626 = CO. "Lab." indica ensayo de laboratorio; "campo" indica ensayo de campo.

| Criterio | EN 14212 (SO2): cláusula, p. y límite | EN 14626 (CO): cláusula, p. y límite | Entrada en U (Annex E) |
|---|---|---|---|
| Repetibilidad a cero | §8.4.5 (pp. 23–24); 20 medidas individuales; **≤1,0 nmol/mol** (Tabla 1, p. 17) | §8.4.5 (pp. 22–23); 20 medidas; **≤0,3 µmol/mol** (Tabla 1, p. 16) | u_r,z (E.6–E.7); Tabla E.2, nº 1 |
| Repetibilidad en c_t (límite) | §8.4.5; 20 medidas en c_t; **≤3,0 nmol/mol** (Tabla 1, p. 17) | §8.4.5; 20 medidas en c_t; **≤0,4 µmol/mol** (Tabla 1, p. 16) | u_r,lh (E.8–E.10); Tabla E.2, nº 2 |
| Falta de ajuste: niveles y repeticiones | §8.4.6 (p. 24); Annex A (pp. 49–50). **≥6 niveles incluido cero**, de 0 a 95 % del rango, secuencia 80/40/0/60/20/95 %, **≥5 mediciones individuales por nivel**, ≥4 tiempos de respuesta entre cambios, diluciones con incertidumbre <1,5 % | §8.4.6 (p. 23); Annex A (pp. 48–49). Igual que SO2: **≥6 niveles incluido cero**, 0–95 %, secuencia 80/40/0/60/20/95 %, **≥5 mediciones por nivel**, ≥4 tiempos, <1,5 % | u_l,lh (E.11, p. 62) = r_max·l_h/(100√3). Tabla E.2, nº 3 |
| Falta de ajuste: criterio | **r_max ≤4,0 %** (puntos superiores a cero); **r_z ≤5,0 nmol/mol** (Tabla 1, p. 17) | **r_max ≤4,0 %** (puntos superiores a cero); **r_z ≤0,50 µmol/mol** (Tabla 1, p. 16) | Mismo término u_l |
| Sensibilidad a la presión del gas | §8.4.7 (pp. 24–25); 80 y 110 kPa abs. ±0,2 kPa; 3 medidas por presión; ≥4 tiempos entre presiones. **b_gp ≤2,0 nmol/mol/kPa** (Tabla 1, p. 17) | §8.4.7 (p. 23); 80 y 110 kPa abs. ±0,2 kPa; 3 medidas; ≥4 tiempos. **b_gp ≤0,70 µmol/mol/kPa** (Tabla 1, p. 16) | u_gp (E.15); Tabla E.2, nº 4 |
| Sensibilidad a la temperatura del gas | §8.4.8 (p. 25; ecuación 10). 0 °C y 30 °C; 70–80 % del rango; 3 medidas; estabilidad ≥30 min en la entrada. **b_gt ≤1,0 nmol/mol/°C** (Tabla 1, p. 17) | §8.4.8 (p. 24). 0 °C y 30 °C; 70–80 %; 3 medidas; ≥30 min. **b_gt ≤0,30 µmol/mol/K** (Tabla 1, p. 16) | u_gt (E.16); Tabla E.2, nº 5 |
| Sensibilidad a la temperatura ambiente | §8.4.9 (pp. 25–26; ecuación 11). Puntos 0 °C, T_S,0 (Tabla 2) y 30 °C en cámara climática; secuencia T_S,0→extremo→T_S,0; 3 medidas a cero y span; se reporta el mayor coeficiente. **b_st ≤1,0 nmol/mol/°C** (Tabla 1, p. 17) | §8.4.9 (pp. 24–25). Mismos puntos y secuencia; 3 medidas; se reporta el mayor. **b_st ≤0,30 µmol/mol/K** (Tabla 1, p. 17) | u_st (E.17); Tabla E.2, nº 6 |
| Sensibilidad a la tensión | §8.4.10 (p. 26). Tensiones mínima y máxima del fabricante; cero y span; 3 medidas por tensión (±10 % si es corriente continua). **b_V ≤0,3 nmol/mol/V** (Tabla 1, p. 17) | §8.4.10 (pp. 25–26). Igual. **b_V ≤0,30 µmol/mol/V** (Tabla 1, p. 17) | u_V (E.18); Tabla E.2, nº 7 |
| Interferentes: sustancias y concentraciones | §8.4.11 (pp. 27–28). En cero y en c_t; mezcla con U ≤5 %; cada interferente por separado; corrección por dilución. **H2O 19 mmol/mol ≤10 nmol/mol; H2S 200 nmol/mol ≤5; NH3 200 nmol/mol ≤5; NO 500 nmol/mol ≤5; NO2 200 nmol/mol ≤5; m-xileno 1 µmol/mol ≤10 nmol/mol** (Tabla 1, pp. 17–18) | §8.4.11 (p. 26). En cero y en c_t; mezcla con U ≤5 %; por separado; corrección por dilución. **H2O 19 mmol/mol ≤1,0 µmol/mol; CO2 500 µmol/mol ≤0,5; NO 1 µmol/mol ≤0,5; N2O 50 nmol/mol ≤0,5 µmol/mol** (Tabla 1, pp. 16–17) | u_H2O (E.19–E.20); u_int (E.21–E.22); Tabla E.2, nº 8 |
| Selectividad del analizador (equipo) | §7.2 (p. 15): trampas que no retienen SO2; depurador de H2S si hay altas concentraciones. §7.3 (p. 15): filtro óptico contra H2O, aromáticos y NO | §7.2 (p. 14): H2O como interferente principal; CO2 e hidrocarburos en §7.2.3–7.2.4 | No entra en U directamente; define el alcance de los interferentes |
| Promediación | §8.4.12 (p. 28). **Eav ≤7,0 %** (Tabla 1, p. 18) | §8.4.12 (p. 27). **Eav ≤7,0 %** (Tabla 1, p. 17) | u_av (E.25); Tabla E.2, nº 9 |
| Diferencia puerto de muestra / calibración | §8.4.13 (p. 29). **ΔXsc ≤1,0 %** (Tabla 1, p. 18) | §8.4.13 (p. 28). **ΔXsc ≤1,0 %** (Tabla 1, p. 17) | u_Δsc (E.27); Tabla E.2, nº 18 |
| Deriva corta (12 h) | §8.4.4 (p. 23): 20 medidas en cero y span tras 12 h. **Cero ≤2,0 nmol/mol; span ≤6,0 nmol/mol** (Tabla 1, p. 18) | §8.4.4 (p. 22). **Cero ≤0,10 µmol/mol; span ≤0,60 µmol/mol** en 12 h (Tabla 1, p. 17) | Entra en el presupuesto de campo (no en la fórmula de E.3 de laboratorio) |
| Deriva de largo plazo (campo) | §8.5.4 (pp. 31–32): **cero ≤4,0 nmol/mol; span ≤5 %** del máximo del rango (Tabla 1, p. 18) | §8.5.4 (p. 30 y siguientes): **cero ≤0,50 µmol/mol; span ≤5 %** (Tabla 1, p. 17) | Campo: E.28 y Tabla E.5 |
| Reproducibilidad en campo | §8.5.5 (p. 32): **≤5 %** del promedio de tres meses (Tabla 1, p. 18) | §8.5.5 (p. 31): **≤5 %** (Tabla 1, p. 17) | Campo: E.28 |
| Respuesta temporal y tiempo sin atención | §8.4.3 (p. 21): **t_r y t_f ≤180 s; \|t_r − t_f\| ≤10 s**. §8.5.6–8.5.7 (pp. 32–33): **3 meses sin atención** (no menos de 2 semanas); **disponibilidad >90 %** | §8.4.3 (pp. 20–21): igual. §8.5.6–8.5.7: igual | No entra en U; criterio de admisión |
| Incertidumbre del gas de ensayo | §8.4.2.3 (p. 20): **≤3 %** (laboratorio). §8.5.3 (p. 31): **≤5 %** (campo) | §8.4.2.3 (p. 19): **≤3 %** (laboratorio). §8.5.3 (p. 30): **≤5 %** (campo) | u_cg (E.26); Tabla E.3 (p. 59) |
| Condiciones de ensayo | Tabla 2 (p. 20): 20–23 °C con ±2 °C; presión ±0,2 kPa; caudal ±1 %; tensión ±1 %. Mínimo 2 analizadores en laboratorio (§8.4.1, p. 19) | Tabla 2 (p. 19): igual. Mínimo 2 analizadores en laboratorio (§8.4.1, p. 18) | Condiciones de referencia del presupuesto |
| Estructura del presupuesto | Anexo E: E.1.1 (p. 56) con cuatro requisitos (a: lab. individual; b: U de laboratorio; c: campo individual; d: U de laboratorio y campo). E.3 (p. 60): **suma cuadrática** de las componentes de la Tabla E.2 más u_cg. E.1.2 (p. 56): E.3 para laboratorio y E.28 con campo | Anexo E: E.1.1 (p. 56), igual. E.3 (p. 59): suma cuadrática de las componentes de la Tabla E.2 más u_cg. E.28 (p. 71) para la combinación con campo | Estructura de U |
| Criterio de incertidumbre expandida | E.1.1 b y d (p. 56): **U ≤15 % (medida fija) o ≤25 % (indicativa)** del límite horario, según la Directiva 2008/50/CE. E.4 (p. 60): **U = k·u_c con k = 2**. E.5 (p. 60): **W = U/límite × 100** | E.1.1 b y d (p. 56) y §5.1 (p. 11): igual, con límite de 8 h. E.4 (p. 60): **k = 2**. E.5 (p. 60): **W = U/l_8h × 100** | Criterio de aceptación |

---

## (c) Impactos pendientes en los cálculos (no recalculados)

Según la regla de esta tarea, ningún número de U se ha recalculado. Los órdenes de magnitud son orientativos y dependen de valores de la Directiva 2008/50/CE que no están en las normas.

1. **CO: límite de 8 h y u_l (E.11).** El plan usa 40 µmol/mol como nivel de referencia en u_l. E.11 usa l_8h. Con el factor de la norma, 10 mg/m³ equivalen a ≈8,6 µmol/mol (valor a confirmar en la Directiva). Como u_l es proporcional a l_8h, u_l pasaría de 0,396 a ≈0,085 µmol/mol (factor ≈0,22). Solo afecta a la variante B (u_curva = max(u_G; u_l)). La variante A no incluye u_l, así que U_A (0,48 µmol/mol) no cambia por esta causa, pero W = U/l_8h·100 (E.5) pasaría de ≈1,2 % a ≈5,6 % (orientativo).
2. **SO2: límite horario y u_l,lh (E.11) y criterio E.5.** El plan usa 400 nmol/mol. Si el límite horario es ≈132 nmol/mol (350 µg/m³ con el factor de la norma), u_l,lh de la variante B baja en la misma proporción (≈0,33 veces), y W = U/l_h·100 de la U actual (33 nmol/mol) sería ≈25 %, por encima del 15 % del criterio E.1.1. Hay que confirmar el límite y el alcance antes de cualquier conclusión sobre conformidad.
3. **Componentes de la Tabla E.2 no incluidas en las variantes A o B.** Faltan u_gp (E.15), u_gt (E.16), u_st (E.17), u_V (E.18), u_H2O (E.19–E.20), u_int (E.21–E.22), u_av (E.25), u_Δsc (E.27) y u_l (E.11, solo en B). El estudio de precisión intermedia tampoco las incluye. Pendiente de decidir qué componentes entran en U y cómo se evalúa su solapamiento.
4. **Factor de cobertura.** Las normas fijan k = 2 (E.4) para el presupuesto de aprobación de tipo. Los planes usan k de t de Student con ν_eff (SO2: k = 2,78 con ν = 4; CO: k = 1,96 con ν = 1216). Con k = 2, la U de CO pasaría de 0,48 a ≈0,49 µmol/mol; la U de SO2 de 33 a ≈24 nmol/mol con u_c = 11,9. Decisión pendiente del responsable.
5. **Falta de ajuste (tabla E.2, nº 3).** Los datos tienen 5 niveles y no cumplen el diseño de ≥6 niveles incluido cero. r_max y u_l deben recalcularse con el diseño normativo si se requiere conformidad.
6. **Repetibilidad.** La norma pide 20 medidas individuales en cero y c_t (§8.4.5). Los planes usan 10 lecturas por curva o por nivel y ocasión. Cambia s_r, ν y u_r.
7. **Temperatura.** La norma mide b_st y b_gt en puntos concretos (0, T_S,0, 30 °C) con cámara climática. Un ensayo local a 20, 25 y 30 °C no equivale a esa secuencia. El análisis de covariable del estudio no sustituye a u_st ni a u_gt de E.16–E.17 (las fórmulas de E.17 y de E.16 no se han transcrito para cálculo).
8. **Interferentes.** La norma exige medir cada interferente en cero y en c_t con mezcla de U ≤5 %. Los planes no tienen esos datos para APSA-370 ni APMA-370. u_H2O y u_int quedan sin valor.
9. **Gas de calibración (u_cg, E.26).** Los planes usan U del cilindro (1,5 % SO2, 0,9 % CO) y caudalímetros con k = 2. Son compatibles con el límite de 3 % de laboratorio, pero la fórmula E.26 no se ha transcrito y su aplicación queda pendiente.
10. **Campo.** Deriva de largo plazo, reproducibilidad y disponibilidad (Tabla 1; E.28, Tabla E.5 y Annex F con 8 h) no están en los planes. Pendiente de la fase de campo.
11. **Unidades.** La norma escribe K para CO y °C para SO2 en los coeficientes de temperatura. No cambia ningún cálculo, pero el plan debe usar la misma unidad en el libro.

---

## (d) Para la propuesta de diseño: lo que el protocolo debe usar para SO2 y CO

**Analizadores y acondicionamiento**
- Ensayo de laboratorio sobre al menos **2 analizadores del mismo tipo** (EN 14212 §8.4.1, p. 19; EN 14626 §8.4.1, p. 18). Ensayo de campo con **2 analizadores en paralelo** en el mismo punto de muestreo (EN 14212 §8.5.1, p. 29; EN 14626 §8.5.1, p. 28).
- Calentamiento según el fabricante; si no se especifica, al menos 4 h (EN 14212 §8.4.2.1, p. 19; EN 14626 §8.4.2.1, pp. 18–19).
- Filtro de partículas instalado durante el ensayo. En laboratorio, autocero y autoajuste desactivados (EN 14212 §8.4.2.1, p. 19; EN 14626 §8.4.2.1, p. 19).
- Gases trazables a patrones internacionales; incertidumbre expandida ≤3 % en laboratorio (EN 14212 §8.4.2.3, p. 20; EN 14626 §8.4.2.3, p. 19). Pureza de los gases según sus tablas 4a–4c.

**Secuencia de ensayo (laboratorio)**
1. Tiempo de respuesta (§8.4.3): cambios cero/span de <20 % a ≈80 % del rango y viceversa, cuatro ciclos; criterios t_r, t_f ≤180 s y |t_r − t_f| ≤10 s (EN 14212 pp. 21–22; EN 14626 pp. 20–21).
2. Deriva a 12 h (§8.4.4): 20 medidas en cero y span tras ajuste, 12 h de funcionamiento, 20 medidas nuevas (EN 14212 p. 23; EN 14626 p. 22).
3. Repetibilidad (§8.4.5): 20 medidas individuales en cero y en c_t, separadas por ≥1 tiempo de respuesta (EN 14212 pp. 23–24; EN 14626 pp. 22–23).
4. Falta de ajuste (§8.4.6): ajuste a ≈80 % del rango; ≥6 niveles incluido cero, 0–95 %, secuencia 80/40/0/60/20/95 %; ≥5 medidas por nivel; ≥4 tiempos de respuesta entre cambios; diluciones con incertidumbre <1,5 % (EN 14212 p. 24; EN 14626 p. 23).
5. Presión (§8.4.7): 80 ±0,2 kPa y 110 ±0,2 kPa absolutos, a 70–80 % del rango; 3 medidas por presión; ≥4 tiempos entre presiones (EN 14212 pp. 24–25; EN 14626 p. 23).
6. Temperatura del gas (§8.4.8): 0 °C y 30 °C, 70–80 % del rango, 3 medidas, ≥30 min de estabilidad en la entrada (EN 14212 p. 25; EN 14626 p. 24).
7. Temperatura ambiente (§8.4.9): 0 °C, T_S,0 (Tabla 2) y 30 °C en cámara; secuencia T_S,0→extremo→T_S,0; 3 medidas a cero y span en cada punto; se reporta el mayor coeficiente (EN 14212 pp. 25–26; EN 14626 pp. 24–25).
8. Tensión (§8.4.10): tensiones mínima y máxima del fabricante, cero y span, 3 medidas por tensión (EN 14212 p. 26; EN 14626 pp. 25–26).
9. Interferentes (§8.4.11): cero y c_t; cada interferente por separado; 1 medida independiente seguida de 2 individuales; mezcla con U ≤5 %; corrección por dilución (EN 14212 pp. 27–28; EN 14626 p. 26).
10. Promediación (§8.4.12) y diferencia de puerto (§8.4.13) (EN 14212 pp. 28–29; EN 14626 pp. 27–28).
11. Campo (§8.5): 3 meses, 2 analizadores en paralelo, comprobaciones cero/span cada dos semanas con 1 medida independiente y 4 individuales en cero y c_t, sin ajustes manuales durante el periodo (EN 14212 §8.5.3, pp. 30–31; EN 14626 §8.5.3, pp. 29–30).

**Niveles, repeticiones y puntos de temperatura**
- Falta de ajuste: **≥6 niveles** (incluido cero), 0–95 % del rango, **≥5 medidas por nivel**. Repetibilidad: **20 medidas** en cero y c_t.
- Puntos de temperatura: **0 °C, T_S,0 (20–23 °C ±2 °C) y 30 °C** en cámara climática, tanto para el ambiente como para el gas (§8.4.8 y §8.4.9).
- Presiones: **80 kPa y 110 kPa** absolutos (±0,2 kPa).
- Concentración de span: 70–80 % del rango de certificación; **c_t similar al límite (horario en SO2, de 8 h en CO)**. El valor del límite debe fijarse con la Directiva 2008/50/CE antes de elegir c_t.

**Interferentes (en cero y c_t, cada uno por separado)**
- SO2 (Tabla 1): H2O 19 mmol/mol (≤10 nmol/mol); H2S 200 nmol/mol (≤5); NH3 200 nmol/mol (≤5); NO 500 nmol/mol (≤5); NO2 200 nmol/mol (≤5); m-xileno 1 µmol/mol (≤10 nmol/mol).
- CO (Tabla 1): H2O 19 mmol/mol (≤1,0 µmol/mol); CO2 500 µmol/mol (≤0,5); NO 1 µmol/mol (≤0,5); N2O 50 nmol/mol (≤0,5 µmol/mol).
- Mezclas con U ≤5 %; corrección de dilución (§8.4.11).

**Criterios de aceptación (Tabla 1 de cada norma)**
- SO2: repetibilidad ≤1,0 y ≤3,0 nmol/mol; r_max ≤4,0 % y r_z ≤5,0 nmol/mol; b_gp ≤2,0 nmol/mol/kPa; b_gt ≤1,0; b_st ≤1,0; b_V ≤0,3; Eav ≤7 %; ΔXsc ≤1 %; deriva 12 h ≤2,0 (cero) y ≤6,0 (span); t_r, t_f ≤180 s; campo: deriva a largo plazo ≤4,0 nmol/mol y ≤5 %, reproducibilidad ≤5 %, 3 meses sin atención, disponibilidad >90 %.
- CO: repetibilidad ≤0,3 y ≤0,4 µmol/mol; r_max ≤4,0 % y r_z ≤0,50 µmol/mol; b_gp ≤0,70 µmol/mol/kPa; b_gt, b_st y b_V ≤0,30; Eav ≤7 %; ΔXsc ≤1 %; deriva 12 h ≤0,10 (cero) y ≤0,60 (span); t_r, t_f ≤180 s; campo: deriva a largo plazo ≤0,50 µmol/mol y ≤5 %, reproducibilidad ≤5 %, 3 meses sin atención, disponibilidad >90 %.

**Incertidumbre**
- U = k·u_c con **k = 2** (E.4). Presupuesto de laboratorio: suma cuadrática de las componentes de la Tabla E.2 más u_cg (E.3); de campo: E.28.
- Criterio: **U ≤15 %** (medición fija) o **≤25 %** (indicativa) del límite, con W = U/límite·100 (E.1.1, E.5).
- El protocolo local puede usar otras variantes para estimar la lectura individual, pero no debe presentarlas como cumplimiento de EN 14212 o EN 14626 sin el presupuesto de la sección (c).

**Cláusulas de referencia para el protocolo:** EN 14212 §§5.2, 7.2, 7.3, 8.4.1–8.4.13, 8.5.1–8.5.7, Tabla 1, Tabla 2, Annex A, Annex E (E.1–E.5, E.11, E.28). EN 14626 §§5.2, 7.2, 8.4.1–8.4.13, 8.5.1–8.5.7, Tabla 1, Tabla 2, Annex A, Annex E (E.1–E.5, E.11, E.28).

**Nota de alcance:** la aprobación de tipo es un ensayo de laboratorio y de campo del fabricante por un organismo designado. El diseño de precisión intermedia del estudio es una propuesta del laboratorio; no es un requisito de estas normas.
