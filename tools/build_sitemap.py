# -*- coding: utf-8 -*-
"""生成 sitemap.xml 与 robots.txt（全站可索引页面）。
运行：python tools/build_sitemap.py
- 只收录对外页面；排除 404.html 与 admin.html（后台，已加 noindex）。
- URL 用站内规范路径（不带 .html，目录页带尾斜杠）。
"""
import datetime
import io
import os
import subprocess

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
SITE = 'https://www.english.power-knowledge.tech'
SKIP_FILES = {'404.html', 'admin.html'}
SKIP_DIRS = {'.git', '.verify', '.workbuddy', 'node_modules', 'tools', 'deploy', 'assets', '.idea', '.vscode'}


def last_commit_date():
    try:
        out = subprocess.check_output(['git', 'log', '-1', '--format=%cs'], cwd=ROOT, stderr=subprocess.DEVNULL)
        d = out.decode().strip()
        if d:
            return d
    except Exception:
        pass
    return datetime.date.today().isoformat()


def pages():
    out = []
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            if not f.endswith('.html'):
                continue
            rel = os.path.relpath(os.path.join(dp, f), ROOT).replace('\\', '/')
            if rel in SKIP_FILES:
                continue
            out.append(rel)
    return sorted(out, key=lambda r: (0 if r == 'index.html' else 1, r))


def path_of(rel):
    p = '/' + rel[:-5]
    if p == '/index':
        return '/'
    if p.endswith('/index'):
        return p[:-6] + '/'
    return p


def priority_of(rel):
    if rel == 'index.html':
        return '1.0'
    if rel.endswith('/index.html'):
        return '0.9'
    return '0.8'


def main():
    lastmod = last_commit_date()
    rels = pages()
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    seen = set()
    for rel in rels:
        p = path_of(rel)
        if p in seen:
            continue
        seen.add(p)
        lines.append('  <url>')
        lines.append('    <loc>%s%s</loc>' % (SITE, p))
        lines.append('    <lastmod>%s</lastmod>' % lastmod)
        lines.append('    <changefreq>monthly</changefreq>')
        lines.append('    <priority>%s</priority>' % priority_of(rel))
        lines.append('  </url>')
    lines.append('</urlset>')
    xml = '\n'.join(lines) + '\n'
    io.open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n').write(xml)

    robots = '''# 外贸英语学习站 · robots.txt
# 全站可抓取；后台与 404 页除外。
User-agent: *
Allow: /
Disallow: /admin
Disallow: /admin.html

Sitemap: %s/sitemap.xml
''' % SITE
    io.open(os.path.join(ROOT, 'robots.txt'), 'w', encoding='utf-8', newline='\n').write(robots)
    print('sitemap urls =', len(seen), 'lastmod =', lastmod)
    print('wrote sitemap.xml, robots.txt')


if __name__ == '__main__':
    main()
