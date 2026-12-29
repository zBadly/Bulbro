"""Item-Icons für tools/make_figures.py (Phase 16, Stufe 4c Gruppe 5b).

Gleicher Stil wie Figuren und Waffen. Gezeichnet auf einem 80er-Raster und mit scale 0.8 als 64 x 64 ausgegeben
(Format wie bisher, Konturstärke wie bei den Waffen). Jedes Icon behält Motiv und Hauptfarbe des alten Icons.
Kein Randlicht, kein Bodenschatten: Icons stehen nur im Interface.
"""
import math

from figure_kit import Figure, blob, ellipse_points, f
from figures_weapons import (BLUE, BLUE_LIGHT, BLUE_SHADE, COPPER, COPPER_SHADE, CRYSTAL, CRYSTAL_LIGHT, CRYSTAL_SHADE,
                             DARK, DARK_LIGHT, DARK_SHADE, GLASS, GLASS_SHADE, GLOVE, GLOVE_LIGHT, GLOVE_SHADE, GREEN,
                             GREEN_SHADE, INK_LINE, LEAF, LEAF_LIGHT, LEAF_SHADE, METAL, METAL_LIGHT, METAL_SHADE, ORANGE,
                             ORANGE_LIGHT, ORANGE_SHADE, PURPLE, PURPLE_LIGHT, PURPLE_SHADE, RED, RED_LIGHT, RED_SHADE,
                             SOUL, SOUL_CORE, SPARK, SPARK_LIGHT, SPARK_SHADE, WHITE, WHITE_SHADE, WOOD, WOOD_LIGHT,
                             WOOD_SHADE, circle, line, rot, rrect, sparkle, star)

SIZE = 80
SCALE = 0.8

PINK = "#FF9EC4"
PINK_SHADE = "#D96A98"
PINK_LIGHT = "#FFD0E3"
CREAM = "#F4ECD2"
CREAM_SHADE = "#CFC3A2"
UV = "#A970FF"
UV_LIGHT = "#E2CCFF"
BATTERY = "#6CCB4A"
BATTERY_SHADE = "#4E9E33"
BATTERY_LIGHT = "#C9F2A8"
BATTERY_TOP = "#E8E04A"
BATTERY_TOP_SHADE = "#B8A92A"
STONE = "#6E7385"
STONE_SHADE = "#4A4E5E"
STONE_LIGHT = "#959BB0"
FROST = "#BDEBFF"


def new(name, seed):
    return Figure(name, SIZE, SIZE, seed=seed, scale=SCALE)


# --- Bausteine ---

def bolt_pts(cx, cy, s=1.0, turn=0.0):
    pts = [(2, -14), (-7, 2), (-1, 2), (-4, 14), (7, -3), (1, -3), (4, -14)]
    return rot([(cx + x * s, cy + y * s) for x, y in pts], cx, cy, turn)


def bolt(p, cx, cy, s=1.0, color=SPARK, shade=SPARK_SHADE, turn=0.0, glow=None):
    if glow:
        p.glow(cx, cy, 12 * s, 14 * s, glow, 0.55)
    p.shape(bolt_pts(cx, cy, s, turn), color, shade, kind="polygon", shift=(0.6 * s, 0.9 * s), edge=0.9)


def heart_pts(cx, cy, s=1.0):
    pts = [(0, -5), (4, -10), (10, -9), (12, -3), (8, 5), (0, 11), (-8, 5), (-12, -3), (-10, -9), (-4, -10)]
    return [(cx + x * s, cy + y * s) for x, y in pts]


def battery(p, x0, y0, x1, y1, body=BATTERY, shade=BATTERY_SHADE, light=BATTERY_LIGHT, top=None, top_shade=None,
            band=None, details=None):
    """Stehende Batterie mit Pluspol oben; top = Farbe des oberen Bands."""
    cx = (x0 + x1) / 2.0
    p.shape(rrect(cx - 4.5, y0 - 5, cx + 4.5, y0 + 1, 1.5), METAL, METAL_SHADE, kind="polygon", shift=(0.4, 0.7))
    extra = list(details or [])
    if top:
        extra.insert(0, '<rect x="%s" y="%s" width="%s" height="%s" fill="%s"/>' % (f(x0), f(y0), f(x1 - x0), f(band or 9), top))
    p.shape(rrect(x0, y0, x1, y1, 4), body, shade, kind="polygon", shift=(1.2, 1.8),
            light=[(rrect(x0 + 3, y0 + 3, x0 + 6.5, y1 - 4, 1.5, 2), light)], details=extra)


def shield_pts(cx, y0, w, h):
    return [(cx, y0), (cx + w * 0.5, y0 + h * 0.14), (cx + w * 0.48, y0 + h * 0.52), (cx + w * 0.3, y0 + h * 0.82),
            (cx, y0 + h), (cx - w * 0.3, y0 + h * 0.82), (cx - w * 0.48, y0 + h * 0.52), (cx - w * 0.5, y0 + h * 0.14)]


def shield(p, cx, y0, w, h, base, shade, light, rim=METAL, rim_shade=METAL_SHADE):
    outer = shield_pts(cx, y0, w, h)
    p.shape(outer, rim, rim_shade, shift=(1.2, 1.6))
    inner = shield_pts(cx, y0 + 5, w - 11, h - 10)
    p.shape(inner, base, shade, shift=(1.6, 2), ink=False, light=[(shield_pts(cx - 4, y0 + 6, w * 0.35, h * 0.5), light)])


def tower_base(p, cx=40, top=42):
    """Gemauerter Turmschaft mit Sockel (für die Turm-Items), oben eine Plattform bei y top."""
    p.shape(rrect(cx - 19, 64, cx + 19, 74, 3), STONE, STONE_SHADE, kind="polygon", shift=(1, 1.6),
            light=[(rrect(cx - 16, 65, cx + 6, 67, 1, 2), STONE_LIGHT)])
    shaft = [(cx - 11, top + 4), (cx + 11, top + 4), (cx + 14, 65), (cx - 14, 65)]
    bricks = [line(cx - 16, y, cx + 16, y, STONE_SHADE, 1.2) for y in (top + 11, top + 18)]
    bricks += [line(x, top + 4, x, top + 11, STONE_SHADE, 1.2) for x in (cx - 3, cx + 6)]
    bricks += [line(x, top + 11, x, top + 18, STONE_SHADE, 1.2) for x in (cx - 8, cx + 2)]
    p.shape(shaft, STONE, STONE_SHADE, kind="polygon", shift=(1.4, 1.6), details=bricks,
            light=[([(cx - 10, top + 5), (cx - 6, top + 5), (cx - 8, 64), (cx - 12.5, 64)], STONE_LIGHT)])
    p.shape(rrect(cx - 16, top - 2, cx + 16, top + 6, 2), DARK_LIGHT, DARK, kind="polygon", shift=(0.8, 1.2),
            details=[line(x, top - 2, x, top + 6, DARK, 1.2) for x in (cx - 8, cx, cx + 8)])


def socket(p, cx, y0, y1, half=13, color=METAL, shade=METAL_SHADE, light=METAL_LIGHT):
    """Lampenfassung mit Gewinderillen."""
    p.shape([(cx - half, y0), (cx + half, y0), (cx + half - 2, y1), (cx - half + 2, y1)], color, shade, kind="polygon",
            shift=(1.4, 1), light=[([(cx - half + 3, y0 + 1), (cx - half + 7, y0 + 1), (cx - half + 7, y1 - 1), (cx - half + 4, y1 - 1)], light)],
            details=[line(cx - half - 1, y, cx + half + 1, y - 2, shade, 2) for y in range(int(y0 + 6), int(y1 - 2), 6)])


def coin(p, cx, cy, r=7):
    p.shape(circle(cx, cy, r, 14), SPARK, SPARK_SHADE, shift=(0.8, 1),
            details=['<circle cx="%s" cy="%s" r="%s" fill="none" stroke="%s" stroke-width="1.1"/>' % (f(cx), f(cy), f(r * 0.65), SPARK_SHADE)],
            gloss=[ellipse_points(cx - r * 0.35, cy - r * 0.4, r * 0.3, r * 0.18, 6, -30)])


def flame(p, cx, cy, s=1.0, outer="#FF8C42", outer_shade="#E0582A", inner=SPARK, core=SPARK_LIGHT, glow="#FFB347"):
    if glow:
        p.glow(cx, cy + 2 * s, 14 * s, 16 * s, glow, 0.55)
    pts = [(0, -16), (6, -6), (10, 2), (8, 10), (0, 14), (-8, 10), (-10, 2), (-6, -4), (-3, -9)]
    p.shape([(cx + x * s, cy + y * s) for x, y in pts], outer, outer_shade, shift=(1 * s, 1.4 * s), edge=1)
    p.shape([(cx + x * s, cy + y * s) for x, y in ((0, -6), (4.5, 2), (5, 8), (0, 11), (-5, 8), (-4.5, 3))], inner, None, ink=False, edge=0)
    p.spot([(cx + x * s, cy + y * s) for x, y in ((0, 1), (2.4, 6), (0, 9), (-2.4, 6))], core)


def ring_dashes(cx, cy, r, color, width=3.0, count=12):
    out = []
    for i in range(count):
        a0 = 2 * math.pi * i / count
        a1 = a0 + 2 * math.pi / count * 0.55
        out.append('<path d="M%s,%s A%s,%s 0 0 1 %s,%s" stroke="%s" stroke-width="%s" stroke-linecap="round" fill="none"/>'
                   % (f(cx + r * math.cos(a0)), f(cy + r * math.sin(a0)), f(r), f(r), f(cx + r * math.cos(a1)), f(cy + r * math.sin(a1)),
                      color, f(width)))
    return "".join(out)


