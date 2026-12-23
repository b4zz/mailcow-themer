#!/usr/bin/env python3
"""Summer scenes: a meadow, a reef and a coast, each with a day (theme.css) and a night (dark.css). CSS only."""
import math, random
from scenes import svg, S, B, A, CB, CA, RB, RA, SIX, AIR, ENV
import winter as w
def kf(name, fn, n=48):
    """@keyframes along a curve: fn(t) -> x, y (with units), degrees, scale"""
    return f"@keyframes {name} {{" + ''.join("{:.4g}%{{transform:translate(-50%,-50%) translate({},{}) rotate({:.0f}deg) scale({:.2f})}}".format(i/n*100, *fn(i/n)) for i in range(n+1)) + "}\n"
def sprite(sel, img, width, ratio, anim, extra=''):
    return f"{sel} {{ left: 50%; top: 50%; width: {width}; aspect-ratio: {ratio}; background: {img} center / 100% 100% no-repeat; animation: {anim}; will-change: transform; {extra}}}\n"
# ---------- things ----------
def cow(jump, night):
    wh, bk = ('#dfe5f5','#1b2036') if night else ('#ffffff','#26221d')
    legs = "<g stroke='{0}' stroke-width='11' stroke-linecap='round'>{1}</g><g stroke='{2}' stroke-width='11' stroke-linecap='round'>{3}</g>"
    L = legs.format(wh, "<path d='M150 92L188 112M138 94L174 126M62 92L26 114M74 94L38 128'/>", bk, "<path d='M188 112l5 3M174 126l5 4M26 114l-5 3M38 128l-5 4'/>") if jump else legs.format(wh, "<path d='M58 92V130M76 94V132M136 94V132M154 92V130'/>", bk, "<path d='M58 131v3M76 133v3M136 133v3M154 131v3'/>")
    return L + f"<path d='M42 52Q18 50 16 78' fill='none' stroke='{wh}' stroke-width='5' stroke-linecap='round'/><circle cx='16' cy='82' r='7' fill='{bk}'/><ellipse cx='88' cy='100' rx='15' ry='10' fill='#f2aaa6'/><clipPath id='y'><path d='M38 56Q40 36 62 36H150Q174 36 176 58V80Q174 102 150 102H62Q38 102 38 80Z'/></clipPath><g clip-path='url(#y)'><path d='M30 30H190V110H30Z' fill='{wh}'/><path d='M40 34q36 -8 38 16t-26 22t-24 -20zM150 66q30 -8 30 18t-34 22t-24 -20t28 -20zM108 26q30 -6 34 10t-20 16t-14 -26zM66 92q18 -8 24 4t-14 14z' fill='{bk}'/></g>" \
      + f"<g transform='translate(186 42)'><path d='M-10 -16q-10 -12 -4 -20q4 10 12 14zM14 -20q8 -14 2 -20q-2 10 -10 16z' fill='#d9c49a'/><path d='M-14 -10q-18 -8 -22 4q10 10 22 6zM20 -12q16 -10 22 0q-8 12 -22 10z' fill='{bk}'/><path d='M-16 -14Q2 -26 22 -14L26 12Q22 28 4 28Q-12 28 -16 12Z' fill='{wh}'/><path d='M4 -20Q22 -20 23 -8L24 6Q10 10 6 -4Z' fill='{bk}'/><ellipse cx='8' cy='19' rx='19' ry='12' fill='#f2b8b0'/><circle cx='1' cy='18' r='2.4' fill='#8d4a48'/><circle cx='15' cy='18' r='2.4' fill='#8d4a48'/><circle cx='-6' cy='-2' r='3.2' fill='#1a1814'/><circle cx='15' cy='-4' r='3.2' fill='#fff'/><path d='M-2 24q9 6 18 0' fill='none' stroke='#8d4a48' stroke-width='1.8'/></g>" \
      + "<path d='M168 70q8 6 16 2' stroke='#b3262e' stroke-width='5' fill='none'/><circle cx='176' cy='82' r='7' fill='#f7cf2e'/><path d='M92 36L100 60M132 36L126 60' stroke='#7a4a24' stroke-width='4'/><rect x='88' y='58' width='50' height='34' rx='5' fill='#b8743a'/><rect x='95' y='51' width='35' height='22' rx='2' fill='#fff'/><path d='M96 52L112 64L129 52' fill='none' stroke='#5b8fe0' stroke-width='2'/><path d='M88 68h50v19a5 5 0 0 1 -5 5h-40a5 5 0 0 1 -5 -5z' fill='#c98447'/><circle cx='113' cy='76' r='3.4' fill='#f7cf2e'/>"
