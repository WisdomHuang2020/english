/* ==========================================================================
   站点数据审计（供 tools/check_all.py 调用）
   --------------------------------------------------------------------------
   目的：把「页面文案里的数字」与「数据文件里的真实条数」对上，避免改完数据
   忘了改文案（例如缩写从 261 补到 265，文案还写 261 / 765）。

   读入：assets/js/glossary-data.js（原表）、glossary-notes.js（补充/详解/
         勘误/分类重排规则）、glossary-terms.js（主题术语）。
   输出：JSON 到 stdout，字段都是「数出来的」，不做任何硬编码断言；
         断言在 check_all.py 里。
   ========================================================================== */
'use strict';

const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROOT = path.resolve(__dirname, '..');

function read(rel) {
  return fs.readFileSync(path.join(ROOT, rel), 'utf8');
}

function loadWindow(files) {
  const sandbox = { window: {} };
  vm.createContext(sandbox);
  for (const f of files) {
    vm.runInContext(read(f), sandbox, { filename: f });
  }
  return sandbox.window;
}

function glossaryAudit() {
  const w = loadWindow([
    'assets/js/glossary-data.js',
    'assets/js/glossary-notes.js',
    'assets/js/glossary-terms.js'
  ]);
  const DATA = w.PK_GLOSSARY || {};
  const NOTES = w.PK_GLOSSARY_NOTES || {};
  const TERMS = w.PK_GLOSSARY_TERMS || {};

  const abbrBase = (DATA.abbr || []).reduce((n, c) => n + (c.items || []).length, 0);
  const extras = (NOTES.extras && NOTES.extras.abbr) || [];
  const terms = TERMS.terms || [];
  const perGroup = {};
  for (const t of terms) perGroup[t.g] = (perGroup[t.g] || 0) + 1;

  /* 复刻 assets/js/glossary.js buildCategories()：
     页面最终渲染的分类 = 原表分类经 rename 改名合并 + extract 搬件 + 空桶，
     再并上编辑补充 extras，最后过滤空组。这里得到的就是读者在页面上看到的分类与条数。 */
  const plan = NOTES.taxonomy || {};
  const rename = plan.rename || {};
  const extracts = plan.extract || [];
  const out = [];
  const tail = [];
  const byName = {};
  const selfOf = {};
  const bucket = (en, cn, intro) => {
    if (!byName[en]) byName[en] = { en, cn, items: [], intro: intro || '' };
    return byName[en];
  };
  const place = (b, anchor, atEnd) => {
    if (out.indexOf(b) >= 0 || tail.indexOf(b) >= 0) return;
    if (atEnd) { tail.push(b); return; }
    const i = out.indexOf(anchor);
    if (i < 0) out.push(b); else out.splice(i + 1, 0, b);
  };

  for (const c of DATA.abbr || []) {
    const r = rename[c.en] || null;
    const b = bucket(r ? r.en : c.en, r ? r.cn : c.cn, r ? r.intro : '');
    selfOf[c.en] = b;
    if (out.indexOf(b) < 0 && tail.indexOf(b) < 0) out.push(b);
  }
  for (const c of DATA.abbr || []) {
    const self = selfOf[c.en];
    const mine = extracts.filter(x => x.from === c.en);
    for (const it of c.items || []) {
      let target = null;
      for (const x of mine) {
        if ((x.items || []).indexOf(it.en) >= 0) { target = x; break; }
      }
      const dest = target ? bucket(target.en, target.cn, target.intro) : self;
      if (target) place(dest, self, target.atEnd);
      dest.items.push({ en: it.en, cn: it.cn, orig: c.en });
    }
    for (const x of mine) {
      if (x.items && x.items.length) continue;
      place(bucket(x.en, x.cn, x.intro), self, x.atEnd);
    }
  }

  const extrasIn = en => extras.filter(x => x.cat === en);
  const rendered = out.concat(tail)
    .map(c => ({
      en: c.en,
      cn: c.cn,
      base: c.items.length,
      extras: extrasIn(c.en).length,
      count: c.items.length + extrasIn(c.en).length
    }))
    .filter(c => c.count > 0);
  const renderedTotal = rendered.reduce((n, c) => n + c.count, 0);
  const attached = new Set(rendered.map(c => c.en));

  const noteQ = NOTES.quotes || [];
  const notes = {
    abbr: Object.keys(NOTES.abbr || {}).length,
    words: Object.keys(NOTES.words || {}).length,
    quotes: Array.isArray(noteQ) ? noteQ.length : Object.keys(noteQ).length
  };
  notes.total = notes.abbr + notes.words + notes.quotes;

  return {
    meta: DATA.meta || {},
    abbrBase,
    rawGroups: (DATA.abbr || []).length,
    rawGroupNames: (DATA.abbr || []).map(c => c.en),
    extras: extras.map(x => ({ en: x.en, cat: x.cat })),
    extrasCount: extras.length,
    abbrTotal: abbrBase + extras.length,
    renderedCategories: rendered,
    renderedCategoryCount: rendered.length,
    renderedTotal,
    unattachedExtras: extras.filter(x => !attached.has(x.cat)).map(x => x.en),
    terms: {
      total: terms.length,
      groupCount: (TERMS.groups || []).length,
      groups: (TERMS.groups || []).map(g => g.key),
      perGroup
    },
    words: (DATA.words || []).length,
    quotes: (DATA.quotes || []).length,
    errata: (NOTES.errata || []).length,
    notes,
    wordsTotal: abbrBase + extras.length + terms.length + (DATA.words || []).length
  };
}

const result = { glossary: glossaryAudit() };
process.stdout.write(JSON.stringify(result, null, 2) + '\n');
