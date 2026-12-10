(function () {
  var ENABLED = false;

  function applyClass(on) {
    document.documentElement.classList.toggle('pcm-dark', !!on);
    document.documentElement.style.colorScheme = on ? 'dark' : 'light';
  }

  try {
    applyClass(false);
    if (/\/class11\/modulus\/maths\/phase2\/class-notes\/functions(?:\/|$)/.test(location.pathname)) {
      document.documentElement.classList.add('pcm-section-functions');
    }
    if (!ENABLED) {
      document.documentElement.classList.remove('pcm-dark');
      document.documentElement.style.colorScheme = 'light';
    }
  } catch (e) {}

  function isDark() {
    return document.documentElement.classList.contains('pcm-dark');
  }

  function syncButtons() {
    var dark = isDark();
    var title = dark ? 'Switch to light mode (D)' : 'Switch to dark mode (D)';
    var btn = document.getElementById('pcmToggleDark');
    if (btn) {
      btn.classList.toggle('active', dark);
      btn.title = title;
      var label = btn.querySelector('.pcm-layout-btn-text');
      if (label) label.textContent = dark ? 'Light' : 'Dark';
    }
    var fab = document.getElementById('pcmThemeSwitch');
    if (fab) {
      fab.title = title;
      fab.setAttribute('aria-pressed', dark ? 'true' : 'false');
      var fabLabel = fab.querySelector('.pcm-theme-switch-text');
      if (fabLabel) fabLabel.textContent = dark ? 'Light' : 'Dark';
      var icons = fab.querySelectorAll('svg');
      if (icons[0]) icons[0].style.display = dark ? 'none' : '';
      if (icons[1]) icons[1].style.display = dark ? '' : 'none';
    }
    document.querySelectorAll('.obs-kg-theme').forEach(function (b) {
      b.textContent = dark ? 'Light' : 'Dark';
      b.title = dark
        ? 'Switch the site and graph to light mode (D)'
        : 'Switch the site and graph to dark mode (D)';
    });
  }

  function setDark(on, persist) {
    if (!ENABLED) on = false;
    applyClass(on);
    if (persist) {
      try { localStorage.setItem('pcm-dark-mode', on ? 'true' : 'false'); } catch (e) {}
      try {
        var url = new URL(window.location.href);
        if (url.searchParams.get('theme')) {
          url.searchParams.delete('theme');
          history.replaceState({}, '', url.pathname + url.search + url.hash);
        }
      } catch (e) {}
    }
    syncButtons();
    document.dispatchEvent(new CustomEvent('pcm-theme-change', { detail: { dark: !!on } }));
  }

  function toggle() {
    setDark(!isDark(), true);
  }

  function themeIcon(kind) {
    var ns = 'http://www.w3.org/2000/svg';
    var svg = document.createElementNS(ns, 'svg');
    svg.setAttribute('class', 'pcm-layout-icon');
    svg.setAttribute('viewBox', '0 0 24 24');
    svg.setAttribute('width', '16');
    svg.setAttribute('height', '16');
    svg.setAttribute('fill', 'none');
    svg.setAttribute('stroke', 'currentColor');
    svg.setAttribute('stroke-width', '2');
    svg.setAttribute('stroke-linecap', 'round');
    svg.setAttribute('stroke-linejoin', 'round');
    svg.setAttribute('aria-hidden', 'true');
    if (kind === 'sun') {
      var circle = document.createElementNS(ns, 'circle');
      circle.setAttribute('cx', '12');
      circle.setAttribute('cy', '12');
      circle.setAttribute('r', '4');
      svg.appendChild(circle);
      [
        ['12', '2', '12', '4'],
        ['12', '20', '12', '22'],
        ['4.93', '4.93', '6.34', '6.34'],
        ['17.66', '17.66', '19.07', '19.07'],
        ['2', '12', '4', '12'],
        ['20', '12', '22', '12'],
        ['4.93', '19.07', '6.34', '17.66'],
        ['17.66', '6.34', '19.07', '4.93']
      ].forEach(function (pts) {
        var line = document.createElementNS(ns, 'line');
        line.setAttribute('x1', pts[0]);
        line.setAttribute('y1', pts[1]);
        line.setAttribute('x2', pts[2]);
        line.setAttribute('y2', pts[3]);
        svg.appendChild(line);
      });
    } else {
      var path = document.createElementNS(ns, 'path');
      path.setAttribute('d', 'M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z');
      svg.appendChild(path);
    }
    return svg;
  }

  function moonIcon() {
    return themeIcon('moon');
  }

  function mountFab() {
    if (document.getElementById('pcmThemeSwitch')) return;
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.id = 'pcmThemeSwitch';
    btn.className = 'pcm-theme-switch no-print';
    btn.setAttribute('aria-label', 'Switch color theme');
    btn.appendChild(themeIcon('moon'));
    var sun = themeIcon('sun');
    sun.style.display = 'none';
    btn.appendChild(sun);
    var text = document.createElement('span');
    text.className = 'pcm-theme-switch-text';
    text.textContent = 'Dark';
    btn.appendChild(text);
    btn.addEventListener('click', toggle);
    document.body.appendChild(btn);
    syncButtons();
  }

  function mountGraphBtn() {
    var bar = document.querySelector('.obs-kg-bar');
    if (!bar || bar.querySelector('.obs-kg-theme')) return;
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'obs-kg-theme';
    btn.addEventListener('click', toggle);
    var exit = bar.querySelector('.obs-kg-exit');
    if (exit) bar.insertBefore(btn, exit);
    else bar.appendChild(btn);
    syncButtons();
  }

  function mountLayoutBtn() {
    var existing = document.getElementById('pcmToggleDark');
    if (existing) {
      existing.setAttribute('data-pcm-layout-dark', '1');
      syncButtons();
      return existing;
    }
    var controls = document.getElementById('pcmLayoutControls');
    if (!controls) return null;
    var btn = document.createElement('button');
    btn.id = 'pcmToggleDark';
    btn.className = 'pcm-layout-btn';
    btn.title = 'Toggle dark mode (D)';
    btn.appendChild(moonIcon());
    var text = document.createElement('span');
    text.className = 'pcm-layout-btn-text';
    text.textContent = 'Dark';
    btn.appendChild(text);
    var focus = document.getElementById('pcmToggleFocus');
    if (focus && focus.parentNode === controls) {
      controls.insertBefore(btn, focus.nextSibling);
    } else {
      controls.appendChild(btn);
    }
    btn.addEventListener('click', toggle);
    syncButtons();
    return btn;
  }

  function onReady() {
    if (!ENABLED) {
      applyClass(false);
      var deadFab = document.getElementById('pcmThemeSwitch');
      if (deadFab && deadFab.parentNode) deadFab.parentNode.removeChild(deadFab);
      document.querySelectorAll('.obs-kg-theme').forEach(function (b) {
        if (b.parentNode) b.parentNode.removeChild(b);
      });
      var layoutDark = document.getElementById('pcmToggleDark');
      if (layoutDark) layoutDark.style.display = 'none';
      return;
    }
    mountFab();
    mountGraphBtn();
    function tryLayout() {
      var btn = mountLayoutBtn();
      if (!window.__pcmDarkKeys) {
        window.__pcmDarkKeys = true;
        document.addEventListener('keydown', function (e) {
          if (e.altKey || e.ctrlKey || e.metaKey) return;
          var el = document.activeElement;
          if (el && (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA' || el.isContentEditable)) return;
          if (e.key.toLowerCase() !== 'd') return;
          if (btn && btn.getAttribute('data-pcm-layout-dark') === '1') return;
          toggle();
        });
      }
    }
    setTimeout(tryLayout, 0);
  }

  document.addEventListener('pcm-theme-change', syncButtons);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', onReady);
  else onReady();

  window.pcmSetDarkMode = setDark;

  /* Scan-only Kindle pages: 1-up so handwriting stays readable. */
  function isScanOnlyKindlePage() {
    return !document.querySelector('.pcm-classnotes-pad')
      && !!document.querySelector('.pcm-uam-scan, .pcm-uam-scan-img');
  }

  function preferScanKindleOneUp() {
    if (!document.documentElement.classList.contains('pcm-kindle-mode')) return false;
    if (!isScanOnlyKindlePage()) return false;
    var stored = null;
    try { stored = localStorage.getItem('pcm-kindle-scan-two-up'); } catch (e) {}
    if (stored === 'true') return true;
    if (!document.getElementById('pcmKindleSpread')) return false;
    var root = document.documentElement;
    root.classList.remove('pcm-kindle-two-up');
    root.classList.add('pcm-kindle-one-up');
    var right = document.querySelector('.pcm-kindle-page--right');
    if (right) right.setAttribute('hidden', '');
    var spread = document.getElementById('pcmKindleSpread');
    if (spread) spread.style.gridTemplateColumns = '1fr';
    var typed = document.querySelector('.pcm-kindle-bar [data-pcm-section="typed"]');
    if (typed) typed.style.display = 'none';
    document.querySelectorAll('.pcm-kindle-scan').forEach(function (d) { d.open = true; });
    var scanBtn = document.querySelector('.pcm-kindle-bar [data-pcm-section="scan"]');
    if (scanBtn) scanBtn.style.display = 'none';
    var pathPage = (location.pathname.match(/scan-page-(\d+)/) || [])[1];
    var bar = document.getElementById('pcmKindleBar');
    if (bar && pathPage) {
      var maxM = (bar.innerText || '').match(/\/\s*(\d+)/);
      var max = maxM ? maxM[1] : '';
      bar.querySelectorAll('.pcm-kindle-bar__meta').forEach(function (el) {
        if (/\d/.test(el.textContent || '')) {
          el.textContent = 'p. ' + pathPage + (max ? (' / ' + max) : '');
        }
      });
      var cur = parseInt(pathPage, 10);
      function setStep(sel, nextNum) {
        var a = bar.querySelector(sel);
        if (!a) return;
        if (nextNum < 1 || (max && nextNum > parseInt(max, 10))) return;
        a.setAttribute('href', a.getAttribute('href').replace(/scan-page-\d+/, 'scan-page-' + nextNum));
      }
      setStep('.pcm-kindle-bar__next', cur + 1);
      setStep('.pcm-kindle-bar__prev', cur - 1);
    }
    return true;
  }

  function watchScanKindleLayout() {
    var n = 0;
    var t = setInterval(function () {
      n += 1;
      preferScanKindleOneUp();
      var img = document.querySelector('.pcm-kindle-scan[open] img.pcm-uam-scan-img');
      if ((img && img.clientHeight > 80) || n > 50) clearInterval(t);
    }, 80);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', watchScanKindleLayout);
  else watchScanKindleLayout();

  function scanSrcForPage(src, pageNum) {
    return (src || '').replace(/(\d+)(\.png)(\?.*)?$/i, function (_, digits, ext, q) {
      var n = String(pageNum);
      while (n.length < digits.length) n = '0' + n;
      return n + ext + (q || '');
    });
  }

  function prefetchScanAsset(url, asType) {
    if (!url || document.querySelector('link[data-pcm-prefetch="' + url + '"]')) return;
    var link = document.createElement('link');
    link.rel = 'prefetch';
    if (asType) link.as = asType;
    link.href = url;
    link.setAttribute('data-pcm-prefetch', url);
    document.head.appendChild(link);
  }

  function prefetchNeighborScanPages(count) {
    count = count || 2;
    var img = document.querySelector('.pcm-kindle-scan img.pcm-uam-scan-img, .pcm-uam-scan img.pcm-uam-scan-img, img.pcm-uam-scan-img');
    if (!img) return false;
    var src = img.currentSrc || img.getAttribute('src') || '';
    var srcMatch = src.match(/(\d+)\.png/i);
    if (!srcMatch) return false;
    var cur = parseInt(srcMatch[1], 10);
    var min = 1;
    var max = NaN;
    var jump = document.querySelector('[data-jump-max]');
    if (jump) max = parseInt(jump.getAttribute('data-jump-max'), 10);
    var jumpMin = document.querySelector('[data-jump-min]');
    if (jumpMin) min = parseInt(jumpMin.getAttribute('data-jump-min'), 10) || 1;
    if (isNaN(max)) {
      var meta = document.querySelector('.pcm-uam-scan-meta, .pcm-kindle-bar__meta');
      var mm = meta && (meta.textContent || '').match(/\/\s*(\d+)/);
      if (mm) max = parseInt(mm[1], 10);
    }
    var hrefA = document.querySelector('.pcm-kindle-bar__next, .pcm-kindle-bar__prev, .pcm-uam-scan-nav a[rel="next"], .pcm-uam-scan-nav a[rel="prev"]');
    var hrefTpl = hrefA && hrefA.getAttribute('href');
    function prefetchPage(p) {
      if (p < min) return;
      if (!isNaN(max) && p > max) return;
      prefetchScanAsset(scanSrcForPage(src, p), 'image');
      if (hrefTpl && /scan-page-\d+/.test(hrefTpl)) {
        prefetchScanAsset(hrefTpl.replace(/scan-page-\d+/, 'scan-page-' + p), 'document');
      }
    }
    for (var i = 1; i <= count; i++) {
      prefetchPage(cur + i);
      prefetchPage(cur - i);
    }
    return true;
  }

  function scheduleScanPrefetch() {
    function run() {
      if (prefetchNeighborScanPages(2)) return;
      var n = 0;
      var t = setInterval(function () {
        n += 1;
        if (prefetchNeighborScanPages(2) || n > 40) clearInterval(t);
      }, 100);
    }
    function afterCurrent() {
      var img = document.querySelector('img.pcm-uam-scan-img');
      if (img && !img.complete) {
        img.addEventListener('load', run, { once: true });
        img.addEventListener('error', run, { once: true });
        setTimeout(run, 4000);
        return;
      }
      run();
    }
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', afterCurrent);
    else afterCurrent();
  }

  window.pcmPrefetchNextScanPages = prefetchNeighborScanPages;
  scheduleScanPrefetch();
})();
