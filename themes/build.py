#!/usr/bin/env python3
"""Builds every look (a theme with one of its sign-in backgrounds) into a folder of its own.

  build.py OUT     writes OUT/<theme>/ (the theme with its own background), OUT/<theme>-<background>/ and OUT/catalog.json

Each folder is a mailcow theme as described in mailcow's documentation: theme.css and dark.css, no scripts."""
import json, pathlib, re, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from tokens import T
import scenes, winter, drift, newyear, summer
from more import MORE
here = pathlib.Path(__file__).parent
base = (here/'base.css').read_text()
AT = '/css/themes/themer'     # where mailcow serves OUT
BACKGROUNDS = {'own': "The theme's own", 'fibres': 'Fibres', 'space': 'Space', 'mail': 'Mail and bits', 'rush': 'Mail rush', 'planes': 'Paper planes', 'sorting': 'Sorting centre', 'fireworks': 'Letter fireworks', 'waves': 'Light waves'} | {b: m[0] for b, m in MORE.items()}
KINDS = {b: 'Mail and light' for b in scenes.ALL} | {b: m[1] for b, m in MORE.items()}
ANIMATED = {*winter.W, *newyear.N, *summer.OF, 'moo', 'aurora', 'coral'}     # own background moves
MC = {'body-bg':'bg','surface':'surface','surface-alt':'soft','muted':'muted','border':'line','hr':'line','progress-bg':'track','placeholder':'muted',
 'primary':'accent','primary-border':'accent','info':'accent','info-border':'accent','btn-outline-color':'ink','btn-outline-border':'field','btn-outline-hover-bg':'soft','btn-outline-active-bg':'soft-2',
 'btn-light-active-color':'accent-ink','btn-light-active-bg':'soft-2','btn-light-active-border':'field','dtr-bg':'soft','dtr-border':'field','dtr-color':'ink','dtr-hover-bg':'soft-2','dtr-active-bg':'soft-2'}
MCD = {'body-color':'ink','text':'ink','text-soft':'ink','tab-border':'line','link':'link','link-hover':'link-hover','btn-bg':'soft','btn-border':'field','input-bg':'input','input-color':'ink','input-border':'field',
 'dropdown-bg':'surface','table-border':'line','table-hover':'soft','btn-dark-bg':'accent','input-disabled-bg':'soft','input-disabled-color':'muted','list-header-bg':'surface','list-details-bg':'soft','chip-bg':'soft','table-child-bg':'surface'}
def toks(d): return ''.join(f"  --t-{k.replace('_','-')}: {v};\n" for k,v in d.items())
def mc(m): return ''.join(f"  --mc-{k}: var(--t-{v});\n" for k,v in m.items())

def own(n, dark):
    if n in winter.W: return winter.css(n, dark)
    if n in newyear.N: return newyear.N[n](dark)
    if n in summer.OF: return summer.css(summer.OF[n], dark)
    if n in ('moo', 'aurora', 'coral'): return drift.css(n, dark)
    return ''
def chosen(n, bg, dark):
    """dark.css loads on top of theme.css, so it only needs the other ground colour, not the drawings again."""
    return f"\n:root {{ --scene-ground: {scenes.C[n][dark]}; }}\n" + scenes.css(n, bg, not dark)
def quotes(css):
    """mailcow's minifier may mistake quoted text inside a drawing for a string of its own; written as %27 it leaves them alone."""
    return re.sub(r'url\("data:[^"]*"\)', lambda m: m[0].replace("'", '%27'), css)
def write(d, n, t, bg):
    d.mkdir(parents=True)
    shape = f"  --t-r: {t['r']};\n  --t-r-sm: {t['rs']};\n  --t-r-lg: {t['rl']};\n  --t-pill: {t['pill']};\n  --t-w-head: {t['wh']};\n  --t-w-btn: {t['wb']};\n"
    head = f"/* {t['title']}, {BACKGROUNDS[bg]} (mailcow-themer) */\n"
    back = own if bg == 'own' else lambda n, dark: chosen(n, bg, dark)
    (d/'theme.css').write_text(quotes(head + t['font'].replace(f'/css/themes/{n}/', f'{AT}/fonts/') + ':root {\n  color-scheme: light;\n' + toks(t['light']) + shape
      + f"  --mc-font-family: {t['fam']};\n  --mc-font-size: {t['size']};\n  --bs-body-font-family: var(--mc-font-family);\n  --bs-body-bg: var(--t-bg);\n  --bs-body-color: var(--t-ink);\n" + mc(MC) + '}\n' + base + t['extra'] + logo(t)[0] + back(n, 0)))
    (d/'dark.css').write_text(quotes(head + ':root {\n  color-scheme: dark;\n' + toks(t['dark']) + mc(MC) + mc(MCD)
      + '  --mc-table-bg: transparent;\n  --mc-table-stripe: transparent;\n  --mc-table-stripe-row: transparent;\n}\n' + base + t['extra'] + t['xdark'] + ''.join(logo(t)) + back(n, 1)))
