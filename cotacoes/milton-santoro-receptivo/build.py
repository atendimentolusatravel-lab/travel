#!/usr/bin/env python3
"""Gera src/index.html — traslados e passeios · Milton Santoro · 2 adultos · Arábia Saudita e Dubai · 12 a 19/12/2026.

Fonte: proposta do operador local enviada pela agência em 03/12/2026 (texto no chat; não versionado).
- Arábia Saudita: opção 1 (privativo, 12–15/12): 2 traslados de aeroporto, 1 traslado entre cidades e
  1 passeio em AlUla (Hegra + Old Town e trilha do patrimônio). A opção 2 (só traslados) não entra.
- Dubai: traslado aeroporto de Dubai → hotel (15/12) e hotel → aeroporto de Sharjah (19/12), 2 pessoas.
- Opcional, com valor separado: dia inteiro em Abu Dhabi com Qasr Al Watan e Louvre Abu Dhabi, almoço e guia em português.
Valores finais em BRL para 2 pessoas (conversão e composição pela agência). PIX: valor à vista informado pela agência.
Só valores finais ficam aqui: o repositório é público.
"""
import datetime
import pathlib

ROOT = pathlib.Path(__file__).parent
CSS = (ROOT / "style.part.html").read_text().replace(
    "</style>",
    ".credit{font-size:.7rem;opacity:.6;margin-top:8px}\n"
    ".brandtext{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.9rem;font-weight:700;letter-spacing:.3em;color:var(--green)}\n"
    ".footer .brandtext{color:#fff}\n"
    ".svc .dt .v{display:block;color:var(--green);font-size:1.15rem}\n"
    ".svc .dt .u{display:block;font-weight:500;font-size:.74rem;color:var(--muted)}\n"
    ".svc.opt{border:1px dashed var(--green-soft)}\n"
    ".tag-o{display:inline-block;font-size:.58rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;border-radius:10px;padding:2px 8px;margin-left:5px;white-space:nowrap;color:#fff;background:var(--green-soft)}\n"
    "td .sub{display:block;font-size:.74rem;color:var(--muted);font-weight:400}\n"
    "tr.opt td{background:#f6f8f0}\n</style>")
exec((ROOT / "prune.part.py").read_text())

EMISSAO = "03/12/2026"
PARC = 6
PAX = 2
CAPA = dict(
    url="https://upload.wikimedia.org/wikipedia/commons/thumb/c/c4/Qasr_al-Farid%2C_Hegra_%28Madain_Salih%29%2C_1st_cent._CE%2C_Saudi_Arabia_%2810%29.jpg/1920px-Qasr_al-Farid%2C_Hegra_%28Madain_Salih%29%2C_1st_cent._CE%2C_Saudi_Arabia_%2810%29.jpg",
    alt="Qasr al-Farid, em Hegra, AlUla",
    credito="Foto da capa: Richard Mortel, CC BY 2.0, via Wikimedia Commons")

# id: (nome, valor parcelado, valor PIX) — BRL, total para 2 pessoas
V = {
    "arabia": ("Arábia Saudita · traslados privativos e passeio em AlUla", 20767.79, 18058.95),
    "dxb": ("Dubai · traslado do aeroporto de Dubai ao hotel", 632.92, 550.37),
    "shj": ("Dubai · traslado do hotel ao aeroporto de Sharjah", 870.27, 756.76),
    "abu": ("Abu Dhabi · dia inteiro com Qasr Al Watan e Louvre", 4905.15, 4265.35),
}
BASE = ["arabia", "dxb", "shj"]
TOTAL = round(sum(V[k][1] for k in BASE), 2)
TOTAL_PIX = round(sum(V[k][2] for k in BASE), 2)
assert (TOTAL, TOTAL_PIX) == (22270.98, 19366.08), (TOTAL, TOTAL_PIX)
COM = round(TOTAL + V["abu"][1], 2)
COM_PIX = round(TOTAL_PIX + V["abu"][2], 2)


def brl(x):
    return f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def rs(x):
    return "R$ " + brl(x)


def svg(p):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">{p}</svg>'


CARRO = '<path d="M5 17h14M3 13l2-6h14l2 6v4H3v-4z"/><circle cx="7.5" cy="17" r="1.5"/><circle cx="16.5" cy="17" r="1.5"/>'
AVIAO = '<path d="M2 16l20-6-20-6 4 6-4 6z"/><path d="M6 10h8"/>'
PIN = '<path d="M12 21s-7-6.3-7-11a7 7 0 0114 0c0 4.7-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>'
DOMO = '<path d="M4 20h16M6 20v-6a6 6 0 0112 0v6M12 4v4M9 20v-3h6v3"/>'


