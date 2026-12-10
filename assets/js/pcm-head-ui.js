/* Extracted from _includes/head_custom.html to keep per-page HTML small (GitHub Pages 1GB artifact limit). */
(function() {
  function initLayoutControls() {
    if (document.getElementById('pcmLayoutControls')) return;

    var controls = document.createElement('div');
    controls.id = 'pcmLayoutControls';
    controls.className = 'pcm-layout-controls no-print';

    var btnMenu = document.createElement('button');
    btnMenu.id = 'pcmToggleLayoutMenu';
    btnMenu.className = 'pcm-layout-menu-toggle';
    btnMenu.type = 'button';
    btnMenu.setAttribute('aria-expanded', 'true');
    btnMenu.title = 'Collapse layout menu';
    btnMenu.innerHTML = '<span class="pcm-layout-menu-toggle-label">Menu</span><span class="pcm-layout-menu-toggle-icon" aria-hidden="true">›</span>';
    
    var btnSidebar = document.createElement('button');
    btnSidebar.id = 'pcmToggleSidebar';
    btnSidebar.className = 'pcm-layout-btn';
    btnSidebar.title = 'Toggle Sidebar (S)';
    btnSidebar.innerHTML = '<svg class="pcm-layout-icon" viewBox="0 0 24 24" width="16" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><line x1="9" y1="3" x2="9" y2="21"></line></svg><span class="pcm-layout-btn-text">Sidebar</span>';

    var btnHeader = document.createElement('button');
    btnHeader.id = 'pcmToggleHeader';
    btnHeader.className = 'pcm-layout-btn';
    btnHeader.title = 'Toggle Header (H)';
    btnHeader.innerHTML = '<svg class="pcm-layout-icon" viewBox="0 0 24 24" width="16" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><line x1="3" y1="9" x2="21" y2="9"></line></svg><span class="pcm-layout-btn-text">Header</span>';

    var btnFocus = document.createElement('button');
    btnFocus.id = 'pcmToggleFocus';
    btnFocus.className = 'pcm-layout-btn';
    btnFocus.title = 'Toggle Focus Mode (F)';
    btnFocus.innerHTML = '<svg class="pcm-layout-icon" viewBox="0 0 24 24" width="16" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 3H5a2 2 0 0 0-2 2v3m18 0V5a2 2 0 0 0-2-2h-3m0 18h3a2 2 0 0 0 2-2v-3M3 16v3a2 2 0 0 0 2 2h3"></path></svg><span class="pcm-layout-btn-text">Focus</span>';

    var btnDark = document.createElement('button');
    btnDark.id = 'pcmToggleDark';
    btnDark.className = 'pcm-layout-btn';
    btnDark.title = 'Toggle dark mode (D)';
    btnDark.innerHTML = '<svg class="pcm-layout-icon" viewBox="0 0 24 24" width="16" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg><span class="pcm-layout-btn-text">Dark</span>';

    var btnKindle = document.createElement('button');
    btnKindle.id = 'pcmToggleKindle';
    btnKindle.className = 'pcm-layout-btn';
    btnKindle.title = 'Kindle mode — page only (K)';
    btnKindle.innerHTML = '<svg class="pcm-layout-icon" viewBox="0 0 24 24" width="16" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path><line x1="12" y1="6" x2="12" y2="6.01"></line></svg><span class="pcm-layout-btn-text">Kindle</span>';

    var btnClaude = document.createElement('button');
    btnClaude.id = 'pcmToggleClaude';
    btnClaude.className = 'pcm-layout-btn';
    btnClaude.type = 'button';
    btnClaude.title = 'Claude tutor (Anthropic cloud, this laptop only)';
    btnClaude.setAttribute('aria-controls', 'pcmClaudePanel');
    btnClaude.setAttribute('aria-expanded', 'false');
    btnClaude.innerHTML = '<svg class="pcm-layout-icon" viewBox="0 0 24 24" width="16" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"></path></svg><span class="pcm-layout-btn-text">Claude</span>';

    var btnScans = document.createElement('button');
    btnScans.id = 'pcmToggleScans';
    btnScans.className = 'pcm-layout-btn';
    btnScans.title = 'Collapse/expand all book scans (B)';
    btnScans.setAttribute('data-pcm-section', 'scan');
    btnScans.innerHTML = '<svg class="pcm-layout-icon" viewBox="0 0 24 24" width="16" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><circle cx="8.5" cy="8.5" r="1.5"></circle><path d="M21 15l-5-5L5 21"></path></svg><span class="pcm-layout-btn-text">Hide scans</span>';

    var btnTyped = document.createElement('button');
    btnTyped.id = 'pcmToggleTyped';
    btnTyped.className = 'pcm-layout-btn';
    btnTyped.title = 'Collapse/expand all typed notes (T)';
    btnTyped.setAttribute('data-pcm-section', 'typed');
    btnTyped.innerHTML = '<svg class="pcm-layout-icon" viewBox="0 0 24 24" width="16" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5h16M4 10h16M4 15h10M4 20h7"></path></svg><span class="pcm-layout-btn-text">Hide typed</span>';

    controls.appendChild(btnMenu);
    controls.appendChild(btnClaude);
    controls.appendChild(btnSidebar);
    controls.appendChild(btnHeader);
    controls.appendChild(btnFocus);
    controls.appendChild(btnKindle);
    /* Only offer the section switches on pages that actually have those sections.
       On dedicated typed pages the pad is the main content — "Hide typed" would
       blank the page, so only expose that toggle when a scan page embeds typed. */
    var hasScan = !!document.querySelector('details.pcm-classnotes-scan-embed, details.pcm-uam-scan-collapse, .pcm-uam-scan-figure');
    var isTypedPrimary = !!document.querySelector('.pcm-uam-typed-nav')
      || /\/typed\/typed-page-\d+\/?$/.test(window.location.pathname)
      || /(?:\?|&)embed=1(?:&|$)/.test(window.location.search);
    if (isTypedPrimary) document.documentElement.classList.add('pcm-on-typed-page');
    var hasTyped = !!document.querySelector('.pcm-scan-typed-embed')
      || (!isTypedPrimary && !!document.querySelector('.pcm-classnotes-pad'));
    if (hasScan) controls.appendChild(btnScans);
    if (hasTyped) controls.appendChild(btnTyped);
    document.body.appendChild(controls);

    var sideTab = document.createElement('button');
    sideTab.id = 'pcmSidebarEdgeTab';
    sideTab.className = 'pcm-sidebar-tab no-print';
    sideTab.type = 'button';
    sideTab.title = 'Show sidebar (S)';
    sideTab.innerHTML = '<span>Nav</span>';
    document.body.appendChild(sideTab);

    function applyMenuCollapsed(collapsed) {
      controls.classList.toggle('is-collapsed', collapsed);
      btnMenu.setAttribute('aria-expanded', collapsed ? 'false' : 'true');
      btnMenu.title = collapsed ? 'Expand layout menu' : 'Collapse layout menu';
      var mic = btnMenu.querySelector('.pcm-layout-menu-toggle-icon');
      if (mic) mic.textContent = collapsed ? '‹' : '›';
    }
    var menuSaved = null;
    try { menuSaved = localStorage.getItem('pcm-layout-menu-collapsed'); } catch (e) {}
    applyMenuCollapsed(menuSaved === '1' || (menuSaved === null && window.matchMedia('(max-width: 1100px)').matches));
    btnMenu.addEventListener('click', function () {
      var next = !controls.classList.contains('is-collapsed');
      applyMenuCollapsed(next);
      try { localStorage.setItem('pcm-layout-menu-collapsed', next ? '1' : '0'); } catch (e) {}
    });
    function syncClaudeBtn(open) {
      btnClaude.classList.toggle('active', !!open);
      btnClaude.setAttribute('aria-expanded', open ? 'true' : 'false');
    }
    btnClaude.addEventListener('click', function () {
      var fab = document.getElementById('pcmClaudeFab');
      if (fab) fab.click();
    });
    document.addEventListener('pcm-claude-ui', function (ev) {
      syncClaudeBtn(!!(ev.detail && ev.detail.open));
    });
    var claudePanel = document.getElementById('pcmClaudePanel');
    syncClaudeBtn(!!(claudePanel && !claudePanel.hidden && claudePanel.classList.contains('is-open')));
    sideTab.addEventListener('click', function () { btnSidebar.click(); });
    function positionNavTab() {
      if (!sideTab || window.innerWidth < 800) {
        if (sideTab) sideTab.style.left = '';
        return;
      }
      var collapsed = document.body.classList.contains('sidebar-collapsed')
        || document.documentElement.classList.contains('pcm-sidebar-start-collapsed');
      var sb = document.querySelector('.side-bar');
      if (collapsed || !sb || getComputedStyle(sb).display === 'none') {
        sideTab.style.left = '0.55rem';
        sideTab.title = 'Show navigation (S)';
      } else {
        var right = sb.getBoundingClientRect().right;
        sideTab.style.left = Math.max(0, Math.round(right) - 4) + 'px';
        sideTab.title = 'Hide navigation (S)';
      }
    }
    window.addEventListener('resize', positionNavTab);

    var sidebarCollapsed = localStorage.getItem('pcm-sidebar-collapsed') === 'true';
    var headerCollapsed = localStorage.getItem('pcm-header-collapsed') === 'true';
    var focusMode = localStorage.getItem('pcm-focus-mode') === 'true';
    var kindleMode = /(?:\?|&)kindle=1(?:&|$)/.test(window.location.search) || localStorage.getItem('pcm-kindle-mode') === 'true';
    var darkMode = false;
    var themeSwitch = document.getElementById('pcmThemeSwitch');
    if (themeSwitch && themeSwitch.parentNode) themeSwitch.parentNode.removeChild(themeSwitch);
    themeSwitch = null;

    function applyDark(on, persist) {
      darkMode = false;
      document.documentElement.classList.toggle('pcm-dark', darkMode);
      document.documentElement.style.colorScheme = darkMode ? 'dark' : 'light';
      btnDark.classList.toggle('active', darkMode);
      btnDark.title = darkMode ? 'Switch to light mode (D)' : 'Switch to dark mode (D)';
      var darkLabel = btnDark.querySelector('.pcm-layout-btn-text');
      if (darkLabel) darkLabel.textContent = darkMode ? 'Light' : 'Dark';
      if (themeSwitch) {
        themeSwitch.title = btnDark.title;
        themeSwitch.setAttribute('aria-pressed', darkMode ? 'true' : 'false');
        var switchLabel = themeSwitch.querySelector('.pcm-theme-switch-text');
        if (switchLabel) switchLabel.textContent = darkMode ? 'Light' : 'Dark';
        var moon = themeSwitch.querySelector('.pcm-theme-icon-moon');
        var sun = themeSwitch.querySelector('.pcm-theme-icon-sun');
        if (moon) moon.style.display = darkMode ? 'none' : '';
        if (sun) sun.style.display = darkMode ? '' : 'none';
      }
      if (persist) {
        try { localStorage.setItem('pcm-dark-mode', darkMode ? 'true' : 'false'); } catch (e) {}
        try {
          var url = new URL(window.location.href);
          if (url.searchParams.get('theme')) {
            url.searchParams.delete('theme');
            window.history.replaceState({}, '', url.pathname + url.search + url.hash);
          }
        } catch (e) {}
      }
      document.dispatchEvent(new CustomEvent('pcm-theme-change', { detail: { dark: darkMode } }));
    }
    applyDark(darkMode, false);

    function isScanOnlyKindlePage() {
      return !document.querySelector('.pcm-classnotes-pad')
        && !!document.querySelector('.pcm-uam-scan, .pcm-uam-scan-img');
    }

    function kindleTwoUpKey() {
      return isScanOnlyKindlePage() ? 'pcm-kindle-scan-two-up' : 'pcm-kindle-two-up';
    }

    function kindleTwoUpPreferred() {
      var stored = null;
      try { stored = localStorage.getItem(kindleTwoUpKey()); } catch (e) {}
      if (stored === 'true') return true;
      if (stored === 'false') return false;
      return !isScanOnlyKindlePage();
    }

    function kindlePageInfo() {
      var nav = document.querySelector('.pcm-uam-typed-nav[data-book-page], .pcm-uam-scan[data-book-page], .pcm-cpp-scan[data-book-page]');
      var page = nav ? parseInt(nav.getAttribute('data-book-page'), 10) : NaN;
      var max = NaN;
      if (nav && nav.getAttribute('data-jump-max')) max = parseInt(nav.getAttribute('data-jump-max'), 10);
      if (isNaN(max)) {
        var jump = document.querySelector('.pcm-uam-typed-nav[data-jump-max], [data-jump-max]');
        if (jump) max = parseInt(jump.getAttribute('data-jump-max'), 10);
      }
      if (isNaN(max)) {
        var label = document.querySelector('.pcm-uam-scan-nav-label .pcm-uam-scan-meta');
        var m = label && label.textContent.match(/\/\s*(\d+)/);
        if (m) max = parseInt(m[1], 10);
      }
      var nextA = document.querySelector('.pcm-uam-typed-nav a[rel="next"], .pcm-uam-scan-nav a[rel="next"]');
      var prevA = document.querySelector('.pcm-uam-typed-nav a[rel="prev"], .pcm-uam-scan-nav a[rel="prev"]');
      return { page: page, max: max, nextA: nextA, prevA: prevA, isTyped: !!document.querySelector('.pcm-classnotes-pad') };
    }

    function kindleHrefForPage(pageNum, info) {
      var sample = info.nextA || info.prevA;
      if (!sample) return null;
      var href = sample.getAttribute('href') || '';
      /* Rewrite typed-page-N / scan-page-N even when ?kindle=1 is present */
      if (/typed-page-\d+/i.test(href) || /scan-page-\d+/i.test(href)) {
        href = href.replace(/(typed-page-|scan-page-)\d+/i, '$1' + String(pageNum));
      } else {
        href = href.replace(/\d+(?=\/?(\?|$))/, String(pageNum));
      }
      if (!href) return null;
      try {
        var u = new URL(href, window.location.href);
        u.searchParams.set('kindle', '1');
        /* Static preview serves *.html; trailing-slash pretty URLs 404 there */
        if (/\.html$/i.test(window.location.pathname)) {
          u.pathname = u.pathname
            .replace(/\/(typed-page-|scan-page-)(\d+)\/?$/i, '/$1$2.html')
            .replace(/\/(typed-page-|scan-page-)(\d+)\/$/i, '/$1$2.html');
        }
        return u.pathname + u.search + u.hash;
      } catch (e) {
        if (href.indexOf('kindle=') >= 0) return href;
        return href + (href.indexOf('?') >= 0 ? '&' : '?') + 'kindle=1';
      }
    }

    function kindleFetchCandidates(href) {
      if (!href) return [];
      var list = [href];
      try {
        var u = new URL(href, window.location.href);
        var path = u.pathname;
        var q = u.search || '';
        if (path.endsWith('/')) {
          list.push(path.slice(0, -1) + '.html' + q);
          list.push(path.slice(0, -1) + q);
        } else if (path.endsWith('.html')) {
          list.push(path.replace(/\.html$/, '/') + q);
          list.push(path.replace(/\.html$/, '') + q);
        }
      } catch (e) {}
      /* unique */
      return list.filter(function (h, i, a) { return a.indexOf(h) === i; });
    }

    function fetchFirstOk(urls) {
      var i = 0;
      function next() {
        if (i >= urls.length) return Promise.reject(new Error('fetch failed'));
        var url = urls[i++];
        return fetch(url, { credentials: 'same-origin' }).then(function (r) {
          if (r.ok) return r;
          return next();
        }).catch(function () { return next(); });
      }
      return next();
    }

    function teardownKindleSpread() {
      var spread = document.getElementById('pcmKindleSpread');
      if (!spread) return;
      var leftPad = spread.querySelector('.pcm-kindle-page--left .pcm-classnotes-pad');
      var host = document.querySelector('.main-content');
      if (leftPad && host) {
        var embed = document.querySelector('.pcm-classnotes-scan-embed');
        if (embed && embed.parentNode === host) host.insertBefore(leftPad, embed.nextSibling);
        else host.insertBefore(leftPad, spread);
      }
      spread.remove();
      document.querySelectorAll('[data-kindle-hidden="1"]').forEach(function (el) {
        el.style.display = '';
        el.classList.remove('pcm-kindle-source-hidden');
        el.removeAttribute('data-kindle-hidden');
      });
    }

    /* ---- Global collapse/expand for scans and typed notes ----
       State is shared by every notes page (scan, typed, Kindle) via localStorage,
       so a collapse here stays collapsed on the next page you open.
       'pcm-scan-embed-open' is the key the per-page scan <details> already uses. */
    var SCAN_KEY = 'pcm-scan-embed-open';
    var TYPED_KEY = 'pcm-typed-visible';

    function scansExpanded() {
      return localStorage.getItem(SCAN_KEY) !== '0';
    }

    function typedExpanded() {
      if (/(?:\?|&)typed=1(?:&|$)/.test(window.location.search)) {
        try { localStorage.setItem(TYPED_KEY, '1'); } catch (e) {}
        return true;
      }
      return localStorage.getItem(TYPED_KEY) !== '0';
    }

    function isTypedPrimaryPage() {
      return document.documentElement.classList.contains('pcm-on-typed-page')
        || document.documentElement.classList.contains('pcm-typed-iframe-embed')
        || !!document.querySelector('.pcm-uam-typed-nav')
        || /\/typed\/typed-page-\d+\/?$/.test(window.location.pathname);
    }

    function scanDetailsNodes() {
      return document.querySelectorAll(
        'details.pcm-classnotes-scan-embed, details.pcm-uam-scan-collapse, details.pcm-kindle-scan'
      );
    }

    function applySectionState() {
      var openScans = scansExpanded();
      if (document.documentElement.classList.contains('pcm-kindle-mode') && isScanOnlyKindlePage()) {
        openScans = true;
      }
      scanDetailsNodes().forEach(function (d) {
        if (openScans) d.setAttribute('open', '');
        else d.removeAttribute('open');
      });
      /* Never blank a dedicated typed page / embed with the global Hide-typed flag. */
      var hideTyped = !typedExpanded() && !isTypedPrimaryPage();
      document.documentElement.classList.toggle('pcm-typed-hidden', hideTyped);
      refreshSectionButtons();
    }

    function refreshSectionButtons() {
      var openScans = scansExpanded();
      var showTyped = typedExpanded();
      document.querySelectorAll('[data-pcm-section="scan"]').forEach(function (b) {
        b.classList.toggle('active', openScans);
        b.classList.toggle('is-off', !openScans);
        b.setAttribute('aria-pressed', openScans ? 'true' : 'false');
        var label = b.querySelector('.pcm-layout-btn-text');
        if (label) label.textContent = openScans ? 'Hide scans' : 'Show scans';
        else b.textContent = openScans ? 'Scan ▴' : 'Scan ▾';
      });
      document.querySelectorAll('[data-pcm-section="typed"]').forEach(function (b) {
        b.classList.toggle('active', showTyped);
        b.classList.toggle('is-off', !showTyped);
        b.setAttribute('aria-pressed', showTyped ? 'true' : 'false');
        var label = b.querySelector('.pcm-layout-btn-text');
        if (label) label.textContent = showTyped ? 'Hide typed' : 'Show typed';
        else b.textContent = showTyped ? 'Typed ▴' : 'Typed ▾';
      });
    }

    function toggleSection(which) {
      if (which === 'scan') {
        localStorage.setItem(SCAN_KEY, scansExpanded() ? '0' : '1');
      } else {
        localStorage.setItem(TYPED_KEY, typedExpanded() ? '0' : '1');
      }
      applySectionState();
    }

    /* Keep the global state in sync when a single <details> is toggled by hand. */
    document.addEventListener('toggle', function (e) {
      var d = e.target;
      if (!d || !d.matches) return;
      if (!d.matches('details.pcm-classnotes-scan-embed, details.pcm-uam-scan-collapse, details.pcm-kindle-scan')) return;
      localStorage.setItem(SCAN_KEY, d.open ? '1' : '0');
      refreshSectionButtons();
    }, true);

    window.pcmApplySectionState = applySectionState;

    function afterMathJaxIdle(fn) {
      var go = function () {
        try { fn(); } catch (e) {}
      };
      if (window.MathJax && MathJax.startup && MathJax.startup.promise) {
        MathJax.startup.promise.then(go).catch(go);
        return;
      }
      var s = document.getElementById('MathJax-script');
      if (s) {
        var done = false;
        var once = function () {
          if (done) return;
          done = true;
          if (window.MathJax && MathJax.startup && MathJax.startup.promise) {
            MathJax.startup.promise.then(go).catch(go);
          } else go();
        };
        s.addEventListener('load', once);
        setTimeout(once, 2000);
        return;
      }
      setTimeout(go, 0);
    }

    function typesetMath(root) {
      var run = function () {
        if (!window.MathJax) return;
        try {
          var nodes = null;
          if (root) nodes = [root];
          else {
            var pads = document.querySelectorAll('.pcm-kindle-spread .pcm-classnotes-pad, .pcm-classnotes-pad');
            if (pads.length) nodes = Array.prototype.slice.call(pads);
          }
          /* Only clear nodes still in the document — avoid MathJax replaceChild(null) races */
          if (nodes && MathJax.typesetClear) {
            var live = nodes.filter(function (n) {
              return n && n.isConnected && !n.querySelector('mjx-container');
            });
            if (live.length) {
              try { MathJax.typesetClear(live); } catch (e1) {}
            }
          }
          var liveNodes = nodes ? nodes.filter(function (n) { return n && n.isConnected; }) : null;
          if (liveNodes && !liveNodes.length) return;
          if (MathJax.typesetPromise) return MathJax.typesetPromise(liveNodes || undefined);
          if (MathJax.typeset) MathJax.typeset(liveNodes || undefined);
        } catch (e) {}
      };
      afterMathJaxIdle(run);
      setTimeout(run, 400);
      setTimeout(run, 1400);
    }

    function ensureKindleLightbox() {
      var box = document.querySelector('.pcm-image-lightbox');
      if (box && box.dataset.pcmKindleNav === '1') return box;
      if (!box) {
        box = document.createElement('div');
        box.className = 'pcm-image-lightbox';
        box.setAttribute('role', 'dialog');
        box.setAttribute('aria-modal', 'true');
        box.setAttribute('aria-label', 'Full size scan');
        document.body.appendChild(box);
      }
      box.dataset.pcmKindleNav = '1';
      box.innerHTML =
        '<button type="button" class="pcm-image-lightbox-close" aria-label="Close">&times;</button>' +
        '<button type="button" class="pcm-image-lightbox__nav pcm-image-lightbox__prev" aria-label="Previous scan">‹</button>' +
        '<button type="button" class="pcm-image-lightbox__nav pcm-image-lightbox__next" aria-label="Next scan">›</button>' +
        '<div class="pcm-image-lightbox__meta"></div>';
      var imgEl = document.createElement('img');
      imgEl.alt = '';
      box.appendChild(imgEl);
      box.addEventListener('click', function (e) {
        if (e.target === box || e.target.classList.contains('pcm-image-lightbox-close')) closeKindleLightbox();
      });
      box.querySelector('.pcm-image-lightbox__prev').addEventListener('click', function (e) {
        e.preventDefault(); e.stopPropagation(); kindleLightboxStep(-1);
      });
      box.querySelector('.pcm-image-lightbox__next').addEventListener('click', function (e) {
        e.preventDefault(); e.stopPropagation(); kindleLightboxStep(1);
      });
      return box;
    }

    /* Point a scan URL at another page, keeping the width of the number it
       replaces: phase-book keys are __Page_072.png, class notes are page-72.png */
    function scanSrcForPage(src, pageNum) {
      return (src || '').replace(/(\d+)(\.png)(\?.*)?$/i, function (_, digits, ext, q) {
        var n = String(pageNum);
        while (n.length < digits.length) n = '0' + n;
        return n + ext + (q || '');
      });
    }

    function kindleLightboxScanSrc(pageNum) {
      var st = window.__pcmKindleLb;
      if (!st || !st.templateSrc) return null;
      return scanSrcForPage(st.templateSrc, pageNum);
    }

    function updateKindleLightboxUI() {
      var st = window.__pcmKindleLb;
      var box = document.querySelector('.pcm-image-lightbox');
      if (!st || !box) return;
      var img = box.querySelector('img');
      var src = kindleLightboxScanSrc(st.page);
      if (img && src) {
        img.src = src;
        img.alt = 'Scan page ' + st.page;
      }
      var meta = box.querySelector('.pcm-image-lightbox__meta');
      if (meta) meta.textContent = 'Scan p. ' + st.page + (st.max ? (' / ' + st.max) : '') + '  ·  ← → to browse';
      var prev = box.querySelector('.pcm-image-lightbox__prev');
      var next = box.querySelector('.pcm-image-lightbox__next');
      if (prev) prev.disabled = !(st.page > (st.min || 1));
      if (next) next.disabled = !(st.max && st.page < st.max);
      if (typeof window.pcmPrefetchNextScanPages === 'function') window.pcmPrefetchNextScanPages(2);
    }

    function kindleLightboxStep(delta) {
      var st = window.__pcmKindleLb;
      if (!st) return;
      var min = st.min || 1;
      var next = st.page + delta;
      if (next < min) return;
      if (st.max && next > st.max) return;
      st.page = next;
      updateKindleLightboxUI();
    }

    function openKindleLightbox(src, alt, pageNum) {
      var info = kindlePageInfo();
      var page = pageNum;
      if (typeof page !== 'number' || isNaN(page)) {
        var m = (alt || '').match(/(\d+)/);
        page = m ? parseInt(m[1], 10) : info.page;
      }
      window.__pcmKindleLb = {
        page: page,
        min: 1,
        max: info.max,
        templateSrc: src
      };
      var box = ensureKindleLightbox();
      box.classList.add('is-open');
      document.body.style.overflow = 'hidden';
      updateKindleLightboxUI();
    }

    function closeKindleLightbox() {
      var box = document.querySelector('.pcm-image-lightbox');
      if (!box) return;
      box.classList.remove('is-open');
      var img = box.querySelector('img');
      if (img) img.removeAttribute('src');
      document.body.style.overflow = '';
    }

    function bindKindleScanZoom() {
      if (window.__pcmKindleZoomBound) return;
      window.__pcmKindleZoomBound = true;
      document.addEventListener('click', function (e) {
        if (!document.documentElement.classList.contains('pcm-kindle-mode')) return;
        if (e.target.closest && e.target.closest('.pcm-image-lightbox__nav')) return;
        var img = e.target && e.target.closest && e.target.closest('.pcm-kindle-scan img.pcm-uam-scan-img');
        var zoomBtn = e.target && e.target.closest && e.target.closest('button.pcm-kindle-scan__zoom');
        if (!img && zoomBtn) {
          var det = zoomBtn.closest('.pcm-kindle-scan');
          img = det && det.querySelector('img.pcm-uam-scan-img');
        }
        if (!img) return;
        e.preventDefault();
        e.stopPropagation();
        var det2 = img.closest('.pcm-kindle-scan');
        var pageNum = NaN;
        if (det2 && det2.getAttribute('data-book-page')) pageNum = parseInt(det2.getAttribute('data-book-page'), 10);
        if (isNaN(pageNum) && img.getAttribute('data-book-page')) pageNum = parseInt(img.getAttribute('data-book-page'), 10);
        openKindleLightbox(img.currentSrc || img.src, img.alt, pageNum);
      }, true);
      document.addEventListener('keydown', function (e) {
        var box = document.querySelector('.pcm-image-lightbox.is-open');
        if (!box) return;
        if (e.key === 'Escape') {
          e.preventDefault(); e.stopPropagation(); closeKindleLightbox(); return;
        }
        if (e.key === 'ArrowLeft') { e.preventDefault(); e.stopPropagation(); kindleLightboxStep(-1); return; }
        if (e.key === 'ArrowRight') { e.preventDefault(); e.stopPropagation(); kindleLightboxStep(1); return; }
      }, true);
    }

    function makeKindleScanDetails(src, pageNum, openByDefault) {
      bindKindleScanZoom();
      var details = document.createElement('details');
      details.className = 'pcm-kindle-scan';
      details.setAttribute('data-book-page', String(pageNum));
      if (openByDefault !== false && scansExpanded()) details.open = true;
      var summary = document.createElement('summary');
      summary.textContent = 'Original scan — p. ' + pageNum;
      details.appendChild(summary);
      var hint = document.createElement('button');
      hint.type = 'button';
      hint.className = 'pcm-kindle-scan__zoom';
      hint.textContent = 'Click image to zoom (← → in zoom)';
      hint.addEventListener('click', function (e) {
        e.preventDefault();
        e.stopPropagation();
        openKindleLightbox(src, 'Scan page ' + pageNum, pageNum);
      });
      details.appendChild(hint);
      var fig = document.createElement('figure');
      fig.className = 'pcm-uam-scan-figure';
      var im = document.createElement('img');
      im.className = 'pcm-uam-scan-img';
      im.src = src;
      im.alt = 'Scan page ' + pageNum;
      im.loading = 'eager';
      im.decoding = 'async';
      im.title = 'Click to zoom';
      im.setAttribute('data-book-page', String(pageNum));
      fig.appendChild(im);
      details.appendChild(fig);
      return details;
    }

    function nextScanSrc(src) {
      var m = (src || '').match(/(\d+)(\.png)(\?.*)?$/i);
      if (!m) return src;
      return scanSrcForPage(src, parseInt(m[1], 10) + 1);
    }

    function resolveScanSrc(doc, pageNum, fallbackSrc) {
      var root = doc || document;
      var img = root.querySelector('.pcm-classnotes-scan-embed img.pcm-uam-scan-img, .pcm-uam-scan .pcm-uam-scan-figure img.pcm-uam-scan-img, .pcm-uam-scan-figure img.pcm-uam-scan-img');
      if (img && img.getAttribute('src')) return img.getAttribute('src');
      if (fallbackSrc && pageNum) {
        return scanSrcForPage(fallbackSrc, pageNum);
      }
      return null;
    }

    function fillKindleColumn(col, pageNum, scanSrc, padNode, opts) {
      opts = opts || {};
      col.appendChild(makeKindleScanDetails(scanSrc, pageNum, opts.scanOpen !== false));
      if (padNode) {
        padNode.id = padNode.id || ('pcm-kindle-typed-' + pageNum);
        var jump = document.createElement('a');
        jump.className = 'pcm-kindle-scan__zoom';
        jump.href = '#' + padNode.id;
        jump.textContent = '↓ Typed notes';
        col.appendChild(jump);
        col.appendChild(padNode);
        if (opts.typeset) typesetMath(padNode);
      }
    }

    function buildKindleSpread() {
      if (document.getElementById('pcmKindleSpread')) return;
      /* Wait for MathJax's first pass so moving the pad does not break replaceChild */
      afterMathJaxIdle(function () {
        if (document.getElementById('pcmKindleSpread')) return;
        try {
          var pad0 = document.querySelector('.main-content > .pcm-classnotes-pad, .pcm-classnotes-pad');
          if (pad0 && window.MathJax && MathJax.typesetClear) MathJax.typesetClear([pad0]);
        } catch (e0) {}
        buildKindleSpreadNow();
      });
    }

    function buildKindleSpreadNow() {
      if (document.getElementById('pcmKindleSpread')) return;
      var info = kindlePageInfo();
      var host = document.querySelector('.main-content');
      if (!host || isNaN(info.page)) return;

      var spread = document.createElement('div');
      spread.id = 'pcmKindleSpread';
      spread.className = 'pcm-kindle-spread';

      var left = document.createElement('div');
      left.className = 'pcm-kindle-page pcm-kindle-page--left';
      var leftLabel = document.createElement('span');
      leftLabel.className = 'pcm-kindle-page__label';
      leftLabel.textContent = 'p. ' + info.page;
      left.appendChild(leftLabel);

      var right = document.createElement('div');
      right.className = 'pcm-kindle-page pcm-kindle-page--right';
      var rightLabel = document.createElement('span');
      rightLabel.className = 'pcm-kindle-page__label';
      var hasRight = !isNaN(info.max) && info.page < info.max;
      rightLabel.textContent = hasRight ? ('p. ' + (info.page + 1)) : '—';
      right.appendChild(rightLabel);

      var scanSrc = resolveScanSrc(document, info.page, null);
      var pad = document.querySelector('.pcm-classnotes-pad');

      /* Hide original page chrome sources once we build the spread */
      var embed = document.querySelector('.pcm-classnotes-scan-embed');
      if (embed) {
        embed.classList.add('pcm-kindle-source-hidden');
        embed.setAttribute('data-kindle-hidden', '1');
      }
      var scanFig = document.querySelector('.pcm-uam-scan .pcm-uam-scan-figure, .pcm-uam-scan-collapse .pcm-uam-scan-figure');
      if (scanFig && !embed) {
        var wrap = scanFig.closest('.pcm-uam-scan-collapse, .pcm-uam-scan') || scanFig;
        wrap.classList.add('pcm-kindle-source-hidden');
        wrap.setAttribute('data-kindle-hidden', '1');
      }
      var typedIframe = document.querySelector('.pcm-scan-typed-embed');
      if (typedIframe) {
        typedIframe.classList.add('pcm-kindle-source-hidden');
        typedIframe.setAttribute('data-kindle-hidden', '1');
      }

      if (!scanSrc && !pad) return;

      function toTypedHref(href) {
        if (!href) return href;
        return href.replace('/scan/scan-page-', '/typed/typed-page-');
      }

      function loadKindleSide(col, pageNum, href, scanGuess, movePad) {
        var localPad = movePad ? pad : null;
        if (localPad && scanGuess) {
          fillKindleColumn(col, pageNum, scanGuess, localPad, { scanOpen: true });
          return Promise.resolve();
        }
        if (localPad && !scanGuess) {
          col.appendChild(localPad);
          return Promise.resolve();
        }
        var typedHref = toTypedHref(href) || href;
        if (!typedHref && scanGuess) {
          fillKindleColumn(col, pageNum, scanGuess, null, { scanOpen: true });
          return Promise.resolve();
        }
        if (!typedHref) {
          col.classList.add('pcm-kindle-page--empty');
          col.appendChild(document.createTextNode('End of notes'));
          return Promise.resolve();
        }
        var candidates = kindleFetchCandidates(typedHref);
        if (href && typedHref !== href) candidates = candidates.concat(kindleFetchCandidates(href));
        return fetchFirstOk(candidates)
          .then(function (r) { return r.text(); })
          .then(function (html) {
            var doc = new DOMParser().parseFromString(html, 'text/html');
            var nextPad = doc.querySelector('.pcm-classnotes-pad');
            var nextScan = resolveScanSrc(doc, pageNum, scanSrc) || scanGuess;
            if (!nextScan && !nextPad) {
              col.classList.add('pcm-kindle-page--empty');
              col.appendChild(document.createTextNode('End of notes'));
              return;
            }
            if (nextScan) {
              fillKindleColumn(col, pageNum, nextScan, nextPad ? document.importNode(nextPad, true) : null, { scanOpen: true, typeset: true });
            } else {
              var imported = document.importNode(nextPad, true);
              col.appendChild(imported);
              typesetMath(imported);
            }
          })
          .catch(function () {
            if (scanGuess) fillKindleColumn(col, pageNum, scanGuess, null, { scanOpen: true });
            else {
              col.classList.add('pcm-kindle-page--empty');
              col.appendChild(document.createTextNode('Could not load page'));
            }
          });
      }

      var twoUp = kindleTwoUpPreferred();
      spread.appendChild(left);
      if (twoUp) spread.appendChild(right);
      host.insertBefore(spread, host.firstChild);

      var curHref = kindleHrefForPage(info.page, info);
      var nextHref = hasRight ? kindleHrefForPage(info.page + 1, info) : null;
      var nextSrcGuess = scanSrc ? nextScanSrc(scanSrc) : null;

      loadKindleSide(left, info.page, curHref, scanSrc, true).then(function () {
        if (!twoUp) {
          typesetMath(spread);
          return;
        }
        if (!hasRight) {
          right.classList.add('pcm-kindle-page--empty');
          right.appendChild(document.createTextNode('End of notes'));
          spread.appendChild(right);
          typesetMath(spread);
          return;
        }
        spread.appendChild(right);
        return loadKindleSide(right, info.page + 1, nextHref, nextSrcGuess, false);
      }).then(function () {
        typesetMath(spread);
        applySectionState();
      });
    }

    function ensureKindleBar() {
      var existing = document.getElementById('pcmKindleBar');
      if (existing) existing.remove();
      var info = kindlePageInfo();
      var bar = document.createElement('div');
      bar.id = 'pcmKindleBar';
      bar.className = 'pcm-kindle-bar no-print';
      bar.setAttribute('role', 'navigation');
      bar.setAttribute('aria-label', 'Kindle mode');

      var leftPage = info.page;
      var twoUp = kindleTwoUpPreferred();
      var step = twoUp ? 2 : 1;
      var rightPage = (twoUp && !isNaN(info.max) && info.page < info.max) ? (info.page + 1) : null;
      var metaText = isNaN(leftPage)
        ? 'Kindle'
        : (rightPage
            ? ('p. ' + leftPage + '–' + rightPage + (isNaN(info.max) ? '' : (' / ' + info.max)))
            : ('p. ' + leftPage + (isNaN(info.max) ? '' : (' / ' + info.max))));

      var prevHref = null;
      var nextHref = null;
      if (!isNaN(leftPage)) {
        if (leftPage > 1) prevHref = kindleHrefForPage(Math.max(1, leftPage - step), info);
        if (!isNaN(info.max) && leftPage < info.max) nextHref = kindleHrefForPage(Math.min(info.max, leftPage + step), info);
      }

      /* Default: two-up when typed notes exist; 1-up on scan-only pages. */
      document.documentElement.classList.toggle('pcm-kindle-two-up', twoUp);
      document.documentElement.classList.toggle('pcm-kindle-one-up', !twoUp);

      var typedBtn = isScanOnlyKindlePage()
        ? ''
        : '<button type="button" class="pcm-kindle-bar__section" data-pcm-section="typed" title="Collapse/expand all typed notes (T)">Typed</button>';
      bar.innerHTML =
        (prevHref ? '<a class="pcm-kindle-bar__prev" href="' + prevHref + '" rel="prev" title="Previous spread">←</a>' : '<span class="pcm-kindle-bar__meta">·</span>') +
        '<span class="pcm-kindle-bar__meta">' + metaText + '</span>' +
        (nextHref ? '<a class="pcm-kindle-bar__next" href="' + nextHref + '" rel="next" title="Next spread">→</a>' : '<span class="pcm-kindle-bar__meta">·</span>') +
        '<button type="button" class="pcm-kindle-bar__section" data-pcm-section="scan" title="Collapse/expand all scans (B)">Scan</button>' +
        typedBtn +
        '<button type="button" class="pcm-kindle-bar__layout" title="Toggle 1 or 2 pages">1 / 2</button>' +
        '<button type="button" class="pcm-kindle-bar__exit" title="Exit Kindle mode (K)">Exit</button>';
      bar.querySelector('.pcm-kindle-bar__exit').addEventListener('click', function () {
        setKindle(false);
      });
      bar.querySelectorAll('.pcm-kindle-bar__section').forEach(function (b) {
        b.addEventListener('click', function () {
          toggleSection(b.getAttribute('data-pcm-section'));
        });
      });
      bar.querySelector('.pcm-kindle-bar__layout').addEventListener('click', function () {
        var root = document.documentElement;
        var nowTwo = root.classList.contains('pcm-kindle-two-up');
        if (nowTwo) {
          root.classList.remove('pcm-kindle-two-up');
          root.classList.add('pcm-kindle-one-up');
          localStorage.setItem(kindleTwoUpKey(), 'false');
        } else {
          root.classList.add('pcm-kindle-two-up');
          root.classList.remove('pcm-kindle-one-up');
          localStorage.setItem(kindleTwoUpKey(), 'true');
        }
        teardownKindleSpread();
        buildKindleSpread();
        ensureKindleBar();
      });
      document.body.appendChild(bar);
      refreshSectionButtons();

      if (!window.__pcmKindleArrowBound) {
        window.__pcmKindleArrowBound = true;
        document.addEventListener('keydown', function (e) {
          if (!document.documentElement.classList.contains('pcm-kindle-mode')) return;
          if (e.altKey || e.ctrlKey || e.metaKey) return;
          var activeEl = document.activeElement;
          if (activeEl && (activeEl.tagName === 'INPUT' || activeEl.tagName === 'TEXTAREA' || activeEl.isContentEditable)) return;
          var b = document.getElementById('pcmKindleBar');
          if (!b) return;
          if (e.key === 'ArrowLeft') {
            var p = b.querySelector('a[rel="prev"]');
            if (p) { e.preventDefault(); e.stopPropagation(); window.location.href = p.href; }
          } else if (e.key === 'ArrowRight') {
            var n = b.querySelector('a[rel="next"]');
            if (n) { e.preventDefault(); e.stopPropagation(); window.location.href = n.href; }
          } else if (e.key === 'Escape') {
            e.preventDefault();
            setKindle(false);
          }
        }, true);
      }
      return bar;
    }

    function setKindle(on) {
      kindleMode = !!on;
      localStorage.setItem('pcm-kindle-mode', kindleMode ? 'true' : 'false');
      if (kindleMode) {
        document.documentElement.classList.add('pcm-kindle-mode');
        document.body.classList.add('sidebar-collapsed', 'header-collapsed');
        buildKindleSpread();
        ensureKindleBar();
        btnKindle.classList.add('active');
        try {
          var url = new URL(window.location.href);
          if (url.searchParams.get('kindle') === '1') {
            url.searchParams.delete('kindle');
            window.history.replaceState({}, '', url.pathname + url.search + url.hash);
          }
        } catch (e) {}
      } else {
        teardownKindleSpread();
        closeKindleLightbox();
        document.documentElement.classList.remove('pcm-kindle-mode', 'pcm-kindle-one-up', 'pcm-kindle-two-up');
        btnKindle.classList.remove('active');
        var bar = document.getElementById('pcmKindleBar');
        if (bar) bar.remove();
        updateClasses();
      }
    }

    function updateClasses() {
      document.documentElement.classList.remove('pcm-sidebar-start-collapsed');
      if (kindleMode) {
        document.documentElement.classList.add('pcm-kindle-mode');
        document.body.classList.add('sidebar-collapsed', 'header-collapsed');
        btnKindle.classList.add('active');
        buildKindleSpread();
        ensureKindleBar();
        btnFocus.classList.remove('active');
        btnSidebar.classList.add('active');
        btnHeader.classList.add('active');
        return;
      }
      document.documentElement.classList.remove('pcm-kindle-mode');
      btnKindle.classList.remove('active');
      if (focusMode) {
        document.body.classList.add('sidebar-collapsed', 'header-collapsed');
        btnFocus.classList.add('active');
        btnSidebar.classList.add('active');
        btnHeader.classList.add('active');
      } else {
        btnFocus.classList.remove('active');
        
        if (sidebarCollapsed) {
          document.body.classList.add('sidebar-collapsed');
          btnSidebar.classList.add('active');
        } else {
          document.body.classList.remove('sidebar-collapsed');
          btnSidebar.classList.remove('active');
        }

        if (headerCollapsed) {
          document.body.classList.add('header-collapsed');
          btnHeader.classList.add('active');
        } else {
          document.body.classList.remove('header-collapsed');
          btnHeader.classList.remove('active');
        }
      }
      positionNavTab();
    }

    updateClasses();
    positionNavTab();
    /* Ensure MathJax runs on class-notes pads (Kindle may move them before MJX is ready) */
    typesetMath(document.querySelector('.pcm-kindle-spread') || document.querySelector('.pcm-classnotes-pad'));

    btnSidebar.addEventListener('click', function() {
      if (kindleMode) setKindle(false);
      if (focusMode) {
        focusMode = false;
        sidebarCollapsed = true;
        headerCollapsed = true;
      }
      sidebarCollapsed = !sidebarCollapsed;
      localStorage.setItem('pcm-sidebar-collapsed', sidebarCollapsed);
      localStorage.setItem('pcm-focus-mode', 'false');
      updateClasses();
    });

    btnHeader.addEventListener('click', function() {
      if (kindleMode) setKindle(false);
      if (focusMode) {
        focusMode = false;
        sidebarCollapsed = true;
        headerCollapsed = true;
      }
      headerCollapsed = !headerCollapsed;
      localStorage.setItem('pcm-header-collapsed', headerCollapsed);
      localStorage.setItem('pcm-focus-mode', 'false');
      updateClasses();
    });

    btnFocus.addEventListener('click', function() {
      if (kindleMode) setKindle(false);
      focusMode = !focusMode;
      if (focusMode) {
        sidebarCollapsed = true;
        headerCollapsed = true;
      } else {
        sidebarCollapsed = false;
        headerCollapsed = false;
      }
      localStorage.setItem('pcm-sidebar-collapsed', sidebarCollapsed);
      localStorage.setItem('pcm-header-collapsed', headerCollapsed);
      localStorage.setItem('pcm-focus-mode', focusMode);
      updateClasses();
    });

    btnDark.addEventListener('click', function () {
      applyDark(false, false);
    });

    btnKindle.addEventListener('click', function () {
      setKindle(!kindleMode);
    });

    btnScans.addEventListener('click', function () { toggleSection('scan'); });
    btnTyped.addEventListener('click', function () { toggleSection('typed'); });

    applySectionState();

    document.addEventListener('keydown', function(e) {
      if (e.altKey || e.ctrlKey || e.metaKey) return;
      
      var activeEl = document.activeElement;
      if (activeEl && (activeEl.tagName === 'INPUT' || activeEl.tagName === 'TEXTAREA' || activeEl.isContentEditable)) {
        return;
      }

      var key = e.key.toLowerCase();
      if (key === 's') {
        btnSidebar.click();
      } else if (key === 'm') {
        btnMenu.click();
      } else if (key === 'h') {
        btnHeader.click();
      } else if (key === 'f') {
        btnFocus.click();
      } else if (key === 'k') {
        btnKindle.click();
      } else if (key === 'b') {
        toggleSection('scan');
      } else if (key === 't') {
        toggleSection('typed');
      }
    });
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', initLayoutControls);
  } else {
    initLayoutControls();
  }
})();

