"""Waffen für tools/make_figures.py (Phase 16, Stufe 4c Gruppe 5a).

Gleicher Stil wie die Figuren: Tusche-Silhouette, Grundton mit Schattensichel unten rechts, Glanz oben links,
leuchtende Teile mit weichem Glow. Gezeichnet auf einem 64er-Raster und mit scale 0.75 als 48 x 48 ausgegeben
(Format wie bisher), damit auch feine Teile (Nadel, Lötspitze) eine kräftige Kontur behalten. Die Waffe zeigt
nach rechts, Griff links, Mitte (32, 32) ist der Drehpunkt im Spiel. Ast und Glasscherbe liegen wie bisher
schräg (sprite_rotation_deg in der Resource gleicht das aus). Kein Randlicht: Waffen gehören zum Spieler.
"""
import math

from figure_kit import Figure, blob, ellipse_points, f

SIZE = 64
SCALE = 0.75

WOOD = "#9C6B3F"
WOOD_SHADE = "#6E4726"
WOOD_LIGHT = "#C08A57"
METAL = "#8E949B"
METAL_SHADE = "#5E636A"
METAL_LIGHT = "#D3D8DD"
DARK = "#3A3542"
DARK_SHADE = "#24202B"
DARK_LIGHT = "#5A5466"
ORANGE = "#F28C38"
ORANGE_SHADE = "#C0601A"
ORANGE_LIGHT = "#FFB574"
RED = "#E74C3C"
RED_SHADE = "#A8322A"
RED_LIGHT = "#FF7A6B"
SPARK = "#FFD43B"
SPARK_SHADE = "#E0A800"
SPARK_LIGHT = "#FFF4B8"
BLUE = "#4A90E2"
BLUE_SHADE = "#2D64AD"
BLUE_LIGHT = "#8CC0F5"
CRYSTAL = "#8FE3FF"
CRYSTAL_SHADE = "#4FB3E0"
CRYSTAL_LIGHT = "#E6FAFF"
GLASS = "#BFEFFF"
GLASS_SHADE = "#7FC8E8"
LEAF = "#7ED957"
LEAF_SHADE = "#4E9E33"
LEAF_LIGHT = "#B6F08F"
GREEN = "#5CC75A"
GREEN_SHADE = "#3A8F3A"
WHITE = "#F4F1EA"
WHITE_SHADE = "#C9C2B4"
PURPLE = "#8E5BC8"
PURPLE_SHADE = "#5E3A8C"
PURPLE_LIGHT = "#C29BEF"
COPPER = "#D9824A"
COPPER_SHADE = "#9E5328"
GLOVE = "#FFB347"
GLOVE_SHADE = "#D9831C"
GLOVE_LIGHT = "#FFD699"
SOUL = "#7FD8FF"
SOUL_CORE = "#E8FBFF"
INK_LINE = "#1F1529"


def new(name, seed):
    return Figure(name, SIZE, SIZE, seed=seed, scale=SCALE)


# --- Formhelfer ---

def rrect(x0, y0, x1, y1, r, n=4):
    """Abgerundetes Rechteck als Punktliste (im Uhrzeigersinn), für kind="polygon"."""
    r = min(r, (x1 - x0) / 2.0, (y1 - y0) / 2.0)
    pts = []
    for cx, cy, a0 in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for i in range(n + 1):
            a = math.radians(a0 + 90.0 * i / n)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def rot(points, cx, cy, deg):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in points]


def star(cx, cy, outer, inner, n=4, turn=0.0):
    pts = []
    for i in range(n * 2):
        a = math.radians(turn - 90 + 180.0 * i / n)
        r = outer if i % 2 == 0 else inner
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def circle(cx, cy, r, n=14):
    return ellipse_points(cx, cy, r, r, n)


def line(x0, y0, x1, y1, color, width, opacity=None):
    extra = ' opacity="%s"' % f(opacity) if opacity is not None else ""
    return ('<path d="M%s,%s L%s,%s" stroke="%s" stroke-width="%s" stroke-linecap="round" fill="none"%s/>'
            % (f(x0), f(y0), f(x1), f(y1), color, f(width), extra))


def sparkle(part, cx, cy, r, color=SPARK, shade=SPARK_SHADE, glow=SPARK):
    part.glow(cx, cy, r * 1.7, r * 1.7, glow, 0.55)
    part.shape(star(cx, cy, r, r * 0.38), color, shade, kind="polygon", shift=(0.6, 0.8), edge=0.9,
               light=[(circle(cx - r * 0.15, cy - r * 0.15, r * 0.25, 6), SPARK_LIGHT)])


def grip_wraps(x0, x1, y0, y1, count, color, width=1.6, slant=2.0):
    """Schräge Wickelstreifen über einem Griff (als Details, auf die Form geschnitten)."""
    out = []
    step = (x1 - x0) / float(count)
    for i in range(count):
        x = x0 + step * (i + 0.5)
        out.append(line(x - slant, y1 + 1, x + slant, y0 - 1, color, width))
    return out


def handle(part, x0, x1, cy, half, wraps=3, color=WOOD, shade=WOOD_SHADE, light=WOOD_LIGHT, wrap=WOOD_SHADE):
    """Waagerechter Holzgriff mit abgerundetem Ende."""
    part.shape(rrect(x0, cy - half, x1, cy + half, half * 0.9), color, shade, kind="polygon", shift=(0.8, 1.4),
               light=[(rrect(x0 + 2, cy - half + 0.8, x1 - 2, cy - half + 2.4, 0.8, 2), light)],
               details=grip_wraps(x0 + 2, x1 - 1, cy - half, cy + half, wraps, wrap) if wraps else None)


# --- Waffen ---