def preco(k):
    _, v, p = V[k]
    return (f'<div class="dt"><span class="v">{rs(v)}</span><span class="u">para 2 pessoas</span>'
            f'<span class="u">em até {PARC}x · PIX {rs(p)}</span></div>')


arabia = f"""<div class="svc"><div class="ic">{svg(CARRO)}</div><div><div class="t">Arábia Saudita · 12 a 15 de dezembro</div>
<div class="d"><div class="sub">Traslados privativos e passeio em AlUla</div>
<p>Todos os serviços em <b>carro privativo</b>, só para vocês dois, do pouso no Mar Vermelho até a volta ao aeroporto.</p>
<ul class="incl">
<li><b>12/12</b> · traslado do Aeroporto Internacional do Mar Vermelho (RSI) ao hotel no Mar Vermelho</li>
<li><b>14/12</b> · traslado do Mar Vermelho ao hotel em AlUla</li>
<li><b>14/12</b> · passeio em AlUla: <b>Hegra (Madain Saleh)</b>, a primeira cidade saudita Patrimônio Mundial da UNESCO, com os túmulos nabateus esculpidos na rocha, e a <b>Old Town</b> de AlUla pela trilha do patrimônio, com volta ao hotel</li>
<li><b>15/12</b> · traslado do hotel em AlUla ao Aeroporto Internacional do Mar Vermelho, para o voo das 11:45</li>
</ul></div></div>{preco("arabia")}</div>"""

dubai = f"""<div class="svc"><div class="ic">{svg(AVIAO)}</div><div><div class="t">Chegada em Dubai · 15 de dezembro</div>
<div class="d">Traslado do <b>Aeroporto Internacional de Dubai (DXB)</b> ao hotel em Dubai, na chegada do voo das 20:55.</div></div>{preco("dxb")}</div>
<div class="svc"><div class="ic">{svg(AVIAO)}</div><div><div class="t">Saída para Doha · 19 de dezembro</div>
<div class="d">Traslado do hotel em Dubai ao <b>Aeroporto Internacional de Sharjah (SHJ)</b>, para o voo das 19:35 para Doha.</div></div>{preco("shj")}</div>"""

abu = f"""<div class="svc opt"><div class="ic">{svg(DOMO)}</div><div><div class="t">Abu Dhabi · dia inteiro <span class="tag-o">opcional</span></div>
<div class="d"><div class="sub">Qasr Al Watan, Louvre Abu Dhabi e a Grande Mesquita, com guia em português</div>
<p>Dia inteiro na capital dos Emirados, a cerca de duas horas de carro de Dubai. No caminho, Jebel Ali, o maior porto artificial do mundo, e a ponte Al Maqta, entrando pelo bairro dos ministros.</p>
<p>Visita à <b>Mesquita Sheikh Zayed</b>, a Grande Mesquita, uma das maiores do mundo e onde está o túmulo do próprio sheikh. Depois, o bairro de Al Bateen, com os palácios da família real, e o <b>Qasr Al Watan</b> (entrada incluída), o palácio presidencial aberto à visitação, com fachada de granito e calcário, mais de 5.000 padrões geométricos e portas em ouro de 23 quilates.</p>
<p><b>Almoço</b> de comida internacional em restaurante de hotel 5 estrelas. Parada para fotos no Emirates Palace, meia hora para compras em uma galeria de artesanato, passeio pela Corniche e parada rápida no Ferrari World para fotos e compras (cerca de 20 minutos, entrada no parque não incluída).</p>
<p>Para fechar, o <b>Louvre Abu Dhabi</b> (entrada incluída). Volta ao hotel em Dubai.</p>
<ul class="incl"><li>Incluído: transporte, guia em português, entradas do Qasr Al Watan e do Louvre Abu Dhabi, almoço</li>
<li>Data a escolher entre 16 e 18 de dezembro, conforme disponibilidade</li></ul>
<div class="upg">Opcional, com valor separado: entra no total só se vocês quiserem incluir.</div></div></div>{preco("abu")}</div>"""

