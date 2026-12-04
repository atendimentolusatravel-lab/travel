#!/usr/bin/env bash
# Gera todos os arquivos de impressão do cartão de Natal.
# Requer: python3, node + playwright, ghostscript.
set -euo pipefail
cd "$(dirname "$0")"
rm -f impressao/*.pdf impressao/*.png
for t in claro escuro; do
  TEMA=$t python3 gerar.py
  TEMA=$t node render.js
done
cd impressao
for f in *RGB*.pdf; do
  gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=pdfwrite -dCompatibilityLevel=1.7 \
     -sColorConversionStrategy=CMYK -dProcessColorModel=/DeviceCMYK \
     -sOutputFile="${f/RGB/CMYK}" "$f"
done
for t in claro escuro; do
  convert previa-frente-$t-600dpi.png previa-verso-$t-600dpi.png -bordercolor '#dddddd' -border 2 \
    -bordercolor white -border 40 +append -background white -gravity center -extent 2600x2050 previa-frente-e-verso-$t.png
done
ls -1
