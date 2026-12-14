# Geovane e família · Genebra, Courchevel e Chamonix · 11 a 22/01/2027

Cotação nova (14/12/2026), com as datas alteradas pelo cliente. Substitui, para esta família, a cotação de
05 a 15/01/2027 (`../geovani-familia-genebra/`, publicada em cotacao-geovani-familia.vercel.app).

- **Fontes:** tabela de hotéis da agência (planilha da pasta do cliente no Drive, 14/12/2026) e imagem dos
  voos (3 opções: ITA via Roma, Iberia via Madri, KLM via Amsterdã). Valores em BRL para 2 adultos + 1 criança.
- **Gerador:** `python3 build.py` → `src/index.html`. CSS: `style.part.html` + `css.part.py` (da cotação
  Vitoria) + `extra.part.css` (aéreo e roteiro).
- **Fotos:** `fotos.json` (Tripadvisor). Hilton, Edelweiss, Ecrin Blanc e Lykke vêm da cotação anterior.
  Substituições: Héliopic sem foto de banheiro (entra a piscina); Lykke sem banheiro (varanda);
  Carlina sem foto profissional de quarto (foto de hóspede).
- **Faixa:** R$ 69.209,33 (ITA + Hilton + Ecrin Blanc + Héliopic + Hilton Twin sem café + traslado) a
  R$ 86.218,79 (KLM + Edelweiss + Carlina + Lykke + Edelweiss com café + traslado).
- **Fora da cotação:** traslados entre cidades e de volta ao aeroporto, malas na Iberia e na KLM,
  ski pass, aulas, equipamentos, passeios e seguro.
- **Publicação:** projeto Vercel `cotacao-geovane-alpes`.
