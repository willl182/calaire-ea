# Registro de verificación EPA para los planes O₃ y NO₂

**Fuente cotejada:** U.S. EPA, *Quality Assurance Handbook for Air Pollution Measurement Systems, Volume II, Appendix D: Measurement Quality Objectives and Validation Templates*, revisión 1, 03/2017, PDF de 54 páginas. Se revisaron las páginas impresas 2–3 (significado de las categorías), 5–7 (O₃) y 11–13 (NO₂/NOx/NO). La numeración citada en este registro es la impresa en el PDF. 1 ppb ≡ 1 nmol/mol; 1 ppm ≡ 1 µmol/mol.

**Resultado contado:** se cotejaron 15 grupos de criterios de plantilla (7 para O₃ y 8 para NO₂), se corrigió en el plan la discrepancia de QC unipunto y se verificaron en texto primario 40 CFR Part 50 App. D §§4.5.5.6 y 5.1, App. F §§1.5.10 y 2.4.10, y Part 53 §53.20, §53.23(b)–(c) y tabla B-1. Part 58 App. A y otros requisitos de Part 50 App. F permanecen pendientes. El QA Handbook App. D resume límites de confianza para precisión/sesgo y remite a Part 58 App. A, pero no reproduce sus fórmulas. “Confirmado” no certifica conformidad legal del monitor o del programa.

## 1. Archivo → afirmación original → resultado → cita

| Archivo | Afirmación original / pendiente | Resultado del cotejo | Cita verificada |
|---|---|---|---|
| `plan_incertidumbre_O3.md` §2.5 | `H6!I16` remite a “40 CFR 50 App. D”; criterios de 40 CFR 53 para LD y 40 CFR 58 App. A para QC siguen por verificar. | Se verificó Part 50 App. D §4.5.5.6 (desviación máxima de 2 % de la concentración máxima ensayada) y §5.1 (remisión a QA Handbook App. D para frecuencia, aceptación y acciones). Se añadió la nota sobre la advertencia de invalidez por incumplir requisitos CFR identificados en criterios operacionales/sistemáticos; no se presenta como una regla creada por la categoría del Handbook. Part 53 para LD y Part 58 App. A siguen pendientes de aplicabilidad/fórmula primaria. | 40 CFR Part 50 App. D, PDF p. 85; QA Handbook Vol. II, App. D, pp. 2–3 y 5–7. |
| `plan_incertidumbre_NO2.md` §2.3 y §2.6 | Referencias a Part 50 App. F, Part 53 y Part 58 App. A. | Se mantiene pendiente la equivalencia/conformidad de la fórmula GPT y la aplicabilidad integral. Se cotejaron en texto primario Part 50 App. F §§1.5.10 y 2.4.10 (>96 %; PDF pp. 97 y 103) y Part 53 §53.20 (p. 26), §53.23(b)–(c) (pp. 29–30) y tabla B-1 (p. 39). El 98 % y 95 % de §2.3 son EN 14211, no se sustituyen por >96 % EPA. Part 58 App. A no está en el repositorio. | QA Handbook Vol. II, App. D, pp. 11–13; CFR primario citado con páginas PDF indicadas. |
| `plan_incertidumbre_NO2.md` §1, §4 y §6, fila `H3!O50` / `H6!B48` | La fórmula programaba ±10,1 %, mientras el informe indicaba ±15,1 %. | **Corregida en el plan, no en el libro:** se documenta la fórmula propuesta para `O50`, que opera sobre la media `P47`; la banda es 67,92–92,08 ppb. El promedio existente 81,207 ppb cumple con las bandas actual y propuesta. Lecturas promedio 67,92–71,92 y 88,08–92,08 pasarían de NO CUMPLE a CUMPLE. El ±10,1 % es deriva de span. Es QC operativo, no componente de incertidumbre; Excel intacto. La aplicabilidad legal queda pendiente de Part 58 App. A vigente. | QA Handbook Vol. II, App. D, p. 11, filas “One Point QC Check” y “Zero/span check”; Part 58 App. A no está en el repositorio y el Handbook no la reproduce íntegramente. |
| Ambos planes | Criterios de validación de gases ausentes del texto original de los planes. | **Añadidos:** 7 grupos O₃ y 8 grupos NO₂, con categoría, frecuencia, aceptación y página, en §2.5 (O₃) y §2.6 (NO₂), respectivamente. Ver detalle siguiente. | QA Handbook Vol. II, App. D, O₃ pp. 5–7; NO₂/NOx/NO pp. 11–13. |

