#!/usr/bin/env python3
"""Gera src/index.html — Antártida (aéreo-cruzeiro sem o Drake) · Daniela dos Santos · 2 adultos.

Fonte: proposta em PDF enviada pela agência em 22/12/2026 (refeita no padrão LusaTravel; o PDF não entra no repositório).
Valores do PDF, em USD por pessoa (cabine dupla), convertidos a USD 1 = R$ 5,90 (22/12/2026):
- Opção 1 · 27/02 a 06/03/2027 · Magellan Discoverer · expedição DIS19 · Deluxe Veranda: USD 23.795,00
- Opção 2 · 20/02 a 27/02/2027 · Magellan Explorer · expedição MAG25 · Deluxe Veranda: USD 25.495,00 (sem aéreo)
- Noite de chegada em Punta Arenas (Hotel Cabo de Hornos + traslado): USD 190,00 nas duas opções
- Aéreo LATAM Premium Economy GRU–PUQ–GRU via Santiago (só opção 1): USD 1.333,71
Totais por pessoa: USD 25.318,71 (opção 1) e USD 25.685,00 (opção 2). Conferidos contra o PDF (R$ 298.760,78 e R$ 303.083,00 o casal).
Fotos: do próprio PDF (navios, cabines, paisagens) e do hotel (Booking.com e Tripadvisor), servidas pelo jsDelivr no commit IMG_COMMIT.
"""
import os
import pathlib
from decimal import Decimal as D, ROUND_HALF_UP

ROOT = pathlib.Path(__file__).parent
IMG_COMMIT = os.environ.get("IMG_COMMIT", "")
IMG = (f"https://cdn.jsdelivr.net/gh/atendimentolusatravel-lab/travel@{IMG_COMMIT}/cotacoes/daniela-santos-antartida/src/img/"
       if IMG_COMMIT else "img/")
CSS = (ROOT / "style.part.css").read_text() + """
.hero-img{height:360px}
.shipgal.two{grid-template-columns:1fr 1fr}
.cabimg img{aspect-ratio:16/7}
.cab .cabhd .exp{font-size:.78rem;opacity:.9;margin-top:4px}
.cab .warn{display:inline-block;margin-top:10px;font-size:.64rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8a2d12;background:#fbe3dc;border:1px solid #f0c4b6;border-radius:12px;padding:3px 10px}
.cab .ok2{display:inline-block;margin-top:10px;font-size:.64rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--green-dark);background:#eef2e6;border:1px solid #dde5cf;border-radius:12px;padding:3px 10px}
.why{display:grid;grid-template-columns:1.1fr 1fr;gap:22px;align-items:center;margin-top:22px}
.why img{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:12px;display:block;background:#eceadf}
.datas{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:22px}
.dt-card{background:#fff;border:1px solid var(--line);border-radius:14px;box-shadow:var(--shadow);padding:18px 22px}
.dt-card .k{display:inline-block;font-size:.62rem;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:#fff;background:var(--green);border-radius:10px;padding:3px 10px}
.dt-card .d{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.7rem;font-weight:700;color:var(--green-dark);margin-top:8px;line-height:1.1}
.dt-card p{font-size:.86rem;color:var(--muted);margin-top:6px}
.cmp td.v{min-width:150px}
.cmp .tot td{background:var(--green);color:#fff;font-weight:700}
.cmp .tot td.v{color:#fff;font-family:'Cormorant Garamond',serif;font-size:1.35rem}
.cmp .brl td{background:#eef2e6;font-weight:600}
.flval .amt .t small{font-family:'Poppins',sans-serif;font-size:.72rem;font-weight:500;opacity:.9}
.canc{width:100%;border-collapse:collapse;margin-top:8px;font-size:.84rem;min-width:0}
.canc td{padding:8px 10px;border-bottom:1px solid var(--line)}
.canc td.v{text-align:right;font-weight:700;color:var(--green-dark)}
.wide{width:100%;aspect-ratio:21/6;object-fit:cover;border-radius:12px;display:block;margin-top:22px;background:#eceadf}
@media(max-width:720px){.why,.datas{grid-template-columns:1fr}.wide{aspect-ratio:16/7}}
"""

CAMBIO = D("5.90")
EMISSAO = "22/12/2026"
C2 = D("0.01")


def q(x):
    return D(x).quantize(C2, ROUND_HALF_UP)


def brl(x):
    return "R$ " + f"{q(x):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def usd(x):
    return "USD " + f"{q(x):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


