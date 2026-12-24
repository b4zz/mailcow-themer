#!/usr/bin/env python3
"""Moo, Aurora and Coral: the theme's own sign-in background, set in motion. CSS only."""
import cowhide
from scenes import S, SIX, svg
B, A, CB, CA, RB, RA = SIX
STILL = f"@media (prefers-reduced-motion: reduce) {{ {', '.join(SIX)} {{ animation-play-state: paused !important; }} }}\n"
HEAD = f"\n/* the background in motion */\n{', '.join(SIX)} {{ content: \"\"; position: fixed; max-width: none; z-index: -1; pointer-events: none; }}\n{S} {{ overflow-x: hidden; }}\n"
def moo(night):
    """The hide of a cow. Each patch is a layer of its own that drifts, turns and stretches slowly, so the hide never looks the same twice."""
    colour = '#4d3a2e' if night else '#8f5133'
    patch = lambda w, h, d: svg(w, h, f"<path fill='{colour}' d='{d}'/>")
    pic = ''.join(f"{l} {{ background: {patch(w, h, d)} 0 0 / 100% 100% no-repeat; }}\n" for l, (_, _, w, h, d) in zip(SIX, cowhide.PATCHES))
    if night: return f"{S} {{ background: #17110d; }}\n" + pic
    # --w: how wide a hide of 1600 x 1000 has to be to cover the screen
    o = HEAD + f":root {{ --w: max(100vw, 160vh); }}\n{S} {{ background: #fdfaf5; }}\n" + pic
    # text under the sign-in box lies on hide or patch, so it brings its own ground
    o += f"{S} .container > .row > div > p {{ width: fit-content; margin-inline: auto; padding: .15rem .8rem; color: var(--t-muted) !important; background: var(--t-surface); border-radius: var(--t-pill); }}\n{S} .container > .row > div > p a {{ color: var(--t-link) !important; }}\n"
    o += ".login-card { border: 0 !important; box-shadow: 0 18px 50px rgba(42,24,12,.32); }\n"
    part = lambda v: f"calc(var(--w) * {v / 1600:.4f})"
    for i, (l, (x, y, w, h, _)) in enumerate(zip(SIX, cowhide.PATCHES)):
        o += f"{l} {{ left: calc(50% + var(--w) * {(x - 800) / 1600:.4f}); top: calc(50% + var(--w) * {(y - 500) / 1600:.4f}); width: {part(w)}; height: {part(h)}; animation: d-roam-{i % 3} {(31, 26, 37, 29, 34, 23)[i]}s ease-in-out -{i * 5}s infinite alternate, d-stretch-{i % 2} {(19, 23, 17, 21, 25, 18)[i]}s ease-in-out -{i * 4}s infinite alternate; will-change: transform, scale; }}\n"
    M = [((-3, 2, -5), (2, -2, 3), (4, 3, 8)), ((3, 3, 6), (-3, 1, -2), (-2, -3, -8)), ((0, -3, -6), (4, 1, 2), (-3, 3, 7))]
    for i, m in enumerate(M): o += f"@keyframes d-roam-{i} {{ " + ' '.join(f"{j * 50}% {{ transform: translate({x}vmax, {y}vmax) rotate({r}deg); }}" for j, (x, y, r) in enumerate(m)) + " }\n"
    return o + "@keyframes d-stretch-0 { from { scale: .93 1.08; } to { scale: 1.12 .95; } }\n@keyframes d-stretch-1 { from { scale: 1.1 .94; } to { scale: .95 1.1; } }\n" + STILL
def glow(layers, ground):
    """Soft pools of light that wander, stretch and fade. Every layer is larger than the screen, so its edge never shows."""
    o = f"{S} {{ background: {ground} fixed; }}\n"
    for i,(l,g) in enumerate(zip(SIX, layers)): o += f"{l} {{ background: {g} no-repeat; }}\n"
    return o
def moves(n, frames):
    o = HEAD
    for i,(l,(sec,k)) in enumerate(zip(SIX, frames)):
        o += f"{l} {{ inset: -30%; animation: d-glow-{i} {sec}s ease-in-out -{i*2}s infinite alternate; will-change: transform, opacity; }}\n@keyframes d-glow-{i} {{ " + ' '.join(f"{round(j*100/(len(k)-1))}% {{ transform: translate({x}vw, {y}vh) rotate({r}deg) scale({sx}, {sy}); opacity: {op}; }}" for j,(x,y,r,sx,sy,op) in enumerate(k)) + " }\n"
    return o
E_ = lambda w,h,x,y,c: f"radial-gradient(ellipse {w}% {h}% at {x}% {y}%, {c}, transparent)"
FR = {'aurora': [(9, ((-12,-4,-9,1,.8,.75),(6,5,4,1.25,1.15,1),(16,-3,11,.95,.9,.7))), (11, ((13,5,10,1.1,.85,1),(-4,-6,-5,.9,1.25,.65),(-17,3,-12,1.2,1,1))), (7, ((-20,6,-14,1.1,.7,.2),(0,-4,3,1.4,1.1,.95),(20,4,14,1,.8,.3))), (13, ((16,-8,16,1,1,.15),(-6,4,-4,1.3,.8,.85),(-24,-2,-15,1.1,1.2,.35)))],
      'coral': [(12, ((-10,8,-6,1,.9,.85),(12,-10,8,1.3,1.2,1),(26,4,4,1.05,1,.8))), (14, ((10,-6,6,1.1,1,1),(-14,10,-8,1.3,1.25,.8),(-26,-2,4,1,1.1,1))), (10, ((-18,14,0,.9,.8,.25),(4,-6,12,1.3,1.2,.9),(20,10,-8,1,1,.4))), (16, ((18,-12,0,1,1.1,.3),(-8,8,-10,1.25,1,.8),(-22,-6,8,.9,1.2,.35)))]}
SKY = {'aurora': (('linear-gradient(#e3e0fb, #f6e6f3 55%, #fff0e2)', ('#7fe0c6c0','#ab92f2b8','#ffc2d3b0','#9cc0ffa8')),
                  ('linear-gradient(#0a0d24, #161a44)', ('#1fa98ab0','#7a4be0b0','#5fe6bf80','#3f7fe880'))),
       'coral': (('linear-gradient(#ffeae1, #ffd9cc)', ('#ff9a7ed0','#f49ab4b0','#ffd194c0','#ffb49ec0')),
                 ('linear-gradient(#2a0f24, #5a1b33)', ('#a8412f','#5a1f5c','#c25a3c80','#7d2a4a90')))}
def css(n, night):
    if n == 'moo': return moo(night)
    where = [(38,24,34,38),(38,26,67,40),(30,12,48,34),(34,14,56,48)] if n == 'aurora' else [(38,38,31,72),(38,38,75,26),(22,22,56,64),(26,24,42,34)]
    ground, lights = SKY[n][night]
    # dark.css loads on top of theme.css, so by night only the colours change and the movement stays
    return ('' if night else moves(n, FR[n])) + glow([E_(*w, c) for w, c in zip(where, lights)], ground) + ('' if night else STILL)
