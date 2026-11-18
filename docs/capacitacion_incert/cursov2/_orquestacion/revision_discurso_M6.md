# Revisión del discurso — presentacion_SOL_M6.md

Alcance: `presentacion_SOL_M6.md` (solo este archivo y su PPTX regenerado). Sin commits. Referencia de contenido: `modulos/soluciones/SOL_M6.md`.

## Resultado

| Criterio | Estado |
|---|---|
| (a) Notas `::: notes` con `**Discurso:**` de 50–120 palabras y `Fuente:` final | Cumple en las 33 diapositivas de contenido. Rango de discurso: 69–92 palabras. Ver nota sobre la portada. |
| (b) Secuencia lógica y frases puente | Cumple tras reordenar la síntesis (ver cambios). Ningún resultado aparece antes de su cálculo. Cada bloque anuncia su paso. |
| (c) Redacción hablada, tildes, es-CO | Corregida (ver cambios). |
| (d) Números del discurso vs. SOL_M6 | Coinciden (ver verificación). |
| (e) Texto visible ≤45 palabras, sin `---` | Cumple. La diapositiva con más texto visible es «Hoja de ruta» (39 palabras). No hay separadores `---` fuera del bloque YAML. |

Verificación de PPTX: `pandoc ... --reference-doc=slides/plantilla_cursov2.pptx --slide-level=2` terminó sin avisos. Resultado: 34 diapositivas (la portada más 33 de contenido) y 33 `notesSlide` (66 entradas al contar también sus `_rels`).

## Nota sobre la portada

La portada se genera desde el YAML (`title`/`subtitle`). Pandoc no admite `::: notes` en ella, así que no puede llevar discurso. Si el instructor necesita una introducción leída, la opción es añadir una diapositiva inicial, lo que cambiaría la estructura del archivo; no lo hice.

## Cambios realizados

**Orden**
- La diapositiva «Síntesis» estaba antes del Paso 6. Se movió después de «Paso 6 — Control documental de equipos» y antes de «Mensaje de cierre». Así la síntesis recorre la cadena completa al final, como pide el brief, y el Paso 6 (valoración) ya no queda después del cierre de la cadena.
- Ajuste en el discurso de «Objetivo de desempeño» («Antes de cerrar el paso cinco…») y en el de «Limitaciones» («…antes de valorar la respuesta»), para que coincidan con el nuevo orden.

**Texto visible (≤45 palabras)**
- «Hoja de ruta»: 51 → 39 palabras. Mismos seis pasos, frases más cortas.
- «Síntesis»: 59 → 45 o menos (cuatro viñetas; el script cuenta también los símbolos como palabras).

**Fuente**
- «Propósito del solucionario» decía §§1–6; cambiado a §§1–8, igual que la hoja de ruta, porque el propósito abarca todo el solucionario.
- «Síntesis» conserva §§1–6 (su contenido cubre el cálculo y la conclusión).

**Redacción hablada**
- «sin sobreleer» → «sin sobreinterpretar».
- «eta sub c», «u sub c g», «u sub g p» → «eta con subíndice c», «u con subíndice cg», «u con subíndice gp».
- «rho» (en discursos) → «correlación» (rho no se lee en voz alta en castellano).
- «las sensibilidades… son más o menos 1,03093» → «son 1,03093 y menos 1,03093». «Más o menos» sugería ±, y el signo es opuesto, no ambiguo.
- «correlación positiva justificada» → «correlación positiva, que solo se usa si se justifica». Antes se presentaba como ya justificada, antes de justificarla.
- «Paso 6»: el discurso de control documental ahora anuncia «Seguimos en el paso seis»; el de valoración, «En el paso seis, la valoración…».

## Verificación de números (discurso vs. SOL_M6)

- Rectas GPT: ciclo 1 (0,442; 0,9707), ciclo 2 (0,145; 0,9720), ciclo 3 (0,072; 0,9719). ✔
- Deriva programada −0,0015 por ciclo. ✔
- Residencia: A 3,01 s / 0,90 %; B 9,34 s / 2,15 %; C 10,56 s / 3,10 %. ✔
- Caso diferencial: NOₓ 205, NO 200, η 0,97; y = 5/0,97 = 5,1546. ✔
- Sensibilidades: ±1,03093 y −5,3141. ✔
- Sin covarianza: varianza de canales 2,5933; η 0,00282; u_c 1,611; U 3,222. ✔ (√(2,5933+0,00282) ≈ 1,611)
- Con ρ = 0,70: cov 0,84; varianza de canales 0,8077; u_c 0,900; U 1,800. ✔
- Anexo F: Σu² 30,4; u_c 5,5; U 11,0; W 10,6 %. ✔
- F.15: 0,02·l_h = 2,08 nmol/mol. ✔
- G.4: 104 → 21 nmol/mol; 7884 horas; cuatro calibraciones. ✔

## Pendientes

- Ninguna corrección de contenido pendiente en el solucionario.
- No se añadió enlace a `memoria_calculo_M6.xlsx` en el discurso; era opcional y no lo verifiqué en el libro.
- La pregunta al grupo aparece dos veces en 33 diapositivas, dentro del máximo indicado.
