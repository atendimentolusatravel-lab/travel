#!/usr/bin/env python3
"""Gera src/index.html — Tarter Mountain Suites (El Tarter, Andorra) · Rodrigo Barrozo · 2 adultos · 30/01 a 05/02/2027 (6 noites).

Fonte: tabela enviada pela agência em 16/12/2026, com 2 categorias de apartamento sem café da manhã, tarifa parcialmente
reembolsável, valores em reais para a estada: R$ 18.044 (vista da montanha e balcão) e R$ 20.858 (superior com lareira).
Antes (primeira tabela do mesmo dia): R$ 20.242 e R$ 21.157.
Mesmo visual da cotação do Vall d'Isard (verde e dourado, sem foto de capa).
Informações do hotel: Booking.com (16/12/2026). Fotos: fotos.json (galeria da Booking, escolhidas a olho).
"""
import json
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
exec((ROOT / "css.part.py").read_text())
CSS = CSS.replace("</style>", ".hgrid.one .hotel{max-width:760px}\n.hotel+.hotel{margin-top:22px}\n.res{display:flex;gap:8px;align-items:flex-start;margin-top:10px;padding:9px 12px;background:var(--cream);border-left:3px solid var(--gold);border-radius:6px;font-size:.84rem;color:var(--ink);line-height:1.5}\n.res svg{flex:0 0 16px;width:16px;height:16px;margin-top:2px;color:var(--gold)}\n.res b{color:var(--green-dark)}\n.opt{display:inline-block;font-size:.62rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:var(--gold);margin-bottom:4px}\n</style>")

FOTOS = json.loads((ROOT / "fotos.json").read_text())
EMISSAO = "16/12/2026"
NOITES = 6
PARC_N = 10
OPCOES = [
    dict(fid="vista", valor=18044.00, nome="Apartamento com vista da montanha e balcão",
         quarto="1 quarto com cama de casal grande · sala de estar · cozinha equipada · balcão com vista da montanha",
         res="Residência Sant Jaume de Ransol: vista da montanha, a cerca de 5 minutos de carro das pistas.",
         tags=[("no", "Sem café da manhã"), ("no", "Parcialmente reembolsável"), ("ok", "Balcão"), ("ok", "Cozinha equipada")]),
    dict(fid="lareira", valor=20858.00, nome="Apartamento superior com lareira",
         quarto="1 quarto com cama de casal grande · sala de estar com lareira · cozinha equipada",
         res="Residência Sant Pere del Tarter: apartamentos com lareira, a cerca de 5 minutos a pé da estação de esqui.",
         tags=[("no", "Sem café da manhã"), ("no", "Parcialmente reembolsável"), ("ok", "Lareira"), ("ok", "Cozinha equipada")]),
]
assert [o["valor"] for o in OPCOES] == sorted(o["valor"] for o in OPCOES)  # mais barata primeiro
HOTEL = "Tarter Mountain Suites"
LOC = "El Tarter, na estação de esqui Grandvalira · 4★ · nota 8,5 na Booking"
BOM = ("Apartamentos com sala de estar, TV de tela plana e cozinha completa (geladeira, lava-louça, forno, micro-ondas, "
       "cooktop, cafeteira e chaleira). Wi-Fi grátis e estacionamento privativo no local.")


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


PIN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>'
BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'


def galeria(fid):
    imgs = [f'<img src="{esc(u)}" alt="Foto do apartamento" loading="lazy" referrerpolicy="no-referrer" onerror="this.style.display=\'none\'">'
            for u in FOTOS[fid]["fotos"][:6]]
    return f'<div class="hgal six">{"".join(imgs)}</div>'


cards = []
for n, o in enumerate(OPCOES, 1):
    tags = "".join(f'<span class="tg {c}">{t}</span>' for c, t in o["tags"])
    cards.append(
        f'        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span><span class="opt">Opção {n}</span><br>{HOTEL}<span class="loc2">{o["nome"]}</span></span></div>'
        f'<div class="hotel-price"><div class="v">{brl(o["valor"])}</div><div class="u">{NOITES} noites · 2 adultos</div><div class="u">ou {PARC_N}x de {brl(o["valor"] / PARC_N)}</div></div></div>{galeria(o["fid"])}'
        f'<div class="hotel-room"><b>{o["quarto"]}</b><div class="res">{PIN}<span><b>Localização.</b> {o["res"]}</span></div><div class="bom">{BOM}</div></div>'
        f'<div class="tags">{tags}</div></div>')
