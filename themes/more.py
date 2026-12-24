"""More animated sign-in backgrounds: technical, music, moments, nature and abstract. Fine lines, soft light and slow movement in the
colours of the theme; no drawn objects. CSS only; only transform, translate, scale and opacity move. Every function gets the three light
colours of a theme and draws on its dark ground.

@bg(id, name, kind, themes) puts a background in the list, for the themes whose colours suit it."""
import math, random
from scenes import svg, SIX
MORE = {}
def bg(i, name, kind, themes):
    def add(f): MORE[i] = (name, kind, themes.split(), f); return f
    return add
L = [SIX[0], SIX[2], SIX[4], SIX[5], SIX[3], SIX[1]]     # the six layers, back to front
TAU = 2*math.pi
# ---------- building blocks ----------
def g(x, y, body, s=1, r=0): return f"<g transform='translate({x:.0f} {y:.0f}) rotate({r:.0f}) scale({s:.2f})'>{body}</g>"
def circ(x, y, r, k, o=1): return f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='{k}'" + (f" fill-opacity='{o}'" if o != 1 else '') + "/>"
def ring(x, y, r, k, w=2, o=1, more=''): return f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r:.1f}' fill='none' stroke='{k}' stroke-width='{w}' stroke-opacity='{o}' {more}/>"
def box(x, y, w, h, k, o=1, rx=0): return f"<rect x='{x:.0f}' y='{y:.0f}' width='{w:.0f}' height='{h:.0f}' rx='{rx}' fill='{k}' fill-opacity='{o}'/>"
def P(d, k='none', s='none', w=2, o=1, so=1): return f"<path d='{d}' fill='{k}' fill-opacity='{o}'" + (f" stroke='{s}' stroke-width='{w}' stroke-opacity='{so}' stroke-linecap='round' stroke-linejoin='round'" if s != 'none' else '') + "/>"
def rg(i, *stops): return f"<radialGradient id='{i}'>" + ''.join(f"<stop offset='{o}' stop-color='{k}' stop-opacity='{a}'/>" for o, k, a in stops) + "</radialGradient>"
def lg(i, *stops, d="x2='0' y2='1'"): return f"<linearGradient id='{i}' {d}>" + ''.join(f"<stop offset='{o}' stop-color='{k}' stop-opacity='{a}'/>" for o, k, a in stops) + "</linearGradient>"
def still(i, img, pos='50% 50%', size='cover', place='inset: 0;', more=''):
    if size == '100% 100%': img = img.replace('viewBox=', "preserveAspectRatio='none' viewBox=", 1)
    return f"{L[i]} {{ {place} background: {img} {pos} / {size} no-repeat; {more} }}\n"
def move(i, sec, frames, how='linear infinite', delay=0): return f"{L[i]} {{ animation: m-{i} {sec}s {how} {delay:.2f}s; will-change: transform, opacity; }}\n@keyframes m-{i} {{ {frames} }}\n"
def scroll(i, img, w, h, dx, dy, sec, place=None, turn=''):
    """A repeated drawing that glides on by exactly one repeat."""
    place = place or f"left: {-w if dx > 0 else 0}px; right: {-w if dx < 0 else 0}px; top: {-h if dy > 0 else 0}px; bottom: {-h if dy < 0 else 0}px;"
    return f"{L[i]} {{ {place} background: {img} 0 0 / {w}px {h}px; }}\n" + move(i, sec, f"from {{ transform: {turn} translate(0, 0); }} to {{ transform: {turn} translate({dx*w}px, {dy*h}px); }}")
def strip(i, img, w, h, d, sec, at='bottom: 0;', turn=''): return scroll(i, img, w, h, d, 0, sec, f"left: {-w if d > 0 else 0}px; right: {-w if d < 0 else 0}px; {at} height: {h}px;", turn)
def square(i, img, size, x='50%', y='50%', more=''): return f"{L[i]} {{ left: {x}; top: {y}; width: {size}; height: {size}; margin: calc({size} / -2) 0 0 calc({size} / -2); background: {img} center / 100% 100% no-repeat; {more} }}\n"
def spin(i, img, size, sec, x='50%', y='50%', back=False): return square(i, img, size, x, y) + move(i, sec, f"to {{ transform: rotate({'-' if back else ''}360deg); }}")
def zoom(i, img, sec, delay, a=.12, b=2.2, turn=0): return square(i, img, '150vmax') + move(i, sec, f"0% {{ transform: scale({a}); opacity: 0; }} 20% {{ opacity: 1; }} 75% {{ opacity: 1; }} 100% {{ transform: scale({b}) rotate({turn}deg); opacity: 0; }}", 'cubic-bezier(.5,.1,.9,.6) infinite', delay)
def stars(seed, c, n=80, w=900, h=700):
    q = random.Random(seed); return svg(w, h, ''.join(circ(q.randint(4,w-4), q.randint(4,h-4), q.choice((.7,1,1.3,1.9)), q.choice((c[0],c[0],c[1])), q.choice((.4,.7,.95))) for _ in range(n)))
def sky(i, seed, c, n=80, blink=0):
    o = f"{L[i]} {{ inset: 0; background: {stars(seed,c,n)} 0 0 / 900px 700px; }}\n"; return o + (move(i, blink, "from { opacity: .15; } to { opacity: 1; }", 'ease-in-out infinite alternate') if blink else '')
def pol(r, a, cx=500, cy=500): return cx+r*math.cos(a), cy+r*math.sin(a)
def arc(r, a, b, k, w=1.5, o=1, cx=500, cy=500):
    (x, y), (u, v) = pol(r,a,cx,cy), pol(r,b,cx,cy); return f"<path d='M{x:.1f} {y:.1f}A{r:.0f} {r:.0f} 0 {int(b-a > math.pi)} 1 {u:.1f} {v:.1f}' fill='none' stroke='{k}' stroke-width='{w}' stroke-opacity='{o:.2f}'/>"
def comet(r, a, k, head, span=1.1, w=2, n=14):
    """A point of light with a tail that fades out along its circle."""
    x, y = pol(r, a); return ''.join(arc(r, a-span*(i+1)/n, a-span*i/n, k, w, .75*(1-i/n)**2) for i in range(n)) + circ(x,y,w*4,k,.22) + circ(x,y,w*1.4,head)
def glow(i, k, at='50% 50%', size='70vmax', o='55'): return f"{L[i]} {{ inset: 0; background: radial-gradient(circle at {at}, {k}{o}, {k}00 calc({size} / 2)); }}\n"
def pulse(i, sec, a, b, delay=0): return move(i, sec, f"from {{ opacity: {a}; }} to {{ opacity: {b}; }}", 'ease-in-out infinite alternate', delay)
def tile(i, img, w, h, more='inset: 0;'): return f"{L[i]} {{ {more} background: {img} 50% 50% / {w}px {h}px; }}\n"
def specks(seed, k, n, w, h, lo, hi, o=(.25,.8)):
    q = random.Random(seed); return svg(w, h, ''.join(circ(q.uniform(6,w-6), q.uniform(6,h-6), q.uniform(lo,hi), q.choice(k), round(q.uniform(*o),2)) for _ in range(n)))
