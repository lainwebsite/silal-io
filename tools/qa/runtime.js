// Staging runtime check: 3D, map, tour, menu, console errors, failed requests.
//   PLAYWRIGHT=<path to playwright> node tools/qa/runtime.js [out-folder]
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const OUT = process.argv[2] || '.';
(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH || undefined, args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'] });
  const out = [], jobs = [];
  for (const [name, url] of [['home', 'https://silal-innovation-oasis.webflow.io/'], ['about', 'https://silal-innovation-oasis.webflow.io/about']]) {
    for (const [w, h] of [[1440, 900], [390, 844]]) jobs.push((async () => {
      const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
      const page = await ctx.newPage(); page.setDefaultTimeout(30000);
      const errors = [], failed = [], bad = [];
      page.on('console', m => { if (m.type() === 'error' || m.type() === 'warning') errors.push(m.type() + ': ' + m.text().slice(0, 200)); });
      page.on('pageerror', e => errors.push('pageerror: ' + e.message.slice(0, 200)));
      page.on('requestfailed', r => failed.push(r.url().slice(0, 120) + ' ' + (r.failure() || {}).errorText));
      page.on('response', r => { if (r.status() >= 400) bad.push(r.status() + ' ' + r.url().slice(0, 120)); });
      await page.goto(url + '?nc=' + Date.now(), { waitUntil: 'load', timeout: 45000 });
      await page.waitForTimeout(2500);
      const boot = await page.evaluate(() => ({ js: document.documentElement.className, motion: !!window.SilalMotion, gsap: window.gsap && gsap.version, st: !!window.ScrollTrigger, lenis: !!window.Lenis, h1: document.querySelector('h1') && getComputedStyle(document.querySelector('h1')).visibility }));
      for (let y = 0; y < 30; y++) { await page.mouse.wheel(0, 700); await page.waitForTimeout(220); }
      await page.waitForTimeout(2000);
      const live = await page.evaluate(() => ({
        helixLive: !!document.querySelector('.method__helix.is-live'), helixCanvas: !!document.querySelector('.method__helix canvas'),
        mapLive: !!document.querySelector('.pressure-map__figure.is-live'), mapDots: document.querySelectorAll('.pm-dot').length,
        tourLive: !!document.querySelector('.site-tour__stage.is-live'), pinned: [...document.querySelectorAll('.is-pinned')].map(e => e.className.split(' ')[0]),
        scrolled: Math.round(scrollY), docH: document.documentElement.scrollHeight, overflowX: document.documentElement.scrollWidth > innerWidth,
        headerScrolled: !!document.querySelector('.site-header.is-scrolled'), current: [...document.querySelectorAll('[aria-current="page"]')].map(a => a.getAttribute('href'))
      }));
      let menu = null;
      if (w < 1181) {
        await page.evaluate(() => scrollTo(0, 0)); await page.waitForTimeout(500);
        await page.click('.site-header__toggle'); await page.waitForTimeout(700);
        menu = await page.evaluate(() => { const n = document.querySelector('.mobile-nav'), r = n.getBoundingClientRect(); return { open: n.classList.contains('is-open'), expanded: document.querySelector('.site-header__toggle').getAttribute('aria-expanded'), rect: [r.top, r.height].map(Math.round), vis: getComputedStyle(n).visibility, focus: document.activeElement.className }; });
        await page.keyboard.press('Escape'); await page.waitForTimeout(600);
        menu.afterEsc = await page.evaluate(() => ({ open: document.querySelector('.mobile-nav').classList.contains('is-open'), focus: document.activeElement.className, expanded: document.querySelector('.site-header__toggle').getAttribute('aria-expanded') }));
      }
      await page.screenshot({ path: `${OUT}/rt-${name}-${w}.png` });
      out.push({ name, w, boot, live, menu, errors, failed: failed.filter(f => !f.includes('ERR_ABORTED')), aborted: failed.filter(f => f.includes('ERR_ABORTED')).length, bad });
      await ctx.close();
    })());
  }
  await Promise.all(jobs);
  require('fs').writeFileSync(`${OUT}/runtime.json`, JSON.stringify(out, null, 1));
  for (const o of out) console.log(o.name, o.w, JSON.stringify(o.live), 'menu', JSON.stringify(o.menu), 'failed', o.failed.length, 'bad', o.bad.length, 'errors', JSON.stringify(o.errors.filter(e => !/GL Driver/.test(e))));
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