WING = "<path d='M-4 -14C-20 -40 -42 -40 -54 -34C-42 -30 -36 -20 -18 -8Z' fill='#fff' fill-opacity='.9'/><path d='M4 -14C20 -40 42 -40 54 -34C42 -30 36 -20 18 -8Z' fill='#fff' fill-opacity='.9'/>" + AIR
def biplane(night):
    r, d = ('#a8353c','#7d232b') if night else ('#d8404a','#a92a34')
    beam = "<defs><linearGradient id='b'><stop stop-color='#fff2b8' stop-opacity='.65'/><stop offset='1' stop-color='#fff2b8' stop-opacity='0'/></linearGradient></defs><path d='M286 72L420 34V122L286 84Z' fill='url(#b)'/>" if night else ''
    return svg(420,150, beam + f"<path d='M4 84H86' stroke='#fff' stroke-opacity='.7' stroke-width='3' stroke-dasharray='12 9'/><path d='M100 62L84 34H106L130 62Z' fill='{d}'/><path d='M96 70Q170 46 262 58Q286 62 286 78Q284 98 250 100Q160 100 96 78Z' fill='{r}'/><path d='M110 76Q190 84 284 78' stroke='#fff' stroke-width='5' fill='none'/><path d='M196 58Q206 42 224 58Z' fill='#cfe6f7'/><circle cx='207' cy='47' r='9' fill='#e9b98f'/><path d='M198 46a9 9 0 0 1 18 -1z' fill='#6b4326'/><path d='M198 42L176 38' stroke='#f7cf2e' stroke-width='4' stroke-linecap='round'/><path d='M168 30V104M236 30V104' stroke='#4b3a30' stroke-width='4'/><rect x='150' y='22' width='106' height='11' rx='5.5' fill='{r}'/><rect x='150' y='98' width='106' height='11' rx='5.5' fill='{d}'/><circle cx='188' cy='126' r='11' fill='#2b2f3a'/><circle cx='230' cy='126' r='11' fill='#2b2f3a'/><path d='M192 108L188 126M226 108L230 126' stroke='#4b3a30' stroke-width='4'/><ellipse cx='292' cy='77' rx='4' ry='34' fill='#dfe8f2' fill-opacity='.75'/><circle cx='289' cy='77' r='6' fill='#4b3a30'/><g transform='translate(140 76) scale(.62)'>{AIR}</g>")
def dart(night): return svg(240,80, f"<defs><linearGradient id='t'><stop stop-color='#fff' stop-opacity='0'/><stop offset='1' stop-color='#fff'/></linearGradient></defs><path d='M4 40.1L150 40' stroke='url(#t)' stroke-width='2.5' stroke-dasharray='9 7'/><path d='M232 40L158 12L172 38Z' fill='#fff'/><path d='M232 40L158 68L172 42Z' fill='{'#9db4e2' if night else '#cfe0f5'}'/><path d='M232 40L172 38L166 54L180 43Z' fill='#0008'/>")
def chute(k): return f"<path d='M-30 -46A30 27 0 0 1 30 -46Q20 -53 10 -46Q0 -53 -10 -46Q-20 -53 -30 -46Z' fill='{k}'/><path d='M-10 -46A11 27 0 0 1 10 -46Q0 -53 -10 -46Z' fill='#fff'/><path d='M-29 -46L-17 -17M-10 -47L-6 -17M10 -47L6 -17M29 -46L17 -17' stroke='#fff' stroke-opacity='.8' stroke-width='1.3'/>" + AIR
def bush(x,y,r,c,d): return f"<path d='M{x-r*.1:.0f} {y}v-{r*.9:.0f}h{r*.2:.0f}v{r*.9:.0f}z' fill='#5a4030'/><circle cx='{x}' cy='{y-r*1.5:.0f}' r='{r}' fill='{c}'/><path d='M{x+r*.3:.0f} {y-r*2.45:.0f}A{r} {r} 0 0 1 {x-r*.5:.0f} {y-r*.64:.0f}A{r*1.3:.0f} {r*1.3:.0f} 0 0 0 {x+r*.3:.0f} {y-r*2.45:.0f}Z' fill='{d}'/>"
def fish(a, b, letter=True):
    return f"<path d='M-34 0L-58 -17Q-52 0 -58 17Z' fill='{b}'/><path d='M-8 -20Q4 -36 20 -22Z' fill='{b}'/><path d='M-38 0Q-10 -30 22 -18Q40 -10 44 0Q40 10 22 18Q-10 30 -38 0Z' fill='{a}'/><path d='M4 -23Q-6 0 4 22L-5 21Q-15 0 -5 -22Z' fill='#fff' fill-opacity='.8'/><circle cx='28' cy='-5' r='4.500' fill='#fff'/><circle cx='29.500' cy='-5' r='2.200' fill='#222'/><path d='M4 6q-14 2 -16 14q12 2 20 -8z' fill='{b}'/>" + (f"<g transform='translate(64 5) rotate(8) scale(.72)'>{AIR}</g>" if letter else '')
