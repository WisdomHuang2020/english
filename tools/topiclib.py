# -*- coding: utf-8 -*-
"""主题页公共外壳与片段生成器（Topic 04 起使用，避免逐页手写外壳）。

用法：各主题的 tools/build_<topic>.py 里 `import topiclib as T`，定义 CFG，
再调用 T.module_page / T.templates_page / T.phrases_page / T.checklist_page / T.quiz_page / T.doc。
"""
import io
import os

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SITE = 'https://www.english.power-knowledge.tech'
VERSION = io.open(os.path.join(ROOT, 'tools', 'version.txt'), encoding='utf-8').read().strip()

THEME_SCRIPT = """<script>
  (function () {
    var IDS = ['dark-teal', 'blue', 'navy-tech', 'graphite', 'warm-paper', 'forest', 'indigo', 'sea-salt'];
    var BG = { 'dark-teal': '#0a0a0a', blue: '#f6f7f9', 'navy-tech': '#0b1a2b', graphite: '#f2f3f5', 'warm-paper': '#faf6ed', forest: '#0c1712', indigo: '#f6f5fc', 'sea-salt': '#eef7f7' };
    try {
      var q = new URLSearchParams(location.search).get('theme');
      var v = IDS.indexOf(q) >= 0 ? q : localStorage.getItem('pk-theme');
      if (IDS.indexOf(v) >= 0) {
        document.documentElement.dataset.theme = v;
        var m = document.querySelector('meta[name="theme-color"]');
        if (m && BG[v]) m.setAttribute('content', BG[v]);
      }
    } catch (e) {}
  })();
</script>"""

ICON = """<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'><rect width='32' height='32' rx='7' fill='%230f766e'/><path d='M9 13v10M23 13v10M9 18h14' stroke='%23fff' stroke-width='2.4' stroke-linecap='round'/></svg>" />"""

ARROW_UP = """<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor"
           stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
        <path d="M15 21v-8a1 1 0 0 0-1-1h-4a1 1 0 0 0-1 1v8"></path>
        <path d="M3 10a2 2 0 0 1 .709-1.528l7-5.999a2 2 0 0 1 2.582 0l7 5.999A2 2 0 0 1 21 10v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"></path>
      </svg>"""

ARROW_HOME = """<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor"
               stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M3 10.5 12 3l9 7.5"></path>
            <path d="M5 9.5V21h14V9.5"></path>
          </svg>"""


def write(slug, html):
    """slug 形如 'outreach/checklist'（不带 .html），写为 ROOT/<slug>.html。"""
    fp = os.path.join(ROOT, slug + '.html')
    d = os.path.dirname(fp)
    if not os.path.isdir(d):
        os.makedirs(d)
    io.open(fp, 'w', encoding='utf-8', newline='\n').write(html)
    return fp


def head(cfg, path, title, desc):
    navs = []
    for item in cfg['nav']:
        href, label = item[0], item[1]
        dt = ' data-topic="%s"' % cfg['key'] if href == cfg['home'] else ''
        navs.append('      <a href="%s"%s>%s</a>' % (href, dt, label))
    return """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>%s</title>
<meta name="description" content="%s" />
<link rel="canonical" href="%s%s" />
<meta name="theme-color" content="#0a0a0a" />
%s
%s
<link rel="stylesheet" href="/assets/css/theme-vars.css" />
<link rel="stylesheet" href="/assets/css/theme-switcher.css" />
<link rel="stylesheet" href="/assets/css/header.css" />
<link rel="stylesheet" href="/assets/css/footer.css" />
<link rel="stylesheet" href="/assets/css/site.css" />
</head>
<body>
<a class="skip-link" href="#main">跳到正文</a>

<header class="topbar">
  <div class="bar">
    <a class="brand" href="/" aria-label="外贸英语学习站首页">
      <i class="mark" aria-hidden="true"></i>
      <span class="brand-text">
        <span class="brand-en">TRADE ENGLISH</span>
        <span class="brand-sub">%s</span>
      </span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="navlinks">目录 ▾</button>
    <nav class="navlinks" id="navlinks" aria-label="主导航">
%s
    </nav>
    <a class="group-entry" href="https://power-knowledge.tech/">
      %s
      站群入口
    </a>
    <div id="pk-theme-switcher"></div>
  </div>
</header>
""" % (title, desc, SITE, path, ICON, THEME_SCRIPT, cfg['brand_sub'], '\n'.join(navs), ARROW_UP)


