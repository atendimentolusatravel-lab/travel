#!/usr/bin/env python3
"""Gera src/index.html — Genebra, Courchevel e Chamonix · Geovane e família · 11 a 22/01/2027.

Fonte: tabela de hotéis da agência (planilha "Cotação Padrão Tabela", pasta do cliente, 14/12/2026)
e imagem dos voos enviada pela agência em 14/12/2026. Valores em BRL para os 3 passageiros
(2 adultos + 1 criança). Nenhum fornecedor aparece na página.
Hotéis: escolher 1 por trecho, do mais em conta para o mais caro.
Fotos: fotos.json (Tripadvisor; Hilton, Edelweiss, Ecrin Blanc e Lykke reaproveitadas da cotação anterior).
"""
import json
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
exec((ROOT / "css.part.py").read_text())
CSS = CSS.replace("</style>", (ROOT / "extra.part.css").read_text() + "</style>")

FOTOS = json.loads((ROOT / "fotos.json").read_text())
EMISSAO = "14/12/2026"
GRUPO = "2 adultos + 1 criança"
CAPA = dict(url="https://upload.wikimedia.org/wikipedia/commons/thumb/0/0c/PanoMontBlancHDR_edit_1.jpg/3840px-PanoMontBlancHDR_edit_1.jpg",
            alt="O Mont Blanc visto da Aiguille du Midi, em Chamonix",
            credito="Foto da capa: Nicolas Sanchez (edição de Digon3), CC BY-SA 3.0, via Wikimedia Commons")


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ---------------------------------------------------------------- aéreo
ARROW = '<svg width="34" height="12" viewBox="0 0 34 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M0 6h32M27 1l5 5-5 5"/></svg>'
AP = {"GRU": "São Paulo (Guarulhos)", "FCO": "Roma (Fiumicino)", "GVA": "Genebra", "MAD": "Madri (Barajas)", "AMS": "Amsterdã (Schiphol)"}
EQ = {"339": "Airbus A330-900neo", "32N": "Airbus A320neo", "223": "Airbus A220-300", "332": "Airbus A330-200",
      "320": "Airbus A320", "359": "Airbus A350-900", "789": "Boeing 787-9", "73H": "Boeing 737-800", "77W": "Boeing 777-300ER"}
# (voo, de, para, saída, chegada, duração, equipamento, tarifa)
VOOS = [
    dict(n="ITA Airways", cor="#0b3a8c", via="Roma", total=26598.23, bag="1 mala despachada por pessoa", bag_ok=True,
         ida=("segunda, 11 de janeiro", "1h55", "15h00"), volta=("quinta, 21 de janeiro", "1h20", "15h30"),
         legs=[("AZ 675", "GRU", "FCO", "11 jan · 15:45", "12 jan · 07:05", "11h20", "339", "U"),
               ("AZ 576", "FCO", "GVA", "12 jan · 09:00", "12 jan · 10:45", "1h45", "32N", "U"),
               ("AZ 577", "GVA", "FCO", "21 jan · 18:55", "21 jan · 20:30", "1h35", "223", "W"),
               ("AZ 674", "FCO", "GRU", "21 jan · 21:50", "22 jan · 06:25", "12h35", "339", "W")],
         chega="12/01 às 10:45", sai="21/01 às 18:55", pousa="22/01 às 06:25"),
    dict(n="Iberia", cor="#d7192d", via="Madri", total=28710.74, bag="1 mala despachada por pessoa", bag_ok=True,
         ida=("segunda, 11 de janeiro", "14h50", "27h10"), volta=("quinta, 21 de janeiro", "3h45", "17h00"),
         legs=[("IB 268", "GRU", "MAD", "11 jan · 15:10", "12 jan · 05:30", "10h20", "332", "L"),
               ("IB 621", "MAD", "GVA", "12 jan · 20:20", "12 jan · 22:20", "2h00", "320", "L"),
               ("IB 622", "GVA", "MAD", "21 jan · 06:00", "21 jan · 08:05", "2h05", "320", "O"),
               ("IB 271", "MAD", "GRU", "21 jan · 11:50", "21 jan · 19:00", "11h10", "359", "O")],
         chega="12/01 às 22:20", sai="21/01 às 06:00", pousa="21/01 às 19:00"),
    dict(n="KLM", cor="#00a1de", via="Amsterdã", total=30166.69, bag="tarifa Light · sem mala despachada", bag_ok=False,
         ida=("segunda, 11 de janeiro", "1h30", "14h25"), volta=("quinta, 21 de janeiro", "1h45", "15h40"),
         legs=[("G3 5519", "GRU", "AMS", "11 jan · 13:55", "12 jan · 05:25", "11h30", "789", "T"),
               ("KL 1929", "AMS", "GVA", "12 jan · 06:55", "12 jan · 08:20", "1h25", "73H", "M"),
               ("G3 5602", "GVA", "AMS", "21 jan · 07:10", "21 jan · 09:00", "1h50", "73H", "U"),
               ("G3 5501", "AMS", "GRU", "21 jan · 10:45", "21 jan · 18:50", "12h05", "77W", "U")],
         chega="12/01 às 08:20", sai="21/01 às 07:10", pousa="21/01 às 18:50",
         obs="Voos operados pela KLM; os trechos com número G3 são vendidos pela GOL em parceria."),
]
assert [v["total"] for v in VOOS] == sorted(v["total"] for v in VOOS)


