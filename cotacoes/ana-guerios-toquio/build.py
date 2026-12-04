#!/usr/bin/env python3
"""Gera src/index.html — hotéis em Tóquio (26 a 30/12/2026, 4 noites) e Hakone (17 a 19/01/2027, 2 noites) · Ana Carolina Guérios · 2 adultos.

Fonte: opções enviadas pela agência em 03/12/2026 (valores em BRL, total da estada, 1 quarto, 2 adultos, com café da manhã).
Ordem: da mais em conta para a mais cara; escolher 1.
Fotos: fotos/escolha.json (galerias da Booking.com classificadas por fotos/escolha.py e fotos/complemento.py).
Informações dos hotéis: Booking.com (03/12/2026), inclusive os avisos de obras publicados pelos próprios hotéis.
Pagamento: as mesmas condições da cotação de hotéis no Japão (até 10x sem acréscimos, 3% de desconto no Pix).
Voo (agência, 03/12/2026): JAL 2008, operado pela J-AIR (Embraer 190), Sapporo New Chitose (CTS) 15:05 → Osaka Itami (ITM) 17:10,
domingo 10/01/2027, econômica, tarifa Special Saver, bagagem de 20 kg · R$ 1.540,00 para 2 adultos em até 3x.
Hakone (agência, 04/12/2026): 17 a 19/01/2027, 2 noites, meia pensão (café da manhã e jantar), 1 quarto, 2 adultos, valores em BRL.
Hotel Indigo Hakone Gora: fotos e informações da Booking.com. Gora Kadan não está na Booking: fotos do Tripadvisor (as do próprio
hotel; a do café da manhã é de hóspede) e nota do Tripadvisor.
"""
import json
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
exec((ROOT / "css.part.py").read_text())