def foot(cfg):
    links = '\n'.join('          <a href="%s">%s</a>' % (h, l) for h, l in cfg['foot_nav'])
    extras = ''.join('        <p class="foot-note">\n          %s\n        </p>\n' % x for x in cfg['foot_notes'])
    return """<footer>
  <div class="foot-wrap">
    <div class="foot-grid">
      <div class="foot-col">
        <div class="foot-brand">
          <i class="mark" aria-hidden="true"></i>
          <b>TRADE ENGLISH</b>
        </div>
        <p class="foot-desc">
          %s
        </p>
        <p class="foot-note foot-note-tight">
          视觉规范：power-knowledge.tech 站群通用 8 套主题，与主入口 / LLC 系列一致。
        </p>
        <a class="foot-back" href="https://power-knowledge.tech/">
          %s
          返回站群入口
        </a>
      </div>
      <div class="foot-col">
        <h4>章节导航</h4>
        <div class="foot-links">
%s
        </div>
      </div>
      <div class="foot-col">
        <h4>资料口径</h4>
%s        <h4 class="foot-h-gap">版权</h4>
        <p class="foot-note">
          站内例句、模板与讲解文字为作者整理撰写；提及的商标、标准与产品名称归各自权利人所有，仅作说明用途。
        </p>
      </div>
    </div>
    <div class="foot-legal">
      <div>
        <p class="foot-copy">© 2026 外贸英语学习站 · 内容仅供学习与写作参考</p>
        <div class="foot-beian">
          <a href="https://beian.miit.gov.cn/" target="_blank" rel="noopener noreferrer">苏ICP备2026073104号-1</a>
          <a href="https://beian.mps.gov.cn/#/query/webSearch?code=32021402005238"
             target="_blank" rel="noreferrer">
            <img src="/beian.png" alt="" />苏公网安备32021402005238号
          </a>
        </div>
      </div>
      <div class="foot-legal-right"><span class="app-version">%s</span></div>
    </div>
    <div class="foot-disclaimer">
      <p>
        <b>免责声明：</b>本站为个人非商业性语言学习分享，与任何企业、机构或客户无隶属关系，不代表雇主或第三方立场。
      </p>
      <p>
        站内句式、模板与讲解基于公开资料与个人实务整理，仅供学习与写作参考，不构成商业、法律或合规承诺；
        因直接套用站内表述导致的商务损失或纠纷，作者不承担责任。
      </p>
      <p>
        站内文字与整理成果著作权归作者所有，转载请注明出处且不得用于商业用途；
        文中提及的公司名、产品名、标准与商标归各自权利人，仅作技术说明，不代表隶属或背书。如涉第三方权利，请联系删除。
      </p>
    </div>
  </div>
</footer>

<script src="/assets/js/theme.js" defer></script>
<script src="/assets/js/site.js" defer></script>
</body>
</html>
""" % (cfg['foot_desc'], ARROW_HOME, links, extras, VERSION)


def doc(cfg, path, title, desc, main_html):
    return head(cfg, path, title, desc) + '\n<main id="main">\n' + main_html.rstrip() + '\n</main>\n\n' + foot(cfg)


# ---------------------------------------------------------------- 片段
def h2(id_, num, text):
    return '<h2 id="%s"><span class="num">%s</span>%s</h2>\n' % (id_, num, text)


def p(s):
    return '<p>%s</p>\n' % s


def en(s):
    return '<span class="en">%s</span>' % s


def tag(label):
    cls = 'tag'
    if label in ('偏正式', '直接'):
        cls = 'tag tag--formal'
    elif label in ('友好', '委婉'):
        cls = 'tag tag--friendly'
    return '<span class="%s">%s</span>' % (cls, label)


