# Resumen de revisión del paquete HTML del curso

**Fecha de revisión:** 20 de octubre de 2026  
**Archivo revisado:** `curso_paquete_completo.html`  
**Generador:** `build_paquete_html.py`

## Resultado

El HTML reúne buena parte del curso, pero no ofrece acceso a todos los Markdown fuente que están disponibles. La comparación con una reconstrucción temporal también mostró que el HTML actual no coincide con el resultado del generador. La reconstrucción temporal pasó las validaciones automáticas del script; el archivo del repositorio se dejó intacto durante esta revisión.

## Contenido ya representado

- Diseño, handouts y libretos principales M1–M8.
- Páginas de exposición en `paginas/`.
- Ejercicios y protocolos de práctica declarados en el generador.
- Solucionarios principales M1–M7.
- Datasets, tablas de plantillas, código fuente R/Python y demostración MCM.

## Markdown fuente pendiente de incorporar o enlazar

### Fuentes de diapositivas

Los siete Markdown de diapositivas no están integrados en el HTML:

- `slides/entrega_revisada/M1_trazabilidad_slides.md`
- `slides/entrega_revisada/M2_modelo_medicion_slides.md`
- `slides/entrega_revisada/M3_conceptos_gum_slides.md`
- `slides/entrega_revisada/M4_presupuesto_analizador_slides.md`
- `slides/entrega_revisada/M5_patrones_transferencia_slides.md`
- `slides/entrega_revisada/M6_no_nox_quimioluminiscencia_slides.md`
- `slides/entrega_revisada/M7_taller_slides.md`

También están pendientes estos Markdown de presentaciones complementarias:

- `slides/entrega_revisada/comparacion_directa_analizadores_M4.md`
- `presentacion_SOL_M3.md`
- `presentacion_SOL_M3_plus.md`
- `presentacion_SOL_M4.md`

### Solucionarios complementarios

No se incluyen en la sección de instructor:

- `modulos/soluciones/SOL_M3_plus.md`
- `modulos/soluciones/SOL_M6_TipoB_NOx.md`

### Página M6-05

Hallazgo original: el HTML no reflejaba la página de lectura crítica de fichas NOx (hoy `paginas/M6_04_3_4_lectura_critica_fichas_nox_0_45_a_0_55_acumulado_0_55_10_min.md`). Resuelto: el paquete regenerado la incluye.

## Documentos auxiliares

Los planes, informes de cobertura y validación de `slides/` describen el proceso de elaboración. No son guiones ni ejercicios para participantes, así que su inclusión en el paquete del curso es opcional.

## Próximo paso recomendado

Actualizar y reconstruir el paquete para integrar los Markdown fuente de diapositivas y presentaciones complementarias, añadir los dos solucionarios y confirmar que M6-05 figure en el HTML final. Mantener esos materiales identificados por separado de los PPTX/PDF y de la documentación interna del proceso.

**Alcance de esta revisión:** diagnóstico documental. No se modificó el HTML, el generador ni los materiales fuente.

## Estado: resuelto (2026-10-20)

Se actualizó el constructor y se regeneró `curso_paquete_completo.html`: incluye la página M6-05, los solucionarios complementarios SOL_M3_plus y SOL_M6_TipoB_NOx, y una sección separada con las fuentes Markdown de diapositivas y presentaciones complementarias. Se ajustaron los conteos a 40 páginas (M6: 5), las anclas únicas y la validación de fuentes; la generación completó las validaciones automáticas. README y control documental ahora describen la relación entre `paginas/`, `slides/entrega_revisada/`, `global/` y el HTML derivado, e inventarían los materiales complementarios verificados.