Q, O = '<span class="tag-q">cotado</span>', '<span class="tag-o">opcional</span>'
DIAS = ["seg", "ter", "qua", "qui", "sex", "sáb", "dom"]
ROT = [
    (12, "Mar Vermelho", "Chegada ao Mar Vermelho", [f"Voo de Jeddah com pouso às 14:30 e traslado privativo ao hotel {Q}"]),
    (13, "Mar Vermelho", "Dia livre no resort", ["Dia para aproveitar o hotel e a praia"]),
    (14, "AlUla", "Mar Vermelho → AlUla", [f"Traslado privativo ao hotel em AlUla {Q}",
                                           f"Visita a Hegra (Madain Saleh) e à Old Town pela trilha do patrimônio {Q}"]),
    (15, "Dubai", "AlUla → Dubai", [f"Traslado privativo ao Aeroporto do Mar Vermelho para o voo das 11:45, com conexão em Doha {Q}",
                                    f"Chegada a Dubai às 20:55 e traslado ao hotel {Q}"]),
    (16, "Dubai", "Dubai · 16 a 18 de dezembro", [f"Dia inteiro em Abu Dhabi, em uma das datas {O}", "Demais dias livres em Dubai"]),
    (19, "Doha", "Dubai → Doha", [f"Traslado do hotel ao Aeroporto de Sharjah para o voo das 19:35 {Q}"]),
]
rot = ""
for d, cid, tit, itens in ROT:
    w = DIAS[datetime.date(2026, 12, d).weekday()]
    lis = "".join(f"<li>{i}</li>" for i in itens)
    rot += (f'<div class="dayrow"><div class="daynum"><div class="d">{d:02d}</div><div class="m">Dez</div><div class="w">{w}</div></div>'
            f'<div class="daybody"><span class="city">{cid}</span><h4>{tit}</h4><ul>{lis}</ul></div></div>\n')

tab = '<tr class="head-row"><td>Serviço · 2 pessoas</td><td class="v">Em até 6x</td><td class="v">PIX</td></tr>\n'
for k in BASE:
    tab += f'<tr><td><b>{V[k][0]}</b></td><td class="v">{rs(V[k][1])}</td><td class="v">{rs(V[k][2])}</td></tr>\n'
tab += f'<tr class="total-row"><td><b>Total dos traslados e do passeio em AlUla</b></td><td class="v"><b>{rs(TOTAL)}</b></td><td class="v"><b>{rs(TOTAL_PIX)}</b></td></tr>\n'
tab += f'<tr class="sec-row"><td colspan="3">Opcional · valor separado</td></tr>\n'
tab += f'<tr class="opt"><td><b>{V["abu"][0]}</b><span class="sub">passeio opcional, para 2 pessoas</span></td><td class="v">{rs(V["abu"][1])}</td><td class="v">{rs(V["abu"][2])}</td></tr>\n'
tab += f'<tr><td><b>Total com o passeio em Abu Dhabi</b></td><td class="v">{rs(COM)}</td><td class="v">{rs(COM_PIX)}</td></tr>\n'

