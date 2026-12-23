#!/usr/bin/env python3
"""Gera src/index.html — seguro viagem Europa · Geovane e família (2 adultos + 1 criança) · viagem de 11 a 22/01/2027.

Fonte: PDF de cotação da seguradora com 3 planos (Plano 60, Plano 150, Plano 250), emitido em 23/12/2026,
dólar R$ 5,66, 3 passageiros (29, 28 e 8 anos). O PDF não fica no repositório (público) e a seguradora não aparece na página.
ATENÇÃO: o PDF saiu com o período 23/12/2026 a 02/01/2027 (11 dias). A viagem é de 11 a 22/01/2027 (12 dias).
Por isso os valores aparecem como "a reconfirmar para 12 dias" até chegar a recotação.
Valores = os do PDF, sem margem. Coberturas copiadas do PDF (limites para a Europa, em euros).
Pagamento: a confirmar (não informado).
"""
import pathlib

ROOT = pathlib.Path(__file__).parent
exec((ROOT / "css.part.py").read_text())

EMISSAO = "23/12/2026"
CAMBIO = "US$ 1 = R$ 5,66 · 23/12/2026"
PAX = 3


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


P = {
    "p150": dict(nome="Plano 150", usd="US$ 256,52", total=1451.90, media=483.96, medico="€ 150.000",
                 bom="Despesas médicas de € 150 mil, cancelamento de € 2 mil e proteção de mala, bolsa e compras. "
                     "Custa menos que o Plano 60 e cobre mais em todas as linhas."),
    "p250": dict(nome="Plano 250", usd="US$ 273,64", total=1548.80, media=516.27, medico="€ 250.000",
                 bom="A maior cobertura médica (€ 250 mil), regresso sanitário de € 100 mil e traslado médico de € 10 mil. "
                     "Único com danos à mala."),
    "p60": dict(nome="Plano 60", usd="US$ 275,34", total=1558.42, media=519.48, medico="€ 60.000",
                bom="Cobertura básica: despesas médicas de € 60 mil e cancelamento de € 500. "
                    "Não tem proteção de mala, bolsa, compras e pet."),
}
ORD = ["p150", "p250", "p60"]  # do mais em conta para o mais caro
assert [P[k]["total"] for k in ORD] == sorted(P[k]["total"] for k in ORD)
for k, usd in (("p60", 275.34), ("p250", 273.64), ("p150", 256.52)):
    assert round(usd * 5.66, 2) == P[k]["total"], k
    assert abs(P[k]["total"] / PAX - P[k]["media"]) < 0.01, k
MIN, MAX = P[ORD[0]]["total"], P[ORD[-1]]["total"]

