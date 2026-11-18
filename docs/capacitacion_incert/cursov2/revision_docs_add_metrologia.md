# Revisión de fuentes añadidas: metrología aplicada

Auditoría de 18 PDF locales (extracción con `pdftotext`; se revisaron índice/encabezados y páginas de las secciones pertinentes). La paginación indicada abajo es **página física del PDF**, verificable con `pdftotext -f N -l N`. Los fragmentos son capítulos aislados, no libros completos. La revisión identifica oportunidades didácticas; no valida vigencia normativa ni sustituye GUM/QUAM. La exposición canónica es `paginas/`; también se contrastaron los slides de `slides/entrega_revisada/` y los protocolos/diseños de práctica.

## Inventario de los PDF revisados

| PDF | Páginas físicas | Tema y alcance revisado |
|---|---:|---|
| `metrology_measure_uncer_c01.pdf` | 8 | SI: historia y unidades (cap. 1); prefijos/unidades. |
| `metrology_measure_uncer_c02.pdf` | 26 | Estructura y función de la metrología, objetivo y confiabilidad (cap. 2). |
| `metrology_measure_uncer_c03.pdf` | 21 | Estadística aplicada, cifras significativas y estadística descriptiva (cap. 3). |
| `metrology_measure_uncer_c04.pdf` | 17 | Realización directa/indirecta de mediciones y sistemas (cap. 4). |
| `metrology_measure_uncer_c05.pdf` | 15 | Incertidumbre en medición directa, resolución y repetición (cap. 5). |
| `metrology_measure_uncer_c06.pdf` | 7 | Propagación de incertidumbre en medición indirecta (cap. 6). |
| `metrology_measure_uncer_c07.pdf` | 11 | Calibración industrial; distingue calibración, ajuste y verificación (cap. 7). |
| `metrology_measure_uncer_c08.pdf` | 17 | Evaluación de conformidad y reglas de decisión (cap. 8). |
| `metrology_measure_uncer_c09.pdf` | 6 | Lectura crítica de certificado de calibración y aceptación (cap. 9). |
| `metrology_measure_uncer_c10.pdf` | 9 | Respuestas a ejercicios de capítulos 1–9; material de apoyo, no fuente conceptual independiente. |
| `asq_metrological_handbook_c05.pdf` | 5 | Procedimientos de calibración y documentación (cap. 5). |
| `asq_metrological_handbook_c19.pdf` | 1 | Comprensión general de metrología (cap. 19). |
| `asq_metrological_handbook_c20.pdf` | 5 | Métodos, sistemas, capacidad y datos de medición (cap. 20). |
| `asq_metrological_handbook_c21.pdf` | 2 | Especificaciones y tolerancias (cap. 21). |
| `asq_metrological_handbook_c23.pdf` | 2 | Ensayos de aptitud, comparaciones interlaboratorio y aseguramiento (cap. 23). |
| `asq_metrological_handbook_c27.pdf` | 15 | Estadística: supuestos, distribuciones, regresión y análisis (cap. 27). |
| `asq_metrological_handbook_c29.pdf` | 5 | Incertidumbre de medición y flujo de evaluación (cap. 29). |
| `asq_metrological_handbook_c30.pdf` | 4 | Riesgo de medición y reglas de decisión (cap. 30). |

## Hallazgos priorizados

### 1. Prioridad alta — Decisión y riesgo: contenido cubierto; solo sincronización

**Fuente:** `metrology_measure_uncer_c08.pdf`, §8.1 y figuras/casos de decisión, PDF pp. 1–3; `asq_metrological_handbook_c30.pdf`, “Measurement Risk” y discusión de la regla fit-for-purpose, PDF pp. 1–2. El c30 vincula decisión de conformidad con riesgo aceptable y participación del cliente; los ejemplos de banda de guarda se sustentan en c08, no en c30.

**Ya existe:** M5 trata criterio previo, límites, conformidad, estado encontrado y decisión de ajustar; las slides M5 desarrollan reglas/riesgo, y E02/E04 incorporan criterios.

**Estado:** riesgo de decisión, banda de guarda y criterio ya están desarrollados en las slides revisadas. No hay carencia técnica; comprobar que el recordatorio y su ejemplo permanezcan sincronizados entre slides y `paginas/`.

