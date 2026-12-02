"""Extrai frases relevantes de /tmp/t/NN.txt (roda na sandbox). Uso: python3 resumo.py NN [inicio]"""
import re, sys
n = sys.argv[1]; arg = sys.argv[2] if len(sys.argv) > 2 else "0"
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
if arg == "split":
    for i in range(0, len(t), 2000):
        open(f"/tmp/r/{n}_{i // 2000}.txt", "w").write(t[i:i + 2000])
else:
    print(t[int(arg):int(arg) + 2300])
    print("\n[len]", len(t))
