#!/usr/bin/env python3
"""Gera src/index.html — Claudio Paciornik e Davi · Cidade do México e Tehuacán · dez/2026–jan/2027.

Fonte: 3 imagens enviadas pela agência em 18/12/2026 (hotéis em Tehuacán e voos de Claudio e de Davi).
Valores em BRL. Voos por passageiro (1 adulto cada). Hotéis: valor para 2 quartos individuais, 1 noite.
Nenhum fornecedor aparece na página. Fotos: Booking.com (cf.bstatic.com) e Tripadvisor.
"""
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
exec((ROOT / "css.part.py").read_text())
EXTRA = (ROOT / "extra.part.css").read_text() + (ROOT / "svc.part.css").read_text() + """
.klass.prem{color:#fff;background:var(--green);border:1px solid var(--green)}
.pax-head{display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;margin:34px 0 4px}
.pax-head h3{font-size:1.35rem;font-weight:700;color:var(--green-dark)}
.pax-head .who{font-size:.66rem;letter-spacing:.2em;text-transform:uppercase;font-weight:700;color:#fff;background:var(--terra);border-radius:12px;padding:3px 11px}
.pax-head .sub{font-size:.86rem;color:var(--muted)}
"""
CSS = CSS.replace("</style>", EXTRA + "</style>")

EMISSAO = "18/12/2026"
CAPA = dict(url="https://upload.wikimedia.org/wikipedia/commons/thumb/4/4d/CatedralTehuac%C3%A1n.JPG/1920px-CatedralTehuac%C3%A1n.JPG",
            alt="A Catedral de Tehuacán iluminada à noite",
            credito="Foto da capa: Danielllerandi, CC BY-SA 3.0, via Wikimedia Commons")


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def parc(x, n):
    return f"{n}x de {brl(x / n)}"


# ---------------------------------------------------------------- aéreo
ARROW = '<svg width="34" height="12" viewBox="0 0 34 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M0 6h32M27 1l5 5-5 5"/></svg>'
AP = {"CWB": "Curitiba", "GRU": "São Paulo (Guarulhos)", "MEX": "Cidade do México", "LIM": "Lima", "CUZ": "Cusco",
      "BOG": "Bogotá", "SCL": "Santiago do Chile"}
EQ = {"295": "Embraer 195-E2", "789": "Boeing 787-9", "788": "Boeing 787-8", "320": "Airbus A320", "321": "Airbus A321",
      "32N": "Airbus A320neo"}
CIA = {"LA": ("LATAM", "#1b0088"), "AV": ("Avianca", "#da291c")}
ECO, PE, PB = ("eco", "Econômica"), ("prem", "Premium Economy"), ("prem", "Premium Business")


def L(num, a, b, s, c, d, eq, cls, tf):
    return dict(num=num, a=a, b=b, s=s, c=c, d=d, eq=eq, cls=cls, tf=tf)


