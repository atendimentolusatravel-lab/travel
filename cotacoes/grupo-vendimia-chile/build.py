#!/usr/bin/env python3
"""Gera src/index.html — Chile · Grupo Vendimia 2027 · 21 a 27/04/2027 · valor fechado por pessoa.

Regras deste pacote (definidas pela agência em 22/12/2026):
- Página mostra UM valor fechado por pessoa (apto duplo), com o aéreo dentro. Nada de preço item a item.
- Não mencionar cortesias nem diluição. Base: grupo mínimo de 10 pagantes.
- Pagamento: "em até 8x" (exatamente assim).
- Itens ainda sem valor ficam listados como "em definição", fora do valor.
O cálculo interno (custos de fornecedor) NÃO fica neste repositório público: só o valor final por pessoa.
Fotos: Booking.com (5 por hotel). Faltam: banheiro no Cava, café da manhã na VIK, quarto e banheiro no NOI.
"""
import os
import pathlib

ROOT = pathlib.Path(__file__).parent
IMG_COMMIT = os.environ.get("IMG_COMMIT", "")
IMG = (f"https://cdn.jsdelivr.net/gh/atendimentolusatravel-lab/travel@{IMG_COMMIT}/cotacoes/grupo-vendimia-chile/src/img/"
       if IMG_COMMIT else "img/")

VALOR = "R$ 36.456,12"   # por pessoa, apto duplo, com aéreo — sem os itens "em definição"
EMISSAO = "22/12/2026"

CSS = (ROOT / "style.part.css").read_text() + """
.hero-img{height:360px}
.hgrid.one{grid-template-columns:1fr}
.hmeta{margin-top:12px;padding-top:12px;border-top:1px solid var(--line);display:grid;gap:4px;font-size:.86rem;color:var(--muted)}
.hmeta b{color:var(--green-dark);font-weight:600}
.tag-c{display:inline-block;font-size:.58rem;font-weight:700;letter-spacing:.08em;text-transform:uppercase;border-radius:10px;padding:2px 8px;margin-left:5px;white-space:nowrap;color:#8a6d1f;background:#fbf3e6;border:1px solid #e9d7b3}
.incl{columns:2;column-gap:34px;margin-top:18px;font-size:.88rem}
.incl li{margin:0 0 8px 18px;break-inside:avoid}
@media(max-width:720px){.incl{columns:1}}
.partial{background:#fbf3e6;border:1px solid #e9d7b3;border-left:4px solid #c9a227;border-radius:8px;padding:14px 18px;margin-top:16px;font-size:.92rem;color:#6b5a2e}
.partial b{color:#5a4a1f}
.pend-h{margin-top:26px;font-size:.95rem;color:var(--green-dark)}
.pend{margin-top:12px;border:1px solid var(--line);border-radius:12px;background:#fff;overflow:hidden}
.pend .pr{display:grid;grid-template-columns:96px 1fr auto;gap:14px;align-items:center;padding:11px 16px;border-bottom:1px solid var(--line);font-size:.88rem}
.pend .pr:last-child{border-bottom:none}
.pend .pd{font-weight:600;color:var(--green-soft);font-size:.8rem;white-space:nowrap}
.pend .tag-c{margin-left:0}
@media(max-width:720px){.pend .pr{grid-template-columns:1fr auto;gap:4px 10px}.pend .pd{grid-column:1/-1}}
"""

BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'
Q = '<span class="tag-q">cotado</span>'
C = '<span class="tag-c">a confirmar</span>'
S = '<span class="tag-s">sugestão</span>'

HOTEIS = [
    ("cava", "Cava Colchagua Hotel Boutique", "★★★★", "Santa Cruz · Vale de Colchagua", "21 a 24/04 · 3 noites",
     "Quarto premium dentro de uma barrica de vinho centenária", "Café da manhã",
     "Hotel boutique a 3 km da praça de Santa Cruz, com um pequeno vinhedo, piscina, lagoa, spa e banheira de hidromassagem sob as parreiras. "
     "Os quartos foram construídos dentro de barricas centenárias, com vista para o vinhedo ou para a piscina. "
     "Fica a cerca de 15 minutos de carro da Clos Apalta, da Montes e da Viu Manent."),
    ("vik", "Hotel VIK · Viña VIK", "★★★★★", "Millahue · San Vicente de Tagua Tagua", "24 a 25/04 · 1 noite",
     "Suíte assinada por artista, com vista para o vale", "Full Experience: café da manhã, almoço e jantar harmonizados, tour pela vinícola com degustação e atividades",
     "Hotel dentro da Viña VIK, eleita a melhor vinícola do mundo pelo The World's 50 Best Vineyards. São só 22 suítes, cada uma decorada por um artista, "
     "com piscina de borda infinita, spa e dois restaurantes. O Full Experience inclui jantar de quatro tempos com três taças de vinho, "
     "o tour pela vinícola com degustação e atividades como passeio a cavalo e trekking guiado."),
    ("noi", "NOI Vitacura", "★★★★★", "Av. Nueva Costanera 3736 · Vitacura · Santiago", "25 a 27/04 · 2 noites",
     "Quarto Deluxe", "Café da manhã",
     "Hotel 5 estrelas no eixo mais elegante de Santiago, perto das lojas e restaurantes de Vitacura. "
     "Terraço na cobertura com hidromassagem e vista para a Cordilheira dos Andes, piscina coberta, spa, academia e restaurante."),
]


