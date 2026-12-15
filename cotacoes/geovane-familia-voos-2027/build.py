#!/usr/bin/env python3
"""Gera src/index.html — cotação só de voos · Geovane e família · São Paulo ⇄ Zurique · 11 a 22/01/2027.

Fonte: imagens com 4 opções de voo enviadas pela agência em 15/12/2026. Valores em BRL, total para os
3 passageiros (2 adultos + 1 criança). Ordem: da mais em conta para a mais cara.
"""
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
exec((ROOT / "css.part.py").read_text())
CSS = CSS.replace("</style>", (ROOT / "extra.part.css").read_text() + "</style>")

EMISSAO = "15/12/2026"
GRUPO = "2 adultos + 1 criança"
CAPA = dict(url="https://upload.wikimedia.org/wikipedia/commons/thumb/0/0c/PanoMontBlancHDR_edit_1.jpg/3840px-PanoMontBlancHDR_edit_1.jpg",
            alt="Os Alpes e o Mont Blanc vistos da Aiguille du Midi",
            credito="Foto da capa: Nicolas Sanchez (edição de Digon3), CC BY-SA 3.0, via Wikimedia Commons")


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


ARROW = '<svg width="34" height="12" viewBox="0 0 34 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M0 6h32M27 1l5 5-5 5"/></svg>'
AP = {"GRU": "São Paulo (Guarulhos)", "FCO": "Roma (Fiumicino)", "ZRH": "Zurique", "AMS": "Amsterdã (Schiphol)"}
EQ = {"339": "Airbus A330-900neo", "220": "Airbus A220", "32N": "Airbus A320neo", "77W": "Boeing 777-300ER", "73H": "Boeing 737-800"}
CIA = {"ITA Airways": "#0b3a8c", "Swiss": "#d52b1e", "KLM": "#00a1de"}
ITA, LX, KL = "ITA Airways", "Swiss", "KLM"
# trecho: (companhia, voo, de, para, saída, chegada, duração, equipamento, tarifa)
IDA_ITA = [(ITA, "AZ 675", "GRU", "FCO", "11 jan · 15:45", "12 jan · 07:05", "11h20", "339", "U"),
           (ITA, "AZ 572", "FCO", "ZRH", "12 jan · 08:30", "12 jan · 10:05", "1h35", "220", "U")]
VOOS = [
    dict(t="ITA Airways · via Roma", cias=[ITA], total=26677.50,
         ida=("conexão de 1h25 em Roma", "14h20"), volta=("conexão de 1h10 em Roma", "15h15"),
         ida_legs=IDA_ITA,
         volta_legs=[(ITA, "AZ 573", "ZRH", "FCO", "21 jan · 19:10", "21 jan · 20:40", "1h30", "32N", "T"),
                     (ITA, "AZ 674", "FCO", "GRU", "21 jan · 21:50", "22 jan · 06:25", "12h35", "339", "T")],
         chega="12/01 às 10:05", sai="21/01 às 19:10", pousa="22/01 às 06:25"),
    dict(t="KLM · via Amsterdã", cias=[KL], total=27904.69,
         ida=("conexão de 2h55 em Amsterdã", "15h46"), volta=("conexão de 2h20 em Amsterdã", "16h00"),
         ida_legs=[(KL, "KL 792", "GRU", "AMS", "11 jan · 20:59", "12 jan · 12:20", "11h21", "77W", "L"),
                   (KL, "KL 1923", "AMS", "ZRH", "12 jan · 15:15", "12 jan · 16:45", "1h30", "73H", "L")],
         volta_legs=[(KL, "KL 1916", "ZRH", "AMS", "21 jan · 06:50", "21 jan · 08:25", "1h35", "73H", "R"),
                     (KL, "KL 791", "AMS", "GRU", "21 jan · 10:45", "21 jan · 18:50", "12h05", "77W", "R")],
         chega="12/01 às 16:45", sai="21/01 às 06:50", pousa="21/01 às 18:50"),
    dict(t="ITA Airways na ida · Swiss na volta", cias=[ITA, LX], total=34250.97,
         ida=("conexão de 1h25 em Roma", "14h20"), volta=("voo direto", "12h05"),
         ida_legs=IDA_ITA,
         volta_legs=[(LX, "LX 92", "ZRH", "GRU", "21 jan · 22:35", "22 jan · 06:40", "12h05", "77W", "V")],
         chega="12/01 às 10:05", sai="21/01 às 22:35", pousa="22/01 às 06:40"),
    dict(t="Swiss · voos diretos", cias=[LX], total=44234.41,
         ida=("voo direto", "11h15"), volta=("voo direto", "12h05"),
         ida_legs=[(LX, "LX 93", "GRU", "ZRH", "11 jan · 19:25", "12 jan · 10:40", "11h15", "77W", "U")],
         volta_legs=[(LX, "LX 92", "ZRH", "GRU", "21 jan · 22:35", "22 jan · 06:40", "12h05", "77W", "V")],
         chega="12/01 às 10:40", sai="21/01 às 22:35", pousa="22/01 às 06:40"),
]
assert [v["total"] for v in VOOS] == sorted(v["total"] for v in VOOS)
MIN, MAX = VOOS[0]["total"], VOOS[-1]["total"]