def curve(f, w, step=12): return 'M' + 'L'.join(f'{x} {f(x/w*TAU):.1f}' for x in (*range(0, w, step), w))
def line(d, k, w, o): return f"<path d='{d}' fill='none' stroke='{k}' stroke-width='{w}' stroke-opacity='{o:.2f}'/>"
# ========== technical ==========
@bg('warp', 'Light speed', 'Technical', 'fold slate terminal aurora midnight')
def warp(c):
    def rays(seed):
        q = random.Random(seed); o = ''
        for _ in range(110):
            a, d = q.uniform(0, TAU), q.uniform(50, 490); (x, y), (u, v) = pol(d,a), pol(d*q.uniform(1.05,1.22),a); o += line(f'M{x:.0f} {y:.0f}L{u:.0f} {v:.0f}', q.choice((c[0],c[1],c[1])), round(.35+d/600,2), q.uniform(.2,.75))
        return svg(1000, 1000, o)
    return glow(0, c[1], size='90vmin', o='3a') + ''.join(zoom(i+1, rays(i), 9, -i*2.25) for i in range(4))
@bg('horizon', 'Horizon', 'Technical', 'fold aurora coral midnight confetti slate')
def horizon(c):
    f = f"linear-gradient({c[1]} 2px, transparent 2px) 0 0 / 80px 80px, linear-gradient(90deg, {c[1]} 2px, transparent 2px) 50% 0 / 80px 80px"
    return (sky(0, 5, c, 45) + f"{L[1]} {{ left: 0; right: 0; top: 30vh; height: 64vh; background: radial-gradient(50% 50% at 50% 50%, {c[1]}66, {c[1]}00); }}\n" + pulse(1, 7, .55, 1)
      + f"{L[2]} {{ left: 0; right: 0; top: 62vh; bottom: 0; background: linear-gradient(#000a, #0006); }}\n"
      + f"{L[3]} {{ left: -60vw; right: -60vw; top: 62vh; height: 130vh; transform-origin: 50% 0; background: {f}; opacity: .34; clip-path: inset(80px 0 0 0); }}\n" + move(3, 5, "from { transform: perspective(46vh) rotateX(66deg) translateY(-80px); } to { transform: perspective(46vh) rotateX(66deg) translateY(0); }")
      + f"{L[4]} {{ left: 0; right: 0; top: 62vh; height: 1px; background: linear-gradient(90deg, {c[1]}00, {c[0]}, {c[1]}00); }}\n{L[5]} {{ left: 0; right: 0; top: 62vh; height: 22vh; background: linear-gradient({c[1]}40, {c[1]}00); }}\n")