## 2. Criterios de plantilla añadidos

Las categorías crítico, operacional y sistemático son las categorías de decisión de Appendix D (pp. 2–3): incumplimiento crítico normalmente implica invalidación salvo razón/justificación documentada; operativo deja datos sospechosos que requieren investigación y ponderación de otra evidencia QC; sistemático suele afectar interpretación e incertidumbre, no invalidar por sí solo una muestra. Appendix D advierte (p. 3) que la categoría no exime de cumplir una obligación CFR cuando exista.

| Gas y categoría | Criterio/frecuencia cotejado | Página del PDF |
|---|---|---:|
| O₃ — crítico | QC de un punto: cada 14 días; <±7,1 % o <±1,5 ppb, lo que sea más amplio; 0,005–0,08 ppm. La aceptación se identifica como recomendación basada en DQO. | 5 |
| O₃ — crítico | Cero/span cada 14 días: cero <±3,1 ppb a 24 h; <±5,1 ppb para >24 h–14 días; span <±7,1 %. Recomendación/QA Handbook relacionada con DQO. | 5 |
| O₃ — operacional | Multipunto de cero + cuatro puntos ascendentes; cada punto <±2,1 % o <±1,5 ppb respecto de la recta (lo más amplio); pendiente 1±0,05, recomendación. Al recibir/ajustar/reparar/instalar/mover y cada 182 días con cero/span manual quincenal o 365 días con cero/span continuo diario. | 5–6 |
| O₃ — operacional | Evaluación de desempeño anual en todos los sitios: niveles 3–10 <±15,1 %; niveles 1–2 <±1,5 ppb o <±15,1 %. NPAP: 20 % de sitios por año; niveles 1–2 <±1,5 ppb, otros <±10,1 %. | 5 |
| O₃ — operacional | Aire cero anual por debajo del LDL; ruido anual <0,0025 ppm (rango estándar), <0,001 ppm (rango bajo); LDL anual <0,005 ppm y <0,002 ppm, respectivamente. La prueba LDL se recomienda. | 5–6 |
| O₃ — sistemático | Precisión anual/según estimación de valor de diseño: límite de confianza (LC) 90 % del CV <7,1 %; sesgo: LC 95 % <±7,1 %. | 7 |
| O₃ — sistemático | Tiempo de residencia de muestra <20 s, verificado anualmente; la plantilla también lista reporte/unidades, redondeo, completitud estacional, sonda y emplazamiento. | 6–7 |
| NO₂ — crítico | QC de un punto: cada 14 días; <±15,1 % o <±1,5 ppb, lo que sea más amplio; 0,005–0,08 ppm. | 11 |
| NO₂ — crítico | Cero/span cada 14 días: cero <±3,1 ppb a 24 h; <±5,1 ppb para >24 h–14 días; span <±10,1 %. Recomendación/QA Handbook relacionada con DQO. | 11 |
| NO₂ — crítico | Eficiencia del convertidor cada 14 días y durante calibraciones multipunto, span y auditoría: >96 % como requisito citado de 40 CFR 50 App. F §§1.5.10 y 2.4.10; 96–104,1 % es recomendación. | 11 |
| NO₂ — operacional | Multipunto cero + cuatro puntos ascendentes; cada punto <±2,1 % o <±1,5 ppb de la recta (lo más amplio); pendiente 1±0,05 recomendada. Al recibir/ajustar/reparar/instalar/mover y frecuencia de 182/365 días según régimen de cero/span. En instalación/movimiento: tiempo de residencia del instrumento <2 min y parámetro dinámico >2,75 ppm·min. | 11–12 |
| NO₂ — operacional | Evaluación anual de todos los sitios: niveles 3–10 <±15,1 %; niveles 1–2 <±1,5 ppb o <±15,1 %. NPAP: 20 % de sitios por año; niveles 1–2 <±1,5 ppb, otros <±15,1 %. | 11 |
| NO₂ — operacional | Cilindros: NIST trazable, 50–100 ppm NO en N₂ con <1 ppm NO₂, proveedor en programa EPA de verificación. Aire cero anual bajo LDL. Dilución anual o tras falla QC/PE, <±2,1 % como recomendación basada en SO₂. Ruido anual <0,005 ppm y LDL anual <0,01 ppm; realizar ensayo LDL se recomienda. | 12 |
| NO₂ — sistemático | Precisión: LC 90 % del CV <15,1 %; sesgo: LC 95 % <±15,1 %; cálculo anual y cuando corresponda a estimaciones de valor de diseño. | 13 |
| NO₂ — sistemático | Unidades ppb; redondeo a una décima/truncamiento para cálculo de promedios; completitud anual ≥75 % de horas y requisitos del estándar horario; residencia de muestra <20 s, verificada anualmente. | 12–13 |