def jelly(k): return f"<circle r='74' fill='{k}' fill-opacity='.13'/><circle r='48' fill='{k}' fill-opacity='.16'/>" + ''.join(f"<path d='M{x} 8q{7*(-1)**i} 16 0 32t0 32' fill='none' stroke='{k}' stroke-opacity='.75' stroke-width='2.600' stroke-linecap='round'/>" for i,x in enumerate((-22,-11,0,11,22))) + f"<path d='M-32 10A32 34 0 0 1 32 10Q24 4 16 10Q8 4 0 10Q-8 4 -16 10Q-24 4 -32 10Z' fill='{k}' fill-opacity='.8'/><path d='M-20 -6A22 20 0 0 1 -4 -19' fill='none' stroke='#fff' stroke-opacity='.85' stroke-width='4' stroke-linecap='round'/>"
def bottle(night): return svg(240,130, ("<circle cx='120' cy='65' r='64' fill='#ffd9a0' fill-opacity='.16'/>" if night else '') + f"<g transform='rotate(-14 120 65)'><path d='M188 56h22v18h-22z' fill='#b98250'/><path d='M40 40Q30 40 30 52V78Q30 90 40 90H140Q160 90 170 76H192V54H170Q160 40 140 40Z' fill='#d8fff4' fill-opacity='.38' stroke='#fff' stroke-opacity='.9' stroke-width='3'/><g transform='translate(90 66) scale(1.25)'>{AIR}</g><path d='M44 50H128' stroke='#fff' stroke-opacity='.85' stroke-width='5' stroke-linecap='round'/></g>")
def reef(night):
    c = dict(far='#2d2258',mid='#45296a',sand='#6b4a7c',sand2='#3a2656',weed='#2d6a78',weed2='#235266',k=('#ff6f7d','#ff9a5a','#d55bd0','#ffc65a','#7a6cf0')) if night else dict(far='#3fb3bd',mid='#2f9aab',sand='#ffe6b8',sand2='#f0c48a',weed='#2f9c6c',weed2='#247d5c',k=('#ff6b5e','#ff9656','#f0588a','#ffc145','#a86fd8'))
    q = random.Random(12); o = f"<defs>{w.grad('n',c['sand'],c['sand2'])}</defs>"
    h, f = w.hill(290,46,2.2,c['far'],1.6); o += h; h, f = w.hill(370,38,.5,c['mid'],1.9); o += h; h, f = w.hill(448,16,3.1,"url(#n)",1)
    def branch(x,y,l,a,wd,k,d=0):
        if d > 4 or l < 8: return f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{wd*.75:.1f}' fill='{k}'/>"
        x2, y2 = x+l*math.cos(a), y+l*math.sin(a); return f"<path d='M{x:.0f} {y:.0f}L{x2:.0f} {y2:.0f}' stroke='{k}' stroke-width='{wd:.1f}' stroke-linecap='round'/>" + ''.join(branch(x2,y2,l*q.uniform(.68,.84),a+s*q.uniform(.26,.5),wd*.76,k,d+1) for s in (-1,1))
    def tube(x,y,k,n): return ''.join(f"<path d='M{x+i*21} {y}V{y-z}' stroke='{k}' stroke-width='19' stroke-linecap='round'/><ellipse cx='{x+i*21}' cy='{y-z-3}' rx='7' ry='4.500' fill='#000' fill-opacity='.3'/>" for i in range(n) for z in (q.randint(40,115),))
    def brain(x,y,z,k): return f"<path d='M{x-z} {y}A{z} {z*.85:.0f} 0 0 1 {x+z} {y}Z' fill='{k}'/>" + ''.join(f"<path d='M{x-z*m:.0f} {y-4}A{z*m:.0f} {z*.85*m:.0f} 0 0 1 {x+z*m:.0f} {y-4}' fill='none' stroke='#fff' stroke-opacity='.35' stroke-width='4' stroke-dasharray='11 7'/>" for m in (.8,.55,.3))
    def weed(x,y,z,k): return ''.join(f"<path d='M{x+i*13} {y}q-16 -{z*.25:.0f} 0 -{z*.5:.0f}t0 -{z*.5:.0f}' stroke='{k}' stroke-width='{9-i}' fill='none' stroke-linecap='round'/>" for i in range(3))
    for x,z in ((40,190),(345,120),(505,165),(1105,150),(1330,205),(1575,170)): o += weed(x,f(x)+20,z,c['weed'] if z>160 else c['weed2'])
    K = c['k']
    for x,l,k in ((140,52,K[0]),(430,40,K[2]),(1220,48,K[1]),(1480,56,K[0])): o += branch(x,f(x)+18,l,-math.pi/2,15,k)
    o += tube(225,int(f(260))+18,K[3],4) + tube(1390,int(f(1400))+18,K[4],3) + h
    o += brain(330,int(f(330))+26,46,K[4]) + brain(75,int(f(75))+30,54,K[1]) + brain(1290,int(f(1290))+30,52,K[2]) + brain(1560,int(f(1560))+28,44,K[3])
    star = lambda x,y,k: "<path d='M" + 'L'.join(f"{x+(17 if i%2==0 else 7)*math.sin(i*math.pi/5+.3):.0f} {y-(17 if i%2==0 else 7)*math.cos(i*math.pi/5+.3):.0f}" for i in range(10)) + f"Z' fill='{k}' stroke='{k}' stroke-width='5' stroke-linejoin='round'/>"
    return o + star(480,488,K[0]) + star(1170,492,K[3]) + f"<g transform='translate(196 482) rotate(-9) scale(1.150)'>{AIR}</g><g transform='translate(1420 494) rotate(12) scale(1.100)'>{AIR}</g>"
def rays(night):
    k, a = ('#b9b4ff',.2) if night else ('#ffffff',.42); q = random.Random(3)
    return svg(1600,900, f"<defs>{w.grad('r',k,k,a,0)}</defs>" + ''.join(f"<path d='M{x} -20H{x+z}L{x+z*2.2-(800-x)*.5:.0f} {h}H{x-z*.7-(800-x)*.5:.0f}Z' fill='url(#r)'/>" for x,z,h in ((q.randint(0,1500),q.randint(28,95),q.randint(520,860)) for _ in range(13))))
