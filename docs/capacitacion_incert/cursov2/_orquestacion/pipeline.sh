#!/usr/bin/env bash
# Uso: pipeline.sh memoria N | pipeline.sh presentacion ID   (ID: M5, M6, M6_TipoB_NOx, M7)
set -uo pipefail
ROOT=/home/w421/w421/calaire-ea/docs/capacitacion_incert/cursov2
O=$ROOT/_orquestacion; L=$O/logs
cd "$ROOT"
FLAGS=(--effort low --dangerously-skip-permissions)
COMUN="Directorio de trabajo: $ROOT. Lee primero _orquestacion/BRIEF.md (convenciones y decisiones obligatorias). Escribe en español. No hagas commits de git. No edites archivos fuera de los indicados."

seg() { # modulo etapa estado detalle
  ( flock 9; claude-luna -p "Eres el agente de SEGUIMIENTO. $COMUN Actualiza SOLO _orquestacion/SEGUIMIENTO.md: en la tabla pon la etapa '$2' del módulo $1 en estado '$3', y añade a la Bitácora una línea con la hora actual (usa el comando date) y este detalle: $4. Si el detalle menciona un log, puedes leer las últimas 40 líneas de ese log para resumir el resultado en una frase." "${FLAGS[@]}" >> $L/seguimiento.log 2>&1 ) 9>$O/seg.lock
}

if [[ $1 == memoria ]]; then
  N=$2; M=M$N
  SRC="modulos/soluciones/SOL_$M.md"; [[ $N == 6 ]] && SRC="$SRC y modulos/soluciones/SOL_M6_TipoB_NOx.md"
  seg $M "(1) diseño memoria" "en curso" "inicio diseño (claude-sol)"
  claude-sol -p "Eres el DISEÑADOR de la memoria de cálculo de $M. $COMUN Fuente: $SRC y los CSV de datasets/ que esas soluciones usan. Referencia de estilo: memoria_calculo_M4.xlsx (inspecciona con unzip -p) y memoria_calculo_M3.xlsx. Escribe SOLO _orquestacion/diseno_memoria_$M.md: lista de hojas; para cada hoja, el rango de celdas, las columnas, qué celdas son entrada (valor), cuáles son fórmula (escribe la fórmula Excel exacta con referencias de celda) y cuáles son control OK/REVISAR con el valor SOL de referencia y la tolerancia; estilos (ids de estilo y colores); hoja Auditoria con los riesgos del BRIEF; hoja README. El diseño debe ser lo bastante preciso para que otro agente lo implemente sin ambigüedad." "${FLAGS[@]}" > $L/${M}_1_diseno.log 2>&1
  seg $M "(1) diseño memoria" "completada" "diseño escrito en _orquestacion/diseno_memoria_$M.md (log logs/${M}_1_diseno.log)"

  seg $M "(2) elaboración memoria" "en curso" "inicio generador (claude-luna)"
  claude-luna -p "Eres el ELABORADOR de la memoria de cálculo de $M. $COMUN Implementa exactamente _orquestacion/diseno_memoria_$M.md en el script _orquestacion/generar_memoria_$M.py usando SOLO la biblioteca estándar de Python (zipfile + XML SpreadsheetML crudo escrito a mano, inlineStr, <f> con <v> en caché, styles.xml propio, fullCalcOnLoad=1), como se hizo con memoria_calculo_M4.xlsx (inspecciónalo con unzip -p para copiar la estructura del paquete). Lee los CSV de datasets/ en el script. El script escribe memoria_calculo_$M.xlsx en $ROOT. Ejecútalo con python3 -I. Comprueba que el xlsx es válido (zipfile + xml.etree parsean todas las partes) y que los valores en caché cuadran con los valores de referencia del BRIEF. Si LibreOffice (soffice) está disponible, recalcula con 'soffice --headless --convert-to csv' en /tmp para verificar las fórmulas. Informa los controles OK/REVISAR al final." "${FLAGS[@]}" > $L/${M}_2_elaboracion.log 2>&1
  seg $M "(2) elaboración memoria" "completada" "generador y xlsx (log logs/${M}_2_elaboracion.log)"

  seg $M "(3) revisión código generador" "en curso" "inicio revisión (Haiku 5.5)"
  claude --model claude-haiku-5-5 -p "Eres el REVISOR del código generador de la memoria de cálculo de $M. $COMUN Revisa _orquestacion/generar_memoria_$M.py contra _orquestacion/diseno_memoria_$M.md y $SRC: XML válido y escapado, referencias de celda correctas en las fórmulas, coherencia entre el valor en caché y la fórmula, que las entradas sean valores, que los controles no sean circulares, estilos, y que solo use la biblioteca estándar. Corrige directamente en el script los defectos claros, vuelve a ejecutarlo con python3 -I y verifica el xlsx. Escribe tu informe (defectos hallados, corregidos y pendientes) en _orquestacion/revision_codigo_$M.md." "${FLAGS[@]}" > $L/${M}_3_revision_codigo.log 2>&1
  seg $M "(3) revisión código generador" "completada" "informe en _orquestacion/revision_codigo_$M.md"

  seg $M "(4) revisión final xlsx" "en curso" "inicio revisión final (claude-sol)"
  claude-sol -p "Eres el REVISOR FINAL de memoria_calculo_$M.xlsx. $COMUN Compara el xlsx (inspecciónalo con unzip -p y, si hay soffice, recalcúlalo a csv en /tmp) contra tu diseño _orquestacion/diseno_memoria_$M.md, contra $SRC y contra los valores de referencia del BRIEF; lee también _orquestacion/revision_codigo_$M.md. Si hay defectos, corrige _orquestacion/generar_memoria_$M.py y regenera con python3 -I. Escribe el veredicto (APROBADA / APROBADA CON OBSERVACIONES / RECHAZADA, con la tabla de controles) en _orquestacion/revision_final_$M.md." "${FLAGS[@]}" > $L/${M}_4_revision_final.log 2>&1
  seg $M "(4) revisión final xlsx" "completada" "veredicto en _orquestacion/revision_final_$M.md"

