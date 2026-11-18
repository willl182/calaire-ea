# Revisión de redacción — presentacion_SOL_M6.md

Fecha: 2026-10-20. Revisor: Haiku 5.5 (etapa 6, redacción).
Archivos tocados: `presentacion_SOL_M6.md`, `presentacion_SOL_M6.pptx` (regenerado), este informe. No se hicieron commits ni se editaron otros archivos.

## Resultado

- Diapositivas: 33 de contenido + portada = **34** (PPTX con 34 `ppt/slides/slideN.xml`).
- Pandoc sin avisos (exit 0, sin mensajes en stderr).
- Sin separadores `---` en el cuerpo (solo los dos delimitadores YAML).
- 33 `::: notes`, 33 con `Fuente:`.
- Ninguna diapositiva supera 45 palabras (conteo sin notas ni ecuaciones display).
- Tablas: 3 filas de datos cada una.

## Cambios

### Números y terminología

Todos los valores numéricos coinciden con `modulos/soluciones/SOL_M6.md` (intercepto, pendiente, residencias, ρ=0 y ρ=0.70, u_c, U, Σu²=30.4, W=10.6 %, 7884 h, 104→21, 2.08). No hubo cambios de cifras.

- Se añadió la unidad al intercepto de la tabla de rectas (nmol/mol).
- Encabezados de la tabla de residencia alineados con la fuente: "Residencia total (s)", "Decisión esperada".
- "Caso diferencial": se añadió "(adimensional)" a u(η), como en la fuente.
- Símbolos de canales en LaTeX: `NOₓ` dentro de `$...$` cambiado a `\mathrm{NO_x}` (el subíndice Unicode no es LaTeX válido y podía fallar en la conversión OMML).
- `\operatorname{cov}` cambiado a `\mathrm{cov}` (más compatible con la conversión a OMML).
- "F.15 adopta" → "F.15 adopta por defecto", como en la fuente.
- "gas o patrón" → "gas de calibración" (término de la fuente); "(presión)" aclarado para u_gp.
- "reemplaza" en lugar de "sustituye" para E.5/E.29, como en la fuente.
- "al equipo instalado" → "al equipo realmente instalado", como en la fuente.

### Redacción

- "La diferencia conserva el resultado solo cuando…" → "La diferencia solo es válida si…".
- "Se requieren regresión, repetición y trazabilidad…" → "Evaluar u(η) requiere…" (más directo).
- "Se ajusta la lectura NO₂ frente…" → "la lectura de NO₂".
- "No se vuelven a sumar…" → "No se suman otra vez…".
- "Conclusión": "la incertidumbre de canales domina el resultado relativo y la covarianza justificada la reduce…" → "los canales dominan la incertidumbre relativa; una covarianza justificada la reduce sustancialmente" (la fuente dice que domina y que cambia mucho; "reduce" es lo que muestran U = 3.222 → 1.800).

### Densidad y estructura

- "Limitaciones y cautelas" (46 palabras) dividida en dos diapositivas:
  - "Limitaciones del criterio de residencia" (2 % y 15 %; nota §3).
  - "Cautelas del Anexo F y del 15 %" (filas redondeadas y uso del 15 %; nota §5).
- "Rectas ajustadas por ciclo": el párrafo estaba después de la tabla y Pandoc lo convertía en una diapositiva sin título (35 diapositivas, una de ellas huérfana). Se movió el párrafo antes de la tabla. Resultado: una diapositiva con título, tabla y texto.

## Pendiente o no realizado

1. **Riesgos D4/D6 del brief no incluidos.** El brief indica que los riesgos D4 (NO residual ≈ 6 % en el dataset GPT), D6 (NO₂ formado subestimado 70–100×) y Anexo F van en una diapositiva de limitaciones. No los añadí: no aparecen en `modulos/soluciones/SOL_M6.md`, y la revisión pedía consistencia con esa fuente. Hace falta decidir si se agregan con nota a `datasets/dataset_nox_metadata.md` o si quedan solo en la Auditoría de la memoria.
2. **Número de diapositivas.** El brief indica ~25–30; el deck tiene 34 (33 de contenido). Podría reducirse fusionando "Criterio parcial" con "Criterio incorrecta" o "Propagación sin covarianza" con "Propagación con correlación", pero eso reduce la densidad por diapositiva. No lo cambié; queda como decisión del autor.
3. **Verificación visual del PPTX.** No abrí el archivo en PowerPoint/LibreOffice; la verificación fue estructural (conteo de diapositivas, títulos y texto por XML).