PAX = [
    dict(nome="Claudio", rota="Curitiba ⇄ Cidade do México", ops=[
        dict(t="LATAM · classe econômica", cia="LA", classe=ECO, total=10375.26, bag="1 mala despachada", bag_ok=True,
             ida=("quarta, 30 de dezembro", "conexão de 2h15 em São Paulo", "12h50"),
             volta=("quarta, 13 de janeiro", "conexão de 1h10 em Lima", "11h45"),
             chega="30/12 às 14:50", pousa="14/01 às 06:45",
             legs=[L("LA 4505", "CWB", "GRU", "30 dez · 05:00", "30 dez · 06:15", "1h15", "295", ECO, "L"),
                   L("LA 8112", "GRU", "MEX", "30 dez · 08:30", "30 dez · 14:50", "9h20", "789", ECO, "L"),
                   L("LA 2471", "MEX", "LIM", "13 jan · 16:00", "13 jan · 23:00", "6h00", "320", ECO, "X"),
                   L("LA 2462", "LIM", "CWB", "14 jan · 00:10", "14 jan · 06:45", "4h35", "320", ECO, "X")]),
        dict(t="LATAM · Premium Business nos voos internacionais", cia="LA", classe=PB, total=37832.74, bag="2 malas despachadas", bag_ok=True,
             ida=("quarta, 30 de dezembro", "conexão de 2h15 em São Paulo", "12h50"),
             volta=("quarta, 13 de janeiro", "conexão de 1h55 em São Paulo", "12h00"),
             chega="30/12 às 14:50", pousa="14/01 às 08:15",
             legs=[L("LA 4505", "CWB", "GRU", "30 dez · 05:00", "30 dez · 06:15", "1h15", "295", PE, "W"),
                   L("LA 8112", "GRU", "MEX", "30 dez · 08:30", "30 dez · 14:50", "9h20", "789", PB, "W"),
                   L("LA 8113", "MEX", "GRU", "13 jan · 17:15", "14 jan · 05:20", "9h05", "789", PB, "D"),
                   L("LA 3284", "GRU", "CWB", "14 jan · 07:15", "14 jan · 08:15", "1h00", "321", PE, "D")]),
    ]),
    dict(nome="Davi", rota="Cusco ⇄ Cidade do México", ops=[
        dict(t="Avianca · classe econômica", cia="AV", classe=ECO, total=6500.23, bag="sem mala despachada", bag_ok=False,
             ida=("terça, 29 de dezembro", "conexão de 4h50 em Bogotá", "13h05"),
             volta=("sexta, 8 de janeiro", "conexão de 3h00 em Bogotá", "11h05"),
             chega="30/12 às 05:15", pousa="09/01 às 11:25",
             legs=[L("AV 104", "CUZ", "BOG", "29 dez · 17:10", "29 dez · 20:45", "3h35", "32N", ECO, "W"),
                   L("AV 168", "BOG", "MEX", "30 dez · 01:35", "30 dez · 05:15", "4h40", "32N", ECO, "W"),
                   L("AV 23", "MEX", "BOG", "08 jan · 23:20", "09 jan · 05:00", "4h40", "320", ECO, "S"),
                   L("AV 105", "BOG", "CUZ", "09 jan · 08:00", "09 jan · 11:25", "3h25", "32N", ECO, "S")]),
        dict(t="LATAM · classe econômica · chega junto com o Claudio", cia="LA", classe=ECO, total=13570.94, bag="sem mala despachada", bag_ok=False,
             ida=("quarta, 30 de dezembro (madrugada)", "conexão de 8h15 em Lima", "15h45"),
             volta=("sexta, 8 de janeiro", "conexão de 2h00 em Santiago", "13h40"),
             chega="30/12 às 15:00", pousa="09/01 às 10:30",
             legs=[L("LA 2222", "CUZ", "LIM", "30 dez · 00:15", "30 dez · 01:40", "1h25", "320", ECO, "L"),
                   L("LA 2472", "LIM", "MEX", "30 dez · 09:55", "30 dez · 15:00", "6h05", "320", ECO, "L"),
                   L("LA 621", "MEX", "SCL", "08 jan · 19:50", "09 jan · 06:50", "8h00", "788", ECO, "L"),
                   L("LA 2367", "SCL", "CUZ", "09 jan · 08:50", "09 jan · 10:30", "3h40", "320", ECO, "L")]),
        dict(t="LATAM · classe econômica · chega um dia antes", cia="LA", classe=ECO, total=13585.26, bag="sem mala despachada", bag_ok=False,
             ida=("terça, 29 de dezembro", "conexão de 2h10 em Lima", "9h40"),
             volta=("sexta, 8 de janeiro", "conexão de 2h00 em Santiago", "13h40"),
             chega="29/12 às 13:50", pousa="09/01 às 10:30",
             legs=[L("LA 2167", "CUZ", "LIM", "29 dez · 05:10", "29 dez · 06:35", "1h25", "320", ECO, "L"),
                   L("LA 2472", "LIM", "MEX", "29 dez · 08:45", "29 dez · 13:50", "6h05", "320", ECO, "L"),
                   L("LA 621", "MEX", "SCL", "08 jan · 19:50", "09 jan · 06:50", "8h00", "788", ECO, "L"),
                   L("LA 2367", "SCL", "CUZ", "09 jan · 08:50", "09 jan · 10:30", "3h40", "320", ECO, "L")]),
    ]),
]
for p in PAX:
    tots = [o["total"] for o in p["ops"]]
    assert tots == sorted(tots), p["nome"]


