#!/usr/bin/env python3
"""Winter sign-in scenes with a day (theme.css) and a night (dark.css) version. CSS only.
Back to front: B sky with sun or moon, CB clouds / stars / northern lights, RB landscape, RA far snow, CA middle snow, A near snow."""
import math, random
from scenes import svg, S, B, A, CB, CA, RB, RA, SIX, AIR
FLAKE = "<path id='f' d='" + ''.join("M0 0L{:.2f} {:.2f}".format(10*math.cos(a), 10*math.sin(a)) + ''.join("M{:.2f} {:.2f}L{:.2f} {:.2f}".format(d*math.cos(a), d*math.sin(a), d*math.cos(a)+l*math.cos(a+s), d*math.sin(a)+l*math.sin(a+s)) for d,l in ((4,2.6),(6.8,2.4)) for s in (1,-1)) for a in (i*math.pi/3 for i in range(6))) + "' fill='none' stroke-linecap='round'/>"
def flake(x, y, r, rot, k='#fff', o=1, w=1.1): return f"<use href='#f' transform='translate({x:.0f} {y:.0f}) rotate({rot}) scale({r/10:.2f})' stroke='{k}' stroke-opacity='{o}' stroke-width='{w}'/>"
def grad(i, a, b, oa=1, ob=1): return f"<linearGradient id='{i}' x2='0' y2='1'><stop stop-color='{a}' stop-opacity='{oa}'/><stop offset='1' stop-color='{b}' stop-opacity='{ob}'/></linearGradient>"
# ---------- pieces of landscape, on a 1600 x 520 canvas; the sign-in box hides about x 530-1070 ----------
def hill(y, amp, ph, fill, n=1.3):
    f = lambda x: y + amp*math.sin(x/1600*2*math.pi*n+ph) + amp*.35*math.sin(x/1600*2*math.pi*n*2.3+ph*2)
    return "<path d='M0 520" + ''.join(f"L{x} {f(x):.0f}" for x in range(0,1601,40)) + f"L1600 520Z' fill='{fill}'/>", f
def pine(x, y, h, c, s):
    o = f"<path d='M{x-h*.03:.0f} {y-h*.1:.0f}h{h*.06:.0f}v{h*.1:.0f}h-{h*.06:.0f}z' fill='#4a3528'/>"
    for i in (2,1,0):
        t = y-h+i*h*.25; b = t+h*.4; w = h*(.13+.075*i); m = t+(b-t)*.55; v = w*.55
        o += f"<path d='M{x:.0f} {t:.0f}L{x+w:.0f} {b:.0f}Q{x:.0f} {b+h*.05:.0f} {x-w:.0f} {b:.0f}Z' fill='{c}'/><path d='M{x:.0f} {t:.0f}L{x+v:.0f} {m:.0f}l-{v*.5:.1f} {-h*.02:.1f}l-{v*.5:.1f} {h*.05:.1f}l-{v*.5:.1f} {-h*.05:.1f}l-{v*.5:.1f} {h*.02:.1f}Z' fill='{s}'/>"
    return o
def forest(r, f, n, lo, hi, c, s, gap=(0,0)):
    P = sorted((r.uniform(0,1600), r.uniform(lo,hi)) for _ in range(n)); return ''.join(pine(x, f(x)+6, h, c, s) for x,h in P if not gap[0] < x < gap[1])