def table(headers, rows):
    out = ['<div class="table-wrap">', '  <table>', '    <thead><tr>%s</tr></thead>' % ''.join('<th>%s</th>' % x for x in headers), '    <tbody>']
    for r in rows:
        out.append('      <tr>%s</tr>' % ''.join('<td>%s</td>' % c for c in r))
    out += ['    </tbody>', '  </table>', '</div>']
    return '\n'.join(out) + '\n'


def steps(items):
    out = ['<div class="steps">']
    for t, body in items:
        out.append('  <div class="step">\n    <div>\n      <h3>%s</h3>\n      <p>%s</p>\n    </div>\n  </div>' % (t, body))
    out.append('</div>')
    return '\n'.join(out) + '\n'


def mail(meta, paras, note=None):
    dl = ''.join('      <dt>%s</dt><dd>%s</dd>\n' % (k, v) for k, v in meta)
    body = ''.join('      <p>%s</p>\n' % x for x in paras)
    out = '<div class="mail">\n  <dl class="mail-head">\n%s  </dl>\n  <div class="mail-body">\n%s  </div>\n' % (dl, body)
    if note:
        out += '  <p class="mail-note">\n    %s\n  </p>\n' % note
    out += '</div>\n'
    return out


def callout(kind, title, html):
    cls = 'callout' + (' callout--' + kind if kind else '')
    return '<div class="%s">\n  <span class="co-title">%s</span>\n  %s\n</div>\n' % (cls, title, html)


def cards(items, cols=3):
    """items: (href, kicker, title, body, badge_or_None)"""
    out = ['<div class="grid grid--%d">' % cols]
    for href, kicker, title, body, badge in items:
        open_ = '<a class="card" href="%s">' % href if href else '<div class="card">'
        close = '</a>' if href else '</div>'
        meta = '\n  <div class="meta">%s</div>' % badge if badge else ''
        out.append('  %s\n    <span class="kicker">%s</span>\n    <h3>%s</h3>\n    <p>%s</p>%s\n  %s' % (open_, kicker, title, body, meta, close))
    out.append('</div>')
    return '\n'.join(out) + '\n'


def pager(prev, next_):
    a = ''
    if prev:
        a += '  <a href="%s"><small>上一页</small><strong>← %s</strong></a>\n' % (prev[0], prev[1])
    if next_:
        a += '  <a class="next" href="%s"><small>下一页</small><strong>%s →</strong></a>\n' % (next_[0], next_[1])
    return '<div class="pager">\n%s</div>\n' % a


# ---------------------------------------------------------------- 页面类型
def module_page(cfg, slug, *, title, desc, eyebrow, h1, lead, toc, secs, prev=None, next_=None):
    """模块页：左侧目录 + prose 正文。secs 为已渲染的 HTML 片段（每个以 <h2 id> 开头）。"""
    toc_html = '\n'.join('        <a href="#%s">%s</a>' % (i, l) for i, l in toc)
    body = '\n'.join(secs)
    main = """  <div class="shell">
    <div class="content-grid">
      <aside class="toc" aria-label="本页目录">
        <h4>本页目录</h4>
%s
        <a class="toc-back" href="%s">← 主题首页</a>
      </aside>

      <article class="prose">
        <p class="eyebrow">%s</p>
        <h1 style="font-size:clamp(26px,3.2vw,34px);margin-bottom:12px">%s</h1>
        <p style="font-size:16.5px">
          %s
        </p>

%s
%s      </article>
    </div>
  </div>
""" % (toc_html, cfg['home'], eyebrow, h1, lead, body, pager(prev, next_))
    path = cfg['home'] + slug if slug else cfg['home']
    return write(cfg['dir'] + '/' + slug, doc(cfg, path, title, desc, main))