**Destino/propuesta:** comparar `paginas/M5_04_bloque_2838_min_estabilidad_deriva_y_decision_de_ajustar.md` con slides M5 y conservar en ambos el mismo ejemplo de resultado próximo al límite, regla acordada y riesgo de decisión. Si el ejercicio O₃ ya está en slides y no en página canónica, sincronizarlo allí como nota, no sumar minutos. NOx puede quedar como transferencia oral breve. **Refuerzo opcional de sincronización**.

### 2. Prioridad alta — Reporte de decisión: contenido cubierto; sincronizar campos

**Fuente:** `metrology_measure_uncer_c09.pdf`, §§9.1–9.3, PDF pp. 1–3; `asq_metrological_handbook_c21.pdf`, “Specifications”, PDF pp. 1–2; `asq_metrological_handbook_c30.pdf`, discusión de reglas, PDF pp. 1–4. Se examinan tolerancia, incertidumbre que cruza límites, resultados inconclusos y elección de criterio.

**Ya existe:** M7 exige mensurando, unidad, cobertura, condiciones, alcance y limitaciones; M5 exige límites explícitos. `paginas/M7_06...`, `M5_04...`, `SOL_M5.md` y plantillas ya cubren parte de ello.

**Estado:** los campos de reporte y decisión están cubiertos en M5/M7 y la plantilla. El c09 añade ejemplos de información del certificado y de criterio de aceptación; la oportunidad es sincronizar esos elementos en una sola lista de revisión, no crear contenido ausente.

**Destino/propuesta:** cotejar la lista de reporte en M7-06 y las slides M7; mantener los mismos campos para requisito, regla, resultado/U, decisión y limitación. La plantilla puede enlazar al campo existente. No requiere actividad ni tiempo adicional; **solo sincronización documental**.

### 3. Prioridad media — Convertir trazabilidad en cadena con evidencia y alcance

**Fuente:** `metrology_measure_uncer_c02.pdf`, §§2.1–2.4, PDF pp. 1–10; `asq_metrological_handbook_c19.pdf`, “A General Understanding of Metrology”, PDF p. 1. Son panoramas de estructura metrológica, confiabilidad, comparabilidad y uso de mediciones.

**Ya existe:** M1 tiene SRP, patrones de transferencia y analizador; E14 recorre la cadena documental; el manual de curso ya describe certificados e incertidumbres.

**Estado:** M1 y E14 ya abordan cadena y evidencia. Los fragmentos son generales y no justifican una nueva unidad O₃/NOx; sirven como respaldo conceptual y como verificación de sincronización de los ejemplos locales.

**Destino/propuesta:** en `paginas/M1_03_3_3_la_cadena_documentada_e_ininterrumpida_9_a_14_min.md`, añadir una pregunta de transferencia: “¿qué documento demuestra el valor asignado, su incertidumbre, las condiciones y la continuidad hasta este analizador?”. Usar certificado del patrón de transferencia O₃ y, en la vía NOx, trazabilidad de mezcla NO/span y calibrador; identificar dato faltante en un expediente ficticio. **Opcional** como pregunta de discusión o incorporación a E14, sin ampliar sesión.

### 4. Prioridad media — Explicar incertidumbre de regresión/predicción frente a residuo observado

**Fuente:** `asq_metrological_handbook_c20.pdf`, métodos/sistemas y capacidades (PDF pp. 1–3 de este extracto); `asq_metrological_handbook_c27.pdf`, correlación y ajuste lineal (PDF pp. 10–11); `metrology_measure_uncer_c03.pdf`, estadística descriptiva y distribuciones (PDF pp. 6–18). La revisión encontró tratamientos estadísticos generales, no modelo de analizador ambiental particular.

**Ya existe:** M5 calcula pendiente/intercepto por ciclo, residuos, deriva y declara límites de cobertura; datos multipunto O₃ en E02. Slides M5 ya enuncian que regresión no cubre incertidumbre de predicción.

**Estado:** M5 declara que residuos/regresión no cubren incertidumbre de predicción ni toda dependencia con nivel; E02 aporta datos multipunto. El material ASQ explica estadística general, no la incertidumbre de una calibración de analizador. Conviene tratarlo como refuerzo visual del límite ya declarado, no como carencia de contenido.

