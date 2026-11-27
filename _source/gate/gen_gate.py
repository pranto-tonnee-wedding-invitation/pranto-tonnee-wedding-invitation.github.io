"""Generate the watercolour palace gate artwork as SVG.

Outputs (next to this file):
  palace.svg  – full gate scene, 1600x1040 units (doorway left as a dark recess)
  door-l.svg  – left door leaf  (72x308 units, transparent outside the arch)
  door-r.svg  – right door leaf (mirror)

Render them to WebP with render_gate.mjs. Door rectangle inside the scene:
  x=728 y=612 w=144 h=308  ->  left 45.5%  top 58.846%  width 9%  height 29.615%
"""
import random
from pathlib import Path

random.seed(11)
HERE = Path(__file__).parent
W, H = 1600, 1040
DX, DY, DW, DH = 728, 612, 144, 308          # door rectangle

C = dict(
    paper='#f5f5f0', wall='#ebe8da', wall2='#dcdac8', wallhi='#f3f1e7', ground='#e7e8dc',
    sage1='#cbd3c3', sage2='#aab6a3', sage3='#889784', sage4='#6a7a66', sage5='#55654f',
    gold='#c6a466', golddk='#9a7a40', mauve='#7b4e5c', mauvedk='#5c3744', mauvehi='#966677',
    blush='#e5c9cc',
)

FILTERS = f'''
<filter id="wc" x="-4%" y="-4%" width="108%" height="108%" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency="0.028" numOctaves="2" seed="3" result="warp"/>
  <feDisplacementMap in="SourceGraphic" in2="warp" scale="7" xChannelSelector="R" yChannelSelector="G" result="wob"/>
  <feMorphology in="wob" operator="erode" radius="1.7" result="er"/>
  <feComposite in="wob" in2="er" operator="out" result="edge"/>
  <feColorMatrix in="edge" type="matrix" values="0.72 0 0 0 0  0 0.72 0 0 0  0 0 0.72 0 0  0 0 0 0.55 0" result="edk"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="2" seed="21" result="blot"/>
  <feColorMatrix in="blot" type="matrix" values="0 0 0 0 0.42  0 0 0 0 0.45  0 0 0 0 0.40  0 0 0 0.55 -0.3" result="blotA"/>
  <feComposite in="blotA" in2="wob" operator="in" result="blotIn"/>
  <feMerge><feMergeNode in="wob"/><feMergeNode in="blotIn"/><feMergeNode in="edk"/></feMerge>
</filter>
<filter id="wcLite" x="-10%" y="-10%" width="120%" height="120%">
  <feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="5" result="warp"/>
  <feDisplacementMap in="SourceGraphic" in2="warp" scale="3" xChannelSelector="R" yChannelSelector="G"/>
</filter>
<filter id="bush" x="-10%" y="-20%" width="120%" height="140%" color-interpolation-filters="sRGB">
  <feTurbulence type="fractalNoise" baseFrequency="0.04" numOctaves="3" seed="8" result="warp"/>
  <feDisplacementMap in="SourceGraphic" in2="warp" scale="22" xChannelSelector="R" yChannelSelector="G" result="wob"/>
  <feGaussianBlur in="wob" stdDeviation="0.8" result="soft"/>
  <feMorphology in="soft" operator="erode" radius="2" result="er"/>
  <feComposite in="soft" in2="er" operator="out" result="edge"/>
  <feColorMatrix in="edge" type="matrix" values="0.7 0 0 0 0  0 0.7 0 0 0  0 0 0.7 0 0  0 0 0 0.5 0" result="edk"/>
  <feMerge><feMergeNode in="soft"/><feMergeNode in="edk"/></feMerge>
</filter>
<filter id="wash" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="40"/></filter>
<filter id="paperTex" x="0" y="0" width="100%" height="100%">
  <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" seed="2" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.45  0 0 0 0 0.42  0 0 0 0 0.35  0 0 0 -0.9 0.62"/>
</filter>
'''

