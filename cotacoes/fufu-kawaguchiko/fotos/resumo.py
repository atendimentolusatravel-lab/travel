"""Extrai frases relevantes de /tmp/t/NN.txt (roda na sandbox). Uso: python3 resumo.py NN [inicio]"""
import re, sys
n = sys.argv[1]; ini = int(sys.argv[2]) if len(sys.argv) > 2 else 0
s = open(f"/tmp/t/{n}.txt").read()
KW = r"suite|m²|sqm|square|bath|onsen|spring|sauna|spa|sisley|dinner|kaiseki|breakfast|restaurant|dining|lounge|fireplace|michelin|open(ed)? in|rooms|shuttle|station|check-in|check-out|lava|forest|terrace|bar|drink|sake|wine|course|chef|view|fuji|lake|floor|bed|private|treatment|massage|award|key|design|architect|minibar|free|complimentary|library|garden|tattoo|child"
sents = re.split(r"(?<=[.!?。])\s+|\n", s)
out, seen = [], set()
for x in sents:
    x = x.strip()
    if len(x) < 50 or len(x) > 400: continue
    if not re.search(KW, x, re.I): continue
    k = x[:60].lower()
    if k in seen: continue
    seen.add(k); out.append(x)
t = " | ".join(out)
print(t[ini:ini + 2300])
print("\n[len]", len(t))
