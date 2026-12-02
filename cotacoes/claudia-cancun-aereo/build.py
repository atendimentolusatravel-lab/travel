#!/usr/bin/env python3
"""Gera src/index.html — cotação Cancún (aéreo + hotéis) · Claudia · réveillon 2026/2027.

Fontes (telas enviadas pela agência em 02/12/2026), valores totais por grupo:
- Aéreo: 5 telas do consolidador (Petrolina 2 adultos + 1 criança, ida 28/12 e 29/12; Curitiba 6 adultos;
  Rio de Janeiro 2 adultos + 2 crianças; Rio de Janeiro 6 adultos). Volta 05/01/2027.
- Hotéis: tabela de 3 resorts all inclusive, 29/12/2026 a 05/01/2027, em 4 composições de quarto.
Fotos: fotos/escolha.json (galerias da Booking classificadas por fotos/escolha.py + complemento.py).
CSS: style.part.html (padrão verde-oliva LusaTravel).
"""
import json
import pathlib
from html import escape as esc

ROOT = pathlib.Path(__file__).parent
CSS = (ROOT / "style.part.html").read_text().replace(
    "</style>",
    ".credit{font-size:.7rem;opacity:.6;margin-top:8px}\n"
    ".brandtext{font-family:'Cormorant Garamond',Georgia,serif;font-size:1.9rem;font-weight:700;letter-spacing:.3em;color:var(--green)}\n"
    ".footer .brandtext{color:#fff;margin-bottom:14px}\n"
    ".grp{margin-top:44px}.grp:first-of-type{margin-top:26px}\n"
    ".city-head .pax{color:var(--terra);font-weight:700;font-size:.78rem;letter-spacing:.1em;text-transform:uppercase}\n"
    ".air-head .tg2{font-size:.66rem;font-weight:700;letter-spacing:.1em;text-transform:uppercase;background:#fff;color:var(--green);border-radius:10px;padding:3px 10px;white-space:nowrap}\n"
    ".cnx b{color:var(--ink)}\n"
    ".hotel{border:1px solid var(--line);border-radius:14px;background:#fff;box-shadow:var(--shadow);padding:20px 22px;margin-top:20px}\n"
    ".hotel-name{font-size:1.15rem;font-weight:600;display:flex;align-items:center;gap:12px}\n"
    ".hotel-name .bldg{width:34px;height:34px;flex:none;border:1.6px solid var(--ink);border-radius:50%;display:grid;place-items:center}\n"
    ".hotel-name .bldg svg{width:17px;height:17px}\n"
    ".loc2{display:block;font-weight:400;color:var(--muted);font-size:.82rem;margin-top:2px}\n"
    ".hgal{grid-template-columns:repeat(6,1fr)!important}\n"
    ".hotel-room{margin-top:12px;padding-top:12px;border-top:1px solid var(--line);font-size:.86rem;color:var(--muted)}\n"
    ".hotel-room b{color:var(--green-dark);font-weight:600}\n"
    ".tags{display:flex;flex-wrap:wrap;gap:6px;margin-top:10px}\n"
    ".tg{display:inline-block;font-size:.6rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;border-radius:12px;padding:3px 9px;border:1px solid var(--line)}\n"
    ".tg.ok{color:var(--green-soft);background:var(--cream)}.tg.no{color:#8a2d12;background:#fbe3dc;border-color:#f0c4b6}\n"
    ".prices{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:14px}\n"
    ".prices .pr{background:var(--cream);border:1px solid var(--line);border-radius:10px;padding:10px 12px}\n"
    ".prices .k{font-size:.62rem;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);font-weight:600;line-height:1.35}\n"
    ".prices .v{font-size:1.08rem;font-weight:700;color:var(--green);margin-top:3px;white-space:nowrap}\n"
    "@media(max-width:720px){.hgal{grid-template-columns:repeat(3,1fr)!important}.prices{grid-template-columns:1fr 1fr}}\n</style>")

