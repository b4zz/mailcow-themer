#!/usr/bin/env python3
"""Animated sign-in backgrounds, CSS only. Only transform and opacity move, so the browser can leave it to the GPU."""
import math, pathlib, random
from urllib.parse import quote
R = pathlib.Path(__file__).parent.parent
# ground light, ground dark, light colours, page text
C = {'fold': ('radial-gradient(ellipse at 50% 50%, #2f63e0, #1b3a9e 55%, #11246b)', 'radial-gradient(ellipse at 50% 50%, #1c3a8f, #0d1a45 55%, #080f28)', ('#ffffff','#8ec5ff','#5ff0ff')),
     'fern': ('radial-gradient(ellipse at 50% 50%, #11806a, #07493b 55%, #042b23)', 'radial-gradient(ellipse at 50% 50%, #0b4e40, #062b23 55%, #031612)', ('#ffffff','#8fe0c8','#d6ff9e')),
     'slate': ('radial-gradient(ellipse at 50% 50%, #38414f, #1b1f26 55%, #0f1115)', 'radial-gradient(ellipse at 50% 50%, #20262f, #0d0f12 55%, #050607)', ('#ffffff','#9cc4ff','#ffc48a'))}
RG = lambda a,b,c: f'radial-gradient(ellipse at 50% 50%, {a}, {b} 55%, {c})'
C |= {'airmail': (RG('#4a90d9','#2262a8','#143f75'), RG('#234a80','#10264a','#081429'), ('#ffffff','#bfe0ff','#ff9c94')),
     'moo': (RG('#3d382c','#1f1c16','#100e0a'), RG('#2a261c','#14120d','#080705'), ('#ffffff','#f7cf2e','#ffe99a')),
     'terminal': (RG('#0f3a1a','#061509','#020402'), RG('#0a2711','#040d06','#010201'), ('#eaffea','#4be36a','#b4ff7a')),
     'aurora': (RG('#3b3a94','#191c55','#0a0d2a'), RG('#24246a','#10123a','#06081c'), ('#ffffff','#6fe3c1','#c39bff')),
     'coral': (RG('#d4544f','#8a2a4c','#4a1538'), RG('#7c2b3d','#3f1430','#1e0a1a'), ('#ffffff','#ffc0a8','#ffe08f'))}
C |= {'midnight': (RG('#3a4a9e','#182253','#0a0f2a'), RG('#26326f','#0f1638','#060918'), ('#fff6dc','#ffd56b','#ff9fb2')),
     'confetti': (RG('#c2447e','#7a2560','#3d1240'), RG('#6d2856','#331538','#170a1e'), ('#ffffff','#ffd98a','#8fe3dc'))}