def ast():
    fig = new("ast", 101)
    p = fig.part("weapon")
    d = (math.cos(math.radians(-50)), math.sin(math.radians(-50)))
    a = (32 - d[0] * 25, 32 - d[1] * 25)
    b = (32 + d[0] * 24, 32 + d[1] * 24)
    mid = [(a[0] + (b[0] - a[0]) * t + math.sin(t * 6) * 1.2, a[1] + (b[1] - a[1]) * t) for t in (0.0, 0.3, 0.55, 0.8, 1.0)]
    # Seitentrieb mit Blatt
    p.limb([(37, 26.5), (43, 27.5), (48, 30)], [3.8, 3, 2.2], WOOD, WOOD_SHADE)
    p.limb(mid, [8.5, 8, 7, 5.5], WOOD, WOOD_SHADE, light=[(rot(ellipse_points(27, 33, 12, 1.3, 8), 27, 33, -50), WOOD_LIGHT)])
    for t, side in ((0.25, 1), (0.6, -1)):
        x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
        p.stroke([(x - 2 * side, y - 1), (x + 2 * side, y - 4)], [0.4, 1.1, 0.4], WOOD_SHADE)
    p.spot(ellipse_points(24, 41.5, 1.8, 1.3, 8), WOOD_SHADE)
    leaf = rot([(46, 30), (51, 26.5), (58, 27), (60, 30.5), (55, 34), (49, 33.5)], 50, 30, 10)
    p.shape(leaf, LEAF, LEAF_SHADE, shift=(0.8, 1.2), light=[(ellipse_points(52, 28.5, 3, 1.2, 8, 5), LEAF_LIGHT)])
    p.stroke([(47, 30.5), (53, 30.5), (59, 31.5)], [0.3, 0.9, 0.3], LEAF_SHADE)
    leaf2 = [(b[0] - 1, b[1] + 1), (b[0] - 3, b[1] - 5), (b[0] + 1, b[1] - 9), (b[0] + 3.5, b[1] - 4)]
    p.shape(leaf2, LEAF, LEAF_SHADE, shift=(0.6, 0.9))
    return fig


def batterie_schleuder():
    fig = new("batterie_schleuder", 102)
    p = fig.part("weapon")
    # Gabel: Griff links, zwei Arme nach rechts oben und unten
    p.limb([(6, 33), (16, 32.5), (25, 32)], [7, 7, 8], WOOD, WOOD_SHADE, light=[(ellipse_points(14, 30.5, 7, 1.1, 8), WOOD_LIGHT)])
    p.limb([(24, 32), (31, 22), (39, 12)], [7, 6, 5.5], WOOD, WOOD_SHADE, light=[(ellipse_points(31, 20, 1, 5, 8, 35), WOOD_LIGHT)])
    p.limb([(24, 32), (31, 42), (39, 52)], [7, 6, 5.5], WOOD, WOOD_SHADE)
    p.raw(line(9, 29, 9, 36, WOOD_SHADE, 1.4) + line(13, 29, 13, 36, WOOD_SHADE, 1.4))
    # Gummiband zur Schlaufe mit Batterie
    p.limb([(39, 12), (40, 22), (42, 30)], [2.6, 2.4, 2.4], RED, RED_SHADE, steps=4)
    p.limb([(39, 52), (40, 42), (42, 34)], [2.6, 2.4, 2.4], RED, RED_SHADE, steps=4)
    p.shape(rrect(39, 26, 46, 38, 2.5), "#8B5A3C", "#5E3A26", kind="polygon", shift=(0.6, 1))
    # Batterie (grün, gelbe Kappe) zeigt nach rechts
    p.shape(rrect(43, 27, 57, 37, 2.5), "#6CCB4A", "#4E9E33", kind="polygon", shift=(0.8, 1.4),
            light=[(rrect(45, 28.2, 54, 30.2, 1, 2), "#C9F2A8")])
    p.shape(rrect(55, 28, 60, 36, 1.8), "#E8E04A", "#B8A92A", kind="polygon", shift=(0.5, 0.8))
    p.shape(rrect(59.5, 30.5, 62, 33.5, 0.8), METAL, METAL_SHADE, kind="polygon", shift=(0.3, 0.5))
    p.raw('<path d="M48,30 L47,32.5 L49,32.5 L48,35" stroke="#2E6B1F" stroke-width="1" fill="none" stroke-linejoin="round"/>')
    return fig


def blitzwerfer():
    fig = new("blitzwerfer", 103)
    p = fig.part("weapon")
    p.shape(rot(rrect(13, 32, 23, 52, 3.5), 18, 32, 14), BLUE_SHADE, "#1F4A85", kind="polygon", shift=(0.8, 1.2),
            details=grip_wraps(13, 23, 36, 52, 3, "#1F4A85", 1.2, 0))
    p.shape(rrect(6, 20, 40, 36, 7), BLUE, BLUE_SHADE, kind="polygon", shift=(1.4, 2),
            light=[(rrect(10, 22, 30, 25.5, 1.6, 2), BLUE_LIGHT)])
    p.shape(rrect(9, 15, 22, 21, 2.5), DARK, DARK_SHADE, kind="polygon", shift=(0.5, 0.8))
    # Kupferspulen am Lauf
    for x in (38, 42.5):
        p.shape(rrect(x, 21, x + 3.2, 35, 1.4), COPPER, COPPER_SHADE, kind="polygon", shift=(0.6, 0.8))
    p.glow(52, 28, 10, 10, "#8CC0F5", 0.7)
    p.shape(circle(52, 28, 7.5), "#DDF2FF", BLUE_LIGHT, shift=(1.2, 1.4),
            gloss=[ellipse_points(49.5, 25, 2.2, 1.4, 8, -30)])
    p.shape([(53.5, 21.5), (48.5, 29), (52, 29), (50, 34.5), (56, 26.5), (52.5, 26.5)], SPARK, SPARK_SHADE,
            kind="polygon", shift=(0.4, 0.6), edge=0.9)
    p.raw(line(9, 30, 36, 30, BLUE_SHADE, 1.2))
    return fig


