#!/usr/bin/env python3
"""
Cartão de Natal Lusatravel — gerador de arquivo para impressão.

Formato final (refile): 50 x 80 mm (retrato)
Sangria: 3 mm por lado  -> página do PDF: 56 x 86 mm
Margem de segurança: 4 mm para dentro do refile (nada importante fora dela)

Uso:  python3 cartao-natal/gerar.py
Saídas em cartao-natal/:
  cartao.html               (fonte, abre no navegador)
  cartao-marcas.html        (mesmo cartão com marcas de corte)
  -> o script render.js converte em PDF/PNG

Logo: se existir cartao-natal/logo.png (fundo transparente) ou logo.svg,
ela é usada automaticamente (recolorida em creme no verso). Senão, usa a
versão PROVISÓRIA redesenhada (símbolo vetorial + nome em fonte similar).
"""
import math
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------- medidas (mm) ----------------
W, H = 50, 80          # refile
B = 3                  # sangria
PW, PH = W + 2 * B, H + 2 * B   # 56 x 86
CX = PW / 2

# ---------------- paleta (marca) ----------------
OLIVA = "#424727"       # cor da logo
OLIVA_ESC = "#1d200d"
OLIVA_MED = "#2e3217"
OURO = "#da8d00"
OURO_CLARO = "#f2c25f"
OURO_PALIDO = "#fbe8bd"
CREME = "#f7f2e8"
TEXTO = "#33361d"


def f(x):
    return f"{x:.3f}".rstrip("0").rstrip(".")


def sparkle(x, y, s, fill, op=1.0, k=0.16):
    """estrela de 4 pontas (vetorial)."""
    p = (f"M{f(x)},{f(y-s)} Q{f(x+s*k)},{f(y-s*k)} {f(x+s)},{f(y)} "
         f"Q{f(x+s*k)},{f(y+s*k)} {f(x)},{f(y+s)} "
         f"Q{f(x-s*k)},{f(y+s*k)} {f(x-s)},{f(y)} "
         f"Q{f(x-s*k)},{f(y-s*k)} {f(x)},{f(y-s)}Z")
    return f'<path d="{p}" fill="{fill}" opacity="{f(op)}"/>'


# ---------------- símbolo da logo (redesenho vetorial) ----------------
# coordenadas no espaço da logo original (símbolo ~ x 820..1175, y 0..322)
SIMBOLO_PATHS = [
    # pétala esquerda
    "M822,0 C912,0 985,72 985,162 L985,322 C895,322 822,250 822,160 Z",
    # pétala superior direita
    "M995,160 C995,70 1065,0 1155,0 C1155,90 1085,160 995,160 Z",
    # pétala inferior direita
    "M995,162 C1085,162 1155,232 1155,322 C1065,322 995,252 995,162 Z",
]


def simbolo_svg(x, y, h, fill):
    """desenha o símbolo com altura h (mm), canto sup. esq. em x,y."""
    s = h / 322.0
    out = [f'<g transform="translate({f(x - 822 * s)},{f(y)}) scale({s:.6f})" fill="{fill}">']
    for d in SIMBOLO_PATHS:
        out.append(f'<path d="{d}"/>')
    # estrela
    sx, sy, r = 1137, 160, 37
    out.append(sparkle(sx, sy, r, fill, 1, 0.2).replace('opacity="1"', ""))
    out.append("</g>")
    return "".join(out)


def simbolo_largura(h):
    return (1175 - 822) * h / 322.0


# ---------------- avião (vista de cima, desenho original) ----------------
AVIAO = (
    # fuselagem
    "M0,-50 C3.2,-50 4.4,-44 4.4,-36 L4.4,38 C4.4,45 2,51 0,53 "
    "C-2,51 -4.4,45 -4.4,38 L-4.4,-36 C-4.4,-44 -3.2,-50 0,-50Z "
    # asas
    "M4,-9 L49,15 L49,20 L4,8Z M-4,-9 L-49,15 L-49,20 L-4,8Z "
    # estabilizadores
    "M3,35 L19,45 L19,48.5 L3,44Z M-3,35 L-19,45 L-19,48.5 L-3,44Z"
)
MOTORES = [(17, -2.5), (-17, -2.5), (31, 5.5), (-31, 5.5)]


