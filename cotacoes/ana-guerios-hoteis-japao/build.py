#!/usr/bin/env python3
"""Gera src/index.html — cotação de hospedagem · Ana Carolina Guérios · 2 adultos · Japão · 26/12/2026 a 20/01/2027.

Fonte: tabela do fornecedor enviada pela agência em 30/11/2026 (valores em BRL, totais por estada, 1 quarto, 2 adultos).
A tabela traz Niseko "31/01/2027 - 03/01/2027"; tratado como 31/12/2026 a 03/01/2027 (erro de digitação: a estada
seguinte começa em 03/01). Em cada cidade, as opções vão da mais barata para a mais cara; escolher 1.
Fotos: fotos/escolha.json (galerias da Booking.com classificadas por fotos/escolha.py e fotos/complemento.py);
HOSHINOYA Fuji, The Gate Kyoto e The Mitsui Kyoto reaproveitam as fotos da cotação da Giovanna (Tripadvisor).
"""
import json
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
CSS = (ROOT / "style.part.html").read_text().replace(
    "</style>",
    ".credit{font-size:.7rem;opacity:.6;margin-top:8px}\n"
    ".brandtext{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.9rem;font-weight:700;letter-spacing:.3em;color:var(--green)}\n"
    ".footer .brandtext{color:#fff;margin-bottom:14px}\n"
    ".hgrid>.hotel{min-width:0}\n"
    ".hotel{border:1px solid var(--line);border-radius:14px;background:#fff;box-shadow:var(--shadow);padding:20px 22px}\n"
    ".hotel-top{display:flex;align-items:flex-start;justify-content:space-between;gap:14px}\n"
    ".hotel-name{font-size:1.06rem;font-weight:600;display:flex;align-items:center;gap:12px}\n"
    ".hotel-name .bldg{width:34px;height:34px;flex:none;border:1.6px solid var(--ink);border-radius:50%;display:grid;place-items:center}\n"
    ".hotel-name .bldg svg{width:17px;height:17px}\n"
    ".hotel-price{text-align:right;flex:none}\n"
    ".hotel-price .v{font-size:1.3rem;font-weight:700;color:var(--green);white-space:nowrap}\n"
    ".hotel-price .u{font-size:.7rem;color:var(--muted);letter-spacing:.06em;text-transform:uppercase}\n"
    ".hotel-room{margin-top:12px;padding-top:12px;border-top:1px solid var(--line);font-size:.86rem;color:var(--muted)}\n"
    ".hotel-room b{color:var(--green-dark);font-weight:600}\n"
    ".loc2{display:block;font-weight:400;color:var(--muted);font-size:.8rem;margin-top:2px}\n"
    ".tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px}\n"
    ".tg{display:inline-block;font-size:.6rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;border-radius:12px;padding:3px 9px;border:1px solid var(--line)}\n"
    ".tg.ok{color:var(--green-soft);background:var(--cream)}.tg.no{color:#8a2d12;background:#fbe3dc;border-color:#f0c4b6}\n"
    ".aviso{margin-top:10px;padding:9px 12px;border-radius:10px;background:#fff6e0;border:1px solid #ecd59a;color:#6b4e00;font-size:.82rem;line-height:1.5}\n"
    ".hgrid.one{grid-template-columns:1fr}\n"
    ".both{display:inline-block;font-size:.62rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#fff;background:var(--green);border-radius:12px;padding:3px 10px;margin-bottom:8px}\n"
    ".city-block.alt{background:#f6f3ea;border:1px dashed #cfc6ad;border-radius:14px;padding:18px 18px 20px;margin-top:22px}\n"
    ".altnote{margin:-6px 0 14px;padding:8px 12px;border-radius:10px;background:#fff6e0;border:1px solid #ecd59a;color:#6b4e00}\n"
    ".bom{margin-top:6px;font-size:.84rem;color:var(--ink);line-height:1.55}\n"
    "@media(max-width:720px){.hotel-top{flex-direction:column}.hotel-price{text-align:left}}\n</style>")