# valores por pessoa em USD (PDF)
EXP1, EXP2 = D("23795.00"), D("25495.00")
NOITE = D("190.00")
AEREO = D("1333.71")
PP1, PP2 = EXP1 + NOITE + AEREO, EXP2 + NOITE
assert (PP1, PP2) == (D("25318.71"), D("25685.00"))
# casal em BRL
R = {k: q(v * 2 * CAMBIO) for k, v in dict(exp1=EXP1, exp2=EXP2, noite=NOITE, aereo=AEREO).items()}
T1, T2 = R["exp1"] + R["noite"] + R["aereo"], R["exp2"] + R["noite"]
assert (T1, T2) == (D("298760.78"), D("303083.00")), (T1, T2)
assert q(PP1 * 2 * CAMBIO) == T1 and q(PP2 * 2 * CAMBIO) == T2
CAIAQUE, RAQUETE = D("995"), D("85")
# terrestre da opção 1 (expedição + noite de chegada) parcelado: valor informado pela agência em 22/12/2026
TERR1 = R["exp1"] + R["noite"]
assert TERR1 == D("283023.00")
TERR1_PARC = D("333000.00")
TERR1_N = 10
TERR1_PARCELA = q(TERR1_PARC / TERR1_N)
T1_PARC = TERR1_PARC + R["aereo"]

ARROW = '<div class="arrow"><svg width="34" height="12" viewBox="0 0 34 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M0 6h32M27 1l5 5-5 5"/></svg></div>'
CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'


def leg(cia, voo, o, d_, no, nd, t0, t1, dur, extra=""):
    return (f'      <div class="leg"><div class="fl">LATAM · {voo}<b>{o} → {d_}</b>{no} → {nd}{extra}</div>'
            f'<div class="rt"><div class="pt"><div class="code">{o}</div><div class="tm">{no} · {t0}</div></div>{ARROW}'
            f'<div class="pt"><div class="code">{d_}</div><div class="tm">{nd} · {t1}</div></div></div>'
            f'<div class="cls"><b>Premium Economy</b>{dur}</div></div>')


def cnx(t):
    return f'      <div class="cnx">{CLOCK}{t}</div>'


aereo = f"""
    <div class="air">
      <div class="air-head"><div class="dir">Ida · sexta, 26 fev · total 12h10</div><div class="route">São Paulo → Punta Arenas</div></div>
{leg("LATAM", "LA 8154", "GRU", "SCL", "São Paulo", "Santiago", "26 fev 10:40", "26 fev 14:55", "4h15")}
{cnx("Conexão em Santiago · 4h30")}
{leg("LATAM", "LA 93", "SCL", "PUQ", "Santiago", "Punta Arenas", "26 fev 19:25", "26 fev 22:50", "3h25")}
    </div>
    <div class="air">
      <div class="air-head"><div class="dir">Volta · sábado, 6 mar · total 11h57 · chega domingo, 7 mar</div><div class="route">Punta Arenas → São Paulo</div></div>
{leg("LATAM", "LA 312", "PUQ", "SCL", "Punta Arenas", "Santiago", "6 mar 17:13", "6 mar 21:59", "4h46", " · 1 parada")}
{cnx("Conexão em Santiago · 3h11 · voo de madrugada")}
{leg("LATAM", "LA 8055", "SCL", "GRU", "Santiago", "São Paulo", "7 mar 01:10", "7 mar 05:10", "4h00")}
      <div class="air-foot"><span class="lbl">LATAM · Premium Economy · São Paulo ⇄ Punta Arenas via Santiago · 2 adultos · {usd(AEREO)} por pessoa</span><span class="val">{brl(R["aereo"])}</span></div>
    </div>"""


def cab(cat, navio, exp, img, preco_pp, inc, selo):
    casal = q(preco_pp * 2 * CAMBIO)
    lis = "".join(f"<li>{i}</li>" for i in inc)
    return f"""      <div class="cab">
        <div class="cabhd"><div class="cabcat">{cat}</div><div class="cabname">{navio}</div><div class="exp">{exp}</div></div><div class="cabimg"><img src="{IMG}{img}" alt="Cabine Deluxe Veranda · {navio}" loading="lazy"></div>
        <div class="cabbody">
          <div class="cabprice"><div class="v">{brl(casal)}</div><div class="u">o casal · {brl(q(preco_pp * CAMBIO))} por pessoa · {usd(preco_pp)} por pessoa</div></div>
          <ul class="cabinc">{lis}</ul>
          {selo}
        </div>
      </div>"""