def aviao_svg(cx, cy, escala):
    g = [f'<g transform="translate({f(cx)},{f(cy)}) scale({escala})">']
    g.append(f'<path d="{AVIAO}" fill="url(#gAviao)"/>')
    for (mx, my) in MOTORES:
        g.append(f'<ellipse cx="{f(mx)}" cy="{f(my-0.5)}" rx="2.1" ry="4.6" fill="#e6dcc4"/>')
    # janela da cabine
    g.append('<path d="M-2.6,-41 Q0,-44 2.6,-41 L2.4,-39.4 Q0,-41.4 -2.4,-39.4Z" fill="#2e3217" opacity=".55"/>')
    # luzes de navegação (vermelha / verde) nas pontas das asas
    g.append('<circle cx="-48" cy="17.5" r="2.4" fill="#ff5a4a"/>')
    g.append('<circle cx="48" cy="17.5" r="2.4" fill="#5dff9a"/>')
    g.append("</g>")
    return "".join(g)


# ---------------- FRENTE ----------------
def frente_svg():
    rnd = random.Random(2026)
    el = []
    defs = f"""
<defs>
  <radialGradient id="gFundo" gradientUnits="userSpaceOnUse" cx="{CX}" cy="40" r="62">
    <stop offset="0" stop-color="#363b1b"/>
    <stop offset=".52" stop-color="#2f3318"/>
    <stop offset="1" stop-color="#0f1108"/>
  </radialGradient>
  <radialGradient id="gBrilho" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="#fff6dc"/>
    <stop offset=".12" stop-color="#f6d68f"/>
    <stop offset=".32" stop-color="#a3903f"/>
    <stop offset=".6" stop-color="#4f4f24"/>
    <stop offset="1" stop-color="#323619"/>
  </radialGradient>
  <radialGradient id="gChao" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="#7d7232"/>
    <stop offset="1" stop-color="#313518"/>
  </radialGradient>
  <linearGradient id="gAviao" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#e9dfc8"/>
    <stop offset=".5" stop-color="#fffaf0"/>
    <stop offset="1" stop-color="#e9dfc8"/>
  </linearGradient>
  <linearGradient id="gTexto" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{OURO_PALIDO}"/>
    <stop offset=".55" stop-color="{OURO_CLARO}"/>
    <stop offset="1" stop-color="{OURO}"/>
  </linearGradient>
</defs>"""
    el.append(f'<rect x="0" y="0" width="{PW}" height="{PH}" fill="url(#gFundo)"/>')

    # céu estrelado
    for _ in range(170):
        x, y = rnd.uniform(0, PW), rnd.uniform(0, PH * 0.92)
        r = rnd.choice([0.06, 0.08, 0.1, 0.12, 0.16, 0.2])
        el.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="#fff7e2" opacity="{f(rnd.uniform(.25,.85))}"/>')

    # árvore = rastro do avião em espiral
    TOPO, BASE, R, VOLTAS = 23.0, 58.5, 15.2, 4.3
    el.append(f'<ellipse cx="{CX}" cy="{BASE+1.2}" rx="19" ry="2.6" fill="url(#gChao)"/>')

    N = 900
    pts = []
    for i in range(N + 1):
        t = i / N
        ph = 2 * math.pi * VOLTAS * t + math.pi * 0.5
        r = R * (0.03 + 0.97 * t ** 1.02)
        x = CX + r * math.sin(ph)
        z = math.cos(ph)
        y = TOPO + t * (BASE - TOPO) + r * 0.17 * z
        pts.append((x, y, z, t))

    def trechos(frente):
        seg, cur = [], []
        for p in pts:
            if (p[2] > 0) == frente:
                cur.append(p)
            elif cur:
                seg.append(cur)
                cur = []
        if cur:
            seg.append(cur)
        return seg

    def poly(seg):
        return "M" + " L".join(f"{f(p[0])},{f(p[1])}" for p in seg)

    # parte de trás (mais fina e apagada)
    for s in trechos(False):
        if len(s) < 2:
            continue
        tm = s[len(s) // 2][3]
        el.append(f'<path d="{poly(s)}" fill="none" stroke="{OURO}" stroke-width="{f(0.18+0.25*tm)}" '
                  f'stroke-linecap="round" opacity=".38"/>')
    # partículas (brilhos dentro do cone)
    for _ in range(330):
        p = pts[rnd.randrange(len(pts))]
        jx, jy = rnd.gauss(0, 1.0 + 1.6 * p[3]), rnd.gauss(0, 0.7 + 0.9 * p[3])
        x, y = p[0] + jx, p[1] + jy
        if y < TOPO - 1 or y > BASE + 2.2:
            continue
        cor = rnd.choice([OURO_PALIDO, "#fffaf0", OURO_CLARO, OURO_CLARO, OURO])
        el.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rnd.uniform(.05,.2))}" fill="{cor}" '
                  f'opacity="{f(rnd.uniform(.35,1))}"/>')
    # parte da frente: brilho largo + miolo
    for s in trechos(True):
        if len(s) < 2:
            continue
        tm = s[len(s) // 2][3]
        d = poly(s)
        el.append(f'<path d="{d}" fill="none" stroke="{OURO_CLARO}" stroke-width="{f(0.9+1.6*tm)}" '
                  f'stroke-linecap="round" opacity=".16"/>')
        el.append(f'<path d="{d}" fill="none" stroke="{OURO_CLARO}" stroke-width="{f(0.45+0.75*tm)}" '
                  f'stroke-linecap="round" opacity=".45"/>')
        el.append(f'<path d="{d}" fill="none" stroke="#fff3d2" stroke-width="{f(0.16+0.3*tm)}" '
                  f'stroke-linecap="round"/>')
    # cintilações sobre a frente da espiral
    frente_pts = [p for p in pts if p[2] > 0.55 and p[3] > 0.12]
    for _ in range(11):
        p = frente_pts[rnd.randrange(len(frente_pts))]
        el.append(sparkle(p[0], p[1], rnd.uniform(.55, 1.15), "#fffaf0", 1))
    for (x, y, s) in [(CX - 13.5, 47.5, .9), (CX + 14.2, 40.5, .7), (CX - 9, 32, .55), (CX + 16.5, 56.5, 1.0)]:
        el.append(sparkle(x, y, s, OURO_PALIDO, .9))

    # estrela-guia + avião no topo
    AY = 16.2
    el.append(f'<circle cx="{CX}" cy="{AY}" r="10" fill="url(#gBrilho)"/>')
    el.append(f'<path d="M{f(CX-12.5)},{AY} L{CX},{f(AY-0.2)} L{f(CX+12.5)},{AY} L{CX},{f(AY+0.2)}Z" fill="#fff6df"/>')
    el.append(f'<path d="M{CX},{f(AY-9.8)} L{f(CX+0.2)},{AY} L{CX},{f(AY+9.8)} L{f(CX-0.2)},{AY}Z" fill="#fff6df"/>')
    el.append(aviao_svg(CX, AY, 0.118))

    # textos
    el.append(f'<text x="{CX}" y="70.2" text-anchor="middle" font-family="Playfair Display" '
              f'font-style="italic" font-weight="500" font-size="7.6" fill="url(#gTexto)">Feliz Natal</text>')
    el.append(sparkle(CX - 19.4, 67.9, .7, OURO_CLARO))
    el.append(sparkle(CX + 19.4, 67.9, .7, OURO_CLARO))
    el.append(f'<text x="{CX}" y="75.2" text-anchor="middle" font-family="Poppins" font-weight="500" '
              f'font-size="1.75" letter-spacing=".42" fill="{OURO_PALIDO}" opacity=".9">'
              f'E ÓTIMAS VIAGENS EM 2027</text>')

    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW}mm" height="{PH}mm" '
            f'viewBox="0 0 {PW} {PH}">{defs}{"".join(el)}</svg>')