FOTOS = json.loads((ROOT / "fotos" / "escolha.json").read_text()) if (ROOT / "fotos" / "escolha.json").exists() else {}
for _k, _v in json.loads((ROOT.parent / "giovanna-davi-japao-coreia-china" / "fotos-a.json").read_text()).items():
    FOTOS["g:" + _k] = _v
EMISSAO = "30/11/2026"
CAPA = json.loads((ROOT / "fotos" / "capa.json").read_text())


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'
CAFE, SEM, CONF, PARTE = "cafe", "sem", "conf", "parte"
H = {
    # Tóquio · 26–31/12
    "royalgz": dict(fid="10645358", nome="The Royal Park Hotel Ginza 6-chome", loc="Ginza 6-chome, no centro de Ginza · 4★ · nota 8,8",
                    quarto="1 quarto casal standard, cama king", regime=CAFE, valor=15354.57, noites=5,
                    bom="No coração de Ginza, a uma caminhada das lojas e restaurantes. Banho público, restaurante, bar e café da manhã em buffet."),
    "mitsuigz": dict(fid="259987", nome="Mitsui Garden Hotel Ginza Premier", loc="Ginza 8-chome, a 4 min a pé da estação Shimbashi · 5★ · nota 8,4",
                     quarto="1 quarto standard, cama king", regime=CAFE, valor=16793.85, noites=5,
                     bom="Quartos a partir do 16º andar, com vista da cidade e da Baía de Tóquio e banheira. De Shimbashi sai trem direto para o aeroporto de Haneda."),
    "caption": dict(fid="14575179", nome="Caption by Hyatt Kabutocho Tokyo", loc="Nihonbashi Kabutocho, perto da Estação de Tóquio · 4★ · nota 8,5",
                    quarto="1 quarto com cama king", regime=CAFE, valor=19130.27, noites=5,
                    bom="Hotel de estilo descontraído da Hyatt no bairro histórico de Nihonbashi, com restaurante de cozinha europeia, academia e café da manhã à la carte."),
    "blossom": dict(fid="4758395", nome="The Blossom Hibiya", loc="Shimbashi, entre Ginza e Hibiya · 4★ · nota 9,0",
                    quarto="1 quarto duplo superior", regime=CAFE, valor=21762.65, noites=5, multa=True,
                    bom="O mais bem avaliado entre os hotéis de Tóquio desta cotação, entre Ginza e Hibiya. Lounge, academia, restaurante e café da manhã em buffet."),
    # Niseko · 31/12–03/01
    "hilton": dict(fid="hilton-niseko", nome="Hilton Niseko Village", loc="Niseko Village, ao pé das pistas · 4★",
                   quarto="1 quarto família luxo (Deluxe), 1 cama king", regime=CAFE, valor=10700.00, noites=3,
                   bom="Na base da estação de esqui de Niseko Village, com acesso às pistas, banhos termais e restaurantes no próprio resort."),
    "greenleaf": dict(fid="262701", nome="The Green Leaf Niseko Village, Tapestry Collection by Hilton", loc="Niseko Village, ao pé do Monte Annupuri · 4★ · nota 8,2",
                      quarto="1 quarto com cama king", regime=CAFE, valor=13057.00, noites=3,
                      bom="Acesso direto às pistas de esqui e banhos termais naturais ao ar livre. Spa e restaurante de cozinha japonesa e internacional com vista da montanha.",
                      aviso="Os banhos termais não aceitam hóspedes com tatuagens visíveis."),
    # Niseko · 03–10/01
    "always": dict(fid="1848345", nome="Always Niseko", loc="Hirafu, a 800 m dos teleféricos de Grand Hirafu · nota 8,4",
                   quarto="1 quarto luxo, 1 cama king", regime=CAFE, valor=14480.58, noites=7, multa=True,
                   bom="Hotel pequeno em Hirafu, a uma caminhada dos restaurantes do vilarejo, com restaurante, bar e transporte gratuito no inverno."),
    "mercure": dict(fid="4886260", nome="Mercure Niseko Resort", loc="Hirafu, a 1,8 km da área de esqui de Grand Hirafu · 4★ · nota 8,6",
                    quarto="1 quarto standard, 3 camas de solteiro", regime=CAFE, valor=19483.24, noites=7,
                    bom="Restaurante, bar, academia, depósito para esquis e transporte gratuito para as pistas.",
                    aviso="O quarto cotado tem 3 camas de solteiro, sem cama de casal."),
    "chatrium": dict(fid="6599221", nome="Chatrium Niseko", loc="Hirafu · nota 9,1",
                     quarto="1 studio com cama king", regime=SEM, valor=50727.69, noites=7, multa=True,
                     bom="Studios com cafeteira e geladeira, restaurante de cozinha japonesa, mediterrânea e espanhola, academia e depósito para esquis."),
    # Monte Fuji · Kawaguchiko ou Hakone · 10–12/01
    "fujilake": dict(fid="412326", nome="Fuji Lake Hotel", loc="Kawaguchiko, de frente para o lago · 4★ · nota 9,0",
                     quarto="1 quarto Lake View em estilo japonês-ocidental, prédio West", regime=CAFE, valor=4664.96, noites=2,
                     bom="Quarto com vista para o Lago Kawaguchi, banhos termais e translado gratuito da estação de Kawaguchiko.",
                     aviso="Os banhos termais não aceitam hóspedes com tatuagens visíveis."),
    "hoshinoya": dict(fid="g:hoshinoya-fuji", nome="HOSHINOYA Fuji", loc="Kawaguchiko, na encosta sobre o lago · glamping de luxo",
                      quarto="Quarto Mountain View, 2 camas de solteiro", regime=PARTE, valor=7733.00, noites=2,
                      bom="Cabines com terraço e vista para o lago, lareira na floresta e atividades ao ar livre: o jeito mais diferente de dormir perto do Fuji.",
                      aviso="O hotel serve café da manhã, mas ele não está incluído na tarifa: pode ser pedido como box breakfast, servido no próprio hotel, ou tomado direto no restaurante do hotel."),
    "tenyu": dict(fid="1867624", nome="Hakone Kowakien Ten-yu", loc="Hakone · ryokan 5★ · nota 9,1",
                  quarto="Quarto Superior com banheira termal ao ar livre, 2 camas de solteiro", regime=CAFE, valor=9004.00, noites=2,
                  bom="Banheira de água termal privativa ao ar livre no quarto, vista para as montanhas de Hakone, spa, piscina e café da manhã em buffet.",
                  aviso="Fica em Hakone, não em Kawaguchiko."),
    "karaku": dict(fid="8868082", nome="Hakone Gora KARAKU", loc="Gora, Hakone · ryokan 5★ · nota 9,3",
                   quarto="1 quarto Deluxe, casal ou twin, com banheira termal", regime=CONF, valor=9640.00, noites=2,
                   bom="Ryokan contemporâneo em Gora, com banheira termal no quarto, varanda, sauna e spa.",
                   aviso="Fica em Hakone, não em Kawaguchiko. Os banhos públicos não aceitam hóspedes com tatuagens visíveis."),
    # Kyoto · 12–16/01
    "fauchon": dict(fid="6566406", nome="Fauchon Hotel Kyoto", loc="Kawaramachi, centro de Kyoto · 5★ · nota 9,3",
                    quarto="1 quarto Superior, cama king", regime=CAFE, valor=8920.00, noites=4,
                    bom="Hotel-boutique da casa francesa de alta gastronomia, com spa, bar e restaurante, a uma caminhada de Gion e do mercado Nishiki."),
    "gate": dict(fid="g:gate-kyoto", nome="The Gate Hotel Kyoto Takasegawa by Hulic", loc="Entre Gion e Kawaramachi, à beira do canal Takase · 5★ · nota 9,2",
                 quarto="1 quarto Deluxe, cama king", regime=CAFE, valor=9330.00, noites=4,
                 bom="Localização central para explorar Gion, Pontocho e o mercado Nishiki a pé. Restaurante, bar e lounge."),
    "sixsenses": dict(fid="10594224", nome="Six Senses Kyoto", loc="Higashiyama, perto do templo Sanjusangen-do · 5★ · nota 9,2",
                      quarto="1 quarto Superior, cama king", regime=CAFE, valor=21046.00, noites=4,
                      bom="Resort urbano com spa Six Senses, piscina coberta, sauna e banho público, no bairro dos templos de Higashiyama."),
    "mitsuikyoto": dict(fid="g:mitsui-kyoto", nome="HOTEL THE MITSUI KYOTO, a Luxury Collection Hotel & Spa", loc="Ao lado do Castelo Nijo · 5★ · nota 9,3",
                        quarto="1 quarto Deluxe, cama king", regime=CAFE, valor=27025.17, noites=4,
                        bom="Um dos hotéis mais exclusivos de Kyoto, com jardim japonês, spa com água termal e restaurantes de alta gastronomia."),
    # Osaka · 16–19/01
    "osakastation": dict(fid="11873507", nome="THE OSAKA STATION HOTEL, Autograph Collection", loc="Sobre a Estação de Osaka, em Umeda · 5★ · nota 9,4",
                         quarto="1 quarto Signature Allure, cama king", regime=CAFE, valor=8207.53, noites=3,
                         bom="Integrado à Estação de Osaka, com acesso direto aos trens JR e às lojas de Umeda. Restaurante, bar e lounge."),
    "ic": dict(fid="484406", nome="InterContinental Osaka", loc="Grand Front Osaka, em Umeda · 5★ · nota 9,3",
               quarto="1 quarto Premium com cama king e vista da cidade", regime=CAFE, valor=8612.65, noites=3,
               bom="No complexo Grand Front Osaka, ligado à Estação de Osaka. Piscina coberta, spa e lounge."),
    "ritz": dict(fid="235420", nome="The Ritz-Carlton, Osaka", loc="Umeda · 5★ · nota 9,3",
                 quarto="1 Guest Room, cama king", regime=CAFE, valor=10784.39, noites=3,
                 bom="Clássico de luxo de Osaka, com interiores em estilo de residência europeia, piscina coberta, spa e vários restaurantes."),
    "fourseasons": dict(fid="12063180", nome="Four Seasons Hotel Osaka", loc="Dojima, Umeda · 5★ · nota 9,6",
                        quarto="1 quarto Superior, cama king", regime=CAFE, valor=18855.97, noites=3,
                        bom="O hotel mais bem avaliado desta cotação, com piscina coberta, spa e restaurantes de alta gastronomia."),
}
HK = dict(nome="Courtyard by Marriott Hakuba", loc="Hakuba, região de Happo, nos Alpes Japoneses · 4★ · nota 9,0",
          quarto="1 quarto com 2 camas de solteiro", regime=CAFE,
          bom="Hotel Marriott em Hakuba, a estação de esqui dos Jogos Olímpicos de Inverno de 1998, com banho termal ao ar livre, restaurante, academia e depósito para esquis.",
          aviso="O quarto cotado tem 2 camas de solteiro, sem cama de casal.")
