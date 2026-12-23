"""New Year scenes: fireworks over a city, and a confetti party. CSS only, only transform, translate and opacity move."""
import math, random
import scenes
from scenes import svg, S, SIX, AIR, ENV
B, A, CB, CA, RB, RA = SIX
STILL = f"@media (prefers-reduced-motion: reduce) {{ {', '.join(SIX)} {{ animation-play-state: paused !important; }} }}\n"
def city(night):
    q = random.Random(12); o = ''; far, near = ('#1a2350', '#070b1d') if not night else ('#111838', '#04060f')
    for fill, lo, hi, step in ((far, 90, 210, 70), (near, 40, 140, 92)):
        x = -10
        while x < 1600:
            w, h = q.randint(step-24, step+22), q.randint(lo, hi); o += f"<path d='M{x} 260V{260-h}h{w}V260z' fill='{fill}'/>"
            if q.random() < .3: o += f"<path d='M{x+w/2-3:.0f} {261-h}l3 -34l3 34z' fill='{fill}'/>"
            for wy in range(260-h+12, 250, 17):
                for wx in range(x+9, x+w-10, 15):
                    if q.random() < .34: o += f"<path d='M{wx} {wy}h6v8h-6z' fill='#ffd56b' fill-opacity='{q.choice((.35,.6,.9))}'/>"
            x += w + q.randint(0, 6)
    # a clock tower at midnight
    return svg(1600, 260, o + f"<g fill='{near}'><path d='M212 260V92h62v168z'/><path d='M206 92L243 30L280 92z'/></g><circle cx='243' cy='122' r='22' fill='#fff3c9'/><path d='M243 122V105M243 122V109' stroke='#20264a' stroke-width='3.4' stroke-linecap='round'/>")
def midnight(night):
    ground = f"{city(night)} 50% 100% / max(100vw, 1000px) auto no-repeat, linear-gradient({'#050818, #131b45 70%, #33295a' if night else '#0d1540, #27357f 62%, #6a4b8c'})"
    return (scenes.css('midnight', 'fireworks', not night) + f"{S} {{ background: {ground} fixed; }}\n")
def pieces(seed, w, h, n, letters, z):
    q = random.Random(seed); K = ('#ffd166', '#ef476f', '#06b6a4', '#8b5cf6', '#ffffff', '#ff9f43'); o = ''
    for i in range(n):
        x, y, a, k = q.randint(14, w-14), q.randint(14, h-14), q.randint(0, 180), q.choice(K); t = f"transform='translate({x} {y}) rotate({a}) scale({z*q.uniform(.8,1.25):.2f})'"
        o += (f"<path d='M-6 -3h12v6h-12z' fill='{k}' {t}/>", f"<circle r='3.6' fill='{k}' {t}/>", f"<path d='M-14 0q3.5 -8 7 0t7 0t7 0t7 0' fill='none' stroke='{k}' stroke-width='2.6' stroke-linecap='round' {t}/>", f"<path d='M0 -6L5 4H-5z' fill='{k}' {t}/>")[i % 4]
    for i in range(letters): o += f"<g transform='translate({w*(.2+.6*((i*.62)%1)):.0f} {h*(i+.5)/letters:.0f}) rotate({q.randint(-30,30)}) scale({.62*z:.2f})'>{AIR}</g>"
    return svg(w, h, o)
def streamers():
    o = ''
    for x, l, k in ((60,300,'#ef476f'), (150,210,'#ffd166'), (250,260,'#06b6a4'), (1350,230,'#8b5cf6'), (1450,310,'#ffd166'), (1540,220,'#ef476f')):
        o += f"<path d='M{x} -10" + ''.join(f"q{22 if i%2 else -22} 15 0 30" for i in range(l//30)) + f"' fill='none' stroke='{k}' stroke-width='7' stroke-linecap='round'/>"
    for x, r, k in ((330,30,'#ffd166'), (400,20,'#ef476f'), (1210,24,'#06b6a4'), (1280,32,'#ff9f43')): o += f"<path d='M{x} -10V{70+r*2}' stroke='#fff' stroke-opacity='.6' stroke-width='1.5'/><circle cx='{x}' cy='{70+r*3}' r='{r}' fill='{k}'/><circle cx='{x-r*.35:.0f}' cy='{70+r*2.6:.0f}' r='{r*.24:.0f}' fill='#fff' fill-opacity='.7'/>"
    return svg(1600, 330, o)
def confetti(night):
    text = '#fff !important; text-shadow: 0 0 6px rgba(20,5,30,.95), 0 0 14px rgba(20,5,30,.8)' if night else '#2c1c33 !important; text-shadow: 0 0 6px #fff6e0, 0 0 12px #fff6e0'
    o = f"\n{S} {{ background: {'radial-gradient(ellipse at 50% 0, #6b2a63, transparent 65%), linear-gradient(#2c1240, #150a20)' if night else 'radial-gradient(ellipse at 50% 0, #fffdf4, transparent 60%), linear-gradient(#fbe3b4, #f6bfa8)'} fixed; overflow-x: hidden; }}\n{S} .container > .row > div > p, {S} .container > .row > div > p a {{ color: {text}; }}\n"
    if night: return o
    o += f"{', '.join(SIX)} {{ content: ''; position: fixed; max-width: none; z-index: -1; pointer-events: none; }}\n.login-card {{ box-shadow: 0 20px 60px rgba(60,10,50,.3); }}\n"
    o += f"{B} {{ left: -20px; right: -20px; top: 0; height: 330px; background: {streamers()} 50% 0 / 1600px 330px no-repeat; transform-origin: 50% 0; animation: n-hang 3.2s ease-in-out infinite alternate; }}\n@keyframes n-hang {{ from {{ transform: skewX(-3deg); }} to {{ transform: skewX(3deg) scaleY(1.05); }} }}\n"
    for i, (l, w, h, n, le, z, sec, sw) in enumerate(((CB,460,560,34,0,.7,13,(-16,18)), (CA,640,760,30,1,1.15,9,(26,-24)), (A,900,900,20,3,1.8,6.5,(-38,34)))):
        o += f"{l} {{ left: -60px; right: -60px; top: -{h}px; bottom: 0; background: {pieces(i+50,w,h,n,le,z)} 0 0 / {w}px {h}px; animation: n-fall-{i} {sec}s linear infinite, n-sway-{i} {sec/3:.1f}s ease-in-out infinite alternate; will-change: transform, translate; }}\n@keyframes n-fall-{i} {{ to {{ transform: translateY({h}px); }} }}\n@keyframes n-sway-{i} {{ from {{ translate: {sw[0]}px 0; }} to {{ translate: {sw[1]}px 0; }} }}\n"
    return o + STILL
N = {'midnight': midnight, 'confetti': confetti}