def leg(l):
    k, nome = l["cls"]
    cia, cor = CIA[l["num"][:2]]
    return (f'<div class="leg"><div class="fl"><span class="cia" style="background:{cor}">{cia}</span>{l["num"]}'
            f'<b>{l["a"]} → {l["b"]}</b>{AP[l["a"]]} → {AP[l["b"]]}<br>{l["d"]} · {EQ[l["eq"]]}</div>'
            f'<div class="rt"><div class="pt"><div class="code">{l["a"]}</div><div class="tm">{l["s"]}</div></div><div class="arrow">{ARROW}</div>'
            f'<div class="pt"><div class="code">{l["b"]}</div><div class="tm">{l["c"]}</div></div></div>'
            f'<div class="cls"><span class="klass {k}">{nome}</span><span class="fare">tarifa {l["tf"]}</span></div></div>')


def air(p, i, o):
    cia, cor = CIA[o["cia"]]
    k, nome = o["classe"]
    bag = f'<span class="tg {"ok" if o["bag_ok"] else "no"}">{o["bag"].capitalize()}</span>'
    lg = o["legs"]
    return f'''    <div class="air">
      <div class="air-head"><div class="dir">{p["nome"]} · Opção {i} · {o["t"]}</div><div class="route">chega à Cidade do México {o["chega"]}</div></div>
      <div class="cias"><span class="k">Companhia</span><span class="cia big" style="background:{cor}">{cia}</span><span class="k" style="margin-left:14px">Classe</span><span class="klass {k} big">{nome}</span><span style="margin-left:auto">{bag}</span></div>
      <div class="cnx">IDA · {o["ida"][0]} · {o["ida"][1]} · {o["ida"][2]} no total</div>
      {leg(lg[0])}
      {leg(lg[1])}
      <div class="cnx">VOLTA · {o["volta"][0]} · {o["volta"][1]} · {o["volta"][2]} no total</div>
      {leg(lg[2])}
      {leg(lg[3])}
      <div class="air-foot"><span class="l">{p["nome"]} · 1 adulto · {o["bag"]}</span><div class="a"><div class="t">{brl(o["total"])}</div><div class="p">total para 1 passageiro · até {parc(o["total"], 5)}</div></div></div>
    </div>'''


NOTA_PAX = {
    "Claudio": "Na Opção 2, os voos internacionais (São Paulo ⇄ Cidade do México) são em <b>Premium Business</b>, a classe executiva da LATAM, e os trechos Curitiba ⇄ São Paulo em Premium Economy. A Opção 2 inclui <b>2 malas despachadas</b>; a Opção 1, uma. Na volta, a Opção 1 conecta em Lima e a Opção 2 em São Paulo.",
    "Davi": "As três opções são <b>sem mala despachada</b>; a mala pode ser incluída à parte. Na Opção 2, Davi pousa na Cidade do México às 15:00 de 30/12, dez minutos depois do Claudio, e os dois seguem juntos; a saída de Cusco é na madrugada de 30/12 (00:15), com espera de 8h15 em Lima. Na Opção 3, Davi chega em 29/12: a noite de 29/12 não está nesta cotação.",
}
aereo = ""
for p in PAX:
    aereo += (f'    <div class="pax-head"><span class="who">Passageiro</span><h3>{p["nome"]}</h3><span class="sub">{p["rota"]} · '
              f'{len(p["ops"])} opções · escolher 1</span></div>\n')
    aereo += "\n".join(air(p, i, o) for i, o in enumerate(p["ops"], 1)) + "\n"
    aereo += f'    <p class="note" style="margin-top:14px">{NOTA_PAX[p["nome"]]}</p>\n'