ENV = lambda k,f='.3': f"<rect x='-24' y='-16' width='48' height='32' rx='4' fill='{k}' fill-opacity='{f}' stroke='#fff' stroke-width='1.6'/><path d='M-23 -13L0 5L23 -13' fill='none' stroke='#fff' stroke-width='1.6'/>"
RED, BLUE = '#e2555a', '#5b8fe0'
AIR = "<rect x='-26' y='-17' width='52' height='34' rx='3' fill='#fff'/>" + ''.join(f"<path d='M{x} {y}h6l-3 4h-6z' fill='{RED if i%2 else BLUE}'/>" for y in (-17,13) for i,x in enumerate(range(-22,20,9))) + "<rect x='12' y='-10' width='9' height='10' fill='#e2555a'/><path d='M-19 -5H2M-19 1H-2M-19 7H4' stroke='#7d8aa5' stroke-width='1.8'/>"
# quotes are written as %27: mailcow's CSS minifier can otherwise mistake a number like '84' for one of its own placeholders
def svg(w, h, body): return "url(\"data:image/svg+xml," + quote(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}'>{body}</svg>", safe=" =/:;,.()") + "\")"
S = 'body:has(.login-card)'
def fibres(c):
    # Points on a straight ray from the centre stay on that ray when the layer is scaled, so scaling a layer of light
    # streaks makes them run along the still fibres underneath.
    r = random.Random(11); n = 72; rays = [(i + r.uniform(-.38,.38)) * 2*math.pi/n for i in range(n)]
    at = lambda a, d: f"{500+math.cos(a)*d:.1f} {500+math.sin(a)*d:.1f}"
    big = lambda body: svg('1000','1000',body)
    still = ''.join(f"<path d='M{at(a,40)}L{at(a,700)}' stroke='{r.choice(c[1:])}' stroke-opacity='{r.choice((.14,.22,.34))}' stroke-width='{r.choice((.5,.8,1.1))}'/>" for a in rays)
    def pulses(seed):
        q = random.Random(seed); out = ''
        for a in rays:
            if q.random() < .3: continue
            d = q.uniform(70,440); l = d*q.uniform(.12,.3); k = q.choice((c[0],c[1],c[1],c[2])); w = .5 + d/230
            out += ''.join(f"<path d='M{at(a,d+l*f)}L{at(a,d+l)}' stroke='{k}' stroke-opacity='{o}' stroke-width='{w:.1f}' stroke-linecap='round'/>" for f,o in ((0,.18),(.4,.3),(.75,.75)))
            out += f"<circle cx='{at(a,d+l).split()[0]}' cy='{at(a,d+l).split()[1]}' r='{w*2.6:.1f}' fill='{k}' fill-opacity='.22'/><circle cx='{at(a,d+l).split()[0]}' cy='{at(a,d+l).split()[1]}' r='{w*.95:.1f}' fill='#ffffff'/>"
        return big(out)
    b, e, k = f'{S}::before', f'{S}::after', f'{S} > .container::before'
    return f"""
{b}, {e}, {k} {{ left: 50%; top: 50%; width: 150vmax; height: 150vmax; margin: -75vmax 0 0 -75vmax; background-size: 100% 100%; }}
{k} {{ background-image: radial-gradient(circle, {c[1]}88, {c[1]}22 16%, transparent 34%), {big(still)}; background-size: 100% 100%; animation: glow 5s ease-in-out infinite alternate; }}
{b}, {e} {{ animation: run 9s linear infinite; will-change: transform, opacity; }}
{b} {{ background-image: {pulses(3)}; }}
{e} {{ background-image: {pulses(9)}; animation-delay: -4.5s; }}
@keyframes run {{ 0% {{ transform: scale(.14); opacity: 0; }} 25% {{ transform: scale(.27); opacity: 1; }} 50% {{ transform: scale(.52); opacity: 1; }} 75% {{ transform: scale(1); opacity: 1; }} 100% {{ transform: scale(1.93); opacity: 0; }} }}
@keyframes glow {{ from {{ opacity: .7; }} to {{ opacity: 1; }} }}
"""
def space(c):
    def tile(seed):
        r = random.Random(seed); b = ''
        for _ in range(46): b += f"<circle cx='{r.randint(5,695)}' cy='{r.randint(5,695)}' r='{r.choice((.7,.9,1.2,1.7))}' fill='{r.choice(c)}' fill-opacity='{r.choice((.5,.7,.95))}'/>"
        for ox,oy in ((60,90),(400,330),(90,470)):   # small networks of connected points
            p = [(ox+r.randint(0,210), oy+r.randint(0,170)) for _ in range(5)]
            b += f"<path d='M{' L'.join(f'{x} {y}' for x,y in p)} M{p[0][0]} {p[0][1]}L{p[2][0]} {p[2][1]}M{p[1][0]} {p[1][1]}L{p[4][0]} {p[4][1]}' fill='none' stroke='{c[1]}' stroke-opacity='.4' stroke-width='.8'/>"
            b += ''.join(f"<circle cx='{x}' cy='{y}' r='6' fill='{c[1]}' fill-opacity='.18'/><circle cx='{x}' cy='{y}' r='2.4' fill='{c[0]}'/>" for x,y in p)
        return svg(700, 700, b)
    L = [f'{S}::before', f'{S}::after', f'{S} > .container::before']
    return f"\n{', '.join(L)} {{ inset: -35%; background-position: center; background-size: 700px 700px; animation: fly 27s linear infinite; will-change: transform, opacity; }}\n" + ''.join(f"{l} {{ background-image: {tile(i+4)}; animation-delay: -{i*9+4}s; }}\n" for i,l in enumerate(L)) + """@keyframes fly {
  0% { transform: scale(.6) rotate(0); opacity: 0; }
  30% { transform: scale(.86) rotate(2deg); opacity: 1; }
  70% { transform: scale(1.65) rotate(5deg); opacity: 1; }
  100% { transform: scale(3) rotate(8deg); opacity: 0; }
}
"""
def mail(c):
    def env(x,y,s,o,a): return f"<g transform='translate({x} {y}) rotate({a}) scale({s})' opacity='{o}'><rect x='-24' y='-16' width='48' height='32' rx='5' fill='{c[1]}' fill-opacity='.28' stroke='{c[0]}' stroke-width='1.6'/><path d='M-23 -13L0 5L23 -13' fill='none' stroke='{c[0]}' stroke-width='1.6'/></g>"
    r = random.Random(5)
    bits = ''.join(f"<text x='{x*40+12}' y='{y*35+16+(x%3)*9}' fill='{r.choice(c)}' fill-opacity='{r.choice((.12,.2,.35,.6))}'>{r.choice('01')}</text>" for x in range(10) for y in range(16) if r.random()<.6)
    far = ''.join(env(*p) for p in ((60,80,.5,.5,-8),(230,190,.4,.4,10),(130,330,.55,.5,4),(330,420,.45,.45,-12),(300,40,.4,.4,6)))
    near = ''.join(env(*p) for p in ((120,140,1.15,.9,-10),(520,90,.85,.75,8),(360,420,1.3,.95,6),(90,600,.9,.8,12),(610,640,1.1,.9,-7)))
    lay = lambda sel,img,w,h,t: f"{sel} {{ inset: 0 0 -{h}px; background: {img} 50% 0 / {w}px {h}px; animation: rise-{h} {t}s linear infinite; will-change: transform; }}\n@keyframes rise-{h} {{ to {{ transform: translateY(-{h}px); }} }}\n"
    return '\n' + lay(f'{S}::before', svg(400,576,f"<g font-family='ui-monospace,Menlo,Consolas,monospace' font-size='15'>{bits}</g>"),400,576,38) + lay(f'{S} > .container::before', svg(400,500,far),400,500,30) + lay(f'{S}::after', svg(720,760,near),720,760,24)
