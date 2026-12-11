(function () {
  if (window.__pcmNavDockInit) return;
  window.__pcmNavDockInit = true;

  var css = document.createElement('style');
  css.id = 'pcm-nav-dock-css';
  css.textContent = [
    '.pcm-nav-hide-btn{flex:0 0 auto;margin:0.2rem 0.7rem 0.55rem auto;padding:0.28rem 0.55rem;border:1px solid rgba(122,78,0,0.28);border-radius:6px;background:rgba(255,255,255,0.55);color:#7a4e00;font:700 11px/1.1 system-ui,-apple-system,sans-serif;letter-spacing:0.04em;text-transform:uppercase;cursor:pointer;white-space:nowrap;}',
    '.pcm-nav-hide-btn:hover{background:rgba(255,255,255,0.85);}',
    '.side-bar .site-nav.nav-open,.side-bar .site-nav{display:flex!important;flex-direction:column;}',
    '@media (max-width:49.99rem){ .side-bar .site-nav:not(.nav-open){display:none!important;} }',
    '.pcm-nav-claude-list{order:-1;margin:0;padding:0.15rem 0 0.35rem;border-bottom:1px solid #e2e8f0;}',
    '.pcm-nav-claude-list .pcm-nav-claude-link{display:flex;align-items:center;width:100%;margin:0;padding:0.5rem 1rem;border:0;background:transparent;color:#4c1d95;font:700 14px/1.3 system-ui,-apple-system,sans-serif;text-align:left;cursor:pointer;}',
    '.pcm-nav-claude-list .pcm-nav-claude-link:hover,.pcm-nav-claude-list .pcm-nav-claude-link.active{background:#ede9fe;}',
    '.side-bar .site-header{position:relative;}',
    'body.sidebar-collapsed .side-bar{display:none!important;}',
    'body.sidebar-collapsed .main{margin-left:20px!important;}',
    '#pcmSidebarEdgeTab.pcm-sidebar-tab{display:flex!important;width:2.4rem;background:#ffe08a;color:#7a4e00;border:1px solid #e6c15a;}',
    '@media (max-width:49.99rem){ #pcmSidebarEdgeTab.pcm-sidebar-tab{display:none!important;} body.sidebar-collapsed #pcmSidebarEdgeTab.pcm-sidebar-tab{display:flex!important;} }',
    'html.pcm-kindle-mode .pcm-nav-hide-btn,html.pcm-kindle-mode .pcm-nav-claude-list,html.pcm-kindle-mode #pcmSidebarEdgeTab{display:none!important;}'
  ].join('');
  document.head.appendChild(css);

  function toggleSidebar() {
    var btn = document.getElementById('pcmToggleSidebar');
    if (btn) {
      btn.click();
      return;
    }
    var on = !document.body.classList.contains('sidebar-collapsed');
    document.body.classList.toggle('sidebar-collapsed', on);
    try { localStorage.setItem('pcm-sidebar-collapsed', on ? 'true' : 'false'); } catch (e) {}
    placeTab();
  }

  function placeTab() {
    var tab = document.getElementById('pcmSidebarEdgeTab');
    if (!tab) return;
    var collapsed = document.body.classList.contains('sidebar-collapsed')
      || document.documentElement.classList.contains('pcm-sidebar-start-collapsed');
    var sb = document.querySelector('.side-bar');
    if (collapsed || !sb || getComputedStyle(sb).display === 'none') {
      tab.style.left = '0.55rem';
      tab.title = 'Show navigation (S)';
    } else {
      tab.style.left = Math.max(0, Math.round(sb.getBoundingClientRect().right) - 4) + 'px';
      tab.title = 'Hide navigation (S)';
    }
    clearNavTabOverlap();
  }

  // The tab hangs into the article. Push the text right until it clears the tab.
  function clearNavTabOverlap() {
    var tab = document.getElementById('pcmSidebarEdgeTab');
    var wrap = document.querySelector('.main-content-wrap');
    if (!wrap) return;
    wrap.style.paddingLeft = '';
    if (!tab || getComputedStyle(tab).display === 'none') return;
    var gap = 16;
    var tabRight = tab.getBoundingClientRect().right;
    var wr = wrap.getBoundingClientRect();
    var pad = parseFloat(getComputedStyle(wrap).paddingLeft) || 0;
    var need = tabRight + gap - (wr.left + pad);
    if (need > 1) wrap.style.paddingLeft = Math.ceil(pad + need) + 'px';
  }
  window.pcmClearNavTabOverlap = clearNavTabOverlap;

  function clickClaudeFab() {
    var fab = document.getElementById('pcmClaudeFab');
    if (fab) fab.click();
  }

  function syncClaudeButtons(open) {
    document.querySelectorAll('#pcmNavClaudeLink, #pcmToggleClaude').forEach(function (el) {
      el.classList.toggle('active', !!open);
      el.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  function addHeaderButton() {
    if (document.getElementById('pcmNavHideBtn')) return;
    var header = document.querySelector('.side-bar .site-header');
    if (!header) return;
    var btn = document.createElement('button');
    btn.id = 'pcmNavHideBtn';
    btn.type = 'button';
    btn.className = 'pcm-nav-hide-btn no-print';
    btn.title = 'Hide left navigation (S)';
    btn.textContent = 'Hide nav';
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      e.stopPropagation();
      toggleSidebar();
    });
    var hamburger = header.querySelector('.site-button');
    if (hamburger) header.insertBefore(btn, hamburger);
    else header.appendChild(btn);
  }

  function addSidebarNavItem() {
    if (document.getElementById('pcmNavClaudeLink')) return;
    var nav = document.querySelector('.side-bar .site-nav');
    if (!nav) return;
    var ul = document.createElement('ul');
    ul.className = 'nav-list pcm-nav-claude-list no-print';
    var li = document.createElement('li');
    li.className = 'nav-list-item';
    var btn = document.createElement('button');
    btn.id = 'pcmNavClaudeLink';
    btn.type = 'button';
    btn.className = 'pcm-nav-claude-link';
    btn.title = 'Claude tutor (Anthropic cloud, this laptop only)';
    btn.setAttribute('aria-controls', 'pcmClaudePanel');
    btn.setAttribute('aria-expanded', 'false');
    btn.textContent = 'Claude';
    btn.addEventListener('click', function (e) {
      e.preventDefault();
      e.stopPropagation();
      clickClaudeFab();
    });
    li.appendChild(btn);
    ul.appendChild(li);
    nav.appendChild(ul);
  }

  function boot() {
    addHeaderButton();
    addSidebarNavItem();
    var tab = document.getElementById('pcmSidebarEdgeTab');
    if (tab && !tab.dataset.pcmDockBound) {
      tab.dataset.pcmDockBound = '1';
      tab.addEventListener('click', function () { setTimeout(placeTab, 0); });
    }
    placeTab();
    window.addEventListener('resize', placeTab);
    if (!window.__pcmNavTabObs) {
      window.__pcmNavTabObs = new MutationObserver(function () { placeTab(); });
      window.__pcmNavTabObs.observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
      window.__pcmNavTabObs.observe(document.body, { attributes: true, attributeFilter: ['class'] });
    }
    document.addEventListener('pcm-claude-ui', function (ev) {
      syncClaudeButtons(!!(ev.detail && ev.detail.open));
    });
    var panel = document.getElementById('pcmClaudePanel');
    syncClaudeButtons(!!(panel && !panel.hidden && panel.classList.contains('is-open')));
  }

  function chemPh3ScanPrefix() {
    var m = location.pathname.match(/^(.*\/chemistry\/phase3\/phase-book\/scan\/)/);
    return m ? m[1] : null;
  }

  function chemPh3EnhanceNav(api) {
    if (!api || !api.resolve) return;
    window.pcmChemPh3ResolvePage = api.resolve;
    var prefix = chemPh3ScanPrefix();
    document.querySelectorAll('.pcm-uam-scan-nav a[rel="prev"], .pcm-uam-scan-nav a[rel="next"]').forEach(function (a) {
      var hm = (a.getAttribute('href') || '').match(/scan-page-(\d+)/);
      if (!hm) return;
      var book = api.scanToBook[hm[1]];
      if (!book) return;
      a.textContent = a.getAttribute('rel') === 'next' ? (book + ' →') : ('← ' + book);
    });
    try {
      var q = new URLSearchParams(location.search).get('p') || new URLSearchParams(location.search).get('goto');
      if (q && prefix) {
        var n = api.resolve(q);
        var dest = n ? (prefix + 'scan-page-' + n + '/') : null;
        if (dest && location.pathname.replace(/\/?$/, '/') !== dest.replace(/\/?$/, '/')) {
          location.replace(dest);
        }
      }
    } catch (e) {}
    var bar = document.getElementById('pcmKindleBar');
    if (bar && prefix && !bar.querySelector('.pcm-kindle-bar__jump')) {
      var form = document.createElement('form');
      form.className = 'pcm-kindle-bar__jump';
      form.setAttribute('role', 'search');
      form.innerHTML = '<label class="pcm-kindle-bar__meta" for="pcm-kindle-goto">Go</label>'
        + '<input id="pcm-kindle-goto" class="pcm-uam-page-jump__input pcm-uam-page-jump__input--book" type="text" inputmode="decimal" placeholder="9.1" aria-label="Book page such as 9.1" />'
        + '<button type="submit" class="pcm-kindle-bar__exit">Go</button>';
      form.addEventListener('submit', function (ev) {
        ev.preventDefault();
        var n = api.resolve(form.querySelector('input').value);
        if (!n) return;
        location.href = prefix + 'scan-page-' + n + '/' + (/\bkindle=1\b/.test(location.search) ? '?kindle=1' : '?kindle=1');
      });
      var exit = bar.querySelector('.pcm-kindle-bar__exit');
      if (exit) bar.insertBefore(form, exit);
      else bar.appendChild(form);
    }
  }

  function bootChemPh3() {
    if (!/\/chemistry\/phase3\/phase-book\//.test(location.pathname)) return;
    function run() { chemPh3EnhanceNav(window.pcmChemPh3Pages); }
    if (window.pcmChemPh3Pages) { run(); return; }
    var s = document.createElement('script');
    s.src = '/pcm_content_adv_2/assets/js/pcm-chemph3-pages.js';
    s.onload = run;
    document.head.appendChild(s);
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', boot);
    document.addEventListener('DOMContentLoaded', bootChemPh3);
  } else {
    boot();
    bootChemPh3();
  }
  window.addEventListener('load', function () {
    addHeaderButton();
    addSidebarNavItem();
    placeTab();
  });
})();