def bubbles():
    q = random.Random(8); return svg(640,760, ''.join(f"<circle cx='{x}' cy='{y}' r='{z}' fill='#fff' fill-opacity='.14' stroke='#fff' stroke-opacity='.75' stroke-width='1.500'/><path d='M{x-z*.5:.1f} {y-z*.2:.1f}A{z*.6:.1f} {z*.6:.1f} 0 0 1 {x-z*.05:.1f} {y-z*.6:.1f}' stroke='#fff' stroke-width='1.500' fill='none' stroke-linecap='round'/>" for x,y,z in ((q.randint(20,620),q.randint(20,740),q.choice((3,4,5,7,10,14))) for _ in range(30))))
def shoal(night):
    P = ((120,90,1.1),(330,250,.8),(560,120,.9),(790,330,1.15),(1010,170,.75),(1230,290,.95)); K = (('#ff8a5c','#d94f4f'),('#ffd257','#ee8f2f'),('#ff6f91','#c23b6b'))
    if night: return svg(1400,460, ''.join(f"<g transform='translate({x} {y}) scale({z})'>{jelly(('#ff9ad5','#8fd8ff','#ffc07a')[i%3]) + f'<g transform="translate(0 86) scale(.8)">{AIR}</g>'.replace(chr(34),chr(39)) if i%2==0 else fish('#8a6be0','#5b45ad')}</g>" for i,(x,y,z) in enumerate(P)))
    return svg(1400,460, ''.join(f"<g transform='translate({x} {y}) scale({z})'>{fish(*K[i%3], letter=i%3!=1)}</g>" for i,(x,y,z) in enumerate(P)))
# ---------- landscapes, 1600 x 520, the sign-in box hides about x 530-1070 ----------
def meadow(night):
    c = dict(far='#1c3150',mid='#1f4048',n='#2c5a4c',l='#173a35',tree='#1d4740',ts='#153630',fence='#8b93b5',wall='#5e2830',roof='#39404f') if night else dict(far='#a5d6a0',mid='#7cc36e',n='#63b552',l='#3f8f3d',tree='#3f9048',ts='#2f7439',fence='#ffffff',wall='#c23d35',roof='#6b4a3f')
    o = f"<defs>{w.grad('n',c['n'],c['l'])}{w.WIN}</defs>"; r = random.Random(6)
    h, f = w.hill(250,44,.8,c['far'],1.1); o += h + ''.join(bush(x,f(x)+4,r.uniform(12,20),c['mid'],c['mid']) for x in range(30,1600,95))
    h, f = w.hill(335,30,2.6,c['mid'],1.2); o += h + ''.join(bush(x,f(x)+6,z,c['tree'],c['ts']) for x,z in ((70,40),(150,30),(470,36),(1100,34),(1240,28),(1530,44)))
    o += w.house(265,int(f(320))+12,138,72,c['wall'],c['roof'],'#ffd77d' if night else '#fff3cf',door='#fff' if not night else '#7d6a58',glow=night)
    o += ''.join(f"<g transform='translate({x} {f(x+50)-52:.0f}) scale(.45)'>{cow(0,night)}</g>" for x in (1330,1125))
    h, f = w.hill(420,16,4.4,"url(#n)",.9); o += h
    o += f"<g stroke='{c['fence']}' stroke-width='7' stroke-linecap='round'>" + ''.join(f"<path d='M{x} {f(x)-34:.0f}V{f(x)+18:.0f}'/>" for x in range(20,1600,62)) + ''.join("<path d='M0 {:.0f}".format(f(0)+q) + ''.join(f"L{x} {f(x)+q:.0f}" for x in range(40,1601,40)) + "' fill='none' stroke-width='5'/>" for q in (-22,-2)) + "</g>"
    o += f"<g transform='translate(88 372) scale(.92)'>{cow(0,night)}</g><g transform='translate(1560 362) scale(-.98 .98)'>{cow(0,night)}</g>" + w.postbox(410,496,'#0000').replace('#cf2e36','#f7cf2e').replace('#a82129','#d8ae12')
    q = random.Random(2); o += ''.join(f"<circle cx='{q.randint(0,1600)}' cy='{q.randint(462,515)}' r='{q.choice((3,4))}' fill='{q.choice(('#fff','#f7cf2e','#ffb3c1'))}' fill-opacity='{.35 if night else .95}'/>" for _ in range(70)); return o
