# name -> (title, description, font css, light tokens, dark tokens, extra css, extra dark css)
POP = ''.join("@font-face { font-family: Poppins; font-weight: %s; font-display: swap; src: url('/css/themes/fold/poppins-v24-latin_latin-ext-%s.woff2') format('woff2'); }\n" % x for x in ((400,'regular'),(500,'500'),(600,'600')))
FOLD_SVG = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1600 1000' preserveAspectRatio='none'%3E"
 "%3Cpath d='M0 0L0 1000L700 520Z' fill='%23fff' fill-opacity='.07'/%3E%3Cpath d='M1600 0L1600 1000L900 520Z' fill='%23000' fill-opacity='.10'/%3E"
 "%3Cpath d='M0 1000L800 450L1600 1000Z' fill='%23000' fill-opacity='.14'/%3E%3Cpath d='M0 0L1600 0L800 600Z' fill='%23fff' fill-opacity='.10'/%3E%3C/svg%3E")
T = {}
T['fold'] = dict(title='Fold', desc='Clear blue, with an envelope fold behind the sign-in', font=POP, size='10pt', wh=600, wb=500,
 fam="Poppins, system-ui, sans-serif", r='10px', rs='8px', rl='14px', pill='99px',
 light=dict(bg='#f4f6fb', surface='#ffffff', input='#ffffff', soft='#f1f4fa', soft_2='#e3ebfd', line='#e1e6f0', field='#c3ccdc', track='#e4e9f3',
  ink='#141b2d', muted='#58627a', accent='#1e4fd0', check='#1e4fd0', accent_2='#1a40ad', accent_ink='#1e40af', on_accent='#ffffff', link='#1e4fd0', link_hover='#16348c', focus='rgba(59,130,246,.35)',
  good='#13703c', good_soft='#dff3e6', bad='#b3261e', bad_soft='#fbe5e3', warn='#8a5200', warn_soft='#fcefd6',
  nav='#ffffff', nav_ink='#46506a', nav_ink_on='#141b2d', nav_hover='#f1f4fa', nav_line='#e1e6f0', shadow='0 1px 2px rgba(20,27,45,.05)', pop='0 12px 36px rgba(20,27,45,.16)'),
 dark=dict(bg='#0d1220', surface='#151c2e', input='#101727', soft='#1c2540', soft_2='#1f3161', line='#263150', field='#3b4869', track='#263150',
  ink='#e9edf7', muted='#a2adc6', accent='#7aa5ff', check='#3b6fe0', accent_2='#9bbcff', accent_ink='#b3ccff', on_accent='#0b1a3d', link='#8fb4ff', link_hover='#b3ccff', focus='rgba(122,165,255,.4)',
  good='#7ad79d', good_soft='#16382a', bad='#ff9d94', bad_soft='#432024', warn='#f0b866', warn_soft='#3b2c14',
  nav='#151c2e', nav_ink='#b7c1d8', nav_ink_on='#ffffff', nav_hover='#1c2540', nav_line='#263150', shadow='none', pop='0 12px 36px rgba(0,0,0,.5)'),
 extra="""
/* the sign-in page sits on the logo's fold */
body:has(.login-card) { background: url("%s") center / 100%% 100%% no-repeat fixed, linear-gradient(135deg, #1e40af, #3b82f6) fixed; }
body:has(.login-card) .container > .row > div > p, body:has(.login-card) .container > .row > div > p a { color: #fff !important; }
.login-card { border: 0 !important; box-shadow: 0 24px 70px rgba(8,20,60,.35); }
/* current tab is a filled pill */
.nav-tabs { border-bottom: 0 !important; }
.nav-tabs .nav-link, .nav-tabs .nav-link.active, .nav-tabs .nav-link:not(.disabled).active { border-radius: 99px; box-shadow: none; }
.nav-tabs .nav-link.nav-link { padding-left: 1rem; padding-right: 1rem; }
.nav-tabs .nav-link:not(.disabled):hover, .nav-tabs .nav-link:not(.disabled):focus { background-color: var(--t-soft-2); }
.nav-tabs .nav-link.active, .nav-tabs .nav-link:not(.disabled).active { color: var(--t-on-accent) !important; background-color: var(--t-accent); }
""" % FOLD_SVG,
 xdark="""
body:has(.login-card) { background: url("%s") center / 100%% 100%% no-repeat fixed, linear-gradient(135deg, #0b1636, #1c3a8f) fixed; }
""" % FOLD_SVG)
T['fern'] = dict(title='Fern', desc='Calm green with thin outlines', font='', size='10.5pt', wh=700, wb=400,
 fam="'Noto Sans', system-ui, sans-serif", r='12px', rs='9px', rl='14px', pill='7px',
 light=dict(bg='#f3f5f3', surface='#ffffff', input='#ffffff', soft='#f3f5f3', soft_2='#dff1ea', line='#dfe5e1', field='#b9c6bf', track='#e3e9e5',
  ink='#17211d', muted='#4d5b55', accent='#0b6b57', check='#0b6b57', accent_2='#07493b', accent_ink='#07493b', on_accent='#ffffff', link='#0b6b57', link_hover='#07493b', focus='rgba(124,196,178,.6)',
  good='#0b6b57', good_soft='#dff1ea', bad='#a3271d', bad_soft='#fae6e3', warn='#9a3f00', warn_soft='#fdefe2',
  nav='#ffffff', nav_ink='#4d5b55', nav_ink_on='#07493b', nav_hover='transparent', nav_line='#dfe5e1', shadow='none', pop='0 8px 28px rgba(0,0,0,.16)'),
 dark=dict(bg='#111614', surface='#1a211e', input='#141a18', soft='#232c28', soft_2='#173a30', line='#2f3a35', field='#4c5b54', track='#2f3a35',
  ink='#e8eeeb', muted='#a5b3ac', accent='#5fc7ac', check='#1b846b', accent_2='#8fe0c8', accent_ink='#8fe0c8', on_accent='#06231b', link='#5fc7ac', link_hover='#8fe0c8', focus='rgba(95,199,172,.45)',
  good='#8fe0c8', good_soft='#173a30', bad='#ff9a8f', bad_soft='#3f211e', warn='#f0a56b', warn_soft='#3a2816',
  nav='#1a211e', nav_ink='#a5b3ac', nav_ink_on='#8fe0c8', nav_hover='transparent', nav_line='#2f3a35', shadow='none', pop='0 8px 28px rgba(0,0,0,.5)'),
 extra="""
.navbar-light .navbar-nav a.nav-link:hover { text-decoration: underline; text-underline-offset: 6px; text-decoration-thickness: 2px; }
""", xdark="")
T['slate'] = dict(title='Slate', desc='Dark top bar, system font and tighter tables, for managing many mailboxes; pale grey by day, near black by night', font='', size='10.5pt', wh=600, wb=500,
 fam="system-ui, -apple-system, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif", r='6px', rs='5px', rl='8px', pill='4px',
 light=dict(bg='#eceef1', surface='#ffffff', input='#ffffff', soft='#f3f4f6', soft_2='#e4e7ec', line='#d9dde3', field='#b8bec8', track='#dfe2e8',
  ink='#15181d', muted='#555d69', accent='#22272f', check='#22272f', accent_2='#3a424e', accent_ink='#15181d', on_accent='#ffffff', link='#1c5cab', link_hover='#123f78', focus='rgba(42,120,214,.4)',
  good='#1a6e3e', good_soft='#dff1e5', bad='#b3261e', bad_soft='#fae4e2', warn='#875200', warn_soft='#faedd2',
  nav='#1b1f26', nav_ink='#c3c9d3', nav_ink_on='#ffffff', nav_hover='#2d333d', nav_line='#1b1f26', shadow='none', pop='0 8px 24px rgba(0,0,0,.2)'),
 dark=dict(bg='#111316', surface='#1a1d22', input='#131519', soft='#23272e', soft_2='#30363f', line='#2c3139', field='#454c57', track='#30363f',
  ink='#eceef1', muted='#a3abb7', accent='#dfe3ea', check='#3d7bd0', accent_2='#ffffff', accent_ink='#ffffff', on_accent='#15181d', link='#86b6ef', link_hover='#b0d0f6', focus='rgba(134,182,239,.45)',
  good='#7fd3a0', good_soft='#19352a', bad='#ff9c93', bad_soft='#402023', warn='#ecb765', warn_soft='#382b15',
  nav='#0a0b0d', nav_ink='#b3bac5', nav_ink_on='#ffffff', nav_hover='#23272e', nav_line='#2c3139', shadow='none', pop='0 8px 24px rgba(0,0,0,.6)'),
 extra="""
/* compact */
.table > :not(caption) > * > * { padding: .4rem .5rem; }
.card-header, .card-header:first-child { padding: .7rem 1rem; }
.card-body { padding: 1rem; }
@media (min-width: 992px) { .navbar > .container-fluid { min-height: 52px; } .navbar-nav .nav-link { height: 34px; } }
.navbar .main-logo, .navbar .main-logo-dark { padding: 3px; }
.login-card { box-shadow: 0 16px 44px rgba(21,24,29,.18); }
""", xdark="")

