# Revisión del discurso — presentacion_SOL_M7.md

Fecha: 2026-10-21. Revisor: Haiku 5.5 (Fase 2, discurso del presentador).
Fuente de verdad: `modulos/soluciones/SOL_M7.md`. Copia previa a la revisión: `/tmp/revdisc/original.md` (no versionada).

## Comprobaciones

| Criterio | Resultado |
|---|---|
| (a) Notas `::: notes` con `**Discurso:**` en las 44 diapositivas `##` | Cumple. Discursos entre 59 y 90 palabras (rango 50–120). Todas tienen línea `Fuente:` final. |
| (a) Portada (YAML) | Sin notas, igual que `presentacion_SOL_M4.md`: pandoc no genera notas para la portada. Queda como limitación conocida. |
| (b) Hoja de ruta → bloques → síntesis | Cumple tras corregir (ver abajo). Hoja de ruta de 6 pasos; Síntesis de 5 viñetas. |
| (b) Frases puente | Presentes en todas las diapositivas. |
| (b) Orden frente al SOL | Corregido: el SOL §5 (Welch–Satterthwaite) va antes que §6 (validación, alcance, NOx). |
| (c) Redacción | Corregidas expresiones poco habladas (ver abajo). Sin errores de tildes detectados en el discurso. |
| (d) Números | Coinciden con el SOL: 0.41, 0.28, 0.9971, 0.0046, −3.47×10⁻⁴, 0.404554, 0.162716, 0.078400, 0.211600, −0.069400, 0.383316, 0.619125, 1.23825, (100.1 ± 1.2), k = 2, cuadro de QC (7.1 %/1.5 ppb, 15.1 %/1.5 ppb, 96–104.1 %), E08 (0.20/0.75/1.65; 150.20/149.85/148.90), E02 (−0.210/−0.569/+0.629). |
| (d) Referencia a la memoria | `M7_Presupuesto` existe en `memoria_calculo_M7.xlsx`. |
| (e) Texto visible ≤45 palabras | Cumple (máximo 39). |
| (e) Separadores `---` | Solo los del YAML de cabecera. Ninguno entre diapositivas. |

## Cambios aplicados en presentacion_SOL_M7.md

1. **Orden:** la sección "Alcance del resultado" pasaba antes de "Welch–Satterthwaite" y "Validación externa". Ahora el orden es Welch–Satterthwaite → validación externa → alcance → NOx, igual que el SOL §5–§6 y que la hoja de ruta ("Validar, delimitar y dar seguimiento").
2. **Hoja de ruta:** el paso 5 no tenía diapositiva con su número. La diapositiva de validación pasa a titularse "Paso 5 de la hoja de ruta: validación externa".
3. **Paso 1 explícito:** el discurso de "Caso de estudio" anuncia el paso uno (mensurando y modelo).
4. **Título del paso 6:** "rúbrica, definición y presupuesto" no describía el contenido; ahora "rúbrica de evaluación".
5. **Puentes:** se reescribieron las frases de unión de Welch → validación → alcance para que coincidan con el nuevo orden. Ya no dicen "pasamos al paso cinco" en el alcance.
6. **Redacción:**
   - "resto 0.069400 por el signo de la covarianza" → "resto 0.069400, porque la covarianza es negativa".
   - "más-menos" → "más o menos" (dos veces).

## Observaciones no corregidas

- **Separador decimal:** el deck usa punto decimal (0.41, 7.1 %), igual que el SOL y el resto de la serie. Si se quiere la coma decimal de es-CO, es un cambio transversal, no solo de este deck.
- **Portada sin notas:** la limitación es de pandoc; si el instructor necesita discurso para la portada, debe agregarse como diapositiva de texto corto o en la hoja de ruta.
- **Redacción de algunas notas:** algunas frases son largas (p. ej., "Registro y decisión", 90 palabras). Cumplen el rango, así que no se recortaron.

## PPTX

Comando: `pandoc presentacion_SOL_M7.md -o presentacion_SOL_M7.pptx --reference-doc=slides/plantilla_cursov2.pptx --slide-level=2`

- Salida sin avisos; código de salida 0.
- Diapositivas: 44 (`ppt/slides/slide*.xml`).
- Notas: 43 `notesSlide` (la portada no tiene); todas contienen `Discurso`.
- Entradas `notesSlide` en el listado zip: 86, que incluyen los `.rels` de cada nota.

No se hizo commit de git. No se editaron archivos fuera de `presentacion_SOL_M7.md`, `presentacion_SOL_M7.pptx` y este informe.
