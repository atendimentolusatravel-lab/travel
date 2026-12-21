#!/usr/bin/env python3
"""Gera src/index.html — nova cotação Claudio Paciornik e Taki · México · 29/12/2026 a 14/01/2027.

Fonte: 4 imagens enviadas pela agência em 21/12/2026: voos do Claudio (substituídos no mesmo dia, duas vezes; valem as 3 opções da 6ª imagem, saindo de Curitiba às 05:00 de 29/12, mais a Premium Economy com volta por Lima da 7ª imagem), voos do Taki
(2 opções, saindo de Cusco), hotéis em Tehuacán (30 a 31/12) e 2 carros (Oaxaca → aeroporto da Cidade do México).
Valores em BRL + 5% sobre cada valor cotado (mesma regra aplicada à cotação anterior do Claudio).
Nenhum fornecedor aparece na página. Fotos dos hotéis: Booking.com e Tripadvisor.
"""
import pathlib
from decimal import Decimal, ROUND_HALF_UP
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

EMISSAO = "21/12/2026"
CAPA = dict(url="https://upload.wikimedia.org/wikipedia/commons/thumb/4/4d/CatedralTehuac%C3%A1n.JPG/1920px-CatedralTehuac%C3%A1n.JPG",
            alt="A Catedral de Tehuacán iluminada à noite",
            credito="Foto da capa: Danielllerandi, CC BY-SA 3.0, via Wikimedia Commons")

MARGEM = Decimal("1.05")


def up(x):
    return float((Decimal(str(x)) * MARGEM).quantize(Decimal("0.01"), ROUND_HALF_UP))


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def parc(x, n):
    return f"{n}x de {brl(x / n)}"


# ---------------------------------------------------------------- aéreo
ARROW = '<svg width="34" height="12" viewBox="0 0 34 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M0 6h32M27 1l5 5-5 5"/></svg>'
AP = {"CWB": "Curitiba", "GRU": "São Paulo (Guarulhos)", "MEX": "Cidade do México", "LIM": "Lima", "CUZ": "Cusco", "SCL": "Santiago do Chile"}
EQ = {"295": "Embraer 195-E2", "789": "Boeing 787-9", "788": "Boeing 787-8", "320": "Airbus A320", "319": "Airbus A319", "321": "Airbus A321"}
ECO, PE, PB = ("eco", "Econômica"), ("prem", "Premium Economy"), ("prem", "Premium Business")


def L(num, a, b, s, c, d, eq, cls, tf):
    return dict(num=num, a=a, b=b, s=s, c=c, d=d, eq=eq, cls=cls, tf=tf)


IDA_C = [L("LA 4505", "CWB", "GRU", "29 dez · 05:00", "29 dez · 06:15", "1h15", "295", ECO, "L"),
         L("LA 8112", "GRU", "MEX", "29 dez · 08:30", "29 dez · 14:50", "9h20", "789", ECO, "L")]
VOLTA_C = [L("LA 2471", "MEX", "LIM", "13 jan · 16:00", "13 jan · 23:00", "6h00", "320", ECO, "X"),
           L("LA 2462", "LIM", "CWB", "14 jan · 00:10", "14 jan · 06:45", "4h35", "320", ECO, "X")]
IDA_T = [L("LA 2222", "CUZ", "LIM", "29 dez · 00:15", "29 dez · 01:40", "1h25", "320", ECO, None),
         L("LA 2472", "LIM", "MEX", "29 dez · 08:45", "29 dez · 13:50", "6h05", "320", ECO, None)]


def fare(legs, tf):
    return [dict(l, tf=tf) if l["tf"] is None else l for l in legs]


