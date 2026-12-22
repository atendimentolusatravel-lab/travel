#!/usr/bin/env python3
"""Gera src/index.html — Munique · Laura Dalcanale · 5 pessoas (quarto duplo + quarto triplo) · 28 a 30/12/2026.

Fonte: tabela de hotéis enviada pela agência em 22/12/2026 (valores em BRL por quarto, estadia de 2 noites, sem café).
Viagem nova, só hospedagem (usuário, 22/12/2026). Arthotel é da Laura (confirmado; R$ 2.910 por quarto). AdvaStay acrescentado em 22/12/2026 (1.570 + 3.273); fotos sem café e sem cozinha, a pedido; a 3ª (quarto com terraço) e a 5ª (quarto com poltronas) foram enviadas pela agência.
Forma de pagamento: perguntada e não respondida — a página diz "a confirmar".
Fotos: Tripadvisor e Booking.com. Bayers: só 5 fotos disponíveis (sem banheiro e sem café). Arthotel: sem foto de banheiro.
"""
import os
import pathlib
from decimal import Decimal as D, ROUND_HALF_UP

ROOT = pathlib.Path(__file__).parent
IMG_COMMIT = os.environ.get("IMG_COMMIT", "")
IMG = (f"https://cdn.jsdelivr.net/gh/atendimentolusatravel-lab/travel@{IMG_COMMIT}/cotacoes/laura-dalcanale-munique/src/img/"
       if IMG_COMMIT else "img/")
PESSOAS = 5


def q(x):
    return D(x).quantize(D("0.01"), ROUND_HALF_UP)


def brl(x):
    return "R$ " + f"{q(x):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


# (chave, nome, classificação, endereço/local, nota, duplo, triplo, desc duplo, desc triplo, texto, n fotos)
HOTEIS = [
    ("euro", "Eurostars Grand Central", "4★", "Arnulfstraße 35 · Maxvorstadt", "Tripadvisor 4,2/5 (1.824 avaliações) · Booking 8,8",
     D("1732"), D("2769"),
     "Standard Double or Twin · 1 cama king", "Triple Room · 1 cama king + 1 cama de solteiro",
     "Hotel moderno a cerca de 800 m da estação central (Hauptbahnhof), com piscina coberta, sauna e academia. "
     "Bom ponto de partida para o centro histórico e para os trens que saem da estação.", 6),
    ("bayers", "Bayer's Boardinghouse &amp; Hotel", "4★ · apart-hotel", "Schwanthalerstraße 45 · Ludwigsvorstadt", "Tripadvisor 4,0/5 (89 avaliações) · Booking 8,1",
     D("2771"), D("2771"),
     "Standard One Bedroom Apartment · 1 cama king", "Standard Apartment · 1 cama queen + sofá-cama",
     "Apartamentos com cozinha completa, a cerca de 260 m da estação central e 10 minutos a pé da Marienplatz. "
     "Boa opção para a família ter mais espaço e preparar refeições.", 5),
    ("adva", "AdvaStay by KING's", "4★ · apart-hotel", "Dachauer Straße 12 · Maxvorstadt", "Tripadvisor 4,4/5 (234 avaliações) · Booking 8,5",
     D("1570"), D("3273"),
     "Comfort Double Room", "Superior Triple · 1 cama king + 1 cama de solteiro",
     "Apart-hotel a 150 m da estação central, com quartos de kitchenette (o uso da cozinha é cobrado à parte) e terraço na cobertura. "
     "O check-in é feito em totens de autoatendimento no lobby, sem recepção tradicional. Há uma obra em andamento perto do hotel.", 6),
    ("art", "Arthotel Munich", "3★ superior", "Paul-Heyse-Straße 10 · Ludwigsvorstadt", "Tripadvisor 4,2/5 (1.681 avaliações) · Booking 8,4",
     D("2910"), D("2910"),
     "Standard Quadruple Room · 2 camas de solteiro + 1 sofá-cama de casal",
     "Standard Triple Room · 2 camas de solteiro + 1 sofá-cama de casal",
     "Hotel decorado com arte pop, a 5 minutos a pé da estação central e do metrô. "
     "Quartos amplos, bar no térreo e lobby com grandes janelas em arco.", 6),
]
for h in HOTEIS:
    assert h[5] + h[6] == {"euro": D("4501"), "bayers": D("5542"), "art": D("5820"), "adva": D("4843")}[h[0]]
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
    key, nome, cls, loc, nota, du, tr, ddu, dtr, txt, nf = h
    fotos = "".join(f'<img src="{IMG}hotel/{key}/{i}.jpg" alt="{nome}" loading="lazy">' for i in range(1, nf + 1))
    return f"""    <div class="city-block">
      <span class="optlbl">Opção {n}</span>
      <div class="hgrid one">
        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span>{nome} <span style="color:var(--muted);font-weight:400;font-size:.82rem">· {cls} · {nota}</span></span></div><div class="hotel-price"><div class="v">{brl(du + tr)}</div><div class="u">2 quartos · 2 noites</div></div></div><div class="hgal">{fotos}</div>
          <div class="rooms">
            <div><span><b>Quarto duplo</b> · {ddu}</span><span class="v">{brl(du)}</span></div>
            <div><span><b>Quarto triplo</b> · {dtr}</span><span class="v">{brl(tr)}</span></div>
            <div><span>Sem café da manhã · {loc}</span><span>{brl(q((du + tr) / PESSOAS))} por pessoa</span></div>
          </div></div>
      </div>
      <p class="note">{txt}</p>
    </div>"""


