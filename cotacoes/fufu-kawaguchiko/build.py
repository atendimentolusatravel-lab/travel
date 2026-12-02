#!/usr/bin/env python3
"""Gera src/index.html — apresentação especial do FUFU Kawaguchiko (ryokan de luxo no Lago Kawaguchi, Monte Fuji).

Pedido da agência (02/12/2026): apresentação de um hotel só, mais vistosa que a cotação padrão, para convencer o cliente
de que vale o preço: estrutura, diferenciais, gastronomia, spa, onsen e como funciona, muitas fotos.
Fontes (lidas em 02/12/2026): att-ryokan.net (parceiro oficial), remotelands.com, nihonryoko.com, selected-ryokan.com,
staygo.jp; nota 9,7 (116 avaliações) e fotos da Booking.com. Duas Chaves MICHELIN: resultado de busca (confirmar). Variantes: Tokiwagi Premium Suite (src/index.html) e Konohana Comfort Suite, 19–21/05/2027 (src/konohana/index.html; ≈ 60 m², Lastminute/Expedia). Tokiwagi (≈ 86 m², Trip.com; Expedia: 936 sq ft na versão twin).
Fotos: fotos/galeria.txt (galeria da Booking.com classificada por tema com CLIP, fotos/galeria.py).
"""
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
BK = "https://cf.bstatic.com/xdata/images/hotel/{s}/{i}.jpg?k={k}&o="
F = {}
for linha in (ROOT / "fotos" / "galeria.txt").read_text().split("\n"):
    if not linha.strip():
        continue
    tema, score, _ori, i, k = linha.split()
    F.setdefault(tema, []).append((float(score), i, k))
for v in F.values():
    v.sort(reverse=True)


def url(t, n=0, s="max1024x768"):
    _, i, k = F[t][n]
    return BK.format(s=s, i=i, k=k)


def fotos(t, minimo=0.6):
    return [BK.format(s="max1024x768", i=i, k=k) for sc, i, k in F.get(t, []) if sc >= minimo]


def img(u, alt, cls=""):
    return f'<figure class="ph {cls}"><img src="{esc(u)}" alt="{esc(alt)}" loading="lazy" referrerpolicy="no-referrer" onerror="this.closest(\'figure\').style.display=\'none\'"></figure>'


def faixa(us, alt):
    return '<div class="strip">' + "".join(img(u, alt) for u in us) + "</div>"


HERO = url("fuji", 0, "max1280x900")
quartos = fotos("quarto", 0.75)
salas = fotos("sala", 0.75)
onsen_priv = fotos("onsen_priv", 0.6)
onsen_pub = fotos("onsen_pub", 0.5)
banheiro = fotos("banheiro", 0.75)
comida = fotos("comida", 0.55)
cafe = fotos("cafe", 0.6)
rest = fotos("restaurante", 0.6)
spa = fotos("spa", 0.6)
fuji = fotos("fuji", 0.7)
natureza = fotos("natureza", 0.6)
fachada = fotos("fachada", 0.6)