def ink_line(points, width, color, under=2.0):
    d = "M" + " L".join("%s,%s" % (f(x), f(y)) for x, y in points)
    return ('<path d="%s" stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            '<path d="%s" stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            % (d, INK_LINE, f(width + under), d, color, f(width)))


def die(p, cx, cy, s, pips_top, pips_left, pips_right, body=CREAM, shade=CREAM_SHADE, pip=DARK, glow_pip=None):
    """Würfel in Schrägansicht; pips_* = Liste (u, v) in 0..1 je Seite."""
    top = [(cx, cy - s), (cx + s * 0.95, cy - s * 0.5), (cx, cy), (cx - s * 0.95, cy - s * 0.5)]
    left = [(cx - s * 0.95, cy - s * 0.5), (cx, cy), (cx, cy + s * 1.05), (cx - s * 0.95, cy + s * 0.55)]
    right = [(cx, cy), (cx + s * 0.95, cy - s * 0.5), (cx + s * 0.95, cy + s * 0.55), (cx, cy + s * 1.05)]
    outline = [top[0], top[1], right[2], right[3], left[3], top[3]]
    p.shape(outline, body, shade, kind="polygon", shift=(1, 1.4), edge=1.1)
    p.shape(left, "#E6DCBF", None, kind="polygon", ink=False, edge=1)
    p.shape(right, shade, None, kind="polygon", ink=False, edge=1)
    p.shape(top, "#FFFBEF", None, kind="polygon", ink=False, edge=1)

    def place(face, u, v):
        a, b, c, d = face
        x = a[0] + (b[0] - a[0]) * u + (d[0] - a[0]) * v
        y = a[1] + (b[1] - a[1]) * u + (d[1] - a[1]) * v
        return x, y

    for face, pips in ((top, pips_top), (left, pips_left), (right, pips_right)):
        for u, v in pips:
            x, y = place(face, u, v)
            color = pip
            if glow_pip and (u, v, face is top) == glow_pip:
                color = SPARK
                p.glow(x, y, 7, 7, SPARK, 0.7)
            p.spot(ellipse_points(x, y, s * 0.13, s * 0.1, 8), color)


# --- Items (alphabetisch) ---

def blitzableiter():
    fig = new("blitzableiter", 201)
    p = fig.part("icon")
    p.shape(rrect(24, 66, 48, 73, 2.5), STONE, STONE_SHADE, kind="polygon", shift=(0.8, 1.2))
    p.limb([(36, 66), (36, 40), (36, 20)], [5, 4.5, 4], METAL, METAL_SHADE, light=[(ellipse_points(34.6, 42, 0.8, 18, 6), METAL_LIGHT)], steps=4)
    p.shape([(31, 22), (36, 7), (41, 22)], METAL_LIGHT, METAL, kind="polygon", shift=(0.6, 0.8))
    for y in (34, 50):
        p.shape(rrect(30, y, 42, y + 4, 1.4), COPPER, COPPER_SHADE, kind="polygon", shift=(0.4, 0.6))
    bolt(p, 56, 26, 1.25, glow=SPARK, turn=15)
    sparkle(p, 44, 10, 3.5)
    return fig


def blitzwuerfel():
    fig = new("blitzwuerfel", 202)
    p = fig.part("icon")
    p.glow(40, 42, 32, 32, SPARK, 0.25)
    die(p, 40, 38, 24, [(0.5, 0.5)], [(0.28, 0.3), (0.72, 0.7)], [(0.25, 0.3), (0.5, 0.5), (0.75, 0.7)], glow_pip=(0.5, 0.5, True))
    bolt(p, 64, 16, 0.8)
    return fig


def blutrote_fassung():
    fig = new("blutrote_fassung", 203)
    p = fig.part("icon")
    p.shape(rrect(31, 60, 49, 70, 3), DARK_LIGHT, DARK, kind="polygon", shift=(0.6, 1))
    socket(p, 40, 18, 60, 17, RED, RED_SHADE, RED_LIGHT)
    p.shape(rrect(20, 12, 60, 21, 3), "#8C2A22", "#5E1A15", kind="polygon", shift=(0.8, 1.2))
    drop = [(62, 46), (66, 54), (66.5, 59), (62, 63), (57.5, 59), (58, 54)]
    p.shape(drop, "#C0392B", "#7E1F17", shift=(0.8, 1.2), gloss=[ellipse_points(60.5, 56, 1, 1.8, 6)])
    return fig


def discosplitter():
    fig = new("discosplitter", 204)
    p = fig.part("icon")
    p.glow(40, 40, 32, 32, UV, 0.35)
    pts = [(40, 8), (64, 22), (60, 56), (36, 72), (16, 48), (20, 20)]
    c = (40, 40)
    facets = ['<path d="M%s Z" fill="%s"/>' % (" L".join("%s,%s" % (f(x), f(y)) for x, y in tri), col)
              for tri, col in (([(40, 8), (64, 22), c], "#FFFFFF"), ([(64, 22), (60, 56), c], UV),
                               ([(60, 56), (36, 72), c], "#5A7BE0"), ([(36, 72), (16, 48), c], "#4A90E2"),
                               ([(16, 48), (20, 20), c], "#D9C6FF"), ([(20, 20), (40, 8), c], "#F2EAFF"))]
    facets += [line(c[0], c[1], x, y, "#4B3A78", 1) for x, y in pts]
    p.shape(pts, "#D9C6FF", "#7E5BC8", kind="polygon", shift=(1, 1.4), details=facets)
    sparkle(p, 60, 12, 4, "#FFFFFF", CRYSTAL, "#FFFFFF")
    sparkle(p, 14, 62, 3, "#FFFFFF", CRYSTAL, "#FFFFFF")
    return fig


def dynamo():
    fig = new("dynamo", 205)
    p = fig.part("icon")
    p.shape(rrect(14, 26, 54, 58, 12), METAL, METAL_SHADE, kind="polygon", shift=(1.6, 2),
            light=[(rrect(18, 29, 40, 33, 1.6, 2), METAL_LIGHT)],
            details=[line(x, 27, x, 57, METAL_SHADE, 1.6) for x in (24, 30, 36)])
    p.shape(circle(54, 42, 11, 16), DARK_LIGHT, DARK, shift=(1, 1.2),
            details=['<circle cx="54" cy="42" r="4" fill="%s"/>' % METAL] +
                    [line(54 + 6 * math.cos(a), 42 + 6 * math.sin(a), 54 + 10 * math.cos(a), 42 + 10 * math.sin(a), DARK_SHADE, 1.4)
                     for a in [i * math.pi / 4 for i in range(8)]])
    p.raw('<path d="M60,18 A18,18 0 0 1 70,34" stroke="%s" stroke-width="4.6" fill="none" stroke-linecap="round"/>'
          '<path d="M60,18 A18,18 0 0 1 70,34" stroke="%s" stroke-width="2.4" fill="none" stroke-linecap="round"/>' % (INK_LINE, SPARK))
    p.shape([(66, 33), (73, 33), (70, 39)], SPARK, SPARK_SHADE, kind="polygon", shift=(0.3, 0.4), edge=0.8)
    bolt(p, 30, 15, 0.7, glow=SPARK)
    return fig


def energieriegel():
    fig = new("energieriegel", 206)
    p = fig.part("icon")
    bar = rot(rrect(10, 28, 70, 52, 5), 40, 40, -18)
    wrap = rot([(26, 26), (54, 26), (54, 54), (26, 54)], 40, 40, -18)
    p.shape(bar, "#C8925A", "#9E6C3A", kind="polygon", shift=(1.2, 1.6),
            light=[(rot(rrect(13, 31, 24, 34, 1, 2), 40, 40, -18), "#E3B884")])
    p.shape(wrap, RED, RED_SHADE, kind="polygon", shift=(1, 1.4), ink=False,
            details=[line(*(rot([(27, 28)], 40, 40, -18)[0] + rot([(27, 52)], 40, 40, -18)[0]), color=RED_SHADE, width=1.4)])
    bolt(p, 40, 40, 0.95, turn=-18)
    for x in (12, 16):
        a, b = rot([(x, 30), (x, 50)], 40, 40, -18)
        p.raw(line(a[0], a[1], b[0], b[1], "#9E6C3A", 1.2))
    return fig


def ersatzsicherung():
    fig = new("ersatzsicherung", 207)
    p = fig.part("icon")
    p.shape(rrect(24, 18, 56, 62, 5), GLASS, GLASS_SHADE, kind="polygon", shift=(1.4, 1.6), opacity=0.95,
            details=['<path d="M40,18 C34,28 46,34 40,40 C34,46 46,52 40,62" stroke="%s" stroke-width="1.6" fill="none"/>' % COPPER],
            gloss=[rrect(27.5, 22, 30.5, 56, 1.4, 2)])
    p.shape(rrect(29, 30, 51, 50, 3), WHITE, WHITE_SHADE, kind="polygon", shift=(0.6, 0.9), ink=False)
    p.shape(heart_pts(40, 40, 0.65), RED, RED_SHADE, shift=(0.5, 0.7), edge=0.9)
    for y0, y1 in ((8, 19), (61, 72)):
        p.shape(rrect(21, y0, 59, y1, 3), METAL, METAL_SHADE, kind="polygon", shift=(0.8, 1.2),
                light=[(rrect(24, y0 + 1.5, 48, y0 + 3.5, 1, 2), METAL_LIGHT)])
    return fig


