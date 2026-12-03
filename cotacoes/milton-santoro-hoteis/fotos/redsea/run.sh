#!/bin/bash
# Roda na sandbox da Vercel. 1) bash run.sh <sha> prep  2) bash run.sh <sha> fotos
set -x
SHA=$1; ETAPA=$2
B=https://cdn.jsdelivr.net/gh/atendimentolusatravel-lab/travel@$SHA/cotacoes/milton-santoro-hoteis/fotos/redsea
mkdir -p /tmp/w && cd /tmp/w
if [ "$ETAPA" = prep ]; then
  for f in sites.js escolha.py complemento.py booking.json; do curl -sfL -o $f $B/$f || exit 1; done
  cp booking.json /tmp/bk.json; cp escolha.py /tmp/escolha.py
  npm i playwright@1.49.1 >/tmp/npm.log 2>&1
  npx playwright install --with-deps chromium >/tmp/pw.log 2>&1
  pip install -q torch torchvision --index-url https://download.pytorch.org/whl/cpu >/tmp/pip.log 2>&1; pip install -q open_clip_torch pillow >>/tmp/pip.log 2>&1; echo PIPOK >>/tmp/pip.log
  tail -1 /tmp/pip.log
else
  export HF_HUB_DISABLE_XET=1
  node sites.js 2>/tmp/sites.err; cat /tmp/sites.err
  python3 escolha.py 2>/tmp/escolha.err; cat /tmp/escolha.err | grep -v Warning | tail -20
  python3 complemento.py 2>/tmp/comp.err; tail -20 /tmp/comp.err
  python3 -c "
import json,re
E=json.load(open('/tmp/escolha.json'))
for k,v in E.items():
  for t,u in zip(v['tipos'],v['fotos']):
    m=re.search(r'/(\d+)\.jpg\?k=([0-9a-f]+)',u); print(k,t[:3],m.group(1),m.group(2))
" > /tmp/all.txt; cat /tmp/all.txt
fi
echo FIM
