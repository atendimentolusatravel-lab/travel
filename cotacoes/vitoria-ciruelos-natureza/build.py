#!/usr/bin/env python3
"""Gera src/index.html — lodges de natureza no Brasil · Vitoria Ciruelos · 05 a 09/05/2027 (4 noites).

Fonte: tabela enviada pela agência em 09/12/2026 (valores em BRL, total da estada, 1 quarto duplo),
com duas composições: 1 adulto + 1 criança e 2 adultos.
Cinco opções em três destinos (Mato Grosso, Amazonas e Rio Grande do Sul); escolher 1.
Ordem: destinos do mais em conta para o mais caro; dentro de cada destino, do mais em conta para o mais caro.
Fotos: fotos/escolha.json (Booking.com, Tripadvisor e sites oficiais, classificadas por CLIP na sandbox).
Informações dos hotéis: Booking.com (Juma) e Tripadvisor (demais), consultados em 09/12/2026.
Pagamento: hotéis até 10x sem acréscimos, 3% de desconto no Pix (mesmas condições das outras cotações de hotel).
"""
import json
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
exec((ROOT / "css.part.py").read_text())

FOTOS = json.loads((ROOT / "fotos" / "escolha.json").read_text()) if (ROOT / "fotos" / "escolha.json").exists() else {}
EMISSAO = "09/12/2026"
NOITES = 4
CAPA = dict(
    url="https://upload.wikimedia.org/wikipedia/commons/thumb/3/32/ANAVILHANAS_NO_RIO_NEGRO_-_panoramio.jpg/1280px-ANAVILHANAS_NO_RIO_NEGRO_-_panoramio.jpg",
    alt="Arquipélago de Anavilhanas, no Rio Negro, Amazonas",
    credito="Foto da capa: arquipélago de Anavilhanas no Rio Negro, James Martins, Wikimedia Commons, CC BY 3.0")
C1, C2 = "1 adulto + 1 criança", "2 adultos"


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'
PC = "Pensão completa"
H = {
    "estribo": dict(fid="ta12699355", nome="Estribo Hotel Estância",
                    loc="Santo Antônio da Patrulha, zona rural · Rio Grande do Sul · nota 4,8 de 5 no Tripadvisor",
                    quartos=[("Apartamento Crioulo", 5770.90, 7187.00)],
                    inc=[PC], exc=["Transfer", "Passeios"],
                    bom="Hotel-estância em estilo rústico, pensado para o contato com a natureza e com a cultura gaúcha: "
                        "gastronomia típica, fogo de chão, cavalos soltos no campo e jardins com beija-flores. Piscina e áreas verdes."),
    "juma": dict(fid="23818", nome="Juma Amazon Lodge",
                 loc="Lago do Juma, Autazes · cerca de 3h de Manaus · 4★ · nota 9,0 na Booking",
                 quartos=[("Bangalô Vista da Floresta", 15007.00, 18758.51)],
                 inc=[PC, "Transfer"], exc=["Passeios"],
                 bom="Bangalôs sobre palafitas de madeira, com varanda privativa e vista para a floresta. "
                     "Piscina com água natural do rio, deck e bar. Pensão completa: café da manhã, almoço e jantar."),
    "mirante": dict(fid="ta7398254", nome="Mirante do Gavião Amazon Lodge",
                    loc="Novo Airão, às margens do Rio Negro, de frente para o arquipélago de Anavilhanas · cerca de 180 km de Manaus · nota 4,8 de 5 no Tripadvisor",
                    quartos=[("Suíte Casa na Árvore", 20880.00, 27840.00), ("Suíte Premium", 26730.00, 35640.00)],
                    inc=[PC, "Transfer", "Passeios"], exc=[],
                    bom="Lodge de arquitetura marcante, com suítes de madeira em forma de casco de barco virado. "
                        "Restaurante Camu Camu e piscina com vista para o Rio Negro; passeios de barco por Anavilhanas, onde é comum ver botos."),
    "cristalino": dict(fid="ta619273", nome="Cristalino Lodge",
                       loc="Alta Floresta, às margens do Rio Cristalino, numa reserva particular de 11 mil hectares · nota 4,9 de 5 no Tripadvisor",
                       quartos=[("Apartamento Standard", 26971.43, 30337.66)],
                       inc=[PC, "Transfer", "Passeios"], exc=[],
                       bom="Um dos ecolodges mais reconhecidos do mundo, eleito pela National Geographic Traveler entre os 25 melhores. "
                           "Bangalôs integrados à floresta, deck flutuante no rio e torres de observação acima da copa das árvores, para ver aves e macacos."),
}
DEST = [
    dict(nome="Rio Grande do Sul · Campo gaúcho", ks=["estribo"],
         como="<b>Como chegar:</b> voo até Porto Alegre (POA) e cerca de 1h de carro até Santo Antônio da Patrulha. Transfer não incluso nesta opção."),
    dict(nome="Amazonas · Manaus e Rio Negro", ks=["juma", "mirante"],
         como="<b>Como chegar:</b> voo até Manaus (MAO). Nas duas opções o transfer Manaus ⇄ lodge está incluso. "
              "Juma: cerca de 3h entre estrada e barco, com saídas de Manaus às 6h30 e às 13h. Mirante do Gavião: cerca de 2h30 a 3h de carro até Novo Airão."),
    dict(nome="Mato Grosso · Amazônia meridional", ks=["cristalino"],
         como="<b>Como chegar:</b> voo até Alta Floresta (AFL), em geral com conexão em Cuiabá. O transfer do aeroporto ao lodge (estrada e barco) está incluso."),
]
OPC = [(k, q, a, b) for d in DEST for k in d["ks"] for q, a, b in H[k]["quartos"]]
V1 = sorted(a for *_, a, _b in OPC)
V2 = sorted(b for *_, b in OPC)
MIN1, MAX1, MIN2, MAX2 = V1[0], V1[-1], V2[0], V2[-1]
assert (MIN1, MAX1, MIN2, MAX2) == (5770.90, 26971.43, 7187.00, 35640.00)
assert len(OPC) == 5