# ---------------- logo ----------------
def logo_html(cor, altura_mm):
    for nome in ("logo.svg", "logo.png"):
        caminho = os.path.join(HERE, nome)
        if os.path.exists(caminho):
            return (f'<div class="logo-real" style="height:{altura_mm}mm;background:{cor};'
                    f'-webkit-mask:url({nome}) center/contain no-repeat;mask:url({nome}) center/contain no-repeat"></div>'), True
    # versão provisória: símbolo redesenhado + nome em fonte similar
    h_s = altura_mm * 0.36
    larg = 26
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{larg}mm" height="{altura_mm}mm" '
           f'viewBox="0 0 {larg} {altura_mm}">'
           f'{simbolo_svg(larg/2 - simbolo_largura(h_s)/2 + (simbolo_largura(h_s)-(1155-822)*h_s/322)/2, 0, h_s, cor)}'
           f'<text x="{larg/2}" y="{f(altura_mm*0.77)}" text-anchor="middle" font-family="Kalnia" font-weight="300" '
           f'font-size="{f(altura_mm*0.33)}" letter-spacing=".05" fill="{cor}">LUSATRAVEL</text>'
           f'<text x="{larg/2}" y="{f(altura_mm*0.99)}" text-anchor="middle" font-family="Josefin Slab" font-weight="300" '
           f'font-size="{f(altura_mm*0.15)}" letter-spacing=".22" fill="{cor}">travel agency</text>'
           f'</svg>')
    return svg, False


