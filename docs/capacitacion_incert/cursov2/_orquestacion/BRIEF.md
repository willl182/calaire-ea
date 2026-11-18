# Brief de orquestación — memorias de cálculo y presentaciones de solucionarios M5, M6, M7

Directorio de trabajo: /home/w421/w421/calaire-ea/docs/capacitacion_incert/cursov2

Entregables por módulo N ∈ {5,6,7}:
1. `memoria_calculo_MN.xlsx` — memoria de cálculo del solucionario (fuentes: `modulos/soluciones/SOL_MN.md`; para M6 también `SOL_M6_TipoB_NOx.md`).
   - Diseño: `_orquestacion/diseno_memoria_MN.md` (claude-sol).
   - Generador: `_orquestacion/generar_memoria_MN.py`, SOLO biblioteca estándar de Python (zipfile + XML SpreadsheetML crudo, inlineStr, fórmulas reales con <f>, fullCalcOnLoad), siguiendo el estilo de `memoria_calculo_M4.xlsx` (hojas de cálculo + Auditoria + README, encabezado congelado, sin cuadrícula).
2. `presentacion_SOL_MN.md` y `presentacion_SOL_MN.pptx` — presentación del solucionario, mismo formato que `presentacion_SOL_M4.md` (YAML title/subtitle/lang es-CO/slide-level 2, una idea por diapositiva, notas `::: notes` con fuente `[SOL_MN](global/SOL_MN.md), §x`).
   - PPTX con: `pandoc presentacion_SOL_MN.md -o presentacion_SOL_MN.pptx --reference-doc=slides/plantilla_cursov2.pptx --lua-filter=slides/math_to_unicode.lua`

Seguimiento: `_orquestacion/SEGUIMIENTO.md` (tabla módulo × etapa). Logs: `_orquestacion/logs/`.

## Decisiones tras la fase 0 (revisiones Haiku)

### Memorias de cálculo
- Convención M4: hojas de cálculo por sección del SOL + `Auditoria` + `README`. Encabezado congelado, sin cuadrícula, anchos de columna.
- Código de colores de M3 (amarillo = entrada, azul = fórmula, verde = control, gris = evidencia/fuente).
- Las entradas son VALORES en celdas propias (nunca `=2`); todo lo derivado es fórmula `<f>` real (SLOPE, INTERCEPT, STEYX, SQRT, SUMSQ, IF, RANK...), además de un valor en caché `<v>` calculado en Python para que se vea sin recalcular.
- Cada resultado clave tiene una columna "Valor SOL" (referencia copiada del SOL) y un control `=IF(ABS(calc-ref)<=tol,"OK","REVISAR")`. Que la referencia no sea la misma celda: así se evita la verificación circular de M3.
- Porcentajes guardados como fracción con formato de porcentaje.
- Los datos se leen de `datasets/*.csv` en el generador y se incrustan como valores.
- Valores de referencia verificados (deben cuadrar):
  - M5: X=(ref+0.4)/1.003; máx|d| (X≤50)=1.1297; máx % (X>50)=0.8740; m por ciclo 0.991209/0.995917/0.992973; b 0.593923/0.206211/0.856651; s_res 0.368146/0.360195/0.522570; s_m=0.002378; s_b=0.327215; global m=0.993370, b=0.552141, s=0.453232; cero post−prev ciclo 3=−0.63; CONFORME.
  - M6 (SOL_M6): GPT ciclo 1 b=0.4425, m=0.97067; ciclo 2 b=0.1445, m=0.97203; ciclo 3 b=0.0720, m=0.97190; covarianza y=5.1546, c_NOx=1.03093, c_η=−5.3141; sin ρ u_c=1.611, U=3.222; ρ=0.70 u_c=0.900, U=1.800; Anexo F publicado Σu²=30.4, u_c=5.5, W=10.6 %.
  - M6 (TipoB_NOx): u_i 0.30/0.5774/0.8660/1.1547/0.3464/0.6928/0.9000; Σu²=3.9167; u_c=1.979; U=3.958; W=3.96 %; p_i 2.30/8.51/19.15/34.04/3.06/12.26/20.68; comparativa u_c APNA 2.479, 42i 1.890, T200 1.603.
  - M7: a0=0.41, a1=0.9971, cov=−3.47e-4; u(x)=0.404554; términos 0.162716/0.078400/0.211600/−0.069400; Σ=0.383316; u_c=0.619125; U=1.238 → (100.1 ± 1.2); chequeo E02 −0.2103/−0.5693/+0.6290.