B, A, CB, CA, RB, RA = f'{S}::before', f'{S}::after', f'{S} > .container::before', f'{S} > .container::after', f'{S} > .container > .row:first-child::before', f'{S} > .container > .row:first-child::after'
SIX = [B, A, CB, CA, RB, RA]
def rush(c):
    """Letters shoot out of the middle, turning as they come closer."""
    def layer(seed):
        q = random.Random(seed); o = ''
        for i in range(11):
            a = i*2*math.pi/11 + q.uniform(-.2,.2); d = q.uniform(130,430); x, y = 500+math.cos(a)*d, 500+math.sin(a)*d; z = .35+d/330
            for f in (-.22,0,.2): o += f"<path d='M{500+math.cos(a+f/6)*d*.45:.0f} {500+math.sin(a+f/6)*d*.45:.0f}L{500+math.cos(a+f/6)*d*.86:.0f} {500+math.sin(a+f/6)*d*.86:.0f}' stroke='{q.choice(c)}' stroke-opacity='.28' stroke-width='{z:.1f}'/>"
            o += f"<g transform='translate({x:.0f} {y:.0f}) rotate({q.randint(-40,40)}) scale({z:.2f})'>{AIR if q.random()<.45 else ENV(c[1],'.45')}</g>"
        return svg(1000,1000,o)
    L = [B, A, CB]
    return f"\n{', '.join(L)} {{ left: 50%; top: 50%; width: 150vmax; height: 150vmax; margin: -75vmax 0 0 -75vmax; background-size: 100% 100%; animation: rush 7.5s linear infinite; will-change: transform, opacity; }}\n" + ''.join(f"{l} {{ background-image: {layer(i+21)}; animation-delay: -{i*2.5}s; }}\n" for i,l in enumerate(L)) + """@keyframes rush { 0% { transform: scale(.08) rotate(-26deg); opacity: 0; } 25% { transform: scale(.18) rotate(-17deg); opacity: 1; } 50% { transform: scale(.42) rotate(-8deg); opacity: 1; } 75% { transform: scale(.98) rotate(2deg); opacity: 1; } 100% { transform: scale(2.3) rotate(12deg); opacity: 0; } }
"""
def planes(c):
    """Paper planes and winged letters fly loops, each along its own sampled curve."""
    tail = lambda k: f"<defs><linearGradient id='t'><stop stop-color='{k}' stop-opacity='0'/><stop offset='1' stop-color='{k}'/></linearGradient></defs><path d='M4 40.1L150 40' stroke='url(#t)' stroke-width='2.5' stroke-dasharray='9 7'/>"
    plane = lambda k: svg(240,80, tail(k)+f"<path d='M232 40L158 12L172 38Z' fill='#fff'/><path d='M232 40L158 68L172 42Z' fill='{c[1]}'/><path d='M232 40L172 38L166 54L180 43Z' fill='#0008'/>")
    wing = lambda k: svg(240,80, tail(k)+f"<path d='M196 26C180 2 160 0 146 4C158 10 162 20 180 30Z' fill='#fff' fill-opacity='.85'/><g transform='translate(198 42)'>{AIR}</g>")
    f = lambda *p: p
    # curves in vmax from the middle of the screen; the x speed term makes the loops
    P = [(lambda t: (-75+150*t+17*math.sin(4*math.pi*t), -16+15*math.cos(4*math.pi*t)-6*t), 15, 1, plane), (lambda t: (75-150*t-20*math.sin(4*math.pi*t+.7), 14-13*math.cos(4*math.pi*t+.7)), 19, .8, wing),
         (lambda t: (-75+150*t, 24-52*t+7*math.sin(5*math.pi*t)), 11, .62, plane), (lambda t: (75-150*t, -24+16*math.sin(3*math.pi*t)+20*t), 13, .7, plane), (lambda t: (-75+150*t+24*math.sin(6*math.pi*t), 17+11*math.cos(6*math.pi*t)), 22, .9, wing)]
    out = ''; N = 60
    for i,(fn,sec,z,img) in enumerate(P):
        kf = ''; prev = None
        for j in range(N+1):
            t = j/N; x,y = fn(t); x2,y2 = fn(t+.002); x1,y1 = fn(t-.002); r = math.degrees(math.atan2(y2-y1,x2-x1))
            if prev is not None: r += 360*round((prev-r)/360)
            prev = r; kf += f"{t*100:.4g}%{{transform:translate({x:.1f}vmax,{y:.1f}vmax) rotate({r:.0f}deg) scale({z})}}"
        l = [B,A,CA,RB,RA][i]
        out += f"{l} {{ left: 50%; top: 50%; width: 240px; height: 80px; margin: -40px 0 0 -120px; background: {img(c[i%3])} center / contain no-repeat; animation: fly{i} {sec}s linear -{[3,9,6,1,14][i]}s infinite; will-change: transform; }}\n@keyframes fly{i} {{{kf}}}\n"
    cloud = lambda x,y,s,o: f"<g transform='translate({x} {y}) scale({s})' fill='{c[1]}' fill-opacity='{o}'><circle cx='40' cy='40' r='26'/><circle cx='76' cy='28' r='34'/><circle cx='116' cy='38' r='27'/><rect x='16' y='38' width='126' height='28' rx='14'/></g>"
    return out.replace('','',1) + f"{CB} {{ inset: 0 -1400px 0 0; background: {svg(1400,900, cloud(80,90,1.3,.13)+cloud(640,240,.8,.1)+cloud(1040,70,1.6,.12)+cloud(330,560,1.9,.1)+cloud(980,650,1.2,.13))} 0 50% / 1400px 900px; animation: clouds 60s linear infinite; will-change: transform; }}\n@keyframes clouds {{ to {{ transform: translateX(-1400px); }} }}\n"