EMISSAO = "02/12/2026"
TEL = "+55 41 99189-6076"
ENDERECO = "Rua Grã Nicco, 113 — Sala 102, Bloco 2 · Curitiba - PR"
CAPA = dict(src="img/capa.jpg", alt="Praia de areia branca e mar azul-turquesa do Caribe mexicano, em Quintana Roo")
FOTOS = json.loads((ROOT / "fotos" / "escolha.json").read_text()) if (ROOT / "fotos" / "escolha.json").exists() else {}


def brl(x):
    return "R$ " + f"{x:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


ARROW = ('<div class="arrow"><svg width="34" height="12" viewBox="0 0 34 12" fill="none" '
         'stroke="currentColor" stroke-width="1.6"><path d="M0 6h32M27 1l5 5-5 5"/></svg></div>')
CID = {"PNZ": "Petrolina", "GRU": "São Paulo (Guarulhos)", "BOG": "Bogotá", "CUN": "Cancún", "LIM": "Lima",
       "MEX": "Cidade do México", "CWB": "Curitiba", "GIG": "Rio de Janeiro (Galeão)", "VCP": "Campinas (Viracopos)",
       "FLL": "Fort Lauderdale", "MCO": "Orlando", "MIA": "Miami", "DFW": "Dallas", "IAH": "Houston", "ATL": "Atlanta"}
CIA = {"AV": "Avianca", "LA": "LATAM", "AM": "Aeroméxico", "AD": "Azul", "AA": "American Airlines", "UA": "United", "DL": "Delta"}


def L(s, cls=None):
    """'AV 248 GRU BOG 29dez 00:25 29dez 04:25' -> dict"""
    c, n, a, b, d1, t1, d2, t2 = s.split()
    return dict(c=c, n=n, a=a, b=b, t1=f"{d1[:2]} {d1[2:]} · {t1}", t2=f"{d2[:2]} {d2[2:]} · {t2}", cls=cls)


def leg(x, cls):
    return (f'      <div class="leg"><div class="fl">{CIA[x["c"]]} · {x["c"]} {x["n"]}<b>{x["a"]} → {x["b"]}</b>{CID[x["a"]]} → {CID[x["b"]]}</div>'
            f'<div class="rt"><div class="pt"><div class="code">{x["a"]}</div><div class="tm">{x["t1"]}</div></div>{ARROW}'
            f'<div class="pt"><div class="code">{x["b"]}</div><div class="tm">{x["t2"]}</div></div></div>'
            f'<div class="cls">{x["cls"] or cls}</div></div>')


# ---------------------------------------------------------------- AÉREO
AV_PNZ = dict(cia="Avianca", classe="Econômica", fam="Classic", mala=1, total=31838.09,
              ida_info="segunda, 28 de dezembro · conexões em São Paulo (9h25) e Bogotá (7h35) · chegada terça, 29/12 · 29h40 no total",
              ida=["AV 2660 PNZ GRU 28dez 12:15 28dez 15:00", "AV 248 GRU BOG 29dez 00:25 29dez 04:25", "AV 68 BOG CUN 29dez 12:00 29dez 15:55"],
              volta_info="terça, 5 de janeiro · conexões em Bogotá (10h25) e São Paulo (5h25) · chegada quinta, 07/01 · 28h20 no total",
              volta=["AV 265 CUN BOG 05jan 18:00 05jan 21:30", "AV 185 BOG GRU 06jan 07:55 06jan 16:15", "AV 4695 GRU PNZ 06jan 21:40 07jan 00:20"])
LA_PNZ = dict(cia="LATAM", classe="Premium Economy", fam="Premium Economy", mala=1, total=48879.15,
              ida_info="segunda, 28 de dezembro · conexões em São Paulo (7h) e Lima (2h25) · chegada terça, 29/12 · 22h55 no total",
              ida=["LA 3249 PNZ GRU 28dez 17:55 28dez 20:35", "LA 8004 GRU LIM 29dez 03:35 29dez 06:45", "LA 2458 LIM CUN 29dez 09:10 29dez 14:50"],
              volta_info="terça, 5 de janeiro · conexões em Lima (9h20) e São Paulo (5h) · chegada quinta, 07/01 · 27h25 no total",
              volta=["LA 2457 CUN LIM 05jan 18:40 05jan 23:55", "LA 8005 LIM GRU 06jan 09:15 06jan 16:25", "LA 4522 GRU PNZ 06jan 21:25 07jan 00:05"])