FOTOS = json.loads((ROOT / "fotos" / "escolha.json").read_text()) if (ROOT / "fotos" / "escolha.json").exists() else {}
EMISSAO = "03/12/2026"
CAPA = dict(
    url="https://upload.wikimedia.org/wikipedia/commons/thumb/d/d0/Illuminated_street_corner_at_blue_hour_-_facade_of_the_building_Fujiya_in_Ginza_Chuo-ku_Tokyo_Japan.jpg/1920px-Illuminated_street_corner_at_blue_hour_-_facade_of_the_building_Fujiya_in_Ginza_Chuo-ku_Tokyo_Japan.jpg",
    alt="Esquina de Ginza iluminada ao entardecer, em Tóquio",
    credito="Foto da capa: Basile Morin, CC BY-SA 4.0, via Wikimedia Commons")


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'
NOITES = 4
H = {
    "celestine": dict(fid="2197558", nome="Hotel The Celestine Ginza",
                      loc="Ginza 8-chome, a 3 min a pé da estação Shimbashi e 7 min da estação Ginza · 5★ · nota 8,7",
                      quarto="1 quarto Superior com cama queen", valor=15652.00,
                      bom="Todos os quartos têm banheira e chuveiro, roupão e chinelos. Concierge e restaurante no hotel. De Shimbashi sai trem direto para o aeroporto de Haneda.",
                      aviso="Aviso do hotel: há obras no prédio e no edifício vizinho até 2027–2028, inclusive de madrugada (dias úteis, das 2h às 7h; fins de semana e feriados, das 22h às 6h). Pode haver ruído."),
    "courtyard": dict(fid="822809", nome="Courtyard by Marriott Tokyo Station",
                      loc="Kyobashi, a 4 min a pé da Estação de Tóquio e 7 min de Ginza · 4★ · nota 7,9",
                      quarto="1 quarto Standard com cama de casal", valor=15971.00,
                      bom="Ao lado da Estação de Tóquio, de onde saem os trens-bala (shinkansen) e o Narita Express. Quartos com banheira, café da manhã em buffet e academia."),
    "royal": dict(fid="8425245", nome="The Royal Park Canvas Ginza Corridor",
                  loc="Ginza 6-chome, na Ginza Corridor, a rua de bares e restaurantes entre Ginza e Hibiya · 4★ · nota 8,5",
                  quarto="1 quarto Standard com cama de casal", valor=16716.00,
                  bom="Hotel de design, com restaurante italiano, bar e terraço. O café da manhã é italiano, servido no restaurante do hotel.",
                  aviso="Aviso do hotel: há obras de demolição e reconstrução no terreno vizinho até agosto de 2029, às vezes à noite. Pode haver ruído."),
}
ORD = ["celestine", "courtyard", "royal"]
assert [H[k]["valor"] for k in ORD] == sorted(H[k]["valor"] for k in ORD)
MIN, MAX = H[ORD[0]]["valor"], H[ORD[-1]]["valor"]
HK_NOITES = 2
HK = {
    "indigo": dict(fid="5159591", nome="Hotel Indigo Hakone Gora by IHG",
                   loc="Gora Onsen, à beira do rio Hayakawa, perto da estação de Gora · 5★ · nota 8,9",
                   quartos=[("Deluxe Twin Hillside com banho termal privativo (onsen) · 2 camas de solteiro", 6415.00),
                            ("Standard River View com banho termal privativo · 2 camas de solteiro, vista para o rio", 7780.00)],
                   bom="Hotel moderno no bairro termal de Gora. Os dois quartos cotados têm banho termal (onsen) privativo; o hotel tem ainda banhos termais públicos, sauna, restaurante e bar."),
    "kadan": dict(fid="ta304282", nome="Gora Kadan",
                  loc="Gora, a poucos minutos a pé da estação de Gora · ryokan de luxo · nota 4,3/5 no Tripadvisor",
                  quartos=[("Standard Room Type A · 2 futons de solteiro, quarto em estilo japonês", 13375.00),
                           ("Kadan Suite com banheira de hidromassagem e sauna a vapor · 2 futons de solteiro", 19630.00)],
                  bom="Ryokan tradicional, um dos mais conhecidos do Japão. Jantar kaiseki (a alta cozinha japonesa, servida em vários pratos) e café da manhã japonês. Dorme-se em futons sobre tatame."),
}
HK_ORD = ["indigo", "kadan"]
_hv = [v for k in HK_ORD for _, v in HK[k]["quartos"]]
assert _hv == sorted(_hv)
HMIN, HMAX = _hv[0], _hv[-1]
VOO = 1540.00
TMIN, TMAX = round(MIN + HMIN + VOO, 2), round(MAX + HMAX + VOO, 2)
assert (TMIN, TMAX) == (23607.00, 37886.00)
ARROW = '<svg class="arrow" width="30" height="12" viewBox="0 0 30 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M0 6h28M23 1l5 5-5 5"/></svg>'
voo = f"""    <div class="air">
      <div class="air-head"><div class="dir">Voo doméstico · Econômica</div><div class="route">Sapporo → Osaka · domingo, 10 de janeiro de 2027</div></div>
      <div class="leg"><div class="fl">Japan Airlines · JAL 2008<b>CTS → ITM</b>Sapporo (New Chitose) → Osaka (Itami)<br>voo direto · 2h05 · Embraer 190 · operado pela J-AIR</div><div class="rt"><div class="pt"><div class="code">CTS</div><div class="tm">10 jan · 15:05</div></div>{ARROW}<div class="pt"><div class="code">ITM</div><div class="tm">10 jan · 17:10</div></div></div><div class="cls">Econômica</div></div>
      <div class="air-foot"><span class="l">Bagagem despachada de 20 kg · Wi-Fi gratuito a bordo · em até 3x</span><div class="a"><div class="t">{brl(VOO)}</div><div class="p">para 2 adultos · {brl(VOO / 2)} por pessoa</div></div></div>
    </div>"""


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
    aviso = f'<div class="aviso">{h["aviso"]}</div>' if h.get("aviso") else ""
    return (f'        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span>{h["nome"]}<span class="loc2">{h["loc"]}</span></span></div>'
            f'<div class="hotel-price"><div class="v">{brl(h["valor"])}</div><div class="u">{NOITES} noites · 2 adultos</div></div></div>{galeria(h["fid"])}'
            f'<div class="hotel-room"><b>{h["quarto"]}</b><div class="bom">{h["bom"]}</div></div>'
            f'<div class="tags"><span class="tg ok">Café da manhã</span></div>{aviso}</div>')


def card_hk(k):
    h = HK[k]
    qs = "".join(f'<div class="qopt"><span>{q}</span><b>{brl(v)}</b></div>' for q, v in h["quartos"])
    return (f'        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span>{h["nome"]}<span class="loc2">{h["loc"]}</span></span></div>'
            f'<div class="hotel-price"><div class="u">a partir de</div><div class="v">{brl(h["quartos"][0][1])}</div><div class="u">{HK_NOITES} noites · 2 adultos</div></div></div>{galeria(h["fid"])}'
            f'<div class="hotel-room"><b>2 categorias de quarto cotadas · escolher 1</b>{qs}<div class="bom">{h["bom"]}</div></div>'
            f'<div class="tags"><span class="tg ok">Meia pensão · café da manhã e jantar</span></div></div>')


