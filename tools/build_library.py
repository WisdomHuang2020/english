# -*- coding: utf-8 -*-
"""跨主题总库（/library/）：把七个主题的句式与模板汇到一处。

生成三页：
  library/index.html      总库首页（入口 + 七个主题家底表 + 用法 + FAQ）
  library/phrases.html    句式总库（610 条，按主题筛选 / 搜索 / 收藏，与主题页共用 te-fav）
  library/templates.html  模板总库（78 份，按主题筛选 / 搜索 / 展开全文 / 复制，变量高亮）

数据来源：各主题 phrases.html / templates.html 里的 .phrase / .tpl 块（正则抽取，原样保留）。
改完主题内容后重跑：python tools/build_library.py
"""
import io
import os
import re

import topiclib as T
from topiclib import h2, p, table, steps, callout, cards

ROOT = T.ROOT

# key, 完整名（分组标题与表格）, 短名（筛选 chip）, 主题首页, 句式页, 模板页
THEMES = [
    dict(key='email', name='邮件英语', short='邮件英语', home='/email/', phrases='/email/phrases', templates='/email/templates'),
    dict(key='expo', name='展会与客户拜访', short='展会拜访', home='/expo/', phrases='/expo/phrases', templates='/expo/templates'),
    dict(key='calls', name='电话与视频会议', short='电话会议', home='/calls/', phrases='/calls/phrases', templates='/calls/templates'),
    dict(key='outreach', name='客户开发与跟进', short='开发跟进', home='/outreach/', phrases='/outreach/phrases', templates='/outreach/templates'),
    dict(key='contracts', name='合同与条款', short='合同条款', home='/contracts/', phrases='/contracts/phrases', templates='/contracts/templates'),
    dict(key='culture', name='跨文化沟通', short='跨文化', home='/culture/', phrases='/culture/phrases', templates=None),
    dict(key='docs', name='单证与物流', short='单证物流', home='/docs/', phrases='/docs/phrases', templates='/docs/templates'),
]

CFG = dict(
    key='library', dir='library', home='/library/',
    brand_sub='外贸英语 · 跨主题总库',
    nav=[
        ('/', '首页'), ('/library/', '总库'), ('/library/phrases', '句式总库'),
        ('/library/templates', '模板总库'), ('/glossary/', '行业词汇'),
        ('/idioms/', '习语卡片'), ('/practice', '自测'),
    ],
    foot_desc='外贸英语学习站。跨主题总库把七个主题的 610 条句式与 78 份模板汇到一处：按主题筛选、中英文全文搜索，句式收藏与各主题句式页互通（te-fav）；模板可展开全文、一键复制，未填变量自动高亮。',
    foot_nav=[
        ('/', '首页'), ('/library/', '跨主题总库'), ('/library/phrases', '句式总库'),
        ('/library/templates', '模板总库'),
        ('/email/', '邮件英语'), ('/expo/', '展会与客户拜访'), ('/calls/', '电话与视频会议'),
        ('/outreach/', '客户开发与跟进'), ('/contracts/', '合同与条款'),
        ('/culture/', '跨文化沟通'), ('/docs/', '单证与物流'),
        ('/glossary/', '行业词汇'), ('/practice', '自测'),
    ],
    foot_notes=[
        '总库内容由各主题页面汇总生成：句式与模板的原文、语气档位、用法提醒均以原主题页为准；更新各主题后重新生成总库（tools/build_library.py）。',
        '例句与模板中的公司、人名、价格、数量、单号与日期均为虚构，仅作写法演示；模板里的 {{变量}} 需替换成你自己的信息后再发出。',
    ],
)

PHRASE_RE = re.compile(
    r'<div class="phrase" data-id="([^"]+)">\s*'
    r'<div><div class="ph-en">(.*?)</div><div class="ph-cn">(.*?)</div></div>\s*'
    r'<div class="ph-side">(.*?)<button class="icon-btn fav-btn"',
    re.S)
