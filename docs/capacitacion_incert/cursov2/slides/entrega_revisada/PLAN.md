# Plan de elaboración de slides — M1 y M2

Fecha: 2026-09-08. Alcance: materiales de `cursov2`, con un documento Markdown y una presentación PPTX por módulo. Este plan precede a la redacción y se ejecuta sin una aprobación adicional, conforme a la solicitud.

## 1. Planificación y fuentes

Sol revisó M1 y Luna revisó M2. Se utiliza el módulo para los objetivos, duración, ejercicio y cierre; sus páginas para el desarrollo expositivo; el handout para integrar las explicaciones donde se enseñan; y `SOL_M1.md` o `SOL_M2.md` para la resolución. La integración condensa repeticiones y conserva las ideas, consignas y criterios de valoración.

| Documento | Secuencia y fuentes |
|---|---|
| `M1_trazabilidad_slides.md` | Apertura; cinco páginas M1 en orden; handout §§1.1, 1.3–1.5 y apoyo §4.3; ejercicio «dibujar la cadena propia»; solucionario de SOL_M1; transición a M2. |
| `M2_modelo_medicion_slides.md` | Apertura; cuatro páginas M2 en orden; handout §§1.1–1.2, 3.2, 4.1, 4.3–4.4; ejercicio de sensibilidad y mensurando; solucionario de SOL_M2; transición a M3. |

Las fuentes están en `../../modulos/`, `../../paginas/`, `../../handout/` y `../../modulos/soluciones/` desde esta carpeta de entrega. Se conservarán referencias precisas por diapositiva en las notas del presentador. Los documentos del curso son la fuente de esta adaptación; no se plantea una actualización normativa.

## 2. Redacción

La asignación corresponde al modelo real del subagente: `gpt-5.6-sol` para planificación pedagógica, integración de fuentes, redacción y revisión técnica de M1 y M2; `gpt-5.6-luna` para conversión, conteos, enlaces y comprobaciones estructurales. Sol validará la planificación inicial de M2 y cualquier borrador elaborado por Luna antes de considerarlos definitivos.

Sol redactará y revisará técnicamente ambos módulos en archivos separados. Luna apoyará la conversión y las comprobaciones mecánicas. Este reparto incorpora la preferencia del usuario por reservar el trabajo de contenido al modelo más capaz. Cada `##` inicia una diapositiva: título breve y exactamente un párrafo visible centrado en una idea. Las ecuaciones irán dentro del párrafo cuando expresen esa misma idea. Objetivo editorial: 25–65 palabras por párrafo, máximo 75; se permiten párrafos más breves para fórmulas o transiciones. No se usarán listas o tablas visibles para comprimir varias ideas. Las fuentes, los tiempos y los apoyos docentes irán en bloques `::: notes`.

M1 desarrollará trazabilidad del resultado, mensurando compatible, generación dinámica, diferencia generador/fotómetro, evidencia en cada enlace, jerarquía N1–N2–N3 opcional–analizador, incertidumbres del patrón/analizador/transferencia, doble conteo, correcciones y fallas. El ejercicio conservará los tiempos 4+4 min, todos los campos documentales, P/A/T, C/F y la regla «por confirmar». El solucionario mostrará las variantes de cadena, los controles, las respuestas de revisión y los criterios de logro.

M2 desarrollará observaciones ópticas, transmitancia, Beer–Lambert, especificación del mensurando, modelo molecular, unidades, condiciones físicas, fronteras, factores y términos adicionales, las cinco derivadas y su interpretación, fuentes y contribuciones constantes/proporcionales. Integrará el tratamiento rectangular de resolución sin anticipar todo M3. El ejercicio conservará los cinco datos numéricos, las ocho tareas y la comprobación opcional por perturbación. El solucionario mostrará derivaciones, sustituciones, unidades, contribuciones, comparación, mensurando, T/P y una fuente adicional coherente.

Se precisa en M2 que, cuando D tiende a 1, aumenta la sensibilidad relativa; la derivada absoluta respecto de D permanece finita bajo las demás entradas fijas. No se confundirá el coeficiente de absorción macroscópico con la sección eficaz molecular.

## 3. Tiempos y orden de presentación

| Módulo | Exposición de las páginas | Actividad y revisión |
|---|---|---|
| M1 | 0–4, 4–9, 9–14, 14–20 y 20–27 min | 27–35 min: 4 min para construir y 4 min para revisar. |
| M2 | 0–10, 10–21, 21–29 y 29–36 min | 36–48 min: 2 min de mensurando, 5 de cálculo, 3 en parejas y 2 de puesta en común. |

El solucionario completo queda después de todas las consignas. Sirve como apoyo de revisión o consulta posterior; proyectar y explicar todas sus diapositivas exigiría tiempo adicional. Los minutos de las notas describen bloques, no se asignan completos a cada diapositiva. La cantidad final se ajustará a la cobertura y a la regla de una idea, aproximadamente 40–55 para M1 y 45–60 para M2.

## 4. Revisión y conversión

Sol y el agente principal revisarán el contenido: fuentes cubiertas, una idea por párrafo, ejercicio antes de soluciones, corrección de fórmulas/unidades y ausencia de resultados inventados. Luna se ocupará de comprobaciones mecánicas de estructura y conversión. Se corregirán los hallazgos antes de exportar.

Se comprobó que Pandoc 3.7.0.2 ya está instalado y operativo; se reutiliza, por lo que no hace falta instalarlo de nuevo. Se preparará una plantilla común 16:9, con tipografía legible, y un script reproducible de conversión. Todos los entregables y archivos auxiliares permanentes se guardarán en esta carpeta.

La verificación incluirá estructura Markdown, correspondencia de cantidad y títulos MD/PPTX, notas del presentador, ecuaciones editables, integridad de los archivos y apertura/exportación con LibreOffice. Se revisarán imágenes de diapositivas representativas, especialmente fórmulas y párrafos largos. Un subagente revisará también la conversión y las comprobaciones.

## 5. Entregables

Se entregarán este plan; los dos Markdown; los dos PPTX; la plantilla y el script de conversión; instrucciones de uso; y un registro de validación con cobertura, resultados y límites de la revisión.

## 6. Ejecución y entrega final

Se completaron 58 diapositivas para M1 y 68 para M2, ampliando la estimación inicial para conservar una idea por párrafo. Ante ediciones concurrentes en la carpeta superior se aisló la entrega en `slides/entrega_revisada`. Sol alcanzó el límite de uso durante la elaboración; el agente principal completó la redacción y revisión técnica de ambos documentos, conservando el trabajo disponible de Sol. Luna apoyó la conversión y las comprobaciones mecánicas. El registro [VALIDACION.md](VALIDACION.md) informa las verificaciones finales y la compatibilidad de las ecuaciones.

## 7. Ampliación ejecutada el 2026-09-09

Se incorporaron los objetivos explícitos solicitados: M1 queda en 62 diapositivas y M2 en 73. Se ejecutó el [plan de M3](PLAN_M3.md), con 82 diapositivas siguiendo la referencia de `slides_test_a`. Sol completó contenido y revisión técnica de M3; Luna realizó conversión y comprobaciones mecánicas. Se regeneraron los tres PPTX, sus PDF y el registro de validación.
