#!/usr/bin/env python3
"""Gera src/index.html — Genebra, Courchevel e Chamonix · Geovane e família · 11 a 22/01/2027 · cotação completa.

Fonte: imagens enviadas pela agência em 17/12/2026 (hotéis, traslados, passeios e voos ITA em 2 classes)
e PDF do seguro (Plano 250, cotação de 17/12/2026). Valores em BRL para os 3 passageiros
(2 adultos + 1 criança). Nenhum fornecedor nem seguradora aparece na página.
Um hotel por trecho, sem escolha. Fotos: fotos.json (Tripadvisor, as mesmas da cotação dos Alpes).
"""
import json
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
exec((ROOT / "css.part.py").read_text())
EXTRA = (ROOT / "extra.part.css").read_text() + (ROOT / "svc.part.css").read_text() + """
.klass.prem{color:#fff;background:var(--green);border:1px solid var(--green)}
.leg .cls .klass{margin-bottom:2px}
.ptab td.v{text-align:right;white-space:nowrap}
.segt.one{min-width:0}
"""
CSS = CSS.replace("</style>", EXTRA + "</style>")

FOTOS = json.loads((ROOT / "fotos.json").read_text())
EMISSAO = "17/12/2026"
GRUPO = "2 adultos + 1 criança"
CAPA = dict(url="https://upload.wikimedia.org/wikipedia/commons/thumb/0/0c/PanoMontBlancHDR_edit_1.jpg/3840px-PanoMontBlancHDR_edit_1.jpg",
            alt="O Mont Blanc visto da Aiguille du Midi, em Chamonix",
            credito="Foto da capa: Nicolas Sanchez (edição de Digon3), CC BY-SA 3.0, via Wikimedia Commons")


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def parc(x, n):
    return f"{n}x de {brl(x / n)}"


# ---------------------------------------------------------------- aéreo
ARROW = '<svg width="34" height="12" viewBox="0 0 34 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M0 6h32M27 1l5 5-5 5"/></svg>'
AP = {"GRU": "São Paulo (Guarulhos)", "FCO": "Roma (Fiumicino)", "GVA": "Genebra"}
EQ = {"339": "Airbus A330-900neo", "32N": "Airbus A320neo", "223": "Airbus A220-300"}
ECO, PREM = ("eco", "Econômica"), ("prem", "Premium Economy")
LEGS = [("AZ 675", "GRU", "FCO", "11 jan · 15:45", "12 jan · 07:05", "11h20", "339"),
        ("AZ 576", "FCO", "GVA", "12 jan · 09:00", "12 jan · 10:45", "1h45", "32N"),
        ("AZ 577", "GVA", "FCO", "21 jan · 18:55", "21 jan · 20:30", "1h35", "223"),
        ("AZ 674", "FCO", "GRU", "21 jan · 21:50", "22 jan · 06:25", "12h35", "339")]
VOOS = [
    dict(t="Classe econômica", cls=ECO, total=32053.53, bag="1 mala despachada por pessoa",
         legs=[(ECO, "M"), (ECO, "M"), (ECO, "V"), (ECO, "V")]),
    dict(t="Premium Economy nos voos longos", cls=PREM, total=68715.46, bag="2 malas despachadas por pessoa",
         legs=[(PREM, "G"), (ECO, "Y"), (ECO, "Y"), (PREM, "G")]),
]
assert [v["total"] for v in VOOS] == sorted(v["total"] for v in VOOS)
CIA = '<span class="cia" style="background:#0b3a8c">ITA Airways</span>'


def leg(l, c):
    num, a, b, s, ch, d, eq = l
    (k, nome), tf = c
    return (f'<div class="leg"><div class="fl">{CIA}{num}'
            f'<b>{a} → {b}</b>{AP[a]} → {AP[b]}<br>{d} · {EQ[eq]}</div>'
            f'<div class="rt"><div class="pt"><div class="code">{a}</div><div class="tm">{s}</div></div><div class="arrow">{ARROW}</div>'
            f'<div class="pt"><div class="code">{b}</div><div class="tm">{ch}</div></div></div>'
            f'<div class="cls"><span class="klass {k}">{nome}</span><span class="fare">tarifa {tf}</span></div></div>')