def dornenranke():
    fig = new("dornenranke", 104)
    p = fig.part("weapon")
    handle(p, 4, 18, 36, 4.2, 3)
    vine = [(16, 36), (24, 33), (31, 37), (39, 32), (46, 24), (52, 18)]
    # Dornen entlang der Ranke
    for (x, y), up in (((22, 33.5), 1), ((29, 37.5), -1), ((36, 34.5), 1), ((43, 27), -1), ((48, 20.5), 1)):
        tip = (x + 1.5, y - 5.5) if up > 0 else (x + 2.5, y + 5.5)
        p.shape([(x - 2, y), (x + 2, y), tip], "#D7E9A0", "#9DB45E", kind="polygon", shift=(0.3, 0.5), edge=0.9)
    p.limb(vine, [5, 4.6, 4.4, 4, 3.6, 3], LEAF_SHADE, "#356E25", light=[(ellipse_points(28, 33.8, 6, 0.8, 8, -10), LEAF)])
    for cx, cy, turn in ((33, 40.5, 30), (41, 25.5, -40)):
        leaf = rot([(cx - 4, cy), (cx, cy - 2.6), (cx + 4.5, cy), (cx, cy + 2.6)], cx, cy, turn)
        p.shape(leaf, LEAF, LEAF_SHADE, shift=(0.5, 0.8))
    # Leuchtknospe an der Spitze
    p.glow(54, 15, 8, 8, SPARK, 0.6)
    bud = [(54, 8), (58.5, 12), (58, 17.5), (54, 20), (50, 17.5), (49.5, 12)]
    p.shape(bud, "#FF8FB1", "#C9567A", shift=(0.8, 1.2), light=[(ellipse_points(52.5, 12, 1.8, 2.6, 8), "#FFC4D6")])
    p.shape(circle(54, 15, 2.4, 8), SPARK, SPARK_SHADE, shift=(0.4, 0.5), edge=0.8)
    return fig


def feuerzeugwerfer():
    fig = new("feuerzeugwerfer", 105)
    p = fig.part("weapon")
    p.glow(50, 26, 13, 10, "#FFB347", 0.65)
    flame = [(38, 26), (44, 20.5), (52, 19), (61, 25), (52, 31.5), (44, 31)]
    p.shape(flame, "#FF8C42", "#E0582A", shift=(1, 1.4), light=[(blob(48, 25.5, 6, 3.2, fig.rng, 10, 0.04), SPARK)])
    p.spot(ellipse_points(45.5, 25.5, 3, 1.8, 8), SPARK_LIGHT)
    # Gehäuse
    p.shape(rrect(6, 27, 34, 48, 4), RED, RED_SHADE, kind="polygon", shift=(1.4, 2),
            light=[(rrect(9, 29, 22, 31.5, 1, 2), RED_LIGHT)], details=[line(8, 44, 32, 44, RED_SHADE, 1.2)])
    p.shape(rrect(24, 19, 40, 30, 2), METAL, METAL_SHADE, kind="polygon", shift=(0.8, 1.2),
            light=[(rrect(26, 20, 34, 21.8, 0.8, 2), METAL_LIGHT)],
            details=['<circle cx="%d" cy="25" r="1.3" fill="%s"/>' % (x, DARK_SHADE) for x in (29, 33, 37)])
    p.shape(circle(21, 21.5, 4.5, 12), DARK_LIGHT, DARK, shift=(0.7, 0.9),
            details=[line(18, 21.5, 24, 21.5, DARK_SHADE, 0.8), line(21, 18.5, 21, 24.5, DARK_SHADE, 0.8)])
    return fig


def funkenfaust():
    fig = new("funkenfaust", 106)
    p = fig.part("weapon")
    # Manschette
    p.shape(rrect(5, 22, 18, 46, 3), WHITE, WHITE_SHADE, kind="polygon", shift=(0.8, 1.4),
            details=['<rect x="5" y="29.5" width="13" height="5" fill="%s"/>' % RED, '<rect x="5" y="36" width="13" height="2" fill="%s"/>' % RED])
    glove = [(16, 22), (24, 13), (38, 9.5), (52, 12), (60, 22), (60, 36), (54, 46), (40, 50), (26, 49), (16, 44)]
    p.shape(glove, GLOVE, GLOVE_SHADE, shift=(2, 2.6), light=[(blob(36, 21, 15, 8, fig.rng, 12, 0.03), GLOVE_LIGHT)],
            gloss=[ellipse_points(33, 16, 5, 2, 8, -10)])
    # Daumen
    p.spot([(27, 39), (35, 35.5), (44, 37), (45, 41), (37, 43), (29, 43)], GLOVE_SHADE, 0.55)
    p.stroke([(26, 39.5), (35, 35), (45, 37.5)], [0.5, 1.6, 0.6], "#B86A12")
    p.stroke([(48, 20), (55, 24), (57, 31)], [0.4, 1.3, 0.4], GLOVE_SHADE)
    p.raw(line(20, 26, 22, 42, "#E08A1E", 1.2))
    sparkle(p, 55, 11, 4.5)
    return fig