## 3. No encontrado / impactos pendientes

| Elemento no cerrado | Estado / impacto |
|---|---|
| 40 CFR Part 50 Appendix D para el contenido de `H6!I16` en O₃ | Pendiente de identificar la referencia normativa exacta y su aplicabilidad. No inferir que se trata del Appendix D del QA Handbook. |
| 40 CFR Part 50 Appendix F (NO₂) | Se verificaron en texto primario §§1.5.10 y 2.4.10 (eficiencia >96 %; PDF pp. 97 y 103); no se verificaron aquí todos los requisitos GPT/calibración, cero ni la equivalencia de la corrección propuesta. |
| 40 CFR Part 53 (rango, ruido y LDL) | Cotejo primario parcial: §53.20 (rango, PDF p. 26), §53.23(b) (ruido, p. 29), §53.23(c) (LDL, p. 30) y tabla B-1 (p. 39); no se declara verificada la designación/aprobación FRM/FEM ni toda condición de aplicabilidad. |
| 40 CFR Part 58 Appendix A (QC, auditorías, precisión/sesgo O₃ y NO₂) | No se localizó el texto primario en el repositorio; el QA Handbook resume criterios pero no reproduce el apéndice íntegro. Confirmar texto vigente, fórmula y aplicabilidad, incluida la alternativa ±1,5 ppb. |
| EN 14625 (O₃) y su procedimiento de incertidumbre/regla de decisión | No fue objeto del cotejo EPA; permanece pendiente según el plan. No trasladar componentes ni límites del QA Handbook a U. |

No se recalculó ni modificó ningún presupuesto de incertidumbre. Los criterios QC, auditorías, LDL, precisión y sesgo no se sumaron a U. Queda pendiente determinar, tras el cotejo CFR y el procedimiento QA aplicable, si un incumplimiento exige invalidar/poner en sospecha datos, corregir el procedimiento o revisar la regla de decisión; cualquier efecto sobre la cobertura o decisión de conformidad es también pendiente, no cuantificado.
## Revisión (Haiku)

Alcance: `diff` de `plan_incertidumbre_O3.md` y `plan_incertidumbre_NO2.md` contra la copia de respaldo. Cada cambio se cotejó con el PDF del QA Handbook Vol. II, App. D, rev. 1 (03/2017). En ese PDF la página impresa («Page N of 54») coincide con la página del PDF. No se modificaron planes ni presupuestos.

