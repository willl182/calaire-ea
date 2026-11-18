# Revisión del discurso · presentacion_SOL_M5

Fuente revisada: `modulos/soluciones/SOL_M5.md`. Archivo corregido: `presentacion_SOL_M5.md`. Salida: `presentacion_SOL_M5.pptx` (regenerado con `pandoc … --reference-doc=slides/plantilla_cursov2.pptx --slide-level=2`).

## Verificación

| Criterio | Resultado |
|---|---|
| (a) `::: notes` con **Discurso:** de 50–120 palabras y `Fuente` al final | 49/49 diapositivas de contenido cumplen. Rango de discurso: 60–85 palabras. |
| (b) Secuencia lógica y frases puente | Hoja de ruta (6 pasos) → bloques "Paso 1…6" anunciados en las notas → síntesis → resultado final. Verificado que ningún resultado aparece antes de su cálculo (ver cambio 2). |
| (c) Redacción hablada, es-CO, ortografía | Revisado por lectura completa. Sin errores ortográficos detectados. |
| (d) Números del discurso vs. SOL_M5 | 84 cifras distintas en las notas; todas aparecen literalmente en `SOL_M5.md`. Las cifras clave (X, d, residuos, pendientes, interceptos, s_m, s_b, máximos, ceros, GUM y EN) se revisaron además por contenido. |
| (e) Texto visible ≤45 palabras, sin `---` interiores | 49/49 cumplen. La diapositiva Síntesis pasaba de 45 (52) y se recortó a 43. Sin separadores `---` dentro de las diapositivas (solo el bloque YAML). |
| Regeneración PPTX | Sin avisos de pandoc (exit 0). 49 `notesSlide` con **Discurso** y **Fuente**. 50 diapositivas: la portada procede del YAML. |

## Cambios realizados

1. **Síntesis (visible):** recortada de 52 a 43 palabras; mismo contenido, sin cambiar cifras.
2. **Orden:** las diapositivas "Criterio de conformidad · puntos" y "· ciclos" pasaban después de "Ejemplo a 20 · diferencia y regla", que ya aplicaba el límite de 1.5 antes de presentarlo. Se movieron justo antes de "Paso 1", tal como indica SOL_M5 §1 ("fijado antes del análisis"). Se ajustó la frase puente de la diapositiva de ciclos ("Con estos criterios fijados, pasamos al paso uno.").
3. **Hoja de ruta (notas):** se añadió que se recordarán los criterios fijados antes del paso uno.
4. **El extremo alto (notas):** la frase "el nivel también coincide con el orden de medición" era ambigua. Ahora dice que 180 nmol/mol es el último punto ascendente de cada ciclo, por lo que no se puede separar nivel de orden.
5. **Resultado final (notas):** "Gracias; esa es la cadena…" pasó a dos oraciones.

## Pendientes y limitaciones (no corregidos)

- **Portada sin notas:** la diapositiva de título sale del YAML y pandoc no admite `::: notes` en ella. Si se exige discurso también en la portada, hay que añadir una diapositiva de presentación con notas o usar el título de la plantilla.
- **Separador decimal:** el texto usa punto decimal (0.97, 1.5 nmol/mol), igual que SOL_M5. Según la convención es-CO sería coma; no se cambió para no desalinear las cifras con la solución.
- **Enlaces a la memoria de cálculo:** no se añadieron referencias a hojas de `memoria_calculo_M5.xlsx`. No eran obligatorias.
- **Orden de bloques:** el GUM/EN (SOL_M5 §7) queda antes de la Síntesis, como en el documento actual. La Síntesis cierra la presentación según el brief.

No se hicieron commits de git. No se editaron archivos fuera de `presentacion_SOL_M5.md`, `presentacion_SOL_M5.pptx` y este informe.