TPL_RE = re.compile(
    r'<div class="tpl" data-template>\s*<div class="tpl-top">\s*'
    r'(<h3>.*?</h3>)\s*(<span class="tag[^"]*">.*?</span>)\s*'
    r'<button class="btn btn--ghost btn--sm" type="button" data-copy="">复制</button>\s*</div>\s*'
    r'<pre>(.*?)</pre>\s*(<p class="mail-note">.*?</p>)?\s*</div>',
    re.S)


def read_rel(rel):
    return io.open(os.path.join(ROOT, rel), encoding='utf-8').read()


def extract_phrases(t):
    s = read_rel(t['key'] + '/phrases.html')
    ms = PHRASE_RE.findall(s)
    total = s.count('class="phrase"')
    if len(ms) != total:
        raise AssertionError('%s phrases: 抽取 %d != 页面 %d' % (t['key'], len(ms), total))
    out = []
    for pid, en, cn, side in ms:
        out.append(dict(id=pid, en=en, cn=cn, side=side.strip()))
    return out


def extract_templates(t):
    if not t['templates']:
        return []
    s = read_rel(t['key'] + '/templates.html')
    ms = TPL_RE.findall(s)
    total = s.count('class="tpl"')
    if len(ms) != total:
        raise AssertionError('%s templates: 抽取 %d != 页面 %d' % (t['key'], len(ms), total))
    out = []
    for h3, tag, pre, note in ms:
        out.append(dict(h3=h3, tag=tag, pre=pre, note=note or ''))
    return out


def finish(html):
    """给总库页挂上本页专用的 CSS / JS（复用 theme.js、site.js）。"""
    html = html.replace('</head>', '<link rel="stylesheet" href="/assets/css/library.css" />\n</head>', 1)
    html = html.replace('</body>', '<script src="/assets/js/library.js" defer></script>\n</body>', 1)
    return html


# =====================================================================  数据
PH = {}
TP = {}
for _t in THEMES:
    PH[_t['key']] = extract_phrases(_t)
    TP[_t['key']] = extract_templates(_t)

N_PH = sum(len(v) for v in PH.values())
N_TP = sum(len(v) for v in TP.values())
if N_PH != 610:
    raise AssertionError('句式总数 %d != 610' % N_PH)
if N_TP != 78:
    raise AssertionError('模板总数 %d != 78' % N_TP)
TP_THEMES = [t for t in THEMES if TP[t['key']]]


