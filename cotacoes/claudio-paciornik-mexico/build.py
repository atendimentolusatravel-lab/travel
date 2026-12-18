#!/usr/bin/env python3
"""Gera src/index.html — Claudio Paciornik e Taki · Cidade do México e Tehuacán · dez/2026–jan/2027.

Fonte: 3 imagens enviadas pela agência em 18/12/2026 (hotéis em Tehuacán e voos de Claudio e de Taki).
Valores em BRL. Voos por passageiro (1 adulto cada). Hotéis: valor para 2 quartos individuais, 1 noite.
Nenhum fornecedor aparece na página. Fotos: Booking.com (cf.bstatic.com) e Tripadvisor.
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

EMISSAO = "18/12/2026"
CAPA = dict(url="https://upload.wikimedia.org/wikipedia/commons/thumb/4/4d/CatedralTehuac%C3%A1n.JPG/1920px-CatedralTehuac%C3%A1n.JPG",
            alt="A Catedral de Tehuacán iluminada à noite",
            credito="Foto da capa: Danielllerandi, CC BY-SA 3.0, via Wikimedia Commons")


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


# Valores cotados + 5% (pedido da agência em 18/12/2026). No carro, os 5% vão sobre o preço total; as taxas pagas
# no balcão ficam no valor da locadora e o acréscimo entra na parte paga antecipadamente.
MARGEM = Decimal("1.05")


def up(x):
    return float((Decimal(str(x)) * MARGEM).quantize(Decimal("0.01"), ROUND_HALF_UP))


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
    dict(nome="Taki", rota="Cusco ⇄ Cidade do México", ops=[
        dict(t="Avianca · classe econômica", cia="AV", classe=ECO, total=6500.23, bag="sem mala despachada", bag_ok=False,
             ida=("terça, 29 de dezembro", "conexão de 4h50 em Bogotá", "13h05"),
             volta=("domingo, 10 de janeiro (madrugada)", "conexão de 2h00 em Bogotá", "9h55"),
             chega="30/12 às 05:15", pousa="10/01 às 11:25",
             legs=[L("AV 104", "CUZ", "BOG", "29 dez · 17:10", "29 dez · 20:45", "3h35", "32N", ECO, "W"),
                   L("AV 168", "BOG", "MEX", "30 dez · 01:35", "30 dez · 05:15", "4h40", "32N", ECO, "W"),
                   L("AV 187", "MEX", "BOG", "10 jan · 00:30", "10 jan · 06:00", "4h30", "320", ECO, "S"),
                   L("AV 105", "BOG", "CUZ", "10 jan · 08:00", "10 jan · 11:25", "3h25", "32N", ECO, "S")]),
        dict(t="LATAM · classe econômica · chega junto com o Claudio", cia="LA", classe=ECO, total=8082.08, bag="sem mala despachada", bag_ok=False,
             ida=("quarta, 30 de dezembro (madrugada)", "conexão de 8h15 em Lima", "15h45"),
             volta=("domingo, 10 de janeiro", "conexão de 6h10 em Lima", "13h30"),
             chega="30/12 às 15:00", pousa="11/01 às 06:30",
             legs=[L("LA 2222", "CUZ", "LIM", "30 dez · 00:15", "30 dez · 01:40", "1h25", "320", ECO, "S"),
                   L("LA 2472", "LIM", "MEX", "30 dez · 09:55", "30 dez · 15:00", "6h05", "320", ECO, "S"),
                   L("LA 2471", "MEX", "LIM", "10 jan · 16:00", "10 jan · 23:00", "6h00", "320", ECO, "N"),
                   L("LA 2011", "LIM", "CUZ", "11 jan · 05:10", "11 jan · 06:30", "1h20", "320", ECO, "N")]),
    ]),
]
for p in PAX:
    for o in p["ops"]:
        o["total"] = up(o["total"])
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
    "Taki": "As duas opções são <b>sem mala despachada</b>; a mala pode ser incluída à parte. Na Opção 2, Taki pousa na Cidade do México às 15:00 de 30/12, dez minutos depois do Claudio, e os dois seguem juntos; a saída de Cusco é na madrugada de 30/12 (00:15), com espera de 8h15 em Lima. Na volta, a Opção 1 sai da Cidade do México à 00:30 de 10/01, ou seja, na noite de sábado, 09/01; a Opção 2 sai às 16:00 de 10/01 e tem espera de 6h10 em Lima durante a madrugada.",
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
CARROS = [
    dict(loc="Thrifty", cat="SUV intermediário", mod="Chevrolet Trax ou similar", total=8012.25, antecipado=5473.08, local=2539.17,
         ret="Aeroporto Internacional da Cidade do México (MEX) · quarta, 30/12 às 15:00 · atendimento no desembarque (Meet &amp; Greet)",
         dev="Aeroporto de Oaxaca (OAX) · quarta, 06/01 às 10:00", per="7 diárias · 30/12 a 06/01",
         itens=["Câmbio automático, ar-condicionado, 5 portas, 5 lugares",
                "Tarifa de <b>{ANT}</b> paga antecipadamente no cartão",
                "Taxas e impostos de cerca de <b>R$ 2.539,17 (USD 445)</b>, pagos no balcão na retirada; o valor final segue o câmbio do dia"],
         fine="Devolução em Oaxaca, a cerca de 460 km da Cidade do México: a volta de Oaxaca para a Cidade do México, de onde saem os voos, não está incluída. "
              "A retirada está marcada para 15:00, dez minutos depois do pouso do Claudio; o número do voo vai na reserva."),
    dict(loc="Avis", cat="Compacto", mod="Nissan Kicks ou similar", total=11753.06, antecipado=11753.06, local=0,
         ret="Aeroporto Internacional da Cidade do México (MEX) · quarta, 30/12 às 16:00 · balcão fora do terminal, com transporte gratuito",
         dev="Aeroporto Internacional da Cidade do México (MEX) · quarta, 13/01 às 14:00", per="30/12 a 13/01",
         itens=["Câmbio automático, ar-condicionado, 4 portas, espaço para 3 malas",
                "Quilometragem livre, seguro básico de responsabilidade civil e IVA incluídos",
                "<b>Sem proteção contra danos e roubo do carro</b>",
                "Caução de <b>MXN 40.000</b> bloqueada no cartão de crédito do motorista na retirada",
                "Cancelamento sem custo até 28/12/2026"],
         fine="Tarifa em dólar, convertida em reais no câmbio da cotação. Devolução no mesmo aeroporto, duas horas antes do voo do Claudio."),
]
for c in CARROS:
    c["total"] = up(c["total"])
    c["antecipado"] = round(c["total"] - c["local"], 2)
assert [c["total"] for c in CARROS] == sorted(c["total"] for c in CARROS)


def car(i, c):
    li = "".join(f"<li>{x}</li>".replace("{ANT}", brl(c["antecipado"])) for x in c["itens"])
    pg = f'até {parc(c["antecipado"], 5)}' + (" na parte antecipada" if c["local"] else "")
    return f'''    <div class="svc">
      <div class="ic">{CAR_SVG}</div>
      <div class="d"><div class="t">Opção {i} · {c["loc"]} · {c["cat"]}</div>
        <div class="sub">{c["mod"]} · {c["per"]}</div>
        <p><b>Retirada:</b> {c["ret"]}<br><b>Devolução:</b> {c["dev"]}</p>
        <ul class="incl">{li}</ul>
        <div class="fine">{c["fine"]}</div>
      </div>
      <div class="dt"><div style="font-size:.66rem;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)">total</div><div style="font-family:'Cormorant Garamond',Georgia,serif;font-size:1.55rem;color:var(--green-dark)">{brl(c["total"])}</div><div style="font-weight:400;font-size:.74rem;color:var(--muted)">{pg}</div></div>
    </div>'''


carros = "\n".join(car(i, c) for i, c in enumerate(CARROS, 1))

# ---------------------------------------------------------------- resumo
C, D = PAX[0]["ops"], PAX[1]["ops"]
MIN_T = round(C[0]["total"] + D[0]["total"] + HOTEIS[0]["v"] + CARROS[0]["total"], 2)
MAX_T = round(C[-1]["total"] + D[-1]["total"] + HOTEIS[-1]["v"] + CARROS[-1]["total"], 2)
JUNTOS = round(C[0]["total"] + D[1]["total"] + HOTEIS[0]["v"] + CARROS[1]["total"], 2)
assert (MIN_T, MAX_T, JUNTOS) == (27108.62, 61615.97, 32697.41), (MIN_T, MAX_T, JUNTOS)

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
R.append('      <tr class="sec-row"><td colspan="3">Aluguel de carro <span>· retirada no aeroporto da Cidade do México · escolher 1</span></td></tr>')
for i, c in enumerate(CARROS, 1):
    R.append(f'      <tr><td><b>Opção {i} · {c["loc"]}</b><div class="rm">{c["cat"]} · {c["mod"]}</div></td><td>{c["per"]} · devolução em {"Oaxaca" if c["local"] else "Cidade do México"}</td><td class="v">{brl(c["total"])}</td></tr>')
R.append(f'      <tr class="total-row"><td colspan="2">Total da viagem · aéreo dos 2 + hospedagem + carro</td><td class="v">{brl(MIN_T)} – {brl(MAX_T)[3:]}</td></tr>')
rows = "\n".join(R)

# ---------------------------------------------------------------- roteiro
Q, S = '<span class="tag-q">cotado</span>', '<span class="tag-s">sugestão</span>'
DIAS = [
    ("29", "Dez", "terça", "Cusco", "Taki embarca (Opção 1)", [
        f"Opção 1 · Avianca: saída de Cusco às 17:10, via Bogotá {Q}"]),
    ("30", "Dez", "quarta", "Cidade do México · Tehuacán", "Chegada ao México", [
        f"Claudio: saída de Curitiba às 05:00, conexão em São Paulo e chegada à Cidade do México às 14:50 {Q}",
        f"Taki: chegada à Cidade do México às 05:15 (Opção 1) ou às 15:00 (Opção 2, saída de Cusco às 00:15) {Q}",
        f"Retirada do carro no aeroporto da Cidade do México: 15:00 (Opção 1 · Thrifty) ou 16:00 (Opção 2 · Avis) {Q}",
        f"Cidade do México → Tehuacán de carro, cerca de 250 km pela autoestrada, 3 a 4 horas {S}",
        f"Check-in no hotel em Tehuacán, 2 quartos com café da manhã {Q}"]),
    ("31", "Dez", "quinta", "Tehuacán", "Tehuacán", [
        f"Café da manhã no hotel e check-out {Q}",
        f"Centro de Tehuacán: catedral, Parque Juárez e os portais {S}"]),
    ("06", "Jan", "quarta", "Oaxaca", "Devolução do carro (Opção 1)", [
        f"Opção 1 · Thrifty: devolução do carro no aeroporto de Oaxaca às 10:00 {Q}",
        f"Volta de Oaxaca para a Cidade do México, cerca de 460 km (não incluída) {S}"]),
    ("10", "Jan", "domingo", "Cidade do México", "Volta do Taki", [
        f"Opção 1 · Avianca: saída da Cidade do México à 00:30 (noite de sábado, 09/01), via Bogotá, e pouso em Cusco às 11:25 {Q}",
        f"Opção 2 · LATAM: saída da Cidade do México às 16:00 e chegada a Lima às 23:00 {Q}"]),
    ("11", "Jan", "segunda", "Cusco", "Taki chega a Cusco (Opção 2)", [
        f"Voo Lima → Cusco às 05:10, com pouso às 06:30 {Q}"]),
    ("13", "Jan", "quarta", "Cidade do México", "Volta do Claudio", [
        f"Opção 2 · Avis: devolução do carro no aeroporto da Cidade do México às 14:00 {Q}",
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
    dict(svg='<path d="M2 16l20-6-2-3-7 2-5-6-2 1 3 7-5 2-2-2-1 1z"/>', n="4", t="Opções de voo"),
    dict(svg='<path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/>', n="2", t="Opções de hotel"),
    dict(svg='<path d="M5 17h14M3 17v-4l2-5h14l2 5v4"/><circle cx="7.5" cy="17.5" r="1.8"/><circle cx="16.5" cy="17.5" r="1.8"/>', n="2", t="Opções de carro"),
    dict(svg='<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>', n="1", t="Noite em Tehuacán"),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · México — Claudio e Taki</title>
<meta property="og:title" content="Cidade do México e Tehuacán — Claudio e Taki">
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
    <p class="hero-sub"><b>Claudio Paciornik e Taki</b> · 2 adultos — <b>29 de dezembro de 2026 a 14 de janeiro de 2027</b></p>
    <div class="hero-img">
      <img src="{esc(CAPA["url"])}" alt="{esc(CAPA["alt"])}" referrerpolicy="no-referrer" onerror="this.style.display='none'">
    </div>
    <div class="hero-info">
      <div>
        <div class="lbl">Roteiro</div>
        <p><b>Claudio:</b> Curitiba → Cidade do México (30/12) · volta em 13/01<br><b>Taki:</b> Cusco → Cidade do México (30/12) · volta em 10/01<br>Os dois: carro alugado a partir de 30/12 e Tehuacán, 1 noite (30 a 31/12)</p>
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
    <p class="note" style="margin-top:16px">Os voos estão separados por passageiro: Claudio sai de Curitiba e Taki sai de Cusco. Horários locais de cada aeroporto. Valores totais para <b>1 passageiro</b>, em reais. Aéreo em até <b>5x</b>. <b>Escolher 1 opção para cada um.</b></p>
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
    <p class="note" style="margin-top:16px">Carro retirado no aeroporto da Cidade do México no dia da chegada, para a estrada até Tehuacán (cerca de 250 km). As duas opções têm prazos e locais de devolução diferentes. Valores totais em reais, do mais em conta para o mais caro. Carro em até <b>5x</b>. <b>Escolher 1 opção.</b></p>
{carros}
    <p class="note" style="margin-top:14px">O motorista precisa apresentar CNH válida, passaporte e cartão de crédito no próprio nome para a caução. Recomendamos a Permissão Internacional para Dirigir (PID), emitida pelo Detran.</p>
  </section>

  <section class="section sh">
    <span class="eyebrow">Dia a dia</span>
    <h2>Roteiro</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">O que está nesta cotação aparece como <span class="tag-q">cotado</span>. As ideias são <span class="tag-s">sugestão</span> nossa e não estão incluídas. Entre 31/12 e as datas de volta, só o carro está cotado.</p>
{roteiro}
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores em reais. Aéreo por passageiro; hotel para os 2 quartos; carro com o valor total. Escolher 1 voo para o Claudio, 1 voo para o Taki, 1 hotel e 1 carro. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
{rows}
    </table></div>
    <div class="flval"><span class="lbl">Total da viagem · 2 passageiros</span><div class="amt"><div class="t">{brl(MIN_T)} a {brl(MAX_T)}</div><div class="p">conforme os voos, o hotel e o carro escolhidos</div></div></div>
    <p class="note" style="margin-top:12px"><b>Como é calculado:</b> o menor valor soma a Opção 1 do Claudio (LATAM econômica), a Opção 1 do Taki (Avianca), o City Express e o carro da Thrifty. O maior soma a Opção 2 do Claudio (Premium Business), a Opção 2 do Taki, o Hotel Zenith e o carro da Avis. Com o Claudio na Opção 1, o Taki na Opção 2 (chegando junto com o Claudio), o City Express e o carro da Avis, devolvido na Cidade do México no dia do voo do Claudio, o total fica em <b>{brl(JUNTOS)}</b>.</p>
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
        <li>Aluguel de carro na opção escolhida, nas condições descritas em cada opção</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Combustível, pedágios, estacionamentos e motorista adicional</li>
        <li>Proteção contra danos e roubo do carro na opção da Avis; volta de Oaxaca para a Cidade do México na opção da Thrifty</li>
        <li>Hospedagem nas demais noites</li>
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
print("ok", len(html.encode()), MIN_T, MAX_T, JUNTOS)