def air(i, v):
    k, nome = v["cls"]
    return f'''    <div class="air">
      <div class="air-head"><div class="dir">Opção {i} · {v["t"]}</div><div class="route">via Roma · chega a Genebra 12/01 às 10:45</div></div>
      <div class="cias"><span class="k">Companhia</span><span class="cia big" style="background:#0b3a8c">ITA Airways</span><span class="k" style="margin-left:14px">Classe</span><span class="klass {k} big">{nome}</span><span style="margin-left:auto"><span class="tg ok">{v["bag"]}</span></span></div>
      <div class="cnx">IDA · segunda, 11 de janeiro · conexão de 1h55 em Roma · 15h00 no total</div>
      {leg(LEGS[0], v["legs"][0])}
      {leg(LEGS[1], v["legs"][1])}
      <div class="cnx">VOLTA · quinta, 21 de janeiro · conexão de 1h20 em Roma · 15h30 no total</div>
      {leg(LEGS[2], v["legs"][2])}
      {leg(LEGS[3], v["legs"][3])}
      <div class="air-foot"><span class="l">{GRUPO} · {v["bag"]}</span><div class="a"><div class="t">{brl(v["total"])}</div><div class="p">total para os 3 · até {parc(v["total"], 6)}</div></div></div>
    </div>'''


# ---------------------------------------------------------------- hotéis
BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'
H = {
    "hilton": dict(nome="Hilton Geneva Hotel and Conference Centre", loc="Grand-Saconnex · a poucos minutos do aeroporto de Genebra",
                   bom="Hotel de rede ao lado do aeroporto e do centro de convenções Palexpo, com piscina coberta aquecida. Prático para o primeiro "
                       "e o último pernoite: pouco deslocamento na chegada e no dia do voo de volta.", tags=["Perto do aeroporto", "Piscina coberta"]),
    "ecrin": dict(nome="Ecrin Blanc Resort Courchevel", loc="Jardin Alpin · Courchevel 1850 · na pista",
                  bom="Resort com acesso direto às pistas, spa e piscina. O passe família do Aquamotion, o parque aquático de Courchevel, "
                      "está na seção de passeios.", tags=["Ski-in / ski-out", "Spa"]),
    "lykke": dict(nome="Lykke Hôtel & Spa Chamonix", loc="Centro de Chamonix",
                  bom="Hotel com spa no centro de Chamonix, perto da rua de pedestres e dos restaurantes. "
                      "Quarto quádruplo, com espaço de sobra para os 3.", tags=["Spa"]),
}
CAFE = "com café da manhã"
TRECHOS = [
    dict(k="hilton", t="Genebra · chegada", d="12 – 14 JAN", dd="12 a 14/01", n=2, q="King Deluxe Room", v=4033.00),
    dict(k="ecrin", t="Courchevel · esqui", d="14 – 18 JAN", dd="14 a 18/01", n=4, q="Cocon Privilege · 1 cama king + sofá-cama de solteiro", v=32753.00),
    dict(k="lykke", t="Chamonix · Mont Blanc", d="18 – 20 JAN", dd="18 a 20/01", n=2, q="Superior Quadruple Room · 1 quarto", v=7182.00),
    dict(k="hilton", t="Genebra · última noite", d="20 – 21 JAN", dd="20 a 21/01", n=1, q="Twin Deluxe Room", v=1915.00),
]
HOTEIS = sum(t["v"] for t in TRECHOS)
assert HOTEIS == 45883.00


def galeria(k):
    imgs = [f'<img src="{esc(u)}" alt="Foto do hotel" loading="lazy" referrerpolicy="no-referrer" onerror="this.style.display=\'none\'">' for u in FOTOS[k][:6]]
    return f'<div class="hgal six">{"".join(imgs)}</div>'