IDA_GRU = ("terça, 29 de dezembro", "conexão de 2h15 em São Paulo", "12h50")
VOLTA_LIM = ("quarta, 13 de janeiro", "conexão de 1h10 em Lima", "11h45")
PAX = [
    dict(nome="Claudio", rota="Curitiba ⇄ Cidade do México", ops=[
        dict(t="LATAM · econômica · tarifa Standard", classe=ECO, total=8605.04, bag="1 mala despachada", bag_ok=True,
             ida=IDA_GRU, volta=VOLTA_LIM, chega="29/12 às 14:50", pousa="14/01 às 06:45", volta_dia="13/01",
             legs=IDA_C + VOLTA_C),
        dict(t="LATAM · econômica · tarifa Full", classe=ECO, total=10294.83, bag="1 mala despachada", bag_ok=True,
             ida=IDA_GRU, volta=VOLTA_LIM, chega="29/12 às 14:50", pousa="14/01 às 06:45", volta_dia="13/01",
             legs=IDA_C + VOLTA_C),
        dict(t="LATAM · Premium Economy", classe=PE, total=12841.66, bag="1 mala despachada", bag_ok=True,
             ida=("terça, 29 de dezembro (noite)", "conexões em São Paulo (5h50, de madrugada) e Lima (3h10)", "21h25"),
             volta=VOLTA_LIM, chega="30/12 às 15:00", pousa="14/01 às 06:45", volta_dia="13/01",
             legs=[L("LA 4569", "CWB", "GRU", "29 dez · 20:35", "29 dez · 21:45", "1h10", "295", PE, "W"),
                   L("LA 8004", "GRU", "LIM", "30 dez · 03:35", "30 dez · 06:45", "5h10", "320", PE, "W"),
                   L("LA 2472", "LIM", "MEX", "30 dez · 09:55", "30 dez · 15:00", "6h05", "320", PE, "W"),
                   L("LA 2471", "MEX", "LIM", "13 jan · 16:00", "13 jan · 23:00", "6h00", "320", PE, "W"),
                   L("LA 2462", "LIM", "CWB", "14 jan · 00:10", "14 jan · 06:45", "4h35", "320", PE, "W")]),
        dict(t="LATAM · Premium Business nos voos internacionais", classe=PB, total=37537.26, bag="2 malas despachadas", bag_ok=True,
             ida=IDA_GRU,
             volta=("quarta, 13 de janeiro", "conexão de 1h55 em São Paulo", "12h00"),
             chega="29/12 às 14:50", pousa="14/01 às 08:15", volta_dia="13/01",
             legs=[L("LA 4505", "CWB", "GRU", "29 dez · 05:00", "29 dez · 06:15", "1h15", "295", PE, "W"),
                   L("LA 8112", "GRU", "MEX", "29 dez · 08:30", "29 dez · 14:50", "9h20", "789", PB, "W"),
                   L("LA 8113", "MEX", "GRU", "13 jan · 17:15", "14 jan · 05:20", "9h05", "789", PB, "D"),
                   L("LA 3284", "GRU", "CWB", "14 jan · 07:15", "14 jan · 08:15", "1h00", "321", PE, "D")]),
    ]),
    dict(nome="Taki", rota="Cusco ⇄ Cidade do México", ops=[
        dict(t="LATAM · econômica · tarifa Light", classe=ECO, total=7628.18, bag="sem mala despachada", bag_ok=False,
             ida=("terça, 29 de dezembro (madrugada)", "conexão de 7h05 em Lima", "14h35"),
             volta=("quinta, 7 de janeiro", "conexão de 6h10 em Lima", "13h30"),
             chega="29/12 às 13:50", pousa="08/01 às 06:30", volta_dia="07/01",
             legs=fare(IDA_T, "N") + [L("LA 2471", "MEX", "LIM", "07 jan · 16:00", "07 jan · 23:00", "6h00", "320", ECO, "N"),
                                     L("LA 2011", "LIM", "CUZ", "08 jan · 05:10", "08 jan · 06:30", "1h20", "319", ECO, "N")]),
        dict(t="LATAM · econômica · tarifa Light", classe=ECO, total=12818.35, bag="sem mala despachada", bag_ok=False,
             ida=("terça, 29 de dezembro (madrugada)", "conexão de 7h05 em Lima", "14h35"),
             volta=("quinta, 7 de janeiro", "conexão de 2h00 em Santiago", "13h40"),
             chega="29/12 às 13:50", pousa="08/01 às 10:30", volta_dia="07/01",
             legs=fare(IDA_T, "L") + [L("LA 621", "MEX", "SCL", "07 jan · 19:50", "08 jan · 06:50", "8h00", "788", ECO, "L"),
                                     L("LA 2367", "SCL", "CUZ", "08 jan · 08:50", "08 jan · 10:30", "3h40", "320", ECO, "L")]),
    ]),
]
for p in PAX:
    for o in p["ops"]:
        o["total"] = up(o["total"])
    tots = [o["total"] for o in p["ops"]]
    assert tots == sorted(tots), p["nome"]


