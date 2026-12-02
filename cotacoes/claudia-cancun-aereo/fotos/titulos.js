// Descobre o endereço certo do Moon Palace Cancun na Booking: abre cada candidato e imprime título e URL final.
const { chromium } = require('playwright');
const C = process.argv.slice(2);
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36', locale: 'pt-BR' });
  for (const u of C) {
    try { await p.goto(u, { waitUntil: 'domcontentloaded', timeout: 40000 }); console.log('OK', u, '=>', p.url().slice(0, 110), '|', (await p.title()).slice(0, 90)); }
    catch (e) { console.log('ERR', u, String(e).slice(0, 80)); }
  }
  await b.close();
})();
