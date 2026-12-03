#!/usr/bin/env python3
"""Gera src/index.html — seguro viagem · João, Bruna e Pedro · Europa · 09 a 23/12/2026 (15 dias).

Fonte: fonte/ (PDF "cotação seguro João Bruna Pedro", cotação de 03/12/2026, não versionado: o repositório é público).
Câmbio da cotação: US$ 1 = R$ 5,61. 3 passageiros até 64 anos. Plano família/amigos: 1º viajante (titular) paga 100%,
os acompanhantes têm desconto.
Upgrade em todos os planos: adicional de cancelamento Plus Reason US$ 2.000 · US$ 25 por pessoa = R$ 140,25 ·
US$ 75 = R$ 420,75 para os 3. Valores já incluídos nos totais.
Totais (com upgrade): Prata US$ 238,20 = R$ 1.336,31 · Euro Assist em Dobro US$ 271,80 = R$ 1.524,79 ·
Euro Max em Dobro US$ 322,20 = R$ 1.807,54.
"""
import pathlib

ROOT = pathlib.Path(__file__).parent
CSS = (ROOT / "style.part.html").read_text().replace(
    "</style>",
    ".credit{font-size:.7rem;opacity:.6;margin-top:8px}\n"
    ".brandtext{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.9rem;font-weight:700;letter-spacing:.3em;color:var(--green)}\n"
    ".footer .brandtext{color:#fff}\n"
    ".pgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:24px}\n"
    "@media(max-width:860px){.pgrid{grid-template-columns:1fr}}\n"
    ".plan{border:1px solid var(--line);border-radius:14px;background:#fff;box-shadow:var(--shadow);padding:22px;display:flex;flex-direction:column;min-width:0}\n"
    ".plan.top{border:2px solid var(--green)}\n"
    ".plan .ptag{align-self:flex-start;font-size:.62rem;letter-spacing:.12em;text-transform:uppercase;font-weight:700;padding:4px 10px;border-radius:20px;background:var(--sage);color:var(--green-dark);margin-bottom:10px}\n"
    ".plan .pname{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.7rem;font-weight:700;color:var(--green);line-height:1.1}\n"
    ".plan .pval{margin:14px 0 4px;font-size:1.6rem;font-weight:700;color:var(--green);white-space:nowrap}\n"
    ".plan .pusd{font-size:.78rem;color:var(--muted)}\n"
    ".plan ul{list-style:none;margin:16px 0 0;padding:14px 0 0;border-top:1px solid var(--line);font-size:.84rem}\n"
    ".plan li{display:flex;justify-content:space-between;gap:10px;padding:4px 0}\n"
    ".plan li b{white-space:nowrap;color:var(--green-dark)}\n"
    ".plan .pax{margin-top:auto;padding-top:14px;font-size:.78rem;color:var(--muted)}\n"
    ".plan .pax div{display:flex;justify-content:space-between}\n"
    "td.inc{color:var(--green);font-weight:600}\n"
    "td .sub{display:block;font-size:.74rem;color:var(--muted);font-weight:400}\n"
    "tr.hl td{background:#f6f8f0}\n</style>")
exec((ROOT / "prune.part.py").read_text())

EMISSAO = "03/12/2026"
CAMBIO = 5.61
PAX = 3
UPG_PP = 140.25          # US$ 25 por pessoa
CAPA = dict(
    url="https://upload.wikimedia.org/wikipedia/commons/thumb/0/0c/PanoMontBlancHDR_edit_1.jpg/1920px-PanoMontBlancHDR_edit_1.jpg",
    alt="Os Alpes e o Mont Blanc",
    credito="Foto da capa: Nicolas Sanchez (edição de Digon3), CC BY-SA 3.0, via Wikimedia Commons")

# Ordem: do mais barato ao mais caro. base = plano por viajante (titular, 2º, 3º), sem o upgrade.
PLANOS = [
    dict(id="prata", nome="Prata", usd=238.20, total=1336.31, base=[381.48, 267.04, 267.04], tag="Menor valor"),
    dict(id="assist", nome="Euro Assist em Dobro", usd=271.80, total=1524.79, base=[460.02, 322.01, 322.01], tag=""),
    dict(id="max", nome="Euro Max em Dobro", usd=322.20, total=1807.54, base=[577.83, 404.48, 404.48], tag="Maior cobertura médica"),
]
for p in PLANOS:
    assert round(sum(b + UPG_PP for b in p["base"]), 2) == p["total"], p["nome"]
    assert abs(p["usd"] * CAMBIO - p["total"]) < 0.02, p["nome"]  # soma por viajante arredondada
