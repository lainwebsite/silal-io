// First-load check of the hero, frame by frame, on a slow and a fast connection: photo size, text peeking out before it animates, text that skips its animation.
//   node tools/qa/heroload.js [url] [screenshot-folder]     Exit 1 = a jump was found.
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const url = process.argv[2] || 'https://silal-innovation-oasis.webflow.io/', OUT = process.argv[3];
(async () => {
  const b = await chromium.launch(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {}); let bad = 0;
  const cases = [['desktop fast', 1440, 900, 0], ['desktop slow', 1440, 900, 1], ['phone slow', 390, 844, 1]];
  const res = await Promise.all(cases.map(async ([name, w, h, slow]) => {
    const c = await b.newContext({ viewport: { width: w, height: h } }), p = await c.newPage();
    if (slow) { const s = await c.newCDPSession(p); await s.send('Network.enable'); await s.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 1.6e6 / 8 * 2, uploadThroughput: 1e5 }); }
    await p.addInitScript(() => {
      const f = window.__f = []; const t0 = performance.now();
      (function tick() {
        const i = document.querySelector('.hero__slide .hero__img');
        if (i) {
          const r = i.getBoundingClientRect(), t = document.querySelector('.hero__title'), tx = [...document.querySelectorAll('.hero [data-anim="lines-load"]')].map(e => { const m = [...e.querySelectorAll('.line-mask')]; return m.map(k => { const c = k.firstElementChild, a = k.getBoundingClientRect(), z = c.getBoundingClientRect(); return [Math.round((z.top - a.top) / z.height * 100), z.top < a.bottom - .5 ? 1 : 0]; }); });
          f.push({ t: Math.round(performance.now()), s: +(r.width / innerWidth).toFixed(4), y: Math.round(r.top + r.height / 2), img: i.complete && i.naturalWidth > 0, run: i.closest('.hero__slide').classList.contains('is-run'), tx, ready: document.documentElement.classList.contains('motion-ready') });
        }
        if (performance.now() - t0 < 12000) requestAnimationFrame(tick);
      })();
    });
    await p.goto(url, { waitUntil: 'commit', timeout: 30000 }); // screenshots taken while waiting for 'load' can hang goto, so the page itself is asked below
    if (OUT) for (let k = 0; k < 14; k++) { await p.waitForTimeout(slow ? 350 : 120); await p.screenshot({ path: `${OUT}/${name.replace(' ', '-')}-${String(k).padStart(2, '0')}.png` }).catch(() => {}); }
    for (let k = 0; k < 60 && !(await p.evaluate(() => document.readyState === 'complete')); k++) await p.waitForTimeout(500);
    if (!(await p.evaluate(() => document.readyState === 'complete'))) throw new Error(name + ': page not loaded after 30 s');
    await p.waitForTimeout(3500);
    const f = await p.evaluate(() => window.__f); await c.close(); return [name, f];
  }));
  for (const [name, f] of res) {
    const first = k => (f.find(k) || {}).t; let jump = [0];
    for (let i = 1; i < f.length; i++) { const d = Math.abs(f[i].s - f[i - 1].s); if (f[i].img && d > jump[0]) jump = [+d.toFixed(4), f[i].t, f[i - 1].s, f[i].s]; }
    // text: a line that is still parked must be fully outside its mask; a line may not go from parked to done in one step
    let peek = 0, skip = [];
    for (let i = 1; i < f.length; i++) f[i].tx.forEach((e, n) => e.forEach(([y, vis], j) => {
      const q = (f[i - 1].tx[n] || [])[j]; if (!q) return;
      if (vis && y > 95 && q[0] === y) peek++;
      if (q[0] - y > 60 && f[i].t - f[i - 1].t < 60) skip.push(`${['eyebrow', 'title', 'sub 1', 'sub 2'][n]} line ${j + 1} ${q[0]}%->${y}% at ${f[i].t} ms`);
    }));
    if (jump[0] > .01 || peek || skip.length) bad = 1;
    console.log(name, '| photo ready', first(x => x.img), '| zoom starts', first(x => x.run), '| text shown', first(x => x.ready), 'ms | biggest size jump', JSON.stringify(jump), jump[0] > .01 ? 'FAIL' : 'ok', '| text peeks', peek, 'frames | skipped animation', skip.length ? skip.join('; ') : 'none');
  }
  await b.close(); process.exit(bad);
})().catch(e => { console.error(e); process.exit(2); });