# ---------------------------------------------------------------- hotéis
BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'
BK = "https://cf.bstatic.com/xdata/images/hotel/max1024x768/{}.jpg?k={}&o="
TA = "https://dynamic-media-cdn.tripadvisor.com/media/photo-o/{}?w=1100&h=-1&s=1"
HOTEIS = [
    dict(nome="City Express by Marriott Tehuacán", loc="Av. Adolfo López Mateos · zona comercial de Tehuacán",
         quarto="2 quartos Single · cama queen · 1 quarto para cada", v=930.00,
         bom="Hotel de rede, moderno e prático, ao lado de um centro comercial com restaurantes. Café da manhã americano incluído, "
             "academia e estacionamento gratuito.", tags=["Café da manhã", "Estacionamento gratuito", "Academia"],
         fotos=[BK.format(508348515, "15dcda5fa73ab352de839f921d75e882a3194a81160c52c3076aa72bd00aee25"),
                TA.format("25/dc/78/aa/habitaciones-sencillas.jpg"),
                BK.format(482625258, "261b1980b4ea60b880bb66f74586308761c5c57939803c8b66cd0223a4172f04"),
                TA.format("25/dc/78/ad/desayuno-en-cortesia.jpg"),
                TA.format("25/dc/78/b1/desayunador-con-los-mas.jpg"),
                TA.format("25/dc/78/b0/lobby.jpg")]),
    dict(nome="Hotel Zenith", loc="1 Poniente · centro de Tehuacán, perto da catedral",
         quarto="2 quartos Deluxe · cama de casal · 1 quarto para cada", v=1014.00,
         bom="Hotel boutique no centro histórico, com terraço, spa e restaurante. Um dos hotéis mais bem avaliados de Tehuacán, "
             "a poucos passos da catedral e do Parque Juárez.", tags=["Café da manhã", "Centro", "Spa", "Terraço"],
         fotos=[TA.format("06/a8/43/30/hotel-zenith.jpg"),
                BK.format(613216449, "ce4cf33ed9e7e197e2ff91ed3895376d813fa4de08a04be958744ed6e4cde76e"),
                BK.format(238820028, "3d42a6bd749bb10a89a9ed0501872ea19776a5202960b06bb7b678ff93dcda63"),
                BK.format(238818675, "202a98f854986d065e3ccd74ee4f515e39d68916f4f5152cdc925095334c0a6b"),
                TA.format("14/e5/ed/2f/photo0jpg.jpg"),
                TA.format("06/a8/43/cf/hotel-zenith.jpg")]),
]
assert [h["v"] for h in HOTEIS] == sorted(h["v"] for h in HOTEIS)


def galeria(fs):
    imgs = [f'<img src="{esc(u)}" alt="Foto do hotel" loading="lazy" referrerpolicy="no-referrer" onerror="this.style.display=\'none\'">' for u in fs[:6]]
    return f'<div class="hgal six">{"".join(imgs)}</div>'


def card(h):
    tags = " ".join(f'<span class="tg ok">{t}</span>' for t in h["tags"])
    return (f'        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span>{h["nome"]}<span class="loc2">{h["loc"]}</span></span></div>'
            f'<div class="hotel-price"><div class="u">total · 2 quartos</div><div class="v">{brl(h["v"])}</div><div class="u">1 noite · até {parc(h["v"], 10)}</div></div></div>{galeria(h["fotos"])}'
            f'<div class="hotel-room"><b>{h["quarto"]}</b> · com café da manhã · 1 noite · {brl(h["v"] / 2)} por quarto<div class="bom">{h["bom"]}</div></div>'
            f'<div class="tags">{tags}</div></div>')