def leg(v, l):
    num, a, b, s, c, d, eq, tf = l
    return (f'<div class="leg"><div class="fl"><span class="cia" style="background:{v["cor"]}">{v["n"]}</span>{num}'
            f'<b>{a} → {b}</b>{AP[a]} → {AP[b]}<br>{d} · {EQ[eq]}</div>'
            f'<div class="rt"><div class="pt"><div class="code">{a}</div><div class="tm">{s}</div></div><div class="arrow">{ARROW}</div>'
            f'<div class="pt"><div class="code">{b}</div><div class="tm">{c}</div></div></div>'
            f'<div class="cls"><span class="klass eco">Econômica</span><span class="fare">tarifa {tf}</span></div></div>')


def air(i, v):
    bag = f'<span class="tg ok">{v["bag"]}</span>' if v["bag_ok"] else f'<span class="tg no">{v["bag"]}</span>'
    obs = f'<div class="cnx">{v["obs"]}</div>' if v.get("obs") else ""
    return f'''    <div class="air">
      <div class="air-head"><div class="dir">Opção {i} · {v["n"]} · via {v["via"]}</div><div class="route">chega a Genebra {v["chega"]}</div></div>
      <div class="cias"><span class="k">Companhia</span><span class="cia big" style="background:{v["cor"]}">{v["n"]}</span><span class="k" style="margin-left:14px">Classe</span><span class="klass eco big">Econômica</span><span style="margin-left:auto">{bag}</span></div>
      <div class="cnx">IDA · {v["ida"][0]} · conexão de {v["ida"][1]} em {v["via"]} · {v["ida"][2]} no total</div>
      {leg(v, v["legs"][0])}
      {leg(v, v["legs"][1])}
      <div class="cnx">VOLTA · {v["volta"][0]} · conexão de {v["volta"][1]} em {v["via"]} · {v["volta"][2]} no total</div>
      {leg(v, v["legs"][2])}
      {leg(v, v["legs"][3])}
      {obs}
      <div class="air-foot"><span class="l">{GRUPO} · {v["bag"]}</span><div class="a"><div class="t">{brl(v["total"])}</div><div class="p">total para os 3 passageiros</div></div></div>
    </div>'''