(function () {
  var inFrame = false;
  try { inFrame = window.self !== window.top; } catch (e) { inFrame = true; }
  var embedQs = /(?:\?|&)embed=1(?:&|$)/.test(window.location.search);
  if (inFrame || embedQs) {
    document.documentElement.classList.add('pcm-typed-iframe-embed');
  }

  /* When embedded, report content height to the parent so the iframe can grow
     to fit (no inner scrollbar). Uses postMessage; same-origin only. */
  if (inFrame) {
    var sendHeight = function () {
      var h = Math.max(
        document.documentElement.scrollHeight,
        document.body ? document.body.scrollHeight : 0
      );
      try { window.parent.postMessage({ pcmScanTypedHeight: h }, '*'); } catch (e) {}
    };
    var scheduled = false;
    var ping = function () {
      if (scheduled) return;
      scheduled = true;
      window.requestAnimationFrame(function () { scheduled = false; sendHeight(); });
    };
    window.addEventListener('load', ping);
    window.addEventListener('resize', ping);
    document.addEventListener('DOMContentLoaded', ping);
    if (window.ResizeObserver) {
      var ro = new ResizeObserver(ping);
      if (document.body) ro.observe(document.body);
      else document.addEventListener('DOMContentLoaded', function () { ro.observe(document.body); });
    }
    /* MathJax/KaTeX and images can change height after load */
    window.setTimeout(ping, 400);
    window.setTimeout(ping, 1500);
  }

  /* Parent side: resize any inline typed iframes to their reported height. */
  if (!inFrame) {
    window.addEventListener('message', function (ev) {
      var data = ev && ev.data;
      if (!data || typeof data.pcmScanTypedHeight !== 'number') return;
      var frames = document.querySelectorAll('iframe.pcm-scan-typed-iframe');
      for (var i = 0; i < frames.length; i++) {
        if (frames[i].contentWindow === ev.source) {
          if (frames[i].closest('.pcm-scan-typed-embed--hub')) break;
          frames[i].style.height = (data.pcmScanTypedHeight + 8) + 'px';
          break;
        }
      }
    });
  }
})();