**Destino/propuesta:** si se prepara una revisión de slides, reforzar M5-03 con un gráfico de los tres ciclos ya usados (o punto sintético O₃): nube, recta, banda de predicción y punto objetivo. En NOx, usar respuesta NO/span o eficiencia solo si el dataset permite ajuste pertinente; no extrapolar el ejemplo de calibración O₃ a NOx sin explicitarlo. **Opcional** como figura de reemplazo de una explicación ya presente.

### 5. Prioridad media — Usar comparación interlaboratorio como evidencia externa, sin confundirla con presupuesto

**Fuente:** `asq_metrological_handbook_c23.pdf`, “Proficiency Testing / Interlaboratory Comparisons / Measurement Assurance”, PDF pp. 1–2; `asq_metrological_handbook_c20.pdf`, capacidades/uso de datos, PDF pp. 3–5. Alcance limitado a extractos breves.

**Ya existe:** M7 usa el caso KRISS/BIPM 2024 como comparación entre SRP y validación externa, y la práctica E15 plantea transferencia breve a NOx.

**Estado:** M7 ya usa KRISS/BIPM como comparación y validación externa. No hay contenido faltante; cabe una nota de precisión sobre qué evidencia aporta el acuerdo interlaboratorio, sin convertirlo en un término automático del presupuesto.

**Destino/propuesta:** en `paginas/M7_01...` o M7-06, una frase de instructor y pregunta de contraste del caso KRISS; alternativamente una nota de 1 minuto en solución M7. **Opcional**, no añadir cálculo ni actividad extensa.

### 6. Sin ampliación — Redondeo y decisión ya cubiertos

**Fuente:** `metrology_measure_uncer_c03.pdf`, §3.1, PDF pp. 1–2 (cifras significativas y redondeo). El capítulo ASQ c27 se centra en estadística y regresión; no se usa como fuente para una regla de redondeo.

**Ya existe:** M7 enseña reporte y cifras de incertidumbre; las soluciones y hojas de cálculo mantienen cifras guardadas para cálculo.

**Ya existe:** `paginas/M7_06...` establece redondear U a una o dos cifras significativas y el resultado a la misma posición; también separa resultado metrológico de decisión de conformidad. Slides M7 y SOL_M7 desarrollan redondeo y discrepancia. El c03 (§3.1, PDF pp. 1–2) respalda el principio general. **No se propone ampliación.**

### 7. Sin hallazgo de ampliación — Repetibilidad, propagación, calibración y solución de ejercicios

**Fuente:** `metrology_measure_uncer_c04.pdf` §§4.1 (PDF pp. 1–2), `c05.pdf` cap. 5 (pp. 1–15), `c06.pdf` cap. 6 (pp. 1–7), `c07.pdf` cap. 7 (pp. 1–11), `c10.pdf` respuestas (pp. 1–9); `asq_metrological_handbook_c05.pdf` procedimientos (pp. 1–5) y `c29.pdf` incertidumbre (pp. 1–5).

Estos fragmentos desarrollan medición directa/indirecta, dispersión, propagación, calibración frente a ajuste/verificación, documentación y flujo de incertidumbre. Son contenidos ya cubiertos por M2–M5, M7, plantillas, solucionarios y protocolos E01/E02/E14/E15. No se recomienda trasladar ejemplos de magnitudes industriales al contexto ambiental ni añadir teoría redundante.

## Alcance y límites de esta revisión

Se revisaron todos los PDF enumerados, incluidos los 18 inventariados; en capítulos breves se leyó el texto completo extraído y en capítulos más extensos se comprobó el índice/encabezados y las páginas pertinentes al tema. La extracción mostró advertencias de fuentes PDF en algunos archivos; no impidieron leer el texto, pero fórmulas/figuras deben cotejarse visualmente antes de citar literalmente. La propuesta se limita a oportunidades compatibles con la jornada teórica de 9 h; las actividades instrumentales nuevas, si se desean, corresponden a práctica aparte y requerirían rediseñar agenda/logística. No se consultaron fuentes web ni se validó vigencia normativa.