def funkenpistole():
    fig = new("funkenpistole", 107)
    p = fig.part("weapon")
    p.shape(rot(rrect(14, 32, 24, 52, 3.5), 19, 32, 14), WOOD, WOOD_SHADE, kind="polygon", shift=(0.8, 1.2),
            light=[(ellipse_points(16.5, 38, 1, 4, 6, 14), WOOD_LIGHT)], details=grip_wraps(14, 24, 38, 50, 3, WOOD_SHADE, 1.2, 0))
    p.shape(rrect(15, 13, 27, 23, 3.5), ORANGE_SHADE, "#8E4512", kind="polygon", shift=(0.6, 0.9))
    p.shape(rrect(40, 23, 51, 33, 2.5), METAL, METAL_SHADE, kind="polygon", shift=(0.6, 1),
            light=[(rrect(41.5, 24, 48, 25.6, 0.7, 2), METAL_LIGHT)])
    p.shape(rrect(6, 19, 44, 37, 9), ORANGE, ORANGE_SHADE, kind="polygon", shift=(1.4, 2.2),
            light=[(rrect(11, 21, 33, 24.5, 1.6, 2), ORANGE_LIGHT)], gloss=[ellipse_points(14, 22.5, 3, 1, 6)])
    for x in (30, 35):
        p.raw(line(x, 20, x, 36, ORANGE_SHADE, 1.2))
    p.glow(55, 28, 8, 8, SPARK, 0.7)
    p.shape(circle(55, 28, 5.2, 12), SPARK, SPARK_SHADE, shift=(0.8, 1), gloss=[ellipse_points(53.4, 26.3, 1.4, 0.9, 6)])
    return fig


def funkensieb():
    fig = new("funkensieb", 108)
    p = fig.part("weapon")
    handle(p, 4, 26, 32, 4, 4)
    p.shape(rrect(24, 28.5, 30, 35.5, 1.2), METAL, METAL_SHADE, kind="polygon", shift=(0.5, 0.8))
    holes = []
    for dx, dy in ((0, 0), (-6, -3), (6, -3), (-6, 4), (6, 4), (0, -8), (0, 8), (-10, 0), (10, 0)):
        holes.append('<circle cx="%s" cy="%s" r="1.7" fill="%s"/>' % (f(44 + dx), f(32 + dy), DARK_SHADE))
        holes.append('<circle cx="%s" cy="%s" r="0.8" fill="%s"/>' % (f(44 + dx - 0.6), f(32 + dy - 0.6), SPARK))
    p.glow(44, 32, 17, 17, SPARK, 0.35)
    p.shape(circle(44, 32, 16, 18), METAL, METAL_SHADE, shift=(2, 2.4), light=[(circle(41, 28, 11, 12), METAL_LIGHT)],
            details=['<circle cx="44" cy="32" r="12.5" fill="none" stroke="%s" stroke-width="1.2"/>' % METAL_SHADE] + holes)
    sparkle(p, 57, 12, 4)
    return fig


def glasscherbe():
    fig = new("glasscherbe", 109)
    p = fig.part("weapon")
    turn = -45
    c = (32, 32)
    p.shape(rot(rrect(4, 28, 21, 36, 3), *c, turn), "#8B5A3C", "#5E3A26", kind="polygon", shift=(0.8, 1.2))
    for x in (8, 12.5, 17):
        p.raw('<path d="%s" stroke="#5E3A26" stroke-width="1.3" fill="none"/>' %
              ("M%s,%s L%s,%s" % tuple(f(v) for v in sum(rot([(x - 1, 36), (x + 1, 28)], *c, turn), ()))))
    p.shape(rot(rrect(20, 25, 25, 39, 1.6), *c, turn), METAL, METAL_SHADE, kind="polygon", shift=(0.5, 0.8))
    blade = rot([(24, 26), (34, 22.5), (50, 25), (61, 32), (49, 38.5), (35, 41), (24, 38)], *c, turn)
    p.shape(blade, GLASS, GLASS_SHADE, kind="polygon", shift=(1.4, 1.8),
            light=[(rot([(26, 27.5), (36, 24.5), (50, 27), (58, 32), (40, 31)], *c, turn), "#E6FAFF")],
            gloss=[rot(ellipse_points(40, 28.5, 7, 1.2, 8, 4), *c, turn)])
    a, b = rot([(30, 39), (46, 32)], *c, turn)
    p.raw(line(a[0], a[1], b[0], b[1], GLASS_SHADE, 1))
    sparkle(p, 50, 21, 3.4, "#FFFFFF", CRYSTAL, CRYSTAL)
    return fig


def gluehwuermchen_stab():
    fig = new("gluehwuermchen_stab", 110)
    p = fig.part("weapon")
    p.limb([(5, 42), (22, 37), (40, 32)], [5.5, 5, 4.5], PURPLE, PURPLE_SHADE, light=[(ellipse_points(20, 35.6, 10, 0.8, 8, -16), PURPLE_LIGHT)])
    p.shape(rrect(38, 28, 44, 36, 1.5), SPARK_SHADE, "#A87C00", kind="polygon", shift=(0.5, 0.8))
    # Glühwürmchen: Flügel, Körper, leuchtender Hinterleib
    p.glow(52, 33, 10, 10, SPARK, 0.75)
    p.shape(rot(ellipse_points(50, 22.5, 6, 3, 10), 50, 22.5, -30), "#E6F4FF", "#A9C9E0", shift=(0.4, 0.6), edge=0.9, opacity=0.95)
    p.shape(rot(ellipse_points(56, 23.5, 5.5, 2.8, 10), 56, 23.5, 25), "#E6F4FF", "#A9C9E0", shift=(0.4, 0.6), edge=0.9, opacity=0.95)
    p.shape(ellipse_points(53, 35, 6, 5.5, 12), SPARK, SPARK_SHADE, shift=(0.8, 1), gloss=[ellipse_points(51.4, 33.2, 1.8, 1.1, 6)])
    p.shape(ellipse_points(53, 27.5, 4.5, 4, 12), DARK, DARK_SHADE, shift=(0.6, 0.8))
    p.shape(circle(53, 22.5, 3.2, 10), DARK, DARK_SHADE, shift=(0.4, 0.6),
            details=['<circle cx="51.8" cy="22" r="1" fill="#FFFFFF"/>', '<circle cx="54.4" cy="22" r="1" fill="#FFFFFF"/>'])
    p.stroke([(52, 20), (50, 15), (47.5, 13.5)], [0.9, 0.8, 0.6])
    p.stroke([(54, 20), (56.5, 15), (59, 14)], [0.9, 0.8, 0.6])
    for cx, cy, r in ((40, 18, 1.4), (44, 44, 1.1), (61, 42, 1.2)):
        p.glow(cx, cy, r * 3, r * 3, SPARK, 0.6)
        p.spot(circle(cx, cy, r, 6), SPARK_LIGHT)
    return fig


