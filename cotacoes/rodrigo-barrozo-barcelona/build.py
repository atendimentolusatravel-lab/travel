#!/usr/bin/env python3
"""Gera src/index.html — cotação Barcelona + transfer para Andorra · Rodrigo Barrozo · 2 adultos · 29/01 a 06/02/2027.

Fonte: tabelas enviadas pela agência em 22/12/2026 (BRL, totais por estada, 1 quarto, 2 adultos, com café da manhã):
- Barcelona 29–30/01: NH Collection Gran Hotel Calderón (Superior, cama queen) R$ 1.884 · Hotel Condes de Barcelona (Confort Atrium, cama queen) R$ 2.347
- Barcelona 05–06/02: NH Collection Gran Hotel Calderón R$ 1.884 · Hotel Condes de Barcelona R$ 3.388
- Transfer Barcelona – Andorra – Barcelona: ida 30/01 9:00, volta 05/02 9:00 · à vista R$ 5.107,00 · parcelado 5x R$ 5.590,00
Visual: o mesmo das cotações anteriores do Rodrigo (verde e dourado, sem foto de capa). Sem acréscimo sobre os valores.
"""
import json
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
exec((ROOT / "css.part.py").read_text())
CSS = CSS.replace("</style>", (ROOT / "extra.css").read_text() +
                  ".svc .dt .v{font-size:1.3rem;color:var(--green);display:block}.svc .dt .u{font-size:.7rem;color:var(--muted);font-weight:500;letter-spacing:.06em;text-transform:uppercase}\n"
                  ".tag-q{color:#8a6a1f!important;background:var(--gold-soft)!important;border-color:#e6d6ac!important}\n"
                  "@media(max-width:720px){.svc{grid-template-columns:1fr}.svc .dt{text-align:left}.dayrow{grid-template-columns:64px 1fr;gap:14px}}\n</style>")
FOTOS = json.loads((ROOT / "fotos.json").read_text())
EMISSAO = "22/12/2026"


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'
H = {
    "calderon": dict(fid="90359", nome="NH Collection Barcelona Gran Hotel Calderón", loc="Rambla de Catalunya, Eixample, a um quarteirão do Passeig de Gràcia · 5★",
                     quarto="1 quarto Superior, cama queen", valor=1884.00,
                     bom="Piscina na cobertura aberta o ano todo, com vista da cidade, academia e bar. A um quarteirão da Casa Batlló e a 10 minutos a pé do Bairro Gótico."),
    "condes": dict(fid="92782", nome="Hotel Condes de Barcelona", loc="Passeig de Gràcia, Eixample · 4★",
                   quarto="1 quarto Confort Atrium, cama queen", valor=2347.00,
                   bom="Em um edifício modernista do século XIX no Passeig de Gràcia, com piscina e bar no terraço da cobertura. A 200 m da estação Passeig de Gràcia, com trem direto para o aeroporto."),
}
H["calderon2"] = dict(H["calderon"], valor=1884.00)
H["condes2"] = dict(H["condes"], valor=3388.00)
CIDADES = [
    dict(nome="Barcelona", datas="29 – 30 JAN · 1 noite", sec="Barcelona · 29 a 30/01 · 1 noite", hoteis=["calderon", "condes"]),
    dict(nome="Barcelona", datas="05 – 06 FEV · 1 noite", sec="Barcelona · 05 a 06/02 · 1 noite", hoteis=["calderon2", "condes2"]),
]
for c in CIDADES:
    v = [H[k]["valor"] for k in c["hoteis"]]
    assert v == sorted(v), c["nome"]
TRF_VISTA, TRF_PARC, TRF_N = 5107.00, 5590.00, 5
HMIN = sum(min(H[k]["valor"] for k in c["hoteis"]) for c in CIDADES)
HMAX = sum(max(H[k]["valor"] for k in c["hoteis"]) for c in CIDADES)
MIN, MAX = round(HMIN + TRF_VISTA, 2), round(HMAX + TRF_VISTA, 2)
assert (HMIN, HMAX, MIN, MAX) == (3768.00, 5735.00, 8875.00, 10842.00), (HMIN, HMAX, MIN, MAX)


def galeria(fid):
    imgs = []
    for u in FOTOS.get(fid, {}).get("fotos", [])[:6]:
        u, _, pos = u.partition("|")
        st = ' style="object-position:center top"' if pos == "top" else ""
        imgs.append(f'<img src="{esc(u)}" alt="Foto do hotel" loading="lazy" referrerpolicy="no-referrer"{st} onerror="this.style.display=\'none\'">')
    return f'<div class="hgal six">{"".join(imgs)}</div>' if imgs else ""