# =====================================================================  总库首页
def build_index():
    stats = """      <div class="stats">
        <div class="stat"><b>%d</b><span>条句式 · 7 个主题</span></div>
        <div class="stat"><b>%d</b><span>份模板 · 6 个主题</span></div>
        <div class="stat"><b>7</b><span>个主题 · 一处查</span></div>
        <div class="stat"><b>1</b><span>套收藏 · 与主题页同步</span></div>
      </div>""" % (N_PH, N_TP)

    entries = cards([
        ('/library/phrases', 'Phrases · 句式总库',
         '%d 条句式，按主题筛' % N_PH,
         '七个主题的全部句式汇在一页：按主题 chip 筛选、中英文全文搜索、点 ★ 收藏。<strong>收藏与各主题句式页共用一套</strong>——在总库收藏的句子，回到原主题页也亮着；在主题页收藏的，总库也看得到。',
         '<span class="badge badge--live">已上线 · %d 条</span>\n            <span class="badge">7 主题</span>' % N_PH),
        ('/library/templates', 'Templates · 模板总库',
         '%d 份模板，按主题筛' % N_TP,
         '六个主题的模板（跨文化主题用 10 张区域卡片，不出模板页）汇在一页：可按主题筛选、搜标题与正文。卡片默认收起，点「展开全文」看整封，点「复制」直接拿走原文，<code>{{变量}}</code> 未填的地方自动高亮。',
         '<span class="badge badge--live">已上线 · %d 份</span>\n            <span class="badge">6 主题</span>' % N_TP),
    ], 2)

    rows = []
    for t in THEMES:
        k = t['key']
        tpl_cell = ('<a href="/library/templates?theme=%s">%d 份</a>' % (k, len(TP[k]))) if TP[k] else '— <small>用区域卡片，无模板页</small>'
        rows.append([
            '<a href="%s"><b>%s</b></a>' % (t['home'], t['name']),
            '<a href="/library/phrases?theme=%s">%d 条</a>' % (k, len(PH[k])),
            tpl_cell,
            '<a href="/library/phrases?theme=%s">句式</a> · ' % k + (
                ('<a href="/library/templates?theme=%s">模板</a> · ' % k) if TP[k] else '') + ('<a href="%s">主题首页</a>' % t['home']),
        ])
    rows.append(['<b>合计</b>', '<b>%d 条</b>' % N_PH, '<b>%d 份</b>' % N_TP, '—'])
    tbl = table(['主题', '句式', '模板', '入口'], rows)

    how = steps([
        ('先按主题筛', '七个 chip 对应七个主题：只想看合同条款的句式，点「合同条款」；想全看，留在「全部」。总库的地址也认主题参数，像 <code>/library/phrases?theme=docs</code> 这样的链接可以直接发给同事。'),
        ('再搜关键词', '搜索覆盖英文原句与中文意思（模板页覆盖标题、正文与用法提醒）。中英文都行，比如搜「催款」「rollover」「deposit」都会命中。'),
        ('收藏与复制', '句式点右侧 ★ 收藏，与主题句子的收藏是同一套（存在本机 <code>te-fav</code>），「只看收藏」一样能用。模板点「复制」拿到的就是带 <code>{{变量}}</code> 的原文；要自动把变量替换成客户名/产品名，去对应主题的模板页填一次——每个主题的变量互不串值。'),
    ])

    faq_data = [
        ('总库里的内容和七个主题页重复吗？是不是两份？',
         '内容同源，不是两份：总库是从各主题的句式页与模板页汇总生成的（<code>tools/build_library.py</code>），改主题内容后重新生成即可。它的作用是「一次看全、按主题横着找」，主题页仍是按场景分组的原版。'),
        ('在总库收藏的句子，主题页里也会亮吗？',
         '会。全站句式收藏共用同一个本地键 <code>te-fav</code>，句式 id 在各主题本来就不重复（如 <code>op1</code>、<code>d1</code>、<code>q1</code>）。反过来，在主题页收藏的句子，来总库点「只看收藏」也能看到。'),
        ('为什么跨文化沟通没有模板总库入口？',
         '跨文化主题按规划用 10 张区域卡片与案例来组织，没有模板页，所以模板总库里只有六个主题的 %d 份。跨文化的内容去它的主题首页看；它的 50 条三档句式在句式总库里照常可筛可搜。' % N_TP),
        ('模板总库里填不了变量，是不是坏了？',
         '不是。总库里变量不自动替换，是为了避免七个主题的变量名互相串值（各主题的变量键是分开的）。要填一次变量套用到整页模板，点每张模板右上角的「主题模板页 →」或各主题的模板库，去原主题页用变量工具栏。'),
    ]
    faq = cards([(None, 'FAQ', q, a, None) for q, a in faq_data], 2)

    main = """  <section class="hero">
    <div class="shell">
      <p class="eyebrow">跨主题总库 · Library</p>
      <h1>七个主题的<em>句式</em>与<em>模板</em>，<br />汇到一处查</h1>
      <p class="lead">
        %d 条句式、%d 份模板，原来散在七个主题的各页里；现在按主题筛选、中英文全文搜索，
        句式收藏和各主题页互通。写邮件前翻一翻，比逐个主题点进去省事。
      </p>
      <div class="hero-actions">
        <a class="btn" href="/library/phrases">句式总库 · %d 条 →</a>
        <a class="btn btn--ghost" href="/library/templates">模板总库 · %d 份 →</a>
        <a class="btn btn--ghost" href="/">← 回首页</a>
      </div>
%s
    </div>
  </section>

  <section class="section">
    <div class="shell">
      <div class="section-head">
        <h2>两个入口</h2>
        <span class="hint">句式管「怎么说」，模板管「整封怎么写」</span>
      </div>
%s    </div>
  </section>

  <section class="section section--tight" id="themes">
    <div class="shell">
      <div class="section-head">
        <h2>七个主题，各有多少</h2>
        <span class="hint">点数字直接进对应主题的总库筛选</span>
      </div>
%s    </div>
  </section>

  <section class="section section--tight">
    <div class="shell">
      <div class="section-head">
        <h2>怎么用总库</h2>
        <span class="hint">三步：筛 → 搜 → 收藏 / 复制</span>
      </div>
%s    </div>
  </section>

  <section class="section" id="faq">
    <div class="shell">
      <div class="section-head"><h2>常见问题</h2></div>
%s    </div>
  </section>
""" % (N_PH, N_TP, N_PH, N_TP, stats, entries, tbl, how, faq)

    html = T.doc(CFG, '/library/',
                 '跨主题总库 · 610 条句式与 78 份模板一处查 | 外贸英语学习站',
                 '外贸英语学习站跨主题总库：汇总七个主题的 610 条句式与 78 份模板，按主题筛选、中英文搜索；句式收藏与各主题页互通，模板可展开全文并一键复制。',
                 main)
    T.write('library/index', finish(html))