# ---- five more, built from fewer colours ----
KEYS = 'bg surface input soft soft_2 line field ink muted accent accent_2 accent_ink on_accent check link link_hover nav nav_ink nav_ink_on nav_hover nav_line'.split()
def mk(base, colours, **more):
    d = dict(T['fold'][base]); d.update(zip(KEYS, colours.split())); d['track'] = d['line']; d['focus'] = d['check'] + '66'; d.update(more); return d
face = lambda t, fam, w, f: "@font-face { font-family: %s; font-weight: %s; font-display: swap; src: url('/css/themes/%s/%s') format('woff2'); }\n" % (fam, w, t, f)
SLAB = lambda t: face(t, "'Roboto Slab'", 400, 'roboto-slab-v36-cyrillic_greek_latin-regular.woff2') + face(t, "'Roboto Slab'", '500 700', 'roboto-slab-v36-cyrillic_greek_latin-500.woff2')
STRIPE = 'repeating-linear-gradient(-45deg, #c8323a 0 14px, #ffffff 14px 28px, #24509e 28px 42px, #ffffff 42px 56px)'
GROUND = lambda g, text='#fff': "body:has(.login-card) { background: %s fixed; }\nbody:has(.login-card) .container > .row > div > p, body:has(.login-card) .container > .row > div > p a { color: %s !important; }\n" % (g, text)
T['slate']['extra'] += GROUND('linear-gradient(160deg, #eef1f5, #cfd6df 60%, #b9c2ce)', '#3a424e'); T['slate']['xdark'] = GROUND('#0a0b0d', '#c3c9d3')
T['airmail'] = dict(title='Airmail', desc='Letter paper, ink blue and the red and blue edge of an airmail envelope', font=SLAB('airmail'), size='10.5pt', wh=500, wb=400,
 fam="'Noto Sans', system-ui, sans-serif", r='4px', rs='3px', rl='4px', pill='3px',
 light=mk('light', '#f4f1e9 #fffdf8 #ffffff #f3eee2 #dde7f6 #e2dbcb #c4bba6 #1c2740 #5d6275 #24509e #1b3e7c #1b3e7c #ffffff #24509e #24509e #1b3e7c #fffdf8 #47506a #1b3e7c #f3eee2 #e2dbcb'),
 dark=mk('dark', '#131722 #1b2130 #151a26 #232b3d #263b63 #2f384c #47526b #f1ece0 #aeb1bd #8fb3ee #b3cdf7 #bcd3f8 #0f1d38 #3d69b8 #8fb3ee #bcd3f8 #1b2130 #bfc3ce #ffffff #232b3d #2f384c'),
 extra="""
h1, h2, h3, h4, h5, h6, legend, .modal-title, .card-header, .card-header:first-child { font-family: 'Roboto Slab', Georgia, serif; }
.card-header .btn { font-family: var(--mc-font-family); }
.navbar.bg-light { border-bottom: 0; padding-bottom: 5px !important; background-image: %s !important; background-size: 100%% 5px !important; background-position: 0 100%% !important; background-repeat: no-repeat !important; }
.card.login-card { border: 11px solid transparent !important; border-radius: 8px; background: linear-gradient(var(--t-surface), var(--t-surface)) padding-box, %s border-box; }
""" % (STRIPE, STRIPE) + GROUND('linear-gradient(#1d4f91, #3f7fc4)'), xdark=GROUND('linear-gradient(#0b1830, #1d3a68)'))
def hide(spot, page, bar):
    """A cow's hide, faint, behind the pages and in the top bar. The sign-in page has the real one, see drift.py."""
    draw = lambda w, h, d, k: f"url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}'%3E%3Cpath fill='%23{spot}' fill-opacity='{k}' d='{d}'/%3E%3C/svg%3E\")"
    big = 'M90 60c70-50 170-20 180 50s-60 80-90 130-120 30-140-30 0-110 50-150zM560 40c90-30 190 30 170 110s-110 50-160 80-120-20-110-90 40-80 100-100zM330 330c60-40 140-10 150 60s-40 130-110 130-120-50-110-110 30-50 70-80zM690 390c60-20 130 20 130 90s-60 120-120 110-90-60-80-120 20-60 70-80zM60 460c50-20 110 10 110 70s-50 90-100 80-80-50-70-90 20-45 60-60zM420 180c20-14 50-4 48 20s-26 34-46 28-24-34-2-48zM230 610c24-10 48 6 44 28s-34 30-50 16-14-36 6-44z'
    low = 'M30 -12c40-16 92-8 98 18s-36 30-58 40-54-6-58-24 0-28 18-34zM210 34c26-14 66-8 74 14s-14 34-44 34-62-6-58-24 12-16 28-24zM340 -14c36-10 84 0 84 20s-34 22-54 32-48 0-50-18 2-28 20-34zM500 30c18-8 42 0 42 16s-20 24-38 20-26-26-4-36zM610 -10c30-10 78-4 80 18s-30 28-52 26-52-8-50-24 6-14 22-20zM735 40c24-10 56 0 56 18s-26 26-50 22-34-30-6-40z'
    return f"body:not(:has(.login-card)) {{ background: {draw(900, 700, big, page)} center / 900px 700px fixed; background-color: var(--t-bg); }}\n.navbar.bg-light {{ background-image: {draw(840, 80, low, bar)}; background-size: 840px 80px; }}\n"