assert round(75 * CAMBIO, 2) == UPG_PP * PAX == 420.75

INC = "incluído"
# grupo, cobertura, (Prata, Euro Assist, Euro Max) em US$ ou texto
COB = [
    ("Saúde", [
        ("Despesas médicas e hospitalares, por evento (inclui Covid-19)", (36000, 84000, 160000), True),
        ("Despesas odontológicas", (650, 150, 800), False),
        ("Despesas farmacêuticas", (650, 150, 800), False),
        ("Traslado médico", (9000, 15000, 20000), False),
        ("Regresso sanitário", (18000, 30000, 40000), False),
        ("Gravidez, prática de esportes e doenças preexistentes", ("não consta", "na cobertura médica", "na cobertura médica"), False),
        ("Atendimento por telemedicina", (INC, INC, INC), False),
        ("Orientação de rede médica em urgência e emergência", (INC, INC, INC), False),
    ]),
    ("Cancelamento e imprevistos", [
        ("Cancelamento de viagem Plus Reason", (1000, 1000, 1000), False),
        ("Adicional de cancelamento Plus Reason (incluído nesta cotação)", (2000, 2000, 2000), True),
        ("Interrupção de viagem", (1030, 920, 920), False),
        ("Atraso de voo (a partir de 6 horas)", (450, 250, 250), False),
        ("Prorrogação de estadia", (800, 1500, 2000), False),
        ("Retorno antecipado do segurado", (1000, 1500, 1500), False),
        ("Acompanhante em caso de hospitalização prolongada", (1400, 2000, 2000), False),
        ("Retorno de menores e/ou idosos", (1800, 1500, 1500), False),
        ("Traslado de corpo", (18000, 30000, 40000), False),
    ]),
    ("Bagagem", [
        ("Perda de bagagem", (1000, 1200, 1200), False),
        ("Atraso de bagagem (a partir de 6 horas)", (400, 180, 250), False),
        ("Danos à mala", (90, 130, 130), False),
        ("Orientação em caso de bagagem extraviada", (INC, INC, INC), False),
    ]),
    ("Jurídico e acidentes", [
        ("Despesas jurídicas", (1000, 750, 1000), False),
        ("Fiança e despesas legais", (10000, 7500, 7500), False),
        ("Morte acidental em viagem", (12000, 12000, 12000), False),
        ("Invalidez permanente total ou parcial por acidente em viagem", (12000, 12000, 12000), False),
    ]),
    ("Serviços", [
        ("Central de atendimento 24 horas", (INC, INC, INC), False),
        ("Serviços de concierge", (INC, INC, INC), False),
        ("Orientação em caso de perda de documentos", (INC, INC, INC), False),
        ("Orientação para reembolso de despesas", (INC, INC, INC), False),
    ]),
]
COBD = {nome: v for _, linhas in COB for nome, v, _ in linhas}


def brl(x):
    return f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def rs(x):
    return "R$ " + brl(x)


def usd(x):
    if isinstance(x, str):
        return x
    return "US$ " + f"{x:,.0f}".replace(",", ".")


def svg(p):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">{p}</svg>'


DEST = ["Despesas médicas e hospitalares, por evento (inclui Covid-19)", "Regresso sanitário",
        "Cancelamento de viagem Plus Reason", "Adicional de cancelamento Plus Reason (incluído nesta cotação)",
        "Perda de bagagem", "Atraso de voo (a partir de 6 horas)"]
CURTO = {DEST[0]: "Despesas médicas", DEST[1]: "Regresso sanitário", DEST[2]: "Cancelamento",
         DEST[3]: "Adicional de cancelamento", DEST[4]: "Perda de bagagem", DEST[5]: "Atraso de voo"}
ORD = ["1º viajante (titular)", "2º viajante", "3º viajante"]


