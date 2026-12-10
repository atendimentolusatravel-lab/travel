#!/usr/bin/env python3
"""Gera src/index.html — seguro viagem Europa · Rogério Chiumento e Jessica Domingues · 23/12/2026 a 02/01/2027 (11 dias).

Fonte: cotações de seguro (2 PDFs) enviadas pela agência em 10/12/2026; a segunda trocou o Euro Max pelo Full. Câmbio da cotação: US$ 1 = R$ 5,71.
Três planos, 2 passageiros até 64 anos, com o upgrade de cancelamento "Plus Reason" (US$ 25 por pessoa) já somado.
Viajante 1 paga a tarifa cheia (titular); viajante 2 tem o desconto de plano familiar (acompanhante).
Conferência: plano + upgrade de cada viajante = total do PDF (R$ 770,85 · R$ 1.032,94 · R$ 1.120,30).
Coberturas copiadas do PDF, sem arredondar.
"""
import pathlib

ROOT = pathlib.Path(__file__).parent
exec((ROOT / "css.part.py").read_text())

EMISSAO = "10/12/2026"
CAMBIO = "US$ 1 = R$ 5,71 · 10/12/2026"
UPG = 142.75  # upgrade Cancelamento Plus Reason, por viajante (US$ 25)


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


P = {
    "prata": dict(nome="Prata", usd="US$ 135,00", v=(285.50, 199.85), medico="US$ 36.000",
                  tag="O essencial", bom="Cobertura básica para a Europa, com despesas médicas de US$ 36 mil por evento."),
    "dobro": dict(nome="Euro Max em Dobro", usd="US$ 180,90", v=(439.67, 307.77), medico="US$ 160.000",
                  tag="Maior cobertura médica", bom="A maior cobertura médica das três opções: US$ 160 mil por evento. Inclui gravidez, esportes e doenças preexistentes."),
    "full": dict(nome="Full", usd="US$ 196,20", v=(491.06, 343.74), medico="US$ 100.000",
                 tag="Recomendado", bom="O mais completo: US$ 100 mil de despesas médicas, regresso sanitário de US$ 60 mil e as maiores coberturas de cancelamento, atraso de voo, bagagem, jurídico e acidentes. Inclui gravidez, esportes e doenças preexistentes."),
}
ORD = ["prata", "dobro", "full"]
REC = "full"
for k in ORD:
    p = P[k]
    p["plano"] = round(sum(p["v"]), 2)
    p["upg"] = round(2 * UPG, 2)
    p["total"] = round(p["plano"] + p["upg"], 2)
assert [P[k]["total"] for k in ORD] == [770.85, 1032.94, 1120.30]
assert [round(v + UPG, 2) for v in P["prata"]["v"]] == [428.25, 342.60]
assert [round(v + UPG, 2) for v in P["dobro"]["v"]] == [582.42, 450.52]
assert [round(v + UPG, 2) for v in P["full"]["v"]] == [633.81, 486.49]
MIN, MAX = P["prata"]["total"], P["full"]["total"]

