#!/usr/bin/env python3
"""Gera src/index.html — Atenas · Laura Dalcanale · 5 pessoas (quarto duplo + quarto triplo) · 30/12/2026 a 04/01/2027.

Fonte: tabela de hotéis enviada pela agência em 22/12/2026 (valores em BRL por quarto, estadia de 5 noites).
Só o Royal Olympic inclui café da manhã; os outros três são sem café.
Estrelas: classificação oficial grega (Booking "official"), exceto The Newel (estimada pelo Booking; o Tripadvisor indica 3).
Notas: Tripadvisor e Booking em 22/12/2026. ABOV ainda sem avaliações no Tripadvisor (listado como "ABOV Athens").
Forma de pagamento: não informada — a página diz "a confirmar".
Fotos: Tripadvisor e Booking.com. ABOV: só 5 fotos disponíveis (sem fachada e sem café; o hotel não serve café).
Royal Olympic: sem foto da fachada de rua (1ª é a piscina com o prédio); banheiro é de suíte.
"""
import os
import pathlib
from decimal import Decimal as D, ROUND_HALF_UP

ROOT = pathlib.Path(__file__).parent
IMG_COMMIT = os.environ.get("IMG_COMMIT", "")
IMG = (f"https://cdn.jsdelivr.net/gh/atendimentolusatravel-lab/travel@{IMG_COMMIT}/cotacoes/laura-dalcanale-atenas/src/img/"
       if IMG_COMMIT else "img/")
PESSOAS = 5


def q(x):
    return D(x).quantize(D("0.01"), ROUND_HALF_UP)


def brl(x):
    return "R$ " + f"{q(x):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


# (chave, nome, classificação, endereço/local, nota, duplo, triplo, desc duplo, desc triplo, texto, n fotos, café incluído)
HOTEIS = [
    ("abov", "ABOV Acropolis", "4★", "Fokionos 3 · Monastiraki", "Tripadvisor: ainda sem avaliações · Booking 8,4 (266 avaliações)",
     D("4578"), D("5265"),
     "Superior · 1 cama queen · vista para a cidade", "Junior Suite · 1 cama queen + sofá · vista para a cidade · terraço",
     "Hotel no centro histórico, a 5 minutos a pé da Praça Monastiraki, perto da Ágora Romana e da Rua Ermou. "
     "Quartos com varanda e terraço no prédio. Não serve café da manhã, mas a região tem muitas cafeterias. "
     "Ainda não tem avaliações no Tripadvisor; no Booking a nota é 8,4.", 5, False),
    ("newel", "The Newel Acropolis", "4★ · apart-hotel", "Leoforos Vouliagmenis 3 · perto do Templo de Zeus Olímpico", "Tripadvisor 3,4/5 (34 avaliações) · Booking 8,8 (1.336 avaliações)",
     D("5873"), D("9913"),
     "Suíte Clássica", "Deluxe Studio Suite · 1 cama queen + sofá · vista para a cidade",
     "Apart-hotel com suítes de cozinha compacta, perto do Templo de Zeus Olímpico e da estação de metrô Akropoli. "
     "Terraço na cobertura com vista para a Acrópole, jacuzzi, sauna e academia. Café da manhã servido no local, cobrado à parte. "
     "Fica numa avenida movimentada, e alguns hóspedes comentam o barulho da rua.", 6, False),
    ("eter", "Eternity Athens", "5★", "Mitropoleos 62 · Monastiraki", "Tripadvisor 4,2/5 (56 avaliações) · Booking 8,4 (632 avaliações)",
     D("6652"), D("9960"),
     "Superior Room · vista para a Acrópole ou para a cidade", "Family Room · 1 cama queen + 2 camas de solteiro",
     "Hotel boutique em Monastiraki, a 5 minutos a pé da praça e da Plaka. Restaurante, bar e espaço kids; "
     "alguns quartos têm vista para a Acrópole. Café da manhã servido no local, cobrado à parte. "
     "No check-in o hotel bloqueia 150 euros de caução no cartão, liberados após a saída.", 6, False),
    ("royal", "Royal Olympic Hotel", "5★", "Athanasiou Diakou 28-34 · em frente ao Templo de Zeus Olímpico", "Tripadvisor 3,8/5 (4.295 avaliações) · Booking 7,6 (2.621 avaliações)",
     D("6127"), D("9529"),
     "Executive Room · vista para a piscina", "De Luxe Room (3 pessoas) · vista para a cidade",
     "Hotel clássico em frente ao Templo de Zeus Olímpico, a 4 minutos a pé da Plaka e perto do Museu da Acrópole. "
     "Piscina ao ar livre (sazonal), academia e restaurante na cobertura com vista para a Acrópole. "
     "<b>Única opção com café da manhã incluído.</b> A decoração é tradicional, e parte dos hóspedes comenta que os quartos são mais antigos do que se espera de um 5 estrelas.", 6, True),
]
for h in HOTEIS:
    assert h[5] + h[6] == {"abov": D("9843"), "newel": D("15786"), "eter": D("16612"), "royal": D("15656")}[h[0]]