def heilstrahl():
    fig = new("heilstrahl", 111)
    p = fig.part("weapon")
    p.shape(rot(rrect(14, 32, 24, 52, 3.5), 19, 32, 14), WHITE_SHADE, "#9A9284", kind="polygon", shift=(0.8, 1.2),
            details=grip_wraps(14, 24, 38, 50, 3, "#9A9284", 1.2, 0))
    p.shape(rrect(38, 23, 46, 33, 2), METAL, METAL_SHADE, kind="polygon", shift=(0.5, 0.8))
    p.shape(rrect(6, 19, 42, 37, 8), WHITE, WHITE_SHADE, kind="polygon", shift=(1.4, 2.2),
            light=[(rrect(11, 21, 30, 24, 1.4, 2), "#FFFFFF")])
    p.shape([(20, 22.5), (25, 22.5), (25, 25.5), (28, 25.5), (28, 30.5), (25, 30.5), (25, 33.5), (20, 33.5), (20, 30.5),
             (17, 30.5), (17, 25.5), (20, 25.5)], GREEN, GREEN_SHADE, kind="polygon", shift=(0.5, 0.8), edge=1)
    p.glow(52, 28, 9, 9, "#9BF08F", 0.7)
    p.shape(circle(52, 28, 6.5, 12), "#9BF08F", GREEN, shift=(1, 1.2), gloss=[ellipse_points(50, 25.8, 1.8, 1.1, 6, -30)])
    for cx, cy in ((59, 18), (60, 40)):
        p.raw(line(cx - 2, cy, cx + 2, cy, "#9BF08F", 1.4) + line(cx, cy - 2, cx, cy + 2, "#9BF08F", 1.4))
    return fig


def kabelpeitsche():
    fig = new("kabelpeitsche", 112)
    p = fig.part("weapon")
    p.shape(rrect(4, 40, 18, 52, 3), DARK, DARK_SHADE, kind="polygon", shift=(0.8, 1.2),
            light=[(rrect(6, 41.5, 14, 43.5, 0.8, 2), DARK_LIGHT)], details=grip_wraps(6, 17, 40, 52, 3, DARK_SHADE, 1.2, 0))
    cable = [(16, 44), (24, 43), (30, 38), (33, 30), (38, 25), (45, 27), (50, 22), (53, 15)]
    p.limb(cable, [4.2, 4, 3.8, 3.6, 3.4, 3.4, 3.2, 3.2], RED, RED_SHADE, steps=6,
           light=[(ellipse_points(30, 36, 1, 4, 6, 30), RED_LIGHT)])
    # Stecker
    plug = rot(rrect(48, 8, 58, 17, 2), 53, 12.5, 35)
    for dx in (-2.2, 2.2):
        a, b = rot([(53 + dx, 8), (53 + dx, 2.5)], 53, 12.5, 35)
        p.raw(line(a[0], a[1], b[0], b[1], INK_LINE, 3.4) + line(a[0], a[1], b[0], b[1], METAL_LIGHT, 1.6))
    p.shape(plug, DARK_LIGHT, DARK, kind="polygon", shift=(0.6, 0.9))
    sparkle(p, 58, 17, 3)
    return fig


def kristallstab():
    fig = new("kristallstab", 113)
    p = fig.part("weapon")
    p.limb([(5, 50), (22, 40), (38, 31)], [5.5, 5, 4.5], WOOD, WOOD_SHADE, light=[(ellipse_points(20, 39, 9, 0.8, 8, -30), WOOD_LIGHT)])
    p.glow(49, 21, 13, 13, CRYSTAL, 0.55)
    # Fassung
    p.limb([(36, 34), (40, 31), (42, 27)], [4.5, 4, 3], METAL, METAL_SHADE, steps=4)
    p.limb([(36, 34), (41, 33.5), (45, 31)], [4.5, 4, 3], METAL, METAL_SHADE, steps=4)
    # Kristallgruppe
    p.shape(rot([(43, 27), (46, 17), (49, 12), (52, 17), (54, 27), (49, 31)], 49, 22, 40), CRYSTAL_SHADE, "#2E7FAF", kind="polygon", shift=(0.6, 0.8))
    main = [(42, 30), (44, 16), (50, 6), (56, 16), (57, 28), (49, 34)]
    p.shape(main, CRYSTAL, CRYSTAL_SHADE, kind="polygon", shift=(1.2, 1.4),
            light=[([(44, 17), (50, 7), (50, 31), (44, 28.5)], CRYSTAL_LIGHT)])
    p.raw(line(50, 7, 50, 33, CRYSTAL_SHADE, 0.9) + line(44, 16, 56, 16, CRYSTAL_SHADE, 0.7))
    sparkle(p, 57, 9, 3.2, "#FFFFFF", CRYSTAL, CRYSTAL)
    return fig