def house(x, y, w, h, wall, snow, win, door='#5b3a29', rows=1, glow=False):
    rh = h*.62; o = f"<path d='M{x+w*.68:.0f} {y-h-rh*.95:.0f}h{w*.12:.0f}v{rh*.7:.0f}h-{w*.12:.0f}z' fill='#6d5148'/><path d='M{x+w*.66:.0f} {y-h-rh*.95-5:.0f}h{w*.16:.0f}v7h-{w*.16:.0f}z' fill='{snow}'/>"
    o += f"<path d='M{x} {y}V{y-h:.0f}L{x+w/2:.0f} {y-h-rh:.0f}L{x+w} {y-h:.0f}V{y}Z' fill='{wall}'/><path d='M{x-9} {y-h+7:.0f}L{x+w/2:.0f} {y-h-rh-2:.0f}L{x+w+9} {y-h+7:.0f}' fill='none' stroke='{snow}' stroke-width='13' stroke-linejoin='round' stroke-linecap='round'/>"
    ww = w*.2
    for j in range(rows):
        wy = y-h*.84+j*h*.46
        for wx in (x+w*.15, x+w*.65):
            if glow: o += f"<circle cx='{wx+ww/2:.0f}' cy='{wy+ww*.55:.0f}' r='{ww*1.5:.0f}' fill='url(#w)'/>"
            o += f"<path d='M{wx:.0f} {wy:.0f}h{ww:.0f}v{ww*1.1:.0f}h-{ww:.0f}z' fill='{win}'/><path d='M{wx+ww/2:.0f} {wy:.0f}v{ww*1.1:.0f}M{wx:.0f} {wy+ww*.55:.0f}h{ww:.0f}' stroke='#fff' stroke-opacity='.75' stroke-width='2'/><path d='M{wx-3:.0f} {wy+ww*1.1:.0f}h{ww+6:.0f}v4h-{ww+6:.0f}z' fill='{snow}'/>"
    return o + f"<path d='M{x+w*.42:.0f} {y}v-{h*.4:.0f}h{w*.17:.0f}v{h*.4:.0f}z' fill='{door}'/>"
def snowman(x, y, s, sh):
    return f"<g transform='translate({x} {y})'><path d='M-20 -58L-46 -76M-44 -75l-8 -1M-43 -74l-3 -8M20 -58L46 -74M44 -73l8 0M43 -72l4 -8' stroke='#5b3f2e' stroke-width='3.4' stroke-linecap='round'/>" + ''.join(f"<circle cy='{cy}' r='{r}' fill='{s}'/><path d='M{r*.35:.0f} {cy-r*.93:.0f}A{r} {r} 0 0 1 {-r*.5:.0f} {cy+r*.86:.0f}A{r*1.25:.0f} {r*1.25:.0f} 0 0 0 {r*.35:.0f} {cy-r*.93:.0f}Z' fill='{sh}'/>" for cy,r in ((-24,30),(-64,22),(-97,16))) + "<path d='M-15 -86Q0 -78 15 -86L15 -79Q0 -71 -15 -79Z' fill='#d23c43'/><path d='M7 -80l9 26l-9 2l-7 -26z' fill='#b52d35'/><path d='M-19 -108h38v5h-38zM-12 -132h24v25h-24z' fill='#2a2f3d'/><path d='M-12 -114h24v5h-24z' fill='#d23c43'/><path d='M0 -98l-19 5l19 1z' fill='#f0862d'/><g fill='#262b38'><circle cx='-6' cy='-101' r='2.2'/><circle cx='5' cy='-101' r='2.2'/><circle cy='-68' r='2.4'/><circle cy='-58' r='2.4'/></g></g>"
def peak(r, x, y, w, h, rock, shade, snow, snow2):
    t = y-h; l, rr = x-w/2, x+w/2; k = .52; zig = lambda x0,x1,yy,n: ''.join(f"L{x0+(x1-x0)*i/n:.0f} {yy+(-1)**i*h*.055+r.uniform(-3,3):.0f}" for i in range(1,n))
    a, b = x-w/2*k, x+w/2*k; yy = t+h*k; mid = x+w*.05
    return f"<path d='M{l:.0f} {y}L{x} {t}L{rr:.0f} {y}Z' fill='{rock}'/><path d='M{x} {t}L{rr:.0f} {y}H{x+w*.12:.0f}L{x-w*.02:.0f} {y-h*.45:.0f}L{x+w*.05:.0f} {y-h*.7:.0f}Z' fill='{shade}'/><path d='M{x} {t}L{a:.0f} {yy:.0f}{zig(a,mid,yy,5)}L{mid:.0f} {yy-h*.04:.0f}Z' fill='{snow}'/><path d='M{x} {t}L{mid:.0f} {yy-h*.04:.0f}{zig(mid,b,yy,4)}L{b:.0f} {yy:.0f}Z' fill='{snow2}'/>"
