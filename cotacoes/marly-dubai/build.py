#!/usr/bin/env python3
"""Gera src/index.html — cotação de apart hotéis em Dubai · Marly.

Dados de cada apart hotel: Booking (descrição, bairro, nota, políticas). Tarifas: enviadas pela agência
(preencher TARIFAS). Fotos: fotos/escolha.json (galeria da Booking classificada por fotos/escolha.py).
CSS: style.part.html (padrão verde-oliva LusaTravel).
"""
import json
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
CSS = (ROOT / "style.part.html").read_text().replace(
    "</style>",
    ".brandtext{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.9rem;font-weight:700;letter-spacing:.3em;color:var(--green)}\n"
    ".footer .brandtext{color:#fff;margin-bottom:14px}\n"
    ".hotel{border:1px solid var(--line);border-radius:14px;background:#fff;box-shadow:var(--shadow);overflow:hidden;margin-top:22px}\n"
    ".hotel-top{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;padding:20px 22px 0}\n"
    ".hotel-name{font-size:1.15rem;font-weight:600;display:flex;align-items:center;gap:12px}\n"
    ".hotel-name .n{display:inline-grid;place-items:center;width:34px;height:34px;flex:none;border-radius:50%;background:var(--green);color:#fff;font-size:.85rem;font-weight:700}\n"
    ".loc2{display:block;font-weight:400;color:var(--muted);font-size:.82rem;margin-top:2px}\n"
    ".score{flex:none;text-align:right;font-size:.7rem;color:var(--muted);text-transform:uppercase;letter-spacing:.08em}\n"
    ".score b{display:inline-block;background:var(--green);color:#fff;border-radius:8px 8px 8px 0;padding:4px 8px;font-size:.92rem;letter-spacing:0;margin-bottom:3px}\n"
    ".hgal{grid-template-columns:repeat(6,1fr)!important;padding:0 22px}\n"
    ".hbody{padding:14px 22px 0;font-size:.88rem;color:var(--muted)}\n"
    ".hbody .apt{color:var(--green-dark);font-weight:600;font-size:.95rem}\n"
    ".hl{display:grid;grid-template-columns:1fr 1fr;gap:4px 20px;margin-top:10px;list-style:none}\n"
    ".hl li{position:relative;padding-left:16px;font-size:.84rem}\n"
    ".hl li:before{content:'';position:absolute;left:0;top:.62em;width:7px;height:7px;border-radius:50%;background:var(--green-soft)}\n"
    ".tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}\n"
    ".tg{display:inline-block;font-size:.6rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;border-radius:12px;padding:3px 9px;border:1px solid var(--line)}\n"
    ".tg.ok{color:var(--green-soft);background:var(--cream)}.tg.no{color:#8a2d12;background:#fbe3dc;border-color:#f0c4b6}\n"
    ".hfoot{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap;padding:16px 22px;margin-top:18px;background:var(--green);color:#fff}\n"
    ".hfoot .l{font-weight:600;font-size:.86rem}.hfoot .l span{display:block;font-weight:400;opacity:.85;font-size:.76rem}\n"
    ".hfoot .a{text-align:right}.hfoot .a .t{font-family:'Cormorant Garamond',serif;font-size:1.6rem;font-weight:700;line-height:1}\n"
    ".hfoot .a .p{font-size:.72rem;opacity:.9;margin-top:3px}\n"
    "@media(max-width:720px){.hgal{grid-template-columns:repeat(3,1fr)!important}.hl{grid-template-columns:1fr}.hotel-top{flex-direction:column}.score{text-align:left}}\n</style>")

EMISSAO = "02/12/2026"
TEL = "+55 41 99189-6076"
ENDERECO = "Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR"
FOTOS = json.loads((ROOT / "fotos" / "escolha.json").read_text()) if (ROOT / "fotos" / "escolha.json").exists() else {}