def noites(n):
    return f'{n} noite{"s" if n > 1 else ""}'


def card(tr):
    h = H[tr["k"]]
    tags = " ".join(f'<span class="tg ok">{t}</span>' for t in h["tags"] + ["Café da manhã"])
    return (f'        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span>{h["nome"]}<span class="loc2">{h["loc"]}</span></span></div>'
            f'<div class="hotel-price"><div class="u">total</div><div class="v">{brl(tr["v"])}</div><div class="u">{noites(tr["n"])}</div></div></div>{galeria(tr["k"])}'
            f'<div class="hotel-room"><b>{tr["q"]}</b> · {CAFE} · {noites(tr["n"])} · {GRUPO}<div class="bom">{h["bom"]}</div></div>'
            f'<div class="tags">{tags}</div></div>')


blocos = "\n".join(f'''    <div class="city-block">
      <div class="city-head"><h3>{tr["t"]}</h3><span class="dates">{tr["d"]} · {noites(tr["n"])}</span></div>
      <div class="hgrid one">
{card(tr)}
      </div>
    </div>''' for tr in TRECHOS)

# ---------------------------------------------------------------- traslados
TRASL = [
    ("12/01", "Aeroporto de Genebra → Hilton Geneva", "Chegada, depois do pouso das 10:45", 876.00),
    ("14/01", "Genebra → Courchevel", "Hilton Geneva → Ecrin Blanc · cerca de 2h30 de estrada", 3546.00),
    ("18/01", "Courchevel → Chamonix", "Ecrin Blanc → Lykke · cerca de 2h de estrada", 3231.00),
    ("20/01", "Chamonix → Genebra", "Lykke → Hilton Geneva · cerca de 1h15 de estrada", 2425.00),
    ("21/01", "Hilton Geneva → aeroporto de Genebra", "Para o voo das 18:55", 876.00),
]
TRANSF = sum(x[3] for x in TRASL)
assert TRANSF == 10954.00
trasl_rows = "\n".join(f'      <tr><td><b>{t}</b><div class="rm">{d}</div></td><td>{dt}</td><td class="v">{brl(v)}</td></tr>' for dt, t, d, v in TRASL)

# ---------------------------------------------------------------- passeios
IC = {
    "neve": '<path d="M12 2v20M4.9 6l14.2 12M19.1 6L4.9 18"/>',
    "heli": '<path d="M3 5h18M12 5v4"/><path d="M5 13a7 4 0 0014 0 7 4 0 00-14 0z"/><path d="M8 19h8"/>',
    "agua": '<path d="M2 16c2 0 2-1.5 4-1.5S8 16 10 16s2-1.5 4-1.5 2 1.5 4 1.5 2-1.5 4-1.5M2 20c2 0 2-1.5 4-1.5S8 20 10 20s2-1.5 4-1.5 2 1.5 4 1.5 2-1.5 4-1.5"/><circle cx="12" cy="7" r="3"/>',
    "teleferico": '<path d="M2 4l20 4M12 6v5"/><rect x="7" y="11" width="10" height="8" rx="2"/>',
    "trem": '<rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14M8 21l2-4M16 21l-2-4"/>',
    "gelo": '<path d="M4 18h14a2 2 0 002-2M6 18V9l6-1v10"/>',
    "cao": '<path d="M4 18h16M6 18l2-6h8l2 6M9 12V8l3-3 3 3v4"/>',
}
PAS = [
    ("Courchevel", [
        ("cao", "Trenó puxado por cães (huskies)", "Passeio de trenó conduzido por um musher, puxado por huskies, pelas trilhas nevadas da região de Courchevel.", 2415.00),
        ("neve", "Passeio de snowmobile", "Passeio de motoneve pela neve. Costuma acontecer no fim do dia, depois do fechamento das pistas.", 5713.00),
        ("heli", "Voo panorâmico de helicóptero", "Sobrevoo dos Alpes a partir de Courchevel. Depende das condições do tempo no dia.", 7967.00),
        ("agua", "Aquamotion · passe família", "Entrada da família no parque aquático de Courchevel, com piscinas, toboáguas e área de bem-estar.", 603.00),
    ]),
    ("Chamonix", [
        ("gelo", "Patinação no gelo ao ar livre", "Ingresso para a pista de patinação ao ar livre em Chamonix.", 186.00),
        ("teleferico", "Teleférico da Aiguille du Midi", "Subida do centro de Chamonix até 3.842 m, com vista do Mont Blanc. Depende das condições do tempo no dia.", 3033.00),
        ("trem", "Trem do Montenvers · Mer de Glace e gruta de gelo", "Trem de cremalheira até o Montenvers, com vista da geleira Mer de Glace e visita à gruta de gelo.", 1182.00),
    ]),
]
PASSEIOS = sum(v for _, ps in PAS for *_, v in ps)
assert PASSEIOS == 21099.00


