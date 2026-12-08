"""QA: python _src/qa.py   (checks every generated page)"""
import os, re, sys
from html.parser import HTMLParser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOID = {'meta', 'link', 'input', 'br', 'img', 'hr', 'source', 'col', 'area', 'base', 'wbr', 'path', 'circle', 'rect', 'polygon', 'polyline', 'line', 'ellipse'}

class P(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack, self.errors = [], []
        self.ids, self.hrefs, self.h1 = [], [], 0
        self.inputs, self.labels_for, self.title = [], set(), ''
        self.in_title = False
        self.forms = []
        self.has_script = False
        self.on_attrs = []
        self.label_depth = 0
        self.lang = None
        self.in_label = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'html':
            self.lang = a.get('lang')
        if tag == 'script':
            self.has_script = True
        for k in a:
            if k.startswith('on'):
                self.on_attrs.append(k)
        if 'id' in a:
            self.ids.append(a['id'])
        if tag == 'a' and 'href' in a:
            self.hrefs.append(a['href'])
        if tag == 'form' and 'action' in a:
            self.forms.append(a['action'])
        if tag == 'h1':
            self.h1 += 1
        if tag == 'title':
            self.in_title = True
        if tag == 'label':
            self.in_label += 1
            if 'for' in a:
                self.labels_for.add(a['for'])
        if tag in ('input', 'select', 'textarea') and a.get('type') not in ('hidden', 'submit', 'range') :
            self.inputs.append((tag, a, self.in_label > 0))
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        pass

    def handle_endtag(self, tag):
        if tag == 'title':
            self.in_title = False
        if tag == 'label':
            self.in_label -= 1
        if tag in VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            self.errors.append('unexpected </%s> (open: %s)' % (tag, self.stack[-3:]))
            if tag in self.stack:
                while self.stack and self.stack.pop() != tag:
                    pass
        else:
            self.stack.pop()

    def handle_data(self, d):
        if self.in_title:
            self.title += d

def main():
    pages = []
    for dp, dn, fn in os.walk(ROOT):
        if any(x in dp for x in ('_src', '.claude', 'css')):
            continue
        for f in fn:
            if f.endswith('.html'):
                pages.append(os.path.relpath(os.path.join(dp, f), ROOT).replace('\\', '/'))
    pages.sort()
    parsed = {}
    problems = []
    for p in pages:
        src = open(os.path.join(ROOT, p), encoding='utf-8').read()
        ps = P()
        ps.feed(src)
        parsed[p] = ps
        if ps.stack:
            problems.append((p, 'unclosed: %s' % ps.stack))
        for e in ps.errors:
            problems.append((p, e))
        if ps.has_script:
            problems.append((p, '<script> found'))
        if ps.on_attrs:
            problems.append((p, 'on* attributes: %s' % ps.on_attrs))
        if ps.h1 != 1:
            problems.append((p, 'h1 count = %d' % ps.h1))
        if not ps.title.strip():
            problems.append((p, 'missing title'))
        if ps.lang != 'en':
            problems.append((p, 'lang attr'))
        dup = {i for i in ps.ids if ps.ids.count(i) > 1}
        if dup:
            problems.append((p, 'duplicate ids: %s' % sorted(dup)))
        for tag, a, inlabel in ps.inputs:
            if inlabel:
                continue
            if a.get('id') in ps.labels_for or 'aria-label' in a:
                continue
            problems.append((p, 'unlabelled %s %s' % (tag, a.get('id') or a.get('name') or a.get('type'))))
        for ext in re.findall(r'(?:href|src)="(https?://[^"]+)"', src):
            if 'fonts.googleapis' not in ext:
                problems.append((p, 'external resource ' + ext))
    # links
    broken = []
    for p, ps in parsed.items():
        base = os.path.dirname(p)
        for h in ps.hrefs + ps.forms:
            if h.startswith(('tel:', 'mailto:', 'http')):
                continue
            path, _, frag = h.partition('#')
            if path == '':
                target = p
            else:
                target = os.path.normpath(os.path.join(base, path)).replace('\\', '/')
            if target not in parsed:
                broken.append((p, h, 'missing file'))
                continue
            if frag and frag not in parsed[target].ids:
                broken.append((p, h, 'missing #%s' % frag))
    # spec coverage from PROGRESS.md
    pp = os.path.join(ROOT, 'PROGRESS.md')
    if not os.path.exists(pp):
        pp = os.path.join(os.path.dirname(ROOT), 'PROGRESS.md')
    prog = open(pp, encoding='utf-8').read()
    base = re.findall(r'- \[[ x]\] ([a-z]+/[a-z\-]+\.html)', prog)
    wanted = ['index.html', 'mobile/index.html', 'desktop/index.html'] + [v + '/' + b for v in ('mobile', 'desktop') for b in base]
    missing = [w for w in wanted if w not in parsed]
    print('pages:', len(pages))
    print('structural problems:', len(problems))
    for p, m in problems[:80]:
        print('  ', p, '->', m)
    print('broken links:', len(broken))
    for b in broken[:80]:
        print('  ', b)
    print('missing from PROGRESS.md list:', missing)
    extra = [p for p in pages if p not in wanted]
    print('extra pages not in PROGRESS.md:', extra)

if __name__ == '__main__':
    main()
