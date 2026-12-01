#!/usr/bin/env python3
"""Gera src/index.html — cotação de hospedagem · Rodrigo Barrozo · 2 adultos · Barcelona e Andorra · 29/01 a 06/02/2027.

Fonte: tabela do fornecedor enviada pela agência em 01/12/2026 (valores em BRL, totais por estada, 1 quarto, 2 adultos):
- Barcelona 29–30/01: NH Collection Gran Hotel Calderón R$ 1.937,57 · Hotel Condes de Barcelona R$ 2.727,27 (quarto Superior; versão 2, antes Confort Atrium R$ 2.641,56)
- Andorra 30/01–05/02: Andorra Park Hotel R$ 13.717,00 · Casa Serras R$ 15.678,00 · Grand Plaza Hotel & Wellness R$ 18.000,31
- Barcelona 05–06/02: NH Collection Gran Hotel Calderón R$ 2.323,76 · Hotel Condes de Barcelona R$ 3.529,45 (quarto Superior; antes R$ 3.601,18)
Pedido da agência: sem foto de capa, só verde e dourado, sem preto.
Fotos: fotos/escolha.json (galerias da Booking.com classificadas por fotos/escolha.py e fotos/complemento.py).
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
    ":root{--ink:#2f3a1f;--muted:#666b4f;--gold:#b08d3c;--gold-soft:#f5ecd6;--terra:#b08d3c;--shadow:0 10px 30px rgba(64,70,38,.10)}\n"
    ".accent-line{background:var(--gold)!important}.eyebrow{color:var(--gold)!important}\n"
    # hero em verde LusaTravel
    ".hero{background:var(--green);color:#f4f1e6;padding-bottom:40px}\n"
    ".hero h1{color:#fff}.hero h1 .amp{color:var(--gold)}\n"
    ".hero-sub{color:#e4e0cf!important}.hero-sub b{color:#fff}\n"
    ".hero-info{border-top-color:rgba(255,255,255,.18)!important}.hero-info .lbl{color:var(--gold)!important}.hero-info p{color:#f4f1e6}\n"
    ".hero-info .sm,.hero-info .muted{color:#d9d5c2!important}.hero-info b{color:#fff}\n"
    ".chip{background:rgba(255,255,255,.08)!important;border-color:rgba(176,141,60,.55)!important;color:#f4f1e6}\n"
    ".chip b{color:#fff}.chip .ic{background:var(--gold)!important;color:#fff}\n"
    # seções e cidades
    ".section.sh{background:#eef1e4!important}\n"
    ".city-head{background:var(--green);border-bottom:3px solid var(--gold)!important;border-radius:12px 12px 0 0;padding:12px 18px!important;margin-bottom:16px}\n"
    ".city-head h3{color:#fff}.city-head .dates{color:var(--gold)!important}\n"
    ".hotel{border-top:4px solid var(--green)!important}\n"
    ".hotel-name .bldg{border-color:var(--green)!important;color:var(--green)}\n"
    ".tg.ok{background:#e3ead2!important;color:var(--green-dark)!important;border-color:#c9d4b0!important}\n"
    # resumo
    ".head-row td{background:#dfe6cc!important;color:var(--green-dark)!important}\n"
    ".total-row td{background:var(--green)!important;color:#fff!important;border-top:3px solid var(--gold)}\n"
    ".pay .box{background:#fff!important;border-left:4px solid var(--gold)!important}.pay h4{color:var(--green)!important}\n"
    ".city-block.alt{background:#f6f3ea;border:1px dashed #cfc6ad;border-radius:14px;padding:18px 18px 20px;margin-top:22px}\n"
    ".altnote{margin:-6px 0 14px;padding:8px 12px;border-radius:10px;background:#fff6e0;border:1px solid #ecd59a;color:#6b4e00}\n"
    ".bom{margin-top:6px;font-size:.84rem;color:var(--ink);line-height:1.55}\n"
    "@media(max-width:720px){.hotel-top{flex-direction:column}.hotel-price{text-align:left}}\n</style>")

FOTOS = json.loads((ROOT / "fotos" / "escolha.json").read_text()) if (ROOT / "fotos" / "escolha.json").exists() else {}
EMISSAO = "01/12/2026"


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'
CAFE, SEM, CONF, PARTE = "cafe", "sem", "conf", "parte"
H = {
    "calderon": dict(fid="90359", nome="NH Collection Barcelona Gran Hotel Calderón", loc="Rambla de Catalunya, Eixample, a um quarteirão do Passeig de Gràcia · 5★ · nota 8,2",
                     quarto="1 quarto Premium com vista, cama queen", regime=CAFE, valor=1937.57, noites=1,
                     bom="Piscina na cobertura aberta o ano todo, com vista da cidade, academia e bar. A um quarteirão da Casa Batlló e a 10 minutos a pé do Bairro Gótico."),
    "condes": dict(fid="92782", nome="Hotel Condes de Barcelona", loc="Passeig de Gràcia, Eixample · 4★ · nota 8,6",
                   quarto="1 quarto Superior, cama queen", regime=CAFE, valor=2727.27, noites=1,
                   bom="Em um edifício modernista do século XIX no Passeig de Gràcia, com piscina e o bar Alaire no terraço da cobertura. A 200 m da estação Passeig de Gràcia, com trem direto para o aeroporto."),
    "park": dict(fid="16812", nome="Andorra Park Hotel", loc="Centro de Andorra-a-Velha · 5★ · nota 9,2",
                 quarto="1 suíte standard com varanda, cama king", regime=CAFE, valor=13717.00, noites=6,
                 bom="Todos os quartos com vista para as montanhas e banheira de hidromassagem. Piscina coberta, sauna e academia, ao lado das lojas do centro; as estações de esqui ficam a cerca de 20 minutos de carro."),
    "serras": dict(fid="14500248", nome="Casa Serras Andorra", loc="Avinguda Meritxell, a principal rua de compras de Andorra-a-Velha · 5★ · nota 9,5",
                   quarto="1 quarto duplo luxo, cama king", regime=CAFE, valor=15678.00, noites=6,
                   bom="O hotel mais bem avaliado desta cotação. Spa com piscina coberta, sauna e academia, restaurante e café da manhã em buffet."),
    "plaza": dict(fid="16804", nome="Grand Plaza Hotel & Wellness", loc="Centro de Andorra-a-Velha, perto das lojas duty-free · 5★ · nota 9,2",
                  quarto="1 quarto Premier, cama queen", regime=CAFE, valor=18000.31, noites=6,
                  bom="Hotel clássico de decoração inglesa, com restaurante gourmet, piano-bar com música ao vivo e o Diamond Spa (1 hora de acesso incluída por dia)."),
}
H["calderon2"] = dict(H["calderon"], valor=2323.76, noites=1)
H["condes2"] = dict(H["condes"], valor=3529.45, noites=1)
CIDADES = [
    dict(nome="Barcelona", datas="29 – 30 JAN · 1 noite", sec="Barcelona · 29 a 30/01", hoteis=["calderon", "condes"]),
    dict(nome="Andorra", datas="30 JAN – 05 FEV · 6 noites", sec="Andorra · 30/01 a 05/02", hoteis=["park", "serras", "plaza"]),
    dict(nome="Barcelona", datas="05 – 06 FEV · 1 noite", sec="Barcelona · 05 a 06/02", hoteis=["calderon2", "condes2"]),
]
for c in CIDADES:
    v = [H[k]["valor"] for k in c["hoteis"]]
    assert v == sorted(v), c["nome"]
PRINC = [c for c in CIDADES if not c.get("alt")]
MIN = round(sum(min(H[k]["valor"] for k in c["hoteis"]) for c in PRINC), 2)
MAX = round(sum(max(H[k]["valor"] for k in c["hoteis"]) for c in PRINC), 2)
assert (MIN, MAX) == (17978.33, 24257.03), (MIN, MAX)
NOITES = sum(H[c["hoteis"][0]]["noites"] for c in PRINC)
assert NOITES == 8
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
    dict(svg='<path d="M12 21s-7-6-7-11a7 7 0 0114 0c0 5-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>', n="2", t="Destinos"),
    dict(svg='<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>', n="8", t="Noites"),
    dict(svg='<circle cx="9" cy="7" r="3"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5"/><circle cx="17" cy="8" r="2.5"/>', n="2", t="Adultos"),
    dict(svg='<path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/>', n="5", t="Hotéis"),
])
html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Barcelona &amp; Andorra — Rodrigo Barrozo · Lusa Travel</title>
<meta property="og:title" content="Barcelona &amp; Andorra — Rodrigo Barrozo">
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
    <h1>BARCELONA <span class="amp">&amp;</span> ANDORRA</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Rodrigo Barrozo</b> · 2 adultos — <b>29 de janeiro a 6 de fevereiro de 2027</b></p>
    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>Barcelona · Andorra (Pireneus) · Barcelona · de 2 a 3 opções de hotel por cidade, todas com café da manhã, 1 quarto para 2 adultos</p>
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
    <p class="note" style="margin-top:16px">Valores em reais, <b>totais de cada estada para 2 adultos</b>. Em cada cidade, <b>escolher 1 opção</b>; as opções vão da mais em conta para a mais cara. Todas as opções incluem café da manhã.</p>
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
    <p class="note">Como é calculado: 1 hotel por cidade. A menor soma usa a opção mais em conta de cada estada (NH Collection Calderón, Andorra Park Hotel e NH Collection Calderón) = {brl(MIN)}. A maior soma usa a mais cara de cada estada (Condes de Barcelona, Grand Plaza e Condes de Barcelona) = {brl(MAX)}. Dá para combinar opções diferentes em cada estada.</p>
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
        <li>Aéreo, traslados, passeios e forfait (passe de esqui)</li>
        <li>Taxa turística local, quando cobrada, paga diretamente no hotel</li>
        <li>Refeições além do café da manhã</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>Todas as opções incluem café da manhã.</li>
        <li>Em Barcelona, a última noite (05 a 06/02) foi cotada nos mesmos hotéis da primeira.</li>
        <li>Em Andorra, os três hotéis ficam em Andorra-a-Velha, a capital, perto das lojas e a cerca de 20 a 30 minutos de carro das estações de esqui. Barcelona → Andorra: cerca de 3 horas de carro.</li>
        <li>Grand Plaza: 1 hora de acesso ao Diamond Spa incluída; horas extras são pagas no hotel.</li>
        <li>Check-in a partir das 15h; check-out até as 12h.</li>
        <li>Este documento não constitui confirmação ou reserva firme dos serviços descritos.</li>
      </ul>
    </div>
  </section>

  <footer class="footer">
    <img class="footlogo" src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'">
    <div class="contact">atendimentolusatravel@gmail.com&nbsp; · &nbsp;+55 41 99189-6076<br>Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR</div>
    <div class="fnote">*Nada reservado, apenas cotado.</div>
    <div class="credit">Fotos dos hotéis: Booking.com</div>
  </footer>
</div>
</body>
</html>
"""
(ROOT / "src").mkdir(exist_ok=True)
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()))