# ---------------------------------------------------------------- hotéis
BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'
CAFE = "Café da manhã"
H = {
    "hilton": dict(nome="Hilton Geneva Hotel and Conference Centre", loc="Grand-Saconnex · a poucos minutos do aeroporto de Genebra",
                   bom="Hotel de rede ao lado do aeroporto e do centro de convenções Palexpo. Prático para o primeiro e o último pernoite: "
                       "pouco deslocamento na chegada e no dia do voo de volta.", tags=["Perto do aeroporto"]),
    "edelweissge": dict(nome="Hotel Edelweiss Genebra", loc="Pâquis · centro de Genebra, perto do lago e da estação Cornavin",
                        bom="Hotel em estilo chalé suíço no centro da cidade, a poucos passos do lago Léman e do Jet d'Eau. "
                            "Restaurante de fondue e clima de montanha já em Genebra.", tags=["Centro da cidade"]),
    "ecrin": dict(nome="Ecrin Blanc Resort Courchevel", loc="Jardin Alpin · Courchevel 1850 · na pista",
                  bom="Resort com acesso direto às pistas, spa e piscina. Os hóspedes do Ecrin Blanc têm acesso ao parque aquático "
                      "Aquamotion, ótimo para a criança nos fins de tarde.", tags=["Ski-in / ski-out", "Spa"]),
    "fahr": dict(nome="Fahrenheit Seven Courchevel", loc="Courchevel 1650 (Moriond) · a poucos metros da gôndola",
                 bom="Hotel de clima descontraído, com bar e terraço de frente para a pista, sauna e aluguel de esquis no local. "
                     "Moriond tem pistas mais tranquilas, boas para quem está aprendendo.", tags=["Ski-in / ski-out", "Sauna"]),
    "carlina": dict(nome="Hotel Carlina Courchevel", loc="Rue de Bellecôte · Courchevel 1850 · na pista",
                    bom="Chalé tradicional no coração de Courchevel 1850, com acesso direto às pistas, piscina coberta, sauna "
                        "e café da manhã em bufê.", tags=["Ski-in / ski-out", "Piscina"]),
    "helio": dict(nome="Héliopic Hôtel & Spa", loc="Centro de Chamonix · de frente para o teleférico da Aiguille du Midi",
                  bom="Hotel 4 estrelas aos pés do Mont Blanc, com spa Nuxe de 500 m² (piscina, hammam, sauna e jacuzzi) "
                      "e loja de esqui no próprio hotel.", tags=["Spa", "Piscina"]),
    "lykke": dict(nome="Lykke Hôtel & Spa Chamonix", loc="Centro de Chamonix",
                  bom="Hotel com spa no centro de Chamonix, perto da rua de pedestres e dos restaurantes. "
                      "Quarto quádruplo, com espaço de sobra para os 3.", tags=["Spa"]),
}
# trecho: (título, datas, noites, [(hotel, [(quarto, regime, valor)], multa)])
TRECHOS = [
    dict(cid="Genebra", t="Genebra · chegada", d="12 – 14 JAN", dd="12 a 14/01", n=2, ops=[
        ("hilton", [("King Deluxe", CAFE, 4084.00)], False),
        ("edelweissge", [("Quarto Família · 2 camas de solteiro + sofá-cama de casal", CAFE, 4538.00)], False)]),
    dict(cid="Courchevel", t="Courchevel · esqui", d="14 – 18 JAN", dd="14 a 18/01", n=4, ops=[
        ("ecrin", [("Cocon Privilege · 1 cama king + sofá-cama de solteiro", CAFE, 29441.00)], False),
        ("fahr", [("Quarto Família", CAFE, 32961.00)], True),
        ("carlina", [("Premium Triple Room", CAFE, 41415.00)], True)]),
    dict(cid="Chamonix", t="Chamonix · Mont Blanc", d="18 – 20 JAN", dd="18 a 20/01", n=2, ops=[
        ("helio", [("Quarto Superior", CAFE, 6897.00)], False),
        ("lykke", [("Superior Quadruple Room", CAFE, 7104.00)], False)]),
    dict(cid="Genebra", t="Genebra · última noite", d="20 – 21 JAN", dd="20 a 21/01", n=1, ops=[
        ("hilton", [("Twin Deluxe", "Sem café da manhã", 1590.00), ("King Deluxe", CAFE, 1964.00)], False),
        ("edelweissge", [("Quarto Família", "Sem café da manhã", 2092.00), ("Quarto Família", CAFE, 2396.00)], False)]),
]
TRANSFER = 599.10