def svc(ic, t, d, v):
    return (f'    <div class="svc"><div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">{IC[ic]}</svg></div>'
            f'<div><div class="t">{t}</div><div class="d">{d}</div></div>'
            f'<div class="dt">data a definir<br><span style="color:var(--green);font-size:1.05rem">{brl(v)}</span></div></div>')


passeios = "\n".join(f'    <h3 class="subh">{cid}</h3>\n' + "\n".join(svc(*p) for p in ps) for cid, ps in PAS)

# ---------------------------------------------------------------- seguro · Plano 250 · 11 a 22/01 · 12 dias · 3 segurados
SEGURO = 1722.46
COB = [
    ("Despesas médicas e hospitalares", "250.000"), ("Despesas médicas por Covid-19", "30.000"),
    ("Despesas odontológicas", "700"), ("Medicamentos", "1.000"), ("Regresso sanitário", "100.000"),
    ("Traslado médico", "10.000"), ("Traslado de corpo", "30.000"), ("Morte acidental", "30.000"),
    ("Invalidez permanente por acidente", "20.000"), ("Cancelamento de viagem", "2.000"), ("Interrupção de viagem", "500"),
    ("Extravio de bagagem (complementar à companhia aérea)", "1.200"), ("Atraso de bagagem (acima de 8h)", "200"),
    ("Danos à mala", "50"), ("Atraso de embarque", "100"), ("Prorrogação de estadia", "1.100"),
    ("Hospedagem de acompanhante", "500"), ("Retorno do segurado", "1.200"), ("Retorno de acompanhante", "1.200"),
    ("Regresso de menores", "1.200"), ("Despesas jurídicas", "4.000"), ("Fiança", "4.000"),
    ("Mala protegida (franquia de 20%)", "500"), ("Compra protegida (franquia de 15%)", "500"), ("Assistência a animal de estimação", "200"),
]
seg_rows = "\n".join(f'      <tr><td>{c}</td><td class="v">€ {v}</td></tr>' for c, v in COB)
seguro = f'''    <div class="tbl-wrap"><table class="segt one">
      <tr class="head-row"><td>Cobertura · Plano 250</td><td class="v">Limite</td></tr>
{seg_rows}
      <tr class="total-row"><td>Total · 3 viajantes · 12 dias</td><td class="v">{brl(SEGURO)}</td></tr>
    </table></div>'''

# ---------------------------------------------------------------- totais
BASE = round(HOTEIS + TRANSF + PASSEIOS + SEGURO, 2)
TOT = [round(BASE + v["total"], 2) for v in VOOS]
SEM_PAS = [round(t - PASSEIOS, 2) for t in TOT]
assert BASE == 79658.46 and TOT == [111711.99, 148373.92] and SEM_PAS == [90612.99, 127274.92], (BASE, TOT)

R = ['      <tr class="head-row"><td>Item</td><td>Detalhe</td><td class="v">3 passageiros</td></tr>',
     '      <tr class="sec-row"><td colspan="3">Aéreo <span>· ITA Airways via Roma · escolher 1 · até 6x</span></td></tr>']
