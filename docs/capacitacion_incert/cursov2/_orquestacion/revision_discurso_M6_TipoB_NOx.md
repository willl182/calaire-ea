# Revisión del discurso — presentacion_SOL_M6_TipoB_NOx.md

Fecha: 2026-10-21. Revisor: agente de discurso (Fase 2 del BRIEF).
Fuente de verdad numérica: `modulos/soluciones/SOL_M6_TipoB_NOx.md`.

## Resultado por criterio

| Criterio | Estado | Detalle |
|---|---|---|
| (a) Notas en las 50 diapositivas | Cumple | 50 bloques `::: notes`; todos abren con `**Discurso:**`; todos cierran con `Fuente:`. |
| (a) Discurso 50–120 palabras | Cumple | Verificado por script sobre el texto del discurso (sin `Ojo` ni `Pregunta`). |
| (b) Hoja de ruta → bloques → síntesis | Cumple | 5 pasos; la ruta sigue la secuencia del SOL §1→§8. Ningún resultado aparece antes de su cálculo. |
| (b) Frases puente | Cumple | Cada bloque enlaza con el siguiente. |
| (c) Redacción hablada, es-CO | Cumple | Se revisaron tildes y concordancias; no hubo errores que corregir fuera de los cambios listados abajo. |
| (d) Números del discurso vs SOL | Cumple | Se contrastaron todos: u_i, u_i², p_i (2.30, 8.51, 19.15, 34.04, 3.06, 12.26, 20.68), 3.9167, 1.979/1.98, U=3.958/4.0, W=3.96/4.0, comparativa APNA/42i/T200 (2.479/1.890/1.603; U 4.957/3.78/3.21). |
| (e) Texto visible ≤45 palabras | Cumple | Máximo: tabla "Presupuesto en orden de contribución" (~39 palabras sin marcado). Resto ≤36. |
| (e) Sin separadores `---` en el cuerpo | Cumple | Solo los dos del frontmatter. |
| Pregunta al grupo (máx. 1 cada ~5) | Cumple | Una sola (diapositiva de linealidad). |

## Cambios aplicados en presentacion_SOL_M6_TipoB_NOx.md

1. **Diapositiva "Incertidumbre estándar combinada"** — el bloque de notas empezaba con texto antes de `**Discurso:**`; se reordenó. Se añadió la referencia verificada a la memoria: `memoria_calculo_M6.xlsx`, hoja `TipoB_NOx` (existe en `xl/workbook.xml`).
2. **"Caso de estudio"** — se anuncia el paso uno de la hoja de ruta.
3. **"Ruido RMS"** — frase puente hacia la deriva de cero.
4. **"Deriva de cero en 24 horas"** — frase puente hacia la deriva de span.
5. **"Certificado del gas de calibración"** — frase puente hacia el presupuesto.
6. **"Comparativa: span y linealidad"** — corrección de cifra: T200 declara 0,5 % FS (no "menos de 0,5 %"), que equivale a 1,0 ppb en FS 200 ppb.
7. **"Comparativa de fichas: alcance"** — se anuncia el paso cinco de la hoja de ruta.

## Observaciones no corregidas (sin cambio de contenido)

- Los números de las tablas visibles usan punto decimal (0.30) y el discurso usa coma (0,30), como es habitual en español; no es un error, pero es una diferencia de notación deliberada.
- Las referencias `Fuente: [SOL_M6_TipoB_NOx](global/SOL_M6_TipoB_NOx.md), §n` apuntan a `global/`, que existe. Los números de sección (§1–§8) son los de la estructura del SOL.
- "Periodo" se mantiene sin tilde, igual que en el SOL.

## Regeneración del PPTX

Comando: `pandoc presentacion_SOL_M6_TipoB_NOx.md -o presentacion_SOL_M6_TipoB_NOx.pptx --reference-doc=slides/plantilla_cursov2.pptx --slide-level=2`

- Salida de pandoc: sin avisos (código de salida 0, sin stderr).
- Diapositivas de contenido: 50 (más la portada, 51 `slide*.xml` en el paquete).
- Partes `notesSlide*.xml`: 50, una por diapositiva de contenido, con sus rels.

## Restricciones respetadas

- No se hizo ningún commit de git.
- No se editó ningún archivo fuera de `presentacion_SOL_M6_TipoB_NOx.md` y su PPTX regenerado; este informe es el único archivo nuevo.