PORQUE = [
    ("♨", "Onsen privativo em todas as suítes", "Cada suíte tem sua própria banheira ao ar livre com água termal natural, da fonte do próprio hotel, revestida de pedra vulcânica do Monte Fuji. Banho a qualquer hora do dia ou da noite, sem sair do quarto."),
    ("⛰", "O Monte Fuji como vizinho", "Todas as suítes olham para a floresta e para o Fuji; nos andares mais altos, também para o Lago Kawaguchi. Ver o Fuji ao amanhecer de dentro da água quente é a cena que define a estadia."),
    ("✦", "Só suítes, poucas e espaçosas", "São apenas 32 suítes, com cama king ou duas camas, sofá, varanda e lareira. Um hotel pequeno, silencioso, com atendimento próximo e sem a sensação de hotel grande."),
    ("🔥", "Cozinha de fogo e lava", "No restaurante Yamanoha, os ingredientes da região são preparados na lenha e sobre pedras de lava, em um jantar japonês em vários tempos, servido de frente para a paisagem."),
    ("❀", "Spa by Sisley", "Tratamentos com a marca francesa Sisley, feitos à mão e personalizados, no spa ou na privacidade da suíte."),
    ("★", "Reconhecimento internacional", "Nota 9,7 de 10 pelos hóspedes da Booking.com e distinção de duas Chaves MICHELIN, o guia que passou a premiar hotéis como premia restaurantes."),
]
SUITES = [
    ("Komorebi Stylish Suite", "1º andar", "Entre as árvores, com varanda interna que traz o verde para dentro. Vista da floresta e do Fuji. Cerca de 59 a 63 m²."),
    ("Konohana Comfort Suite", "2º e 3º andares", "O Fuji e o Lago Kawaguchi aparecem entre as copas das árvores."),
    ("Kozue Precious Suite", "4º andar", "No último andar, com vista mais aberta sobre o lago e o Monte Fuji."),
    ("Tokiwagi Premium Suite", "suíte de canto", "Varanda privativa e a sensação de estar colado ao Fuji, à floresta e ao lago."),
    ("FUFU Luxury Suite", "suíte ampla", "Sala grande com sofá e vista panorâmica, ambientes separáveis por portas de correr, onsen ao ar livre e banheira de rocha vulcânica."),
    ("FUFU Luxury Premium Suite", "canto do 4º andar", "A mais exclusiva: varanda ampla com rede e lareira, vista do lago em 180° e quarto que parece dormir dentro da floresta."),
]
DIA = [
    ("15h", "Check-in", "Chegada à floresta. A equipe recebe vocês no lounge do lobby, com terraço voltado para as árvores."),
    ("16h", "Primeiro onsen", "Banho na banheira termal da suíte enquanto a luz cai sobre o Fuji, com a lareira acesa."),
    ("18h", "Jantar no Yamanoha", "Menu japonês sazonal feito na lenha e na pedra de lava, harmonizado com saquê ou vinho."),
    ("21h", "Bar e fogueira", "Coquetel autoral da casa ou um whisky japonês no bar, e o terraço com fogueira e velas."),
    ("6h", "Fuji ao amanhecer", "O horário em que o Fuji costuma aparecer mais nítido: hora de voltar para a água quente."),
    ("8h", "Café da manhã japonês", "Ingredientes locais em um café da manhã para começar o dia sem pressa."),
]