AM_VOLTA = ["AM 541 CUN MEX 05jan 15:56 05jan 17:35", "AM 14 MEX GRU 05jan 20:55 06jan 09:40"]
AM_PNZ_29 = dict(cia="Aeroméxico", classe="Executiva", fam="Executiva", mala=2, total=112359.95, tag="ida 29/12",
                 ida_info="terça, 29 de dezembro · conexões em São Paulo (4h) e Cidade do México (1h30) · chegada no mesmo dia · 21h23 no total",
                 ida=["AM 8077 PNZ GRU 29dez 05:15 29dez 08:00", "AM 15 GRU MEX 29dez 12:00 29dez 18:35", "AM 556 MEX CUN 29dez 20:05 29dez 23:38"],
                 volta_info="terça, 5 de janeiro · conexões na Cidade do México (3h20) e em São Paulo (4h55) · chegada quarta, 06/01 · 22h14 no total",
                 volta=AM_VOLTA + ["AM 8543 GRU PNZ 06jan 14:35 06jan 17:10"])
AM_PNZ_28 = dict(cia="Aeroméxico", classe="Executiva", fam="Executiva", mala=2, total=113223.92, tag="ida 28/12",
                 ida_info="segunda, 28 de dezembro · conexões em São Paulo (5h10) e Cidade do México (3h30) · chegada terça, 29/12, à 01h34 · 24h34 no total",
                 ida=["AM 8590 PNZ GRU 28dez 04:00 28dez 06:50", "AM 15 GRU MEX 28dez 12:00 28dez 18:35", "AM 564 MEX CUN 28dez 22:05 29dez 01:34"],
                 volta_info="terça, 5 de janeiro · conexões na Cidade do México (3h20) e em São Paulo (12h) · chegada quinta, 07/01 · 29h24 no total",
                 volta=AM_VOLTA + ["AM 8189 GRU PNZ 06jan 21:40 07jan 00:20"])

AV_CWB = dict(cia="Avianca", classe="Econômica", fam="Classic", mala=1, total=65009.94,
              ida_info="segunda, 28 de dezembro · pernoite no Rio (11h10) e conexão em Bogotá (1h10) · chegada terça, 29/12 · 24h50 no total",
              ida=["AV 4647 CWB GIG 28dez 19:10 28dez 20:35", "AV 260 GIG BOG 29dez 07:45 29dez 12:00", "AV 264 BOG CUN 29dez 13:10 29dez 17:00"],
              volta_info="terça, 5 de janeiro · conexões em Bogotá (19h35) e São Paulo (7h55) · chegada quinta, 07/01 · 37h20 no total",
              volta=["AV 265 CUN BOG 05jan 18:00 05jan 21:30", "AV 161 BOG GRU 06jan 17:05 07jan 01:15", "AV 4644 GRU CWB 07jan 09:10 07jan 10:20"])
LA_CWB_MEX = dict(cia="LATAM", classe="Econômica", fam="Standard", mala=1, total=77875.38,
                  ida_info="segunda, 28 de dezembro · pernoite em São Paulo (24h) e conexão na Cidade do México (4h10) · chegada terça, 29/12 · 41h18 no total",
                  ida=["LA 4709 CWB GRU 28dez 07:15 28dez 08:30", "LA 8112 GRU MEX 29dez 08:30 29dez 14:50", "LA 7554 MEX CUN 29dez 19:00 29dez 22:33"],
                  volta_info="terça, 5 de janeiro · conexões em Lima (9h30) e no Rio (5h25) · chegada quarta, 06/01 · 26h55 no total",
                  volta=["LA 2457 CUN LIM 05jan 18:40 05jan 23:55", "LA 2414 LIM GIG 06jan 09:25 06jan 16:40", "LA 4737 GIG CWB 06jan 22:05 06jan 23:35"])