def lampenhammer():
    fig = new("lampenhammer", 114)
    p = fig.part("weapon")
    handle(p, 3, 34, 32, 3.8, 4)
    # Kopf: Fassung mit Gewinde, Glaskolben als Schlagfläche
    p.glow(50, 32, 12, 17, "#FFE066", 0.55)
    bulb = [(43, 18), (51, 15), (58, 19), (61, 26), (61, 38), (58, 45), (51, 49), (43, 46)]
    p.shape(bulb, "#FFE066", "#F2B83A", shift=(2, 2.2), light=[(blob(50, 27, 7, 9, fig.rng, 10, 0.03), "#FFF4B8")],
            gloss=[ellipse_points(51, 21, 3, 1.4, 8, 20)])
    coil = [(47 + i * 1.0, 32 + (2 if i % 2 else -2)) for i in range(9)]
    p.stroke(coil, [1.3] * 3, "#E8731C", steps=3)
    p.raw(line(47, 32, 43, 30, "#8A6A3A", 0.9) + line(55, 32, 43, 34, "#8A6A3A", 0.9))
    p.shape(rrect(30, 15, 45, 49, 3), METAL, METAL_SHADE, kind="polygon", shift=(1.2, 1.6),
            light=[(rrect(32, 16.5, 35, 47.5, 1, 2), METAL_LIGHT)],
            details=[line(30, y, 45, y - 1.5, METAL_SHADE, 1.6) for y in (21, 27, 33, 39, 45)])
    return fig


def laserpointer():
    fig = new("laserpointer", 115)
    p = fig.part("weapon")
    p.raw(line(48, 32, 56, 32, RED, 1.6, 0.8))
    p.glow(57, 32, 5.5, 5.5, RED, 0.85)
    p.shape(circle(57, 32, 2.6, 10), "#FF9A8A", RED, shift=(0.3, 0.4), edge=0.8)
    p.shape(rrect(40, 28, 50, 36, 2), METAL, METAL_SHADE, kind="polygon", shift=(0.5, 0.9),
            light=[(rrect(41.5, 29, 47, 30.4, 0.6, 2), METAL_LIGHT)])
    p.shape(rrect(5, 26, 43, 38, 6), DARK_LIGHT, DARK, kind="polygon", shift=(1, 1.6),
            light=[(rrect(9, 27.5, 32, 29.6, 1, 2), "#8A8496")])
    p.shape(rrect(12, 21.5, 30, 26.5, 1.8), METAL, METAL_SHADE, kind="polygon", shift=(0.4, 0.7))
    p.shape(rrect(24, 29.5, 31, 34.5, 2.4), RED, RED_SHADE, kind="polygon", shift=(0.4, 0.6), edge=0.9)
    return fig


def leuchtrakete():
    fig = new("leuchtrakete", 116)
    p = fig.part("weapon")
    p.shape(rot(rrect(13, 33, 23, 52, 3.5), 18, 33, 14), ORANGE_SHADE, "#8E4512", kind="polygon", shift=(0.8, 1.2),
            details=grip_wraps(13, 23, 38, 52, 3, "#8E4512", 1.2, 0))
    # Rakete ragt aus dem Lauf
    p.shape([(42, 23.5), (52, 23.5), (61, 29), (52, 34.5), (42, 34.5)], RED, RED_SHADE, kind="polygon", shift=(0.8, 1.2),
            light=[([(44, 25), (51, 25), (56, 27.5), (44, 27.5)], RED_LIGHT)])
    p.raw(line(48, 24, 48, 34, WHITE, 1.6))
    p.shape(rrect(5, 19, 44, 37, 6), ORANGE, ORANGE_SHADE, kind="polygon", shift=(1.4, 2.2),
            light=[(rrect(9, 21, 34, 24, 1.4, 2), ORANGE_LIGHT)])
    p.shape(rrect(34, 17, 46, 39, 3), ORANGE_SHADE, "#8E4512", kind="polygon", shift=(0.8, 1.2),
            light=[(rrect(35.5, 18.5, 38, 37.5, 1, 2), ORANGE)])
    p.shape(circle(18, 28, 3, 10), SPARK, SPARK_SHADE, shift=(0.4, 0.6), edge=0.9)
    p.glow(59, 29, 4, 4, SPARK, 0.7)
    return fig


def loetkolben():
    fig = new("loetkolben", 117)
    p = fig.part("weapon")
    p.limb([(6, 36), (3, 44), (8, 50), (14, 47)], [2.4, 2.4, 2.4, 2.2], DARK, DARK_SHADE, steps=5)
    p.raw(line(38, 32, 54, 32, INK_LINE, 5.4))
    p.shape(rrect(36, 30, 54, 34, 1.6), METAL_LIGHT, METAL, kind="polygon", shift=(0.3, 0.6), ink=False, edge=0.8)
    p.glow(57, 32, 6, 6, "#FF8C42", 0.8)
    p.shape([(53, 29.5), (57, 30), (62, 32), (57, 34), (53, 34.5)], "#FF8C42", "#C9481A", kind="polygon", shift=(0.4, 0.6),
            light=[(ellipse_points(56, 31, 2.5, 0.8, 6), SPARK)])
    p.shape(rrect(30, 27, 38, 37, 2), METAL, METAL_SHADE, kind="polygon", shift=(0.5, 0.9),
            light=[(rrect(31.5, 28, 34, 36, 0.8, 2), METAL_LIGHT)])
    p.shape(rrect(5, 25, 32, 39, 6), BLUE, BLUE_SHADE, kind="polygon", shift=(1, 1.6),
            light=[(rrect(9, 26.5, 26, 28.8, 1, 2), BLUE_LIGHT)],
            details=[line(x, 26, x, 38, BLUE_SHADE, 1.5) for x in (13, 18, 23)])
    p.stroke([(57, 26), (58.5, 21), (56.5, 16)], [0.5, 1.4, 0.4], "#C9CED3", opacity=0.75)
    return fig