def card(i, p):
    tag = f'<span class="ptag">{p["tag"]}</span>' if p["tag"] else ""
    lis = "".join(f'<li><span>{CURTO[d]}</span><b>{usd(COBD[d][i])}</b></li>' for d in DEST)
    pax = "".join(f'<div><span>{ORD[k]}</span><span>{rs(b + UPG_PP)}</span></div>' for k, b in enumerate(p["base"]))
    top = " top" if p["id"] == "max" else ""
    return (f'<div class="plan{top}">{tag}<div class="pname">{p["nome"]}</div>'
            f'<div class="pval">{rs(p["total"])}</div><div class="pusd">US$ {brl(p["usd"])} · 3 viajantes · 15 dias</div>'
            f'<ul>{lis}</ul><div class="pax">{pax}</div></div>')


cards = "\n".join(card(i, p) for i, p in enumerate(PLANOS))

comp = '<tr class="head-row"><td>Cobertura</td>' + "".join(f'<td class="v">{p["nome"]}</td>' for p in PLANOS) + "</tr>\n"
for grupo, linhas in COB:
    comp += f'<tr class="sec-row"><td colspan="4">{grupo}</td></tr>\n'
    for nome, vals, hl in linhas:
        cls = ' class="hl"' if hl else ""
        tds = "".join(f'<td class="v{" inc" if isinstance(v, str) and v != "não consta" else ""}">{usd(v)}</td>' for v in vals)
        comp += f"<tr{cls}><td>{nome}</td>{tds}</tr>\n"

res = '<tr class="head-row"><td>Viajante</td>' + "".join(f'<td class="v">{p["nome"]}</td>' for p in PLANOS) + "</tr>\n"
for k in range(PAX):
    res += f'<tr><td><b>{ORD[k]}</b><span class="sub">plano + adicional de cancelamento ({rs(UPG_PP)})</span></td>' + "".join(
        f'<td class="v">{rs(p["base"][k] + UPG_PP)}</td>' for p in PLANOS) + "</tr>\n"
res += '<tr class="total-row"><td><b>Total · 3 viajantes</b></td>' + "".join(f'<td class="v"><b>{rs(p["total"])}</b></td>' for p in PLANOS) + "</tr>\n"
res += '<tr><td>Em dólar</td>' + "".join(f'<td class="v">US$ {brl(p["usd"])}</td>' for p in PLANOS) + "</tr>\n"

CHIP = '<div class="chip"><span class="ic">{svg}</span><b>{n}</b>&nbsp;{t}</div>'
chips = "\n".join(CHIP.format(svg=svg(s), n=n, t=t) for s, n, t in [
    ('<path d="M17 21v-2a4 4 0 00-4-4H5a4 4 0 00-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 00-3-3.9M16 3.1a4 4 0 010 7.8"/>', "3", "Viajantes"),
    ('<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>', "15", "Dias"),
    ('<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>', "3", "Planos"),
    ('<path d="M3 12h18M12 3v18"/>', "US$ 2.000", "Adicional de cancelamento"),
])

