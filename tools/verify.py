# -*- coding: utf-8 -*-
"""全站静态验收：结构、链接、版本、主题资产计数。
运行：python tools/verify.py
（完整验收请跑 tools/check_all.py：本脚本 + 数据口径审计 + 可选浏览器/线上核对）
"""
import io
import os
import re
import sys
from html.parser import HTMLParser

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
VERSION = io.open(os.path.join(ROOT, 'tools', 'version.txt'), encoding='utf-8').read().strip()
SITE = 'https://www.english.power-knowledge.tech'
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}

# 词库页四个页签走「真路径」：/glossary/abbr · /words · /terms · /sentences。
# 磁盘上只有 glossary/index.html 一份，这 4 个地址没有同名文件：线上由 nginx alias
# （deploy/nginx-english.conf）直接发同一份 HTML，本地预览由 .verify/serve_static.py 模拟，
# 前端再按路径末段决定打开哪个页签；页面的 canonical 与 sitemap 也用这 4 个地址。
# 因此链接检查把它们列为合法路由白名单；下方另有核对：nginx 里确实有 4 条 alias，
# 白名单才不会变成掩盖真断链的后门。
TAB_PATHS = tuple('/glossary/' + v for v in ('abbr', 'words', 'terms', 'sentences'))

PROBLEMS = []


def bad(msg):
    PROBLEMS.append(msg)


class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.ids = []
        self.hrefs = []
        self.scripts = 0

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if 'id' in d:
            self.ids.append(d['id'])
        if tag in ('a', 'link') and d.get('href'):
            self.hrefs.append(d['href'])
        if tag in ('script', 'style'):
            self.scripts += 1
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        d = dict(attrs)
        if 'id' in d:
            self.ids.append(d['id'])

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            return
        # 弹出到匹配位置
        if tag in self.stack:
            while self.stack:
                t = self.stack.pop()
                if t == tag:
                    break


def read(rel):
    return io.open(os.path.join(ROOT, rel), encoding='utf-8').read()


def all_html():
    out = []
    for dp, dn, fn in os.walk(ROOT):
        if any(x in dp for x in ('.git', 'node_modules', '.verify', '.workbuddy')):
            continue
        for f in fn:
            if f.endswith('.html'):
                out.append(os.path.relpath(os.path.join(dp, f), ROOT).replace('\\', '/'))
    return sorted(out)


def path_of(rel):
    """outreach/who.html -> /outreach/who ; index.html -> / ; outreach/index.html -> /outreach/"""
    p = '/' + rel[:-5]
    if p == '/index':
        return '/'
    if p.endswith('/index'):
        return p[:-6] + '/'
    return p