hoteis = f'''    <div class="city-block">
      <div class="city-head"><h3>Tehuacán · Puebla</h3><span class="dates">30 – 31 DEZ · 1 noite</span></div>
      <div class="hgrid">
{chr(10).join(card(h) for h in HOTEIS)}
      </div>
    </div>'''

# ---------------------------------------------------------------- resumo
C, D = PAX[0]["ops"], PAX[1]["ops"]
MIN_T = round(C[0]["total"] + D[0]["total"] + HOTEIS[0]["v"], 2)
MAX_T = round(C[-1]["total"] + D[-1]["total"] + HOTEIS[-1]["v"], 2)
JUNTOS = round(C[0]["total"] + D[1]["total"] + HOTEIS[0]["v"], 2)
assert (MIN_T, MAX_T, JUNTOS) == (17805.49, 52432.00, 24876.20), (MIN_T, MAX_T, JUNTOS)

R = ['      <tr class="head-row"><td>Opção</td><td>Detalhe</td><td class="v">Valor</td></tr>']
for p in PAX:
    R.append(f'      <tr class="sec-row"><td colspan="3">Aéreo · {p["nome"]} <span>· {p["rota"]} · 1 passageiro · escolher 1</span></td></tr>')
    for i, o in enumerate(p["ops"], 1):
        cia, cor = CIA[o["cia"]]
        R.append(f'      <tr><td><b>Opção {i}</b> <span class="cia" style="background:{cor}">{cia}</span><div class="rm">{o["classe"][1]} · {o["bag"]} · chega {o["chega"]}</div></td>'
                 f'<td>volta · pousa {o["pousa"]}</td><td class="v">{brl(o["total"])}</td></tr>')
R.append('      <tr class="sec-row"><td colspan="3">Hospedagem · Tehuacán <span>· 30 a 31/12 · 1 noite · 2 quartos · escolher 1</span></td></tr>')
for h in HOTEIS:
    R.append(f'      <tr><td><b>{h["nome"]}</b><div class="rm">{h["quarto"]} · com café da manhã</div></td><td>30 a 31/12</td><td class="v">{brl(h["v"])}</td></tr>')
R.append(f'      <tr class="total-row"><td colspan="2">Total da viagem · aéreo dos 2 + hospedagem</td><td class="v">{brl(MIN_T)} – {brl(MAX_T)[3:]}</td></tr>')
rows = "\n".join(R)