def templates_page(cfg, slug, *, title, desc, eyebrow, h1, lead, note, toolbar_key, vars_, tpls, prev=None, next_=None):
    tool = []
    for var, label, ph in vars_:
        vid = 'vx-' + var.lower()
        tool.append('      <div class="tf"><label for="%s">%s</label><input id="%s" data-var="%s" placeholder="%s" /></div>' % (vid, label, vid, var, ph))
    tool.append('      <button class="btn btn--ghost btn--sm" type="button" id="tpl-reset" style="align-self:flex-end">清空</button>')
    blocks = []
    for i, t in enumerate(tpls, 1):
        num, h3, sub, tg, body, tnote = t
        blocks.append("""    <!-- %02d -->
    <div class="tpl" data-template>
      <div class="tpl-top">
        <h3>%s<span>%s</span></h3>
        %s
        <button class="btn btn--ghost btn--sm" type="button" data-copy="">复制</button>
      </div>
      <pre>%s</pre>
      <p class="mail-note">%s</p>
    </div>
""" % (i, h3, sub, tag(tg), body, tnote))
    main = """  <section class="hero" style="padding:52px 0 26px">
    <div class="shell">
      <p class="eyebrow">%s</p>
      <h1 style="font-size:clamp(26px,3.4vw,38px)">%s</h1>
      <p class="lead">
        %s
      </p>
      <p style="font-size:13.5px;color:var(--color-text-muted);margin-top:10px">
        %s
      </p>
    </div>
  </section>

  <div class="shell" style="padding-bottom:64px">
    <div class="tpl-toolbar" data-vars-key="%s">
%s
    </div>

%s%s  </div>
""" % (eyebrow, h1, lead, note, toolbar_key, '\n'.join(tool), '\n'.join(blocks), ('\n' + pager(prev, next_) if (prev or next_) else ''))
    path = cfg['home'] + slug
    return write(cfg['dir'] + '/' + slug, doc(cfg, path, title, desc, main))


def phrases_page(cfg, slug, *, title, desc, eyebrow, h1, lead, placeholder, groups, prefix, prev=None, next_=None):
    """groups: [(cat, heading, [(en, cn, tag_label), ...]), ...]；id = prefix + 1..N"""
    chips = ['      <button class="chip on" type="button" data-cat="all">全部</button>']
    lis = []
    n = 0
    for cat, heading, rows in groups:
        chips.append('      <button class="chip" type="button" data-cat="%s">%s</button>' % (cat, heading.split(' · ')[0]))
        items = []
        for e, c, tg in rows:
            n += 1
            items.append("""        <div class="phrase" data-id="%s%d">
          <div><div class="ph-en">%s</div><div class="ph-cn">%s</div></div>
          <div class="ph-side">%s<button class="icon-btn fav-btn" type="button" aria-pressed="false" title="收藏这句">★</button></div>
        </div>""" % (prefix, n, e, c, tag(tg)))
        lis.append('      <div class="phrase-group" data-cat="%s">\n        <h3>%s</h3>\n%s\n      </div>\n' % (cat, heading, '\n'.join(items)))
    main = """  <section class="hero" style="padding:52px 0 24px">
    <div class="shell">
      <p class="eyebrow">%s</p>
      <h1 style="font-size:clamp(24px,2.8vw,32px)">%s</h1>
      <p class="lead">
        %s
        每条都标了语气档位：
        <span class="tag tag--formal">偏正式</span>
        <span class="tag">中性</span>
        <span class="tag tag--friendly">友好</span>
        点 ★ 收藏，下次要写要发前把要用的十几条过两遍。
      </p>
    </div>
  </section>

  <div class="shell" style="padding-bottom:64px">
    <input class="search-input" id="phrase-search" type="search" placeholder="%s" autocomplete="off" />
    <div class="filters">
%s
      <button class="chip" type="button" id="only-fav" aria-pressed="false">只看收藏 ★</button>
      <span class="hint" id="phrase-count" style="align-self:center;font-size:12.5px;color:var(--color-text-muted)"></span>
    </div>

    <div id="phrase-list">

%s
    </div>
    <p id="phrase-empty" hidden style="text-align:center;color:var(--color-text-muted);padding:24px 0">没有匹配的句子，换个关键词试试。</p>
%s  </div>
""" % (eyebrow, h1, lead, placeholder, '\n'.join(chips), ''.join(lis), ('\n' + pager(prev, next_) if (prev or next_) else ''))
    path = cfg['home'] + slug
    return write(cfg['dir'] + '/' + slug, doc(cfg, path, title, desc, main))


