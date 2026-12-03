#!/usr/bin/env python3
"""Gera src/index.html — hotéis em Tóquio · Ana Carolina Guérios · 2 adultos · 26 a 30/12/2026 (4 noites).

Fonte: opções enviadas pela agência em 03/12/2026 (valores em BRL, total da estada, 1 quarto, 2 adultos, com café da manhã).
Ordem: da mais em conta para a mais cara; escolher 1.
Fotos: fotos/escolha.json (galerias da Booking.com classificadas por fotos/escolha.py e fotos/complemento.py).
Informações dos hotéis: Booking.com (03/12/2026), inclusive os avisos de obras publicados pelos próprios hotéis.
Pagamento: as mesmas condições da cotação de hotéis no Japão (até 10x sem acréscimos, 3% de desconto no Pix).
"""
import json
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
exec((ROOT / "css.part.py").read_text())

FOTOS = json.loads((ROOT / "fotos" / "escolha.json").read_text()) if (ROOT / "fotos" / "escolha.json").exists() else {}
EMISSAO = "03/12/2026"
CAPA = dict(
    url="https://upload.wikimedia.org/wikipedia/commons/thumb/d/d0/Illuminated_street_corner_at_blue_hour_-_facade_of_the_building_Fujiya_in_Ginza_Chuo-ku_Tokyo_Japan.jpg/1920px-Illuminated_street_corner_at_blue_hour_-_facade_of_the_building_Fujiya_in_Ginza_Chuo-ku_Tokyo_Japan.jpg",
    alt="Esquina de Ginza iluminada ao entardecer, em Tóquio",
    credito="Foto da capa: Basile Morin, CC BY-SA 4.0, via Wikimedia Commons")


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'
NOITES = 4
H = {
    "celestine": dict(fid="2197558", nome="Hotel The Celestine Ginza",
                      loc="Ginza 8-chome, a 3 min a pé da estação Shimbashi e 7 min da estação Ginza · 5★ · nota 8,7",
                      quarto="1 quarto Superior com cama queen", valor=15652.00,
                      bom="Todos os quartos têm banheira e chuveiro, roupão e chinelos. Concierge e restaurante no hotel. De Shimbashi sai trem direto para o aeroporto de Haneda.",
                      aviso="Aviso do hotel: há obras no prédio e no edifício vizinho até 2027–2028, inclusive de madrugada (dias úteis, das 2h às 7h; fins de semana e feriados, das 22h às 6h). Pode haver ruído."),
    "courtyard": dict(fid="822809", nome="Courtyard by Marriott Tokyo Station",
                      loc="Kyobashi, a 4 min a pé da Estação de Tóquio e 7 min de Ginza · 4★ · nota 7,9",
                      quarto="1 quarto Standard com cama de casal", valor=15971.00,
                      bom="Ao lado da Estação de Tóquio, de onde saem os trens-bala (shinkansen) e o Narita Express. Quartos com banheira, café da manhã em buffet e academia."),
    "royal": dict(fid="8425245", nome="The Royal Park Canvas Ginza Corridor",
                  loc="Ginza 6-chome, na Ginza Corridor, a rua de bares e restaurantes entre Ginza e Hibiya · 4★ · nota 8,5",
                  quarto="1 quarto Standard com cama de casal", valor=16716.00,
                  bom="Hotel de design, com restaurante italiano, bar e terraço. O café da manhã é italiano, servido no restaurante do hotel.",
                  aviso="Aviso do hotel: há obras de demolição e reconstrução no terreno vizinho até agosto de 2029, às vezes à noite. Pode haver ruído."),
}
ORD = ["celestine", "courtyard", "royal"]
assert [H[k]["valor"] for k in ORD] == sorted(H[k]["valor"] for k in ORD)
MIN, MAX = H[ORD[0]]["valor"], H[ORD[-1]]["valor"]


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
    aviso = f'<div class="aviso">{h["aviso"]}</div>' if h.get("aviso") else ""
    return (f'        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span>{h["nome"]}<span class="loc2">{h["loc"]}</span></span></div>'
            f'<div class="hotel-price"><div class="v">{brl(h["valor"])}</div><div class="u">{NOITES} noites · 2 adultos</div></div></div>{galeria(h["fid"])}'
            f'<div class="hotel-room"><b>{h["quarto"]}</b><div class="bom">{h["bom"]}</div></div>'
            f'<div class="tags"><span class="tg ok">Café da manhã</span></div>{aviso}</div>')