HOTEIS.sort(key=lambda h: h[5] + h[6])  # mais barato primeiro

CSS = (ROOT / "style.part.css").read_text() + """
.hero-img{height:360px}
.optlbl{display:inline-block;background:var(--green);color:#fff;font-size:.62rem;letter-spacing:.18em;text-transform:uppercase;font-weight:700;border-radius:999px;padding:4px 11px;margin-bottom:8px}
.rooms{margin-top:12px;padding-top:12px;border-top:1px solid var(--line);display:grid;gap:6px;font-size:.86rem;color:var(--muted)}
.rooms div{display:flex;justify-content:space-between;gap:14px}
.rooms b{color:var(--green-dark);font-weight:600}
.rooms .v{white-space:nowrap;font-weight:600;color:var(--ink)}
.hgrid.one{grid-template-columns:1fr}
@media(max-width:720px){.rooms div{flex-direction:column;gap:0}}
"""

BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'


def card(n, h):
    key, nome, cls, loc, nota, du, tr, ddu, dtr, txt, nf, cafe = h
    fotos = "".join(f'<img src="{IMG}hotel/{key}/{i}.jpg" alt="{nome}" loading="lazy">' for i in range(1, nf + 1))
    return f"""    <div class="city-block">
      <span class="optlbl">Opção {n}</span>
      <div class="hgrid one">
        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span>{nome} <span style="color:var(--muted);font-weight:400;font-size:.82rem">· {cls} · {nota}</span></span></div><div class="hotel-price"><div class="v">{brl(du + tr)}</div><div class="u">2 quartos · 5 noites</div></div></div><div class="hgal">{fotos}</div>
          <div class="rooms">
            <div><span><b>Quarto duplo</b> · {ddu}</span><span class="v">{brl(du)}</span></div>
            <div><span><b>Quarto triplo</b> · {dtr}</span><span class="v">{brl(tr)}</span></div>
            <div><span>{"Com café da manhã" if cafe else "Sem café da manhã"} · {loc}</span><span>{brl(q((du + tr) / PESSOAS))} por pessoa</span></div>
          </div></div>
      </div>
      <p class="note">{txt}</p>
    </div>"""


cards = "\n".join(card(i, h) for i, h in enumerate(HOTEIS, 1))
linhas = "\n".join(
    f'      <tr><td><b>Opção {i} · {h[1]}</b><div class="rm">{h[2]} · {h[4].split(" · Booking")[0].split(" (")[0]}</div></td><td>duplo {brl(h[5])} + triplo {brl(h[6])}</td>'
    f'<td class="v">{brl(h[5] + h[6])}<div class="rm">{brl(q((h[5] + h[6]) / PESSOAS))} por pessoa</div></td></tr>'
    for i, h in enumerate(HOTEIS, 1))
