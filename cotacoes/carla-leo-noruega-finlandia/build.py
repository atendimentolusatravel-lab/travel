#!/usr/bin/env python3
"""Gera src/index.html — Noruega e Finlândia (Tromsø + Rovaniemi) · Carla e Leo · 2 adultos · 04 a 13/01/2027.

Fonte: nova cotação publicada pela agência em 22/12/2026 (https://cotacao-carla-leo-laponia.vercel.app, modelo antigo),
refeita no padrão LusaTravel num link novo. Os links antigos não são alterados.
Valores da fonte, por pessoa: pacote terrestre R$ 56.248,51 (reajustado, ver TERR_PP) · aéreo R$ 20.196,62 · "em até 6x".
Pagamento (usuário, 22/12/2026): aéreo em até 4x; seguro em até 6x; terrestre a confirmar (o "6x" do terrestre veio da
página antiga e o usuário vai rever).
Seguro (PDF enviado em 22/12/2026, plano "em dobro", 10 dias, Europa, 2 passageiros): R$ 540,74 o casal (US$ 95,20; dólar R$ 5,68).
Sem acréscimo. Nome da seguradora e do plano não aparecem na página.
Fotos de hotel: Tripadvisor e Booking.com; experiências: as da cotação anterior.
"""
import os
import pathlib
from decimal import Decimal as D, ROUND_HALF_UP

ROOT = pathlib.Path(__file__).parent
IMG_COMMIT = os.environ.get("IMG_COMMIT", "")
IMG = (f"https://cdn.jsdelivr.net/gh/atendimentolusatravel-lab/travel@{IMG_COMMIT}/cotacoes/carla-leo-noruega-finlandia/src/img/"
       if IMG_COMMIT else "img/")
C2 = D("0.01")


def q(x):
    return D(x).quantize(C2, ROUND_HALF_UP)


def brl(x):
    return "R$ " + f"{q(x):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


FONTE_TERR_PP, AER_PP = D("56248.51"), D("20196.62")
assert FONTE_TERR_PP + AER_PP == D("76445.13")  # subtotal por pessoa da fonte
# Terrestre (usuário, 22/12/2026): valor da fonte + 1,5% e depois + 15% = à vista; parcelado em até 6x informado pelo usuário.
TERR_PP = q(q(FONTE_TERR_PP * D("1.015")) * D("1.15"))
assert TERR_PP == D("65656.08")
TERR_PARC_PP, TERR_N = D("72685.00"), 6
TERR, AER = TERR_PP * 2, AER_PP * 2
TERR_PARC = TERR_PARC_PP * 2
SEG = D("540.74")
assert D("318.08") + D("222.66") == SEG
TOTAL = TERR + AER + SEG
TOTAL_PARC = TERR_PARC + AER + SEG
assert TOTAL == D("172246.14") and TOTAL_PARC == D("186303.98")

CSS = (ROOT / "style.part.css").read_text() + """
.hero-img{height:360px}
.exp{display:grid;grid-template-columns:220px 1fr;gap:22px;align-items:start;border:1px solid var(--line);border-radius:14px;background:#fff;box-shadow:var(--shadow);padding:16px;margin-top:14px}
.exp img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:10px;display:block;background:#eceadf}
.exp .m{font-size:.64rem;letter-spacing:.18em;text-transform:uppercase;color:var(--green-soft);font-weight:700}
.exp .t{font-weight:600;font-size:1.06rem;margin-top:3px;color:var(--green-dark)}
.exp .d{color:var(--muted);font-size:.88rem;margin-top:6px;line-height:1.6}
.covg{display:grid;grid-template-columns:1fr 1fr;gap:0 28px;margin-top:16px}
.covg div{display:flex;justify-content:space-between;gap:12px;padding:8px 0;border-bottom:1px solid var(--line);font-size:.86rem}
.covg div b{color:var(--green-dark);white-space:nowrap}
.hgrid.one{grid-template-columns:1fr}
@media(max-width:720px){.exp{grid-template-columns:1fr}.covg{grid-template-columns:1fr}}
"""

ARROW = '<div class="arrow"><svg width="34" height="12" viewBox="0 0 34 12" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M0 6h32M27 1l5 5-5 5"/></svg></div>'
BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'


def leg(cia, o, d_, no, nd, t0, t1, via):
    return (f'      <div class="leg"><div class="fl">{cia}<b>{o} → {d_}</b>{via}</div>'
            f'<div class="rt"><div class="pt"><div class="code">{o}</div><div class="tm">{no} · {t0}</div></div>{ARROW}'
            f'<div class="pt"><div class="code">{d_}</div><div class="tm">{nd} · {t1}</div></div></div>'
            f'<div class="cls"><b>Econômica</b>1 mala</div></div>')