def pill(c, big=False):
    return f'<span class="cia{" big" if big else ""}" style="background:{CIA[c]}">{c}</span>'


def leg(l):
    c, num, a, b, s, ch, d, eq, tf = l
    return (f'      <div class="leg"><div class="fl">{pill(c)}{num}<b>{a} → {b}</b>{AP[a]} → {AP[b]}<br>{d} · {EQ[eq]}</div>'
            f'<div class="rt"><div class="pt"><div class="code">{a}</div><div class="tm">{s}</div></div><div class="arrow">{ARROW}</div>'
            f'<div class="pt"><div class="code">{b}</div><div class="tm">{ch}</div></div></div>'
            f'<div class="cls"><span class="klass eco">Econômica</span><span class="fare">tarifa {tf}</span></div></div>')


def air(i, v):
    legs_i = "\n".join(leg(l) for l in v["ida_legs"])
    legs_v = "\n".join(leg(l) for l in v["volta_legs"])
    return f'''    <div class="air">
      <div class="air-head"><div class="dir">Opção {i} · {v["t"]}</div><div class="route">chega a Zurique {v["chega"]}</div></div>
      <div class="cias"><span class="k">Companhia</span>{"".join(pill(c, True) for c in v["cias"])}<span class="k" style="margin-left:14px">Classe</span><span class="klass eco big">Econômica</span><span style="margin-left:auto"><span class="tg ok">1 mala despachada por pessoa</span></span></div>
      <div class="cnx">IDA · segunda, 11 de janeiro · {v["ida"][0]} · {v["ida"][1]} no total</div>
{legs_i}
      <div class="cnx">VOLTA · quinta, 21 de janeiro · {v["volta"][0]} · {v["volta"][1]} no total</div>
{legs_v}
      <div class="air-foot"><span class="l">{GRUPO} · 1 mala despachada por pessoa</span><div class="a"><div class="t">{brl(v["total"])}</div><div class="p">total para os 3 passageiros</div></div></div>
    </div>'''


rows = "\n".join(
    f'      <tr><td><b>Opção {i} · {v["t"]}</b><div class="rm">Ida 11/01 · chega a Zurique {v["chega"]} · volta {v["sai"]}, pouso em São Paulo {v["pousa"]}</div></td>'
    f'<td>{v["ida"][1]} / {v["volta"][1]}</td><td class="v">{brl(v["total"])}</td></tr>'
    for i, v in enumerate(VOOS, 1))