T['moo'] = dict(title='Moo', desc='The hide of a cow: white with brown spots by day, dark with muted earthy spots by night', font='', size='10.5pt', wh=700, wb=400,
 fam="'Noto Sans', system-ui, sans-serif", r='14px', rs='10px', rl='20px', pill='99px',
 light=mk('light', '#faf6f0 #ffffff #ffffff #f6efe7 #f0ddca #eadfd2 #cdbba8 #2a1a10 #665242 #7a4526 #5f341b #5f341b #ffffff #7a4526 #7a4526 #5f341b #ffffff #5a4637 #2a1a10 #f0e2d4 #7a4526'),
 dark=mk('dark', '#16110e #211a16 #1a1411 #2d241e #4a3525 #3a2f27 #5a4a3e #f3ebe2 #b9a899 #e3b588 #f0cba6 #f2cda8 #2b1707 #a0673a #e3b588 #f2cda8 #1c1612 #cbbbad #ffffff #3a2e26 #5a4a3e'),
 extra=hide('8a5230', '.1', '.16'), xdark=hide('a08a76', '.1', '.16'))
# the holes along both edges of paper for a line printer
HOLES = ''.join(f'radial-gradient(circle at 22px 18px, #9db59a 6px, transparent 7px) {x} 0 / 44px 36px repeat-y fixed, linear-gradient(#f8fbf5, #f8fbf5) {x} 0 / 44px 100% no-repeat fixed, ' for x in ('0', '100%'))
T['terminal'] = dict(title='Terminal', desc='Monospace and square: green-striped printer paper by day, green on a black console by night', font='', size='10pt', wh=700, wb=400,
 fam="ui-monospace, 'SF Mono', Menlo, Consolas, 'DejaVu Sans Mono', monospace", r='0', rs='0', rl='0', pill='0',
 light=mk('light', '#eef2ec #fbfdfa #ffffff #e9efe6 #d3ead2 #cbd6c7 #9fb09a #10210f #4d5f4a #14611f #0c4515 #0c4515 #ffffff #14611f #14611f #0c4515 #fbfdfa #3f5a40 #0c4515 #e0eddd #14611f'),
 dark=mk('dark', '#050805 #0a100a #060a06 #101b10 #12351a #1c301c #34553a #c9f5c6 #86b586 #4be36a #8cf79c #8cf79c #031a08 #1f8a37 #63e87e #a6fbb2 #050805 #86d690 #d5ffd3 #101b10 #1c301c'),
 extra="""
.nav-tabs .nav-link.nav-link.active::before { content: "> "; white-space: pre; }
.card-header > span::before { content: "$ "; color: var(--t-link); }
.table > :not(caption) > * > * { padding: .5rem .5rem; }
.card.login-card { border: 1px solid var(--t-link) !important; }
.card.login-card { box-shadow: 0 14px 36px rgba(16,33,15,.2); }
""" + GROUND(HOLES + 'repeating-linear-gradient(#f8fbf5 0 36px, #d9ebd5 36px 72px)', '#10210f'),
 xdark=GROUND('repeating-linear-gradient(transparent 0 2px, rgba(0,0,0,.35) 2px 4px), radial-gradient(circle at 50% 45%, #0f3a1a, #030603 70%)'))
