/* 12-column grid overlay for design review (Second Task artifact only).
   A round button (bottom left, or press G) switches the grid on and off.
   It reads the page's own grid (.s_wrap: max width, side padding, column gap) so the columns sit where the layout sits.
   Not part of the site: do not add it to public/. */
(function () {
  var KEY = 'gridfab-on';
  var COLS = 12;
  var css =
    '#gridfab-btn{position:fixed;left:16px;bottom:16px;z-index:2147483000;width:48px;height:48px;border-radius:50%;' +
    'border:1.5px solid #1A6F96;background:#fff;color:#1A6F96;box-shadow:0 4px 20px rgba(0,0,0,.22);cursor:pointer;' +
    'display:flex;align-items:center;justify-content:center;padding:0;font:600 11px/1 "Readex Pro",Arial,sans-serif;' +
    'transition:background .2s,color .2s,transform .2s}' +
    '#gridfab-btn:hover{transform:scale(1.06)}' +
    '#gridfab-btn:focus-visible{outline:3px solid #3CA7D2;outline-offset:3px}' +
    '#gridfab-btn[aria-pressed="true"]{background:#1A6F96;color:#fff}' +
    '#gridfab-btn svg{display:block}' +
    '#gridfab-ov{position:fixed;top:0;bottom:0;z-index:2147482999;pointer-events:none;display:none;' +
    'grid-template-columns:repeat(' + COLS + ',minmax(0,1fr))}' +
    '#gridfab-ov.on{display:grid}' +
    '#gridfab-ov i{display:block;background:rgba(233,68,146,.10);border-left:1px solid rgba(233,68,146,.45);' +
    'border-right:1px solid rgba(233,68,146,.45);position:relative}' +
    '#gridfab-ov i b{position:absolute;top:6px;left:0;right:0;text-align:center;font:600 10px/1 "Readex Pro",Arial,sans-serif;' +
    'color:rgba(233,68,146,.9)}' +
    '#gridfab-tag{position:fixed;left:72px;bottom:26px;z-index:2147483000;pointer-events:none;display:none;' +
    'background:#1A6F96;color:#fff;border-radius:999px;padding:6px 10px;font:500 11px/1 "Readex Pro",Arial,sans-serif;white-space:nowrap}' +
    '#gridfab-tag.on{display:block}';

  function px(v, d) { var n = parseFloat(v); return isNaN(n) ? d : n; }

  function init() {
    if (document.getElementById('gridfab-btn')) return;
    var st = document.createElement('style');
    st.textContent = css;
    document.head.appendChild(st);

    var ov = document.createElement('div');
    ov.id = 'gridfab-ov';
    ov.setAttribute('aria-hidden', 'true');
    for (var i = 1; i <= COLS; i++) {
      var c = document.createElement('i');
      var n = document.createElement('b');
      n.textContent = i;
      c.appendChild(n);
      ov.appendChild(c);
    }
    document.body.appendChild(ov);

    var tag = document.createElement('div');
    tag.id = 'gridfab-tag';
    document.body.appendChild(tag);

    var btn = document.createElement('button');
    btn.id = 'gridfab-btn';
    btn.type = 'button';
    btn.setAttribute('aria-label', 'Show or hide the 12-column grid');
    btn.setAttribute('aria-pressed', 'false');
    btn.title = 'Grid 12 on/off (G)';
    btn.innerHTML =
      '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" aria-hidden="true">' +
      '<rect x="3" y="3" width="3.2" height="18" rx=".6" fill="currentColor"/>' +
      '<rect x="8.4" y="3" width="3.2" height="18" rx=".6" fill="currentColor"/>' +
      '<rect x="13.8" y="3" width="3.2" height="18" rx=".6" fill="currentColor"/>' +
      '<rect x="19.2" y="3" width="1.8" height="18" rx=".6" fill="currentColor"/></svg>';
    document.body.appendChild(btn);

    // Resolve the page's --col-gap (it may be a clamp()) by letting the browser compute it on a hidden grid.
    function probeGap(host) {
      var pr = document.createElement('div');
      pr.style.cssText = 'display:grid;position:absolute;visibility:hidden;pointer-events:none;column-gap:var(--col-gap,clamp(16px,1.8vw,32px))';
      host.appendChild(pr);
      var g = px(getComputedStyle(pr).columnGap, 24);
      host.removeChild(pr);
      return g;
    }

    // Take the geometry from the page's own grid wrapper; fall back to the :root variables.
    function measure() {
      var root = getComputedStyle(document.documentElement);
      var vw = document.documentElement.clientWidth;
      // Use the grid wrapper of the section in the middle of the screen (sections can set their own --col-gap).
      var wrap = null, mid = document.elementFromPoint(vw / 2, innerHeight / 2);
      if (mid && mid.closest) wrap = mid.closest('.s_wrap');
      if (!wrap || wrap.getBoundingClientRect().width < vw * 0.5) {
        wrap = null;
        var all = document.querySelectorAll('.s_wrap');
        for (var k = 0; k < all.length; k++) { if (all[k].getBoundingClientRect().width >= vw * 0.5) { wrap = all[k]; break; } }
      }
      var left, width, gap;
      if (wrap) {
        var cs = getComputedStyle(wrap), r = wrap.getBoundingClientRect();
        var pl = px(cs.paddingLeft, 0), pr = px(cs.paddingRight, 0);
        left = r.left + pl;
        width = r.width - pl - pr;
        gap = probeGap(wrap);
      } else {
        var g = px(root.getPropertyValue('--gutter'), 24);
        var max = px(root.getPropertyValue('--max'), 1324);
        width = Math.min(vw - 2 * g, max);
        left = (vw - width) / 2;
        gap = probeGap(document.body);
      }
      if (width < 600) gap = 8; // phones: the page stacks, so show a tight 12-col reference instead of the desktop gap
      ov.style.left = left + 'px';
      ov.style.width = width + 'px';
      ov.style.columnGap = gap + 'px';
      var col = (width - gap * (COLS - 1)) / COLS;
      tag.textContent = '12 col · ' + Math.round(width) + ' px · gap ' + Math.round(gap) + ' · col ' + col.toFixed(1);
    }

    function set(on, save) {
      ov.classList.toggle('on', on);
      tag.classList.toggle('on', on);
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
      if (on) measure();
      if (save) { try { localStorage.setItem(KEY, on ? '1' : '0'); } catch (e) {} }
    }
    function isOn() { return ov.classList.contains('on'); }

    btn.addEventListener('click', function () { set(!isOn(), true); });
    document.addEventListener('keydown', function (e) {
      if ((e.key === 'g' || e.key === 'G') && !e.metaKey && !e.ctrlKey && !e.altKey) {
        var t = e.target, tn = t && t.tagName;
        if (tn === 'INPUT' || tn === 'TEXTAREA' || tn === 'SELECT' || (t && t.isContentEditable)) return;
        set(!isOn(), true);
      }
    });
    var raf = 0;
    window.addEventListener('scroll', function () { if (isOn() && !raf) raf = requestAnimationFrame(function () { raf = 0; measure(); }); }, { passive: true });
    window.addEventListener('resize', function () { if (isOn()) measure(); });
    window.addEventListener('load', function () { if (isOn()) measure(); });

    var saved = '0';
    try { saved = localStorage.getItem(KEY) || '0'; } catch (e) {}
    set(saved === '1', false);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
