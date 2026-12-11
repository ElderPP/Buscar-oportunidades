// Renderiza a página de vagas do Sesc-SP (Reachr, carregada por JavaScript) e imprime as vagas ou "Nenhuma vaga".
// Uso: NODE_PATH=$(npm root -g) node sesc.js
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  try {
    await p.goto('https://www.reachr.com.br/sesc-sp/', { waitUntil: 'domcontentloaded', timeout: 90000 });
    await p.waitForTimeout(12000);
    const txt = await p.innerText('body');
    const linhas = txt.split('\n').map(s => s.trim()).filter(Boolean);
    const nenhuma = linhas.find(l => /nenhuma vaga/i.test(l));
    if (nenhuma) console.log(nenhuma);
    // Quando há vagas, a página mostra uma tabela "Unidade / SESC / Cidade" seguida de trios cargo, unidade, cidade.
    const i = linhas.findIndex(l => /^Unidade\s+SESC\s+Cidade/i.test(l));
    const f = linhas.findIndex(l => /^Acompanhe/i.test(l));
    if (!nenhuma && i >= 0) {
      const v = linhas.slice(i + 1, f > i ? f : undefined);
      for (let k = 0; k + 2 < v.length + 1; k += 3) console.log('VAGA: ' + v.slice(k, k + 3).join(' | '));
    }
    if (!nenhuma && i < 0) console.log('!! formato da página mudou: confira https://www.reachr.com.br/sesc-sp/');
    const links = await p.$$eval('a', as => as.map(a => a.innerText.trim().replace(/\s+/g, ' ').slice(0, 100) + ' | ' + a.href).filter(s => /vaga|job|processo/i.test(s)));
    console.log([...new Set(links)].join('\n'));
  } catch (e) { console.log('!! ' + e.message); }
  await b.close();
})();