def card(h):
    key, nome, est, loc, datas, quarto, plano, txt = h
    fotos = "".join(f'<img src="{IMG}hotel/{key}/{i}.jpg" alt="{nome}" loading="lazy">' for i in range(1, 6))
    return f"""    <div class="city-block">
      <div class="city-head"><h3>{nome} <span style="color:var(--green-soft);font-size:.95rem">{est}</span></h3><span class="dates">{datas}</span></div>
      <div class="hgrid one">
        <div class="hotel"><div class="hotel-top"><div class="hotel-name">{BLDG}<span>{loc}</span></div></div><div class="hgal">{fotos}</div>
          <div class="hmeta">
            <div><b>Quarto:</b> {quarto}</div>
            <div><b>Regime:</b> {plano}</div>
          </div></div>
      </div>
      <p class="note">{txt}</p>
    </div>"""


def leg(code, data, de, hde, para, hpara, dur):
    return f"""      <div class="leg">
        <div class="fl"><b>LATAM {code}</b>{data}</div>
        <div class="rt"><div class="pt"><div class="code">{de}</div><div class="tm">{hde}</div></div><svg class="arrow" width="38" height="14" viewBox="0 0 38 14" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M0 7h36M30 1l6 6-6 6"/></svg><div class="pt"><div class="code">{para}</div><div class="tm">{hpara}</div></div></div>
        <div class="cls"><b>Econômica</b>voo direto · {dur}</div>
      </div>"""


def day(d, m, w, cidade, titulo, itens):
    li = "".join(f"<li>{i}</li>" for i in itens)
    return f"""    <div class="dayrow"><div class="daynum"><div class="d">{d}</div><div class="m">{m}</div><div class="w">{w}</div></div>
      <div class="daybody"><span class="city">{cidade}</span><h4>{titulo}</h4><ul>{li}</ul></div></div>"""


