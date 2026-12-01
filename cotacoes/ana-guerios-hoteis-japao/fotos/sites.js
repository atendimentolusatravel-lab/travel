// Abre o site oficial de cada hotel num Chromium sem interface, rola a página e lista as
// imagens grandes (URL, tamanho natural, alt). Saída: /tmp/site_urls.json
const { chromium } = require('playwright');
const fs = require('fs');
const SITES = {
  '4758395': ['https://www.booking.com/hotel/jp/the-blossom-hibiya.pt-br.html'],
  '259987': ['https://www.booking.com/hotel/jp/mitsui-garden-ginza-premier-chuo.pt-br.html'],
  '10645358': ['https://www.booking.com/hotel/jp/the-royal-park-ginza-6-chome.pt-br.html'],
  '14575179': ['https://www.booking.com/hotel/jp/caption-by-hyatt-kabutocho-tokyo.pt-br.html'],
  '262701': ['https://www.booking.com/hotel/jp/green-leaf-niseko-village.pt-br.html'],
  'hilton-niseko': ['https://www.booking.com/hotel/jp/hilton-niseko-village.pt-br.html'],
  '4886260': ['https://www.booking.com/hotel/jp/mercure-niseko-resort.pt-br.html'],
  '1848345': ['https://www.booking.com/hotel/jp/always-niseko.pt-br.html'],
  '6599221': ['https://www.booking.com/hotel/jp/chatrium-niseko.pt-br.html'],
  '412326': ['https://www.booking.com/hotel/jp/fuji-lake.pt-br.html'],
  '8868082': ['https://www.booking.com/hotel/jp/xiang-gen-qiang-luo-jia-rajiu.pt-br.html'],
  '1867624': ['https://www.booking.com/hotel/jp/hakone-kowakien-tenyu.pt-br.html'],
  '10594224': ['https://www.booking.com/hotel/jp/six-senses-kyoto.pt-br.html'],
  '6566406': ['https://www.booking.com/hotel/jp/fauchon-kyoto.pt-br.html'],
  '12063180': ['https://www.booking.com/hotel/jp/four-seasons-osaka.pt-br.html'],
  '235420': ['https://www.booking.com/hotel/jp/the-ritz-carlton-osaka.pt-br.html'],
  '11873507': ['https://www.booking.com/hotel/jp/osaka-autograph-collection.pt-br.html'],
  '484406': ['https://www.booking.com/hotel/jp/intercontinental-osaka.pt-br.html'],
  '1283342': ['https://www.booking.com/hotel/jp/laforet-club-hakuba-happo.pt-br.html'],
  '12156833': ['https://www.booking.com/hotel/jp/la-vigne-hakuba-by-onko-chishin.pt-br.html'],
};
(async () => {
  const browser = await chromium.launch();
  const ctx = await browser.newContext({
    userAgent: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36',
    viewport: { width: 1440, height: 900 }, locale: 'pt-BR',
  });
  const out = {};
  const only = process.argv.slice(2);
  for (const [hid, urls] of Object.entries(SITES)) {
    if (only.length && !only.includes(hid)) continue;
    out[hid] = [];
    for (const url of urls) {
      const page = await ctx.newPage();
      try {
        await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 45000 });
        await page.waitForTimeout(2500);
        for (let i = 0; i < 12; i++) { await page.mouse.wheel(0, 1400); await page.waitForTimeout(400); }
        const imgs = await page.evaluate(() => {
          const r = [];
          document.querySelectorAll('img').forEach(im => r.push({ u: im.currentSrc || im.src, w: im.naturalWidth, h: im.naturalHeight, alt: (im.alt || '').slice(0, 120) }));
          document.querySelectorAll('[style*="background"]').forEach(el => {
            const m = (el.getAttribute('style') || '').match(/url\(["']?([^"')]+)/); if (m) r.push({ u: new URL(m[1], location.href).href, w: 0, h: 0, alt: 'bg' });
          });
          const seen = new Set();
          for (const m of document.documentElement.innerHTML.matchAll(/https:\/\/[a-z-]+\.bstatic\.com\/xdata\/images\/hotel\/(?:max1024x768|max1280x900|max500)\/(\d+)\.jpg\?k=[0-9a-f]+/g)) {
            if (seen.has(m[1])) continue; seen.add(m[1]);
            r.push({ u: m[0].replace(/max500|max1280x900/, 'max1024x768') + '&o=', w: 0, h: 0, alt: 'booking-galeria' });
          }
          return r;
        });
        const big = imgs.filter(x => /^https?:/.test(x.u) && !/logo|icon|sprite|picto|award|badge|avatar|map|xphoto|bing\.com|facebook|google/i.test(x.u) && (x.w === 0 || x.w >= 700));
        console.error(hid, url, 'total', imgs.length, 'grandes', big.length, 'título', (await page.title()).slice(0, 60));
        out[hid].push(...big.map(x => ({ ...x, page: url })));
      } catch (e) { console.error(hid, url, 'ERR', String(e).slice(0, 120)); }
      await page.close();
      if (out[hid].length >= 15) break;
    }
  }
  fs.writeFileSync('/tmp/site_urls.json', JSON.stringify(out));
  await browser.close();
  console.log('ok');
})();
