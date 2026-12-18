# Captura de telas do IDDAS

Roda no seu computador, com o seu login. O script abre um navegador e espera você entrar no IDDAS. Depois percorre os menus e salva cada tela.

## O que ele salva em `saida/`

- **Print** da página inteira.
- **HTML** da página.
- **`esquema.json`**: campos com rótulo, tipo, obrigatoriedade, máscara e opções de cada lista, além de tabelas, botões, abas e menu.
- **Prints de cada aba e de cada janela modal** da página.
- **`indice.json`**: a lista de todas as telas capturadas.

## Regras de segurança do script

- Ele **não envia formulário, não clica em "Salvar"** e recusa qualquer caixa de "Tem certeza?".
- Também **não abre link** de excluir, cancelar, enviar, emitir, faturar, sair, download etc. (lista `PROIBIDO` no código).
- De cada tela que tem número de registro (ex.: `/orcamento/cadastro/index/1558243`), ele pega **um exemplo só**. Para a modelagem basta um, e assim ele não copia a sua base de clientes.
- Ele espera 1,5 s entre uma página e outra.

## Como rodar (Windows ou Mac, precisa do Node 18+)

```bash
cd ferramentas/captura-iddas
```

```bash
npm init -y && npm i playwright
```

```bash
npx playwright install chromium
```

```bash
node capturar.mjs 400
```

Faça login na janela que abrir e aperte ENTER no terminal.

Quando terminar, **compacte a pasta `saida/` e coloque no Google Drive**. Eu leio de lá.

**Não suba a pasta para o GitHub**: este repositório é publicado na Vercel, e os prints mostram dados de clientes.