INC = "incluído"
COB = [
    ("Saúde", [
        ("Despesas médicas e hospitalares (por evento, inclui Covid-19)", "US$ 36.000,00", "US$ 160.000,00", "US$ 100.000,00"),
        ("Despesas odontológicas", "US$ 650,00", "US$ 800,00", "US$ 800,00"),
        ("Despesas farmacêuticas", "US$ 650,00", "US$ 800,00", "US$ 800,00"),
        ("Traslado médico", "US$ 9.000,00", "US$ 20.000,00", "US$ 20.000,00"),
        ("Regresso sanitário", "US$ 18.000,00", "US$ 40.000,00", "US$ 60.000,00"),
        ("Acompanhante em caso de hospitalização prolongada", "US$ 1.400,00", "US$ 2.000,00", "US$ 2.600,00"),
        ("Prorrogação de estadia", "US$ 800,00", "US$ 2.000,00", "US$ 1.600,00"),
        ("Gravidez, prática de esportes e doenças preexistentes", "—", INC, INC),
        ("Atendimento por telemedicina", INC, INC, INC),
        ("Orientação sobre rede médica em urgência e emergência", INC, INC, INC),
    ]),
    ("Cancelamento e interrupção", [
        ("Cancelamento de viagem Plus Reason", "US$ 1.000,00", "US$ 1.000,00", "US$ 1.500,00"),
        ("Adicional de cancelamento Plus Reason (upgrade incluído no preço)", "US$ 2.000,00", "US$ 2.000,00", "US$ 2.000,00"),
        ("Interrupção de viagem", "US$ 1.030,00", "US$ 920,00", "US$ 1.200,00"),
        ("Retorno antecipado do segurado", "US$ 1.000,00", "US$ 1.500,00", "US$ 2.000,00"),
    ]),
    ("Bagagem e voo", [
        ("Perda de bagagem", "US$ 1.000,00", "US$ 1.200,00", "US$ 1.200,00"),
        ("Atraso de bagagem (a partir de 6 horas)", "US$ 400,00", "US$ 250,00", "US$ 600,00"),
        ("Danos à mala", "US$ 90,00", "US$ 130,00", "US$ 130,00"),
        ("Atraso de voo (a partir de 6 horas)", "US$ 450,00", "US$ 250,00", "US$ 600,00"),
        ("Orientação em caso de bagagem extraviada", INC, INC, INC),
    ]),
    ("Assistência e jurídico", [
        ("Central de atendimento 24 horas", INC, INC, INC),
        ("Serviços de concierge", INC, INC, INC),
        ("Orientação em caso de perda de documentos", INC, INC, INC),
        ("Orientação para reembolso de despesas", INC, INC, INC),
        ("Despesas jurídicas", "US$ 1.000,00", "US$ 1.000,00", "US$ 10.000,00"),
        ("Fiança e despesas legais", "US$ 10.000,00", "US$ 7.500,00", "US$ 10.000,00"),
        ("Retorno de menores e/ou idosos", "US$ 1.800,00", "US$ 1.500,00", "US$ 1.800,00"),
        ("Traslado de corpo", "US$ 18.000,00", "US$ 40.000,00", "US$ 60.000,00"),
    ]),
    ("Acidentes pessoais", [
        ("Morte acidental em viagem", "US$ 12.000,00", "US$ 12.000,00", "US$ 25.000,00"),
        ("Invalidez permanente total ou parcial por acidente", "US$ 12.000,00", "US$ 12.000,00", "US$ 25.000,00"),
    ]),
]
assert sum(len(r) for _, r in COB) == 29


def card(k):
    p = P[k]
    rec = k == REC
    return f'''        <div class="plan{' rec' if rec else ''}">
          <div class="ptag">{p["tag"]}</div>
          <h3>{p["nome"]}</h3>
          <div class="med"><span>Despesas médicas</span><b>{p["medico"]}</b></div>
          <div class="pv">{brl(p["total"])}</div>
          <div class="pu">2 viajantes · 11 dias · {p["usd"]}</div>
          <div class="split"><div><span>Viajante 1 · titular</span><b>{brl(p["v"][0] + UPG)}</b></div><div><span>Viajante 2 · acompanhante</span><b>{brl(p["v"][1] + UPG)}</b></div></div>
          <p class="bom">{p["bom"]}</p>
        </div>'''


cards = "\n".join(card(k) for k in ORD)


def cel(v):
    if v == INC:
        return '<td class="c ok">✓ incluído</td>'
    if v == "—":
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
    f'      <tr><td><b>{P[k]["nome"]}</b><div class="rm">despesas médicas {P[k]["medico"]} · {P[k]["usd"]} com o upgrade</div></td>'
    f'<td class="v2">{brl(P[k]["plano"])}</td><td class="v2">{brl(P[k]["upg"])}</td><td class="v2"><b>{brl(P[k]["total"])}</b></td></tr>'
    for k in ORD)