LA_CWB_LIM = dict(cia="LATAM", classe="Econômica", fam="Standard", mala=1, total=97386.42, tag="mais rápida",
                  ida_info="segunda, 28 de dezembro · 1 conexão em Lima (1h05) · chegada no mesmo dia, 17h35 · 11h40 no total",
                  ida=["LA 2463 CWB LIM 28dez 07:55 28dez 10:45", "LA 2456 LIM CUN 28dez 11:50 28dez 17:35"],
                  volta_info="terça, 5 de janeiro · 1 conexão em Lima (2h40) · chegada quarta, 06/01, 06h50 · 12h40 no total",
                  volta=["LA 2459 CUN LIM 05jan 16:10 05jan 21:30", "LA 2462 LIM CWB 06jan 00:10 06jan 06:50"])
AD_CWB = dict(cia="Azul", classe="Executiva", fam="Business", mala=3, total=274983.12,
              ida_info="segunda, 28 de dezembro · conexões em Campinas (6h) e Fort Lauderdale (4h30), nos EUA · chegada terça, 29/12 · 23h20 no total",
              ida=["AD 2862 CWB VCP 28dez 16:05 28dez 17:05", "AD 8704 VCP FLL 28dez 23:05 29dez 05:55", "AD 7611 FLL CUN 29dez 10:25 29dez 12:25"],
              volta_info="terça, 5 de janeiro · conexões em Orlando (7h11), nos EUA, e Campinas (3h45) · chegada quarta, 06/01 · 21h50 no total",
              volta=["AD 7385 CUN MCO 05jan 09:50 05jan 11:49", "AD 8707 MCO VCP 05jan 19:00 06jan 05:55", "AD 4132 VCP CWB 06jan 09:40 06jan 10:40"])


def la_gig(total, fam):
    return dict(cia="LATAM", classe="Econômica", fam=fam, mala=1, total=total, tag="mais rápida",
                ida_info="segunda, 28 de dezembro · 1 conexão em Lima (1h05) · chegada no mesmo dia, 17h35 · 13h25 no total",
                ida=["LA 2405 GIG LIM 28dez 07:10 28dez 10:45", "LA 2456 LIM CUN 28dez 11:50 28dez 17:35"],
                volta_info="terça, 5 de janeiro · 1 conexão em Lima (1h40) · chegada quarta, 06/01, 06h25 · 11h15 no total",
                volta=["LA 2459 CUN LIM 05jan 16:10 05jan 21:30", "LA 2404 LIM GIG 05jan 23:10 06jan 06:25"])


def aa_gig(total):
    return dict(cia="American Airlines", classe="Econômica", fam="Main Cabin", mala=1, total=total,
                ida_info="segunda, 28 de dezembro · 1 conexão em Miami (3h39), nos EUA · chegada terça, 29/12, 10h40 · 14h25 no total",
                ida=["AA 964 GIG MIA 28dez 22:15 29dez 04:55", "AA 2494 MIA CUN 29dez 08:34 29dez 10:40"],
                volta_info="terça, 5 de janeiro · 1 conexão em Dallas (1h35), nos EUA · chegada quarta, 06/01, 08h20 · 15h04 no total",
                volta=["AA 1750 CUN DFW 05jan 15:16 05jan 17:35", "AA 937 DFW GIG 05jan 19:10 06jan 08:20"])


def dl_gig(total):
    return dict(cia="Delta", classe="Executiva", fam="Executiva", mala=2, total=total,
                ida_info="segunda, 28 de dezembro · 1 conexão em Atlanta (2h14), nos EUA · chegada terça, 29/12, 10h20 · 15h15 no total",
                ida=["DL 60 GIG ATL 28dez 21:05 29dez 05:11", "DL 2014 ATL CUN 29dez 07:25 29dez 10:20"],
                volta_info="terça, 5 de janeiro · 1 conexão em Atlanta (2h26), nos EUA · chegada quarta, 06/01, 10h15 · 14h30 no total",
                volta=["DL 595 CUN ATL 05jan 17:45 05jan 20:29", "DL 61 ATL GIG 05jan 22:55 06jan 10:15"])