INC = "incluído"
NO = "—"
# (cobertura, Plano 150, Plano 250, Plano 60)
COB = [
    ("Saúde", [
        ("Despesas médicas e hospitalares (inclui Covid-19)", "€ 150.000", "€ 250.000", "€ 60.000"),
        ("Despesas médicas por Covid-19", "€ 30.000", "€ 30.000", "€ 30.000"),
        ("Despesas odontológicas", "€ 700", "€ 700", "€ 500"),
        ("Medicamentos", "€ 1.000", "€ 1.000", "€ 1.000"),
        ("Traslado médico", "€ 5.000", "€ 10.000", "€ 3.000"),
        ("Regresso sanitário", "€ 60.000", "€ 100.000", "€ 40.000"),
        ("Prorrogação de estadia", "€ 1.100", "€ 1.100", "€ 900"),
        ("Hospedagem de acompanhante", "€ 500", "€ 500", "€ 400"),
        ("Retorno de acompanhante", "€ 1.200", "€ 1.200", "€ 1.000"),
        ("Regresso de menores e maiores", "€ 1.200", "€ 1.200", "€ 1.000"),
        ("Traslado de corpo", "€ 30.000", "€ 30.000", "€ 30.000"),
    ]),
    ("Cancelamento e interrupção", [
        ("Cancelamento de viagem por múltiplos motivos", "€ 2.000", "€ 2.000", "€ 500"),
        ("Interrupção de viagem por múltiplos motivos", "€ 500", "€ 500", "€ 500"),
        ("Retorno do segurado", "€ 1.200", "€ 1.200", "€ 1.000"),
    ]),
    ("Bagagem, voo e compras", [
        ("Extravio de bagagem (€ 80 por kg)", "€ 1.200", "€ 1.200", "€ 1.200"),
        ("Atraso de bagagem (mais de 8 horas)", "€ 200", "€ 200", "€ 200"),
        ("Atraso de embarque", "€ 100", "€ 100", "€ 100"),
        ("Danos à mala", NO, "€ 50", NO),
        ("Mala, bolsa e mochila protegida (franquia de 20%)", "€ 500", "€ 500", NO),
        ("Compra protegida (franquia de 15%)", "€ 500", "€ 500", NO),
        ("Despesas com pet", "€ 200", "€ 200", NO),
    ]),
    ("Jurídico e acidentes", [
        ("Despesas jurídicas em viagem", "€ 4.000", "€ 4.000", "€ 4.000"),
        ("Fiança e despesas legais", "€ 4.000", "€ 4.000", "€ 4.000"),
        ("Morte acidental (até 85 anos)", "€ 30.000", "€ 30.000", "€ 20.000"),
        ("Invalidez permanente por acidente (até 85 anos)", "€ 20.000", "€ 20.000", "€ 20.000"),
    ]),
    ("Assistência 24 horas", [
        ("Assistência médica", INC, INC, INC),
        ("Assistência em roubo, furto ou extravio de documentos", INC, INC, INC),
        ("Localização de bagagens", INC, INC, INC),
        ("Assistência legal por acidente", INC, INC, INC),
        ("Traslado de um familiar", INC, INC, INC),
        ("Retorno antecipado por sinistro grave na residência", INC, INC, INC),
    ]),
    ("Condições", [
        ("Validade", "Internacional, exceto EUA", "Internacional, exceto EUA", "Internacional, exceto EUA"),
        ("Idade máxima do titular", "100 anos", "85 anos", "100 anos"),
    ]),
]
assert sum(len(r) for _, r in COB) == 33

WARN = ("<b>Valores a reconfirmar.</b> A cotação da seguradora saiu para 11 dias (23/12/2026 a 02/01/2027). "
        "A viagem de vocês é de <b>11 a 22/01/2027, 12 dias</b>: os valores abaixo são de referência e serão "
        "reconfirmados para as datas certas antes da emissão.")


def card(k):
    p = P[k]
    return f'''        <div class="plan">
          <h3>{p["nome"]}</h3>
          <div class="med"><span>Despesas médicas</span><b>{p["medico"]}</b></div>
          <div class="pv">{brl(p["total"])}</div>
          <div class="pu">3 viajantes · {p["usd"]} · a reconfirmar</div>
          <div class="split"><div><span>Média por pessoa</span><b>{brl(p["media"])}</b></div></div>
          <p class="bom">{p["bom"]}</p>
        </div>'''


cards = "\n".join(card(k) for k in ORD)


def cel(v):
    if v == INC:
        return '<td class="c ok">✓ incluído</td>'
    if v == NO:
        return '<td class="c no">não incluído</td>'
    return f'<td class="c">{v}</td>'


linhas = []
for grupo, rows in COB:
    linhas.append(f'      <tr class="grp"><td colspan="4">{grupo}</td></tr>')
    for lbl, a, b, c in rows:
        dif = len({a, b, c}) > 1
        linhas.append(f'      <tr{" class=dif" if dif else ""}><td>{lbl}</td>{cel(a)}{cel(b)}{cel(c)}</tr>')
linhas = "\n".join(linhas)