T['aurora'] = dict(title='Aurora', desc='Violet and mint: a pastel dawn by day, northern lights over a dark sky by night', font=POP.replace('/fold/', '/aurora/'), size='10pt', wh=600, wb=500,
 fam="Poppins, system-ui, sans-serif", r='14px', rs='10px', rl='18px', pill='99px',
 light=mk('light', '#f3f2fa #ffffff #ffffff #f2f0fb #e4defc #e2dff0 #c4bfdc #1b1735 #5f5a7d #5b3fd1 #4830ae #4028a3 #ffffff #5b3fd1 #5b3fd1 #4028a3 #ffffff #514b70 #1b1735 #f2f0fb #e2dff0'),
 dark=mk('dark', '#0b0d1f #141731 #0f1227 #1d2142 #2f2a68 #292d55 #434879 #ebeafc #a8a8cf #6fe3c1 #9df2d9 #a4f3dc #05261d #6d54e0 #8fe9cf #b6f6e4 #141731 #bab9dd #ffffff #1d2142 #292d55'),
 extra="""
.navbar.bg-light { border-bottom: 2px solid transparent; border-image: linear-gradient(90deg, #6fe3c1, #5b8dee, #a06bff) 1; }
.btn-primary, .btn-primary:hover, .btn-success, .btn-success:not(.disabled):hover { border-color: transparent !important; }
""" + GROUND('#ece8fb', '#1b1735'), xdark=GROUND('#0a0d24'))
T['coral'] = dict(title='Coral', desc='Soft and round: light peach and coral by day, plum with a warm glow by night', font='', size='10.5pt', wh=700, wb=500,
 fam="ui-rounded, 'SF Pro Rounded', 'Noto Sans', system-ui, sans-serif", r='16px', rs='12px', rl='22px', pill='99px',
 light=mk('light', '#fbf4f2 #ffffff #ffffff #faf0ed #fde0d8 #f0dfda #d9bfb8 #33161f #755862 #c23b3f #9e2b33 #8c2430 #ffffff #c23b3f #b0333a #8c2430 #ffffff #6b4b56 #33161f #faf0ed #f0dfda'),
 dark=mk('dark', '#1a0f15 #26171f #1e1219 #331f29 #54262f #42293a #64445a #fbeae6 #c9a8ae #ff9d8a #ffbbad #ffbfb2 #3a0d12 #c44a4d #ffac9b #ffcabf #26171f #d6b8bd #ffffff #331f29 #42293a'),
 extra=GROUND('#ffe6dc', '#33161f'), xdark=GROUND('#2a0f24'))