# ---------------------------------------------------------------- VIAGEM (preencher com a tarifa)
VIAGEM = dict(entrada="21/12/2026", saida="02/01/2027", noites=12, hospedes="2 adultos")
SEM_CAFE = "Sem café da manhã"
# Tarifas enviadas pela agência em 02/12/2026: totais em reais, 2 adultos, sem café da manhã.
TARIFAS = {
    "1279336": dict(apt="Apartamento de 1 quarto", total=13540.00),
    "6831815": dict(apt="Estúdio Premium · 1 cama de casal · sacada", total=14916.00),
    "67254": dict(apt="Suíte estúdio · 1 cama king · sacada (a confirmar)", total=16892.00,
                   extra=["Sacada a confirmar", "Caução AED 500 por dia"]),
    "320344": dict(apt="Apartamento Standard de 1 quarto", total=17825.00),
    "4093764": dict(apt="Estúdio Deluxe", total=18111.00),
    "877948": dict(apt="Apartamento de 1 quarto com vista", total=20403.00),
    "4181417": dict(apt="Estúdio Premium · 1 cama king · sacada", total=21365.00),
}
for t in TARIFAS.values():
    t.setdefault("regime", SEM_CAFE)

HOTEIS = [
    dict(fid="6831815", nome="Aparthotel Adagio Dubai Gold District", nota="7,8",
         loc="Deira · Al Khaleej Road, perto do Gold Souk · cerca de 6 km do aeroporto (DXB)",
         hl=["Apartamentos com cozinha completa", "Piscina na cobertura", "Academia e restaurante",
             "Região antiga de Dubai: souks e Creek"]),
    dict(fid="877948", nome="Marriott Executive Apartments Al Jaddaf", nota="8,8",
         loc="Al Jaddaf · Oud Metha Road · cerca de 6 km do aeroporto (DXB)",
         hl=["Apartamentos com cozinha completa e lava-louças", "Piscina de borda infinita na cobertura e spa",
             "Transfer gratuito para o Dubai Mall, praia J1 e metrô", "Restaurante japonês e bar"]),
    dict(fid="320344", nome="Nassima Tower Hotel Apartments", nota="8,7",
         loc="Sheikh Zayed Road · Trade Centre · 5 min a pé do metrô · cerca de 9 km do aeroporto",
         hl=["Apartamentos amplos com cozinha e lava-louças", "Vista para a Sheikh Zayed Road e o mar",
             "Piscina, academia e spa", "Perto do Dubai World Trade Centre"]),
    dict(fid="4093764", nome="Tulip Al Barsha Hotel Apartment", nota="8,4",
         loc="Al Barsha 1 · ao lado do Mall of the Emirates · cerca de 26 km do aeroporto",
         hl=["Apartamentos com cozinha equipada", "Piscina na cobertura e sauna",
             "A pé do Mall of the Emirates", "Estacionamento gratuito"]),
    dict(fid="1279336", nome="Adagio Premium Dubai Al Barsha", nota="8,0",
         loc="Al Barsha · Sheikh Zayed Road, junto ao metrô Mashreq · cerca de 23 km do aeroporto",
         hl=["Apartamentos com cozinha completa e lava-louças", "Piscina, spa e sauna",
             "Junto à estação de metrô Mashreq", "5 min de carro do Mall of the Emirates"]),
    dict(fid="4181417", nome="Millennium Atria Business Bay", nota="8,2",
         loc="Business Bay · perto do Dubai Water Canal · 2,9 km do Burj Khalifa e do Dubai Mall",
         hl=["Unidades com cozinha", "Piscina de borda infinita e clube infantil",
             "Transfer gratuito para o Dubai Mall e Kite Beach", "Spa e academia"]),
    dict(fid="67254", nome="Staybridge Suites Dubai Financial Centre", nota="8,7",
         loc="Sheikh Zayed Road · em frente ao metrô Financial Centre · perto do Burj Khalifa e do DIFC",
         hl=["Studios e suítes de 1 a 3 quartos com cozinha", "Piscina na cobertura, sauna e spa",
             "Metrô Financial Centre em frente", "Vista da cidade ou do mar em muitas suítes"]),
]