cabines = "\n".join([
    cab("Opção 1 · 27/02 a 06/03/2027", "Magellan Discoverer", "Expedição DIS19 · navio novo, em operação desde 2026", "cabine-discoverer.jpg", EXP1,
        ["Cabine <b>Deluxe Veranda</b>, 26 m², com <b>varanda privativa</b> e área de estar",
         "Cama <b>king size</b> (pode ser separada em duas de solteiro)",
         "Lounge panorâmico, sauna com vista e pista de caminhada de 360° no deck superior",
         "<b>Com aéreo</b> de São Paulo incluído nesta opção"],
        '<span class="warn">Restam só 3 cabines nesta categoria</span>'),
    cab("Opção 2 · 20/02 a 27/02/2027", "Magellan Explorer", "Expedição MAG25 · em operação desde 2019", "cabine-explorer.jpg", EXP2,
        ["Cabine <b>Deluxe Veranda</b>, 22 m², com <b>varanda privativa</b> e área de estar",
         "Duas camas de solteiro que formam uma <b>king size</b>",
         "Lounge de observação envidraçado, bar e deck de proa aberto aos hóspedes",
         "<b>Sem aéreo</b>: a passagem até Punta Arenas fica à parte"],
        '<span class="ok2">Cabines disponíveis nesta categoria</span>'),
])

HOTEL_FOTOS = "".join(f'<img src="{IMG}hotel/{i}.jpg" alt="Hotel Cabo de Hornos" loading="lazy">' for i in range(1, 7))


def dia(d, m, w, cidade, titulo, itens, alt=""):
    lis = "".join(f"<li>{i}</li>" for i in itens)
    altp = f'<p style="margin-bottom:4px"><b>Opção 2:</b> {alt}</p>' if alt else ""
    return (f'    <div class="dayrow"><div class="daynum"><div class="d">{d}</div><div class="m">{m}</div><div class="w">{w}</div></div>'
            f'<div class="daybody"><span class="city">{cidade}</span><h4>{titulo}</h4>{altp}<ul>{lis}</ul></div></div>')


Q, S = '<span class="tag-q">cotado</span>', '<span class="tag-s">sugestão</span>'
roteiro = "\n".join([
    dia("26", "FEV", "sexta", "São Paulo → Punta Arenas", "Chegada · noite extra antes do programa", [
        f"10:40 · voo LA 8154 de Guarulhos, conexão em Santiago {Q}",
        f"22:50 · chegada a Punta Arenas, traslado e noite no Hotel Cabo de Hornos {Q}"],
        "sexta, 19/02 · aéreo por conta própria; traslado e noite no Hotel Cabo de Hornos incluídos"),
    dia("27", "FEV", "sábado", "Punta Arenas", "Dia 1 · início da expedição", [
        f"Manhã livre: centro histórico, Plaza Muñoz Gamero e a orla do Estreito de Magalhães {S}",
        f"Até as 14h: apresentação obrigatória em Punta Arenas {Q}",
        f"Tarde: briefing, entrega das botas impermeáveis e jantar de boas-vindas na Explorers House {Q}",
        f"Noite no Hotel Cabo de Hornos {Q}"], "sábado, 20/02"),
    dia("28", "FEV", "domingo", "Punta Arenas → Antártida", "Dia 2 · voo para a Ilha Rei George", [
        f"Voo de cerca de 2 horas até a Ilha Rei George, nas Shetland do Sul {Q}",
        f"Embarque no navio já na Antártida e primeiras horas de navegação entre icebergs {Q}"], "domingo, 21/02"),
    dia("01–04", "MAR", "seg a qui", "Península Antártica", "Dias 3 a 6 · a bordo", [
        f"Navegação pelas Shetland do Sul e pela costa oeste da Península Antártica {Q}",
        f"Desembarques diários de Zodiac com guias polares: colônias de pinguins, focas, baleias e caminhadas na neve, se o tempo permitir {Q}",
        f"Palestras a bordo e pensão completa {Q}",
        f"Opcionais: caiaque (reserva antecipada) e caminhada com raquetes de neve (reserva a bordo) {S}"], "segunda a quinta, 22 a 25/02"),
    dia("05", "MAR", "sexta", "Antártida → Punta Arenas", "Dia 7 · volta ao continente", [
        f"Voo da Ilha Rei George para Punta Arenas {Q}",
        f"Traslado e noite no Hotel Cabo de Hornos {Q}",
        f"Jantar livre em Punta Arenas {S}"], "sexta, 26/02"),
    dia("06", "MAR", "sábado", "Punta Arenas → São Paulo", "Dia 8 · fim da expedição", [
        f"Café da manhã e traslado ao aeroporto {Q}",
        f"17:13 · voo LA 312 para Santiago; 01:10 · LA 8055 para Guarulhos {Q}"], "sábado, 27/02 · aéreo por conta própria"),
    dia("07", "MAR", "domingo", "São Paulo", "Chegada a Guarulhos", [
        f"05:10 · pouso em Guarulhos {Q}"]),
])

