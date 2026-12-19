#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""站点自动验收 · 单一入口

把 tools/verify.py 的静态规则、词库/主题的真实条数审计、本地浏览器回归与
线上核对收进一份脚本，以后每次改完直接跑它（或交给 CI 自动跑）。

用法：
  python tools/check_all.py              # ① 静态验收 + ② 数据与口径审计
  python tools/check_all.py --browser    # 追加 ③ 本地浏览器回归（需要 .verify 脚本）
  python tools/check_all.py --live       # 追加 ④ 线上核对（文件字节 + 页面统计）
  python tools/check_all.py --full       # ①+②+③+④
  python tools/check_all.py --verbose    # 展开 verify.py 原始输出

设计原则：断言里的数字不写死，全部从「数据文件 / 页面 HTML」现场数出来再互相对账
（例：词库 925 = 缩写 265 + 主题术语 160 + 高频词 500；缩写 265 = 原表 261 + 编辑补充 4）。
改了数据忘了改文案会立即报 FAIL，而不是等读者发现「页面写 261、实际 265」。

退出码：0 全过；1 有失败项。CI 配置见 .github/workflows/verify.yml。
"""
import argparse
import hashlib
import html as htmllib
import io
import json
import os
import re
import socket
import ssl
import subprocess
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..'))
SITE = 'https://www.english.power-knowledge.tech'
VERSION = io.open(os.path.join(ROOT, 'tools', 'version.txt'), encoding='utf-8').read().strip()

THEMES = ['email', 'expo', 'calls', 'outreach', 'contracts', 'culture', 'docs']
CN_NUM = {1: '一', 2: '二', 3: '三', 4: '四', 5: '五', 6: '六', 7: '七', 8: '八', 9: '九', 10: '十'}

LIVE_FILES = [
    'index.html',
    'glossary/index.html',
    'library/index.html',
    'library/phrases.html',
    'library/templates.html',
    'idioms/index.html',
    'practice.html',
    'assets/js/glossary-data.js',
    'assets/js/glossary-notes.js',
    'assets/js/glossary-terms.js',
    'assets/js/glossary.js',
    'robots.txt',
    'sitemap.xml',
]

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')


def read(rel):
    return io.open(os.path.join(ROOT, rel), encoding='utf-8').read()


def plain(s):
    """去标签后的可见文字（压缩空白），用于跨标签文案匹配。"""
    s = re.sub(r'<script.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<style.*?</style>', '', s, flags=re.S)
    s = re.sub(r'<[^>]+>', '', s)
    return ' '.join(htmllib.unescape(s).split())


def md5_bytes(b):
    return hashlib.md5(b).hexdigest()


# ────────────────────────────────────────────────────────────────────────────
class Run(object):
    def __init__(self, verbose=False):
        self.verbose = verbose
        self.problems = []
        self.info = []

    def bad(self, scope, msg):
        self.problems.append('[%s] %s' % (scope, msg))

    def note(self, msg):
        self.info.append(msg)

    def eq(self, scope, label, got, want):
        if got != want:
            self.bad(scope, '%s = %r，期望 %r' % (label, got, want))

    def has(self, scope, text, needle, why=''):
        if needle not in text:
            self.bad(scope, '缺少「%s」%s' % (needle, ('（%s）' % why) if why else ''))


# ────────────────────────────────────────────────────────────────────────────
# ① 静态验收：直接复用 tools/verify.py
# ────────────────────────────────────────────────────────────────────────────
def step_static(run):
    env = os.environ.copy()
    env['PYTHONIOENCODING'] = 'utf-8'
    proc = subprocess.run(
        [sys.executable, os.path.join(HERE, 'verify.py')],
        cwd=ROOT, capture_output=True, env=env
    )
    out = (proc.stdout or b'').decode('utf-8', 'replace')
    err = (proc.stderr or b'').decode('utf-8', 'replace')
    if run.verbose:
        if out.strip():
            print(out.rstrip())
        if err.strip():
            print(err.rstrip(), file=sys.stderr)
    m = re.search(r'files=(\d+) version=(\S+)', out)
    n = re.search(r'PROBLEMS = (\d+)', out)
    problems = re.findall(r'^PROBLEM (.+)$', out, re.M)
    if proc.returncode != 0 or not n or int(n.group(1)) != 0:
        for p in problems[:40]:
            run.bad('verify.py', p)
        if not problems:
            run.bad('verify.py', '退出码 %s，输出异常：%s' % (proc.returncode, (err or out)[:300]))
        return 'verify.py 失败（%d 项）' % max(len(problems), 1)
    for p in problems:
        run.note('verify.py: ' + p)
    return 'verify.py 通过（files=%s, version=%s, problems=0）' % (
        m.group(1) if m else '?', m.group(2) if m else '?')


# ────────────────────────────────────────────────────────────────────────────
# ② 数据与口径审计
# ────────────────────────────────────────────────────────────────────────────
def run_audit_data(run):
    proc = subprocess.run(['node', os.path.join(HERE, 'audit_data.js')], cwd=ROOT, capture_output=True)
    if proc.returncode != 0:
        run.bad('audit_data.js', 'node 执行失败：%s' % (proc.stderr or b'').decode('utf-8', 'replace')[:300])
        return None
    try:
        return json.loads(proc.stdout.decode('utf-8'))
    except Exception as e:
        run.bad('audit_data.js', '输出不是合法 JSON：%s' % e)
        return None


def count_theme_assets():
    """从页面真实结构里数每个主题的模块 / 句式 / 模板 / 清单项 / 区域卡 / 案例。"""
    out = {}
    for d in THEMES:
        idx = read('%s/index.html' % d)
        phr = read('%s/phrases.html' % d)
        ckf = os.path.join(ROOT, d, 'checklist.html')
        tpf = os.path.join(ROOT, d, 'templates.html')
        item = {
            'modules': len(re.findall(r'class="kicker">Module \d\d<', idx)),
            'phrases': len(re.findall(r'class="phrase" data-id="', phr)),
            'templates': read('%s/templates.html' % d).count('class="tpl"') if os.path.isfile(tpf) else 0,
            'checks': len(re.findall(r'<input type="checkbox" data-id="', read('%s/checklist.html' % d)))
            if os.path.isfile(ckf) else 0,
            'cards': 0,
            'cases': 0,
        }
        for f in sorted(os.listdir(os.path.join(ROOT, d))):
            if not f.endswith('.html'):
                continue
            s = read('%s/%s' % (d, f))
            item['cards'] += s.count('data-card=')
            item['cases'] += s.count('data-case=')
        out[d] = item
    return out


def glossary_checks(run, g):
    scope = '词库数据'
    # ── 数据内部先自洽 ────────────────────────────────────────────────
    run.eq(scope, 'meta.abbrCount vs 实际原表条数', g['meta'].get('abbrCount'), g['abbrBase'])
    run.eq(scope, 'meta.wordCount vs 实际高频词数', g['meta'].get('wordCount'), g['words'])
    run.eq(scope, 'meta.quoteCount vs 实际精句数', g['meta'].get('quoteCount'), g['quotes'])
    run.eq(scope, '缩写合计 = 原表 + 编辑补充', g['abbrTotal'], g['abbrBase'] + g['extrasCount'])
    run.eq(scope, '词条合计 = 缩写合计 + 主题术语 + 高频词', g['wordsTotal'],
           g['abbrTotal'] + g['terms']['total'] + g['words'])
    run.eq(scope, '详解合计 = 缩写 + 高频词 + 精句', g['notes']['total'],
           g['notes']['abbr'] + g['notes']['words'] + g['notes']['quotes'])
    run.eq(scope, '页面分类合计 vs 缩写合计', g['renderedTotal'], g['abbrTotal'])
    run.eq(scope, '主题术语分组数 vs 实际出现的组', len(g['terms']['perGroup']), g['terms']['groupCount'])
    run.eq(scope, '主题术语合计 vs 各组之和', sum(g['terms']['perGroup'].values()), g['terms']['total'])
    if g['unattachedExtras']:
        run.bad(scope, '编辑补充没有落进任何分类：%s' % g['unattachedExtras'])
    names = [x['en'].split(' ')[0] for x in g['extras']]
    if len(set(names)) != len(names):
        run.bad(scope, '编辑补充重名：%s' % names)

    cats = ' / '.join('%s %d' % (c['cn'], c['count']) for c in g['renderedCategories'])
    run.note('词库真实构成：原表 %d + 编辑补充 %d = 缩写 %d；主题术语 %d（%d 组）；高频词 %d；'
             '合计 %d；另精句 %d 句、详解 %d 条、勘误 %d 处；页面分类 %d 类（%s）'
             % (g['abbrBase'], g['extrasCount'], g['abbrTotal'], g['terms']['total'],
                g['terms']['groupCount'], g['words'], g['wordsTotal'], g['quotes'],
                g['notes']['total'], g['errata'], g['renderedCategoryCount'], cats))

    per = sorted(set(g['terms']['perGroup'].values()))
    per_txt = str(per[0]) if len(per) == 1 else '/'.join(str(x) for x in per)

    # ── 词库页：统计块 / 导语 / 口径段 / meta 全部等于真实数 ──────────
    gl = read('glossary/index.html')
    glp = plain(gl)
    for sid, want, label in (
        ('stat-abbr', g['abbrTotal'], '行业缩写'),
        ('stat-terms', g['terms']['total'], '主题术语'),
        ('stat-words', g['words'], '高频词'),
        ('stat-total', g['wordsTotal'], '词条合计'),
        ('stat-notes', g['notes']['total'], '详解与例句'),
        ('stat-errata', g['errata'], '原表勘误'),
    ):
        m = re.search(r'id="%s">([^<]+)<' % sid, gl)
        run.eq('glossary/index.html', '统计 %s（%s）' % (sid, label), m.group(1) if m else None, str(want))

    for needle, why in (
        ('%d 条行业缩写' % g['abbrTotal'], '主口径'),
        ('原表 %d 条' % g['abbrBase'], '原表基数'),
        ('%d 条编辑补充' % g['extrasCount'], '编辑补充'),
        ('%d 条主题术语' % g['terms']['total'], '主题术语'),
        ('%d 个主题 × %s 条' % (g['terms']['groupCount'], per_txt), '术语分组'),
        ('%d 个高频词' % g['words'], '高频词'),
        ('%d 句精句' % g['quotes'], '精句'),
        ('%d 条词条' % g['wordsTotal'], '词条合计'),
        ('%d 类' % g['renderedCategoryCount'], '页面分类数'),
        ('行业缩写合计 %d 条' % g['abbrTotal'], '数据口径段'),
        ('原表 %d + 编辑补充 %d' % (g['abbrBase'], g['extrasCount']), '数据口径段拆分'),
        ('词库合计 %d 条' % g['wordsTotal'], '数据口径段合计'),
        ('%d 条详解与例句' % g['notes']['total'], '详解数'),
        ('缩写 %d 条、高频词 %d 条、精句 %d 条'
         % (g['notes']['abbr'], g['notes']['words'], g['notes']['quotes']), '详解拆分'),
    ):
        run.has('glossary/index.html', glp, needle, why)

    m = re.search(r'<meta name="description" content="([^"]+)"', gl)
    desc = m.group(1) if m else ''
    for needle, why in (
        ('%d 条行业缩写' % g['abbrTotal'], 'meta 主口径'),
        ('原表 %d 条' % g['abbrBase'], 'meta 原表'),
        ('%d 条主题术语' % g['terms']['total'], 'meta 术语'),
        ('%d 个高频词' % g['words'], 'meta 高频词'),
    ):
        run.has('glossary/index.html', desc, needle, why)

    # ── 首页词库卡：同一组数字 ───────────────────────────────────────
    idx = read('index.html')
    idxp = plain(idx)
    for needle, why in (
        ('%d 条行业缩写' % g['abbrTotal'], '首页词库卡'),
        ('原表 %d 条 + %d 条编辑补充' % (g['abbrBase'], g['extrasCount']), '首页词库卡拆分'),
        ('：%s' % '、'.join(names), '编辑补充点名'),
        ('%d 条主题术语' % g['terms']['total'], '首页词库卡术语'),
        ('%d 个高频词' % g['words'], '首页词库卡高频词'),
        ('%d 句精句' % g['quotes'], '首页词库卡精句'),
        ('合计 %d 条词条（不含精句）' % g['wordsTotal'], '首页词库卡合计'),
        ('已上线 · %d 条' % g['wordsTotal'], '首页词库卡徽章'),
        ('%s类' % CN_NUM.get(g['renderedCategoryCount'], ''), '首页词库卡分类数'),
    ):
        run.has('index.html', idxp, needle, why)
    for c in g['renderedCategories']:
        short = c['cn'][:-1] if c['cn'].endswith('类') else c['cn']
        if short.endswith('方式'):
            short = short[:-2]
        run.has('index.html', idxp, short, '首页词库卡分类名（数据里叫 %s）' % c['cn'])


def topics_checks(run, words_total):
    scope = '主题资产'
    t = count_theme_assets()
    tot_m = sum(x['modules'] for x in t.values())
    tot_p = sum(x['phrases'] for x in t.values())
    tot_t = sum(x['templates'] for x in t.values())
    run.note('主题真实构成：模块 %d（%s）；句式 %d（%s）；模板 %d（%s）' % (
        tot_m, '/'.join(str(t[d]['modules']) for d in THEMES),
        tot_p, '/'.join(str(t[d]['phrases']) for d in THEMES),
        tot_t, '/'.join(str(t[d]['templates']) for d in THEMES)))

    # 与 spec_library.json 对账（防止 spec 与页面脱节）
    sp = json.load(io.open(os.path.join(ROOT, 'tools', 'spec_library.json'), encoding='utf-8'))
    for d in THEMES:
        want = sp['theme_counts'].get(d, {})
        run.eq('spec_library.json', '%s 句式 vs 页面' % d, want.get('phrases'), t[d]['phrases'])
        run.eq('spec_library.json', '%s 模板 vs 页面' % d, want.get('templates'), t[d]['templates'])

    idx = read('index.html')
    idxp = plain(idx)
    stats = dict((m.group(2).strip(), m.group(1).strip())
                 for m in re.finditer(r'<div class="stat"><b>([^<]+)</b><span>([^<]+)</span></div>', idx))
    run.eq('index.html', 'hero 学习模块', stats.get('学习模块'), str(tot_m))
    run.eq('index.html', 'hero 分场景句式', stats.get('分场景句式'), str(tot_p))
    run.eq('index.html', 'hero 可复用模板', stats.get('可复用模板'), str(tot_t))
    run.eq('index.html', 'hero 词库词条', stats.get('词库词条'), str(words_total))

    # 七张主题卡：数字由页面自己数出来
    for d, line in (
        ('email', '%d 个模块、%d 封模板、%d 条句式、%d 项发送前检查清单' % (
            t['email']['modules'], t['email']['templates'], t['email']['phrases'], t['email']['checks'])),
        ('expo', '%d 个模块、%d 份模板、%d 条现场短句' % (
            t['expo']['modules'], t['expo']['templates'], t['expo']['phrases'])),
        ('calls', '%d 个模块、%d 份模板、%d 条短句' % (
            t['calls']['modules'], t['calls']['templates'], t['calls']['phrases'])),
        ('outreach', '%d 个模块、%d 份模板、%d 条句式' % (
            t['outreach']['modules'], t['outreach']['templates'], t['outreach']['phrases'])),
        ('contracts', '%d 个模块、%d 份模板、%d 条句式' % (
            t['contracts']['modules'], t['contracts']['templates'], t['contracts']['phrases'])),
        ('culture', '%d 个模块、%d 张区域卡、%d 条直说/中性/委婉三档句式、%d 组案例' % (
            t['culture']['modules'], t['culture']['cards'], t['culture']['phrases'], t['culture']['cases'])),
        ('docs', '%d 个模块、%d 份模板、%d 条句式' % (
            t['docs']['modules'], t['docs']['templates'], t['docs']['phrases'])),
    ):
        run.has('index.html', idxp, line, '%s 主题卡' % d)
        run.has('index.html', idxp, '已上线 · %d 模块' % t[d]['modules'], '%s 徽章' % d)

    # 总库页：句式 / 模板与主题页真实数一致
    libp = read('library/phrases.html')
    libt = read('library/templates.html')
    run.eq('library/phrases.html', '句式数', len(re.findall(r'class="phrase" data-id="', libp)), tot_p)
    run.eq('library/templates.html', '模板数', libt.count('class="tpl lib-tpl" data-template'), tot_t)
    n_tpl_themes = sum(1 for d in THEMES if t[d]['templates'] > 0)
    for needle, why in (
        ('%d 条句式' % tot_p, '首页总库卡'),
        ('%d 份模板' % tot_t, '首页总库卡'),
        ('%d 句式' % tot_p, '首页总库卡徽章'),
        ('%d 模板' % tot_t, '首页总库卡徽章'),
        ('七个主题的 %d 条句式' % tot_p, '总库说明'),
        ('%s个主题的 %d 份模板' % (CN_NUM.get(n_tpl_themes, str(n_tpl_themes)), tot_t), '总库说明'),
    ):
        run.has('index.html', idxp, needle, why)
    lib = plain(read('library/index.html'))
    for needle, why in (
        ('%d 条句式' % tot_p, '总库页'),
        ('%d 份模板' % tot_t, '总库页'),
    ):
        run.has('library/index.html', lib, needle, why)

    # 习语 / 自测：从各自页面数
    idioms = read('idioms/index.html')
    n_idioms = len(re.findall(r'class="idiom-card" data-id="', idioms))
    practice = read('practice.html')
    n_quiz = practice.count('class="quiz-q"')
    run.note('配套真实构成：习语 %d 张；自测 %d 题' % (n_idioms, n_quiz))
    run.has('index.html', idxp, '%d 张商务习语卡片' % n_idioms, '首页习语卡')
    run.has('index.html', idxp, '已上线 · %d 张' % n_idioms, '首页习语卡徽章')
    run.has('idioms/index.html', plain(idioms), '%d 张' % n_idioms, '习语页计数')
    sp_i = json.load(io.open(os.path.join(ROOT, 'tools', 'spec_idioms.json'), encoding='utf-8'))
    run.eq('idioms/index.html', '习语卡片数 vs spec', n_idioms, sp_i['cards'])
    run.has('index.html', idxp, '%d 道自测题' % n_quiz, '首页自测卡')
    qs = re.findall(r'class="quiz-q" data-q="(\d+)"', practice)
    run.eq('practice.html', '题目编号连续 1..N', [int(x) for x in qs], list(range(1, n_quiz + 1)))
    m = re.search(r'(\d+) 道自测题（邮件 (\d+) \+ 跨主题综合 (\d+) \+ 习语术语进阶 (\d+)）', idxp)
    if not m:
        run.bad('index.html', '首页自测卡缺分段口径「N 道自测题（邮件 a + 跨主题综合 b + 习语术语进阶 c）」')
    else:
        run.eq('index.html', '自测分段合计 vs 题数', int(m.group(2)) + int(m.group(3)) + int(m.group(4)), n_quiz)
        run.eq('index.html', '自测总数 vs 题目数', int(m.group(1)), n_quiz)


def stale_copy_checks(run):
    scope = '旧口径'
    stale = ('765 条', '261 条原表行业缩写', '原表 261 条行业缩写', '第一个主题做邮件', '第二个做行业词汇')
    for dp, dn, fn in os.walk(ROOT):
        if any(x in dp for x in ('.git', 'node_modules', '.verify', '.workbuddy', '.github', 'deploy')):
            continue
        for f in fn:
            if not f.endswith('.html'):
                continue
            p = os.path.join(dp, f)
            txt = plain(io.open(p, encoding='utf-8').read())
            for bad in stale:
                if bad in txt:
                    run.bad('旧口径', '%s 仍残留「%s」' % (os.path.relpath(p, ROOT).replace('\\', '/'), bad))


def step_data(run):
    before = len(run.problems)
    data = run_audit_data(run)
    if data:
        glossary_checks(run, data['glossary'])
        words_total = data['glossary']['wordsTotal']
        topics_checks(run, words_total)
    stale_copy_checks(run)
    fail = len(run.problems) - before
    return '数据与口径审计 %s' % ('通过' if fail == 0 else '失败（%d 项）' % fail)


# ────────────────────────────────────────────────────────────────────────────
# ③ 浏览器回归（本地）
# ────────────────────────────────────────────────────────────────────────────
def free_port():
    s = socket.socket()
    s.bind(('127.0.0.1', 0))
    p = s.getsockname()[1]
    s.close()
    return p


def step_browser(run, verify_dir):
    serve = os.path.join(verify_dir, 'serve_static.py')
    if not os.path.isfile(serve):
        run.bad('浏览器回归', '找不到 %s（可用 --verify-dir 指定 .verify 目录）' % serve)
        return '浏览器回归 跳过（缺 serve_static.py）'
    scripts = sorted(f for f in os.listdir(verify_dir)
                     if f.endswith('_check.js') and not f.endswith('_live_check.js'))
    if not scripts:
        run.bad('浏览器回归', '%s 下没有 *_check.js' % verify_dir)
        return '浏览器回归 跳过（无脚本）'
    port = free_port()
    env = os.environ.copy()
    env['PYTHONIOENCODING'] = 'utf-8'
    srv = subprocess.Popen([sys.executable, serve, str(port)], cwd=os.path.dirname(verify_dir),
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, env=env)
    base = 'http://127.0.0.1:%d' % port
    try:
        ready = False
        for _ in range(60):
            try:
                s = socket.create_connection(('127.0.0.1', port), timeout=0.5)
                s.close()
                ready = True
                break
            except OSError:
                time.sleep(0.1)
        if not ready:
            run.bad('浏览器回归', '本地预览服务未起来（%s）' % base)
            return '浏览器回归 失败（服务未启动）'
        nenv = os.environ.copy()
        nenv['BASE'] = base
        nenv['PYTHONIOENCODING'] = 'utf-8'
        if not nenv.get('NODE_PATH'):
            cand = r'C:\Users\WM\AppData\Local\Temp\pw\node_modules'
            if os.path.isdir(cand):
                nenv['NODE_PATH'] = cand.replace('\\', '/')
        failed = 0
        for f in scripts:
            try:
                p = subprocess.run(['node', os.path.join(verify_dir, f)], cwd=os.path.dirname(verify_dir),
                                   env=nenv, capture_output=True, timeout=300)
                out = ((p.stdout or b'') + b'\n' + (p.stderr or b'')).decode('utf-8', 'replace')
                mm = re.search(r'FAILURES\s*=\s*(\d+)', out)
                nfail = int(mm.group(1)) if mm else None
                if p.returncode == 0 and nfail == 0:
                    print('    ok   %s' % f)
                else:
                    failed += 1
                    tail = '\n'.join(out.strip().splitlines()[-10:])
                    run.bad('浏览器回归', '%s 失败（rc=%s, FAILURES=%s）\n%s' % (f, p.returncode, nfail, tail))
                    print('    FAIL %s' % f)
            except subprocess.TimeoutExpired:
                failed += 1
                run.bad('浏览器回归', '%s 超时（>300s）' % f)
                print('    FAIL %s (timeout)' % f)
        return '浏览器回归 %s（%d 套脚本，失败 %d）' % ('通过' if not failed else '失败', len(scripts), failed)
    finally:
        try:
            srv.terminate()
            srv.wait(timeout=3)
        except Exception:
            try:
                srv.kill()
            except Exception:
                pass


# ────────────────────────────────────────────────────────────────────────────
# ④ 线上核对（字节 + 关键地址）
# ────────────────────────────────────────────────────────────────────────────
def _ssl_context():
    """优先用 certifi 的 CA bundle：个别 Windows 环境的系统根证书列表含过期根，
    Python 默认校验会报 certificate has expired（curl 走 Schannel 不受影响）。"""
    try:
        import certifi
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        return None


def http_get(url, tries=3):
    last = None
    ctx = _ssl_context()
    for _ in range(tries):
        req = urllib.request.Request(url, headers={
            'User-Agent': 'english-site-check/1.0',
            'Cache-Control': 'no-cache',
            'Pragma': 'no-cache',
        })
        try:
            with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
                return r.status, r.read()
        except Exception as e:  # noqa
            last = e
            time.sleep(1.5)
    raise last


def step_live(run):
    scope = '线上核对'
    stamp = str(int(time.time()))
    ok = diff = 0
    for rel in LIVE_FILES:
        try:
            status, body = http_get('%s/%s?v=%s' % (SITE, rel, stamp))
        except Exception as e:
            run.bad(scope, '%s 拉取失败：%s' % (rel, e))
            continue
        if status != 200:
            run.bad(scope, '%s HTTP %s' % (rel, status))
            continue
        local = open(os.path.join(ROOT, *rel.split('/')), 'rb').read()
        if md5_bytes(body) == md5_bytes(local):
            ok += 1
        else:
            diff += 1
            run.bad(scope, '%s 与线上不一致（本地 %s / 线上 %s；线上 %d 字节，本地 %d 字节）'
                    % (rel, md5_bytes(local)[:8], md5_bytes(body)[:8], len(body), len(local)))
    for path in ('/', '/glossary/', '/glossary/terms', '/library/', '/library/phrases',
                 '/library/templates', '/idioms/', '/practice', '/sitemap.xml', '/robots.txt'):
        try:
            status, _ = http_get(SITE + path + ('&' if '?' in path else '?') + 'v=' + stamp)
            if status != 200:
                run.bad(scope, '%s HTTP %s' % (path, status))
        except Exception as e:
            run.bad(scope, '%s 不可达：%s' % (path, e))
    try:
        _, html = http_get('%s/?v=%s' % (SITE, stamp))
        live_ver = re.search(r'class="app-version">([^<]+)<', html.decode('utf-8', 'replace'))
        run.eq(scope, '线上首页版本', live_ver.group(1).strip() if live_ver else None, VERSION)
    except Exception as e:
        run.bad(scope, '线上首页版本读取失败：%s' % e)
    return '线上核对 %s（文件一致 %d/%d，不一致 %d）' % (
        '通过' if diff == 0 else '失败', ok, len(LIVE_FILES), diff)


# ────────────────────────────────────────────────────────────────────────────
def main():
    ap = argparse.ArgumentParser(description='站点自动验收（verify.py + 数据口径 + 可选浏览器/线上）')
    ap.add_argument('--browser', action='store_true', help='追加本地浏览器回归（需要 .verify 脚本与 node/Playwright）')
    ap.add_argument('--live', action='store_true', help='追加线上核对（文件字节与版本）')
    ap.add_argument('--full', action='store_true', help='等价于 --browser --live')
    ap.add_argument('--verbose', action='store_true', help='展开 verify.py 原始输出')
    ap.add_argument('--verify-dir', default=None, help='.verify 目录路径（默认取仓库上一级的 .verify）')
    args = ap.parse_args()
    if args.full:
        args.browser = True
        args.live = True
    verify_dir = args.verify_dir or os.path.normpath(os.path.join(ROOT, '..', '.verify'))

    run = Run(verbose=args.verbose)
    print('== 站点自动验收 ==  %s  %s' % (VERSION, SITE))
    print('[1/4] 静态验收 verify.py ...')
    print('      ' + step_static(run))
    print('[2/4] 数据与口径审计 ...')
    print('      ' + step_data(run))
    for line in run.info:
        print('      · ' + line)
    if args.browser:
        print('[3/4] 本地浏览器回归 ...')
        print('      ' + step_browser(run, verify_dir))
    if args.live:
        print('[4/4] 线上核对 ...')
        print('      ' + step_live(run))

    print()
    if run.problems:
        print('FAIL：%d 项问题' % len(run.problems))
        for p in run.problems:
            print('  - ' + p)
        print('RESULT = FAIL')
        return 1
    print('RESULT = PASS（0 项问题）')
    return 0


if __name__ == '__main__':
    sys.exit(main())
