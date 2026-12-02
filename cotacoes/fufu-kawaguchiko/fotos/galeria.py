"""Classifica a galeria do FUFU Kawaguchiko por tema (roda na sandbox depois de sites.js).
Entrada: /tmp/site_urls.json. Saída: /tmp/all.txt com linhas "tema score id key" (Booking) ou "tema score URL url" (site oficial).
Cada URL é testada como hotlink com Referer de vercel.app; duplicadas (CLIP > 0.93) saem."""
import io, json, re, sys, urllib.request, urllib.parse
from PIL import Image
import torch, open_clip
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
L = {
 "fachada": ["the exterior of a modern luxury hotel building among trees", "a hotel entrance at night"],
 "quarto": ["a luxury hotel suite bedroom with a bed", "a japanese style hotel room with beds and a sofa"],
 "sala": ["a hotel suite living room with sofa and fireplace", "a fireplace in a hotel room"],
 "onsen_priv": ["a private open-air hot spring bath on a hotel room terrace", "an outdoor stone bathtub with hot water on a balcony"],
 "banheiro": ["a hotel bathroom with sink and vanity", "a bathroom with a shower"],
 "onsen_pub": ["a large public hot spring bath indoors", "an outdoor public onsen bath with rocks"],
 "spa": ["a spa treatment room with massage bed", "a sauna room"],
 "comida": ["an elegant japanese kaiseki dish on a plate", "a beautifully plated gourmet course of food", "sashimi and japanese food in small bowls"],
 "restaurante": ["a fine dining restaurant room with tables", "a private dining room in a japanese restaurant"],
 "cafe": ["a japanese breakfast set on a tray", "a breakfast with many small dishes"],
 "lounge": ["a hotel lounge or library with armchairs", "a hotel lobby with modern design", "a bar counter with drinks"],
 "fuji": ["mount fuji seen across a lake", "a view of mount fuji from a hotel"],
 "natureza": ["a forest with trees and a path", "a lake with mountains", "a garden terrace with outdoor fire pit"],
 "outro": ["a logo or text", "a map", "a person portrait", "a toilet", "a close up of an amenity or toiletries", "a corridor or hallway"],
}
model, _, prep = open_clip.create_model_and_transforms("ViT-B-32", pretrained="laion2b_s34b_b79k"); model.eval()
tok = open_clip.get_tokenizer("ViT-B-32")
names, prompts = [], []
for k, ps in L.items():
    for p in ps: names.append(k); prompts.append("a photo of " + p)
with torch.no_grad():
    tf = model.encode_text(tok(prompts)); tf /= tf.norm(dim=-1, keepdim=True)
def get(u):
    h = {"User-Agent": UA, "Referer": "https://apresentacao-fufu-kawaguchiko.vercel.app/"}
    with urllib.request.urlopen(urllib.request.Request(urllib.parse.quote(u, safe=":/?&=%,+~#@!$'*;"), headers=h), timeout=25) as r:
        return r.read()
SITE = json.load(open("/tmp/site_urls.json"))
urls, seen = [], set()
for x in SITE.get("4219150", []):
    u = x["u"]
    m = re.search(r"/(\d+)\.jpg\?k=([0-9a-f]+)", u)
    key = ("bk", m.group(1)) if m else ("url", u)
    if key in seen: continue
    seen.add(key); urls.append(u)
print("candidatas", len(urls), file=sys.stderr)
feats, out = [], []
for u in urls[:220]:
    try:
        b = get(u); im = Image.open(io.BytesIO(b)).convert("RGB")
    except Exception as e:
        print("ERR", u[:80], str(e)[:60], file=sys.stderr); continue
    if im.width < 600 or len(b) > 4_000_000: continue
    with torch.no_grad():
        f = model.encode_image(prep(im).unsqueeze(0)); f /= f.norm(dim=-1, keepdim=True)
        p = (100 * f @ tf.T).softmax(dim=-1)[0]
    if any(float(f[0] @ g) > 0.93 for g in feats): continue
    feats.append(f[0])
    sc = {}
    for n, v in zip(names, p.tolist()): sc[n] = sc.get(n, 0) + v
    top = max(sc, key=sc.get)
    if top == "outro" or sc[top] < 0.45: continue
    m = re.search(r"/(\d+)\.jpg\?k=([0-9a-f]+)", u)
    ori = "h" if im.width >= im.height else "v"
    out.append(f"{top} {sc[top]:.2f} {ori} " + (f"{m.group(1)} {m.group(2)}" if m else f"URL {u}"))
out.sort()
open("/tmp/all.txt", "w").write("\n".join(out) + "\n")
from collections import Counter
print(Counter(o.split()[0] for o in out), file=sys.stderr)
print("ok")
