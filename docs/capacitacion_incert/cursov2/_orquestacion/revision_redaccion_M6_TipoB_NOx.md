# Revisión de redacción — presentacion_SOL_M6_TipoB_NOx.md

Fecha: 2026-10-20
Revisor: REVISOR DE REDACCIÓN (Haiku 5.5)
Archivos tocados: `presentacion_SOL_M6_TipoB_NOx.md` y `presentacion_SOL_M6_TipoB_NOx.pptx` (regenerado). No se hicieron commits ni se editaron otros archivos.

## Verificación numérica frente a `modulos/soluciones/SOL_M6_TipoB_NOx.md`

Todos los valores coinciden:

- u_i: 0.3000 / 0.5774 / 0.8660 / 1.1547 / 0.3464 / 0.6928 / 0.9000 ppb.
- u_i²: 0.0900 / 0.3333 / 0.7500 / 1.3333 / 0.1200 / 0.4800 / 0.8100; Σ = 3.9167 ppb².
- p_i: 2.30 / 8.51 / 19.15 / 34.04 / 3.06 / 12.26 / 20.68 %.
- u_c = 1.979 ≈ 1.98 ppb; U = 3.958 ≈ 4.0 ppb; W = 3.96 ≈ 4.0 %.
- Comparativa: u_c APNA 2.479, 42i 1.890, T200 1.603 ppb; U 4.957 / 3.78 / 3.21; W 4.96 / 3.78 / 3.21 %.
- Ranking: linealidad 34.0, certificado 20.7, deriva span SUPUESTO 19.1 %.

## Cambios realizados

1. **Conteo de filas en la comparativa (corrección de contenido).** La diapositiva "Totales separados" decía "cinco filas de analizador más el certificado". Son cuatro filas de analizador más el certificado, es decir, cinco filas en total, como indica el SOL (§5, "Suma 5 filas analizador + certificado").
2. **Diapositiva sobrecargada dividida.** "Comparativa: contribuciones instrumentales" tenía 54 palabras. Quedó dividida en "Comparativa: ruido y cero" y "Comparativa: span y linealidad", con dos filas cada una. Las notas de la segunda incluyen la aclaración de T200 (span <0.5 % FS frente a 1 % FS).
3. **Redacción.**
   - "Criterio parcial": "Es parcial si combina correctamente, pero…" pasó a "Es parcial si la combinación es correcta, pero omite…", que tiene sujeto claro y añade el artículo que faltaba en "auditoría".
   - "Auditoría: certificado": "es supuesto, no dato de una tabla del equipo" pasó a "es un supuesto, no un dato de tabla del equipo".
   - "Nivel bajo" (notas): "Cerca de cero, no usar W…" pasó a "Cerca de cero no conviene usar W…".

## Comprobaciones de formato

- Diapositivas: 48 encabezados `##` + 1 diapositiva de título generada desde el YAML = **49** diapositivas en el PPTX (verificado con `unzip -l` y con los `sldId` de `presentation.xml`).
- Notas `::: notes` con `Fuente:` en las 48 diapositivas de contenido (antes de la división: 47 de 47; tras dividir, 48 de 48).
- Separadores `---`: solo las dos líneas del YAML.
- Tablas: todas con ≤5 filas (máximo 4 tras la división).
- Densidad: todas las diapositivas quedan por debajo de 45 palabras en el cuerpo, salvo la de la tabla dividida, que ya no supera el límite. La cifra de conteo incluye celdas de tabla y símbolos de LaTeX contados como palabras, así que es una cota superior.
- LaTeX: bloques `\[…\]` y `$…$` revisados a mano; el archivo `.pptx` es un ZIP válido (`unzip -t` sin errores).
- Terminología frente al SOL: "deriva de span", "SUPUESTO", "certificado gas", "gl=∞" y "ppb equivalentes" son consistentes.

## Pandoc

Comando ejecutado (el indicado en la solicitud, sin `--lua-filter`):

```
pandoc presentacion_SOL_M6_TipoB_NOx.md -o presentacion_SOL_M6_TipoB_NOx.pptx --reference-doc=slides/plantilla_cursov2.pptx --slide-level=2
```

- Código de salida 0.
- Sin avisos ni advertencias en la salida.

## Pendiente / observaciones (no corregido)

- No se revisó visualmente el PPTX (renderizado de ecuaciones OMML y solapamiento de texto); solo se validó la estructura y el conteo.
- El BRIEF menciona `--lua-filter=slides/math_to_unicode.lua`, pero la solicitud indica el comando sin filtro. Se siguió la solicitud.