for i, v in enumerate(VOOS, 1):
    R.append(f'      <tr><td><b>Opção {i} · {v["t"]}</b><div class="rm">{v["bag"]}</div></td><td>11 a 22/01</td><td class="v">{brl(v["total"])}</td></tr>')
R.append('      <tr class="sec-row"><td colspan="3">Hospedagem <span>· 9 noites com café da manhã · até 10x</span></td></tr>')
for tr in TRECHOS:
    R.append(f'      <tr><td><b>{H[tr["k"]]["nome"]}</b><div class="rm">{tr["q"]} · {noites(tr["n"])}</div></td><td>{tr["dd"]}</td><td class="v">{brl(tr["v"])}</td></tr>')
R.append('      <tr class="sec-row"><td colspan="3">Traslados <span>· 5 trechos · até 5x</span></td></tr>')
for dt, t, d, v in TRASL:
    R.append(f'      <tr><td><b>{t}</b></td><td>{dt}</td><td class="v">{brl(v)}</td></tr>')
R.append('      <tr class="sec-row"><td colspan="3">Passeios <span>· datas a definir · até 5x</span></td></tr>')
for cid, ps in PAS:
    for _ic, t, _d, v in ps:
        R.append(f'      <tr><td><b>{t}</b></td><td>{cid}</td><td class="v">{brl(v)}</td></tr>')
R.append('      <tr class="sec-row"><td colspan="3">Seguro viagem <span>· Plano 250 · 3 segurados</span></td></tr>')
R.append(f'      <tr><td><b>Plano 250</b><div class="rm">Despesas médicas até € 250.000 · Europa</div></td><td>11 a 22/01 · 12 dias</td><td class="v">{brl(SEGURO)}</td></tr>')
R.append(f'      <tr class="total-row"><td colspan="2">Hospedagem + traslados + passeios + seguro</td><td class="v">{brl(BASE)}</td></tr>')
R.append(f'      <tr class="total-row"><td colspan="2">Total com a Opção 1 · econômica</td><td class="v">{brl(TOT[0])}</td></tr>')
R.append(f'      <tr class="total-row"><td colspan="2">Total com a Opção 2 · Premium Economy</td><td class="v">{brl(TOT[1])}</td></tr>')
rows = "\n".join(R)

