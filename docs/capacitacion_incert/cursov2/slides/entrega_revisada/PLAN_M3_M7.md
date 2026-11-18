# Plan de elaboración y revisión — M3 a M7

## Alcance y entrega

Se elaboran M4, M5, M6 y M7 y se revisa M3. Para cada módulo se entrega Markdown, PPTX y DOCX en esta carpeta, tras revisar contenido y conversión. Se conservan objetivos explícitos y separadores de sección. La referencia editorial es `../../slides_test_a/M1_trazabilidad_slides.md` y el formato de M3 en esta carpeta.

## Secuencia editorial

Cada diapositiva contiene un encabezado `##` y un único párrafo visible centrado en una idea. Los separadores llevan `{.separador}` y una frase introductoria. Objetivo: párrafos breves, hasta 75 palabras y títulos hasta 65 caracteres; ecuaciones dentro de `$...$`, nunca en títulos. Las notas `::: notes` conservan enlaces locales a fuentes, supuestos y tiempos del bloque.

Cada documento sigue apertura, objetivos específicos (uno por diapositiva), páginas del módulo con handout integrado donde corresponde, todas las consignas y datos del ejercicio, luego su solucionario completo, errores y cierre. Las páginas que ya corresponden al trabajo o síntesis posterior se ubican en esos bloques, evitando anticipar respuestas. El solucionario completo sirve también para consulta posterior; no se atribuye a cada slide el tiempo íntegro de su bloque.

## Fuentes y decisiones por módulo

| Módulo | Fuentes obligatorias | Integración y revisión |
|---|---|---|
| M3 | Módulo, cuatro páginas, handout GUM y SOL_M3 | Mantener cobertura; trasladar la explicación FS/setpoint al ejercicio, en español y con datos claramente identificados como propios del caso. |
| M4 | Módulo, cinco páginas, handout GUM y SOL_M4 | Presupuesto del analizador, fuentes y cobertura, revisión crítica Thermo/APOA, clasificación de supuestos, conversiones y presupuesto del ejercicio. |
| M5 | Módulo, cinco páginas, handout GUM y SOL_M5, datasets enlazados | Verificación/calibración, corrección de referencia, regresión por ciclo, deriva, cobertura y conformidad. La quinta página es síntesis posterior al ejercicio. |
| M6 | Módulo, cuatro páginas, handout NO/NOx y GUM pertinente, SOL_M6, datasets enlazados | Mensurando, convertidor, GPT, interferencias, covarianza y reconstrucción informativa del Anexo F; preservar límites de evidencia. |
| M7 | Módulo, seis páginas, handout GUM pertinente y SOL_M7, datos enlazados | Taller integrador, SRP27, covarianza, cobertura y reporte; páginas de equipos y revisión cruzada pertenecen al ejercicio y su cierre. |

Se definen abreviaturas y conceptos antes de usarlos. Todo valor particular se rotula como ejemplo, dato del ejercicio o resultado del solucionario. No se inventan datos, resultados de conformidad ni evidencia documental. Las discrepancias entre fuentes se explican en notas y se resuelven mediante recálculo cuando sea posible, sin modificar las fuentes del curso.

## Etapas y asignación de subagentes

1. Planificación y redacción: subagentes `gpt-5.6-sol` integran M4/M5 y M6/M7 a partir de todas sus fuentes; el agente principal revisa M3 y la coherencia editorial.
2. Preparación técnica: `gpt-5.6-luna` adapta conversión y validación a M3–M7, incluyendo DOCX, mientras Sol elabora los documentos.
3. Revisión: Sol realiza revisión de cobertura y coherencia técnica; el agente principal verifica cálculos y puntos sensibles. Luna comprueba estructura, enlaces, correspondencia de contenido y ecuaciones.
4. Conversión y entrega: tras corregir hallazgos, Pandoc genera PPTX y DOCX; se verifican los paquetes y se abren vistas previas con LibreOffice. Se actualizan índice y registro de validación con resultados reales y límites de la inspección.

Pandoc ya está disponible; se reutilizan la plantilla 16:9 y el mecanismo que conserva OMML editable con alternativa de lectura en PPTX. El DOCX conserva las notas fuente. La revisión visual usa muestras representativas y comprobación de límites del texto; no sustituye una prueba en Microsoft PowerPoint.

## Hallazgos durante la revisión

- M3: se retiraron las dos diapositivas aisladas FS/setpoint; ambos conceptos se definen en las consignas del caso Sabio. Se explican las siglas PDF y RMS al introducirlas.
- M4: se conserva el caso didáctico y se auditan sus entradas; el recálculo confirma varianza 3.0632 y U aproximadamente 3.5004 ppb.
- M5: las regresiones sobre las 24 observaciones originales confirman los resultados de SOL_M5.
- M6: el módulo contiene advertencias posteriores D4 y D6 que no aparecen en SOL_M6. El diagnóstico histórico del dataset debe distinguirse del diseño corregido de E04 y del cálculo de E07; no se interpreta el dataset original como predicción física válida. La tabla rediseñada E04 da pendiente 0.970 e intercepto aproximadamente 0.40 (0.398 con los datos redondeados). Para Anexo F se adopta lo publicado: Σu²=30.4 (nmol/mol)², u_c=5.5 nmol/mol, U=11.0 nmol/mol y W=10.6 % (BS EN 14211:2012, F.4, p. física 90).
- M7: la consigna exige una o dos cifras significativas en U. Se conserva U sin redondear para el cálculo, pero se reporta (100.1 ± 1.2) nmol/mol; el reporte 100.12 ± 1.24 del solucionario fuente usa tres cifras en U y se documenta esa diferencia.

Los recálculos independientes están en `recalculo_M4_M7.json` y pueden repetirse con `recalcular_M4_M7.py`.

## Ejecución completada

M3:88; M4:95; M5:150; M6:118; M7:85 diapositivas. Los cinco módulos tienen MD, PPTX y DOCX revisados, con vistas previas PDF. Sol redactó M4–M7 y revisó nuevamente M4; Luna preparó scripts y verificó M3. El agente principal completó las revisiones y conversiones restantes tras los límites de uso de los subagentes. Consulte README.md, COBERTURA_M3_M7.md y VALIDACION.md para la entrega actual.
