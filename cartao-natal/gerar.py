#!/usr/bin/env python3
"""
Cartão de Natal Lusatravel — gerador de arquivo para impressão.

Formato final (refile): 60 x 100 mm (retrato: 6 cm de largura x 10 cm de altura)
Sangria: 3 mm por lado  -> página do PDF: 66 x 106 mm
Margem de segurança: 4 mm para dentro do refile (nada importante fora dela)

A arte é desenhada num "espaço de projeto" de 50 x 80 mm (+3 mm) e ampliada
pelo fator K para o formato final; trocar W, H muda o tamanho sem redesenhar.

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
W, H = 60, 100         # refile final (mm)
B = 3                  # sangria
PW, PH = W + 2 * B, H + 2 * B   # 66 x 106
# espaço de projeto (onde a arte foi composta) e fator de ampliação
DW, DH = 50, 80
DPW, DPH = DW + 2 * B, DH + 2 * B   # 56 x 86
K = min(W / DW, H / DH)             # 1.2
CX = DPW / 2
CY = DPH / 2

# ---------------- paleta (marca) ----------------
OLIVA = "#414725"       # cor da logo (amostrada do arquivo original)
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
    g.append(f'<path d="{AVIAO}" fill="#f6eedc" stroke="#6b5420" stroke-width="1.3" stroke-linejoin="round"/>')
    for (mx, my) in MOTORES:
        g.append(f'<ellipse cx="{f(mx)}" cy="{f(my-0.5)}" rx="2.1" ry="4.6" fill="#ded2b6"/>')
    # janela da cabine
    g.append('<path d="M-2.6,-41 Q0,-44 2.6,-41 L2.4,-39.4 Q0,-41.4 -2.4,-39.4Z" fill="#2e3217" opacity=".55"/>')
    # luzes de navegação (vermelha / verde) nas pontas das asas
    g.append("</g>")
    return "".join(g)


# ---------------- FRENTE ----------------
def folha(x, y, ang, L, w, cor):
    """folha/pétala em forma de lente, base em (x,y), apontando para 'ang' (graus, 0 = para baixo)."""
    return (f'<path transform="translate({f(x)},{f(y)}) rotate({f(ang)})" '
            f'd="M0,0 Q{f(w)},{f(L*0.5)} 0,{f(L)} Q{f(-w)},{f(L*0.5)} 0,0Z" fill="{cor}"/>')


TEMAS = {
    # fundo claro (marfim)
    "claro": dict(
        fundo=("#fbf7ee", "#f3ecdc", "#e9dfc9"),
        verdes=["#26301a", "#313d1f", "#3c4a25", "#4a5a2b", "#5b6b34", "#6f7f42", "#859454", "#9aa767"],
        pontas=["#7f8f4c", "#98a564", "#b0b878", "#c4c58a"],
        confete=("#c9a24e", "#b8892f", "#8c2a35"),
        titulo="#424727", tronco="#5a4630",
    ),
    # fundo escuro (oliva profundo)
    "escuro": dict(
        fundo=("#323718", "#262a12", "#11130a"),
        verdes=["#1f2812", "#2a3518", "#36441f", "#435427", "#526532", "#64783d", "#7a8e4c", "#90a35d"],
        pontas=["#8ea35a", "#a6b76d", "#bccb84", "#d2d99b"],
        confete=("#e3b866", "#c9a24e", "#f1e3c2"),
        titulo="#e3b866", tronco="#3b2e1d",
    ),
}
TEMA = os.environ.get("TEMA", "escuro")  # claro ou escuro


# janela visível da frente, em unidades de projeto (centrada na arte)
VW, VH = PW / K, PH / K
VX, VY = CX - VW / 2, CY - VH / 2


def frente_svg():
    T = TEMAS[TEMA]
    rnd = random.Random(1225)
    el = []
    f0, f1, f2 = T["fundo"]
    defs = f"""
