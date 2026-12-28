"""Spielbare Charaktere für tools/make_figures.py (Phase 16, Stufe 4c Gruppe 4).

Alle Charaktere teilen den Bulbro-Stil: große dunkle Kulleraugen mit zwei Glanzpunkten, Wangenröte,
sichtbarer Glühfaden oder Leuchtkörper, Glasreflexe und je ein eigenes Accessoire. Format 72 x 96 wie
bisher (Füße bei y 92), top gibt Platz nach oben für Flammen, Rotoren und Funken. Kein Randlicht:
die Helden leuchten selbst und heben sich so von den violetten Gegnern ab.
"""
import math

from figure_kit import Figure, INK, blob, ellipse_points, f

METAL = "#8E949B"
METAL_SHADE = "#5E636A"
METAL_LIGHT = "#C9CED3"
TIP = "#5A5F66"
TIP_SHADE = "#3E4248"
GOLD = "#E8B53A"
GOLD_SHADE = "#A97A1E"
GOLD_LIGHT = "#FFE08A"
CHEEK = "#FF8E6E"
RED = "#E74C3C"
RED_SHADE = "#A8322A"
RED_LIGHT = "#FF7A6B"
LEATHER = "#8B5A3C"
LEATHER_SHADE = "#5E3A26"
PLASTIC = "#3A3542"
PLASTIC_SHADE = "#24202B"
PLASTIC_LIGHT = "#5A5466"
WAX = "#F4EFE2"
WAX_SHADE = "#CFC6B2"
FLAME = "#FF8C42"
FLAME_HOT = "#FFD43B"

# Glaskolben der Standardbirne (Bezug für alle Birnen-Charaktere).
BULB = [(36, 6), (48, 9), (58, 18), (63, 31), (61, 44), (54, 54), (49, 60), (48, 66), (24, 66), (23, 60),
        (18, 54), (11, 44), (9, 31), (14, 18), (24, 9)]


# --- gemeinsame Bausteine ---

def screw_base(fig, cx=36, y0=62, half=12, name="base"):
    """Gewindesockel mit zwei Gewindegängen und Kontaktspitze (wie bei Bulbro)."""
    base = fig.part(name)
    yb = y0 + 23
    base.shape([(cx - 6, yb - 2), (cx + 6, yb - 2), (cx + 5.5, yb + 3.5), (cx, yb + 6), (cx - 5.5, yb + 3.5)], TIP, TIP_SHADE,
               shift=(1, 1), light=[(ellipse_points(cx - 3.5, yb + 0.5, 2, 1, 6), "#8A9097")])
    base.shape([(cx - half, y0), (cx + half, y0), (cx + half - 1, yb - 5), (cx + half - 5, yb), (cx - half + 5, yb),
                (cx - half + 1, yb - 5)], METAL, METAL_SHADE, kind="polygon", shift=(3, 0),
               light=[([(cx - half + 3, y0 + 1), (cx - half + 6.5, y0 + 1), (cx - half + 6.5, yb - 1), (cx - half + 4, yb - 2)], METAL_LIGHT)])
    for dy in (7.5, 13.5):
        y = y0 + dy
        base.limb([(cx - half - 1.5, y + 1), (cx, y), (cx + half + 1.5, y - 1)], [3.4, 3.8, 3.4], METAL, METAL_SHADE,
                  light=[(ellipse_points(cx - 6, y - 0.6, 6, 0.8, 8, -4), METAL_LIGHT)], steps=4)
    base.limb([(cx - half + 2, yb - 3.8), (cx, yb - 4.4), (cx + half - 2, yb - 5)], [2.6, 3, 2.6], METAL, METAL_SHADE, steps=4)
    return base


def bulb(fig, color, shade, light, glow=None, name="glass", pts=None, details=None):
    """Birnenförmiger Glaskolben mit Innenlicht und hellem Fleck über dem Sockel."""
    glass = fig.part(name)
    if glow:
        glass.glow(36, 34, 33, 31, glow, 0.35)
    glass.shape(pts or BULB, color, shade, shift=(3.4, 3.4), light=[(blob(31, 28, 19, 17, fig.rng, 12, 0.03), light)],
                details=(details or []) + ['<ellipse cx="36" cy="51" rx="10" ry="5" fill="#FFFFFF" opacity="0.3"/>'])
    return glass


def filament(part, cx=36, cy=51, color="#E8731C", core="#FFF6CF", glow="#FFB347", post="#8A6A3A", width=13, amp=2.2):
    """Glühwendel auf zwei Haltedrähten."""
    part.raw('<path d="M%s,%s L%s,%s M%s,%s L%s,%s" stroke="%s" stroke-width="1.1" fill="none"/>'
             % (f(cx - 5), f(cy + 15), f(cx - 6), f(cy + 1), f(cx + 5), f(cy + 15), f(cx + 6), f(cy + 1), post))
    part.glow(cx, cy, width, 7, glow, 0.8)
    n = 13
    coil = [(cx - width / 2.0 + i * width / (n - 1), cy + (-amp if i % 2 else amp) * (0.6 + 0.4 * math.sin(i / 12.0 * math.pi)))
            for i in range(n)]
    part.stroke(coil, [1.6] * 3, color, steps=4)
    part.stroke(coil, [0.7] * 3, core, steps=4)


def shine(part, dx=0.0, dy=0.0, s=1.0):
    """Glasreflexe: langer Streifen links, Punkt unten, zwei Fensterchen oben rechts."""
    def p(x, y):
        return (36 + (x - 36) * s + dx, 36 + (y - 36) * s + dy)
    part.stroke([p(17, 20), p(13, 28), p(12.5, 37), p(14.5, 44)], [1.0 * s, 3.2 * s, 2.6 * s, 0.6 * s], "#FFFFFF", opacity=0.9)
    x, y = p(18, 49)
    part.raw('<circle cx="%s" cy="%s" r="%s" fill="#FFFFFF" opacity="0.85"/>' % (f(x), f(y), f(1.6 * s)))
    for (rx, ry, w, h, o) in ((46, 14, 3.4, 5.4, 0.7), (50.5, 17.5, 2.6, 4.4, 0.6)):
        x, y = p(rx, ry)
        part.raw('<rect x="%s" y="%s" width="%s" height="%s" rx="1.1" fill="#FFFFFF" opacity="%s" transform="rotate(28 %s %s)"/>'
                 % (f(x), f(y), f(w * s), f(h * s), f(o), f(x + 1), f(y + 3)))


def streak(part, points, widths, opacity=0.85):
    part.stroke(points, widths, "#FFFFFF", opacity=opacity)


def cheeks(part, cx, cy, gap, rx=4.5, ry=2.6, color=CHEEK, opacity=0.6):
    part.raw('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" opacity="%s"/><ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s" opacity="%s"/>'
             % (f(cx - gap), f(cy), f(rx), f(ry), color, f(opacity), f(cx + gap), f(cy), f(rx), f(ry), color, f(opacity)))


def eyes(fig, part, cx, cy, gap, rx=5.8, ry=8.0, lid="#FFE27A", look=0.0, cover=0.0, cover_tilt=0.0):
    """Bulbro-Augen: dunkle Ovale mit großem und kleinem Glanzpunkt. cover = Anteil des Oberlids (müde/grimmig),
    cover_tilt hebt das Lid außen (> 0 böse) bzw. innen (< 0 traurig)."""
    for side, x in ((-1, cx - gap), (1, cx + gap)):
        details = ['<circle cx="%s" cy="%s" r="%s" fill="#FFFFFF"/><circle cx="%s" cy="%s" r="%s" fill="#FFFFFF"/>'
                   % (f(x + rx * 0.34 + look), f(cy - ry * 0.44), f(rx * 0.41), f(x - rx * 0.26 + look), f(cy + ry * 0.5), f(rx * 0.19))]
        if cover:
            edge = cy - ry + 2 * ry * cover
            inner_y = edge + cover_tilt * ry * 0.5
            outer_y = edge - cover_tilt * ry * 0.5
            x_in, x_out = x - side * rx * 1.2, x + side * rx * 1.2
            details.append('<path d="M%s,%s L%s,%s L%s,%s L%s,%s Z" fill="%s"/>'
                           % (f(x_in), f(cy - ry * 1.3), f(x_out), f(cy - ry * 1.3), f(x_out), f(outer_y), f(x_in), f(inner_y), lid))
            details.append('<path d="M%s,%s L%s,%s" stroke="%s" stroke-width="%s" stroke-linecap="round"/>'
                           % (f(x_in), f(inner_y), f(x_out), f(outer_y), INK, f(max(1.0, ry * 0.18))))
        part.shape(ellipse_points(x, cy, rx, ry, 12), INK, ink=False, edge=0, details=details)
        fig.add_blink(part.name, x, cy, rx, ry, lid)


def brows(part, cx, cy, gap, w=5.0, tilt=0.0, width=1.6):
    """Brauen; tilt > 0 zieht die Innenseite nach unten (entschlossen/böse)."""
    for side in (-1, 1):
        x = cx + side * gap
        part.stroke([(x - side * w, cy + tilt), (x, cy - 1.4 + tilt * 0.3), (x + side * w, cy - tilt * 0.4)],
                    [width * 0.4, width, width * 0.4])