GRADS = f'''
<linearGradient id="gWall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C['wallhi']}"/><stop offset="1" stop-color="{C['wall']}"/></linearGradient>
<linearGradient id="gRecess" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C['sage5']}"/><stop offset=".55" stop-color="{C['sage4']}"/><stop offset="1" stop-color="{C['sage3']}"/></linearGradient>
<linearGradient id="gOpen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C['sage4']}"/><stop offset="1" stop-color="{C['sage3']}"/></linearGradient>
<linearGradient id="gDome" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C['sage2']}"/><stop offset=".45" stop-color="{C['sage1']}"/><stop offset="1" stop-color="{C['sage2']}"/></linearGradient>
<linearGradient id="gDoor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{C['mauvehi']}"/><stop offset=".5" stop-color="{C['mauve']}"/><stop offset="1" stop-color="{C['mauvedk']}"/></linearGradient>
<linearGradient id="gTower" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C['wallhi']}"/><stop offset=".6" stop-color="{C['wall']}"/><stop offset="1" stop-color="{C['wall2']}"/></linearGradient>
'''


def arch(x0, x1, top, spring, bottom):
    """Pointed (Mughal) arch opening from x0..x1, apex at `top`, springing line at `spring`."""
    cx = (x0 + x1) / 2
    w = x1 - x0
    return (f'M{x0:.1f} {bottom:.1f}V{spring:.1f}C{x0:.1f} {spring - (spring - top) * .55:.1f} '
            f'{cx - w * .22:.1f} {top + (spring - top) * .22:.1f} {cx:.1f} {top:.1f}'
            f'C{cx + w * .22:.1f} {top + (spring - top) * .22:.1f} {x1:.1f} {spring - (spring - top) * .55:.1f} {x1:.1f} {spring:.1f}V{bottom:.1f}Z')


def finial(cx, top, base, r=4.5):
    return (f'<rect x="{cx - 1.4:.1f}" y="{top:.1f}" width="2.8" height="{base - top:.1f}" fill="{C["gold"]}"/>'
            f'<circle cx="{cx:.1f}" cy="{top + (base - top) * .45:.1f}" r="{r}" fill="{C["gold"]}"/>'
            f'<path d="M{cx - 3:.1f} {top + 2:.1f}L{cx:.1f} {top - 9:.1f}L{cx + 3:.1f} {top + 2:.1f}Z" fill="{C["golddk"]}"/>')


def chhatri(cx, base_y, w=44, h=44):
    x0 = cx - w / 2
    dome_top = base_y - h - w * .62
    s = [f'<rect x="{x0:.1f}" y="{base_y - h:.1f}" width="{w}" height="{h}" fill="url(#gTower)"/>',
         f'<path d="{arch(cx - w * .24, cx + w * .24, base_y - h + 8, base_y - h + 18, base_y - 4)}" fill="url(#gOpen)"/>',
         f'<rect x="{x0 - 4:.1f}" y="{base_y - h - 6:.1f}" width="{w + 8}" height="7" fill="{C["wall2"]}"/>',
         f'<path d="M{x0 - 2:.1f} {base_y - h - 5:.1f}C{x0 - 6:.1f} {base_y - h - 30:.1f} {cx - 8:.1f} {dome_top + 6:.1f} {cx:.1f} {dome_top:.1f}'
         f'C{cx + 8:.1f} {dome_top + 6:.1f} {x0 + w + 6:.1f} {base_y - h - 30:.1f} {x0 + w + 2:.1f} {base_y - h - 5:.1f}Z" fill="url(#gDome)"/>']
    return ''.join(s), dome_top