def airfield(night):
    c = dict(sea='#16305a',sea2='#0e2145',far='#182a52',mid='#1d3c4c',n='#29514f',l='#16353a',run='#2a3145',tree='#17393a',ts='#102b2e',hall='#4a5474',t='#8b95b3') if night else dict(sea='#4fa3d1',sea2='#86c7e4',far='#8fbfd6',mid='#9ccb8a',n='#7dbb68',l='#549a4d',run='#6f7a88',tree='#3f8a4c',ts='#2f6f3d',hall='#c9d3de',t='#ffffff')
    o = f"<defs>{w.grad('n',c['n'],c['l'])}{w.grad('s',c['sea'],c['sea2'])}{w.WIN}{w.grad('g','#fff2b8','#fff2b8',.8,0)}</defs>"
    h, f = w.hill(262,34,1.2,c['far'],1.4); o += h + f"<path d='M0 300H1600V520H0Z' fill='url(#s)'/>"; q = random.Random(4)
    o += ''.join(f"<path d='M{q.randint(0,1500)} {y}h{q.randint(24,90)}' stroke='#fff' stroke-opacity='.4' stroke-width='2' stroke-linecap='round'/>" for y in range(308,372,3))
    # lighthouse
    if night: o += "<path d='M232 226L-40 170V300Z' fill='#fff2b8' fill-opacity='.2'/><path d='M232 226L560 150V290Z' fill='#fff2b8' fill-opacity='.2'/><circle cx='232' cy='226' r='70' fill='url(#w)'/>"
    o += f"<path d='M130 352Q232 296 340 352Z' fill='{c['mid']}'/><path d='M216 330L222 240H242L248 330Z' fill='{c['t']}'/><path d='M219.500 292h25l1.500 20h-28zM222 252h20l1.300 18h-22.500z' fill='#d2404a'/><rect x='220' y='216' width='24' height='24' fill='{'#ffe08a' if night else '#dff1fb'}'/><path d='M216 217L232 202L248 217Z' fill='#d2404a'/>"
    h, f = w.hill(385,14,3.6,"url(#n)",.9); o += h + ''.join(w.pine(x,f(x)+6,z,c['tree'],c['tree']) for x,z in ((40,95),(92,120),(452,84),(500,104),(1110,90),(1550,130),(1500,96)))
    win = '#ffd77d' if night else '#9fd0ea'
    if night: o += "<circle cx='1262' cy='264' r='90' fill='url(#w)'/>"
    o += f"<path d='M1242 {f(1262)+14:.0f}L1248 286H1276L1282 {f(1262)+14:.0f}Z' fill='{c['t']}'/><path d='M1222 246H1302L1292 288H1232Z' fill='{win}' stroke='{c['hall']}' stroke-width='5'/><path d='M1216 236H1308V248H1216Z' fill='#d2404a'/><path d='M1262 236V206' stroke='{c['hall']}' stroke-width='4'/><circle cx='1262' cy='204' r='5' fill='#ff5a5f'/>"
    y = f(1390)+16; o += f"<path d='M1322 {y:.0f}V{y-52:.0f}A70 44 0 0 1 1462 {y-52:.0f}V{y:.0f}Z' fill='{c['hall']}'/><path d='M1340 {y:.0f}V{y-46:.0f}H1444V{y:.0f}Z' fill='{win if night else '#56637a'}'/><g transform='translate(1392 {y-68:.0f}) scale(.62)'>{AIR}</g>"
    o += f"<path d='M-20 470L1620 440V486L-20 520Z' fill='{c['run']}'/>" + ''.join(f"<path d='M{x} {493-x*.0175:.0f}l52 -1' stroke='#fff' stroke-opacity='.85' stroke-width='5'/>" for x in range(0,1600,110))
    o += ''.join(f"<circle cx='{x}' cy='{(466 if i else 522)-x*(.0185 if i else .021):.0f}' r='{16 if night else 0}' fill='url(#w)'/><circle cx='{x}' cy='{(466 if i else 522)-x*(.0185 if i else .021):.0f}' r='4' fill='{'#ffe08a' if night else '#f2c230'}'/>" for i in (0,1) for x in range(30,1600,88))
    return o + f"<path d='M420 440V356' stroke='{c['hall']}' stroke-width='5'/><path d='M420 356L482 366V376L420 384Z' fill='#e2555a'/><path d='M436 358.500L450 361V379.500L436 382Z' fill='#fff'/>"
def fjord(night):
    c = dict(a='#2b2f6e',b='#23265c',c='#191b47',d='#10122f',lake='#232a68',lake2='#14183f',sh='#6fe3c1',tree='#0c0e26') if night else dict(a='#e3b8dc',b='#c99ad0',c='#a57cc0',d='#7d5aa6',lake='#f3c9d8',lake2='#c7a3dc',sh='#fff4e6',tree='#6a4a94')
    o = f"<defs>{w.grad('l',c['lake'],c['lake2'])}{w.WIN}</defs>"; r = random.Random(9)
    def ridge(y, amp, k, step):
        p = [(x, y - amp*abs(math.sin(x/step+k)) - amp*.3*math.sin(x/step*2.7+k*3) - r.uniform(0,amp*.16)) for x in range(-20,1641,28)]; return p
    for y,amp,k,step,q in ((330,150,.4,190,'a'),(345,105,1.7,140,'b')): o += "<path d='M-20 520" + ''.join(f"L{x} {v:.0f}" for x,v in ridge(y,amp,k,step)) + f"L1640 520Z' fill='{c[q]}'/>"
    o += "<path d='M0 340H1600V520H0Z' fill='url(#l)'/>" + ''.join(f"<path d='M{r.randint(60,1450)} {y}h{r.randint(40,190)}' stroke='{c['sh']}' stroke-opacity='{r.uniform(.25,.6):.2f}' stroke-width='2.400' stroke-linecap='round'/>" for y in range(350,450,4))
    h, f = w.hill(440,34,.2,c['c'],.8); o += h + ''.join(w.pine(x,f(x)+8,r.uniform(60,125),c['d'],c['d']) for x in list(range(10,520,46))+list(range(1090,1600,46)))
    o += w.house(395,int(f(440))+10,92,46,c['d'],c['b'],'#ffd77d',door=c['tree'],glow=night)
    h, f = w.hill(496,12,2.5,c['d'],1); return o + h + ''.join(w.pine(x,f(x)+10,z,c['tree'],c['tree']) for x,z in ((45,205),(130,150),(1475,175),(1560,235)))
