# Geovane e família · Genebra, Courchevel e Chamonix · 11 a 22/01/2027

Cotação nova (14/12/2026), com as datas alteradas pelo cliente. Substitui, para esta família, a cotação de
05 a 15/01/2027 (`../geovani-familia-genebra/`, publicada em cotacao-geovani-familia.vercel.app).

- **Fontes:** tabela de hotéis da agência (planilha da pasta do cliente no Drive, 14/12/2026) e imagem dos
  voos (3 opções: ITA via Roma, Iberia via Madri (substituída em 14/12 pela versão com mala, chegada 22:20), KLM via Amsterdã, também substituída em 14/12 pela versão com mala). Valores em BRL para 2 adultos + 1 criança.
- **Gerador:** `python3 build.py` → `src/index.html`. CSS: `style.part.html` + `css.part.py` (da cotação
  Vitoria) + `extra.part.css` (aéreo e roteiro).
- **Fotos:** `fotos.json` (Tripadvisor). Hilton, Edelweiss, Ecrin Blanc e Lykke vêm da cotação anterior.
  Substituições: Héliopic sem foto de banheiro (entra a piscina); Lykke sem banheiro (varanda);
  Carlina sem foto profissional de quarto (foto de hóspede).
- **Seguro:** 4 planos (35, 150, 250 e 60), 11 a 21/01, 3 segurados, imagem enviada pela agência em 14/12/2026.
  O nome da seguradora não aparece na página.
- **Faixa:** R$ 70.560,59 (ITA + Hilton + Ecrin Blanc + Héliopic + Hilton Twin sem café + traslado + Plano 35) a
  R$ 87.264,75 (KLM + Edelweiss + Carlina + Lykke + Edelweiss com café + traslado + Plano 60).
- **Fora da cotação:** traslados entre cidades e de volta ao aeroporto,
  ski pass, aulas, equipamentos e passeios.
- **Publicação:** projeto Vercel `cotacao-geovane-alpes`.