# ---- winter, see winter.py for the scenes ----
import winter
# A dict of ours, no database.
# nosemgrep: python.django.security.audit.query-set-extra.avoid-query-set-extra
def snowy(n, t): t['extra'] += winter.extra(t['light']['bg'], t['light']['accent'], .09); t['xdark'] += winter.extra(t['dark']['bg'], '#ffffff', .05); T[n] = t
snowy('snowday', dict(title='Snow Day', desc='Snowy hills, a cottage and a snowman, sunny by day and moonlit by night', font=POP.replace('/fold/', '/snowday/'), size='10pt', wh=600, wb=500, fam="Poppins, system-ui, sans-serif", r='14px', rs='10px', rl='18px', pill='99px',
 light=mk('light', '#eef4fb #ffffff #ffffff #edf4fb #d3e5f7 #d5e2ef #adc3d9 #14263d #516680 #1f62a8 #174d86 #174b82 #ffffff #1f62a8 #1f62a8 #174b82 #1d4f87 #d5e6f7 #ffffff #2b629e #1d4f87'),
 dark=mk('dark', '#0c1526 #15213a #101a2e #1d2c4a #24457a #273858 #45597e #e8f0fb #a3b5d0 #a5cdf6 #c6e0fb #c2defa #0b1f38 #3a72b8 #a5cdf6 #c6e0fb #15213a #b7c7df #ffffff #1d2c4a #273858'), extra='', xdark=''))