def ewige_flamme():
    fig = new("ewige_flamme", 208)
    p = fig.part("icon")
    flame(p, 40, 34, 1.7)
    p.shape([(20, 56), (60, 56), (54, 68), (26, 68)], DARK_LIGHT, DARK, kind="polygon", shift=(1, 1.4),
            light=[([(22, 57), (40, 57), (40, 59), (23, 59)], "#7A7486")])
    p.shape(rrect(28, 67, 52, 73, 2), DARK, DARK_SHADE, kind="polygon", shift=(0.6, 0.8))
    p.shape(rrect(17, 52, 63, 58, 2.5), SPARK_SHADE, "#A87C00", kind="polygon", shift=(0.6, 0.9))
    return fig


def flammenturm():
    fig = new("flammenturm", 209)
    p = fig.part("icon")
    tower_base(p)
    p.shape([(30, 40), (50, 40), (46, 32), (34, 32)], METAL, METAL_SHADE, kind="polygon", shift=(0.6, 1))
    flame(p, 40, 20, 1.15)
    return fig


def frostturm():
    fig = new("frostturm", 210)
    p = fig.part("icon")
    tower_base(p)
    p.glow(40, 22, 18, 18, CRYSTAL, 0.5)
    gem = [(40, 4), (50, 14), (47, 34), (40, 40), (33, 34), (30, 14)]
    p.shape(gem, CRYSTAL, CRYSTAL_SHADE, kind="polygon", shift=(1, 1.2),
            light=[([(40, 5), (40, 39), (33.5, 33), (31, 14)], CRYSTAL_LIGHT)],
            details=[line(30, 14, 50, 14, CRYSTAL_SHADE, 0.9)])
    for x, y in ((24, 12), (58, 24)):
        p.raw(line(x - 3, y, x + 3, y, FROST, 1.4) + line(x, y - 3, x, y + 3, FROST, 1.4))
    return fig


def funkenmagnet():
    fig = new("funkenmagnet", 211)
    p = fig.part("icon")
    u = [(16, 14), (29, 14), (29, 40)] + [(40 + 11 * math.cos(math.pi - math.pi * i / 12.0), 40 + 11 * math.sin(math.pi - math.pi * i / 12.0)) for i in range(13)] + \
        [(51, 40), (51, 14), (64, 14), (64, 40)] + [(40 + 24 * math.cos(math.pi * i / 12.0), 40 + 24 * math.sin(math.pi * i / 12.0)) for i in range(13)] + [(16, 40)]
    p.shape(u, RED, RED_SHADE, kind="polygon", shift=(1.6, 2), light=[(rrect(19, 22, 23, 44, 1.5, 2), RED_LIGHT)])
    for x in (16, 51):
        p.shape(rrect(x, 8, x + 13, 18, 1.5), METAL_LIGHT, METAL, kind="polygon", shift=(0.6, 0.9))
    sparkle(p, 10, 70, 3.5)
    sparkle(p, 70, 70, 3.5)
    sparkle(p, 40, 8, 3)
    return fig


def geisterkerze():
    fig = new("geisterkerze", 212)
    p = fig.part("icon")
    p.glow(40, 20, 20, 22, SOUL, 0.55)
    p.shape([(40, 4), (46, 14), (48, 22), (44, 29), (40, 30), (36, 29), (32, 22), (34, 14)], SOUL, "#3FA8E0", shift=(0.8, 1.2),
            details=['<circle cx="37.5" cy="20" r="1.4" fill="#1F4A6B"/><circle cx="42.5" cy="20" r="1.4" fill="#1F4A6B"/>'],
            light=[(ellipse_points(39, 19, 4, 6, 8), SOUL_CORE)])
    p.raw(line(40, 30, 40, 36, DARK, 1.6))
    p.shape([(28, 36), (52, 36), (52, 68), (28, 68)], "#E8F2FF", "#A9BED8", kind="polygon", shift=(1.4, 1.6),
            details=['<path d="M28,36 L52,36 L52,40 C49,41 48,48 46,46 C44,44 44,40 38,40 C34,40 34,50 31,48 C29,46 30,41 28,40 Z" fill="#FFFFFF"/>'])
    p.shape(rrect(22, 66, 58, 73, 2.5), DARK_LIGHT, DARK, kind="polygon", shift=(0.6, 0.9))
    return fig


def glasfaser():
    fig = new("glasfaser", 213)
    p = fig.part("icon")
    for tip, bend, col in (((48, 8), (30, 34), "#8FE3FF"), ((62, 16), (36, 40), "#BFEFFF"), ((72, 30), (40, 48), "#7FC8E8")):
        pts = [(14, 66), bend, tip]
        p.limb(pts, [3.4, 3, 2.6], col, GLASS_SHADE, steps=8, edge=0.9)
        p.glow(tip[0], tip[1], 7, 7, "#FFFFFF", 0.8)
        p.spot(circle(tip[0], tip[1], 2.4, 8), "#FFFFFF")
    p.shape(rrect(6, 64, 22, 74, 3), DARK_LIGHT, DARK, kind="polygon", shift=(0.6, 1))
    return fig


def gleichrichter():
    fig = new("gleichrichter", 214)
    p = fig.part("icon")
    p.raw(ink_line([(6, 40), (24, 40)], 3, METAL) + ink_line([(56, 40), (74, 40)], 3, METAL))
    p.shape(rrect(22, 28, 58, 52, 6), DARK_LIGHT, DARK, kind="polygon", shift=(1.2, 1.6),
            light=[(rrect(26, 30, 44, 33, 1.2, 2), "#7A7486")],
            details=['<rect x="48" y="28" width="5" height="24" fill="%s"/>' % METAL_LIGHT])
    p.shape([(31, 33), (43, 40), (31, 47)], SPARK, SPARK_SHADE, kind="polygon", shift=(0.4, 0.6), ink=False, edge=1)
    p.raw(line(44, 33, 44, 47, SPARK, 2.4))
    bolt(p, 26, 16, 0.6)
    bolt(p, 54, 64, 0.6)
    return fig


def gluecksfassung():
    fig = new("gluecksfassung", 215)
    p = fig.part("icon")
    socket(p, 40, 46, 70, 12)
    p.limb([(40, 46), (40, 38), (41, 32)], [3, 2.8, 2.4], LEAF_SHADE, "#356E25", steps=4, edge=0.9)
    for dx, dy in ((-9, -8), (9, -8), (-9, 8), (9, 8)):
        cx, cy = 40 + dx, 24 + dy
        leaf = [(40 + dx * 0.15, 24 + dy * 0.15), (cx - dy * 0.55 + dx * 0.3, cy + dx * 0.55 + dy * 0.3), (cx + dx * 0.45, cy + dy * 0.45),
                (cx + dy * 0.55 + dx * 0.3, cy - dx * 0.55 + dy * 0.3)]
        p.shape(leaf, LEAF, LEAF_SHADE, shift=(0.8, 1.1), light=[(circle(cx - 2, cy - 2, 2.5, 6), LEAF_LIGHT)])
    sparkle(p, 64, 12, 3.6)
    return fig


def gluehwuermchenglas():
    fig = new("gluehwuermchenglas", 216)
    p = fig.part("icon")
    jar = rrect(16, 20, 64, 72, 9)
    glows = []
    for x, y, r in ((30, 42, 3), (48, 52, 3.4), (40, 32, 2.4), (52, 36, 2.2), (28, 60, 2.6)):
        glows.append('<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="0.35"/>' % (f(x), f(y), f(r * 2.6), SPARK))
        glows.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(x), f(y), f(r), SPARK_LIGHT))
    p.shape(jar, "#3F5A66", "#2A3F48", kind="polygon", shift=(1.6, 2), details=glows,
            gloss=[rrect(20, 26, 24, 64, 1.8, 2)])
    p.shape(rrect(18, 8, 62, 21, 3), WOOD, WOOD_SHADE, kind="polygon", shift=(0.8, 1.2),
            light=[(rrect(21, 9.5, 46, 12, 1, 2), WOOD_LIGHT)])
    return fig


def gummihandschuh():
    fig = new("gummihandschuh", 217)
    p = fig.part("icon")
    hand = [(24, 64), (22, 46), (16, 34), (14, 28), (19, 27), (25, 36), (25, 16), (27, 11), (31, 12), (32, 30), (34, 10),
            (37, 7), (41, 9), (41, 30), (44, 12), (48, 10), (51, 13), (49, 33), (54, 18), (58, 17), (60, 21), (56, 48), (54, 64)]
    p.shape(hand, "#FFE04A", "#D9B21C", kind="polygon", shift=(1.6, 2), light=[(rrect(28, 36, 33, 56, 2, 2), "#FFF4A0")],
            details=[line(32, 30, 32.5, 40, "#D9B21C", 1.2), line(41, 30, 41, 40, "#D9B21C", 1.2), line(49, 33, 48, 40, "#D9B21C", 1.2)])
    p.shape(rrect(20, 62, 58, 72, 3), "#F2C823", "#C79E12", kind="polygon", shift=(0.8, 1.2),
            details=[line(22, 67, 56, 67, "#C79E12", 1.4)])
    return fig


