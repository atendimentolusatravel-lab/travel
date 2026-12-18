#!/usr/bin/env python3
"""Gera src/index.html — Laura · Curitiba ⇄ Viena · 29/12/2026 a 21/01/2027. Folha simples, sem foto de capa.

Fonte: 1 imagem enviada pela agência em 18/12/2026 com 2 opções de voo Azul + Lufthansa (Executiva e Premium Economy).
Valores em BRL, como vieram na cotação. Nenhum fornecedor aparece na página.
"""
import pathlib

ROOT = pathlib.Path(__file__).parent
exec((ROOT / "css.part.py").read_text())
EXTRA = (ROOT / "extra.part.css").read_text() + (ROOT / "svc.part.css").read_text() + """
.klass.prem{color:#fff;background:var(--green);border:1px solid var(--green)}
"""
CSS = CSS.replace("</style>", EXTRA + "</style>")

EMISSAO = "18/12/2026"


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def parc(x, n):
    return f"{n}x de {brl(x / n)}"


ARROW = '<svg width="34" height="12" viewBox="0 0 34 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M0 6h32M27 1l5 5-5 5"/></svg>'
AP = {"CWB": "Curitiba", "GRU": "São Paulo (Guarulhos)", "FRA": "Frankfurt", "VIE": "Viena"}
EQ = {"295": "Embraer 195-E2", "74H": "Boeing 747-8", "E95": "Embraer 195", "320": "Airbus A320"}
CIA = {"AD": ("Azul", "#0d4da1"), "LH": ("Lufthansa", "#05164d")}
EXE, PE, ECO = ("prem", "Executiva"), ("prem", "Premium Economy"), ("eco", "Econômica")


def L(cia, num, a, b, s, c, d, eq, cls, tf):
    return dict(cia=cia, num=num, a=a, b=b, s=s, c=c, d=d, eq=eq, cls=cls, tf=tf)


OPS = [
    dict(t="Classe Executiva · 1 passagem", classe=EXE, total=32353.87, pax=1,
         ida=("terça, 29 de dezembro", "conexões em São Paulo (2h00) e Frankfurt (1h30)", "17h35"),
         volta=("quarta, 20 de janeiro", "conexões em Frankfurt (1h55) e São Paulo (2h05)", "18h45"),
         legs=[L("AD", "4972", "CWB", "GRU", "29 dez · 15:35", "29 dez · 16:45", "1h10", "295", EXE, "I"),
               L("LH", "507", "GRU", "FRA", "29 dez · 18:45", "30 dez · 10:15", "11h30", "74H", EXE, "D"),
               L("LH", "6410", "FRA", "VIE", "30 dez · 11:45", "30 dez · 13:10", "1h25", "E95", EXE, "D"),
               L("LH", "6429", "VIE", "FRA", "20 jan · 18:30", "20 jan · 20:00", "1h30", "320", EXE, "Z"),
               L("LH", "506", "FRA", "GRU", "20 jan · 21:55", "21 jan · 06:00", "12h05", "74H", EXE, "Z"),
               L("AD", "4748", "GRU", "CWB", "21 jan · 08:05", "21 jan · 09:15", "1h10", "295", EXE, "Z")]),
    dict(t="Premium Economy nos voos longos · 4 passagens", classe=PE, total=69341.36, pax=4,
         ida=("terça, 29 de dezembro", "conexões em São Paulo (2h00) e Frankfurt (1h30)", "17h35"),
         volta=("quarta, 20 de janeiro", "conexões em Frankfurt (1h55) e São Paulo (2h05)", "18h45"),
         legs=[L("AD", "4972", "CWB", "GRU", "29 dez · 15:35", "29 dez · 16:45", "1h10", "295", ECO, "U"),
               L("LH", "507", "GRU", "FRA", "29 dez · 18:45", "30 dez · 10:15", "11h30", "74H", PE, "E"),
               L("LH", "6410", "FRA", "VIE", "30 dez · 11:45", "30 dez · 13:10", "1h25", "E95", ECO, "Y"),
               L("LH", "6429", "VIE", "FRA", "20 jan · 18:30", "20 jan · 20:00", "1h30", "320", ECO, "Y"),
               L("LH", "506", "FRA", "GRU", "20 jan · 21:55", "21 jan · 06:00", "12h05", "74H", PE, "E"),
               L("AD", "4748", "GRU", "CWB", "21 jan · 08:05", "21 jan · 09:15", "1h10", "295", PE, "E")]),
]
assert [o["total"] for o in OPS] == sorted(o["total"] for o in OPS)