resumo = "\n".join(
    f'      <tr><td><b>{P[k]["nome"]}</b><div class="rm">despesas médicas {P[k]["medico"]} · {P[k]["usd"]}</div></td>'
    f'<td class="v2">{brl(P[k]["media"])}</td><td class="v2"><b>{brl(P[k]["total"])}</b></td></tr>'
    for k in ORD)

CSS = CSS.replace("</style>", """.plans{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:22px}
.plan{position:relative;background:#fff;border:1px solid var(--line);border-radius:14px;padding:22px 20px 20px;box-shadow:var(--shadow);display:flex;flex-direction:column}
.plan h3{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.7rem;font-weight:700;color:var(--green-dark);margin:0 0 8px;line-height:1.1}
.med{display:flex;justify-content:space-between;align-items:baseline;gap:8px;padding:9px 12px;border-radius:10px;background:var(--sage);font-size:.8rem}
.med b{font-size:1rem;color:var(--green-dark);white-space:nowrap}
.pv{font-size:1.6rem;font-weight:700;color:var(--green);margin-top:14px;line-height:1.1}
.pu{font-size:.7rem;color:var(--muted);letter-spacing:.06em;text-transform:uppercase;margin-top:4px}
.split{margin-top:12px;border-top:1px solid var(--line);padding-top:8px;font-size:.8rem}
.split div{display:flex;justify-content:space-between;gap:8px;padding:3px 0}.split b{white-space:nowrap;color:var(--green-dark)}
.plan .bom{margin-top:10px;font-size:.84rem;line-height:1.55}
.cmp{min-width:640px}.cmp th{font-size:.72rem;letter-spacing:.06em;text-transform:uppercase;text-align:right;padding:12px 14px;background:var(--green);color:#fff;font-weight:600}.cmp th:first-child{text-align:left}
.cmp td{padding:9px 14px;font-size:.84rem}.cmp td.c{text-align:right;white-space:nowrap}.cmp td.ok{color:var(--green-soft)}.cmp td.no{color:#8a2d12}
.cmp tr.grp td{background:#efeee7;font-weight:700;font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;color:var(--green-dark);padding:10px 14px}
.cmp tr.dif td{background:#fbfaf3}.cmp tr.dif td:first-child{font-weight:600}
.tbl3 td.v2{text-align:right;white-space:nowrap}
.warn{margin-top:18px;background:#fbf3e6;border:1px solid #e9d7b3;border-left:4px solid #b8892b;border-radius:10px;padding:13px 16px;font-size:.86rem;line-height:1.55;color:#5c4812}
@media(max-width:900px){.plans{grid-template-columns:1fr}}
@media(max-width:600px){.cmp td.c{white-space:normal}}
</style>""")