def hotel(key, nome, loc, estrelas, quarto, plano, datas, nota):
    fotos = "".join(f'<img src="{IMG}hotel/{key}/{i}.jpg" alt="{nome}" loading="lazy">' for i in range(1, 7))
    return f"""    <div class="city-block">
      <div class="city-head"><h3>{loc}</h3><span class="dates">{datas}</span></div>
      <div class="hgrid one">
        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span>{nome} <span style="color:var(--muted);font-weight:400;font-size:.82rem">· {estrelas}</span></span></div><div class="hotel-price"><div class="v" style="font-size:1rem">no pacote</div><div class="u">terrestre</div></div></div><div class="hgal">{fotos}</div><div class="hotel-room"><b>{quarto}</b> · {plano}</div></div>
      </div>
      <p class="note">{nota}</p>
    </div>"""


def exp(img, meta, titulo, desc):
    return f'    <div class="exp"><img src="{IMG}{img}" alt="{titulo}" loading="lazy"><div><div class="m">{meta}</div><div class="t">{titulo}</div><div class="d">{desc}</div></div></div>'


Q, S = '<span class="tag-q">cotado</span>', '<span class="tag-s">sugestão</span>'


def dia(d, m, w, cidade, titulo, itens):
    lis = "".join(f"<li>{i}</li>" for i in itens)
    return (f'    <div class="dayrow"><div class="daynum"><div class="d">{d}</div><div class="m">{m}</div><div class="w">{w}</div></div>'
            f'<div class="daybody"><span class="city">{cidade}</span><h4>{titulo}</h4><ul>{lis}</ul></div></div>')


roteiro = "\n".join([
    dia("04", "JAN", "segunda", "São Paulo → Paris", "O embarque", [f"14h40 · voo Air France de Guarulhos para Paris {Q}"]),
    dia("05", "JAN", "terça", "Paris → Tromsø", "Chegada ao norte da Noruega", [
        f"14h10 · chegada a Tromsø, vindo de Paris {Q}",
        f"Transfer até o The Dock 69°39, no porto, a cerca de 5 km {Q}",
        "Check-in a partir das 16h e noite livre para descansar"]),
    dia("06", "JAN", "quarta", "Kvaløya e Sommarøy", "Fiordes e vilarejos de pescadores", [
        f"Passeio de cerca de 5h30 pelas ilhas de Kvaløya e Sommarøy: montanhas, fiordes e praias de areia branca sob a neve {Q}",
        f"Caminhadas leves com guia fotógrafo e almoço em restaurante com vista · roupa de inverno incluída {Q}",
        "Noite livre"]),
    dia("07", "JAN", "quinta", "Tromsø", "A primeira caçada à aurora", [
        f"Dia livre: Catedral do Ártico e teleférico Fjellheisen {S}",
        f"À noite, caçada à aurora em pequeno grupo, cerca de 6 horas, longe das luzes da cidade, com fotos profissionais, roupa térmica e bebidas quentes {Q}"]),
    dia("08", "JAN", "sexta", "Tromsø → Rovaniemi", "Da Noruega para a Lapônia finlandesa", [
        f"Transfer privativo ao aeroporto de Tromsø {Q}",
        f"10h25 · voo direto da Finnair para Rovaniemi, chegada às 12h35 {Q}",
        f"Transfer privativo até o Lapland Hotels Sky Ounasvaara, no alto da colina {Q}",
        f"Jantar no restaurante do hotel, com vista para o vale {S}"]),
    dia("09", "JAN", "sábado", "Rovaniemi", "Snowmobile e a segunda aurora", [
        f"Safári de snowmobile de cerca de 2 horas pela floresta e por lagos congelados, pilotagem em dupla {Q}",
        f"À noite, caçada à aurora com fotógrafo profissional, a 20–40 km da cidade, com churrasco lapão na fogueira {Q}"]),
    dia("10", "JAN", "domingo", "Golfo de Bótnia → Aito", "O quebra-gelo e o iglu de vidro", [
        f"Dia inteiro (cerca de 9h30) no quebra-gelo, saindo de Kalix, no litoral sueco: caminhada sobre o mar congelado, quando o gelo permite, e flutuação na água gelada com roupa térmica {Q}",
        f"Almoço de almôndegas suecas em Haparanda {Q}",
        f"Check-in no Aito Igloo &amp; Spa Resort e jantar no restaurante do resort (meia pensão) {Q}"]),
    dia("11", "JAN", "segunda", "Aito", "Husky e spa", [
        f"Safári de husky de 10 km, saindo do próprio hotel: vocês conduzem o trenó pela floresta {Q}",
        f"Tarde livre para o spa e jantar no resort (meia pensão) {Q}"]),
    dia("12", "JAN", "terça", "Rovaniemi → São Paulo", "A volta", [
        f"Café da manhã e transfer privativo ao aeroporto de Rovaniemi {Q}",
        f"14h00 · voo Finnair, com conexões em Helsinque e Amsterdã {Q}"]),
    dia("13", "JAN", "quarta", "São Paulo", "Chegada", [f"04h45 · pouso em Guarulhos {Q}"]),
])

