/* 印刷ボタン、入力欄の保存、名前入りなぞり書きの組み立て。入力内容はこの端末のブラウザ(localStorage)にだけ保存され、送信されません。 */
(function () {
  var KEY = 'tsukue:';
  var ls = {
    get: function (k, d) { try { var v = localStorage.getItem(KEY + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(KEY + k, JSON.stringify(v)); } catch (e) {} }
  };
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function nameSheet(name) {
    var chars = Array.from(name.replace(/\s/g, '')).slice(0, 6);
    var inner;
    if (!chars.length) {
      inner = '<p class="empty">名前を入力すると、ここになぞり書きの練習が作られます。</p>';
    } else {
      var rows = chars.map(function (c) {
        c = esc(c);
        return '<div class="trow"><div class="tb model">' + c + '</div><div class="tb">' + c + '</div><div class="tb">' + c + '</div><div class="tb"></div><div class="tb"></div><div class="tb"></div></div>';
      }).join('');
      var full = '<div class="trow full">' + chars.map(function (c) { return '<div class="tb">' + esc(c) + '</div>'; }).join('') +
        new Array(6 - chars.length + 1).join('<div class="tb"></div>') + '</div>';
      inner = '<div class="trows">' + rows + full + '</div>';
    }
    return '<div class="sh"><h2>ひらがな れんしゅう<small>うすい じを なぞろう</small></h2>' +
      '<div class="nmline"><span>なまえ</span><i>' + esc(name) + '</i></div>' + inner + '</div>';
  }


  /* ローマ字の名前入りなぞりがき(abc-name)。英字だけを使い、8文字まで */
  function abcNameSheet(name) {
    var chars = Array.from(name.replace(/[^A-Za-z]/g, '')).slice(0, 8);
    var inner;
    if (!chars.length) {
      inner = '<p class="empty">お名前をローマ字で入力すると、ここになぞり書きの練習が作られます。</p>';
    } else {
      var blank = '<div class="tb"></div>';
      var rows = chars.map(function (c) {
        return '<div class="trow t8"><div class="tb model">' + c + '</div><div class="tb">' + c + '</div><div class="tb">' + c + '</div><div class="tb">' + c + '</div>' + new Array(5).join(blank) + '</div>';
      }).join('');
      var full = '<div class="trow t8 full">' + chars.map(function (c) { return '<div class="tb">' + c + '</div>'; }).join('') +
        new Array(8 - chars.length + 1).join(blank) + '</div>';
      inner = '<div class="trows">' + rows + full + '</div>';
    }
    return '<div class="sh abc"><h2>なまえ アルファベット<small>うすい もじを なぞろう</small></h2>' +
      '<div class="nmline"><span>なまえ</span><i>' + esc(chars.join('')) + '</i></div>' + inner + '</div>';
  }

  function bindInputs(scope) {
    Array.prototype.forEach.call(scope.querySelectorAll('input[data-k]'), function (el) {
      el.value = ls.get('f:' + el.getAttribute('data-k'), el.getAttribute('data-d') || '');
      el.addEventListener('input', function () { ls.set('f:' + el.getAttribute('data-k'), el.value); });
    });
  }

  var sheet = document.querySelector('.sheet');
  if (sheet) {
    var nin = document.getElementById('nameIn');
    if (nin) {
      var isAbc = sheet.getAttribute('data-sheet') === 'abc-name';
      var mk = isAbc ? abcNameSheet : nameSheet, key = isAbc ? 'abcname' : 'name';
      nin.value = ls.get(key, '');
      sheet.innerHTML = mk(nin.value);
      nin.addEventListener('input', function () { ls.set(key, nin.value); sheet.innerHTML = mk(nin.value); });
    }
    bindInputs(sheet);
  }

  /* 月ごとのカレンダー: 年を選ぶと、その年の曜日に合わせて日付を作り直す(日曜はじまり)。tools/make_calendar.py と同じ決まり */
  var cal = document.querySelector('.sheet .cal[data-cal-month]');
  if (cal) {
    var calMonth = +cal.getAttribute('data-cal-month');
    var calSel = document.getElementById('calYear');
    var WD = ['にち', 'げつ', 'か', 'すい', 'もく', 'きん', 'ど'];
    var renderCal = function (y) {
      var first = new Date(y, calMonth - 1, 1).getDay();
      var days = new Date(y, calMonth, 0).getDate();
      var rows = Math.ceil((first + days) / 7);
      var html = WD.map(function (w) { return '<div class="cw">' + w + '</div>'; }).join('');
      for (var i = 0; i < rows * 7; i++) {
        var d = i - first + 1;
        html += (d >= 1 && d <= days) ? '<div class="cd"><b>' + d + '</b></div>' : '<div class="cd"></div>';
      }
      Array.prototype.forEach.call(cal.querySelectorAll('.cg'), function (g) { g.innerHTML = html; });
      cal.style.setProperty('--c', Math.min(86 / 7, 42 / rows).toFixed(3));
      var t = document.querySelector('.sheet [data-cal-title]');
      if (t) t.textContent = y + '年 ' + calMonth + '月';
    };
    if (calSel) {
      var y0 = +ls.get('calyear', +cal.getAttribute('data-cal-year'));
      if (!Array.prototype.some.call(calSel.options, function (o) { return +o.value === y0; })) y0 = +cal.getAttribute('data-cal-year');
      calSel.value = String(y0);
      renderCal(y0);
      calSel.addEventListener('change', function () { ls.set('calyear', +calSel.value); renderCal(+calSel.value); });
    }
  }
  Array.prototype.forEach.call(document.querySelectorAll('[data-share]'), function (box) {
    var url = box.getAttribute('data-url'), title = box.getAttribute('data-title');
    var ok = box.querySelector('.share-ok');
    function say(m) { ok.textContent = m; setTimeout(function () { ok.textContent = ''; }, 2500); }
    var nat = box.querySelector('[data-share-native]');
    if (nat && navigator.share) {
      nat.hidden = false;
      nat.addEventListener('click', function () {
        navigator.share({ title: title, url: url }).catch(function () {});
      });
    }
    var cp = box.querySelector('[data-share-copy]');
    cp.addEventListener('click', function () {
      function fallback() {
        var ta = document.createElement('textarea');
        ta.value = url; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
        document.body.appendChild(ta); ta.select();
        var done = false;
        try { done = document.execCommand('copy'); } catch (e) {}
        document.body.removeChild(ta);
        say(done ? 'コピーしました' : 'コピーできませんでした');
      }
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(url).then(function () { say('コピーしました'); }, fallback);
      } else { fallback(); }
    });
  });
  Array.prototype.forEach.call(document.querySelectorAll('[data-print]'), function (b) {
    b.addEventListener('click', function () { window.print(); });
  });
})();

/* 印刷した回数を数える(印刷ボタンでも、ブラウザの印刷でも)。送るのはページの種類だけで、名前などの入力内容は送らない */
(function () {
  try {
    if (!document.querySelector('[data-print]')) return;
    var last = 0;
    window.addEventListener('beforeprint', function () {
      var now = Date.now();
      if (now - last < 3000) return;
      last = now;
      if (typeof window.gtag === 'function') {
        window.gtag('event', 'print_sheet', { page_path: location.pathname });
      }
    });
  } catch (e) {}
})();

/* 狭い画面でタブが横に並ぶとき、いま開いているタブが見えるようにする */
(function () {
  try {
    var cur = document.querySelector('nav.tabs a[aria-current="page"]');
    var nav = cur && cur.parentNode;
    if (nav && nav.scrollWidth > nav.clientWidth) nav.scrollLeft = Math.max(0, cur.offsetLeft - 16);
  } catch (e) {}
})();
