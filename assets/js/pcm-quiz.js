/* Interactive MCQ quiz.
   Markup: <div class="pcm-quiz"><script type="application/json" class="pcm-quiz-data">{...}</script></div>
   Data:   { id, title, questions: [{ q, options: [...], answer: <0-based index>, reason }] }
   Attempts and the in-progress draft are kept in localStorage under "pcm-quiz:<id>". */
(function () {
  'use strict';

  var LETTERS = 'abcdefghij';
  var STORE_PREFIX = 'pcm-quiz:';

  function el(tag, cls, html) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (html != null) n.innerHTML = html;
    return n;
  }

  function loadStore(id) {
    try {
      var s = JSON.parse(localStorage.getItem(STORE_PREFIX + id));
      if (s && Array.isArray(s.attempts)) return s;
    } catch (e) {}
    return { attempts: [], draft: null, name: '' };
  }

  function saveStore(id, store) {
    try { localStorage.setItem(STORE_PREFIX + id, JSON.stringify(store)); } catch (e) {}
  }

  function fmtDuration(sec) {
    var m = Math.floor(sec / 60), s = sec % 60;
    return m + 'm ' + (s < 10 ? '0' : '') + s + 's';
  }

  function fmtDate(iso) {
    var d = new Date(iso);
    return isNaN(d) ? iso : d.toLocaleString();
  }

  function download(filename, text, mime) {
    var blob = new Blob([text], { type: mime });
    var url = URL.createObjectURL(blob);
    var a = document.createElement('a');
    a.href = url;
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(url); }, 1000);
  }

  function csvCell(v) {
    v = v == null ? '' : String(v);
    return /[",\n]/.test(v) ? '"' + v.replace(/"/g, '""') + '"' : v;
  }

  function typesetWhenReady(root) {
    var tries = 0;
    (function wait() {
      if (window.MathJax && MathJax.startup && MathJax.startup.promise) {
        MathJax.startup.promise.then(function () {
          /* Skip nodes the initial page typeset already handled; re-typesetting nests containers. */
          if (root.querySelector('mjx-container')) return;
          if (MathJax.typesetPromise) MathJax.typesetPromise([root]);
        });
      } else if (tries++ < 50) {
        setTimeout(wait, 200);
      }
    })();
  }

  function initQuiz(host) {
    var dataNode = host.querySelector('script.pcm-quiz-data');
    if (!dataNode) return;
    var data;
    try { data = JSON.parse(dataNode.textContent); } catch (e) {
      host.appendChild(el('p', 'pcm-quiz-error', 'Quiz data could not be loaded.'));
      return;
    }
    var qs = data.questions || [];
    var id = data.id || 'quiz';
    var store = loadStore(id);
    var submitted = false;
    var startedAt = (store.draft && store.draft.startedAt) || Date.now();
    var answers = (store.draft && Array.isArray(store.draft.answers) && store.draft.answers.length === qs.length)
      ? store.draft.answers.slice()
      : qs.map(function () { return null; });

    /* Header: name + progress */
    var head = el('div', 'pcm-quiz-head');
    var nameLabel = el('label', 'pcm-quiz-name', '<span>Name (optional)</span>');
    var nameInput = el('input');
    nameInput.type = 'text';
    nameInput.placeholder = 'Student name';
    nameInput.value = store.name || '';
    nameInput.addEventListener('input', function () {
      store.name = nameInput.value.trim();
      saveStore(id, store);
    });
    nameLabel.appendChild(nameInput);
    var progress = el('div', 'pcm-quiz-progress');
    head.appendChild(nameLabel);
    head.appendChild(progress);
    host.appendChild(head);

    /* Questions */
    var list = el('ol', 'pcm-quiz-list');
    var cards = qs.map(function (item, qi) {
      var li = el('li', 'pcm-quiz-q');
      li.appendChild(el('div', 'pcm-quiz-stem', '<strong>Q' + (qi + 1) + '.</strong> ' + item.q));
      var opts = el('div', 'pcm-quiz-options');
      item.options.forEach(function (opt, oi) {
        var lab = el('label', 'pcm-quiz-opt');
        var input = el('input');
        input.type = 'radio';
        input.name = id + '-q' + qi;
        input.value = oi;
        if (answers[qi] === oi) input.checked = true;
        input.addEventListener('change', function () {
          answers[qi] = oi;
          li.classList.remove('is-unanswered');
          saveDraft();
          updateProgress();
        });
        lab.appendChild(input);
        lab.appendChild(el('span', 'pcm-quiz-opt-text', '(' + LETTERS[oi] + ') ' + opt));
        opts.appendChild(lab);
      });
      li.appendChild(opts);
      var fb = el('div', 'pcm-quiz-feedback');
      fb.hidden = true;
      li.appendChild(fb);
      var reason = el('div', 'pcm-quiz-reason', item.reason || '');
      reason.hidden = true;
      li.appendChild(reason);
      list.appendChild(li);
      return { li: li, opts: opts, fb: fb, reason: reason };
    });
    host.appendChild(list);

    /* Controls */
    var controls = el('div', 'pcm-quiz-controls');
    var submitBtn = el('button', 'pcm-quiz-btn pcm-quiz-btn--primary', 'Submit quiz');
    var resetBtn = el('button', 'pcm-quiz-btn', 'Clear answers');
    submitBtn.type = resetBtn.type = 'button';
    controls.appendChild(submitBtn);
    controls.appendChild(resetBtn);
    host.appendChild(controls);

    var result = el('div', 'pcm-quiz-result');
    result.hidden = true;
    host.appendChild(result);

    /* Answer key, revealed after submission */
    var key = el('div', 'pcm-quiz-key');
    key.hidden = true;
    var keyRows = qs.map(function (item, qi) {
      return '<tr><td>' + (qi + 1) + '</td><td>(' + LETTERS[item.answer] + ')</td><td>' + (item.reason || '') + '</td></tr>';
    }).join('');
    key.innerHTML = '<h3>Answer key</h3><table><thead><tr><th>Q</th><th>Ans</th><th>Reason</th></tr></thead><tbody>' +
      keyRows + '</tbody></table>';
    host.appendChild(key);

    /* Saved attempts */
    var history = el('div', 'pcm-quiz-history');
    host.appendChild(history);

    function saveDraft() {
      store.draft = { startedAt: startedAt, answers: answers };
      saveStore(id, store);
    }

    function updateProgress() {
      var done = answers.filter(function (a) { return a !== null; }).length;
      progress.textContent = submitted ? 'Submitted' : done + ' / ' + qs.length + ' answered';
    }

    function setLocked(locked) {
      host.querySelectorAll('.pcm-quiz-opt input').forEach(function (i) { i.disabled = locked; });
    }

    function clearMarks() {
      cards.forEach(function (c) {
        c.li.classList.remove('is-correct', 'is-wrong', 'is-unanswered', 'is-skipped');
        c.fb.hidden = true;
        c.reason.hidden = true;
        c.opts.querySelectorAll('.pcm-quiz-opt').forEach(function (o) {
          o.classList.remove('opt-correct', 'opt-wrong');
        });
      });
    }

    function submit() {
      var blank = [];
      answers.forEach(function (a, i) { if (a === null) blank.push(i); });
      if (blank.length) {
        blank.forEach(function (i) { cards[i].li.classList.add('is-unanswered'); });
        if (!window.confirm(blank.length + ' question(s) unanswered. Submit anyway?')) {
          cards[blank[0]].li.scrollIntoView({ behavior: 'smooth', block: 'center' });
          return;
        }
      }
      submitted = true;
      setLocked(true);
      var score = 0;
      var detail = qs.map(function (item, qi) {
        var c = cards[qi];
        var chosen = answers[qi];
        var ok = chosen === item.answer;
        if (ok) score++;
        c.li.classList.remove('is-unanswered');
        c.li.classList.add(ok ? 'is-correct' : (chosen === null ? 'is-skipped' : 'is-wrong'));
        var optEls = c.opts.querySelectorAll('.pcm-quiz-opt');
        optEls[item.answer].classList.add('opt-correct');
        if (chosen !== null && !ok) optEls[chosen].classList.add('opt-wrong');
        c.fb.textContent = ok ? 'Correct' :
          (chosen === null ? 'Not answered' : 'Incorrect') + ' — correct answer is (' + LETTERS[item.answer] + ')';
        c.fb.hidden = false;
        c.reason.hidden = !item.reason;
        return {
          q: qi + 1,
          chosen: chosen === null ? null : LETTERS[chosen],
          correct: LETTERS[item.answer],
          isCorrect: ok
        };
      });
      var duration = Math.max(0, Math.round((Date.now() - startedAt) / 1000));
      var attempt = {
        timestamp: new Date().toISOString(),
        name: nameInput.value.trim(),
        score: score,
        total: qs.length,
        percent: Math.round((score / qs.length) * 1000) / 10,
        durationSec: duration,
        answers: detail
      };
      store.attempts.push(attempt);
      store.draft = null;
      saveStore(id, store);

      var wrong = detail.filter(function (d) { return !d.isCorrect; }).map(function (d) { return 'Q' + d.q; });
      result.innerHTML =
        '<div class="pcm-quiz-score">' + score + ' / ' + qs.length + ' <span>(' + attempt.percent + '%)</span></div>' +
        '<div class="pcm-quiz-meta">Time taken: ' + fmtDuration(duration) + ' · Attempt #' + store.attempts.length + ' saved on this device</div>' +
        (wrong.length ? '<div class="pcm-quiz-meta">Review: ' + wrong.join(', ') + '</div>' : '<div class="pcm-quiz-meta">All correct.</div>');
      result.hidden = false;
      key.hidden = false;
      submitBtn.textContent = 'Retake quiz';
      updateProgress();
      renderHistory();
      result.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }

    function restart() {
      submitted = false;
      answers = qs.map(function () { return null; });
      startedAt = Date.now();
      host.querySelectorAll('.pcm-quiz-opt input').forEach(function (i) { i.checked = false; });
      setLocked(false);
      clearMarks();
      result.hidden = true;
      key.hidden = true;
      submitBtn.textContent = 'Submit quiz';
      saveDraft();
      updateProgress();
    }

    submitBtn.addEventListener('click', function () {
      if (submitted) {
        restart();
        list.scrollIntoView({ behavior: 'smooth', block: 'start' });
      } else {
        submit();
      }
    });
    resetBtn.addEventListener('click', function () {
      if (submitted || window.confirm('Clear all selected answers?')) restart();
    });

    function exportJSON() {
      var payload = { quiz: id, title: data.title || '', exportedAt: new Date().toISOString(), attempts: store.attempts };
      download(id + '-results.json', JSON.stringify(payload, null, 2), 'application/json');
    }

    function exportCSV() {
      var header = ['attempt', 'timestamp', 'name', 'score', 'total', 'percent', 'duration_sec']
        .concat(qs.map(function (_, i) { return 'Q' + (i + 1); }));
      var rows = [header.join(',')];
      store.attempts.forEach(function (a, ai) {
        var cells = [ai + 1, a.timestamp, a.name, a.score, a.total, a.percent, a.durationSec]
          .concat(a.answers.map(function (d) {
            return (d.chosen || '-') + (d.isCorrect ? '' : ' (ans ' + d.correct + ')');
          }));
        rows.push(cells.map(csvCell).join(','));
      });
      download(id + '-results.csv', rows.join('\n'), 'text/csv');
    }

    function renderHistory() {
      history.innerHTML = '';
      history.appendChild(el('h3', null, 'Your saved attempts'));
      if (!store.attempts.length) {
        history.appendChild(el('p', 'pcm-quiz-meta', 'No attempts yet. Results are stored only in this browser.'));
        return;
      }
      var rows = store.attempts.map(function (a, i) {
        return '<tr><td>' + (i + 1) + '</td><td>' + fmtDate(a.timestamp) + '</td><td>' +
          (a.name ? a.name.replace(/</g, '&lt;') : '—') + '</td><td>' + a.score + ' / ' + a.total +
          '</td><td>' + a.percent + '%</td><td>' + fmtDuration(a.durationSec) + '</td></tr>';
      }).reverse().join('');
      history.appendChild(el('table', null,
        '<thead><tr><th>#</th><th>Date</th><th>Name</th><th>Score</th><th>%</th><th>Time</th></tr></thead><tbody>' + rows + '</tbody>'));
      var bar = el('div', 'pcm-quiz-controls');
      var j = el('button', 'pcm-quiz-btn', 'Download JSON');
      var c = el('button', 'pcm-quiz-btn', 'Download CSV');
      var x = el('button', 'pcm-quiz-btn pcm-quiz-btn--danger', 'Clear history');
      j.type = c.type = x.type = 'button';
      j.addEventListener('click', exportJSON);
      c.addEventListener('click', exportCSV);
      x.addEventListener('click', function () {
        if (!window.confirm('Delete all saved attempts for this quiz from this browser?')) return;
        store.attempts = [];
        saveStore(id, store);
        renderHistory();
      });
      bar.appendChild(j);
      bar.appendChild(c);
      bar.appendChild(x);
      history.appendChild(bar);
    }

    updateProgress();
    renderHistory();
    typesetWhenReady(host);
  }

  function init() {
    document.querySelectorAll('.pcm-quiz').forEach(initQuiz);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