def lamp(x, y, night):
    g = f"<circle cx='{x}' cy='{y-150}' r='110' fill='url(#w)'/><path d='M{x-14} {y-140}L{x-80} {y+6}H{x+80}L{x+14} {y-140}Z' fill='url(#b)'/>" if night else ''
    return g + f"<path d='M{x-3} {y}V{y-134}h6V{y}zM{x-9} {y}h18v-14h-18z' fill='#2b3140'/><path d='M{x-13} {y-164}h26l-5 30h-16z' fill='{'#ffdf8e' if night else '#eef4fa'}' stroke='#2b3140' stroke-width='3'/><path d='M{x-18} {y-164}Q{x} {y-186} {x+18} {y-164}Z' fill='#fff'/>"
def postbox(x, y, snow):
    return f"<g transform='translate({x} {y})'><path d='M-7 0V-46H7V0Z' fill='#3a4152'/><rect x='-38' y='-128' width='76' height='88' rx='9' fill='#cf2e36'/><path d='M14 -128h15a9 9 0 0 1 9 9v70a9 9 0 0 1 -9 9h-15z' fill='#a82129'/><path d='M-26 -110h52v7h-52z' fill='#5e0f15'/><rect x='-19' y='-108' width='34' height='21' rx='1.5' fill='#fff' transform='rotate(-5)'/><path d='M-26 -110h52v5h-52z' fill='#8c1a21'/><rect x='-17' y='-78' width='34' height='23' rx='2' fill='none' stroke='#ffe3a6' stroke-width='2.4'/><path d='M-16 -77L0 -65L16 -77' fill='none' stroke='#ffe3a6' stroke-width='2.4'/><path d='M-45 -124Q-46 -140 -26 -142Q-10 -156 8 -147Q32 -152 38 -138Q48 -134 45 -123Q30 -117 18 -124Q4 -114 -10 -123Q-28 -115 -45 -124Z' fill='{snow}'/><path d='M-60 3Q-30 -18 0 -9Q34 -20 62 3Z' fill='{snow}'/></g>"
WIN = "<radialGradient id='w'><stop stop-color='#ffd98a' stop-opacity='.62'/><stop offset='1' stop-color='#ffb84d' stop-opacity='0'/></radialGradient>" + grad('b','#ffe2a0','#ffd98a',.34,0)
def land_hills(night):
    r = random.Random(5); c = dict(far='#24406b',mid='#3a5c8c',near='#7d9dc6',low='#486a9b',tree='#142c44',ts='#a9c4e4',snow='#dbe8f8',sh='#a9c0de') if night else dict(far='#b5d3ec',mid='#d5e7f6',near='#ffffff',low='#cfe2f3',tree='#2f6358',ts='#ffffff',snow='#ffffff',sh='#cfe0ef')
    o = f"<defs>{grad('n',c['near'],c['low'])}{grad('m',c['mid'],c['far'])}{WIN}</defs>"
    h, f = hill(215,48,.6,c['far'],1.1); o += h + forest(r,f,34,34,60,c['far'] if not night else '#1b3354',c['mid'])
    h, f = hill(312,36,2.7,"url(#m)",1.2); o += h + forest(r,f,24,80,135,c['tree'],c['ts'],(150,400))
    o += house(205,f(260)+14,120,62,'#8d3f36' if not night else '#4e2a31',c['snow'],'#ffd77d' if night else '#9cc4de',glow=night)
    h, f = hill(425,24,4.6,"url(#n)",.9); return o + h + snowman(1290,int(f(1290))+14,c['snow'],c['sh']) + ''.join(pine(x,f(x)+12,hh,c['tree'],c['ts']) for x,hh in ((60,215),(1452,190),(1545,245),(455,120),(1130,105)))