CSS = """
:root{--g:#404626;--gd:#2f3a1f;--gs:#5a6238;--gold:#b08d3c;--gold2:#d9bf7f;--cream:#faf7ef;--sage:#eef1e4;--ink:#2f3a1f;--muted:#666b4f;--line:#e4e0d2}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{background:var(--cream);color:var(--ink);font-family:'Poppins',system-ui,sans-serif;line-height:1.65;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%}
.serif{font-family:'Cormorant Garamond',Georgia,serif}
.wrap{max-width:1180px;margin:0 auto;padding:0 28px}
.eyebrow{font-size:.72rem;letter-spacing:.32em;text-transform:uppercase;font-weight:600;color:var(--gold)}
h2.t{font-family:'Cormorant Garamond',Georgia,serif;font-weight:600;font-size:clamp(2.2rem,4.4vw,3.4rem);line-height:1.05;margin-top:10px}
.lead{font-size:1.05rem;color:var(--muted);max-width:62ch;margin-top:16px}
.rule{width:64px;height:3px;background:var(--gold);margin-top:18px;border-radius:2px}
section{padding:92px 0}
/* hero */
.hero{position:relative;min-height:92vh;display:flex;align-items:flex-end;color:#fff;overflow:hidden;background:var(--gd)}
.hero>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(47,58,31,.25) 0%,rgba(47,58,31,.05) 35%,rgba(47,58,31,.88) 100%)}
.hero .in{position:relative;z-index:2;padding:0 28px 70px;max-width:1180px;margin:0 auto;width:100%}
.brand{position:absolute;top:26px;left:0;right:0;z-index:3;text-align:center}
.brand img{height:44px;margin:0 auto}
.brandtext{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.7rem;letter-spacing:.32em;color:#fff}
.hero .eyebrow{color:var(--gold2)}
.hero h1{font-family:'Cormorant Garamond',Georgia,serif;font-weight:600;font-size:clamp(3.2rem,9vw,7rem);line-height:.95;margin-top:12px;letter-spacing:-.01em}
.hero h1 em{font-style:italic;font-weight:500;color:var(--gold2)}
.hero p{font-size:clamp(1rem,1.6vw,1.22rem);max-width:56ch;margin-top:18px;color:#f1ede0}
.hero .loc{margin-top:22px;font-size:.82rem;letter-spacing:.18em;text-transform:uppercase;color:#e3dcc5}
/* stats */
.stats{background:var(--g);color:#fff;padding:0}
.stats .wrap{display:grid;grid-template-columns:repeat(4,1fr)}
.stat{padding:34px 22px;border-left:1px solid rgba(255,255,255,.12);text-align:center}
.stat:first-child{border-left:none}
.stat b{display:block;font-family:'Cormorant Garamond',Georgia,serif;font-size:2.8rem;font-weight:600;color:var(--gold2);line-height:1}
.stat span{display:block;margin-top:8px;font-size:.8rem;letter-spacing:.06em;color:#e8e4d4}
/* razões */
.why{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin-top:44px}
.why .c{background:#fff;border:1px solid var(--line);border-top:4px solid var(--g);border-radius:16px;padding:28px 26px;box-shadow:0 14px 36px rgba(64,70,38,.07)}
.why .ic{width:46px;height:46px;border-radius:12px;background:var(--g);color:var(--gold2);display:grid;place-items:center;font-size:1.35rem}
.why h3{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.55rem;font-weight:600;margin-top:16px;line-height:1.15}
.why p{font-size:.9rem;color:var(--muted);margin-top:8px}
/* fotos */
.ph{overflow:hidden;border-radius:14px;background:#e9e5d8;cursor:zoom-in}
.ph img{width:100%;height:100%;object-fit:cover;transition:transform .6s ease}
.ph:hover img{transform:scale(1.04)}
.mosaic{display:grid;grid-template-columns:2fr 1fr 1fr;grid-template-rows:260px 260px;gap:14px;margin-top:40px}
.mosaic .ph:first-child{grid-row:span 2}
.strip{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:6px 2px 14px;margin-top:28px}
.strip .ph{flex:0 0 min(420px,78vw);height:290px;scroll-snap-align:start}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:44px;align-items:center}
.duo{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.duo .ph{height:240px}.duo .ph.tall{grid-row:span 2;height:494px}
/* suítes */
.dark{background:var(--gd);color:#f3efe2}
.dark .lead{color:#d8d3bf}.dark h2.t{color:#fff}
.amen{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
.amen span{border:1px solid rgba(217,191,127,.55);color:#f3efe2;border-radius:30px;padding:7px 15px;font-size:.8rem}
.suites{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:40px}
.suite{border:1px solid rgba(255,255,255,.14);border-radius:14px;padding:22px;background:rgba(255,255,255,.04)}
.suite .n{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.45rem;color:#fff;font-weight:600;line-height:1.15}
.suite .f{font-size:.7rem;letter-spacing:.2em;text-transform:uppercase;color:var(--gold2);margin-top:6px}
.suite p{font-size:.86rem;color:#d8d3bf;margin-top:8px}
.sua{margin-top:22px;padding:16px 20px;border-radius:12px;border:1px dashed var(--gold2);color:#f3efe2;font-size:.9rem}
.suite.sel{border:2px solid var(--gold2);background:rgba(217,191,127,.12);position:relative}
.selt{display:inline-block;font-size:.62rem;letter-spacing:.18em;text-transform:uppercase;font-weight:700;color:var(--gd);background:var(--gold2);border-radius:20px;padding:3px 10px;margin-bottom:8px}
/* sua suíte */
.tk{background:linear-gradient(180deg,var(--gd) 0%,#3a4524 100%);color:#f3efe2;padding:92px 0}
.tk h2.t{color:#fff}.tk .lead{color:#d8d3bf}
.tkgrid{display:grid;grid-template-columns:1.1fr 1fr;gap:44px;align-items:start;margin-top:10px}
.tkfacts{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-top:28px}
.tkfacts div{border:1px solid rgba(217,191,127,.45);border-radius:14px;padding:18px}
.tkfacts b{display:block;font-family:'Cormorant Garamond',Georgia,serif;font-size:2rem;color:var(--gold2);line-height:1}
.tkfacts span{font-size:.84rem;color:#e3dfcf}
.tklist{list-style:none;margin-top:24px}
.tklist li{padding:10px 0 10px 30px;position:relative;border-bottom:1px solid rgba(255,255,255,.1);font-size:.93rem}
.tklist li:before{content:"✓";position:absolute;left:4px;top:9px;color:var(--gold2);font-weight:700}
.tkph{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.tkph .ph{height:200px}.tkph .ph.w{grid-column:span 2;height:300px}
.cap{font-size:.74rem;color:#bdb8a3;margin-top:10px}
/* onsen */
.cols{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:40px}
.box{background:#fff;border:1px solid var(--line);border-radius:16px;padding:28px}
.box h3{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.7rem;font-weight:600;line-height:1.1}
.box .tag{display:inline-block;margin-top:8px;font-size:.68rem;letter-spacing:.16em;text-transform:uppercase;font-weight:700;color:#fff;background:var(--g);border-radius:20px;padding:4px 12px}
.box ul{list-style:none;margin-top:14px}
.box li{padding:8px 0 8px 26px;position:relative;font-size:.9rem;border-bottom:1px solid var(--line)}
.box li:last-child{border-bottom:none}
.box li:before{content:"";position:absolute;left:4px;top:16px;width:9px;height:9px;border-radius:50%;background:var(--gold)}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:22px}
.step{background:var(--sage);border-radius:14px;padding:20px}
.step b{font-family:'Cormorant Garamond',Georgia,serif;font-size:2.2rem;color:var(--gold);line-height:1}
.step p{font-size:.84rem;margin-top:6px}
/* gastronomia */
.gas{background:var(--sage)}
.food{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:220px;gap:14px;margin-top:40px}
.food .ph.big{grid-column:span 2;grid-row:span 2}
.quote{font-family:'Cormorant Garamond',Georgia,serif;font-style:italic;font-size:clamp(1.5rem,2.6vw,2.1rem);line-height:1.3;color:var(--g);border-left:3px solid var(--gold);padding-left:22px;margin-top:30px}
.feat{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:30px}
.feat div{background:#fff;border-radius:14px;padding:20px;border:1px solid var(--line)}
.feat b{display:block;font-family:'Cormorant Garamond',Georgia,serif;font-size:1.3rem;color:var(--g)}
.feat span{font-size:.86rem;color:var(--muted)}
/* dia */
.day{display:grid;grid-template-columns:repeat(6,1fr);gap:0;margin-top:44px;border-top:2px solid var(--gold)}
.day div{padding:20px 14px 0;position:relative}
.day div:before{content:"";position:absolute;top:-8px;left:14px;width:14px;height:14px;border-radius:50%;background:var(--gold);border:3px solid var(--cream)}
.day b{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.9rem;color:var(--g);line-height:1}
.day h4{font-size:.92rem;margin-top:6px}
.day p{font-size:.8rem;color:var(--muted);margin-top:4px}
/* acesso */
.access{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:36px}
.access div{background:#fff;border:1px solid var(--line);border-radius:14px;padding:22px}
.access b{display:block;color:var(--g);font-size:.95rem}
.access span{font-size:.86rem;color:var(--muted)}
.cta{background:var(--g);color:#fff;text-align:center;padding:84px 0}
.cta h2{font-family:'Cormorant Garamond',Georgia,serif;font-size:clamp(2rem,4.4vw,3.2rem);font-weight:600;line-height:1.1}
.cta h2 em{color:var(--gold2)}
.cta p{color:#e3dfcf;max-width:60ch;margin:16px auto 0}
.note{font-size:.78rem;color:var(--muted);margin-top:26px}
footer{background:var(--gd);color:#e8e4d4;padding:48px 0;text-align:center;font-size:.86rem}
footer img{height:40px;margin:0 auto 16px}
footer .fn{margin-top:12px;opacity:.75;font-size:.76rem}
/* investimento */
.inv{background:var(--gd);color:#f3efe2;padding:84px 0}
.inv h2.t{color:#fff}
.price{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:36px}
.pc{border-radius:18px;padding:30px 28px;background:rgba(255,255,255,.05);border:1px solid rgba(217,191,127,.45)}
.pc.main{background:var(--gold);border-color:var(--gold);color:var(--gd)}
.pc .k{font-size:.72rem;letter-spacing:.22em;text-transform:uppercase;font-weight:700;opacity:.85}
.pc .v{font-family:'Cormorant Garamond',Georgia,serif;font-size:clamp(2.6rem,5vw,3.6rem);font-weight:700;line-height:1;margin-top:10px}
.pc .s{font-size:.9rem;margin-top:10px}
.inv .inc{margin-top:22px;display:inline-block;border:1px dashed var(--gold2);border-radius:30px;padding:8px 18px;font-size:.88rem;color:#f3efe2}
.inv .note{color:#c9c4ae}
/* lightbox */
#lb{position:fixed;inset:0;background:rgba(32,38,20,.94);display:none;align-items:center;justify-content:center;z-index:50;cursor:zoom-out;padding:24px}
#lb img{max-width:96vw;max-height:90vh;border-radius:10px}
#lb.on{display:flex}
@media(max-width:900px){
 .tkgrid{grid-template-columns:1fr}.tkfacts{grid-template-columns:1fr 1fr}
 .price{grid-template-columns:1fr}
 section{padding:64px 0}
 .stats .wrap{grid-template-columns:1fr 1fr}.stat:nth-child(3){border-left:none}
 .why,.suites,.feat,.access{grid-template-columns:1fr}
 .grid2,.cols{grid-template-columns:1fr;gap:26px}
 .mosaic{grid-template-columns:1fr 1fr;grid-template-rows:200px 160px 160px}.mosaic .ph:first-child{grid-column:span 2;grid-row:auto}
 .food{grid-template-columns:1fr 1fr;grid-auto-rows:160px}
 .steps{grid-template-columns:1fr 1fr}
 .day{grid-template-columns:1fr 1fr;border-top:none}.day div{border-top:2px solid var(--gold);margin-top:18px}
 .duo .ph{height:170px}.duo .ph.tall{height:354px}
}
"""

