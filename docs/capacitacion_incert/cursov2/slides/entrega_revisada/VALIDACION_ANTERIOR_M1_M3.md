# Validación de la entrega M1, M2 y M3

Fecha: 2026-09-09. Estado: documentos completos, convertidos y verificados.

## Estructura y conversión

| Comprobación | M1 | M2 | M3 |
|---|---|---|---|
| Diapositivas MD = PPTX = páginas PDF | 62 | 73 | 90 |
| Un encabezado `##` y un párrafo visible por slide | 62/62 | 73/73 | 90/90 |
| Objetivos explícitos | 5 | 6 | 5 |
| Notas del presentador conservadas | 62 | 73 | 90 |
| Máximo de palabras por párrafo, según AST Pandoc | 37 | 41 | 43 |
| Ecuaciones OMML editables conservadas | 4 | 100 | 73 |
| Ejercicio antes del solucionario | 36–45 antes de 46–61 | 47–55 antes de 56–72 | 53–62 antes de 63–80 |

Pandoc 3.7.0.2 exportó sin advertencias con `--fail-if-warnings`. El script `verificar.py` comprobó igualdad de títulos y texto visible entre MD/PPTX, cantidad de ecuaciones por diapositiva, integridad ZIP/XML, fuentes locales enlazadas y relación 16:9. Luna comprobó además la estructura Markdown y la presencia de las fuentes y consignas previstas.

## Cobertura documental

| Fuente | Integración |
|---|---|
| Módulo M1 §§1–2 | Apertura, objetivos y materiales/tiempos en notas. |
| Páginas M1-01 a M1-05 | Trazabilidad del resultado, generación dinámica, cadena, jerarquía y tres incertidumbres, en el orden original. |
| Handout M1 §§1.1, 1.3–1.5 y 4.3 | Mensurando, corrección/falla, estándar/expandida, competencia y validez de calibraciones, fuentes comunes y doble conteo. |
| Módulo M1 §4 | Actividad 4+4 min, niveles reales, datos y vacíos, evidencia en flechas, estabilidad, P/A/T, C/F y tres preguntas de revisión. |
| SOL_M1 §§2–5 | Cadenas con y sin Nivel 3, campos de instrumentos/enlaces, incertidumbres, controles, respuestas y criterios de logro. Los errores frecuentes se integran en las explicaciones y criterios. |
| Módulo M2 §§1–2 | Apertura, objetivos y materiales/tiempos en notas. |
| Páginas M2-01 a M2-04 | Absorción, mensurando, modelo molecular, condiciones, cinco derivadas, fuentes físicas y contribuciones constantes/proporcionales. |
| Handout M2 §§1.1–1.2, 3.2, 4.1, 4.3–4.4 | Fronteras y modelo, resolución rectangular, sensibilidades, doble conteo y datos de cada fila del presupuesto. |
| Módulo M2 §4 | Cinco datos numéricos, ocho tareas, frase completa del mensurando y comprobación opcional por perturbación. |
| SOL_M2 §§2–5 | Derivadas, sustituciones, contribuciones, comparación, signos, mensurando/fronteras, T/P, fuente adicional, criterios y redondeo. |
| Cierres de ambos módulos | Transiciones M1→M2 y M2→M3 después del solucionario. |

M3 integra los cinco objetivos del módulo, las páginas M3-01 a M3-04 y el handout §§1.3, 2.1–2.4, 3.1–3.4 y 4.1–4.4. Conserva las consignas completas del ejercicio Sabio, las conversiones y respuestas de SOL_M3, los criterios de logro, los diez errores frecuentes y la transición a M4. Los resultados del ejercicio aparecen después de todas sus consignas.

Las notas enlazan las páginas y apartados locales usados. Las referencias externas se conservan como atribuciones del curso; no se realizó una actualización normativa ni se modificaron las fuentes originales.

## Precisiones técnicas

Se distingue la incertidumbre del valor transferido, que puede contener la del patrón, de nuevas contribuciones independientes: P/A/T sirve para ubicar efectos y no implica sumar tres cifras sin comprobar su cobertura.

Se aclara que, al tender D a 1 con las demás entradas fijas, diverge la sensibilidad relativa c_D/x, mientras la derivada absoluta c_D permanece finita. Se conservan la distinción entre alfa macroscópico y sigma molecular, temperatura en kelvin, presión absoluta y coherencia de unidades.

