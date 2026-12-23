#!/usr/bin/env python3
"""Moo, Aurora and Coral: the theme's own sign-in background, set in motion. CSS only."""
from scenes import S, SIX
B, A, CB, CA, RB, RA = SIX
STILL = f"@media (prefers-reduced-motion: reduce) {{ {', '.join(SIX)} {{ animation-play-state: paused !important; }} }}\n"
HEAD = f"\n/* the background in motion */\n{', '.join(SIX)} {{ content: \"\"; position: fixed; max-width: none; z-index: -1; pointer-events: none; }}\n{S} {{ overflow-x: hidden; }}\n"
def moo():
    """Cow spots: one solid colour, so spots that meet melt together. box-shadow copies each spot, and the copies change shape with it."""
    k = '#2b2923'; o = HEAD + f"{S} {{ background: #1a1814; }}\n"
    #        left top  size(vmax)        copies: x y (vmax) and growth                 seconds: shape, travel
    L = [(B,  4,  6, 17, 12, ((46,14,1.5),(20,38,-2),(84,30,.5)), 7, 23), (A, 74, 4, 15, 18, ((-34,34,1),(-62,10,-3),(12,40,-1)), 9, 29), (CB, 22, 58, 20, 13, ((40,-20,-3),(58,8,1),(-24,-12,-2)), 8, 26),
         (CA, 60, 66, 12, 15, ((22,-18,2),(-46,-34,-1),(-16,6,-3)), 6.5, 19), (RB, -4, 40, 13, 15, ((30,-24,-3),(70,16,-1.5),(98,-8,1)), 10, 31), (RA, 84, 44, 16, 11, ((-22,-30,-2.5),(-78,-4,1),(-50,22,-1)), 7.5, 21)]
    for i,(l,x,y,w,h,sh,m,d) in enumerate(L):
        o += f"{l} {{ left: {x}vw; top: {y}vh; width: {w}vmax; height: {h}vmax; background: {k}; box-shadow: {', '.join(f'{a}vmax {b}vmax 0 {g}vmax {k}' for a,b,g in sh)}; animation: d-shape-{i%3} {m}s ease-in-out infinite alternate, d-roam-{i%3} {d}s ease-in-out -{i*3}s infinite alternate{'-reverse' if i>2 else ''}; will-change: transform; }}\n"
    R = [('62% 38% 45% 55% / 48% 60% 40% 52%','35% 65% 62% 38% / 62% 36% 64% 38%','54% 46% 30% 70% / 36% 58% 42% 64%'),('40% 60% 68% 32% / 58% 38% 62% 42%','66% 34% 40% 60% / 40% 66% 34% 60%','46% 54% 58% 42% / 66% 44% 56% 34%'),('70% 30% 52% 48% / 42% 54% 46% 58%','38% 62% 36% 64% / 60% 40% 60% 40%','58% 42% 66% 34% / 50% 64% 36% 50%')]
    for i,r in enumerate(R): o += f"@keyframes d-shape-{i} {{ 0% {{ border-radius: {r[0]}; }} 50% {{ border-radius: {r[1]}; }} 100% {{ border-radius: {r[2]}; }} }}\n"
    M = [('-5vmax, 3vmax','-14deg','7vmax, -5vmax','6deg','2vmax, 9vmax','19deg'),('6vmax, 5vmax','16deg','-6vmax, 8vmax','-4deg','-2vmax, -7vmax','-18deg'),('0, -8vmax','-20deg','9vmax, 2vmax','4deg','-7vmax, 6vmax','15deg')]
    for i,m in enumerate(M): o += f"@keyframes d-roam-{i} {{ 0% {{ transform: translate({m[0]}) rotate({m[1]}); }} 50% {{ transform: translate({m[2]}) rotate({m[3]}); }} 100% {{ transform: translate({m[4]}) rotate({m[5]}); }} }}\n"
    return o + STILL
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
def css(n, night):
    if n == 'moo': return '' if night else moo()
    if n == 'aurora': return '' if night else moves(n, FR[n]) + glow([E_(38,24,34,38,'#1fa98ab0'),E_(38,26,67,40,'#7a4be0b0'),E_(30,12,48,34,'#5fe6bf80'),E_(34,14,56,48,'#3f7fe880')], 'linear-gradient(#0a0d24, #161a44)') + STILL
    c = ('linear-gradient(#2a0f24, #5a1b33)', ('#a8412f','#5a1f5c','#c25a3c80','#7d2a4a90')) if night else ('linear-gradient(#7a2350, #b83a4c)', ('#ff8a66','#7d2a6b','#ffb27a90','#e0567c90'))
    return ('' if night else moves(n, FR[n])) + glow([E_(38,38,31,72,c[1][0]),E_(38,38,75,26,c[1][1]),E_(22,22,56,64,c[1][2]),E_(26,24,42,34,c[1][3])], c[0]) + ('' if night else STILL)
