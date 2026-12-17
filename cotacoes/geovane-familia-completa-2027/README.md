# Geovane e família · Genebra, Courchevel e Chamonix · 11 a 22/01/2027 · cotação completa

Cotação de 17/12/2026 com hotéis, voos, traslados, passeios e seguro, um item por trecho (sem escolha de hotel).
Não substitui `../geovane-familia-alpes-2027/` (cotação de hotéis com opções, publicada em cotacao-geovane-alpes).

- **Fontes:** 4 imagens enviadas pela agência em 17/12/2026 (hotéis, traslados, passeios e voos ITA) e o PDF do
  seguro (Plano 250, 11 a 22/01, 3 segurados, dólar R$ 5,77). O PDF não é guardado aqui. Valores em BRL para 2 adultos + 1 criança.
- **Gerador:** `python3 build.py` → `src/index.html`. CSS: `style.part.html` + `css.part.py` + `extra.part.css`
  (da cotação dos Alpes) + `svc.part.css` (cards de passeio, do template da skill).
- **Voos:** ITA via Roma, mesmos voos em 2 classes. Opção 1 econômica (1 mala) R$ 32.053,53; Opção 2 Premium Economy
  nos voos longos e econômica nos trechos Roma ⇄ Genebra (2 malas) R$ 68.715,46.
- **Totais:** hotéis 45.883 + traslados 10.954 + passeios 21.099 + seguro 1.722,46 = 79.658,46; com a Opção 1
  R$ 111.711,99, com a Opção 2 R$ 148.373,92. Sem passeios: 90.612,99 / 127.274,92.
- **Fotos:** `fotos.json` (Tripadvisor, as mesmas da cotação dos Alpes). O Hilton não tem foto do quarto Twin (vai a
  do King); o Lykke não tem foto de banheiro (vai a varanda).
- **Parcelamento (pedido em 17/12):** hotéis 10x · aéreo 6x · traslados e passeios 5x · seguro sem parcelamento por enquanto.
- **Fornecedores e seguradora** não aparecem na página.
- **Publicação:** projeto Vercel `cotacao-geovane-completa` (edge function que serve o `src/index.html` fixado no commit).