def smile(part, cx, cy, w=5.0, width=1.8):
    part.stroke([(cx - w, cy), (cx - w * 0.5, cy + w * 0.45), (cx, cy + w * 0.55), (cx + w * 0.5, cy + w * 0.45), (cx + w, cy)],
                [width * 0.35, width, width, width, width * 0.35], steps=4)


def open_mouth(part, cx, cy, w=6.0, tongue="#E86A6A", teeth=0):
    k = w / 6.0
    part.mouth([(cx - w, cy), (cx, cy + 1.5 * k), (cx + w, cy), (cx + 4 * k, cy + 4.5 * k), (cx, cy + 6 * k), (cx - 4 * k, cy + 4.5 * k)],
               inner="#5A1A1A", tongue=tongue, teeth_top=teeth, edge=1.1)


def spark(part, cx, cy, r, color="#FFFFFF", opacity=0.95):
    """Vierzackiger Funkelstern."""
    pts = []
    for i in range(8):
        a = i * math.pi / 4.0 - math.pi / 2.0
        rr = r if i % 2 == 0 else r * 0.3
        pts.append("%s,%s" % (f(cx + math.cos(a) * rr), f(cy + math.sin(a) * rr)))
    part.raw('<polygon points="%s" fill="%s" opacity="%s"/>' % (" ".join(pts), color, f(opacity)))


def bolt(part, x, y, s, color=FLAME_HOT, shade="#E0A21A"):
    """Blitz-Symbol (Zickzack) mit Kontur."""
    pts = [(x + 2 * s, y), (x - 3 * s, y + 9 * s), (x + 0.5 * s, y + 9 * s), (x - 2 * s, y + 17 * s), (x + 5 * s, y + 6.5 * s),
           (x + 1.2 * s, y + 6.5 * s), (x + 4 * s, y)]
    part.shape(pts, color, shade, kind="polygon", shift=(0.6 * s, 0.8 * s), edge=1.0)