# ---------------- VERSO ----------------
MENSAGEM = (
    "Obrigado pela confiança de viajar com a gente. "
    "Cada roteiro que criamos é feito com o mesmo carinho de quem escolhe um presente."
    "<br><br>"
    "Que 2027 traga novos destinos e muitas histórias para contar."
)


def verso_html():
    logo, real = logo_html(CREME, 7.4)
    orn = (f'<svg xmlns="http://www.w3.org/2000/svg" width="20mm" height="3mm" viewBox="0 0 20 3">'
           f'<line x1="0" y1="1.5" x2="8.2" y2="1.5" stroke="{OURO}" stroke-width=".18"/>'
           f'<line x1="11.8" y1="1.5" x2="20" y2="1.5" stroke="{OURO}" stroke-width=".18"/>'
           f'{sparkle(10, 1.5, 1.25, OURO)}</svg>')
    return f"""
<div class="verso">
  <div class="orn">{orn}</div>
  <div class="para"><span>Para</span><i></i></div>
  <div class="msg">{MENSAGEM}</div>
  <div class="ass">Com carinho,<br><b>Equipe Lusatravel</b></div>
  <div class="faixa">
    <div class="barra"></div>
    <div class="logo">{logo}</div>
    <div class="contato">+55 41 99189-6076<br>atendimentolusatravel@gmail.com</div>
  </div>
</div>""", real