def heilturm():
    fig = new("heilturm", 218)
    p = fig.part("icon")
    tower_base(p)
    p.glow(40, 22, 18, 18, "#9BF08F", 0.5)
    p.shape(rrect(26, 10, 54, 38, 6), WHITE, WHITE_SHADE, kind="polygon", shift=(1, 1.4))
    p.shape([(36, 14), (44, 14), (44, 20), (50, 20), (50, 28), (44, 28), (44, 34), (36, 34), (36, 28), (30, 28), (30, 20), (36, 20)],
            GREEN, GREEN_SHADE, kind="polygon", shift=(0.6, 0.9), edge=1)
    return fig


def hochspannungsschild():
    fig = new("hochspannungsschild", 219)
    p = fig.part("icon")
    shield(p, 40, 6, 52, 66, BLUE, BLUE_SHADE, BLUE_LIGHT, "#2D64AD", "#1F4A85")
    bolt(p, 40, 39, 1.35, glow=SPARK)
    return fig


def hochspannungsspeicher():
    fig = new("hochspannungsspeicher", 220)
    p = fig.part("icon")
    battery(p, 18, 16, 62, 72, PURPLE, PURPLE_SHADE, PURPLE_LIGHT)
    p.shape(heart_pts(40, 44, 1.35), RED, RED_SHADE, shift=(0.8, 1.2), edge=1, gloss=[ellipse_points(33, 36, 2.4, 1.4, 6, -30)])
    p.shape([(42, 30), (35, 45), (41, 45), (37, 58), (47, 41), (41, 41), (45, 30)], PURPLE_SHADE, None, kind="polygon", ink=False, edge=0)
    return fig


def isolierband():
    fig = new("isolierband", 221)
    p = fig.part("icon")
    p.shape([(54, 52), (70, 64), (66, 70), (50, 58)], RED, RED_SHADE, kind="polygon", shift=(0.5, 0.8))
    p.shape(circle(38, 38, 28, 20), RED, RED_SHADE, shift=(2, 2.4), light=[(blob(32, 30, 18, 14, fig.rng, 12, 0.02), RED_LIGHT)],
            details=['<circle cx="38" cy="38" r="23" fill="none" stroke="%s" stroke-width="1.2"/>' % RED_SHADE])
    p.shape(circle(38, 38, 12, 16), "#E3B884", "#9E6C3A", shift=(-1.2, -1.4), ink=False, edge=1.2,
            details=['<circle cx="38" cy="38" r="8.5" fill="%s"/>' % "#2A1E2E"])
    return fig


def kernreaktor():
    fig = new("kernreaktor", 222)
    p = fig.part("icon")
    p.glow(40, 40, 30, 30, "#9BF08F", 0.4)
    for turn in (0, 60, 120):
        ring = rot(ellipse_points(40, 40, 30, 10, 24), 40, 40, turn)
        d = "M" + " L".join("%s,%s" % (f(x), f(y)) for x, y in ring) + " Z"
        p.raw('<path d="%s" stroke="%s" stroke-width="5" fill="none" stroke-linejoin="round"/>'
              '<path d="%s" stroke="%s" stroke-width="2.4" fill="none" stroke-linejoin="round"/>' % (d, INK_LINE, d, METAL_LIGHT))
    for turn in (20, 140, 260):
        a = math.radians(turn)
        p.shape(circle(40 + 29 * math.cos(a), 40 + 10 * math.sin(a), 3, 8), SPARK, SPARK_SHADE, shift=(0.3, 0.4), edge=0.8)
    p.shape(circle(40, 40, 10, 14), "#7CE06A", GREEN_SHADE, shift=(1.2, 1.6), gloss=[ellipse_points(36.5, 36, 3, 1.8, 8, -30)])
    return fig


def kleiner_akku():
    fig = new("kleiner_akku", 223)
    p = fig.part("icon")
    battery(p, 24, 18, 56, 70, top=BATTERY_TOP, band=16)
    p.shape([(36, 40), (44, 40), (44, 46), (50, 46), (50, 54), (44, 54), (44, 60), (36, 60), (36, 54), (30, 54), (30, 46), (36, 46)],
            WHITE, WHITE_SHADE, kind="polygon", shift=(0.5, 0.8), edge=1)
    return fig


def kondensator():
    fig = new("kondensator", 224)
    p = fig.part("icon")
    p.raw(ink_line([(34, 58), (34, 73)], 2.4, METAL) + ink_line([(46, 58), (46, 73)], 2.4, METAL))
    p.shape(rrect(24, 8, 56, 60, 6), BLUE, BLUE_SHADE, kind="polygon", shift=(1.4, 1.6),
            light=[(rrect(27, 12, 31, 54, 1.5, 2), BLUE_LIGHT)],
            details=['<rect x="48" y="8" width="8" height="52" fill="%s"/>' % "#BFD9F5",
                     '<rect x="24" y="12" width="32" height="3" fill="%s"/>' % BLUE_SHADE])
    bolt(p, 39, 34, 1.0)
    return fig


def kristallprisma():
    fig = new("kristallprisma", 225)
    p = fig.part("icon")
    p.glow(40, 44, 32, 30, CRYSTAL, 0.45)
    tri = [(40, 8), (66, 66), (14, 66)]
    p.shape(tri, CRYSTAL, CRYSTAL_SHADE, kind="polygon", shift=(1.2, 1.6),
            light=[([(40, 10), (40, 64), (17, 64)], CRYSTAL_LIGHT)], details=[line(40, 9, 40, 65, CRYSTAL_SHADE, 1), line(40, 46, 18, 64, "#FFFFFF", 1)])
    p.shape(rrect(10, 64, 70, 72, 2.5), STONE, STONE_SHADE, kind="polygon", shift=(0.6, 1))
    sparkle(p, 60, 18, 3.6, "#FFFFFF", CRYSTAL, "#FFFFFF")
    return fig


def kupferdraht():
    fig = new("kupferdraht", 226)
    p = fig.part("icon")
    p.raw('<path d="M58,50 C66,54 68,62 62,68 C58,72 64,74 70,70" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/>'
          '<path d="M58,50 C66,54 68,62 62,68 C58,72 64,74 70,70" stroke="%s" stroke-width="2.6" fill="none" stroke-linecap="round"/>' % (INK_LINE, COPPER))
    p.shape(rrect(12, 14, 62, 64, 8), COPPER, COPPER_SHADE, kind="polygon", shift=(1.6, 2),
            light=[(rrect(16, 18, 40, 22, 1.5, 2), "#F5B486")],
            details=[line(12, y, 62, y + 1.5, COPPER_SHADE, 1.2) for y in range(20, 62, 5)])
    p.shape(circle(37, 39, 9, 14), WOOD, WOOD_SHADE, shift=(-0.8, -1), edge=1.2,
            details=['<circle cx="37" cy="39" r="4" fill="%s"/>' % "#2A1E2E"])
    return fig


def ladestation():
    fig = new("ladestation", 227)
    p = fig.part("icon")
    p.shape(rrect(10, 56, 70, 72, 4), DARK_LIGHT, DARK, kind="polygon", shift=(1, 1.4),
            light=[(rrect(14, 58, 50, 60.5, 1, 2), "#7A7486")])
    p.shape(circle(18, 64, 2.6, 8), "#7CE06A", GREEN_SHADE, shift=(0.3, 0.4), edge=0.8)
    p.glow(40, 34, 20, 24, "#9BF08F", 0.4)
    battery(p, 28, 14, 52, 58, top=None)
    bolt(p, 40, 37, 0.9, "#FFFFFF", WHITE_SHADE)
    return fig


def laserzielfernrohr():
    fig = new("laserzielfernrohr", 228)
    p = fig.part("icon")
    p.shape(rrect(24, 44, 32, 56, 2), DARK, DARK_SHADE, kind="polygon", shift=(0.5, 0.8))
    p.shape(rrect(8, 30, 58, 46, 6), DARK_LIGHT, DARK, kind="polygon", shift=(1.2, 1.6),
            light=[(rrect(12, 32, 44, 35, 1.2, 2), "#7A7486")])
    p.shape(rrect(54, 24, 66, 52, 3), METAL, METAL_SHADE, kind="polygon", shift=(0.8, 1.2))
    p.glow(66, 38, 9, 9, RED, 0.8)
    p.shape(ellipse_points(64, 38, 3.2, 9, 10), RED, RED_SHADE, shift=(0.4, 0.6), edge=0.9, gloss=[ellipse_points(63.5, 34, 1, 2, 6)])
    p.shape(rrect(22, 23, 36, 30, 2), METAL, METAL_SHADE, kind="polygon", shift=(0.4, 0.7))
    return fig


def leuchtturm():
    fig = new("leuchtturm", 229)
    p = fig.part("icon")
    for side in (-1, 1):
        p.shape([(40, 22), (40 + side * 34, 12), (40 + side * 34, 32)], "#FFF4B8", None, kind="polygon", ink=False, edge=0, opacity=0.55)
    p.shape(rrect(22, 66, 58, 73, 2.5), STONE, STONE_SHADE, kind="polygon", shift=(0.6, 1))
    body = [(32, 30), (48, 30), (53, 67), (27, 67)]
    p.shape(body, WHITE, WHITE_SHADE, kind="polygon", shift=(1.4, 1.6),
            details=['<path d="M30,40 L50,40 L51.5,50 L28.5,50 Z M27.5,58 L52.5,58 L53,67 L27,67 Z" fill="%s"/>' % RED])
    p.shape(rrect(30, 16, 50, 30, 2), DARK_LIGHT, DARK, kind="polygon", shift=(0.6, 1),
            details=['<rect x="34" y="18" width="12" height="10" fill="%s"/>' % SPARK_LIGHT])
    p.glow(40, 23, 10, 10, SPARK, 0.8)
    p.shape([(28, 17), (40, 6), (52, 17)], RED, RED_SHADE, kind="polygon", shift=(0.6, 0.9))
    return fig