cards = "\n".join(card(k) for k in ORD)
cards_hk = "\n".join(card_hk(k) for k in HK_ORD)
rows_hk = "\n".join(f'      <tr><td><b>{HK[k]["nome"]}</b><div class="rm">{q} · meia pensão · {HK_NOITES} noites</div></td><td class="v">{brl(v)}</td></tr>' for k in HK_ORD for q, v in HK[k]["quartos"])
rows = "\n".join(f'      <tr><td><b>{H[k]["nome"]}</b><div class="rm">{H[k]["quarto"]} · café da manhã · {NOITES} noites</div></td><td class="v">{brl(H[k]["valor"])}</td></tr>' for k in ORD)
CHIP = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
chips = "\n      ".join(CHIP.format(**c) for c in [
    dict(svg='<path d="M21 12.8A9 9 0 1111.2 3a7 7 0 009.8 9.8z"/>', n=str(NOITES + HK_NOITES), t="Noites"),
    dict(svg='<circle cx="9" cy="7" r="3"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5"/><circle cx="17" cy="8" r="2.5"/>', n="2", t="Adultos"),
    dict(svg='<path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/>', n="2", t="Cidades"),
    dict(svg='<path d="M2 16l20-6-20-6 4 6-4 6z"/>', n="1", t="Voo Sapporo → Osaka"),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Tóquio, Hakone e voo para Osaka — Ana Carolina Guérios · Lusa Travel</title>
<meta property="og:title" content="Tóquio, Hakone e voo para Osaka — Ana Carolina Guérios">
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
    <h1>JAPÃO <span class="amp">·</span> TÓQUIO, HAKONE <span class="amp">&amp;</span> VOO PARA OSAKA</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Ana Carolina Guérios</b> · 2 adultos — <b>26 de dezembro de 2026 a 19 de janeiro de 2027</b></p>
    <div class="hero-img">
      <img src="{esc(CAPA["url"])}" alt="{esc(CAPA["alt"])}" referrerpolicy="no-referrer" onerror="this.style.display='none'">
    </div>
    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>Hotel em Tóquio de 26 a 30/12 (3 opções, com café da manhã) · voo de Sapporo para Osaka em 10/01 · hotel em Hakone de 17 a 19/01 (2 hotéis, 4 opções de quarto, com meia pensão) · 1 quarto para 2 adultos</p>
        <p class="sm">Cotação emitida em <b>{EMISSAO}</b> · valores em <b>reais</b>, totais para 2 adultos</p>
      </div>
      <div class="r"><div class="lbl">Contato</div><p>+55 41 99189-6076<br>Curitiba - PR</p></div>
    </div>
    <div class="gloss">
      {chips}
    </div>
  </header>

  <section class="section sh">
    <span class="eyebrow">Aéreo</span>
    <h2>Voo Sapporo → Osaka</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Voo direto da Japan Airlines, de Sapporo (aeroporto de New Chitose, o mais próximo de Niseko) para Osaka (aeroporto de Itami, o aeroporto doméstico da cidade). Valor para 2 adultos, com bagagem despachada de 20 kg.</p>
{voo}
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Hospedagem</span>
    <h2>Onde ficar</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Valores em reais, <b>total da estada para 2 adultos</b>. Em cada cidade, <b>escolher 1 opção</b>; da mais em conta para a mais cara.</p>
    <div class="city-block">
      <div class="city-head"><h3>Tóquio</h3><span class="dates">26 – 30 DEZ · 4 noites</span></div>
      <div class="hgrid">
{cards}
      </div>
    </div>
    <div class="city-block">
      <div class="city-head"><h3>Hakone</h3><span class="dates">17 – 19 JAN · 2 noites</span></div>
      <p class="note" style="margin:10px 0 16px">Hakone é a região de águas termais (onsen) perto do Monte Fuji, a cerca de 1h30 de trem de Tóquio. As 2 opções ficam em Gora, no alto do trem de montanha. <b>Meia pensão</b>: café da manhã e jantar incluídos. Total das 2 noites para 2 adultos; escolher 1 quarto.</p>
      <div class="hgrid">
{cards_hk}
      </div>
    </div>
  </section>

  <section class="section sh">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores totais para 2 adultos. Hotel em Tóquio com café da manhã e hotel em Hakone com meia pensão: escolher 1 opção em cada. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
      <tr class="head-row"><td>Tóquio · 26 a 30/12 · escolher 1</td><td class="v">2 adultos</td></tr>
{rows}
      <tr class="sec-row"><td colspan="2">Aéreo · 10/01/2027</td></tr>
      <tr><td><b>Sapporo → Osaka · JAL 2008</b><div class="rm">econômica · bagagem de 20 kg · em até 3x</div></td><td class="v">{brl(VOO)}</td></tr>
      <tr class="sec-row"><td colspan="2">Hakone · 17 a 19/01 · escolher 1</td></tr>
{rows_hk}
      <tr class="total-row"><td>Total · Tóquio + voo + Hakone</td><td class="v">{brl(TMIN)} – {brl(TMAX)[3:]}</td></tr>
    </table></div>
    <div class="flval"><span class="lbl">Tóquio + voo para Osaka + Hakone · 2 adultos</span><div class="amt"><div class="t">{brl(TMIN)} a {brl(TMAX)}</div><div class="p">conforme os hotéis escolhidos</div></div></div>
    <p class="note"><b>Como é calculado:</b> 1 hotel em Tóquio ({brl(MIN)} a {brl(MAX)}) + voo Sapporo → Osaka ({brl(VOO)}) + 1 quarto em Hakone ({brl(HMIN)} a {brl(HMAX)}).</p>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p><b>Hotéis</b>: em <b>até 10x sem acréscimos</b> · <b>Pix</b> com <b>3% de desconto</b></p>
        <p><b>Voo</b>: em <b>até 3x</b></p>
        <p class="sm">Os valores finais são confirmados na data do fechamento, de acordo com o câmbio do dia.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b></p>
        <p class="sm">Hotel: total da estada para 1 quarto e 2 adultos. Voo: total para 2 adultos. Sujeitos a disponibilidade até a reserva e a emissão.</p>
      </div>
    </div>
    <div class="obs">
      <h4>Não inclui</h4>
      <ul>
        <li>Aéreo internacional, trens, traslados e passeios</li>
        <li>Imposto local de hospedagem de Tóquio e taxa de banho termal (onsen) de Hakone, cobrados por pessoa e por noite e pagos diretamente no hotel</li>
        <li>Refeições além das incluídas (café da manhã em Tóquio; café da manhã e jantar em Hakone) e bebidas</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>The Celestine e The Royal Park Canvas ficam em Ginza, a poucos minutos a pé um do outro; o Courtyard fica em Kyobashi, ao lado da Estação de Tóquio, a 7 minutos a pé de Ginza.</li>
        <li>The Celestine e The Royal Park Canvas informam obras na vizinhança, que podem causar ruído (detalhes em cada hotel).</li>
        <li><b>Voo:</b> tarifa promocional da JAL (Special Saver), com regras restritas para alteração e cancelamento. Bagagem despachada de 20 kg. Em Osaka, o aeroporto de Itami fica a cerca de 30 minutos de ônibus do centro (Umeda).</li>
        <li>Check-in a partir das 15h; check-out às 11h (Royal Park Canvas) ou 12h (Celestine e Courtyard).</li>
        <li><b>Hakone:</b> no Gora Kadan, ryokan tradicional, dorme-se em futons sobre tatame e o jantar kaiseki tem horário marcado; por isso, o ideal é chegar até o fim da tarde. No Hotel Indigo, o check-in é a partir das 15h e o check-out às 11h.</li>
        <li>Este documento não constitui confirmação ou reserva firme dos serviços descritos.</li>
      </ul>
    </div>
  </section>

  <footer class="footer">
    <img class="footlogo" src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'">
    <div class="contact">+55 41 99189-6076<br>Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR</div>
    <div class="fnote">*Nada reservado, apenas cotado.</div>
    <div class="credit">{CAPA["credito"]}</div>
    <div class="credit">Fotos dos hotéis: Booking.com; Gora Kadan: Tripadvisor</div>
  </footer>
</div>
</body>
</html>
"""
(ROOT / "src").mkdir(exist_ok=True)
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()), {k: len(FOTOS.get(d[k]["fid"], {}).get("fotos", [])) for d, o in ((H, ORD), (HK, HK_ORD)) for k in o})
