/* Review-only grid overlay (artifact only, never in public/). Toggle: FAB bottom-left or key G.
   Reads --cols from :root, measures the .s_wrap nearest the viewport centre (left + padding, width - padding,
   computed column-gap) so the pink columns sit exactly on the page's own grid. State kept in localStorage. */
(function () {
  if (window.__gridOverlay) return; window.__gridOverlay = 1;
  var KEY = 'silal-grid-overlay', INK = '#1A6F96';
  var css = document.createElement('style');
  css.id = 'gridOverlayCss';
  css.textContent =
    '.go_btn{position:fixed;left:16px;bottom:16px;z-index:2147483647;width:48px;height:48px;border-radius:50%;border:1.5px solid ' + INK + ';background:#fff;color:' + INK + ';display:grid;place-items:center;cursor:pointer;padding:0;box-shadow:0 4px 14px rgba(0,0,0,.12)}' +
    '.go_btn[aria-pressed="true"]{background:' + INK + ';color:#fff}' +
    '.go_btn:focus-visible{outline:2px solid ' + INK + ';outline-offset:3px}' +
    '.go_lab{position:fixed;left:72px;bottom:28px;z-index:2147483647;padding:4px 10px;border-radius:999px;background:#fff;border:1px solid rgba(26,111,150,.35);color:' + INK + ';font:500 11px/1.4 system-ui,sans-serif;letter-spacing:.02em;white-space:nowrap;pointer-events:none}' +
    '.go_lab[hidden],.go_ov[hidden]{display:none}' +
    '.go_ov{position:fixed;top:0;bottom:0;z-index:2147483646;pointer-events:none;display:grid}' +
    '.go_ov i{position:relative;background:rgba(233,68,146,.10);box-shadow:inset 1px 0 0 rgba(233,68,146,.45),inset -1px 0 0 rgba(233,68,146,.45)}' +
    '.go_ov i b{position:absolute;top:6px;left:0;right:0;text-align:center;font:600 10px/1 system-ui,sans-serif;color:rgba(200,40,120,.9)}';
  document.head.appendChild(css);

  var btn = document.createElement('button');
  btn.type = 'button'; btn.className = 'go_btn'; btn.setAttribute('aria-label', 'Grid overlay (G)'); btn.title = 'Grid overlay (G)';
  btn.innerHTML = '<svg width="22" height="22" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true">' +
    '<rect x="2" y="3" width="18" height="16" rx="1.5"/><path d="M7 3v16M11 3v16M15 3v16"/></svg>';
  var lab = document.createElement('span'); lab.className = 'go_lab'; lab.setAttribute('aria-live', 'polite');
  var ov = document.createElement('div'); ov.className = 'go_ov'; ov.setAttribute('aria-hidden', 'true');
  document.body.appendChild(ov); document.body.appendChild(btn); document.body.appendChild(lab);

  var on = false, raf = 0;
  try { on = localStorage.getItem(KEY) === '1'; } catch (e) {}

  function pickWrap() {
    var mid = innerHeight / 2, best = null, bd = 1e9;
    var ws = document.querySelectorAll('main .s_wrap');
    if (!ws.length) ws = document.querySelectorAll('main .wrap');
    if (!ws.length) ws = document.querySelectorAll('.s_wrap, .wrap');
    for (var i = 0; i < ws.length; i++) {
      var r = ws[i].getBoundingClientRect();
      if (!r.width || !r.height) continue;
      var d = r.top <= mid && r.bottom >= mid ? 0 : Math.min(Math.abs(r.top - mid), Math.abs(r.bottom - mid));
      if (d < bd) { bd = d; best = ws[i]; }
    }
    return best;
  }
  function draw() {
    raf = 0;
    if (!on) return;
    var cols = parseInt(getComputedStyle(document.documentElement).getPropertyValue('--cols'), 10) || 12;
    var w = pickWrap(), r, cs, pl, pr;
    if (w) {
      r = w.getBoundingClientRect(); cs = getComputedStyle(w);
      pl = parseFloat(cs.paddingLeft) || 0; pr = parseFloat(cs.paddingRight) || 0;
    } else {
      w = document.body; cs = getComputedStyle(w);
      var gp = document.createElement('i');
      gp.style.cssText = 'position:absolute;visibility:hidden;height:0;width:var(--gutter,20px)';
      w.appendChild(gp); pl = pr = gp.getBoundingClientRect().width; w.removeChild(gp);
      var vw = document.documentElement.clientWidth, mx = Math.min(vw, 1920 + 2 * pl);
      r = { left: (vw - mx) / 2, width: mx };
    }
    var pr0 = document.createElement('i');
    pr0.style.cssText = 'position:absolute;visibility:hidden;height:0;padding:0;border:0;width:var(--col-gap)';
    w.appendChild(pr0); var gap = pr0.getBoundingClientRect().width; w.removeChild(pr0);
    if (!gap) gap = parseFloat(cs.columnGap) || 0;
    var left = r.left + pl, width = r.width - pl - pr;
    var col = (width - gap * (cols - 1)) / cols;
    ov.style.left = left + 'px'; ov.style.width = width + 'px';
    ov.style.gridTemplateColumns = 'repeat(' + cols + ',minmax(0,1fr))'; ov.style.columnGap = gap + 'px';
    if (ov.children.length !== cols) {
      var h = ''; for (var k = 1; k <= cols; k++) h += '<i><b>' + k + '</b></i>';
      ov.innerHTML = h;
    }
    lab.textContent = cols + ' col · ' + Math.round(width) + ' px · gap ' + Math.round(gap) + ' · col ' + (Math.round(col * 10) / 10);
  }
  function req() { if (on && !raf) raf = requestAnimationFrame(draw); }
  function set(v) {
    on = v; btn.setAttribute('aria-pressed', v ? 'true' : 'false'); ov.hidden = !v; lab.hidden = !v;
    try { localStorage.setItem(KEY, v ? '1' : '0'); } catch (e) {}
    if (v) draw();
  }
  btn.addEventListener('click', function () { set(!on); });
  addEventListener('keydown', function (e) {
    if (e.key !== 'g' && e.key !== 'G') return;
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    var t = e.target, tag = t && t.tagName;
    if (tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (t && t.isContentEditable)) return;
    set(!on);
  });
  addEventListener('scroll', req, { passive: true });
  addEventListener('resize', req);
  addEventListener('load', req);
  set(on);
})();
