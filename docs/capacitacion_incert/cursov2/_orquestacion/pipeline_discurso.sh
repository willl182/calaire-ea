#!/usr/bin/env bash
set -uo pipefail
ROOT=/home/w421/w421/calaire-ea/docs/capacitacion_incert/cursov2
O=$ROOT/_orquestacion; L=$O/logs; cd "$ROOT"
FLAGS=(--effort low --dangerously-skip-permissions)
COMUN="Directorio de trabajo: $ROOT. Lee primero _orquestacion/BRIEF.md, en especial la sección 'Fase 2 — Discurso del presentador'. Escribe en español. No hagas commits de git. No edites archivos fuera de los indicados."
ID=$1; M=${ID%%_*}; SRC=modulos/soluciones/SOL_$ID.md; OUT=presentacion_SOL_$ID
seg() { ( flock 9; claude-luna -p "Eres el agente de SEGUIMIENTO. $COMUN Actualiza SOLO _orquestacion/SEGUIMIENTO.md: si no existe, añade a la tabla las columnas o etapas '(7) discurso' y '(8) revisión discurso + pptx'. Pon la etapa '$2' de $ID en estado '$3'. Añade al INICIO de la Bitácora (la más reciente arriba) una línea con la hora (comando date) y: $4." "${FLAGS[@]}" >> $L/seguimiento.log 2>&1 ) 9>$O/seg.lock; }

seg $ID "(7) discurso" "en curso" "inicio discurso de $OUT.md (claude-luna)"
claude-luna -p "Eres el AUTOR DEL DISCURSO de $OUT.md. $COMUN Lee $SRC completo, $OUT.md completo y la lista de hojas de memoria_calculo_$M.xlsx. Reescribe $OUT.md según la Fase 2 del BRIEF: añade la Hoja de ruta, los anuncios de bloque y la Síntesis, reordena si la lógica lo exige, y escribe en cada diapositiva el bloque ::: notes con **Discurso:** (y, si aplica, **Pregunta al grupo:** u **Ojo:**), terminando con la línea Fuente. El discurso debe permitir presentar el solucionario de principio a fin solo leyendo las notas." "${FLAGS[@]}" > $L/${ID}_7_discurso.log 2>&1
seg $ID "(7) discurso" "completada" "discurso escrito en $OUT.md (log logs/${ID}_7_discurso.log)"

seg $ID "(8) revisión discurso + pptx" "en curso" "inicio revisión del discurso (Haiku 5.5)"
claude --model claude-haiku-5-5 -p "Eres el REVISOR DEL DISCURSO de $OUT.md. $COMUN Comprueba y corrige directamente en $OUT.md: (a) que TODAS las diapositivas tengan ::: notes con **Discurso:** de 50–120 palabras y la línea Fuente al final; (b) que la secuencia siga el desarrollo lógico de $SRC (hoja de ruta → bloques → síntesis; ningún resultado antes de su cálculo) y que haya frases puente entre diapositivas; (c) que la redacción sea hablada, clara, directa y correcta (ortografía, tildes, gramática, es-CO); (d) que los números del discurso coincidan con $SRC; (e) texto visible ≤45 palabras, sin separadores ---. Luego regenera el PPTX: pandoc $OUT.md -o $OUT.pptx --reference-doc=slides/plantilla_cursov2.pptx --slide-level=2 , verifica que no haya avisos y que las notas aparezcan (unzip -l $OUT.pptx | grep -c notesSlide). Escribe el informe en _orquestacion/revision_discurso_$ID.md." "${FLAGS[@]}" > $L/${ID}_8_revision_discurso.log 2>&1
seg $ID "(8) revisión discurso + pptx" "completada" "$OUT.pptx regenerado con discurso; informe _orquestacion/revision_discurso_$ID.md"
echo "FIN $ID"
