/* ==========================================================================
   跨主题总库（/library/）交互
   --------------------------------------------------------------------------
   句式总库：列表筛选、搜索、收藏全部复用 site.js 的 phrases 模块
             （#phrase-list / #phrase-search / #only-fav / te-fav 同一套）；
             这里只补 ?theme= 深链与地址栏同步，用 .lib-group 标记区分总库页。
   模板总库：主题筛选 + 搜索 + 展开/收起；变量高亮与复制由 site.js 的
             templates 模块负责（[data-template] + [data-copy]）。
   ========================================================================== */
(function () {
  'use strict';

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }
  function param(name) {
    try { return new URLSearchParams(location.search).get(name); } catch (e) { return null; }
  }
  function setUrl(theme) {
    if (!history.replaceState) return;
    var url = location.pathname + (theme && theme !== 'all' ? '?theme=' + encodeURIComponent(theme) : '');
    history.replaceState(null, '', url);
  }

  /* ---------- 句式总库：?theme= 预选 + 点 chip 同步地址 ---------- */
  (function phrasesTheme() {
    var list = $('#phrase-list');
    if (!list || !$('.lib-group', list)) return;
    var chips = $$('#lib-phrase-filters .chip[data-cat]');
    if (!chips.length) return;

    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        setUrl(chip.getAttribute('data-cat'));
      });
    });

    var th = param('theme');
    if (!th) return;
    var hit = null;
    chips.forEach(function (c) { if (c.getAttribute('data-cat') === th) hit = c; });
    if (hit && !hit.classList.contains('on')) hit.click();
  })();

  /* ---------- 模板总库：主题筛选 + 搜索 + 展开/收起 ---------- */
  (function templatesLib() {
    var list = $('#lib-tpl-list');
    if (!list) return;
    var cards = $$('.lib-tpl', list);
    var groups = $$('.lib-tpl-group', list);
    var chips = $$('#lib-tpl-filters .chip[data-theme]');
    var search = $('#lib-tpl-search');
    var count = $('#lib-tpl-count');
    var empty = $('#lib-tpl-empty');
    var active = 'all';
    var q = '';

    function apply() {
      var shown = 0;
      groups.forEach(function (g) {
        var catOK = active === 'all' || g.getAttribute('data-theme') === active;
        var inner = 0;
        $$('.lib-tpl', g).forEach(function (card) {
          var hit = catOK && (!q || card.textContent.toLowerCase().indexOf(q) >= 0);
          card.hidden = !hit;
          if (hit) inner++;
        });
        g.hidden = inner === 0;
        shown += inner;
      });
      if (count) count.textContent = '显示 ' + shown + ' / ' + cards.length + ' 份';
      if (empty) empty.hidden = shown !== 0;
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
        active = chip.getAttribute('data-theme');
        apply();
        setUrl(active);
      });
    });

    // 展开全文 / 收起（复制按钮不受影响）
    list.addEventListener('click', function (e) {
      var btn = e.target.closest('[data-lib-toggle]');
      if (!btn) return;
      var card = btn.closest('.lib-tpl');
      if (!card) return;
      var open = card.classList.toggle('open');
      btn.setAttribute('aria-expanded', String(open));
      btn.textContent = open ? '收起' : '展开全文';
    });

    var th = param('theme');
    var hit = null;
    chips.forEach(function (c) { if (c.getAttribute('data-theme') === th) hit = c; });
    if (hit && th !== 'all') hit.click(); else apply();
  })();
})();