def lupe():
    fig = new("lupe", 230)
    p = fig.part("icon")
    p.limb([(46, 46), (58, 58), (70, 70)], [8, 8, 7.5], WOOD, WOOD_SHADE, light=[(ellipse_points(56, 54.5, 6, 1.2, 6, 45), WOOD_LIGHT)])
    p.shape(circle(32, 32, 24, 20), METAL, METAL_SHADE, shift=(1.4, 1.8))
    p.shape(circle(32, 32, 18, 18), "#CFF4FF", "#8FCDE8", shift=(1.6, 2), ink=False, edge=1.2,
            gloss=[ellipse_points(25, 24, 6, 3.5, 10, -40)])
    return fig


def panzerglas():
    fig = new("panzerglas", 231)
    p = fig.part("icon")
    shield(p, 40, 6, 54, 66, "#BFE7F5", "#86BED6", "#E6FAFF", "#7A8497", "#4E5566")
    p.raw('<path d="M40,30 L33,24 M40,30 L48,25 M40,30 L40,44 M40,30 L30,36" stroke="%s" stroke-width="1.6" fill="none" stroke-linecap="round"/>' % "#5E8FA8")
    return fig


def pflanzenlicht():
    fig = new("pflanzenlicht", 232)
    p = fig.part("icon")
    p.glow(40, 30, 24, 20, SPARK, 0.35)
    p.shape([(26, 52), (54, 52), (50, 72), (30, 72)], "#D9824A", "#9E5328", kind="polygon", shift=(1.2, 1.4),
            details=['<rect x="24" y="52" width="32" height="5" fill="%s"/>' % "#9E5328"])
    p.limb([(40, 54), (40, 42), (41, 30)], [3, 2.8, 2.4], LEAF_SHADE, "#356E25", steps=4, edge=0.9)
    for side in (-1, 1):
        leaf = [(40, 40 - side * 2), (40 + side * 8, 32), (40 + side * 18, 34), (40 + side * 10, 42)]
        p.shape(leaf, LEAF, LEAF_SHADE, shift=(0.8, 1.1), light=[(circle(40 + side * 10, 35, 2.5, 6), LEAF_LIGHT)])
    p.shape([(28, 6), (52, 6), (56, 16), (24, 16)], DARK_LIGHT, DARK, kind="polygon", shift=(0.8, 1))
    p.shape(rrect(30, 15, 50, 20, 2), SPARK_LIGHT, SPARK, kind="polygon", shift=(0.3, 0.5), edge=0.9)
    for x in (32, 40, 48):
        p.raw(line(x, 23, x + (x - 40) * 0.25, 28, SPARK, 1.6))
    return fig


def prismenlinse():
    fig = new("prismenlinse", 233)
    p = fig.part("icon")
    for dy, col in ((-12, SPARK), (12, SPARK)):
        p.limb([(6, 40 + dy), (22, 40 + dy * 0.4), (34, 40)], [2.6, 3, 3], col, None, steps=4, edge=0.8)
    for dy, col in ((-12, PURPLE_LIGHT), (12, PURPLE)):
        p.limb([(46, 40), (60, 40 + dy * 0.5), (74, 40 + dy)], [3, 3, 2.6], col, None, steps=4, edge=0.8)
    p.glow(40, 40, 14, 26, "#FFFFFF", 0.4)
    p.shape(ellipse_points(40, 40, 8, 26, 18), "#CFF4FF", "#8FCDE8", shift=(1.2, 1.4), gloss=[ellipse_points(37.5, 26, 1.6, 6, 8)])
    return fig


def recyclingschild():
    fig = new("recyclingschild", 234)
    p = fig.part("icon")
    shield(p, 40, 6, 54, 66, "#6CCB4A", "#4E9E33", "#A8E888", "#3A8F3A", "#2A6B2A")
    arcs = ('<path d="M30,40 A11,11 0 0 1 48,31" stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round"/>'
            '<path d="M51,42 A11,11 0 0 1 33,50" stroke="%s" stroke-width="%s" fill="none" stroke-linecap="round"/>')
    p.raw(arcs % (INK_LINE, 6, INK_LINE, 6) + arcs % ("#FFFFFF", 3.4, "#FFFFFF", 3.4))
    p.shape([(44, 26), (52, 30), (46, 36)], "#FFFFFF", WHITE_SHADE, kind="polygon", shift=(0.3, 0.4), edge=1)
    p.shape([(37, 55), (29, 51), (35, 45)], "#FFFFFF", WHITE_SHADE, kind="polygon", shift=(0.3, 0.4), edge=1)
    return fig


def reservebatterie():
    fig = new("reservebatterie", 235)
    p = fig.part("icon")
    p.raw(ring_dashes(40, 41, 32, INK_LINE, 6) + ring_dashes(40, 41, 32, ORANGE, 3.4))
    battery(p, 27, 20, 53, 64, top=None, details=['<rect x="27" y="54" width="26" height="10" fill="%s"/>' % BATTERY_TOP])
    p.shape([(37, 32), (43, 32), (43, 37), (48, 37), (48, 43), (43, 43), (43, 48), (37, 48), (37, 43), (32, 43), (32, 37), (37, 37)],
            WHITE, WHITE_SHADE, kind="polygon", shift=(0.5, 0.8), edge=1)
    return fig


def schaltplan():
    fig = new("schaltplan", 236)
    p = fig.part("icon")
    traces = ""
    for pts in (((16, 28), (34, 28), (34, 44), (50, 44)), ((22, 56), (46, 56), (46, 44)), ((50, 20), (50, 36), (62, 36)), ((16, 44), (26, 44))):
        d = "M" + " L".join("%s,%s" % pt for pt in pts)
        traces += '<path d="%s" stroke="#BFE3FF" stroke-width="2" fill="none" stroke-linejoin="round"/>' % d
    for x, y in ((34, 28), (50, 44), (46, 56), (62, 36), (16, 44), (50, 20)):
        traces += '<circle cx="%d" cy="%d" r="2.6" fill="%s"/>' % (x, y, SPARK)
    p.shape(rrect(8, 10, 72, 70, 4), BLUE, BLUE_SHADE, kind="polygon", shift=(1.6, 2),
            details=['<path d="M8,20 H72 M8,30 H72 M8,40 H72 M8,50 H72 M8,60 H72 M18,10 V70 M28,10 V70 M38,10 V70 M48,10 V70 M58,10 V70" stroke="%s" stroke-width="0.6" opacity="0.6"/>' % BLUE_LIGHT, traces])
    p.shape(rrect(52, 52, 66, 64, 1.5), DARK_LIGHT, DARK, kind="polygon", shift=(0.4, 0.6), edge=1, ink=False)
    return fig


def schmierfett():
    fig = new("schmierfett", 237)
    p = fig.part("icon")
    p.shape(rrect(12, 26, 68, 70, 6), BLUE, BLUE_SHADE, kind="polygon", shift=(1.6, 2),
            light=[(rrect(16, 30, 21, 64, 1.6, 2), BLUE_LIGHT)],
            details=['<rect x="12" y="40" width="56" height="18" fill="%s"/>' % WHITE,
                     '<path d="M24,49 C26,44 30,44 30,49 C30,52 24,52 24,49 Z" fill="%s"/>' % DARK,
                     line(36, 46, 58, 46, BLUE_SHADE, 2), line(36, 52, 52, 52, BLUE_SHADE, 2)])
    p.shape(ellipse_points(40, 24, 28, 9, 18), "#BFE3FF", BLUE_LIGHT, shift=(1, 1.2),
            details=['<ellipse cx="40" cy="24" rx="20" ry="5" fill="%s"/>' % "#3A3542",
                     '<path d="M30,24 C34,18 44,18 48,23 C44,27 34,28 30,24 Z" fill="%s"/>' % "#5A5466"])
    return fig


def schutzbrille():
    fig = new("schutzbrille", 238)
    p = fig.part("icon")
    p.limb([(4, 38), (12, 36), (20, 38)], [5, 5, 5], DARK, DARK_SHADE, steps=4)
    p.limb([(60, 38), (68, 36), (76, 38)], [5, 5, 5], DARK, DARK_SHADE, steps=4)
    p.shape(rrect(14, 26, 66, 54, 12), DARK_LIGHT, DARK, kind="polygon", shift=(1, 1.4))
    for cx in (28, 52):
        p.shape(ellipse_points(cx, 40, 11, 10, 14), ORANGE, ORANGE_SHADE, shift=(1.2, 1.4), ink=False, edge=1.2,
                gloss=[ellipse_points(cx - 4, 36, 3, 1.8, 8, -30)])
    return fig