DIAS = [
    day("21", "abr", "quarta", "Santiago → Colchagua", "Chegada e brinde de boas-vindas", [
        f"Voo LATAM 8154, saída de São Paulo às 09h00 e chegada a Santiago às 12h20 {Q}",
        f"Recepção no aeroporto e micro-ônibus privativo até o Vale de Colchagua (cerca de 2h30) {Q}",
        f"Check-in no Cava Colchagua, no quarto dentro da barrica {Q}",
        f"Jantar de boas-vindas harmonizado, em 3 tempos, com apresentação do enólogo Boris {Q}",
        f"Entrega do kit do viajante {Q}",
    ]),
    day("22", "abr", "quinta", "Apalta", "O “grand cru” do Chile", [
        f"Clos Apalta (Lapostolle): visita à vinícola com degustação, 1h30 {Q}",
        f"Viña Montes: trekking pelos vinhedos em encosta {Q} · horário em ajuste com a Clos Apalta {C}",
        f"Almoço “Wine & Dine” no Fuegos de Apalta {C}",
        f"Jantar leve no hotel {C}",
    ]),
    day("23", "abr", "sexta", "Colchagua", "Mãos na uva e o seu próprio vinho", [
        f"Manhã na Viña Viu Manent: caminhada pelos vinhedos e passeio de carruagem {Q}",
        f"Almoço no Rayuela Wine &amp; Grill, dentro da Viu Manent {C}",
        f"15h00 · Viña Ravanal, “Monte o seu próprio vinho”: o grupo monta o blend em equipes, engarrafa, coloca rolha e cápsula, cria o rótulo e apresenta à equipe de enologia, com tábua de queijos. Cada equipe leva a sua garrafa {Q}",
        f"Noite livre em Santa Cruz {S}",
    ]),
    day("24", "abr", "sábado", "Millahue", "Festa da Vendimia na VIK", [
        f"Check-out e micro-ônibus com bagagens até a Viña VIK (cerca de 1h) {Q}",
        f"Festa Vendimia VIK 2027: vinho, gastronomia, arte e música ao vivo entre os vinhedos · data e ingresso {C}",
        f"Pernoite no hotel VIK, em suíte Full Experience, com jantar harmonizado {Q}",
    ]),
    day("25", "abr", "domingo", "VIK → Alto Maipo → Santiago", "Manhã na VIK e as cavas da Santa Rita", [
        f"Café da manhã com vista para o vale e tour pela vinícola VIK com degustação {Q}",
        f"Micro-ônibus com bagagens até o Alto Maipo (cerca de 1h30) {Q}",
        f"Almoço no Doña Paula, casa colonial centenária {C}",
        f"16h00 · Viña Santa Rita: tour pelas cavas históricas, 1h30 {Q}",
        f"Micro-ônibus até Santiago e check-in no NOI Vitacura {Q}",
    ]),
    day("26", "abr", "segunda", "Santiago", "Cultura, mar e despedida", [
        f"City tour panorâmico com guia: Plaza de Armas, Palacio de La Moneda, Cerro Santa Lucía, Lastarria e Bellavista {Q}",
        f"Almoço de frutos do mar no Ocean Pacific's {C}",
        f"Tarde livre para compras, com as dicas de vinho do Boris {S}",
        f"Jantar de despedida com seleção de vinhos raros escolhidos pelo Boris {C}",
        f"Micro-ônibus à disposição durante o dia e a noite {Q}",
    ]),
    day("27", "abr", "terça", "Santiago → São Paulo", "Retorno", [
        f"Café da manhã e check-out por volta das 11h00 {Q}",
        f"Micro-ônibus privativo até o aeroporto {Q}",
        f"Voo LATAM 8024, saída de Santiago às 14h55 e chegada a São Paulo às 19h55 {Q}",
    ]),
]

EXP = [
    ("Clos Apalta · Lapostolle", "Visita à vinícola com degustação, 1h30.", "22/04"),
    ("Viña Montes", "Trekking pelos vinhedos em encosta.", "22/04"),
    ("Viña Viu Manent", "Caminhada pelos vinhedos e passeio de carruagem, 1h15.", "23/04"),
    ("Viña Ravanal · Monte o seu próprio vinho", "Oficina de blend privativa, com engarrafamento, rótulo e tábua de queijos, cerca de 1h45.", "23/04"),
    ("Viña VIK", "Tour pela vinícola com degustação, incluído na hospedagem Full Experience.", "25/04"),
    ("Viña Santa Rita", "Tour pelas cavas históricas, 1h30.", "25/04"),
    ("City tour em Santiago", "Panorâmico, com guia, sem ingressos.", "26/04"),
]
GLASS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M8 2h8l-1 7a3 3 0 01-6 0z"/><path d="M12 12v8M8 22h8"/></svg>'
exp = "\n".join(f'    <div class="svc"><span class="ic">{GLASS}</span><div><div class="t">{t}</div><div class="d">{d}</div></div><div class="dt">{dt}</div></div>' for t, d, dt in EXP)