def main():
    files = all_html()
    parsed = {}
    for rel in files:
        s = read(rel)
        pr = P()
        pr.feed(s)
        parsed[rel] = (s, pr)
        if pr.stack:
            bad('%s: 未闭合标签 %s' % (rel, pr.stack[-5:]))
        if VERSION not in s:
            bad('%s: 版本号不是 %s' % (rel, VERSION))
        if '<title>' not in s:
            bad('%s: 缺 title' % rel)

    # 合法路径集合：页面路径 + 页面小节（path + '/' + id）
    valid = set()
    for rel, (s, pr) in parsed.items():
        pp = path_of(rel)
        valid.add(pp)
        if pp != '/':
            for i in pr.ids:
                valid.add(pp.rstrip('/') + '/' + i)
    valid.discard('/index.html')
    # 全站路径可带可不带尾斜杠（以 nginx 为准），统一判断
    canon = set(valid)

    for rel, (s, pr) in parsed.items():
        for h in pr.hrefs:
            if h.startswith('http') or h.startswith('mailto:') or h.startswith('data:') or h.startswith('javascript:'):
                continue
            if h.startswith('#'):
                if len(h) > 1 and h[1:] not in pr.ids:
                    bad('%s: 页内锚点 #%s 不存在' % (rel, h[1:]))
                continue
            base = h.split('#')[0].split('?')[0]
            if not base.startswith('/'):
                bad('%s: 相对链接 %s' % (rel, h))
                continue
            if base == '/':
                continue
            if base in canon:
                continue
            if base + '/' in canon or base.rstrip('/') in canon:
                continue
            if base + '.html' in canon:
                continue
            if base.startswith('/assets/') or base in ('/beian.png', '/robots.txt', '/sitemap.xml'):
                if os.path.isfile(os.path.join(ROOT, base[1:])):
                    continue
                bad('%s: 静态文件不存在 %s' % (rel, h))
                continue
            if base.rstrip('/') in TAB_PATHS:
                continue  # 词库页签真路径：nginx alias 指向 glossary/index.html，不是断链
            bad('%s: 断链 %s' % (rel, h))

    # 白名单的依据：nginx 必须给 4 个页签路径各配一条 alias 指向同一份 glossary/index.html
    conf_fp = os.path.join(ROOT, 'deploy', 'nginx-english.conf')
    if not os.path.isfile(conf_fp):
        bad('缺 deploy/nginx-english.conf，无法核对页签 alias 白名单')
    else:
        conf = io.open(conf_fp, encoding='utf-8').read()
        for tp in TAB_PATHS:
            pat = r'location\s*=\s*' + re.escape(tp) + r'\s*\{[^}]*alias\s+\S*glossary/index\.html'
            if not re.search(pat, conf):
                bad('nginx 配置缺页签 alias 规则 %s（verify.py 的 TAB_PATHS 白名单会掩盖真断链）' % tp)

    # 主题资产
    SPECS = {}
    for name, fn in (('outreach', 'outreach'), ('contracts', 'contracts'), ('culture', 'culture'), ('docs', 'docs')):
        if os.path.isdir(os.path.join(ROOT, name)):
            import json
            spec_fp = os.path.join(ROOT, 'tools', 'spec_%s.json' % name)
            if os.path.isfile(spec_fp):
                SPECS[name] = json.load(io.open(spec_fp, encoding='utf-8'))

    for name, sp in SPECS.items():
        # 句式
        rel = name + '/phrases.html'
        if rel not in parsed:
            bad('缺 %s' % rel)
        else:
            s, pr = parsed[rel]
            ids = re.findall(r'data-id="([^"]+)"', s)
            if len(ids) != sp['phrases']:
                bad('%s: 句式 %d != %d' % (rel, len(ids), sp['phrases']))
            if len(set(ids)) != len(ids):
                bad('%s: 句式 data-id 重复' % rel)
            if 'id="phrase-list"' not in s or 'id="phrase-search"' not in s or 'id="only-fav"' not in s:
                bad('%s: 句式交互节点缺失' % rel)
        # 模板（跨文化主题用区域卡片替代模板，不出 templates 页）
        rel = name + '/templates.html'
        if sp.get('tpl') and rel not in parsed:
            bad('缺 %s' % rel)
        elif sp.get('tpl'):
            s, pr = parsed[rel]
            n = s.count('data-template')
            if n != sp['tpl']:
                bad('%s: 模板 %d != %d' % (rel, n, sp['tpl']))
            vars_ = re.findall(r'data-var="([^"]+)"', s)
            if len(vars_) != sp['vars']:
                bad('%s: 工具栏变量 %d != %d' % (rel, len(vars_), sp['vars']))
            if 'data-vars-key="%s-tpl-vars"' % name not in s:
                bad('%s: data-vars-key 不是 %s-tpl-vars' % (rel, name))
            pres = re.findall(r'<pre>(.*?)</pre>', s, re.S)
            used = set()
            for pre in pres:
                used.update(re.findall(r'\{\{([A-Za-z0-9_]+)\}\}', pre))
            unused = set(vars_) - used
            unknown = used - set(vars_)
            if unused:
                bad('%s: 变量未被任何模板使用 %s' % (rel, sorted(unused)))
            if unknown:
                bad('%s: 模板里出现未定义变量 %s' % (rel, sorted(unknown)))
        # 清单
        rel = name + '/checklist.html'
        if rel not in parsed:
            bad('缺 %s' % rel)
        else:
            s, pr = parsed[rel]
            n = len(re.findall(r'<input type="checkbox" data-id="', s))
            if n != sp['ck']:
                bad('%s: 清单项 %d != %d' % (rel, n, sp['ck']))
            if 'data-key="%s-check"' % name not in s:
                bad('%s: data-key 不是 %s-check' % (rel, name))
        # 自测
        rel = name + '/quiz.html'
        if rel not in parsed:
            bad('缺 %s' % rel)
        else:
            s, pr = parsed[rel]
            n = s.count('class="quiz-q"')
            if n != sp['quiz']:
                bad('%s: 自测题 %d != %d' % (rel, n, sp['quiz']))
            qs = re.findall(r'<div class="quiz-q".*?</div>', s, re.S)
            for i, q in enumerate(qs, 1):
                if q.count('data-correct="true"') != 1:
                    bad('%s: 第 %d 题正确项不唯一' % (rel, i))
                if 'class="q-exp"' not in q:
                    bad('%s: 第 %d 题缺解析' % (rel, i))
        # 纠错（只数 h2 id="errors" 后面那张表）
        erows = 0
        for rel2, (s2, pr2) in parsed.items():
            if not rel2.startswith(name + '/'):
                continue
            m = re.search(r'<h2 id="errors">.*?</table>', s2, re.S)
            if m:
                tb = re.search(r'<tbody>(.*?)</tbody>', m.group(0), re.S)
                if tb:
                    erows += tb.group(1).count('<tr>')
        if erows < sp.get('errors', 0):
            bad('%s: 纠错行 %d 期望>=%d' % (name, erows, sp.get('errors', 0)))
        else:
            print('%s: 纠错 %d 行' % (name, erows))
        # 区域卡片 / 案例计数（跨文化主题等）
        if sp.get('cards'):
            c = sum(s2.count('data-card=') for r2, (s2, p2) in parsed.items() if r2.startswith(name + '/'))
            if c != sp['cards']:
                bad('%s: 区域卡片 %d != %d' % (name, c, sp['cards']))
        if sp.get('cases'):
            c = sum(s2.count('data-case=') for r2, (s2, p2) in parsed.items() if r2.startswith(name + '/'))
            if c != sp['cases']:
                bad('%s: 案例 %d != %d' % (name, c, sp['cases']))
        # 首页入口 & 页面齐全
        for pg in sp['pages']:
            if not os.path.isfile(os.path.join(ROOT, name, pg + '.html')):
                bad('%s: 缺页面 %s.html' % (name, pg))
        idx = read('index.html')
        if 'href="/%s/"' % name not in idx:
            bad('index.html: 首页缺 /%s/ 入口' % name)

    # 配套资料 · 习语卡片（/idioms/）
    sp_i = json.load(io.open(os.path.join(ROOT, 'tools', 'spec_idioms.json'), encoding='utf-8'))
    rel = 'idioms/index.html'
    if rel not in parsed:
        bad('缺 %s' % rel)
    else:
        s, pr = parsed[rel]
        ids = re.findall(r'class="idiom-card" data-id="([^"]+)" data-cat="([^"]+)"', s)
        if len(ids) != sp_i['cards']:
            bad('%s: 习语卡片 %d != %d' % (rel, len(ids), sp_i['cards']))
        uniq = [i for i, _ in ids]
        if len(set(uniq)) != len(uniq):
            bad('%s: 习语卡片 data-id 重复' % rel)
        cats = sorted(set(c for _, c in ids))
        if cats != sorted(sp_i['categories']):
            bad('%s: 习语分类 %s != %s' % (rel, cats, sorted(sp_i['categories'])))
        for field in ('ic-def', 'ic-ex', 'ic-ex-cn', 'ic-note'):
            if s.count('class="%s"' % field) != sp_i['cards']:
                bad('%s: %s 数 %d != %d' % (rel, field, s.count('class="%s"' % field), sp_i['cards']))
        if s.count('class="icon-btn fav-btn"') != sp_i['cards']:
            bad('%s: fav-btn 数 %d != %d' % (rel, s.count('class="icon-btn fav-btn"'), sp_i['cards']))
        for node in ('id="idiom-search"', 'id="idiom-list"', 'id="idiom-only-fav"',
                     'id="idiom-toggle-all"', 'id="idiom-empty"', 'id="idiom-count"'):
            if node not in s:
                bad('%s: 缺交互节点 %s' % (rel, node))
        if 'href="/assets/css/idioms.css"' not in s:
            bad('%s: 缺 idioms.css 引用' % rel)
        if 'href="/idioms/"' not in read('index.html'):
            bad('index.html: 首页缺 /idioms/ 入口')

    # 跨主题总库（/library/）
    sp_l = json.load(io.open(os.path.join(ROOT, 'tools', 'spec_library.json'), encoding='utf-8'))
    for pg in sp_l['pages']:
        if ('library/%s.html' % pg) not in parsed:
            bad('缺 library/%s.html' % pg)
    src_pids = []
    src_tpls = 0
    for d in ('email', 'expo', 'calls', 'outreach', 'contracts', 'culture', 'docs'):
        s_src = read(d + '/phrases.html')
        src_pids += re.findall(r'class="phrase" data-id="([^"]+)"', s_src)
        t_src = os.path.join(ROOT, d, 'templates.html')
        if os.path.isfile(t_src):
            src_tpls += read(d + '/templates.html').count('class="tpl"')
    rel = 'library/phrases.html'
    if rel in parsed:
        s, pr = parsed[rel]
        ids = re.findall(r'class="phrase" data-id="([^"]+)"', s)
        if len(ids) != sp_l['phrases'] or len(ids) != len(src_pids):
            bad('%s: 句式 %d != %d / 源页 %d' % (rel, len(ids), sp_l['phrases'], len(src_pids)))
        if ids != src_pids:
            bad('%s: 句式 id 或顺序与主题页不一致' % rel)
        groups = re.findall(r'class="phrase-group lib-group" data-cat="([^"]+)"', s)
        if len(groups) != sp_l['themes'] or len(set(groups)) != sp_l['themes']:
            bad('%s: 主题分组 %d != %d' % (rel, len(groups), sp_l['themes']))
        chips = re.findall(r'class="chip[^"]*" type="button" data-cat="([^"]+)"', s)
        if len(chips) != sp_l['themes'] + 1:
            bad('%s: 主题 chip %d != %d' % (rel, len(chips), sp_l['themes'] + 1))
        for node in ('id="phrase-search"', 'id="phrase-list"', 'id="only-fav"',
                     'id="phrase-count"', 'id="phrase-empty"'):
            if node not in s:
                bad('%s: 缺交互节点 %s' % (rel, node))
        if 'src="/assets/js/library.js"' not in s or 'href="/assets/css/library.css"' not in s:
            bad('%s: 缺 library.js / library.css 引用' % rel)
    rel = 'library/templates.html'
    if rel in parsed:
        s, pr = parsed[rel]
        n = s.count('class="tpl lib-tpl" data-template')
        if n != sp_l['templates'] or n != src_tpls:
            bad('%s: 模板 %d != %d / 源页 %d' % (rel, n, sp_l['templates'], src_tpls))
        groups = re.findall(r'class="lib-tpl-group" data-theme="([^"]+)"', s)
        if len(groups) != sp_l['tpl_themes'] or len(set(groups)) != sp_l['tpl_themes']:
            bad('%s: 模板主题分组 %d != %d' % (rel, len(groups), sp_l['tpl_themes']))
        if s.count('data-lib-toggle') != sp_l['templates'] or s.count('data-copy=""') != sp_l['templates']:
            bad('%s: 展开/复制按钮数 != %d' % (rel, sp_l['templates']))
        for node in ('id="lib-tpl-search"', 'id="lib-tpl-list"', 'id="lib-tpl-count"', 'id="lib-tpl-empty"'):
            if node not in s:
                bad('%s: 缺交互节点 %s' % (rel, node))
        if 'src="/assets/js/library.js"' not in s or 'href="/assets/css/library.css"' not in s:
            bad('%s: 缺 library.js / library.css 引用' % rel)
    rel = 'library/index.html'
    if rel in parsed:
        s, pr = parsed[rel]
        if 'href="/library/phrases"' not in s or 'href="/library/templates"' not in s:
            bad('%s: 缺两个总库入口' % rel)
        if s.count('<tr>') < sp_l['themes']:
            bad('%s: 主题家底表不足 %d 行' % (rel, sp_l['themes']))
    if 'href="/library/"' not in read('index.html'):
        bad('index.html: 首页缺 /library/ 入口')

    # 词库 · 主题术语包（/glossary/terms）
    tfp = os.path.join(ROOT, 'assets', 'js', 'glossary-terms.js')
    if not os.path.isfile(tfp):
        bad('缺 assets/js/glossary-terms.js')
    else:
        ts = io.open(tfp, encoding='utf-8').read()
        term_keys = ('trade', 'payment', 'docs', 'expo', 'calls', 'outreach', 'contract', 'culture')
        for k in term_keys:
            n = len(re.findall(r'"g": "%s"' % k, ts))
            if n != 20:
                bad('glossary-terms.js: 主题 %s 条数 %d != 20' % (k, n))
        if len(re.findall(r'"g": "', ts)) != 160:
            bad('glossary-terms.js: 术语总数 != 160')
    if 'glossary/index.html' in parsed:
        s, pr = parsed['glossary/index.html']
        for node in ('data-view="terms"', 'id="term-search"', 'id="term-list"', 'id="term-empty"', 'id="term-count"',
                     'id="panel-terms"', '/assets/js/glossary-terms.js'):
            if node not in s:
                bad('glossary/index.html: 缺主题术语节点 %s' % node)

    # 自测页：40 题（邮件 12 + 跨主题综合卷 B 组 13 + 习语术语进阶卷 C 组 15）
    rel = 'practice.html'
    if rel in parsed:
        s, pr = parsed[rel]
        n = s.count('class="quiz-q"')
        if n != 40:
            bad('%s: 自测题 %d != 40' % (rel, n))
        qs = re.findall(r'<div class="quiz-q".*?</div>', s, re.S)
        for i, q in enumerate(qs, 1):
            if q.count('data-correct="true"') != 1:
                bad('%s: 第 %d 题正确项不唯一' % (rel, i))
            if 'class="q-exp"' not in q:
                bad('%s: 第 %d 题缺解析' % (rel, i))
        if 'data-q="13"' not in s or 'data-q="25"' not in s or 'data-q="26"' not in s or 'data-q="40"' not in s:
            bad('%s: 综合卷 / 进阶卷题目编号不全' % rel)
        if '0 / 40' not in s or 'data-msg-good' not in s:
            bad('%s: 计分口径不是 40 题' % rel)

    # 全站数字口径（2026-12-19）：首页、词库页、总库页同一组数字说法一致
    # 真实规模：七主题 43 模块 / 610 句式 / 78 模板（6 主题有模板）；
    # 词库 925 条词条 = 缩写 265（原表 261 + 编辑补充 4）+ 主题术语 160 + 高频词 500（另精句 4 句，不计入 925）。
    idx = read('index.html')
    gl = read('glossary/index.html')
    for needle in ('265 条行业缩写', '4 条编辑补充', '160 条主题术语', '500 个高频词', '4 句精句', '925 条'):
        if needle not in idx:
            bad('index.html: 词库卡缺口径「%s」' % needle)
    for needle in ('265 条行业缩写', '160 条主题术语', '500 个高频词', '925 条词条', '行业缩写合计 265 条'):
        if needle not in gl:
            bad('glossary/index.html: 缺口径「%s」' % needle)
    if '<b id="stat-abbr">265</b>' not in gl or '<b id="stat-terms">160</b>' not in gl:
        bad('glossary/index.html: 首屏统计不是 265 / 160')
    for ph in ('43', '610', '78', '925'):
        if not re.search(r'<div class="stat"><b>%s</b>' % ph, idx):
            bad('index.html: hero 统计缺 %s' % ph)
    for needle in ('6 个模块、12 份模板、80 条现场短句', '6 个模块、12 份模板、90 条短句',
                   '6 个模块、12 份模板、70 条句式', '6 个模块、8 份模板、60 条句式、30 条术语',
                   '6 个模块、10 张区域卡、50 条直说/中性/委婉三档句式、8 组案例', '5 个模块、8 份模板、60 条句式'):
        if needle not in idx:
            bad('index.html: 主题卡数字缺「%s」' % needle)
    for rel2, (s2, pr2) in parsed.items():
        for stale in ('765 条', '原表 261 条行业缩写', '261 条原表行业缩写', '第一个主题做邮件', '第二个做行业词汇'):
            if stale in s2:
                bad('%s: 残留旧口径「%s」' % (rel2, stale))

    # robots.txt / sitemap.xml
    rp = os.path.join(ROOT, 'robots.txt')
    if not os.path.isfile(rp):
        bad('缺 robots.txt')
    else:
        rs = io.open(rp, encoding='utf-8').read()
        if ('Sitemap: %s/sitemap.xml' % SITE) not in rs:
            bad('robots.txt: 缺 Sitemap 行')
        if 'Disallow: /admin.html' not in rs:
            bad('robots.txt: 未屏蔽 /admin.html')
    smp = os.path.join(ROOT, 'sitemap.xml')
    if not os.path.isfile(smp):
        bad('缺 sitemap.xml')
    else:
        xs = io.open(smp, encoding='utf-8').read()
        locs = re.findall(r'<loc>([^<]+)</loc>', xs)
        if len(locs) != len(set(locs)):
            bad('sitemap.xml: loc 重复')
        got = set(locs)
        expected = set()
        for r in files:
            if r in ('404.html', 'admin.html'):
                continue
            expected.add(SITE + path_of(r))
        missing = expected - got
        extra = got - expected
        if missing:
            bad('sitemap.xml: 缺 %d 个页面 %s' % (len(missing), sorted(missing)[:4]))
        if extra:
            bad('sitemap.xml: 多出 %d 个地址 %s' % (len(extra), sorted(extra)[:4]))
        if 'noindex' not in read('admin.html'):
            bad('admin.html: 缺 robots noindex')

    print('files=%d version=%s' % (len(files), VERSION))
    for p in PROBLEMS:
        print('PROBLEM', p)
    print('PROBLEMS =', len(PROBLEMS))
    return 1 if PROBLEMS else 0


if __name__ == '__main__':
    sys.exit(main())