def leg(l):
    k, nome = l["cls"]
    cia, cor = CIA[l["cia"]]
    return (f'<div class="leg"><div class="fl"><span class="cia" style="background:{cor}">{cia}</span>{l["cia"]} {l["num"]}'
            f'<b>{l["a"]} → {l["b"]}</b>{AP[l["a"]]} → {AP[l["b"]]}<br>{l["d"]} · {EQ[l["eq"]]}</div>'
            f'<div class="rt"><div class="pt"><div class="code">{l["a"]}</div><div class="tm">{l["s"]}</div></div><div class="arrow">{ARROW}</div>'
            f'<div class="pt"><div class="code">{l["b"]}</div><div class="tm">{l["c"]}</div></div></div>'
            f'<div class="cls"><span class="klass {k}">{nome}</span><span class="fare">tarifa {l["tf"]}</span></div></div>')


def pax(o):
    return "1 passagem" if o["pax"] == 1 else f'{o["pax"]} passagens'


def tot(o):
    if o["pax"] == 1:
        return "total para 1 passageiro"
    return f'total para {o["pax"]} passageiros · {brl(o["total"] / o["pax"])} por pessoa'


def air(i, o):
    k, nome = o["classe"]
    lg = o["legs"]
    return f'''    <div class="air">
      <div class="air-head"><div class="dir">Opção {i} · {o["t"]}</div><div class="route">chega a Viena 30/12 às 13:10</div></div>
      <div class="cias"><span class="k">Companhias</span><span class="cia big" style="background:{CIA["LH"][1]}">Lufthansa</span><span class="cia big" style="background:{CIA["AD"][1]}">Azul</span><span class="k" style="margin-left:14px">Classe</span><span class="klass {k} big">{nome}</span><span style="margin-left:auto"><span class="tg ok">2 malas despachadas</span></span></div>
      <div class="cnx">IDA · {o["ida"][0]} · {o["ida"][1]} · {o["ida"][2]} no total</div>
      {leg(lg[0])}
      {leg(lg[1])}
      {leg(lg[2])}
      <div class="cnx">VOLTA · {o["volta"][0]} · {o["volta"][1]} · {o["volta"][2]} no total</div>
      {leg(lg[3])}
      {leg(lg[4])}
      {leg(lg[5])}
      <div class="air-foot"><span class="l">{pax(o)} · ida e volta · 2 malas despachadas e bagagem de mão por pessoa</span><div class="a"><div class="t">{brl(o["total"])}</div><div class="p">{tot(o)} · até {parc(o["total"], 5)}</div></div></div>
    </div>'''


aereo = "\n".join(air(i, o) for i, o in enumerate(OPS, 1))

MIN_T, MAX_T = OPS[0]["total"], OPS[-1]["total"]
R = ['      <tr class="head-row"><td>Opção</td><td>Detalhe</td><td class="v">Valor</td></tr>',
     '      <tr class="sec-row"><td colspan="3">Aéreo · Curitiba ⇄ Viena <span>· via São Paulo e Frankfurt · escolher 1</span></td></tr>']
for i, o in enumerate(OPS, 1):
    R.append(f'      <tr><td><b>Opção {i}</b> · {o["t"]}<div class="rm">Azul + Lufthansa · 2 malas despachadas por pessoa</div></td>'
             f'<td>{tot(o)}</td><td class="v">{brl(o["total"])}</td></tr>')
rows = "\n".join(R)