cards = "\n".join(card(k) for k in ORD)
rows = "\n".join(f'      <tr><td><b>{H[k]["nome"]}</b><div class="rm">{H[k]["quarto"]} · café da manhã · {NOITES} noites</div></td><td class="v">{brl(H[k]["valor"])}</td></tr>' for k in ORD)
CHIP = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
chips = "\n      ".join(CHIP.format(**c) for c in [
    dict(svg='<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>', n=str(NOITES), t="Noites"),
    dict(svg='<circle cx="9" cy="7" r="3"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5"/><circle cx="17" cy="8" r="2.5"/>', n="2", t="Adultos"),
    dict(svg='<path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/>', n="3", t="Hotéis"),
    dict(svg='<path d="M17 8h1a4 4 0 010 8h-1M3 8h14v9a4 4 0 01-4 4H7a4 4 0 01-4-4V8zM6 1v3M10 1v3M14 1v3"/>', n="Café", t="da manhã incluído"),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Tóquio — Ana Carolina Guérios · Lusa Travel</title>
<meta property="og:title" content="Tóquio — Ana Carolina Guérios">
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
    <h1>TÓQUIO</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Ana Carolina Guérios</b> · 2 adultos — <b>26 a 30 de dezembro de 2026</b></p>
    <div class="hero-img">
      <img src="{esc(CAPA["url"])}" alt="{esc(CAPA["alt"])}" referrerpolicy="no-referrer" onerror="this.style.display='none'">
    </div>
    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>3 opções de hotel em Ginza e junto à Estação de Tóquio · 4 noites · 1 quarto para 2 adultos, com café da manhã</p>
        <p class="sm">Cotação emitida em <b>{EMISSAO}</b> · valores em <b>reais</b>, total da estada para 2 adultos</p>
      </div>
      <div class="r"><div class="lbl">Contato</div><p>+55 41 99189-6076<br>Curitiba - PR</p></div>
    </div>
    <div class="gloss">
      {chips}
    </div>
  </header>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Hospedagem</span>
    <h2>Onde ficar em Tóquio</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Valores em reais, <b>total das 4 noites para 2 adultos, com café da manhã</b>. <b>Escolher 1 opção</b>; da mais em conta para a mais cara.</p>
    <div class="city-block">
      <div class="city-head"><h3>Tóquio</h3><span class="dates">26 – 30 DEZ · 4 noites</span></div>
      <div class="hgrid">
{cards}
      </div>
    </div>
  </section>

  <section class="section sh">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores totais para 2 adultos, com café da manhã. Escolher 1 opção. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
      <tr class="head-row"><td>Tóquio · 26 a 30/12 · escolher 1</td><td class="v">2 adultos</td></tr>
{rows}
    </table></div>
    <div class="flval"><span class="lbl">Hospedagem em Tóquio · 4 noites</span><div class="amt"><div class="t">{brl(MIN)} a {brl(MAX)}</div><div class="p">conforme o hotel escolhido · em até 10x sem acréscimos</div></div></div>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>Parcelamento em <b>até 10x sem acréscimos</b>.</p>
        <p>Pagamento via <b>Pix</b>: <b>3% de desconto</b>.</p>
        <p class="sm">Os valores finais são confirmados na data do fechamento, de acordo com o câmbio do dia.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b></p>
        <p class="sm">Total da estada para 1 quarto e 2 adultos. Sujeito a disponibilidade até a reserva.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Não inclui</h4>
      <ul>
        <li>Aéreo, trens, traslados e passeios</li>
        <li>Imposto local de hospedagem de Tóquio, cobrado por pessoa e por noite e pago diretamente no hotel</li>
        <li>Refeições além do café da manhã</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>The Celestine e The Royal Park Canvas ficam em Ginza, a poucos minutos a pé um do outro; o Courtyard fica em Kyobashi, ao lado da Estação de Tóquio, a 7 minutos a pé de Ginza.</li>
        <li>The Celestine e The Royal Park Canvas informam obras na vizinhança, que podem causar ruído (detalhes em cada hotel).</li>
        <li>Check-in a partir das 15h; check-out às 11h (Royal Park Canvas) ou 12h (Celestine e Courtyard).</li>
        <li>Este documento não constitui confirmação ou reserva firme dos serviços descritos.</li>
      </ul>
    </div>
  </section>

  <footer class="footer">
    <img class="footlogo" src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'">
    <div class="contact">+55 41 99189-6076<br>Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR</div>
    <div class="fnote">*Nada reservado, apenas cotado.</div>
    <div class="credit">{CAPA["credito"]}</div>
    <div class="credit">Fotos dos hotéis: Booking.com</div>
  </footer>
</div>
</body>
</html>
"""
(ROOT / "src").mkdir(exist_ok=True)
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()), {k: len(FOTOS.get(H[k]["fid"], {}).get("fotos", [])) for k in ORD})