| # | Cambio | Veredicto | Evidencia (página del PDF) |
|---|---|---|---|
| 1 | O₃: introducción del cotejo (categorías, páginas 5–7) | correcto (ver obs. 20) | pp. 2–3 (categorías); pp. 5–7 (plantilla O₃) |
| 2 | O₃: QC de un punto <±7,1 % o <±1,5 ppb, lo que sea más amplio; 0,005–0,08 ppm; recomendación DQO | correcto | p. 5, «One Point QC Check» |
| 3 | O₃: cero 3,1/5,1 ppb y deriva de span <±7,1 % | correcto | p. 5, «Zero/span check» |
| 4 | O₃: verificación/calibración (182/365 días, puntos <±2,1 % o <±1,5 ppb, pendiente 1±0,05 recomendada) | correcto | pp. 5–6, «Verification/Calibration» |
| 5 | O₃: evaluación anual (niveles 1–2 <±1,5 ppb o <±15,1 %) y NPAP (otros niveles <±10,1 %) | correcto | p. 5, «Annual Performance Evaluation» y «Federal Audits (NPAP)» |
| 6 | O₃: aire cero <LDL, ruido <0,0025/<0,001 ppm, LDL <0,005/<0,002 ppm | correcto | pp. 5–6, «Zero Air», «Noise», «Lower detectable limit» |
| 7 | O₃: precisión CV (90 % CL) <7,1 % y sesgo (95 % CL) <±7,1 % | correcto | p. 7, «Precision» y «Bias» |
| 8 | O₃: tiempo de residencia <20 s y filas sistemáticas (unidades, redondeo, completitud, sonda, emplazamiento) | correcto | pp. 6–7 |
| 9 | NO₂: introducción del cotejo (categorías, pp. 2–3) | correcto | pp. 2–3 |
| 10 | NO₂: QC de un punto <±15,1 % o <±1,5 ppb, lo que sea más amplio; 0,005–0,08 ppm | correcto (corrección verificada) | p. 11, «One Point QC Check» |
| 11 | NO₂: cero/span cada 14 días; span (deriva) <±10,1 % | correcto | p. 11, «Zero/span check» |
| 12 | NO₂: eficiencia del convertidor >96 % (citada a 40 CFR 50 App. F §§1.5.10 y 2.4.10); 96–104,1 % recomendación | correcto | p. 11, «Converter Efficiency» |
| 13 | NO₂: verificación/calibración; residencia <2 min y parámetro dinámico >2,75 ppm·min | corregida | Cita a «p. 12» ya presente en la tabla «Cotejo con la plantilla EPA de validación de NO₂/NOx/NO» del plan §2.6 (fila «Verification/Calibration»); no cambió en esta ronda. Valores correctos. |
| 14 | NO₂: evaluación anual (niveles 1–2 <±1,5 ppb o <±15,1 %) y NPAP (otros <±15,1 %) | correcto | p. 11 |
| 15 | NO₂: cilindros (50–100 ppm NO, <1 ppm NO₂), dilución <±2,1 % (recomendación basada en App. A-1 §4.1.2), ruido <0,005 ppm, LDL <0,01 ppm | correcto | p. 12 |
| 16 | NO₂: precisión CV (90 % CL) <15,1 % y sesgo (95 % CL) <±15,1 % | correcto | p. 13, «Precision» y «Bias» |
| 17 | NO₂: unidades ppb, redondeo a una décima con truncamiento, completitud ≥75 %, residencia <20 s | correcto | pp. 12–13 |
| 18 | NO₂, §4, fila 2 (`H3!O50`, `H6!B48`): ±10,1 % programado frente a ±15,1 % narrado; corregido como ±15,1 % o ±1,5 ppb | correcto | p. 11. Fórmula `O50` = `IF(AND(P47>=71.92,P47<=88.08),…)` (80 ± 10,1 %); `B48` narra 80 ± 15,1 %. Ver obs. 19 |
| 19 | NO₂, §4, fila 2: consecuencia para el formato del cliente | corregida en la documentación | El plan §4 y la hoja de ruta §6 ya registran la banda 67,92–92,08 ppb, el promedio 81,207 ppb (cumple con ambas bandas), las franjas que cambian de NO CUMPLE a CUMPLE y que el Excel original no se modifica. Persiste pendiente aplicar cualquier cambio en una copia controlada y confirmar la aplicabilidad en Part 58 App. A. |
| 20 | O₃: el resumen de la introducción no recoge la nota de p. 3: un control operacional o sistemático exigido por CFR puede justificar invalidar datos | corregida | Nota añadida en `plan_incertidumbre_O3.md` §2.5. QA Handbook Vol. II, App. D, p. 3: un control operacional/sistemático exigido por CFR no queda exento; el incumplimiento puede invalidar datos asociados. |

**Resumen de la revisión:** 20 cambios revisados; 17 correctos, 3 corregidos/precisados (observaciones 13, 19 y 20); no quedan observaciones sin resolver en este registro. La aplicabilidad de Part 58 App. A y aspectos restantes de Part 50 App. F permanecen pendientes, no se presentan como verificadas.

## Cierre de pendientes

