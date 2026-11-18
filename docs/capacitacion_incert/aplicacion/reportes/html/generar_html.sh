#!/usr/bin/env bash
# Genera un HTML autocontenido (imágenes y fórmulas incrustadas) por cada informe de gas.
# Uso: bash reportes/html/generar_html.sh   (desde cualquier directorio)
set -euo pipefail
dir="$(cd "$(dirname "$0")" && pwd)"
rep="$(dirname "$dir")"
fecha="$(date +%Y-%m-%d)"

for g in O3 NO2 SO2 CO; do
  md="$rep/informe_$g.md"
  titulo="$(head -1 "$md" | sed 's/^# *//')"
  nfig="$(grep -c '^\*Figura [0-9]' "$md")"
  # el título va en la cabecera; el cuerpo empieza tras la primera línea
  tail -n +2 "$md" | pandoc \
    -f markdown-implicit_figures+tex_math_single_backslash \
    -t html5 --standalone --embed-resources --mathml \
    --resource-path="$rep" \
    --template="$dir/plantilla.html" \
    --toc --toc-depth=3 \
    -H "$dir/estilo.html" -A "$dir/script.html" \
    -M title="$titulo" -M pagetitle="Informe $g" \
    -M fecha="$fecha" -M nfig="$nfig" \
    -o "$dir/informe_$g.html"
  echo "$dir/informe_$g.html"
done
