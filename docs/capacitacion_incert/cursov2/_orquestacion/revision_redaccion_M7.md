# Revisión de redacción — presentacion_SOL_M7

Archivo revisado: `presentacion_SOL_M7.md` (fuente de verdad: `modulos/soluciones/SOL_M7.md`).

## Verificación de cifras

Se compararon con `SOL_M7.md` las cifras de §§1–7: a0=0.41, u(a0)=0.28, a1=0.9971, u(a1)=0.0046, cov=−3.47×10⁻⁴, u(x)=0.404554, términos 0.162716 / 0.078400 / 0.211600 / −0.069400, Σ=0.383316, u_c=0.619125, U=1.23825 → (100.1 ± 1.2), E02 −0.210/−0.569/+0.629, E08 ceros y span, límites QC 7.1 %/15.1 %/1.5 ppb, banda NO₂ 96–104.1 %, rúbrica 10 puntos (5.0 + 5.0). Todas coinciden. No se encontraron discrepancias numéricas.

## Cambios aplicados

| Diapositiva | Cambio | Motivo |
|---|---|---|
| Declaración conforme a GUM §7 | Cuerpo reducido de ~53 a ~35 palabras; se muestra `y`, `u_c`, `U` en símbolos | Densidad (≤45 palabras); el texto completo ya está en `SOL_M7.md` §4 |
| QC de ozono | "el límite mayor" → "lo que resulte mayor" | Claridad del criterio |
| QC de NO₂/NOx/NO | Ídem | Consistencia con la diapositiva anterior |
| Seguimiento: tendencia ilustrativa E08 | "Investigar aun dentro de límites" → "incluso" | Claridad, registro técnico |
| Notas de QC de ozono | "Referencias y criterio según la plantilla descrita en SOL" → "Criterio según la plantilla de SOL" | Concisión |

## Revisado sin cambios

- Ortografía y tildes: sin errores detectados.
- Terminología: "sección eficaz común", "covarianza", "mensurando", "Welch–Satterthwaite", "Tarjeta O₃/NOx" coinciden con SOL_M7.md.
- Decimales con punto, igual que en SOL_M7.md (no se cambió a coma).
- Unidades: "nmol mol⁻¹" en cálculos y "nmol/mol" en el reporte, como en SOL_M7.md §§1–4.
- Diapositivas con 36–42 palabras de cuerpo: dentro del límite de 45.
- Las notas `::: notes` con Fuente: 41 de 41 diapositivas de contenido.
- No hay separadores `---` de diapositiva; solo los dos delimitadores YAML.
- No hay tablas en la presentación, así que el límite de 5 filas no aplica.
- LaTeX: se revisó la estructura de las ecuaciones; pandoc no emitió avisos.

## Estructura y PPTX

- Diapositivas de contenido: 41 (`## ` en el Markdown); con la portada generada por pandoc, el PPTX tiene 42 diapositivas.
- Comando: `pandoc presentacion_SOL_M7.md -o presentacion_SOL_M7.pptx --reference-doc=slides/plantilla_cursov2.pptx --slide-level=2`
- Resultado: salida sin avisos de pandoc, código de salida 0. Archivo generado: `presentacion_SOL_M7.pptx` (≈120 KB).
- Conteo: `unzip -l presentacion_SOL_M7.pptx | grep -c 'ppt/slides/slide'` → 42.

## Pendientes

- Ninguno bloqueante. Las fórmulas se convierten a OMML nativo sin filtro Lua, según el BRIEF.
- No se hizo commit de git. No se editaron archivos fuera de `presentacion_SOL_M7.md`, `presentacion_SOL_M7.pptx` y este informe.