# seguro viagem · 11 a 21/01/2027 · 11 dias · 3 segurados · cobertura Europa em EUR · câmbio USD 5,74
# (nome, total R$, [médicas, odonto, medicamentos, regresso sanitário, traslado médico,
#  extravio de bagagem, cancelamento, interrupção, morte acidental, invalidez por acidente])
SEG = [
    ("Plano 35", 1351.26, ["35.000", "500", "500", "30.000", "3.000", "1.200", "—", "—", "20.000", "20.000"]),
    ("Plano 150", 1422.60, ["150.000", "700", "1.000", "60.000", "5.000", "1.200", "2.000", "500", "30.000", "20.000"]),
    ("Plano 250", 1517.61, ["250.000", "700", "1.000", "100.000", "10.000", "1.200", "2.000", "500", "30.000", "20.000"]),
    ("Plano 60", 1527.03, ["60.000", "500", "1.000", "40.000", "3.000", "1.200", "500", "500", "20.000", "20.000"]),
]
COBS = ["Despesas médicas e hospitalares (inclui Covid-19)", "Despesas odontológicas", "Medicamentos", "Regresso sanitário",
        "Traslado médico", "Extravio de bagagem", "Cancelamento de viagem", "Interrupção de viagem",
        "Morte acidental", "Invalidez por acidente"]
assert [x[1] for x in SEG] == sorted(x[1] for x in SEG)

for tr in TRECHOS:  # mais em conta primeiro
    mins = [min(v for *_, v in q) for _, q, _m in tr["ops"]]
    assert mins == sorted(mins), tr["t"]


def galeria(k):
    imgs = [f'<img src="{esc(u)}" alt="Foto do hotel" loading="lazy" referrerpolicy="no-referrer" onerror="this.style.display=\'none\'">' for u in FOTOS[k][:6]]
    return f'<div class="hgal six">{"".join(imgs)}</div>'


def card(tr, k, quartos, multa):
    h = H[k]
    noites = f'{tr["n"]} noite{"s" if tr["n"] > 1 else ""}'
    tags = [f'<span class="tg ok">{t}</span>' for t in h["tags"]]
    if any(r == CAFE for _, r, _v in quartos):
        tags.append(f'<span class="tg ok">{CAFE}</span>')
    if multa:
        tags.append('<span class="tg no">Cancelamento com multa</span>')
    if len(quartos) == 1:
        q, r, v = quartos[0]
        quarto = f'<b>{q}</b> · {r.lower()} · {noites} · {GRUPO}'
    else:
        linhas = "".join(f'<tr><td>{q} · {r.lower()}</td><td>{brl(v)}</td></tr>' for q, r, v in quartos)
        quarto = f'<b>{noites} · {GRUPO} · escolha a tarifa</b><table class="qtab"><tr><th>Quarto</th><th>Total</th></tr>{linhas}</table>'
    preco = min(v for *_, v in quartos)
    pre = "a partir de" if len(quartos) > 1 else "total"
    return (f'        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span>{h["nome"]}<span class="loc2">{h["loc"]}</span></span></div>'
            f'<div class="hotel-price"><div class="u">{pre}</div><div class="v">{brl(preco)}</div><div class="u">{noites}</div></div></div>{galeria(k)}'
            f'<div class="hotel-room">{quarto}<div class="bom">{h["bom"]}</div></div>'
            f'<div class="tags">{" ".join(tags)}</div></div>')


blocos = "\n".join(f'''    <div class="city-block">
      <div class="city-head"><h3>{tr["t"]}</h3><span class="dates">{tr["d"]} · {tr["n"]} noite{"s" if tr["n"] > 1 else ""}</span></div>
      <div class="hgrid{" three" if len(tr["ops"]) == 3 else ""}">
{chr(10).join(card(tr, k, q, m) for k, q, m in tr["ops"])}
      </div>
    </div>''' for tr in TRECHOS)