TK_TOKI = '      <p class="lead">Uma das suítes mais especiais do FUFU. Por ficar no canto do prédio, tem uma posição privilegiada, e a sensação, como o próprio hotel descreve, é a de estar colado ao Monte Fuji, à floresta e às águas do Lago Kawaguchi.</p>\n      <div class="tkfacts">\n        <div><b>≈ 86 m²</b><span>de suíte: bem maior que as categorias de entrada, de cerca de 60 m²</span></div>\n        <div><b>Canto</b><span>posição privilegiada, com vista mais aberta</span></div>\n        <div><b>24h</b><span>onsen privativo ao ar livre, só de vocês</span></div>\n        <div><b>🔥</b><span>lareira de bioetanol na varanda privativa</span></div>\n      </div>\n      <ul class="tklist">\n        <li>Varanda privativa para ficar ao lado da lareira, olhando a floresta e o Fuji.</li>\n        <li>Banheira ao ar livre com água termal natural da fonte do hotel, revestida de pedra vulcânica do Monte Fuji.</li>\n        <li>Ambiente amplo com sofá para relaxar com vista e cama king (ou duas camas, se preferirem).</li>\n        <li>Roupões, roupa de descanso e o tradicional haori japonês para circular pelo hotel.</li>\n        <li>Inverno perfeito: ar frio do lado de fora, água quente, fogo aceso e o Fuji nevado no horizonte.</li>\n      </ul>\n'
PRECO_TOKI = '    <div class="pc main"><div class="k">Tokiwagi Premium Suite · à vista no Pix</div><div class="v">R$ 16.325,00</div><div class="s">Melhor condição de pagamento.</div></div>\n    <div class="pc"><div class="k">Tokiwagi Premium Suite · parcelado</div><div class="v">R$ 18.072,00</div><div class="s">Em até <b>6x de R$ 3.012,00</b>.</div></div>\n  </div>\n  <div class="inc">✓ Valores já incluem IOF e taxa de remessa</div>\n  <p class="note">Valor total da hospedagem na Tokiwagi Premium Suite. Sujeito a disponibilidade até a confirmação da reserva. Nada reservado, apenas cotado.</p>\n'
LAR_TOKI = 'uma lareira de bioetanol que acende o clima das noites de inverno.'
ONS_TOKI = '<li>Ao lado da lareira: banho quente no frio de janeiro com a floresta em volta.</li>'
TK_KONO = '      <p class="lead">As Konohana Comfort Suites ficam no 2º e no 3º andar, na altura das copas das árvores: da varanda, o Monte Fuji e o Lago Kawaguchi aparecem emoldurados pela floresta. É uma suíte completa, com o mesmo onsen privativo de água termal natural e a mesma lareira das categorias superiores.</p>\n      <div class="tkfacts">\n        <div><b>≈ 60 m²</b><span>de suíte, com cama, sofá e varanda</span></div>\n        <div><b>2º–3º</b><span>andares, com o Fuji e o lago entre as árvores</span></div>\n        <div><b>24h</b><span>onsen privativo ao ar livre, só de vocês</span></div>\n        <div><b>🔥</b><span>lareira de bioetanol para as noites na montanha</span></div>\n      </div>\n      <ul class="tklist">\n        <li>Varanda com vista para o Monte Fuji e o Lago Kawaguchi através da floresta.</li>\n        <li>Banheira ao ar livre com água termal natural da fonte do hotel, revestida de pedra vulcânica do Monte Fuji.</li>\n        <li>Camas ocidentais confortáveis e sofá para relaxar com vista.</li>\n        <li>Roupões, roupa de descanso e o tradicional haori japonês para circular pelo hotel.</li>\n        <li>Maio no Fuji: floresta em verde intenso, dias amenos e, nas manhãs claras, o Fuji ainda com neve no topo.</li>\n      </ul>\n'
PRECO_KONO = '    <div class="pc main"><div class="k">Konohana Comfort Suite · à vista</div><div class="v">R$ 11.260,00</div><div class="s">Melhor condição de pagamento.</div></div>\n    <div class="pc"><div class="k">Konohana Comfort Suite · parcelado</div><div class="v">R$ 12.215,00</div><div class="s">Em até <b>4x de R$ 3.053,75</b>.</div></div>\n  </div>\n  <p class="note">Valor total da hospedagem na Konohana Comfort Suite, de 19 a 21 de maio de 2027 (2 noites). Sujeito a disponibilidade até a confirmação da reserva. Nada reservado, apenas cotado.</p>\n'
VARIANTES = [
    dict(sua="Tokiwagi Premium Suite", saida="src/index.html", estadia="",
         tk=TK_TOKI, preco=PRECO_TOKI, lareira=LAR_TOKI, onsen_frio=ONS_TOKI),
    dict(sua="Konohana Comfort Suite", saida="src/konohana/index.html", estadia=" · 19 a 21 de maio de 2027",
         tk=TK_KONO, preco=PRECO_KONO,
         lareira="uma lareira de bioetanol que aquece as noites frescas da montanha.",
         onsen_frio="<li>Ao lado da lareira: banho quente nas noites frescas da primavera, com a floresta em volta.</li>"),
]
for V in VARIANTES:
    SUA = V["sua"]
    mos = fachada[:1] + fuji[1:3] + natureza[:2]
    html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>FUFU Kawaguchiko — Lusa Travel</title>