snowy('frost', dict(title='Frost', desc='Frozen lake under sharp peaks, with northern lights and a crescent moon at night', font='', size='10pt', wh=650, wb=500, fam=T['slate']['fam'], r='6px', rs='5px', rl='10px', pill='6px',
 light=mk('light', '#edf6f8 #ffffff #ffffff #eaf5f7 #cdeaf0 #cfe2e7 #a3c1c9 #0f2a31 #4a676f #0d6777 #09505d #094f5c #ffffff #0d6777 #0c6271 #094f5c #0c4854 #c8e6ec #ffffff #155c6a #0c4854'),
 dark=mk('dark', '#08141b #10222c #0b1a22 #183039 #1a4a52 #213c47 #3d5e6a #e4f5f6 #9dbcc3 #83e6d5 #aef3e7 #aef3e7 #05261f #17806f #83e6d5 #aef3e7 #10222c #b3cdd3 #ffffff #183039 #213c47'), extra='', xdark=''))
snowy('winterpost', dict(title='Winter Post', desc='A snowy village with a red letterbox, letters among the snowflakes and lamplight at night', font=SLAB('winterpost'), size='10.5pt', wh=500, wb=400, fam="'Noto Sans', system-ui, sans-serif", r='10px', rs='8px', rl='14px', pill='99px',
 light=mk('light', '#f6f4f3 #ffffff #ffffff #f6f1ef #fbdcd9 #e6dedb #c9bbb7 #2a1c20 #6a585c #b3262e #8f1c23 #8a1b22 #ffffff #b3262e #ab242c #8a1b22 #a3222a #fbe0dd #ffffff #b83a41 #a3222a'),
 dark=mk('dark', '#111428 #1b2039 #15192e #262c4a #4a3d2a #2f3658 #505980 #f3efe6 #b4b5c9 #ffd07a #ffdf a6 #ffdf9f #2b1a00 #a8701a #ffd07a #ffe0a3 #1b2039 #c3c5d8 #ffffff #262c4a #2f3658'.replace('#ffdf a6','#ffdfa6')),
 extra="\nh1, h2, h3, h4, h5, h6, legend, .modal-title, .card-header, .card-header:first-child { font-family: 'Roboto Slab', Georgia, serif; }\n.card-header .btn { font-family: var(--mc-font-family); }\n", xdark=''))

# ---- New Year, see newyear.py ----
SANS = "'Noto Sans', system-ui, sans-serif"
T['midnight'] = dict(title='Midnight', desc="New Year's Eve in midnight blue and gold, with letters bursting into fireworks over the city", font=SLAB('midnight'), size='10.5pt', wh=500, wb=400, fam=SANS, r='8px', rs='6px', rl='12px', pill='99px',
 light=mk('light', '#f5f4f0 #ffffff #ffffff #f4f2ea #f3e6bf #e4e0d3 #c4bda7 #141a33 #5a5d70 #1d2a5e #141d45 #141d45 #ffffff #1d2a5e #27387c #141d45 #111838 #c9cde0 #ffd978 #222b54 #d9b24a'),
 dark=mk('dark', '#0a0e20 #131936 #0e132a #1c2447 #4a3c17 #283158 #47517c #f4efdf #adb1c9 #f0c75e #ffdc85 #ffe09a #241900 #96700f #f0c75e #ffe09a #0a0e20 #bcc1d8 #ffd978 #1c2447 #b48f33'),
 extra="\nh1, h2, h3, h4, h5, h6, legend, .modal-title, .card-header, .card-header:first-child { font-family: 'Roboto Slab', Georgia, serif; }\n.card-header .btn { font-family: var(--mc-font-family); }\n", xdark='')