elif [[ $1 == presentacion ]]; then
  ID=$2; M=${ID%%_*}; SRC=modulos/soluciones/SOL_$ID.md; OUT=presentacion_SOL_$ID
  seg $M "(5) presentación md" "en curso" "inicio $OUT.md (claude-luna)"
  claude-luna -p "Eres el AUTOR de la presentación del solucionario $ID. $COMUN Fuente: $SRC (y global/SOL_$ID.md, que es su copia). Modelo de formato: presentacion_SOL_M4.md (léelo completo y copia su estilo exacto). Aplica las decisiones de presentación del BRIEF para $ID (tamaño, prioridades, omisiones, diapositiva de limitaciones si aplica). Los números deben ser exactamente los del SOL. Escribe SOLO $OUT.md." "${FLAGS[@]}" > $L/${ID}_5_presentacion.log 2>&1
  seg $M "(5) presentación md" "completada" "$OUT.md escrito (log logs/${ID}_5_presentacion.log)"

  seg $M "(6) revisión redacción + pptx" "en curso" "inicio revisión de $OUT (Haiku 5.5)"
  claude --model claude-haiku-5-5 -p "Eres el REVISOR DE REDACCIÓN de $OUT.md. $COMUN Revisa y corrige directamente en $OUT.md: ortografía, tildes, gramática, claridad y concisión en español técnico (es-CO); consistencia terminológica con $SRC; que los números coincidan con $SRC; densidad (≤45 palabras por diapositiva, tablas de ≤5 filas; divide las diapositivas sobrecargadas); que haya ::: notes con Fuente en cada diapositiva; que no haya separadores ---; LaTeX válido. Después genera el PPTX con: pandoc $OUT.md -o $OUT.pptx --reference-doc=slides/plantilla_cursov2.pptx --slide-level=2 . Verifica que no haya avisos de pandoc y cuenta las diapositivas (unzip -l $OUT.pptx | grep -c 'ppt/slides/slide'). Escribe el informe de cambios en _orquestacion/revision_redaccion_$ID.md." "${FLAGS[@]}" > $L/${ID}_6_revision_pptx.log 2>&1
  seg $M "(6) revisión redacción + pptx" "completada" "$OUT.pptx generado; informe _orquestacion/revision_redaccion_$ID.md"
fi
echo "FIN $1 $2"