def card(k):
    h = H[k]
    return (f'        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span>{h["nome"]}<span class="loc2">{h["loc"]}</span></span></div>'
            f'<div class="hotel-price"><div class="v">{brl(h["valor"])}</div><div class="u">1 noite · 2 adultos</div></div></div>{galeria(h["fid"])}'
            f'<div class="hotel-room"><b>{h["quarto"]}</b><div class="bom">{h["bom"]}</div></div><div class="tags"><span class="tg ok">Café da manhã</span></div></div>')


def bloco(c):
    cards = "\n".join(card(k) for k in c["hoteis"])
    return f'''    <div class="city-block">
      <div class="city-head"><h3>{c["nome"]}</h3><span class="dates">{c["datas"]}</span></div>
      <p class="note" style="margin:-6px 0 14px"><b>Escolher 1 opção.</b> Da mais em conta para a mais cara.</p>
      <div class="hgrid">
{cards}
      </div>
    </div>'''


blocos = "\n".join(bloco(c) for c in CIDADES)


def linha(k):
    h = H[k]
    return f'      <tr><td><b>{h["nome"]}</b><div class="rm">{h["quarto"]} · café da manhã · 1 noite</div></td><td class="v">{brl(h["valor"])}</td></tr>'


rows = "\n".join(sum(([f'      <tr class="sec-row"><td colspan="2">{c["sec"]} · escolher 1</td></tr>'] + [linha(k) for k in c["hoteis"]] for c in CIDADES), []))
CHIP = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
CAR = '<path d="M5 17h14v-5l-2-5H7l-2 5v5z"/><circle cx="8" cy="17" r="2"/><circle cx="16" cy="17" r="2"/>'
chips = "\n      ".join(CHIP.format(**c) for c in [
    dict(svg='<circle cx="9" cy="7" r="3"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5"/><circle cx="17" cy="8" r="2.5"/>', n="2", t="Adultos"),
    dict(svg='<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>', n="2", t="Noites em Barcelona"),
    dict(svg='<path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/>', n="2", t="Hotéis"),
    dict(svg=CAR, n="1", t="Transfer ida e volta"),
])
PARC = TRF_PARC / TRF_N
assert PARC == 1118.00


def dia(d, m, w, cidade, titulo, itens):
    lis = "".join(f"<li>{i}</li>" for i in itens)
    return (f'    <div class="dayrow"><div class="daynum"><div class="d">{d}</div><div class="m">{m}</div><div class="w">{w}</div></div>'
            f'<div class="daybody"><span class="city">{cidade}</span><h4>{titulo}</h4><ul>{lis}</ul></div></div>')