def door_leaf(mirror=False):
    """One door leaf in a 72x308 box (left leaf; mirrored for the right)."""
    shape = 'M0 308V104C0 58 36 28 72 0V308Z'
    g = [f'<path d="{shape}" fill="url(#gDoor)"/>',
         # gold border following the outer edge
         f'<path d="M7 302V106C7 66 38 40 68 13" fill="none" stroke="{C["gold"]}" stroke-width="3"/>',
         f'<path d="M7 302H70" stroke="{C["gold"]}" stroke-width="3"/>',
         f'<path d="M70 14V302" stroke="{C["golddk"]}" stroke-width="2"/>',
         # upper panel
         f'<path d="M16 186V112C16 84 40 64 62 52V186Z" fill="{C["mauvedk"]}" fill-opacity=".35" stroke="{C["gold"]}" stroke-width="1.6"/>',
         f'<path d="M39 104L50 128L39 152L28 128Z" fill="none" stroke="{C["gold"]}" stroke-width="1.4"/>',
         f'<circle cx="39" cy="128" r="3.4" fill="{C["gold"]}"/>',
         # lower panel
         f'<rect x="16" y="208" width="46" height="82" fill="{C["mauvedk"]}" fill-opacity=".35" stroke="{C["gold"]}" stroke-width="1.6"/>',
         f'<path d="M39 222L53 249L39 276L25 249Z" fill="none" stroke="{C["gold"]}" stroke-width="1.4"/>',
         f'<circle cx="39" cy="249" r="3.4" fill="{C["gold"]}"/>',
         # ring handle near the meeting edge
         f'<circle cx="60" cy="196" r="5.5" fill="none" stroke="{C["gold"]}" stroke-width="2"/>']
    for x in range(18, 64, 8):
        g.append(f'<circle cx="{x}" cy="198" r="1.5" fill="{C["gold"]}"/>')
        g.append(f'<circle cx="{x}" cy="296" r="1.5" fill="{C["gold"]}"/>')
    inner = ''.join(g)
    if mirror:
        inner = f'<g transform="translate(72 0) scale(-1 1)">{inner}</g>'
    return inner