def periodo():
    V = VIAGEM
    if V["entrada"]:
        return f'{V["entrada"]} a {V["saida"]} · {V["noites"]} noites'
    return None


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def galeria(fid):
    fotos = FOTOS.get(fid, {}).get("fotos", [])[:6]
    imgs = "".join(f'<img src="{esc(u)}" alt="Foto do apart hotel" loading="lazy" referrerpolicy="no-referrer" onerror="this.style.display=\'none\'">' for u in fotos)
    return f'<div class="hgal">{imgs}</div>' if imgs else ""


def card(i, h):
    t = TARIFAS[h["fid"]]
    tags = f'<span class="tg ok">{t["regime"]}</span><span class="tg ok">{VIAGEM["hospedes"]}</span>'
    for x in t.get("extra", []):
        tags += f'<span class="tg no">{x}</span>'
    if t.get("cancel"):
        tags += f'<span class="tg {"ok" if t.get("reembolsavel") else "no"}">{t["cancel"]}</span>'
    hl = "".join(f"<li>{x}</li>" for x in h["hl"])
    return (f'    <div class="hotel"><div class="hotel-top"><div class="hotel-name"><span class="n">{i}</span>'
            f'<span>{h["nome"]}<span class="loc2">{h["loc"]}</span></span></div>'
            f'<div class="score"><b>{h["nota"]}</b><br>nota Booking</div></div>'
            f'<div style="margin-top:14px">{galeria(h["fid"])}</div>'
            f'<div class="hbody"><div class="apt">{t["apt"]}</div><ul class="hl">{hl}</ul><div class="tags">{tags}</div></div>'
            f'<div class="hfoot"><div class="l">Opção {i}<span>{periodo() or VIAGEM["hospedes"]} · {TARIFAS[h["fid"]]["regime"].lower()}</span></div>'
            f'<div class="a"><div class="t">{brl(t["total"])}</div><div class="p">total da estadia</div></div></div></div>')