def leg(l):
    k, nome = l["cls"]
    return (f'<div class="leg"><div class="fl"><span class="cia" style="background:#1b0088">LATAM</span>{l["num"]}'
            f'<b>{l["a"]} → {l["b"]}</b>{AP[l["a"]]} → {AP[l["b"]]}<br>{l["d"]} · {EQ[l["eq"]]}</div>'
            f'<div class="rt"><div class="pt"><div class="code">{l["a"]}</div><div class="tm">{l["s"]}</div></div><div class="arrow">{ARROW}</div>'
            f'<div class="pt"><div class="code">{l["b"]}</div><div class="tm">{l["c"]}</div></div></div>'
            f'<div class="cls"><span class="klass {k}">{nome}</span><span class="fare">tarifa {l["tf"]}</span></div></div>')


def air(p, i, o):
    k, nome = o["classe"]
    bag = f'<span class="tg {"ok" if o["bag_ok"] else "no"}">{o["bag"].capitalize()}</span>'
    lg = o["legs"]
    n_ida = next(j for j, l in enumerate(lg) if l["a"] == "MEX")
    ida = "\n      ".join(leg(l) for l in lg[:n_ida])
    volta = "\n      ".join(leg(l) for l in lg[n_ida:])
    return f'''    <div class="air">
      <div class="air-head"><div class="dir">{p["nome"]} · Opção {i} · {o["t"]}</div><div class="route">chega à Cidade do México {o["chega"]}</div></div>
      <div class="cias"><span class="k">Companhia</span><span class="cia big" style="background:#1b0088">LATAM</span><span class="k" style="margin-left:14px">Classe</span><span class="klass {k} big">{nome}</span><span style="margin-left:auto">{bag}</span></div>
      <div class="cnx">IDA · {o["ida"][0]} · {o["ida"][1]} · {o["ida"][2]} no total</div>
      {ida}
      <div class="cnx">VOLTA · {o["volta"][0]} · {o["volta"][1]} · {o["volta"][2]} no total</div>
      {volta}
      <div class="air-foot"><span class="l">{p["nome"]} · 1 adulto · {o["bag"]}</span><div class="a"><div class="t">{brl(o["total"])}</div><div class="p">total para 1 passageiro · até {parc(o["total"], 5)}</div></div></div>
    </div>'''