def palace():
    o = []
    a = o.append
    a(f'<rect width="{W}" height="{H}" fill="{C["paper"]}"/>')
    # soft sky washes
    a(f'<g filter="url(#wash)" opacity=".28"><ellipse cx="230" cy="160" rx="300" ry="120" fill="{C["sage1"]}"/>'
      f'<ellipse cx="1380" cy="210" rx="330" ry="130" fill="{C["sage1"]}"/><ellipse cx="800" cy="120" rx="240" ry="70" fill="{C["blush"]}" opacity=".6"/></g>')

    # ---------- wings ----------
    wing = [f'<rect x="20" y="598" width="1560" height="312" fill="url(#gWall)"/>',
            f'<rect x="14" y="586" width="1572" height="14" fill="{C["wall2"]}"/>']
    for x in range(22, 1580, 22):
        wing.append(f'<path d="M{x - 8} 587C{x - 7} 580 {x - 3} 577 {x} 572C{x + 3} 577 {x + 7} 580 {x + 8} 587Z" fill="{C["wall"]}"/>')
    wing.append(f'<rect x="20" y="748" width="1560" height="12" fill="{C["sage1"]}"/>')
    wing.append(f'<rect x="20" y="896" width="1560" height="14" fill="{C["wall2"]}"/>')
    a(f'<g filter="url(#wc)">{"".join(wing)}</g>')

    centers = [96, 180, 264, 348, 432, 516]
    opens = []
    for cx in centers + [W - c for c in centers]:
        f1 = random.choice(['url(#gOpen)', C['sage3'], C['sage4']])
        opens.append(f'<path d="{arch(cx - 27, cx + 27, 772, 806, 896)}" fill="{f1}"/>')
        opens.append(f'<path d="{arch(cx - 21, cx + 21, 646, 676, 742)}" fill="{random.choice(["url(#gOpen)", C["sage3"]])}"/>')
    a(f'<g filter="url(#wc)">{"".join(opens)}</g>')
    # light frames around wing openings
    frames = []
    for cx in centers + [W - c for c in centers]:
        frames.append(f'<path d="{arch(cx - 33, cx + 33, 764, 804, 896)}" fill="none" stroke="{C["wallhi"]}" stroke-width="3"/>')
    a(f'<g filter="url(#wcLite)" opacity=".9">{"".join(frames)}</g>')

    # chhatris on the wing roofline
    ch, fin = [], []
    for cx in [110, 300, 470, 1130, 1300, 1490]:
        s, top = chhatri(cx, 586)
        ch.append(s)
        fin.append(finial(cx, top - 34, top + 2))
    a(f'<g filter="url(#wc)">{"".join(ch)}</g>')

    # ---------- central dome (behind the gateway) ----------
    dome = [f'<rect x="684" y="372" width="232" height="70" fill="url(#gTower)"/>']
    for cx in [714, 757, 800, 843, 886]:
        dome.append(f'<path d="{arch(cx - 10, cx + 10, 386, 398, 432)}" fill="{C["sage3"]}"/>')
    dome.append(f'<rect x="676" y="362" width="248" height="12" fill="{C["wall2"]}"/>')
    dome.append('<path d="M684 364C610 332 640 262 800 236C960 262 990 332 916 364Z" fill="url(#gDome)"/>')
    for k in range(1, 6):
        x = 684 + k * 232 / 6
        dome.append(f'<path d="M{x:.0f} 364C{x - (800 - x) * .25:.0f} 320 {800 + (x - 800) * .3:.0f} 262 800 238" fill="none" stroke="{C["sage2"]}" stroke-width="2"/>')
    a(f'<g filter="url(#wc)">{"".join(dome)}</g>')
    fin.append(finial(800, 190, 240, 6))

    # ---------- flanking towers ----------
    tw = []
    for cx in [566, 1034]:
        tw.append(f'<rect x="{cx - 24}" y="372" width="48" height="530" fill="url(#gTower)"/>')
        for y in [512, 684]:
            tw.append(f'<rect x="{cx - 33}" y="{y}" width="66" height="13" fill="{C["wall2"]}"/>')
            tw.append(f'<path d="M{cx - 30} {y + 13}L{cx - 24} {y + 26}H{cx + 24}L{cx + 30} {y + 13}Z" fill="{C["wall"]}"/>')
        for y in [420, 586, 760]:
            tw.append(f'<path d="{arch(cx - 9, cx + 9, y, y + 10, y + 46)}" fill="{C["sage3"]}"/>')
        s, top = chhatri(cx, 374, w=52, h=36)
        tw.append(s)
        fin.append(finial(cx, top - 38, top + 2, 5))
    a(f'<g filter="url(#wc)">{"".join(tw)}</g>')

    # ---------- gateway (pishtaq) ----------
    gw = ['<rect x="604" y="428" width="392" height="486" fill="url(#gWall)"/>',
          f'<rect x="596" y="414" width="408" height="16" fill="{C["wall2"]}"/>']
    for x in range(608, 1000, 20):
        gw.append(f'<path d="M{x - 7} 415C{x - 6} 408 {x - 3} 405 {x} 400C{x + 3} 405 {x + 6} 408 {x + 7} 415Z" fill="{C["wall"]}"/>')
    a(f'<g filter="url(#wc)">{"".join(gw)}</g>')
    # small chhatris on the gateway corners
    gc = []
    for cx in [620, 980]:
        s, top = chhatri(cx, 414, w=34, h=30)
        gc.append(s)
        fin.append(finial(cx, top - 26, top + 2, 3.6))
    a(f'<g filter="url(#wc)">{"".join(gc)}</g>')

    # gateway frame lines + rosettes
    deco = [f'<rect x="622" y="446" width="356" height="468" fill="none" stroke="{C["sage2"]}" stroke-width="3"/>',
            f'<rect x="634" y="458" width="332" height="456" fill="none" stroke="{C["gold"]}" stroke-width="1.6"/>']
    for cx in [684, 916]:
        deco.append(f'<circle cx="{cx}" cy="528" r="21" fill="{C["wallhi"]}" stroke="{C["gold"]}" stroke-width="2"/>')
        for k in range(8):
            deco.append(f'<ellipse cx="{cx}" cy="515" rx="4" ry="9" fill="{C["gold"]}" opacity=".75" transform="rotate({k * 45} {cx} 528)"/>')
        deco.append(f'<circle cx="{cx}" cy="528" r="5" fill="{C["golddk"]}"/>')
    a(f'<g filter="url(#wcLite)">{"".join(deco)}</g>')

    # great arch recess with fan ribs
    recess = arch(668, 932, 500, 652, 914)
    a(f'<clipPath id="recessClip"><path d="{recess}"/></clipPath>')
    rc = [f'<path d="{recess}" fill="url(#gRecess)"/>']
    for k in range(13):
        t = k / 12
        x = 668 + t * 264
        y = 652 - (1 - abs(t - .5) * 2) ** .8 * 152
        rc.append(f'<path d="M800 640L{x:.1f} {y:.1f}" stroke="{C["sage2"]}" stroke-width="2" opacity=".5"/>')
    a(f'<g filter="url(#wc)" clip-path="url(#recessClip)">{"".join(rc)}</g>')
    a(f'<path d="{arch(662, 938, 492, 652, 914)}" fill="none" stroke="{C["wallhi"]}" stroke-width="7" filter="url(#wcLite)"/>')
    a(f'<path d="{arch(662, 938, 492, 652, 914)}" fill="none" stroke="{C["gold"]}" stroke-width="1.6" filter="url(#wcLite)"/>')

    # door surround (the doors themselves are separate images)
    door_arch = f'M{DX} {DY + DH}V{DY + 104}C{DX} {DY + 58} {DX + 36} {DY + 28} {DX + 72} {DY}C{DX + 108} {DY + 28} {DX + 144} {DY + 58} {DX + 144} {DY + 104}V{DY + DH}Z'
    surround = (f'M{DX - 12} {DY + DH}V{DY + 100}C{DX - 12} {DY + 48} {DX + 30} {DY + 14} {DX + 72} {DY - 14}'
                f'C{DX + 114} {DY + 14} {DX + 156} {DY + 48} {DX + 156} {DY + 100}V{DY + DH}Z')
    a(f'<g filter="url(#wcLite)"><path d="{surround}" fill="{C["wallhi"]}" stroke="{C["gold"]}" stroke-width="2"/>'
      f'<path d="{door_arch}" fill="{C["sage5"]}"/></g>')

    # finials (gold) on top of everything above
    a(f'<g filter="url(#wcLite)">{"".join(fin)}</g>')

    # ---------- ground, steps, path ----------
    a(f'<g filter="url(#wc)"><rect x="0" y="910" width="{W}" height="{H - 910}" fill="{C["ground"]}"/>'
      f'<path d="M640 980L520 1040H1080L960 980Z" fill="{C["wallhi"]}"/>'
      f'<rect x="676" y="914" width="248" height="22" fill="{C["wallhi"]}"/>'
      f'<rect x="656" y="936" width="288" height="22" fill="{C["wall"]}"/>'
      f'<rect x="636" y="958" width="328" height="22" fill="{C["wallhi"]}"/></g>')
    a(f'<g opacity=".6"><path d="M676 936H924M656 958H944M636 980H964" stroke="{C["wall2"]}" stroke-width="2"/></g>')

    # ---------- bushes ----------
    for side in (0, 1):
        blobs = []
        for _ in range(70):
            x = random.uniform(-20, 600)
            y = random.uniform(900, 1060)
            if x > 470 and y > 960:
                continue
            r = random.uniform(22, 56)
            col = random.choice([C['sage2'], C['sage3'], C['sage1'], C['sage3'], C['sage4']])
            if side:
                x = W - x
            blobs.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.0f}" fill="{col}"/>')
        a(f'<g filter="url(#bush)" opacity=".95">{"".join(blobs)}</g>')
        dots = []
        for _ in range(26):
            x = random.uniform(10, 560)
            y = random.uniform(915, 1030)
            if side:
                x = W - x
            dots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.uniform(3, 6):.1f}" fill="{random.choice([C["blush"], C["mauvehi"], C["wallhi"]])}"/>')
        a(f'<g filter="url(#wcLite)" opacity=".85">{"".join(dots)}</g>')

    # paper grain over everything
    a(f'<rect width="{W}" height="{H}" filter="url(#paperTex)" opacity=".55" style="mix-blend-mode:multiply"/>')
    return ''.join(o)


def svg(body, vb, w, h, bg=True):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">'
            f'<defs>{FILTERS}{GRADS}</defs>{body}</svg>')


(HERE / 'palace.svg').write_text(svg(palace(), f'0 0 {W} {H}', 2400, 1560))
door_filter = '<g filter="url(#wcLite)">{}</g>'
(HERE / 'door-l.svg').write_text(svg(door_filter.format(door_leaf()), '0 0 72 308', 288, 1232))
(HERE / 'door-r.svg').write_text(svg(door_filter.format(door_leaf(True)), '0 0 72 308', 288, 1232))
print('written', [p.name for p in HERE.glob('*.svg')])