@bg('data', 'Data stream', 'Technical', 'slate terminal fern fold')
def data(c):
    def rain(seed, w, h, fs, step, o):
        q = random.Random(seed); s = ''
        for x in range(step//2, w, step):
            n = q.randint(8, 20); y0 = q.randint(0, h-n*fs-4)
            for j in range(4):
                a, b = n*j//4, n*(j+1)//4; m = b-a; s += f"<text x='{' '.join([str(x)]*m)}' y='{' '.join(str(y0+(a+i+1)*fs) for i in range(m))}' fill='{c[0] if j == 3 else c[1]}' fill-opacity='{o*(.12,.3,.55,.9)[j]:.2f}'>{''.join(q.choice('0011010123456789ABCDEF') for _ in range(m))}</text>"
        return svg(w, h, f"<g font-family='ui-monospace,Menlo,Consolas,monospace' font-size='{fs}'>{s}</g>")
    return scroll(1, rain(1,480,620,11,24,.35), 480, 620, 0, 1, 40) + scroll(2, rain(2,640,780,14,40,.6), 640, 780, 0, 1, 28) + scroll(3, rain(3,960,940,18,120,.8), 960, 940, 0, 1, 20)
@bg('radar', 'Radar', 'Technical', 'slate terminal midnight fern')
def radar(c):
    base = ''.join(ring(500,500,r,c[1],1,.3) for r in range(80,490,80)) + P('M500 20V980M20 500H980', s=c[1], w=1, so=.2) + ''.join(line('M{:.1f} {:.1f}L{:.1f} {:.1f}'.format(*pol(480,i*TAU/120),*pol(472 if i%5 else 462,i*TAU/120)), c[1], 1, .5) for i in range(120))
    o = square(0, svg(1000,1000,base), '130vmin') + f"{L[1]} {{ left: 50%; top: 50%; width: 125vmin; height: 125vmin; margin: -62.5vmin 0 0 -62.5vmin; border-radius: 50%; background: conic-gradient({c[1]}00 72%, {c[1]}0c 80%, {c[1]}55 99.8%, {c[0]}aa 100%); }}\n" + move(1, 12, "to { transform: rotate(360deg); }")
    for i, (deg, ds) in enumerate(((62,(430,330)), (118,(400,450)), (243,(440,350)), (305,(380,455)))): o += square(i+2, svg(1000,1000,''.join(circ(*pol(d,math.radians(deg-90-j*8)),10,c[1],.2)+circ(*pol(d,math.radians(deg-90-j*8)),3,c[0]) for j, d in enumerate(ds))), '130vmin') + move(i+2, 12, "0% { opacity: 1; } 60% { opacity: .1; } 97% { opacity: 0; } 100% { opacity: 1; }", 'linear infinite', deg/30-12)
    return o
@bg('orbits', 'Orbits', 'Technical', 'fold slate aurora midnight airmail')
def orbits(c):
    o = glow(0, c[1], size='80vmin', o='44')
    for i, (z, s, t, b) in enumerate(((96,18,-16,0),(126,27,-16,1),(160,39,-16,0),(200,56,-16,1),(246,80,-16,0))):
        q = f"rotate({t}deg) rotateX(68deg)"; o += square(i+1, svg(1000,1000,ring(500,500,480,c[1],1.1,.28)+ring(500,500,466,c[1],.7,.12)+comet(480,i*1.3,c[1],c[0],1.5,2.4-i*.2)+(comet(480,i*1.3+2.9,c[2],c[0],.7,1.7-i*.1) if b else '')), f'{z}vmin') + move(i+1, s, f"from {{ transform: {q} rotate(0); }} to {{ transform: {q} rotate(360deg); }}")
    return o
@bg('circuits', 'Circuit paths', 'Technical', 'fold fern slate terminal')
def circuits(c):
    q = random.Random(9); T = [[], [], []]
    for i in range(42):
        x, y = q.randrange(30,870,30), q.randrange(30,870,30); d = f'M{x} {y}'; s = f"<circle cx='{x}' cy='{y}' r='2.6' fill='K'/>"; h = q.random() < .5
        for _ in range(3):
            n = q.randrange(60,240,30)*q.choice((-1,1)); nx, ny = (x+n,y) if h else (x,y+n)
            if not (20 < nx < 880 and 20 < ny < 880): nx, ny = (x-n,y) if h else (x,y-n)
            x, y = min(max(nx,20),880), min(max(ny,20),880); d += f'L{x} {y}'; h = not h
        T[i%3].append(s + f"<path d='{d}' fill='none' stroke='K' stroke-width='1.1'/><circle cx='{x}' cy='{y}' r='3.6' fill='none' stroke='K' stroke-width='1.1'/>")
    img = lambda k, l, o: svg(900,900,f"<g opacity='{o}'>"+''.join(l).replace('K',k)+'</g>'); o = tile(0, img(c[1],sum(T,[]),.2), 900, 900)
    return o + ''.join(tile(i+1, img((c[1],c[0],c[1])[i],T[i],.6), 900, 900) + pulse(i+1, 5+i, 0, 1, -i*3.3) for i in range(3))
@bg('globe', 'Global network', 'Technical', 'fold slate airmail midnight aurora')
def globe(c):
    q = random.Random(11); pts = []
    for la in range(4, 90, 4):
        r = 470*math.sin(math.radians(la)); n = max(6, int(la*1.5))
        for j in range(n):
            a = j/n*TAU
            if math.sin(a*3+la/14)+math.sin(la/8-a*2)+.6*math.sin(a*7) > .15: pts.append(pol(r,a))
    ball = '<defs>'+rg('a',(.7,c[1],.03),(.95,c[1],.22),(1,c[1],.5))+'</defs>'+circ(500,500,470,'#000',.35)+circ(500,500,470,'url(#a)')+''.join(circ(x,y,1.7,c[1],.6) for x, y in pts)
    def links(seed):
        r = random.Random(seed); o = ''
        for _ in range(9):
            (x, y), (u, v) = r.sample(pts, 2); m, n = (x+u)/2, (y+v)/2; f = 1.28; o += line(f'M{x:.0f} {y:.0f}Q{500+(m-500)*f:.0f} {500+(n-500)*f:.0f} {u:.0f} {v:.0f}', c[0], 1.1, .6) + circ(x,y,3,c[0]) + circ(u,v,3,c[0]) + circ(x,y,8,c[1],.25) + circ(u,v,8,c[1],.25)
        return svg(1000,1000,o)
    turn = lambda i, img, s=None: square(i, img, '170vmin', y='100%') + (move(i, 140, "to { transform: rotate(360deg); }") if s is None else f"{L[i]} {{ animation: m-1 140s linear infinite, n-{i} 6s ease-in-out {s}s infinite; will-change: transform, opacity; }}\n@keyframes n-{i} {{ 0%, 100% {{ opacity: 0; }} 40%, 60% {{ opacity: 1; }} }}\n")
    return sky(0, 3, c, 55) + turn(1, svg(1000,1000,ball)) + turn(2, links(1), 0) + turn(3, links(5), -2) + turn(4, links(9), -4)
@bg('hexagons', 'Hexagon mesh', 'Technical', 'fold aurora terminal moo')
def hexagons(c):
    cell = lambda x, y, r: 'M'+'L'.join(f'{x+r*math.sin(i*math.pi/3):.1f} {y-r*math.cos(i*math.pi/3):.1f}' for i in range(6))+'z'; W, H = 69.28*8, 120*4; pts = [(x*69.28+(34.64 if y%2 else 0), y*60) for y in range(9) for x in range(9)]; q = random.Random(4)
    inner = [p for p in pts if 40 < p[0] < W-40 and 45 < p[1] < H-45]; q.shuffle(inner); o = tile(0, svg(round(W),H,line(''.join(cell(x,y,40) for x, y in pts),c[1],1,.2)), round(W), H)
    for i in range(3): o += tile(i+1, svg(round(W),H,P(''.join(cell(x,y,38) for x, y in inner[i*6:i*6+6]),c[1],c[1],1,.16,.6)), round(W), H) + pulse(i+1, 5+i, 0, 1, -i*3)
    return glow(4, c[1], size='110vmin', o='2a') + o
@bg('helix', 'Helix', 'Technical', 'fold fern aurora coral')
def helix(c):
    def dna(w, h, amp, n, r, o):
        s = ''
        for i in range(n):
            x = (i+.5)*w/n; t = TAU*i/n*2; y, z = amp*math.sin(t), math.cos(t); s += line(f'M{x:.0f} {h/2+y:.0f}V{h/2-y:.0f}', c[1], .8, .16*o) + ''.join(circ(x,h/2+u,r*(1+.45*d),k,round((.5+.4*d)*o,2)) for u, d, k in ((y,z,c[1]),(-y,-z,c[0])))
        return svg(w, h, s)
    at = lambda i, l, r: f"{L[i]} {{ left: {l}px; right: {r}px; }}\n"
    return glow(0, c[1], size='130vmin', o='2a') + strip(1, dna(720,180,60,60,1.5,.5), 720, 180, 1, 60, 'top: 6vh;', 'rotate(-14deg)') + strip(2, dna(1100,340,130,84,2.6,.9), 1100, 340, -1, 60, 'top: calc(58% - 170px);', 'rotate(-14deg)') + at(1,-820,-100) + at(2,-100,-1200)
@bg('tunnel', 'Tunnel', 'Technical', 'slate terminal aurora fold')
def tunnel(c):
    f = lambda k, o: svg(1000,1000,f"<rect x='30' y='30' width='940' height='940' rx='150' fill='none' stroke='{k}' stroke-width='1.6' stroke-opacity='{o}'/><rect x='62' y='62' width='876' height='876' rx='132' fill='none' stroke='{k}' stroke-width='.8' stroke-opacity='{o*.45:.2f}'/>")
    return ''.join(square(i, f(c[1] if i%3 else c[0], .8), '130vmax') + move(i, 18, "0% { transform: scale(.04) rotate(0); opacity: 0; } 20% { opacity: .6; } 75% { opacity: .8; } 100% { transform: scale(1.7) rotate(50deg); opacity: 0; }", 'cubic-bezier(.5,.05,.85,.6) infinite', -i*3) for i in range(6))
@bg('instrument', 'Instrument', 'Technical', 'slate midnight airmail terminal')
def instrument(c):
    ticks = lambda r, n, a, b, m: ''.join(line('M{:.1f} {:.1f}L{:.1f} {:.1f}'.format(*pol(r,i*TAU/n),*pol(r-(a if i%m else b),i*TAU/n)), c[1], 1, .3 if i%m else .75) for i in range(n))
    A = ring(500,500,480,c[1],1,.35)+ticks(480,180,8,20,15); B = ''.join(arc(470,a,a+l,k,w,o) for a, l, k, w, o in ((0,1.1,c[1],5,.35),(1.5,.4,c[0],2,.7),(2.4,1.7,c[1],1.5,.5),(4.6,.9,c[2],3,.4))); D = ring(500,500,474,c[1],1,.22,"stroke-dasharray='2 12'")+comet(474,0,c[1],c[0],.9,2)
    return glow(0, c[1], size='100vmin', o='26') + spin(1, svg(1000,1000,A), '118vmin', 120) + spin(2, svg(1000,1000,B), '134vmin', 70, back=True) + spin(3, svg(1000,1000,D), '152vmin', 34) + spin(4, svg(1000,1000,A), '184vmin', 200, back=True) + spin(5, svg(1000,1000,B), '206vmin', 150)
@bg('neural', 'Neural network', 'Technical', 'fold aurora fern slate')
def neural(c):
    q = random.Random(21); N = [(x*110+q.uniform(-36,36)+55, y*110+q.uniform(-36,36)+55) for x in range(14) for y in range(9)]; E = [(a,b) for i, a in enumerate(N) for b in N[i+1:] if math.dist(a,b) < 142]
    far = lambda e: math.dist(((e[0][0]+e[1][0])/2,(e[0][1]+e[1][1])/2),(770,495)); E.sort(key=far); seg = lambda l: ''.join(f'M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}' for a, b in l)
    o = still(0, svg(1540,990,line(seg(E),c[1],.9,.2)+''.join(circ(x,y,q.choice((1.8,2.4,3.2)),c[1],.6) for x, y in N)), more='scale: 1.06;'); n = len(E)//5+1
    for i in range(5): l = E[i*n:(i+1)*n]; o += still(i+1, svg(1540,990,line(seg(l[::2]),c[0],1.1,.6)+''.join(circ(*a,3,c[0],.9) for a, b in l[::3])), more='scale: 1.06;') + move(i+1, 7, "0%, 45%, 100% { opacity: 0; } 18% { opacity: .85; }", 'ease-in-out infinite', i*.7-7)
    return o
# ========== music ==========
@bg('spectrum', 'Spectrum', 'Music', 'slate terminal confetti fern fold')
def spectrum(c):
    n = 120; q = random.Random(6); T = [[] for _ in range(6)]
    for i in range(n): T[(i*5+i//6)%6].append((i, (.25+.75*abs(math.sin(i*.21)*math.cos(i*.083)))*q.uniform(.6,1)))
    o = ''
    for i, bars in enumerate(T):
        img = svg(1440,600,'<defs>'+lg('e',(0,c[1],.05),(.5,c[0],.85),(1,c[1],.05),d="gradientUnits='userSpaceOnUse' x1='0' y1='30' x2='0' y2='570'")+"</defs><path fill='url(#e)' d='"+''.join(f'M{b*12+4} {300-250*h:.0f}h3V{300+250*h:.0f}h-3z' for b, h in bars)+"'/>")
        t = [round(q.uniform(.35,1),2) for _ in range(5)]; o += still(i, img, '50% 50%', '100% 100%', 'left: 0; right: 0; top: 14vh; height: 72vh;') + move(i, round(6+i*.7,2), ' '.join(f'{j*20}% {{ transform: scaleY({(t+t[:1])[j]}); }}' for j in range(6)), 'ease-in-out infinite')
    return o
@bg('soundwave', 'Sound wave', 'Music', 'fold slate aurora midnight coral')
def soundwave(c):
    def waves(n, w, h, f, k, o): return svg(w, h, ''.join(line(curve(lambda a: h/2+f(a,i/n),w), k, 1.1 if i else 1.8, o*(1-i/n)**1.3) for i in range(n)))
    A = waves(16,1500,460,lambda a, t: 170*(1-t*1.7)*math.sin(3*a)*(.55+.45*math.cos(a)),c[1],.75); B = waves(12,1100,460,lambda a, t: 110*(1-t*1.6)*math.sin(4*a+.8)*(.5+.5*math.cos(2*a)),c[0],.5)
    return glow(0, c[1], size='140vmin', o='2c') + strip(1, A, 1500, 460, -1, 42, 'top: calc(50% - 230px);') + strip(2, B, 1100, 460, 1, 50, 'top: calc(50% - 230px);')
@bg('grooves', 'Vinyl grooves', 'Music', 'slate coral midnight moo')
def grooves(c):
    r = ''.join(ring(500,500,60+i*4.4,c[0],.7,(.05,.09,.05,.13,.06,.2)[i%6] if i%31 else .32) for i in range(100)); W = '260vmin'
    sheen = f"conic-gradient(from 20deg, {c[0]}00 0 4%, {c[0]}30 9%, {c[0]}00 15% 27%, {c[1]}22 33%, {c[0]}00 39% 54%, {c[0]}30 59%, {c[0]}00 65% 77%, {c[1]}22 83%, {c[0]}00 89%)"
    return square(0, "radial-gradient(closest-side, #000c 99%, #0000)", W, '12%', '96%') + square(1, svg(1000,1000,r), W, '12%', '96%') + square(2, sheen, '254vmin', '12%', '96%', 'border-radius: 50%;') + move(2, 9, "from { transform: rotate(-7deg); opacity: .7; } to { transform: rotate(7deg); opacity: 1; }", 'ease-in-out infinite alternate') + spin(3, svg(1000,1000,arc(300,0,.5,c[0],1,.35)+arc(410,2.4,3,c[0],1,.3)+arc(220,4,4.8,c[1],1,.4)), W, 30, '12%', '96%')
@bg('strings', 'Strings', 'Music', 'coral midnight airmail moo')
def strings(c):
    o = ''
    for i in range(6):
        n, amp, W = (1,2,1,2,3,2)[i], (30,20,24,26,12,18)[i], 1500+i*70; img = svg(W,120,''.join(line(curve(lambda a: 60+m*amp*math.sin(a*n)*(.7+.3*math.cos(a)),W,15),c[0] if m == 1 else c[1],1.5 if m == 1 else .9,(.85,.45,.3,.18)[j]) for j, m in enumerate((1,.72,.44,.16))))
        o += strip(i, img, W, 120, 1 if i%2 else -1, 26+i*5, f'top: calc({12+i*15}% - 60px);')
    return o
@bg('score', 'Sequencer', 'Music', 'moo midnight confetti slate')
def score(c):
    def roll(seed, w, n, o):
        q = random.Random(seed); s = ''; at = []
        for _ in range(n*4):
            x, y, l = q.randrange(0,w-260,20), q.randrange(12,900,24), q.choice((40,60,100,160,220))
            if len(at) < n and all(y != b or x > a+m+20 or a > x+l+20 for a, b, m in at): at.append((x,y,l)); s += box(x,y-2,l,4,c[1],round(o*q.uniform(.3,.8),2),2) + box(x+l-3,y-2,3,4,c[0],o,1)
        return svg(w, 912, s)
    return f"{L[0]} {{ inset: 0; background: linear-gradient({c[1]}14 1px, transparent 1px) 0 0 / 24px 24px, linear-gradient(90deg, {c[1]}1c 1px, transparent 1px) 50% 0 / 160px 160px; }}\n" + scroll(1, roll(3,1400,46,.55), 1400, 912, -1, 0, 60) + scroll(2, roll(8,1700,30,1), 1700, 912, -1, 0, 42) + f"{L[3]} {{ left: 18%; top: 0; bottom: 0; width: 1px; background: linear-gradient({c[0]}00, {c[0]}99, {c[0]}00); box-shadow: 0 0 24px 3px {c[1]}55; }}\n"
@bg('radial', 'Radial spectrum', 'Music', 'aurora confetti midnight terminal')
def radial(c):
    q = random.Random(7); n = 180; h = [(.3+.7*abs(math.sin(i/n*TAU*3)*math.cos(i/n*TAU*2+.6)))*q.uniform(.55,1) for i in range(n)]; o = glow(0, c[1], size='130vmin', o='33')
    for g_ in range(4): o += square(g_+1, svg(1000,1000,''.join(line('M{:.1f} {:.1f}L{:.1f} {:.1f}'.format(*pol(330,i*TAU/n),*pol(330+130*h[i],i*TAU/n)), c[0] if h[i] > .7 else c[1], 2.4, .35+.5*h[i]) for i in range(g_,n,4))), '132vmin') + move(g_+1, 5+g_*.8, "0%, 100% { transform: scale(1); } 30% { transform: scale(1.07); } 55% { transform: scale(.98); } 78% { transform: scale(1.04); }", 'ease-in-out infinite', -g_)
    return o + square(5, svg(1000,1000,ring(500,500,322,c[0],1,.5)), '132vmin')
@bg('stage', 'Stage light', 'Music', 'midnight confetti aurora coral')
def stage(c):
    o = f"{L[0]} {{ left: 0; right: 0; bottom: 0; height: 60vh; background: radial-gradient(60% 100% at 50% 100%, {c[1]}44, {c[1]}00); }}\n"
    for i, (x, a, b, s, k) in enumerate(((8,-24,-4,13,1),(30,-12,10,17,0),(52,14,-10,15,2),(74,-8,16,19,0),(94,6,26,14,1))): o += f"{L[i+1]} {{ left: calc({x}vw - 34vh); top: -6vh; width: 68vh; height: 128vh; background: conic-gradient(from 180deg at 50% 0, {c[k]}66, {c[k]}40 3deg, {c[k]}18 8deg, {c[k]}00 14deg 346deg, {c[k]}18 352deg, {c[k]}40 357deg, {c[k]}66); -webkit-mask: linear-gradient(#000, #0000 92%); mask: linear-gradient(#000, #0000 92%); transform-origin: 50% 0; }}\n" + move(i+1, s, f"from {{ transform: rotate({-a}deg); }} to {{ transform: rotate({-b}deg); }}", 'ease-in-out infinite alternate')
    return o
@bg('resonance', 'Resonance', 'Music', 'fern terminal slate aurora')
def resonance(c):
    T = [''] * 6
    for j in range(36):
        r = 18+j*13.4; n = round(TAU*r/9.5); T[j%6] += ring(500,500,r,c[0] if j%6 == 0 else c[1],2.7,.85,f"stroke-dasharray='0 {TAU*r/n:.3f}' stroke-linecap='round'")
    return ''.join(square(i, svg(1000,1000,T[i]), '150vmax') + move(i, 6, "0%, 100% { opacity: .12; } 30% { opacity: .9; }", 'ease-in-out infinite', i-6) for i in range(6))
# ========== moments ==========
def disc(k, n, lo, hi, seed, w, h, o):
    q = random.Random(seed); ks = sorted(set(k)); return svg(w, h, '<defs>'+''.join(rg(f'b{i}',(0,x,.5),(.84,x,.58),(.93,x,.74),(1,x,0)) for i, x in enumerate(ks))+'</defs>'+''.join(circ(q.uniform(hi,w-hi),q.uniform(hi,h-hi),q.uniform(lo,hi),f'url(#b{ks.index(q.choice(k))})',round(q.uniform(*o),2)) for _ in range(n)))
def wander(i, sec, x, y): return move(i, sec, f"from {{ transform: translate({-x}px, {-y}px); opacity: .7; }} to {{ transform: translate({x}px, {y}px); opacity: 1; }}", 'ease-in-out infinite alternate')
@bg('bokeh', 'City lights', 'Moments', 'fold slate airmail midnight coral confetti')
def bokeh(c):
    wide = lambda i, img, w, h: f"{L[i]} {{ inset: -90px; background: {img} 50% 50% / {w}px {h}px; }}\n"; k = (c[1],c[1],c[2],c[0])
    return wide(1, disc(k,26,8,22,3,900,800,(.1,.32)), 900, 800) + wander(1, 26, 40, 14) + wide(2, disc(k,16,28,58,5,1300,1000,(.08,.26)), 1300, 1000) + wander(2, 20, -60, 24) + wide(3, disc(k,7,80,130,8,1700,1200,(.05,.16)), 1700, 1200) + wander(3, 16, 80, -30)
@bg('rain', 'Rain at night', 'Moments', 'fold slate fern airmail')
def rain(c):
    def drops(seed, w, h, n, l, o, sw):
        q = random.Random(seed); return svg(w, h, ''.join(line(f'M{x} {y}v{l*.6:.0f}',c[1],sw,o*.4)+line(f'M{x} {y+l*.6:.0f}v{l*.4:.0f}',c[0],sw,o) for x, y in ((q.randint(3,w-3),q.randint(2,h-l-2)) for _ in range(n))))
    k = (c[1],c[2],c[0]); return f"{L[0]} {{ inset: 0; background: {disc(k,20,18,60,5,1400,1000,(.05,.2))} 50% 50% / 1400px 1000px; }}\n" + scroll(1, drops(1,500,520,46,34,.28,.8), 500, 520, 0, 1, 2.4, turn='rotate(7deg) scale(1.2)') + scroll(3, drops(4,820,760,26,70,.4,1.2), 820, 760, 0, 1, 1.9, turn='rotate(7deg) scale(1.2)')
@bg('trails', 'Light trails', 'Moments', 'slate midnight airmail coral')
def trails(c):
    def road(seed, side, k):
        q = random.Random(seed); o = ''
        for _ in range(34):
            a = math.radians(q.uniform(8,62)); a = a if side else math.pi-a; d = q.uniform(30,440); (x, y), (u, v) = pol(d,a), pol(min(d*q.uniform(1.25,1.9),500),a); o += line(f'M{x:.0f} {y:.0f}L{u:.0f} {v:.0f}', k, round(.4+d/260,2), q.uniform(.25,.85))
        return svg(1000,1000,o)
    far = f"{L[0]} {{ left: 0; right: 0; top: 20vh; height: 50vh; background: radial-gradient(50% 50% at 50% 50%, {c[1]}55, {c[1]}00); }}\n"; o = far
    for i in range(4): o += square(i+1, road(i,i%2,c[0] if i%2 else c[2]), '210vmax', y='45%') + move(i+1, 6, f"0% {{ transform: scale({'.06' if i%2 else '1.3'}); opacity: 0; }} 25%, 70% {{ opacity: .9; }} 100% {{ transform: scale({'1.3' if i%2 else '.06'}); opacity: 0; }}", ('cubic-bezier(.6,.05,.9,.5)' if i%2 else 'cubic-bezier(.1,.5,.4,.95)')+' infinite', -(i//2)*3-i*.4)
    return o
@bg('skyline', 'Skyline', 'Moments', 'slate airmail midnight fold')
def skyline(c):
    q = random.Random(12); W = 1600; T = ['','','']; x = 0; S = ''
    while x < W-20:
        w = q.randrange(42,112,7); w = min(w, W-x); h = int((90+230*abs(math.sin(x/W*math.pi*2.3+.5))**1.5)*q.uniform(.6,1.1)); S += box(x,360-h,w-(3 if q.random() < .4 else 0),h,'#000',round(q.uniform(.34,.5),2))
        for y in range(360-h+9,352,9):
            for a in range(x+6,x+w-9,7):
                if q.random() < .26: T[q.randrange(3)] += f'M{a} {y}h3v4h-3z'
        x += w
    at = 'left: 0; right: 0; bottom: 17vh; height: max(34vh, 22.5vw);'; img = lambda i: svg(W,360,f"<path fill='{(c[0],c[1],c[2])[i]}' fill-opacity='.8' d='{T[i]}'/>")
    o = f"{L[0]} {{ left: 0; right: 0; bottom: 17vh; height: 60vh; background: radial-gradient(70% 100% at 50% 100%, {c[1]}4d, {c[1]}00); }}\n" + still(1, svg(W,360,S), '50% 100%', 'cover', at)
    for i in range(3): o += still(i+2, img(i), '50% 100%', 'cover', at) + pulse(i+2, 6+i*2, .45, 1, -i*3)
    mirrored = svg(W,360,''.join(f"<path fill='{c[i]}' fill-opacity='.3' d='{T[i]}'/>" for i in range(3)))
    return o + f"{L[5]} {{ left: 0; right: 0; bottom: 0; height: 17vh; background: {mirrored} 50% 0 / cover no-repeat, linear-gradient(#0008, #0003); transform: scaleY(-1); -webkit-mask: linear-gradient(#0000, #000); mask: linear-gradient(#0000, #000); }}\n"
@bg('embers', 'Embers', 'Moments', 'midnight coral moo')
def embers(c):
    k = ('#ffb469','#ff8f4a','#ffd9a0'); lay = lambda i, img, w, h, s, x: scroll(i, img, w, h, 0, -1, s, f'left: -60px; right: -60px; top: -40px; bottom: {-h}px;') + f"{L[i]} {{ animation: m-{i} {s}s linear infinite, n-{i} {s/6:.1f}s ease-in-out infinite alternate; }}\n@keyframes n-{i} {{ from {{ translate: {-x}px 0; }} to {{ translate: {x}px 0; }} }}\n"
    return f"{L[0]} {{ left: 0; right: 0; bottom: 0; height: 70vh; background: radial-gradient(65% 100% at 50% 100%, #ff7a3055, #ff7a3000); }}\n" + pulse(0, 4, .65, 1) + lay(1, specks(3,k,46,700,800,.5,1.2,(.2,.6)), 700, 800, 44, 14) + lay(2, specks(6,k,30,900,1000,.9,2,(.4,.9)), 900, 1000, 30, -24) + lay(3, disc(k,8,5,12,2,1300,1100,(.1,.3)), 1300, 1100, 22, 36)
@bg('sunlight', 'Morning light', 'Moments', 'fern airmail coral moo')
def sunlight(c):
    ray = lambda s: f"conic-gradient(from {s}deg at 0 0, " + ', '.join(f"{c[1] if i%2 else c[0]}00 {i*7}deg, {c[1] if i%2 else c[0]}{o} {i*7+3}deg" for i, o in enumerate(('26','14','33','1c','2b','12','22'))) + f", {c[1]}00 52deg)"
    lay = lambda i, s: f"{L[i]} {{ left: -12vw; top: -22vh; width: 150vmax; height: 150vmax; background: {ray(s)}; -webkit-mask: radial-gradient(circle at 0 0, #000, #0000 88%); mask: radial-gradient(circle at 0 0, #000, #0000 88%); transform-origin: 0 0; }}\n"
    return glow(0, c[0], '0% 0%', '110vmax', '3a') + lay(1, 106) + move(1, 18, "from { transform: rotate(-3deg); opacity: .6; } to { transform: rotate(4deg); opacity: 1; }", 'ease-in-out infinite alternate') + lay(2, 112) + move(2, 23, "from { transform: rotate(5deg); opacity: 1; } to { transform: rotate(-4deg); opacity: .5; }", 'ease-in-out infinite alternate') + scroll(3, specks(4,(c[0],),40,900,900,.5,1.5,(.15,.6)), 900, 900, 1, -1, 90)
@bg('pulse', 'Heart rate', 'Moments', 'terminal coral fern slate')
def heart(c):
    W = 640; b = lambda x, m, s, h: h*math.exp(-((x-m)/s)**2); f = lambda x: 160-b(x,190,20,16)+b(x,252,7,18)-b(x,268,7,128)+b(x,284,7,34)-b(x,370,30,26); d = 'M'+'L'.join(f'{x} {f(x):.1f}' for x in range(0,W+1,4))
    o = f"{L[0]} {{ inset: 0; background: linear-gradient({c[1]}12 1px, transparent 1px) 50% 50% / 32px 32px, linear-gradient(90deg, {c[1]}12 1px, transparent 1px) 50% 50% / 32px 32px; }}\n" + f"{L[1]} {{ left: 0; right: 0; top: calc(50% - 160px); height: 320px; background: {svg(W,320,line(d,c[1],1.2,.32))} 50% 0 / {W}px 320px; }}\n"
    return o + f"{L[2]} {{ inset: calc(50% - 160px) 0 auto; height: 320px; background: {svg(W,320,line(d,c[1],7,.16)+line(d,c[0],1.9,1))} 50% 0 / {W}px 320px; -webkit-mask: linear-gradient(90deg, #0000, #000 97%, #0000) 0 0 / 50% 100% no-repeat; mask: linear-gradient(90deg, #0000, #000 97%, #0000) 0 0 / 50% 100% no-repeat; animation: m-2 6s linear infinite; }}\n@keyframes m-2 {{ from {{ -webkit-mask-position: -100% 0; mask-position: -100% 0; }} to {{ -webkit-mask-position: 200% 0; mask-position: 200% 0; }} }}\n"
@bg('drift', 'Colour drift', 'Moments', 'fold fern slate aurora coral confetti')
def colour(c):
    o = ''
    for i, (x, y, s, k, a, t) in enumerate(((10,14,95,1,'70',26),(84,24,85,2,'55',32),(70,92,105,1,'5c',29),(22,88,80,2,'4a',37))): o += square(i, f"radial-gradient(closest-side, {c[k]}{a}, {c[k]}{int(a,16)//3:02x} 50%, {c[k]}00)", f'{s}vmax', f'{x}%', f'{y}%') + move(i, t, f"from {{ transform: translate({(-9,8,-8,10)[i]}vw, {(-6,8,5,-8)[i]}vh) scale(.9); }} to {{ transform: translate({(12,-14,10,-9)[i]}vw, {(12,-9,-12,9)[i]}vh) scale(1.15); }}", 'ease-in-out infinite alternate')
    return o
# ========== nature ==========
@bg('mountains', 'Misty mountains', 'Nature', 'fold fern slate airmail aurora midnight')
def mountains(c):
    o = glow(0, c[0], '68% 34%', '90vmin', '3d')
    for i, (y, a, k, al, s) in enumerate(((90,60,c[1],.2,240),(120,66,c[1],.3,190),(130,60,'#000',.3,140),(170,48,'#000',.42,100))):
        q = random.Random(i+3); H = [(n, a*q.uniform(.5,1)/n**.95, q.uniform(0,TAU)) for n in (1,2,3,5,8,13,21,34)]; W = 1800; d = f'M0 420' + ''.join(f'L{x} {y+30-sum(m*math.sin(n*x/W*TAU+p) for n, m, p in H)*.62:.0f}' for x in range(0,W+1,12)) + 'V420z'
        img = svg(W,420,'<defs>'+lg('m',(0,k,al),(.75,k,al*.35),(1,k,0 if i < 3 else al*.5))+f"</defs><path d='{d}' fill='url(#m)'/>"); o += strip(i+1, img, W, 420, -1, s, f'bottom: {(17,9,1,-9)[i]}vh;')
    return o + f"{L[5]} {{ left: -20%; right: -20%; bottom: 8vh; height: 34vh; background: radial-gradient(50% 50% at 30% 50%, {c[0]}26, {c[0]}00), radial-gradient(45% 40% at 75% 60%, {c[0]}20, {c[0]}00); }}\n" + move(5, 40, "from { transform: translateX(-8%); } to { transform: translateX(8%); }", 'ease-in-out infinite alternate')
@bg('sea', 'Night sea', 'Nature', 'fold airmail slate midnight')
def sea(c):
    o = f"{L[0]} {{ left: 0; right: 0; top: 10vh; height: 80vh; background: radial-gradient(50% 50% at 50% 50%, {c[1]}4d, {c[1]}00); }}\n"
    for i in range(5):
        W = 1400+i*130; h = 150+i*20; n = 7-i; q = random.Random(i); img = svg(W,h,''.join(line(curve(lambda a: 26+j*(h-60)/n+(5+i*2.4)*math.sin((4-i//2)*a+p)+(2+i)*math.sin(7*a+p*2),W,14),c[0] if j%3 == 0 else c[1],round(.7+i*.16,2),.2+.09*i) for j in range(n) for p in [q.uniform(0,TAU)]))
        o += strip(i+1, img, W, h, 1 if i%2 else -1, 70-i*8, f'top: calc(50vh + {(0,7,15,25,37)[i]}vh);') + f"{L[i+1]} {{ animation: m-{i+1} {70-i*8}s linear infinite, n-{i+1} {5+i*.6}s ease-in-out infinite alternate; }}\n@keyframes n-{i+1} {{ from {{ translate: 0 {-4-i*2}px; }} to {{ translate: 0 {4+i*2}px; }} }}\n"
    return o
@bg('ripples', 'Still water', 'Nature', 'fern airmail aurora fold')
def ripples(c):
    img = svg(1000,400,''.join(f"<ellipse cx='500' cy='200' rx='{r}' ry='{r*.36:.0f}' fill='none' stroke='{c[0] if j == 0 else c[1]}' stroke-width='1.5' stroke-opacity='{(.9,.55,.35,.2)[j]}'/>" for j, r in enumerate((490,420,340,250)))); o = f"{L[0]} {{ inset: 0; background: linear-gradient({c[1]}00 35%, {c[1]}30); }}\n"
    for i, (x, y, w) in enumerate(((16,30,60),(82,22,48),(74,78,80),(20,84,70),(50,56,95))): o += f"{L[i+1]} {{ left: calc({x}% - {w/2}vmax); top: calc({y}% - {w/5}vmax); width: {w}vmax; height: {w*.4:.1f}vmax; background: {img} center / 100% 100% no-repeat; }}\n" + move(i+1, 11, "0% { transform: scale(.02); opacity: 0; } 10% { opacity: .9; } 100% { transform: scale(1); opacity: 0; }", 'cubic-bezier(.15,.5,.5,1) infinite', -i*2.2-1)
    return o
@bg('veils', 'Northern sky', 'Nature', 'aurora fern midnight slate')
def veils(c):
    def band(seed, k, W=1600, H=700):
        q = random.Random(seed); f = lambda x: 430+70*math.sin(x/W*TAU+seed)+34*math.sin(x/W*TAU*2+seed*2)+14*math.sin(x/W*TAU*5); g_ = lambda x: .55+.25*math.sin(x/W*TAU*3+seed)+.2*math.sin(x/W*TAU*11+seed); s = 10
        return svg(W, H, '<defs>'+lg('v',(0,k,0),(.55,k,.28),(.93,k,.75),(1,k,0),d="x1='0' x2='0' y1='0' y2='1'")+'</defs>'+''.join(f"<rect x='{x}' y='{f(x)-330-60*g_(x):.0f}' width='{s+.6}' height='{330+60*g_(x):.0f}' fill='url(#v)' opacity='{max(.08,g_(x))*.62:.2f}'/>" for x in range(0,W,s)))
    return sky(0, 8, c, 80) + strip(1, band(1,c[1]), 1600, 700, -1, 110, 'top: -12vh;') + strip(2, band(4,c[2]), 1600, 700, 1, 140, 'top: -4vh;') + ''.join(f"{L[i]} {{ animation: m-{i} {s}s linear infinite, n-{i} {8+i*3}s ease-in-out infinite alternate; }}\n@keyframes n-{i} {{ from {{ opacity: .5; }} to {{ opacity: 1; }} }}\n" for i, s in ((1,110),(2,140)))
@bg('fireflies', 'Fireflies', 'Nature', 'fern aurora midnight moo')
def fireflies(c):
    q = random.Random(5); d = '<defs>'+rg('f',(0,c[0],1),(.1,c[2],.9),(.3,c[2],.22),(1,c[2],0))+'</defs>'; o = glow(0, c[1], '50% 100%', '130vmax', '33')
    for i in range(4): o += f"{L[i+1]} {{ inset: -120px; background: {svg(1000,900,d+''.join(circ(q.uniform(40,960),q.uniform(40,860),q.choice((8,11,16)),'url(#f)') for _ in range(10)))} {i*170}px {i*90}px / 1000px 900px; }}\n" + move(i+1, 20+i*4, f"0%, 100% {{ transform: translate(0, 0); opacity: .1; }} 25% {{ transform: translate({40-i*20}px, -34px); opacity: .9; }} 50% {{ transform: translate({70-i*45}px, {10+i*12}px); opacity: .2; }} 75% {{ transform: translate({20-i*20}px, {50-i*20}px); opacity: 1; }}", 'ease-in-out infinite', -i*6)
    return o
@bg('contours', 'Contour lines', 'Nature', 'fern airmail slate coral')
def contours(c):
    def nest(seed, n, k, o):
        q = random.Random(seed); H = [(m, q.uniform(.03,.13)/m**.4, q.uniform(0,TAU)) for m in (2,3,4,5,7)]; s = ''
        for j in range(n):
            r = 22+j*(470/n); s += line('M'+'L'.join('{:.0f} {:.0f}'.format(*pol(r*(1+sum(a*math.sin(m*t+p+j*.045*m) for m, a, p in H)),t)) for t in (i*TAU/90 for i in range(90)))+'z', k, .9 if j%5 else 1.5, o*(1 if j%5 == 0 else .55))
        return svg(1000,1000,s)
    return spin(0, nest(4,30,c[1],.5), '210vmax', 260, '22%', '70%') + spin(1, nest(9,16,c[0],.28), '120vmax', 200, '92%', '8%', back=True) + glow(2, c[1], '22% 70%', '100vmax', '26')
@bg('startrails', 'Star trails', 'Nature', 'slate airmail midnight aurora')
def startrails(c):
    def sky_(seed, n, lo, hi, o):
        q = random.Random(seed); return svg(1000,1000,''.join(arc(r,a,a+q.uniform(lo,hi),q.choice((c[0],c[0],c[1],c[2])),round(q.uniform(.4,1.1),2),q.uniform(*o)) for r, a in ((490*math.sqrt(q.uniform(.0006,1)),q.uniform(0,TAU)) for _ in range(n))))
    return glow(0, c[1], '50% 110%', '150vmax', '3a') + spin(1, sky_(1,230,.25,.8,(.15,.5)), '260vmax', 200, '64%', '30%') + spin(2, sky_(5,70,.15,.5,(.5,.95)), '260vmax', 200, '64%', '30%')
# ========== abstract ==========
@bg('silk', 'Silk', 'Abstract', 'fold fern coral aurora confetti airmail')
def silk(c):
    def cloth(n, W, H, a, b, p, k): return svg(W, H, ''.join(line(curve(lambda x: H/2+a*math.sin(x+t*2.2+p)+b*math.sin(2*x-t*3+p)+(t-.5)*120*math.sin(x+p*2),W,20), k, .9, .12+.55*math.sin(math.pi*t)**2) for t in (i/(n-1) for i in range(n))))
    return glow(0, c[1], '40% 60%', '150vmin', '2c') + strip(1, cloth(38,1800,640,120,50,.4,c[1]), 1800, 640, -1, 80, 'top: calc(50% - 300px);', 'rotate(-6deg) scale(1.1)') + strip(2, cloth(26,1500,560,90,60,2.2,c[0]), 1500, 560, 1, 95, 'top: calc(50% - 280px);', 'rotate(8deg) scale(1.1)')
@bg('dots', 'Dot field', 'Abstract', 'fold slate terminal confetti moo')
def dots(c):
    T = [''] * 6; n = 24
    for y in range(n):
        for x in range(n): T[int(((x+y)/n*6+.9*math.sin(x/n*TAU))%6)] += circ(x*24+12,y*24+12,1.9,c[1])
    return ''.join(tile(i, svg(576,576,T[i]), 576, 576) + move(i, 9, "0%, 100% { opacity: .14; } 35% { opacity: .95; }", 'ease-in-out infinite', i*1.5-9) for i in range(6))
@bg('facets', 'Facets', 'Abstract', 'fold coral aurora slate confetti')
def facets(c):
    q = random.Random(17); X, Y = 11, 7; p = {(x,y): (x*160+(q.uniform(-52,52) if 0 < x < X else 0), y*160+(q.uniform(-52,52) if 0 < y < Y else 0)) for x in range(X+1) for y in range(Y+1)}; tri = [t for x in range(X) for y in range(Y) for t in (((x,y),(x+1,y),(x,y+1)),((x+1,y),(x+1,y+1),(x,y+1)))]; d = lambda t: 'M'+'L'.join(f'{p[v][0]:.0f} {p[v][1]:.0f}' for v in t)+'z'
    o = still(0, svg(1760,1120,''.join(P(d(t),c[1] if q.random() < .7 else '#000',o=round(q.uniform(.02,.17),2)) for t in tri)+line(''.join(map(d,tri)),c[0],.6,.1))); q.shuffle(tri)
    for i in range(4): o += still(i+1, svg(1760,1120,''.join(P(d(t),(c[1],c[0],c[2],c[1])[i],o=round(q.uniform(.08,.2),2)) for t in tri[i*22:i*22+22]))) + pulse(i+1, 7+i*1.5, 0, 1, -i*4)
    return o
@bg('glass', 'Glass panes', 'Abstract', 'fold aurora coral confetti slate')
def glass(c):
    o = square(0, f"radial-gradient(closest-side, {c[1]}66, {c[1]}00)", '110vmax', '24%', '30%')
    for i, (x, y, w, h, r, s) in enumerate(((4,8,34,52,-14,24),(66,-6,30,58,-14,30),(76,50,34,44,-14,26),(14,58,30,46,-14,34),(42,34,40,60,-14,38))): o += f"{L[i+1]} {{ left: {x}vw; top: {y}vh; width: {w}vw; height: {h}vh; border-radius: 28px; border: 1px solid {c[0]}40; background: linear-gradient(135deg, {c[0]}26, {c[1]}0f 45%, {c[2]}1c); box-shadow: 0 30px 70px #0004; }}\n" + move(i+1, s, f"from {{ transform: rotate({r}deg) translate({(-20,24,-26,22,-14)[i]}px, {(26,-30,24,-26,18)[i]}px); }} to {{ transform: rotate({r}deg) translate({(24,-20,22,-28,18)[i]}px, {(-28,30,-26,24,-20)[i]}px); }}", 'ease-in-out infinite alternate')
    return o
@bg('blueprint', 'Blueprint', 'Abstract', 'fold airmail slate terminal')
def blueprint(c):
    f = f"linear-gradient({c[1]}26 1px, transparent 1px) 0 0 / 120px 120px, linear-gradient(90deg, {c[1]}26 1px, transparent 1px) 0 0 / 120px 120px, linear-gradient({c[1]}12 1px, transparent 1px) 0 0 / 24px 24px, linear-gradient(90deg, {c[1]}12 1px, transparent 1px) 0 0 / 24px 24px"
    a = ''.join(ring(500,500,r,c[0],1.2,o) for r, o in ((430,.6),(300,.4),(120,.55)))+ring(500,500,365,c[1],1,.6,"stroke-dasharray='14 8'")+''.join(line('M{:.0f} {:.0f}L{:.0f} {:.0f}'.format(*pol(120,i*TAU/8),*pol(430,i*TAU/8)),c[1],1,.35)+ring(*pol(365,i*TAU/8+.39),22,c[0],1.1,.5) for i in range(8))
    b = ''.join(line('M'+'L'.join('{:.0f} {:.0f}'.format(*pol(r,i*TAU/n+s)) for i in range(n))+'z',c[0],1.2,o) for r, n, s, o in ((440,6,0,.55),(381,6,.5236,.35),(330,6,0,.3)))+ring(500,500,440,c[1],1,.4)+ring(500,500,286,c[1],1,.5,"stroke-dasharray='3 6'")+P('M20 500H980M500 20V980',s=c[1],w=1,so=.35)
    return f"{L[0]} {{ inset: -120px; background: {f}; }}\n" + move(0, 40, "from { transform: translate(0, 0); } to { transform: translate(120px, 120px); }") + spin(1, svg(1000,1000,a), '92vmin', 110, '12%', '72%') + spin(2, svg(1000,1000,b), '74vmin', 140, '90%', '24%', back=True)
@bg('diagonals', 'Diagonals', 'Abstract', 'fold slate coral moo confetti')
def diagonals(c):
    def lines(seed, W, H, n, o):
        q = random.Random(seed); return svg(W, H, '<defs>'+lg('l',(0,c[1],0),(.8,c[1],.7),(1,c[0],1),d="x1='0' x2='1' y1='0' y2='0'")+'</defs>'+''.join(f"<rect x='{q.randrange(0,W-420)}' y='{y}' width='{q.randrange(120,420)}' height='{q.choice((1,1.5,2.5))}' fill='url(#l)' opacity='{o*q.uniform(.4,1):.2f}'/>" for y in (int((i+.5)*H/n) for i in range(n))))
    big = lambda i: f"{L[i]} {{ left: -60vmax; right: -60vmax; top: -60vmax; bottom: -60vmax; }}\n"; t = 'rotate(-32deg)'
    return f"{L[0]} {{ inset: -60vmax; background: repeating-linear-gradient({c[1]}16 0 1px, transparent 1px 40px); transform: {t}; }}\n" + scroll(1, lines(2,1200,640,16,.6), 1200, 640, 1, 0, 34, turn=t) + big(1) + scroll(2, lines(5,1700,800,10,1), 1700, 800, 1, 0, 26, turn=t) + big(2)