def ribbon(cols, op): return w.aurora(cols, op)
def stream(night):
    """Letters gliding on a wave of light."""
    r = random.Random(7); W_ = 1400; f = lambda x,s: 200 + 70*math.sin(2*math.pi*x/W_) + 26*math.sin(6*math.pi*x/W_+s*.35) + (s-2)*13*math.sin(2*math.pi*x/W_+1.2); o = ''
    k = ('#8ff5d4','#c39bff') if night else ('#ffffff','#a64fc0')
    for s in range(5): o += f"<path d='M0 {f(0,s):.0f}" + ''.join(f"L{x} {f(x,s):.0f}" for x in range(35,W_+1,35)) + f"' fill='none' stroke='{k[s%2]}' stroke-opacity='{.8 if s==2 else .35}' stroke-width='{2.400 if s==2 else 1.300}'/>"
    for i,x in enumerate(range(90,W_,200)):
        a = math.degrees(math.atan2(f(x+6,2)-f(x-6,2),12)); o += f"<circle cx='{x}' cy='{f(x,2):.0f}' r='46' fill='url(#h)'/><g transform='translate({x} {f(x,2):.0f}) rotate({a:.0f}) scale({(1.05,.75,.9)[i%3]})'>{AIR if i%2 else ENV('#7a4be0' if night else '#a64fc0','.85')}</g>"
    return svg(W_,420,f"<defs><radialGradient id='h'><stop stop-color='{k[0]}' stop-opacity='.5'/><stop offset='1' stop-color='{k[0]}' stop-opacity='0'/></radialGradient></defs>"+o)
def comet(night): k = '#9df2d9' if night else '#ffffff'; return svg(420,60, f"<defs><linearGradient id='t'><stop stop-color='{k}' stop-opacity='0'/><stop offset='1' stop-color='{k}' stop-opacity='.95'/></linearGradient></defs><path d='M0 30L380 14V46Z' fill='url(#t)'/><g transform='translate(384 30)'>{AIR}</g>")
def drift(night, kind):
    r = random.Random(15); K = ('#e2555a','#5b8fe0','#f7cf2e')
    if kind == 'chute': return svg(860,820, ''.join(f"<g transform='translate({x} {y}) rotate({a}) scale({s})'>{chute(K[i%3])}</g>" for i,(x,y,a,s) in enumerate(((110,130,-6,1),(420,330,7,.72),(720,120,4,.85),(250,600,-5,.8),(640,640,6,1.05)))))
    return svg(1300,560, ''.join(f"<g transform='translate({x} {y}) rotate({a}) scale({s})'>{WING}</g>" for x,y,a,s in ((120,110,-8,.9),(430,290,6,.65),(700,90,-4,.75),(960,350,8,.95),(1190,170,-6,.6))))
TW = "@keyframes s-twinkle { from { opacity: .08; } to { opacity: 1; } }\n"
SKY = {'airmail': ('linear-gradient(#2f86cf, #8ccbee 58%, #e3f3fa)', 'linear-gradient(#060d22, #14284f 58%, #2c4a78)', '82% 8%', 'full'),
       'moo':     ('linear-gradient(#4aa8e0, #a8dcf4 55%, #fdf3c4)', 'linear-gradient(#0a1030, #1c2b5e 58%, #3a4f86)', '86% 9%', 'full'),
       'aurora':  ('linear-gradient(#a98be0, #f0b5d3 45%, #ffdcc2 68%, #fff0dc)', 'linear-gradient(#050717, #12143c 55%, #2a2a6a)', '16% 7%', 'crescent')}