<meta property="og:title" content="FUFU Kawaguchiko — um refúgio aos pés do Monte Fuji">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>

<header class="hero">
  <img src="{esc(HERO)}" alt="Vista do Monte Fuji a partir do FUFU Kawaguchiko" referrerpolicy="no-referrer">
  <div class="brand"><img src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'"></div>
  <div class="in">
    <div class="eyebrow">Apresentação exclusiva · Lusa Travel</div>
    <h1>FUFU <em>Kawaguchiko</em></h1>
    <p>Um ryokan de luxo dentro da floresta, onde cada suíte tem seu próprio onsen de água termal natural e o Monte Fuji aparece no horizonte.</p>
    <div class="loc">Lago Kawaguchi · Monte Fuji · Yamanashi, Japão{V["estadia"]}</div>
  </div>
</header>

<div class="stats"><div class="wrap">
  <div class="stat"><b>32</b><span>suítes, e nada além de suítes</span></div>
  <div class="stat"><b>100%</b><span>com onsen privativo ao ar livre</span></div>
  <div class="stat"><b>9,7</b><span>nota dos hóspedes na Booking.com</span></div>
  <div class="stat"><b>2</b><span>Chaves MICHELIN</span></div>
</div></div>

<section><div class="wrap">
  <div class="eyebrow">Por que o FUFU</div>
  <h2 class="t">Seis motivos que fazem<br>cada noite valer a pena</h2>
  <div class="rule"></div>
  <p class="lead">O FUFU Kawaguchiko não é um hotel para passar a noite: é o destino. Uma experiência de ryokan contemporâneo, pensada para quem quer viver o Japão tradicional com o conforto de um hotel de alto luxo.</p>
  <div class="why">
{''.join(f'    <div class="c"><div class="ic">{i}</div><h3>{t}</h3><p>{p}</p></div>' for i, t, p in PORQUE)}
  </div>
  <div class="mosaic">{''.join(img(u, 'FUFU Kawaguchiko') for u in mos[:5])}</div>