T['confetti'] = dict(title='Confetti', desc='A New Year party: champagne by day, plum by night, with streamers, confetti and letters', font='', size='10.5pt', wh=700, wb=500, fam=T['coral']['fam'], r='16px', rs='12px', rl='22px', pill='99px',
 light=mk('light', '#faf6ee #ffffff #ffffff #f8f3e9 #fbdfe9 #eae2d2 #cdc1aa #2c1c33 #6b5a70 #a82464 #861a4e #80184a #ffffff #a82464 #a02260 #80184a #ffffff #62506a #2c1c33 #f8f3e9 #e9c46a'),
 dark=mk('dark', '#160f20 #221830 #1a1226 #2d2140 #55244a #3a2c50 #5b4a78 #f7edf8 #beaac8 #ff9cc6 #ffbcd9 #ffc2dc #3d0a25 #b73a78 #ffa6cc #ffc6df #221830 #cbb9d4 #ffffff #2d2140 #6a4a2e'), extra='', xdark='')
# ---- summer, see summer.py ----
T['meadow'] = dict(title='Meadow', desc='A cow with a mailbag hops through a sunny meadow, and over the moon at night', font='', size='10.5pt', wh=700, wb=500, fam=SANS, r='12px', rs='9px', rl='16px', pill='99px',
 light=mk('light', '#f3f7ec #ffffff #ffffff #eff5e6 #d9ecc4 #dbe5cd #b2c29c #1b2a14 #54634a #35701f #275616 #245014 #ffffff #35701f #35701f #245014 #ffffff #4d5f42 #1b2a14 #eff5e6 #f2c832'),
 dark=mk('dark', '#0d1522 #162132 #111a29 #1f2d42 #2c4a2f #293950 #465a76 #eaf2e6 #a6b6bd #a8dc7c #c2ec9d #c6eea4 #12270a #4a8a2a #a8dc7c #c6eea4 #162132 #b7c5cf #ffffff #1f2d42 #293950'), extra='', xdark='')
T['reef'] = dict(title='Reef', desc='Fish carry letters through a sunlit reef, and glowing jellyfish by night', font='', size='10.5pt', wh=700, wb=500, fam=T['coral']['fam'], r='16px', rs='12px', rl='20px', pill='99px',
 light=mk('light', '#eef8f8 #ffffff #ffffff #e9f5f5 #c9ebeb #d1e4e4 #a2c1c2 #10292e #4a656a #0c6f78 #08555d #08505a #ffffff #0c6f78 #0b6a73 #08505a #ffffff #46636a #10292e #e9f5f5 #ff9a7a'),
 dark=mk('dark', '#120c28 #1e163c #171031 #2a2050 #44306e #352a5e #584b8a #f0eafc #b3a8d2 #8fe3dc #b0f0ea #b4f1ec #06282a #23807f #8fe3dc #b4f1ec #1e163c #c2b8de #ffffff #2a2050 #352a5e'), extra='', xdark='')
T['coast'] = dict(title='Coast', desc='A mail plane over an airfield by the sea, with letters on parachutes and a lighthouse at night', font=POP.replace('/fold/', '/coast/'), size='10pt', wh=600, wb=500, fam="Poppins, system-ui, sans-serif", r='10px', rs='8px', rl='14px', pill='99px',
 light=mk('light', '#f0f7fc #ffffff #ffffff #ebf4fa #cfe6f6 #d5e3ed #a9c0d0 #12283a #4c6578 #14639c #0e4c79 #0d4873 #ffffff #14639c #14639c #0d4873 #ffffff #46607a #12283a #ebf4fa #f5b642'),
 dark=mk('dark', '#0b1322 #152036 #101829 #1e2c49 #4c3b1c #283856 #46587c #eef2fa #a9b6cd #ffcb6b #ffdc98 #ffdf9f #2a1b00 #a0701a #ffcb6b #ffdf9f #152036 #bac6da #ffffff #1e2c49 #283856'), extra='', xdark='')
