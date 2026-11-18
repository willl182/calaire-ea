# Qué se puede completar del curso con `docs_add`

Revisión realizada el 20 de octubre de 2026 por tres subagentes `gpt-6-luna`, con razonamiento `low`, y consolidada por el agente principal. Se distribuyeron los 57 PDF sin solapamiento: 13 de normas/GUM/aire, 26 de estadística y 18 de metrología aplicada. Cada lote cuenta con inventario y límites de lectura; se revisaron estructura y secciones pertinentes, no todas las páginas de todos los documentos. La comparación incluye módulos, páginas, handouts, soluciones, práctica y diapositivas revisadas.

El curso ya cubre sus fundamentos de incertidumbre. Los libros añadidos sirven principalmente para respaldar, ilustrar y sincronizar explicaciones existentes; no justifican agregar otro bloque de estadística o metrología a las 9 horas. Las oportunidades más concretas están en validación de datos, seguimiento de la calidad y contraste documental de los ejemplos de campo.

## Orden recomendado de trabajo

1. **Sincronizar el inventario y las versiones del curso.** `README.md` y `control_documental_md.md` afirman que no existen fuentes PPTX, aunque `slides/entrega_revisada/` ya contiene M1–M7 y sus Markdown. Revisar esa descripción y documentar la relación entre `paginas/`, las diapositivas, `global/` y los HTML. Mantener la fuente canónica declarada en `paginas/`, o cambiarla explícitamente antes de incorporar aportes. Esto evita duplicar explicaciones de regresión, cobertura, riesgo y redondeo que ya están desarrolladas.

2. **Completar un ejercicio de validación de datos O₃/NOx.** `USEPA - Appendix D Air Quality Handbook.pdf` contiene plantillas de objetivos de calidad y validación: O₃ en páginas físicas 5–7 y NO₂/NOx/NO en 11–13. Su índice anuncia NOx en p. 10, pero la tabla comienza realmente en p. 11. Propuesta para M7: seleccionar unas pocas filas y pedir que el participante identifique control, frecuencia, criterio, evidencia, acción y periodo de datos afectado. Distinguir una remisión al CFR estadounidense de una recomendación de la guía; el ejercicio no convierte esos criterios en obligaciones locales. El aporte es conectar el presupuesto con decisiones sobre la validez del dato.

3. **Conectar controles de calidad con revisión del presupuesto.** ISO/IEC 17025:2017, §§7.6–7.7, página física 21 del PDF local, permite organizar el vínculo entre evaluación de incertidumbre y seguimiento de validez. Propuesta para el cierre M7 y la práctica E15: una ficha breve de control, criterio, registro, tendencia, acción y motivo para revisar modelo/incertidumbre. Usar datos de deriva o verificaciones existentes; las frecuencias y criterios deben proceder del procedimiento aplicable. No crear una nueva sesión instrumental dentro del curso teórico.

4. **Cotejar y completar el contraste laboratorio/campo y periodo de promedio.** EN 14625:2012, anexos informativos F/G, comienzan en páginas físicas 77/85; EN 14211:2012, F/G, en 83/91. Propuesta para M4/M6: comparar supuestos y componentes que cambian entre evaluación horaria y 8 h para O₃, u horaria y anual para NO₂. Explicar el propósito del cálculo: demostrar un objetivo de desempeño bajo supuestos del ejemplo no equivale automáticamente a evaluar la incertidumbre de cada promedio real. Conservar la advertencia existente sobre la reconstrucción y redondeo del ejemplo NO₂. No copiar esos presupuestos como incertidumbre del equipo propio.

5. **Elegir pocos refuerzos visuales, por sustitución.** Si ayudan a impartir el curso, aprovechar un gráfico de residuos frente a nivel/tiempo y un ejemplo de pocas repeticiones para explicar cobertura. Ya existen las advertencias sobre R², s frente a s/√n, independencia, covarianza y k≈2. Se trata de mejorar su explicación o sincronizar versiones, sin tratarlos como temas ausentes ni sumar actividades obligatorias. SPC, regresión avanzada y mayor desarrollo de Monte Carlo pueden quedar como lectura de instructor o ampliación opcional.

## Qué no hace falta volver a desarrollar

Tipo A/B, distribuciones, sensibilidades, combinación, covarianza NO/NOx, trazabilidad, calibración frente a ajuste, residuos, redondeo y Monte Carlo opcional ya tienen cobertura. Los tres informes distinguen refuerzos de carencias técnicas; una mayor profundidad en un libro no implica que deba trasladarse al nivel de operadores.

La representatividad del muestreo puede reforzarse con una pregunta que distinga la concentración en celda de la concentración en el lugar/periodo de interés. Más lecturas no corrigen pérdidas de línea ni una selección inadecuada del punto de muestreo. El alcance del presupuesto debe mantenerse explícito; desarrollar incertidumbre de representatividad ambiental completa excede el presupuesto instrumental actual.

## Informes de respaldo

- [Normas, GUM y calidad del aire — 13 PDF](revision_docs_add_normas.md).
- [Estadística — 26 PDF](revision_docs_add_estadistica.md).
- [Metrología aplicada — 18 PDF](revision_docs_add_metrologia.md).

Los informes contienen destinos propuestos y referencias de respaldo. Algunas referencias normativas se verificaron únicamente por índice y se identifican así; antes de desarrollar procedimientos o cálculos a partir de ellas debe revisarse el apartado completo y sus figuras. Se corrigieron referencias de página incompatibles y se descartaron falsas ausencias al contrastar las diapositivas revisadas. Esta revisión usa documentos locales; no determina vigencia normativa actual.

Se añadieron únicamente estos informes y esta síntesis. No se incorporaron todavía las propuestas al contenido ni se regeneraron presentaciones o HTML; se respetaron los cambios previos del espacio de trabajo.