def galeria(fid):
    fotos = FOTOS.get(fid, {}).get("fotos", [])[:6]
    imgs = [f'<img src="{esc(u)}" alt="Foto do hotel" loading="lazy" referrerpolicy="no-referrer" onerror="this.style.display=\'none\'">' for u in fotos]
    return f'<div class="hgal six">{"".join(imgs)}</div>' if imgs else ""


def card(k):
    h = H[k]
    linhas = "".join(f'<tr><td>{q}</td><td>{brl(a)}</td><td>{brl(b)}</td></tr>' for q, a, b in h["quartos"])
    tags = " ".join([f'<span class="tg ok">{t}</span>' for t in h["inc"]] + [f'<span class="tg no">{t} não incluso{"s" if t.endswith("s") else ""}</span>' for t in h["exc"]])
    return (f'        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span>{h["nome"]}<span class="loc2">{h["loc"]}</span></span></div>'
            f'<div class="hotel-price"><div class="u">a partir de</div><div class="v">{brl(h["quartos"][0][1])}</div><div class="u">{NOITES} noites · {C1}</div></div></div>{galeria(h["fid"])}'
            f'<div class="hotel-room"><b>1 quarto duplo · {NOITES} noites · {", ".join(h["inc"]).lower()}</b>'
            f'<table class="qtab"><tr><th>Acomodação</th><th>{C1}</th><th>{C2}</th></tr>{linhas}</table>'
            f'<div class="bom">{h["bom"]}</div></div>'
            f'<div class="tags">{tags}</div></div>')


blocos = []
for d in DEST:
    um = len(d["ks"]) == 1
    blocos.append(f'''    <div class="city-block">
      <div class="city-head"><h3>{d["nome"]}</h3><span class="dates">05 – 09 MAI · {NOITES} noites</span></div>
      <p class="how" style="margin-top:12px">{d["como"]}</p>
      <div class="hgrid{" one" if um else ""}">
{chr(10).join(card(k) for k in d["ks"])}
      </div>
    </div>''')
blocos = "\n".join(blocos)

rows = []
for d in DEST:
    for k in d["ks"]:
        for q, a, b in H[k]["quartos"]:
            inc = " + ".join(t.lower() for t in H[k]["inc"])
            rows.append(f'      <tr><td><b>{H[k]["nome"]}</b><div class="rm">{d["nome"].split(" · ")[0]} · {q} · {inc}</div></td><td class="v2">{brl(a)}</td><td class="v2">{brl(b)}</td></tr>')
rows = "\n".join(rows)