NOTA_PAX = {
    "Claudio": "Todas as opções saem de <b>Curitiba</b> e voltam em <b>13/01</b>, no dia da devolução do carro no aeroporto. "
               "Nas Opções 1, 2 e 4, a saída é às 05:00 de 29/12, com conexão de 2h15 em Guarulhos e voo direto até a Cidade do México, onde pousam às <b>14:50 de 29/12</b>, uma hora depois do Taki. "
               "As Opções 1 e 2 têm os mesmos voos, em econômica com 1 mala; a tarifa Full tem regras de alteração e reembolso mais flexíveis que a Standard. "
               "A Opção 3 é em Premium Economy em todos os trechos, com 1 mala: sai de Curitiba às 20:35 de 29/12, espera 5h50 de madrugada em Guarulhos, passa por Lima e pousa na Cidade do México às <b>15:00 de 30/12</b>. "
               "As Opções 1, 2 e 3 <b>voltam por Lima</b>, com pouso em Curitiba às 06:45 de 14/01. "
               "A Opção 4 é em Premium Business (a classe executiva da LATAM) nos voos entre São Paulo e a Cidade do México, com 2 malas; os trechos entre Curitiba e São Paulo são em Premium Economy. A volta é direta para Guarulhos, com pouso em Curitiba às 08:15 de 14/01.",
    "Taki": "As duas opções são <b>sem mala despachada</b>; a mala pode ser incluída à parte. A ida é a mesma: saída de Cusco à 00:15 de 29/12, espera de 7h05 em Lima e pouso na Cidade do México às 13:50 de 29/12. "
            "A volta é em <b>07/01</b>, saindo da Cidade do México: às 16:00 via Lima (Opção 1) ou às 19:50 via Santiago (Opção 2).",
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
         quarto="2 quartos Single · cama queen · 1 quarto para cada", v=923.00,
         bom="Hotel de rede, moderno e prático, ao lado de um centro comercial com restaurantes. Café da manhã americano incluído, "
             "academia e estacionamento gratuito.", tags=["Café da manhã", "Estacionamento gratuito", "Academia"],
         fotos=[BK.format(508348515, "15dcda5fa73ab352de839f921d75e882a3194a81160c52c3076aa72bd00aee25"),
                TA.format("25/dc/78/aa/habitaciones-sencillas.jpg"),
                BK.format(482625258, "261b1980b4ea60b880bb66f74586308761c5c57939803c8b66cd0223a4172f04"),
                TA.format("25/dc/78/ad/desayuno-en-cortesia.jpg"),
                TA.format("25/dc/78/b1/desayunador-con-los-mas.jpg"),
                TA.format("25/dc/78/b0/lobby.jpg")]),
    dict(nome="Hotel Zenith", loc="1 Poniente · centro de Tehuacán, perto da catedral",
         quarto="2 quartos Deluxe · cama de casal · 1 quarto para cada", v=996.00,
         bom="Hotel boutique no centro histórico, com terraço, spa e restaurante. Um dos hotéis mais bem avaliados de Tehuacán, "
             "a poucos passos da catedral e do Parque Juárez.", tags=["Café da manhã", "Centro", "Spa", "Terraço"],
         fotos=[TA.format("06/a8/43/30/hotel-zenith.jpg"),
                BK.format(613216449, "ce4cf33ed9e7e197e2ff91ed3895376d813fa4de08a04be958744ed6e4cde76e"),
                BK.format(238820028, "3d42a6bd749bb10a89a9ed0501872ea19776a5202960b06bb7b678ff93dcda63"),
                BK.format(238818675, "202a98f854986d065e3ccd74ee4f515e39d68916f4f5152cdc925095334c0a6b"),
                TA.format("14/e5/ed/2f/photo0jpg.jpg"),
                TA.format("06/a8/43/cf/hotel-zenith.jpg")]),
]
for h in HOTEIS:
    h["v"] = up(h["v"])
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

# ---------------------------------------------------------------- carro
CAR_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 17h14M3 17v-4l2-5h14l2 5v4"/><circle cx="7.5" cy="17.5" r="1.8"/><circle cx="16.5" cy="17.5" r="1.8"/></svg>'
CARRO_COMUM = dict(
    ret="Aeroporto de Oaxaca (OAX) · sábado, 09/01 às 10:00",
    dev="Aeroporto Internacional da Cidade do México (MEX) · quarta, 13/01 às 10:00",
    itens=["Câmbio automático, ar-condicionado, 5 lugares, 5 portas, espaço para 3 malas",
           "Quilometragem livre",
           "Combustível: retirada e devolução com o tanque cheio",
           "Cancelamento sem custo até 05/01/2027"])
CARROS = [
    dict(CARRO_COMUM, loc="Europcar", mod="Toyota Corolla 2.0 automático", total=3419.72),
    dict(CARRO_COMUM, loc="Europcar", mod="Volkswagen Virtus 1.6 automático", total=3423.78),
]
for c in CARROS:
    c["total"] = up(c["total"])
