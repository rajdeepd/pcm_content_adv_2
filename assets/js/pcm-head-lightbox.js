/* Extracted from _includes/head_custom.html to keep per-page HTML small (GitHub Pages 1GB artifact limit). */
  (function () {
    var mermaidReady = false;

    function initMermaid() {
      if (typeof mermaid === 'undefined') return;
      if (!mermaidReady) {
        mermaid.initialize({
          startOnLoad: false,
          theme: document.documentElement.classList.contains('pcm-dark') ? 'dark' : 'default',
          flowchart: {
            useMaxWidth: true,
            htmlLabels: true,
            curve: 'basis'
          }
        });
        mermaidReady = true;
      }
    }

    function convertMermaidCodeBlocks() {
      document.querySelectorAll('pre > code.language-mermaid').forEach(function (block) {
        var pre = block.closest('pre');
        if (!pre || pre.dataset.mermaidConverted === 'true') return;
        var div = document.createElement('div');
        div.className = 'mermaid';
        div.textContent = block.textContent.trim();
        pre.dataset.mermaidConverted = 'true';
        pre.parentNode.replaceChild(div, pre);
      });
    }

    function renderMermaidDiagrams() {
      initMermaid();
      convertMermaidCodeBlocks();

      var pending = Array.prototype.filter.call(
        document.querySelectorAll('.mermaid'),
        function (el) { return !el.querySelector('svg'); }
      );

      if (!pending.length) return;

      mermaid.run({ nodes: pending }).catch(function (err) {
        console.error('Mermaid render failed:', err);
      });
    }

    document.addEventListener('DOMContentLoaded', renderMermaidDiagrams);
    /* Re-render after bfcache restore or Jekyll LiveReload partial refresh */
    window.addEventListener('pageshow', renderMermaidDiagrams);
    document.addEventListener('liveReload', renderMermaidDiagrams);
  })();

  /* Booklet scan viewer — arrow-key page turns */
  document.addEventListener('keydown', function (e) {
    if (e.altKey || e.ctrlKey || e.metaKey || e.shiftKey) return;
    var tag = (e.target && e.target.tagName) ? e.target.tagName.toLowerCase() : '';
    if (tag === 'input' || tag === 'textarea' || tag === 'select' || (e.target && e.target.isContentEditable)) return;

    /* Support navigation from within iframe to the parent window */
    try {
      var inFrame = window.self !== window.top;
      if (inFrame) {
        var parentNav = window.parent.document.querySelector('.pcm-uam-scan-nav');
        if (parentNav) {
          var parentLink = null;
          if (e.key === 'ArrowLeft') parentLink = parentNav.querySelector('a[rel="prev"]');
          if (e.key === 'ArrowRight') parentLink = parentNav.querySelector('a[rel="next"]');
          if (parentLink) {
            e.preventDefault();
            window.parent.location.href = parentLink.href;
            return;
          }
        }
      }
    } catch (err) {
      /* cross-origin fallback */
    }

    var nav = document.querySelector('.pcm-uam-scan-nav');
    if (!nav) return;
    var link = null;
    if (e.key === 'ArrowLeft') link = nav.querySelector('a[rel="prev"]');
    if (e.key === 'ArrowRight') link = nav.querySelector('a[rel="next"]');
    if (link) {
      e.preventDefault();
      window.location.href = link.href;
    }
  });

  /* Click-to-expand figures (booklet zoomable images) */
  (function () {
    var lightbox = null;
    var lightboxImg = null;

    function ensureLightbox() {
      if (lightbox) return;
      lightbox = document.createElement('div');
      lightbox.className = 'pcm-image-lightbox';
      lightbox.setAttribute('role', 'dialog');
      lightbox.setAttribute('aria-modal', 'true');
      lightbox.setAttribute('aria-label', 'Full size image');
      lightbox.innerHTML = '<button type="button" class="pcm-image-lightbox-close" aria-label="Close">&times;</button>';
      lightboxImg = document.createElement('img');
      lightboxImg.alt = '';
      lightbox.appendChild(lightboxImg);
      document.body.appendChild(lightbox);

      lightbox.addEventListener('click', function (e) {
        if (e.target === lightbox || e.target.classList.contains('pcm-image-lightbox-close')) {
          closeLightbox();
        }
      });
      lightbox.querySelector('.pcm-image-lightbox-close').addEventListener('click', closeLightbox);
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape' && lightbox.classList.contains('is-open')) closeLightbox();
      });
    }

    function openLightbox(src, alt) {
      ensureLightbox();
      lightboxImg.src = src;
      lightboxImg.alt = alt || '';
      lightbox.classList.add('is-open');
      document.body.style.overflow = 'hidden';
    }

    function closeLightbox() {
      if (!lightbox) return;
      lightbox.classList.remove('is-open');
      lightboxImg.removeAttribute('src');
      document.body.style.overflow = '';
    }

    document.addEventListener('click', function (e) {
      var btn = e.target.closest('.booklet-figure-zoom-btn');
      if (!btn) return;
      e.preventDefault();
      var img = btn.querySelector('img');
      if (!img) return;
      openLightbox(btn.getAttribute('data-full') || img.currentSrc || img.src, img.alt);
    });
  })();