PP, EC = "Premium Plus", "Econômica"
UA_GIG_4 = dict(cia="United", classe="Premium Plus + Econômica", fam="Premium Plus nos voos longos", mala=2, total=110008.60,
                ida_info="segunda, 28 de dezembro · 1 conexão em Houston (6h26), nos EUA · chegada terça, 29/12, 15h37 · 19h42 no total",
                ida=[L("UA 128 GIG IAH 28dez 21:55 29dez 05:45", PP), L("UA 1167 IAH CUN 29dez 12:11 29dez 15:37", EC)],
                volta_info="terça, 5 de janeiro · 1 conexão em Houston (1h50), nos EUA · chegada quarta, 06/01, 09h35 · 14h48 no total",
                volta=[L("UA 1019 CUN IAH 05jan 16:47 05jan 18:25", EC), L("UA 129 IAH GIG 05jan 20:15 06jan 09:35", PP)])
UA_GIG_6 = dict(UA_GIG_4, total=165012.90,
                volta_info="terça, 5 de janeiro · 1 conexão em Houston (3h53), nos EUA · chegada quarta, 06/01, 09h35 · 16h51 no total",
                volta=[L("UA 1056 CUN IAH 05jan 14:44 05jan 16:22", EC), L("UA 129 IAH GIG 05jan 20:15 06jan 09:35", PP)])

GRUPOS = [
    dict(id="pnz", cidade="Petrolina", pax="2 adultos e 1 criança", adultos=0, opcoes=[AV_PNZ, LA_PNZ, AM_PNZ_29, AM_PNZ_28]),
    dict(id="cwb", cidade="Curitiba", pax="6 adultos", adultos=6, opcoes=[AV_CWB, LA_CWB_MEX, LA_CWB_LIM, AD_CWB]),
    dict(id="gig4", cidade="Rio de Janeiro", pax="2 adultos e 2 crianças", adultos=0,
         opcoes=[aa_gig(48741.52), la_gig(50962.80, "Standard"), dl_gig(68317.12), UA_GIG_4]),
    dict(id="gig6", cidade="Rio de Janeiro", pax="6 adultos", adultos=6,
         opcoes=[aa_gig(73112.28), la_gig(96464.46, "Full"), dl_gig(102475.68), UA_GIG_6]),
]
for g in GRUPOS:
    tots = [o["total"] for o in g["opcoes"]]
    assert tots == sorted(tots), (g["id"], tots)  # do mais barato ao mais caro
    for o in g["opcoes"]:
        o["ida"] = [x if isinstance(x, dict) else L(x) for x in o["ida"]]
        o["volta"] = [x if isinstance(x, dict) else L(x) for x in o["volta"]]
N_OPC = sum(len(g["opcoes"]) for g in GRUPOS)
assert N_OPC == 16


def bloco(g, i, o):
    cls = o["classe"]
    tag = f'<span class="tg2">{o["tag"]}</span>' if o.get("tag") else ""
    pp = f' · {brl(o["total"] / g["adultos"])} por pessoa' if g["adultos"] else ""
    malas = f'{o["mala"]} mala{"s" if o["mala"] > 1 else ""} despachada{"s" if o["mala"] > 1 else ""} por pessoa'
    return f'''    <div class="air">
      <div class="air-head"><div class="dir">Opção {i} · {o["cia"]} · {cls}</div>{tag}</div>
      <div class="cnx"><b>IDA</b> · {o["ida_info"]}</div>
{chr(10).join(leg(x, cls) for x in o["ida"])}
      <div class="cnx"><b>VOLTA</b> · {o["volta_info"]}</div>
{chr(10).join(leg(x, cls) for x in o["volta"])}
      <div class="air-foot"><span class="l">{g["pax"]} · tarifa {o["fam"]} · {malas}</span><div class="a"><div class="t">{brl(o["total"])}</div><div class="p">total para {g["pax"]}{pp}</div></div></div>
    </div>'''