cards = "\n".join(cards)

CHIP = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
chips = "\n      ".join(CHIP.format(**c) for c in [
    dict(svg='<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>', n=str(NOITES), t="Noites"),
    dict(svg='<circle cx="9" cy="7" r="3"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5"/><circle cx="17" cy="8" r="2.5"/>', n="2", t="Adultos"),
    dict(svg='<path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/>', n="2", t="Opções de apartamento"),
    dict(svg='<path d="M3 20l6-10 4 6 3-4 5 8z"/>', n="1", t="Estação de esqui"),
])
linhas = "\n".join(
    f'      <tr><td><b>Opção {n} · {o["nome"]}</b><div class="rm">{HOTEL} · sem café da manhã · parcialmente reembolsável · {NOITES} noites</div></td><td class="v">{brl(o["valor"])}</td></tr>'
    for n, o in enumerate(OPCOES, 1))
faixa = f'{brl(OPCOES[0]["valor"])} a {brl(OPCOES[-1]["valor"])}'

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Andorra · Tarter Mountain Suites — Rodrigo Barrozo · Lusa Travel</title>
<meta property="og:title" content="Andorra · Tarter Mountain Suites — Rodrigo Barrozo">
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
        <p>Tarter Mountain Suites, apartamentos em El Tarter, na estação de esqui Grandvalira · 6 noites · 2 opções de apartamento com um quarto para 2 adultos, sem café da manhã</p>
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
    <h2>Onde ficar</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Valores em reais, <b>total das 6 noites para 2 adultos</b>, sem café da manhã. Hospedagem em até {PARC_N}x.</p>
    <div class="city-block">
      <div class="city-head"><h3>Andorra · El Tarter</h3><span class="dates">30 JAN – 05 FEV · 6 noites</span></div>
      <p class="note" style="margin:-6px 0 14px">El Tarter fica no vale de Andorra que leva às pistas de Grandvalira, a maior estação de esqui dos Pireneus, a cerca de 25 minutos de carro de Andorra-a-Velha. Os apartamentos têm cozinha completa, então o café da manhã pode ser preparado em casa.</p>
      <div class="hgrid one">
{cards}
      </div>
    </div>
  </section>

  <section class="section sh">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores totais para 2 adultos. Escolha uma das opções. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
      <tr class="head-row"><td>Andorra · El Tarter · 30/01 a 05/02</td><td class="v">2 adultos</td></tr>
{linhas}
      <tr class="total-row"><td>Total da hospedagem</td><td class="v">{faixa}</td></tr>
    </table></div>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>Opção 1: <b>{brl(OPCOES[0]["valor"])}</b> ou <b>{PARC_N}x de {brl(OPCOES[0]["valor"] / PARC_N)}</b></p>
        <p>Opção 2: <b>{brl(OPCOES[1]["valor"])}</b> ou <b>{PARC_N}x de {brl(OPCOES[1]["valor"] / PARC_N)}</b></p>
        <p class="sm">Valor confirmado na data do fechamento, de acordo com o câmbio do dia.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b></p>
        <p class="sm">Total da estada para 1 apartamento e 2 adultos. Sujeito a disponibilidade até a reserva.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Inclui</h4>
      <ul>
        <li>6 noites no apartamento escolhido, para 2 adultos</li>
        <li>Wi-Fi e estacionamento privativo no local</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Café da manhã e refeições</li>
        <li>Aéreo, traslados, passeios e forfait (passe de esqui)</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>Check-in das 16h às 20h; check-out até as 11h. É preciso avisar o hotel do horário previsto de chegada.</li>
        <li>No check-in o hotel pede documento com foto e cartão de crédito, e faz uma caução de € 150, devolvida em até 14 dias após o check-out.</li>
        <li>Andorra cobra taxa turística de cerca de € 2 por pessoa por noite, que pode ser cobrada no hotel.</li>
        <li>O hotel tem duas residências, indicadas em cada opção. A residência é confirmada na reserva.</li>
        <li>Tarifa parcialmente reembolsável: em caso de cancelamento, parte do valor não é devolvida. As condições exatas são informadas no momento da reserva.</li>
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
print("ok", len(html.encode()))