H["cyhakuba1"] = dict(HK, fid="1283342", valor=28032.82, noites=3)
H["cyhakuba2"] = dict(HK, fid="1283342", valor=29874.45, noites=4)
H["lavigne"] = dict(fid="12156833", nome="Hotel La Vigne Hakuba by Onko Chishin", loc="Hakuba, região de Happo, nos Alpes Japoneses · 5★ · nota 9,1",
                    quarto="1 quarto standard, 2 camas de solteiro e 1 sofá-cama de solteiro", regime=CAFE, valor=27414.53, noites=4,
                    bom="Hotel-boutique 5★ em Hakuba, com restaurante, depósito para esquis e translado gratuito.",
                    aviso="O quarto cotado tem camas de solteiro, sem cama de casal.")
# Tóquio · 19–20/01: os mesmos hotéis do início, 1 noite (valores da tabela)
H["royalgz2"] = dict(H["royalgz"], valor=1807.16, noites=1)
H["caption2"] = dict(H["caption"], valor=1900.00, noites=1)
H["mitsuigz2"] = dict(H["mitsuigz"], valor=2313.00, noites=1)
H["blossom2"] = dict(H["blossom"], valor=2640.59, noites=1, multa=False)
CIDADES = [
    dict(nome="Tóquio", datas="26 – 31 DEZ · 5 noites", sec="Tóquio · 26 a 31/12", hoteis=["royalgz", "mitsuigz", "caption", "blossom"]),
    dict(nome="Niseko · Niseko Village", datas="31 DEZ – 03 JAN · 3 noites", sec="Niseko · 31/12 a 03/01", hoteis=["hilton", "greenleaf"]),
    dict(nome="Alternativa · Hakuba", datas="31 DEZ – 03 JAN · 3 noites", sec="Alternativa · Hakuba · 31/12 a 03/01 · no lugar de Niseko Village", hoteis=["cyhakuba1"], alt=True,
         nota="Opção a Niseko Village nas mesmas datas, em Hakuba, nos Alpes Japoneses (Nagano). Hakuba fica na ilha principal: para seguir a Niseko em 03/01 é preciso voar até Sapporo."),
    dict(nome="Niseko · Hirafu", datas="03 – 10 JAN · 7 noites", sec="Niseko · 03 a 10/01", hoteis=["always", "mercure", "chatrium"]),
    dict(nome="Monte Fuji · Kawaguchiko ou Hakone", datas="10 – 12 JAN · 2 noites", sec="Monte Fuji · 10 a 12/01", hoteis=["fujilake", "hoshinoya", "tenyu", "karaku"]),
    dict(nome="Alternativa · Hakuba", datas="10 – 14 JAN · 4 noites", sec="Alternativa · Hakuba · 10 a 14/01 · no lugar do Monte Fuji", hoteis=["lavigne", "cyhakuba2"], alt=True,
         nota="Opção para 10 a 14/01, no lugar do Monte Fuji. Com Hakuba, a estada em Kyoto fica de 14 a 16/01 e será recotada para 2 noites."),
    dict(nome="Kyoto", datas="12 – 16 JAN · 4 noites", sec="Kyoto · 12 a 16/01", hoteis=["fauchon", "gate", "sixsenses", "mitsuikyoto"]),
    dict(nome="Osaka", datas="16 – 19 JAN · 3 noites", sec="Osaka · 16 a 19/01", hoteis=["osakastation", "ic", "ritz", "fourseasons"]),
    dict(nome="Tóquio · última noite", datas="19 – 20 JAN · 1 noite", sec="Tóquio · 19 a 20/01", hoteis=["royalgz2", "caption2", "mitsuigz2", "blossom2"]),
]
for c in CIDADES:
    v = [H[k]["valor"] for k in c["hoteis"]]
    assert v == sorted(v), c["nome"]