aereo = []
for g in GRUPOS:
    aereo.append(f'''    <div class="grp" id="{g["id"]}">
    <div class="city-head"><h3>Saindo de {g["cidade"]}</h3><span class="pax">{g["pax"]}</span></div>
    <p class="note">Ida em 28/12{" ou 29/12" if g["id"] == "pnz" else ""} · volta em 05/01 · {len(g["opcoes"])} opções, da mais barata para a mais cara. <b>Escolher 1.</b></p>
{chr(10).join(bloco(g, i, o) for i, o in enumerate(g["opcoes"], 1))}
    </div>''')
aereo = "\n".join(aereo)

# ---------------------------------------------------------------- HOTÉIS
CONFIGS = [("2a2c", "1 quarto", "2 adultos e 2 crianças"), ("3a1c", "1 quarto", "3 adultos e 1 criança"),
           ("5dbl", "5 quartos duplos", "10 adultos"), ("2sgl", "2 quartos individuais", "2 adultos")]
HOTEIS = [
    dict(fid="18905", nome="Grand Riviera Princess", loc="Playa del Carmen · Riviera Maya · cerca de 45 min do aeroporto de Cancún",
         quarto={"*": "Deluxe Junior Suite"},
         bom="Resort à beira-mar com 12 piscinas, 2 buffets e 7 restaurantes à la carte, 9 bares e spa.",
         precos={"2a2c": 22704.00, "3a1c": 20441.00, "5dbl": 90887.00, "2sgl": 25449.00}),
    dict(fid="moon", nome="Moon Palace Cancun", loc="Costa sul de Cancún, a caminho da Riviera Maya · cerca de 15 min do aeroporto",
         quarto={"*": "Superior Deluxe Garden View (vista jardim)"}, multa=True,
         bom="Resort pé na areia, com piscinas, restaurantes e estrutura completa para famílias.",
         precos={"2a2c": 31807.00, "3a1c": 31807.00, "5dbl": 151081.00, "2sgl": 63613.00}),
    dict(fid="38357", nome="Grand Fiesta Americana Coral Beach Cancun", loc="Zona Hoteleira de Cancún · Boulevard Kukulcán, km 9,5",
         quarto={"2a2c": "Ocean View Suite Double (2 camas queen)", "3a1c": "Ocean View Suite Double (2 camas queen)",
                 "5dbl": "Ocean View Suite (1 cama king)", "2sgl": "Ocean View Suite (1 cama king)"},
         bom="Suítes com varanda e vista para o mar, spa de 3.700 m² e restaurantes de alta gastronomia.",
         precos={"2a2c": 48434.00, "3a1c": 43910.00, "5dbl": 202728.00, "2sgl": 75552.76}),
]
for k, *_ in CONFIGS:  # ordem: do mais barato ao mais caro em todas as composições
    v = [h["precos"][k] for h in HOTEIS]
    assert v == sorted(v), (k, v)
BLDG = '<span class="bldg"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/></svg></span>'


def galeria(fid):
    fotos = FOTOS.get(fid, {}).get("fotos", [])[:6]
    imgs = "".join(f'<img src="{esc(u)}" alt="Foto do hotel" loading="lazy" referrerpolicy="no-referrer" onerror="this.style.display=\'none\'">' for u in fotos)
    return f'<div class="hgal">{imgs}</div>' if imgs else ""


def quarto(h, k):
    return h["quarto"].get(k, h["quarto"].get("*"))


def hotel(h):
    if "*" in h["quarto"]:
        qtxt = h["quarto"]["*"]
    else:
        qtxt = f'Famílias: {h["quarto"]["2a2c"]} · Duplos e individuais: {h["quarto"]["5dbl"]}'
    tags = '<span class="tg ok">All inclusive</span><span class="tg ok">29/12 a 05/01 · 7 noites</span>'
    if h.get("multa"):
        tags += '<span class="tg no">Cancelamento com multa</span>'
    pr = "".join(f'<div class="pr"><div class="k">{q} · {p}</div><div class="v">{brl(h["precos"][k])}</div></div>' for k, q, p in CONFIGS)
    return (f'    <div class="hotel"><div class="hotel-name">{BLDG}<span>{h["nome"]}<span class="loc2">{h["loc"]}</span></span></div>'
            f'{galeria(h["fid"])}<div class="hotel-room"><b>{qtxt}</b><div style="margin-top:4px">{h["bom"]}</div></div>'
            f'<div class="tags">{tags}</div><div class="prices">{pr}</div></div>')


