# Claudio Paciornik e Taki · Cidade do México e Tehuacán · 29/12/2026 a 14/01/2027

- **Fontes:** 3 imagens enviadas pela agência em 18/12/2026: hotéis em Tehuacán (30/12 a 31/12, 1 noite; a planilha
  traz "31/12/2027"; a agência confirmou em 18/12/2026 que é 1 noite, 30 para 31/12) e voos separados para Claudio (Curitiba) e o segundo passageiro (Cusco).
  Em 18/12/2026 o segundo passageiro passou a ser Taki, com 2 novas opções de voo (4ª imagem).
- **Hotéis:** valor para 2 quartos individuais (cabeçalho da planilha "02 quartos single"; os preços públicos do
  Booking para 2 quartos batem). City Express R$ 930; Zenith R$ 1.014.
- **Voos:** Claudio · LATAM econômica R$ 10.375,26 (1 mala) e LATAM Premium Business nos internacionais R$ 37.832,74
  (2 malas). Taki · Avianca R$ 6.500,23 (via Bogotá, volta 00:30 de 10/01) e LATAM R$ 8.082,08 (via Lima, chega 15:00
  de 30/12 junto com o Claudio; volta 10/01 com pouso em Cusco 11/01 06:30), ambas sem mala despachada.
- **Carro** (imagem enviada em 18/12/2026, 2 locadoras): Thrifty SUV intermediário, MEX 30/12 15:00 → Oaxaca (OAX) 06/01
  10:00, 7 diárias, nova tarifa enviada em 18/12/2026: R$ 5.473,08 antecipado + cerca de R$ 2.539,17 (USD 445) no balcão
  = R$ 8.012,25 (a primeira era R$ 10.237,36); Avis Compacto, MEX
  30/12 16:00 → MEX 13/01 14:00, USD 2.072,31 = R$ 11.753,06, sem proteção contra danos e roubo, caução MXN 40.000,
  cancelamento grátis até 28/12. A agência confirmou a devolução da Thrifty em Oaxaca (18/12/2026). O nome do consolidador não aparece na página.
- **Margem:** em 18/12/2026 a agência pediu +5% sobre cada valor cotado. Os valores acima são os da cotação recebida; a
  página mostra cada um × 1,05 (arredondado ao centavo, em `build.py`). Na Thrifty, a agência pediu os 5% sobre o total
  (R$ 8.012,25 → R$ 8.412,86); as taxas do balcão seguem em cerca de R$ 2.539,17 e o acréscimo entra na parte antecipada
  (R$ 5.873,69). A conversão em dólar da Avis saiu da página.
- **Faixa na página (com os 5%):** R$ 27.108,62 a R$ 61.615,97. Juntos (Claudio Opção 1 + Taki Opção 2 + City Express +
  Avis): R$ 32.697,41.
- **Fotos:** Booking.com e Tripadvisor. Zenith sem foto de café da manhã (entra o terraço); City Express sem foto de
  banheiro (entra outra foto de quarto).
- **Gerador:** `python3 build.py` → `src/index.html` (CSS copiado da cotação Geovane completa).
- **Publicação:** projeto Vercel `cotacao-claudio-mexico`.