CHIP = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
chips = "\n      ".join(CHIP.format(**c) for c in [
    dict(svg='<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>', n="12", t="Dias"),
    dict(svg='<circle cx="9" cy="7" r="3"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5"/><circle cx="17" cy="8" r="2.5"/>', n="3", t="Viajantes"),
    dict(svg='<path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/>', n="3", t="Planos"),
    dict(svg='<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 010 18M12 3a14 14 0 000 18"/>', n="", t="Europa"),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Seguro viagem — Geovane e família · Lusa Travel</title>
<meta property="og:title" content="Seguro viagem Europa — Geovane e família">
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
    <h1>SEGURO VIAGEM <span class="amp">·</span> EUROPA</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Geovane e família</b> · 2 adultos e 1 criança — <b>11 a 22 de janeiro de 2027</b></p>
    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>Seguro viagem para Genebra, Courchevel e Chamonix · 3 planos para comparar · coberturas válidas na Europa e no resto do mundo, exceto EUA</p>
        <p class="sm">Cotação emitida em <b>{EMISSAO}</b> · Dólar: <b>{CAMBIO}</b> · valores totais para os 3 viajantes</p>
      </div>
      <div class="r"><div class="lbl">Contato</div><p>+55 41 99189-6076<br>Curitiba - PR</p></div>
    </div>
    <div class="gloss">
      {chips}
    </div>
  </header>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Planos</span>
    <h2>Escolha o seu seguro</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Valores em reais, <b>total para os 3 viajantes</b> (2 adultos e 1 criança de 8 anos). <b>Escolher 1 plano.</b> Do mais em conta para o mais caro.</p>
    <div class="warn">{WARN}</div>
    <div class="plans">
{cards}
    </div>
  </section>

  <section class="section sh">
    <span class="eyebrow">Coberturas</span>
    <h2>Compare os planos</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Limites para a Europa, em euros, como na cotação da seguradora (no resto do mundo os mesmos valores valem em dólares). As linhas em destaque são as que mudam de um plano para outro.</p>
    <div class="tbl-wrap"><table class="cmp">
      <tr><th>Cobertura</th><th>Plano 150</th><th>Plano 250</th><th>Plano 60</th></tr>
{linhas}
    </table></div>
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores totais para 3 viajantes. Escolher 1 plano. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table class="tbl3">
      <tr class="head-row"><td>Seguro viagem Europa · 11 a 22/01/2027 · escolher 1</td><td class="v2">Média por pessoa</td><td class="v2">Total · 3 viajantes</td></tr>
{resumo}
      <tr class="total-row"><td>Total · seguro viagem</td><td></td><td class="v2">{brl(MIN)} – {brl(MAX)[3:]}</td></tr>
    </table></div>
    <div class="flval"><span class="lbl">Seguro viagem · 3 viajantes · a reconfirmar para 12 dias</span><div class="amt"><div class="t">{brl(MIN)} a {brl(MAX)}</div><div class="p">conforme o plano escolhido</div></div></div>
    <p class="note" style="margin-top:12px"><b>Como é calculado:</b> valor do plano em dólares × {CAMBIO.split(' · ')[0].replace('US$ 1 = ', '')} (dólar da cotação) = total em reais para os 3 viajantes. A média por pessoa é o total dividido por 3.</p>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>Forma de pagamento a confirmar</p>
        <p class="sm">Valor em reais pelo dólar da cotação. O valor final é confirmado na emissão, pelo câmbio do dia.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · Dólar: {CAMBIO}</p>
        <p class="sm">Viagem de 11 a 22/01/2027 (12 dias), 3 viajantes: 2 adultos e 1 criança de 8 anos.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Bom saber</h4>
      <ul>
        <li>O seguro vale da saída do Brasil até a volta. Leve a apólice no celular: ela pode ser pedida na imigração.</li>
        <li><b>Plano 150 x Plano 60:</b> o Plano 150 custa {brl(P["p60"]["total"] - P["p150"]["total"])} a menos para os três e cobre mais em todas as linhas.</li>
        <li><b>Plano 150 x Plano 250:</b> o Plano 250 custa {brl(P["p250"]["total"] - P["p150"]["total"])} a mais para os três e sobe a cobertura médica para € 250 mil, o regresso sanitário para € 100 mil e o traslado médico para € 10 mil.</li>
        <li>Em caso de necessidade, ligue para a central de assistência 24 horas antes de ir a um médico ou hospital, sempre que possível.</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Aéreo, hospedagem, traslados, passeios e ski pass</li>
        <li>Despesas acima dos limites de cada cobertura</li>
        <li>Viagens aos Estados Unidos</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>Covid-19: coberta até o limite indicado. Outras epidemias e pandemias declaradas pelos órgãos competentes ficam excluídas.</li>
        <li>As franquias de mala, bolsa e mochila (20%) e de compra protegida (15%) são descontadas do valor reembolsado.</li>
        <li>Este documento não constitui confirmação ou emissão do seguro. Preços sujeitos a alteração até a emissão.</li>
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
assert "assist card" not in html.lower() and "assistcard" not in html.lower() and "smalline" not in html.lower()
(ROOT / "src").mkdir(exist_ok=True)
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()))