# ---------------------------------------------------------------- resumo
MIN_AIR, MAX_AIR = VOOS[0]["total"], VOOS[-1]["total"]
mins = [min(v for _, q, _m in tr["ops"] for *_, v in q) for tr in TRECHOS]
maxs = [max(v for _, q, _m in tr["ops"] for *_, v in q) for tr in TRECHOS]
MIN_H, MAX_H = sum(mins) + TRANSFER, sum(maxs) + TRANSFER
MIN_T, MAX_T = round(MIN_AIR + MIN_H + SEG[0][1], 2), round(MAX_AIR + MAX_H + SEG[-1][1], 2)
assert (round(MIN_H, 2), round(MAX_H, 2)) == (42611.10, 56052.10)
assert (MIN_T, MAX_T) == (70560.59, 87745.82), (MIN_T, MAX_T)

R = ['      <tr class="head-row"><td>Opção</td><td>Detalhe</td><td class="v">3 passageiros</td></tr>',
     '      <tr class="sec-row"><td colspan="3">Aéreo <span>· escolher 1 · classe econômica</span></td></tr>']
for i, v in enumerate(VOOS, 1):
    R.append(f'      <tr><td><b>Opção {i}</b> <span class="cia" style="background:{v["cor"]}">{v["n"]}</span><div class="rm">Via {v["via"]} · chega a Genebra {v["chega"]} · volta {v["sai"]} · {v["bag"]}</div></td>'
             f'<td>11 a {v["pousa"][:5]}</td><td class="v">{brl(v["total"])}</td></tr>')
R.append('      <tr class="sec-row"><td colspan="3">Traslado</td></tr>')
R.append(f'      <tr><td><b>Aeroporto de Genebra → hotel</b><div class="rm">Chegada · 12/01</div></td><td>Só ida</td><td class="v">{brl(TRANSFER)}</td></tr>')
for tr in TRECHOS:
    R.append(f'      <tr class="sec-row"><td colspan="3">Hospedagem · {tr["t"]} <span>· escolher 1 · {tr["dd"]} · {tr["n"]} noite{"s" if tr["n"] > 1 else ""}</span></td></tr>')
    for k, q, m in tr["ops"]:
        for quarto, reg, v in q:
            R.append(f'      <tr><td><b>{H[k]["nome"]}</b><div class="rm">{quarto} · {reg.lower()}{" · cancelamento com multa" if m else ""}</div></td>'
                     f'<td>{tr["dd"]}</td><td class="v">{brl(v)}</td></tr>')
R.append('      <tr class="sec-row"><td colspan="3">Seguro viagem <span>· escolher 1 · 11 a 21/01 · 3 segurados</span></td></tr>')
for nome, tot, c in SEG:
    R.append(f'      <tr><td><b>{nome}</b><div class="rm">Despesas médicas até € {c[0]}</div></td><td>11 dias</td><td class="v">{brl(tot)}</td></tr>')
R.append(f'      <tr class="total-row"><td colspan="2">Total da viagem · aéreo + hospedagem + traslado + seguro</td><td class="v">{brl(MIN_T)} – {brl(MAX_T)[3:]}</td></tr>')
rows = "\n".join(R)

# ---------------------------------------------------------------- seguro
def segcel(v):
    return "—" if v == "—" else "€ " + v


seg_rows = "\n".join(f'      <tr><td>{cb}</td>' + "".join(f'<td class="v">{segcel(x[2][i])}</td>' for x in SEG) + "</tr>" for i, cb in enumerate(COBS))
seguro = f'''    <div class="tbl-wrap"><table class="segt">
      <tr class="head-row"><td>Cobertura</td>{"".join(f'<td class="v">{n}</td>' for n, *_ in SEG)}</tr>
{seg_rows}
      <tr class="total-row"><td>Total · 3 viajantes</td>{"".join(f'<td class="v">{brl(t)}</td>' for _, t, _c in SEG)}</tr>
    </table></div>'''