menor = HOTEIS[0][5] + HOTEIS[0][6]

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · Atenas — Laura Dalcanale</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body>
<div class="page">

  <div class="brandbar"><img class="brandlogo" src="img/logo-green.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'"></div>

  <header class="hero">
    <div class="eyebrow">Cotação de hospedagem</div>
    <h1>ATENAS</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Laura Dalcanale</b> · 5 pessoas · 1 quarto duplo + 1 quarto triplo — <b>30 de dezembro de 2026 a 4 de janeiro de 2027</b></p>

    <div class="hero-img">
      <img src="{IMG}capa.jpg" alt="Acrópole de Atenas" onerror="this.style.display='none'">
      <div class="cap">
        <div class="k">Atenas · Grécia</div>
        <div class="t">4 opções de hotel perto da Acrópole</div>
      </div>
    </div>

    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>5 noites em Atenas, com entrada em 30/12/2026 e saída em 04/01/2027. Réveillon em Atenas.</p>
        <p class="muted" style="margin-top:8px;font-size:.86rem">Cotação emitida em <b>22/12/2026</b> · valores em <b>BRL para as 5 pessoas</b></p>
      </div>
      <div class="r">
        <div class="lbl">Contato</div>
        <p>+55 41 99189-6076</p>
      </div>
    </div>

    <div class="gloss">
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="9" cy="7" r="3"/><circle cx="16" cy="8" r="2.5"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5M15 20c0-2 .8-3.4 2-4"/></svg></span><b>5</b>&nbsp;Pessoas</div>
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 18v-6a2 2 0 012-2h14a2 2 0 012 2v6M3 18h18M7 10V7h10v3"/></svg></span><b>2</b>&nbsp;Quartos</div>
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.8A9 9 0 1111.2 3"/><path d="M21 3v5h-5"/></svg></span><b>5</b>&nbsp;Noites</div>
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span><b>4</b>&nbsp;Opções</div>
    </div>
  </header>

  <section class="section sh">
    <span class="eyebrow">Onde vocês ficam</span>
    <h2>Hotéis</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Quatro opções, da mais em conta para a mais cara. Todas ficam no centro histórico, perto da <b>Acrópole</b> e da <b>Plaka</b>. Os valores são do <b>quarto duplo + quarto triplo</b>, pelas 5 noites. Só o Royal Olympic inclui café da manhã.</p>
{cards}
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores em <b>BRL</b> para as <b>5 pessoas</b> (1 quarto duplo + 1 quarto triplo), 5 noites. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
      <tr class="head-row"><td>Opção</td><td>Quartos</td><td class="v">Total · 5 noites</td></tr>
{linhas}
    </table></div>
    <div class="flval"><span class="lbl">A partir de (5 pessoas)</span><div class="amt"><div class="t">{brl(menor)}</div><div class="p">{brl(q(menor / PESSOAS))} por pessoa · opção 1</div></div></div>
    <p class="note"><b>Como é calculado:</b> valor do quarto duplo + valor do quarto triplo, pelas 5 noites. O valor por pessoa é o total dividido por 5.</p>

    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>A confirmar com a LusaTravel.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Entrada 30/12/2026 · saída 04/01/2027</p>
        <p class="muted" style="margin-top:8px;font-size:.82rem">Valores finais conforme disponibilidade e câmbio na data da reserva.</p>
      </div>
    </div>

    <div class="obs">
      <h4>Inclui</h4>
      <ul>
        <li>5 noites de hospedagem no hotel escolhido, em 1 quarto duplo e 1 quarto triplo</li>
        <li>Café da manhã somente no Royal Olympic Hotel</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Café da manhã nos hotéis ABOV, The Newel e Eternity · demais refeições</li>
        <li>Aéreo e traslados</li>
        <li>Taxa de resiliência climática da Grécia, cobrada pelo hotel por quarto e por noite e paga no check-in · despesas pessoais</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>No hotel, normalmente é pedido documento com foto e cartão de crédito no check-in.</li>
        <li>Este documento não constitui confirmação ou reserva firme. Valores sujeitos a disponibilidade no momento da reserva.</li>
      </ul>
    </div>
  </section>

  <footer class="footer">
    <img class="footlogo" src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'">
    <div class="contact">
      +55 41 99189-6076<br>
      Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR
    </div>
    <div class="fnote">*Nada reservado, apenas cotado.</div>
  </footer>

</div>
</body>
</html>
"""
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()), "IMG", IMG)