# =====================================================================  句式总库
def build_phrases():
    chips = ['      <button class="chip on" type="button" data-cat="all">全部 <b>%d</b></button>' % N_PH]
    groups = []
    for t in THEMES:
        k = t['key']
        chips.append('      <button class="chip" type="button" data-cat="%s">%s <b>%d</b></button>' % (k, t['short'], len(PH[k])))
        items = []
        for x in PH[k]:
            items.append("""        <div class="phrase" data-id="%s">
          <div><div class="ph-en">%s</div><div class="ph-cn">%s</div></div>
          <div class="ph-side">%s<button class="icon-btn fav-btn" type="button" aria-pressed="false" title="收藏这句">★</button></div>
        </div>""" % (x['id'], x['en'], x['cn'], x['side']))
        groups.append("""      <div class="phrase-group lib-group" data-cat="%s">
        <h3>%s <span>%d 条</span><a href="%s">主题句式页 →</a></h3>
%s
      </div>""" % (k, t['name'], len(PH[k]), t['phrases'], '\n'.join(items)))

    main = """  <section class="hero" style="padding:52px 0 24px">
    <div class="shell">
      <p class="eyebrow">跨主题总库 · 句式</p>
      <h1 style="font-size:clamp(24px,2.8vw,32px)">%d 条外贸句式总库</h1>
      <p class="lead">
        七个主题的句式汇到一处：按主题筛选、中英文全文搜索、点 ★ 收藏。
        收藏与各主题句式页共用同一套（存在本机 <code>te-fav</code>），同一句在两边同步亮。
        每条标了语气档位：<span class="tag tag--formal">偏正式</span>
        <span class="tag">中性</span>
        <span class="tag tag--friendly">友好</span>
        想回总库看模板：<a href="/library/templates">模板总库 →</a> · <a href="/library/">← 总库首页</a>
      </p>
    </div>
  </section>

  <div class="shell" style="padding-bottom:64px">
    <input class="search-input" id="phrase-search" type="search" placeholder="搜索英文或中文，例如：跟进、样品、MOQ、rollover…" autocomplete="off" />
    <div class="filters" id="lib-phrase-filters">
%s
      <button class="chip" type="button" id="only-fav" aria-pressed="false">只看收藏 ★</button>
      <span class="hint" id="phrase-count" style="align-self:center;font-size:12.5px;color:var(--color-text-muted)"></span>
    </div>

    <div id="phrase-list">
%s
    </div>
    <p id="phrase-empty" hidden style="text-align:center;color:var(--color-text-muted);padding:24px 0">没有匹配的句子，换个关键词或主题试试。</p>
  </div>
""" % (N_PH, '\n'.join(chips), '\n'.join(groups))

    html = T.doc(CFG, '/library/phrases',
                 '句式总库 · 七个主题 610 条外贸句式，按主题筛选与搜索 | 外贸英语学习站',
                 '外贸英语句式总库：汇总邮件、展会、电话会议、客户开发、合同条款、跨文化、单证物流七个主题共 610 条句式，可按主题筛选、中英文搜索、收藏（与各主题句式页同步）。',
                 main)
    T.write('library/phrases', finish(html))