PRINC = [c for c in CIDADES if not c.get("alt")]
MIN = round(sum(min(H[k]["valor"] for k in c["hoteis"]) for c in PRINC), 2)
MAX = round(sum(max(H[k]["valor"] for k in c["hoteis"]) for c in PRINC), 2)
assert (MIN, MAX) == (64134.80, 143709.07), (MIN, MAX)
NOITES = sum(H[c["hoteis"][0]]["noites"] for c in PRINC)
assert NOITES == 25
REG = {CAFE: ("Café da manhã", "ok"), SEM: ("Sem café da manhã", "no"), CONF: ("Regime a confirmar", "no"), PARTE: ("Café da manhã à parte", "no")}
REGTXT = {CAFE: "café da manhã", SEM: "sem café da manhã", CONF: "regime a confirmar", PARTE: "café da manhã à parte"}


def galeria(fid):
    fotos = FOTOS.get(fid, {}).get("fotos", [])[:6]
    imgs = []
    for u in fotos:
        u, _, pos = u.partition("|")
        st = ' style="object-position:center top"' if pos == "top" else ""
        imgs.append(f'<img src="{esc(u)}" alt="Foto do hotel" loading="lazy" referrerpolicy="no-referrer"{st} onerror="this.style.display=\'none\'">')
    return f'<div class="hgal six">{"".join(imgs)}</div>' if imgs else ""