cards = "\n".join(card(i, h) for i, h in enumerate(HOTEIS, 1))
linhas = "\n".join(
    f'      <tr><td><b>Opção {i} · {h[1]}</b><div class="rm">{h[2]} · {h[4].split(" (")[0]}</div></td><td>duplo {brl(h[5])} + triplo {brl(h[6])}</td>'
    f'<td class="v">{brl(h[5] + h[6])}<div class="rm">{brl(q((h[5] + h[6]) / PESSOAS))} por pessoa</div></td></tr>'
    for i, h in enumerate(HOTEIS, 1))
menor = HOTEIS[0][5] + HOTEIS[0][6]

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · Munique — Laura Dalcanale</title>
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
    <h1>MUNIQUE</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Laura Dalcanale</b> · 5 pessoas · 1 quarto duplo + 1 quarto triplo — <b>28 a 30 de dezembro de 2026</b></p>

    <div class="hero-img">
      <img src="{IMG}capa.jpg" alt="Marienplatz, Munique" onerror="this.style.display='none'">
      <div class="cap">
        <div class="k">Munique · Alemanha</div>
        <div class="t">4 opções de hotel perto da estação central</div>
      </div>
    </div>

    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>2 noites em Munique, com entrada em 28/12 e saída em 30/12/2026. Hospedagem sem café da manhã.</p>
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
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.8A9 9 0 1111.2 3"/><path d="M21 3v5h-5"/></svg></span><b>2</b>&nbsp;Noites</div>
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span><b>4</b>&nbsp;Opções</div>
    </div>
  </header>

  <section class="section sh">
    <span class="eyebrow">Onde vocês ficam</span>
    <h2>Hotéis</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Quatro opções, da mais em conta para a mais cara. Todas ficam a poucos minutos a pé da <b>estação central (Hauptbahnhof)</b>. Os valores são do <b>quarto duplo + quarto triplo</b>, pelas 2 noites, sem café da manhã.</p>
{cards}
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores em <b>BRL</b> para as <b>5 pessoas</b> (1 quarto duplo + 1 quarto triplo), 2 noites, sem café da manhã. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
      <tr class="head-row"><td>Opção</td><td>Quartos</td><td class="v">Total · 2 noites</td></tr>
{linhas}
    </table></div>
    <div class="flval"><span class="lbl">A partir de (5 pessoas)</span><div class="amt"><div class="t">{brl(menor)}</div><div class="p">{brl(q(menor / PESSOAS))} por pessoa · opção 1</div></div></div>
    <p class="note"><b>Como é calculado:</b> valor do quarto duplo + valor do quarto triplo, pelas 2 noites. O valor por pessoa é o total dividido por 5.</p>

    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>A confirmar com a LusaTravel.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Entrada 28/12/2026 · saída 30/12/2026</p>
        <p class="muted" style="margin-top:8px;font-size:.82rem">Valores finais conforme disponibilidade e câmbio na data da reserva.</p>
      </div>
    </div>

    <div class="obs">
      <h4>Inclui</h4>
      <ul>
        <li>2 noites de hospedagem no hotel escolhido, em 1 quarto duplo e 1 quarto triplo</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Café da manhã e demais refeições</li>
        <li>Aéreo, trem e traslados</li>
        <li>Taxas locais cobradas pelo hotel na estadia, se houver · despesas pessoais</li>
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