BUS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M3 11h18M7 20v-3M17 20v-3"/></svg>'
CHIP = '<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">{}</svg></span><b>{}</b>&nbsp;{}</div>'

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · Chile — Grupo Vendimia 2027</title>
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
    <div class="eyebrow">Proposta de viagem em grupo</div>
    <h1>CHILE <span class="amp">Vendimia 2027</span></h1>
    <div class="accent-line"></div>
    <p class="hero-sub">Experiência enogastronômica com curadoria do enólogo <b>Boris</b> · Colchagua, Apalta, Millahue, Alto Maipo e Santiago — <b>21 a 27 de abril de 2027</b></p>

    <div class="hero-img">
      <img src="{IMG}capa.jpg" alt="Vinhedos do Vale de Millahue com as cores de outono da vendimia" onerror="this.style.display='none'">
      <div class="cap">
        <div class="k">Vale de Millahue · Viña VIK · Chile</div>
        <div class="t">A colheita do Carménère, a festa na VIK e o seu próprio vinho</div>
      </div>
    </div>

    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>7 dias e 6 noites, com aéreo direto de São Paulo, 3 hotéis, 6 vinícolas e micro-ônibus privativo em todos os trajetos.</p>
        <p class="muted" style="margin-top:8px;font-size:.86rem">Proposta emitida em <b>{EMISSAO}</b> · valores em <b>BRL por pessoa</b> · <b>valor parcial</b>, ainda faltam itens a cotar</p>
      </div>
      <div class="r">
        <div class="lbl">Contato</div>
        <p>+55 41 99189-6076</p>
      </div>
    </div>

    <div class="gloss">
      {CHIP.format('<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>', '7', 'Dias')}
      {CHIP.format('<path d="M21 12.8A9 9 0 1111.2 3"/><path d="M21 3v5h-5"/>', '6', 'Noites')}
      {CHIP.format('<path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/>', '3', 'Hotéis')}
      {CHIP.format('<path d="M8 2h8l-1 7a3 3 0 01-6 0z"/><path d="M12 12v8M8 22h8"/>', '6', 'Vinícolas')}
    </div>
  </header>

  <section class="section sh">
    <span class="eyebrow">Como vocês chegam</span>
    <h2>Aéreo</h2>
    <div class="accent-line"></div>
    <div class="air">
      <div class="air-head"><span class="dir">Ida</span><span class="route">São Paulo → Santiago</span></div>
{leg("8154", "quarta, 21/04/2027", "GRU", "09h00", "SCL", "12h20", "4h20")}
    </div>
    <div class="air">
      <div class="air-head"><span class="dir">Volta</span><span class="route">Santiago → São Paulo</span></div>
{leg("8024", "terça, 27/04/2027", "SCL", "14h55", "GRU", "19h55", "4h00")}
      <div class="air-foot"><span class="lbl">1 mala de 23 kg por pessoa · horários sujeitos a alteração pela companhia</span><span class="val" style="font-size:.95rem">Incluído no valor</span></div>
    </div>
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Onde vocês ficam</span>
    <h2>Hotéis</h2>
    <div class="accent-line"></div>
{chr(10).join(card(h) for h in HOTEIS)}
  </section>

  <section class="section sh">
    <span class="eyebrow">Como o grupo se move</span>
    <h2>Transporte</h2>
    <div class="accent-line"></div>
    <div class="svc"><span class="ic">{BUS}</span><div><div class="t">Micro-ônibus privativo com motorista</div><div class="d">Exclusivo do grupo do desembarque ao embarque, com espaço para as bagagens e as caixas de vinho. À disposição o dia todo em Colchagua (22 e 23/04), no dia da VIK, Santa Rita e Santiago (25/04) e em Santiago (26/04). Ninguém dirige depois das degustações.</div></div><div class="dt">21 a 27/04</div></div>
    <div class="svc"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="7" r="3.5"/><path d="M5 21c0-4 3-6 7-6s7 2 7 6"/></svg></span><div><div class="t">Guia acompanhante bilíngue <span class="tag-c">a confirmar</span></div><div class="d">Guia em português e espanhol em todos os serviços. Em definição com o enólogo Boris; ainda não está no valor.</div></div><div class="dt">21 a 27/04</div></div>
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">A curadoria</span>
    <h2>Vinícolas e experiências</h2>
    <div class="accent-line"></div>
{exp}
  </section>

  <section class="section sh">
    <span class="eyebrow">Dia a dia</span>
    <h2>Roteiro</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px"><span class="tag-q" style="margin-left:0">cotado</span> está no valor · <span class="tag-c" style="margin-left:0">a confirmar</span> ainda sem valor, fora do total · <span class="tag-s" style="margin-left:0">sugestão</span> tempo livre</p>
{chr(10).join(DIAS)}
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Investimento</span>
    <h2>Valor do pacote</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valor em <b>BRL por pessoa</b>, em apartamento duplo, para grupo mínimo de 10 pagantes. Nada reservado, apenas cotado.</p>
    <div class="partial"><b>Atenção: este ainda não é o valor final.</b> O valor abaixo é parcial. Ainda faltam cotar alguns itens do roteiro, listados logo abaixo, e o valor final por pessoa será maior.</div>
    <div class="flval"><span class="lbl">Valor parcial com aéreo · por pessoa</span><div class="amt"><div class="t">{VALOR}</div><div class="p">em até 8x · ainda sem os itens a cotar</div></div></div>

    <h4 class="pend-h">Itens que faltam cotar para chegar ao valor final</h4>
    <div class="pend">
      <div class="pr"><span class="pd">22/04</span><span class="pi">Almoço “Wine &amp; Dine” no Fuegos de Apalta</span><span class="tag-c">a cotar</span></div>
      <div class="pr"><span class="pd">22/04</span><span class="pi">Jantar leve no hotel</span><span class="tag-c">a cotar</span></div>
      <div class="pr"><span class="pd">23/04</span><span class="pi">Almoço no Rayuela Wine &amp; Grill, na Viu Manent</span><span class="tag-c">a cotar</span></div>
      <div class="pr"><span class="pd">24/04</span><span class="pi">Ingresso da Festa Vendimia VIK 2027 (data ainda não anunciada)</span><span class="tag-c">a cotar</span></div>
      <div class="pr"><span class="pd">25/04</span><span class="pi">Almoço no Doña Paula, no Alto Maipo</span><span class="tag-c">a cotar</span></div>
      <div class="pr"><span class="pd">26/04</span><span class="pi">Almoço de frutos do mar no Ocean Pacific's</span><span class="tag-c">a cotar</span></div>
      <div class="pr"><span class="pd">26/04</span><span class="pi">Jantar de despedida com vinhos selecionados pelo Boris</span><span class="tag-c">a cotar</span></div>
      <div class="pr"><span class="pd">21 a 27/04</span><span class="pi">Guia acompanhante bilíngue (português e espanhol) em todos os serviços</span><span class="tag-c">a cotar</span></div>
      <div class="pr"><span class="pd">21 a 27/04</span><span class="pi">Curadoria e acompanhamento do enólogo Boris</span><span class="tag-c">a cotar</span></div>
      <div class="pr"><span class="pd">21 a 27/04</span><span class="pi">Gorjetas de guias, motoristas e restaurantes</span><span class="tag-c">a cotar</span></div>
    </div>
    <p class="note">Assim que esses itens forem cotados, eles são somados ao valor parcial e a proposta é atualizada com o <b>valor final por pessoa</b>.</p>
    <p class="note"><b>Como é calculado:</b> valor por pessoa em apartamento duplo, com aéreo, hospedagem, experiências, transporte e seguro, para grupo mínimo de 10 pagantes. <b>Valor final = valor parcial + itens a cotar.</b></p>

    <h4 style="margin-top:26px;font-size:.9rem">O pacote inclui</h4>
    <ul class="incl">
      <li>Aéreo LATAM São Paulo ⇄ Santiago, voo direto, classe econômica, 1 mala de 23 kg</li>
      <li>3 noites no Cava Colchagua, em quarto premium, com café da manhã</li>
      <li>1 noite no hotel VIK, em suíte Full Experience</li>
      <li>2 noites no NOI Vitacura, em quarto Deluxe, com café da manhã</li>
      <li>Jantar de boas-vindas harmonizado, com o enólogo Boris</li>
      <li>Clos Apalta, Montes, Viu Manent, Ravanal, VIK e Santa Rita</li>
      <li>Oficina de blend “Monte o seu próprio vinho”, na Ravanal</li>
      <li>City tour panorâmico em Santiago, com guia</li>
      <li>Micro-ônibus privativo com motorista em todos os trajetos</li>
      <li>Kit do viajante</li>
      <li>Seguro viagem</li>
    </ul>

    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p>Em até 8x.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Saída 21/04/2027 · retorno 27/04/2027</p>
        <p class="muted" style="margin-top:8px;font-size:.82rem">Itens cotados em pesos chilenos convertidos a CLP 178 = R$ 1 (referência de 19/12/2026). Valores finais conforme disponibilidade, câmbio e número de participantes na data da reserva.</p>
      </div>
    </div>

    <div class="obs">
      <h4>Não inclui</h4>
      <ul>
        <li>Almoço de 21/04 e refeições das noites livres (23/04 e 25/04)</li>
        <li>Bebidas fora dos menus harmonizados · compras de vinho e despacho de caixas</li>
        <li>Tratamentos de spa · despesas pessoais</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>A data da Festa Vendimia VIK 2027 ainda não foi anunciada. O roteiro foi desenhado para a festa no sábado, 24/04; se a data mudar, as datas da viagem acompanham, com a mesma estrutura.</li>
        <li>A VIK tem só 22 suítes e público limitado na festa: a confirmação depende de bloqueio antecipado de suítes e ingressos.</li>
        <li>Saída confirmada com mínimo de 10 pagantes. O aéreo é garantido somente após o bloqueio dos assentos.</li>
        <li>Brasileiros entram no Chile com RG emitido há menos de 10 anos ou passaporte válido.</li>
        <li>Garrafas de vinho viajam na mala despachada, bem embaladas; verifique a cota de bebidas da Receita Federal.</li>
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
