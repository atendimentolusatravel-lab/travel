#!/bin/bash
# Roda na sandbox: textos das fontes (em pedaços de 2 KB em /tmp/r) e galeria classificada (/tmp/all.txt).
SHA=$1
B=https://cdn.jsdelivr.net/gh/atendimentolusatravel-lab/travel@$SHA/cotacoes/fufu-kawaguchiko/fotos
mkdir -p /tmp/w /tmp/r && cd /tmp/w
for f in sites.js galeria.py textos.py resumo.py; do curl -sfL -o $f $B/$f || exit 1; done
python3 textos.py > /tmp/textos.log 2>&1
for f in /tmp/t/*.txt; do python3 resumo.py $(basename $f .txt) split; done
ls /tmp/r > /tmp/r.list
echo TEXTOS
npm i playwright@1.49.1 >/tmp/npm.log 2>&1
npx playwright install --with-deps chromium >/tmp/pw.log 2>&1
node sites.js 2>/tmp/sites.err
pip install -q torch torchvision --index-url https://download.pytorch.org/whl/cpu >/tmp/pip.log 2>&1
pip install -q open_clip_torch pillow >>/tmp/pip.log 2>&1
export HF_HUB_DISABLE_XET=1
python3 galeria.py 2>/tmp/galeria.err
split -l 18 -d /tmp/all.txt /tmp/g
echo FIM