# ---------------------------------------------------------------- roteiro
Q, S = '<span class="tag-q">cotado</span>', '<span class="tag-s">sugestão</span>'
DIAS = [
    ("29", "Dez", "terça", "Cusco", "Davi embarca (Opções 1 e 3)", [
        f"Opção 1 · Avianca: saída de Cusco às 17:10, via Bogotá {Q}",
        f"Opção 3 · LATAM: saída de Cusco às 05:10, via Lima, com chegada à Cidade do México às 13:50 {Q}"]),
    ("30", "Dez", "quarta", "Cidade do México · Tehuacán", "Chegada ao México", [
        f"Claudio: saída de Curitiba às 05:00, conexão em São Paulo e chegada à Cidade do México às 14:50 {Q}",
        f"Davi: chegada à Cidade do México às 05:15 (Opção 1) ou às 15:00 (Opção 2, saída de Cusco às 00:15) {Q}",
        f"Cidade do México → Tehuacán, cerca de 250 km de estrada (transporte a cotar) {S}",
        f"Check-in no hotel em Tehuacán, 2 quartos com café da manhã {Q}"]),
    ("31", "Dez", "quinta", "Tehuacán", "Tehuacán", [
        f"Café da manhã no hotel e check-out {Q}",
        f"Centro de Tehuacán: catedral, Parque Juárez e os portais {S}"]),
    ("08", "Jan", "sexta", "Cidade do México", "Volta do Davi", [
        f"Saída da Cidade do México às 19:50 via Santiago (Opções 2 e 3, LATAM) ou às 23:20 via Bogotá (Opção 1, Avianca) {Q}"]),
    ("09", "Jan", "sábado", "Cusco", "Davi chega a Cusco", [
        f"Pouso em Cusco às 10:30 (LATAM) ou às 11:25 (Avianca) {Q}"]),
    ("13", "Jan", "quarta", "Cidade do México", "Volta do Claudio", [
        f"Saída da Cidade do México às 16:00 via Lima (Opção 1) ou às 17:15 via São Paulo (Opção 2) {Q}"]),
    ("14", "Jan", "quinta", "Curitiba", "Claudio chega a Curitiba", [
        f"Pouso em Curitiba às 06:45 (Opção 1) ou às 08:15 (Opção 2) {Q}"]),
]
roteiro = "\n".join(f'''    <div class="dayrow">
      <div class="daynum"><div class="d">{d}</div><div class="m">{m}</div><div class="w">{w}</div></div>
      <div class="daybody"><span class="city">{c}</span>
        <h4>{t}</h4>
        <ul>{"".join(f"<li>{x}</li>" for x in its)}</ul>
      </div>
    </div>''' for d, m, w, c, t, its in DIAS)