CSS = f"""
@import url(fonts/fonts.css);
@page {{ size: {PW}mm {PH}mm; margin: 0; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html,body {{ background:#888; }}
body {{ -webkit-print-color-adjust:exact; print-color-adjust:exact; }}
.pag {{ width:{PW}mm; height:{PH}mm; position:relative; overflow:hidden; page-break-after:always; break-after:page; }}
.pag:last-child {{ page-break-after:auto; break-after:auto; }}
.pag > svg {{ display:block; }}
.verso {{ position:absolute; inset:0; background:{CREME}; color:{TEXTO}; font-family:Poppins; }}
.orn {{ position:absolute; top:8.6mm; left:0; right:0; display:flex; justify-content:center; }}
.orn svg {{ display:block; }}
.para {{ position:absolute; top:14.2mm; left:8mm; right:8mm; display:flex; align-items:flex-end; gap:1.4mm;
        font-family:'Playfair Display'; font-style:italic; font-size:2.9mm; color:{OLIVA}; line-height:1; }}
.para i {{ flex:1; border-bottom:.15mm solid {OURO}; margin-bottom:.35mm; }}
.msg {{ position:absolute; top:23.8mm; left:7.3mm; right:7.3mm; font-size:2.16mm; line-height:3.28mm;
        font-weight:400; text-align:center; color:{TEXTO}; letter-spacing:.005mm; }}
.ass {{ position:absolute; top:51.4mm; left:0; right:0; text-align:center; font-family:'Playfair Display';
        font-style:italic; font-size:2.55mm; line-height:3.5mm; color:#8a5a00; }}
.ass b {{ font-weight:500; font-size:3.0mm; color:{OLIVA}; }}
.faixa {{ position:absolute; left:0; right:0; top:63.2mm; bottom:0; background:{OLIVA}; }}
.barra {{ position:absolute; left:0; right:0; top:0; height:.7mm; background:{OURO}; }}
.logo {{ position:absolute; top:2.5mm; left:0; right:0; display:flex; justify-content:center; }}
.logo svg, .logo-real {{ display:block; }}
.logo-real {{ width:22mm; }}
.contato {{ position:absolute; top:10.6mm; left:0; right:0; text-align:center; font-size:1.72mm;
           line-height:2.45mm; letter-spacing:.06mm; color:#e9e3cf; font-weight:400; }}
/* guias (só na prova) */
.guias .pag::after {{ content:""; position:absolute; inset:{B}mm; outline:.1mm solid #ff00aa; }}
.guias .pag::before {{ content:""; position:absolute; inset:{B+4}mm; outline:.1mm dashed #00b7ff; z-index:9; }}
/* marcas de corte */
.mc {{ width:{PW+20}mm; height:{PH+20}mm; position:relative; background:#fff; page-break-after:always; break-after:page; }}
.mc:last-child {{ page-break-after:auto; break-after:auto; }}
.mc .pag {{ position:absolute; left:10mm; top:10mm; }}
"""


def marcas_svg():
    tw, th = PW + 20, PH + 20
    x1, x2 = 10 + B, 10 + B + W
    y1, y2 = 10 + B, 10 + B + H
    ls = []
    sw = 0.1
    for x in (x1, x2):
        ls.append((x, 0, x, 10 - 1))
        ls.append((x, th - 9, x, th))
    for y in (y1, y2):
        ls.append((0, y, 9, y))
        ls.append((tw - 9, y, tw, y))
    s = "".join(f'<line x1="{f(a)}" y1="{f(b)}" x2="{f(c)}" y2="{f(d)}" stroke="#000" stroke-width="{sw}"/>'
                for a, b, c, d in ls)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" style="position:absolute;inset:0" width="{tw}mm" '
            f'height="{th}mm" viewBox="0 0 {tw} {th}">{s}</svg>')


def main():
    frente = frente_svg()
    verso, real = verso_html()
    paginas = f'<div class="pag">{frente}</div><div class="pag">{verso}</div>'
    base = '<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>Cartão de Natal Lusatravel</title>'
    with open(os.path.join(HERE, "cartao.html"), "w", encoding="utf-8") as fh:
        fh.write(f"{base}<style>{CSS}</style></head><body>{paginas}</body></html>")
    mc = marcas_svg()
    with open(os.path.join(HERE, "cartao-marcas.html"), "w", encoding="utf-8") as fh:
        fh.write(f'{base}<style>{CSS}@page{{size:{PW+20}mm {PH+20}mm}}</style></head><body>'
                 f'<div class="mc">{mc}<div class="pag">{frente}</div></div>'
                 f'<div class="mc">{mc}<div class="pag">{verso}</div></div></body></html>')
    with open(os.path.join(HERE, ".logo-status"), "w") as fh:
        fh.write("real" if real else "provisoria")
    print("logo:", "arquivo real" if real else "PROVISÓRIA (redesenho)")


if __name__ == "__main__":
    main()