CSS = CSS.replace("</style>", """.plans{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:22px}
.plan{position:relative;background:#fff;border:1px solid var(--line);border-radius:14px;padding:22px 20px 20px;box-shadow:var(--shadow);display:flex;flex-direction:column}
.plan.rec{border:2px solid var(--green)}
.ptag{align-self:flex-start;font-size:.6rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--green-soft);background:var(--cream);border:1px solid var(--line);border-radius:12px;padding:3px 10px}
.plan.rec .ptag{color:#fff;background:var(--green);border-color:var(--green)}
.plan h3{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.7rem;font-weight:700;color:var(--green-dark);margin:10px 0 8px;line-height:1.1}
.med{display:flex;justify-content:space-between;align-items:baseline;gap:8px;padding:9px 12px;border-radius:10px;background:var(--sage);font-size:.8rem}
.med b{font-size:1rem;color:var(--green-dark);white-space:nowrap}
.pv{font-size:1.6rem;font-weight:700;color:var(--green);margin-top:14px;line-height:1.1}
.pu{font-size:.7rem;color:var(--muted);letter-spacing:.06em;text-transform:uppercase;margin-top:4px}
.split{margin-top:12px;border-top:1px solid var(--line);padding-top:8px;font-size:.8rem}
.split div{display:flex;justify-content:space-between;gap:8px;padding:3px 0}.split b{white-space:nowrap;color:var(--green-dark)}
.plan .bom{margin-top:10px;font-size:.84rem;line-height:1.55}
.cmp{min-width:640px}.cmp th{font-size:.72rem;letter-spacing:.06em;text-transform:uppercase;text-align:right;padding:12px 14px;background:var(--green);color:#fff;font-weight:600}.cmp th:first-child{text-align:left}
.cmp th.rec{background:var(--green-dark)}
.cmp td{padding:9px 14px;font-size:.84rem}.cmp td.c{text-align:right;white-space:nowrap}.cmp td.ok{color:var(--green-soft)}.cmp td.no{color:#8a2d12}
.cmp tr.grp td{background:#efeee7;font-weight:700;font-size:.74rem;letter-spacing:.12em;text-transform:uppercase;color:var(--green-dark);padding:10px 14px}
.cmp tr.dif td{background:#fbfaf3}.cmp tr.dif td:first-child{font-weight:600}
.cmp td.c:last-child{background:#f1f5e8}
.tbl3 td.v2{text-align:right;white-space:nowrap}
.legend{font-size:.78rem;color:var(--muted);margin-top:10px}
@media(max-width:900px){.plans{grid-template-columns:1fr}}
</style>""")