CHIP = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
chips = "\n      ".join(CHIP.format(**c) for c in [
    dict(svg='<path d="M2 16l20-6-2-3-7 2-5-6-2 1 3 7-5 2-2-2-1 1z"/>', n=str(len(VOOS)), t="Opções de voo"),
    dict(svg='<circle cx="9" cy="7" r="3"/><circle cx="16" cy="8" r="2.5"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5M15 20c0-2 .8-3.4 2-4"/>', n="2+1", t="Adultos e criança"),
    dict(svg='<rect x="5" y="7" width="14" height="13" rx="2"/><path d="M9 7V4h6v3"/>', n="1", t="Mala por pessoa"),
    dict(svg='<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', n="", t="Classe econômica"),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · Voos Zurique — Geovane e Família</title>
<meta property="og:title" content="Voos São Paulo ⇄ Zurique — Geovane e família">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
{CSS}
</head>
<body>
<div class="page">
  <div class="brandbar"><img src="img/logo-green.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'"></div>

  <header class="hero">
    <div class="eyebrow">Cotação de voos</div>
    <h1>SÃO PAULO <span class="amp">⇄</span> ZURIQUE</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Geovane e família</b> · {GRUPO} — <b>ida em 11 e volta em 21 de janeiro de 2027</b></p>
    <div class="hero-img">
      <img src="{esc(CAPA["url"])}" alt="{esc(CAPA["alt"])}" referrerpolicy="no-referrer" onerror="this.style.display='none'">
    </div>
    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>4 opções de voo em classe econômica, todas com 1 mala despachada por pessoa: ITA Airways via Roma, KLM via Amsterdã, ITA Airways na ida com Swiss direto na volta e Swiss direto na ida e na volta</p>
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
    <p class="note" style="margin-top:16px">Quatro opções em classe econômica, com ida em 11/01 e volta em 21/01, do valor mais em conta para o mais alto. Horários locais de cada aeroporto. Valores totais para os <b>3 passageiros</b> ({GRUPO}), com <b>1 mala despachada por pessoa</b>. Aéreo em até <b>5x</b>. <b>Escolher 1 opção.</b></p>
{chr(10).join(air(i, v) for i, v in enumerate(VOOS, 1))}
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores em reais, totais para os 3 passageiros ({GRUPO}). Escolher 1 opção. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
      <tr class="head-row"><td>Opção</td><td>Duração ida / volta</td><td class="v">3 passageiros</td></tr>
      <tr class="sec-row"><td colspan="3">Aéreo <span>· escolher 1 · classe econômica · 1 mala por pessoa</span></td></tr>
{rows}
      <tr class="total-row"><td colspan="2">Total · aéreo</td><td class="v">{brl(MIN)} – {brl(MAX)[3:]}</td></tr>
    </table></div>
    <div class="flval"><span class="lbl">Aéreo · 3 passageiros</span><div class="amt"><div class="t">{brl(MIN)} a {brl(MAX)}</div><div class="p">conforme a opção escolhida</div></div></div>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>Aéreo em <b>até 5x</b></p>
        <p class="sm">Tarifas sujeitas à disponibilidade, confirmadas apenas na emissão.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b></p>
        <p class="sm">O aéreo é tarifado em reais pela companhia.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Inclui</h4>
      <ul>
        <li>Passagens aéreas São Paulo ⇄ Zurique em classe econômica, para 2 adultos e 1 criança, na opção escolhida</li>
        <li>1 mala despachada por pessoa e bagagem de mão, conforme a regra de cada companhia</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Hospedagem, traslados e passeios</li>
        <li>Marcação de assento, quando cobrada pela companhia</li>
        <li>Seguro viagem, obrigatório para entrar no espaço Schengen</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li><b>Horários da volta:</b> com a ITA a saída de Zurique é às 19:10, e com a Swiss às 22:35, em voo direto: dá para aproveitar o último dia. Com a KLM a saída é às 06:50, e é preciso estar no aeroporto de madrugada.</li>
        <li><b>Chegada:</b> nas opções com a ITA, a família chega a Zurique às 10:05 do dia 12; com a Swiss direta, às 10:40; com a KLM, às 16:45.</li>
        <li><b>Voo direto:</b> a opção 4 é a única sem conexão nos dois sentidos (11h15 na ida e 12h05 na volta), com saída de Guarulhos às 19:25.</li>
        <li>Este documento não constitui confirmação ou reserva firme dos serviços descritos. Os valores e a disponibilidade são confirmados apenas no pagamento.</li>
      </ul>
    </div>
  </section>

  <footer class="footer">
    <img class="footlogo" src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'">
    <div class="contact">+55 41 99189-6076<br>Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR</div>
    <div class="fnote">*Nada reservado, apenas cotado.</div>
    <div class="credit">{CAPA["credito"]}</div>
  </footer>
</div>
</body>
</html>
"""
(ROOT / "src").mkdir(exist_ok=True)
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()), MIN, MAX)