CHIP = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
chips = "\n      ".join(CHIP.format(**c) for c in [
    dict(svg='<circle cx="9" cy="7" r="3"/><circle cx="16" cy="8" r="2.5"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5M15 20c0-2 .8-3.4 2-4"/>', n="2", t="Viajantes"),
    dict(svg='<path d="M2 16l20-6-2-3-7 2-5-6-2 1 3 7-5 2-2-2-1 1z"/>', n="5", t="Opções de voo"),
    dict(svg='<path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/>', n="2", t="Opções de hotel"),
    dict(svg='<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>', n="1", t="Noite em Tehuacán"),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · México — Claudio e Davi</title>
<meta property="og:title" content="Cidade do México e Tehuacán — Claudio e Davi">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
{CSS}
</head>
<body>
<div class="page">
  <div class="brandbar"><img src="img/logo-green.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'"></div>

  <header class="hero">
    <div class="eyebrow">Cotação para sua viagem</div>
    <h1>CIDADE DO MÉXICO <span class="amp">&amp;</span> TEHUACÁN</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Claudio Paciornik e Davi</b> · 2 adultos — <b>29 de dezembro de 2026 a 14 de janeiro de 2027</b></p>
    <div class="hero-img">
      <img src="{esc(CAPA["url"])}" alt="{esc(CAPA["alt"])}" referrerpolicy="no-referrer" onerror="this.style.display='none'">
    </div>
    <div class="hero-info">
      <div>
        <div class="lbl">Roteiro</div>
        <p><b>Claudio:</b> Curitiba → Cidade do México (30/12) · volta em 13/01<br><b>Davi:</b> Cusco → Cidade do México (29 ou 30/12) · volta em 08/01<br>Os dois: Tehuacán, 1 noite (30 a 31/12)</p>
        <p class="sm">Cotação emitida em <b>{EMISSAO}</b> · valores em <b>reais</b> · aéreo por passageiro</p>
      </div>
      <div class="r"><div class="lbl">Contato</div><p>+55 41 99189-6076<br>Curitiba - PR</p></div>
    </div>
    <div class="gloss">
      {chips}
    </div>
  </header>

  <section class="section sh">
    <span class="eyebrow">Aéreo</span>
    <h2>Voos</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Os voos estão separados por passageiro: Claudio sai de Curitiba e Davi sai de Cusco. Horários locais de cada aeroporto. Valores totais para <b>1 passageiro</b>, em reais. Aéreo em até <b>5x</b>. <b>Escolher 1 opção para cada um.</b></p>
{aereo}  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Hospedagem</span>
    <h2>Hotéis</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Uma noite em Tehuacán, de 30 para 31/12, com café da manhã. Valores em reais, <b>total para 2 quartos individuais</b> (um para o Claudio e um para o Davi), do mais em conta para o mais caro. Hotéis em até <b>10x</b>. <b>Escolher 1 hotel.</b></p>
{hoteis}
  </section>

  <section class="section sh">
    <span class="eyebrow">Dia a dia</span>
    <h2>Roteiro</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">O que está nesta cotação aparece como <span class="tag-q">cotado</span>. As ideias são <span class="tag-s">sugestão</span> nossa e não estão incluídas. Entre 31/12 e as datas de volta não há serviços cotados.</p>
{roteiro}
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores em reais. Aéreo por passageiro; hotel para os 2 quartos. Escolher 1 voo para o Claudio, 1 voo para o Davi e 1 hotel. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
{rows}
    </table></div>
    <div class="flval"><span class="lbl">Total da viagem · 2 passageiros</span><div class="amt"><div class="t">{brl(MIN_T)} a {brl(MAX_T)}</div><div class="p">conforme os voos e o hotel escolhidos</div></div></div>
    <p class="note" style="margin-top:12px"><b>Como é calculado:</b> o menor valor soma a Opção 1 do Claudio (LATAM econômica), a Opção 1 do Davi (Avianca) e o City Express. O maior soma a Opção 2 do Claudio (Premium Business), a Opção 3 do Davi e o Hotel Zenith. Com o Davi na Opção 2, chegando junto com o Claudio, o total fica em <b>{brl(JUNTOS)}</b> (Claudio na Opção 1 e City Express).</p>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>Hotéis em <b>até 10x</b> · aéreo em <b>até 5x</b></p>
        <p class="sm">Os valores são confirmados na data do fechamento, sujeitos à disponibilidade.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b></p>
        <p class="sm">O aéreo é tarifado em reais pela companhia. Os valores podem mudar até o fechamento.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Inclui</h4>
      <ul>
        <li>Aéreo do Claudio, Curitiba ⇄ Cidade do México, na opção escolhida</li>
        <li>Aéreo do Davi, Cusco ⇄ Cidade do México, na opção escolhida</li>
        <li>1 noite em Tehuacán (30 a 31/12), 2 quartos individuais com café da manhã, no hotel escolhido</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Transporte Cidade do México ⇄ Tehuacán (cerca de 250 km) e traslados de aeroporto</li>
        <li>Hospedagem nas demais noites, inclusive a de 29/12 na Opção 3 do Davi</li>
        <li>Mala despachada nas opções do Davi</li>
        <li>Seguro viagem, taxa de hospedagem local cobrada pelo hotel, refeições não descritas e despesas pessoais</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>Para entrar no México, brasileiros precisam de visto mexicano ou de um visto válido dos Estados Unidos, Canadá, Reino Unido, Japão ou espaço Schengen. Confira os documentos de cada viajante antes da emissão.</li>
        <li>Este documento não constitui confirmação ou reserva firme dos serviços descritos. Os valores e a disponibilidade são confirmados apenas no pagamento.</li>
      </ul>
    </div>
  </section>

  <footer class="footer">
    <img class="footlogo" src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'">
    <div class="contact">+55 41 99189-6076<br>Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR</div>
    <div class="fnote">*Nada reservado, apenas cotado.</div>
    <div class="credit">{CAPA["credito"]}</div>
    <div class="credit">Fotos dos hotéis: Booking.com e Tripadvisor</div>
  </footer>
</div>
</body>
</html>
"""
(ROOT / "src").mkdir(exist_ok=True)
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()), MIN_T, MAX_T, JUNTOS)