CHIP = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
chips = "\n      ".join(CHIP.format(**c) for c in [
    dict(svg='<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>', n="11", t="Dias"),
    dict(svg='<circle cx="9" cy="7" r="3"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5"/><circle cx="17" cy="8" r="2.5"/>', n="2", t="Viajantes"),
    dict(svg='<path d="M12 3l8 4v5c0 5-3.5 8-8 9-4.5-1-8-4-8-9V7z"/>', n="3", t="Planos"),
    dict(svg='<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 010 18M12 3a14 14 0 000 18"/>', n="", t="Europa"),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Seguro viagem — Rogério e Jessica · Lusa Travel</title>
<meta property="og:title" content="Seguro viagem Europa — Rogério Chiumento e Jessica Domingues">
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
    <p class="hero-sub"><b>Rogério Chiumento e Jessica Domingues</b> · 2 adultos — <b>23 de dezembro de 2026 a 2 de janeiro de 2027</b></p>
    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>Seguro viagem para a Europa, 11 dias de vigência · 3 planos para comparar · todos com o adicional de cancelamento de viagem por qualquer motivo (Plus Reason) já incluído</p>
        <p class="sm">Cotação emitida em <b>{EMISSAO}</b> · Dólar: <b>{CAMBIO}</b> · valores totais para os 2 viajantes</p>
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
    <p class="note" style="margin-top:16px">Valores em reais, <b>total para os 2 viajantes</b>, com o adicional de cancelamento incluído. <b>Escolher 1 plano.</b> Do mais em conta para o mais completo. O viajante 2 tem desconto de plano familiar.</p>
    <div class="plans">
{cards}
    </div>
  </section>

  <section class="section sh">
    <span class="eyebrow">Coberturas</span>
    <h2>Compare os planos</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Limites em dólares, como na cotação da seguradora. As linhas em destaque são as que mudam de um plano para outro.</p>
    <div class="tbl-wrap"><table class="cmp">
      <tr><th>Cobertura</th><th>Prata</th><th>Euro Max em Dobro</th><th class="rec">Full</th></tr>
{linhas}
    </table></div>
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores totais para 2 viajantes, 11 dias. Escolher 1 plano. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table class="tbl3">
      <tr class="head-row"><td>Seguro viagem Europa · 23/12 a 02/01 · escolher 1</td><td class="v2">Plano</td><td class="v2">Cancelamento Plus Reason</td><td class="v2">Total</td></tr>
{resumo}
      <tr class="total-row"><td>Total · seguro viagem</td><td></td><td></td><td class="v2">{brl(MIN)} – {brl(MAX)[3:]}</td></tr>
    </table></div>
    <div class="flval"><span class="lbl">Seguro viagem · 2 viajantes · 11 dias</span><div class="amt"><div class="t">{brl(MIN)} a {brl(MAX)}</div><div class="p">conforme o plano escolhido</div></div></div>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>Valor em reais calculado pelo dólar da cotação</p>
        <p class="sm">O valor final é confirmado na emissão, pelo câmbio do dia. Os preços podem mudar sem aviso prévio até a emissão.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · Dólar: {CAMBIO}</p>
        <p class="sm">Vigência de 11 dias, de 23/12/2026 a 02/01/2027, para 2 passageiros até 64 anos.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Bom saber</h4>
      <ul>
        <li>O seguro vale da saída do Brasil até a volta. Leve a apólice no celular: ela é pedida na imigração em alguns países europeus.</li>
        <li><b>Euro Max em Dobro e Full:</b> cobrem gravidez, prática de esportes e doenças preexistentes dentro da cobertura médica e hospitalar. O Prata não cobre.</li>
        <li><b>Euro Max em Dobro x Full:</b> o Em Dobro tem a maior cobertura médica (US$ 160 mil). O Full custa {brl(P["full"]["total"] - P["dobro"]["total"])} a mais para os dois e cobre mais em quase todo o resto: regresso sanitário, cancelamento, atraso de voo e de bagagem, despesas jurídicas e acidentes pessoais.</li>
        <li>Para usar o seguro, ligue para a central de atendimento, que funciona 24 horas, antes de ir a um médico ou hospital, sempre que possível.</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Aéreo, hospedagem, traslados e passeios</li>
        <li>Despesas acima dos limites de cada cobertura</li>
        <li>Atendimento nos países sancionados: Coreia do Norte, Irã, Síria, Sudão, Rússia e as regiões da Crimeia, Donetsk e Lugansk (Ucrânia)</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>Seguro garantido por IZA Seguradora S.A. (processo SUSEP 15414.644857/2024-27). As condições gerais completas são enviadas com a apólice.</li>
        <li>Seguro de morte acidental: 100% da cobertura de 14 a 80 anos.</li>
        <li>Limite de idade dos planos: 85 anos. Os valores desta cotação são para passageiros até 64 anos.</li>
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
(ROOT / "src").mkdir(exist_ok=True)
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()))