El recálculo independiente de M2 obtuvo c_T = 0.3354016435; c_P = −0.9869232667; u_T = 0.0503102465 nmol/mol; u_P = 0.0493461633 nmol/mol. La diferencia es 0.0009640832 nmol/mol y la razón 1.0195371457. La diapositiva de presión informa 0.04935 con cinco decimales y documenta en notas que el 0.0494 de la fuente resulta de redondeos sucesivos. No se pide ni se presenta una combinación de ambas como incertidumbre total.

## Apertura y revisión visual

LibreOffice 26.2.5.2 abrió los tres PPTX y exportó PDF de 62, 73 y 90 páginas. La extracción de texto y coordenadas de las 225 páginas no detectó páginas vacías, texto fuera del lienzo ni solapamiento entre los bloques de título y contenido según sus cajas extraídas.

La revisión visual previa de M1/M2 se complementó con muestras de sus nuevos objetivos. En M3 se inspeccionaron la media, la desviación estándar y las soluciones de linealidad y varianza combinada, sin cortes ni desbordes visibles. Esta inspección por muestras no equivale a revisar visualmente cada diapositiva.

La versión de LibreOffice disponible no muestra las ecuaciones a14:m de Pandoc directamente. Por ello los PPTX incluyen `mc:Fallback` con texto matemático formateado, además del `mc:Choice` original con OMML editable. La inspección visual corresponde a esa representación alternativa; no se ejecutó Microsoft PowerPoint. La integridad del contenido nativo de PowerPoint se verificó mediante XML y correspondencia con el Markdown.

## Organización y límites

La entrega queda en `slides/entrega_revisada` para evitar sobrescribir ediciones concurrentes observadas en la carpeta superior. Esas otras versiones no forman parte de esta validación. Durante la elaboración inicial de M1/M2, Sol alcanzó su límite de uso; el agente principal completó esos documentos, con comprobaciones mecánicas de Luna. Sol pudo completar posteriormente la redacción y revisión de M3.

Los tiempos originales son tiempos de bloque. Proyectar y explicar cada diapositiva del solucionario completo requiere tiempo adicional; el material permite seleccionar respuestas para la revisión breve y consultar el resto después.

## Revisión de M3 y actualización de objetivos

`gpt-5.6-sol` completó la redacción y revisión técnica de M3. `gpt-5.6-luna` adaptó los scripts, convirtió el documento y comprobó su estructura. El agente principal integró la entrega y añadió los cinco objetivos de M1 y los seis de M2, uno por diapositiva.

Se revisaron la clasificación A/B por método de evaluación, los supuestos para RMS, la distinción entre dispersión e incertidumbre de la media, la autocorrelación, los divisores de distribuciones, las sensibilidades y la cobertura antes de combinar. El supuesto de ruido normal con media cero se declara didáctico. La pregunta hipotética de precisión intermedia se responde sin inventar un nuevo total.

El recálculo independiente del caso Sabio dio componentes de 0.6000000000, 0.5773502692, 1.1547005384 y 0.6928203230 ppb; la incertidumbre combinada es 1.5832456116 ppb bajo independencia y sensibilidades unitarias. La varianza se calcula sin redondeos intermedios. El JSON adjunto recoge las comprobaciones actuales de los tres módulos.

## Separadores de sección

Se agregaron ocho diapositivas de separación en M3: cuatro páginas de teoría, ejercicio, solucionario, errores y cierre. Se conservan las 82 diapositivas previas, los cinco objetivos y las 73 ecuaciones editables. El PPTX y el DOCX se regeneraron desde el Markdown actualizado. Sol contrastó las cuatro páginas fuente y confirmó cobertura conceptual sin omisiones relevantes; el material es una adaptación, no una transcripción literal del libreto.

La vista previa actualizada de M3 contiene 90 páginas. Se comprobó el separador de la sección 3.1 visualmente y se repitió la comprobación de cajas de texto de las 225 páginas de los tres módulos, sin incidencias.

DOCX: Pandoc exportó sin advertencias; se verificaron integridad ZIP/XML, correspondencia de los 90 encabezados con el Markdown, 73 ecuaciones OMML y presencia de las notas fuente. La regeneración y comprobación final del DOCX las completó el agente principal: el subagente Luna asignado permaneció pendiente de iniciar.