def land_peaks(night):
    r = random.Random(8); c = dict(r1='#1d3a4e',s1='#152c3e',w1='#6f97ad',w2='#4a7088',r2='#21475a',s2='#173546',w3='#c3dfe8',w4='#7ba3b5',tree='#0b2229',ts='#5d8b98',near='#8fb6c4',low='#3f6a7c',lake='#1c5563',lake2='#0f3440',shine='#8ff0dd') if night else dict(r1='#a5c6d4',s1='#92b7c7',w1='#eef7fa',w2='#d3e6ee',r2='#7fa7b8',s2='#668fa2',w3='#ffffff',w4='#d6e8ef',tree='#285a5c',ts='#f4fbfc',near='#ffffff',low='#cfe5ec',lake='#a9d5e0',lake2='#d9eff4',shine='#ffffff')
    o = f"<defs>{grad('n',c['near'],c['low'])}{grad('l',c['lake'],c['lake2'])}</defs>"
    for x,w,h in ((150,520,205),(620,560,235),(1010,480,200),(1450,560,240)): o += peak(r,x,350,w,h,c['r1'],c['s1'],c['w1'],c['w2'])
    for x,w,h in ((-20,480,250),(330,540,300),(1240,580,330),(1620,440,240)): o += peak(r,x,370,w,h,c['r2'],c['s2'],c['w3'],c['w4'])
    o += f"<path d='M0 362H1600V520H0Z' fill='url(#l)'/>" + ''.join(f"<path d='M{r.uniform(80,1450):.0f} {y}h{r.uniform(50,190):.0f}' stroke='{c['shine']}' stroke-opacity='{.5 if night else .8}' stroke-width='2' stroke-linecap='round'/>" for y in range(376,440,5))
    o += ''.join(pine(x,368+q,h,c['tree'],c['ts']) for x,h,q in sorted(((r.uniform(0,1600),r.uniform(34,66),r.uniform(0,5)) for _ in range(70)), key=lambda t:t[2]))
    h, f = hill(462,20,1.4,"url(#n)",1); return o + h + ''.join(pine(x,f(x)+14,hh,c['tree'],c['ts']) for x,hh in ((40,250),(128,180),(215,130),(470,105),(1165,120),(1385,150),(1475,215),(1568,270)))
def land_village(night):
    r = random.Random(3); c = dict(far='#26325a',near='#b8c6e6',low='#5d6f9f',snow='#e3eafa',tree='#17263f',ts='#a9bbdd') if night else dict(far='#c6d9ea',near='#ffffff',low='#dbe6f1',snow='#ffffff',tree='#3c6a59',ts='#ffffff')
    W_ = ('#5c2b36','#6b4a35','#2f4468','#6a5440','#3f3a5e','#592f3c') if night else ('#b8433f','#dba14f','#5f8fb5','#e0c394','#8a6f9e','#c2614a')
    o = f"<defs>{grad('n',c['near'],c['low'])}{WIN}</defs>"; h, f = hill(270,34,.4,c['far'],1.2); o += h + forest(r,f,40,36,70,'#1c2a4c' if night else '#a5c0d2',c['far'])
    win = '#ffd77d' if night else '#a9cfe6'
    for i,(x,w,hh,n) in enumerate(((-30,125,120,2),(108,105,82,1),(228,120,140,2),(362,108,92,1),(486,118,124,2),(1010,118,118,2),(1142,106,84,1),(1262,122,142,2),(1398,108,92,1),(1520,120,126,2))): o += house(x,418,w,hh,W_[i%6],c['snow'],win,rows=n,glow=night)
    o += f"<path d='M700 418V296H716L760 170L804 296H820V418Z' fill='{W_[2]}'/><path d='M708 300L760 160L812 300' fill='none' stroke='{c['snow']}' stroke-width='11' stroke-linejoin='round'/>"
    h, f = hill(418,11,2.2,"url(#n)",1); return o + h + pine(60,470,150,c['tree'],c['ts']) + pine(1545,478,175,c['tree'],c['ts']) + lamp(420,468,night) + lamp(1165,466,night) + postbox(255,492,c['snow']) + snowman(1370,488,c['snow'],'#b3c3e0' if night else '#cfe0ef')
