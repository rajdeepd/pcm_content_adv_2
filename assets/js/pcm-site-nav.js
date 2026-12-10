/* Fill the sidebar from the shared /assets/site-nav.html (see _includes/components/sidebar.html).
   Runs synchronously right after the empty <nav id="site-nav">: a cached copy of the current
   build's nav is inserted before just-the-docs' ready handler, which then marks the active
   page as usual; otherwise the nav is fetched and the active page is marked here. */
(function () {
  var nav = document.getElementById('site-nav');
  if (!nav) return;
  var src = nav.getAttribute('data-pcm-nav-src');
  var KEY = 'pcm-site-nav';

  function fill(html) {
    var t = document.createElement('template');
    t.innerHTML = html;
    var fetched = t.content.querySelector('#site-nav');
    // prepend, so items other scripts append (the Claude link) stay last
    nav.insertAdjacentHTML('afterbegin', fetched ? fetched.innerHTML : html);
  }

  // same lookup as just-the-docs navLink(): pathname with or without trailing / or .html
  function currentLink() {
    var p = document.location.pathname;
    var a = nav.querySelector('a[href="' + p + '"]');
    if (a) return a;
    if (p.endsWith('/') && p !== '/') p = p.slice(0, -1);
    if (p === '/') return null;
    return nav.querySelector('a[href="' + p + '"], a[href="' + p + '/"], a[href="' + p + '.html"]');
  }

  function activate() {
    var link = currentLink();
    if (!link) return;
    link.classList.add('active');
    for (var el = link; el && el !== nav; el = el.parentNode) {
      if (el.classList && el.classList.contains('nav-list-item')) el.classList.add('active');
    }
    link.scrollIntoView({ block: 'center' });
    link.removeAttribute('href');
  }

  try {
    var cached = JSON.parse(localStorage.getItem(KEY) || 'null');
    if (cached && cached.src === src) { fill(cached.html); return; }
  } catch (e) {}

  fetch(src).then(function (r) {
    if (!r.ok) throw new Error(r.status);
    return r.text();
  }).then(function (html) {
    fill(html);
    activate();
    try { localStorage.setItem(KEY, JSON.stringify({ src: src, html: html })); } catch (e) {}
  }).catch(function () {});
})();