def schwungrad():
    fig = new("schwungrad", 239)
    p = fig.part("icon")
    for a0 in (200, 20):
        a, b = math.radians(a0), math.radians(a0 + 60)
        d = "M%s,%s A34,34 0 0 1 %s,%s" % (f(40 + 34 * math.cos(a)), f(40 + 34 * math.sin(a)), f(40 + 34 * math.cos(b)), f(40 + 34 * math.sin(b)))
        p.raw('<path d="%s" stroke="%s" stroke-width="5.6" fill="none" stroke-linecap="round"/><path d="%s" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round"/>'
              % (d, INK_LINE, d, ORANGE))
    spokes = [line(40 + 8 * math.cos(a), 40 + 8 * math.sin(a), 40 + 20 * math.cos(a), 40 + 20 * math.sin(a), METAL_SHADE, 3.4)
              for a in [i * math.pi / 3 for i in range(6)]]
    p.shape(circle(40, 40, 27, 22), METAL, METAL_SHADE, shift=(1.8, 2.2), light=[(circle(36, 35, 18, 14), METAL_LIGHT)],
            details=['<circle cx="40" cy="40" r="21" fill="%s"/>' % "#7A8088"] + spokes +
                    ['<circle cx="40" cy="40" r="21" fill="none" stroke="%s" stroke-width="1.2"/>' % METAL_SHADE])
    p.shape(circle(40, 40, 7, 12), ORANGE, ORANGE_SHADE, shift=(0.6, 0.8), edge=1)
    return fig


def smart_steckdose():
    fig = new("smart_steckdose", 240)
    p = fig.part("icon")
    for r in (8, 14):
        d = "M%s,%s A%s,%s 0 0 1 %s,%s" % (f(40 - r * 0.8), f(20 - r * 0.6 + 4), r, r, f(40 + r * 0.8), f(20 - r * 0.6 + 4))
        p.raw('<path d="%s" stroke="%s" stroke-width="5" fill="none" stroke-linecap="round"/><path d="%s" stroke="%s" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
              % (d, INK_LINE, d, BLUE_LIGHT))
    p.spot(circle(40, 21, 2.2, 8), BLUE_LIGHT)
    p.shape(rrect(14, 28, 66, 72, 8), WHITE, WHITE_SHADE, kind="polygon", shift=(1.6, 2), light=[(rrect(18, 31, 50, 34, 1.4, 2), "#FFFFFF")])
    p.shape(circle(40, 50, 13, 16), "#E3DED3", WHITE_SHADE, shift=(-1, -1.2), ink=False, edge=1.2,
            details=['<circle cx="34.5" cy="50" r="2.6" fill="%s"/><circle cx="45.5" cy="50" r="2.6" fill="%s"/>' % (DARK, DARK)])
    p.shape(circle(60, 34, 2.4, 8), "#7CE06A", GREEN_SHADE, shift=(0.3, 0.4), edge=0.8, ink=False)
    return fig


def sonnenkollektor():
    fig = new("sonnenkollektor", 241)
    p = fig.part("icon")
    p.glow(62, 16, 13, 13, SPARK, 0.6)
    p.shape(circle(62, 16, 7, 12), SPARK, SPARK_SHADE, shift=(0.6, 0.8))
    p.raw(ink_line([(40, 58), (40, 70)], 3, METAL))
    p.shape(rrect(26, 68, 54, 74, 2), DARK_LIGHT, DARK, kind="polygon", shift=(0.5, 0.8))
    panel = [(18, 30), (62, 30), (72, 60), (8, 60)]
    grid = [line(x0, 30, x1, 60, "#8CC0F5", 1.2) for x0, x1 in ((29, 24), (40, 40), (51, 56))]
    grid += [line(14.7, 40, 65.3, 40, "#8CC0F5", 1.2), line(11.3, 50, 68.7, 50, "#8CC0F5", 1.2)]
    p.shape(panel, "#2D4E9E", "#1F3570", kind="polygon", shift=(1.2, 1.6), details=grid,
            light=[([(19, 31), (34, 31), (26, 45), (14, 45)], "#4A70C8")])
    return fig


def sparlampe():
    fig = new("sparlampe", 242)
    p = fig.part("icon")
    p.glow(36, 26, 22, 22, SPARK_LIGHT, 0.5)
    for i, y in enumerate((10, 19, 28)):
        p.limb([(24, y + 6), (36, y + 2), (48, y + 6), (36, y + 10)], [5, 5, 5, 5], "#FFF8DC", "#E8D89A", steps=5, edge=1)
    p.shape(rrect(22, 38, 50, 46, 2.5), WHITE, WHITE_SHADE, kind="polygon", shift=(0.6, 1))
    socket(p, 36, 46, 66, 10)
    coin(p, 60, 60, 9)
    return fig


def sparschwein():
    fig = new("sparschwein", 243)
    p = fig.part("icon")
    for x in (24, 30, 46, 52):
        p.shape(rrect(x - 3, 54, x + 3, 66, 2), PINK, PINK_SHADE, kind="polygon", shift=(0.4, 0.8))
    p.shape([(28, 22), (30, 14), (38, 22)], PINK, PINK_SHADE, kind="polygon", shift=(0.4, 0.6))
    body = blob(38, 42, 26, 18, fig.rng, 16, 0.02)
    p.shape(body, PINK, PINK_SHADE, shift=(2, 2.4), light=[(ellipse_points(32, 34, 12, 6, 10, -10), PINK_LIGHT)])
    p.shape(ellipse_points(64, 44, 6, 7, 12), PINK, PINK_SHADE, shift=(0.8, 1),
            details=['<ellipse cx="62.5" cy="44" rx="1.2" ry="2" fill="%s"/><ellipse cx="66" cy="44" rx="1.2" ry="2" fill="%s"/>' % (PINK_SHADE, PINK_SHADE)])
    p.spot(circle(52, 36, 2, 8), DARK)
    p.raw(line(32, 26, 44, 25, "#7A2E4E", 2.4))
    p.stroke([(12, 42), (8, 38), (10, 34), (13, 37)], [1.6, 1.6, 1.4, 1.2], PINK_SHADE)
    coin(p, 38, 12, 6)
    sparkle(p, 58, 14, 3.4)
    return fig


def spiegelscherbe():
    fig = new("spiegelscherbe", 244)
    p = fig.part("icon")
    p.glow(40, 40, 30, 32, "#FFFFFF", 0.3)
    pts = [(30, 8), (58, 14), (66, 40), (48, 72), (18, 58), (14, 26)]
    p.shape(pts, "#D7DDE6", "#8C95A6", kind="polygon", shift=(1.6, 2),
            light=[([(30, 12), (54, 18), (38, 46), (20, 40)], "#F2F6FA")],
            details=[line(56, 18, 26, 64, "#FFFFFF", 2.4, 0.7), line(62, 32, 40, 66, "#FFFFFF", 1.4, 0.6)])
    sparkle(p, 60, 12, 3.6, "#FFFFFF", CRYSTAL, "#FFFFFF")
    return fig


def staubtuch():
    fig = new("staubtuch", 245)
    p = fig.part("icon")
    cloth = [(10, 30), (30, 24), (50, 28), (70, 22), (68, 50), (50, 56), (30, 52), (12, 58)]
    p.shape(cloth, "#7FC8E8", "#4F9BC0", shift=(1.6, 2), light=[([(12, 32), (30, 26), (50, 30), (68, 24), (68, 32), (12, 40)], "#BFEFFF")],
            details=[line(14, 44, 66, 38, "#4F9BC0", 1.4), line(30, 26, 30, 52, "#4F9BC0", 1), line(50, 30, 50, 56, "#4F9BC0", 1)])
    sparkle(p, 62, 12, 4, "#FFFFFF", CRYSTAL, "#FFFFFF")
    sparkle(p, 70, 64, 3, "#FFFFFF", CRYSTAL, "#FFFFFF")
    return fig


def stolperdraht():
    fig = new("stolperdraht", 246)
    p = fig.part("icon")
    p.raw(ink_line([(16, 44), (40, 50), (64, 44)], 1.8, METAL_LIGHT, 2.4))
    for x in (16, 64):
        p.shape([(x - 4, 30), (x + 4, 30), (x + 3, 62), (x, 68), (x - 3, 62)], WOOD, WOOD_SHADE, kind="polygon", shift=(0.6, 1),
                light=[([(x - 3, 31), (x - 1, 31), (x - 1, 60), (x - 2.5, 60)], WOOD_LIGHT)])
    p.raw(line(40, 50, 40, 56, METAL_LIGHT, 1.4))
    p.shape([(34, 66), (35, 58), (40, 54), (45, 58), (46, 66)], SPARK, SPARK_SHADE, kind="polygon", shift=(0.6, 0.9), edge=1,
            gloss=[ellipse_points(37.5, 59, 1, 2, 6)])
    p.shape(circle(40, 67, 2, 8), SPARK_SHADE, None, ink=False, edge=0.8)
    for side in (-1, 1):
        p.raw(line(40 + side * 9, 56, 40 + side * 13, 54, SPARK, 1.4) + line(40 + side * 9, 62, 40 + side * 13, 63, SPARK, 1.4))
    return fig