COBERTURAS = [
    ("Despesas médicas e hospitalares por evento, inclui Covid-19", "US$ 84.000"),
    ("Regresso sanitário", "US$ 30.000"), ("Traslado de corpo", "US$ 30.000"),
    ("Traslado médico", "US$ 15.000"), ("Morte acidental em viagem", "US$ 12.000"),
    ("Invalidez permanente por acidente", "US$ 12.000"), ("Fiança e despesas legais", "US$ 7.500"),
    ("Acompanhante em hospitalização prolongada", "US$ 2.000"), ("Retorno de menores e/ou idosos", "US$ 1.500"),
    ("Prorrogação de estadia", "US$ 1.500"), ("Retorno antecipado", "US$ 1.500"),
    ("Perda de bagagem", "US$ 1.200"), ("Cancelamento de viagem (Plus Reason)", "US$ 1.000"),
    ("Interrupção de viagem", "US$ 920"), ("Despesas jurídicas", "US$ 750"),
    ("Atraso de voo, a partir de 6 horas", "US$ 250"), ("Atraso de bagagem, a partir de 6 horas", "US$ 180"),
    ("Despesas odontológicas", "US$ 150"), ("Despesas farmacêuticas", "US$ 150"), ("Danos à mala", "US$ 130"),
    ("Central 24 horas, telemedicina e concierge", "incluídos"),
]
cov = "".join(f"<div><span>{a}</span><b>{b}</b></div>" for a, b in COBERTURAS)

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · Noruega e Finlândia — Carla e Leo</title>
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
    <h1>NORUEGA <span class="amp">&amp;</span> FINLÂNDIA</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Carla e Leo</b> · 2 adultos · aurora boreal no Ártico — <b>04 a 13 de janeiro de 2027</b></p>

    <div class="hero-img">
      <img src="{IMG}capa.jpg" alt="Iglus de vidro sob a aurora" onerror="this.style.display='none'">
      <div class="cap">
        <div class="k">Rota da viagem</div>
        <div class="t">São Paulo → Paris → Tromsø → Rovaniemi → Helsinque → Amsterdã → São Paulo</div>
      </div>
    </div>

    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes da viagem</div>
        <p>7 noites no Ártico: 3 em Tromsø, no norte da Noruega, e 4 na Lapônia finlandesa, as 2 últimas em iglu de vidro</p>
        <p class="muted" style="margin-top:8px;font-size:.86rem">Cotação emitida em <b>22/12/2026</b> · valores em <b>BRL para os 2 adultos</b> · Euro: <b>EUR 1 = R$ 6,32 · 22/12/2026</b></p>
      </div>
      <div class="r">
        <div class="lbl">Contato</div>
        <p>+55 41 99189-6076</p>
      </div>
    </div>

    <div class="gloss">
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="9" cy="7" r="3"/><circle cx="16" cy="8" r="2.5"/><path d="M3 20c0-3 3-5 6-5s6 2 6 5M15 20c0-2 .8-3.4 2-4"/></svg></span><b>2</b>&nbsp;Adultos</div>
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 010 18M12 3a14 14 0 000 18"/></svg></span><b>2</b>&nbsp;Países</div>
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.8A9 9 0 1111.2 3"/><path d="M21 3v5h-5"/></svg></span><b>7</b>&nbsp;Noites</div>
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span><b>3</b>&nbsp;Hotéis</div>
      <div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 18c3-8 6-12 9-12s6 4 9 12"/></svg></span><b>2</b>&nbsp;Caçadas à aurora</div>
    </div>
  </header>

  <section class="section sh">
    <span class="eyebrow">Resumo</span>
    <h2>Itinerário</h2>
    <div class="accent-line"></div>
    <div class="tl">
      <div class="tl-item"><div class="tl-num">1</div><div>
        <div class="tl-city">Tromsø</div><div class="tl-country">Noruega</div>
        <div class="tl-meta">05 a 08/01 · The Dock 69°39 · ilhas de Kvaløya e Sommarøy e caçada à aurora</div></div>
        <div class="tl-nights">3<span>Noites</span></div></div>
      <div class="tl-item"><div class="tl-num">2</div><div>
        <div class="tl-city">Rovaniemi</div><div class="tl-country">Finlândia</div>
        <div class="tl-meta">08 a 10/01 · Lapland Hotels Sky Ounasvaara · snowmobile e aurora com churrasco na fogueira</div></div>
        <div class="tl-nights">2<span>Noites</span></div></div>
      <div class="tl-item"><div class="tl-num">3</div><div>
        <div class="tl-city">Aito · iglu de vidro</div><div class="tl-country">Finlândia</div>
        <div class="tl-meta">10 a 12/01 · Aito Igloo &amp; Spa Resort · quebra-gelo, husky e spa</div></div>
        <div class="tl-nights">2<span>Noites</span></div></div>
    </div>
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Passagens aéreas</span>
    <h2>Aéreo</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Classe econômica, com <b>1 mala despachada por pessoa</b>. Ida pela Air France, trecho entre os dois países pela Finnair e volta pela Finnair e LATAM. Valor em <b>BRL para 2 adultos</b>.</p>
    <div class="air">
      <div class="air-head"><div class="dir">Ida · segunda, 4 jan · chega terça, 5 jan</div><div class="route">São Paulo → Tromsø</div></div>
{leg("Air France", "GRU", "TOS", "São Paulo", "Tromsø", "4 jan 14:40", "5 jan 14:10", "conexão em Paris")}
    </div>
    <div class="air">
      <div class="air-head"><div class="dir">Entre os países · sexta, 8 jan · voo direto</div><div class="route">Tromsø → Rovaniemi</div></div>
{leg("Finnair", "TOS", "RVN", "Tromsø", "Rovaniemi", "8 jan 10:25", "8 jan 12:35", "voo direto")}
    </div>
    <div class="air">
      <div class="air-head"><div class="dir">Volta · terça, 12 jan · chega quarta, 13 jan</div><div class="route">Rovaniemi → São Paulo</div></div>
{leg("Finnair · LATAM", "RVN", "GRU", "Rovaniemi", "São Paulo", "12 jan 14:00", "13 jan 04:45", "conexões em Helsinque e Amsterdã")}
      <div class="air-foot"><span class="lbl">Os 3 trechos · econômica · 1 mala por pessoa · 2 adultos · {brl(AER_PP)} por pessoa</span><span class="val">{brl(AER)}</span></div>
    </div>
    <p class="note">Horários locais de cada aeroporto. Tarifas e disponibilidade sujeitas a confirmação no momento da emissão.</p>
  </section>

  <section class="section sh">
    <span class="eyebrow">Onde vocês ficam</span>
    <h2>Hotéis</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Três hotéis, todos já incluídos no <b>pacote terrestre</b>.</p>
{hotel("dock", "The Dock 69°39 by Scandic", "Tromsø · Noruega", "4★ · no porto", "Quarto duplo com cama de casal", "café da manhã", "05 – 08 JAN · 3 noites",
       "No porto de Tromsø, a poucos passos do centro histórico e a cerca de 5 km do aeroporto, com restaurante, bar e terraço com vista para o porto. Check-in 05/01 a partir das 16h · check-out 08/01 às 12h.")}
{hotel("sky", "Lapland Hotels Sky Ounasvaara", "Rovaniemi · Finlândia", "4★ · colina de Ounasvaara", "Quarto com sauna privativa", "café da manhã", "08 – 10 JAN · 2 noites",
       "No alto da colina de Ounasvaara, a 3 km do centro e a cerca de 15 minutos do aeroporto, com vista para o vale do rio Kemijoki. O restaurante panorâmico serve cozinha lapã, e do terraço é possível ver a aurora em noites de céu limpo. Check-in 08/01 a partir das 16h · check-out 10/01 às 12h.")}
{hotel("aito", "Aito Igloo &amp; Spa Resort", "Aito · Rovaniemi", "5★ · iglu de vidro", "Aurora Glass Suite (41 m²)", "meia pensão (café da manhã e jantar) e acesso ao spa", "10 – 12 JAN · 2 noites",
       "No meio da floresta, à beira de um lago e longe das luzes da cidade, a cerca de 45 km do aeroporto. A suíte tem paredes e teto de vidro: em noites de aurora, o espetáculo acontece sobre a cama. Spa com sauna, jacuzzi e piscinas coberta e ao ar livre. Check-in 10/01 a partir das 16h · check-out 12/01 às 11h.")}
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Incluído na viagem</span>
    <h2>Experiências e transfers</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Tudo abaixo está no <b>pacote terrestre</b>. Atividades em pequenos grupos, com guias que falam inglês.</p>
{exp("tromso.jpg", "Cerca de 5h30 · pequeno grupo · 06/01", "Kvaløya e Sommarøy · costa ártica da Noruega", "Passeio pelas ilhas a oeste de Tromsø, com caminhadas leves, guia fotógrafo, bebidas quentes e almoço em restaurante com vista. Macacão e botas de inverno incluídos.")}
{exp("aurora2.jpg", "Tromsø 07/01 · Rovaniemi 09/01 · pequeno grupo", "Duas caçadas à aurora com fotógrafo", "Em Tromsø, cerca de 6 horas seguindo a previsão para longe das luzes da cidade. Em Rovaniemi, de 3 a 4 horas na floresta, com churrasco lapão na fogueira. Nas duas, um fotógrafo profissional registra o casal sob a aurora, e as fotos são enviadas sem custo adicional.")}
{exp("snowmobile.jpg", "Cerca de 2 horas · pilotagem em dupla · 09/01", "Safári de snowmobile", "Busca no hotel, instruções de segurança e pilotagem pela floresta e por lagos congelados. Roupa de inverno completa, com capacete. É obrigatório levar a carteira de motorista física.")}
{exp("floating.jpg", "Cerca de 9h30 · saída de Kalix, Suécia · 10/01", "Quebra-gelo no Golfo de Bótnia", "Navegação pelo mar congelado, caminhada sobre o gelo quando a espessura permite e flutuação na água gelada com roupa térmica de sobrevivência. Almoço de almôndegas suecas em Haparanda.")}
{exp("huskies.jpg", "3 a 4 horas · saída do Aito · 11/01", "Safári de husky · 10 km", "Visita à fazenda, instruções e trenó conduzido por vocês pela floresta ou sobre um lago congelado. Ao final, suco quente e biscoitos de gengibre.")}
{exp("inverno.jpg", "Toda a viagem", "Transfers e roupa de inverno", "Transfer de chegada em Tromsø e transfers privativos do hotel ao aeroporto de Tromsø, do aeroporto de Rovaniemi ao Sky Ounasvaara e do Aito ao aeroporto. Roupa de inverno (macacão e botas) durante as atividades.")}
  </section>

  <section class="section sh">
    <span class="eyebrow">Dia a dia</span>
    <h2>Roteiro</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px"><span class="tag-q" style="margin:0">cotado</span> faz parte desta cotação · <span class="tag-s" style="margin:0">sugestão</span> é ideia nossa, fora do valor. A ordem das atividades pode mudar conforme o clima, e a aurora boreal é um fenômeno natural, sem garantia de avistamento.</p>
{roteiro}
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Proteção</span>
    <h2>Seguro viagem</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">Plano com <b>cobertura de cancelamento</b>, <b>10 dias</b> (04 a 13/01/2027), Europa, 2 passageiros. Gravidez, prática de esportes e doenças preexistentes estão inclusas na cobertura médica e hospitalar. Coberturas válidas também para Ásia, África e Oceania.</p>
    <div class="covg">{cov}</div>
    <div class="air-foot" style="margin-top:18px;border-radius:12px"><span class="lbl">Seguro viagem · 10 dias · 2 adultos · US$ 95,20 a R$ 5,68</span><span class="val">{brl(SEG)}</span></div>
    <p class="note">Limites de cobertura definidos em dólar pela seguradora; o valor pago é o da linha em reais. Limite de idade de 85 anos. Não atende Coreia do Norte, Cuba, Irã, Síria, Sudão, Rússia e Ucrânia (Crimeia, Donetsk e Lugansk).</p>
  </section>

  <section class="section sh">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores em <b>BRL</b> para os <b>2 adultos</b>. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
      <tr class="head-row"><td>Item</td><td>Detalhe</td><td class="v">Valor · 2 ad</td></tr>
      <tr><td><b>Pacote terrestre</b><div class="rm">{brl(TERR_PP)} por pessoa</div></td><td>3 hotéis (7 noites) · experiências · transfers · roupa de inverno · <b>à vista</b></td><td class="v">{brl(TERR)}</td></tr>
      <tr><td><b>Pacote terrestre parcelado</b><div class="rm">{brl(TERR_PARC_PP)} por pessoa</div></td><td>mesmo pacote, em até {TERR_N}x de {brl(q(TERR_PARC_PP / TERR_N))} por pessoa</td><td class="v">{brl(TERR_PARC)}</td></tr>
      <tr><td><b>Aéreo</b><div class="rm">{brl(AER_PP)} por pessoa</div></td><td>São Paulo → Tromsø · Tromsø → Rovaniemi · Rovaniemi → São Paulo · econômica, 1 mala</td><td class="v">{brl(AER)}</td></tr>
      <tr><td><b>Seguro viagem</b></td><td>10 dias · com cobertura de cancelamento</td><td class="v">{brl(SEG)}</td></tr>
    </table></div>
    <div class="flval"><span class="lbl">Total do casal (2 adultos)</span><div class="amt"><div class="t">{brl(TOTAL)}</div><div class="p">{brl(q(TOTAL / 2))} por pessoa · terrestre à vista<br>com terrestre em até {TERR_N}x: {brl(TOTAL_PARC)} ({brl(q(TOTAL_PARC / 2))} por pessoa)</div></div></div>
    <p class="note"><b>Como é calculado:</b> pacote terrestre ({brl(TERR)}) + aéreo ({brl(AER)}) + seguro viagem ({brl(SEG)}) = {brl(TOTAL)}. Com o terrestre parcelado ({brl(TERR_PARC)}), o total fica {brl(TOTAL_PARC)}.</p>

    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p><b>Pacote terrestre</b> — à vista {brl(TERR_PP)} por pessoa, ou {brl(TERR_PARC_PP)} por pessoa em até <b>{TERR_N}x</b> de {brl(q(TERR_PARC_PP / TERR_N))}</p>
        <p><b>Aéreo</b> — em até <b>4x</b></p>
        <p><b>Seguro viagem</b> — em até <b>6x</b></p>
        <p class="muted" style="margin-top:8px;font-size:.82rem">Embarque em menos de 30 dias: o operador local exige <b>pagamento integral na confirmação</b>, sem reembolso em caso de cancelamento.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Euro: EUR 1 = R$ 6,32 · 22/12/2026</p>
        <p>Dólar (seguro): USD 1 = R$ 5,68 · 22/12/2026</p>
        <p class="muted" style="margin-top:8px;font-size:.82rem">Valores finais conforme disponibilidade e câmbio na data de fechamento.</p>
      </div>
    </div>

    <div class="obs">
      <h4>Inclui</h4>
      <ul>
        <li>3 noites no The Dock 69°39 by Scandic, em Tromsø, com café da manhã</li>
        <li>2 noites no Lapland Hotels Sky Ounasvaara, em Rovaniemi, com café da manhã</li>
        <li>2 noites no Aito Igloo &amp; Spa Resort, com meia pensão e acesso ao spa</li>
        <li>Passeio por Kvaløya e Sommarøy com almoço · 2 caçadas à aurora com fotógrafo profissional</li>
        <li>Snowmobile, quebra-gelo com flutuação e almoço, e safári de husky de 10 km</li>
        <li>Transfers de chegada, entre cidades e de saída · roupa de inverno durante as atividades</li>
        <li>Aéreo em classe econômica com 1 mala despachada por pessoa</li>
        <li>Seguro viagem com cobertura de cancelamento · guias em inglês e assistência local</li>
      </ul>
      <h4>Não inclui</h4>
      <ul>
        <li>Refeições não mencionadas, incluindo as sugestões do roteiro</li>
        <li>Bebidas, frigobar e despesas pessoais · gorjetas</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>A aurora boreal é um fenômeno natural; não há garantia de avistamento.</li>
        <li>A ordem das atividades pode ser ajustada pelo operador local conforme o clima; a caminhada sobre o gelo depende da espessura do gelo no dia.</li>
        <li>Para o snowmobile, é obrigatório levar a carteira de motorista física.</li>
        <li>Noruega e Finlândia fazem parte do Espaço Schengen: brasileiros não precisam de visto para turismo de até 90 dias. Passaporte válido para a viagem.</li>
        <li>Este documento não constitui confirmação ou reserva firme. Valores sujeitos a disponibilidade no momento da reserva.</li>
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