usd_rows = [
    ("Expedição Classic Antarctica Air-Cruise", "8 dias · cabine Deluxe Veranda · 5 noites a bordo", R["exp1"], R["exp2"], EXP1, EXP2),
    ("Noite de chegada em Punta Arenas", "Hotel Cabo de Hornos + traslado", R["noite"], R["noite"], NOITE, NOITE),
    ("Aéreo LATAM · Premium Economy", "São Paulo ⇄ Punta Arenas via Santiago", R["aereo"], None, AEREO, None),
]
linhas = "\n".join(
    f'      <tr><td><b>{a}</b><div class="rm">{b}</div></td><td class="v">{brl(v1)}<div class="rm">{usd(u1)} p/ pessoa</div></td>'
    f'<td class="v">{brl(v2) if v2 is not None else "Não incluído"}<div class="rm">{usd(u2) + " p/ pessoa" if u2 is not None else "aéreo à parte"}</div></td></tr>'
    for a, b, v1, v2, u1, u2 in usd_rows)

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · Antártida — Daniela dos Santos</title>
<meta property="og:title" content="Antártida · aéreo-cruzeiro — Daniela dos Santos">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>
{CSS}
</style>
</head>
<body>
<div class="page">

  <div class="brandbar"><img class="brandlogo" src="img/logo-green.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'"></div>

  <header class="hero">
    <div class="eyebrow">Cotação para sua viagem</div>
    <h1>PUNTA ARENAS <span class="amp">&amp;</span> ANTÁRTIDA</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Daniela dos Santos</b> · 2 adultos · aéreo-cruzeiro sem o Drake — <b>26/02 a 07/03/2027</b> ou <b>19/02 a 27/02/2027</b></p>

    <div class="hero-img">
      <img src="{IMG}capa.jpg" alt="Geleiras da Península Antártica" onerror="this.style.display='none'">
      <div class="cap">
        <div class="k">Rota da viagem</div>
        <div class="t">São Paulo → Santiago → Punta Arenas → Ilha Rei George → Península Antártica</div>
      </div>
    </div>

    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes da viagem</div>
        <p>2 adultos em cabine dupla · 2 datas para escolher · 8 noites, 5 delas a bordo · navio de no máximo 88 hóspedes</p>
        <p class="muted" style="margin-top:8px;font-size:.86rem">Cotação emitida em <b>{EMISSAO}</b> · valores da operadora em <b>dólar</b>, convertidos para <b>BRL</b> · Dólar: <b>USD 1 = R$ 5,90 · 22/12/2026</b></p>
      </div>
      <div class="r">
        <div class="lbl">Contato</div>
        <p>+55 41 99189-6076</p>
      </div>
    </div>

    <div class="gloss">
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="9" cy="7" r="3"/><circle cx="16" cy="8" r="2.5"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5M15 20c0-2 .8-3.4 2-4"/></svg></span><b>2</b>&nbsp;Adultos</div>
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/></svg></span><b>2</b>&nbsp;Datas</div>
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.8A9 9 0 1111.2 3"/><path d="M21 3v5h-5"/></svg></span><b>8</b>&nbsp;Noites</div>
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 17l2 3h14l2-3"/><path d="M5 17V11h14v6"/><path d="M9 11V6h6v5"/></svg></span><b>5</b>&nbsp;Noites a bordo</div>
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M2 16l20-6-7 9z"/><path d="M9 14l2 5"/></svg></span><b>0</b>&nbsp;Dias no Drake</div>
    </div>
  </header>

  <!-- ===== RESUMO DO ROTEIRO ===== -->
  <section class="section sh">
    <span class="eyebrow">Resumo</span>
    <h2>Duas datas, a mesma expedição</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">A expedição é a mesma nas duas opções: 8 dias e 7 noites, com 5 noites a bordo. Muda a data, o navio e o aéreo (incluído só na opção 1). <b>Escolher 1 opção.</b></p>
    <div class="datas">
      <div class="dt-card"><span class="k">Opção 1</span><div class="d">26/02 → 07/03/2027</div><p>Expedição DIS19 · 27/02 a 06/03 · <b>Magellan Discoverer</b> (navio novo) · <b>com aéreo</b> de São Paulo</p></div>
      <div class="dt-card"><span class="k">Opção 2</span><div class="d">19/02 → 27/02/2027</div><p>Expedição MAG25 · 20/02 a 27/02 · <b>Magellan Explorer</b> · <b>sem aéreo</b></p></div>
    </div>
    <div class="tl">
      <div class="tl-item"><div class="tl-num">1</div><div>
        <div class="tl-city">Punta Arenas</div><div class="tl-country">Chile</div>
        <div class="tl-meta">noite de chegada + dia 1 da expedição · briefing e jantar de boas-vindas</div></div>
        <div class="tl-nights">2<span>Noites</span></div></div>
      <div class="tl-item"><div class="tl-num">2</div><div>
        <div class="tl-city">Península Antártica</div><div class="tl-country">Antártida</div>
        <div class="tl-meta">voo de cerca de 2 horas até a Ilha Rei George · embarque direto no navio</div></div>
        <div class="tl-nights">5<span>A bordo</span></div></div>
      <div class="tl-item"><div class="tl-num">3</div><div>
        <div class="tl-city">Punta Arenas</div><div class="tl-country">Chile</div>
        <div class="tl-meta">voo de volta da Antártida · última noite antes do voo para casa</div></div>
        <div class="tl-nights">1<span>Noite</span></div></div>
    </div>
    <div class="why">
      <div class="pkg-note" style="margin-top:0"><b>Por que o aéreo-cruzeiro.</b> Em vez de dois dias de navegação pela Passagem de Drake em cada sentido, vocês voam de Punta Arenas direto para a Ilha Rei George e embarcam no navio já na Antártida. Menos tempo em mar aberto, mais tempo no gelo e nenhuma travessia pelo trecho de mar mais temido do planeta.</div>
      <img src="{IMG}aviao.jpg" alt="Avião na pista da Ilha Rei George" loading="lazy">
    </div>
  </section>

  <!-- ===== AÉREO ===== -->
  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Passagens aéreas · opção 1</span>
    <h2>Aéreo · LATAM</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">LATAM em <b>Premium Economy</b>, ida e volta via Santiago. Incluído <b>só na opção 1</b>. Valor em <b>BRL para 2 adultos</b>, convertido de dólar. Parcelável em <b>até 4x</b>.</p>
{aereo}
    <p class="note"><b>Bagagem:</b> 1 mala despachada por pessoa nos voos LATAM. No voo fretado para a Antártida, o limite é de <b>25 kg por pessoa</b> (20 kg despachados + 5 kg de mão). Na opção 2, o aéreo até Punta Arenas não está cotado.</p>
  </section>

  <!-- ===== CRUZEIRO DE EXPEDIÇÃO ===== -->
  <section class="section sh">
    <span class="eyebrow">Expedição</span>
    <h2>Classic Antarctica Air-Cruise</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Operadora <b>Antarctica21</b> · 8 dias e 7 noites · 5 noites a bordo em <b>pensão completa</b>. Valores em <b>BRL para o casal</b> e por pessoa, cabine dupla. <b>Escolher 1 opção.</b> Pagamento <b>à vista via PIX</b>; na opção 1, a expedição com a noite de chegada também pode ser parcelada em <b>até 10x</b> (valor no resumo).</p>

    <div class="shipbox">
      <div class="shipname">Antártida · Península Antártica</div>
      <p style="margin-top:8px;font-size:.92rem;color:var(--ink)">Entre fevereiro e março a temporada está madura: os filhotes de pinguim já exploram as colônias, as baleias-jubarte se alimentam perto da costa e a neve recua o bastante para caminhadas mais longas em terra. Todos os dias, se o tempo permitir, os botes Zodiac levam vocês ao gelo e às colônias com guias polares; entre um desembarque e outro, palestras a bordo explicam o que vocês acabaram de ver. Com no máximo 88 hóspedes, todo mundo desembarca ao mesmo tempo.</p>
      <div class="shipstats">
        <div><b>88</b><span>hóspedes no máximo</span></div>
        <div><b>5</b><span>noites a bordo</span></div>
        <div><b>~2h</b><span>de voo até a Antártida</span></div>
        <div><b>Zodiac</b><span>desembarques diários</span></div>
        <div><b>Starlink</b><span>internet · 20 GB</span></div>
        <div><b>Bebidas</b><span>vinho e cerveja nas refeições</span></div>
      </div>
      <div class="shipgal"><img src="{IMG}baleia.jpg" alt="Cauda de baleia-jubarte" loading="lazy" style="object-position:center 75%"><img src="{IMG}pinguins.jpg" alt="Pinguins-gentoo" loading="lazy"><img src="{IMG}explorers-house.jpg" alt="Explorers House em Punta Arenas" loading="lazy"></div>
    </div>

    <h3 class="subh">Os navios</h3>
    <div class="shipgal two"><img src="{IMG}discoverer.jpg" alt="Magellan Discoverer" loading="lazy"><img src="{IMG}explorer.jpg" alt="Magellan Explorer" loading="lazy"></div>
    <p class="note"><b>Magellan Discoverer</b> (opção 1): o navio mais novo da Antarctica21, construído no Chile para a Antártida e em operação desde 2026, com propulsão híbrida diesel-elétrica e 12 botes Zodiac. <b>Magellan Explorer</b> (opção 2): o navio que consolidou o aéreo-cruzeiro, em operação desde 2019, com ambiente mais intimista e deck de proa aberto, perto das baleias e dos icebergs.</p>

    <h3 class="subh">Cabine cotada · escolher 1 opção</h3>
    <div class="cabgrid">
{cabines}
    </div>
  </section>

  <!-- ===== HOTEL ===== -->
  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Acomodação</span>
    <h2>Hotel em Punta Arenas</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">O hotel é o da operadora, o mesmo nas duas opções. Das 3 noites, <b>2 já estão incluídas na expedição</b> (dia 1 e volta da Antártida); a <b>noite de chegada</b> é cotada à parte, com traslado. Valor em <b>BRL para 2 adultos</b>, pago junto com a expedição.</p>
    <div class="city-block">
      <div class="city-head"><h3>Punta Arenas</h3><span class="dates">3 NOITES · chegada, dia 1 e retorno</span></div>
      <div class="hgrid" style="grid-template-columns:1fr">
        <div class="hotel"><div class="hotel-top"><div class="hotel-name"><span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span><span>Hotel Cabo de Hornos <span class="loc2">· Plaza Muñoz Gamero, 1025 · centro histórico · 4★</span></span></div><div class="hotel-price"><div class="v">{brl(R["noite"])}</div><div class="u">noite de chegada + traslado · 2 adultos</div></div></div><div class="hgal">{HOTEL_FOTOS}</div><div class="hotel-room"><b>Quarto duplo</b> · café da manhã · as outras 2 noites estão no valor da expedição</div><span class="bf">Café da manhã</span></div>
      </div>
      <p class="note">Na praça principal de Punta Arenas, a poucos passos do centro histórico, com vista para o Estreito de Magalhães nos andares altos. É dali que o grupo sai para a Explorers House, o centro de expedições da Antarctica21, com lounges, biblioteca e auditório.</p>
    </div>
  </section>

  <!-- ===== TRANSPORTE ===== -->
  <section class="section sh">
    <span class="eyebrow">Transporte</span>
    <h2>Traslados e voo para a Antártida</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Todos incluídos no valor da expedição e da noite de chegada, nas duas opções.</p>
    <div class="tbl-wrap"><table>
      <tr class="head-row"><td>Trecho</td><td>Quando</td><td class="v">Valor</td></tr>
      <tr><td><b>Traslado aeroporto → Hotel Cabo de Hornos</b></td><td>noite de chegada</td><td class="v">incluído</td></tr>
      <tr><td><b>Voo fretado Punta Arenas → Ilha Rei George</b><div class="rm">cerca de 2 horas · 25 kg por pessoa</div></td><td>dia 2</td><td class="v">incluído</td></tr>
      <tr><td><b>Voo fretado Ilha Rei George → Punta Arenas</b> + traslado ao hotel</td><td>dia 7</td><td class="v">incluído</td></tr>
      <tr><td><b>Traslado hotel → aeroporto</b></td><td>dia 8</td><td class="v">incluído</td></tr>
    </table></div>
  </section>

  <!-- ===== OPCIONAIS ===== -->
  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Opcionais</span>
    <h2>Na Antártida, se quiserem</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Fora do total. Valores da operadora em dólar, <b>por pessoa</b>, com o equivalente em reais a R$ 5,90.</p>
    <div class="svc">
      <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 15c4 2 14 2 18 0"/><path d="M5 9l14 6"/><path d="M12 5v14"/></svg></div>
      <div><div class="t">Caiaque no mar</div><div class="d">Sujeito a disponibilidade. Exige experiência prévia, saber nadar e entender inglês.</div></div>
      <div class="dt">{usd(CAIAQUE)} p/ pessoa<br><span style="font-weight:500;color:var(--muted)">≈ {brl(CAIAQUE * CAMBIO)} · o casal {brl(CAIAQUE * 2 * CAMBIO)}</span></div>
    </div>
    <div class="svc">
      <div class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><ellipse cx="8" cy="12" rx="3" ry="7"/><ellipse cx="16" cy="12" rx="3" ry="7"/></svg></div>
      <div><div class="t">Caminhada com raquetes de neve</div><div class="d">Reservada a bordo, sem necessidade de experiência.</div></div>
      <div class="dt">{usd(RAQUETE)} p/ pessoa, por saída<br><span style="font-weight:500;color:var(--muted)">≈ {brl(RAQUETE * CAMBIO)} · o casal {brl(RAQUETE * 2 * CAMBIO)}</span></div>
    </div>
  </section>

  <!-- ===== ROTEIRO DIA A DIA ===== -->
  <section class="section sh">
    <span class="eyebrow">Dia a dia</span>
    <h2>Roteiro</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Datas da <b>opção 1</b>; as da opção 2 aparecem em cada dia. <span class="tag-q" style="margin:0">cotado</span> faz parte desta cotação · <span class="tag-s" style="margin:0">sugestão</span> é ideia nossa, fora do total. Na Antártida, o programa depende do tempo e do gelo.</p>
{roteiro}
    <div class="pkg-note"><b>Importante:</b> é obrigatório estar em Punta Arenas até as <b>14h do dia 1</b>. Por isso a cotação já chega um dia antes, com a noite extra no Hotel Cabo de Hornos.</div>
  </section>

  <!-- ===== RESUMO DE VALORES ===== -->
  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores em <b>BRL para o casal</b> (2 adultos em cabine dupla), convertidos de dólar a <b>USD 1 = R$ 5,90</b>, com o valor em dólar por pessoa abaixo. <b>Escolher 1 opção.</b> Nada reservado, apenas cotado.</p>

    <div class="tbl-wrap"><table class="cmp">
      <tr class="head-row"><td>O casal</td><td class="v">Opção 1<div class="rm">27/02 a 06/03 · Discoverer</div></td><td class="v">Opção 2<div class="rm">20/02 a 27/02 · Explorer · sem aéreo</div></td></tr>
{linhas}
      <tr class="tot"><td>Total do casal</td><td class="v">{brl(T1)}</td><td class="v">{brl(T2)}</td></tr>
      <tr class="brl"><td>Por pessoa</td><td class="v">{brl(q(T1 / 2))}<div class="rm">{usd(PP1)}</div></td><td class="v">{brl(q(T2 / 2))}<div class="rm">{usd(PP2)}</div></td></tr>
      <tr><td>Em dólar, o casal</td><td class="v">{usd(PP1 * 2)}</td><td class="v">{usd(PP2 * 2)}</td></tr>
      <tr><td><b>Terrestre parcelado</b><div class="rm">expedição + noite de chegada, sem o aéreo</div></td><td class="v">{brl(TERR1_PARC)}<div class="rm">em até {TERR1_N}x de {brl(TERR1_PARCELA)}</div></td><td class="v">Consulte-nos<div class="rm">só à vista via PIX</div></td></tr>
    </table></div>

    <div class="flval"><span class="lbl">Total do casal (2 adultos)</span><div class="amt"><div class="t">{brl(T1)} <small>opção 1, com aéreo</small></div><div class="p">à vista · parcelado: {brl(T1_PARC)} · opção 2: {brl(T2)}, sem aéreo</div></div></div>
    <p class="note"><b>Como é calculado:</b> opção 1 = expedição ({brl(R["exp1"])}) + noite de chegada com traslado ({brl(R["noite"])}) + aéreo LATAM ({brl(R["aereo"])}) = {brl(T1)}. Opção 2 = expedição ({brl(R["exp2"])}) + noite de chegada ({brl(R["noite"])}) = {brl(T2)}; o aéreo até Punta Arenas fica à parte. <b>Opção 1 parcelada:</b> o terrestre (expedição + noite de chegada) passa de {brl(TERR1)} à vista para {brl(TERR1_PARC)} em até {TERR1_N}x de {brl(TERR1_PARCELA)}; com o aéreo em até 4x ({brl(R["aereo"])}), o total fica {brl(T1_PARC)}. Opcionais fora do total.</p>

    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p><b>Terrestre da opção 1</b> (expedição + noite de chegada) — {brl(TERR1)} <b>à vista via PIX</b> ou {brl(TERR1_PARC)} em até <b>{TERR1_N}x</b> de {brl(TERR1_PARCELA)}</p>
        <p><b>Terrestre da opção 2</b> — <b>à vista via PIX</b>; para parcelamento, consulte-nos</p>
        <p><b>Aéreo LATAM</b> (opção 1) — em até <b>4x</b></p>
        <p class="muted" style="margin-top:8px;font-size:.82rem">Faltando menos de 120 dias para o embarque, a reserva exige <b>pagamento integral</b>.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Dólar: USD 1 = R$ 5,90 · 22/12/2026</p>
        <p class="muted" style="margin-top:8px;font-size:.82rem">Valores da operadora em dólar. O valor final em reais segue o câmbio da data do pagamento e a disponibilidade no momento da reserva.</p>
      </div>
    </div>

    <div class="obs">
      <h4>Inclui</h4>
      <ul>
        <li>Expedição de 8 dias e 7 noites, 5 delas a bordo, em cabine Deluxe Veranda</li>
        <li>Voos fretados Punta Arenas ⇄ Ilha Rei George</li>
        <li>3 noites no Hotel Cabo de Hornos com café da manhã (a noite de chegada cotada à parte, já somada)</li>
        <li>Jantar de boas-vindas na Explorers House · traslados em Punta Arenas</li>
        <li>Café, almoço e jantar a bordo, com vinho, cerveja e refrigerante nas refeições; café, chá, água e snacks à vontade</li>
        <li>Todos os desembarques guiados e palestras · empréstimo de botas impermeáveis</li>
        <li>Internet Starlink a bordo (voucher de 20 GB) · taxa IAATO e plano de contingência climática</li>
        <li>Aéreo LATAM em Premium Economy (só na opção 1)</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Aéreo internacional na opção 2</li>
        <li><b>Seguro viagem</b>, obrigatório para embarcar (veja abaixo)</li>
        <li>Jantar em Punta Arenas na noite de retorno · bebidas do bar a bordo · refeições não descritas</li>
        <li>Gorjetas · despesas pessoais · jaqueta de expedição (vendida à parte)</li>
        <li>Opcionais (caiaque, raquetes de neve) e serviços não listados</li>
      </ul>
      <h4>Seguro obrigatório</h4>
      <ul>
        <li>A operadora exige seguro médico com cobertura de doenças preexistentes e evacuação aeromédica. Recomendamos cobertura mínima de USD 100.000, incluindo cancelamento e alteração de voos.</li>
      </ul>
      <h4>Clima e contingência</h4>
      <ul>
        <li>O voo para a Antártida depende do tempo. Se atrasar, a hospedagem e as refeições em Punta Arenas ficam por conta da operadora.</li>
        <li>Se até as 14h do dia 4 não for possível voar, a viagem é interrompida e o valor da expedição é devolvido integralmente.</li>
        <li>Na volta, se o voo atrasar, o grupo aguarda a bordo; eventuais custos de remarcação do aéreo são do passageiro.</li>
      </ul>
      <h4>Cancelamento pelo passageiro</h4>
      <p style="margin:6px 0 0">O reembolso da expedição segue a política da operadora:</p>
      <table class="canc">
        <tr><td>119 a 90 dias antes</td><td class="v">reembolso de 10% do valor pago</td></tr>
        <tr><td>89 a 60 dias antes</td><td class="v">reembolso de 7,5% do valor pago</td></tr>
        <tr><td>59 a 30 dias antes</td><td class="v">reembolso de 5% do valor pago</td></tr>
        <tr><td>Menos de 30 dias</td><td class="v">sem reembolso</td></tr>
      </table>
      <h4>Observações</h4>
      <ul>
        <li>É obrigatório estar em Punta Arenas até as 14h do dia 1.</li>
        <li>Brasileiros entram no Chile com passaporte válido ou RG emitido há menos de 10 anos.</li>
        <li>Este documento não constitui confirmação ou reserva firme dos serviços descritos.</li>
        <li>A confirmação está sujeita à disponibilidade no momento do pagamento; na opção 1 restam só 3 cabines na categoria.</li>
        <li>O preço final pode variar conforme a política de preços dinâmica da companhia aérea e da operadora.</li>
        <li>Horários de voo sujeitos a alteração pela companhia.</li>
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
  </footer>

</div>
</body>
</html>
"""
(ROOT / "src" / "index.html").write_text(html)
print("ok", len(html.encode()), "IMG", IMG)
