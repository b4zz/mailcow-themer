#!/usr/bin/env python3
"""The webmail (SOGo) in the colours of the theme.

  sogo.py FOLDER OUT      FOLDER: SOGo's css folder, with theme-default.css and styles.css

Takes every rule of SOGo's own stylesheets that sets a colour and writes it again with the variables of colours.css. The
layout is not touched. app/sogo.php sends the result after SOGo's own colours, and only while a theme is on."""
import pathlib, re, sys

COLOUR = re.compile(r'rgba?\([^)]*\)|#[0-9a-fA-F]{3,8}\b|\b(?:white|black)\b')
# What somebody chose (calendar colours, labels) or what is a signal by itself keeps its colour.
KEEP = re.compile(r'sg-event|folder\d|bg-folder|contrast|sg-color|sg-category|^mark$|sg-hotkey|dropzone|sg-icon-star|high-contrast|ng-animate')
v = lambda name: f'var(--theme-{name})'
def mix(name, a): return v(name) if a >= .85 else f'color-mix(in srgb,{v(name)} {round(a*100)}%,transparent)'

def number(c):
    c = {'white': '#fff', 'black': '#000'}.get(c, c)
    if c[0] == '#':
        h = c[1:]; h = ''.join(x*2 for x in h) if len(h) < 6 else h
        return tuple(int(h[i:i+2], 16) for i in (0, 2, 4)), (int(h[6:8], 16)/255 if len(h) == 8 else 1)
    n = [float(x) for x in re.findall(r'[\d.]+', c)]
    return tuple(int(x) for x in n[:3]), (n[3] if len(n) > 3 else 1)

PRIMARY = {(77,128,128), (99,153,151), (0,176,192), (178,214,211), (161,204,200), (142,191,187), (86,176,76), (136,199,129), (0,200,83), (77,161,67), (125,179,176), (56,142,60), (54,125,46), (34,94,27), (102,184,106)}
TINT = {(225,245,243), (203,229,200)}
WARN = {(221,44,0), (255,87,34), (244,81,30), (216,67,21), (255,138,101), (255,158,128), (224,0,50), (244,67,54), (230,74,25)}
CREAM = {(230,216,186), (237,229,202), (247,241,220)}

def colour(sel, prop, c, bar, filled):
    """bar: part of a top bar. filled: the same rule also sets a strong background."""
    rgb, a = number(c)
    kind = 'line' if prop.startswith(('border', 'outline')) else 'back' if prop.startswith('background') else 'text'
    if a == 0: return None
    if rgb in PRIMARY:
        if kind == 'back': return mix('nav' if bar else 'accent', a)
        return mix('mark' if kind == 'line' else 'nav-text' if bar else 'accent-ink', a)
    if rgb in TINT: return v('nav-muted' if kind == 'text' else 'picked')
    if rgb in WARN: return mix('bad', a)
    if rgb == (255,204,188): return v('bad-soft')
    if rgb in CREAM: return v('line' if kind == 'line' else 'soft')
    if rgb == (253,230,171): return v('warn-soft')
    r, g, b = rgb
    if max(rgb) - min(rgb) > 8: return None
    if kind == 'line':
        if bar: return mix('nav-text', max(a, .3) if r > 200 else .3)
        return v('surface') if r == 255 and a == 1 else v('field') if 100 < r < 200 else v('line') if a < .3 or r > 200 else v('field')
    if kind == 'back':
        if a < 1: return mix('nav-text' if bar and r > 200 else 'text', a * (1 if r in (0, 255) else .6))
        if r < 120: return v('bar')
        if r < 200: return v('field')
        if 'chip' in sel: return v('track')
        return v('surface') if r >= 250 else v('soft') if r >= 245 else v('bg')
    if r >= 224:
        on = 'surface' if 'warn' in sel or filled == 'bad' else 'nav-text' if bar else 'bar-text' if filled == 'bar' else 'on-accent'
        return v('nav-muted') if on == 'nav-text' and .6 < a < .85 else mix(on, a)
    if filled == 'bad' or ('warn' in sel and filled): return mix('surface', a)
    if a < 1: return v('text') if a > .8 else v('muted') if a > .5 else mix('muted', .7)
    return v('text') if r < 80 else v('muted')

