// Captura de telas do IDDAS para modelagem interna da LusaTravel.
// Roda no SEU computador, com o SEU login. Só navega (GET) e só lê a página:
// nunca envia formulário, nunca clica em botão de ação.
//
// Uso:  node capturar.mjs [maxTelas]
// Saída: ./saida/<tela>/{tela.png, tela.html, esquema.json, abas/*.png, modais/*.png} e ./saida/indice.json

import { chromium } from 'playwright';
import fs from 'node:fs/promises';
import path from 'node:path';
import readline from 'node:readline/promises';

const BASE = 'https://agencia.iddas.com.br';
const INICIOS = [
  `${BASE}/`,
  `${BASE}/orcamento/cadastro/index/1558243`,
];
const MAX_TELAS = Number(process.argv[2] || 400);
const PAUSA_MS = 1500;          // intervalo entre páginas, para não sobrecarregar o servidor
const EXEMPLOS_POR_MODELO = 1;  // quantos registros capturar de cada tela com ID (ex.: /orcamento/cadastro/index/123)
const SAIDA = path.resolve('saida');

// Links que NUNCA serão abertos: qualquer coisa que altere dados ou encerre a sessão.
const PROIBIDO = /(excluir|exclui|deletar|delete|remover|remove|apagar|logout|sair|cancelar|inativar|ativar|estornar|aprovar|reprovar|duplicar|clonar|enviar|envia|disparar|gerar|baixar|faturar|confirmar|emitir|importar|sincronizar|resetar|reset|senha|\.pdf|\.xls|\.csv|\.zip|download|export)/i;

const pausa = (ms) => new Promise((r) => setTimeout(r, ms));

// /orcamento/cadastro/index/1558243 -> /orcamento/cadastro/index/:id
function modelo(url) {
  const u = new URL(url);
  const p = u.pathname.replace(/\/\d+(?=\/|$)/g, '/:id').replace(/\/+$/, '') || '/';
  return p;
}

function nomePasta(m) {
  return (m === '/' ? 'inicio' : m.slice(1)).replace(/[:/]+/g, '__').replace(/[^a-zA-Z0-9_-]/g, '') || 'inicio';
}

async function extrairEsquema(page) {
  return page.evaluate(() => {
    const txt = (el) => (el?.innerText || el?.textContent || '').replace(/\s+/g, ' ').trim();
    const rotulo = (el) => {
      if (el.id) {
        const l = document.querySelector(`label[for="${CSS.escape(el.id)}"]`);
        if (l) return txt(l);
      }
      const pai = el.closest('label');
      if (pai) return txt(pai);
      const grupo = el.closest('.form-group, .input-group, .col, [class*="col-"]');
      const l2 = grupo?.querySelector('label');
      return l2 ? txt(l2) : (el.getAttribute('placeholder') || el.getAttribute('aria-label') || '');
    };
    const secao = (el) => {
      let n = el;
      while (n && n !== document.body) {
        const h = n.querySelector?.(':scope > h1, :scope > h2, :scope > h3, :scope > h4, :scope > legend, :scope > .card-header, :scope > .panel-heading, :scope > .box-header');
        if (h) return txt(h);
        n = n.parentElement;
      }
      return '';
    };
    const visivel = (el) => !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length);

    const campos = [...document.querySelectorAll('input, select, textarea')]
      .filter((el) => el.type !== 'hidden' || el.name)
      .map((el) => ({
        tag: el.tagName.toLowerCase(),
        tipo: el.type || '',
        nome: el.name || '',
        id: el.id || '',
        rotulo: rotulo(el),
        secao: secao(el),
        obrigatorio: el.required || /\*/.test(rotulo(el)),
        placeholder: el.getAttribute('placeholder') || '',
        mascara: el.getAttribute('data-mask') || el.getAttribute('data-inputmask') || '',
        classes: el.className || '',
        visivel: visivel(el),
        opcoes: el.tagName === 'SELECT' ? [...el.options].map((o) => ({ valor: o.value, texto: txt(o) })).slice(0, 300) : undefined,
      }));

    const tabelas = [...document.querySelectorAll('table')].map((t) => ({
      id: t.id || '',
      colunas: [...t.querySelectorAll('thead th, tr:first-child th')].map(txt),
      linhas: t.querySelectorAll('tbody tr').length,
    }));

    const botoes = [...document.querySelectorAll('button, a.btn, input[type=submit], input[type=button]')]
      .map((b) => ({ texto: txt(b) || b.value || b.title || '', classes: b.className || '', alvo: b.getAttribute('href') || b.getAttribute('data-target') || b.getAttribute('data-bs-target') || '' }))
      .filter((b) => b.texto || b.alvo);

    const abas = [...document.querySelectorAll('[data-toggle="tab"], [data-bs-toggle="tab"], .nav-tabs a, [role="tab"]')]
      .map((a) => ({ texto: txt(a), alvo: a.getAttribute('href') || a.getAttribute('data-target') || a.getAttribute('data-bs-target') || '' }));

    const menu = [...document.querySelectorAll('nav a, .sidebar a, .menu a, aside a, .navbar a')]
      .map((a) => ({ texto: txt(a), href: a.getAttribute('href') || '' }))
      .filter((a) => a.texto);

    return {
      titulo: document.title,
      cabecalhos: [...document.querySelectorAll('h1, h2, h3, h4, legend')].map(txt).filter(Boolean),
      breadcrumb: txt(document.querySelector('.breadcrumb')),
      campos, tabelas, botoes, abas, menu,
      formularios: [...document.querySelectorAll('form')].map((f) => ({ id: f.id || '', acao: f.getAttribute('action') || '', metodo: (f.method || 'get').toUpperCase(), campos: f.elements.length })),
    };
  });
}

