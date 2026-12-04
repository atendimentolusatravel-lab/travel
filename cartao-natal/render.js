// Gera os arquivos de impressão a partir de cartao.html / cartao-marcas.html
// Uso: node cartao-natal/render.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const DIR = __dirname;
const OUT = path.join(DIR, 'impressao');
fs.mkdirSync(OUT, { recursive: true });
const M = JSON.parse(fs.readFileSync(path.join(DIR, '.medidas.json'), 'utf8'));
const FMT = `${M.W}x${M.H}`;
const tema = process.env.TEMA || 'escuro';
const sufixo = '-fundo-' + tema + (fs.readFileSync(path.join(DIR, '.logo-status'), 'utf8').trim() === 'real' ? '' : '-LOGO-PROVISORIA');

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();

  async function pdf(html, w, h, nome) {
    await p.goto('file://' + path.join(DIR, html));
    await p.evaluate(() => document.fonts.ready);
    await p.pdf({ path: path.join(OUT, nome), width: w + 'mm', height: h + 'mm', printBackground: true, pageRanges: '' });
  }
  await pdf('cartao.html', M.PW, M.PH, `cartao-natal-${FMT}-sangria3mm-RGB${sufixo}.pdf`);
  await pdf('cartao-marcas.html', M.PW + 20, M.PH + 20, `cartao-natal-${FMT}-marcas-de-corte-RGB${sufixo}.pdf`);

  // prévias PNG (frente e verso, já refilados) a 600 dpi
  const MM = 600 / 25.4; // px por mm
  await p.setViewportSize({ width: 600, height: 900 });
  await p.goto('file://' + path.join(DIR, 'cartao.html'));
  await p.evaluate(() => document.fonts.ready);
  const pags = await p.$$('.pag');
  const ctx2 = await b.newContext({ deviceScaleFactor: MM / (96 / 25.4), viewport: { width: 800, height: 2000 } });
  const q = await ctx2.newPage();
  await q.goto('file://' + path.join(DIR, 'cartao.html'));
  await q.evaluate(() => document.fonts.ready);
  const qp = await q.$$('.pag');
  const nomes = ['frente', 'verso'];
  for (let i = 0; i < 2; i++) {
    const bb = await qp[i].boundingBox();
    const mm = 96 / 25.4;
    await q.screenshot({
      path: path.join(OUT, `previa-${nomes[i]}-${tema}-600dpi.png`),
      clip: { x: bb.x + M.B * mm, y: bb.y + M.B * mm, width: M.W * mm, height: M.H * mm },
    });
  }
  // prova com guias (rosa = corte, azul tracejado = margem de segurança)
  await q.evaluate(() => document.body.classList.add('guias'));
  for (let i = 0; i < 2; i++) {
    await qp[i].screenshot({ path: path.join(OUT, `prova-guias-${nomes[i]}-${tema}.png`) });
  }
  await b.close();
})();
