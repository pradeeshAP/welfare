"""Build script: python _src/build.py
Writes css/icons.css and every screen twice: mobile/<role>/<page>.html (phone frame) and desktop/<role>/<page>.html (full layout),
plus index.html (choose a view), mobile/index.html and desktop/index.html (role launchers)."""
import os, sys, importlib, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import icons, kit, render

MODULES = ['p_citizen', 'p_citizen2', 'p_public', 'p_officer', 'p_supervisor', 'p_district', 'p_hq', 'p_leader',
           'p_units', 'p_agent_field', 'p_admin', 'p_shared', 'p_new_a', 'p_new_b', 'p_new_c', 'p_index']

STORY_NEXT = {
 'supervisor/escalated.html': ('Nobody can sit on a complaint', [('If the Office head is late too, the case moves up: District officer (Level 3)', '../district/escalations.html')]),
 'district/escalations.html': ('Nobody can sit on a complaint', [('Next level up: Regional director (Level 4)', '../regional/escalations.html')]),
 'regional/escalations.html': ('Nobody can sit on a complaint', [('Next level up: HQ director (Level 5)', '../hq/escalations.html')]),
 'hq/escalations.html': ('Nobody can sit on a complaint', [('Top of the ladder: the Minister sees the full chain (Level 6)', '../leader/case.html')]),
 'hq/sanction-detail.html': ('Follow the money', [('See where the money waited: district fund pipeline', '../district/pipeline.html')]),
 'district/pipeline.html': ('Follow the money', [('Branch A held it 9 days. See the red flags it raised', 'flags.html')]),
 'district/flags.html': ('Follow the money · From red flag to recovery', [('See it as the person sees it: money trail', '../citizen/money-trail.html'), ('Open the investigation: Integrity inbox', '../integrity/inbox.html')]),
 'integrity/case.html': ('From red flag to recovery', [('Record the outcome of the investigation', 'outcome.html')]),
 'integrity/recovery.html': ('From red flag to recovery', [('See the recovery total at HQ', '../hq/recovery.html')]),
 'hq/recovery.html': ('From red flag to recovery', [('See it on the Minister’s Today screen', '../leader/today.html')]),
}

def story_block(title, nexts):
    items = ''.join('<a class="story-next" href="%s"><i class="ic ic-arrow-right" aria-hidden="true"></i><span>%s</span></a>' % (h, l) for l, h in nexts)
    return '<aside class="story-box" aria-label="Guided story"><span class="eyebrow"><i class="ic ic-play ic-sm" aria-hidden="true"></i> Guided story · %s</span>%s</aside>' % (title, items)

def main():
    icons.build(os.path.join(ROOT, 'css', 'icons.css'))
    for m in MODULES:
        if os.path.exists(os.path.join(HERE, m + '.py')):
            importlib.import_module(m)
    render.render_all()
    for path, (st, nx) in STORY_NEXT.items():
        for view in ('mobile', 'desktop'):
            k = view + '/' + path
            kit.PAGES[k] = kit.PAGES[k].replace('</main>', story_block(st, nx) + '</main>', 1)
    for old in ('public', 'citizen', 'agent', 'field', 'leader', 'officer', 'supervisor', 'district', 'regional', 'hq', 'finance', 'integrity', 'audit', 'callcentre', 'admin', 'shared', 'mobile', 'desktop'):
        shutil.rmtree(os.path.join(ROOT, old), ignore_errors=True)
    n = 0
    for path, content in kit.PAGES.items():
        full = os.path.join(ROOT, path.replace('/', os.sep))
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, 'w', encoding='utf-8', newline='\n') as f:
            f.write(content)
        n += 1
    print('wrote %d pages (%d screens x 2 views + 3 index pages)' % (n, len(kit.SPECS)))

if __name__ == '__main__':
    main()