# ---------- sky ----------
def moon(kind):
    g = "<defs><radialGradient id='g'><stop offset='.3' stop-color='#fff3cf' stop-opacity='.6'/><stop offset='.55' stop-color='#cfe0ff' stop-opacity='.16'/><stop offset='1' stop-color='#cfe0ff' stop-opacity='0'/></radialGradient></defs><circle cx='200' cy='200' r='200' fill='url(#g)'/>"
    if kind == 'crescent': return svg(400,400, g+"<defs><mask id='m'><circle cx='200' cy='200' r='74' fill='#fff'/><circle cx='230' cy='182' r='64' fill='#000'/></mask></defs><circle cx='200' cy='200' r='73' fill='#0e2834'/><circle cx='200' cy='200' r='74' fill='#fff6da' mask='url(#m)'/>")
    return svg(400,400, g+"<circle cx='200' cy='200' r='76' fill='#fff6da'/><g fill='#e3d5ad' fill-opacity='.6'><circle cx='176' cy='178' r='17'/><circle cx='222' cy='160' r='9'/><circle cx='228' cy='214' r='21'/><circle cx='184' cy='234' r='11'/><circle cx='151' cy='212' r='7'/><circle cx='206' cy='254' r='6'/></g>")
SUN = svg(400,400, "<defs><radialGradient id='g'><stop offset='.2' stop-color='#fffbe0' stop-opacity='.95'/><stop offset='.5' stop-color='#fff2b8' stop-opacity='.35'/><stop offset='1' stop-color='#fff2b8' stop-opacity='0'/></radialGradient></defs><circle cx='200' cy='200' r='200' fill='url(#g)'/><circle cx='200' cy='200' r='58' fill='#fffdf0'/>")
def stars(seed, n):
    r = random.Random(seed); return svg(900,600, ''.join(f"<circle cx='{r.randint(5,895)}' cy='{r.randint(5,595)}' r='{r.choice((.7,.9,1.2,1.7))}' fill='#fff' fill-opacity='{r.choice((.4,.6,.9))}'/>" for _ in range(n)))
def clouds():
    c = lambda x,y,s,o: f"<g transform='translate({x} {y}) scale({s})' fill='#fff' fill-opacity='{o}'><path d='M20 66a24 24 0 0 1 4 -47a36 36 0 0 1 66 -10a29 29 0 0 1 46 20a19 19 0 0 1 -2 37z'/></g>"
    return svg(1400,420, c(60,70,1.3,.75)+c(430,20,.8,.55)+c(760,130,1.1,.6)+c(1120,40,1.5,.75))
def aurora(cols=(('#a06bff','#4ff0b8'),('#4fd8f0','#6effc4')), op=(.8,.62)):
    r = random.Random(2); g3 = lambda i,a,b,op: f"<linearGradient id='{i}' x2='0' y2='1'><stop stop-color='{a}' stop-opacity='0'/><stop offset='.45' stop-color='{a}' stop-opacity='{op*.45:.2f}'/><stop offset='.78' stop-color='{b}' stop-opacity='{op}'/><stop offset='1' stop-color='{b}' stop-opacity='0'/></linearGradient>"
    o = f"<defs>{g3('p',*cols[0],op[0])}{g3('q',*cols[1],op[1])}</defs>"
    for k,(y,a,ph,h) in enumerate(((330,48,.3,250),(410,34,2.1,210))):
        for x in range(0,1600,8):
            b = y+a*math.sin(x/1600*4*math.pi+ph)+a*.5*math.sin(x/1600*10*math.pi+ph); t = h*(.62+.38*math.sin(x/1600*22*math.pi+ph)*math.sin(x/1600*6*math.pi))
            o += f"<path d='M{x} {b:.0f}v-{t:.0f}h8.4v{t:.0f}z' fill='url(#{'pq'[k]})' fill-opacity='{r.uniform(.72,1):.2f}'/>"
    return svg(1600,460,o)