def stromtarif_gutschein():
    fig = new("stromtarif_gutschein", 247)
    p = fig.part("icon")
    ticket = [(8, 22), (72, 22), (72, 34), (68, 40), (72, 46), (72, 58), (8, 58), (8, 46), (12, 40), (8, 34)]
    p.shape(rot(ticket, 40, 40, -8), "#7CE06A", GREEN_SHADE, kind="polygon", shift=(1.4, 1.8),
            light=[(rot(rrect(12, 25, 50, 28, 1, 2), 40, 40, -8), "#B6F08F")],
            details=['<path d="M%s,%s L%s,%s" stroke="%s" stroke-width="1.6" stroke-dasharray="3 3"/>'
                     % tuple([f(v) for v in sum(rot([(48, 23), (48, 57)], 40, 40, -8), ())] + [GREEN_SHADE])])
    pc = rot([(22, 34), (34, 46)], 40, 40, -8)
    p.raw(ink_line([pc[0], pc[1]], 2.6, DARK_SHADE, 0))
    for (x, y) in rot([(23, 46), (33, 34)], 40, 40, -8):
        p.spot(circle(x, y, 2.8, 8), DARK_SHADE)
    bolt(p, 60, 38, 0.75, turn=-8)
    return fig


def supernova():
    fig = new("supernova", 248)
    p = fig.part("icon")
    p.glow(40, 40, 36, 36, "#FFB347", 0.55)
    p.shape(star(40, 40, 34, 12, 8, 22.5), "#FF8C42", "#C0601A", kind="polygon", shift=(1.4, 1.8))
    p.shape(star(40, 40, 26, 10, 4), SPARK, SPARK_SHADE, kind="polygon", shift=(1, 1.2), ink=False, edge=1)
    p.shape(circle(40, 40, 9, 14), "#FFF8DC", SPARK_LIGHT, shift=(0.6, 0.8), ink=False, edge=1)
    return fig


def tesla_spule():
    fig = new("tesla_spule", 249)
    p = fig.part("icon")
    p.glow(40, 18, 24, 18, "#8CC0F5", 0.6)
    for pts in (((30, 16), (20, 12), (14, 18), (6, 14)), ((50, 14), (60, 8), (66, 14), (74, 10))):
        p.raw(ink_line(list(pts), 1.6, "#DDF2FF", 1.6))
    p.shape(rrect(24, 66, 56, 74, 2.5), DARK_LIGHT, DARK, kind="polygon", shift=(0.6, 1))
    p.shape(rrect(32, 28, 48, 68, 3), COPPER, COPPER_SHADE, kind="polygon", shift=(1, 1.2),
            light=[(rrect(34, 30, 37, 66, 1, 2), "#F5B486")], details=[line(32, y, 48, y + 1, COPPER_SHADE, 1.2) for y in range(32, 68, 4)])
    p.shape(circle(40, 18, 11, 16), "#DDF2FF", BLUE_LIGHT, shift=(1.2, 1.4), gloss=[ellipse_points(36, 14, 3, 1.8, 8, -30)])
    bolt(p, 40, 18, 0.55, BLUE, BLUE_SHADE)
    return fig


def thermosicherung():
    fig = new("thermosicherung", 250)
    p = fig.part("icon")
    p.raw(ink_line([(4, 40), (14, 40)], 3, METAL) + ink_line([(42, 40), (50, 40)], 3, METAL))
    p.shape(rrect(12, 30, 44, 50, 4), METAL, METAL_SHADE, kind="polygon", shift=(1, 1.4),
            details=['<rect x="18" y="30" width="20" height="20" fill="%s"/>' % "#E8E2D4",
                     '<path d="M19,40 L22,35 L25,45 L28,35 L31,45 L34,35 L37,40" stroke="%s" stroke-width="1.8" fill="none" stroke-linejoin="round"/>' % ORANGE])
    p.shape(rrect(56, 8, 66, 58, 5), WHITE, WHITE_SHADE, kind="polygon", shift=(0.8, 1.2),
            details=['<rect x="59" y="28" width="4" height="34" fill="%s"/>' % RED] + [line(63, y, 66, y, WHITE_SHADE, 1) for y in (16, 22, 28, 34, 40)])
    p.shape(circle(61, 64, 8, 14), RED, RED_SHADE, shift=(0.8, 1.1), gloss=[ellipse_points(58.5, 61, 2, 1.3, 6, -30)])
    return fig


def ueberspannung():
    fig = new("ueberspannung", 251)
    p = fig.part("icon")
    p.glow(40, 40, 34, 34, "#FFB347", 0.45)
    bolt(p, 32, 40, 2.1, SPARK, SPARK_SHADE)
    bolt(p, 56, 44, 1.4, RED, RED_SHADE)
    return fig


def uv_roehre():
    fig = new("uv_roehre", 252)
    p = fig.part("icon")
    p.glow(40, 40, 36, 22, UV, 0.6)
    p.shape(rrect(14, 30, 66, 50, 10), UV_LIGHT, UV, kind="polygon", shift=(1.2, 1.6),
            light=[(rrect(18, 33, 60, 37, 2, 2), "#FFFFFF")], details=[line(20, 44, 60, 44, "#8A50E0", 1.2)])
    for x0, x1 in ((6, 18), (62, 74)):
        p.shape(rrect(x0, 28, x1, 52, 3), DARK_LIGHT, DARK, kind="polygon", shift=(0.8, 1.2),
                light=[(rrect(x0 + 2, 30, x0 + 4.5, 50, 1, 2), "#7A7486")])
    return fig


def verlaengerungskabel():
    fig = new("verlaengerungskabel", 253)
    p = fig.part("icon")
    p.raw('<path d="M8,64 C16,52 28,72 38,60 C46,50 44,40 52,36" stroke="%s" stroke-width="7" fill="none" stroke-linecap="round"/>'
          '<path d="M8,64 C16,52 28,72 38,60 C46,50 44,40 52,36" stroke="%s" stroke-width="4" fill="none" stroke-linecap="round"/>' % (INK_LINE, WHITE))
    p.shape(rrect(48, 12, 72, 42, 4), WHITE, WHITE_SHADE, kind="polygon", shift=(1.2, 1.6), light=[(rrect(51, 14, 66, 17, 1.2, 2), "#FFFFFF")],
            details=['<circle cx="56" cy="27" r="2.4" fill="%s"/><circle cx="64" cy="27" r="2.4" fill="%s"/>' % (DARK, DARK)])
    return fig


def vorschaltgeraet():
    fig = new("vorschaltgeraet", 254)
    p = fig.part("icon")
    p.raw('<path d="M18,52 C10,58 10,66 16,72" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round"/>'
          '<path d="M18,52 C10,58 10,66 16,72" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round"/>' % (INK_LINE, RED))
    p.raw('<path d="M62,52 C70,58 70,66 64,72" stroke="%s" stroke-width="6" fill="none" stroke-linecap="round"/>'
          '<path d="M62,52 C70,58 70,66 64,72" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round"/>' % (INK_LINE, BLUE))
    p.shape(rrect(8, 20, 72, 56, 6), METAL, METAL_SHADE, kind="polygon", shift=(1.6, 2),
            light=[(rrect(12, 23, 50, 26, 1.2, 2), METAL_LIGHT)])
    p.shape(rrect(20, 30, 60, 46, 3), DARK, DARK_SHADE, kind="polygon", shift=(0.6, 0.9), ink=False, edge=1.2)
    bolt(p, 40, 38, 0.5)
    return fig


def wartungsdrohne():
    fig = new("wartungsdrohne", 255)
    p = fig.part("icon")
    p.raw(ink_line([(10, 18), (70, 18)], 3, METAL))
    p.shape(rrect(36, 14, 44, 26, 2), METAL, METAL_SHADE, kind="polygon", shift=(0.4, 0.7))
    for x in (10, 70):
        p.shape(ellipse_points(x, 18, 8, 2.6, 10), DARK_LIGHT, DARK, shift=(0.3, 0.5), edge=0.9)
    p.shape(circle(40, 42, 18, 18), SPARK, SPARK_SHADE, shift=(1.6, 2), light=[(circle(36, 37, 11, 12), SPARK_LIGHT)],
            details=['<ellipse cx="34" cy="41" rx="3" ry="4" fill="%s"/><ellipse cx="46" cy="41" rx="3" ry="4" fill="%s"/>' % (DARK, DARK),
                     '<circle cx="33" cy="39.5" r="1.1" fill="#FFFFFF"/><circle cx="45" cy="39.5" r="1.1" fill="#FFFFFF"/>',
                     '<path d="M35,49 Q40,53 45,49" stroke="%s" stroke-width="1.6" fill="none" stroke-linecap="round"/>' % DARK])
    p.limb([(50, 56), (58, 64), (62, 68)], [3.6, 3.6, 3.6], METAL, METAL_SHADE, steps=4)
    p.shape([(58, 66), (64, 62), (70, 66), (68, 70), (64, 68), (62, 72)], METAL, METAL_SHADE, kind="polygon", shift=(0.4, 0.6))
    return fig


def werkstattkoffer():
    fig = new("werkstattkoffer", 256)
    p = fig.part("icon")
    p.raw('<path d="M28,24 V16 H52 V24" stroke="%s" stroke-width="7" fill="none" stroke-linejoin="round"/>'
          '<path d="M28,24 V16 H52 V24" stroke="%s" stroke-width="3.6" fill="none" stroke-linejoin="round"/>' % (INK_LINE, DARK_LIGHT))
    p.shape(rrect(8, 24, 72, 68, 5), RED, RED_SHADE, kind="polygon", shift=(1.6, 2),
            light=[(rrect(12, 27, 50, 30, 1.2, 2), RED_LIGHT)], details=[line(8, 38, 72, 38, RED_SHADE, 1.6)])
    p.shape(rrect(33, 33, 47, 45, 2), METAL, METAL_SHADE, kind="polygon", shift=(0.5, 0.8),
            details=['<rect x="37" y="37" width="6" height="4" fill="%s"/>' % DARK])
    return fig