SKY['coral'] = ('linear-gradient(#9af0e6, #35bccb 42%, #1487a8)', 'linear-gradient(#3b2a78, #221550 48%, #120a30)', '78% -150px', 'full')
LAND = {'coral': reef, 'airmail': airfield, 'moo': meadow, 'aurora': fjord}
def css(n, night):
    day, nite, mp, mk = SKY[n]; o = ''
    text = 'color: #fff !important; text-shadow: 0 0 5px rgba(4,10,25,.95), 0 0 12px rgba(4,10,25,.85), 0 1px 2px rgba(4,10,25,.9);'
    if n == 'coral' and not night: text = 'color: #3a1a22 !important; text-shadow: 0 0 6px #fff4de, 0 0 12px #fff4de, 0 0 3px #fff4de;'
    if not night: o += f"""
{', '.join(SIX)} {{ content: ""; position: fixed; max-width: none; z-index: -1; pointer-events: none; }}
.login-card {{ box-shadow: 0 20px 60px rgba(8,20,45,.35); }}
"""
    o += f"""
/* sign-in: {'night' if night else 'day'} */
{S} {{ background: {nite if night else day} fixed; overflow-x: hidden; }}
{S} .container > .row > div > p, {S} .container > .row > div > p a {{ {text} }}
{B} {{ inset: 0; background: {w.moon(mk) if night else w.SUN} {mp} / clamp(230px, 27vw, 420px) no-repeat{', '+w.stars(4,120)+' 0 0 / 900px 600px' if night and n != 'coral' else ''}; }}
"""
    land = f"height: max(56vh, 32.5vw); background: {svg(1600,520,LAND[n](night))} 50% 100% / cover no-repeat;"
    if n == 'aurora':
        cols = (('#a06bff','#4ff0b8'),('#4fd8f0','#6effc4')) if night else (('#ff9ec8','#b79cff'),('#fff3c4','#8fe3d6')); op = (.85,.65) if night else (.75,.7)
        o += f"{CB} {{ background: {ribbon(cols,op)} 50% 0 / 100% 100% no-repeat; }}\n{RA} {{ {land} }}\n{CA} {{ background: {stream(night)} 0 0 / 1400px 420px repeat-x; }}\n{A} {{ background-image: {comet(night)}; }}\n{RB} {{ background: {w.stars(9,70)} 200px 90px / 900px 600px; {'' if night else 'opacity: 0; animation: none; '}}}\n"
        if night: o += f"{RB} {{ animation: s-twinkle 2.4s ease-in-out infinite alternate; }}\n"
        else: o += TW + f"""{CB} {{ left: -14vw; right: -14vw; top: 0; height: 64vh; animation: s-ribbon 8s ease-in-out infinite alternate; will-change: transform, opacity; }}
{RB} {{ inset: 0; will-change: opacity; }}
{RA} {{ left: 0; right: 0; bottom: 0; }}
{CA} {{ left: -1400px; right: 0; top: 24vh; height: 420px; animation: s-stream 17s linear infinite, s-bob 5s ease-in-out infinite alternate; will-change: transform, translate; }}
@keyframes s-ribbon {{ 0% {{ transform: translateX(-9vw) scaleY(.78); opacity: .6; }} 35% {{ transform: translateX(-2vw) scaleY(1.12); opacity: 1; }} 70% {{ transform: translateX(4vw) scaleY(.88); opacity: .75; }} 100% {{ transform: translateX(9vw) scaleY(1.08); opacity: 1; }} }}
@keyframes s-stream {{ to {{ transform: translateX(1400px); }} }}
@keyframes s-bob {{ from {{ translate: 0 -6vh; }} to {{ translate: 0 7vh; }} }}
{A} {{ left: 0; top: 0; width: 420px; height: 60px; background-size: 100% 100%; background-repeat: no-repeat; transform-origin: 100% 50%; animation: s-comet 9s linear infinite; will-change: transform, opacity; }}
@keyframes s-comet {{ 0% {{ transform: translate(-30vw, -12vh) rotate(18deg); opacity: 0; }} 3% {{ opacity: 1; }} 22% {{ transform: translate(110vw, 34vh) rotate(18deg); opacity: 1; }} 23%, 49% {{ transform: translate(110vw, 34vh) rotate(18deg); opacity: 0; }} 50% {{ transform: translate(96vw, -14vh) rotate(155deg) scale(.7); opacity: 0; }} 53% {{ opacity: 1; }} 70% {{ transform: translate(-50vw, 48vh) rotate(155deg) scale(.7); opacity: 1; }} 71%, 100% {{ transform: translate(-50vw, 48vh) rotate(155deg) scale(.7); opacity: 0; }} }}
"""
        return o + phone(night)
    o += f"{RB} {{ {'' if night else 'left: 0; right: 0; bottom: 0; '}{land} }}\n"
    if n == 'coral': pass
    elif night: o += f"{CB} {{ background: {w.stars(9,70)} 200px 90px / 900px 600px; inset: 0; height: auto; animation: s-twinkle 2.4s ease-in-out infinite alternate; }}\n"
    else: o += TW + f"{CB} {{ left: 0; right: -1400px; top: 0; height: 420px; background: {w.clouds()} 0 0 / 1400px 420px repeat-x; animation: s-clouds 48s linear infinite; will-change: transform, opacity; }}\n@keyframes s-clouds {{ to {{ transform: translateX(-1400px); }} }}\n"
    if n == 'coral':
        o += f"{CB} {{ background: {rays(night)} 50% 0 / 100% 100% no-repeat; }}\n{CA} {{ background: {shoal(night)} 0 0 / 1400px 460px repeat-x; }}\n{A} {{ background-image: {bottle(night)}; }}\n"
        if not night:
            o += f"""{CB} {{ left: -14vw; right: -14vw; top: 0; height: 100vh; transform-origin: 50% 0; animation: s-rays 7s ease-in-out infinite alternate; will-change: transform, opacity; }}
@keyframes s-rays {{ 0% {{ transform: skewX(-9deg); opacity: .55; }} 40% {{ transform: skewX(-1deg); opacity: 1; }} 70% {{ transform: skewX(4deg); opacity: .65; }} 100% {{ transform: skewX(9deg); opacity: 1; }} }}
{RA} {{ left: -40px; right: -40px; top: 0; bottom: -760px; background: {bubbles()} 0 0 / 640px 760px; animation: s-bubbles 9s linear infinite, s-wobble 2.2s ease-in-out infinite alternate; will-change: transform, translate; }}
@keyframes s-bubbles {{ to {{ transform: translateY(-760px); }} }}
@keyframes s-wobble {{ from {{ translate: -11px 0; }} to {{ translate: 11px 0; }} }}
{CA} {{ left: -1400px; right: 0; top: 16vh; height: 460px; animation: s-shoal 24s linear infinite, s-swim 3.4s ease-in-out infinite alternate; will-change: transform, translate; }}
@keyframes s-shoal {{ to {{ transform: translateX(1400px); }} }}
@keyframes s-swim {{ from {{ translate: 0 -3vh; }} to {{ translate: 0 4vh; }} }}
{A} {{ left: 50%; top: 50%; width: clamp(140px, 16vw, 250px); aspect-ratio: 24/13; background-size: 100% 100%; animation: s-bottle 26s linear infinite -4s; will-change: transform; }}
""" + kf('s-bottle', lambda t: (f"{64-128*t:.1f}vw", f"{14*math.sin(6*math.pi*t)-4:.1f}vh", 20*math.sin(10*math.pi*t), 1), 60)
        return o + phone(night)
    if n == 'airmail':
        o += f"{CA} {{ background-image: {biplane(night)}; }}\n{A} {{ background-image: {dart(night)}; }}\n"
        if not night:
            o += f"{RA} {{ left: -60px; right: -60px; top: -820px; bottom: 0; background: {drift(0,'chute')} 0 0 / 860px 820px; animation: s-chute 19s linear infinite, s-sway 3.6s ease-in-out infinite alternate; will-change: transform, translate; }}\n@keyframes s-chute {{ to {{ transform: translateY(820px); }} }}\n@keyframes s-sway {{ from {{ translate: -26px 0; }} to {{ translate: 26px 0; }} }}\n"
            o += f"{CA} {{ left: 50%; top: 50%; width: clamp(200px, 25vw, 400px); aspect-ratio: 42/15; background-size: 100% 100%; animation: s-plane 13s linear infinite -3s; will-change: transform; }}\n{A} {{ left: 50%; top: 50%; width: clamp(130px, 15vw, 230px); aspect-ratio: 3; background-size: 100% 100%; animation: s-dart 11s linear infinite -2s; will-change: transform; }}\n"
            def pl(t): x = -72+144*t; y = -22+9*math.sin(2*math.pi*t*1.5); return f"{x:.1f}vw", f"{y:.1f}vh", 11*math.cos(2*math.pi*t*1.5), 1
            o += kf('s-plane', pl)
            P = lambda t: (75-150*t-24*math.sin(6*math.pi*t+.4), 2-19*math.cos(6*math.pi*t+.4)+10*math.sin(2*math.pi*t)); prev = [None]
            def dr(t):
                (x1,y1),(x,y),(x2,y2) = P(t-.002),P(t),P(t+.002); r = math.degrees(math.atan2(y2-y1,x2-x1)); r += 360*round((prev[0]-r)/360) if prev[0] is not None else 0; prev[0] = r; return f"{x:.1f}vmax", f"{y:.1f}vmax", r, 1
            o += kf('s-dart', dr, 72)
    if n == 'moo':
        o += f"{CA} {{ background-image: {svg(240,150,cow(1,night))}; }}\n"
        if not night:
            trail = svg(240,150, ''.join(f"<g transform='translate({x} {y}) rotate({a}) scale({s})'>{AIR}</g>" for x,y,a,s in ((186,62,-14,.95),(112,96,18,.75),(44,56,-24,.6))))
            o += f"{RA} {{ left: 0; right: -1300px; top: 6vh; height: 560px; background: {drift(0,'wing')} 0 0 / 1300px 560px repeat-x; animation: s-wing 21s linear infinite, s-flap 1.5s ease-in-out infinite alternate; will-change: transform, translate; }}\n@keyframes s-wing {{ to {{ transform: translateX(-1300px); }} }}\n@keyframes s-flap {{ from {{ translate: 0 -13px; }} to {{ translate: 0 15px; }} }}\n"
            o += f"{CA}, {A} {{ left: 50%; top: 50%; width: clamp(130px, 17vw, 270px); aspect-ratio: 1.6; background-size: 100% 100%; will-change: transform; animation: s-hop 9s linear infinite; }}\n{A} {{ background-image: {trail}; animation-delay: .55s; animation-fill-mode: backwards; }}\n"
            o += kf('s-hop', lambda t: (f"{-66+132*t:.1f}vw", f"{27-40*abs(math.sin(4*math.pi*t)):.1f}vh", -22*math.cos((4*math.pi*t)%math.pi), 1), 64)
            o += kf('s-moon', lambda t: (f"{-66+132*t:.1f}vw", f"{34-73*math.exp(-((-66+132*t-33)/36)**2):.1f}vh", 0 if t in (0,1) else -30*math.sin(math.pi*2*min(max((t-.3)/.9,0),1)), 1), 64)
        else: o += f"{CA}, {A} {{ animation-name: s-moon; }}\n"
    return o + phone(night)
def phone(night): return f"@media (max-width: 700px) {{ {B} {{ background-size: 150px{', 900px 600px' if night else ''}; background-position: calc(100% + 20px) -42px{', 0 0' if night else ''}; }} }}\n@media (prefers-reduced-motion: reduce) {{ {', '.join(SIX)} {{ animation-play-state: paused !important; }} }}\n"

OF = {'meadow': 'moo', 'reef': 'coral', 'coast': 'airmail'}
