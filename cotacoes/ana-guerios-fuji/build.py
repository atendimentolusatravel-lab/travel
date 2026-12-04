#!/usr/bin/env python3
"""Gera src/index.html — hotéis no Monte Fuji · Ana Carolina Guérios · 2 adultos · 17 a 19/01/2027 (2 noites).

Fonte: opções enviadas pela agência em 04/12/2026 (valores em BRL, total da estada, 1 quarto, 2 adultos).
Cada hotel tem 1 categoria de quarto com 2 regimes: café da manhã ou meia pensão (café da manhã e jantar).
Ordem: do mais em conta para o mais caro; escolher 1 hotel e 1 regime.
Fotos: fotos/escolha.json (galerias da Booking.com classificadas por fotos/escolha.py e fotos/complemento.py).
Informações dos hotéis: Booking.com (04/12/2026).
Pagamento: as mesmas condições das cotações de hotéis no Japão (até 10x sem acréscimos, 3% de desconto no Pix).
"""
import json
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
exec((ROOT / "css.part.py").read_text())

FOTOS = json.loads((ROOT / "fotos" / "escolha.json").read_text()) if (ROOT / "fotos" / "escolha.json").exists() else {}
EMISSAO = "04/12/2026"
CAPA = dict(
    url="https://upload.wikimedia.org/wikipedia/commons/thumb/7/71/12-Chureito-pagoda-and-Mount-Fuji-Japan_%2829677439878%29.jpg/1280px-12-Chureito-pagoda-and-Mount-Fuji-Japan_%2829677439878%29.jpg",
    alt="O pagode Chureito e o Monte Fuji, em Fujiyoshida",
    credito="Foto da capa: pagode Chureito e o Monte Fuji, Dang Son, Wikimedia Commons, CC0")


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'
NOITES = 2
CAFE, MEIA = "Café da manhã", "Meia pensão · café da manhã e jantar"
H = {
    "mystays": dict(fid="1938830", nome="HOTEL MYSTAYS Fuji Onsen Resort",
                    loc="Fujiyoshida, a 10 min a pé do Fuji-Q Highland e a 2 km do Lago Kawaguchi · 4★ · nota 8,5",
                    quarto="1 quarto Standard Double com vista para o Monte Fuji · cama de casal",
                    opcoes=[(CAFE, 2745.00), (MEIA, 4165.00)],
                    bom="Banhos termais (onsen) interno e ao ar livre, abertos das 5h às 10h e das 15h às 23h. "
                        "O restaurante Chef's Recipe serve café da manhã e jantar em buffet, com ingredientes da região."),
    "sasa": dict(fid="9198259", nome="Fujisan Onsen Bessho Sasa",
                 loc="Fujiyoshida, na região de Kamiyoshida · 5★ · nota 9,5",
                 quarto="1 quarto Western Mountain View: estilo ocidental, com camas, vista para o Monte Fuji e banheira privativa ao ar livre",
                 opcoes=[(CAFE, 12213.00), (MEIA, 12772.00)],
                 bom="Hotel de luxo com águas termais (Fujisan Onsen). O quarto cotado tem banheira ao ar livre só para vocês, com vista para o Fuji. "
                     "Nota 9,5 dos hóspedes na Booking."),
}
ORD = ["mystays", "sasa"]
_v = [v for k in ORD for _, v in H[k]["opcoes"]]
assert _v == sorted(_v)
MIN, MAX = _v[0], _v[-1]
assert (MIN, MAX) == (2745.00, 12772.00)


def galeria(fid):
    fotos = FOTOS.get(fid, {}).get("fotos", [])[:6]
    imgs = []
    for u in fotos:
        u, _, pos = u.partition("|")
        st = ' style="object-position:center top"' if pos == "top" else ""
        imgs.append(f'<img src="{esc(u)}" alt="Foto do hotel" loading="lazy" referrerpolicy="no-referrer"{st} onerror="this.style.display=\'none\'">')
    return f'<div class="hgal six">{"".join(imgs)}</div>' if imgs else ""


def card(k):
    h = H[k]
    qs = "".join(f'<div class="qopt"><span>{r}</span><b>{brl(v)}</b></div>' for r, v in h["opcoes"])
    return (f'        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span>{h["nome"]}<span class="loc2">{h["loc"]}</span></span></div>'
            f'<div class="hotel-price"><div class="u">a partir de</div><div class="v">{brl(h["opcoes"][0][1])}</div><div class="u">{NOITES} noites · 2 adultos</div></div></div>{galeria(h["fid"])}'
            f'<div class="hotel-room"><b>{h["quarto"]}</b>{qs}<div class="bom">{h["bom"]}</div></div>'
            f'<div class="tags"><span class="tg ok">Café da manhã</span> <span class="tg ok">ou meia pensão</span></div></div>')


cards = "\n".join(card(k) for k in ORD)
rows = "\n".join(f'      <tr><td><b>{H[k]["nome"]}</b><div class="rm">{H[k]["quarto"].split(":")[0].split(" · ")[0]} · {r.lower()} · {NOITES} noites</div></td><td class="v">{brl(v)}</td></tr>'
                 for k in ORD for r, v in H[k]["opcoes"])
