#!/usr/bin/env bash
# Gera todos os arquivos de impressão do cartão de Natal.
# Requer: python3, node + playwright, ghostscript.
set -euo pipefail
cd "$(dirname "$0")"
rm -f impressao/*.pdf impressao/*.png
python3 gerar.py
node render.js
cd impressao
for f in *RGB*.pdf; do
  gs -q -dNOPAUSE -dBATCH -dSAFER -sDEVICE=pdfwrite -dCompatibilityLevel=1.7 \
     -sColorConversionStrategy=CMYK -dProcessColorModel=/DeviceCMYK \
     -sOutputFile="${f/RGB/CMYK}" "$f"
done
ls -1