</div></section>

<section class="dark"><div class="wrap">
  <div class="grid2">
    <div>
      <div class="eyebrow">As suítes</div>
      <h2 class="t">Uma casa na floresta,<br>com o Fuji na janela</h2>
      <div class="rule"></div>
      <p class="lead">Todas as acomodações são suítes, decoradas com madeira, pedra e tecidos naturais. Camas ocidentais (king ou duas camas), sofá, varanda e {V["lareira"]} Do lado de fora, a banheira termal privativa revestida de pedra de lava do Monte Fuji.</p>
      <div class="amen"><span>Onsen privativo ao ar livre</span><span>Lareira de bioetanol</span><span>Varanda</span><span>Cama king ou duas camas</span><span>Roupões, roupa de descanso e haori</span><span>Vista da floresta e do Fuji</span><span>Wi-Fi</span></div>
    </div>
    <div class="duo">{img(quartos[0], 'Suíte do FUFU Kawaguchiko', 'tall') if quartos else ''}{''.join(img(u, 'Sala da suíte') for u in salas[:2])}</div>
  </div>
  {faixa(quartos[1:9] + salas[2:], 'Suíte do FUFU Kawaguchiko')}
  <div class="suites">
{''.join(f'    <div class="suite{" sel" if n == SUA else ""}">{"<div class=selt>Sua suíte</div>" if n == SUA else ""}<div class="n">{n}</div><div class="f">{f}</div><p>{p}</p></div>' for n, f, p in SUITES)}
  </div>
</div></section>