Q, S = '<span class="tag-q">cotado</span>', '<span class="tag-s">sugestão</span>'
roteiro = "\n".join([
    dia("29", "JAN", "sexta", "Barcelona", "Chegada a Barcelona", [f"Check-in no hotel escolhido, 1 noite com café da manhã {Q}", f"Fim de tarde no Passeig de Gràcia e na Casa Batlló, a poucos passos dos dois hotéis {S}"]),
    dia("30", "JAN", "sábado", "Barcelona → Andorra", "Estrada para os Pireneus", [f"Café da manhã e check-out {Q}", f"9:00 · transfer de Barcelona para Andorra, cerca de 3 horas de estrada {Q}"]),
    dia("05", "FEV", "sexta", "Andorra → Barcelona", "Volta para Barcelona", [f"9:00 · transfer de Andorra para Barcelona {Q}", f"Check-in no hotel escolhido, 1 noite com café da manhã {Q}", f"Tarde livre no Bairro Gótico ou no Born {S}"]),
    dia("06", "FEV", "sábado", "Barcelona", "Último dia", [f"Café da manhã e check-out {Q}"]),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · Barcelona &amp; transfer para Andorra — Rodrigo Barrozo</title>
<meta property="og:title" content="Barcelona &amp; transfer para Andorra — Rodrigo Barrozo">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
{CSS}
</head>
<body>
<div class="page">
  <div class="brandbar"><img src="img/logo-green.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'"></div>

  <header class="hero">
    <div class="eyebrow">Cotação de hospedagem e transfer</div>
    <h1>BARCELONA <span class="amp">&amp;</span> ANDORRA</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Rodrigo Barrozo</b> · 2 adultos — <b>29 de janeiro a 6 de fevereiro de 2027</b></p>
    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>Barcelona na chegada e na saída (1 noite cada), 2 opções de hotel, com café da manhã · transfer Barcelona → Andorra → Barcelona</p>
        <p class="sm">Cotação emitida em <b>{EMISSAO}</b> · valores em <b>reais</b>, totais para 2 adultos</p>
      </div>
      <div class="r"><div class="lbl">Contato</div><p>+55 41 99189-6076</p></div>
    </div>
    <div class="gloss">
      {chips}
    </div>
  </header>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Hospedagem</span>
    <h2>Onde ficar em Barcelona</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Valores em reais, <b>totais de cada estada para 2 adultos</b>, com café da manhã. Em cada estada, <b>escolher 1 opção</b>. Hotéis em <b>até 10x</b>.</p>
{blocos}
  </section>

  <section class="section">
    <span class="eyebrow">Transporte</span>
    <h2>Transfer Barcelona – Andorra</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Valor em reais para <b>2 adultos</b>, ida e volta. <b>À vista</b> ou em <b>até 5x</b>.</p>
    <div class="svc">
      <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">{CAR}</svg></div>
      <div><div class="t">Transfer Barcelona → Andorra → Barcelona</div>
        <div class="d"><ul class="incl">
          <li><b>Ida:</b> sábado, 30/01/2027, às 9:00 · Barcelona → Andorra</li>
          <li><b>Volta:</b> sexta-feira, 05/02/2027, às 9:00 · Andorra → Barcelona</li>
          <li>Cerca de 3 horas de estrada em cada sentido</li>
        </ul></div></div>
      <div class="dt"><span class="v">{brl(TRF_VISTA)}</span><span class="u">à vista · 2 adultos</span><br><span class="u">ou 5x de {brl(PARC)} ({brl(TRF_PARC)})</span></div>
    </div>
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Roteiro</span>
    <h2>Dia a dia</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px"><span class="tag-q" style="margin:0">cotado</span> faz parte desta cotação · <span class="tag-s" style="margin:0">sugestão</span> é ideia nossa, sem custo incluído.</p>
{roteiro}
  </section>

  <section class="section sh">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores totais para 2 adultos. Em cada estada, escolher 1 hotel. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
      <tr class="head-row"><td>Hospedagem e transfer</td><td class="v">2 adultos</td></tr>
{rows}
      <tr class="sec-row"><td colspan="2">Transfer · ida e volta</td></tr>
      <tr><td><b>Transfer Barcelona → Andorra → Barcelona</b><div class="rm">ida 30/01 às 9:00 · volta 05/02 às 9:00 · à vista (em 5x: {brl(TRF_PARC)})</div></td><td class="v">{brl(TRF_VISTA)}</td></tr>
      <tr class="total-row"><td>Total (transfer à vista)</td><td class="v">{brl(MIN)} – {brl(MAX)[3:]}</td></tr>
    </table></div>
    <p class="note">Como é calculado: 1 hotel por estada + o transfer à vista. A menor soma usa o NH Collection Calderón nas duas noites ({brl(HMIN)}) + transfer ({brl(TRF_VISTA)}) = {brl(MIN)}. A maior usa o Condes de Barcelona nas duas noites ({brl(HMAX)}) + transfer = {brl(MAX)}. Com o transfer em 5x, some {brl(TRF_PARC - TRF_VISTA)}.</p>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p><b>Hotéis:</b> em até <b>10x</b>.</p>
        <p><b>Transfer:</b> {brl(TRF_VISTA)} à vista ou <b>5x de {brl(PARC)}</b> ({brl(TRF_PARC)}).</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b></p>
        <p class="sm">Totais para 1 quarto e 2 adultos. Sujeitos a disponibilidade até a reserva.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Não inclui</h4>
      <ul>
        <li>Aéreo, hospedagem em Andorra (30/01 a 05/02), passeios e forfait (passe de esqui)</li>
        <li>Taxa turística de Barcelona, cobrada pelo hotel no check-in</li>
        <li>Refeições além do café da manhã</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>Os dois hotéis ficam no Eixample, perto do Passeig de Gràcia, e foram cotados nas duas estadas em Barcelona.</li>
        <li>No Condes de Barcelona, o valor da segunda estada (05 a 06/02) é maior que o da primeira.</li>
        <li>Check-in a partir das 15h; check-out até as 12h.</li>
        <li>Este documento não constitui confirmação ou reserva firme dos serviços descritos.</li>
      </ul>
    </div>
  </section>

  <footer class="footer">
    <img class="footlogo" src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'">
    <div class="contact">+55 41 99189-6076<br>Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR</div>
    <div class="fnote">*Nada reservado, apenas cotado.</div>
    <div class="credit">Fotos dos hotéis: Booking.com</div>
  </footer>
</div>
</body>
</html>
"""
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()))