MIN, MAX = PLANOS[0]["total"], PLANOS[-1]["total"]

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · Seguro viagem Europa — João, Bruna e Pedro</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
{CSS}
</head>
<body>
<div class="page">
<div class="brandbar"><img class="brandlogo" src="img/logo-green.png" alt="Lusa Travel — travel agency" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'"></div>
<header class="hero">
<div class="eyebrow">Cotação para sua viagem</div>
<h1>SEGURO VIAGEM</h1>
<div class="accent-line"></div>
<p class="hero-sub"><b>João, Bruna e Pedro</b> · Europa — <b>9 a 23 de dezembro de 2026</b></p>
<div class="hero-img">
<img src="{CAPA["url"]}" alt="{CAPA["alt"]}" style="object-position:50% 50%" onerror="this.style.display='none'">
<div class="cap">
<div class="k">Seguro viagem · Europa</div>
<div class="t">Três planos para comparar, todos com adicional de cancelamento</div>
</div>
</div>
<div class="hero-info">
<div>
<div class="lbl">Detalhes</div>
<p>3 viajantes até 64 anos · destino Europa · vigência de 15 dias, de 09/12 a 23/12/2026 · plano família/amigos</p>
<p class="muted" style="margin-top:8px;font-size:.86rem">Cotação emitida em <b>{EMISSAO}</b> · valores em reais, para os 3 viajantes · câmbio do dia: US$ 1 = R$ {brl(CAMBIO)}</p>
</div>
<div class="r">
<div class="lbl">Contato</div>
<p>+55 41 99189-6076<br>Curitiba - PR</p>
</div>
</div>
<div class="gloss">
{chips}
</div>
</header>
<section class="section sh">
<span class="eyebrow">Planos</span>
<h2>Escolha o seu plano</h2>
<div class="accent-line"></div>
<p class="note" style="margin-top:16px">Os três planos cobrem os 3 viajantes por 15 dias na Europa e já incluem o <b>adicional de cancelamento Plus Reason de US$ 2.000</b>. Valores totais para os 3, em reais, do menor para o maior.</p>
<div class="pgrid">
{cards}
</div>
</section>
<section class="section sh" style="background:var(--cream)">
<span class="eyebrow">Coberturas</span>
<h2>Comparativo dos planos</h2>
<div class="accent-line"></div>
<p class="note" style="margin-top:16px">Limites por viajante, em dólares. As linhas destacadas são as mais importantes para comparar.</p>
<div class="tbl-wrap"><table>
{comp}</table></div>
</section>
<section class="section sh">
<span class="eyebrow">Investimento</span>
<h2>Resumo de valores</h2>
<div class="accent-line"></div>
<p class="note" style="margin-top:16px">*Valores em reais para os 3 viajantes, já com o adicional de cancelamento (US$ 25 por pessoa, {rs(UPG_PP)}). No plano família/amigos, o 1º viajante paga a tarifa cheia e os demais têm desconto. Nada reservado, apenas cotado.</p>
<div class="tbl-wrap"><table>
{res}</table></div>
<div class="flval"><span class="lbl">Seguro viagem · 3 viajantes · 15 dias</span><div class="amt"><div class="t">{rs(MIN)} a {rs(MAX)}</div><div class="p">conforme o plano escolhido</div></div></div>
<div class="pay">
<div class="box">
<h4>Valores</h4>
<p>Prata <b>{rs(PLANOS[0]["total"])}</b></p>
<p>Euro Assist em Dobro <b>{rs(PLANOS[1]["total"])}</b></p>
<p>Euro Max em Dobro <b>{rs(PLANOS[2]["total"])}</b></p>
</div>
<div class="box">
<h4>Referência</h4>
<p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b> com câmbio de US$ 1 = R$ {brl(CAMBIO)}</p>
<p class="sm">Os preços podem mudar a qualquer momento, sem aviso prévio, até a emissão.</p>
</div>
</div>
<div class="obs">
<h4>Observações</h4>
<ul>
<li>Cotação para 3 viajantes até 64 anos. Os limites de cobertura são por viajante.</li>
<li><b>Plano família/amigos</b>, para quem viaja junto: o 1º viajante paga 100% da tarifa e os acompanhantes (até 4) têm desconto.</li>
<li>Euro Assist em Dobro e Euro Max em Dobro incluem gravidez, prática de esportes e doenças preexistentes na cobertura médica e hospitalar, e mantêm os mesmos limites na Europa, Ásia, África e Oceania.</li>
<li>O seguro não oferece atendimento nos países sancionados: Coreia do Norte, Cuba, Irã, Síria, Sudão, Rússia e regiões da Ucrânia (Crimeia, Donetsk e Lugansk).</li>
<li>Seguro de morte acidental: cobertura de 100% de 14 a 80 anos. Seguro garantido pela IZA Seguradora S.A., processo SUSEP 15414.644857/2024-27.</li>
<li>Este documento não constitui confirmação ou emissão do seguro. Os valores são confirmados no momento da emissão.</li>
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
<div class="credit">{CAPA["credito"]}</div>
</footer>
</div>
</body>
</html>
"""
html = prune_css(html)
html = "\n".join(l.strip() for l in html.split("\n") if l.strip()) + "\n"
(ROOT / "src").mkdir(exist_ok=True)
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()), " · ".join(f'{p["nome"]} {rs(p["total"])}' for p in PLANOS))
