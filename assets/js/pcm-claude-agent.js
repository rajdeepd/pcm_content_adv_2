/* Extracted from _includes/pcm_claude_agent.html (per-page HTML size). */
(function () {
  var KEY = "pcm-claude-api-key";
  var MODEL = "pcm-claude-model";
  var USE_PAGE = "pcm-claude-use-page";
  var USE_SITE = "pcm-claude-use-site";
  var USE_SCAN = "pcm-claude-use-scan";
  var FS = "pcm-claude-fs";
  var OPEN = "pcm-claude-open";
  var STORE = "pcm-claude-store";
  var SPLIT = "pcm-claude-split-w";
  var MAX_ATTACH = 4;
  var MAX_SESSIONS = 24;
  var root = document.getElementById("pcmClaudeAgent");
  if (!root) return;
  root.hidden = false;

  var fab = document.getElementById("pcmClaudeFab");
  var splitEl = document.getElementById("pcmClaudeSplit");
  var dot = document.getElementById("pcmClaudeFabDot");
  var panel = document.getElementById("pcmClaudePanel");
  var settings = document.getElementById("pcmClaudeSettings");
  var log = document.getElementById("pcmClaudeLog");
  var form = document.getElementById("pcmClaudeForm");
  var input = document.getElementById("pcmClaudeInput");
  var send = document.getElementById("pcmClaudeSend");
  var stopBtn = document.getElementById("pcmClaudeStop");
  if (!stopBtn && send && send.parentNode) {
    stopBtn = document.createElement("button");
    stopBtn.type = "button";
    stopBtn.className = "pcm-claude-btn pcm-claude-btn--stop";
    stopBtn.id = "pcmClaudeStop";
    stopBtn.hidden = true;
    stopBtn.textContent = "Stop";
    send.parentNode.insertBefore(stopBtn, send.nextSibling);
  }
  var fileInput = document.getElementById("pcmClaudeFile");
  var pendingBox = document.getElementById("pcmClaudePending");
  var keyInput = document.getElementById("pcmClaudeKey");
  var modelSel = document.getElementById("pcmClaudeModel");
  var usePage = document.getElementById("pcmClaudeUsePage");
  var useScan = document.getElementById("pcmClaudeUseScan");
  var useSite = document.getElementById("pcmClaudeUseSite");
  var keyStatus = document.getElementById("pcmClaudeKeyStatus");
  var fsBtn = document.getElementById("pcmClaudeFsBtn");
  var histBtn = document.getElementById("pcmClaudeHistBtn");
  var histBox = document.getElementById("pcmClaudeHistory");
  var histList = document.getElementById("pcmClaudeHistoryList");
  var history = [];
  var pending = [];
  var quotes = [];
  var pageRefs = [];
  var searchDocs = null;
  var searchLoading = null;
  var busy = false;
  var askGen = 0;
  var sessionId = "";
  var replaying = false;
  var abortCtl = null;
  var svgFigSeq = 0;

  function isLocalHost() {
    var h = location.hostname;
    return h === "127.0.0.1" || h === "localhost" || h === "[::1]";
  }
  function idbOpen() {
    return new Promise(function (resolve, reject) {
      var req = indexedDB.open("pcm-claude", 1);
      req.onupgradeneeded = function () {
        if (!req.result.objectStoreNames.contains("kv")) req.result.createObjectStore("kv");
      };
      req.onsuccess = function () { resolve(req.result); };
      req.onerror = function () { reject(req.error); };
    });
  }
  function idbGet(key) {
    return idbOpen().then(function (db) {
      return new Promise(function (resolve, reject) {
        var r = db.transaction("kv", "readonly").objectStore("kv").get(key);
        r.onsuccess = function () { resolve(r.result); };
        r.onerror = function () { reject(r.error); };
      });
    });
  }
  function idbSet(key, val) {
    return idbOpen().then(function (db) {
      return new Promise(function (resolve, reject) {
        var tx = db.transaction("kv", "readwrite");
        tx.objectStore("kv").put(val, key);
        tx.oncomplete = function () { resolve(); };
        tx.onerror = function () { reject(tx.error); };
      });
    });
  }
  function pageSvgTargets() {
    var out = [];
    var seen = {};
    document.querySelectorAll("img.pcm-classnotes-fig-svg, .pcm-classnotes-visual-panel[data-panel='drawn'] img, main img[src*='.svg']").forEach(function (img) {
      if (img.closest(".pcm-claude-agent")) return;
      var src = img.getAttribute("src") || "";
      if (!/\.svg(\?|$)/i.test(src)) return;
      var name = decodeURIComponent(src.split("/").pop().split("?")[0] || "");
      if (!name || seen[name]) return;
      seen[name] = 1;
      out.push({ name: name, src: src, img: img });
    });
    return out;
  }
  function chooseSvgTarget(targets) {
    if (!targets.length) return null;
    if (targets.length === 1) {
      return window.confirm("Replace " + targets[0].name + " on this page with this SVG?") ? targets[0] : null;
    }
    var lines = targets.map(function (t, i) { return (i + 1) + ". " + t.name; }).join("\n");
    var n = parseInt(window.prompt("Overwrite which page figure?\n" + lines, "1"), 10);
    if (isNaN(n) || n < 1 || n > targets.length) return null;
    return targets[n - 1];
  }
  function setSvgStatus(box, text) {
    var el = box.querySelector(".pcm-claude-svg-status");
    if (el) el.textContent = text || "";
  }
  function previewPageFigure(target, svg) {
    try {
      var url = URL.createObjectURL(new Blob([svg], { type: "image/svg+xml" }));
      target.img.src = url;
    } catch (e) {}
    var vis = target.img.closest("[data-pcm-fig-toggle]");
    if (vis) {
      var drawnBtn = vis.querySelector('[data-mode="drawn"]');
      if (drawnBtn) drawnBtn.click();
    }
  }
  function ensureFigDir() {
    return idbGet("figDir").catch(function () { return null; }).then(function (dir) {
      if (!dir) return null;
      return dir.queryPermission({ mode: "readwrite" }).then(function (p) {
        if (p === "granted") return dir;
        return dir.requestPermission({ mode: "readwrite" }).then(function (p2) {
          return p2 === "granted" ? dir : null;
        });
      }).catch(function () { return null; });
    }).then(function (dir) {
      if (dir) return dir;
      if (!window.showDirectoryPicker) return null;
      return window.showDirectoryPicker({ id: "pcm-claude-figs", mode: "readwrite" }).then(function (picked) {
        return idbSet("figDir", picked).then(function () { return picked; });
      });
    });
  }
  function writeSvgToHandle(handle, svg) {
    return handle.createWritable().then(function (w) {
      return w.write(new Blob([svg], { type: "image/svg+xml" })).then(function () { return w.close(); });
    });
  }
  function replacePageSvg(box) {
    var code = box.querySelector(".pcm-claude-svg-raw code");
    var svg = code ? code.textContent : "";
    if (!svg) {
      setSvgStatus(box, "No SVG to write.");
      return;
    }
    var targets = pageSvgTargets();
    var target = chooseSvgTarget(targets);
    if (!target && targets.length) return;
    var filename = target ? target.name : "claude-figure.svg";
    if (target) previewPageFigure(target, svg);
    setSvgStatus(box, "Writing " + filename + "…");
    var done = function (ok, extra) {
      setSvgStatus(box, ok
        ? "Replaced " + filename + (extra ? " — " + extra : "") + "."
        : (extra || "Could not write the file. Use Download and drop it into images/."));
    };
    ensureFigDir().then(function (dir) {
      if (!dir) throw new Error("no-dir");
      return dir.getFileHandle(filename, { create: true }).then(function (fh) {
        return writeSvgToHandle(fh, svg);
      });
    }).then(function () {
      done(true, "folder remembered");
    }).catch(function (err) {
      if (err && err.name === "AbortError") {
        setSvgStatus(box, "Cancelled.");
        return;
      }
      if (!window.showSaveFilePicker) {
        done(false);
        return;
      }
      return window.showSaveFilePicker({
        suggestedName: filename,
        types: [{ description: "SVG figure", accept: { "image/svg+xml": [".svg"] } }]
      }).then(function (fh) {
        return writeSvgToHandle(fh, svg).then(function () { done(true, "saved"); });
      }).catch(function (e2) {
        if (e2 && e2.name === "AbortError") setSvgStatus(box, "Cancelled.");
        else done(false);
      });
    });
  }

  function getKey() {
    try { return localStorage.getItem(KEY) || ""; } catch (e) { return ""; }
  }
  function setKey(v) {
    try {
      if (v) localStorage.setItem(KEY, v);
      else localStorage.removeItem(KEY);
    } catch (e) {}
  }
  function refreshKeyUi() {
    var has = !!getKey();
    dot.hidden = !has;
    keyStatus.textContent = has
      ? "Key saved on this laptop. It applies to every page in this browser — no need to enter it again."
      : "No key saved yet.";
    if (has) keyInput.placeholder = "sk-ant-… (saved — type a new key to replace)";
  }
  function wantFs() {
    try { return localStorage.getItem(FS) === "1"; } catch (e) { return false; }
  }
  function pingLayout() {
    try { window.dispatchEvent(new Event("resize")); } catch (e) {}
    pingClaudeUi();
  }
  function pingClaudeUi() {
    try {
      document.dispatchEvent(new CustomEvent("pcm-claude-ui", {
        detail: { open: !!(panel && !panel.hidden) }
      }));
    } catch (e) {}
  }
  function clampSplit(px) {
    var min = 220;
    var max = Math.max(min + 80, window.innerWidth - 280);
    return Math.max(min, Math.min(max, px));
  }
  function savedSplit() {
    try {
      var n = parseFloat(localStorage.getItem(SPLIT) || "");
      return n > 160 ? n : 0;
    } catch (e) { return 0; }
  }
  function applySplitWidth(px) {
    var w = clampSplit(px);
    document.documentElement.style.setProperty("--pcm-claude-page-w", w + "px");
    try { localStorage.setItem(SPLIT, String(Math.round(w))); } catch (e) {}
    if (splitEl) splitEl.setAttribute("aria-valuenow", String(Math.round(w)));
  }
  function applyFs(on) {
    document.documentElement.classList.toggle("pcm-claude-fs", !!on);
    try { localStorage.setItem(FS, on ? "1" : "0"); } catch (e) {}
    if (fsBtn) {
      fsBtn.textContent = on ? "Exit" : "Full";
      fsBtn.title = on ? "Exit full screen" : "Full screen — page as side pane";
      fsBtn.setAttribute("aria-pressed", on ? "true" : "false");
    }
    if (on) {
      var w = savedSplit();
      if (w) applySplitWidth(w);
      pingLayout();
    } else {
      document.documentElement.classList.remove("is-splitting");
      document.documentElement.style.removeProperty("--pcm-claude-page-w");
      pingLayout();
    }
  }
  function setOpenFlag(on) {
    try { localStorage.setItem(OPEN, on ? "1" : "0"); } catch (e) {}
  }
  function wantOpen() {
    try {
      var v = localStorage.getItem(OPEN);
      if (v === "1") return true;
      if (v === "0") return false;
      return localStorage.getItem(FS) === "1";
    } catch (e) { return false; }
  }
  function skipAutoOpen() {
    var html = document.documentElement;
    if (html.classList.contains("pcm-kindle-mode")) return true;
    if (html.classList.contains("pcm-typed-iframe-embed")) return true;
    if (/(?:\?|&)embed=1(?:&|$)/.test(location.search)) return true;
    if (window !== window.parent) return true;
    return false;
  }
  function loadStore() {
    try {
      var raw = JSON.parse(localStorage.getItem(STORE) || "null");
      if (raw && raw.sessions) return raw;
    } catch (e) {}
    return { activeId: "", sessions: [] };
  }
  function saveStore(store) {
    try {
      localStorage.setItem(STORE, JSON.stringify(store));
    } catch (e) {
      try {
        store.sessions = (store.sessions || []).slice(0, 8);
        localStorage.setItem(STORE, JSON.stringify(store));
      } catch (e2) {}
    }
  }
  function turnText(turn) {
    var c = turn && turn.content;
    if (typeof c === "string") return c;
    if (c && c.length) {
      return c.map(function (p) {
        if (!p) return "";
        if (p.type === "text") return p.text || "";
        return "[image]";
      }).filter(Boolean).join("\n");
    }
    return "";
  }
  function visibleUserText(turn) {
    if (turn && typeof turn.display === "string" && turn.display) return turn.display;
    var t = turnText(turn);
    t = t.replace(/Site page \((?:opened for you|use this first)[^)]*\):[\s\S]*?(?=\n\n(?:Site page \(|Student request:|Referenced page )|$)/g, "");
    t = t.replace(/Referenced page \d+[\s\S]*?(?=\n\n(?:Referenced page |Site page \(|Student request:)|$)/g, "");
    t = t.replace(/Student request:\s*/g, "");
    t = t.replace(/\[image\]/g, "");
    t = t.replace(/\n{3,}/g, "\n\n").trim();
    return t;
  }
  function stripTurn(turn) {
    var out;
    var c = turn.content;
    if (typeof c === "string") out = { role: turn.role, content: c.slice(0, 8000) };
    else if (c && c.length) {
      out = {
        role: turn.role,
        content: c.map(function (p) {
          if (p && p.type === "text") return { type: "text", text: String(p.text || "").slice(0, 8000) };
          return { type: "text", text: "[image]" };
        })
      };
    } else out = { role: turn.role, content: "" };
    if (turn.display) out.display = String(turn.display).slice(0, 2000);
    return out;
  }
  function sessionTitle(messages) {
    var i;
    for (i = 0; i < messages.length; i++) {
      if (messages[i].role === "user") {
        var t = visibleUserText(messages[i]).replace(/\s+/g, " ").trim();
        if (t) return t.slice(0, 72);
      }
    }
    return "New chat";
  }
  function persistSession() {
    if (replaying) return;
    var store = loadStore();
    if (!sessionId) sessionId = "s" + Date.now();
    var messages = history.filter(function (t) {
      return t.role === "user" || t.role === "assistant";
    }).map(stripTurn);
    var rec = {
      id: sessionId,
      title: sessionTitle(messages),
      page: document.title.replace(/\s*\|\s*PCM[\s\S]*$/, ""),
      url: location.pathname,
      updated: Date.now(),
      messages: messages
    };
    var rest = store.sessions.filter(function (s) { return s.id !== sessionId; });
    if (messages.length) rest.unshift(rec);
    store.sessions = rest.slice(0, MAX_SESSIONS);
    store.activeId = sessionId;
    saveStore(store);
    renderHistoryList();
  }
  function renderHistoryList() {
    if (!histList) return;
    var store = loadStore();
    if (!store.sessions.length) {
      histList.innerHTML = "<p class=\"pcm-claude-history-empty\">No saved chats yet.</p>";
      return;
    }
    histList.innerHTML = store.sessions.map(function (s) {
      var active = s.id === sessionId ? " is-active" : "";
      var when = new Date(s.updated || 0);
      var stamp = isNaN(when.getTime()) ? "" : when.toLocaleString();
      var meta = [s.page || "", stamp].filter(Boolean).join(" · ");
      return '<button type="button" class="pcm-claude-history-item' + active + '" data-id="' + esc(s.id) + '"><span>' + esc(s.title || "Chat") + "</span><small>" + esc(meta) + "</small></button>"
        + '<button type="button" class="pcm-claude-history-del" data-del="' + esc(s.id) + '" aria-label="Delete chat">×</button>';
    }).join("");
  }
  function replayLog() {
    replaying = true;
    log.innerHTML = "";
    history.forEach(function (turn) {
      if (turn.role === "user" || turn.role === "assistant") {
        addMsg(turn.role, turn.role === "user" ? visibleUserText(turn) : turnText(turn));
      }
    });
    replaying = false;
  }
  function startSession(id, opts) {
    opts = opts || {};
    if (!opts.fresh) persistSession();
    var store = loadStore();
    sessionId = id || ("s" + Date.now());
    var rec = null;
    store.sessions.forEach(function (s) { if (s.id === sessionId) rec = s; });
    history = rec && rec.messages ? rec.messages.slice() : [];
    store.activeId = sessionId;
    saveStore(store);
    replayLog();
    renderHistoryList();
  }
  function showStop(on) {
    if (stopBtn) stopBtn.hidden = !on;
    if (send) send.hidden = on;
  }
  function abortAsk(opts) {
    opts = opts || {};
    if (abortCtl) {
      try { abortCtl.abort(); } catch (e) {}
      abortCtl = null;
    }
    if (!opts.keepBusy) setBusy(false);
  }
  function stopProcessing() {
    askGen += 1;
    abortAsk();
  }
  function showResetHint(text) {
    if (!log) return;
    var el = document.createElement("div");
    el.className = "pcm-claude-msg pcm-claude-msg--hint";
    el.innerHTML = "<strong class=\"pcm-claude-who\">Claude</strong><p>" + esc(text) + "</p>";
    log.appendChild(el);
    log.scrollTop = log.scrollHeight;
  }
  function resetChat(opts) {
    opts = opts || {};
    abortAsk();
    pending = [];
    renderPending();
    clearQuotes();
    var oldId = sessionId;
    history = [];
    sessionId = "s" + Date.now();
    log.innerHTML = "";
    var store = loadStore();
    if (opts.all) store.sessions = [];
    else store.sessions = (store.sessions || []).filter(function (s) { return s.id !== oldId; });
    store.activeId = sessionId;
    saveStore(store);
    renderHistoryList();
    showResetHint(opts.all
      ? "All saved chats were deleted. This thread starts empty."
      : "Chat reset. I will not use the previous thread.");
    if (input) input.focus();
  }
  function newSession() {
    abortAsk();
    persistSession();
    pending = [];
    renderPending();
    clearQuotes();
    pageRefs = [];
    renderRefs();
    sessionId = "s" + Date.now();
    history = [];
    log.innerHTML = "";
    var store = loadStore();
    store.activeId = sessionId;
    saveStore(store);
    renderHistoryList();
    showResetHint("New chat. The previous thread is in Chats.");
    if (input) input.focus();
  }
  function deleteSession(id) {
    if (sessionId === id) {
      abortAsk();
    pending = [];
    renderPending();
    clearQuotes();
    pageRefs = [];
    renderRefs();
    history = [];
    sessionId = "s" + Date.now();
      log.innerHTML = "";
    }
    var store = loadStore();
    store.sessions = store.sessions.filter(function (s) { return s.id !== id; });
    store.activeId = sessionId;
    saveStore(store);
    renderHistoryList();
  }
  function openPanel() {
    panel.hidden = false;
    panel.classList.add("is-open");
    root.classList.add("is-open");
    fab.setAttribute("aria-expanded", "true");
    pingClaudeUi();
    settings.hidden = !!getKey();
    setOpenFlag(true);
    applyFs(wantFs());
    if (!getKey()) keyInput.focus();
    else input.focus();
    ensureKatex();
    loadSearchDocs();
  }
  function closePanel() {
    var wasFs = document.documentElement.classList.contains("pcm-claude-fs");
    persistSession();
    document.documentElement.classList.remove("pcm-claude-fs");
    if (fsBtn) {
      fsBtn.textContent = "Full";
      fsBtn.title = "Full screen — page as side pane";
      fsBtn.setAttribute("aria-pressed", "false");
    }
    try { localStorage.setItem(FS, wasFs ? "1" : "0"); } catch (e) {}
    setOpenFlag(false);
    document.documentElement.classList.remove("is-splitting");
    panel.hidden = true;
    panel.classList.remove("is-open");
    root.classList.remove("is-open");
    fab.setAttribute("aria-expanded", "false");
    pingClaudeUi();
    pingLayout();
  }
  function esc(s) {
    return String(s).replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  }
  function safeUrl(href) {
    var h = String(href || "").trim();
    if (/^https?:\/\//i.test(h)) return h;
    if (/^\/pcm_content_adv_2\//.test(h)) return h;
    if (/^data:image\/(png|jpe?g|gif|webp);base64,/i.test(h)) return h;
    return "";
  }
  function inlineMd(s) {
    var out = "";
    var i = 0;
    var re = /!\[([^\]]*)\]\(([^)]+)\)|\[([^\]]+)\]\(([^)]+)\)|`([^`]+)`|\*\*(.+?)\*\*|\*(.+?)\*|_(.+?)_/g;
    var m;
    while ((m = re.exec(s))) {
      out += esc(s.slice(i, m.index));
      if (m[2]) {
        var iu = safeUrl(m[2]);
        out += iu ? '<img src="' + esc(iu) + '" alt="' + esc(m[1]) + '">' : esc(m[0]);
      } else if (m[4]) {
        var lu = safeUrl(m[4]);
        out += lu ? '<a href="' + esc(lu) + '" target="_blank" rel="noopener">' + esc(m[3]) + "</a>" : esc(m[0]);
      } else if (m[5] != null) out += "<code>" + esc(m[5]) + "</code>";
      else if (m[6] != null) out += "<strong>" + inlineMd(m[6]) + "</strong>";
      else out += "<em>" + inlineMd(m[7] || m[8] || "") + "</em>";
      i = m.index + m[0].length;
    }
    out += esc(s.slice(i));
    return out;
  }
  function renderTable(block) {
    var rows = block.split("\n").filter(Boolean);
    if (rows.length < 2 || rows[0].indexOf("|") === -1) return null;
    if (!/^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)+\|?\s*$/.test(rows[1])) return null;
    function cells(line) {
      return line.replace(/^\s*\|/, "").replace(/\|\s*$/, "").split("|").map(function (c) { return c.trim(); });
    }
    var html = "<" + "table><thead><tr>";
    cells(rows[0]).forEach(function (c) { html += "<th>" + inlineMd(c) + "</th>"; });
    html += "</tr></thead><tbody>";
    rows.slice(2).forEach(function (row) {
      html += "<tr>";
      cells(row).forEach(function (c) { html += "<td>" + inlineMd(c) + "</td>"; });
      html += "</tr>";
    });
    return html + "</tbody></" + "table>";
  }
  function looksLikeSvg(s) {
    return /^<svg[\s>]/i.test(String(s || "").trim());
  }
  function sanitizeSvg(raw) {
    var src = String(raw || "").trim();
    if (!src) return "";
    if (!looksLikeSvg(src)) src = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 200">' + src + "</svg>";
    var doc;
    try { doc = new DOMParser().parseFromString(src, "image/svg+xml"); }
    catch (e) { return ""; }
    if (!doc || doc.querySelector("parsererror")) return "";
    var root = doc.documentElement;
    if (!root || String(root.nodeName).toLowerCase() !== "svg") return "";
    var allowEl = {
      svg: 1, g: 1, path: 1, line: 1, polyline: 1, polygon: 1,
      circle: 1, ellipse: 1, rect: 1, text: 1, tspan: 1,
      defs: 1, marker: 1, lineargradient: 1, radialgradient: 1, stop: 1,
      clippath: 1, symbol: 1, use: 1, title: 1, desc: 1
    };
    var allowAttr = {
      id: 1, class: 1, viewbox: 1, xmlns: 1, width: 1, height: 1,
      x: 1, y: 1, x1: 1, y1: 1, x2: 1, y2: 1, cx: 1, cy: 1, r: 1, rx: 1, ry: 1,
      dx: 1, dy: 1, points: 1, d: 1, transform: 1,
      fill: 1, "fill-opacity": 1, "fill-rule": 1,
      stroke: 1, "stroke-width": 1, "stroke-opacity": 1, "stroke-linecap": 1,
      "stroke-linejoin": 1, "stroke-dasharray": 1, "stroke-dashoffset": 1, "stroke-miterlimit": 1,
      opacity: 1, "font-size": 1, "font-family": 1, "font-weight": 1, "font-style": 1,
      "text-anchor": 1, "dominant-baseline": 1, "alignment-baseline": 1, "letter-spacing": 1,
      overflow: 1, preserveaspectratio: 1, "clip-path": 1, "clip-rule": 1,
      "marker-start": 1, "marker-mid": 1, "marker-end": 1,
      markerwidth: 1, markerheight: 1, markerunits: 1, orient: 1, refx: 1, refy: 1,
      offset: 1, "stop-color": 1, "stop-opacity": 1,
      gradientunits: 1, gradienttransform: 1, spreadmethod: 1, fx: 1, fy: 1,
      "vector-effect": 1, display: 1, visibility: 1
    };
    function localName(el) {
      return String(el.nodeName || "").toLowerCase().replace(/^.*:/, "");
    }
    function walk(el) {
      Array.prototype.slice.call(el.childNodes).forEach(function (n) {
        if (n.nodeType === 8 || (n.nodeType !== 1 && n.nodeType !== 3)) {
          n.parentNode.removeChild(n);
          return;
        }
        if (n.nodeType === 3) return;
        var name = localName(n);
        if (!allowEl[name]) {
          n.parentNode.removeChild(n);
          return;
        }
        Array.prototype.slice.call(n.attributes || []).forEach(function (a) {
          var an = String(a.name || "").toLowerCase();
          if (an.indexOf("on") === 0) {
            n.removeAttribute(a.name);
            return;
          }
          if (an === "href" || an === "xlink:href") {
            var href = String(a.value || "").trim();
            if (!/^#[\w.-]+$/.test(href)) n.removeAttribute(a.name);
            return;
          }
          if (an === "style") {
            if (/expression|javascript:|@import|url\s*\(\s*["']?\s*javascript/i.test(a.value)) {
              n.removeAttribute(a.name);
            }
            return;
          }
          var key = an.replace(/^xlink:/, "").replace(/^xmlns$/, "xmlns");
          if (an === "xmlns" || an.indexOf("xmlns:") === 0) return;
          if (!allowAttr[key]) n.removeAttribute(a.name);
        });
        walk(n);
      });
    }
    walk(root);
    if (!root.getAttribute("xmlns")) root.setAttribute("xmlns", "http://www.w3.org/2000/svg");
    var vb = root.getAttribute("viewBox") || root.getAttribute("viewbox");
    if (!vb) {
      var w = parseFloat(root.getAttribute("width")) || 320;
      var h = parseFloat(root.getAttribute("height")) || 200;
      root.setAttribute("viewBox", "0 0 " + w + " " + h);
    }
    root.removeAttribute("width");
    root.removeAttribute("height");
    var out = "";
    try { out = new XMLSerializer().serializeToString(root); }
    catch (e) { return ""; }
    if (!looksLikeSvg(out) || /<script/i.test(out) || /<foreignobject/i.test(out)) return "";
    return out;
  }
  function wrapSvg(raw) {
    var svg = sanitizeSvg(raw);
    if (!svg) return "";
    svgFigSeq += 1;
    var href = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
    var name = "claude-figure-" + svgFigSeq + ".svg";
    var replaceBtn = isLocalHost()
      ? '<button type="button" class="pcm-claude-iconbtn" data-svg-replace="1" title="Overwrite the matching SVG in this page’s images folder">Replace</button>'
      : "";
    return '<div class="pcm-claude-svg" data-pcm-svg>'
      + '<div class="pcm-claude-svg-bar">'
      + '<button type="button" class="pcm-claude-iconbtn is-active" data-svg-view="figure">Figure</button>'
      + '<button type="button" class="pcm-claude-iconbtn" data-svg-view="raw">Raw</button>'
      + replaceBtn
      + '<a class="pcm-claude-iconbtn pcm-claude-svg-dl" download="' + esc(name) + '" href="' + href + '">Download</a>'
      + '<p class="pcm-claude-svg-status" aria-live="polite"></p>'
      + "</div>"
      + '<div class="pcm-claude-svg-figure">' + svg + "</div>"
      + '<pre class="pcm-claude-svg-raw" hidden><code>' + esc(svg) + "</code></pre>"
      + "</div>";
  }
  function katexOpts(display) {
    return { displayMode: !!display, throwOnError: false, strict: "ignore", trust: false, output: "html" };
  }
  function renderTex(tex, display) {
    var src = String(tex || "").trim();
    if (!src) return "";
    if (window.katex) {
      try { return katex.renderToString(src, katexOpts(display)); }
      catch (e) { return '<code class="pcm-claude-tex-err">' + esc(src) + "</code>"; }
    }
    var d = display ? "$$" : "$";
    return '<span class="pcm-claude-tex" data-display="' + (display ? "1" : "0") + '">' + d + esc(src) + d + "</span>";
  }
  function mathHtml(slot) {
    var inner = renderTex(slot.tex, slot.display);
    if (!inner) return "";
    return slot.display
      ? '<div class="pcm-claude-math pcm-claude-math--display">' + inner + "</div>"
      : '<span class="pcm-claude-math">' + inner + "</span>";
  }
  function extractMath(text, slots) {
    text = text.replace(/\$\$([\s\S]+?)\$\$/g, function (_, tex) {
      slots.push({ tex: tex, display: true });
      return "\n\n%%M" + (slots.length - 1) + "%%\n\n";
    });
    text = text.replace(/\\\[([\s\S]+?)\\\]/g, function (_, tex) {
      slots.push({ tex: tex, display: true });
      return "\n\n%%M" + (slots.length - 1) + "%%\n\n";
    });
    text = text.replace(/\\\(([\s\S]+?)\\\)/g, function (_, tex) {
      slots.push({ tex: tex, display: false });
      return "%%M" + (slots.length - 1) + "%%";
    });
    text = text.replace(/\$([^$\n]+)\$/g, function (_, tex) {
      slots.push({ tex: tex, display: false });
      return "%%M" + (slots.length - 1) + "%%";
    });
    return text;
  }
  function loadScript(src) {
    return new Promise(function (resolve) {
      var s = document.createElement("script");
      s.src = src;
      s.onload = function () { resolve(true); };
      s.onerror = function () { resolve(false); };
      document.head.appendChild(s);
    });
  }
  function ensureKatex() {
    if (window.katex) return Promise.resolve(true);
    if (window.__pcmKatexLoading) return window.__pcmKatexLoading;
    var cssHref = root.getAttribute("data-katex-css") || "/pcm_content_adv_2/assets/katex/katex.min.css";
    var jsHref = root.getAttribute("data-katex-js") || "/pcm_content_adv_2/assets/katex/katex.min.js";
    var mhHref = root.getAttribute("data-katex-mhchem") || "/pcm_content_adv_2/assets/katex/mhchem.min.js";
    var cdnJs = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js";
    var cdnMh = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/mhchem.min.js";
    if (!document.querySelector('link[href*="katex.min.css"]')) {
      var link = document.createElement("link");
      link.rel = "stylesheet";
      link.href = cssHref;
      document.head.appendChild(link);
    }
    window.__pcmKatexLoading = loadScript(jsHref).then(function (ok) {
      if (ok && window.katex) return true;
      return loadScript(cdnJs);
    }).then(function (ok) {
      if (!ok && !window.katex) {
        window.__pcmKatexLoading = null;
        return false;
      }
      return loadScript(mhHref).then(function (mhOk) {
        if (mhOk) return true;
        return loadScript(cdnMh).then(function () { return !!window.katex; });
      });
    });
    return window.__pcmKatexLoading;
  }
  function typesetEl(el) {
    if (!el) return;
    if (window.katex) {
      el.querySelectorAll(".pcm-claude-tex").forEach(function (n) {
        try {
          katex.render(n.textContent.replace(/^\$+|\$+$/g, ""), n, katexOpts(n.getAttribute("data-display") === "1"));
          n.classList.remove("pcm-claude-tex");
        } catch (e) {}
      });
      return;
    }
    if (window.MathJax && MathJax.typesetPromise) {
      MathJax.typesetPromise([el]).catch(function () {});
    }
  }
  function renderMarkdown(src) {
    var text = String(src || "").replace(/\r\n/g, "\n");
    var fences = [];
    var math = [];
    text = text.replace(/```([\w-]*)\n([\s\S]*?)```/g, function (_, lang, code) {
      var body = code.replace(/\n$/, "");
      var asSvg = String(lang || "").toLowerCase() === "svg" || looksLikeSvg(body);
      var drawn = asSvg ? wrapSvg(body) : "";
      fences.push(drawn || ("<pre><code>" + esc(body) + "</code></pre>"));
      return "\n\n%%F" + (fences.length - 1) + "%%\n\n";
    });
    text = text.replace(/<svg\b[\s\S]*?<\/svg>/gi, function (m) {
      var drawn = wrapSvg(m);
      fences.push(drawn || ("<pre><code>" + esc(m) + "</code></pre>"));
      return "\n\n%%F" + (fences.length - 1) + "%%\n\n";
    });
    text = extractMath(text, math);
    var blocks = text.split(/\n{2,}/);
    var html = blocks.map(function (raw) {
      var block = raw.replace(/^\n+|\n+$/g, "");
      if (!block) return "";
      var fm = block.match(/^%%F(\d+)%%$/);
      if (fm) return fences[+fm[1]] || "";
      var mm = block.match(/^%%M(\d+)%%$/);
      if (mm) return math[+mm[1]] ? mathHtml(math[+mm[1]]) : "";
      if (/^#{1,6} /.test(block)) {
        var hashes = block.match(/^(#{1,6}) /);
        var lvl = hashes[1].length;
        return '<p class="pcm-claude-hd pcm-claude-hd--' + lvl + '">' + inlineMd(block.slice(lvl + 1)) + "</p>";
      }
      if (/^> /.test(block)) {
        return "<blockquote>" + inlineMd(block.replace(/^> /gm, "")) + "</blockquote>";
      }
      var table = renderTable(block);
      if (table) return table;
      if (/^(\s*[-*+] |\s*\d+\. )/m.test(block)) {
        var lines = block.split("\n");
        var ordered = /^\s*\d+\. /.test(lines[0]);
        var tag = ordered ? "ol" : "ul";
        var items = lines.map(function (ln) {
          return "<li>" + inlineMd(ln.replace(/^\s*(?:[-*+] |\d+\. )/, "")) + "</li>";
        }).join("");
        return "<" + tag + ">" + items + "</" + tag + ">";
      }
      return "<p>" + inlineMd(block).replace(/\n/g, "<br>") + "</p>";
    }).join("");
    html = html.replace(/%%M(\d+)%%/g, function (_, i) {
      return math[+i] ? mathHtml(math[+i]) : "";
    });
    return html || "<p></p>";
  }
  function renderPending() {
    if (!pending.length) {
      pendingBox.hidden = true;
      pendingBox.innerHTML = "";
      return;
    }
    pendingBox.hidden = false;
    pendingBox.innerHTML = pending.map(function (p, i) {
      return '<span class="pcm-claude-chip"><img src="' + p.preview + '" alt=""><button type="button" data-i="' + i + '" aria-label="Remove image">×</button></span>';
    }).join("");
  }
  function fallbackCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.left = "-9999px";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); } catch (e) {}
    ta.remove();
  }
  function copyText(text, btn) {
    var src = String(text || "");
    if (!src) return;
    var done = function () {
      if (!btn) return;
      var prev = btn.getAttribute("data-label") || btn.textContent;
      btn.setAttribute("data-label", prev);
      btn.textContent = "Copied";
      setTimeout(function () { btn.textContent = prev; }, 1400);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(src).then(done).catch(function () { fallbackCopy(src); done(); });
    } else {
      fallbackCopy(src);
      done();
    }
  }
  function mdCopyBtn() {
    return '<button type="button" class="pcm-claude-iconbtn pcm-claude-mdcopy" data-md-copy="1" title="Copy as Markdown">Copy md</button>';
  }
  function whoRow(who, role) {
    var copy = (role === "assistant" || role === "user") ? mdCopyBtn() : "";
    return '<div class="pcm-claude-who-row"><strong class="pcm-claude-who">' + who + "</strong>" + copy + "</div>";
  }
  function chatMarkdown() {
    var parts = [];
    history.forEach(function (turn) {
      if (turn.role !== "user" && turn.role !== "assistant") return;
      var body = turn.role === "user" ? visibleUserText(turn) : turnText(turn);
      if (!body) return;
      parts.push(turn.role === "user" ? "### You\n\n" + body : "### Claude\n\n" + body);
    });
    return parts.join("\n\n");
  }
  function lastAssistantMarkdown() {
    for (var i = history.length - 1; i >= 0; i--) {
      if (history[i].role === "assistant") return turnText(history[i]);
    }
    return "";
  }
  function addMsg(role, text, thumbs) {
    var el = document.createElement("div");
    el.className = "pcm-claude-msg pcm-claude-msg--" + role;
    el.setAttribute("data-md", text || "");
    var who = role === "user" ? "You" : role === "error" ? "Error" : "Claude";
    var body = role === "assistant" ? '<div class="pcm-claude-md">' + renderMarkdown(text) + "</div>" : formatPlain(text);
    var imgs = "";
    if (thumbs && thumbs.length) {
      imgs = '<div class="pcm-claude-thumbs">' + thumbs.map(function (t) {
        return '<img src="' + t + '" alt="">';
      }).join("") + "</div>";
    }
    el.innerHTML = whoRow(who, role) + imgs + body;
    log.appendChild(el);
    log.scrollTop = log.scrollHeight;
    if (role === "assistant") {
      ensureKatex().then(function () { typesetEl(el); });
    }
    return el;
  }
  function formatPlain(s) {
    return "<p>" + esc(s).replace(/\n/g, "<br>") + "</p>";
  }
  function pageText() {
    var main = document.querySelector(".main-content") || document.body;
    var clone = main.cloneNode(true);
    clone.querySelectorAll("script, style, nav, .pcm-claude-agent, .pcm-layout-controls, .obs-kg").forEach(function (n) {
      n.remove();
    });
    var text = (clone.innerText || "").replace(/\s+/g, " ").trim();
    if (text.length > 6000) text = text.slice(0, 6000) + "…";
    return text;
  }
  function pageImgNodes() {
    var nodes = document.querySelectorAll(".pcm-typed-scan img, .pcm-uam-scan-img, .pcm-classnotes-pad img, figure.pcm-uam-scan-figure img");
    var out = [];
    nodes.forEach(function (img) {
      if (img.closest(".pcm-claude-agent")) return;
      if (img.naturalWidth && img.naturalWidth < 80) return;
      out.push(img);
    });
    return out.slice(0, 2);
  }
  function canvasPart(img, name) {
    try {
      var w = img.naturalWidth || img.width;
      var h = img.naturalHeight || img.height;
      if (!w || !h) return null;
      var max = 1400;
      var s = Math.min(1, max / Math.max(w, h));
      var canvas = document.createElement("canvas");
      canvas.width = Math.max(1, Math.round(w * s));
      canvas.height = Math.max(1, Math.round(h * s));
      canvas.getContext("2d").drawImage(img, 0, 0, canvas.width, canvas.height);
      var url = canvas.toDataURL("image/jpeg", 0.82);
      return { media_type: "image/jpeg", data: url.split(",")[1], preview: url, name: name || "image" };
    } catch (e) {
      return null;
    }
  }
  function fileToPart(file) {
    return new Promise(function (resolve) {
      if (!file || file.type.indexOf("image/") !== 0) return resolve(null);
      var reader = new FileReader();
      reader.onload = function () {
        var img = new Image();
        img.onload = function () { resolve(canvasPart(img, file.name || "attach")); };
        img.onerror = function () { resolve(null); };
        img.src = reader.result;
      };
      reader.onerror = function () { resolve(null); };
      reader.readAsDataURL(file);
    });
  }
  function addFiles(files) {
    var list = Array.prototype.slice.call(files || []);
    list.forEach(function (file) {
      if (pending.length >= MAX_ATTACH) return;
      fileToPart(file).then(function (part) {
        if (!part) return;
        pending.push(part);
        renderPending();
      });
    });
  }
  function currentShownPage() {
    var nav = document.querySelector(".pcm-uam-typed-nav[data-book-page], .pcm-uam-scan[data-book-page]");
    var book = nav ? (nav.getAttribute("data-book-page") || "").trim() : "";
    var scan = nav ? (nav.getAttribute("data-scan") || "").trim() : "";
    if (!scan || scan === "0") {
      var scanHost = document.querySelector(".pcm-uam-scan[data-scan]");
      if (scanHost) scan = (scanHost.getAttribute("data-scan") || "").trim();
    }
    if (!scan || scan === "0") {
      var meta = document.querySelector(".pcm-uam-scan-meta");
      var sm = meta && (meta.textContent || "").match(/scan\s+(\d+)/i);
      if (sm) scan = sm[1];
    }
    var path = location.pathname.replace(/\/$/, "");
    var m;
    if (!book && (m = path.match(/\/typed\/page-([^/]+)$/))) book = decodeURIComponent(m[1]);
    if (!book && (m = path.match(/\/typed\/typed-page-(\d+)$/))) book = m[1];
    if (!book && (m = path.match(/\/scan\/scan-page-(\d+)$/))) {
      scan = m[1];
      book = m[1];
    }
    if (scan === "0") scan = "";
    return { book: book, scan: scan };
  }
  function showCurrentPage() {
    var el = document.getElementById("pcmClaudeHere");
    if (!el) {
      var kicker = document.querySelector(".pcm-claude-kicker");
      if (!kicker || !kicker.parentNode) return;
      el = document.createElement("p");
      el.id = "pcmClaudeHere";
      el.className = "pcm-claude-here";
      kicker.parentNode.insertBefore(el, kicker.nextSibling);
    }
    var here = currentShownPage();
    var title = (document.title || "").replace(/\s*\|\s*PCM[\s\S]*$/, "").trim();
    if (here.book) {
      el.textContent = "Showing book p. " + here.book + (here.scan ? " · scan " + here.scan : "");
    } else if (title) {
      el.textContent = "Showing " + title;
    } else {
      el.textContent = "Showing this page";
    }
  }
  function hubBase() {
    var path = location.pathname.replace(/\/$/, "");
    var m = path.match(/^(.*?)\/(?:typed\/(?:typed-page-\d+|page-[^/]+)|scan\/scan-page-\d+)(?:\/|$)/);
    return m ? m[1] : "";
  }
  function pageJumpMap() {
    var el = document.getElementById("pcm-mathph1-jump-map") || document.getElementById("pcm-mathph4-jump-map");
    if (!el) return null;
    try { return JSON.parse(el.textContent); } catch (e) { return null; }
  }
  function pageKey(raw) {
    return String(raw || "").trim().toLowerCase().replace(/^(p\.?|page|scan)\s*/, "").replace(/\s+/g, "");
  }
  function pagesMentioned(text) {
    var nums = [];
    var re = /\b(?:pp?\.?|pages?)\s*(\d{1,3})(?:\s*[–-]\s*(\d{1,3}))?/gi;
    var m;
    while ((m = re.exec(text || ""))) {
      var a = +m[1];
      var b = m[2] ? +m[2] : a;
      if (b < a) { var t = a; a = b; b = t; }
      if (b - a > 2) b = a + 2;
      for (var n = a; n <= b && nums.length < 3; n++) {
        if (nums.indexOf(n) === -1) nums.push(n);
      }
    }
    return nums;
  }
  function loadScanPart(src, name) {
    if (!useScan.checked) return Promise.resolve(null);
    return new Promise(function (resolve) {
      var img = new Image();
      img.onload = function () { resolve(canvasPart(img, name || "scan")); };
      img.onerror = function () { resolve(null); };
      img.src = src;
    });
  }
  function fetchPageContext(n) {
    var key = pageKey(n);
    if (!key) return Promise.reject(new Error("Enter a book page such as 3.6, or a scan number."));
    var map = pageJumpMap();
    var mapped = map && map[key];
    var base = hubBase();
    var candidates = mapped ? [mapped] : [];
    if (!mapped && base) {
      candidates = [
        base + "/typed/page-" + key + "/",
        base + "/typed/typed-page-" + key + "/",
        base + "/scan/scan-page-" + key + "/"
      ];
    }
    if (!candidates.length) {
      return Promise.reject(new Error("Open a typed or scan page in a book, then add a page number."));
    }
    function tryAt(i) {
      if (i >= candidates.length) return Promise.reject(new Error("No page " + key + " in this book."));
      return fetch(candidates[i], { credentials: "same-origin" }).then(function (res) {
        if (!res.ok) return tryAt(i + 1);
        return res.text().then(function (html) { return { html: html, url: candidates[i] }; });
      });
    }
    return tryAt(0).then(function (got) {
      var html = got.html;
      var url = got.url;
      var doc = new DOMParser().parseFromString(html, "text/html");
      var main = doc.querySelector(".main-content") || doc.body;
      main.querySelectorAll("script, style, nav, .pcm-claude-agent, .pcm-layout-controls, .obs-kg").forEach(function (el) {
        el.remove();
      });
      var text = (main.innerText || "").replace(/[ \t]+\n/g, "\n").replace(/\n{3,}/g, "\n\n").trim();
      if (text.length > 7000) text = text.slice(0, 7000) + "…";
      var title = doc.title || ("page " + key);
      var img = doc.querySelector(".pcm-typed-scan img, .pcm-uam-scan-img");
      var scanSrc = img ? (img.getAttribute("src") || "") : "";
      if (!scanSrc && base && /^\d+$/.test(key)) scanSrc = base + "/scans/page-" + key + ".png";
      return loadScanPart(scanSrc, "page " + key).then(function (scan) {
        return { n: key, title: title, url: url, text: text, scan: scan };
      });
    });
  }
  function renderRefs() {
    var box = document.getElementById("pcmClaudeRefs");
    if (!box) return;
    if (!pageRefs.length) {
      box.hidden = true;
      box.innerHTML = "";
      return;
    }
    box.hidden = false;
    box.innerHTML = pageRefs.map(function (p, i) {
      var tag = p.scan ? "p. " + p.n : "p. " + p.n + " (no scan)";
      return '<span class="pcm-claude-refchip">' + tag + '<button type="button" data-ref="' + i + '" aria-label="Remove page ' + p.n + '">×</button></span>';
    }).join("");
  }
  function addReferencedPage(n) {
    var key = pageKey(n);
    if (!key) return Promise.resolve();
    if (pageRefs.some(function (p) { return String(p.n) === key; })) return Promise.resolve();
    if (pageRefs.length >= 3) return Promise.resolve();
    var btn = document.getElementById("pcmClaudeAddPage");
    if (btn) btn.disabled = true;
    return fetchPageContext(n).then(function (ctx) {
      if (!pageRefs.some(function (p) { return p.n === ctx.n; }) && pageRefs.length < 3) pageRefs.push(ctx);
      renderRefs();
    }).catch(function (err) {
      addMsg("error", err.message || String(err));
    }).then(function () {
      if (btn) btn.disabled = false;
    });
  }
  function referencedPreface() {
    if (!pageRefs.length) return "";
    return pageRefs.map(function (p) {
      return "Referenced page " + p.n + " (" + location.origin + p.url + ", " + p.title + "):\n" + p.text;
    }).join("\n\n");
  }
  var SITE_STOP = {
    a: 1, an: 1, the: 1, and: 1, or: 1, of: 1, to: 1, in: 1, on: 1, for: 1, is: 1, are: 1,
    was: 1, be: 1, this: 1, that: 1, with: 1, from: 1, what: 1, how: 1, why: 1, when: 1,
    who: 1, which: 1, please: 1, explain: 1, about: 1, page: 1, does: 1, do: 1, can: 1,
    you: 1, me: 1, my: 1, it: 1, its: 1, into: 1, your: 1
  };
  function decodeEntities(s) {
    var t = document.createElement("textarea");
    t.innerHTML = s || "";
    return t.value;
  }
  function loadSearchDocs() {
    if (searchDocs) return Promise.resolve(searchDocs);
    if (searchLoading) return searchLoading;
    var url = root.getAttribute("data-search");
    if (!url) return Promise.resolve(null);
    searchLoading = fetch(url, { credentials: "same-origin" }).then(function (res) {
      if (!res.ok) throw new Error("search index " + res.status);
      return res.json();
    }).then(function (data) {
      searchDocs = data;
      return data;
    }).catch(function () {
      searchLoading = null;
      return null;
    });
    return searchLoading;
  }
  function siteBasePath() {
    return (root.getAttribute("data-base") || "/pcm_content_adv_2/").replace(/\/$/, "");
  }
  function sitePagePath(url) {
    try {
      var u = new URL(url, location.origin);
      if (u.origin !== location.origin) return "";
      var base = siteBasePath();
      if (u.pathname.indexOf(base) !== 0) return "";
      return u.pathname;
    } catch (e) {
      return "";
    }
  }
  function asPageUrl(path) {
    if (!path) return "";
    return path.charAt(path.length - 1) === "/" ? path : path + "/";
  }
  function sectionPrefix() {
    var m = location.pathname.match(/^(.*?\/class11\/modulus\/(?:physics|chemistry|maths)\/phase\d+)/);
    return m ? m[1] : "";
  }
  function decimalLabels(text) {
    var out = [];
    var re = /\b(\d{1,2}\.\d{1,2})\b/g;
    var m;
    while ((m = re.exec(text || ""))) {
      if (out.indexOf(m[1]) === -1) out.push(m[1]);
    }
    return out.slice(0, 3);
  }
  function explicitSitePaths(text) {
    var base = siteBasePath();
    var out = [];
    var seen = {};
    function add(raw) {
      var path = sitePagePath(raw);
      if (!path || seen[path]) return;
      seen[path] = 1;
      out.push(path);
    }
    var abs = new RegExp(base.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + "\\/[^\\s)\"'<>]+", "gi");
    var m;
    while ((m = abs.exec(text || ""))) add(m[0]);
    var rel = /\/class11\/[^\s)\"'<>]+/gi;
    while ((m = rel.exec(text || ""))) add(base + m[0]);
    return out;
  }
  function linksOnThisPage() {
    var main = document.querySelector(".main-content");
    var seen = {};
    var out = [];
    if (!main) return out;
    main.querySelectorAll("a[href]").forEach(function (a) {
      if (a.closest(".pcm-claude-agent, nav, .pcm-uam-scan-nav, .pcm-classnotes-foot")) return;
      var path = sitePagePath(a.getAttribute("href") || "");
      if (!path || seen[path]) return;
      seen[path] = 1;
      out.push({
        path: path,
        url: asPageUrl(path),
        text: (a.textContent || "").replace(/\s+/g, " ").trim()
      });
    });
    return out;
  }
  function scoreOnPageLink(query, link) {
    var q = (query || "").toLowerCase();
    var hay = (link.text + " " + link.path).toLowerCase();
    var s = 0;
    decimalLabels(q).forEach(function (label) {
      if (hay.indexOf(label) >= 0) s += 24;
    });
    if (/\b(phasebook|booklet)\b/.test(q) && /booklet|typed \d|\/scan\/scan-page-|\/typed\/typed-page-/.test(hay)) s += 10;
    if (/\bscans?\b/.test(q) && /\/scan\/scan-page-/.test(link.path)) s += 8;
    if (/\btyped\b/.test(q) && /\/typed\/typed-page-/.test(link.path)) s += 8;
    questionTokens(q).forEach(function (t) {
      if (t.length >= 4 && hay.indexOf(t) >= 0) s += 5;
    });
    return s;
  }
  function bookletHits(labels) {
    if (!searchDocs || !labels.length) return [];
    var prefix = sectionPrefix();
    var hits = [];
    labels.forEach(function (label) {
      var re = new RegExp("(?:page|p\\.)\\s*" + label.replace(".", "\\.") + "\\b", "i");
      var best = null;
      Object.keys(searchDocs).forEach(function (id) {
        var doc = searchDocs[id];
        var blob = (doc.content || "") + " " + (doc.title || "") + " " + (doc.doc || "");
        if (!re.test(blob)) return;
        var path = sitePagePath(doc.url || "");
        if (!path) return;
        var s = 10;
        if (prefix && path.indexOf(prefix) === 0) s += 30;
        if (/\/scan\/scan-page-|\/typed\/typed-page-/.test(path)) s += 8;
        if (!best || s > best.score) {
          best = {
            path: path,
            url: asPageUrl(path),
            score: s,
            title: decodeEntities(doc.doc || doc.title || path),
            bits: []
          };
        }
      });
      if (best) hits.push(best);
    });
    return hits;
  }
  function namedTargets(query) {
    var out = [];
    var seen = {};
    function add(path, title) {
      if (!path || seen[path] || out.length >= 3) return;
      seen[path] = 1;
      out.push({
        path: path,
        url: asPageUrl(path),
        score: 100,
        title: title || path,
        bits: []
      });
    }
    explicitSitePaths(query).forEach(function (path) { add(path, path); });
    linksOnThisPage().map(function (link) {
      return { link: link, s: scoreOnPageLink(query, link) };
    }).filter(function (row) { return row.s >= 16; }).sort(function (a, b) {
      return b.s - a.s;
    }).forEach(function (row) { add(row.link.path, row.link.text); });
    var covered = decimalLabels(query).filter(function (label) {
      return out.some(function (hit) {
        return (hit.title + " " + hit.path).indexOf(label) >= 0;
      });
    });
    bookletHits(decimalLabels(query).filter(function (label) {
      return covered.indexOf(label) === -1;
    })).forEach(function (hit) { add(hit.path, hit.title); });
    return out;
  }
  function questionTokens(text) {
    return (text || "").toLowerCase().replace(/[^a-z0-9]+/g, " ").split(/\s+/).filter(function (w) {
      return w.length >= 2 && !SITE_STOP[w];
    }).slice(0, 8);
  }
  function scoreSearchDoc(doc, tokens) {
    var title = decodeEntities((doc.doc || "") + " " + (doc.title || "")).toLowerCase();
    var content = (doc.content || "").toLowerCase();
    var titleHits = 0;
    var contentHits = 0;
    tokens.forEach(function (t) {
      if (title.indexOf(t) >= 0) titleHits++;
      else if (content.indexOf(t) >= 0) contentHits++;
    });
    var covered = titleHits + contentHits;
    if (tokens.length >= 2 && covered < 2) return 0;
    var s = titleHits * 12 + contentHits * 3;
    if (covered === tokens.length) s += 24;
    return s;
  }
  function rankSitePages(query) {
    var tokens = questionTokens(query);
    if (!searchDocs || tokens.length < 1) return [];
    var here = location.pathname.replace(/\/$/, "");
    var byPath = {};
    Object.keys(searchDocs).forEach(function (id) {
      var doc = searchDocs[id];
      var s = scoreSearchDoc(doc, tokens);
      if (!s) return;
      var path = sitePagePath(doc.url || "");
      if (!path || path.replace(/\/$/, "") === here) return;
      if (/knowledge-graph|concept-graph/.test(path)) s -= 18;
      if (/\/0-theory|class-notes|formulas/.test(path)) s += 4;
      if (s < 8) return;
      var bit = (doc.content || "").replace(/\s+/g, " ").trim();
      var cur = byPath[path];
      if (!cur || s > cur.score) {
        byPath[path] = {
          path: path,
          url: path.charAt(path.length - 1) === "/" ? path : path + "/",
          score: s,
          title: decodeEntities(doc.doc || doc.title || path),
          bits: bit.length > 40 ? [decodeEntities(doc.title || "") + ": " + bit] : []
        };
      }
    });
    return Object.keys(byPath).map(function (k) { return byPath[k]; }).sort(function (a, b) {
      return b.score - a.score;
    }).slice(0, 3);
  }
  function extractFetchedText(html) {
    var doc = new DOMParser().parseFromString(html, "text/html");
    var main = doc.querySelector(".main-content") || doc.body;
    main.querySelectorAll("script, style, nav, .pcm-claude-agent, .pcm-layout-controls, .obs-kg").forEach(function (el) {
      el.remove();
    });
    var text = (main.innerText || "").replace(/[ \t]+\n/g, "\n").replace(/\n{3,}/g, "\n\n").trim();
    if (text.length > 4500) text = text.slice(0, 4500) + "…";
    var scan = doc.querySelector(".pcm-uam-scan-img");
    return { title: doc.title || "", text: text, scanSrc: scan ? (scan.getAttribute("src") || "") : "" };
  }
  function loadImagePart(src, name) {
    return new Promise(function (resolve) {
      if (!src) return resolve(null);
      var img = new Image();
      img.onload = function () { resolve(canvasPart(img, name || "page")); };
      img.onerror = function () { resolve(null); };
      img.src = src;
    });
  }
  function loadSitePages(query) {
    if (!query) return Promise.resolve([]);
    return loadSearchDocs().then(function () {
      var named = namedTargets(query);
      var ranked = (useSite && useSite.checked) ? rankSitePages(query) : [];
      var hits = [];
      var seen = {};
      named.concat(ranked).forEach(function (hit) {
        var key = hit.path || hit.url;
        if (!key || seen[key] || hits.length >= 4) return;
        seen[key] = 1;
        hits.push(hit);
      });
      return Promise.all(hits.map(function (hit) {
        return fetch(hit.url, { credentials: "same-origin" }).then(function (res) {
          if (!res.ok) throw new Error("page " + res.status);
          return res.text();
        }).then(function (html) {
          var got = extractFetchedText(html);
          var text = got.text && got.text.length > 180 ? got.text : hit.bits.join("\n");
          var page = {
            url: hit.url,
            title: (got.title || hit.title).replace(/\s*\|\s*PCM Learning Hub.*$/i, "").trim() || hit.title,
            text: text
          };
          return loadImagePart(got.scanSrc, page.title).then(function (image) {
            if (image) page.image = image;
            return page;
          });
        }).catch(function () {
          return { url: hit.url, title: hit.title, text: hit.bits.join("\n") };
        });
      }));
    }).then(function (pages) {
      return pages.filter(function (p) { return (p.text && p.text.length > 40) || p.image; });
    }).catch(function () { return []; });
  }
  function sitePreface(pages) {
    if (!pages || !pages.length) return "";
    return pages.map(function (p) {
      return "Site page (opened for you — read this, do not tell the student to click through): " + p.title + " (" + location.origin + p.url + ")\n" + p.text;
    }).join("\n\n");
  }
  function attachSiteLinks(pages) {
    if (!pages || !pages.length) return;
    var nodes = log.querySelectorAll(".pcm-claude-msg--user");
    var el = nodes[nodes.length - 1];
    if (!el) return;
    var box = document.createElement("p");
    box.className = "pcm-claude-sitelinks";
    box.innerHTML = "From this site: " + pages.map(function (p) {
      return '<a href="' + esc(p.url) + '">' + esc(p.title) + "</a>";
    }).join(" · ");
    el.appendChild(box);
  }
  function systemPrompt() {
    var parts = [
      "You are a Class 11 PCM tutor for this study site (JEE / CBSE). Explain clearly, show steps, and use the student's current page when it helps. Do not invent formulas or results that are not on the page or standard Class 11 PCM.",
      "When the message includes blocks labelled 'Site page (opened for you', those pages were fetched from this site for this question, including phasebook scans and typed pages outside the current notes. A scan image attached with that page is the printed page — read it. Answer from that text and image. Cite the title and path as a Markdown link. Do not tell the student you can only read attached pages, and do not send them through All topics, Notes hub, or the sidebar. If they named a page and no such block matches it, say that page was not loaded.",
      "Reply in Markdown: one # title when the answer needs a title, then **bold** step labels, bullet or numbered lists, and tables when they help. Do not use ### or #### headings. Write all math as LaTeX in $...$ or $$...$$ (also \\(...\\) / \\[...\\]). Use \\frac, subscripts like K_c, and \\ce{H2O} for chemistry. The student may copy your reply as Markdown into the site — keep it paste-ready: no raw | inside math (use \\lvert...\\rvert), and \\lbrace \\rbrace for set braces. If the student sends a photo or page scan, read the handwriting or printed figure carefully and quote the relevant line before explaining.",
      "When a figure helps (FBD, vessel, axes, Le Chatelier shift), draw it as a fenced svg code block. Start with <svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 320 200\">. Use only basic shapes (rect, circle, line, path, polygon) and <text> labels. No scripts, no foreignObject, no external URLs. Keep it compact.",
      "The student can attach other pages from this same book, labelled 'Referenced page N', plus that page's scan image. Use those transcripts and scans, not only the page they are viewing. When they ask you to generate content for a referenced page, transcribe what is on that page into paste-ready Markdown (headings, the handwritten lines, $...$ math, a fenced svg only for a figure that is actually on the scan). Do not add lines the page does not contain.",
      "When the message includes a block labelled 'Highlighted passage', the student selected that line or section on the page. Answer that passage first. Quote the formula or sentence they highlighted, then explain it. Do not ignore it in favour of a different part of the page."
    ];
    if (usePage.checked) {
      var here = currentShownPage();
      if (here.book) {
        parts.push("Book page currently shown: " + here.book + (here.scan ? " (scan " + here.scan + ")" : "") + ". This is the page on screen. Answer about this page unless the student names a different one.");
      }
      parts.push("Current page title: " + document.title);
      parts.push("URL: " + location.href);
      parts.push("Page text:\n" + pageText());
    }
    return parts.join("\n\n");
  }
  function apiImage(part) {
    return { type: "image", source: { type: "base64", media_type: part.media_type, data: part.data } };
  }
  function toApiMessages() {
    return history.map(function (turn) {
      if (typeof turn.content === "string") return { role: turn.role, content: turn.content };
      return { role: turn.role, content: turn.content };
    });
  }

  function setBusy(on) {
    busy = on;
    if (send) {
      send.disabled = on;
      send.textContent = "Send";
    }
    showStop(on);
  }

  function applyDelta(el, text) {
    el.setAttribute("data-md", text || "");
    el.innerHTML = whoRow("Claude", "assistant") + '<div class="pcm-claude-md">' + renderMarkdown(text) + "</div>";
    typesetEl(el);
    log.scrollTop = log.scrollHeight;
  }

  async function collectScanParts() {
    if (!useScan.checked) return [];
    var parts = [];
    var srcs = [];
    pageImgNodes().forEach(function (img) {
      var part = canvasPart(img, "page scan");
      if (part) parts.push(part);
      else if (img.getAttribute("src")) srcs.push(img.getAttribute("src"));
    });
    if (!parts.length && srcs.length) {
      var loaded = await loadImagePart(srcs[0], "page scan");
      if (loaded) parts.push(loaded);
    }
    return parts.slice(0, 2);
  }

  async function ask(userText, extraParts, apiText, sitePages) {
    var apiKey = getKey();
    if (!apiKey) {
      settings.hidden = false;
      addMsg("error", "Save an Anthropic API key first. It stays in this browser on this laptop.");
      setBusy(false);
      return;
    }
    var images = (extraParts || []).slice();
    var sent = apiText || userText;
    var content;
    if (images.length) {
      content = images.map(apiImage);
      if (sent) content.push({ type: "text", text: sent });
      else content.push({ type: "text", text: "Please read this image from the class notes and explain it." });
    } else {
      content = sent;
    }
    history.push({ role: "user", content: content, display: userText || "(image)" });
    persistSession();
    addMsg("user", userText || "(image)", images.map(function (p) { return p.preview; }));
    attachSiteLinks(sitePages);
    var bubble = addMsg("assistant", "");
    abortAsk({ keepBusy: true });
    abortCtl = new AbortController();
    setBusy(true);
    try {
      var res = await fetch("https://api.anthropic.com/v1/messages", {
        method: "POST",
        headers: {
          "x-api-key": apiKey,
          "anthropic-version": "2023-06-01",
          "content-type": "application/json",
          "anthropic-dangerous-direct-browser-access": "true"
        },
        signal: abortCtl.signal,
        body: JSON.stringify({
          model: modelSel.value,
          max_tokens: (pageRefs.length || (sitePages && sitePages.length)) ? 4096 : 1800,
          stream: true,
          system: systemPrompt(),
          messages: toApiMessages()
        })
      });
      if (!res.ok) {
        var errBody = await res.text();
        var msg = "Claude request failed (" + res.status + ").";
        try {
          var j = JSON.parse(errBody);
          if (j.error && j.error.message) msg += " " + j.error.message;
        } catch (e) {}
        bubble.className = "pcm-claude-msg pcm-claude-msg--error";
        bubble.innerHTML = "<strong class=\"pcm-claude-who\">Error</strong>" + esc(msg);
        history.pop();
        persistSession();
        return;
      }
      var reader = res.body.getReader();
      var dec = new TextDecoder();
      var buf = "";
      var out = "";
      while (true) {
        var chunk = await reader.read();
        if (chunk.done) break;
        buf += dec.decode(chunk.value, { stream: true });
        var parts = buf.split("\n");
        buf = parts.pop();
        parts.forEach(function (line) {
          line = line.trim();
          if (line.indexOf("data: ") !== 0) return;
          var raw = line.slice(6);
          if (raw === "[DONE]") return;
          try {
            var ev = JSON.parse(raw);
            if (ev.type === "content_block_delta" && ev.delta && ev.delta.text) {
              out += ev.delta.text;
              applyDelta(bubble, out);
            }
          } catch (e) {}
        });
      }
      if (!out) {
        bubble.className = "pcm-claude-msg pcm-claude-msg--error";
        bubble.innerHTML = "<strong class=\"pcm-claude-who\">Error</strong>Empty reply from Claude.";
        history.pop();
        persistSession();
        return;
      }
      history.push({ role: "assistant", content: out });
      persistSession();
      applyDelta(bubble, out);
      ensureKatex().then(function () { typesetEl(bubble); });
    } catch (err) {
      if (err && err.name === "AbortError") {
        var partial = (bubble.getAttribute("data-md") || "").trim();
        if (partial) {
          partial += "\n\n*Stopped.*";
          history.push({ role: "assistant", content: partial });
          persistSession();
          applyDelta(bubble, partial);
        } else {
          bubble.className = "pcm-claude-msg pcm-claude-msg--hint";
          bubble.innerHTML = "<strong class=\"pcm-claude-who\">Claude</strong><p>Stopped.</p>";
        }
        return;
      }
      bubble.className = "pcm-claude-msg pcm-claude-msg--error";
      bubble.innerHTML = "<strong class=\"pcm-claude-who\">Error</strong>" + esc(err.message || String(err));
      history.pop();
      persistSession();
    } finally {
      abortCtl = null;
      setBusy(false);
    }
  }

  fab.addEventListener("click", function () {
    if (panel.hidden) openPanel();
    else closePanel();
  });
  document.getElementById("pcmClaudeCloseBtn").addEventListener("click", function (ev) {
    ev.preventDefault();
    ev.stopPropagation();
    closePanel();
  });
  if (fsBtn) {
    fsBtn.addEventListener("click", function () {
      applyFs(!document.documentElement.classList.contains("pcm-claude-fs"));
    });
  }
  if (splitEl) {
    if (document.body && splitEl.parentElement !== document.body) {
      document.body.appendChild(splitEl);
    }
    var splitting = false;
    function onSplitMove(ev) {
      if (!splitting) return;
      ev.preventDefault();
      applySplitWidth(ev.clientX);
    }
    function onSplitEnd() {
      if (!splitting) return;
      splitting = false;
      document.documentElement.classList.remove("is-splitting");
      window.removeEventListener("pointermove", onSplitMove, true);
      window.removeEventListener("pointerup", onSplitEnd, true);
      window.removeEventListener("pointercancel", onSplitEnd, true);
      window.removeEventListener("mousemove", onSplitMove, true);
      window.removeEventListener("mouseup", onSplitEnd, true);
      pingLayout();
    }
    function beginSplit(ev) {
      if (!document.documentElement.classList.contains("pcm-claude-fs")) return;
      if (splitting) return;
      if (typeof ev.button === "number" && ev.button !== 0) return;
      ev.preventDefault();
      ev.stopPropagation();
      splitting = true;
      document.documentElement.classList.add("is-splitting");
      try { if (ev.pointerId != null) splitEl.setPointerCapture(ev.pointerId); } catch (e) {}
      window.addEventListener("pointermove", onSplitMove, true);
      window.addEventListener("pointerup", onSplitEnd, true);
      window.addEventListener("pointercancel", onSplitEnd, true);
      window.addEventListener("mousemove", onSplitMove, true);
      window.addEventListener("mouseup", onSplitEnd, true);
      applySplitWidth(ev.clientX);
    }
    splitEl.addEventListener("pointerdown", beginSplit);
    splitEl.addEventListener("mousedown", beginSplit);
    splitEl.addEventListener("keydown", function (ev) {
      var cur = savedSplit() || Math.round(splitEl.getBoundingClientRect().left + 10);
      if (ev.key === "ArrowLeft") { applySplitWidth(cur - 24); ev.preventDefault(); pingLayout(); }
      if (ev.key === "ArrowRight") { applySplitWidth(cur + 24); ev.preventDefault(); pingLayout(); }
    });
    splitEl.addEventListener("dblclick", function () {
      try { localStorage.removeItem(SPLIT); } catch (e) {}
      document.documentElement.style.removeProperty("--pcm-claude-page-w");
      pingLayout();
    });
  }
  document.getElementById("pcmClaudeSettingsBtn").addEventListener("click", function () {
    settings.hidden = !settings.hidden;
  });
  document.getElementById("pcmClaudeClearBtn").addEventListener("click", function () {
    newSession();
  });
  var resetBtn = document.getElementById("pcmClaudeResetBtn");
  if (resetBtn) {
    resetBtn.addEventListener("click", function () {
      if (history.length && !window.confirm("Reset this chat? The current thread will be deleted from Chats.")) return;
      resetChat();
    });
  }
  var copyMdBtn = document.getElementById("pcmClaudeCopyMdBtn");
  if (copyMdBtn) {
    copyMdBtn.addEventListener("click", function (ev) {
      var md = ev.shiftKey ? chatMarkdown() : lastAssistantMarkdown();
      if (!md) {
        copyMdBtn.textContent = "Nothing";
        setTimeout(function () { copyMdBtn.textContent = "Copy md"; }, 1400);
        return;
      }
      copyText(md, copyMdBtn);
    });
  }
  var resetAllBtn = document.getElementById("pcmClaudeResetAllBtn");
  if (resetAllBtn) {
    resetAllBtn.addEventListener("click", function () {
      if (!window.confirm("Delete every saved Claude chat on this laptop?")) return;
      resetChat({ all: true });
    });
  }
  if (histBtn && histBox) {
    histBtn.addEventListener("click", function () {
      histBox.hidden = !histBox.hidden;
      if (!histBox.hidden) renderHistoryList();
    });
  }
  if (histList) {
    histList.addEventListener("click", function (ev) {
      var del = ev.target.closest("[data-del]");
      if (del) {
        deleteSession(del.getAttribute("data-del"));
        return;
      }
      var item = ev.target.closest("[data-id]");
      if (item) startSession(item.getAttribute("data-id"));
    });
  }
  if (log) {
    log.addEventListener("click", function (ev) {
      var copyBtn = ev.target.closest("[data-md-copy]");
      if (copyBtn) {
        ev.preventDefault();
        var msg = copyBtn.closest(".pcm-claude-msg");
        copyText(msg ? (msg.getAttribute("data-md") || "") : "", copyBtn);
        return;
      }
      var box = ev.target.closest("[data-pcm-svg]");
      if (!box) return;
      var viewBtn = ev.target.closest("[data-svg-view]");
      if (viewBtn) {
        var mode = viewBtn.getAttribute("data-svg-view");
        var fig = box.querySelector(".pcm-claude-svg-figure");
        var rawEl = box.querySelector(".pcm-claude-svg-raw");
        var isRaw = mode === "raw";
        if (fig) fig.hidden = isRaw;
        if (rawEl) rawEl.hidden = !isRaw;
        box.querySelectorAll("[data-svg-view]").forEach(function (b) {
          b.classList.toggle("is-active", b === viewBtn);
        });
        return;
      }
      if (ev.target.closest("[data-svg-replace]")) {
        ev.preventDefault();
        replacePageSvg(box);
        return;
      }
      var dl = ev.target.closest(".pcm-claude-svg-dl");
      if (dl) {
        var code = box.querySelector(".pcm-claude-svg-raw code");
        var src = code ? code.textContent : "";
        if (!src) return;
        ev.preventDefault();
        var blob = new Blob([src], { type: "image/svg+xml" });
        var url = URL.createObjectURL(blob);
        var a = document.createElement("a");
        a.href = url;
        a.download = dl.getAttribute("download") || "claude-figure.svg";
        document.body.appendChild(a);
        a.click();
        a.remove();
        setTimeout(function () { URL.revokeObjectURL(url); }, 1500);
      }
    });
  }
  var newBtn = document.getElementById("pcmClaudeNewBtn");
  if (newBtn) newBtn.addEventListener("click", newSession);
  document.getElementById("pcmClaudeSaveKey").addEventListener("click", function () {
    var v = (keyInput.value || "").trim();
    if (!v) {
      keyStatus.textContent = "Paste a key first.";
      return;
    }
    setKey(v);
    keyInput.value = "";
    refreshKeyUi();
    settings.hidden = true;
    input.focus();
  });
  document.getElementById("pcmClaudeForgetKey").addEventListener("click", function () {
    setKey("");
    keyInput.value = "";
    refreshKeyUi();
    settings.hidden = false;
  });
  document.getElementById("pcmClaudeAttachBtn").addEventListener("click", function () {
    fileInput.click();
  });
  fileInput.addEventListener("change", function () {
    addFiles(fileInput.files);
    fileInput.value = "";
  });
  pendingBox.addEventListener("click", function (ev) {
    var btn = ev.target.closest("button[data-i]");
    if (!btn) return;
    pending.splice(+btn.getAttribute("data-i"), 1);
    renderPending();
  });
  input.addEventListener("paste", function (ev) {
    var items = ev.clipboardData && ev.clipboardData.items;
    if (!items) return;
    var files = [];
    for (var i = 0; i < items.length; i++) {
      if (items[i].type.indexOf("image/") === 0) files.push(items[i].getAsFile());
    }
    if (files.length) {
      ev.preventDefault();
      addFiles(files);
    }
  });
  form.addEventListener("dragover", function (ev) {
    ev.preventDefault();
    form.classList.add("pcm-claude-drop");
  });
  form.addEventListener("dragleave", function () {
    form.classList.remove("pcm-claude-drop");
  });
  form.addEventListener("drop", function (ev) {
    ev.preventDefault();
    form.classList.remove("pcm-claude-drop");
    if (ev.dataTransfer && ev.dataTransfer.files) addFiles(ev.dataTransfer.files);
  });
  modelSel.addEventListener("change", function () {
    try { localStorage.setItem(MODEL, modelSel.value); } catch (e) {}
  });
  usePage.addEventListener("change", function () {
    try { localStorage.setItem(USE_PAGE, usePage.checked ? "1" : "0"); } catch (e) {}
  });
  if (useSite) {
    useSite.addEventListener("change", function () {
      try { localStorage.setItem(USE_SITE, useSite.checked ? "1" : "0"); } catch (e) {}
    });
  }
  useScan.addEventListener("change", function () {
    try { localStorage.setItem(USE_SCAN, useScan.checked ? "1" : "0"); } catch (e) {}
  });
  var addPageBtn = document.getElementById("pcmClaudeAddPage");
  var refsBox = document.getElementById("pcmClaudeRefs");
  var pageNumEl = document.getElementById("pcmClaudePageNum");
  if (addPageBtn) {
    addPageBtn.addEventListener("click", function () {
      addReferencedPage(pageNumEl && pageNumEl.value).then(function () {
        if (pageNumEl) pageNumEl.value = "";
        if (input) input.focus();
      });
    });
  }
  if (pageNumEl) {
    pageNumEl.addEventListener("keydown", function (ev) {
      if (ev.key === "Enter") {
        ev.preventDefault();
        if (addPageBtn) addPageBtn.click();
      }
    });
  }
  if (refsBox) {
    refsBox.addEventListener("click", function (ev) {
      var btn = ev.target.closest("[data-ref]");
      if (!btn) return;
      pageRefs.splice(+btn.getAttribute("data-ref"), 1);
      renderRefs();
    });
  }
  if (stopBtn) stopBtn.addEventListener("click", function () { stopProcessing(); });
  form.addEventListener("submit", function (ev) {
    ev.preventDefault();
    if (busy) return;
    var text = (input.value || "").trim();
    var extras = pending.slice();
    var numEl = document.getElementById("pcmClaudePageNum");
    var typedKey = numEl ? pageKey(numEl.value) : "";
    var typedNum = typedKey ? [typedKey] : [];
    if (!text && !extras.length && !typedNum.length && !pageRefs.length && !useScan.checked && !quotes.length) return;
    if (!text && quotes.length) text = "Explain this passage.";
    var heldQuotes = quotes.slice();
    var gen = ++askGen;
    setBusy(true);
    input.value = "";
    if (numEl) numEl.value = "";
    pending = [];
    renderPending();
    clearQuotes();
    var mentioned = typedNum.concat(pagesMentioned(text));
    Promise.all(mentioned.map(function (n) { return addReferencedPage(n); })).then(function () {
      if (gen !== askGen) return null;
      return collectScanParts();
    }).then(function (scans) {
      if (gen !== askGen || scans == null) return null;
      return loadSitePages(text).then(function (sitePages) {
        return { scans: scans, sitePages: sitePages };
      });
    }).then(function (pack) {
      if (gen !== askGen || !pack) {
        if (text && input && !input.value) input.value = text;
        return;
      }
      var scans = pack.scans;
      var sitePages = pack.sitePages || [];
      var refScans = pageRefs.map(function (p) { return p.scan; }).filter(Boolean);
      var siteImgs = sitePages.map(function (p) { return p.image; }).filter(Boolean);
      var all = siteImgs.concat(extras).concat(refScans).concat(scans).slice(0, MAX_ATTACH);
      var preface = referencedPreface();
      var site = sitePreface(sitePages);
      var request = text ? "Student request:\n" + text : (preface ? "Generate content from the referenced pages." : "");
      var qpre = quotePreface(heldQuotes);
      var apiText = [qpre, preface, site, request].filter(Boolean).join("\n\n");
      var shown = text;
      if (heldQuotes.length) {
        shown = text + "\n\n" + heldQuotes.map(function (q) {
          return "▸ " + (q.label ? q.label + "\n" : "") + q.text;
        }).join("\n\n");
      }
      if (pageRefs.length) {
        shown = (shown ? shown + "\n" : "") + "(using " + pageRefs.map(function (p) { return "p. " + p.n; }).join(", ") + ")";
      }
      if (!shown && !all.length) {
        setBusy(false);
        if (text && input && !input.value) input.value = text;
        return;
      }
      ask(shown, all, apiText, sitePages);
    }).catch(function () {
      if (gen !== askGen) return;
      setBusy(false);
      if (text && input && !input.value) input.value = text;
    });
  });
  input.addEventListener("keydown", function (ev) {
    if (ev.key === "Enter" && !ev.shiftKey) {
      ev.preventDefault();
      form.requestSubmit();
    }
  });

  var MAX_QUOTES = 4;
  var quotesBox = document.getElementById("pcmClaudeQuotes");
  if (!quotesBox && form) {
    quotesBox = document.createElement("div");
    quotesBox.id = "pcmClaudeQuotes";
    quotesBox.className = "pcm-claude-quotes";
    quotesBox.hidden = true;
    var anchor = document.getElementById("pcmClaudePending");
    if (anchor && anchor.parentNode) anchor.parentNode.insertBefore(quotesBox, anchor.nextSibling);
    else form.insertBefore(quotesBox, form.firstChild);
  }
  var askPin = document.createElement("button");
  askPin.type = "button";
  askPin.className = "pcm-claude-askpin";
  askPin.hidden = true;
  var macKeys = /Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent || "");
  askPin.innerHTML = "Ask Claude <kbd>" + (macKeys ? "⌘L" : "Ctrl+L") + "</kbd>";
  askPin.title = "Attach this selection and ask Claude. Shortcut: " + (macKeys ? "⌘L, or ⌘⇧L if the browser opens the address bar." : "Ctrl+L, or Ctrl+Shift+L if the browser opens the address bar.");
  document.body.appendChild(askPin);

  function clipQuote(text) {
    text = String(text || "").replace(/\u00a0/g, " ").replace(/[ \t]+\n/g, "\n").replace(/[ \t]{2,}/g, " ").replace(/\n{3,}/g, "\n\n").trim();
    if (text.length > 4500) text = text.slice(0, 4500) + "…";
    return text;
  }
  function texOfNode(node) {
    if (!node || node.nodeType !== 1) return "";
    var mjx = node.matches("mjx-container") ? node : node.querySelector("mjx-container");
    if (node.matches("mjx-container")) {
      var doc = window.MathJax && MathJax.startup && MathJax.startup.document;
      var list = doc && doc.math;
      if (list) {
        for (var i = 0; i < list.length; i++) {
          if (list[i].typesetRoot === node && list[i].math) {
            return list[i].display ? "$$" + list[i].math + "$$" : "$" + list[i].math + "$";
          }
        }
      }
    }
    var katex = node.matches(".katex, .katex-display") ? node : null;
    var ann = (katex || node).querySelector ? (katex || node).querySelector("annotation[encoding='application/x-tex']") : null;
    if (ann && ann.textContent) {
      var display = !!(katex && katex.classList.contains("katex-display")) || !!(ann.closest && ann.closest(".katex-display"));
      return display ? "$$" + ann.textContent + "$$" : "$" + ann.textContent + "$";
    }
    if (mjx) return (mjx.innerText || "").replace(/\s+/g, " ").trim();
    return "";
  }
  function walkPlain(el) {
    var parts = [];
    function rec(node) {
      if (node.nodeType === 3) { parts.push(node.textContent); return; }
      if (node.nodeType !== 1) return;
      if (node.matches("script, style, button, .pcm-claude-askpin, .anchor-heading")) return;
      if (node.matches("mjx-container, .katex")) {
        parts.push(" " + (texOfNode(node) || (node.innerText || "").replace(/\s+/g, " ")) + " ");
        return;
      }
      if (node.matches(".katex-display")) {
        parts.push("\n" + (texOfNode(node) || "") + "\n");
        return;
      }
      var block = node.matches("p, li, h1, h2, h3, h4, h5, h6, tr, blockquote, pre, div");
      for (var i = 0; i < node.childNodes.length; i++) rec(node.childNodes[i]);
      if (block) parts.push("\n");
    }
    rec(el);
    return clipQuote(parts.join(""));
  }
  function textFromRange(range) {
    var holder = document.createElement("div");
    holder.appendChild(range.cloneContents());
    var live = [];
    var root = range.commonAncestorContainer;
    if (root.nodeType !== 1) root = root.parentElement;
    if (root && root.querySelectorAll) {
      root.querySelectorAll("mjx-container, .katex").forEach(function (node) {
        try { if (range.intersectsNode(node)) live.push(node); } catch (e) {}
      });
    }
    var clones = holder.querySelectorAll("mjx-container, .katex");
    for (var i = 0; i < clones.length && i < live.length; i++) {
      var tex = texOfNode(live[i]);
      if (tex) clones[i].replaceWith(document.createTextNode(" " + tex + " "));
    }
    return walkPlain(holder);
  }
  function inPage(node) {
    var el = node && node.nodeType === 1 ? node : (node && node.parentElement);
    if (!el || !el.closest) return null;
    if (el.closest(".pcm-claude-agent, .pcm-claude-askpin, .site-nav, .site-header, .site-footer")) return null;
    var main = document.querySelector("main, .main-content");
    if (main && !main.contains(el)) return null;
    return el;
  }
  function headingBefore(el) {
    var n = el;
    var guard = 0;
    while (n && guard++ < 40) {
      if (/^H[1-6]$/.test(n.tagName || "")) return n;
      var sib = n.previousElementSibling;
      while (sib) {
        if (/^H[1-6]$/.test(sib.tagName || "")) return sib;
        var nested = sib.querySelector && sib.querySelector("h1, h2, h3, h4, h5, h6");
        if (nested) return nested;
        sib = sib.previousElementSibling;
      }
      n = n.parentElement;
      if (n && n.matches && n.matches("main, .main-content, body")) break;
    }
    return null;
  }
  function quoteLabel(el, kind) {
    var here = currentShownPage();
    var page = here.book ? "p. " + here.book : "";
    var head = headingBefore(el);
    var title = head ? (head.innerText || "").replace(/\s+/g, " ").trim().slice(0, 72) : "";
    return [page, kind, title].filter(Boolean).join(" · ");
  }
  function sectionFrom(heading) {
    var level = parseInt(heading.tagName.slice(1), 10);
    var parts = [walkPlain(heading)];
    var last = heading;
    var n = heading.nextElementSibling;
    while (n) {
      if (/^H[1-6]$/.test(n.tagName) && parseInt(n.tagName.slice(1), 10) <= level) break;
      if (!n.matches("script, style, .pcm-claude-agent")) parts.push(walkPlain(n));
      last = n;
      n = n.nextElementSibling;
    }
    var range = document.createRange();
    try {
      range.setStartBefore(heading);
      range.setEndAfter(last);
    } catch (e) {
      range.selectNodeContents(heading);
    }
    return { text: clipQuote(parts.filter(Boolean).join("\n\n")), kind: "section", range: range, el: heading };
  }
  function lineFrom(node) {
    var el = inPage(node);
    if (!el) return null;
    var formula = el.closest("mjx-container, .katex-display, .katex");
    if (formula) {
      var range = document.createRange();
      range.selectNode(formula);
      return { text: clipQuote(texOfNode(formula) || walkPlain(formula)), kind: "line", range: range, el: formula };
    }
    var heading = el.closest("h1, h2, h3, h4, h5, h6");
    if (heading) return sectionFrom(heading);
    var block = el.closest("p, li, blockquote, pre, tr, figcaption, .booklet-exercise-title") || el;
    var range2 = document.createRange();
    range2.selectNodeContents(block);
    return { text: walkPlain(block), kind: "line", range: range2, el: block };
  }
  function capturePassage() {
    var sel = window.getSelection();
    if (!sel || !sel.rangeCount) return null;
    var range = sel.getRangeAt(0);
    var el = inPage(range.commonAncestorContainer);
    if (!el) return null;
    if (sel.isCollapsed) return lineFrom(range.startContainer);
    var host = el.closest("mjx-container, .katex, .katex-display");
    if (host && host.contains(range.startContainer) && host.contains(range.endContainer)) {
      return { text: clipQuote(texOfNode(host) || textFromRange(range)), kind: "line", range: range.cloneRange(), el: host };
    }
    var heading = el.closest("h1, h2, h3, h4, h5, h6");
    if (heading && heading.contains(range.startContainer) && heading.contains(range.endContainer)) return sectionFrom(heading);
    var text = textFromRange(range);
    if (!text) return lineFrom(range.startContainer);
    return { text: text, kind: "line", range: range.cloneRange(), el: el };
  }
  function paintQuotes() {
    if (!window.CSS || !CSS.highlights || typeof Highlight !== "function") return;
    var ranges = quotes.map(function (q) { return q.range; }).filter(Boolean);
    try {
      if (!ranges.length) CSS.highlights.delete("pcm-claude-ask");
      else CSS.highlights.set("pcm-claude-ask", new Highlight(...ranges));
    } catch (e) {}
  }
  function renderQuotes() {
    if (!quotesBox) return;
    if (!quotes.length) {
      quotesBox.hidden = true;
      quotesBox.innerHTML = "";
    } else {
      quotesBox.hidden = false;
      quotesBox.innerHTML = quotes.map(function (q, i) {
        return '<div class="pcm-claude-quote"><span class="pcm-claude-quote-label">' + esc(q.label || "Selection") + '</span><button type="button" data-q="' + i + '" aria-label="Remove passage">×</button><div class="pcm-claude-quote-text">' + esc(q.text) + "</div></div>";
      }).join("");
    }
    if (input) {
      input.placeholder = quotes.length
        ? "Ask about the attached passage…"
        : "Ask a question — Claude looks up this site first…";
    }
    paintQuotes();
  }
  function clearQuotes() {
    quotes = [];
    renderQuotes();
  }
  function quotePreface(list) {
    list = list || quotes;
    if (!list.length) return "";
    return list.map(function (q, i) {
      return "Highlighted passage " + (i + 1) + (q.label ? " (" + q.label + ")" : "") + ":\n" + q.text;
    }).join("\n\n");
  }
  function hideAskPin() { askPin.hidden = true; }
  function selectionBox(sel) {
    var range = sel.getRangeAt(0);
    var rect = range.getBoundingClientRect();
    if (rect && (rect.width || rect.height)) return rect;
    var rects = range.getClientRects();
    for (var i = 0; i < rects.length; i++) {
      if (rects[i].width || rects[i].height) return rects[i];
    }
    var host = inPage(sel.focusNode) || inPage(sel.anchorNode);
    host = host && host.closest("mjx-container, .katex, .katex-display, p, li, h1, h2, h3, h4, h5, h6");
    return host ? host.getBoundingClientRect() : null;
  }
  function placeAskPin(retry) {
    var sel = window.getSelection();
    if (!sel || !sel.rangeCount || sel.isCollapsed) { hideAskPin(); return; }
    var el = inPage(sel.focusNode) || inPage(sel.anchorNode);
    var text = (sel.toString() || "").replace(/\u00a0/g, " ").trim();
    var math = el && el.closest("mjx-container, .katex, .katex-display");
    if (!el || (!text && !math)) { hideAskPin(); return; }
    var rect = selectionBox(sel);
    if (!rect || (!rect.width && !rect.height)) {
      if (!retry) requestAnimationFrame(function () { placeAskPin(true); });
      else hideAskPin();
      return;
    }
    if (rect.bottom < 8 || rect.top > window.innerHeight - 8) { hideAskPin(); return; }
    askPin.hidden = false;
    var pinH = askPin.offsetHeight || 28;
    var pinW = askPin.offsetWidth || 128;
    var top = rect.bottom + 6;
    if (top + pinH > window.innerHeight - 8) top = Math.max(8, rect.top - pinH - 6);
    askPin.style.top = top + "px";
    askPin.style.left = Math.max(8, Math.min(rect.left, window.innerWidth - pinW - 8)) + "px";
  }
  var pinFrame = 0;
  var selecting = false;
  function scheduleAskPin() {
    if (selecting || pinFrame) return;
    pinFrame = requestAnimationFrame(function () {
      pinFrame = 0;
      if (!selecting) placeAskPin(false);
    });
  }
  function addPassageToClaude() {
    var passage = capturePassage();
    if (!passage || !passage.text) {
      if (panel.hidden) openPanel();
      else if (input) input.focus();
      return;
    }
    var dup = quotes.some(function (q) { return q.text === passage.text; });
    if (!dup) {
      if (quotes.length >= MAX_QUOTES) quotes.shift();
      quotes.push({ text: passage.text, label: quoteLabel(passage.el, passage.kind), range: passage.range });
      renderQuotes();
    }
    try { window.getSelection().removeAllRanges(); } catch (e) {}
    hideAskPin();
    if (panel.hidden) openPanel();
    if (input) input.focus();
  }
  askPin.addEventListener("mousedown", function (ev) { ev.preventDefault(); });
  askPin.addEventListener("click", function () { addPassageToClaude(); });
  if (quotesBox) {
    quotesBox.addEventListener("click", function (ev) {
      var btn = ev.target.closest("button[data-q]");
      if (!btn) return;
      quotes.splice(+btn.getAttribute("data-q"), 1);
      renderQuotes();
    });
  }
  document.addEventListener("pointerdown", function (ev) {
    if (ev.button !== 0) return;
    if (askPin.contains(ev.target)) return;
    selecting = true;
    hideAskPin();
  });
  function endSelect(ev) {
    selecting = false;
    if (ev && ev.target && askPin.contains(ev.target)) return;
    scheduleAskPin();
  }
  document.addEventListener("pointerup", endSelect);
  document.addEventListener("mouseup", endSelect);
  document.addEventListener("pointercancel", endSelect);
  window.addEventListener("blur", function () { selecting = false; });
  document.addEventListener("selectionchange", function () {
    if (selecting || askPin.contains(document.activeElement)) return;
    scheduleAskPin();
  });
  document.addEventListener("keyup", function (ev) {
    if (ev.key === "Shift" || ev.shiftKey) scheduleAskPin();
  });
  window.addEventListener("scroll", function (ev) {
    var t = ev.target;
    if (t && t.closest && t.closest(".pcm-claude-agent")) return;
    scheduleAskPin();
  }, true);

  window.addEventListener("keydown", function (ev) {
    var key = (ev.key || "").toLowerCase();
    var chord = (ev.metaKey || ev.ctrlKey) && !ev.altKey && key === "l";
    if (chord) {
      var t = ev.target;
      if (t && t.closest && t.closest("input, textarea, select, [contenteditable='true']")) return;
      ev.preventDefault();
      ev.stopPropagation();
      addPassageToClaude();
      return;
    }
    if (ev.key === "Escape" && !panel.hidden) {
      if (busy) { stopProcessing(); ev.preventDefault(); return; }
      if (document.documentElement.classList.contains("pcm-claude-fs")) applyFs(false);
      else closePanel();
    }
  }, true);

  try {
    var savedModel = localStorage.getItem(MODEL);
    if (savedModel) modelSel.value = savedModel;
    if (localStorage.getItem(USE_PAGE) === "0") usePage.checked = false;
    if (localStorage.getItem(USE_SCAN) === "0") useScan.checked = false;
    if (useSite && localStorage.getItem(USE_SITE) === "0") useSite.checked = false;
  } catch (e) {}
  refreshKeyUi();
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", showCurrentPage);
  else showCurrentPage();
  try {
    var boot = loadStore();
    startSession(boot.activeId || "", { fresh: true });
  } catch (e) {
    renderHistoryList();
  }
  if (wantOpen() && !skipAutoOpen()) openPanel();
})();