def snow(seed, w, h, dots, crystals, letters=0):
    r = random.Random(seed); o = f"<defs>{FLAKE}</defs>"
    o += ''.join(f"<circle cx='{r.uniform(6,w-6):.0f}' cy='{r.uniform(6,h-6):.0f}' r='{r.uniform(*dots[1]):.1f}' fill='#fff' fill-opacity='{r.uniform(.6,.95):.2f}'/>" for _ in range(dots[0]))
    L = [(w*(.18+.64*((i*.62)%1)), h*(i+.5)/letters, 34) for i in range(letters)]; P = list(L)
    for _ in range(crystals[0]):   # keep crystals clear of each other and of the letters
        for _ in range(400):
            z = r.uniform(*crystals[1]); x, y = r.uniform(z+4,w-z-4), r.uniform(z+4,h-z-4)
            if all(math.hypot(x-a,y-b) > (z+c)*2.2 for a,b,c in P): break
        P.append((x,y,z)); o += flake(x, y, z, r.randint(0,59), o=.95)
    o += ''.join(f"<g transform='translate({x:.0f} {y:.0f}) rotate({r.randint(-24,24)})'>{AIR}<path d='M-28 -15Q-26 -23 -15 -21Q-4 -28 6 -21Q22 -25 28 -15Q14 -11 4 -15Q-10 -10 -28 -15Z' fill='#fff'/></g>" for x,y,_ in L)
    return svg(w,h,o)
# theme: landscape, moon, moon place, sky day, sky night, wind (tiles sideways per fall)
W = {'snowday':  (land_hills, 'full', '84% 7%', 'linear-gradient(#4e97d8, #a9d2f0 60%, #e6f3fb)', 'linear-gradient(#081228, #15294f 55%, #35568a)', 0),
     'frost':    (land_peaks, 'crescent', '12% 6%', 'linear-gradient(#3f9db5, #a4d9e4 60%, #eaf7fa)', 'linear-gradient(#04101a, #0a2836 55%, #155062)', 1),
     'winterpost': (land_village, 'full', '88% 16%', 'linear-gradient(#5f9fcf, #bcd7ea 58%, #fbe9dc)', 'linear-gradient(#0b1030, #242b5c 55%, #594a7c)', 0)}
