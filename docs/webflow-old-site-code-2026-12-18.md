# Old Silal site custom code (removed 2026-12-18)

Removed with the user's approval because it started a second smooth scroll (Lenis 1.0.23)
next to motion.js (Lenis 1.3.4). Read from Webflow Site settings → Custom code on 2026-12-18
right before the new code was saved. The footer block was the old "<!-- LENIS -->" loader script
(loaded https://cdn.jsdelivr.net/gh/studio-freight/lenis@1.0.23/bundled/lenis.min.js on idle after load,
lerp 0.1, wheelMultiplier 0.7, data-lenis-start/stop/toggle hooks). Full text of both blocks is
also in Webflow backup 6b24ac79f121439559641942.

## Head
```html
<style>
  html.lenis {
    height: auto;
  }
  .lenis.lenis-smooth {
    scroll-behavior: auto;
  }
  .lenis.lenis-smooth [data-lenis-prevent] {
    overscroll-behavior: contain;
  }
  .lenis.lenis-stopped {
    overflow: hidden;
  }
</style>
```

## Footer
```html
<!-- LENIS -->
<script>
  (() => {
    let lenis;
    let rafId;
    function startRaf() {
      if (rafId || !lenis) return;
      function raf(time) {
        lenis.raf(time);
        rafId = requestAnimationFrame(raf);
      }
      rafId = requestAnimationFrame(raf);
    }
    function stopRaf() {
      if (!rafId) return;
      cancelAnimationFrame(rafId);
      rafId = null;
    }
    function initializeLenis() {
      if (typeof Lenis === 'undefined' || lenis) return;
      lenis = new Lenis({
        lerp: 0.1,
        wheelMultiplier: 0.7,
        gestureOrientation: 'vertical',
        normalizeWheel: false,
        smoothTouch: false,
      });
      startRaf();
      document.querySelectorAll('[data-lenis-start]').forEach((element) => {
        element.addEventListener('click', () => { lenis.start(); });
      });
      document.querySelectorAll('[data-lenis-stop]').forEach((element) => {
        element.addEventListener('click', () => { lenis.stop(); });
      });
      document.querySelectorAll('[data-lenis-toggle]').forEach((element) => {
        element.addEventListener('click', () => {
          const isStopped = element.classList.toggle('stop-scroll');
          if (isStopped) { lenis.stop(); } else { lenis.start(); }
        });
      });
      document.addEventListener('visibilitychange', () => {
        if (document.hidden) { stopRaf(); } else { startRaf(); }
      });
    }
    function loadLenis() {
      if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { return; }
      const script = document.createElement('script');
      script.src = 'https://cdn.jsdelivr.net/gh/studio-freight/lenis@1.0.23/bundled/lenis.min.js';
      script.async = true;
      script.onload = initializeLenis;
      document.head.appendChild(script);
    }
    window.addEventListener('load', () => {
      if ('requestIdleCallback' in window) {
        requestIdleCallback(loadLenis, { timeout: 1500 });
      } else {
        setTimeout(loadLenis, 300);
      }
    });
  })();
</script>
```
(Blank lines between statements in the original were dropped; code is otherwise the same.)