def sorting(c):
    """A sorting centre: belts of letters and parcels, a scanner beam that sweeps over them."""
    q = random.Random(4); H = 300
    parcel = f"<rect x='-26' y='-26' width='52' height='46' rx='3' fill='#c9955c'/><path d='M-6 -26h12v46h-12z' fill='#e8c79a'/><rect x='-22' y='4' width='13' height='11' fill='#fff'/><path d='M-26 -26h52v7h-52z' fill='#000' fill-opacity='.12'/>"
    card = f"<rect x='-22' y='-15' width='44' height='30' rx='2' fill='{c[1]}'/><circle cx='-10' cy='-2' r='6' fill='#fff' fill-opacity='.75'/><path d='M2 -6H16M2 0H16M2 6H11' stroke='#fff' stroke-width='2'/>"
    def belt(y, kinds, step, W_): return ''.join(f"<g transform='translate({x+step/2+q.randint(-14,14):.0f} {y}) rotate({q.randint(-7,7)}) scale(1.15)'>{q.choice(kinds)}</g>" for x in range(0, W_, step))
    track = lambda y: f"<rect y='{y-36}' width='60' height='72' fill='#000' fill-opacity='.2'/><path d='M0 {y-36}H60M0 {y+36}H60' stroke='{c[1]}' stroke-opacity='.5' stroke-width='2'/><g fill='{c[1]}' fill-opacity='.4'><circle cx='15' cy='{y-36}' r='4'/><circle cx='45' cy='{y-36}' r='4'/><circle cx='15' cy='{y+36}' r='4'/><circle cx='45' cy='{y+36}' r='4'/></g>"
    box = "left: 50%; top: 50%; width: 260vmax; height: 180vmax; margin: -90vmax 0 0 -130vmax;"
    return f"""
{B}, {A}, {CB}, {CA} {{ {box} will-change: transform; }}
{CB} {{ background: {svg(60,H,track(75)+track(225))} 0 0 / 60px {H}px; transform: rotate(-14deg); z-index: -2 !important; }}
{B} {{ background: {svg(1200,H,belt(75,[AIR,ENV(c[1],'.6'),card,AIR],120,1200))} 0 0 / 1200px {H}px; animation: belt-a 17s linear infinite; }}
{A} {{ background: {svg(1200,H,belt(225,[parcel,card,ENV(c[2],'.6'),parcel],150,1200))} 0 0 / 1200px {H}px; animation: belt-b 12s linear infinite; }}
{CA} {{ width: 26vmax; margin-left: -13vmax; background: linear-gradient(90deg, transparent, {c[2]}40 44%, {c[2]} 49.5% 50.5%, {c[2]}40 56%, transparent); animation: scan 6s cubic-bezier(.45,0,.55,1) infinite alternate; }}
@keyframes belt-a {{ from {{ transform: rotate(-14deg) translateX(-600px); }} to {{ transform: rotate(-14deg) translateX(600px); }} }}
@keyframes belt-b {{ from {{ transform: rotate(-14deg) translateX(600px); }} to {{ transform: rotate(-14deg) translateX(-600px); }} }}
@keyframes scan {{ from {{ transform: rotate(-14deg) translateX(-55vmax); opacity: .5; }} to {{ transform: rotate(-14deg) translateX(55vmax); opacity: .9; }} }}
"""
def fireworks(c):
    """Letters go up like rockets and burst into sparks, @ signs and small letters."""
    def burst(seed):
        q = random.Random(seed); o = ''; k0 = c[seed%3]
        for ring,n,len_ in ((190,34,46),(125,24,34),(66,14,20)):
            for i in range(n):
                a = i*2*math.pi/n + q.uniform(-.05,.05); d = ring*q.uniform(.88,1.06); k = q.choice((k0,k0,c[0],c[(seed+1)%3])); ca,sa = math.cos(a),math.sin(a)
                o += f"<path d='M{250+ca*(d-len_):.0f} {250+sa*(d-len_):.0f}L{250+ca*d:.0f} {250+sa*d:.0f}' stroke='{k}' stroke-width='1.6' stroke-opacity='.6' stroke-linecap='round'/><circle cx='{250+ca*d:.0f}' cy='{250+sa*d:.0f}' r='2.6' fill='{k}'/>"
        for i in range(7):
            a = i*2*math.pi/7+.3; x,y = 250+math.cos(a)*218, 250+math.sin(a)*218
            o += f"<text x='{x-9:.0f}' y='{y+7:.0f}' font-family='system-ui,sans-serif' font-weight='700' font-size='22' fill='{k0}'>@</text>" if i%2 else f"<g transform='translate({x:.0f} {y:.0f}) rotate({q.randint(-30,30)}) scale(.55)'>{ENV(k0,'.6')}</g>"
        return svg(500,500,o)
    rocket = svg(60,220, f"<defs><linearGradient id='t' x2='0' y2='1'><stop stop-color='{c[2]}'/><stop offset='1' stop-color='{c[2]}' stop-opacity='0'/></linearGradient></defs><path d='M24 40L30 215L36 40Z' fill='url(#t)'/><g transform='translate(30 24)'>{AIR}</g>")
    spots = [(-33,-20,5.4,0),(33,-24,6.3,-2.4),(-29,13,7.1,-4.6)]; o = ''
    for i,(x,y,sec,dl) in enumerate(spots):
        o += f"""{SIX[i*2]} {{ left: calc(50% + {x}vw - 30px); top: calc(50% + {y}vh - 24px); width: 60px; height: 220px; background: {rocket}; animation: rocket {sec}s {dl}s infinite; will-change: transform, opacity; }}
{SIX[i*2+1]} {{ left: calc(50% + {x}vw - 27vmax); top: calc(50% + {y}vh - 27vmax); width: 54vmax; height: 54vmax; background: {burst(i+3)} center / 100% 100%; animation: burst {sec}s {dl}s infinite; will-change: transform, opacity; }}
"""
    return '\n' + o + """@keyframes rocket { 0% { transform: translateY(95vh) rotate(5deg); opacity: 1; animation-timing-function: cubic-bezier(.15,.6,.4,1); } 30% { transform: translateY(0) rotate(-3deg); opacity: 1; } 32%, 100% { transform: translateY(0) scale(1.3); opacity: 0; } }
@keyframes burst { 0%, 29% { transform: scale(.03); opacity: 0; } 30% { transform: scale(.05); opacity: 1; animation-timing-function: cubic-bezier(.1,.75,.3,1); } 58% { transform: scale(.95); opacity: 1; animation-timing-function: ease-in; } 88%, 100% { transform: translateY(7vh) scale(1.06); opacity: 0; } }
"""
def waves(c):
    """Ribbons of light roll past each other, with data riding on them."""
    def ribbon(seed, k, amp):
        q = random.Random(seed); W_ = 1200; o = ''; ph = q.uniform(0,6); fn = lambda x,s: 210 + math.sin(2*math.pi*x/W_+ph)*amp + math.sin(4*math.pi*x/W_+ph*2+s*.28)*amp*.42 + (s-4)*13*math.sin(2*math.pi*x/W_+1+ph)
        for s in range(9):
            pts = [(x, fn(x,s)) for x in range(0, W_+1, 30)]; d = f"M0 {pts[0][1]:.0f}" + ''.join(f"L{x} {y:.0f}" for x,y in pts[1:])
            o += f"<path d='{d}' fill='none' stroke='{k}' stroke-opacity='{.75 if s==4 else .28}' stroke-width='{2.2 if s==4 else 1.2}' stroke-linejoin='round'/>"
            for _ in range(2):
                x = q.randint(40,1160); y = fn(x,s); o += f"<circle cx='{x}' cy='{y:.0f}' r='8' fill='{k}' fill-opacity='.22'/><circle cx='{x}' cy='{y:.0f}' r='3' fill='#fff'/>"
        for x in (260,880): o += f"<g transform='translate({x} {fn(x,4)-22:.0f}) scale(.8)'>{ENV(k,'.5')}</g>"
        return svg(W_,420,o)
    R_ = [(B,1,c[1],95,'4vh',13,1),(A,2,c[2],80,'34vh',9,-1),(CB,3,c[0],60,'22vh',20,1),(CA,4,c[1],85,'56vh',11,-1)]
    return '\n' + ''.join(f"{l} {{ left: -1200px; right: -1200px; top: {top}; height: 420px; background: {ribbon(s,k,a)} 0 0 / 1200px 420px repeat-x; animation: roll {sec}s linear infinite{' reverse' if di<0 else ''}, bob {5+i*1.7:.1f}s ease-in-out infinite alternate; will-change: transform, translate; }}\n" for i,(l,s,k,a,top,sec,di) in enumerate(R_)) + "@keyframes roll { from { transform: translateX(-600px); } to { transform: translateX(600px); } }\n@keyframes bob { from { translate: 0 -7vh; } to { translate: 0 8vh; } }\n"
ALL = {'fibres':fibres,'space':space,'mail':mail,'rush':rush,'planes':planes,'sorting':sorting,'fireworks':fireworks,'waves':waves}
def css(theme, scene, moving=True):
    import more
    g, gd, c = C[theme]
    # dark.css comes after theme.css: starting the layers afresh there would take the drawings away again
    layers = f"{', '.join(SIX)} {{ all: unset; content: ''; position: fixed; max-width: none; z-index: -1; pointer-events: none; }}"
    return f"""/* sign-in background: {scene} */
{S} {{ background: var(--scene-ground) fixed; overflow-x: hidden; }}
{layers if moving else ""}
{S} .container > .row > div > p, {S} .container > .row > div > p a {{ color: #fff !important; text-shadow: 0 0 6px rgba(0,0,0,.8), 0 0 14px rgba(0,0,0,.6); }}
.login-card {{ border: 0 !important; box-shadow: 0 20px 60px rgba(0,0,0,.35); }}
{ (ALL.get(scene) or more.MORE[scene][3])(c) if moving else "" }
/* stands still for people who asked their device for less motion */
@media (prefers-reduced-motion: reduce) {{ {', '.join(SIX)} {{ animation-play-state: paused !important; }} }}
"""
