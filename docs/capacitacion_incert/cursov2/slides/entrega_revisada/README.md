# Slides del curso v2 — Entrega revisada

M3–M7 están disponibles en Markdown, PowerPoint y Word. Cada módulo incluye objetivos, separadores, páginas y handout integrados, ejercicio y solucionario. M1 y M2 se conservan en esta misma carpeta.

| Módulo | Diapositivas | Markdown | PPTX | DOCX | Vista previa |
|---|---:|---|---|---|---|
| M1 | 62 | [MD](M1_trazabilidad_slides.md) | [PowerPoint](M1_trazabilidad_slides.pptx) | — | [PDF](vista_previa/M1_trazabilidad_slides.pdf) |
| M2 | 73 | [MD](M2_modelo_medicion_slides.md) | [PowerPoint](M2_modelo_medicion_slides.pptx) | — | [PDF](vista_previa/M2_modelo_medicion_slides.pdf) |
| M3 | 88 | [MD](M3_conceptos_gum_slides.md) | [PowerPoint](M3_conceptos_gum_slides.pptx) | [Word](M3_conceptos_gum_slides.docx) | [PDF](vista_previa/M3_conceptos_gum_slides.pdf) |
| M4 | 95 | [MD](M4_presupuesto_analizador_slides.md) | [PowerPoint](M4_presupuesto_analizador_slides.pptx) | [Word](M4_presupuesto_analizador_slides.docx) | [PDF](vista_previa/M4_presupuesto_analizador_slides.pdf) |
| M5 | 146 | [MD](M5_patrones_transferencia_slides.md) | [PowerPoint](M5_patrones_transferencia_slides.pptx) | [Word](M5_patrones_transferencia_slides.docx) | [PDF](vista_previa/M5_patrones_transferencia_slides.pdf) |
| M6 | 131 | [MD](M6_no_nox_quimioluminiscencia_slides.md) | [PowerPoint](M6_no_nox_quimioluminiscencia_slides.pptx) | [Word](M6_no_nox_quimioluminiscencia_slides.docx) | [PDF](vista_previa/M6_no_nox_quimioluminiscencia_slides.pdf) |
| M7 | 85 | [MD](M7_taller_slides.md) | [PowerPoint](M7_taller_slides.pptx) | [Word](M7_taller_slides.docx) | [PDF](vista_previa/M7_taller_slides.pdf) |

## Organización

| Módulo | Objetivos | Ejercicio | Solucionario |
|---|---:|---|---|
| M3 | 5 | 51–60 | 61–78 |
| M4 | 8 | 40–56 | 57–89 |
| M5 | 8 | 39–80 | 81–134 |
| M6 | 10 | 73–98 | 99–126 |
| M7 | 7 | 41–53 | 54–77 |

Los rangos incluyen los separadores correspondientes. Cada diapositiva tiene un título y un único párrafo visible; las notas conservan fuentes y tiempos. El DOCX es un documento de lectura continua que incluye esas notas, no una página por diapositiva.

M5 incluye las 24 filas originales del ejercicio y sus resultados desglosados. Los solucionarios completos y los datos detallados sirven también para consulta: la proyección de todo el material requiere más tiempo que la puesta en común prevista. Los tiempos pertenecen a bloques, no a cada diapositiva.

En M3, escala completa y punto seleccionado se definen dentro del ejercicio Sabio. En M6, los datos históricos y los diseños corregidos están diferenciados. En M7, el reporte final sigue las dos cifras significativas de incertidumbre que pide la consigna.

## Planificación, cobertura y revisión

- [Plan M3–M7](PLAN_M3_M7.md).
- [Cobertura de las 24 páginas fuente](COBERTURA_M3_M7.md).
- [Validación de la entrega](VALIDACION.md) y [resultados automáticos](validacion.json).
- [Recálculos M4–M7](recalculo_M4_M7.json) y [comprobaciones de las vistas previas](revision_visual_M3_M7.json).

Sol (`gpt-5.6-sol`) elaboró M4–M7 y realizó una segunda revisión de M4. Luna (`gpt-5.6-luna`) preparó conversión y validación de PPTX/DOCX y verificó M3. Tras alcanzar sus límites de uso, el agente principal completó la revisión editorial y técnica, las conversiones restantes y la comprobación final.

## Regeneración

Desde la raíz del repositorio, usando Pandoc y Python ya disponibles:

```bash
python docs/capacitacion_incert/cursov2/slides/entrega_revisada/convertir.py --modules M3 M4 M5 M6 M7
python docs/capacitacion_incert/cursov2/slides/entrega_revisada/verificar.py --modules M3 M4 M5 M6 M7
python docs/capacitacion_incert/cursov2/slides/entrega_revisada/recalcular_M4_M7.py
```

Los scripts usan por defecto M3–M7; `--modules M4` permite trabajar con uno solo. Para validar M1/M2 se los incluye explícitamente. La conversión genera PPTX y DOCX junto al Markdown. Las vistas previas PDF se exportan con LibreOffice después de convertir.

Los PPTX usan plantilla 16:9, Liberation Sans, títulos de 32 pt y cuerpo de 24 pt. Conservan ecuaciones OMML editables y una representación alternativa de texto matemático para LibreOffice. No se sustituyen las ecuaciones por imágenes. La revisión visual corresponde a LibreOffice; no se ejecutó Microsoft PowerPoint.