def card(k):
    h = H[k]
    tags = [REG[h["regime"]]]
    if h.get("multa"):
        tags.append(("Cancelamento com multa", "no"))
    tg = "".join(f'<span class="tg {c}">{t}</span>' for t, c in tags)
    aviso = f'<div class="aviso">{h["aviso"]}</div>' if h.get("aviso") else ""
    noites = f'{h["noites"]} noite{"s" if h["noites"] > 1 else ""}'
    return (f'        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span>{h["nome"]}<span class="loc2">{h["loc"]}</span></span></div>'
            f'<div class="hotel-price"><div class="v">{brl(h["valor"])}</div><div class="u">{noites} · 2 adultos</div></div></div>{galeria(h["fid"])}'
            f'<div class="hotel-room"><b>{h["quarto"]}</b><div class="bom">{h["bom"]}</div></div><div class="tags">{tg}</div>{aviso}</div>')


def bloco(c):
    cards = "\n".join(card(k) for k in c["hoteis"])
    if c.get("alt"):
        sub = f'<p class="note altnote"><b>Opcional.</b> {c["nota"]}</p>'
    else:
        sub = '<p class="note" style="margin:-6px 0 14px"><b>Escolher 1 opção.</b> Da mais em conta para a mais cara.</p>'
    cls = " alt" if c.get("alt") else ""
    one = " one" if len(c["hoteis"]) == 1 else ""
    return f'''    <div class="city-block{cls}">
      <div class="city-head"><h3>{c["nome"]}</h3><span class="dates">{c["datas"]}</span></div>
      {sub}
      <div class="hgrid{one}">
{cards}
      </div>
    </div>'''