def main():
    hs = sorted([h for h in HOTEIS if h["fid"] in TARIFAS], key=lambda h: TARIFAS[h["fid"]]["total"])
    assert hs, "preencher TARIFAS"
    cards = "\n".join(card(i, h) for i, h in enumerate(hs, 1))
    linhas = "\n".join(
        f'      <tr><td>Opção {i} · {h["nome"]}<div class="rm">{TARIFAS[h["fid"]]["apt"]} · {TARIFAS[h["fid"]]["regime"].lower()}</div></td>'
        f'<td class="v">{brl(TARIFAS[h["fid"]]["total"])}</td></tr>' for i, h in enumerate(hs, 1))
    vmin, vmax = TARIFAS[hs[0]["fid"]]["total"], TARIFAS[hs[-1]["fid"]]["total"]
    V = VIAGEM
    chip = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
    chips = "\n      ".join(chip.format(**c) for c in [
        dict(svg='<path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/>', n=str(len(hs)), t="Apart hotéis"),
        dict(svg='<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', n=str(V["noites"]), t="Noites"),
        dict(svg='<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.5"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M15 14.5c3 0 6 2 6 5.5"/>', n="2", t="Adultos"),
        dict(svg='<path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>', n="Dubai", t=""),
    ])
    capa = (ROOT / "capa.part.html").read_text() if (ROOT / "capa.part.html").exists() else ""
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · Apart hotéis em Dubai — Marly</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
{CSS}
</head>
<body>
<div class="page">
  <div class="brandbar"><img src="img/logo-green.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'"></div>

  <header class="hero">
    <div class="eyebrow">Hospedagem · apart hotéis</div>
    <h1>DUBAI</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Marly</b> · {(periodo() + " · ") if periodo() else ""}{V["hospedes"]} · apartamentos com cozinha, sem café da manhã</p>
    <div class="hero-img">{capa}</div>
    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>{len(hs)} opções de apart hotel em Dubai, apartamentos com cozinha · da mais barata para a mais cara</p>
        <p class="sm">Cotação emitida em <b>{EMISSAO}</b> · valores em reais, <b>total da estadia para 2 adultos</b>, sem café da manhã</p>
      </div>
      <div class="r"><div class="lbl">Contato</div><p>{TEL}</p></div>
    </div>
    <div class="gloss">
      {chips}
    </div>
  </header>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Hospedagem</span>
    <h2>Apart hotéis em Dubai</h2>
    <div class="accent-line"></div>
    <p class="lede">Apartamentos com cozinha, com a estrutura de hotel (recepção 24h, limpeza, piscina). {("Período: <b>" + periodo() + "</b>. ") if periodo() else ""}Tarifas <b>sem café da manhã</b> — a cozinha do apartamento permite preparar as refeições. Valores em reais, <b>total da estadia</b>, da opção mais barata para a mais cara.</p>
{cards}
  </section>

  <section class="section sh">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores em reais, total da estadia para {V["hospedes"]}, sem café da manhã. Escolher 1 opção. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
      <tr class="head-row"><td>Apart hotel</td><td class="v">Total</td></tr>
      <tr class="sec-row"><td colspan="2">{(periodo() + " · ") if periodo() else ""}{V["hospedes"]} · escolher 1</td></tr>
{linhas}
      <tr class="total-row"><td>Faixa de valores</td><td class="v">{brl(vmin)} – {brl(vmax)}</td></tr>
    </table></div>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p><b>Hospedagem</b>: em até 10x</p>
        <p class="sm">Condições confirmadas no fechamento.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b></p>
        <p class="sm">Check-in a partir das 14h ou 15h e check-out até as 12h, conforme o apart hotel.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Pago direto no apart hotel</h4>
      <ul>
        <li><b>Taxa municipal de turismo (Tourism Dirham)</b>: <b>não está inclusa</b> nos valores acima. É cobrada pelo apart hotel no check-in, por apartamento e por noite — em geral de AED 10 a AED 20 por noite, conforme a categoria (nas 12 noites, cerca de AED 120 a AED 240).</li>
        <li><b>Caução</b>: os apart hotéis pedem um depósito de garantia no check-in, devolvido no check-out após a vistoria do apartamento. Na maioria é de <b>AED 500</b> pela estadia, e vários cobram <b>em dinheiro</b>.</li>
        <li>No <b>Staybridge Suites</b>, a caução é de <b>AED 500 por dia</b> no estúdio, em dinheiro: nas 12 noites, <b>AED 6.000</b>, devolvidos no check-out após a vistoria.</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Passagens aéreas e transfers entre o aeroporto e o apart hotel</li>
        <li>Refeições não indicadas no regime de cada opção</li>
        <li>Seguro viagem</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>Para informações de cancelamento, <b>consulte-nos</b>.</li>
        <li>No <b>Staybridge Suites</b>, o hotel informa que o acesso às sacadas está restrito no momento: <b>sacada a confirmar</b> com o hotel.</li>
        <li>No check-in é preciso apresentar <b>passaporte</b> e <b>cartão de crédito</b> do titular da reserva.</li>
        <li>Brasileiros entram nos Emirados Árabes com isenção de visto para turismo, com passaporte válido por pelo menos 6 meses.</li>
        <li>Tarifas sujeitas a disponibilidade e alteração até a confirmação da reserva.</li>
        <li>Este documento não constitui confirmação ou reserva firme dos serviços descritos.</li>
      </ul>
    </div>
  </section>

  <footer class="footer">
    <img class="footlogo" src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'">
    <div class="contact">{TEL}<br>{ENDERECO}</div>
    <div class="fnote">*Nada reservado, apenas cotado.</div>
  </footer>
</div>
</body>
</html>
"""
    (ROOT / "src").mkdir(exist_ok=True)
    (ROOT / "src" / "index.html").write_text(html)
    print("ok", len(html.encode()))


if __name__ == "__main__":
    main()