CHIP = '<div class="chip"><span class="ic">{svg}</span><b>{n}</b>&nbsp;{t}</div>'
chips = "\n".join(CHIP.format(svg=svg(s), n=n, t=t) for s, n, t in [
    (CARRO, "5", "Traslados"),
    (PIN, "1", "Passeio em AlUla"),
    (DOMO, "1", "Passeio opcional"),
    ('<rect x="3" y="6" width="18" height="12" rx="2"/><path d="M3 10h18"/>', f"{PARC}x", "ou PIX"),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · Traslados e passeios — Milton Santoro</title>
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
<h1>ARÁBIA SAUDITA <span class="amp">&amp;</span> DUBAI</h1>
<div class="accent-line"></div>
<p class="hero-sub"><b>Milton Santoro</b> · traslados e passeios — <b>12 a 19 de dezembro de 2026</b></p>
<div class="hero-img">
<img src="{CAPA["url"]}" alt="{CAPA["alt"]}" style="object-position:50% 60%" onerror="this.style.display='none'">
<div class="cap">
<div class="k">Traslados e passeios</div>
<div class="t">Do Mar Vermelho a AlUla, com Hegra, e os traslados em Dubai</div>
</div>
</div>
<div class="hero-info">
<div>
<div class="lbl">Detalhes</div>
<p>2 adultos · Mar Vermelho, AlUla e Dubai · traslados privativos na Arábia Saudita, passeio em AlUla e um passeio opcional em Abu Dhabi</p>
<p class="muted" style="margin-top:8px;font-size:.86rem">Cotação emitida em <b>{EMISSAO}</b> · valores em reais, para 2 pessoas · em até <b>{PARC}x</b> ou no <b>PIX</b></p>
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
<span class="eyebrow">Transporte e passeios</span>
<h2>Arábia Saudita</h2>
<div class="accent-line"></div>
<p class="note" style="margin-top:16px">Pacote privativo de 12 a 15 de dezembro, com os traslados entre aeroporto, Mar Vermelho e AlUla e o passeio por Hegra e pela Old Town.</p>
{arabia}
</section>
<section class="section sh" style="background:var(--cream)">
<span class="eyebrow">Transporte</span>
<h2>Traslados em Dubai</h2>
<div class="accent-line"></div>
<p class="note" style="margin-top:16px">Chegada pelo aeroporto de Dubai e saída pelo aeroporto de Sharjah, a cerca de 30 km do centro de Dubai, onde sai o voo para Doha.</p>
{dubai}
</section>
<section class="section sh">
<span class="eyebrow">Passeio opcional</span>
<h2>Um dia em Abu Dhabi</h2>
<div class="accent-line"></div>
<p class="note" style="margin-top:16px">Passeio com guia em português. O valor é separado e não está no total dos traslados.</p>
{abu}
</section>
<section class="section sh" style="background:var(--cream)">
<span class="eyebrow">Roteiro</span>
<h2>Dia a dia</h2>
<div class="accent-line"></div>
<p class="note" style="margin-top:16px"><span class="tag-q">cotado</span> está no total desta cotação · <span class="tag-o">opcional</span> tem valor separado.</p>
{rot}</section>
<section class="section sh">
<span class="eyebrow">Investimento</span>
<h2>Resumo de valores</h2>
<div class="accent-line"></div>
<p class="note" style="margin-top:16px">*Valores finais em reais para 2 pessoas, em até <b>{PARC}x</b> ou com valor menor no <b>PIX</b>. Hospedagem e aéreo estão nas cotações próprias. Nada reservado, apenas cotado.</p>
<div class="tbl-wrap"><table>
{tab}</table></div>
<div class="flval"><span class="lbl">Traslados e passeio em AlUla · 2 pessoas</span><div class="amt"><div class="t">{rs(TOTAL)}</div><div class="p">em até {PARC}x de {rs(TOTAL / PARC)}</div></div></div>
<div class="flval" style="background:var(--green-soft)"><span class="lbl">No PIX</span><div class="amt"><div class="t">{rs(TOTAL_PIX)}</div><div class="p">pagamento à vista</div></div></div>
<p class="note"><b>Com o passeio opcional em Abu Dhabi</b> ({rs(V["abu"][1])}): {rs(COM)} em até {PARC}x de {rs(COM / PARC)}, ou {rs(COM_PIX)} no PIX.</p>
<div class="pay">
<div class="box">
<h4>Condições de pagamento</h4>
<p><b>Cartão</b>: em até <b>{PARC}x</b></p>
<p><b>PIX</b>: {rs(TOTAL_PIX)} à vista ({rs(COM_PIX)} com Abu Dhabi)</p>
</div>
<div class="box">
<h4>Referência</h4>
<p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b>, para 2 pessoas</p>
<p class="sm">Sujeitos a disponibilidade e a variação cambial até o pagamento.</p>
</div>
</div>
<div class="obs">
<h4>Não inclui</h4>
<ul>
<li>Hospedagem e aéreo (em cotações separadas)</li>
<li>Traslados em Doha · refeições não citadas · gorjetas · despesas pessoais · seguro viagem</li>
<li>Passeio em Abu Dhabi, a menos que seja incluído como opcional</li>
</ul>
<h4>Observações</h4>
<ul>
<li>Na Arábia Saudita, todos os serviços são privativos. O trajeto de AlUla ao Aeroporto do Mar Vermelho leva cerca de 4h30 de carro: no dia 15/12 a saída do hotel é bem cedo, por volta das 5h, para o voo das 11:45.</li>
<li>O traslado do Mar Vermelho a AlUla, em 14/12, também é uma viagem longa de carro, no mesmo dia do passeio por Hegra e pela Old Town.</li>
<li>O passeio em Abu Dhabi tem mínimo de 2 pessoas. Na Grande Mesquita é exigida roupa que cubra braços e pernas; para mulheres, também o cabelo.</li>
<li>Horários dos traslados confirmados conforme os voos emitidos.</li>
<li>Este documento não constitui confirmação ou reserva firme dos serviços descritos.</li>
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
print("ok", len(html.encode()), f"total {rs(TOTAL)} · PIX {rs(TOTAL_PIX)} · Abu Dhabi {rs(V['abu'][1])} / PIX {rs(V['abu'][2])} · com AD {rs(COM)} / {rs(COM_PIX)}")