- Riesgos que van en `Auditoria` (no se corrige el SOL, solo se señala):
  - M6 §3: el NO₂ formado (0.18/0.43/0.62) está subestimado 70–100× según `datasets/dataset_nox_metadata.md` (D6).
  - M6 §2: el dataset GPT tiene el defecto D4 (NO residual ≈ 6 %).
  - M6 §5: las filas del Anexo F no suman 30.4.
  - TipoB: deriva APNA "1 % FS por semana/mes" vs ±1 % FS/día y ±2 % FS/semana en §5.
  - M5 §7: "24 observaciones" vs "siete medias".

### Presentaciones
- Formato idéntico a `presentacion_SOL_M4.md`: YAML (title, subtitle, lang: es-CO, slide-level: 2, aspectratio: 169); cada diapositiva `## Título`; unas 35–45 palabras por diapositiva; `::: notes` con `Fuente: [SOL_MN](global/SOL_MN.md), §n` en cada una; LaTeX `$..$` y `\[..\]`; tablas de ≤5 filas; SIN separadores `---`.
- Estructura: propósito → caso → modelo → cálculos paso a paso → resultado → auditoría/limitaciones → criterios de evaluación (completa/parcial/incorrecta) → errores esperables → cierre.
- M5: un deck de ~45–50 diapositivas; se omite el código R (§3).
- M6: dos decks: `presentacion_SOL_M6.md` (~25–30, fuente SOL_M6) y `presentacion_SOL_M6_TipoB_NOx.md` (~40–45, espejo de SOL_M4). Los riesgos D4/D6/Anexo F van en una diapositiva de limitaciones.
- M7: ~40 diapositivas; Welch–Satterthwaite (§5) va en notas o en una sola diapositiva.
- PPTX: `pandoc presentacion_SOL_X.md -o presentacion_SOL_X.pptx --reference-doc=slides/plantilla_cursov2.pptx --slide-level=2` (sin filtro lua; las ecuaciones salen como OMML nativo).

## Fase 2 — Discurso del presentador (pedido del usuario: "que sea muy straightforward para mí")

Cada presentación de solucionario debe llevar un discurso que siga el desarrollo lógico, para que el instructor pueda leerlo o parafrasearlo sin preparación extra.

- El discurso va en el bloque `::: notes` de CADA diapositiva:
  - Primera línea: `**Discurso:**` seguido de 50–120 palabras en primera persona del instructor, en registro hablado, claro y directo (es-CO, "ustedes").
  - Contenido: qué decir, en qué orden, por qué importa ese paso y cómo se conecta con el anterior y con el siguiente (frases puente como "Con la incertidumbre de la pendiente ya calculada, ahora...").
  - En diapositivas de cálculo: leer el número clave, decir de dónde sale (operación en palabras) y qué significa.
  - Si aplica, una línea `**Pregunta al grupo:**` (opcional, máximo una por cada ~5 diapositivas) y/o `**Ojo:**` con el error típico de los estudiantes.
  - Última línea: la `Fuente: [SOL_X](global/SOL_X.md), §n` que ya existe (se conserva).
- Secuencia lógica: al inicio va una diapositiva "Hoja de ruta" con los pasos del desarrollo (4–7 pasos). Cada bloque arranca anunciando en qué paso de la hoja de ruta estamos. Al final, "Síntesis" que recorre la cadena completa en 3–5 líneas. Si el orden actual de las diapositivas rompe la lógica del SOL (por ejemplo, un resultado antes de su cálculo), se reordena.
- No se cambian los números ni el texto visible salvo para corregir orden, hoja de ruta, síntesis o errores. El texto visible sigue en ≤45 palabras.
- Se puede añadir un enlace al libro de cálculo: en las diapositivas de cálculo, el discurso puede decir "en la memoria (memoria_calculo_MN.xlsx, hoja X) esto está en ...", pero solo si se verifica que la hoja existe (unzip -p memoria_calculo_MN.xlsx xl/workbook.xml).