hoteis = "\n".join(hotel(h) for h in HOTEIS)

# ---------------------------------------------------------------- RESUMO
linhas = []
for g in GRUPOS:
    linhas.append(f'      <tr class="sec-row"><td colspan="2">Aéreo · saindo de {g["cidade"]} · {g["pax"]} · escolher 1</td></tr>')
    for i, o in enumerate(g["opcoes"], 1):
        extra = f' ({o["tag"]})' if o.get("tag") else ""
        linhas.append(f'      <tr><td>Opção {i} · {o["cia"]} · {o["classe"]}{extra}</td><td class="v">{brl(o["total"])}</td></tr>')
for k, q, p in CONFIGS:
    linhas.append(f'      <tr class="sec-row"><td colspan="2">Hotel · {q} · {p} · 7 noites · escolher 1</td></tr>')
    for h in HOTEIS:
        linhas.append(f'      <tr><td>{h["nome"]}<div class="rm">{quarto(h, k)} · all inclusive</div></td><td class="v">{brl(h["precos"][k])}</td></tr>')
linhas = "\n".join(linhas)

CHIP = ('<div class="chip"><span class="ic"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2">{svg}</svg></span><b>{n}</b>&nbsp;{t}</div>')
chips = "\n      ".join(CHIP.format(**c) for c in [
    dict(svg='<path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>', n="3", t="Cidades de saída"),
    dict(svg='<path d="M2 16l20-6-20-6 4 6-4 6z"/>', n=str(N_OPC), t="Opções de voo"),
    dict(svg='<path d="M4 21V5l8-3 8 3v16"/><path d="M9 21v-5h6v5"/>', n=str(len(HOTEIS)), t="Resorts all inclusive"),
    dict(svg='<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>', n="28/12–05/01", t=""),
])

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="referrer" content="no-referrer">
<meta name="robots" content="noindex, nofollow">
<title>Lusa Travel · Réveillon em Cancún — Claudia</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">
{CSS}
</head>
<body>
<div class="page">
  <div class="brandbar"><img src="img/logo-green.png" alt="Lusa Travel" onerror="this.outerHTML='<div class=brandtext>LUSA TRAVEL</div>'"></div>

  <header class="hero">
    <div class="eyebrow">Réveillon 2026 → 2027 · aéreo e hotéis</div>
    <h1>CANCÚN</h1>
    <div class="accent-line"></div>
    <p class="hero-sub"><b>Claudia</b> · grupos saindo de Petrolina, Curitiba e Rio de Janeiro — <b>28 de dezembro de 2026 a 5 de janeiro de 2027</b></p>
    <div class="hero-img">
      <img src="{CAPA["src"]}" alt="{CAPA["alt"]}" onerror="this.style.display='none'">
    </div>
    <div class="hero-info">
      <div>
        <div class="lbl">Detalhes</div>
        <p>Voos de ida em 28/12 (Petrolina também em 29/12) e volta em 05/01 · hotéis all inclusive de 29/12 a 05/01 (7 noites)</p>
        <p class="sm">Cotação emitida em <b>{EMISSAO}</b> · valores em reais, <b>totais por grupo</b> · escolher 1 voo por grupo e 1 hotel</p>
      </div>
      <div class="r"><div class="lbl">Contato</div><p>{TEL}</p></div>
    </div>
    <div class="gloss">
      {chips}
    </div>
  </header>

  <section class="section sh">
    <span class="eyebrow">Aéreo</span>
    <h2>Voos por cidade de saída</h2>
    <div class="accent-line"></div>
    <p class="lede">Cada grupo tem as suas opções, da mais barata para a mais cara. Horários locais de cada aeroporto. Valores em reais, <b>totais para o grupo</b>, com taxas. Aéreo em até <b>5x</b>.</p>
{aereo}
  </section>

  <section class="section sh" style="background:var(--cream)">
    <span class="eyebrow">Hospedagem</span>
    <h2>Resorts all inclusive</h2>
    <div class="accent-line"></div>
    <p class="lede">De <b>29 de dezembro de 2026 a 5 de janeiro de 2027</b> (7 noites), com tudo incluído. Valores em reais, <b>totais por composição de quartos</b>, da opção mais barata para a mais cara. Hotéis em até <b>10x</b>.</p>
{hoteis}
  </section>

  <section class="section sh">
    <span class="eyebrow">Investimento</span>
    <h2>Resumo de valores</h2>
    <div class="accent-line"></div>
    <p class="note" style="margin-top:16px">*Valores em reais, totais por grupo (aéreo) e por composição de quartos (hotel). Escolher 1 voo por grupo e 1 hotel. Nada reservado, apenas cotado.</p>
    <div class="tbl-wrap"><table>
      <tr class="head-row"><td>Item</td><td class="v">Total</td></tr>
{linhas}
    </table></div>
    <p class="note"><b>Como é calculado:</b> cada grupo soma o voo escolhido e o hotel na composição de quartos que usar. Os voos não se somam entre si: cada grupo tem o seu.</p>
    <div class="pay">
      <div class="box">
        <h4>Condições de pagamento</h4>
        <p><b>Aéreo</b>: em até 5x</p>
        <p><b>Hotéis</b>: em até 10x</p>
        <p class="sm">Condições confirmadas no fechamento.</p>
      </div>
      <div class="box">
        <h4>Referência</h4>
        <p>Cotação emitida em {EMISSAO} · valores em <b>reais (BRL)</b></p>
        <p class="sm">Tarifas aéreas no câmbio da companhia em {EMISSAO} (USD 1 ≈ R$ 5,57).</p>
      </div>
    </div>
    <div class="obs">
      <h4>Não inclui</h4>
      <ul>
        <li>Transfers entre o aeroporto de Cancún e o hotel</li>
        <li>Noites extras fora de 29/12 a 05/01</li>
        <li>Marcação de assentos e bagagem além da franquia</li>
        <li>Taxas locais cobradas direto no hotel e seguro viagem</li>
      </ul>
      <h4>Datas: voo × hotel</h4>
      <ul>
        <li>As opções <b>LATAM via Lima</b> (Curitiba e Rio) chegam em Cancún em <b>28/12 às 17h35</b>. O hotel começa em 29/12, então é preciso <b>1 noite extra</b> (28/12).</li>
        <li>A opção <b>Aeroméxico com ida em 28/12</b> (Petrolina) chega à <b>01h34 de 29/12</b>: para entrar no quarto ao chegar, também é preciso a noite de 28/12.</li>
        <li>Os voos que chegam pela manhã de 29/12 (American, Delta e Azul) pousam antes do check-in, que é às 15h.</li>
      </ul>
      <h4>Documentação</h4>
      <ul>
        <li>As opções <b>American, United, Delta e Azul</b> fazem conexão nos <b>Estados Unidos</b>: todos precisam de <b>visto americano válido</b>, mesmo só em trânsito.</li>
        <li>Para entrar no <b>México</b>, brasileiros precisam de visto mexicano ou de um visto válido dos EUA, Canadá, Reino Unido, Japão ou Espaço Schengen. Confirmamos a situação de cada passageiro no fechamento.</li>
      </ul>
      <h4>Observações</h4>
      <ul>
        <li>O <b>Grand Riviera Princess</b> fica em <b>Playa del Carmen</b>, a cerca de 45 minutos do aeroporto de Cancún; os outros dois ficam em Cancún.</li>
        <li>A tarifa do <b>Moon Palace</b> tem <b>cancelamento com multa</b>.</li>
        <li>Tarifas sujeitas a disponibilidade e alteração até a emissão dos bilhetes e a confirmação dos hotéis.</li>
        <li>Horários sujeitos a alteração pelas companhias aéreas.</li>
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