def prisma():
    fig = new("prisma", 118)
    p = fig.part("weapon")
    handle(p, 3, 22, 34, 3.6, 3)
    p.shape(rrect(20, 30, 27, 38, 1.4), METAL, METAL_SHADE, kind="polygon", shift=(0.5, 0.8))
    # Regenbogenstrahlen
    for dy, color in ((-9, RED), (0, SPARK), (9, BLUE_LIGHT)):
        p.limb([(42, 31 + dy * 0.2), (52, 31 + dy * 0.7), (61, 31 + dy)], [2.4, 3, 3.4], color, None, steps=4, edge=0.8)
    p.glow(36, 27, 14, 14, "#FFFFFF", 0.4)
    tri = [(36, 11), (47, 38), (25, 38)]
    p.shape(tri, "#E6FAFF", CRYSTAL, kind="polygon", shift=(1.2, 1.4),
            light=[([(36, 13), (39, 22), (30, 36), (27, 36)], "#FFFFFF")])
    p.raw(line(36, 12, 36, 37, CRYSTAL_SHADE, 0.8))
    return fig


def schraubenzieher():
    fig = new("schraubenzieher", 119)
    p = fig.part("weapon")
    p.shape([(46, 29.5), (56, 29.5), (61, 31), (61, 33), (56, 34.5), (46, 34.5)], METAL, METAL_SHADE, kind="polygon", shift=(0.4, 0.8),
            light=[([(47, 30.3), (56, 30.3), (56, 31.4), (47, 31.4)], METAL_LIGHT)])
    p.shape(rrect(30, 29, 48, 35, 1.5), METAL, METAL_SHADE, kind="polygon", shift=(0.4, 0.9),
            light=[(rrect(31, 29.8, 46, 31.2, 0.5, 2), METAL_LIGHT)])
    p.shape(rrect(27, 26.5, 33, 37.5, 1.5), METAL_SHADE, "#3E4248", kind="polygon", shift=(0.4, 0.8))
    p.shape(rrect(4, 23, 30, 41, 7), ORANGE, ORANGE_SHADE, kind="polygon", shift=(1.2, 2),
            light=[(rrect(8, 24.5, 24, 27, 1.2, 2), ORANGE_LIGHT)],
            details=[line(9, y, 28, y, ORANGE_SHADE, 1.6) for y in (29.5, 34.5)] + [
                '<rect x="12" y="23" width="4" height="18" fill="%s" opacity="0.9"/>' % DARK])
    return fig


def seelenlaterne():
    fig = new("seelenlaterne", 120)
    p = fig.part("weapon")
    p.limb([(4, 32), (18, 31), (30, 30)], [4.5, 4.2, 4], DARK, DARK_SHADE, light=[(ellipse_points(16, 29.4, 8, 0.7, 8), DARK_LIGHT)])
    p.limb([(30, 30), (34, 22), (42, 15)], [2.6, 2.4, 2.4], DARK, DARK_SHADE, steps=4)
    p.glow(46, 34, 16, 17, SOUL, 0.55)
    # Ring und Dach
    p.shape(ellipse_points(46, 12, 4, 3.5, 10), METAL, METAL_SHADE, shift=(0.4, 0.6),
            details=['<ellipse cx="46" cy="12" rx="2" ry="1.6" fill="%s"/>' % DARK_SHADE])
    p.shape([(36, 22), (40, 16), (52, 16), (56, 22)], DARK_LIGHT, DARK, kind="polygon", shift=(0.6, 1))
    p.shape(rrect(34, 48, 58, 53, 1.8), DARK_LIGHT, DARK, kind="polygon", shift=(0.5, 0.8))
    # Glaskasten mit Seelenflamme
    flame = '<path d="M46,26 C49,31 52,34 52,39 C52,43 49,46 46,46 C43,46 40,43 40,39 C40,35 43,32 46,26 Z" fill="%s"/>' % SOUL
    core = '<path d="M46,33 C48,36 49,38 49,40.5 C49,42.5 47.7,44 46,44 C44.3,44 43,42.5 43,40.5 C43,38 44.5,36 46,33 Z" fill="%s"/>' % SOUL_CORE
    eyes = '<circle cx="44.3" cy="40" r="0.9" fill="#2A5A80"/><circle cx="47.7" cy="40" r="0.9" fill="#2A5A80"/>'
    p.shape(rrect(36, 21, 56, 49, 2), "#2B4A66", "#1C3247", kind="polygon", shift=(1, 1.4),
            details=['<rect x="36" y="21" width="20" height="28" fill="%s" opacity="0.35"/>' % SOUL, flame, core, eyes,
                     line(46, 21, 46, 26, DARK, 1.6), '<path d="M39,23 L41,23 L39,40 Z" fill="#FFFFFF" opacity="0.35"/>'])
    p.raw(line(36.5, 21, 36.5, 49, DARK, 2.2) + line(55.5, 21, 55.5, 49, DARK, 2.2))
    return fig


def taschenlampenstrahl():
    fig = new("taschenlampenstrahl", 121)
    p = fig.part("weapon")
    for dy in (-7, 0, 7):
        p.raw(line(58, 32 + dy * 1.2, 61, 32 + dy * 1.5, "#FFF4B8", 1.4, 0.8))
    p.glow(53, 32, 9, 15, "#FFF4B8", 0.7)
    p.shape(rrect(4, 25, 38, 39, 5), DARK_LIGHT, DARK, kind="polygon", shift=(1, 1.6),
            light=[(rrect(8, 26.5, 30, 28.6, 1, 2), "#8A8496")],
            details=[line(x, 25, x, 39, DARK, 1.3) for x in (8, 11)])
    p.shape(rrect(19, 21.5, 27, 26.5, 1.8), RED, RED_SHADE, kind="polygon", shift=(0.4, 0.6), edge=0.9)
    p.shape([(36, 25.5), (50, 18), (54, 18), (54, 46), (50, 46), (36, 38.5)], METAL, METAL_SHADE, kind="polygon",
            shift=(1, 1.4), light=[([(38, 26.5), (50, 19.5), (51, 19.5), (51, 23), (38, 29)], METAL_LIGHT)])
    p.shape(ellipse_points(55, 32, 4.5, 14, 12), "#FFF4B8", SPARK, shift=(0.8, 1), gloss=[ellipse_points(54, 25, 1.4, 3.5, 6)])
    return fig