assert [c["total"] for c in CARROS] == sorted(c["total"] for c in CARROS)


def car(i, c):
    li = "".join(f"<li>{x}</li>" for x in c["itens"])
    return f'''    <div class="svc">
      <div class="ic">{CAR_SVG}</div>
      <div class="d"><div class="t">Opção {i} · {c["loc"]} · {c["mod"]}</div>
        <div class="sub">Oaxaca → Cidade do México · 09/01 a 13/01</div>
        <p><b>Retirada:</b> {c["ret"]}<br><b>Devolução:</b> {c["dev"]}</p>
        <ul class="incl">{li}</ul>
      </div>
      <div class="dt"><div style="font-size:.66rem;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)">total</div><div style="font-family:'Cormorant Garamond',Georgia,serif;font-size:1.55rem;color:var(--green-dark)">{brl(c["total"])}</div><div style="font-weight:400;font-size:.74rem;color:var(--muted)">até {parc(c["total"], 5)}</div></div>
    </div>'''


carros = "\n".join(car(i, c) for i, c in enumerate(CARROS, 1))

# ---------------------------------------------------------------- resumo
C, T = PAX[0]["ops"], PAX[1]["ops"]
MIN_T = round(C[0]["total"] + T[0]["total"] + HOTEIS[0]["v"] + CARROS[0]["total"], 2)
MAX_T = round(C[-1]["total"] + T[-1]["total"] + HOTEIS[-1]["v"] + CARROS[-1]["total"], 2)
REC = MIN_T
assert (MIN_T, MAX_T) == (21604.74, 57514.16), (MIN_T, MAX_T)

R = ['      <tr class="head-row"><td>Opção</td><td>Detalhe</td><td class="v">Valor</td></tr>']
for p in PAX:
    R.append(f'      <tr class="sec-row"><td colspan="3">Aéreo · {p["nome"]} <span>· {p["rota"]} · 1 passageiro · escolher 1</span></td></tr>')
    for i, o in enumerate(p["ops"], 1):
        R.append(f'      <tr><td><b>Opção {i}</b> <span class="cia" style="background:#1b0088">LATAM</span><div class="rm">{o["t"].split(" · ", 1)[1]} · {o["bag"]}</div></td>'
                 f'<td>volta em {o["volta_dia"]} · pousa {o["pousa"]}</td><td class="v">{brl(o["total"])}</td></tr>')
R.append('      <tr class="sec-row"><td colspan="3">Hospedagem · Tehuacán <span>· 30 a 31/12 · 1 noite · 2 quartos · escolher 1</span></td></tr>')
for h in HOTEIS:
    R.append(f'      <tr><td><b>{h["nome"]}</b><div class="rm">{h["quarto"]} · com café da manhã</div></td><td>30 a 31/12</td><td class="v">{brl(h["v"])}</td></tr>')
R.append('      <tr class="sec-row"><td colspan="3">Aluguel de carro <span>· Oaxaca → aeroporto da Cidade do México · escolher 1</span></td></tr>')
for i, c in enumerate(CARROS, 1):
    R.append(f'      <tr><td><b>Opção {i} · {c["loc"]}</b><div class="rm">{c["mod"]}</div></td><td>09/01 a 13/01</td><td class="v">{brl(c["total"])}</td></tr>')
R.append(f'      <tr class="total-row"><td colspan="2">Total da viagem · aéreo dos 2 + hospedagem + carro</td><td class="v">{brl(MIN_T)} – {brl(MAX_T)[3:]}</td></tr>')
rows = "\n".join(R)