<defs>
  <radialGradient id="gFundo" gradientUnits="userSpaceOnUse" cx="{CX}" cy="40" r="60">
    <stop offset="0" stop-color="{f0}"/><stop offset=".55" stop-color="{f1}"/><stop offset="1" stop-color="{f2}"/>
  </radialGradient>
  <radialGradient id="gOuro" cx="35%" cy="32%" r="70%">
    <stop offset="0" stop-color="#fff1c9"/><stop offset=".35" stop-color="#e6bd62"/>
    <stop offset=".8" stop-color="#b8852a"/><stop offset="1" stop-color="#8f6518"/>
  </radialGradient>
  <radialGradient id="gVinho" cx="35%" cy="32%" r="70%">
    <stop offset="0" stop-color="#d8707a"/><stop offset=".35" stop-color="#9c2c3a"/>
    <stop offset=".85" stop-color="#6b1824"/><stop offset="1" stop-color="#52111b"/>
  </radialGradient>
  <radialGradient id="gCreme" cx="35%" cy="32%" r="70%">
    <stop offset="0" stop-color="#ffffff"/><stop offset=".4" stop-color="#f3ead6"/>
    <stop offset="1" stop-color="#c9bc9c"/>
  </radialGradient>
</defs>"""
    el.append(f'<rect x="-10" y="-10" width="{DPW+20}" height="{DPH+20}" fill="url(#gFundo)"/>')

    # confete dourado bem leve ao redor
    for _ in range(90):
        x, y = rnd.uniform(VX, VX + VW), rnd.uniform(VY, VY + VH)
        if abs(x - CX) < 19 and 14 < y < 64:
            continue
        cor = rnd.choice(T["confete"])
        el.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rnd.uniform(.08,.22))}" fill="{cor}" '
                  f'opacity="{f(rnd.uniform(.35,.8))}"/>')

    # ---- árvore: camadas de folhas (pétalas da logo) ----
    APEX, BASE_Y, MEIA = 19.5, 58.5, 17.5
    tronco_w = 2.6
    el.append(f'<rect x="{f(CX-tronco_w/2)}" y="{f(BASE_Y-2)}" width="{tronco_w}" height="4.2" rx=".3" fill="{T["tronco"]}"/>')

    camadas = [  # (topo, base, meia-largura na base)
        (APEX + 0.0, 27.5, 6.0),
        (APEX + 3.5, 34.0, 9.0),
        (APEX + 8.5, 40.5, 11.8),
        (APEX + 13.5, 47.0, 14.5),
        (APEX + 19.0, 53.5, 16.6),
        (APEX + 25.0, BASE_Y, MEIA),
    ]
    verdes, pontas = T["verdes"], T["pontas"]
    folhas_camadas = []
    for (ct, cb, cw) in camadas:
        fl = []
        n = int(90 + cw * cw * 3.1)
        for _ in range(n):
            v = rnd.random() ** 0.75          # 0 topo -> 1 base (mais densidade embaixo)
            y = ct + v * (cb - ct)
            wy = cw * (y - ct) / (cb - ct) + 0.6
            u = rnd.uniform(-1, 1)
            x = CX + u * wy
            prof = v * (0.55 + 0.45 * abs(u))   # 0 = miolo, 1 = ponta da camada
            L = 0.85 + 1.3 * prof + rnd.uniform(0, .4)
            L *= 0.75 + 0.35 * (cb - ct) / 8.0
            ang = -u * (55 + 25 * v) + rnd.gauss(0, 12)
            idx = min(len(verdes) - 1, max(0, int(prof * (len(verdes) - 1) + rnd.gauss(0, 1.0))))
            cor = verdes[idx]
            if prof > 0.82 and rnd.random() < 0.55:
                cor = rnd.choice(pontas)
            fl.append((prof, x, y, ang, L, L * rnd.uniform(.2, .28), cor))
        fl.sort(key=lambda t: t[0])
        folhas_camadas.append(fl)
    # desenha de baixo para cima (camada de cima por último, fica na frente)
    for fl in reversed(folhas_camadas):
        for (_, x, y, ang, L, w, cor) in fl:
            el.append(folha(x, y, ang, L, w, cor))

    def dentro(x, y, m=1.2):
        for (ct, cb, cw) in camadas:
            if ct <= y <= cb:
                wy = cw * (y - ct) / (cb - ct)
                if abs(x - CX) <= wy - m:
                    return True
        return False

    # ---- festão: rota de voo dourada enrolada na árvore ----
    festoes = [(51.0, 15.0, 44.2), (42.6, 11.6, 36.4), (34.6, 8.2, 29.0)]
    for i, (yb, w, ye) in enumerate(festoes):
        if i % 2 == 0:
            x0, x1, y0, y1 = CX - w, CX + w * 0.98, yb, ye
        else:
            x0, x1, y0, y1 = CX + w, CX - w * 0.98, yb, ye
        cxp, cyp = CX, max(y0, y1) + 3.0
        el.append(f'<path d="M{f(x0)},{f(y0)} Q{f(cxp)},{f(cyp)} {f(x1)},{f(y1)}" fill="none" '
                  f'stroke="#e9c57a" stroke-width=".26" stroke-dasharray=".7 .45" stroke-linecap="round"/>')
    # avião no fim da rota, subindo
    ax, ay = CX + 9.9, 27.2
    el.append(f'<g transform="translate({f(ax)},{f(ay)}) rotate(38)">{aviao_svg(0, 0, 0.068)}</g>')

    # ---- enfeites ----
    bolas = []
    tent = 0
    while len(bolas) < 20 and tent < 4000:
        tent += 1
        y = rnd.uniform(24, BASE_Y - 1.5)
        x = rnd.uniform(CX - MEIA, CX + MEIA)
        if not dentro(x, y, 1.6):
            continue
        if any((x - bx) ** 2 + (y - by) ** 2 < 4.4 ** 2 for bx, by, _ in bolas):
            continue
        if abs(x - ax) < 3 and abs(y - ay) < 3:
            continue
        bolas.append((x, y, len(bolas)))
    for x, y, i in bolas:
        tipo = ["gOuro", "gVinho", "gOuro", "gCreme"][i % 4]
        r = 0.75 + (y - 24) / 35 * 0.45
        el.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="url(#{tipo})"/>')
    # luzinhas
    for _ in range(46):
        for _t in range(60):
            x, y = rnd.uniform(CX - MEIA, CX + MEIA), rnd.uniform(22, BASE_Y)
            if dentro(x, y, 0.6):
                break
        el.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{f(rnd.uniform(.14,.24))}" fill="#ffe7a8"/>')
    for (x, y, s_) in [(CX + 4.5, 31.5, .7), (CX - 9.5, 45.5, .8), (CX + 11.5, 50.5, .75), (CX - 3, 39.5, .6)]:
        el.append(sparkle(x, y, s_, "#f6dc9a"))

    # ---- estrela da logo no topo ----
    el.append(sparkle(CX, APEX - 1.9, 2.5, "url(#gOuro)", 1, 0.2))

    # ---- presentes ----
    def presente(x, y, w, h, cor, fita):
        g = f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{cor}"/>'
        g += f'<rect x="{f(x+w/2-.22)}" y="{f(y)}" width=".44" height="{f(h)}" fill="{fita}"/>'
        g += f'<rect x="{f(x)}" y="{f(y+h*0.38)}" width="{f(w)}" height=".4" fill="{fita}"/>'
        g += folha(x + w / 2, y + 0.05, 140, 1.1, .45, fita) + folha(x + w / 2, y + 0.05, -140, 1.1, .45, fita)
        return g
    el.append(presente(CX - 9.6, BASE_Y + 0.6, 4.4, 3.3, "#7a1f2b", "#e3b866"))
    el.append(presente(CX + 4.4, BASE_Y + 1.2, 4.0, 2.7, "#c9a24e", "#7a1f2b"))
    el.append(presente(CX - 4.6, BASE_Y + 1.9, 2.8, 2.0, "#424727", "#e3b866"))

    # ---- título ----
    el.append(f'<text x="{CX}" y="73.2" text-anchor="middle" font-family="Pinyon Script" '
              f'font-size="6.4" word-spacing=".6" fill="{T["titulo"]}">Feliz Natal</text>')

    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW}mm" height="{PH}mm" '
            f'viewBox="{f(VX)} {f(VY)} {f(VW)} {f(VH)}">{defs}{"".join(el)}</svg>')


def logo_html(cor, altura_mm):
    for nome in ("logo.svg", "logo.png"):
        caminho = os.path.join(HERE, nome)
        if os.path.exists(caminho):
            # arquivo original da marca, nas cores originais (fundo transparente)
            return f'<img class="logo-real" src="{nome}" style="height:{altura_mm}mm" alt="Lusatravel">', True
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
    "2026 foi um ano muito especial e marcante na história da Lusatravel, "
    "e vocês fazem parte disso! Por terem confiado no nosso trabalho e nos "
    "escolhido para compartilhar momentos memoráveis, somos gratas."
    "<br><br>"
    "Que 2027 traga novos destinos e muitas novas histórias para contar!"
)


def verso_html():
    logo, real = logo_html(OLIVA, 9.0)
    orn = (f'<svg xmlns="http://www.w3.org/2000/svg" width="20mm" height="3mm" viewBox="0 0 20 3">'
           f'<line x1="0" y1="1.5" x2="8.2" y2="1.5" stroke="{OURO}" stroke-width=".18"/>'
           f'<line x1="11.8" y1="1.5" x2="20" y2="1.5" stroke="{OURO}" stroke-width=".18"/>'
           f'{sparkle(10, 1.5, 1.25, OURO)}</svg>')
    return f"""
