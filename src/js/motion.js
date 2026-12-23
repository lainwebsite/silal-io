/*!
 * Silal · Innovation Oasis · motion.js v1.3.0
 * One file for all motion and small UI behaviour. Driven by data-anim attributes,
 * one function per animation type (see ANIMATIONS at the bottom).
 *
 * Needs (all deferred, loaded before this file): GSAP 3.13.0, ScrollTrigger, SplitText, Lenis 1.3.4, config.js.
 * Rules:
 *  - content is visible without JS (html.js is set inline in <head>; if this file never runs, a 3 s fallback removes it)
 *  - prefers-reduced-motion: no smooth scroll, no reveals, no pins, no autoplay, no 3D
 *  - animate transform and opacity (plus the approved clip-path reveals); state is classes / data- / aria- attributes
 *  - scroll-linked values are written by GSAP (gsap.set / tweens), never as layout properties
 */
(function () {
  'use strict';

  window.SilalMotion = { version: '1.1.0' }; // tells the <head> fallback that this file ran

  var CFG = window.SILAL_CONFIG || {};
  var root = document.documentElement;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var gsap = window.gsap;
  var ScrollTrigger = window.ScrollTrigger;
  var SplitText = window.SplitText;
  var hasGsap = !!(gsap && ScrollTrigger);
  if (hasGsap) gsap.registerPlugin.apply(gsap, SplitText ? [ScrollTrigger, SplitText] : [ScrollTrigger]);
  if (reduce) root.classList.add('reduce-motion');

  /* ---------- helpers ---------- */
  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }
  function anims(name, ctx) { return $$('[data-anim="' + name + '"]', ctx); }
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function screenH() { return Math.max(window.innerHeight, 680); } // = --size-screen
  function pad2(n) { return (n < 10 ? '0' : '') + n; }
  function make(tag, cls, html) { var el = document.createElement(tag); if (cls) el.className = cls; if (html) el.innerHTML = html; return el; }
  function button(cls, label, html) { var b = make('button', cls, html); b.type = 'button'; if (label) b.setAttribute('aria-label', label); return b; }
  function setY(el, y) { if (hasGsap) gsap.set(el, { y: y }); }
  var ARROW = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M2 8h11M9 3.5 13.5 8 9 12.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var ARROW_BACK = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M14 8H3M7 3.5 2.5 8 7 12.5" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg>';

  /* one scroll loop for every scroll-linked scene (Lenis when it runs, native scroll otherwise) */
  var scrollFns = [], resizeFns = [], lenis = null, ticking = false;
  function onScroll(fn) { scrollFns.push(fn); }
  function onResize(fn) { resizeFns.push(fn); }
  function runScroll() { ticking = false; for (var i = 0; i < scrollFns.length; i++) scrollFns[i](); }
  function scrollToY(y, duration) {
    if (lenis) lenis.scrollTo(y, { duration: duration || 1.6 });
    else window.scrollTo({ top: y, behavior: reduce ? 'auto' : 'smooth' });
  }

  /* ---------- smooth scroll (Lenis on the GSAP ticker) ---------- */
  function smoothScroll() {
    if (reduce || !window.Lenis) return;
    lenis = new window.Lenis({ duration: 1.15, easing: function (t) { return 1 - Math.pow(1 - t, 4); }, touchMultiplier: 1.4, autoRaf: !hasGsap });
    if (hasGsap) {
      lenis.on('scroll', ScrollTrigger.update);
      gsap.ticker.add(function (time) { lenis.raf(time * 1000); });
      gsap.ticker.lagSmoothing(0);
      ScrollTrigger.addEventListener('refresh', function () { lenis.resize(); });
    }
    // pinned sections change the page height after load; re-measure so the scroll limit is never stale
    if ('ResizeObserver' in window) new ResizeObserver(function () { lenis.resize(); }).observe(document.body);
    window.__lenis = lenis;
  }

  /* ---------- links: current page, pending "#" links ---------- */
  function links() {
    var path = location.pathname.replace(/\.html$/, '').replace(/\/$/, '') || '/';
    $$('.main-nav__link, .main-nav__sublink, .mobile-nav__link, .site-footer__link').forEach(function (a) {
      var h = a.getAttribute('href') || '';
      if (h.charAt(0) !== '/') return;
      if ((h.replace(/\/$/, '') || '/') === path) { a.setAttribute('aria-current', 'page'); a.classList.add('is-current'); }
    });
    // links still waiting for a real URL (3D tour, LinkedIn…) must not jump to the top
    document.addEventListener('click', function (e) {
      var a = e.target.closest && e.target.closest('a[href="#"]');
      if (a) e.preventDefault();
    });
  }

  /* ---------- header: solid after 40 px ---------- */
  function header(el) {
    function update() { el.classList.toggle('is-scrolled', window.scrollY > 40); }
    onScroll(update); update();
  }

  /* ---------- mobile menu (dialog) ---------- */
  function menu(nav) {
    var hdr = $('[data-anim="header"]');
    var opener = $('[data-anim="menu-open"]');
    var closer = $('[data-anim="menu-close"]', nav);
    var groups = $$('details', nav), returnTo = null;
    if (!opener || !closer) return;
    function isOpen() { return nav.classList.contains('is-open'); }
    function set(open) {
      if (open === isOpen()) return;
      nav.classList.toggle('is-open', open);
      if (hdr) hdr.classList.toggle('is-menu-open', open);
      root.classList.toggle('is-menu-locked', open);
      opener.setAttribute('aria-expanded', String(open));
      if (lenis) { if (open) lenis.stop(); else lenis.start(); }
      // on open the groups and buttons rise in one after another (transform + opacity only)
      if (open && !reduce && nav.animate) {
        $$('.mobile-nav__group, .mobile-nav__foot', nav).forEach(function (el, i) {
          el.animate([{ opacity: 0, transform: 'translateY(14px)' }, { opacity: 1, transform: 'none' }], { duration: 560, delay: 90 + i * 45, easing: 'cubic-bezier(.32,.72,0,1)', fill: 'backwards' });
        });
      }
      // preventScroll: moving focus must never move the page behind the menu
      if (open) { returnTo = document.activeElement; window.setTimeout(function () { closer.focus({ preventScroll: true }); }, 60); }
      else (returnTo && returnTo.focus ? returnTo : opener).focus({ preventScroll: true });
    }
    opener.addEventListener('click', function () { set(true); });
    closer.addEventListener('click', function () { set(false); });
    nav.addEventListener('click', function (e) { if (e.target.closest('a[href]:not([href="#"])')) set(false); });
    document.addEventListener('keydown', function (e) {
      if (!isOpen()) return;
      if (e.key === 'Escape') { e.preventDefault(); set(false); return; }
      if (e.key !== 'Tab') return;
      var f = $$('a[href], button, summary', nav).filter(function (x) { return x.offsetParent !== null; });
      if (!f.length) return;
      if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
      else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
    });
    // accordion: one group open at a time; the opening and closing groups animate their height together
    // (design: 420 ms open / 340 ms close, cubic-bezier(.32,.72,0,1)); the group holding the current page starts open
    var EASE = 'cubic-bezier(.32,.72,0,1)';
    var current = groups.filter(function (g) { return $('.is-current', g); })[0];
    if (current) current.open = true;
    function headH(g) { return $('summary', g).offsetHeight + (g.offsetHeight - g.clientHeight); }
    function done(g, a, closing) {
      return function () { if (g.__anim !== a) return; g.__anim = null; if (closing) g.open = false; g.classList.remove('is-animating', 'is-closing'); };
    }
    function openGroup(g) {
      if (g.__anim) g.__anim.cancel();
      g.open = true;
      var full = g.offsetHeight, list = $('ul', g);
      g.classList.add('is-animating');
      var a = g.__anim = g.animate({ height: [headH(g) + 'px', full + 'px'] }, { duration: 420, easing: EASE });
      if (list) list.animate([{ opacity: 0, transform: 'translateY(-6px)' }, { opacity: 1, transform: 'none' }], { duration: 420, delay: 60, easing: 'ease-out', fill: 'backwards' });
      a.onfinish = a.oncancel = done(g, a, false);
    }
    function closeGroup(g) {
      if (g.__anim) g.__anim.cancel();
      var list = $('ul', g);
      g.classList.add('is-animating', 'is-closing');
      var a = g.__anim = g.animate({ height: [g.offsetHeight + 'px', headH(g) + 'px'] }, { duration: 340, easing: EASE });
      if (list) list.animate({ opacity: [1, 0] }, { duration: 200, easing: 'ease-in', fill: 'forwards' });
      a.onfinish = a.oncancel = done(g, a, true);
    }
    groups.forEach(function (g) {
      var sum = $('summary', g);
      if (reduce || !g.animate) { // native toggle, still one at a time
        g.addEventListener('toggle', function () { if (g.open) groups.forEach(function (o) { if (o !== g) o.open = false; }); });
        return;
      }
      sum.addEventListener('click', function (e) {
        e.preventDefault();
        if (g.open && !g.classList.contains('is-closing')) { closeGroup(g); return; }
        groups.forEach(function (o) { if (o !== g && o.open && !o.classList.contains('is-closing')) closeGroup(o); });
        openGroup(g);
      });
    });
    var wide = window.matchMedia('(min-width: 1181px)');
    var closeOnWide = function () { if (wide.matches) set(false); };
    if (wide.addEventListener) wide.addEventListener('change', closeOnWide);
  }

  /* ---------- newsletter (no Webflow form; endpoint from data-endpoint or config) ---------- */
  function newsletter(form) {
    var input = $('input[type="email"]', form), status = $('[role="status"]', form), submit = $('[type="submit"]', form);
    if (!input || !status) return;
    var MSG = Object.assign({
      invalid: 'Please enter a valid email address.',
      sending: 'Sending…',
      success: 'Thank you. You are now subscribed.',
      error: 'Something went wrong. Please try again.',
      unavailable: 'Sign-up is not open yet. Please try again soon.'
    }, CFG.newsletterMessages || {});
    function state(name, msg) {
      form.classList.remove('is-loading', 'is-success', 'is-error');
      if (name) form.classList.add('is-' + name);
      if (submit) submit.disabled = name === 'loading';
      status.textContent = msg || '';
    }
    input.addEventListener('input', function () {
      if (input.getAttribute('aria-invalid') === 'true' && input.validity.valid) { input.removeAttribute('aria-invalid'); state(null, ''); }
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      input.value = input.value.trim();
      if (!input.value || !input.validity.valid) { input.setAttribute('aria-invalid', 'true'); state('error', MSG.invalid); input.focus(); return; }
      input.removeAttribute('aria-invalid');
      var endpoint = form.getAttribute('data-endpoint') || CFG.newsletterEndpoint || '';
      if (!endpoint) { state('error', MSG.unavailable); return; }
      var body = CFG.newsletterFormat === 'plain' ? { email: input.value } : { data: { email: input.value } };
      state('loading', MSG.sending);
      fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(body) })
        .then(function (r) { if (!r.ok) throw new Error(String(r.status)); state('success', MSG.success); form.reset(); })
        .catch(function () { state('error', MSG.error); });
    });
  }

  /* ---------- line reveals (SplitText masks) ---------- */
  // Home language: y 120% (100% + the mask's bottom padding, so no letter tips show before the reveal), 1 s, from "top 75%"; inner pages: y 135%, 1.1 s, from "top 90%", lines in view play on load
  var PROFILE = $('[data-anim="hero"]') ? { y: 120, d: 1, start: 'top 75%', early: false } : { y: 135, d: 1.1, start: 'top 90%', early: true };
  function splitLines(el, from) {
    var st = { lines: [], played: false };
    if (el.querySelector('a')) { // nested links would be cut into one link per line: reveal the block instead
      st.lines = [el]; gsap.set(el, { yPercent: 0, y: 24, opacity: 0 });
      st.play = function (delay) { if (st.played) return; st.played = true; gsap.to(el, { y: 0, opacity: 1, duration: PROFILE.d, delay: delay || 0, ease: 'power3.out' }); };
      return st;
    }
    SplitText.create(el, {
      type: 'lines', mask: 'lines', autoSplit: true, aria: 'none',
      onSplit: function (self) {
        (self.masks || []).forEach(function (m) { m.classList.add('line-mask'); });
        st.lines = self.lines; gsap.set(st.lines, { yPercent: from });
        if (st.played) run(); // split again (width or font change): carry on from the same moment, do not skip the reveal
      }
    });
    function run() {
      var t = gsap.ticker.time - st.start; // seconds since the reveal began, below 0 while it still waits
      if (st.tween) st.tween.kill();
      st.tween = gsap.to(st.lines, { yPercent: 0, duration: PROFILE.d, stagger: 0.1, delay: Math.max(0, -t), ease: 'power3.out' });
      if (t > 0) st.tween.time(Math.min(t, st.tween.duration()));
    }
    st.play = function (delay) {
      if (st.played) return; st.played = true;
      st.start = gsap.ticker.time + (delay || 0); run();
    };
    return st;
  }
  function lines(els) {
    var k = 0;
    els.forEach(function (el) {
      var st = splitLines(el, PROFILE.y);
      if (PROFILE.early && el.getBoundingClientRect().top < window.innerHeight * 0.92) { st.play(0.15 + (k++) * 0.08); return; }
      ScrollTrigger.create({ trigger: el, start: PROFILE.start, once: true, onEnter: function () { st.play(0); } });
    });
  }
  function linesLoad(els) {
    // Home hero = artifact exactly (user): y 100%, mask .1em/.24em, so letter tips may show below the line before it plays
    els.forEach(function (el, k) { splitLines(el, PROFILE.early ? PROFILE.y : 100).play(PROFILE.early ? 0.15 + k * 0.08 : 0.3 + k * 0.12); });
  }

  /* ---------- hero: slideshow (6 s, 1.6 s crossfade, 7.8 s zoom) + media trails the scroll ---------- */
  function hero(sec) {
    var slides = $$('.hero__slide', sec), media = $('.hero__media', sec), i = 0, timer = null;
    if (reduce) return;
    if (slides.length) slides[0].classList.add('is-run');
    // inactive slides stay display:none (their lazy images are not fetched) until the page has loaded
    function prime() { slides.forEach(function (s) { s.classList.add('is-ready'); }); }
    if (document.readyState === 'complete') prime(); else window.addEventListener('load', prime);
    var waiting = -1;
    function show(n) {
      var s = slides[n], im = $('img', s);
      s.classList.add('is-ready');
      // never fade to a photo that is still loading (slow networks): wait for it, the current slide stays meanwhile
      if (im && !(im.complete && im.naturalWidth)) {
        if (waiting !== n) { waiting = n; im.addEventListener('load', function () { waiting = -1; show(n); }, { once: true }); }
        return;
      }
      var prev = slides[i]; i = n;
      s.classList.remove('is-run'); void s.offsetWidth; s.classList.add('is-run', 'is-active');
      if (prev && prev !== s) { prev.classList.remove('is-active'); window.setTimeout(function () { if (!prev.classList.contains('is-active')) prev.classList.remove('is-run'); }, 1900); }
    }
    function play() { window.clearInterval(timer); if (slides.length > 1) timer = window.setInterval(function () { show((i + 1) % slides.length); }, 6000); }
    document.addEventListener('visibilitychange', function () { if (document.hidden) window.clearInterval(timer); else play(); });
    play();
    if (hasGsap && media) gsap.to(media, { yPercent: 12, ease: 'none', scrollTrigger: { trigger: sec, start: 'top top', end: 'bottom top', scrub: true } });
  }

  /* ---------- counters: 1.8 s ease-out-cubic when 60 % visible ---------- */
  function counter(el) {
    if (reduce || !('IntersectionObserver' in window)) return;
    var to = parseFloat(el.textContent.replace(/[^\d.]/g, ''));
    if (!to) return;
    if (el.getBoundingClientRect().top > window.innerHeight) el.textContent = '0';
    var io = new IntersectionObserver(function (entries) {
      if (!entries[0].isIntersecting) return;
      io.disconnect();
      var t0 = performance.now();
      (function tick(t) {
        var p = Math.min(1, (t - t0) / 1800);
        el.textContent = String(Math.round(to * (1 - Math.pow(1 - p, 3))));
        if (p < 1) window.requestAnimationFrame(tick);
      })(t0);
    }, { threshold: 0.6 });
    io.observe(el);
  }

  /* ---------- scroll-linked image motion ---------- */
  function parallax(el) {
    var amt = +(el.getAttribute('data-anim-amount') || 8) * (window.innerWidth < 760 ? 1.5 : 1);
    gsap.fromTo(el, { yPercent: -amt }, { yPercent: amt, ease: 'none', scrollTrigger: { trigger: el.parentElement, start: 'top bottom', end: 'bottom top', scrub: true } });
  }
  function drift(el) { // photo in a sticky frame drifts with its section
    var amt = +(el.getAttribute('data-anim-amount') || 5) * (window.innerWidth < 760 ? 1.7 : 1);
    var box = el.closest('section') || el.parentElement;
    gsap.fromTo(el, { yPercent: amt }, { yPercent: -amt, ease: 'none', scrollTrigger: { trigger: box, start: 'top bottom', end: 'bottom top', scrub: true } });
  }
  function imgReveal(el) {
    gsap.fromTo(el, { clipPath: 'inset(100% 0% 0% 0%)' }, { clipPath: 'inset(0% 0% 0% 0%)', duration: 1.4, ease: 'expo.out', scrollTrigger: { trigger: el, start: 'top 88%', once: true } });
  }
  function stagger(list) {
    gsap.from(list.children, { yPercent: 18, clipPath: 'inset(0% 0% 100% 0%)', duration: 1.2, stagger: 0.12, ease: 'expo.out', scrollTrigger: { trigger: list, start: 'top 85%', once: true } });
  }
  function rule(el) {
    gsap.fromTo(el, { scaleX: 0 }, { scaleX: 1, duration: 1.6, ease: 'expo.inOut', scrollTrigger: { trigger: el, start: 'top 88%' } });
  }
  function storyProgress(bar) {
    var story = bar.closest('[data-anim="story"]') || bar.parentElement;
    gsap.fromTo(bar, { scaleY: 0 }, { scaleY: 1, ease: 'none', scrollTrigger: { trigger: story, start: 'top 30%', end: 'bottom 70%', scrub: true } });
  }

  /* ---------- 3D: progressive enhancement ----------
     Static poster first (LCP-safe). The three.js bundle loads only after the load event, after the first
     user interaction and when the section is near. Never for reduced motion, Save-Data or low-memory devices.
     ?3d=1 forces it (for the "with 3D" Lighthouse run), ?3d=0 turns it off. */
  var three = { bundle: null };
  function threeFlag() { try { return new URLSearchParams(location.search).get('3d'); } catch (e) { return null; } }
  function can3D() {
    var flag = threeFlag();
    if (flag === '1') return true;
    if (flag === '0' || reduce || !window.IntersectionObserver || !window.WebGLRenderingContext) return false;
    var c = navigator.connection;
    if (c && c.saveData) return false;
    if (navigator.deviceMemory && navigator.deviceMemory <= (CFG.lowMemoryGB || 4)) return false;
    return true;
  }
  function threeOptions() {
    var lite = window.matchMedia('(max-width: 991px)').matches || (navigator.hardwareConcurrency || 8) <= 4;
    return { lite: lite, maxDpr: lite ? 1.5 : 2 };
  }
  /* adds is-live after two frames, so the 3D canvas has drawn before it fades in over the poster */
  function goLive(el) {
    window.requestAnimationFrame(function () { window.requestAnimationFrame(function () { el.classList.add('is-live'); }); });
  }
  function assetUrl(path) { return (CFG.assetBase || '/') + path; }
  function loadBundle() {
    if (three.bundle) return three.bundle;
    three.bundle = new Promise(function (resolve, reject) {
      if (window.mountHelix || window.mountSite) { resolve(); return; }
      var s = document.createElement('script'), sri = (CFG.sri || {})['assets/3d/bundle.js'];
      s.src = assetUrl('assets/3d/bundle.js'); s.async = true; s.crossOrigin = 'anonymous';
      if (sri) s.integrity = sri;
      s.onload = function () { resolve(); }; s.onerror = reject;
      document.head.appendChild(s);
    });
    return three.bundle;
  }
  var pageReady = new Promise(function (resolve) {
    function loaded() {
      if (threeFlag() === '1') { resolve(); return; }
      var evs = ['pointerdown', 'keydown', 'wheel', 'touchstart', 'scroll'];
      function go() { evs.forEach(function (n) { window.removeEventListener(n, go, true); }); resolve(); }
      evs.forEach(function (n) { window.addEventListener(n, go, { capture: true, passive: true }); });
    }
    if (document.readyState === 'complete') loaded(); else window.addEventListener('load', loaded);
  });
  function when3D(target, margin, mount) {
    if (!can3D()) return;
    pageReady.then(function () {
      var io = new IntersectionObserver(function (entries) {
        if (!entries.some(function (e) { return e.isIntersecting; })) return;
        io.disconnect();
        loadBundle().then(mount).catch(function () {});
      }, { rootMargin: margin });
      io.observe(target);
    });
  }

  /* ---------- The Innovation Oasis Method: pinned helix (all sizes), one layer per step ---------- */
  function method(sec) {
    var steps = anims('method-step', sec), n = steps.length;
    var host = $('[data-anim="helix"]', sec);
    // the pinned layout is on from first paint (html.is-pin-ready, set in the head) so nothing shifts after load;
    // drop it when the pin cannot run
    if (!n || reduce || !hasGsap) { root.classList.remove('is-pin-ready'); return; }
    var FACTOR = n + 1, WIN = 0.32, cur = -2, armed = false, gl = null, scroll = 0, enter = 0;
    var bgs = steps.map(function (s) { return $('.method__bg', s); });
    var ease = function (t) { return t * t * (3 - 2 * t); };

    function scale() {
      var w = sec.clientWidth, h = screenH(), hs = clamp(Math.min(w / 1440, h / 931), 0.5, 1.35), hy = 0;
      if (w >= 768) { var top = 104, titleH = 23, inkTop = h / 2 - 160 * hs, ink = 362 * hs, free = top + titleH + 20; hy = free + (h - free - ink) / 2 - inkTop; }
      sec.style.setProperty('--method-len', Math.round(FACTOR * window.innerHeight) + 'px');
      sec.style.setProperty('--hs', hs.toFixed(3));
      sec.style.setProperty('--hy', Math.round(hy) + 'px');
    }
    function cardIn(step) {
      var card = $('.method-card', step);
      if (!armed || !card || !card.animate) return;
      card.animate([{ opacity: 0, translate: '0 40px' }, { opacity: 1, translate: '0 0' }], { duration: 550, easing: 'cubic-bezier(.33,1,.68,1)', fill: 'backwards' });
      var media = $('.method-card__media', card), img = $('.method-card__img', card);
      if (media) media.animate([{ clipPath: 'inset(0 0 100% 0)' }, { clipPath: 'inset(0 0 0% 0)' }], { duration: 600, delay: 50, easing: 'cubic-bezier(.65,0,.35,1)', fill: 'backwards' });
      if (img) img.animate([{ transform: 'scale(1.18)' }, { transform: 'scale(1)' }], { duration: 900, delay: 50, easing: 'cubic-bezier(.16,1,.3,1)', fill: 'backwards' });
      if (!SplitText) return;
      $$('.method-card__title, .method-card__text, .method-card__question, .method-card__outcome', card).forEach(function (el, k) {
        if (!el.__lines) SplitText.create(el, { type: 'lines', mask: 'lines', aria: 'none', onSplit: function (self) { el.__lines = self.lines; } });
        if (el.__lines) gsap.fromTo(el.__lines, { yPercent: 100 }, { yPercent: 0, duration: 0.5, stagger: 0.03, delay: 0.08 + k * 0.025, ease: 'power3.out', overwrite: true });
      });
    }
    function lay(p) {
      var m = n + 1, u = Math.min(m - 1e-6, p * m), slot = Math.floor(u), f = u - slot;
      var t = (slot < m - 1 && f > 1 - WIN) ? ease((f - (1 - WIN)) / WIN) : 0, ci = slot - 1, ni = t > 0 ? slot : -1;
      steps.forEach(function (st, k) {
        var shown = k === ci || k === ni;
        st.classList.toggle('is-shown', shown);
        st.classList.toggle('is-front', k === ni);
        if (k === ci) { gsap.set(st, { clipPath: 'inset(0% 0% 0% 0%)' }); gsap.set(bgs[k], { scale: 1.06 + t * 0.03 }); }
        else if (k === ni) { gsap.set(st, { clipPath: 'circle(' + (t * 74).toFixed(2) + '% at 50% 50%)' }); gsap.set(bgs[k], { scale: 1.12 - t * 0.06 }); }
      });
      var active = t >= 0.5 ? slot : slot - 1; // -1 = intro (helix only)
      if (active !== cur) {
        cur = active;
        steps.forEach(function (st, k) { st.classList.toggle('is-active', k === cur); });
        if (cur >= 0) cardIn(steps[cur]);
        if (gl && gl.highlight) gl.highlight(cur >= 0 ? cur + 1 : -1);
      }
    }
    function update() {
      var hl = FACTOR * window.innerHeight, hr = -sec.getBoundingClientRect().top;
      var p = clamp(hr / (hl + screenH()), 0, 1);
      enter = clamp(hr / (screenH() * 0.9), 0, 1); scroll = p;
      if (!armed && hr > screenH() * 0.05) armed = true;
      lay(p);
      if (gl) { gl.setScroll(scroll); gl.setEnter(enter); }
    }
    scale(); update();
    onScroll(update); onResize(function () { scale(); update(); });

    if (host) when3D(sec, '1200px', function () {
      if (!window.mountHelix) return;
      var sri = (CFG.sri || {})['assets/3d/helix.glb'];
      fetch(assetUrl('assets/3d/helix.glb'), sri ? { integrity: sri, mode: 'cors' } : { mode: 'cors' })
        .then(function (r) { if (!r.ok) throw new Error(r.status); return r.arrayBuffer(); })
        .then(function (data) {
          var o = threeOptions();
          gl = window.mountHelix({ host: host, data: data, lite: o.lite, maxDpr: o.maxDpr, onFail: function () { host.classList.remove('is-live'); gl = null; } });
          if (!gl) return;
          goLive(host);
          gl.setScroll(scroll); gl.setEnter(enter); if (gl.highlight) gl.highlight(cur >= 0 ? cur + 1 : -1);
        })
        .catch(function () {});
    });
  }

  /* ---------- pressure map: dots light up outward from the UAE; chips filter the pressures ---------- */
  function pressureMap(sec) {
    var fig = $('[data-anim="pressure-map-canvas"]', sec);
    var chips = anims('pressure-map-layer', sec);
    var legend = $('[data-anim="pressure-map-legend"]', sec);
    if (!fig || !window.fetch) return;
    var on = [1, 1, 1, 1], radius = -1, MAX = 460, dots = [], built = false;
    var poster = $('img', fig), label = poster ? poster.getAttribute('alt') : '';
    var legendBase = legend ? legend.textContent : '';

    function paint(force) {
      var count = on[0] + on[1] + on[2] + on[3];
      for (var i = 0; i < dots.length; i++) {
        var o = dots[i], lv = 0, h = -1;
        if (o.d <= radius && count) {
          var s = 0; for (var k = 0; k < 4; k++) if (on[k]) s += o.p[k];
          lv = Math.round(s / count); if (!lv && s) lv = 1;
        }
        if (lv) { var best = 0; for (var q = 0; q < 4; q++) if (on[q] && o.p[q] > best) { best = o.p[q]; h = q; } }
        if (lv !== o.lv || h !== o.h || force) {
          o.lv = lv; o.h = h; o.el.setAttribute('data-lv', lv);
          if (h < 0) o.el.removeAttribute('data-h'); else o.el.setAttribute('data-h', h);
        }
      }
      var one = count === 1 ? on.indexOf(1) : -1;
      sec.setAttribute('data-map-layer', one >= 0 ? String(one) : 'mix');
      if (legend) legend.textContent = count > 1 ? 'Lower to higher pressure · colour = strongest selected' : legendBase;
    }
    function progress() {
      if (!built) return;
      var r = sec.getBoundingClientRect(), vh = window.innerHeight;
      var p = reduce ? 1 : clamp((vh * 0.9 - r.top) / (vh * 0.7), 0, 1), want = Math.round(p * MAX);
      if (want !== radius) { radius = want; paint(false); }
    }
    function build(json) {
      var cx = json.uae[0], cy = json.uae[1], r = json.r, svg = '';
      json.dots.forEach(function (d, i) {
        svg += '<circle class="pm-dot" cx="' + d[0] + '" cy="' + d[1] + '" r="' + r + '"></circle>';
      });
      svg += '<circle class="pm-ring" cx="' + cx + '" cy="' + cy + '" r="7"></circle><circle class="pm-uae" cx="' + cx + '" cy="' + cy + '" r="2.9"></circle>';
      var el = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
      el.setAttribute('class', 'pressure-map__svg');
      el.setAttribute('viewBox', '0 0 ' + json.viewBox[0] + ' ' + json.viewBox[1]);
      el.setAttribute('role', 'img');
      el.setAttribute('aria-label', label);
      el.innerHTML = svg;
      fig.appendChild(el);
      var circles = el.querySelectorAll('.pm-dot');
      dots = json.dots.map(function (d, i) {
        var p = String(d[2]); while (p.length < 4) p = '0' + p;
        return { el: circles[i], d: Math.hypot(d[0] - cx, d[1] - cy), p: p.split('').map(Number), lv: -1, h: -2 };
      });
      fig.classList.add('is-live');
      built = true; radius = -1; progress();
    }
    chips.forEach(function (b) {
      b.addEventListener('click', function () {
        var k = +b.getAttribute('data-anim-layer');
        on[k] = on[k] ? 0 : 1;
        b.setAttribute('aria-pressed', on[k] ? 'true' : 'false');
        b.classList.toggle('is-active', !!on[k]);
        if (built) paint(true); else sec.setAttribute('data-map-layer', (on[0] + on[1] + on[2] + on[3]) === 1 ? String(on.indexOf(1)) : 'mix');
      });
    });
    var io = new IntersectionObserver(function (entries) {
      if (!entries[0].isIntersecting) return;
      io.disconnect();
      fetch(assetUrl(fig.getAttribute('data-anim-src'))).then(function (r) { return r.json(); }).then(build).catch(function () {});
    }, { rootMargin: '600px' });
    io.observe(sec);
    onScroll(progress);
  }

  /* ---------- The Site: places, photo sets, tabs; pinned on desktop, 3D model when allowed ---------- */
  function siteTour(sec) {
    var places = anims('site-place', sec), n = places.length;
    var left = $('.site-tour__left', sec), stage = $('[data-anim="site-model"]', sec);
    if (n < 2 || !left) return;
    var wide = window.matchMedia('(min-width: 992px)');
    var cur = -1, photos = [], k = 0, timer = null, model = null, prog = 0, pinned = false, len = 0, raf = 0;
    var under = -1, fadeTimer = null, near = false;
    sec.classList.add('is-enhanced');

    var tabs = make('div', 'site-tour__tabs');
    tabs.setAttribute('role', 'group'); tabs.setAttribute('aria-label', 'Places on the site');
    places.forEach(function (pl, i) {
      var name = pl.getAttribute('data-anim-label') || ('Place ' + (i + 1));
      var b = button('site-tour__tab', pad2(i + 1) + ' ' + name, '<span class="site-tour__tab-bar"><span class="site-tour__tab-fill"></span></span><span class="site-tour__tab-num">' + pad2(i + 1) + '</span>');
      b.title = name;
      b.addEventListener('click', function () { go(i); });
      tabs.appendChild(b);
    });
    tabs.addEventListener('keydown', function (e) {
      if (e.key !== 'ArrowRight' && e.key !== 'ArrowLeft') return;
      var j = (cur + (e.key === 'ArrowRight' ? 1 : -1) + n) % n; go(j); tabs.children[j].focus();
    });
    left.appendChild(tabs);

    var controls = make('div', 'site-tour__controls');
    var prev = button('site-tour__nav site-tour__nav--prev', 'Previous photo', ARROW_BACK);
    var next = button('site-tour__nav site-tour__nav--next', 'Next photo', ARROW);
    var thumbs = make('div', 'site-tour__thumbs');
    prev.addEventListener('click', function () { show(k - 1); });
    next.addEventListener('click', function () { show(k + 1); });
    controls.appendChild(prev); controls.appendChild(next); controls.appendChild(thumbs);

    function show(j) {
      var m = photos.length; if (!m) return;
      k = (j + m) % m;
      photos.forEach(function (im, i) { im.classList.toggle('is-active', i === k); });
      Array.prototype.forEach.call(thumbs.children, function (b, i) {
        b.setAttribute('aria-current', 'false');
        if (i === k) { void b.offsetWidth; b.setAttribute('aria-current', 'true'); }
      });
      window.clearTimeout(timer);
      if (m > 1 && !reduce) timer = window.setTimeout(function () { show(k + 1); }, 6000);
    }
    // photo change = crossfade: the last place whose photo is on screen stays underneath (media only) while the new
    // place's photo fades in over it, and the fade starts only once that photo is decoded, so no empty frame shows
    function ready(im, cb) {
      var done = false;
      function go() { if (done) return; done = true; if (im.decode) im.decode().then(cb, cb); else cb(); }
      if (im.complete && im.naturalWidth) { go(); return; }
      im.addEventListener('load', go, { once: true }); im.addEventListener('error', go, { once: true });
      window.setTimeout(go, 1500);
    }
    function preload(i) {
      // eager images load even while their place is hidden; lazy ones would wait until shown
      [i - 1, i, i + 1].forEach(function (j) {
        if (j < 0 || j >= n) return;
        $$('.site-place__photo', places[j]).forEach(function (im, m) { if (j === i || m === 0) im.loading = 'eager'; });
      });
    }
    function crossfade(was, i) {
      var pl = places[i];
      if (was >= 0 && !places[was].classList.contains('is-entering')) under = was; // a place still waiting for its photo never goes underneath
      if (under === i) under = -1;
      places.forEach(function (pl, j) { pl.classList.toggle('is-under', j === under); });
      window.clearTimeout(fadeTimer);
      if (reduce || was < 0 || under < 0) { pl.classList.remove('is-entering'); return; }
      pl.classList.add('is-entering');
      ready(photos[0] || pl, function () {
        if (cur !== i) return;
        window.requestAnimationFrame(function () {
          if (cur !== i) return;
          pl.classList.remove('is-entering');
          fadeTimer = window.setTimeout(function () {
            if (cur !== i) return;
            places.forEach(function (p) { p.classList.remove('is-under'); }); under = -1;
          }, 950);
        });
      });
    }
    function setPlace(i) {
      if (i === cur) return;
      var was = cur;
      cur = i;
      places.forEach(function (pl, j) { pl.classList.toggle('is-active', j === i); });
      Array.prototype.forEach.call(tabs.children, function (b, j) { b.setAttribute('aria-current', j === i ? 'true' : 'false'); });
      var media = $('.site-place__media', places[i]);
      photos = $$('.site-place__photo', media);
      if (near) preload(i);
      crossfade(was, i);
      thumbs.innerHTML = '';
      if (photos.length > 1) photos.forEach(function (im, j) {
        var b = button('site-tour__thumb', 'Photo ' + (j + 1), '<img src="' + im.getAttribute('src') + '" alt="" width="72" height="48" loading="lazy"><span class="site-tour__thumb-bar"><span class="site-tour__thumb-fill"></span></span>');
        b.addEventListener('click', function () { show(j); });
        thumbs.appendChild(b);
      });
      prev.hidden = next.hidden = photos.length < 2;
      media.appendChild(controls);
      show(0);
    }
    function fly(to) {
      if (!model) { prog = to; return; }
      window.cancelAnimationFrame(raf);
      var from = prog, t0 = performance.now(), d = reduce ? 1 : 1400;
      (function step(now) {
        var u = Math.min(1, (now - t0) / d), e = u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
        prog = from + (to - from) * e; model.setProgress(prog);
        if (u < 1) raf = window.requestAnimationFrame(step);
      })(t0);
    }
    function go(i) {
      if (pinned) scrollToY(sec.getBoundingClientRect().top + window.scrollY + (i / (n - 1)) * len + 2, 1.6);
      else { setPlace(i); fly(i / (n - 1)); }
    }
    function layout() {
      pinned = wide.matches && !reduce;
      sec.classList.toggle('is-pinned', pinned);
      len = pinned ? Math.round((n - 1) * 0.95 * window.innerHeight) : 0;
      sec.style.setProperty('--tour-len', (pinned ? len + Math.round(0.6 * window.innerHeight) : 0) + 'px');
      update();
    }
    function update() {
      if (!pinned) return;
      var p = clamp(-sec.getBoundingClientRect().top / len, 0, 1);
      prog = p; if (model) model.setProgress(p);
      setPlace(Math.round(p * (n - 1)));
    }
    setPlace(0);
    layout();
    onScroll(update); onResize(layout);
    // photos of the current and neighbouring places start loading once the page has loaded and the section is near
    function prime() {
      if (!('IntersectionObserver' in window)) { near = true; preload(cur); return; }
      var io = new IntersectionObserver(function (es) {
        if (!es.some(function (e) { return e.isIntersecting; })) return;
        io.disconnect(); near = true; preload(cur);
      }, { rootMargin: '100% 0px' });
      io.observe(sec);
    }
    if (document.readyState === 'complete') prime(); else window.addEventListener('load', prime);

    if (stage) when3D(sec, '600px', function () {
      if (!window.mountSite) return;
      var o = threeOptions(), tour = places.map(function (pl) { var t = $('.site-place__title', pl); return { key: pl.getAttribute('data-anim-key'), title: t ? t.textContent : '' }; });
      model = window.mountSite({
        stage: stage, tour: tour, lite: o.lite, maxDpr: o.maxDpr,
        onActive: function () {},
        onFail: function () { stage.classList.remove('is-live'); model = null; },
        onJump: function (i) { go(i); }
      });
      if (!model) return;
      goLive(stage);
      model.setProgress(prog); update();
    });
  }

  /* ---------- Our Journey: horizontal pinned timeline on wide screens, vertical list below ---------- */
  function journey(sec) {
    var steps = anims('milestone', sec), n = steps.length;
    var list = $('.journey__list', sec), line = $('[data-anim="journey-line"]', sec), head = $('.journey__head', sec), grid = $('.journey__grid', sec);
    if (n < 2 || !list || !hasGsap) return;
    var on = false, dist = 0, len = 0, cur = -1;
    sec.classList.add('is-enhanced');

    // head: year buttons + arrows
    var nav = make('div', 'journey__nav');
    var years = make('div', 'journey__years');
    years.setAttribute('role', 'group'); years.setAttribute('aria-label', 'Milestones');
    var yearBtns = steps.map(function (st, i) {
      var when = $('.milestone__when', st), b = button('journey__year', null, when ? when.textContent : String(i + 1));
      b.addEventListener('click', function () { goTo(i); });
      years.appendChild(b); return b;
    });
    var back = button('journey__arrow', 'Previous milestone', ARROW_BACK), fwd = button('journey__arrow', 'Next milestone', ARROW);
    back.addEventListener('click', function () { goTo(cur - 1); });
    fwd.addEventListener('click', function () { goTo(cur + 1); });
    nav.appendChild(years); nav.appendChild(back); nav.appendChild(fwd);
    head.appendChild(nav);

    // stage (decorative copy of the active milestone: tag, count, odometer, photo)
    var stage = make('div', 'journey__stage');
    stage.setAttribute('aria-hidden', 'true');
    var tag = make('p', 'journey__tag', '<span class="journey__tag-text">Milestone</span><span class="journey__count">01 / ' + pad2(n) + '</span>');
    var digits = '<span class="journey__strip">' + '0123456789'.split('').map(function (d) { return '<span>' + d + '</span>'; }).join('') + '</span>';
    var odo = make('p', 'journey__odo', '<span>2</span><span>0</span><span class="journey__digit">' + digits + '</span><span class="journey__digit">' + digits + '</span>');
    var frames = make('div', 'journey__frames');
    steps.forEach(function (st) {
      var img = $('.milestone__img', st), f = make('div', 'journey__frame');
      if (img) f.innerHTML = '<img src="' + img.getAttribute('src') + '" alt="" width="' + img.getAttribute('width') + '" height="' + img.getAttribute('height') + '" loading="lazy">';
      frames.appendChild(f);
    });
    stage.appendChild(tag); stage.appendChild(odo); stage.appendChild(frames);
    grid.insertBefore(stage, grid.firstChild);
    var tagText = $('.journey__tag-text', tag), count = $('.journey__count', tag), strips = $$('.journey__strip', odo), frameEls = Array.prototype.slice.call(frames.children);

    function set(c) {
      if (c === cur) return; cur = c;
      steps.forEach(function (s, i) { s.classList.toggle('is-active', i === c); });
      frameEls.forEach(function (f, i) { f.classList.toggle('is-active', i === c); f.classList.toggle('is-past', i < c); });
      var y = steps[c].getAttribute('data-anim-year') || '';
      if (y.length === 4) {
        gsap.to(strips[0], { y: -(+y[2]) + 'em', duration: reduce ? 0 : 1.2, ease: 'expo.out', overwrite: true });
        gsap.to(strips[1], { y: -(+y[3]) + 'em', duration: reduce ? 0 : 1.2, ease: 'expo.out', overwrite: true });
      }
      tagText.textContent = steps[c].getAttribute('data-anim-tag') || 'Milestone';
      count.textContent = pad2(c + 1) + ' / ' + pad2(n);
      yearBtns.forEach(function (b, i) { b.setAttribute('aria-current', i === c ? 'true' : 'false'); });
      back.disabled = c === 0; fwd.disabled = c === n - 1;
    }
    function layout() {
      on = !reduce && window.innerWidth >= 992 && window.innerHeight >= 600;
      sec.classList.toggle('is-pinned', on);
      gsap.set(list, { x: 0 });
      dist = on ? Math.max(0, steps[n - 1].offsetLeft - steps[0].offsetLeft) : 0;
      len = Math.round(dist * 1.1);
      sec.style.setProperty('--journey-len', len + 'px');
      cur = -1; update();
    }
    function update() {
      var c = 0;
      if (on && len) {
        var p = clamp(-sec.getBoundingClientRect().top / len, 0, 1);
        gsap.set(list, { x: -p * dist });
        if (line) gsap.set(line, { scaleX: p, scaleY: 1 });
        c = Math.round(p * (n - 1));
      } else {
        var mark = window.innerHeight * 0.55;
        steps.forEach(function (s, i) { if (s.getBoundingClientRect().top < mark) c = i; });
        if (line) gsap.set(line, { scaleY: c / (n - 1), scaleX: 1 });
      }
      set(c);
    }
    function goTo(i) {
      i = clamp(i, 0, n - 1);
      var y = on ? sec.getBoundingClientRect().top + window.scrollY + (i / (n - 1)) * len + 2 : steps[i].getBoundingClientRect().top + window.scrollY - 140;
      scrollToY(y, 1.2);
    }
    steps.forEach(function (s, i) { s.addEventListener('click', function () { if (on) goTo(i); }); });
    layout();
    onScroll(update); onResize(layout);
  }

  /* ---------- Our Ecosystem stage: intro → "Every discovery is connected." → hub → 5 partner scenes on orbits.
     Port of the design's scene script onto the BEM markup. Reduced motion / no JS: the static intro screen. ---------- */
  function ecoStage(sec) {
    if (reduce) return;
    var NS = 'http://www.w3.org/2000/svg';
    var pin = $('.eco-stage__pin', sec), svg = $('.eco-stage__rings', sec), intro = $('.eco-stage__intro', sec), hint = $('.eco-stage__hint', sec);
    var say = $('.eco-stage__say', sec), hub = $('.eco-stage__hub', sec), header = $('.site-header'), crumbs = $('.eco-stage__crumbs', sec);
    var bgEl = $$('.eco-stage__bg', sec), paneEl = $$('.eco-pane', sec), cardEl = $$('.eco-card', sec), progEl = $$('.eco-progress__item', sec), prog = $('.eco-progress', sec);
    var chipEl = $$('.eco-chip', sec), orbits = $$('.eco-stage__orbit', sec);
    var nodeEl = orbits.map(function (o) { return $$('.eco-node', o); });
    var BASE = nodeEl.map(function (a) { return a.map(function (n) { return +n.getAttribute('data-eco-angle'); }); });
    var N = paneEl.length, FR = [.335, .5, .665, .83, 1], DUR = 5000, TR = 1100;
    var c01 = function (x) { return x < 0 ? 0 : x > 1 ? 1 : x; };
    var seg = function (p, a, b) { return c01((p - a) / (b - a)); };
    var lerp = function (a, b, t) { return a + (b - a) * t; };
    var eo = function (t) { return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; };
    var eout = function (t) { return 1 - Math.pow(1 - t, 3); };
    if (!svg) { // Webflow can drop an empty <svg>: make it here
      svg = document.createElementNS(NS, 'svg'); svg.setAttribute('class', 'eco-stage__rings'); svg.setAttribute('aria-hidden', 'true');
      pin.insertBefore(svg, $('.eco-stage__crumbs', sec));
    }
    sec.classList.add('is-scene');
    bgEl.forEach(function (b) { b.classList.remove('is-active'); });
    function svgEl(tag, attrs) { var e = document.createElementNS(NS, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); svg.appendChild(e); return e; }
    var ringEl = [0, 1, 2, 3, 4].map(function () { return svgEl('circle', { 'class': 'eco-ring', fill: 'none', stroke: '#fff' }); });
    var axis = svgEl('line', { stroke: '#fff', 'stroke-opacity': 0, 'stroke-dasharray': '2 6', 'stroke-linecap': 'round' });
    var dotEl = [0, 1, 2, 3, 4].map(function () { return svgEl('circle', { fill: '#fff' }); });
    var halo = svgEl('circle', { fill: 'none', stroke: '#3ca7d2' });
    var W = 0, H = 0, cx = 0, cy = 0, S = 0, R = [], mob = false, top0 = 0, vh = 1, hubK = 1;
    var scA = 0, scB = 0, scT = 0, scEl = 0, paused = false, lastT = 0, drift = 0, tgt = 0, cur = 0, mx = 0, my = 0, tmx = 0, tmy = 0, raf = 0;
    function size() {
      W = pin.clientWidth; H = pin.clientHeight; mob = W < 992;
      var hh = header ? header.offsetHeight : 108, av = H - hh - 32;
      S = mob ? Math.min(av * .52, W * .9) : Math.min(av / 1.1, W * .6);
      cx = W / 2; cy = mob ? hh + 24 + S / 2 + S * .05 : hh + 16 + av / 2;
      R = FR.map(function (f) { return f * S / 2; });
      svg.setAttribute('viewBox', '0 0 ' + W + ' ' + H);
      top0 = sec.getBoundingClientRect().top + window.scrollY; vh = window.innerHeight;
      var d = Math.max(W < 768 ? 48 : 52, Math.min(84, S * .098)) + 'px'; // phones: 48px, so a node on the first ring never covers the iO mark
      nodeEl.forEach(function (a) { a.forEach(function (n) { n.style.width = d; n.style.height = d; n.style.marginLeft = n.style.marginTop = 'calc(' + d + ' / -2)'; }); });
      chipEl.forEach(function (c) { c.__x = +c.getAttribute('data-eco-x') * W; c.__y = +c.getAttribute('data-eco-y') * H; });
      if (mob) chipsPhone();
      var mk = hub.firstElementChild, half = mk ? Math.sqrt(mk.offsetWidth * mk.offsetWidth + mk.offsetHeight * mk.offsetHeight) / 2 : 0;
      hubK = mob && half ? Math.max(.6, Math.min(1, (R[0] - parseFloat(d) / 2 - 6) / half)) : 1; // short phones: the iO mark shrinks to stay inside the first ring
      render(cur);
    }
    function gut() { return crumbs ? crumbs.offsetLeft : 20; }
    // phones and tablets: the chips sit in the free bands above and below the intro text (never on it), packed in rows, spread across the width
    function chipsPhone() {
      var g = gut(), avail = Math.min(W - 2 * g, 420), GX = 10, GY = 10, M = 10, ch = chipEl.length ? chipEl[0].offsetHeight : 32;
      var tTop = Infinity, tBot = -Infinity;
      [].forEach.call(intro.children, function (k) { if (k.offsetHeight) { tTop = Math.min(tTop, intro.offsetTop + k.offsetTop); tBot = Math.max(tBot, intro.offsetTop + k.offsetTop + k.offsetHeight); } });
      var zones = [
        { a: (crumbs ? crumbs.offsetTop + crumbs.offsetHeight : 0) + M, b: tTop - M, rows: [] },
        { a: tBot + M, b: (hint ? hint.offsetTop : H) - M, rows: [] }
      ];
      var rows = [];
      chipEl.slice().sort(function (x, y) { return y.offsetWidth - x.offsetWidth; }).forEach(function (c) { // first-fit decreasing
        var w = c.offsetWidth, r = rows.filter(function (r) { return r.w + GX + w <= avail; })[0];
        if (r) { r.c.push(c); r.w += GX + w; } else rows.push({ c: [c], w: w });
      });
      var cap = function (z) { return Math.max(0, Math.floor((z.b - z.a + GY) / (ch + GY))); };
      rows.forEach(function (r, i) { // alternate top / bottom, spill to the band with room
        var z = zones[i % 2], o = zones[(i + 1) % 2];
        (z.rows.length < cap(z) || o.rows.length >= cap(o) ? z : o).rows.push(r);
      });
      zones.forEach(function (z) {
        var n = z.rows.length; if (!n) return;
        var used = n * ch + (n - 1) * GY, slack = Math.max(0, z.b - z.a - used), stag = Math.max(0, Math.min(14, slack / (2 * n) - 4));
        var y0 = z.a + slack / 2 + ch / 2;
        z.rows.forEach(function (r, ri) {
          var free = avail - r.w + GX * (r.c.length - 1), gap = free / (r.c.length + 1), x = (W - avail) / 2 + gap;
          r.c.forEach(function (c, ci) {
            var w = c.offsetWidth; c.__x = x + w / 2; x += w + gap;
            c.__y = y0 + ri * (ch + GY) + (ci % 2 ? stag : -stag);
          });
        });
      });
    }
    function goScene(k, manual) {
      if (k === scB && scT === 0) { scEl = 0; return; }
      scA = scB; scB = k; scT = 0; scEl = 0;
      if (manual && tgt < .6) scrollToY(top0 + .66 * (sec.offsetHeight - vh), 1.2);
    }
    progEl.forEach(function (li, k) { $('.eco-progress__button', li).addEventListener('click', function (e) { e.preventDefault(); goScene(k, true); }); });
    nodeEl.forEach(function (a) { a.forEach(function (n) {
      n.addEventListener('mouseenter', function () { paused = true; }); n.addEventListener('mouseleave', function () { paused = false; });
    }); });
    pin.addEventListener('pointermove', function (e) { mx = (e.clientX / W - .5) * 2; my = (e.clientY / H - .5) * 2; });
    function render(P) {
      var p = Math.min(P / .56, 1) * .27, tm = performance.now() / 1000;
      var t1 = eo(seg(p, 0, .1)), kk = lerp(2.7, 1, eo(seg(p, 0, .22))), ringIn = eo(seg(p, .02, .2));
      intro.style.opacity = 1 - c01(t1 * 1.4); intro.style.transform = 'translate3d(0,' + (-70 * t1) + 'px,0)'; intro.style.pointerEvents = t1 > .6 ? 'none' : '';
      hint.style.opacity = 1 - seg(p, 0, .035);
      chipEl.forEach(function (c, k) {
        var amp = mob ? .35 : 1, fx = Math.sin(tm * .6 + k * 1.7) * 9 * amp, fy = Math.cos(tm * .5 + k * 2.3) * 12 * amp; // phones: small float, chips stay off the text
        var x = lerp(c.__x + fx + tmx * (8 + k * 3), cx, t1), y = lerp(c.__y + fy + tmy * (8 + k * 3), cy, t1);
        c.style.transform = 'translate3d(' + x + 'px,' + y + 'px,0) translate(-50%,-50%) scale(' + lerp(1, .35, t1) + ')';
        c.style.opacity = (1 - c01(t1 * 1.25)) * (mob ? .9 : 1);
      });
      var syIn = seg(p, .1, .13), syOut = seg(p, .17, .2);
      say.style.opacity = syIn * (1 - syOut); say.style.left = cx + 'px'; say.style.top = cy + 'px';
      say.style.transform = 'translate(-50%,-50%) translateY(' + ((1 - syIn) * 24 - syOut * 24) + 'px)';
      var hb = eout(seg(p, .19, .26)); hub.style.opacity = hb; hub.style.left = cx + 'px'; hub.style.top = cy + 'px';
      hub.style.transform = 'translate(-50%,-50%) scale(' + lerp(.6, 1, hb) * hubK + ')';
      var inSc = seg(P, .56, .62), act = 0, best = -1;
      var wts = paneEl.map(function (x, k) { var w = ((k === scA ? 1 - eo(scT) : 0) + (k === scB ? eo(scT) : 0)) * inSc; if (w > best) { best = w; act = k; } return w; });
      var shift = 'translate3d(' + (-tmx * 14) + 'px,' + (-tmy * 14) + 'px,0) ';
      bgEl[0].style.opacity = (1 - c01(Math.max.apply(null, wts) * 1.1)) * (.75 + .25 * (1 - t1));
      bgEl[0].style.transform = shift + 'scale(' + (1.05 + p * .12) + ')';
      paneEl.forEach(function (pn, k) {
        var w = wts[k], mv = scA !== scB;
        var q = ((mv && k === scA ? 1 - seg(scT, 0, .45) : 0) + (k === scB ? (mv ? seg(scT, .55, 1) : 1) : 0)) * inSc;
        if (bgEl[k + 1]) { bgEl[k + 1].style.opacity = w; bgEl[k + 1].style.transform = shift + 'scale(' + (1.06 + .03 * Math.sin(tm * .35 + k)) + ')'; }
        pn.style.opacity = q; pn.style.pointerEvents = q > .5 ? 'auto' : 'none'; pn.setAttribute('aria-hidden', q > .5 ? 'false' : 'true');
        $('.eco-pane__title', pn).style.transform = 'translateY(' + ((1 - q) * 105) + '%)';
        $('.eco-pane__text', pn).style.transform = 'translateY(' + ((1 - q) * 20) + 'px)';
        $('.eco-pane__count', pn).style.transform = 'translateY(' + ((1 - q) * -14) + 'px)';
        var cd = cardEl[k];
        if (cd) { cd.style.opacity = w > .02 ? 1 : 0; cd.style.clipPath = 'inset(' + ((1 - w) * 100) + '% 0 0 0)'; cd.style.zIndex = Math.round(w * 10);
          cd.firstElementChild.style.transform = 'scale(' + (1.25 - .25 * w + .04 * Math.sin(tm * .4)) + ')'; }
        var rot = 62 + drift + (1 - w) * (k === scA ? 40 : -40), rr = R[k] * kk * lerp(.55, 1, ringIn);
        (nodeEl[k] || []).forEach(function (n, m) {
          var a = (BASE[k][m] + rot) * Math.PI / 180;
          n.style.transform = 'translate3d(' + (cx + rr * Math.cos(a)) + 'px,' + (cy - rr * Math.sin(a)) + 'px,0) scale(' + lerp(.4, 1, w) + ')';
          n.style.opacity = w > .02 ? w : 0; n.style.zIndex = Math.round(w * 6); n.classList.toggle('is-on', w > .5);
        });
      });
      var show = c01(inSc);
      prog.style.opacity = show; prog.style.pointerEvents = show > .5 ? 'auto' : 'none';
      progEl.forEach(function (li, k) {
        li.classList.toggle('is-active', k === scB && show > .3);
        $('.eco-progress__fill', li).style.transform = 'scaleX(' + (k === scB ? c01(scEl / DUR) : 0) + ')';
      });
      ringEl.forEach(function (c, k) {
        var w = wts[k] || 0;
        c.setAttribute('cx', cx + (mob ? 0 : tmx * 6)); c.setAttribute('cy', cy + (mob ? 0 : tmy * 6)); c.setAttribute('r', R[k] * kk * lerp(.55, 1, ringIn));
        c.setAttribute('stroke-opacity', ringIn * (.2 + .22 * (1 - show)) + w * .75); c.setAttribute('stroke-width', 1 + w * .6);
      });
      var colR = mob ? 24 : Math.min(W * .27, 380);
      axis.setAttribute('x1', colR); axis.setAttribute('x2', cx - R[0] * kk); axis.setAttribute('y1', cy); axis.setAttribute('y2', cy); axis.setAttribute('stroke-opacity', .28 * show * (mob ? 0 : 1));
      dotEl.forEach(function (d, k) {
        var w = wts[k] || 0;
        d.setAttribute('cx', cx - R[k] * kk); d.setAttribute('cy', cy); d.setAttribute('r', (2.5 + 4 * w) * show);
        d.setAttribute('fill-opacity', (.5 + .5 * w) * show * (mob ? 0 : 1)); d.setAttribute('fill', w > .5 ? '#3ca7d2' : '#fff');
      });
      halo.setAttribute('cx', cx - R[act] * kk); halo.setAttribute('cy', cy); halo.setAttribute('r', (10 + 5 * Math.sin(tm * 2.4)) * show);
      halo.setAttribute('stroke-opacity', .5 * show * (mob ? 0 : 1) * best);
      if (header) { var y = window.scrollY; header.classList.toggle('is-overlay', y >= top0 - 4 && y <= top0 + sec.offsetHeight - vh + 4); }
    }
    function progress() { var max = sec.offsetHeight - vh; return max > 0 ? c01((window.scrollY - top0) / max) : 0; }
    function tick() {
      var now = performance.now(), dt = lastT ? Math.min(80, now - lastT) : 16; lastT = now; drift += dt * .006;
      if (scA !== scB) { scT += dt / TR; if (scT >= 1) { scA = scB; scT = 0; } }
      else if (cur > .62 && !paused) { scEl += dt; if (scEl >= DUR) goScene((scB + 1) % N); }
      else if (cur <= .56) scEl = 0;
      cur += (tgt - cur) * .12; if (Math.abs(tgt - cur) < .0004) cur = tgt;
      tmx += (mx - tmx) * .06; tmy += (my - tmy) * .06;
      render(cur); raf = window.requestAnimationFrame(tick);
    }
    onScroll(function () { tgt = progress(); });
    onResize(function () { size(); tgt = progress(); });
    size(); tgt = cur = progress();
    window.addEventListener('load', function () { size(); tgt = progress(); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) {
      if (es[0].isIntersecting && !raf) { lastT = 0; raf = window.requestAnimationFrame(tick); }
      else if (!es[0].isIntersecting) { window.cancelAnimationFrame(raf); raf = 0; if (header) header.classList.remove('is-overlay'); }
    }).observe(sec);
    else raf = window.requestAnimationFrame(tick);
  }

  /* ---------- team departments: one pane at a time (design: click, focus, or hover on wide screens) ---------- */
  function teamTabs(sec) {
    var deps = $$('.team-dep', sec), panes = $$('.team-pane', sec);
    var hov = window.matchMedia('(hover: hover) and (min-width: 992px)');
    function pick(i) {
      deps.forEach(function (d, j) {
        var on = i === j, b = $('.team-dep__button', d);
        d.classList.toggle('is-open', on); if (b) b.setAttribute('aria-expanded', on ? 'true' : 'false');
        if (panes[j]) panes[j].classList.toggle('is-open', on);
      });
    }
    deps.forEach(function (d, i) {
      var b = $('.team-dep__button', d); if (!b) return;
      b.addEventListener('click', function (e) { e.preventDefault(); pick(i); });
      b.addEventListener('keydown', function (e) { if (e.key === ' ') { e.preventDefault(); pick(i); } });
      b.addEventListener('focus', function () { pick(i); });
      d.addEventListener('mouseenter', function () { if (hov.matches) pick(i); });
    });
  }

  /* ---------- iO Academy hero: featured courses (7 s each); photo wipes in, copy rises through its masks ---------- */
  function academyHero(sec) {
    var frames = $$('.academy-hero__frame', sec), metas = $$('.academy-hero__meta', sec), slides = $$('.academy-slide', sec);
    var bar = $('.academy-hero__progress', sec), countNow = $('.academy-hero__current', sec), countAll = $('.academy-hero__total', sec), btns = $$('.academy-hero__button', sec);
    var inner = $('.academy-hero__inner', sec), dim = $('.academy-hero__dim', sec), n = slides.length, cur = 0, wanted = -1, running = [], timer = 0, clock = null;
    var E1 = 'cubic-bezier(.65,0,.35,1)', E2 = 'cubic-bezier(.22,.8,.2,1)', E3 = 'cubic-bezier(.64,0,.78,0)';
    if (!n) return;
    if (countAll) countAll.textContent = '/ ' + n;
    function img(i) { return $('img', frames[i]); }
    function mark() {
      [frames, metas, slides].forEach(function (set) { set.forEach(function (el, i) { el.classList.remove('is-in', 'is-out'); el.classList.toggle('is-active', i === cur); }); });
      if (countNow) countNow.textContent = cur + 1;
    }
    function play(el, frames, opt) { if (!el || !el.animate) return; var a = el.animate(frames, opt); running.push(a); return a; }
    function settle() { window.clearTimeout(timer); running.forEach(function (a) { a.cancel(); }); running = []; mark(); }
    function prime() { sec.classList.add('is-primed'); }
    function tick() {
      if (clock) { clock.onfinish = null; clock.cancel(); clock = null; }
      if (reduce || n < 2 || !bar || !bar.animate) return;
      clock = bar.animate([{ transform: 'scaleX(0)' }, { transform: 'scaleX(1)' }], { duration: 7000, easing: 'linear', fill: 'forwards' });
      clock.onfinish = function () { show(cur + 1); };
      hold();
    }
    function hold() { if (clock) { if (document.hidden || !onScreen) clock.pause(); else if (clock.playState === 'paused') clock.play(); } }
    function show(k) {
      k = (k + n) % n; if (k === cur) return;
      prime();
      var im = frames[k] && img(k); wanted = k;
      // never wipe to a photo that is still loading
      if (im && !(im.complete && im.naturalWidth)) {
        im.loading = 'eager';
        var next = function () { if (wanted === k) show(k); };
        im.addEventListener('load', next, { once: true }); return;
      }
      settle();
      var prev = cur; cur = k;
      if (reduce) { mark(); return; }
      if (countNow) countNow.textContent = cur + 1;
      frames[prev].classList.remove('is-active'); frames[prev].classList.add('is-out'); frames[k].classList.add('is-in');
      play(frames[k], [{ clipPath: 'inset(0 0 0 100%)' }, { clipPath: 'inset(0 0 0 0)' }], { duration: 1700, easing: E1 });
      play(im, [{ transform: 'scale(1.14)' }, { transform: 'scale(1)' }], { duration: 2600, easing: E2 });
      play(img(prev), [{ transform: 'translateX(0)' }, { transform: 'translateX(-5%)' }], { duration: 1700, easing: E1, fill: 'forwards' });
      var o = slides[prev], w = slides[k], T = '.academy-slide__title', L = '.academy-slide__link', B = '.academy-slide__eyebrow';
      play($(T, o), [{ transform: 'none' }, { transform: 'translateY(-110%)' }], { duration: 650, easing: E3, fill: 'forwards' });
      play($(L, o), [{ transform: 'none' }, { transform: 'translateY(-140%)' }], { duration: 550, easing: E3, fill: 'forwards' });
      play($(B, o), [{ opacity: 0 }, { opacity: 0 }], { duration: 700, fill: 'forwards' }); // same line, same place: it stands still
      w.classList.add('is-active');
      play($(T, w), [{ transform: 'translateY(110%)' }, { transform: 'none' }], { duration: 1300, delay: 560, easing: E2, fill: 'backwards' });
      play($(L, w), [{ transform: 'translateY(140%)' }, { transform: 'none' }], { duration: 1100, delay: 760, easing: E2, fill: 'backwards' });
      play(metas[prev], [{ opacity: 1 }, { opacity: 0 }], { duration: 350, fill: 'forwards' });
      metas[k].classList.add('is-active');
      play(metas[k], [{ opacity: 0, transform: 'translateY(6px)' }, { opacity: 1, transform: 'none' }], { duration: 700, delay: 350, easing: E2, fill: 'backwards' });
      window.setTimeout(function () { if (cur === k) { slides[prev].classList.remove('is-active'); metas[prev].classList.remove('is-active'); } }, 700);
      timer = window.setTimeout(settle, 2700);
      tick();
    }
    var onScreen = true;
    sec.classList.add('is-ready'); mark();
    if (document.readyState === 'complete') prime(); else window.addEventListener('load', prime);
    if (btns[0]) btns[0].addEventListener('click', function () { show(cur - 1); });
    if (btns[1]) btns[1].addEventListener('click', function () { show(cur + 1); });
    document.addEventListener('visibilitychange', hold);
    tick();
    var pinned = window.matchMedia('(min-width: 992px)');
    onScroll(function () {
      var h = sec.offsetHeight || 1, p = clamp(window.scrollY / h, 0, 1), was = onScreen;
      onScreen = p < 0.98; if (was !== onScreen) hold();
      if (reduce) return;
      var on = pinned.matches;
      inner.style.transform = on && p ? 'translateY(' + (-18 * p).toFixed(3) + '%)' : '';
      inner.style.opacity = on && p ? (1 - 0.8 * p).toFixed(3) : '';
      dim.style.opacity = on && p ? (0.75 * p).toFixed(3) : '';
    });
    // the hero stays under the library: keyboard focus inside it brings it back into view
    sec.addEventListener('focusin', function (e) { if (pinned.matches && window.scrollY > sec.offsetHeight * 0.3 && e.target.matches(':focus-visible')) scrollToY(0, 0.8); });
  }

  /* ---------- iO Academy library: row pattern per track, filters, track list with scroll-spy, cards rise in ---------- */
  function academyLibrary(sec) {
    var nav = $('.track-nav', sec), list = $('.course-list', sec), countEl = $('.academy-library__count', sec);
    var ind = $('.track-nav__indicator', sec), rail = $('.track-nav__list', sec);
    var state = { track: '', format: '', provider: '', q: '' }, spy = null, lock = 0;
    var text = function (sel, el) { var x = $(sel, el); return x ? x.textContent.trim() : ''; };
    var cards = $$('.course-card', list).map(function (el) {
      var b = $('.course-card__body', el);
      return { el: el, track: b.getAttribute('data-track') || '', provider: b.getAttribute('data-provider') || '', format: text('.course-meta__format', el), q: (text('.course-card__title', el) + ' ' + text('.course-card__excerpt', el)).toLowerCase() };
    });
    var links = $$('.track-nav__link', nav).map(function (el, i) { return { el: el, key: i ? (text('.track-nav__name', el) || ($('.track-nav__logo', el) || {}).alt || '').trim() : '', count: $('.track-nav__count', el) }; });
    var io = reduce || !('IntersectionObserver' in window) ? null : new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (!e.isIntersecting) return; io.unobserve(e.target); e.target.classList.add('is-shown'); e.target.classList.remove('is-waiting'); });
    }, { rootMargin: '0px 0px -9% 0px', threshold: 0.01 });

    // rows of 2, 3, 1 inside each track, never leaving a gap: 1 course = large card, 2 = halves
    function pattern(group) {
      var P = [2, 3, 1], i = 0, k = 0;
      while (i < group.length) {
        var s = P[k++ % 3], left = group.length - i; if (left < s) s = left === 1 ? 1 : 2;
        group.slice(i, i + s).forEach(function (c) { c.el.classList.toggle('is-feature', s === 1); c.el.classList.toggle('is-third', s === 3); });
        i += s;
      }
    }
    function apply(first) {
      var seen = [], groups = {};
      cards.forEach(function (c) {
        var on = (!state.track || c.track === state.track) && (!state.format || c.format === state.format) && (!state.provider || c.provider === state.provider) && (!state.q || c.q.indexOf(state.q) > -1);
        c.on = on; c.el.classList.toggle('is-hidden', !on);
        if (!on) return;
        if (!groups[c.track]) { groups[c.track] = []; seen.push(c.track); }
        groups[c.track].push(c);
      });
      seen.forEach(function (t) { pattern(groups[t]); });
      var total = cards.filter(function (c) { return c.on; }).length;
      if (countEl) countEl.textContent = total + (total === 1 ? ' course' : ' courses');
      sec.classList.toggle('is-empty', !total);
      links.forEach(function (l) { var m = l.key ? (groups[l.key] || []).length : total; if (l.count) l.count.textContent = m; l.el.classList.toggle('is-empty', !m); });
      if (io) cards.forEach(function (c) { if (!c.on) return; io.unobserve(c.el); c.el.classList.remove('is-shown'); c.el.classList.add('is-waiting'); io.observe(c.el); });
      if (!first) { if (hasGsap) ScrollTrigger.refresh(); follow(); }
    }

    /* track list */
    function setCurrent(key) {
      spy = key;
      links.forEach(function (l) {
        var on = l.key === key; l.el.classList.toggle('is-current', on);
        if (on) l.el.setAttribute('aria-current', 'true'); else l.el.removeAttribute('aria-current');
        if (!on) return;
        var a = l.el.getBoundingClientRect(), b = rail.getBoundingClientRect();
        if (ind) ind.style.transform = 'translateY(' + Math.round(a.top - b.top + (a.height - 18) / 2) + 'px)';
        if (rail.scrollWidth > rail.clientWidth) rail.scrollTo({ left: rail.scrollLeft + a.left - b.left - 24, behavior: reduce ? 'auto' : 'smooth' });
      });
    }
    function follow() {
      if (Date.now() < lock) return;
      var key = '', mid = window.innerHeight * 0.42, best = 1e9;
      if (list.getBoundingClientRect().top <= window.innerHeight * 0.5) cards.forEach(function (c) {
        if (!c.on) return;
        var r = c.el.getBoundingClientRect(), d = mid < r.top ? r.top - mid : mid > r.bottom ? mid - r.bottom : 0;
        if (d < best) { best = d; key = c.track; }
      });
      if (key !== spy) setCurrent(key);
    }
    links.forEach(function (l) {
      function go(e) {
        e.preventDefault();
        var hit = l.key ? cards.filter(function (c) { return c.on && c.track === l.key; })[0] : null;
        if (l.key && !hit) return;
        lock = Date.now() + 1900; setCurrent(l.key);
        scrollToY((hit ? hit.el : sec).getBoundingClientRect().top + window.scrollY - (hit ? 120 : 60), 1.5);
      }
      l.el.addEventListener('click', go);
      l.el.addEventListener('keydown', function (e) { if (e.key === ' ') go(e); });
    });

    /* filters: button + listbox (arrow keys, Home / End, Enter, Escape) */
    var selects = [];
    $$('.filter-select', sec).forEach(function (box, si) {
      var key = box.getAttribute('data-filter');
      selects.push(selectBox(box, si, selects, key === 'track' ? links.slice(1).map(function (l) { return l.key; }) : null, function (t) { state[key] = t; apply(); }));
    });
    document.addEventListener('click', function (e) { selects.forEach(function (s) { if (!s.box.contains(e.target)) s.open(false); }); });
    var input = $('.filter-search__input', sec), clear = $('.academy-library__empty .button', sec);
    if (input) input.addEventListener('input', function () { state.q = input.value.trim().toLowerCase(); apply(); });
    if (clear) clear.addEventListener('click', function (e) { e.preventDefault(); selects.forEach(function (s) { s.set(0, true); }); if (input) { input.value = ''; input.focus({ preventScroll: true }); } state.q = ''; apply(); });

    apply(true); setCurrent('');
    onScroll(follow); onResize(function () { setCurrent(spy || ''); });
  }

  /* custom select: button + listbox (arrow keys, Home / End, Enter, Escape). extra = options added after the first;
     onSet(text) gets '' for the first option. Used by the Academy library and the News filters. */
  function selectBox(box, si, all, extra, onSet) {
      var btn = $('.filter-select__button', box), ul = $('.filter-select__list', box), val = $('.filter-select__value', box), at = 0, sel = 0;
      var name = ul.getAttribute('aria-label') || '';
      if (extra) { $$('.filter-select__option', ul).slice(1).forEach(function (o) { o.remove(); }); extra.forEach(function (t) { var li = make('li', 'filter-select__option'); li.setAttribute('role', 'option'); li.setAttribute('aria-selected', 'false'); li.textContent = t; ul.appendChild(li); }); }
      var opts = $$('.filter-select__option', ul);
      ul.id = ul.id || 'filter-list-' + si; btn.setAttribute('aria-controls', ul.id);
      opts.forEach(function (o, i) { o.id = ul.id + '-' + i; });
      function mark(i) { at = clamp(i, 0, opts.length - 1); opts.forEach(function (o, k) { o.classList.toggle('is-marked', k === at); }); btn.setAttribute('aria-activedescendant', opts[at].id); if (opts[at].offsetTop + 44 > ul.scrollTop + ul.clientHeight || opts[at].offsetTop < ul.scrollTop) ul.scrollTop = opts[at].offsetTop - 6; }
      function open(on) {
        if (on) all.forEach(function (s) { if (s.box !== box) s.open(false); });
        box.classList.toggle('is-open', on); btn.setAttribute('aria-expanded', String(on));
        if (on) mark(sel); else btn.removeAttribute('aria-activedescendant');
      }
      function set(i, quiet) {
        sel = i; opts.forEach(function (o, k) { o.setAttribute('aria-selected', String(k === i)); });
        var t = opts[i].textContent.trim(); val.textContent = t; btn.setAttribute('aria-label', name + ': ' + t);
        if (!quiet) onSet(i ? t : '');
      }
      btn.setAttribute('role', 'combobox');
      btn.addEventListener('click', function (e) { e.preventDefault(); open(!box.classList.contains('is-open')); });
      btn.addEventListener('keydown', function (e) {
        var k = e.key, on = box.classList.contains('is-open');
        if (k === 'Escape' || k === 'Tab') { if (on) open(false); return; }
        if (k === 'ArrowDown' || k === 'ArrowUp') { e.preventDefault(); if (on) mark(at + (k === 'ArrowDown' ? 1 : -1)); else open(true); }
        else if (k === 'Enter' || k === ' ') { e.preventDefault(); if (on) { set(at); open(false); } else open(true); }
        else if (on && (k === 'Home' || k === 'End')) { e.preventDefault(); mark(k === 'Home' ? 0 : opts.length - 1); }
      });
      ul.addEventListener('mousedown', function (e) { e.preventDefault(); });
      ul.addEventListener('mousemove', function (e) { var i = opts.indexOf(e.target.closest('.filter-select__option')); if (i > -1 && i !== at) mark(i); });
      ul.addEventListener('click', function (e) { var i = opts.indexOf(e.target.closest('.filter-select__option')); if (i > -1) { set(i); open(false); btn.focus({ preventScroll: true }); } });
      return { box: box, open: open, set: set };
  }

  /* ---------- News list (/news): category chips, year, search, six at a time ---------- */
  var NEWS_STEP = 6, NEWS_RELATED = 6, MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  // Webflow prints CMS dates as "November 26, 2025"; the design shows "26 Nov 2025"
  function newsDates(root) {
    $$('[data-news-date], .news-meta__date, .news-tile__date', root).forEach(function (el) {
      var t = el.textContent.trim(), m = t.match(/^([A-Za-z]+) (\d{1,2}), (\d{4})$/);
      if (!m) return;
      var i = MONTHS.indexOf(m[1].slice(0, 3));
      if (i > -1) el.textContent = ('0' + m[2]).slice(-2) + ' ' + MONTHS[i] + ' ' + m[3];
    });
  }
  function news(main) {
    var sec = $('.news', main), list = $('.news-list', sec);
    if (!sec || !list) return;
    newsDates(sec);
    var text = function (sel, el) { var x = $(sel, el); return x ? x.textContent.trim() : ''; };
    var cards = $$('.news-card', list).map(function (el) {
      var date = text('.news-meta__date', el);
      return { el: el, cat: text('.news-meta__category', el), year: (date.match(/\d{4}/) || [''])[0], hay: (text('.news-card__title', el) + ' ' + text('.news-card__excerpt', el) + ' ' + text('.news-meta__category', el)).toLowerCase() };
    });
    var state = { cat: '', year: '', q: '' }, limit = NEWS_STEP;
    var chips = $$('.news-chip', sec), count = $('.news__count', sec), more = $('.news__load', sec), empty = $('.news__empty', sec), input = $('.filter-search__input', sec);
    chips.forEach(function (c) {
      var cat = c.getAttribute('data-category') || '', n = cat ? cards.filter(function (x) { return x.cat === cat; }).length : cards.length;
      var num = $('.news-chip__count', c); if (num) num.textContent = n; c.classList.toggle('is-empty', !n);
      c.addEventListener('click', function (e) { e.preventDefault(); state.cat = cat; limit = NEWS_STEP; chips.forEach(function (x) { var on = x === c; x.classList.toggle('is-active', on); x.setAttribute('aria-pressed', String(on)); }); apply(); });
      c.addEventListener('keydown', function (e) { if (e.key === ' ') { e.preventDefault(); c.click(); } });
    });
    chips.forEach(function (x, i) { x.classList.toggle('is-active', !i); x.setAttribute('aria-pressed', String(!i)); });
    var years = cards.map(function (c) { return c.year; }).filter(function (y, i, a) { return y && a.indexOf(y) === i; }).sort().reverse();
    var selects = [];
    $$('.filter-select', sec).forEach(function (box, si) { selects.push(selectBox(box, si, selects, years, function (t) { state.year = t; limit = NEWS_STEP; apply(); })); });
    document.addEventListener('click', function (e) { selects.forEach(function (s) { if (!s.box.contains(e.target)) s.open(false); }); });
    if (input) input.addEventListener('input', function () { state.q = input.value.trim().toLowerCase(); limit = NEWS_STEP; apply(); });
    var io = reduce || !('IntersectionObserver' in window) ? null : new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (!e.isIntersecting) return; io.unobserve(e.target); e.target.classList.add('is-shown'); e.target.classList.remove('is-waiting'); });
    }, { rootMargin: '0px 0px -8% 0px' });
    function apply(first, keep) {
      var hits = cards.filter(function (c) { return (!state.cat || c.cat === state.cat) && (!state.year || c.year === state.year) && (!state.q || c.hay.indexOf(state.q) > -1); });
      cards.forEach(function (c) {
        var i = hits.indexOf(c), on = i > -1 && i < limit, was = !c.el.classList.contains('is-hidden') && !first;
        c.el.classList.toggle('is-hidden', !on);
        if (on && io && !(keep && was)) { io.unobserve(c.el); c.el.classList.remove('is-shown'); c.el.classList.add('is-waiting'); io.observe(c.el); }
      });
      if (count) count.textContent = 'Showing ' + Math.min(limit, hits.length) + ' of ' + hits.length + ' release' + (hits.length === 1 ? '' : 's');
      if (more) more.classList.toggle('is-done', hits.length <= limit);
      if (empty) empty.classList.toggle('is-shown', !hits.length);
      if (!first && hasGsap) ScrollTrigger.refresh();
    }
    if (more) more.addEventListener('click', function (e) { e.preventDefault(); limit += NEWS_STEP; apply(false, true); });
    var clear = $('.news__clear', sec);
    if (clear) clear.addEventListener('click', function (e) { e.preventDefault(); state = { cat: '', year: '', q: '' }; limit = NEWS_STEP; selects.forEach(function (s) { s.set(0, true); }); if (input) input.value = ''; chips.forEach(function (x, i) { x.classList.toggle('is-active', !i); x.setAttribute('aria-pressed', String(!i)); }); apply(); });
    apply(true);
  }

  /* ---------- News release (/news/<slug>): previous / next (older / newer), six related (same category first), share links ---------- */
  function newsArticle(main) {
    var here = location.pathname.replace(/\/$/, '').split('/').pop(), list = $('.news-related', main);
    newsDates(main);
    var title = ($('.news-article__title', main) || {}).textContent || document.title;
    $$('.news-share__link', main).forEach(function (a) {
      var k = a.getAttribute('data-share'), u = encodeURIComponent(location.href), t = encodeURIComponent(title.trim());
      a.setAttribute('href', k === 'linkedin' ? 'https://www.linkedin.com/sharing/share-offsite/?url=' + u : k === 'x' ? 'https://x.com/intent/post?url=' + u + '&text=' + t : 'mailto:?subject=' + t + '&body=' + u);
      if (k === 'email') a.removeAttribute('target'); else { a.setAttribute('target', '_blank'); a.setAttribute('rel', 'noopener'); }
    });
    if (!list) return;
    var all = $$('.news-tile', list).map(function (el) {
      var a = $('a', el);
      return { el: el, slug: a.getAttribute('data-slug') || (a.getAttribute('href') || '').split('/').pop(), title: ($('.news-tile__title', el) || {}).textContent.trim(), cat: ($('.news-tile__tag', el) || {}).textContent.trim() };
    });
    var at = all.map(function (c) { return c.slug; }).indexOf(here), cur = all[at];
    $$('.training-pager__link', main).forEach(function (a, i) {
      var c = at < 0 ? null : all[at + (i ? -1 : 1)];
      if (!c) { a.setAttribute('tabindex', '-1'); a.setAttribute('aria-hidden', 'true'); return; }
      a.setAttribute('href', '/news/' + c.slug); $('.training-pager__title', a).textContent = c.title; a.classList.add('is-ready');
    });
    var rest = all.filter(function (c) { return c !== cur; }), same = function (c) { return !!cur && c.cat === cur.cat; };
    rest.filter(same).concat(rest.filter(function (c) { return !same(c); })).slice(0, NEWS_RELATED).forEach(function (c, i) {
      c.el.classList.add('is-third'); list.appendChild(c.el);
      if (hasGsap && !reduce) gsap.from(c.el, { y: 28, opacity: 0, duration: 1.2, delay: (i % 3) * 0.08, ease: EASE_OUT, clearProps: 'transform,opacity', scrollTrigger: { trigger: list, start: 'top 91%', once: true } });
    });
  }

  /* CMS cards: until "Current Course" is set on a link in the Designer, build its URL from the item's slug */
  function courseLinks() {
    $$('a[data-slug]').forEach(function (a) { var s = a.getAttribute('data-slug'); if (s && (a.getAttribute('href') || '').split('/').pop() !== s) a.setAttribute('href', (a.getAttribute('data-base') || '/courses/') + s); });
  }

  /* ---------- course detail (/courses/<slug>) ---------- */
  // words rise out of a mask one after another (h1 on load, section titles when they enter)
  var EASE_OUT = 'power3.out';
  function words(el, onLoad) {
    var tw = null, played = false;
    SplitText.create(el, { type: 'words', mask: 'words', aria: 'none', onSplit: function (self) { (self.masks || []).forEach(function (m) { m.classList.add('word-mask'); }); gsap.set(self.words, { yPercent: 118 }); tw = self.words; } });
    function play() { if (played) return; played = true; gsap.to(tw, { yPercent: 0, duration: 1.15, stagger: 0.034, ease: EASE_OUT }); }
    if (onLoad) play(); else ScrollTrigger.create({ trigger: el, start: 'top 91%', once: true, onEnter: play });
  }
  function rise(el) {
    gsap.fromTo(el, { y: 28 }, { y: 0, duration: 1.2, ease: EASE_OUT, clearProps: 'transform', scrollTrigger: { trigger: el, start: 'top 91%', once: true } });
  }
  // rich text "h3 question + answer" -> accordion; without JS the questions and answers are simply listed
  function faq(box) {
    $$('h3', box).forEach(function (h, i) {
      var panel = make('div', 'faq-panel'), inner = make('div', 'faq-panel__inner'), n = h.nextElementSibling, next;
      while (n && n.tagName !== 'H3') { next = n.nextElementSibling; inner.appendChild(n); n = next; }
      panel.id = 'faq-' + i; panel.appendChild(inner); h.parentNode.insertBefore(panel, h.nextSibling);
      var b = button('faq-button', '', '<span></span><svg class="faq-button__icon" width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M8 2.5v11M2.5 8h11" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>');
      b.firstChild.textContent = h.textContent.trim(); h.textContent = ''; h.appendChild(b);
      b.setAttribute('aria-expanded', 'false'); b.setAttribute('aria-controls', panel.id);
      b.addEventListener('click', function () { var on = b.getAttribute('aria-expanded') !== 'true'; b.setAttribute('aria-expanded', String(on)); panel.classList.toggle('is-open', on); });
      panel.addEventListener('transitionend', function (e) { if (e.target === panel && hasGsap) ScrollTrigger.refresh(); });
    });
    box.classList.add('is-ready');
  }
  function training(main) {
    // the list holds every course in library order: previous / next, then three related cards (same track first)
    var here = location.pathname.replace(/\/$/, '').split('/').pop(), list = $('.training-related .course-list', main);
    var all = $$('.course-card', list).map(function (el) {
      return { el: el, slug: ($('a', el).getAttribute('href') || '').split('/').pop(), title: $('.course-card__title', el).textContent.trim(), track: $('.course-card__body', el).getAttribute('data-track') };
    });
    var at = all.map(function (c) { return c.slug; }).indexOf(here), cur = all[at];
    $$('.training-pager__link', main).forEach(function (a, i) {
      var c = at < 0 ? null : all[at + (i ? 1 : -1)];
      if (!c) { a.setAttribute('tabindex', '-1'); return; }
      a.setAttribute('href', '/courses/' + c.slug); $('.training-pager__title', a).textContent = c.title; a.classList.add('is-ready');
    });
    var rest = all.filter(function (c) { return c !== cur; }), same = function (c) { return !!cur && c.track === cur.track; };
    rest.filter(same).concat(rest.filter(function (c) { return !same(c); })).slice(0, 3).forEach(function (c, i) {
      c.el.classList.add('is-third'); if (i === 2) c.el.classList.add('is-last'); list.appendChild(c.el);
      if (hasGsap && !reduce) gsap.from(c.el, { y: 28, opacity: 0, duration: 1.2, delay: i * 0.08, ease: EASE_OUT, clearProps: 'transform,opacity', scrollTrigger: { trigger: list, start: 'top 91%', once: true } });
    });
    // request card: stays below the header; on a low screen its lower end stays in view instead
    var side = $('.training__side', main);
    function fit() { if (side) side.style.top = Math.min(96, window.innerHeight - side.offsetHeight - 20) + 'px'; }
    if (side && 'ResizeObserver' in window) new ResizeObserver(fit).observe(side); else fit();
    onResize(fit);
    $$('a[href="#request"]', main).forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault(); e.stopPropagation();
        scrollToY(side.getBoundingClientRect().top + window.scrollY - 96, 1.6);
        var f = $('.training-form__input', side); if (f) f.focus({ preventScroll: true });
      });
    });
  }
  // request form: no Webflow form; POST to data-endpoint or CFG.requestEndpoint (same formats as the newsletter)
  function requestForm(form) {
    var status = $('[role="status"]', form), submit = $('[type="submit"]', form), fields = $$('input, textarea', form);
    var MSG = Object.assign({
      invalid: 'Please complete the marked fields.', sending: 'Sending…',
      success: 'Thank you. The iO Academy team will reply with dates, fees and the next intake.',
      error: 'Something went wrong. Please try again.', unavailable: 'Requests are not open yet. Please try again soon.'
    }, CFG.requestMessages || {});
    function state(name, msg) { form.classList.remove('is-loading', 'is-success', 'is-error'); if (name) form.classList.add('is-' + name); submit.disabled = name === 'loading'; status.textContent = msg || ''; }
    fields.forEach(function (f) { f.addEventListener(f.type === 'checkbox' ? 'change' : 'input', function () { if (f.validity.valid && f.hasAttribute('aria-invalid')) { f.removeAttribute('aria-invalid'); if (!$('[aria-invalid]', form)) state(null, ''); } }); });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var data = { course: location.pathname.replace(/\/$/, '').split('/').pop() }, bad = [];
      fields.forEach(function (f) {
        if (f.type !== 'checkbox') f.value = f.value.trim();
        if (f.validity.valid) f.removeAttribute('aria-invalid'); else { f.setAttribute('aria-invalid', 'true'); bad.push(f); }
        data[f.name] = f.type === 'checkbox' ? f.checked : f.value;
      });
      if (bad.length) { state('error', MSG.invalid); bad[0].focus(); return; }
      var endpoint = form.getAttribute('data-endpoint') || CFG.requestEndpoint || '';
      if (!endpoint) { state('error', MSG.unavailable); return; }
      state('loading', MSG.sending);
      fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(CFG.newsletterFormat === 'plain' ? data : { data: data }) })
        .then(function (r) { if (!r.ok) throw new Error(String(r.status)); state('success', MSG.success); form.reset(); })
        .catch(function () { state('error', MSG.error); });
    });
  }

  /* ---------- Local Talent Development (design artifact ivp-local-talent.html) ---------- */
  var EXPO = 'expo.out';
  // a photo slides in the scroll direction and pushes the old one out the other way (gates, participant gains)
  function slidePhoto(imgs, from, to) {
    if (from === to) return;
    var dir = to > from ? 1 : -1, prev = imgs[from], im = imgs[to];
    imgs.forEach(function (x, i) { x.classList.toggle('is-active', i === to); });
    if (!hasGsap || reduce) { imgs.forEach(function (x) { x.style.clipPath = ''; }); return; }
    im.style.zIndex = String((+prev.style.zIndex || 1) + 1);
    gsap.killTweensOf([im, prev], 'clipPath,xPercent,scale');
    gsap.fromTo(im, { clipPath: dir > 0 ? 'inset(0% 0% 0% 100%)' : 'inset(0% 100% 0% 0%)', xPercent: 24 * dir, scale: 1.08 }, { clipPath: 'inset(0% 0% 0% 0%)', xPercent: 0, scale: 1, duration: 1.2, ease: EXPO });
    gsap.fromTo(prev, { xPercent: 0 }, { xPercent: -16 * dir, duration: 1.2, ease: EXPO, onComplete: function () { gsap.set(prev, { xPercent: 0 }); } });
  }
  // text swap: the old line slides up and out, the new one rises in
  function swapText(el, text) {
    if (el.textContent === text) return;
    if (!hasGsap || reduce) { el.textContent = text; return; }
    var inner = el.__in;
    if (!inner) { el.innerHTML = '<span style="display:block">' + el.innerHTML + '</span>'; inner = el.__in = el.firstChild; el.style.overflow = 'hidden'; el.style.paddingBottom = '.16em'; el.style.marginBottom = '-.16em'; }
    gsap.killTweensOf(inner);
    gsap.to(inner, { yPercent: -110, duration: 0.35, ease: 'power3.in', onComplete: function () { inner.textContent = text; gsap.fromTo(inner, { yPercent: 110 }, { yPercent: 0, duration: 0.6, ease: 'power3.out' }); } });
  }
  function talentHero(sec) {
    var img = $('.talent-hero__img', sec);
    if (!img || !hasGsap || reduce) return;
    gsap.fromTo(img, { scale: 1.18 }, { scale: 1, duration: 2.2, ease: EXPO });
    gsap.to(img, { yPercent: 12, ease: 'none', scrollTrigger: { trigger: sec, start: 'top top', end: 'bottom top', scrub: true } });
  }
  // words fade from grey to their own colour with the scroll
  function scrub(el) {
    var split = SplitText.create(el, { type: 'words', aria: 'none' }), words = split.words;
    words.forEach(function (w) { w.__c = getComputedStyle(w).color; });
    gsap.set(words, { color: el.getAttribute('data-anim-from') || '#c6c8c9' });
    gsap.timeline({ scrollTrigger: { trigger: el, start: 'top 82%', end: 'bottom 48%', scrub: 0.6 } })
      .to(words, { color: function (i, w) { return w.__c; }, stagger: 0.08, ease: 'none', duration: 0.4 });
  }
  // pathway: the rail fills with the scroll and each stage lights up when the fill reaches its dot; the photo follows the lit stage
  function talentPath(sec) {
    var gates = $$('.talent-gate', sec), rail = $('.talent-gates__rail', sec), fill = $('.talent-gates__fill', sec), list = $('.talent-gates', sec), side = $('.talent-path__side', sec);
    var imgs = $$('.talent-path__img', sec), now = 0, dotY = [];
    root.classList.add('is-talent-motion');
    if (!hasGsap || reduce) { gates.forEach(function (g) { g.classList.add('is-active'); }); return; }
    function measure() {
      dotY = gates.map(function (g) { var n = $('.talent-gate__dot', g); return g.offsetTop + n.offsetTop + n.offsetHeight / 2; });
      [rail, fill].forEach(function (el) { el.style.top = dotY[0] + 'px'; el.style.bottom = 'auto'; el.style.height = (dotY[dotY.length - 1] - dotY[0]) + 'px'; });
    }
    function light(p) {
      var tip = rail.offsetTop + p * rail.offsetHeight, k = 0;
      gates.forEach(function (g, i) { var on = p > 0.001 && tip >= dotY[i] - 1; g.classList.toggle('is-active', on); if (on) k = i; });
      if (k !== now) { slidePhoto(imgs, now, k); now = k; }
    }
    imgs.forEach(function (im, i) { gsap.set(im, { clipPath: i === 0 ? 'inset(0% 0% 0% 0%)' : 'inset(0% 0% 0% 100%)' }); });
    measure();
    gsap.to(fill, { scaleY: 1, ease: 'none', scrollTrigger: {
      trigger: sec, invalidateOnRefresh: true, scrub: true,
      start: function () { measure(); return 'top+=' + parseFloat(getComputedStyle(sec).paddingTop) + ' ' + (getComputedStyle(side).position === 'sticky' ? parseFloat(getComputedStyle(side).top) : window.innerHeight / 2) + 'px'; },
      endTrigger: list, end: function () { return 'top+=' + dotY[dotY.length - 1] + ' 50%'; },
      onRefresh: function (s) { light(s.progress); }, onUpdate: function (s) { light(s.progress); }
    } });
  }
  // placement areas: hover, click or arrow keys pick a tab; idle tabs advance every 5 s while on screen; one photo at a time, wiped in from below
  function talentAreas(sec) {
    var tabs = $$('.talent-tab', sec), stage = $('.talent-stage', sec), imgs = $$('.talent-stage__img', stage), title = $('.talent-stage__title', stage), text = $('.talent-stage__text', stage), chips = $('.talent-stage__chips', stage);
    var idx = 0, timer = 0, wipe = 0, inView = false, held = false, fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
    function drawChips(k) {
      chips.innerHTML = (tabs[k].getAttribute('data-anim-chips') || '').split('|').filter(Boolean).map(function (t) { return '<li class="talent-stage__chip">' + t.replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</li>'; }).join('');
      if (hasGsap && !reduce) gsap.from(chips.children, { y: 12, opacity: 0, duration: 0.6, stagger: 0.05, ease: 'power3.out', delay: 0.2 });
    }
    function pick(k, focus) {
      if (k === idx && !focus) return; idx = k;
      tabs.forEach(function (t, i) { t.setAttribute('aria-selected', i === k ? 'true' : 'false'); t.tabIndex = i === k ? 0 : -1; });
      imgs.forEach(function (x) { x.style.zIndex = x.classList.contains('is-active') ? 1 : 0; });
      var im = imgs[k]; im.classList.remove('is-active'); im.style.zIndex = 2; void im.offsetWidth; im.classList.add('is-active');
      window.clearTimeout(wipe); wipe = window.setTimeout(function () { imgs.forEach(function (x, i) { if (i !== k) x.classList.remove('is-active'); }); }, 1000);
      stage.setAttribute('aria-labelledby', tabs[k].id);
      swapText(title, $('.talent-tab__label', tabs[k]).textContent);
      var d = tabs[k].getAttribute('data-anim-text') || '';
      if (d) { text.style.display = ''; swapText(text, d); } else text.style.display = 'none';
      drawChips(k);
      if (focus) tabs[k].focus();
    }
    function stop() { window.clearTimeout(timer); }
    function run() { stop(); if (reduce || !inView || held) return; timer = window.setTimeout(function () { pick((idx + 1) % tabs.length); run(); }, 5000); }
    sec.addEventListener('mouseenter', function () { held = true; stop(); }); sec.addEventListener('mouseleave', function () { held = false; run(); });
    sec.addEventListener('focusin', function () { held = true; stop(); }); sec.addEventListener('focusout', function () { held = false; run(); });
    if ('IntersectionObserver' in window) new IntersectionObserver(function (es) { inView = es[0].isIntersecting; if (inView) run(); else stop(); }, { threshold: 0.35 }).observe(stage);
    tabs.forEach(function (t, k) {
      t.addEventListener('mouseenter', function () { if (fine) pick(k); });
      t.addEventListener('click', function (e) { e.preventDefault(); pick(k); });
      t.addEventListener('keydown', function (e) {
        var n = { ArrowDown: 1, ArrowRight: 1, ArrowUp: -1, ArrowLeft: -1 }[e.key];
        if (e.key === 'Home') n = -k; else if (e.key === 'End') n = tabs.length - 1 - k;
        if (n === undefined) return; e.preventDefault(); pick((k + n + tabs.length) % tabs.length, true);
      });
    });
  }
  // what participants gain: the item crossing 62 % of the screen is lit and its photo slides in
  function talentGain(sec) {
    var items = $$('.talent-gain__item', sec), imgs = $$('.talent-gain__img', sec), now = 0;
    if (!hasGsap || reduce) return;
    imgs.forEach(function (im, i) { gsap.set(im, { clipPath: i === 0 ? 'inset(0% 0% 0% 0%)' : 'inset(0% 0% 0% 100%)' }); });
    items.forEach(function (it, i) {
      ScrollTrigger.create({ trigger: it, start: 'top 62%', end: 'bottom 62%', onToggle: function (s) {
        if (!s.isActive || i === now) return;
        items.forEach(function (x, n) { x.classList.toggle('is-active', n === i); });
        slidePhoto(imgs, now, i); now = i;
      } });
    });
  }
  // research pathways: one row open at a time; a trunk from the node branches to each row (rounded corners), the open one in white
  function talentPaths(box) {
    var svg = $('.talent-paths__branch', box), node = $('.talent-paths__node', box), rows = $$('.talent-paths__row', box), NS = 'http://www.w3.org/2000/svg';
    function draw() {
      if (!svg || !box.offsetWidth || getComputedStyle(svg).display === 'none') return;
      var b = box.getBoundingClientRect(), n = node.getBoundingClientRect(), x0 = n.right - b.left, y0 = n.top + n.height / 2 - b.top;
      svg.setAttribute('viewBox', '0 0 ' + b.width + ' ' + b.height); svg.innerHTML = '';
      var R = 22, ys = [], x1 = 0, on = -1;
      rows.forEach(function (li, k) { var r = $('.talent-paths__toggle', li).getBoundingClientRect(); x1 = r.left - b.left - 14; ys.push(r.top + r.height / 2 - b.top); if (li.classList.contains('is-open')) on = k; });
      var xs = Math.max(x0 + 32, x1 - 56);
      function route(y1) {
        var dy = y1 - y0, sg = dy > 0 ? 1 : -1, r = Math.min(R, Math.abs(dy) / 2);
        if (Math.abs(dy) < 2) return 'M' + x0 + ' ' + y0 + 'H' + x1;
        return 'M' + x0 + ' ' + y0 + 'H' + (xs - r) + 'Q' + xs + ' ' + y0 + ' ' + xs + ' ' + (y0 + sg * r) + 'V' + (y1 - sg * r) + 'Q' + xs + ' ' + y1 + ' ' + (xs + r) + ' ' + y1 + 'H' + x1;
      }
      function add(tag, attrs) { var el = document.createElementNS(NS, tag); Object.keys(attrs).forEach(function (a) { el.setAttribute(a, attrs[a]); }); svg.appendChild(el); return el; }
      ys.forEach(function (y1) { add('path', { d: route(y1) }); });
      if (on > -1) add('path', { d: route(ys[on]), 'class': 'is-active' });
      ys.forEach(function (y1, k) { add('circle', { cx: x1, cy: y1, r: k === on ? 3.5 : 2.5 }); });
      add('circle', { cx: x0, cy: y0, r: 3.5 });
    }
    function follow() { var t0 = performance.now(); (function f() { draw(); if (performance.now() - t0 < 1300) window.requestAnimationFrame(f); })(); }
    rows.forEach(function (li) {
      var t = $('.talent-paths__toggle', li);
      t.addEventListener('click', function (e) {
        e.preventDefault();
        var open = li.classList.contains('is-open');
        rows.forEach(function (x) { x.classList.remove('is-open'); $('.talent-paths__toggle', x).setAttribute('aria-expanded', 'false'); });
        if (!open) { li.classList.add('is-open'); t.setAttribute('aria-expanded', 'true'); }
        follow(); refreshSoon();
      });
      t.addEventListener('keydown', function (e) { if (e.key === ' ') { e.preventDefault(); t.click(); } });
    });
    draw(); onResize(draw); if (document.fonts) document.fonts.ready.then(draw);
    if ('ResizeObserver' in window) new ResizeObserver(draw).observe(box);
  }
  var refreshT = 0;
  function refreshSoon() { window.clearTimeout(refreshT); refreshT = window.setTimeout(function () { if (hasGsap) ScrollTrigger.refresh(); }, 750); }
  // learning environment: on desktop the vertical scroll moves the gallery sideways; phones and tablets scroll it by hand
  function talentLearning(sec) {
    var pin = $('.talent-learning__pin', sec), track = $('.talent-learning__track', sec), imgs = $$('.talent-learning__img', sec);
    var narrow = window.matchMedia('(max-width: 991px)');
    if (!hasGsap || reduce) return;
    function size() { pin.style.height = narrow.matches ? '' : (track.scrollWidth - window.innerWidth + window.innerHeight) + 'px'; }
    size(); onResize(size);
    var toX = gsap.quickTo(track, 'x', { duration: 0.9, ease: 'power3.out' }), easeIO = gsap.parseEase('sine.inOut');
    ScrollTrigger.create({ trigger: pin, start: 'top 78px', end: 'bottom bottom', invalidateOnRefresh: true, onRefresh: size, onUpdate: function (s) {
      if (narrow.matches) return;
      var dist = track.scrollWidth - window.innerWidth + parseFloat(getComputedStyle(track).paddingLeft), e = easeIO(s.progress);
      toX(-dist * e);
      imgs.forEach(function (im, k) { gsap.set(im, { xPercent: clamp((e * imgs.length - k) * -3, -6, 6) }); }); // inside the 8 % bleed
    } });
  }
  // stories: each card opens the six parts every story includes
  function talentStories(sec) {
    $$('.talent-story__toggle', sec).forEach(function (t) {
      var card = t.closest('.talent-story');
      t.addEventListener('click', function (e) { e.preventDefault(); var open = card.classList.toggle('is-open'); t.setAttribute('aria-expanded', open ? 'true' : 'false'); refreshSoon(); });
      t.addEventListener('keydown', function (e) { if (e.key === ' ') { e.preventDefault(); t.click(); } });
    });
  }

  /* ---------- registry: data-anim value -> function ---------- */
  var ANIMATIONS = {
    'header': header, 'menu': menu, 'newsletter': newsletter, 'hero': hero, 'counter': counter,
    'method': method, 'pressure-map': pressureMap, 'site-tour': siteTour, 'journey': journey,
    'eco-stage': ecoStage, 'team-tabs': teamTabs,
    'academy-hero': academyHero, 'academy-library': academyLibrary,
    'training': training, 'faq': faq, 'request-form': requestForm,
    'news': news, 'news-article': newsArticle,
    'talent-areas': talentAreas, 'talent-paths': talentPaths, 'talent-stories': talentStories
  };
  var GSAP_ANIMATIONS = { // need GSAP and run after fonts are ready
    'parallax': parallax, 'drift': drift, 'img-reveal': imgReveal, 'stagger': stagger, 'rule': rule, 'story-progress': storyProgress,
    'rise': rise, 'scrub': scrub, 'talent-hero': talentHero, 'talent-path': talentPath, 'talent-gain': talentGain, 'talent-learning': talentLearning
  };

  function ready() { root.classList.add('motion-ready'); }

  function init() {
    smoothScroll();
    links();
    courseLinks();
    Object.keys(ANIMATIONS).forEach(function (name) { anims(name).forEach(function (el) { try { ANIMATIONS[name](el); } catch (e) { if (window.console) console.warn('[motion] ' + name, e); } }); });

    if (lenis) lenis.on('scroll', runScroll);
    else window.addEventListener('scroll', function () { if (!ticking) { ticking = true; window.requestAnimationFrame(runScroll); } }, { passive: true });
    var rt = 0;
    window.addEventListener('resize', function () {
      window.clearTimeout(rt);
      rt = window.setTimeout(function () { resizeFns.forEach(function (fn) { fn(); }); if (hasGsap) ScrollTrigger.refresh(); runScroll(); }, 150);
    });

    if (!hasGsap || reduce) { ready(); return; }
    window.setTimeout(ready, 2500); // never leave text hidden
    var fonts = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
    fonts.then(function () {
      try {
        // line breaks meant for wide screens only (the design removes them below 768 px; SplitText would keep a hidden <br>)
        if (window.innerWidth < 768) $$('.talent-br').forEach(function (br) { br.parentNode.replaceChild(document.createTextNode(' '), br); });
        if (SplitText) { lines(anims('lines')); linesLoad(anims('lines-load')); anims('words-load').forEach(function (el) { words(el, true); }); anims('words').forEach(function (el) { words(el); }); }
        Object.keys(GSAP_ANIMATIONS).forEach(function (name) { anims(name).forEach(GSAP_ANIMATIONS[name]); });
      } catch (e) { if (window.console) console.warn('[motion] reveals', e); }
      ready();
      ScrollTrigger.refresh();
      runScroll();
    });
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