/* "Missed in class notes" one-pager: expand-all + deep-link auto-expand.
   Each card gets a stable id (#p27, #q98 …) derived from the typed-page link
   inside its source cite, so a typed page can link straight to its card. */
(function () {
  function boxes() {
    return Array.prototype.slice.call(
      document.querySelectorAll('.pcm-missed-grid .notebook-theory-box, .pcm-missed-grid .notebook-jeepyq-box')
    );
  }
  function assignIds() {
    var used = {};
    boxes().forEach(function (box) {
      if (box.id) { used[box.id] = true; return; }
      var link = box.querySelector('.pcm-notes-insert__src a[href*="typed-page-"]');
      var m = link && link.getAttribute('href').match(/typed-page-(\d+)/);
      if (!m) return;
      var base = 'p' + m[1], id = base, i = 2;
      while (used[id]) { id = base + '-' + (i++); }
      box.id = id;
      used[id] = true;
    });
  }
  function detailsIn(box) {
    return box.querySelector('details.pcm-missed-more');
  }
  function initExpandAll() {
    var btn = document.querySelector('.pcm-missed-expand-all');
    if (!btn) return;
    btn.addEventListener('click', function () {
      var expand = btn.getAttribute('data-state') !== 'expanded';
      boxes().forEach(function (box) {
        var d = detailsIn(box);
        if (d) { if (expand) d.setAttribute('open', ''); else d.removeAttribute('open'); }
      });
      btn.setAttribute('data-state', expand ? 'expanded' : 'collapsed');
      btn.setAttribute('aria-expanded', expand ? 'true' : 'false');
      btn.textContent = expand ? 'Collapse all' : 'Expand all';
    });
  }
  function initPrint() {
    var btn = document.querySelector('.pcm-missed-print');
    if (!btn) return;
    /* Remember which cards the reader had open so we can restore after print */
    var priorOpen = null;
    function restore() {
      document.body.classList.remove('pcm-missed-print-mode');
      if (!priorOpen) return;
      boxes().forEach(function (box, i) {
        var d = detailsIn(box);
        if (!d) return;
        if (priorOpen[i]) d.setAttribute('open', ''); else d.removeAttribute('open');
      });
      priorOpen = null;
    }
    btn.addEventListener('click', function () {
      priorOpen = boxes().map(function (box) {
        var d = detailsIn(box);
        return d ? d.hasAttribute('open') : false;
      });
      boxes().forEach(function (box) {
        var d = detailsIn(box);
        if (d) d.setAttribute('open', '');
      });
      document.body.classList.add('pcm-missed-print-mode');
      window.addEventListener('afterprint', restore, { once: true });
      window.print();
    });
  }
  function focusFromHash() {
    var id = (window.location.hash || '').replace(/^#/, '');
    if (!id) return;
    var box = document.getElementById(id);
    if (!box || !box.classList.contains('notebook-theory-box') && !box.classList.contains('notebook-jeepyq-box')) return;
    var d = detailsIn(box);
    if (d) d.setAttribute('open', '');
    box.classList.remove('pcm-missed-target');
    /* reflow so the animation restarts if the same card is re-targeted */
    void box.offsetWidth;
    box.classList.add('pcm-missed-target');
    box.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }
  function init() {
    if (!document.querySelector('.pcm-missed-grid')) return;
    assignIds();
    initExpandAll();
    initPrint();
    focusFromHash();
    window.addEventListener('hashchange', focusFromHash);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