CAP = lambda k: svg(320,26, f"<path d='M0 25V12Q16 5 36 9Q54 3 80 8Q106 2 134 9Q154 5 174 10Q198 3 226 8Q250 4 270 10Q296 6 320 12V25Z' fill='{k}'/>")
def css(n, night):
    land, mk, mp, day, nite, wind = W[n]; q = 'night' if night else 'day'
    text = 'color: #fff !important; text-shadow: 0 0 6px rgba(4,10,25,.95), 0 0 14px rgba(4,10,25,.8);' if night else 'color: #14263d !important; text-shadow: 0 0 6px #fff, 0 0 12px #fff, 0 0 3px #fff;'
    o = f"""
/* winter sign-in: {q} */
{S} {{ background: {nite if night else day} fixed; overflow-x: hidden; }}
{S} .container > .row > div > p, {S} .container > .row > div > p a {{ {text} }}
{B} {{ inset: 0; background: {(moon(mk) if night else SUN)} {mp} / clamp(230px, 27vw, 420px) no-repeat{', '+stars(4,110)+' 0 0 / 900px 600px' if night else ''}; }}
{RB} {{ left: 0; right: 0; bottom: 0; height: max(56vh, 32.5vw); background: {svg(1600,520,land(night))} 50% 100% / cover no-repeat; }}
.card.login-card::after {{ content: ""; position: absolute; left: -7px; right: -7px; bottom: 100%; height: 26px; margin-bottom: -3px; background: {CAP('#dfe9f8' if night else '#ffffff')} 50% 100% / 320px 26px repeat-x; border-radius: 12px 12px 0 0; pointer-events: none; }}
"""
    if night and n == 'frost': o += f"{CB} {{ left: -12vw; right: -12vw; top: 0; bottom: auto; height: 62vh; background: {aurora()} 50% 0 / 100% 100% no-repeat; animation: w-aurora 9s ease-in-out infinite alternate; will-change: transform, opacity; }}\n@keyframes w-aurora {{ 0% {{ transform: translateX(-7vw) scaleY(.82); opacity: .6; }} 50% {{ transform: translateX(1vw) scaleY(1.1); opacity: 1; }} 100% {{ transform: translateX(7vw) scaleY(.92); opacity: .72; }} }}\n"
    elif night: o += f"{CB} {{ inset: 0; height: auto; background: {stars(9,60)} 200px 90px / 900px 600px; animation: w-twinkle 2.6s ease-in-out infinite alternate; will-change: opacity; }}\n@keyframes w-twinkle {{ from {{ opacity: .08; }} to {{ opacity: 1; }} }}\n"
    else: o += f"{CB} {{ left: 0; right: -1400px; top: 0; height: 420px; background: {clouds()} 0 0 / 1400px 420px repeat-x; animation: w-clouds 90s linear infinite; will-change: transform; }}\n@keyframes w-clouds {{ to {{ transform: translateX(-1400px); }} }}\n"
    # the falling snow is the same day and night, so dark.css does not repeat it
    if not night:
        letters = 3 if n == 'winterpost' else 0; big = 8 if n == 'frost' else 5
        L = [(RA,'a',420,520,(46,(.9,1.9)),(0,(1,1)),0,15,(-14,14),6), (CA,'b',620,700,(24,(2,3.4)),(7,(7,11)),0,11,(-26,22),5), (A,'c',900,900,(7,(3.6,5.2)),(big,(15,27)),letters,9 if n!='winterpost' else 11,(-40,34),4.2)]
        for i,(l,k,w,h,d,cr,le,sec,sw,ss) in enumerate(L):
            o += f"{l} {{ left: {-w*wind-60}px; right: -60px; top: -{h}px; bottom: 0; background: {snow(i+30,w,h,d,cr,le)} 0 0 / {w}px {h}px; animation: w-fall-{k} {sec}s linear infinite, w-sway-{k} {ss}s ease-in-out infinite alternate; will-change: transform, translate; }}\n@keyframes w-fall-{k} {{ to {{ transform: translate({w*wind}px, {h}px); }} }}\n@keyframes w-sway-{k} {{ from {{ translate: {sw[0]}px 0; }} to {{ translate: {sw[1]}px 0; }} }}\n"
        o = f"""
{', '.join(SIX)} {{ content: ""; position: fixed; max-width: none; z-index: -1; pointer-events: none; }}
{S} > .container {{ padding-top: 14px; }}
.login-card {{ border: 0 !important; box-shadow: 0 20px 60px rgba(8,20,45,.35); }}
""" + o + f"@media (prefers-reduced-motion: reduce) {{ {', '.join(SIX)} {{ animation-play-state: paused !important; }} }}\n"
    return o + f"@media (max-width: 700px) {{ {B} {{ background-size: 150px{', 900px 600px' if night else ''}; background-position: calc(100% + 20px) -42px{', 0 0' if night else ''}; }} }}\n"
def extra(bg, flakes, o):
    """Snow lying along the bottom of the top bar, and very faint snowflakes behind the working pages."""
    r = random.Random(12); bar = svg(480,14, f"<path d='M0 13V7Q40 1 86 6Q130 9 172 4Q222 0 270 6Q318 10 362 5Q420 1 480 7V13Z' fill='{bg}'/>")
    page = svg(520,520, f"<defs>{FLAKE}</defs>" + ''.join(flake(x,y,s,a,flakes,o,.8) for x,y,s,a in ((70,90,26,10),(300,50,14,30),(440,190,34,0),(190,270,18,20),(60,420,15,45),(340,400,24,15),(480,480,12,5))))
    return f"""
body {{ background-image: {page}; background-size: 520px 520px; background-attachment: fixed; }}
.navbar.bg-light {{ border-bottom: 0; padding-bottom: 10px !important; background-image: {bar} !important; background-size: 480px 14px !important; background-position: 0 calc(100% + 2px) !important; background-repeat: repeat-x !important; }}
"""