def checklist_page(cfg, slug, *, title, desc, eyebrow, h1, lead, toc, key, done_msg, intro_title, groups, after, prev=None, next_=None):
    """groups: [(divider_label, [(id, text, small), ...]), ...]；after: 追加的 HTML 片段（h2 起）。"""
    toc_html = '\n'.join('        <a href="#%s">%s</a>' % (i, l) for i, l in toc)
    items = []
    total = 0
    for gi, (label, rows) in enumerate(groups):
        items.append('\n          <li style="list-style:none;counter-increment:none;margin-top:%s;font-size:12px;font-weight:800;letter-spacing:.08em;color:var(--color-text-muted)">%s</li>' % ('4px' if gi == 0 else '10px', label))
        for cid, text, small in rows:
            total += 1
            items.append("""          <li>
            <label class="check-item">
              <input type="checkbox" data-id="%s" />
              <span class="box" aria-hidden="true"></span>
              <span class="ck-text">%s<small>%s</small></span>
            </label>
          </li>""" % (cid, text, small))
    first_id = toc[0][0]
    main = """  <div class="shell">
    <div class="content-grid">
      <aside class="toc" aria-label="本页目录">
        <h4>本页目录</h4>
%s
        <a class="toc-back" href="%s">← 主题首页</a>
      </aside>

      <article class="prose">
        <p class="eyebrow">%s</p>
        <h1 style="font-size:clamp(26px,3.2vw,34px);margin-bottom:12px">%s</h1>
        <p style="font-size:16.5px">
          %s
        </p>

%s        <div class="progress-line"><i id="check-bar"></i></div>
        <p class="progress-text" id="check-text">0 / %d 项已确认</p>

        <ul class="checklist" id="checklist" data-key="%s" data-done="%s">%s
        </ul>
        <button class="btn btn--ghost btn--sm" type="button" id="check-reset">重置勾选</button>

%s
%s      </article>
    </div>
  </div>
""" % (toc_html, cfg['home'], eyebrow, h1, lead, h2(first_id, '01', intro_title), total, key, done_msg, ''.join(items), '\n'.join(after) if after else '', pager(prev, next_))
    path = cfg['home'] + slug
    return write(cfg['dir'] + '/' + slug, doc(cfg, path, title, desc, main))


def quiz_page(cfg, slug, *, title, desc, eyebrow, h1, lead, questions, msgs, prev=None, next_=None):
    """questions: [(hint, stem, [(opt_text, correct_bool), ...], exp)]"""
    good, ok, low = msgs
    qs = []
    for i, (hint, stem, opts, exp) in enumerate(questions, 1):
        ob = '\n'.join('          <button class="opt" type="button" data-correct="%s">%s</button>' % ('true' if c else 'false', o) for o, c in opts)
        qs.append("""        <div class="quiz-q" data-q="%d">
          <h3>%02d</h3>
          <p class="q-hint">%s</p>
          <p class="q-stem">%s</p>
%s
          <p class="q-exp" hidden>%s</p>
        </div>
""" % (i, i, hint, stem, ob, exp))
    main = """  <section class="hero" style="padding:52px 0 24px">
    <div class="shell">
      <p class="eyebrow">%s</p>
      <h1 style="font-size:clamp(26px,3.4vw,38px)">%s</h1>
      <p class="lead">
        %s
      </p>
    </div>
  </section>

  <div class="shell" style="padding-bottom:64px">
    <div class="scorebar">
      <b id="score">0 / %d</b>
      <span id="score-meta">已答 0 / %d 题</span>
      <button class="btn btn--ghost btn--sm" type="button" id="quiz-reset" style="margin-left:auto">重做</button>
    </div>

    <div class="grid grid--2" style="align-items:start">
      <div id="quiz" style="grid-column:1 / -1" data-msg-good="%s" data-msg-ok="%s" data-msg-low="%s">

%s      </div>
    </div>
%s  </div>
""" % (eyebrow, h1, lead, len(questions), len(questions), good, ok, low, ''.join(qs), ('\n' + pager(prev, next_) if (prev or next_) else ''))
    path = cfg['home'] + slug
    return write(cfg['dir'] + '/' + slug, doc(cfg, path, title, desc, main))
