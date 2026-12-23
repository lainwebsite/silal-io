// Layout comparison, local build vs staging: every classed element's box and 15 properties, 4 widths. PAGES=home,about,ecosystem,team,member,academy,course,news,release (default home,about).
//   1. python3 -I tools/qa/serve.py dist      2. PLAYWRIGHT=<path to playwright> node tools/qa/compare.js [out.json]
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const compare = async (page, only) => {
  const pairs = [
    ['home', 'http://127.0.0.1:8740/', 'https://silal-innovation-oasis.webflow.io/'],
    ['about', 'http://127.0.0.1:8740/about/', 'https://silal-innovation-oasis.webflow.io/about'],
    ['ecosystem', 'http://127.0.0.1:8740/ecosystem/', 'https://silal-innovation-oasis.webflow.io/ecosystem'],
    ['team', 'http://127.0.0.1:8740/team/', 'https://silal-innovation-oasis.webflow.io/team'],
    ['member', 'http://127.0.0.1:8740/team/ali/', 'https://silal-innovation-oasis.webflow.io/team/ali'],
    ['academy', 'http://127.0.0.1:8740/io-academy/', 'https://silal-innovation-oasis.webflow.io/io-academy'],
    ['course', 'http://127.0.0.1:8740/courses/controlled-environment-agriculture-hightech-greenhouse/', 'https://silal-innovation-oasis.webflow.io/courses/controlled-environment-agriculture-hightech-greenhouse'],
    ['news', 'http://127.0.0.1:8740/news/', 'https://silal-innovation-oasis.webflow.io/news'],
    ['release', 'http://127.0.0.1:8740/news/growth-chambers-online/', 'https://silal-innovation-oasis.webflow.io/news/growth-chambers-online'],
  ];
  const sizes = [[1920, 1080], [1440, 900], [768, 1024], [390, 844]];
  const PROPS = ['color', 'background-color', 'font-size', 'font-weight', 'line-height', 'display', 'opacity', 'border-top-width', 'border-radius', 'padding-left', 'margin-top', 'letter-spacing', 'text-transform', 'font-family', 'object-fit'];
  await page.emulateMedia({ reducedMotion: 'reduce' });
  async function snap(url) {
    await page.goto(url + (url.includes('?') ? '&' : '?') + 'nc=' + Date.now(), { waitUntil: 'load' });
    await page.evaluate(async () => {
      for (let y = 0; y < document.documentElement.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 40)); }
      window.scrollTo(0, 0);
      // hidden lazy images never load: wait 4 s at most
      await Promise.race([Promise.all([...document.images].map(i => i.complete ? 0 : new Promise(r => { i.onload = i.onerror = r; }))), new Promise(r => setTimeout(r, 4000))]);
      await document.fonts.ready;
      await new Promise(r => setTimeout(r, 600));
    });
    return page.evaluate((PROPS) => {
      const out = {}, seen = {};
      const root = document.body;
      root.querySelectorAll('[class]').forEach(el => {
        if (el.closest('svg') && el.tagName !== 'svg') return;
        const cls = [...el.classList].filter(c => !c.startsWith('w-') && c !== 'line-mask').sort().join('.');
        if (!cls) return;
        const k0 = el.tagName.toLowerCase() + '.' + cls; seen[k0] = (seen[k0] || 0) + 1;
        const r = el.getBoundingClientRect(), cs = getComputedStyle(el);
        out[k0 + '#' + seen[k0]] = { r: [r.x, r.y + scrollY, r.width, r.height].map(Math.round), s: PROPS.map(p => cs.getPropertyValue(p)) };
      });
      return { out, h: document.documentElement.scrollHeight, sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth };
    }, PROPS);
  }
  const report = [];
  for (const [name, a, b] of pairs) for (const [w, h] of sizes) {
    if (only[0] !== name || only[1] !== w) continue;
    await page.setViewportSize({ width: w, height: h });
    const A = await snap(a), B = await snap(b);
    const diffs = [];
    let missing = [], extra = [];
    for (const k in A.out) {
      if (!B.out[k]) { missing.push(k); continue; }
      const x = A.out[k], y = B.out[k];
      const dr = x.r.map((v, i) => Math.abs(v - y.r[i])).some(d => d > 2);
      const ds = PROPS.filter((p, i) => x.s[i] !== y.s[i] && !(p === 'font-family'));
      if (dr || ds.length) diffs.push({ k, local: x.r, staging: y.r, props: ds.map(p => p + ': ' + x.s[PROPS.indexOf(p)] + ' -> ' + y.s[PROPS.indexOf(p)]) });
    }
    for (const k in B.out) if (!A.out[k]) extra.push(k);
    report.push({ name, w, h, n: Object.keys(A.out).length, docH: [A.h, B.h], overflow: [A.sw > A.cw, B.sw > B.cw], diffCount: diffs.length, diffs: diffs.slice(0, 12), missing: missing.slice(0, 15), missingN: missing.length, extra: extra.slice(0, 15), extraN: extra.length });
  }
  await page.emulateMedia({ reducedMotion: null });
  return report[0];
};

(async () => {
  const b = await chromium.launch(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {}), out = [];
  const jobs = (process.env.PAGES || 'home,about').split(',').flatMap(n => [1920, 1440, 768, 390].map(w => [n, w]));
  await Promise.all([0, 1, 2, 3].map(async () => { for (let j; (j = jobs.shift());) { const p = await b.newPage(); out.push(await compare(p, j)); await p.close(); } }));
  out.sort((x, y) => y.name.localeCompare(x.name) || y.w - x.w);
  for (const r of out) console.log(r.name, r.w, 'heights', r.docH.join('/'), 'missing', r.missingN, 'extra', r.extraN, 'diffs', r.diffCount, r.diffs.map(d => d.k).join(' '));
  if (process.argv[2]) require('fs').writeFileSync(process.argv[2], JSON.stringify(out, null, 1));
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