CHIP = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
chips = "\n      ".join(CHIP.format(**c) for c in [
    dict(svg='<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>', n=str(NOITES), t="Noites"),
    dict(svg='<path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/>', n="4", t="Lodges"),
    dict(svg='<path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>', n="3", t="Destinos"),
    dict(svg='<path d="M4 10h16M6 10V6a2 2 0 012-2h8a2 2 0 012 2v4M5 10l1 10h12l1-10"/>', n="", t="Pensão completa"),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Natureza no Brasil — Vitoria Ciruelos · Lusa Travel</title>
<meta property="og:title" content="Lodges de natureza no Brasil — Vitoria Ciruelos">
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
    <h1>BRASIL <span class="amp">·</span> NATUREZA</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Vitoria Ciruelos</b> · 1 adulto + 1 criança ou 2 adultos — <b>5 a 9 de maio de 2027</b></p>
    <div class="hero-img">
      <img src="{esc(CAPA["url"])}" alt="{esc(CAPA["alt"])}" referrerpolicy="no-referrer" onerror="this.style.display='none'">
    </div>
    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>4 noites em lodge de natureza, com pensão completa · 5 opções em 3 destinos: Rio Grande do Sul, Amazonas e Mato Grosso · 1 quarto duplo, com valores para 1 adulto + 1 criança e para 2 adultos</p>
        <p class="sm">Cotação emitida em <b>{EMISSAO}</b> · valores em <b>reais</b>, total da estada</p>
      </div>
      <div class="r"><div class="lbl">Contato</div><p>+55 41 99189-6076<br>Curitiba - PR</p></div>
    </div>
    <div class="gloss">
      {chips}
    </div>
  </header>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Hospedagem</span>
    <h2>Onde ficar</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Valores em reais, <b>total das 4 noites em 1 quarto duplo</b>, com pensão completa. Cada opção traz dois valores: <b>{C1}</b> e <b>{C2}</b>. <b>Escolher 1 opção.</b> Hotéis em até 10x sem acréscimos.</p>
{blocos}
  </section>

  <section class="section sh">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores totais da estada, 4 noites, 1 quarto duplo. Escolher 1 opção. O aéreo não consta nesta cotação. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table class="tbl3">
      <tr class="head-row"><td>05 a 09/05/2027 · escolher 1</td><td class="v2">{C1}</td><td class="v2">{C2}</td></tr>
{rows}
      <tr class="total-row"><td>Total · hospedagem</td><td class="v2">{brl(MIN1)} – {brl(MAX1)[3:]}</td><td class="v2">{brl(MIN2)} – {brl(MAX2)[3:]}</td></tr>
    </table></div>
    <div class="flval2">
      <div class="flval"><span class="lbl">{C1}</span><div class="amt"><div class="t">{brl(MIN1)} a {brl(MAX1)}</div><div class="p">conforme o lodge escolhido</div></div></div>
      <div class="flval"><span class="lbl">{C2}</span><div class="amt"><div class="t">{brl(MIN2)} a {brl(MAX2)}</div><div class="p">conforme o lodge escolhido</div></div></div>
    </div>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>Hotéis em <b>até 10x sem acréscimos</b> · <b>Pix</b> com <b>3% de desconto</b></p>
        <p class="sm">Os valores são confirmados na data do fechamento, sujeitos à disponibilidade.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b></p>
        <p class="sm">Total da estada para 1 quarto duplo. O valor com criança depende da idade dela, a confirmar na reserva.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Inclui</h4>
      <ul>
        <li>4 noites de hospedagem, de 05 a 09/05/2027, em 1 quarto duplo</li>
        <li>Pensão completa: café da manhã, almoço e jantar</li>
        <li>Transfer: Juma, Mirante do Gavião e Cristalino</li>
        <li>Passeios do lodge: Mirante do Gavião e Cristalino</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Aéreo</li>
        <li>Transfer no Estribo Hotel Estância</li>
        <li>Passeios no Estribo e no Juma (podem ser contratados à parte)</li>
        <li>Bebidas alcoólicas e refeições ou serviços não descritos (lavanderia, bar, loja)</li>
        <li>Gorjetas e despesas pessoais</li>
        <li>Seguro viagem</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>Os valores para {C1} consideram a criança no mesmo quarto. A idade da criança precisa ser confirmada.</li>
        <li><b>Juma:</b> transfer gratuito de Manaus em dois horários (6h30 e 13h); o retorno chega a Manaus por volta das 12h. Fora desses horários, há cobrança à parte.</li>
        <li>Nos lodges da Amazônia, os passeios dependem do nível dos rios e do tempo. Em maio os rios estão cheios, época boa para passeios de canoa pela floresta alagada.</li>
        <li>Este documento não constitui confirmação ou reserva firme dos serviços descritos. Os valores e a disponibilidade são confirmados apenas no pagamento.</li>
      </ul>
    </div>
  </section>

  <footer class="footer">
    <img class="footlogo" src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'">
    <div class="contact">+55 41 99189-6076<br>Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR</div>
    <div class="fnote">*Nada reservado, apenas cotado.</div>
    <div class="credit">{CAPA["credito"]}</div>
    <div class="credit">Fotos dos hotéis: Booking.com, Tripadvisor e sites oficiais</div>
  </footer>
</div>
</body>
</html>
"""
(ROOT / "src").mkdir(exist_ok=True)
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()), {k: len(FOTOS.get(H[k]["fid"], {}).get("fotos", [])) for k in H})