blocos = "\n".join(bloco(c) for c in CIDADES)


def linha(k):
    h = H[k]
    return f'      <tr><td><b>{h["nome"]}</b><div class="rm">{h["quarto"]} · {REGTXT[h["regime"]]} · {h["noites"]} noite{"s" if h["noites"] > 1 else ""}</div></td><td class="v">{brl(h["valor"])}</td></tr>'


rows = "\n".join(sum(([f'      <tr class="sec-row"><td colspan="2">{c["sec"]}{" · fora do total" if c.get("alt") else " · escolher 1"}</td></tr>'] + [linha(k) for k in c["hoteis"]] for c in CIDADES), []))
CHIP = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
chips = "\n      ".join(CHIP.format(**c) for c in [
    dict(svg='<path d="M12 21s-7-6-7-11a7 7 0 0114 0c0 5-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>', n="6", t="Destinos"),
    dict(svg='<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>', n="25", t="Noites"),
    dict(svg='<circle cx="9" cy="7" r="3"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5"/><circle cx="17" cy="8" r="2.5"/>', n="2", t="Adultos"),
    dict(svg='<path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/>', n="23", t="Hotéis"),
])
capa = (f'<img src="{esc(CAPA["url"])}" alt="{esc(CAPA["alt"])}" referrerpolicy="no-referrer" onerror="this.style.display=\'none\'">'
        if CAPA["url"] else "")