<div class="verso"><div class="vin">
  <div class="orn">{orn}</div>
  <div class="saud">Queridos clientes,</div>
  <div class="msg">{MENSAGEM}</div>
  <div class="ass">Com carinho,</div>
  <div class="logo">{logo}</div>
</div></div>""", real


CSS = f"""
@import url(fonts/fonts.css);
@page {{ size: {PW}mm {PH}mm; margin: 0; }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html,body {{ background:#888; }}
body {{ -webkit-print-color-adjust:exact; print-color-adjust:exact; }}
.pag {{ width:{PW}mm; height:{PH}mm; position:relative; overflow:hidden; page-break-after:always; break-after:page; }}
.pag:last-child {{ page-break-after:auto; break-after:auto; }}
.pag > svg {{ display:block; }}
.verso {{ position:absolute; inset:0; background:#ffffff; color:{TEXTO}; font-family:Poppins; }}
.vin {{ position:absolute; width:{DPW}mm; height:{DPH}mm; left:{(PW-DPW)/2}mm; top:{(PH-DPH)/2}mm;
        transform:scale({K}); transform-origin:50% 50%; }}
.orn {{ position:absolute; top:8.6mm; left:0; right:0; display:flex; justify-content:center; }}
.orn svg {{ display:block; }}
.para {{ position:absolute; top:14.2mm; left:8mm; right:8mm; display:flex; align-items:flex-end; gap:1.4mm;
        font-family:'Playfair Display'; font-style:italic; font-size:2.9mm; color:{OLIVA}; line-height:1; }}
.para i {{ flex:1; border-bottom:.15mm solid {OURO}; margin-bottom:.35mm; }}
.saud {{ position:absolute; top:14.8mm; left:0; right:0; text-align:center; font-family:'EB Garamond';
        font-style:italic; font-weight:500; font-size:3.4mm; color:{OLIVA}; }}
.msg {{ position:absolute; top:24.01mm; left:7.4mm; right:7.4mm; font-family:'EB Garamond'; font-size:2.5mm;
        line-height:3.3mm; font-weight:400; text-align:center; color:{TEXTO}; }}
.ass {{ position:absolute; top:55mm; left:0; right:0; text-align:center; font-family:'EB Garamond';
        font-style:italic; font-size:2.9mm; line-height:3.5mm; color:#8a5a00; }}
.ass b {{ font-weight:500; font-size:3.0mm; color:{OLIVA}; }}
.faixa {{ position:absolute; left:0; right:0; top:63.2mm; bottom:0; background:{OLIVA}; }}
.barra {{ position:absolute; left:0; right:0; top:0; height:.7mm; background:{OURO}; }}
.logo {{ position:absolute; top:62.6mm; left:0; right:0; display:flex; justify-content:center; }}
.logo svg, .logo-real {{ display:block; }}
.logo-real {{ width:auto; }}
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
    with open(os.path.join(HERE, ".medidas.json"), "w") as fh:
        fh.write(f'{{"W":{W},"H":{H},"B":{B},"PW":{PW},"PH":{PH}}}')
    with open(os.path.join(HERE, ".logo-status"), "w") as fh:
        fh.write("real" if real else "provisoria")
    print("logo:", "arquivo real" if real else "PROVISÓRIA (redesenho)")


if __name__ == "__main__":
    main()