def contrast(a, b):
    def lum(h): return sum(w*(x/12.92 if x <= .03928 else ((x+.055)/1.055)**2.4) for w, x in zip((.2126,.7152,.0722), (int(h[i:i+2],16)/255 for i in (1,3,5))))
    a, b = sorted((lum(a), lum(b)), reverse=True); return (a+.05)/(b+.05)
def logo(t):
    """mailcow's logo in the colours of the theme (app/logo.php): the main colour on pages, the bright one of dark mode where that would not show.
    The preview page (app/preview.php) has one picture without a class."""
    l, d = t['light'], t['dark']
    url = lambda kind, main, on, muted: f"content: url(/themer/logo?{kind}-{main[1:]}-{on[1:]}-{muted[1:]});".lower()
    page = url('light', *((l['accent'], l['on_accent']) if contrast(l['accent'], l['surface']) >= 3 else (l['accent_ink'], '#ffffff')), l['muted'])
    bar = url('light', *((l['accent'], l['on_accent']) if contrast(l['accent'], l['nav']) >= 3 else (d['accent'], d['on_accent'])), l['nav_ink'])
    dark = url('dark', d['accent'], d['on_accent'], d['muted'])
    return f"\n/* logo */\n.main-logo, .mailcow-logo img:not([class]) {{ {page} }}\n.navbar .main-logo {{ {bar} }}\n.main-logo-dark {{ {dark} }}\n", f"\n.mailcow-logo img:not([class]) {{ {dark} }}\n"
def colours(t):
    """The same colours under plain names, for pages of other programs (app/colours.php)."""
    same = {'bg':'bg','surface':'surface','soft':'soft','picked':'soft_2','line':'line','field':'field','track':'track','text':'ink','muted':'muted','accent':'accent','mark':'check','link':'link','accent-ink':'accent_ink','on-accent':'on_accent',
      'good':'good','good-soft':'good_soft','warn':'warn','warn-soft':'warn_soft','bad':'bad','bad-soft':'bad_soft','nav':'nav','nav-text':'nav_ink_on','nav-muted':'nav_ink','nav-hover':'nav_hover','nav-line':'nav_line','shadow':'shadow'}
    l, d = t['light'], t['dark']
    v = lambda m, more: ';'.join(f'--theme-{k}:{x}' for k, x in ({k: m[x] for k, x in same.items()} | more | {'bright': d['accent'], 'on-bright': d['on_accent']}).items())
    light = v(l, {'segment': l['surface'], 'bar': l['ink'], 'bar-text': '#fff', 'radius': t['rl']}); dark = v(d, {'segment': d['field'], 'bar': d['soft_2'], 'bar-text': d['ink']})
    return f':root{{{light}}}\n@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{{dark}}}}}\n:root[data-theme="dark"]{{{dark}}}\n'
def main(out):
    out = pathlib.Path(out); new = out.with_name(out.name + '.new'); shutil.rmtree(new, ignore_errors=True); new.mkdir(parents=True)
    shutil.copytree(here/'fonts', new/'fonts'); cat = {'backgrounds': BACKGROUNDS, 'kinds': KINDS, 'themes': {}}
    for n, t in T.items():
        bgs = ['own'] + ([b for b in BACKGROUNDS if b in scenes.ALL or b in MORE and n in MORE[b][2]] if n in scenes.C else [])
        for bg in bgs: write(new/(n if bg == 'own' else f'{n}-{bg}'), n, t, bg)
        (new/n/'colours.css').write_text(colours(t))
        l, d = t['light'], t['dark']
        cat['themes'][n] = {'name': t['title'], 'about': t['desc'], 'moves': n in ANIMATED, 'backgrounds': bgs, 'light': [l['nav'], l['bg'], l['accent'], l['surface']], 'dark': [d['nav'], d['bg'], d['accent'], d['surface']]}
    (new/'catalog.json').write_text(json.dumps(cat, indent=1) + '\n')
    old = out.with_name(out.name + '.old'); shutil.rmtree(old, ignore_errors=True)
    if out.exists(): out.rename(old)
    new.rename(out); shutil.rmtree(old, ignore_errors=True)
    print(f"{sum(len(c['backgrounds']) for c in cat['themes'].values())} looks from {len(T)} themes")
if __name__ == '__main__':
    sys.dont_write_bytecode = True; main(sys.argv[1])