credito = f'<div class="credit">{CAPA["credito"]}</div>' if CAPA.get("credito") else ""

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Japão — Ana Carolina Guérios · Lusa Travel</title>
<meta property="og:title" content="Japão — Ana Carolina Guérios">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
{CSS}
</head>
<body>
<div class="page">
  <div class="brandbar"><img src="img/logo-green.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'"></div>

  <header class="hero">
    <div class="eyebrow">Cotação de hospedagem</div>
    <h1>JAPÃO <span class="amp">·</span> TÓQUIO, NISEKO, FUJI, KYOTO <span class="amp">&amp;</span> OSAKA</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Ana Carolina Guérios</b> · 2 adultos — <b>26 de dezembro de 2026 a 20 de janeiro de 2027</b></p>
    <div class="hero-img">
      {capa}
    </div>
    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>Tóquio · Niseko (Niseko Village e Hirafu) · Monte Fuji (Kawaguchiko ou Hakone) · Kyoto · Osaka · Tóquio · de 2 a 4 opções de hotel por cidade, 1 quarto para 2 adultos</p>
        <p class="sm">Cotação emitida em <b>{EMISSAO}</b> · valores em <b>reais</b>, totais de cada estada para 2 adultos</p>
      </div>
      <div class="r"><div class="lbl">Contato</div><p>atendimentolusatravel@gmail.com<br>+55 41 99189-6076</p></div>
    </div>
    <div class="gloss">
      {chips}
    </div>
  </header>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Hospedagem</span>
    <h2>Onde ficar</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Valores em reais, <b>totais de cada estada para 2 adultos</b>. Em cada cidade, <b>escolher 1 opção</b>; as opções vão da mais em conta para a mais cara. O regime de cada hotel (com ou sem café da manhã) está indicado no card.</p>
{blocos}
  </section>

  <section class="section sh">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores totais para 2 adultos, com café da manhã. Em cada cidade, escolher 1 opção. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
      <tr class="head-row"><td>Hospedagem</td><td class="v">2 adultos</td></tr>
{rows}
      <tr class="total-row"><td>Total da hospedagem</td><td class="v">{brl(MIN)} – {brl(MAX)[3:]}</td></tr>
    </table></div>
    <p class="note">Como é calculado: 1 hotel por cidade. A menor soma usa a opção mais em conta de cada cidade (Royal Park Ginza, Hilton Niseko Village, Always Niseko, Fuji Lake Hotel, Fauchon Kyoto, The Osaka Station Hotel e Royal Park Ginza) = {brl(MIN)}. A maior soma usa a mais cara de cada cidade = {brl(MAX)}. Dá para combinar opções diferentes em cada cidade. As alternativas em Hakuba ficam fora dessa soma: se escolhidas, substituem a estada correspondente.</p>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>Todos os hotéis podem ser parcelados em <b>até 10x sem acréscimos</b>.</p>
        <p>Pagamento via <b>Pix</b>: <b>3% de desconto</b>.</p>
        <p class="sm">Os valores finais são confirmados na data do fechamento, de acordo com o câmbio do dia.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b></p>
        <p class="sm">Totais de cada estada para 1 quarto e 2 adultos. Sujeitos a disponibilidade até a reserva.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Não inclui</h4>
      <ul>
        <li>Aéreo, trens (shinkansen), traslados e passeios</li>
        <li>Imposto local de hospedagem, cobrado por pessoa e por noite e pago diretamente no hotel</li>
        <li>Refeições não indicadas no regime de cada hotel</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>Chatrium Niseko é sem café da manhã. No HOSHINOYA Fuji, o café da manhã é pago à parte: box breakfast servido no hotel ou no restaurante do hotel. No Hakone Gora KARAKU, o regime de refeições ainda será confirmado.</li>
        <li>The Blossom Hibiya (26 a 31/12), Always Niseko e Chatrium Niseko têm cancelamento com multa.</li>
        <li>No Mercure Niseko Resort, o quarto cotado tem 3 camas de solteiro.</li>
        <li>No Monte Fuji, Fuji Lake Hotel e HOSHINOYA ficam no Lago Kawaguchi; Ten-yu e KARAKU ficam em Hakone, a outra base clássica para ver o Fuji, com acesso mais direto a Tóquio.</li>
        <li>Em Tóquio, a última noite (19 a 20/01) foi cotada nos mesmos hotéis do início da viagem.</li>
        <li>Nos ryokans e hotéis com banhos termais públicos, hóspedes com tatuagens visíveis podem não ter acesso às áreas de banho.</li>
        <li>Check-in a partir das 15h; check-out entre 10h e 12h, conforme o hotel.</li>
        <li>Este documento não constitui confirmação ou reserva firme dos serviços descritos.</li>
      </ul>
    </div>
  </section>

  <footer class="footer">
    <img class="footlogo" src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'">
    <div class="contact">atendimentolusatravel@gmail.com&nbsp; · &nbsp;+55 41 99189-6076<br>Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR</div>
    <div class="fnote">*Nada reservado, apenas cotado.</div>
    {credito}
    <div class="credit">Fotos dos hotéis: Booking.com e Tripadvisor</div>
  </footer>
</div>
</body>
</html>
"""
(ROOT / "src").mkdir(exist_ok=True)
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()))