def crescent(cx, cy, r, icx, icy, ir, n=13):
    """Mondsichel: Außenkreis ohne den verschobenen Innenkreis."""
    def arc(ox, oy, rad, start, keep):
        pts = []
        for i in range(240):
            a = start + i * math.tau / 240
            p = (ox + rad * math.cos(a), oy + rad * math.sin(a))
            if keep(p):
                pts.append(p)
        step = max(1, len(pts) // n)
        return pts[::step] + [pts[-1]]
    toward = math.atan2(icy - cy, icx - cx)
    outer = arc(cx, cy, r, toward, lambda p: math.hypot(p[0] - icx, p[1] - icy) > ir)
    away = math.atan2(icy - cy, icx - cx)
    inner = arc(icx, icy, ir, away, lambda p: math.hypot(p[0] - cx, p[1] - cy) < r)
    if math.dist(outer[-1], inner[0]) > math.dist(outer[-1], inner[-1]):
        inner.reverse()
    return outer + inner[1:-1]


# --- Charaktere ---

def blitzlicht():
    """Aufsteckblitz: weißer Kopf mit Blitzfenster, Griff mit Rillen, Blitzschuh, Blitz-Antenne."""
    fig = Figure("blitzlicht", 72, 96, seed=71, top=6)
    rng = fig.rng
    fig.ground_shadow(36, 92, 17, 3.4)
    shoe = fig.part("shoe")
    shoe.shape([(22, 84), (50, 84), (52, 89), (20, 89)], METAL, METAL_SHADE, kind="polygon", shift=(1, 1),
               light=[([(23, 84.6), (49, 84.6), (49, 86), (23, 86)], METAL_LIGHT)])
    shoe.raw('<rect x="28" y="89" width="16" height="2.4" rx="0.8" fill="%s"/>' % TIP)
    grip = fig.part("grip")
    grip.shape([(25, 54), (47, 54), (46, 85), (26, 85)], PLASTIC, PLASTIC_SHADE, kind="polygon", shift=(2.4, 0),
               light=[([(27, 55), (30.5, 55), (30.5, 84), (28, 84)], PLASTIC_LIGHT)],
               details=['<path d="M26,%s H46" stroke="%s" stroke-width="1.2"/>' % (y, PLASTIC_SHADE) for y in (62, 67, 72, 77)])
    grip.raw('<circle cx="41" cy="58.5" r="1.6" fill="#7ED957"/>')
    head = fig.part("head")
    head.shape([(14, 22), (58, 22), (60, 26), (60, 52), (57, 56), (15, 56), (12, 52), (12, 26)], "#F4F1EA", "#C9C2B4",
               kind="smooth", shift=(3, 3), light=[(blob(28, 34, 12, 9, rng, 10, 0.03), "#FFFFFF")])
    head.shape([(18, 25), (54, 25), (55, 33), (17, 33)], "#FFE066", "#E8B23A", kind="polygon", shift=(0.8, 1.2),
               light=[([(19, 25.6), (53, 25.6), (53, 27.6), (19, 27.6)], "#FFF6C8")],
               details=['<path d="M%s,25 V33" stroke="#E8B23A" stroke-width="0.8"/>' % x for x in (24, 30, 36, 42, 48)])
    head.glow(36, 29, 22, 8, "#FFE066", 0.5)
    antenna = fig.part("antenna")
    antenna.glow(37, 8, 12, 12, FLAME_HOT, 0.6)
    bolt(antenna, 35, -2, 1.25)
    face = fig.part("face")
    cheeks(face, 36, 48, 15, 4, 2.2)
    eyes(fig, face, 36, 42, 8.5, 4.6, 6.2, lid="#F4F1EA")
    smile(face, 36, 49, 4.5)
    streak(face, [(16, 30), (15, 38), (16, 46)], [0.6, 2.2, 0.6], 0.9)
    return fig


def discokugel():
    """Spiegelkugel mit Kachelraster, bunten Lichtflecken, Aufhängung und Funkeln."""
    fig = Figure("discokugel", 72, 96, seed=72, top=4)
    rng = fig.rng
    fig.ground_shadow(36, 92, 16, 3.2, 0.3)
    hook = fig.part("hook")
    hook.raw('<path d="M36,1 C40,1 40,7 36,7 C32,7 32,1 36,1 Z" fill="none" stroke="%s" stroke-width="2.6"/>' % METAL_SHADE)
    hook.shape([(31, 15), (41, 15), (42, 22), (30, 22)], METAL, METAL_SHADE, kind="polygon", shift=(1, 1),
               light=[([(32, 15.6), (34.5, 15.6), (34.5, 21.4), (32, 21.4)], METAL_LIGHT)])
    hook.limb([(36, 7), (36, 15)], [2, 2], METAL, METAL_SHADE, steps=2)
    ball = fig.part("ball")
    tiles = []
    for i in range(1, 8):
        y = 22 + i * 7.1
        half = math.sqrt(max(0.0, 28.5 ** 2 - (y - 50) ** 2))
        tiles.append('<path d="M%s,%s Q36,%s %s,%s" stroke="#6E7584" stroke-width="0.9" fill="none"/>'
                     % (f(36 - half), f(y), f(y + 2.2), f(36 + half), f(y)))
    for k in range(-3, 4):
        bend = k * 10.2
        tiles.append('<path d="M%s,21.5 Q%s,50 %s,78.5" stroke="#6E7584" stroke-width="0.9" fill="none"/>'
                     % (f(36 + bend * 0.12), f(36 + bend * 1.5), f(36 + bend * 0.12)))
    colors = ["#FFFFFF", "#E5E9F0", "#C9A8F2", "#8FE3FF", "#FFB3E6", "#FFFFFF", "#FFE58A"]
    for _ in range(16):
        x = rng.uniform(14, 58)
        y = rng.uniform(28, 74)
        if math.hypot(x - 36, y - 50) > 24 or (24 < x < 48 and 38 < y < 62):
            continue
        tiles.append('<rect x="%s" y="%s" width="5" height="5" fill="%s" opacity="0.9" transform="rotate(%s %s %s)"/>'
                     % (f(x), f(y), rng.choice(colors), f(rng.uniform(-12, 12)), f(x), f(y)))
    ball.shape(ellipse_points(36, 50, 28.5, 28.5, 18), "#B9BEC8", "#7E8594", shift=(4, 4),
               light=[(blob(28, 40, 14, 12, rng, 10, 0.03), "#D8DCE3")], details=tiles)
    face = fig.part("face")
    cheeks(face, 36, 57, 13, 3.8, 2.2, "#FF7FB0")
    eyes(fig, face, 36, 50, 7.5, 4.4, 6.2, lid="#C3C8D1")
    smile(face, 36, 58, 4.2)
    streak(face, [(16, 40), (13, 48), (14, 56)], [0.6, 2.6, 0.6])
    sparks = fig.part("sparkles")
    for x, y, r in ((10, 30, 5), (62, 26, 4), (64, 64, 5.5), (8, 70, 3.5)):
        spark(sparks, x, y, r, rng.choice(["#FFFFFF", "#FFE58A", "#C9A8F2"]))
    return fig


def drohnenleuchte():
    """Orange Birne mit Rotor auf dem Kopf und Fliegerbrille."""
    fig = Figure("drohnenleuchte", 72, 96, seed=73, top=12)
    fig.ground_shadow(36, 92, 18, 3.6)
    screw_base(fig)
    bulb(fig, "#FFB347", "#E08326", "#FFD9A0", glow="#FFD27A")
    filament(fig.part("filament"), 36, 52, color="#C2410C")
    rotor = fig.part("rotor")
    rotor.limb([(36, 8), (36, -3)], [3.2, 2.4], METAL, METAL_SHADE, steps=3)
    rotor.shape(ellipse_points(22.5, -5, 13.5, 2.7, 14), "#D8DDE2", METAL, shift=(0.6, 1.2))
    rotor.shape(ellipse_points(49.5, -5, 13.5, 2.7, 14), "#D8DDE2", METAL, shift=(0.6, 1.2))
    rotor.shape(ellipse_points(36, -4.5, 3.6, 3, 10), RED, RED_SHADE, shift=(0.6, 0.8))
    shine(fig.part("reflections"))
    goggles = fig.part("goggles")
    goggles.limb([(9, 24), (20, 19.5), (36, 18.5), (52, 19.5), (63, 24)], [3.2, 3.8, 3.6, 3.8, 3.2], LEATHER, LEATHER_SHADE)
    for x in (26, 46):
        goggles.shape(ellipse_points(x, 20, 7.6, 7, 14), GOLD, GOLD_SHADE, shift=(0.8, 1.2))
        goggles.shape(ellipse_points(x, 20, 5.2, 4.7, 12), "#9BE4F5", "#4FAFC9", shift=(1, 1.2), ink=False,
                      light=[(ellipse_points(x - 1.6, 18.4, 2.2, 1.6, 8), "#FFFFFF")])
    face = fig.part("face")
    cheeks(face, 36, 41, 17)
    eyes(fig, face, 36, 34, 8.5, 5.2, 7, lid="#FFB347")
    open_mouth(face, 36, 42, 5)
    return fig


def gewaechshauslampe():
    """Grüne Birne, aus der Blätter sprießen; Ranke statt Glühwendel."""
    fig = Figure("gewaechshauslampe", 72, 96, seed=74, top=8)
    fig.ground_shadow(36, 92, 20, 3.6)
    leaves = fig.part("leaves")
    for side in (-1, 1):
        x0 = 36 + side * 10
        tip = (36 + side * 33, 64)
        pts = [(x0, 72), (36 + side * 20, 62), tip, (36 + side * 22, 72), (x0, 76)]
        leaves.shape(pts, "#5FBF4A", "#3E8F34", shift=(0, 2),
                     details=['<path d="M%s,74 Q%s,68 %s,%s" stroke="#3E8F34" stroke-width="1" fill="none"/>'
                              % (f(x0), f(36 + side * 21), f(tip[0] - side * 3), f(tip[1] + 1))])
    screw_base(fig)
    bulb(fig, "#A8E66A", "#6FB842", "#D9FFB0", glow="#9BE36A")
    vine = fig.part("filament")
    vine.raw('<path d="M31,66 L30,54 M41,66 L42,54" stroke="#5E7A3A" stroke-width="1.1" fill="none"/>')
    vine.glow(36, 51, 12, 7, "#E6FF9A", 0.8)
    vine.stroke([(29, 53), (32, 49), (35, 53), (38, 49), (41, 53), (43, 50)], [1.4, 1.8, 1.8, 1.8, 1.4, 0.6], "#3E8F34", steps=5)
    vine.raw('<ellipse cx="44" cy="48.5" rx="2.6" ry="1.4" fill="#7ED957" transform="rotate(-30 44 48.5)"/>')
    shine(fig.part("reflections"))
    sprout = fig.part("sprout")
    sprout.limb([(36, 7), (36.5, 1), (35, -3)], [2, 1.6, 1.2], "#5FBF4A", "#3E8F34", steps=4)
    sprout.shape([(36, -2), (29, -7), (24, -4), (29, 0)], "#7ED957", "#4FA83E", shift=(0.5, 1))
    sprout.shape([(36, -2), (43, -8), (48, -5), (42, 0)], "#7ED957", "#4FA83E", shift=(0.5, 1))
    face = fig.part("face")
    cheeks(face, 36, 39, 17)
    eyes(fig, face, 36, 30, 9, 5.6, 7.6, lid="#A8E66A")
    smile(face, 36, 40, 5)
    return fig


def gluehfaden_boxer():
    """Orange Birne mit Stirnband, kräftigem Glühfaden-Schnauzer und Boxhandschuhen."""
    fig = Figure("gluehfaden_boxer", 72, 96, seed=75, top=2)
    fig.ground_shadow(36, 92, 20, 3.6)
    screw_base(fig)
    bulb(fig, "#FFB347", "#E08326", "#FFD9A0", glow="#FFB347")
    fil = fig.part("filament")
    fil.raw('<path d="M30,66 L29,50 M42,66 L43,50" stroke="#8A6A3A" stroke-width="1.2" fill="none"/>')
    fil.glow(36, 47, 15, 7, "#FFB347", 0.9)
    stache = [(26, 50), (29, 45), (33, 44), (36, 46), (39, 44), (43, 45), (46, 50)]
    fil.stroke(stache, [1.2, 2.6, 2.8, 2.4, 2.8, 2.6, 1.2], "#C2410C", steps=5)
    fil.stroke(stache, [0.4, 1, 1.1, 0.9, 1.1, 1, 0.4], "#FFF6CF", steps=5)
    shine(fig.part("reflections"))
    band = fig.part("headband")
    band.limb([(57, 20), (64, 16), (70, 18)], [3.6, 2.8, 1], RED, RED_SHADE, steps=5)
    band.limb([(57, 22), (64, 25), (69, 30)], [3.4, 2.6, 1], RED, RED_SHADE, steps=5)
    band.shape([(12, 22), (24, 15.5), (36, 14), (48, 15.5), (60, 21), (61, 26), (48, 21), (36, 19.6), (24, 21), (11, 27.5)],
               RED, RED_SHADE, shift=(0.6, 1.4), light=[(ellipse_points(26, 17.6, 6, 1, 8, -8), RED_LIGHT)])
    band.shape(blob(58.5, 23, 3.4, 3.2, fig.rng, 9, 0.05), "#D63F30", RED_SHADE, shift=(0.5, 0.7))
    face = fig.part("face")
    cheeks(face, 36, 40, 18, 4.2, 2.4)
    brows(face, 36, 25, 9, 5, 1.8, 1.8)
    eyes(fig, face, 36, 33, 9, 5.2, 6.8, lid="#FFB347", cover=0.18, cover_tilt=0.5)
    face.mouth([(31, 52), (36, 53), (41, 52), (39.5, 55.5), (32.5, 55.5)], inner="#5A1A1A", teeth_top=3, edge=1.1)
    gloves = fig.part("gloves")
    for side in (-1, 1):
        cx = 36 + side * 27
        gloves.shape(blob(cx, 62, 8.4, 9, fig.rng, 12, 0.04, rotate=side * 10), RED, RED_SHADE, shift=(1.6, 2),
                     light=[(ellipse_points(cx - 2.5, 58, 3.2, 2.4, 8), RED_LIGHT)])
        gloves.shape(blob(cx - side * 6, 60, 3.6, 4.2, fig.rng, 8, 0.05), "#D63F30", RED_SHADE, shift=(0.6, 1))
        gloves.shape([(cx - 6, 70), (cx + 6, 70), (cx + 5.5, 76), (cx - 5.5, 76)], "#F4ECD2", "#C9BFA6", kind="polygon", shift=(0.8, 1))
    return fig


def halogenstrahler():
    """Baustrahler: Gehäuse mit Kühlrippen, leuchtende Scheibe mit Gitter, Bügel auf Standfuß."""
    fig = Figure("halogenstrahler", 72, 96, seed=76, top=4)
    rng = fig.rng
    fig.ground_shadow(36, 92, 22, 3.6)
    stand = fig.part("stand")
    stand.limb([(12, 44), (8, 66), (12, 86)], [3.4, 3.6, 3.4], METAL, METAL_SHADE, steps=6)
    stand.limb([(60, 44), (64, 66), (60, 86)], [3.4, 3.6, 3.4], METAL, METAL_SHADE, steps=6)
    stand.shape([(8, 84), (64, 84), (66, 90), (6, 90)], PLASTIC, PLASTIC_SHADE, kind="polygon", shift=(1, 1.2),
                light=[([(9, 84.6), (63, 84.6), (63, 86), (9, 86)], PLASTIC_LIGHT)])
    for x in (12, 60):
        stand.shape(ellipse_points(x, 44, 3.2, 3.2, 10), METAL_LIGHT, METAL_SHADE, shift=(0.6, 0.8))
    rays = fig.part("rays")
    for x0, y0, x1, y1 in ((36, 8, 36, 1), (22, 10, 18, 3), (50, 10, 54, 3)):
        rays.stroke([(x0, y0), (x1, y1)], [1.8, 0.6], "#FFF2B0")
    housing = fig.part("housing")
    housing.shape([(14, 14), (58, 14), (60, 18), (60, 68), (56, 72), (16, 72), (12, 68), (12, 18)], "#3B3F47", "#262930",
                  shift=(3, 3), light=[([(14, 16), (20, 16), (20, 70), (14, 70)], "#545A64")])
    housing.glow(36, 43, 34, 32, "#FFFFFF", 0.35)
    housing.shape([(18, 20), (54, 20), (54, 66), (18, 66)], "#FFF2B0", "#F0D878", kind="polygon", shift=(1.6, 1.6), ink=False,
                  light=[(blob(32, 36, 14, 12, rng, 10, 0.03), "#FFFBE0")],
                  details=['<path d="M18,%s H54" stroke="#E2C75E" stroke-width="0.8" opacity="0.8"/>' % y for y in (27, 34, 54, 60)])
    housing.raw('<rect x="18" y="20" width="36" height="46" fill="none" stroke="%s" stroke-width="1.4"/>' % INK)
    face = fig.part("face")
    cheeks(face, 36, 50, 13, 3.8, 2.2)
    eyes(fig, face, 36, 42, 8, 4.8, 6.6, lid="#FFF2B0")
    open_mouth(face, 36, 50, 4.4)
    return fig


def irrlicht():
    """Blaue Irrlicht-Flamme mit Zungen, hellem Kern und schwebenden Flämmchen."""
    fig = Figure("irrlicht", 72, 96, seed=77, top=4)
    fig.ground_shadow(36, 92, 13, 2.8, 0.22)
    sparks = fig.part("sparks")
    for cx, cy, s in ((10, 34, 1.0), (63, 20, 0.8), (62, 62, 0.7)):
        sparks.glow(cx, cy, 7 * s, 7 * s, "#6FD3FF", 0.6)
        sparks.shape([(cx, cy - 6 * s), (cx + 3 * s, cy - 1 * s), (cx + 2.4 * s, cy + 2.6 * s), (cx, cy + 3.6 * s),
                      (cx - 2.4 * s, cy + 2.6 * s), (cx - 3 * s, cy - 1 * s)], "#8ADCFF", "#3A8FD6", shift=(0.5, 0.6), edge=1)
    flame = fig.part("flame")
    flame.glow(36, 56, 32, 34, "#6FD3FF", 0.45)
    outline = [(38, -2), (45, 12), (52, 20), (54, 10), (60, 26), (62, 44), (60, 64), (52, 78), (36, 85), (20, 78), (12, 64),
               (10, 46), (14, 32), (20, 22), (19, 34), (27, 22), (31, 8)]
    flame.shape(outline, "#6FD3FF", "#3A8FD6", shift=(3.4, 3), light=[(blob(34, 60, 18, 18, fig.rng, 12, 0.04), "#CDF3FF")])
    flame.spot([(36, 48), (44, 56), (46, 68), (36, 78), (26, 68), (28, 56)], "#FFFFFF", 0.5)
    face = fig.part("face")
    cheeks(face, 36, 70, 14, 4, 2.4, "#7A9BFF", 0.55)
    eyes(fig, face, 36, 62, 8, 4.8, 6.6, lid="#8ADCFF")
    smile(face, 36, 71, 4.4)
    streak(face, [(18, 42), (15, 52), (16, 62)], [0.6, 2.6, 0.6])
    return fig


def kerze():
    """Wachskerze mit Laufnasen, Docht und Flamme auf einem Messingteller."""
    fig = Figure("kerze", 72, 96, seed=78, top=0)
    fig.ground_shadow(36, 92, 22, 3.4)
    dish = fig.part("dish")
    dish.shape([(10, 84), (62, 84), (58, 91), (14, 91)], GOLD, GOLD_SHADE, shift=(1.2, 1.4),
               light=[(ellipse_points(24, 86, 9, 1.4, 8), GOLD_LIGHT)])
    dish.limb([(62, 85), (68, 83), (68, 77), (63, 77)], [2.6, 2.6, 2.4, 2.2], GOLD, GOLD_SHADE, steps=5)
    wick = fig.part("wick")
    wick.stroke([(36, 32), (36.5, 27), (35.5, 24)], [1.6, 1.4, 1.2], INK)
    flame = fig.part("flame")
    flame.glow(36, 16, 20, 18, FLAME, 0.7)
    flame.shape([(36, 1), (40, 8), (43.5, 15), (42, 22), (36, 26), (30, 22), (28.5, 15), (32, 8)], FLAME, "#E5642A",
                shift=(1.4, 1.6), light=[(ellipse_points(35.5, 18, 4, 6, 8), FLAME_HOT), (ellipse_points(35.5, 20.5, 2.2, 3.4, 8), "#FFF8DC")])
    body = fig.part("body")
    top = [(20, 32), (25, 30.5), (31, 32.5), (36, 31), (41, 32.5), (47, 30.5), (52, 32)]
    drips = [(52, 32), (52.5, 50), (50, 52), (48.5, 48), (48, 40), (46, 44), (44, 42), (42, 37), (36, 36.5), (30, 37),
             (28, 46), (25.5, 48), (24, 41), (21, 39), (20, 32)]
    body.shape([(20, 32), (52, 32), (52, 84), (20, 84)], WAX, WAX_SHADE, kind="polygon", shift=(4, 0),
               light=[([(22, 34), (26, 34), (26, 82), (22, 82)], "#FFFFFF")])
    body.shape(top + drips[1:], "#FFFDF6", WAX_SHADE, shift=(0.6, 1.4), ink=False)
    body.raw('<path d="M20,84 H52" stroke="#B5AB95" stroke-width="1"/>')
    face = fig.part("face")
    cheeks(face, 36, 66, 11, 3.8, 2.2)
    eyes(fig, face, 36, 58, 7, 4.6, 6.4, lid=WAX)
    smile(face, 36, 66, 4.2)
    return fig


def kronleuchter():
    """Kronleuchter: Glaskugel im Goldrahmen, Kette, zwei Kerzenarme, Spitze unten (Kristalle extra)."""
    fig = Figure("kronleuchter", 72, 96, seed=79)
    fig.ground_shadow(36, 92, 16, 3, 0.28)
    chain = fig.part("chain")
    for i, y in enumerate((1, 6.5, 12, 17.5, 23)):
        if i % 2:
            chain.raw('<rect x="34.6" y="%s" width="2.8" height="6" rx="1.2" fill="%s" stroke="%s" stroke-width="1"/>' % (f(y), GOLD, INK))
        else:
            chain.raw('<ellipse cx="36" cy="%s" rx="2.6" ry="3.4" fill="none" stroke="%s" stroke-width="3.2"/>'
                      '<ellipse cx="36" cy="%s" rx="2.6" ry="3.4" fill="none" stroke="%s" stroke-width="1.6"/>' % (f(y + 3), INK, f(y + 3), GOLD))
    arms = fig.part("arms")
    for side in (-1, 1):
        arms.limb([(36 + side * 12, 52), (36 + side * 20, 56), (36 + side * 26, 48), (36 + side * 26, 40)], [3.6, 3.4, 3, 2.6],
                  GOLD, GOLD_SHADE, steps=6)
        cx = 36 + side * 26
        arms.shape([(cx - 6, 38), (cx + 6, 38), (cx + 4, 42), (cx - 4, 42)], GOLD, GOLD_SHADE, kind="polygon", shift=(0.6, 0.8))
        arms.shape([(cx - 2.8, 26), (cx + 2.8, 26), (cx + 2.8, 38), (cx - 2.8, 38)], WAX, WAX_SHADE, kind="polygon", shift=(1, 0))
    flames = fig.part("flames")
    for side in (-1, 1):
        cx = 36 + side * 26
        flames.glow(cx, 21, 8, 8, FLAME, 0.7)
        flames.shape([(cx, 14), (cx + 2.6, 19), (cx + 2, 23.5), (cx - 2, 23.5), (cx - 2.6, 19)], FLAME, "#E5642A", shift=(0.5, 0.6),
                     edge=1, light=[(ellipse_points(cx, 21, 1.2, 1.8, 6), "#FFF8DC")])
    body = fig.part("body")
    body.shape([(30, 76), (42, 76), (36, 86)], GOLD, GOLD_SHADE, kind="polygon", shift=(1, 1))
    body.shape(ellipse_points(36, 49, 19, 21, 16), "#FFE9A8", "#F2C45A", shift=(3, 3),
               light=[(blob(31, 42, 11, 10, fig.rng, 10, 0.03), "#FFF8DC")])
    body.glow(36, 50, 14, 14, "#FFD27A", 0.6)
    body.shape([(30, 27), (42, 27), (44, 31), (28, 31)], GOLD, GOLD_SHADE, kind="polygon", shift=(0.8, 1),
               light=[([(31, 27.6), (41, 27.6), (41, 28.6), (31, 28.6)], GOLD_LIGHT)])
    body.shape([(17, 53), (36, 57), (55, 53), (55, 58), (36, 62), (17, 58)], GOLD, GOLD_SHADE, shift=(0.6, 1.2),
               light=[(ellipse_points(26, 55.4, 5, 0.9, 8, 8), GOLD_LIGHT)],
               details=['<circle cx="%s" cy="%s" r="1.2" fill="#FF5C6A"/>' % (x, y) for x, y in ((24, 57.4), (36, 60), (48, 57.4))])
    body.shape([(28, 70), (44, 70), (40, 77), (32, 77)], GOLD, GOLD_SHADE, kind="polygon", shift=(0.8, 1))
    face = fig.part("face")
    cheeks(face, 36, 49, 12, 3.6, 2.2)
    eyes(fig, face, 36, 42, 7, 4.4, 6, lid="#FFE9A8")
    smile(face, 36, 49, 3.8)
    streak(face, [(22, 38), (20, 46), (21, 52)], [0.6, 2.2, 0.6])
    return fig


def kronleuchter_kristalle():
    """Schwingende Kristalle des Kronleuchters (gleiches Format, Pivot oben bei 36/40)."""
    fig = Figure("kronleuchter_kristalle", 72, 96, seed=80)
    part = fig.part("crystals")
    for cx, top_y in ((10, 43), (62, 43), (24, 64), (48, 64), (36, 79)):
        part.raw('<path d="M%s,%s L%s,%s" stroke="%s" stroke-width="1.4"/>' % (cx, top_y, cx, top_y + 3, GOLD_SHADE))
        y = top_y + 3
        part.shape([(cx, y), (cx + 4.6, y + 5), (cx, y + 12.5), (cx - 4.6, y + 5)], "#8FD8F2", "#4FA8CF", kind="polygon",
                   shift=(1.2, 1), edge=0.9, light=[([(cx, y), (cx - 4.6, y + 5), (cx, y + 12.5)], "#D6F6FF")])
        part.raw('<path d="M%s,%s L%s,%s" stroke="#FFFFFF" stroke-width="1.3" stroke-linecap="round"/>'
                 % (f(cx - 1.6), f(y + 3), f(cx - 2.6), f(y + 5.6)))
    return fig


def lavalampe():
    """Lavalampe: Metallfuß und Kappe, violettes Glas mit orangen Wachsblasen."""
    fig = Figure("lavalampe", 72, 96, seed=81, top=0)
    fig.ground_shadow(36, 92, 20, 3.4)
    base = fig.part("base")
    base.shape([(23, 70), (49, 70), (58, 89), (14, 89)], METAL, METAL_SHADE, kind="polygon", shift=(3, 0),
               light=[([(24, 71), (28, 71), (20, 88), (16, 88)], METAL_LIGHT)])
    base.raw('<path d="M17,83 H55" stroke="%s" stroke-width="1.2"/>' % METAL_SHADE)
    base.shape([(29, 6), (43, 6), (46, 16), (26, 16)], METAL, METAL_SHADE, kind="polygon", shift=(2, 0),
               light=[([(30, 7), (32.5, 7), (29.5, 15.5), (27.5, 15.5)], METAL_LIGHT)])
    glass = fig.part("glass")
    glass.glow(36, 44, 30, 34, "#FF8C42", 0.3)
    outline = [(27, 16), (45, 16), (51, 34), (54, 54), (51, 70), (21, 70), (18, 54), (21, 34)]
    rng = fig.rng
    blobs = []
    for cx, cy, rx, ry in ((42, 23, 4, 3.4), (26, 46, 5, 4.2), (47, 50, 3, 2.6), (36, 64, 11, 5), (29, 30, 2.4, 2.2)):
        blobs.append('<path d="%s" fill="#FF8C42"/>' % _smooth_blob(cx, cy, rx, ry, rng))
        blobs.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#FFD08A"/>' % (f(cx - rx * 0.3), f(cy - ry * 0.35), f(rx * 0.35), f(ry * 0.3)))
    glass.shape(outline, "#8E5BD6", "#5E36A0", shift=(3, 2), light=[(blob(31, 38, 9, 14, rng, 10, 0.03), "#A97BEA")])
    glass.raw('<path d="M21,70 H51" stroke="%s" stroke-width="1.2"/>' % INK)
    fig.part("lava").raw("".join(blobs))
    face = fig.part("face")
    cheeks(face, 36, 47, 11, 3.4, 2, "#FF9AC8")
    eyes(fig, face, 36, 40, 6.5, 4.2, 5.8, lid="#8E5BD6")
    smile(face, 36, 47, 3.6)
    streak(face, [(24, 24), (21, 36), (21, 48)], [0.6, 2.4, 0.6])
    return fig


def _smooth_blob(cx, cy, rx, ry, rng):
    from figure_kit import smooth
    return smooth(blob(cx, cy, rx, ry, rng, 9, 0.1))


def led_schuetze():
    """Rote LED: Kuppel mit Reflektor-Napf innen, Kragen, zwei Beinchen; Zielfernrohr-Monokel."""
    fig = Figure("led_schuetze", 72, 96, seed=82, top=0)
    fig.ground_shadow(36, 92, 16, 3.2)
    legs = fig.part("legs")
    legs.limb([(29, 64), (29, 80), (27, 90)], [3, 3, 2.6], METAL, METAL_SHADE, steps=5)
    legs.limb([(43, 64), (43, 76), (47, 80), (47, 90)], [3, 3, 3, 2.6], METAL, METAL_SHADE, steps=5)
    dome = fig.part("dome")
    dome.glow(36, 36, 30, 30, "#FF5A5A", 0.4)
    dome.shape([(18, 56), (18, 30), (22, 17), (36, 10), (50, 17), (54, 30), (54, 56)], "#FF5A5A", "#C92F3A", shift=(3.2, 2),
               light=[(blob(30, 26, 9, 11, fig.rng, 10, 0.03), "#FF9A9A")],
               details=['<path d="M29,56 L29,47 L33,44 L39,44 L43,47 L43,56" fill="none" stroke="#8A2A30" stroke-width="1.2"/>',
                        '<path d="M31,46 L41,46" stroke="#FFE0E0" stroke-width="1.6" opacity="0.8"/>'])
    dome.shape([(14, 56), (58, 56), (58, 64), (14, 64)], "#B8323A", "#7E1F27", kind="polygon", shift=(0, 2),
               light=[([(15, 56.6), (57, 56.6), (57, 58), (15, 58)], "#E0545C")])
    dome.raw('<path d="M50,56 V64" stroke="#7E1F27" stroke-width="1.4"/>')
    streak(dome, [(23, 20), (20, 30), (20.5, 44)], [0.8, 3, 0.6], 0.85)
    face = fig.part("face")
    cheeks(face, 36, 39, 12, 3.6, 2.2, "#FFC0A0")
    eyes(fig, face, 36, 32, 7.5, 4.6, 6.4, lid="#FF5A5A")
    brows(face, 36, 23.5, 7.5, 4.2, 1.4, 1.5)
    smile(face, 36, 40, 3.8)
    scope = fig.part("scope")
    scope.raw('<circle cx="43.5" cy="32" r="7.4" fill="none" stroke="%s" stroke-width="3.8"/>'
              '<circle cx="43.5" cy="32" r="7.4" fill="none" stroke="%s" stroke-width="2"/>' % (INK, GOLD))
    scope.raw('<path d="M43.5,26 V28.6 M43.5,35.4 V38 M37.5,32 H40.1 M46.9,32 H49.5" stroke="%s" stroke-width="0.9"/>' % "#7ED957")
    scope.stroke([(50.5, 34), (55, 40), (56, 46)], [1.2, 1, 0.8], GOLD)
    return fig


def lichterkette():
    """Rote Lichterketten-Birne an der Fassung, Kabel zu einer blauen und einer grünen Nachbarbirne."""
    fig = Figure("lichterkette", 72, 96, seed=83, top=2)
    fig.ground_shadow(36, 92, 16, 3.2)
    cable = fig.part("cable")
    cable.stroke([(36, 14), (24, 8), (13, 12), (6, 20)], [2.4, 2.4, 2.4, 2], "#2F5E2A")
    cable.stroke([(36, 14), (48, 8), (59, 11), (66, 18)], [2.4, 2.4, 2.4, 2], "#2F5E2A")
    side = fig.part("side_bulbs")
    for cx, cy, col, shade, rot in ((10, 26, "#4FA3FF", "#2E6BC2", 25), (62, 24, "#7ED957", "#3E9E4A", -25)):
        side.glow(cx, cy + 4, 9, 9, col, 0.55)
        side.shape(blob(cx, cy + 5, 4.6, 6.8, fig.rng, 10, 0.03, rotate=rot), col, shade, shift=(0.8, 1),
                   light=[(ellipse_points(cx - 1.3, cy + 3, 1.4, 2.2, 6), "#FFFFFF")])
        side.shape(ellipse_points(cx, cy - 1, 3, 2.4, 8), "#2F5E2A", "#1E3E1B", shift=(0.4, 0.6))
    socket = fig.part("socket")
    socket.shape([(29, 12), (43, 12), (42, 24), (30, 24)], "#3E7A36", "#2F5E2A", kind="polygon", shift=(1.6, 0),
                  light=[([(30, 12.6), (32.5, 12.6), (32.5, 23.4), (31, 23.4)], "#5FA052")],
                  details=['<path d="M29,%s H43" stroke="#2F5E2A" stroke-width="1"/>' % y for y in (16, 20)])
    glass = fig.part("glass")
    glass.glow(36, 52, 30, 32, "#FF5A5A", 0.35)
    glass.shape([(30, 24), (42, 24), (50, 34), (56, 50), (54, 66), (46, 80), (36, 86), (26, 80), (18, 66), (16, 50), (22, 34)],
                "#F0473C", "#B82A2A", shift=(3, 3), light=[(blob(30, 48, 10, 14, fig.rng, 10, 0.03), "#FF7A6B")],
                details=['<path d="M33,24 L33,38 M39,24 L39,38" stroke="#8A2A2A" stroke-width="1"/>'])
    glass.glow(36, 40, 7, 5, "#FFD08A", 0.8)
    glass.stroke([(32, 39), (34, 37), (36, 39.5), (38, 37), (40, 39)], [1, 1.4, 1.4, 1.4, 1], "#FFE0A0", steps=4)
    face = fig.part("face")
    cheeks(face, 36, 62, 13, 3.8, 2.2, "#FFB070")
    eyes(fig, face, 36, 54, 7.5, 4.6, 6.4, lid="#F0473C")
    smile(face, 36, 63, 4)
    streak(face, [(22, 44), (19, 54), (20, 64)], [0.6, 2.6, 0.6])
    return fig


def nachtlicht():
    """Mondsichel-Nachtlicht mit Schlafmütze auf einem Steckerfuß."""
    fig = Figure("nachtlicht", 72, 96, seed=84, top=6)
    fig.ground_shadow(36, 92, 14, 3)
    plug = fig.part("plug")
    plug.limb([(31, 84), (31, 92)], [2.4, 2.4], METAL, METAL_SHADE, steps=2)
    plug.limb([(41, 84), (41, 92)], [2.4, 2.4], METAL, METAL_SHADE, steps=2)
    plug.shape([(24, 74), (48, 74), (47, 85), (25, 85)], "#F4F1EA", "#C9C2B4", kind="polygon", shift=(2, 0),
               light=[([(25.5, 74.6), (28.5, 74.6), (28.5, 84.4), (26.5, 84.4)], "#FFFFFF")])
    plug.raw('<circle cx="41" cy="79.5" r="1.4" fill="#7ED957"/>')
    moon = fig.part("moon")
    moon.glow(18, 50, 22, 26, "#9FD8FF", 0.35)
    pts = crescent(33, 45, 29, 51, 33, 24)
    craters = ''.join('<circle cx="%s" cy="%s" r="%s" fill="#8DB8F0"/><circle cx="%s" cy="%s" r="%s" fill="#C8E2FF"/>'
                      % (f(x), f(y), f(r), f(x - r * 0.25), f(y - r * 0.25), f(r * 0.55)) for x, y, r in ((14, 58, 2.6), (24, 66, 1.8), (10, 44, 1.6)))
    moon.shape(pts, "#B4D6FF", "#7EA6E6", shift=(2.6, 2.6), light=[(blob(14, 36, 6, 10, fig.rng, 10, 0.03), "#E2F0FF")], details=[craters])
    moon.limb([(36, 72), (36, 76)], [5, 5], "#C9C2B4", "#9A937F", steps=2)
    cap = fig.part("cap")
    cap.shape([(33, 23), (30, 12), (34, 4), (44, 1), (52, 6), (58, 14), (55, 16), (49, 10), (42, 12), (40, 22)], "#5B7BD6", "#3D58A8",
              shift=(1, 1.6), details=['<path d="M%s,0 L%s,30" stroke="#F4F1EA" stroke-width="2.4" opacity="0.9"/>' % (x, x - 6) for x in (38, 46)])
    cap.shape([(29, 18), (43, 23), (42, 28), (27, 23)], "#F4F1EA", "#C9C2B4", shift=(0.6, 1.2))
    cap.shape(blob(58, 17, 3.6, 3.6, fig.rng, 9, 0.06), "#F4F1EA", "#C9C2B4", shift=(0.5, 0.7))
    face = fig.part("face")
    cheeks(face, 19, 58, 6.5, 3, 1.8, "#FF8EB0")
    eyes(fig, face, 19, 50, 6, 3.5, 5, lid="#B4D6FF", cover=0.42)
    smile(face, 20, 58.5, 3.2, 1.5)
    zz = fig.part("zz")
    zz.raw('<path d="M57,40 H62 L57,46 H62 M62,28 H66 L62,33 H66" stroke="#DCEBFF" stroke-width="1.6" fill="none" stroke-linejoin="round"/>')
    return fig


def neonroehre():
    """Pinke Neonröhre mit Metallkappen, Kontaktstiften, Elektroden und hellem Kern."""
    fig = Figure("neonroehre", 72, 96, seed=85, top=0)
    fig.ground_shadow(36, 92, 14, 3)
    caps = fig.part("caps")
    for x in (31, 41):
        caps.limb([(x, 0), (x, 5)], [1.8, 1.8], METAL, METAL_SHADE, steps=2)
        caps.limb([(x, 89), (x, 94)], [1.8, 1.8], METAL, METAL_SHADE, steps=2)
    tube = fig.part("tube")
    tube.glow(36, 46, 28, 44, "#FF6EC7", 0.45)
    tube.shape([(25, 12), (47, 12), (48, 22), (48, 72), (47, 82), (25, 82), (24, 72), (24, 22)], "#FF7ACB", "#D94AA2", shift=(3, 0),
               light=[([(27, 14), (31, 14), (31, 80), (27, 80)], "#FFC2E8")],
               details=['<path d="M32,18 Q36,15 40,18 M32,76 Q36,79 40,76" stroke="#8A2A6A" stroke-width="1.3" fill="none"/>'])
    for y0, y1 in ((4, 14), (80, 90)):
        tube.shape([(23, y0), (49, y0), (49, y1), (23, y1)], METAL, METAL_SHADE, kind="polygon", shift=(2.4, 0),
                   light=[([(24, y0 + 0.6), (27, y0 + 0.6), (27, y1 - 0.6), (24, y1 - 0.6)], METAL_LIGHT)],
                   details=['<path d="M23,%s H49" stroke="%s" stroke-width="0.9"/>' % (f((y0 + y1) / 2.0), METAL_SHADE)])
    buzz = fig.part("buzz")
    for pts in ([(54, 26), (58, 24), (56, 29), (61, 27)], [(18, 60), (14, 58), (16, 63), (11, 61)]):
        buzz.stroke(pts, [1.4, 1.4, 1.4, 0.6], "#FFC2E8", steps=2)
    face = fig.part("face")
    cheeks(face, 36, 52, 9, 3, 1.8, "#FFFFFF", 0.45)
    eyes(fig, face, 36, 44, 6, 4, 5.8, lid="#FF7ACB")
    smile(face, 36, 52, 3.4)
    return fig


def schwarzlicht():
    """Schwarzlicht: violette Röhre im dunklen Gehäuse mit Schrauben, fluoreszierender Staub."""
    fig = Figure("schwarzlicht", 72, 96, seed=86, top=0)
    fig.ground_shadow(36, 92, 18, 3.2)
    dust = fig.part("dust")
    for x, y, r, col in ((9, 30, 3, "#E8FFB0"), (63, 22, 2.4, "#FFFFFF"), (64, 60, 3.4, "#C9A8F2"), (8, 70, 2.6, "#FFFFFF"), (60, 84, 2, "#E8FFB0")):
        spark(dust, x, y, r * 1.4, col)
    case = fig.part("case")
    case.glow(36, 48, 30, 42, "#B07CFF", 0.45)
    case.shape([(17, 6), (55, 6), (59, 12), (59, 82), (55, 88), (17, 88), (13, 82), (13, 12)], PLASTIC, PLASTIC_SHADE, shift=(3, 2),
               light=[([(15, 10), (19, 10), (19, 84), (15, 84)], PLASTIC_LIGHT)])
    for y in (11, 83):
        for x in (19, 53):
            case.raw('<circle cx="%s" cy="%s" r="2" fill="%s" stroke="%s" stroke-width="0.8"/><path d="M%s,%s h2.4" stroke="%s" stroke-width="0.7"/>'
                     % (x, y, METAL, INK, f(x - 1.2), y, INK))
    case.shape([(24, 16), (48, 16), (49, 22), (49, 72), (48, 78), (24, 78), (23, 72), (23, 22)], "#9B6BFF", "#6A3FD0", shift=(2.4, 0),
               ink=False, edge=1.4, light=[([(26, 18), (29.5, 18), (29.5, 76), (26, 76)], "#D2B8FF")])
    face = fig.part("face")
    cheeks(face, 36, 52, 9, 3, 1.8, "#FF9AE6", 0.55)
    eyes(fig, face, 36, 44, 6, 4, 5.8, lid="#9B6BFF")
    smile(face, 36, 52, 3.4)
    return fig


def smartbulb():
    """Smarte Birne: hellblaues Glas mit WLAN-Zeichen, Platine statt Wendel, Brille, Regenbogen-Ring."""
    fig = Figure("smartbulb", 72, 96, seed=87, top=10)
    fig.ground_shadow(36, 92, 18, 3.6)
    screw_base(fig)
    bulb(fig, "#CDEFFF", "#8CC8EA", "#F0FBFF", glow="#8FE3FF")
    chip = fig.part("filament")
    chip.raw('<path d="M31,66 L31,57 M41,66 L41,57" stroke="#6A8AA0" stroke-width="1.1"/>')
    chip.shape([(28, 50), (44, 50), (44, 57), (28, 57)], "#3E8F5A", "#2A6640", kind="polygon", shift=(0.6, 0.8), edge=0.9,
               details=['<path d="M30,53.5 H35 V52 M37,55 H42" stroke="#C9E8A0" stroke-width="0.7" fill="none"/>'
                        '<rect x="33" y="51.2" width="5" height="3.6" fill="#1F2A2E"/>'])
    shine(fig.part("reflections"))
    ring = fig.part("ring")
    cols = ["#FF5A5A", "#FFB347", "#FFE066", "#7ED957", "#4FA3FF", "#B07CFF"]
    segs = ''.join('<rect x="%s" y="59" width="4.2" height="4" fill="%s"/>' % (f(23.4 + i * 4.2), c) for i, c in enumerate(cols))
    ring.shape([(23, 59), (49, 59), (49, 63), (23, 63)], "#3A3542", kind="polygon", ink=True, edge=1.1, details=[segs])
    antenna = fig.part("antenna")
    antenna.limb([(40, 9), (43, 1), (45, -4)], [2.4, 2, 1.6], METAL, METAL_SHADE, steps=4)
    antenna.glow(45.5, -5.5, 6, 6, "#7ED957", 0.7)
    antenna.shape(ellipse_points(45.5, -5.5, 2.8, 2.8, 10), "#7ED957", "#3E9E4A", shift=(0.5, 0.6), edge=1,
                  light=[(ellipse_points(44.6, -6.4, 1, 0.9, 6), "#FFFFFF")])
    wifi = fig.part("wifi")
    for r in (4, 7.5, 11):
        k = r * 0.7
        wifi.raw('<path d="M%s,%s A%s,%s 0 0 1 %s,%s" stroke="#3A8FD6" stroke-width="1.9" fill="none" stroke-linecap="round"/>'
                 % (f(36 - k), f(23 - k), f(r), f(r), f(36 + k), f(23 - k)))
    wifi.raw('<circle cx="36" cy="23" r="1.6" fill="#3A8FD6"/>')
    face = fig.part("face")
    cheeks(face, 36, 41, 17)
    eyes(fig, face, 36, 33, 9, 4.6, 6.2, lid="#CDEFFF")
    face.raw('<circle cx="27" cy="33" r="8" fill="none" stroke="%s" stroke-width="2.2"/><circle cx="45" cy="33" r="8" fill="none" stroke="%s" stroke-width="2.2"/>'
             '<path d="M33.6,31 Q36,29.4 38.4,31 M19,32 L10,29 M53,32 L62,29" stroke="%s" stroke-width="2" fill="none"/>' % (INK, INK, INK))
    face.raw('<path d="M21.5,28 L24,26.5 M39.5,28 L42,26.5" stroke="#FFFFFF" stroke-width="1.4" stroke-linecap="round" opacity="0.8"/>')
    smile(face, 36, 43, 4)
    return fig


def spiegelkugel():
    """Kristallkugel mit Facetten in Eis- und Fliedertönen auf Metallständer."""
    fig = Figure("spiegelkugel", 72, 96, seed=88, top=0)
    rng = fig.rng
    fig.ground_shadow(36, 92, 18, 3.2)
    stand = fig.part("stand")
    stand.shape([(32, 70), (40, 70), (41, 78), (31, 78)], METAL, METAL_SHADE, kind="polygon", shift=(1, 0))
    stand.shape([(22, 82), (50, 82), (55, 90), (17, 90)], "#6F757C", "#4A4F55", kind="polygon", shift=(1.6, 1),
                light=[([(23, 82.6), (49, 82.6), (49, 84), (23, 84)], METAL_LIGHT)])
    stand.shape([(27, 76), (45, 76), (48, 83), (24, 83)], METAL, METAL_SHADE, kind="polygon", shift=(1.4, 0.6))
    ball = fig.part("ball")
    cx, cy, r = 36, 44, 27
    pts = [(cx + r * math.cos(a * math.tau / 10 - math.pi / 2), cy + r * math.sin(a * math.tau / 10 - math.pi / 2)) for a in range(10)]
    inner = [(cx + 13 * math.cos(a * math.tau / 5 - math.pi / 2 + 0.3), cy + 13 * math.sin(a * math.tau / 5 - math.pi / 2 + 0.3)) for a in range(5)]
    tones = ["#E9F6FF", "#CFE3F7", "#DCCDF7", "#F7F9FF", "#BFD8F2", "#E8DDFB"]
    facets = []
    for i in range(10):
        a, b = pts[i], pts[(i + 1) % 10]
        c = inner[(i // 2) % 5]
        facets.append('<path d="M%s,%s L%s,%s L%s,%s Z" fill="%s" stroke="#9FB6D6" stroke-width="0.7"/>'
                      % (f(a[0]), f(a[1]), f(b[0]), f(b[1]), f(c[0]), f(c[1]), tones[i % len(tones)]))
    for i in range(5):
        a, b = inner[i], inner[(i + 1) % 5]
        o = pts[(2 * i + 2) % 10]
        facets.append('<path d="M%s,%s L%s,%s L%s,%s Z" fill="%s" stroke="#9FB6D6" stroke-width="0.7"/>'
                      % (f(a[0]), f(a[1]), f(b[0]), f(b[1]), f(o[0]), f(o[1]), tones[(i + 3) % len(tones)]))
    facets.append('<path d="M%s Z" fill="#F4F8FF" stroke="#9FB6D6" stroke-width="0.7"/>' % " L".join("%s,%s" % (f(x), f(y)) for x, y in inner))
    ball.shape(ellipse_points(cx, cy, r, r, 18), "#DDEBFA", "#9FB6D6", shift=(3, 3), details=facets + [
        '<path d="M%s Z" fill="#7E94B8" opacity="0.25" transform="translate(4 4)"/>' % " L".join("%s,%s" % (f(x), f(y)) for x, y in pts)])
    ball.glow(cx, cy, 20, 20, "#FFFFFF", 0.35)
    face = fig.part("face")
    cheeks(face, 36, 51, 12, 3.8, 2.2, "#FF9AB8")
    eyes(fig, face, 36, 44, 7.5, 4.6, 6.4, lid="#E9F6FF")
    smile(face, 36, 52, 4)
    glints = fig.part("glints")
    for x, y, rr in ((20, 26, 4.4), (55, 34, 3.2), (49, 63, 2.6)):
        spark(glints, x, y, rr)
    del rng
    return fig


def stroboskop():
    """Stroboskop: blaues Gehäuse mit Bildschirm-Gesicht, Blitz-Aufkleber, Drehknöpfen, Bügel und Strahlen."""
    fig = Figure("stroboskop", 72, 96, seed=89, top=4)
    fig.ground_shadow(36, 92, 22, 3.6)
    stand = fig.part("stand")
    stand.limb([(12, 46), (9, 68), (14, 86)], [3.2, 3.4, 3.2], METAL, METAL_SHADE, steps=6)
    stand.limb([(60, 46), (63, 68), (58, 86)], [3.2, 3.4, 3.2], METAL, METAL_SHADE, steps=6)
    stand.shape([(20, 83), (52, 83), (54, 90), (18, 90)], PLASTIC, PLASTIC_SHADE, kind="polygon", shift=(1, 1),
                light=[([(21, 83.6), (51, 83.6), (51, 85), (21, 85)], PLASTIC_LIGHT)])
    rays = fig.part("rays")
    for x0, y0, x1, y1 in ((36, 14, 36, 3), (24, 15, 19, 5), (48, 15, 53, 5), (14, 20, 6, 13), (58, 20, 66, 13)):
        rays.stroke([(x0, y0), (x1, y1)], [2.4, 0.8], "#FFE066")
    box = fig.part("box")
    box.shape([(14, 18), (58, 18), (60, 22), (58, 72), (54, 76), (18, 76), (14, 72), (12, 22)], "#4A86D8", "#2E5CA8", shift=(3, 3),
              light=[(blob(24, 28, 9, 6, fig.rng, 10, 0.03), "#8FB8F0")])
    box.shape([(19, 23), (53, 23), (53, 46), (19, 46)], "#FFF4C8", "#E8D08A", kind="polygon", shift=(1.4, 1.4),
              light=[([(20, 23.6), (52, 23.6), (52, 25.4), (20, 25.4)], "#FFFFFF")])
    bolt(box, 34, 50, 1.25)
    for x in (12, 60):
        box.shape(ellipse_points(x, 46, 3.4, 3.4, 10), METAL_LIGHT, METAL_SHADE, shift=(0.6, 0.8))
    box.raw('<circle cx="21" cy="68" r="2.2" fill="#FF5A5A" stroke="%s" stroke-width="0.9"/><circle cx="51" cy="68" r="2.2" fill="#7ED957" stroke="%s" stroke-width="0.9"/>' % (INK, INK))
    face = fig.part("face")
    cheeks(face, 36, 41, 12, 3.6, 2, "#FF9A8A")
    eyes(fig, face, 36, 34, 7, 4.2, 5.8, lid="#FFF4C8")
    smile(face, 36, 41.5, 3.6)
    return fig


def taschenlampe():
    """Taschenlampe: Metallkopf mit leuchtender Linse und Lichtkegel, blauer Griff mit Rillen und rotem Knopf."""
    fig = Figure("taschenlampe", 72, 96, seed=90, top=8)
    fig.ground_shadow(36, 92, 14, 3)
    beam = fig.part("beam")
    beam.raw('<path d="M19,14 L8,-8 L64,-8 L53,14 Z" fill="#FFF4B8" opacity="0.35"/>')
    beam.glow(36, 6, 26, 14, "#FFF4B8", 0.6)
    head = fig.part("head")
    head.shape([(17, 14), (55, 14), (47, 34), (25, 34)], METAL, METAL_SHADE, kind="polygon", shift=(3, 0),
               light=[([(19, 15), (24, 15), (28.5, 33), (26, 33)], METAL_LIGHT)])
    head.shape(ellipse_points(36, 14, 19, 4.6, 16), "#FFF8D0", "#F2D878", shift=(0.8, 1), light=[(ellipse_points(32, 13, 8, 2, 10), "#FFFFFF")])
    body = fig.part("body")
    body.shape([(25, 34), (47, 34), (47, 84), (44, 88), (28, 88), (25, 84)], "#4A86D8", "#2E5CA8", kind="polygon", shift=(3.4, 0),
               light=[([(27, 35), (31, 35), (31, 86), (28, 86)], "#8FB8F0")],
               details=['<path d="M25,%s H47" stroke="#2E5CA8" stroke-width="1.1"/>' % y for y in (76, 80, 84)])
    body.shape(ellipse_points(36, 66, 3.6, 3.6, 10), "#E74C3C", "#A8322A", shift=(0.6, 0.8), edge=1.1,
               light=[(ellipse_points(35, 65, 1.4, 1.2, 6), "#FF9A8A")])
    face = fig.part("face")
    cheeks(face, 36, 53, 8, 3, 1.8, "#FF9AB8")
    eyes(fig, face, 36, 46, 5.5, 3.8, 5.6, lid="#4A86D8")
    smile(face, 36, 53.5, 3.2)
    return fig


def vampirbirne():
    """Rote Birne mit Stehkragen-Umhang, finsteren Brauen und Eckzähnen."""
    fig = Figure("vampirbirne", 72, 96, seed=91, top=0)
    fig.ground_shadow(36, 92, 22, 3.6)
    cape = fig.part("cape")
    cape.shape([(22, 56), (8, 46), (14, 62), (6, 88), (24, 82), (36, 90), (48, 82), (66, 88), (58, 62), (64, 46), (50, 56)],
               "#3A1A2E", "#22101B", shift=(2, 1.6), details=['<path d="M22,58 L14,84 M50,58 L58,84" stroke="#22101B" stroke-width="1.2"/>'])
    cape.shape([(20, 60), (13, 62), (16, 80), (24, 76)], "#B8233A", "#7E1828", shift=(0.6, 1.2), ink=False)
    cape.shape([(52, 60), (59, 62), (56, 80), (48, 76)], "#B8233A", "#7E1828", shift=(0.6, 1.2), ink=False)
    screw_base(fig)
    bulb(fig, "#FF5C6A", "#C93246", "#FF9AA2", glow="#FF5C6A")
    filament(fig.part("filament"), 36, 52, color="#8A1028", core="#FFD0D0", glow="#FF5C6A")
    shine(fig.part("reflections"))
    collar = fig.part("collar")
    collar.shape([(22, 64), (12, 50), (24, 56), (30, 66)], "#3A1A2E", "#22101B", shift=(0.8, 1.2))
    collar.shape([(50, 64), (60, 50), (48, 56), (42, 66)], "#3A1A2E", "#22101B", shift=(0.8, 1.2))
    face = fig.part("face")
    cheeks(face, 36, 40, 17, 4.2, 2.4, "#FF2E4E", 0.4)
    brows(face, 36, 22, 9, 6, 3, 2)
    eyes(fig, face, 36, 31, 9, 5.2, 6.8, lid="#FF5C6A", cover=0.25, cover_tilt=0.8)
    face.mouth([(29, 40), (36, 42), (43, 40), (40, 45), (36, 46), (32, 45)], inner="#5A1A1A", edge=1.1)
    for x in (31.2, 40.8):
        face.raw('<path d="M%s,40.6 L%s,45.4 L%s,40.6 Z" fill="#FFFFFF" stroke="%s" stroke-width="0.6" stroke-linejoin="round"/>'
                 % (f(x - 1.6), f(x), f(x + 1.6), INK))
    return fig


def zuendkerze():
    """Zündkerze: Anschlussmutter, gerippter Isolator, Sechskant, Keramikkörper mit Gesicht, Gewinde und Elektrode."""
    fig = Figure("zuendkerze", 72, 96, seed=92, top=8)
    fig.ground_shadow(36, 92, 14, 3)
    sparks = fig.part("sparks")
    sparks.glow(36, 0, 16, 12, FLAME_HOT, 0.7)
    for (x0, y0, x1, y1) in ((36, 4, 36, -6), (32, 4, 24, -4), (40, 4, 48, -4), (30, 6, 22, 4), (42, 6, 50, 4)):
        sparks.stroke([(x0, y0), ((x0 + x1) / 2 + 1.5, (y0 + y1) / 2), (x1, y1)], [2, 1.6, 0.6], FLAME_HOT)
    top = fig.part("terminal")
    top.shape([(31, 5), (41, 5), (42, 12), (30, 12)], METAL, METAL_SHADE, kind="polygon", shift=(1.4, 0),
              light=[([(32, 5.6), (34, 5.6), (34, 11.4), (32, 11.4)], METAL_LIGHT)])
    top.shape([(30, 12), (42, 12), (42, 30), (30, 30)], "#F4F1EA", "#C9C2B4", kind="polygon", shift=(2.2, 0),
              details=['<path d="M30,%s H42" stroke="#B5AB95" stroke-width="1.2"/>' % y for y in (16.5, 21, 25.5)])
    body = fig.part("body")
    body.shape([(24, 76), (48, 76), (47, 86), (25, 86)], METAL, METAL_SHADE, kind="polygon", shift=(2.4, 0),
               details=['<path d="M24,%s L48,%s" stroke="%s" stroke-width="1.2"/>' % (y, y - 1.6, METAL_SHADE) for y in (79.5, 83)])
    body.limb([(36, 86), (36, 90), (42, 90)], [2.2, 2.2, 2], METAL, METAL_SHADE, steps=3)
    body.shape([(20, 40), (52, 40), (53, 46), (53, 72), (50, 76), (22, 76), (19, 72), (19, 46)], "#F4F1EA", "#C9C2B4", shift=(3, 2),
               light=[([(21, 42), (25, 42), (25, 74), (22, 74)], "#FFFFFF")])
    body.shape([(18, 29), (54, 29), (56, 34.5), (54, 40), (18, 40), (16, 34.5)], METAL, METAL_SHADE, kind="polygon", shift=(0, 2),
               light=[([(19, 29.6), (53, 29.6), (53, 31.2), (19, 31.2)], METAL_LIGHT)],
               details=['<path d="M%s,29 V40" stroke="%s" stroke-width="1"/>' % (x, METAL_SHADE) for x in (27, 45)])
    face = fig.part("face")
    cheeks(face, 36, 63, 11, 3.6, 2.2)
    eyes(fig, face, 36, 55, 7, 4.6, 6.4, lid="#F4F1EA")
    open_mouth(face, 36, 63, 4)
    return fig


CHARACTERS = [blitzlicht, discokugel, drohnenleuchte, gewaechshauslampe, gluehfaden_boxer, halogenstrahler, irrlicht, kerze,
              kronleuchter, kronleuchter_kristalle, lavalampe, led_schuetze, lichterkette, nachtlicht, neonroehre, schwarzlicht,
              smartbulb, spiegelkugel, stroboskop, taschenlampe, vampirbirne, zuendkerze]

WOBBLE = {
    "blitzlicht": {"antenna": "translate(0 -1.6)"},
    "discokugel": {"sparkles": "translate(36 50) rotate(12) translate(-36 -50)"},
    "drohnenleuchte": {"rotor": "translate(36 0) scale(0.45 1) translate(-36 0)"},
    "gewaechshauslampe": {"leaves": "translate(36 74) scale(1 1.06) translate(-36 -74)", "sprout": "rotate(-6 36 6)"},
    "gluehfaden_boxer": {"headband": "translate(57 22) skewY(-5) translate(-57 -22)", "gloves": "translate(0 -1.6)"},
    "halogenstrahler": {"rays": "translate(0 -1.4)"},
    "irrlicht": {"flame": "translate(36 85) skewX(-3) translate(-36 -85)", "sparks": "translate(1 -2)"},
    "kerze": {"flame": "translate(36 26) scale(0.92 1.1) translate(-36 -26)"},
    "kronleuchter": {"flames": "translate(0 -0.8)"},
    "lavalampe": {"lava": "translate(0 -2)"},
    "led_schuetze": {"scope": "rotate(4 43.5 32)"},
    "lichterkette": {"side_bulbs": "translate(0 -1.2)"},
    "nachtlicht": {"zz": "translate(2 -3)", "cap": "rotate(-3 36 22)"},
    "neonroehre": {"buzz": "translate(1.5 -1.5)"},
    "schwarzlicht": {"dust": "translate(-1.4 -2)"},
    "smartbulb": {"wifi": "translate(0 -1.4)", "antenna": "rotate(-5 40 9)"},
    "spiegelkugel": {"glints": "translate(36 44) scale(0.8) translate(-36 -44)"},
    "stroboskop": {"rays": "translate(36 16) scale(1.15) translate(-36 -16)"},
    "taschenlampe": {"beam": "translate(36 14) scale(1.12 1.08) translate(-36 -14)"},
    "vampirbirne": {"cape": "translate(36 56) scale(1.05 1) translate(-36 -56)"},
    "zuendkerze": {"sparks": "translate(36 6) rotate(8) translate(-36 -6)"},
}