| Fila / punto | Acción | Evidencia / estado |
|---|---|---|
| Observación 13 | Cita de verificación NO₂ precisada a p. 12. | QA Handbook Vol. II, App. D, p. 12; la tabla del plan conserva esa página. |
| Observaciones 19–20 | Se documentan consecuencia de la banda QC NO₂ y la nota sobre controles operacionales/sistemáticos exigidos por CFR. | `plan_incertidumbre_NO2.md` §§4 y 6; `plan_incertidumbre_O3.md` §2.5; QA Handbook Vol. II, App. D, pp. 3 y 11. La aplicación y edición del libro siguen pendientes. |
| Part 50 App. D | Verificado calibración multipunto y remisión de frecuencia/aceptación a QA Handbook. | 40 CFR Part 50, App. D §§4.5.5.6 y 5.1, PDF p. 85. |
| Part 50 App. F / Part 53 | Confirmados los puntos de cita consignados; resto de requisitos y aplicabilidad no cerrados. | App. F §§1.5.10 y 2.4.10, PDF pp. 97 y 103; Part 53 §53.20 p. 26, §53.23(b)–(c) pp. 29–30, tabla B-1 p. 39. |
| Part 58 App. A | No aplicado como verificación primaria; Handbook resume criterios y remite a CFR, pero no contiene las fórmulas completas de precisión/sesgo. | Pendiente consultar texto primario vigente y confirmar fórmula/aplicabilidad. |

## Revisión final (Haiku)

Revisión del diff frente a la copia previa y de las citas contra los PDF (Part 50 pp. 85, 97, 103; Part 53 pp. 26, 29–30, 39; QA Handbook App. D pp. 3, 5–7, 11–13). Sin recálculo de U.

| Cambio | Veredicto | Evidencia |
|---|---|---|
| `plan_incertidumbre_O3.md` §2.5: 40 CFR 50 App. D §4.5.5.6 (no superar 2 % de la concentración máxima ensayada) | Correcto | PDF p. 85 de Part 50 (sección 4.5.5.6). La sección pertenece a Part 50 App. D (método de O₃; p. 78 indica el título) |
| `plan_incertidumbre_O3.md` §2.5: §5.1 remite frecuencia, aceptación y acciones a QA Handbook App. D | Correcto | PDF p. 85 (sección 5.1, «Appendix D of Reference 14») |
| `plan_incertidumbre_O3.md` §2.5: nota de QA Handbook App. D p. 3 sobre exigencias CFR operacionales/sistemáticas e invalidación | Correcto | QA Handbook App. D p. 3, nota en el encabezado de la tabla |
| `plan_incertidumbre_O3.md` §2.5, línea 98: se quita «(citado en H6!I16)» de la lista de pendientes | Correcto | Coherente con la nota de la línea 114 y con la fila 1 del registro |
| Fila 13 (NO₂ verificación/calibración, residencia <2 min y 2,75 ppm·min) | Corregido (sección) y sin cambio de texto | El plan ya dice «p. 12» (línea 112 de `plan_incertidumbre_NO2.md`); el plan no se modificó en esta ronda (mtime 14:15 anterior al respaldo 14:36). La tabla está en §2.6, no en §2.7 |
| Fila 14 («Añadidos… §§2.6 y 2.7») | Corregido | Cotejo O₃ en `plan_incertidumbre_O3.md` §2.5 (línea 100); NO₂ en `plan_incertidumbre_NO2.md` §2.6 (línea 103) |
| Filas 19 y 20 | Correcto | Fila 19: banda 80 ± 12,08 = 67,92–92,08 ppb; 81,207 ppb cumple ambas; 67,92–71,92 y 88,08–92,08 pasan de NO CUMPLE a CUMPLE (`plan_incertidumbre_NO2.md` §4 línea 161 y §6 línea 604). Cambio existente de una ronda anterior. Fila 20: App. D p. 3 |
| Partes 50 App. F §§1.5.10.1 y 2.4.10.1 (PDF pp. 97 y 103) | Correcto | 1.5.10.1: «average converter efficiency must be greater than 96%; … replace or service»; 2.4.10.1 con la misma regla |
| Part 53 §53.20 (p. 26), §53.23(b) ruido (p. 29), §53.23(c) LDL (p. 30), tabla B-1 (p. 39) | Correcto | Texto y tabla comprobados en las páginas indicadas |
| Part 58 App. A | En observación | No hay PDF de Part 58 App. A en el repositorio; el Handbook no reproduce las fórmulas completas |