# ---------------------------------------------------------------- roteiro
Q, S = '<span class="tag-q">cotado</span>', '<span class="tag-s">sugestão</span>'
DIAS = [
    ("11", "segunda", "São Paulo", "Embarque para a Europa", [
        f"Voo AZ 675 São Paulo → Roma, saída de Guarulhos às 15:45 {Q}"]),
    ("12", "terça", "Genebra", "Chegada a Genebra", [
        f"Pouso em Roma às 07:05 e voo AZ 576 às 09:00, com chegada a Genebra às 10:45 {Q}",
        f"Traslado do aeroporto ao Hilton Geneva {Q}",
        f"Check-in no Hilton Geneva, 2 noites com café da manhã {Q}",
        f"Fim de tarde à beira do lago Léman, com o Jet d'Eau iluminado {S}"]),
    ("13", "quarta", "Genebra", "Dia em Genebra", [
        f"Cidade Velha e Catedral de São Pedro, Jardim Inglês e o relógio de flores, chocolaterias da Rue du Rhône {S}"]),
    ("14", "quinta", "Courchevel", "Rumo aos Alpes franceses", [
        f"Traslado Genebra → Courchevel, cerca de 2h30 de estrada {Q}",
        f"Check-in no Ecrin Blanc, 4 noites com café da manhã {Q}"]),
    ("15", "sexta", "Courchevel", "Esqui e huskies", [
        f"Primeiro dia de pista, com aula para a criança e ski pass (a cotar) {S}",
        f"Trenó puxado por cães (huskies) {Q}"]),
    ("16", "sábado", "Courchevel", "Esqui e Aquamotion", [
        f"Dia nas pistas do Les 3 Vallées {S}",
        f"Fim de tarde no parque aquático Aquamotion, com o passe família {Q}"]),
    ("17", "domingo", "Courchevel", "Helicóptero e snowmobile", [
        f"Voo panorâmico de helicóptero sobre os Alpes {Q}",
        f"No fim do dia, passeio de snowmobile depois do fechamento das pistas {Q}"]),
    ("18", "segunda", "Chamonix", "Courchevel → Chamonix", [
        f"Traslado Courchevel → Chamonix, cerca de 2h de estrada {Q}",
        f"Check-in no Lykke Hôtel & Spa, 2 noites com café da manhã {Q}",
        f"Patinação no gelo ao ar livre {Q}"]),
    ("19", "terça", "Chamonix", "Mont Blanc", [
        f"Teleférico da Aiguille du Midi (3.842 m), com vista do Mont Blanc {Q}",
        f"Trem do Montenvers até a Mer de Glace e a gruta de gelo {Q}"]),
    ("20", "quarta", "Genebra", "Volta a Genebra", [
        f"Traslado Chamonix → Genebra, cerca de 1h15 de estrada {Q}",
        f"Última noite no Hilton Geneva, quarto Twin com café da manhã {Q}"]),
    ("21", "quinta", "Genebra", "Voo de volta", [
        f"Manhã livre em Genebra {S}",
        f"Traslado do hotel ao aeroporto {Q}",
        f"Voo AZ 577 Genebra → Roma às 18:55 e AZ 674 Roma → São Paulo às 21:50 {Q}"]),
    ("22", "sexta", "São Paulo", "Chegada a São Paulo", [
        f"Pouso em Guarulhos às 06:25 {Q}"]),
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
    dict(svg='<path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>', n="3", t="Cidades"),
    dict(svg='<path d="M5 17h14M7 17V9h10v8M9 9V6h6v3"/>', n="5", t="Traslados"),
    dict(svg='<path d="M3 20l7-14 4 8 3-5 4 11z"/>', n="7", t="Passeios"),
    dict(svg='<path d="M12 3l8 4v5c0 4.5-3.5 8-8 9-4.5-1-8-4.5-8-9V7z"/>', n="", t="Seguro viagem"),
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
    <p class="note" style="margin-top:16px">Os mesmos voos da ITA Airways, via Roma, em duas classes: ida em 11/01 e volta em 21/01. Horários locais de cada aeroporto. Valores totais para os <b>3 passageiros</b> ({GRUPO}). Aéreo em até <b>6x</b>. <b>Escolher 1 opção.</b></p>
{chr(10).join(air(i, v) for i, v in enumerate(VOOS, 1))}
    <p class="note" style="margin-top:16px">Na Opção 2, a <b>Premium Economy</b> vale para os dois voos longos (São Paulo ⇄ Roma). Os trechos curtos Roma ⇄ Genebra são em classe econômica. A Opção 2 inclui <b>2 malas despachadas por pessoa</b>; a Opção 1, uma.</p>
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Hospedagem</span>
    <h2>Hotéis</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Um hotel em cada trecho, todos com café da manhã. Valores em reais, <b>total da estada para os 3 hóspedes</b> ({GRUPO}). Hotéis em até <b>10x</b>.</p>
{blocos}
  </section>

  <section class="section sh">
    <span class="eyebrow">Transporte</span>
    <h2>Traslados</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Todos os deslocamentos da viagem, do pouso em Genebra ao voo de volta. Valores em reais, total de cada serviço para os 3. Traslados em até <b>5x</b>.</p>
    <div class="tbl-wrap"><table class="ptab">
      <tr class="head-row"><td>Trecho</td><td>Data</td><td class="v">Valor · 3 pax</td></tr>
{trasl_rows}
      <tr class="total-row"><td>Total dos traslados</td><td>5 trechos</td><td class="v">{brl(TRANSF)}</td></tr>
    </table></div>
    <p class="note" style="margin-top:12px">Na França, o assento infantil (booster) é obrigatório para menores de 10 anos. Ele é solicitado no fechamento.</p>
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Experiências</span>
    <h2>Passeios</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Sete programas em Courchevel e Chamonix. As datas são definidas no fechamento; no roteiro, cada passeio aparece no dia que sugerimos. Valores em reais, total para os <b>3</b>. Passeios em até <b>5x</b>.</p>
{passeios}
    <div class="pkg-note">Os sete passeios somam <b>{brl(PASSEIOS)}</b> para a família. Dá para tirar ou trocar qualquer um deles.</div>
  </section>

  <section class="section sh">
    <span class="eyebrow">Proteção</span>
    <h2>Seguro viagem</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px"><b>Plano 250</b> para os <b>3 viajantes</b>, de 11 a 22/01/2027 (12 dias), válido na Europa. Coberturas em euros; valor total em reais para os 3 (média de {brl(SEGURO / 3)} por pessoa).</p>
{seguro}
    <p class="note" style="margin-top:12px">Inclui assistência médica 24h. Valor calculado com o dólar a R$ 5,77 em {EMISSAO}. Como a viagem inclui esqui, a cobertura para acidentes na prática de esportes de inverno é confirmada com a seguradora antes da emissão.</p>
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Dia a dia</span>
    <h2>Roteiro</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">O que está nesta cotação aparece como <span class="tag-q">cotado</span>. As ideias para os momentos livres são <span class="tag-s">sugestão</span> nossa e não estão incluídas. Os passeios ainda não têm data: estão no dia que sugerimos.</p>
{roteiro}
  </section>

  <section class="section sh">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores em reais, totais para os 3 passageiros ({GRUPO}). Escolher 1 opção de voo; o resto é igual nas duas. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
{rows}
    </table></div>
    <div class="flval"><span class="lbl">Total da viagem · 3 passageiros</span><div class="amt"><div class="t">{brl(TOT[0])} a {brl(TOT[1])}</div><div class="p">Opção 1 (econômica) ou Opção 2 (Premium Economy)</div></div></div>
    <p class="note" style="margin-top:12px"><b>Como é calculado:</b> hotéis ({brl(HOTEIS)}) + traslados ({brl(TRANSF)}) + passeios ({brl(PASSEIOS)}) + seguro ({brl(SEGURO)}) = {brl(BASE)}, mais o aéreo da opção escolhida. Sem os passeios, o total fica em {brl(SEM_PAS[0])} (Opção 1) ou {brl(SEM_PAS[1])} (Opção 2).</p>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>Hotéis em <b>até 10x</b> · aéreo em <b>até 6x</b> · traslados e passeios em <b>até 5x</b></p>
        <p class="sm">Os valores são confirmados na data do fechamento, sujeitos à disponibilidade.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b></p>
        <p class="sm">Seguro calculado com o dólar a R$ 5,77. Os valores podem mudar até o fechamento.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Inclui</h4>
      <ul>
        <li>Aéreo São Paulo ⇄ Genebra pela ITA Airways, via Roma, na opção escolhida</li>
        <li>9 noites com café da manhã: Hilton Geneva (2), Ecrin Blanc em Courchevel (4), Lykke em Chamonix (2) e Hilton Geneva (1)</li>
        <li>5 traslados: aeroporto → Genebra, Genebra → Courchevel, Courchevel → Chamonix, Chamonix → Genebra e hotel → aeroporto</li>
        <li>7 passeios: huskies, snowmobile, helicóptero e Aquamotion em Courchevel; patinação, Aiguille du Midi e Montenvers em Chamonix</li>
        <li>Seguro viagem Plano 250 para os 3, de 11 a 22/01</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Ski pass, aulas de esqui e aluguel de equipamentos</li>
        <li>Taxa de turismo local cobrada pelos hotéis, refeições não descritas, gorjetas e despesas pessoais</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>Helicóptero, snowmobile e teleférico dependem das condições do tempo no dia.</li>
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
print("ok", len(html.encode()), TOT)