# =====================================================================  模板总库
def build_templates():
    chips = ['      <button class="chip on" type="button" data-theme="all">全部 <b>%d</b></button>' % N_TP]
    groups = []
    for t in TP_THEMES:
        k = t['key']
        chips.append('      <button class="chip" type="button" data-theme="%s">%s <b>%d</b></button>' % (k, t['short'], len(TP[k])))
        blocks = []
        for i, x in enumerate(TP[k], 1):
            note = ('\n      %s' % x['note']) if x['note'] else ''
            blocks.append("""    <article class="tpl lib-tpl" data-template data-theme="%s">
      <div class="tpl-top">
        %s
        %s
        <button class="btn btn--ghost btn--sm" type="button" data-lib-toggle aria-expanded="false">展开全文</button>
        <button class="btn btn--ghost btn--sm" type="button" data-copy="">复制</button>
      </div>
      <pre>%s</pre>%s
    </article>""" % (k, x['h3'], x['tag'], x['pre'], note))
        groups.append("""  <section class="lib-tpl-group" data-theme="%s">
    <h3>%s <span>%d 份</span><a href="%s">主题模板页 →</a></h3>
%s
  </section>""" % (k, t['name'], len(TP[k]), t['templates'], '\n'.join(blocks)))

    main = """  <section class="hero" style="padding:52px 0 24px">
    <div class="shell">
      <p class="eyebrow">跨主题总库 · 模板</p>
      <h1 style="font-size:clamp(24px,2.8vw,32px)">%d 份外贸模板总库</h1>
      <p class="lead">
        六个主题的模板汇到一处（跨文化沟通用 10 张区域卡片，没有模板页）：按主题筛选、搜索标题或正文；卡片默认收起，点「展开全文」读整封，点「复制」直接拿走原文。
        模板里的 <code>{{变量}}</code> 在总库里不会自动替换（各主题变量名不同，避免串值）——要填一次变量套用整页，去对应主题的模板页。
        <a href="/library/phrases">句式总库 →</a> · <a href="/library/">← 总库首页</a>
      </p>
    </div>
  </section>

  <div class="shell" style="padding-bottom:64px">
    <input class="search-input" id="lib-tpl-search" type="search" placeholder="搜索模板标题或正文，例如：报价、催款、订舱、索赔…" autocomplete="off" />
    <div class="filters" id="lib-tpl-filters">
%s
      <span class="hint" id="lib-tpl-count" style="align-self:center;font-size:12.5px;color:var(--color-text-muted)"></span>
    </div>

    <div id="lib-tpl-list">
%s
    </div>
    <p id="lib-tpl-empty" hidden style="text-align:center;color:var(--color-text-muted);padding:24px 0">没有匹配的模板，换个关键词或主题试试。</p>
  </div>
""" % (N_TP, '\n'.join(chips), '\n'.join(groups))

    html = T.doc(CFG, '/library/templates',
                 '模板总库 · 六个主题 78 份外贸模板，按主题筛选与复制 | 外贸英语学习站',
                 '外贸英语模板总库：汇总邮件、展会、电话会议、客户开发、合同条款、单证物流六个主题共 78 份模板，可按主题筛选、搜索标题与正文、展开全文并一键复制，未填变量自动高亮。',
                 main)
    T.write('library/templates', finish(html))


if __name__ == '__main__':
    build_index()
    build_phrases()
    build_templates()
    print('library built: phrases=%d templates=%d themes=%d tpl_themes=%d' % (N_PH, N_TP, len(THEMES), len(TP_THEMES)))
    for t in THEMES:
        print('  %-10s phrases=%3d templates=%2d' % (t['key'], len(PH[t['key']]), len(TP[t['key']])))
