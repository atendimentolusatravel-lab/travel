#!/usr/bin/env python3
"""Gera src/index.html — Hotel Vall d'Isard Suites (El Tarter, Andorra) · Rodrigo Barrozo · 2 adultos · 30/01 a 05/02/2027 (6 noites).

Fonte: resposta do hotel enviada pela agência em 09/12/2026: Slope Suite, room & breakfast, café da manhã e taxa turística
inclusos para 2 pessoas. Valor final definido pela agência: R$ 18.250,00 à vista ou R$ 19.860,00 em 4 vezes
(atualizado em 09/12/2026; antes R$ 19.000,00 à vista). Os valores em euro do hotel não entram.
Mesmo visual da cotação de Barcelona e Andorra (verde e dourado, sem foto de capa).
Informações do hotel: Booking.com (09/12/2026). Fotos: fotos/escolha.json.
"""
import json
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
exec((ROOT / "css.part.py").read_text())
CSS = CSS.replace("</style>", ".hgrid.one .hotel{max-width:760px}\n</style>")

FOTOS = json.loads((ROOT / "fotos" / "escolha.json").read_text()) if (ROOT / "fotos" / "escolha.json").exists() else {}
EMISSAO = "09/12/2026"
NOITES = 6
VALOR = 18250.00          # à vista
PARC_N, PARC_TOTAL = 4, 19860.00  # parcelado
PARC = PARC_TOTAL / PARC_N
assert PARC == 4965.00


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'
H = dict(fid="15410150", nome="Hotel Vall d'Isard Suites",
         loc="El Tarter, na estação de esqui Grandvalira · 4★ · nota 9,7",
         quarto="1 Slope Suite · para 2 pessoas · 34 m²",
         bom="Todos os quartos têm área de estar, cafeteira, frigobar e TV de tela plana. Sauna e banho turco, restaurante e "
             "serviço de quarto. Café da manhã à la carte.")


def galeria(fid):
    fotos = FOTOS.get(fid, {}).get("fotos", [])[:6]
    imgs = []
    for u in fotos:
        u, _, pos = u.partition("|")
        st = ' style="object-position:center top"' if pos == "top" else ""
        imgs.append(f'<img src="{esc(u)}" alt="Foto do hotel" loading="lazy" referrerpolicy="no-referrer"{st} onerror="this.style.display=\'none\'">')
    return f'<div class="hgal six">{"".join(imgs)}</div>' if imgs else ""


card = (f'        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span>{H["nome"]}<span class="loc2">{H["loc"]}</span></span></div>'
        f'<div class="hotel-price"><div class="v">{brl(VALOR)}</div><div class="u">{NOITES} noites · 2 adultos · à vista</div><div class="u">ou {PARC_N}x de {brl(PARC)}</div></div></div>{galeria(H["fid"])}'
        f'<div class="hotel-room"><b>{H["quarto"]}</b><div class="bom">{H["bom"]}</div></div>'
        f'<div class="tags"><span class="tg ok">Café da manhã</span><span class="tg ok">Taxa turística inclusa</span></div></div>')
CHIP = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
chips = "\n      ".join(CHIP.format(**c) for c in [
    dict(svg='<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>', n=str(NOITES), t="Noites"),
    dict(svg='<circle cx="9" cy="7" r="3"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5"/><circle cx="17" cy="8" r="2.5"/>', n="2", t="Adultos"),
    dict(svg='<path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/>', n="1", t="Suíte"),
    dict(svg='<path d="M3 20l6-10 4 6 3-4 5 8z"/>', n="1", t="Estação de esqui"),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Andorra · Vall d'Isard Suites — Rodrigo Barrozo · Lusa Travel</title>
<meta property="og:title" content="Andorra · Hotel Vall d'Isard Suites — Rodrigo Barrozo">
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
    <h1>ANDORRA <span class="amp">·</span> EL TARTER</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Rodrigo Barrozo</b> · 2 adultos — <b>30 de janeiro a 5 de fevereiro de 2027</b></p>
    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>Hotel Vall d'Isard Suites, em El Tarter, na estação de esqui Grandvalira · 6 noites · 1 Slope Suite para 2 adultos, com café da manhã e taxa turística inclusos</p>
        <p class="sm">Cotação emitida em <b>{EMISSAO}</b> · valor em <b>reais</b>, total da estada para 2 adultos</p>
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
    <p class="note" style="margin-top:16px">Valor em reais, <b>total das 6 noites para 2 adultos</b>, com café da manhã e taxa turística inclusos.</p>
    <div class="city-block">
      <div class="city-head"><h3>Andorra · El Tarter</h3><span class="dates">30 JAN – 05 FEV · 6 noites</span></div>
      <p class="note" style="margin:-6px 0 14px">El Tarter fica no vale de Andorra que leva às pistas de Grandvalira, a maior estação de esqui dos Pireneus, a cerca de 25 minutos de carro de Andorra-a-Velha.</p>
      <div class="hgrid one">
{card}
      </div>
    </div>
  </section>

  <section class="section sh">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valor total para 2 adultos. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
      <tr class="head-row"><td>Andorra · El Tarter · 30/01 a 05/02</td><td class="v">2 adultos</td></tr>
      <tr><td><b>{H["nome"]}</b><div class="rm">1 Slope Suite · café da manhã e taxa turística inclusos · {NOITES} noites</div></td><td class="v">{brl(VALOR)}</td></tr>
      <tr class="total-row"><td>Total da hospedagem · à vista</td><td class="v">{brl(VALOR)}</td></tr>
      <tr><td>Ou parcelado em {PARC_N}x de {brl(PARC)}</td><td class="v">{brl(PARC_TOTAL)}</td></tr>
    </table></div>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p><b>{brl(VALOR)} à vista</b></p>
        <p>ou <b>{brl(PARC_TOTAL)}</b> em <b>{PARC_N}x de {brl(PARC)}</b></p>
        <p class="sm">Valor confirmado na data do fechamento, de acordo com o câmbio do dia.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · valor em <b>reais (BRL)</b></p>
        <p class="sm">Total da estada para 1 suíte e 2 adultos. Sujeito a disponibilidade até a reserva.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Inclui</h4>
      <ul>
        <li>6 noites na Slope Suite, para 2 adultos</li>
        <li>Café da manhã</li>
        <li>Taxa turística de Andorra</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Aéreo, traslados, passeios e forfait (passe de esqui)</li>
        <li>Refeições além do café da manhã</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>Check-in das 16h30 às 23h; check-out até as 12h.</li>
        <li>O hotel pode pedir um depósito caução no cartão de crédito no check-in, devolvido após o check-out.</li>
        <li>As condições de cancelamento são informadas no momento da reserva.</li>
        <li>Barcelona → El Tarter: cerca de 3 horas de carro.</li>
        <li>Este documento não constitui confirmação ou reserva firme dos serviços descritos.</li>
      </ul>
    </div>
  </section>

  <footer class="footer">
    <img class="footlogo" src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'">
    <div class="contact">+55 41 99189-6076<br>Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR</div>
    <div class="fnote">*Nada reservado, apenas cotado.</div>
    <div class="credit">Fotos do hotel: Booking.com</div>
  </footer>
</div>
</body>
</html>
"""
(ROOT / "src").mkdir(exist_ok=True)
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()), len(FOTOS.get(H["fid"], {}).get("fotos", [])))
