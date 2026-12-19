/* ==========================================================================
   外贸英语 · 邮件英语学习站 —— 站点交互（零依赖，零构建）
   --------------------------------------------------------------------------
   按页面元素是否存在自动初始化，各页共用同一份文件：
     · 顶栏「目录 ▾」（≤900px）
     · 当前导航高亮 / 正文目录滚动高亮
     · 一键复制（模板、句式）
     · 模板变量实时替换
     · 句式库：分类 + 搜索 + 收藏
     · 检查清单：勾选状态本地记忆
     · 自测：逐题判定 + 计分
   ========================================================================== */
(function () {
  'use strict';

  /* ---------- 小工具 ---------- */
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  /* 本页的规范路径。地址栏可能多带一段小节（/email/checklist/check），
     直接拿 pathname 去比对导航会一条都不亮，故一律以 canonical 为准。 */
  function canonicalPath() {
    var c = document.querySelector('link[rel="canonical"]');
    if (!c) return '';
    try { return new URL(c.href).pathname; } catch (e) { return ''; }
  }
  function store(key, val) {
    try {
      if (val === undefined) return localStorage.getItem(key);
      if (val === null) { localStorage.removeItem(key); return null; }
      localStorage.setItem(key, val);
    } catch (e) { /* 隐私模式：静默降级，不影响阅读 */ }
    return val;
  }
  function storeJSON(key, val) {
    if (val === undefined) {
      try { return JSON.parse(store(key) || '[]'); } catch (e) { return []; }
    }
    store(key, JSON.stringify(val));
    return val;
  }

  var toastTimer = null;
  function toast(msg) {
    var el = $('#te-toast');
    if (!el) {
      el = document.createElement('div');
      el.id = 'te-toast';
      el.setAttribute('role', 'status');
      el.style.cssText = [
        'position:fixed', 'left:50%', 'bottom:28px', 'transform:translateX(-50%) translateY(8px)',
        'padding:9px 16px', 'border-radius:9px', 'font-size:13px', 'font-weight:600',
        'background:var(--color-surface-elevated)', 'color:var(--color-text-primary)',
        'border:1px solid var(--color-border)', 'box-shadow:0 12px 32px rgba(0,0,0,.28)',
        'z-index:300', 'opacity:0', 'transition:opacity .18s, transform .18s',
        'pointer-events:none', 'max-width:calc(100vw - 40px)'
      ].join(';');
      document.body.appendChild(el);
    }
    el.textContent = msg;
    requestAnimationFrame(function () {
      el.style.opacity = '1';
      el.style.transform = 'translateX(-50%) translateY(0)';
    });
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () {
      el.style.opacity = '0';
      el.style.transform = 'translateX(-50%) translateY(8px)';
    }, 1800);
  }

  /* ---------- 复制 ---------- */
  function copyText(text) {
    if (navigator.clipboard && location.protocol !== 'file:') {
      return navigator.clipboard.writeText(text);
    }
    return new Promise(function (resolve, reject) {
      var ta = document.createElement('textarea');
      ta.value = text;
      ta.setAttribute('readonly', '');
      ta.style.cssText = 'position:fixed;top:-1000px;opacity:0';
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand('copy') ? resolve() : reject(new Error('copy failed')); }
      catch (e) { reject(e); }
      finally { document.body.removeChild(ta); }
    });
  }

  document.addEventListener('click', function (e) {
    var btn = e.target.closest('[data-copy]');
    if (!btn) return;
    e.preventDefault();
    var text = btn.getAttribute('data-copy');
    if (text === 'self') {
      var host = btn.closest('[data-copy-host]');
      text = host ? host.innerText : '';
    }
    copyText(text.trim()).then(function () {
      toast('已复制到剪贴板');
      var old = btn.getAttribute('data-label') || btn.textContent;
      btn.setAttribute('data-label', old);
      btn.textContent = '已复制';
      setTimeout(function () { btn.textContent = btn.getAttribute('data-label') || old; }, 1400);
    }).catch(function () {
      toast('复制失败，请手动选中文字');
    });
  });

  /* ---------- 顶栏「目录 ▾」 ---------- */
  (function navToggle() {
    var btn = $('.nav-toggle');
    var nav = $('.navlinks');
    if (!btn || !nav) return;
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) {
        nav.classList.remove('open');
        btn.setAttribute('aria-expanded', 'false');
        btn.focus();
      }
    });
    $$('a', nav).forEach(function (a) {
      a.addEventListener('click', function () {
        nav.classList.remove('open');
        btn.setAttribute('aria-expanded', 'false');
      });
    });
  })();

  /* ---------- 当前导航高亮 ----------
     2026-11-18：站内地址一律不带 .html（/practice、/email/checklist、/glossary/），
     原先「取末段文件名比对」的写法会全部落空，改成把链接解析成绝对路径再比。
     好处是两个首页（/ 与 /email/）不用再靠 data-topic 特判。 */
  (function activeNav() {
    function clean(p) {
      /* 词汇库的页签是真路径（/glossary/abbr|words|sentences），高亮按目录算，
         否则在这三条地址上「行业词汇」这一项不会亮（2026-11-18）。 */
      return p.replace(/index\.html$/, '').replace(/\.html$/, '').replace(/\/+$/, '')
              .replace(/^(\/glossary)\/(abbr|words|sentences)$/, '$1');
    }
    var here = clean(canonicalPath() || location.pathname);
    $$('.navlinks a').forEach(function (a) {
      var href = a.getAttribute('href');
      if (!href) return;
      var path;
      try {
        path = clean(new URL(href, location.href).pathname);
      } catch (e) {
        return;
      }
      if (path === here) {
        a.classList.add('active');
        a.setAttribute('aria-current', 'page');
      }
    });
  })();

  /* ---------- 正文目录滚动高亮 ---------- */
  (function scrollSpy() {
    var links = $$('.toc a[href^="#"]');
    if (!links.length) return;
    var heads = links.map(function (a) {
      return document.getElementById(a.getAttribute('href').slice(1));
    }).filter(Boolean);
    if (!heads.length) return;
    function update() {
      var y = window.scrollY + 110, cur = heads[0];
      heads.forEach(function (h) { if (h.offsetTop <= y) cur = h; });
      links.forEach(function (a) {
        a.classList.toggle('active', a.getAttribute('href') === '#' + cur.id);
      });
    }
    var ticking = false;
    window.addEventListener('scroll', function () {
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(function () { update(); ticking = false; });
    }, { passive: true });
    update();
  })();

  /* ---------- 页内小节：/<page>/<section> 真路径，不再用 #hash ----------
     以前是 /email/checklist#check。用户要求「把 # 改成 /」（2026-11-18），
     和词汇库页签同一套思路：地址栏干净，而且「分享某一节」的能力反而保住了
     （上一版直接抹掉 # 的做法会把小节信息彻底丢掉，用户判定「不对」）。

     约定：地址栏 = 本页 canonical 路径 + '/' + 小节 id，如 /email/checklist/check。
     服务端由 nginx 的 @section 回退到该页 .html（见 deploy/nginx-english.conf）。
     仍然保留：平滑滚动、无障碍焦点跟随、目录高亮；旧的 #check 链接会就地
     收敛成新写法，不会失效。 */
  (function sectionPaths() {
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var SKIP = { main: 1 };            // 跳过链接的目标，是无障碍装置，不算「小节」
    var page = (canonicalPath() || location.pathname).replace(/\/+$/, '') || '/';

    function sectionPath(id) { return (page === '/' ? '' : page) + '/' + id; }
    function setPath(p) {
      if (history.replaceState) history.replaceState(null, '', p + location.search);
    }
    function jump(el, smooth) {
      if (!el.hasAttribute('tabindex')) el.setAttribute('tabindex', '-1');
      try { el.focus({ preventScroll: true }); } catch (e) { el.focus(); }
      el.scrollIntoView({ behavior: (smooth && !reduce) ? 'smooth' : 'auto', block: 'start' });
    }

    $$('a[href^="#"]').forEach(function (a) {
      var href = a.getAttribute('href');
      if (!href || href.length < 2) return;          // 纯 "#" 或空锚点不处理
      var id = href.slice(1);
      a.addEventListener('click', function (e) {
        var target = document.getElementById(id);
        if (!target) return;                          // 目标不在本页就交回浏览器
        e.preventDefault();
        jump(target, true);
        /* 写成 replaceState 而不是让浏览器跳 #：
           一是地址栏不留 #，二是原生锚点每点一次都压一条历史记录，
           连点几个目录后按后退键要逐个回弹。 */
        if (!SKIP[id] && page !== '/') setPath(sectionPath(id));
        else if (location.pathname !== page) setPath(page);
      });
    });

    /* 落地：/<page>/<section>（新写法）或 /<page>#<section>（旧链接）都跳到位，
       并统一收敛成新写法。用即时滚动 —— 从页顶一路滑到第四节很怪。 */
    var arrived = null;
    if (page !== '/' && location.pathname.indexOf(page + '/') === 0) {
      arrived = location.pathname.slice(page.length + 1).replace(/\/+$/, '');
    } else if (location.hash.length > 1) {
      arrived = location.hash.slice(1);
    }
    if (arrived && !SKIP[arrived]) {
      var hit = document.getElementById(arrived);
      if (hit) {
        jump(hit, false);
        setPath(sectionPath(arrived));
      } else if (location.hash) {
        setPath(page);                                // 小节不存在就别停在假地址上
      }
    }
  })();

  /* ---------- 模板库：变量实时替换 ---------- */
  (function templates() {
    var blocks = $$('[data-template]');
    if (!blocks.length) return;

    /* 2026-12-19：不同主题的模板变量分开存。工具栏加 data-vars-key 即独立，
       缺省仍为邮件模板库的 te-tpl-vars（展会模板用 expo-tpl-vars，互不串值）。 */
    var toolbar = $('.tpl-toolbar');
    var KEY = (toolbar && toolbar.getAttribute('data-vars-key')) || 'te-tpl-vars';
    var saved = {};
    try { saved = JSON.parse(store(KEY) || '{}') || {}; } catch (e) { saved = {}; }

    var inputs = $$('[data-var]');
    inputs.forEach(function (inp) {
      var k = inp.getAttribute('data-var');
      if (saved[k]) inp.value = saved[k];
      inp.addEventListener('input', function () {
        saved[k] = inp.value;
        store(KEY, JSON.stringify(saved));
        renderAll();
      });
    });

    function esc(s) {
      return String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
    }

    blocks.forEach(function (block) {
      var pre = $('pre', block);
      if (!pre) return;
      block.__raw = pre.textContent.replace(/^\n+|\s+$/g, '');
    });

    function fill(raw) {
      return raw.replace(/\{\{([A-Za-z0-9_]+)\}\}/g, function (m, k) {
        var v = (saved[k] || '').trim();
        return v || m;
      });
    }

    function renderAll() {
      blocks.forEach(function (block) {
        var pre = $('pre', block);
        var filled = fill(block.__raw);
        /* 未填的占位符高亮成主色，填过的保持正文色 */
        pre.innerHTML = esc(filled).replace(/\{\{[A-Za-z0-9_]+\}\}/g, function (m) {
          return '<span class="var-hl">' + m + '</span>';
        });
        var copyBtn = $('[data-copy]', block);
        if (copyBtn) copyBtn.setAttribute('data-copy', filled);
      });
    }

    var reset = $('#tpl-reset');
    if (reset) {
      reset.addEventListener('click', function () {
        inputs.forEach(function (i) { i.value = ''; });
        saved = {};
        store(KEY, null);
        renderAll();
        toast('已清空自定义内容');
      });
    }

    renderAll();
  })();

  /* ---------- 句式库：分类 + 搜索 + 收藏 ---------- */
  (function phrases() {
    var list = $('#phrase-list');
    if (!list) return;

    var KEY = 'te-fav';
    var favs = storeJSON(KEY);
    var activeCat = 'all';
    var q = '';

    var search = $('#phrase-search');
    var chips = $$('.chip[data-cat]');

    function apply() {
      var shown = 0;
      $$('.phrase-group', list).forEach(function (group) {
        var cat = group.getAttribute('data-cat');
        var catOK = activeCat === 'all' || cat === activeCat;
        var inner = 0;
        $$('.phrase', group).forEach(function (row) {
          var text = row.textContent.toLowerCase();
          var hit = catOK && (!q || text.indexOf(q) >= 0);
          row.hidden = !hit;
          if (hit) inner++;
        });
        group.hidden = inner === 0;
        shown += inner;
      });
      var empty = $('#phrase-empty');
      if (empty) empty.hidden = shown !== 0;
      var count = $('#phrase-count');
      if (count) count.textContent = shown + ' 条';
    }

    if (search) {
      search.addEventListener('input', function () {
        q = search.value.trim().toLowerCase();
        apply();
      });
    }
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        chips.forEach(function (c) { c.classList.remove('on'); });
        chip.classList.add('on');
        activeCat = chip.getAttribute('data-cat');
        apply();
      });
    });

    /* 收藏：只存句式索引，重排文案不影响 */
    function paintFav(row) {
      var btn = $('.fav-btn', row);
      if (!btn) return;
      var on = favs.indexOf(row.getAttribute('data-id')) >= 0;
      btn.classList.toggle('on', on);
      btn.setAttribute('aria-pressed', String(on));
      btn.title = on ? '取消收藏' : '收藏这句';
    }

    $$('.phrase', list).forEach(function (row) { paintFav(row); });

    list.addEventListener('click', function (e) {
      var btn = e.target.closest('.fav-btn');
      if (!btn) return;
      var row = btn.closest('.phrase');
      var id = row.getAttribute('data-id');
      var i = favs.indexOf(id);
      if (i >= 0) favs.splice(i, 1); else favs.push(id);
      storeJSON(KEY, favs);
      paintFav(row);
      toast(i >= 0 ? '已取消收藏' : '已收藏');
    });

    var onlyFav = $('#only-fav');
    if (onlyFav) {
      onlyFav.addEventListener('click', function () {
        var on = onlyFav.classList.toggle('on');
        onlyFav.setAttribute('aria-pressed', String(on));
        $$('.phrase', list).forEach(function (row) {
          var isFav = favs.indexOf(row.getAttribute('data-id')) >= 0;
          row.hidden = on ? !isFav : false;
        });
        if (on) {
          $$('.phrase-group', list).forEach(function (g) {
            g.hidden = $$('.phrase', g).every(function (r) { return r.hidden; });
          });
        } else {
          apply();
        }
      });
    }

    apply();
  })();

  /* ---------- 检查清单：本地记忆 ---------- */
  (function checklist() {
    var list = $('#checklist');
    if (!list) return;
    /* 2026-12-19：每份清单各记各的。元素上写 data-key 即独立存储，
       缺省 te-check 保持邮件清单原行为。 */
    var KEY = list.getAttribute('data-key') || 'te-check';
    var done = storeJSON(KEY);

    function sync() {
      var boxes = $$('input[type=checkbox]', list);
      boxes.forEach(function (b) {
        b.checked = done.indexOf(b.getAttribute('data-id')) >= 0;
      });
      var bar = $('#check-bar');
      var txt = $('#check-text');
      /* 2026-12-19：完成时的那句收尾文案按页配置（data-done），缺省仍是邮件清单口径。 */
      var doneNote = list.getAttribute('data-done') || '可以发了';
      var n = done.length;
      if (bar) bar.style.width = Math.round((n / boxes.length) * 100) + '%';
      if (txt) txt.textContent = n + ' / ' + boxes.length + ' 项已确认' + (n === boxes.length ? ' · ' + doneNote : '');
    }

    list.addEventListener('change', function (e) {
      var b = e.target;
      if (b.type !== 'checkbox') return;
      var id = b.getAttribute('data-id');
      var i = done.indexOf(id);
      if (b.checked && i < 0) done.push(id);
      if (!b.checked && i >= 0) done.splice(i, 1);
      storeJSON(KEY, done);
      sync();
    });

    var reset = $('#check-reset');
    if (reset) {
      reset.addEventListener('click', function () {
        done = [];
        storeJSON(KEY, done);
        sync();
        toast('已重置');
      });
    }

    sync();
  })();

  /* ---------- 自测 ---------- */
  (function quiz() {
    var root = $('#quiz');
    if (!root) return;
    var questions = $$('.quiz-q', root);
    var total = questions.length;
    var answered = {};
    var right = 0;
    /* 自测的收尾文案按页配置（data-msg-good / ok / low），缺省是邮件主题的口径。 */
    var msgGood = root.getAttribute('data-msg-good') || '全对。这套句式可以放心抄进邮件了。';
    var msgOk = root.getAttribute('data-msg-ok') || '基本过关，把错题的说明再看一遍。';
    var msgLow = root.getAttribute('data-msg-low') || '建议回到「结构与语气」和「句式库」再过一轮。';

    function updateScore() {
      var n = Object.keys(answered).length;
      var score = $('#score');
      var meta = $('#score-meta');
      if (score) score.textContent = right + ' / ' + total;
      if (meta) {
        meta.textContent = n === total
          ? (right === total ? msgGood : right >= total * 0.7 ? msgOk : msgLow)
          : '已答 ' + n + ' / ' + total + ' 题';
      }
    }

    root.addEventListener('click', function (e) {
      var opt = e.target.closest('.opt');
      if (!opt) return;
      var qBox = opt.closest('.quiz-q');
      var qid = qBox.getAttribute('data-q');
      if (answered[qid]) return;

      var opts = $$('.opt', qBox);
      var isRight = opt.getAttribute('data-correct') === 'true';
      opts.forEach(function (o) {
        o.disabled = true;
        if (o.getAttribute('data-correct') === 'true') o.classList.add('right');
      });
      if (!isRight) opt.classList.add('wrong');
      else right++;
      answered[qid] = isRight;

      var exp = $('.q-exp', qBox);
      if (exp) exp.hidden = false;
      updateScore();
    });

    var again = $('#quiz-reset');
    if (again) {
      again.addEventListener('click', function () {
        answered = {}; right = 0;
        $$('.quiz-q', root).forEach(function (qBox) {
          $$('.opt', qBox).forEach(function (o) {
            o.disabled = false;
            o.classList.remove('right', 'wrong');
          });
          var exp = $('.q-exp', qBox);
          if (exp) exp.hidden = true;
        });
        updateScore();
        window.scrollTo({ top: root.offsetTop - 90, behavior: 'smooth' });
      });
    }

    updateScore();
  })();

  /* ---------- 习语卡片：分类 + 搜索 + 展开 + 收藏 ---------- */
  (function idioms() {
    var list = $('#idiom-list');
    if (!list) return;

    var KEY = 'idioms-fav';
    var favs = storeJSON(KEY);
    var activeCat = 'all';
    var q = '';
    var onlyFav = false;
    var allOpen = false;

    var search = $('#idiom-search');
    var chips = $$('.chip[data-cat]');
    var favBtn = $('#idiom-only-fav');
    var allBtn = $('#idiom-toggle-all');

    function apply() {
      var shown = 0;
      $$('.idiom-cat', list).forEach(function (group) {
        var cat = group.getAttribute('data-cat');
        var catOK = activeCat === 'all' || cat === activeCat;
        var inner = 0;
        $$('.idiom-card', group).forEach(function (card) {
          var id = card.getAttribute('data-id');
          var text = card.textContent.toLowerCase();
          var hit = catOK && (!q || text.indexOf(q) >= 0) && (!onlyFav || favs.indexOf(id) >= 0);
          card.hidden = !hit;
          if (hit) inner++;
        });
        group.hidden = inner === 0;
        shown += inner;
      });
      var empty = $('#idiom-empty');
      if (empty) empty.hidden = shown !== 0;
      var count = $('#idiom-count');
      if (count) count.textContent = shown + ' 张';
    }

    function setOpen(card, open) {
      var body = $('.ic-body', card);
      var btn = $('.ic-more', card);
      if (!body || !btn) return;
      body.hidden = !open;
      btn.setAttribute('aria-expanded', String(open));
      btn.innerHTML = (open ? '收起' : '看释义与例句')
        + ' <span aria-hidden="true">' + (open ? '▴' : '▾') + '</span>';
    }

    if (search) {
      search.addEventListener('input', function () {
        q = search.value.trim().toLowerCase();
        apply();
      });
    }
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        chips.forEach(function (c) { c.classList.remove('on'); });
        chip.classList.add('on');
        activeCat = chip.getAttribute('data-cat');
        apply();
      });
    });
    if (favBtn) {
      favBtn.addEventListener('click', function () {
        onlyFav = !onlyFav;
        favBtn.classList.toggle('on', onlyFav);
        favBtn.setAttribute('aria-pressed', String(onlyFav));
        apply();
      });
    }
    if (allBtn) {
      allBtn.addEventListener('click', function () {
        allOpen = !allOpen;
        allBtn.classList.toggle('on', allOpen);
        allBtn.setAttribute('aria-pressed', String(allOpen));
        allBtn.textContent = allOpen ? '全部收起' : '全部展开';
        $$('.idiom-card', list).forEach(function (card) { setOpen(card, allOpen); });
      });
    }

    function paintFav(card) {
      var btn = $('.fav-btn', card);
      if (!btn) return;
      var on = favs.indexOf(card.getAttribute('data-id')) >= 0;
      btn.classList.toggle('on', on);
      btn.setAttribute('aria-pressed', String(on));
      btn.title = on ? '取消收藏' : '收藏这张卡片';
    }
    $$('.idiom-card', list).forEach(paintFav);

    list.addEventListener('click', function (e) {
      var more = e.target.closest('.ic-more');
      if (more) {
        var card = more.closest('.idiom-card');
        var body = $('.ic-body', card);
        setOpen(card, body ? body.hidden : true);
        return;
      }
      var fav = e.target.closest('.fav-btn');
      if (!fav) return;
      var c2 = fav.closest('.idiom-card');
      var id = c2.getAttribute('data-id');
      var i = favs.indexOf(id);
      if (i >= 0) favs.splice(i, 1); else favs.push(id);
      storeJSON(KEY, favs);
      paintFav(c2);
      toast(i >= 0 ? '已取消收藏' : '已收藏');
      apply();
    });

    apply();
  })();

  /* ---------- 章节进度条（内容页顶部细线） ---------- */
  (function readProgress() {
    if (!$('.prose')) return;
    var bar = document.createElement('div');
    bar.style.cssText = 'position:fixed;top:0;left:0;height:2px;width:0;z-index:120;background:var(--color-brand-light);transition:width .1s linear';
    document.body.appendChild(bar);
    window.addEventListener('scroll', function () {
      var h = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.width = (h > 0 ? (window.scrollY / h) * 100 : 0) + '%';
    }, { passive: true });
  })();
})();

/* ── 导航里补「留言」入口（2026-11-10）──────────────────────────────────
   本站是多页静态站，导航写在 13 个 HTML 里各一份，逐个改既繁琐又容易漏。
   这里在公共脚本里统一追加，改动只此一处。

   用绝对路径 /feedback：相对路径在 email/ 这类子目录页面下会指错。
   本站没有 GitHub Pages 镜像（CI 直接推服务器），所以绝对路径安全。 */
;(function () {
  function addFeedbackLink() {
    var nav = document.querySelector('.navlinks')
    if (!nav) return
    if (nav.querySelector('a[href="/feedback"]')) return
    var a = document.createElement('a')
    a.href = '/feedback'
    a.textContent = '留言'
    nav.appendChild(a)
    /* 这条是运行时才插进来的，上面的高亮早已跑完 —— 停在 /feedback 页时
       导航会全灰，看着像坏了。就地补一次判断（规则同 activeNav）。 */
    if (location.pathname.replace(/index\.html$/, '').replace(/\/+$/, '') === '/feedback') {
      a.classList.add('active')
      a.setAttribute('aria-current', 'page')
    }
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', addFeedbackLink)
  } else {
    addFeedbackLink()
  }
})()