def voodoo_nadel():
    fig = new("voodoo_nadel", 122)
    p = fig.part("weapon")
    p.limb([(12, 33), (36, 32), (61, 31)], [4, 3, 1.2], METAL, METAL_SHADE, steps=4,
           light=[(ellipse_points(32, 31, 16, 0.6, 8), METAL_LIGHT)])
    # Faden um die Nadel, Ende hängt herab
    p.limb([(22, 33), (24, 40), (21, 47), (25, 53)], [1.6, 1.6, 1.5, 1.3], RED, RED_SHADE, steps=5, edge=0.8)
    p.raw('<path d="M19,28 L23,37 M22,28 L26,37 M25,28 L29,37" stroke="%s" stroke-width="3.4" stroke-linecap="round"/>' % INK_LINE)
    p.raw('<path d="M19,28 L23,37 M22,28 L26,37 M25,28 L29,37" stroke="%s" stroke-width="1.6" stroke-linecap="round"/>' % RED)
    p.shape(circle(11, 32, 8, 16), PURPLE, PURPLE_SHADE, shift=(1.4, 1.8), light=[(circle(9.5, 30, 5, 10), PURPLE_LIGHT)],
            gloss=[ellipse_points(8, 28, 2.2, 1.4, 8, -30)])
    p.glow(59, 31, 4, 4, PURPLE_LIGHT, 0.6)
    return fig


BRONZE = "#C79A4A"
BRONZE_SHADE = "#8A6428"
BRONZE_LIGHT = "#EBCB86"
GRAVE_GLOW = "#C8F2D0"


def totenglocke():
    """Handglocke aus Bronze am dunklen Holzgriff, Öffnung nach rechts, fahlgrüner Klang."""
    fig = new("totenglocke", 140)
    p = fig.part("weapon")
    handle(p, 3, 24, 32, 4.2, wraps=2, color=DARK_LIGHT, shade=DARK, light="#8A8496", wrap=DARK_SHADE)
    p.shape(circle(5, 32, 4.6, 10), DARK_LIGHT, DARK, shift=(0.6, 0.8))
    for r, o in ((7, 0.55), (12, 0.35)):
        p.raw('<path d="M%s,%s A%s,%s 0 0 1 %s,%s" stroke="%s" stroke-width="1.6" fill="none" stroke-linecap="round" opacity="%s"/>'
              % (f(58 + r * 0.2), f(32 - r), f(r), f(r), f(58 + r * 0.2), f(32 + r), GRAVE_GLOW, f(o)))
    p.glow(48, 32, 14, 18, GRAVE_GLOW, 0.45)
    p.shape(rrect(22, 28.5, 28, 35.5, 1.5), BRONZE, BRONZE_SHADE, kind="polygon", shift=(0.5, 0.8))
    bell = [(27, 26), (34, 22.5), (42, 20.5), (49, 17), (54, 14.5), (56, 32), (54, 49.5), (49, 47), (42, 43.5),
            (34, 41.5), (27, 38)]
    p.shape(bell, BRONZE, BRONZE_SHADE, shift=(1.4, 1.8),
            light=[([(30, 26.5), (40, 23), (47, 20.5), (46, 23.5), (38, 26), (31, 29)], BRONZE_LIGHT)],
            details=[line(44, 19.5, 44, 44.5, BRONZE_SHADE, 1.2, 0.8)])
    p.shape(ellipse_points(55, 32, 3.4, 17.5, 14), "#5A4320", "#3A2A12", shift=(0.4, 0.4))
    p.shape(circle(57.5, 38, 3.2, 10), DARK_LIGHT, DARK, shift=(0.5, 0.6))
    return fig


def brennlinse():
    """Lupe mit Holzgriff und Messingring, im Glas ein heller Brennpunkt."""
    fig = new("brennlinse", 141)
    p = fig.part("weapon")
    handle(p, 3, 26, 32, 4.4, wraps=3)
    p.shape(rrect(24, 29, 31, 35, 1.5), BRONZE, BRONZE_SHADE, kind="polygon", shift=(0.5, 0.8))
    p.glow(45, 32, 19, 19, "#FFE9A8", 0.5)
    p.shape(circle(45, 32, 15, 22), BRONZE, BRONZE_SHADE, shift=(1.2, 1.6),
            light=[(ellipse_points(39, 21, 5, 1.6, 8, -30), BRONZE_LIGHT)])
    p.shape(circle(45, 32, 11.5, 22), GLASS, GLASS_SHADE, shift=(1.6, 2), edge=1.2,
            light=[(ellipse_points(40.5, 27, 4, 2.4, 8, -35), "#FFFFFF")])
    p.glow(48.5, 35.5, 6, 6, "#FFD43B", 0.9)
    p.shape(star(48.5, 35.5, 3.6, 1.4), SPARK_LIGHT, SPARK, kind="polygon", shift=(0.3, 0.3), edge=0.8)
    return fig


WEAPONS = [ast, batterie_schleuder, blitzwerfer, dornenranke, feuerzeugwerfer, funkenfaust, funkenpistole, funkensieb,
           glasscherbe, gluehwuermchen_stab, heilstrahl, kabelpeitsche, kristallstab, lampenhammer, laserpointer,
           leuchtrakete, loetkolben, prisma, schraubenzieher, seelenlaterne, taschenlampenstrahl, voodoo_nadel, totenglocke,
           brennlinse]
