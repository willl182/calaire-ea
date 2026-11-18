# Revisión de redacción — presentacion_SOL_M5

Archivo revisado: `presentacion_SOL_M5.md` (fuente: `modulos/soluciones/SOL_M5.md`).
Salidas generadas: `presentacion_SOL_M5.pptx` (50 diapositivas: portada + 49 `## `).

## Verificación de la compilación

- Comando: `pandoc presentacion_SOL_M5.md -o presentacion_SOL_M5.pptx --reference-doc=slides/plantilla_cursov2.pptx --slide-level=2`
- Sin avisos ni errores de pandoc (código de salida 0).
- Conteo: `presentation.xml` tiene 50 `sldId`; `ppt/slides/slide*.xml` suma 50.
- Antes de la corrección había 53 diapositivas: tres tablas seguidas de un párrafo de unidades se partían en diapositivas de continuación. Se movió cada párrafo antes de su tabla.

## Cambios de redacción y formato

1. Eliminada una línea suelta `eq` que quedó bajo "Corrección de la lectura de referencia" (ruido que se habría vuelto texto visible).
2. Tabla "Decisión por puntos": `$|d|$` dentro de una celda de tabla el pipe interior se leía como separador de columna y rompía la tabla. Sustituido por `$\lvert d\rvert$`.
3. "Resultado final del caso": `\boxed{\text{…}}` reemplazado por texto en negrita, porque el LaTeX `\boxed` no se convierte de forma fiable a OMML.
4. "Matriz de cobertura · evidencias" tenía 62 palabras; dividida en dos diapositivas ("residuos y ciclos" y "certificado y ceros"), cada una con ≤4 filas.
5. Redacción:
   - "residuales" → "residuos" (uso es-CO).
   - "No es un requisito adicional de rechazo; sí motiva…" → "No es un criterio adicional de rechazo, pero motiva…".
   - "Los residuos a 180 no conservan el signo entre ciclos y nivel/orden ascendente se confunden." → frase completa: el efecto del nivel se confunde con el orden ascendente de medición.
   - "Al centrar, la covarianza se anula, no la incertidumbre…" → "Centrar anula el término cruzado, pero no cambia la incertidumbre de la recta media." (así lo dice la fuente, §7).
   - "La matriz describe cobertura de evidencia, no independencia." → "describe la cobertura de la evidencia; no implica independencia entre fuentes."
   - "Dispersión/falta de ajuste local" → "Dispersión y falta de ajuste local".
6. Unidades de tablas: los captions "Interceptos y residuos en nmol/mol", "Valores en nmol/mol" e "Interceptos y s_b en nmol/mol" se colocaron antes de la tabla (ver punto de compilación).

## Verificación de números frente a SOL_M5.md

Comprobado contra §2 (pasos 1–8) y §§4, 7 de la fuente. Todos coinciden:

- Corrección: X(19.73)=20.069791; d=+0.370209; U(X)=0.700698; X(179.58)=179.441675; d=−1.361675; 0.758840 %.
- Máximos por ciclo: 1.361675 (nivel 180), 0.609402 (nivel 70), 1.129671 (cero previo); relativo X>50: 0.873963 %.
- Regresiones: m = 0.991209 / 0.995917 / 0.992973; b = +0.593923 / +0.206211 / +0.856651; s_res = 0.368146 / 0.360195 / 0.522569.
- Residuos explícitos: 0.627464 (ciclo 1, nivel 140); 0.688215 (ciclo 2, nivel 70); −0.931952 (ciclo 3, cero posterior).
- s_m = 0.002378; s_b = 0.327215; m̄ = 0.993366226; b̄ = 0.552261190.
- Cambios: +0.004708 / −0.002943; −0.387712 / +0.650440.
- Ceros: −0.03 / +0.17 / −0.63.
- Global: 0.552141 + 0.993370X; s = 0.453232; residuo máximo 0.737749; residuo medio a 180 = −0.2742.
- Curvatura: −1.85×10⁻⁵·180² = −0.5994.
- GUM: u_c = 0.119879 (origen 0 y centrado); EN: r_max = 0.235886767 %; u = 0.163427 ≈ 0.1634.

Nota de redondeo (no modificada): el SOL da 0.758840 %. Con los valores sin redondear, 100·1.361675/179.441675 = 0.758841 %. La diferencia es de 1×10⁻⁶ y se mantiene 0.758840 para coincidir con la fuente. Conviene decidir si se corrige el SOL o la presentación.

Nota sobre el brief: el brief da s_res(ciclo 3) = 0.522570; SOL_M5 y la presentación dan 0.522569. Se mantuvo 0.522569 (la fuente). El brief debería corregirse.

## Densidad y estructura

- Ninguna diapositiva supera 45 palabras en el texto visible (script de conteo, excluyendo notas y fórmulas).
- Tablas: máximo 4 filas de datos.
- Cada diapositiva tiene `::: notes` con `Fuente: [SOL_M5](global/SOL_M5.md), §…`.
- Sin separadores `---` en el cuerpo (solo los delimitadores del bloque YAML).
- Código R (§3) omitido, según el brief.

## Pendiente / fuera de alcance

- No se hicieron commits ni se editaron archivos fuera de `presentacion_SOL_M5.md`, `presentacion_SOL_M5.pptx` y este informe.
- Los `\left| … \right|` de la diapositiva "Ejemplo a 180 · regla porcentual" se renderizan como OMML; no se revisó visualmente el PPTX en PowerPoint.