def rules(css):
    """(at-rule or '', selector, body) of every rule."""
    i = 0
    while (j := css.find('{', i)) >= 0:
        sel = css[i:j].strip().lstrip('}').strip(); d = 1; k = j + 1
        while d: d += {'{': 1, '}': -1}.get(css[k], 0); k += 1
        body = css[j+1:k-1]
        if not sel.startswith('@'): yield '', sel, body
        elif sel.startswith('@media') and 'print' not in sel: yield from ((sel, s, b) for _, s, b in rules(body))
        i = k

def first(sel):
    """The selector, stronger by one: styles.css is loaded after these rules and would win otherwise."""
    return ','.join(x if x.startswith(('html', ':root')) else ':root ' + x for x in (y.strip() for y in re.split(r',(?![^(]*\))', sel)) if x)

def convert(css, later=False):
    out = []
    for at, sel, body in rules(re.sub(r'/\*.*?\*/', '', css, flags=re.S)):
        if KEEP.search(sel) or 'high-contrast' in at: continue
        bar = 'md-toolbar' in sel and 'md-menu-toolbar' not in sel.replace(':not(.md-menu-toolbar)', '')
        parts = [p.split(':', 1) for p in body.split(';') if ':' in p]
        back = [number(m) for p, x in parts if p.strip().startswith('background') for m in COLOUR.findall(x)]
        filled = next((('bad' if rgb in WARN else 'bar' if max(rgb) < 120 else 'yes') for rgb, a in back if a > .4 and (rgb in PRIMARY | WARN or max(rgb) < 120)), '')
        new = []
        for p, x in parts:
            p = p.strip(); x = x.strip()
            if p in ('box-shadow', '-webkit-box-shadow', 'text-shadow', 'background-image') or p.startswith('-') or 'url(' in x: continue
            if not COLOUR.search(x): continue
            done = COLOUR.sub(lambda m: colour(sel, p, m[0], bar, filled) or m[0], x)
            if done != x: new.append(f'{p}:{done}')
        if new: sel = re.sub(r'\s+', ' ', sel); out.append((at, first(sel) if later else sel, ';'.join(new)))
    text = ''; now = ''
    for at, sel, body in out:
        if at != now: text += ('}' if now else '') + (at + '{' if at else ''); now = at
        text += f'{sel}{{{body}}}'
    return text + ('}' if now else '')

# What SOGo writes while it runs, and the few places that need a decision of their own.
def own():
    s = ''
    for n in ('', '.md-primary', '.md-accent'):
        for h in ('', '.md-hue-1', '.md-hue-2', '.md-hue-3'):
            q = f'html .md-default-theme{n}{h}'
            s += f'{q}.md-fg{{color:{v("accent-ink")}}}{q}.md-bg{{background-color:{v("accent")};color:{v("on-accent")}!important}}{q}.md-bdr{{border-color:{v("mark")}}}'
    # The chosen row in a list: its text has colours of its own, so the ground stays light (or dark).
    for q in ('html .md-default-theme.md-bg:not(.md-primary):not(.md-accent):not(.md-warn):not(.md-background)', 'html .md-default-theme.md-accent.md-hue-2.md-bg'):
        s += f'{q}{{background-color:{v("picked")};color:{v("text")}!important}}'
    s += f'html .md-default-theme.md-warn.md-fg{{color:{v("bad")}}}html .md-default-theme.md-warn.md-bg{{background-color:{v("bad")};color:{v("surface")}!important}}'
    for h, b in (('', 'bg'), ('.md-hue-1', 'surface'), ('.md-hue-2', 'soft'), ('.md-hue-3', 'bg')):
        s += f'html .md-default-theme.md-background{h}.md-bg{{background-color:{v(b)};color:{v("text")}!important}}html .md-default-theme.md-background{h}.md-fg{{color:{v("text")}}}'
    return s

if __name__ == '__main__':
    src, out = map(pathlib.Path, sys.argv[1:3])
    css = '/* mailcow-themer: SOGo in the colours of the theme */\n' + convert((src/'theme-default.css').read_text()) + '\n' + convert((src/'styles.css').read_text(), True) + '\n' + own() + '\n' + (pathlib.Path(__file__).parent/'sogo-own.css').read_text()
    assert css.count('{') == css.count('}'), 'unbalanced stylesheet'
    out.write_text(css); print(f'webmail: {len(css)//1024} KB')