# ---------------------------------------------------------------- roteiro
Q, S = '<span class="tag-q">cotado</span>', '<span class="tag-s">sugestão</span>'
DIAS = [
    ("11", "segunda", "São Paulo", "Embarque para a Europa", [
        f"Voo noturno para Genebra, com conexão em Roma, Madri ou Amsterdã. Saída de Guarulhos às 15:45 (ITA), 15:10 (Iberia) ou 13:55 (KLM) {Q}"]),
    ("12", "terça", "Genebra", "Chegada a Genebra", [
        f"Pouso em Genebra às 10:45 (ITA), 22:20 (Iberia) ou 08:20 (KLM) {Q}",
        f"Traslado do aeroporto ao hotel {Q}",
        f"Fim de tarde à beira do lago Léman, com o Jet d'Eau iluminado {S}"]),
    ("13", "quarta", "Genebra", "Dia em Genebra", [
        f"Cidade Velha e Catedral de São Pedro, Jardim Inglês e o relógio de flores, chocolaterias da Rue du Rhône {S}"]),
    ("14", "quinta", "Courchevel", "Rumo aos Alpes franceses", [
        f"Genebra → Courchevel, cerca de 2h30 de carro (transporte a cotar) {S}",
        f"Check-in no hotel em Courchevel, 4 noites com café da manhã {Q}"]),
    ("15", "sexta", "Courchevel", "Esqui em Courchevel", [
        f"Primeiro dia de pista. Aula com instrutor para a criança e ski pass família (a cotar) {S}"]),
    ("16", "sábado", "Courchevel", "Esqui em Courchevel", [
        f"Dia nas pistas do Les 3 Vallées; no fim da tarde, o parque aquático Aquamotion {S}"]),
    ("17", "domingo", "Courchevel", "Esqui ou dia livre", [
        f"Mais um dia de esqui, ou passeio de trenó puxado por cães e o centro de Courchevel 1850 {S}"]),
    ("18", "segunda", "Chamonix", "Courchevel → Chamonix", [
        f"Cerca de 2h de carro até Chamonix (transporte a cotar) {S}",
        f"Check-in no hotel em Chamonix, 2 noites com café da manhã {Q}"]),
    ("19", "terça", "Chamonix", "Mont Blanc", [
        f"Teleférico da Aiguille du Midi (3.842 m), com vista do Mont Blanc, e trem do Montenvers até a Mer de Glace {S}"]),
    ("20", "quarta", "Genebra", "Volta a Genebra", [
        f"Chamonix → Genebra, cerca de 1h15 de carro (transporte a cotar) {S}",
        f"Última noite em Genebra {Q}"]),
    ("21", "quinta", "Genebra", "Voo de volta", [
        f"Saída de Genebra às 18:55 (ITA), 06:00 (Iberia) ou 07:10 (KLM) {Q}",
        f"Iberia e KLM pousam em Guarulhos no mesmo dia, às 19:00 e 18:50 {Q}"]),
    ("22", "sexta", "São Paulo", "Chegada a São Paulo", [
        f"Com a ITA, pouso em Guarulhos às 06:25 {Q}"]),
]
roteiro = "\n".join(f'''    <div class="dayrow">
      <div class="daynum"><div class="d">{d}</div><div class="m">Jan</div><div class="w">{w}</div></div>
      <div class="daybody"><span class="city">{c}</span>
        <h4>{t}</h4>
        <ul>{"".join(f"<li>{x}</li>" for x in its)}</ul>
      </div>
    </div>''' for d, w, c, t, its in DIAS)