def wuerfellampe():
    fig = new("wuerfellampe", 257)
    p = fig.part("icon")
    p.glow(40, 40, 34, 34, SPARK, 0.4)
    p.shape(rrect(12, 12, 68, 68, 10), CREAM, CREAM_SHADE, kind="polygon", shift=(2, 2.4),
            light=[(rrect(16, 15, 52, 19, 1.4, 2), "#FFFBEF")])
    for x, y in ((25, 25), (40, 40), (55, 55)):
        p.glow(x, y, 9, 9, SPARK, 0.7)
        p.shape(circle(x, y, 5.5, 12), SPARK, SPARK_SHADE, shift=(-0.6, -0.8), ink=False, edge=1.2)
    return fig


def zuendspule():
    fig = new("zuendspule", 258)
    p = fig.part("icon")
    for a in (-30, 0, 30):
        r = math.radians(a)
        p.raw(ink_line([(54 + 6 * math.cos(r), 20 + 6 * math.sin(r)), (54 + 16 * math.cos(r), 20 + 16 * math.sin(r))], 2.2, SPARK, 1.8))
    p.shape(rrect(32, 6, 44, 16, 2), DARK, DARK_SHADE, kind="polygon", shift=(0.4, 0.7))
    p.shape(rrect(24, 14, 52, 70, 6), COPPER, COPPER_SHADE, kind="polygon", shift=(1.4, 1.6),
            light=[(rrect(27, 18, 31, 66, 1.5, 2), "#F5B486")], details=[line(24, y, 52, y + 1.5, COPPER_SHADE, 1.4) for y in range(22, 68, 5)])
    sparkle(p, 66, 12, 3.4)
    return fig


# --- Sieg-Items der Etappe-1-Charaktere (Phase 16, Stufe 2) ---

def grabgesteck():
    """Efeukranz mit roten Beeren und Schleife."""
    fig = new("grabgesteck", 300)
    p = fig.part("icon")
    ring = ellipse_points(40, 40, 27, 27, 28)
    p.shape(ring, LEAF, LEAF_SHADE, shift=(1.6, 2))
    p.shape(ellipse_points(40, 40, 15, 15, 20), "#2A2233", "#1A1520", shift=(0, 0), ink=True)
    for i in range(10):
        a = math.tau * i / 10
        cx, cy = 40 + 21 * math.cos(a), 40 + 21 * math.sin(a)
        p.shape(ellipse_points(cx, cy, 5.5, 3.4, 8, math.degrees(a) + 90), LEAF_LIGHT, LEAF, shift=(0.5, 0.6), edge=1.0)
    for a in (0.6, 2.2, 3.9, 5.3):
        p.shape(circle(40 + 21 * math.cos(a), 40 + 21 * math.sin(a), 3.4, 8), RED, RED_SHADE, shift=(0.5, 0.6), edge=1.0,
                light=[(circle(39 + 21 * math.cos(a), 39 + 21 * math.sin(a), 1, 5), RED_LIGHT)])
    p.shape([(40, 62), (28, 74), (34, 76), (40, 68), (46, 76), (52, 74)], "#B8233A", "#7E1828", shift=(0.8, 1))
    p.shape(circle(40, 63, 4.5, 10), "#D63A4E", "#7E1828", shift=(0.6, 0.8))
    return fig


def nebelhorn():
    """Messinghorn mit Schalltrichter und Schallbögen."""
    fig = new("nebelhorn", 301)
    p = fig.part("icon")
    for r, o in ((10, 0.8), (17, 0.55), (24, 0.35)):
        p.raw('<path d="M%s,%s A%s,%s 0 0 1 %s,%s" stroke="#FFF4B8" stroke-width="2.4" fill="none" stroke-linecap="round" opacity="%s"/>'
              % (f(60 + r * 0.3), f(40 - r), r, r, f(60 + r * 0.3), f(40 + r), o))
    p.shape([(8, 34), (30, 32), (50, 22), (60, 16), (62, 40), (60, 64), (50, 58), (30, 48), (8, 46)], "#E8B53A", "#A97A1E",
            shift=(1.6, 2), light=[([(12, 35), (30, 34), (48, 25), (48, 29), (30, 38), (12, 39)], "#FFE08A")])
    p.shape(ellipse_points(61, 40, 4.5, 24, 16), "#6E4F14", "#4A3410", shift=(0.5, 0.5))
    p.shape(rrect(4, 33, 12, 47, 2), DARK_LIGHT, DARK, kind="polygon", shift=(0.6, 0.8))
    return fig


def sammellinse():
    """Bikonvexe Linse auf einem Ständer, die drei Lichtstrahlen in einem Punkt sammelt."""
    fig = new("sammellinse", 302)
    p = fig.part("icon")
    for y in (22, 34, 46):
        p.raw(line(4, y, 30, y, "#FFE066", 2.6, 0.9))
        p.raw(line(40, y, 66, 34, "#FFE066", 2.0, 0.9))
    p.shape(rrect(32, 60, 40, 72, 1.5), DARK_LIGHT, DARK, kind="polygon", shift=(0.6, 0.8))
    p.shape(rrect(22, 70, 50, 76, 2), DARK_LIGHT, DARK, kind="polygon", shift=(0.6, 0.8))
    p.shape([(36, 8), (42, 22), (43, 34), (42, 46), (36, 60), (30, 46), (29, 34), (30, 22)], GLASS, GLASS_SHADE, shift=(1.4, 1.6),
            light=[([(33.5, 16), (35.5, 16), (34, 40), (32.5, 38)], "#FFFFFF")])
    p.glow(66, 34, 9, 9, SPARK, 0.9)
    p.shape(star(66, 34, 7, 2.6), SPARK_LIGHT, SPARK, kind="polygon", shift=(0.4, 0.4), edge=0.9)
    return fig


def starkstromkabel():
    """Dickes schwarzes Kabel in Schlaufen mit Stecker und gelbem Blitz."""
    fig = new("starkstromkabel", 303)
    p = fig.part("icon")
    p.raw('<ellipse cx="34" cy="44" rx="24" ry="16" stroke="%s" stroke-width="9" fill="none"/>' % "#1A1520")
    p.raw('<ellipse cx="34" cy="44" rx="24" ry="16" stroke="%s" stroke-width="6" fill="none"/>' % DARK)
    p.raw('<ellipse cx="34" cy="38" rx="20" ry="13" stroke="%s" stroke-width="9" fill="none"/>' % "#1A1520")
    p.raw('<ellipse cx="34" cy="38" rx="20" ry="13" stroke="%s" stroke-width="6" fill="none"/>' % DARK_LIGHT)
    p.limb([(54, 38), (62, 30), (66, 22)], [4.4, 4.2, 4.0], DARK, DARK_SHADE, steps=5)
    p.shape(rrect(60, 8, 74, 24, 2.5), "#E8E4DA", "#B4AE9E", kind="polygon", shift=(0.8, 1.2))
    p.raw(line(64, 8, 64, 2, METAL_SHADE, 2.4) + line(70, 8, 70, 2, METAL_SHADE, 2.4))
    p.glow(30, 40, 12, 12, SPARK, 0.6)
    p.shape([(32, 26), (22, 42), (29, 42), (25, 56), (40, 36), (32, 36), (37, 26)], SPARK, SPARK_SHADE, kind="polygon",
            shift=(0.8, 1), edge=1.1)
    return fig


def zebrastreifen():
    """Schräge Straßenkachel mit weißen Zebrastreifen."""
    fig = new("zebrastreifen", 304)
    p = fig.part("icon")
    tile = [(10, 22), (64, 10), (72, 56), (16, 70)]
    stripes = []
    for i in range(4):
        t0, t1 = 0.08 + i * 0.235, 0.2 + i * 0.235
        def pt(t, top):
            a, b = (tile[0], tile[1]) if top else (tile[3], tile[2])
            return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
        pts = [pt(t0, True), pt(t1, True), pt(t1, False), pt(t0, False)]
        stripes.append('<path d="M%s,%s L%s,%s L%s,%s L%s,%s Z" fill="#F4F1EA"/>' % tuple(f(v) for q in pts for v in q))
    p.shape(tile, "#4A4E5E", "#2E3140", kind="polygon", shift=(1.6, 2), details=stripes)
    return fig


ITEMS = [grabgesteck, nebelhorn, sammellinse, starkstromkabel, zebrastreifen, blitzableiter, blitzwuerfel, blutrote_fassung, discosplitter, dynamo, energieriegel, ersatzsicherung, ewige_flamme,
         flammenturm, frostturm, funkenmagnet, geisterkerze, glasfaser, gleichrichter, gluecksfassung, gluehwuermchenglas,
         gummihandschuh, heilturm, hochspannungsschild, hochspannungsspeicher, isolierband, kernreaktor, kleiner_akku,
         kondensator, kristallprisma, kupferdraht, ladestation, laserzielfernrohr, leuchtturm, lupe, panzerglas,
         pflanzenlicht, prismenlinse, recyclingschild, reservebatterie, schaltplan, schmierfett, schutzbrille, schwungrad,
         smart_steckdose, sonnenkollektor, sparlampe, sparschwein, spiegelscherbe, staubtuch, stolperdraht,
         stromtarif_gutschein, supernova, tesla_spule, thermosicherung, ueberspannung, uv_roehre, verlaengerungskabel,
         vorschaltgeraet, wartungsdrohne, werkstattkoffer, wuerfellampe, zuendspule]
