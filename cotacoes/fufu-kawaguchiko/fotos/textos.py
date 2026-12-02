"""Baixa as páginas de referência do FUFU Kawaguchiko e salva o texto limpo em /tmp/t/<n>.txt (roda na sandbox)."""
import html, re, urllib.request, urllib.parse, os
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
BASE = ["https://www.fufu.co.jp/kawaguchiko/", "https://www.fufu.co.jp/kawaguchiko/en/",
        "https://att-ryokan.net/en/koshinetsu/yamanashi/fufu-kawaguchiko-japan",
        "https://www.remotelands.com/hotel/fufu-kawaguchiko",
        "https://intojapan.co.uk/accomodations/fufu-kawaguchiko/",
        "https://www.staygo.jp/blog-mount-fuji-view-ryokan-private-onsen",
        "https://selected-ryokan.com/ryokan/kawaguchiko-fufu_mtfuji_yamanashi_tokyo-suburbs.html",
        "https://nihonryoko.com/fufu-kawaguchiko-ryokan-luxury-forest-retreat-near-mount-fuji-lake-kawaguchi/",
        "https://japanese-onsen.com/ryokans/kawaguchiko-fufu/"]
os.makedirs("/tmp/t", exist_ok=True)
def get(u):
    with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA}), timeout=30) as r:
        return r.read().decode("utf-8", "ignore")
def txt(s):
    s = re.sub(r"(?is)<(script|style|noscript|svg)[^>]*>.*?</\1>", " ", s)
    s = re.sub(r"(?i)<br\s*/?>|</p>|</h\d>|</li>", "\n", s)
    s = re.sub(r"<[^>]+>", " ", s); s = html.unescape(s)
    s = re.sub(r"[ \t\r\f\v]+", " ", s); s = re.sub(r"\n\s*\n+", "\n", s)
    return s.strip()
fila, vistos, i = list(BASE), set(), 0
while fila and i < 40:
    u = fila.pop(0)
    if u in vistos: continue
    vistos.add(u)
    try:
        h = get(u)
    except Exception as e:
        print("ERR", u, str(e)[:60]); continue
    i += 1
    open(f"/tmp/t/{i:02d}.txt", "w").write(u + "\n" + txt(h))
    print(f"{i:02d}", len(txt(h)), u)
    if "fufu.co.jp/kawaguchiko" in u:
        for m in re.finditer(r'href="([^"#]+)"', h):
            v = urllib.parse.urljoin(u, m.group(1))
            if v.startswith("https://www.fufu.co.jp/kawaguchiko/") and not re.search(r"\.(jpg|png|pdf|css|js)$", v) and v not in vistos and v not in fila:
                fila.append(v)