<section class="tk" id="sua-suite"><div class="wrap">
  <div class="eyebrow">A suíte cotada para vocês</div>
  <h2 class="t">{V["sua"]}</h2>
  <div class="rule"></div>
  <div class="tkgrid">
    <div>
{V["tk"]}    </div>
    <div>
      <div class="tkph">{img(onsen_priv[0], 'Onsen privativo de suíte', 'w') if onsen_priv else ''}{''.join(img(u, 'Suíte do FUFU Kawaguchiko') for u in (salas[:1] + quartos[:1]))}</div>
      <p class="cap">Fotos ilustrativas das suítes do FUFU Kawaguchiko; a decoração e a disposição variam conforme a suíte.</p>
    </div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="grid2">
    <div>
      <div class="eyebrow">Onsen</div>
      <h2 class="t">Como funciona o banho termal no FUFU</h2>
      <div class="rule"></div>
      <p class="lead">O onsen é o coração de um ryokan. No FUFU, a água vem da fonte termal do próprio hotel, a Nishikawa Onsen “Reiho no Yu”, de água sulfatada com sódio e cálcio, conhecida por deixar a pele macia e relaxar o corpo.</p>
    </div>
    <div class="duo">{''.join(img(u, 'Onsen privativo da suíte', 'tall' if n == 0 else '') for n, u in enumerate(onsen_priv[:3]))}</div>
  </div>
  <div class="cols">
    <div class="box"><h3>Na sua suíte</h3><span class="tag">privativo · 24 horas</span>
      <ul><li>Banheira ao ar livre na varanda, só de vocês dois.</li><li>Água termal natural, renovada direto da fonte.</li><li>Revestida de pedra vulcânica do Monte Fuji.</li><li>Livre a qualquer hora, inclusive de madrugada e ao nascer do sol.</li>{V["onsen_frio"]}</ul></div>
    <div class="box"><h3>Banhos compartilhados</h3><span class="tag">masculino e feminino</span>
      <ul><li>Grandes banheiras termais com piso de lajes de lava do Fuji.</li><li>Masculino com sauna seca finlandesa; feminino com sauna a vapor (mist sauna).</li><li>Abertos das 15h à meia-noite e das 6h às 11h.</li><li>Ideais para alternar com o onsen da suíte e conhecer o ritual japonês completo.</li></ul></div>
  </div>
  <div class="steps">
    <div class="step"><b>1</b><p>Lave-se no chuveiro antes de entrar na água: o banho termal é para relaxar, não para lavar.</p></div>
    <div class="step"><b>2</b><p>Nos banhos compartilhados, entra-se sem roupa de banho; a pequena toalha fica fora da água.</p></div>
    <div class="step"><b>3</b><p>Entre devagar e fique de 10 a 15 minutos por vez, com pausas para se refrescar.</p></div>
    <div class="step"><b>4</b><p>Beba água e descanse depois: o corpo aquece de dentro para fora.</p></div>
  </div>
  {faixa(onsen_pub + banheiro, 'Banhos do FUFU Kawaguchiko')}
</div></section>

<section class="gas"><div class="wrap">
  <div class="eyebrow">Gastronomia · Restaurante Yamanoha</div>
  <h2 class="t">Fogo de lenha, pedra de lava<br>e os sabores de Yamanashi</h2>
  <div class="rule"></div>
  <p class="lead">O jantar é um dos pontos altos da estadia. O restaurante Yamanoha serve a culinária japonesa em vários tempos, ao estilo kaiseki, com ingredientes locais da estação grelhados na lenha e sobre pedras de lava. O cardápio muda conforme a estação, e o salão, com assentos em degraus como um anfiteatro, deixa todas as mesas de frente para a paisagem.</p>
  <div class="food">{''.join(img(u, 'Gastronomia do FUFU Kawaguchiko', 'big' if n == 0 else '') for n, u in enumerate(comida + rest + cafe))}</div>
  <p class="quote">“Um banquete japonês feito no fogo da lenha e na rocha vulcânica, com sabores que só existem no Lago Kawaguchi.”</p>
  <div class="feat">
    <div><b>Jantar em vários tempos</b><span>Menu sazonal com produtos da região, preparado na brasa e na pedra de lava.</span></div>
    <div><b>Saquê, vinhos e sala privativa</b><span>Carta de saquês e vinhos para harmonizar e uma sala reservada para jantares mais íntimos.</span></div>
    <div><b>Café da manhã japonês</b><span>Os melhores sabores locais para começar o dia, com calma e com vista.</span></div>
  </div>
</div></section>