CHIP = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
chips = "\n      ".join(CHIP.format(**c) for c in [
    dict(svg='<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>', n="9", t="Noites"),
    dict(svg='<path d="M2 16l20-6-2-3-7 2-5-6-2 1 3 7-5 2-2-2-1 1z"/>', n="3", t="Opções de voo"),
    dict(svg='<path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>', n="3", t="Cidades"),
    dict(svg='<path d="M3 20l7-14 4 8 3-5 4 11z"/>', n="", t="Ski-in / ski-out em Courchevel"),
    dict(svg='<circle cx="9" cy="7" r="3"/><circle cx="16" cy="8" r="2.5"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5M15 20c0-2 .8-3.4 2-4"/>', n="2+1", t="Adultos e criança"),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · Genebra &amp; Alpes — Geovane e Família</title>
<meta property="og:title" content="Genebra, Courchevel e Chamonix — Geovane e família">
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
    <h1>GENEBRA <span class="amp">·</span> COURCHEVEL <span class="amp">&amp;</span> CHAMONIX</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Geovane e família</b> · {GRUPO} — <b>11 a 22 de janeiro de 2027</b></p>
    <div class="hero-img">
      <img src="{esc(CAPA["url"])}" alt="{esc(CAPA["alt"])}" referrerpolicy="no-referrer" onerror="this.style.display='none'">
    </div>
    <div class="hero-info">
      <div>
        <div class="lbl">Roteiro</div>
        <p>São Paulo → Genebra (2 noites) → Courchevel (4 noites, esqui) → Chamonix (2 noites) → Genebra (1 noite) → São Paulo</p>
        <p class="sm">Cotação emitida em <b>{EMISSAO}</b> · valores em <b>reais</b>, totais para os 3 passageiros</p>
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
    <p class="note" style="margin-top:16px">Três opções em classe econômica, todas com ida em 11/01 e volta em 21/01. Horários locais de cada aeroporto. Valores totais para os <b>3 passageiros</b> ({GRUPO}). Aéreo em até <b>5x</b>. <b>Escolher 1 opção.</b></p>
{chr(10).join(air(i, v) for i, v in enumerate(VOOS, 1))}
    <p class="note" style="margin-top:16px">ITA e Iberia incluem <b>1 mala despachada por pessoa</b>. A KLM está em tarifa <b>sem mala despachada</b>: só a bagagem de mão está incluída, e a mala (com a roupa de esqui) é contratada à parte, o que aumenta o valor dessa opção. Na Iberia, a conexão de ida em Madri é longa (14h50) e a chegada a Genebra é às 22:20.</p>
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Hospedagem</span>
    <h2>Hotéis</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Valores em reais, <b>total da estada para os 3 hóspedes</b> ({GRUPO}), do mais em conta para o mais caro. Hotéis em até <b>8x</b>. <b>Escolher 1 hotel em cada trecho.</b></p>
{blocos}
  </section>

  <section class="section sh">
    <span class="eyebrow">Transporte</span>
    <h2>Traslado</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Valor em reais, total do serviço. Em até <b>8x</b>.</p>
    <div class="air">
      <div class="air-head"><div class="dir">Traslado de chegada</div><div class="route">terça, 12 de janeiro</div></div>
      <div class="leg"><div class="fl"><b>Aeroporto de Genebra → hotel</b>Genebra · só ida</div><div class="rt"><div class="pt"><div class="code">GVA</div><div class="tm">12 jan · no pouso</div></div><div class="arrow">{ARROW}</div><div class="pt"><div class="code">Hotel</div><div class="tm">Genebra</div></div></div><div class="cls"></div></div>
      <div class="air-foot"><span class="l">{GRUPO}</span><div class="a"><div class="t">{brl(TRANSFER)}</div><div class="p">total · só ida</div></div></div>
    </div>
    <p class="note" style="margin-top:16px">Os deslocamentos Genebra → Courchevel (14/01), Courchevel → Chamonix (18/01), Chamonix → Genebra (20/01) e hotel → aeroporto (21/01) ainda não fazem parte desta cotação. Podemos cotar traslado privativo para cada trecho. Na França, o assento infantil (booster) é obrigatório para menores de 10 anos.</p>
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Proteção</span>
    <h2>Seguro viagem</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Quatro planos para os <b>3 viajantes</b>, de 11 a 21/01/2027 (11 dias), válidos em toda a Europa. Valores em reais, total para os 3; coberturas em euros. <b>Escolher 1 plano.</b></p>
{seguro}
    <p class="note" style="margin-top:12px">Todos os planos incluem assistência médica 24h, traslado de um familiar, hospedagem de acompanhante, prorrogação de estadia, regresso de menores, assistência em caso de perda de documentos, localização de bagagem e reembolso por atraso de voo (€ 100) e de bagagem (€ 200). Os planos 150 e 250 incluem também mala protegida e compra protegida (€ 500). Valores calculados com o dólar a R$ 5,74 em {EMISSAO}.</p>
    <p class="note" style="margin-top:8px">Como a viagem inclui esqui, a cobertura para acidentes na prática de esportes de inverno é confirmada com a seguradora antes da emissão.</p>
  </section>

  <section class="section sh">
    <span class="eyebrow">Dia a dia</span>
    <h2>Roteiro</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">O que está nesta cotação aparece como <span class="tag-q">cotado</span>. As ideias para os dias livres são <span class="tag-s">sugestão</span> nossa e não estão incluídas.</p>
{roteiro}
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores em reais, totais para os 3 passageiros ({GRUPO}). Escolher 1 voo, 1 hotel em cada trecho e 1 plano de seguro. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
{rows}
    </table></div>
    <div class="flval"><span class="lbl">Total da viagem · 3 passageiros</span><div class="amt"><div class="t">{brl(MIN_T)} a {brl(MAX_T)}</div><div class="p">conforme o voo e os hotéis escolhidos</div></div></div>
    <p class="note" style="margin-top:12px"><b>Como é calculado:</b> o menor valor soma o voo da ITA, o Hilton na chegada, o Ecrin Blanc, o Héliopic, o Hilton Twin sem café na última noite, o traslado e o seguro Plano 35. O maior soma o voo da KLM, o Edelweiss na chegada, o Carlina, o Lykke, o Edelweiss com café na última noite, o traslado e o seguro Plano 60.</p>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>Hotéis e traslado em <b>até 8x</b> · aéreo em <b>até 5x</b></p>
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
        <li>Aéreo São Paulo ⇄ Genebra em classe econômica, na opção escolhida</li>
        <li>9 noites de hospedagem: Genebra (2), Courchevel (4), Chamonix (2) e Genebra (1)</li>
        <li>Café da manhã em Courchevel e Chamonix, e em Genebra conforme a tarifa escolhida</li>
        <li>Traslado do aeroporto de Genebra ao hotel em 12/01</li>
        <li>Seguro viagem para os 3, no plano escolhido</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Malas despachadas na opção KLM</li>
        <li>Traslados entre as cidades e do hotel ao aeroporto em 21/01</li>
        <li>Ski pass, aulas de esqui e aluguel de equipamentos</li>
        <li>Passeios sugeridos no roteiro</li>
        <li>Taxa de turismo local cobrada pelos hotéis, refeições não descritas, gorjetas e despesas pessoais</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>Na volta, a Iberia sai de Genebra às 06:00 e a KLM às 07:10: é preciso estar no aeroporto de madrugada. Nesses casos, o Hilton, ao lado do aeroporto, facilita a última noite. Com a ITA, a saída é às 18:55 e dá para aproveitar o dia.</li>
        <li>Fahrenheit Seven e Carlina têm cancelamento com multa.</li>
        <li>Este documento não constitui confirmação ou reserva firme dos serviços descritos. Os valores e a disponibilidade são confirmados apenas no pagamento.</li>
      </ul>
    </div>
  </section>

  <footer class="footer">
    <img class="footlogo" src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'">
    <div class="contact">+55 41 99189-6076<br>Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR</div>
    <div class="fnote">*Nada reservado, apenas cotado.</div>
    <div class="credit">{CAPA["credito"]}</div>
    <div class="credit">Fotos dos hotéis: Tripadvisor</div>
  </footer>
</div>
</body>
</html>
"""
(ROOT / "src").mkdir(exist_ok=True)
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()), MIN_T, MAX_T)
