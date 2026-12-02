# Marly · Apart hotéis em Dubai

- 7 apart hotéis (lista enviada pela agência em 02/12/2026): Adagio Gold District, Marriott Executive Apartments Al Jaddaf,
  Nassima Tower, Tulip Al Barsha, Adagio Premium Al Barsha, Millennium Atria Business Bay, Staybridge Suites DFC.
- Dados de cada um: Booking (bairro, nota, políticas de caução). Tarifas: `TARIFAS` em `build.py` (valores finais em BRL).
- Fotos: `fotos/escolha.json` — 6 por apart hotel (fachada, quarto, banheiro, café, cozinha, sala), galeria da Booking
  classificada por CLIP via `fotos/run.sh` na sandbox da Vercel.
- Capa: "Dubai skyline unsplash.jpg" (Wikimedia Commons, CC0), por hotlink.
- `python3 build.py` gera `src/index.html`. Publicação: projeto Vercel `cotacao-marly-dubai`.