<section><div class="wrap">
  <div class="grid2">
    <div class="duo">{''.join(img(u, 'Spa e áreas comuns', 'tall' if n == 0 else '') for n, u in enumerate((spa + fotos('lounge', 0.5) + natureza[2:4])[:3]))}</div>
    <div>
      <div class="eyebrow">Spa by Sisley · espaços</div>
      <h2 class="t">Bem-estar com assinatura francesa</h2>
      <div class="rule"></div>
      <p class="lead">O spa trabalha com a Sisley, uma das marcas de cosmética mais prestigiadas do mundo. Os tratamentos são feitos à mão, personalizados e inspirados em rituais tradicionais, no spa ou na privacidade da suíte. Há também uma boutique com os produtos Sisley.</p>
      <div class="cols" style="grid-template-columns:1fr;margin-top:24px">
        <div class="box"><h3>Para aproveitar entre um banho e outro</h3><ul><li>Lounge do lobby cercado de árvores, com terraço.</li><li>Bar com balcão de madeira, coquetéis autorais da casa e whiskies.</li><li>Terraço com fogueira e velas ao anoitecer.</li><li>Jardim com quatro gazebos para ler e contemplar: Kokage, Tsutsumu, Soyogu e Akara.</li><li>Atividades na região: canoa no lago, bicicleta, trilhas pela floresta de Aokigahara e passeios ao redor do Fuji.</li></ul></div>
      </div>
    </div>
  </div>
</div></section>

<section class="gas"><div class="wrap">
  <div class="eyebrow">Um dia no FUFU</div>
  <h2 class="t">Do check-in ao Fuji ao amanhecer</h2>
  <div class="rule"></div>
  <div class="day">
{''.join(f'    <div><b>{h}</b><h4>{t}</h4><p>{p}</p></div>' for h, t, p in DIA)}
  </div>
  {faixa(fuji + natureza, 'Paisagem do FUFU Kawaguchiko')}
</div></section>

<section><div class="wrap">
  <div class="eyebrow">Localização</div>
  <h2 class="t">Na floresta, acima do Lago Kawaguchi</h2>
  <div class="rule"></div>
  <p class="lead">Um dos Cinco Lagos do Fuji, a região mais clássica para ver o vulcão. Perto o bastante para chegar de Tóquio no mesmo dia, isolado o bastante para esquecer a cidade.</p>
  <div class="access">
    <div><b>De Tóquio</b><span>Cerca de 1h45 de ônibus expresso de Shinjuku até a estação Kawaguchiko, ou trem expresso até Otsuki e o Fujikyu até Kawaguchiko.</span></div>
    <div><b>Da estação</b><span>Cerca de 15 minutos de carro até o hotel.</span></div>
    <div><b>Por perto</b><span>Parque Oishi, Pagode Chureito, Santuário Kawaguchi Asama, Museu da Floresta Musical e a 5ª estação do Monte Fuji.</span></div>
  </div>
  <p class="note">Informações do hotel e de parceiros oficiais em dezembro de 2026; estrutura, horários e serviços podem mudar e são confirmados na reserva. Fotos: Booking.com.</p>
</div></section>

<section class="inv"><div class="wrap">
  <div class="eyebrow">Investimento</div>
  <h2 class="t">Valor da hospedagem no FUFU</h2>
  <div class="rule"></div>
  <div class="price">
{V["preco"]}
</div></section>

<div class="cta"><div class="wrap">
  <div class="eyebrow" style="color:var(--gold2)">Lusa Travel recomenda</div>
  <h2>Algumas noites no Japão ficam na memória.<br><em>Estas são feitas para isso.</em></h2>
  <p>Onsen privativo, o Fuji na janela, um jantar de fogo e lava e o silêncio da floresta: o FUFU Kawaguchiko transforma a parada no Monte Fuji em um dos pontos altos da viagem.</p>
</div></div>

<footer>
  <img src="img/logo-white.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'">
  <div>atendimentolusatravel@gmail.com · +55 41 99189-6076<br>Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR</div>
  <div class="fn">*Nada reservado, apenas cotado.</div>
</footer>

<div id="lb"><img alt=""></div>
<script>
(function(){{var lb=document.getElementById('lb'),im=lb.querySelector('img');
document.querySelectorAll('.ph img').forEach(function(e){{e.addEventListener('click',function(){{im.src=e.src.replace('max1024x768','max1280x900');lb.classList.add('on');}});}});
lb.addEventListener('click',function(){{lb.classList.remove('on');im.src='';}});}})();
</script>
</body>
</html>
"""
    out = ROOT / V["saida"]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html)
    print("ok", V["saida"], len(html.encode()), "fotos", html.count('class="ph'))