async function capturarAbas(page, pasta) {
  const abas = await page.$$('[data-toggle="tab"], [data-bs-toggle="tab"], .nav-tabs a, [role="tab"]');
  if (!abas.length) return 0;
  await fs.mkdir(path.join(pasta, 'abas'), { recursive: true });
  let n = 0;
  for (const aba of abas) {
    const href = (await aba.getAttribute('href')) || '';
    if (href && !href.startsWith('#') && href !== 'javascript:;' && href !== 'javascript:void(0)') continue; // aba que navega: o rastreador pega
    try {
      if (!(await aba.isVisible())) continue;
      await aba.click({ timeout: 3000 });
      await pausa(600);
      n++;
      await page.screenshot({ path: path.join(pasta, 'abas', `${String(n).padStart(2, '0')}.png`), fullPage: true });
    } catch { /* aba não clicável: segue */ }
  }
  return n;
}

async function capturarModais(page, pasta) {
  const gatilhos = await page.$$('[data-toggle="modal"], [data-bs-toggle="modal"]');
  if (!gatilhos.length) return 0;
  await fs.mkdir(path.join(pasta, 'modais'), { recursive: true });
  let n = 0;
  for (const g of gatilhos) {
    try {
      const texto = ((await g.innerText()) || '').trim();
      if (PROIBIDO.test(texto)) continue;
      if (!(await g.isVisible())) continue;
      await g.click({ timeout: 3000 });
      await pausa(800);
      n++;
      await page.screenshot({ path: path.join(pasta, 'modais', `${String(n).padStart(2, '0')}.png`), fullPage: true });
      const html = await page.evaluate(() => [...document.querySelectorAll('.modal.show, .modal.in')].map((m) => m.outerHTML).join('\n'));
      await fs.writeFile(path.join(pasta, 'modais', `${String(n).padStart(2, '0')}.html`), html);
      await page.keyboard.press('Escape');
      await pausa(500);
    } catch { /* segue */ }
  }
  return n;
}

async function main() {
  await fs.mkdir(SAIDA, { recursive: true });
  const ctx = await chromium.launchPersistentContext(path.resolve('perfil-navegador'), {
    headless: false,
    viewport: { width: 1440, height: 900 },
  });
  const page = ctx.pages()[0] || (await ctx.newPage());
  page.on('dialog', (d) => d.dismiss()); // nunca confirma nenhum "Tem certeza?"

  await page.goto(BASE, { waitUntil: 'domcontentloaded' });
  const rl = readline.createInterface({ input: process.stdin, output: process.stdout });
  await rl.question('\n>> Faça login no IDDAS na janela que abriu. Quando estiver no painel, volte aqui e aperte ENTER... ');
  rl.close();

  const fila = [...INICIOS];
  const vistos = new Set();
  const porModelo = new Map();
  const indice = [];

  while (fila.length && indice.length < MAX_TELAS) {
    const url = fila.shift();
    let u;
    try { u = new URL(url, BASE); } catch { continue; }
    if (u.origin !== BASE) continue;
    u.hash = '';
    const chave = u.toString();
    if (vistos.has(chave) || PROIBIDO.test(chave)) continue;
    vistos.add(chave);

    const m = modelo(chave) + (u.search ? '?' + [...u.searchParams.keys()].sort().join('&') : '');
    const qtd = porModelo.get(m) || 0;
    if (qtd >= EXEMPLOS_POR_MODELO) continue;
    porModelo.set(m, qtd + 1);

    try {
      await page.goto(chave, { waitUntil: 'networkidle', timeout: 45000 });
    } catch {
      try { await page.goto(chave, { waitUntil: 'domcontentloaded', timeout: 45000 }); } catch { continue; }
    }
    if (/login|entrar|signin/i.test(page.url()) && !/login/i.test(chave)) {
      console.log('!! A sessão caiu (voltou para o login). Parando para não perder o que já foi salvo.');
      break;
    }

    const pasta = path.join(SAIDA, nomePasta(m) + (qtd ? `__${qtd + 1}` : ''));
    await fs.mkdir(pasta, { recursive: true });
    await page.screenshot({ path: path.join(pasta, 'tela.png'), fullPage: true });
    await fs.writeFile(path.join(pasta, 'tela.html'), await page.content());
    const esquema = await extrairEsquema(page);
    const nAbas = await capturarAbas(page, pasta);
    const nModais = await capturarModais(page, pasta);
    await fs.writeFile(path.join(pasta, 'esquema.json'), JSON.stringify({ url: chave, modelo: m, ...esquema }, null, 2));

    indice.push({ url: chave, modelo: m, pasta: path.basename(pasta), titulo: esquema.titulo, campos: esquema.campos.length, tabelas: esquema.tabelas.length, abas: nAbas, modais: nModais });
    console.log(`[${indice.length}] ${m}  — ${esquema.campos.length} campos, ${nAbas} abas, ${nModais} modais`);
    await fs.writeFile(path.join(SAIDA, 'indice.json'), JSON.stringify(indice, null, 2));

    const links = await page.$$eval('a[href]', (as) => as.map((a) => a.href));
    for (const l of links) {
      if (!l || l.startsWith('javascript') || l.startsWith('mailto') || l.startsWith('tel')) continue;
      if (!vistos.has(l.split('#')[0])) fila.push(l);
    }
    await pausa(PAUSA_MS);
  }

  console.log(`\nPronto: ${indice.length} telas em ${SAIDA}`);
  console.log('Telas nunca visitadas que ainda estavam na fila:', fila.length);
  await ctx.close();
}

main().catch((e) => { console.error(e); process.exit(1); });