CHIP = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
chips = "\n      ".join(CHIP.format(**c) for c in [
    dict(svg='<path d="M2 16l20-6-2-3-7 2-5-6-2 1 3 7-5 2-2-2-1 1z"/>', n="2", t="Opções de voo"),
    dict(svg='<rect x="6" y="7" width="12" height="13" rx="2"/><path d="M9 7V4h6v3"/>', n="2", t="Malas despachadas"),
    dict(svg='<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>', n="21", t="Noites em Viena"),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · Viena — Laura</title>
<meta property="og:title" content="Curitiba ⇄ Viena — Laura">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
{CSS}
</head>
<body>
<div class="page">
  <div class="brandbar"><img src="img/logo-green.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'"></div>

  <header class="hero">
    <div class="eyebrow">Cotação de passagens aéreas</div>
    <h1>CURITIBA <span class="amp">&amp;</span> VIENA</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Laura</b> · 1 ou 4 passagens — <b>29 de dezembro de 2026 a 21 de janeiro de 2027</b></p>
    <div class="hero-info">
      <div>
        <div class="lbl">Voos</div>
        <p><b>Ida:</b> Curitiba → Viena, saída 29/12 às 15:35, chegada 30/12 às 13:10<br><b>Volta:</b> Viena → Curitiba, saída 20/01 às 18:30, chegada 21/01 às 09:15<br>Conexões em São Paulo e Frankfurt</p>
        <p class="sm">Cotação emitida em <b>{EMISSAO}</b> · valores em <b>reais</b></p>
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
    <p class="note" style="margin-top:16px">Mesmos voos nas duas opções. A Opção 1 é <b>1 passagem</b> em classe executiva; a Opção 2 são <b>4 passagens</b> em Premium Economy. Trechos Curitiba ⇄ São Paulo pela Azul e o restante pela Lufthansa, com o Boeing 747-8 entre São Paulo e Frankfurt. Horários locais de cada aeroporto. Aéreo em até <b>5x</b>. <b>Escolher 1 opção.</b></p>
{aereo}
    <p class="note" style="margin-top:14px">Na Opção 2, a Premium Economy vale para os voos longos (São Paulo ⇄ Frankfurt) e para o trecho São Paulo → Curitiba na volta; os voos Frankfurt ⇄ Viena e Curitiba → São Paulo na ida são em classe econômica. As duas opções incluem <b>2 malas despachadas por pessoa</b> e bagagem de mão.</p>
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores em reais, total de cada opção: Opção 1 para 1 passageiro e Opção 2 para 4 passageiros. Escolher 1 opção. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
{rows}
    </table></div>
    <div class="flval"><span class="lbl">Aéreo · Curitiba ⇄ Viena</span><div class="amt"><div class="t">{brl(MIN_T)} a {brl(MAX_T)}</div><div class="p">1 passagem em executiva ou 4 passagens em Premium Economy</div></div></div>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>Aéreo em <b>até 5x</b></p>
        <p class="sm">Os valores são confirmados na data do fechamento, sujeitos à disponibilidade.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b></p>
        <p class="sm">As tarifas aéreas podem mudar até a emissão.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Inclui</h4>
      <ul>
        <li>Passagens aéreas Curitiba ⇄ Viena, ida e volta, na opção escolhida (1 passagem na Opção 1, 4 passagens na Opção 2)</li>
        <li>2 malas despachadas e bagagem de mão por pessoa</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Hospedagem, traslados, passeios e seguro viagem</li>
        <li>Marcação de assento, quando cobrada à parte</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>Brasileiros não precisam de visto para a Áustria em viagens de turismo de até 90 dias. Passaporte com validade mínima de 3 meses após a saída do espaço Schengen. O seguro viagem com cobertura mínima de € 30.000 pode ser exigido na entrada. Confira também a autorização eletrônica ETIAS, prevista para começar a ser exigida a partir do fim de 2026.</li>
        <li>Este documento não constitui confirmação ou reserva firme dos serviços descritos. Os valores e a disponibilidade são confirmados apenas no pagamento.</li>
      </ul>
    </div>
  </section>

  <footer class="footer">
    <img class="footlogo" src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'">
    <div class="contact">+55 41 99189-6076<br>Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR</div>
    <div class="fnote">*Nada reservado, apenas cotado.</div>
  </footer>
</div>
</body>
</html>
"""
(ROOT / "src").mkdir(exist_ok=True)
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()), MIN_T, MAX_T)