# ---------------------------------------------------------------- roteiro
Q, S = '<span class="tag-q">cotado</span>', '<span class="tag-s">sugestão</span>'
DIAS = [
    ("29", "Dez", "terça", "Cidade do México", "Chegada ao México", [
        f"Taki: saída de Cusco à 00:15, conexão em Lima e chegada à Cidade do México às 13:50 {Q}",
        f"Claudio: saída de Curitiba às 05:00, conexão em São Paulo e chegada à Cidade do México às 14:50 (Opções 1, 2 e 4) {Q}",
        f"Opção 3 do Claudio: saída de Curitiba às 20:35 para São Paulo, com espera de madrugada {Q}",
        f"Noite na Cidade do México (hospedagem não cotada) {S}"]),
    ("30", "Dez", "quarta", "Cidade do México · Tehuacán", "Estrada para Tehuacán", [
        f"Opção 3 do Claudio: chegada à Cidade do México às 15:00, via Lima {Q}",
        f"Cidade do México → Tehuacán, cerca de 250 km de estrada (transporte não cotado) {S}",
        f"Check-in no hotel em Tehuacán, 2 quartos com café da manhã {Q}"]),
    ("31", "Dez", "quinta", "Tehuacán", "Tehuacán", [
        f"Café da manhã no hotel e check-out {Q}",
        f"Centro de Tehuacán: catedral, Parque Juárez e os portais {S}"]),
    ("07", "Jan", "quinta", "Cidade do México", "Volta do Taki", [
        f"Saída da Cidade do México às 16:00 via Lima (Opção 1) ou às 19:50 via Santiago (Opção 2) {Q}"]),
    ("08", "Jan", "sexta", "Cusco", "Taki chega a Cusco", [
        f"Pouso em Cusco às 06:30 (Opção 1) ou às 10:30 (Opção 2) {Q}"]),
    ("09", "Jan", "sábado", "Oaxaca", "Retirada do carro", [
        f"Retirada do carro no aeroporto de Oaxaca às 10:00 {Q}",
        f"Oaxaca → Cidade do México, cerca de 460 km de estrada {S}"]),
    ("13", "Jan", "quarta", "Cidade do México", "Devolução do carro e volta do Claudio", [
        f"Devolução do carro no aeroporto da Cidade do México às 10:00 {Q}",
        f"Saída às 16:00 via Lima (Opções 1, 2 e 3) ou às 17:15, voo direto para São Paulo (Opção 4) {Q}"]),
    ("14", "Jan", "quinta", "Curitiba", "Claudio chega a Curitiba", [
        f"Pouso em Curitiba às 06:45 (Opções 1, 2 e 3) ou às 08:15, via São Paulo (Opção 4) {Q}"]),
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
    dict(svg='<path d="M2 16l20-6-2-3-7 2-5-6-2 1 3 7-5 2-2-2-1 1z"/>', n="6", t="Opções de voo"),
    dict(svg='<path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/>', n="2", t="Opções de hotel"),
    dict(svg='<path d="M5 17h14M3 17v-4l2-5h14l2 5v4"/><circle cx="7.5" cy="17.5" r="1.8"/><circle cx="16.5" cy="17.5" r="1.8"/>', n="2", t="Opções de carro"),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · México — Claudio e Taki</title>
<meta property="og:title" content="México — Claudio e Taki">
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
    <h1>MÉXICO <span class="amp">&amp;</span> TEHUACÁN</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Claudio Paciornik e Taki</b> · 2 adultos — <b>29 de dezembro de 2026 a 14 de janeiro de 2027</b></p>
    <div class="hero-img">
      <img src="{esc(CAPA["url"])}" alt="{esc(CAPA["alt"])}" referrerpolicy="no-referrer" onerror="this.style.display='none'">
    </div>
    <div class="hero-info">
      <div>
        <div class="lbl">Roteiro</div>
        <p><b>Claudio:</b> Curitiba → Cidade do México (29/12; 30/12 na Opção 3) · volta em 13/01<br><b>Taki:</b> Cusco → Cidade do México (29/12) · volta em 07/01<br>Os dois: Tehuacán, 1 noite (30 a 31/12) · carro de Oaxaca à Cidade do México (09 a 13/01)</p>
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
    <p class="note" style="margin-top:16px">Os voos estão separados por passageiro: Claudio sai de Curitiba e Taki sai de Cusco, os dois pela LATAM. Horários locais de cada aeroporto. Valores totais para <b>1 passageiro</b>, em reais, do mais em conta para o mais caro. Aéreo em até <b>5x</b>. <b>Escolher 1 opção para cada um.</b></p>
{aereo}  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Hospedagem</span>
    <h2>Hotéis</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Uma noite em Tehuacán, de 30 para 31/12, com café da manhã. Valores em reais, <b>total para 2 quartos individuais</b> (um para o Claudio e um para o Taki), do mais em conta para o mais caro. Hotéis em até <b>10x</b>. <b>Escolher 1 hotel.</b></p>
{hoteis}
  </section>

  <section class="section sh">
    <span class="eyebrow">Transporte</span>
    <h2>Aluguel de carro</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Carro retirado no aeroporto de Oaxaca em 09/01 e devolvido no aeroporto da Cidade do México em 13/01, no dia do voo de volta do Claudio. Valores totais em reais, do mais em conta para o mais caro. Carro em até <b>5x</b>. <b>Escolher 1 opção.</b></p>
{carros}
    <p class="note" style="margin-top:14px">O motorista precisa apresentar CNH válida, passaporte e cartão de crédito no próprio nome para a caução. Recomendamos a Permissão Internacional para Dirigir (PID), emitida pelo Detran.</p>
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Dia a dia</span>
    <h2>Roteiro</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">O que está nesta cotação aparece como <span class="tag-q">cotado</span>. As ideias são <span class="tag-s">sugestão</span> nossa e não estão incluídas.</p>
{roteiro}
  </section>

  <section class="section sh">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores em reais. Aéreo por passageiro; hotel para os 2 quartos; carro com o valor total. Escolher 1 voo para o Claudio, 1 voo para o Taki, 1 hotel e 1 carro. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
{rows}
    </table></div>
    <div class="flval"><span class="lbl">Total da viagem · 2 passageiros</span><div class="amt"><div class="t">{brl(MIN_T)} a {brl(MAX_T)}</div><div class="p">conforme os voos, o hotel e o carro escolhidos</div></div></div>
    <p class="note" style="margin-top:12px"><b>Como é calculado:</b> o menor valor soma a Opção 1 do Claudio, a Opção 1 do Taki, o City Express e o Toyota Corolla. O maior soma a Opção 4 do Claudio (Premium Business), a Opção 2 do Taki, o Hotel Zenith e o Volkswagen Virtus.</p>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>Hotéis em <b>até 10x</b> · aéreo e carro em <b>até 5x</b></p>
        <p class="sm">Os valores são confirmados na data do fechamento, sujeitos à disponibilidade.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b></p>
        <p class="sm">O aéreo é tarifado em reais pela companhia. O carro é tarifado em dólar e convertido no câmbio da cotação. Os valores podem mudar até o fechamento.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Inclui</h4>
      <ul>
        <li>Aéreo do Claudio, Curitiba ⇄ Cidade do México, na opção escolhida</li>
        <li>Aéreo do Taki, Cusco ⇄ Cidade do México, na opção escolhida</li>
        <li>1 noite em Tehuacán (30 a 31/12), 2 quartos individuais com café da manhã, no hotel escolhido</li>
        <li>Aluguel de carro de Oaxaca ao aeroporto da Cidade do México (09 a 13/01), na opção escolhida</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Hospedagem na noite de 29/12 na Cidade do México e nas demais noites</li>
        <li>Transporte da Cidade do México a Tehuacán e de Tehuacán a Oaxaca, e traslados de aeroporto</li>
        <li>Combustível, pedágios, estacionamentos, motorista adicional e proteções do carro além das incluídas pela locadora</li>
        <li>Mala despachada nas opções do Taki</li>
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
print("ok", len(html.encode()), MIN_T, MAX_T, REC)