CHIP = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
chips = "\n      ".join(CHIP.format(**c) for c in [
    dict(svg='<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>', n=str(NOITES), t="Noites"),
    dict(svg='<circle cx="9" cy="7" r="3"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5"/><circle cx="17" cy="8" r="2.5"/>', n="2", t="Adultos"),
    dict(svg='<path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/>', n="2", t="Hotéis"),
    dict(svg='<path d="M3 20l6-10 4 6 3-4 5 8z"/>', n="1", t="Vista para o Fuji"),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Monte Fuji — Ana Carolina Guérios · Lusa Travel</title>
<meta property="og:title" content="Hotéis no Monte Fuji — Ana Carolina Guérios">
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
    <h1>JAPÃO <span class="amp">·</span> MONTE FUJI</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Ana Carolina Guérios</b> · 2 adultos — <b>17 a 19 de janeiro de 2027</b></p>
    <div class="hero-img">
      <img src="{esc(CAPA["url"])}" alt="{esc(CAPA["alt"])}" referrerpolicy="no-referrer" onerror="this.style.display='none'">
    </div>
    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>Hotel em Fujiyoshida, aos pés do Monte Fuji, por 2 noites · 2 opções de hotel, ambas com quarto com vista para o Fuji · cada uma com café da manhã ou meia pensão · 1 quarto para 2 adultos</p>
        <p class="sm">Cotação emitida em <b>{EMISSAO}</b> · valores em <b>reais</b>, totais para 2 adultos</p>
      </div>
      <div class="r"><div class="lbl">Contato</div><p>+55 41 99189-6076<br>Curitiba - PR</p></div>
    </div>
    <div class="gloss">
      {chips}
    </div>
  </header>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Hospedagem</span>
    <h2>Onde ficar no Monte Fuji</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Valores em reais, <b>total das 2 noites para 2 adultos</b>. <b>Escolher 1 hotel</b> e o regime: só café da manhã ou meia pensão (café da manhã e jantar). Do mais em conta para o mais caro.</p>
    <div class="city-block">
      <div class="city-head"><h3>Monte Fuji · Fujiyoshida</h3><span class="dates">17 – 19 JAN · 2 noites</span></div>
      <p class="note" style="margin:10px 0 16px">Fujiyoshida é a cidade aos pés do Monte Fuji, vizinha do Lago Kawaguchi, onde fica o pagode Chureito da foto de capa. Em janeiro o céu costuma estar limpo, a melhor época para ver o Fuji.</p>
      <div class="hgrid">
{cards}
      </div>
    </div>
  </section>

  <section class="section sh">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores totais para 2 adultos, 2 noites. Escolher 1 opção. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
      <tr class="head-row"><td>Monte Fuji · 17 a 19/01 · escolher 1</td><td class="v">2 adultos</td></tr>
{rows}
      <tr class="total-row"><td>Total · hotel no Monte Fuji</td><td class="v">{brl(MIN)} – {brl(MAX)[3:]}</td></tr>
    </table></div>
    <div class="flval"><span class="lbl">Hotel no Monte Fuji · 2 noites · 2 adultos</span><div class="amt"><div class="t">{brl(MIN)} a {brl(MAX)}</div><div class="p">conforme o hotel e o regime escolhidos</div></div></div>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>Em <b>até 10x sem acréscimos</b> · <b>Pix</b> com <b>3% de desconto</b></p>
        <p class="sm">Os valores finais são confirmados na data do fechamento, de acordo com o câmbio do dia.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b></p>
        <p class="sm">Total da estada para 1 quarto e 2 adultos. Sujeito a disponibilidade até a reserva.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Não inclui</h4>
      <ul>
        <li>Aéreo, trens, traslados e passeios</li>
        <li>Taxas locais de hospedagem e de banho termal, quando cobradas por pessoa e por noite e pagas diretamente no hotel</li>
        <li>Bebidas e refeições além das incluídas no regime escolhido</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>Os dois hotéis ficam em Fujiyoshida, perto do Lago Kawaguchi e do Fuji-Q Highland.</li>
        <li><b>MYSTAYS:</b> check-in a partir das 15h; check-out às 11h. Jantar da meia pensão em buffet, das 18h às 21h.</li>
        <li><b>Bessho Sasa:</b> check-in das 14h30 às 18h, por isso é preciso informar o horário de chegada; check-out às 11h. Hóspedes com tatuagens visíveis não podem usar as áreas comuns de banho (a banheira do quarto é privativa).</li>
        <li>A vista do Monte Fuji depende do tempo no dia.</li>
        <li>Este documento não constitui confirmação ou reserva firme dos serviços descritos.</li>
      </ul>
    </div>
  </section>

  <footer class="footer">
    <img class="footlogo" src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'">
    <div class="contact">+55 41 99189-6076<br>Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR</div>
    <div class="fnote">*Nada reservado, apenas cotado.</div>
    <div class="credit">{CAPA["credito"]}</div>
    <div class="credit">Fotos dos hotéis: Booking.com</div>
  </footer>
</div>
</body>
</html>
"""
(ROOT / "src").mkdir(exist_ok=True)
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()), {k: len(FOTOS.get(H[k]["fid"], {}).get("fotos", [])) for k in ORD})
