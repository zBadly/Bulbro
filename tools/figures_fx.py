"""Pickups, Leuchtkristall, Status-Grafiken, Projektile und Effekte für tools/make_figures.py (Phase 16, Rest-Grafiken).

Texturgrößen wie bisher (Projektile 32 x 18, zeigen nach rechts; Mitte = Drehpunkt). Koordinaten = Pixel / k:
k 0.75 für Pickups, Kristall, Status-Grafiken und Gegnergeschosse (Kontur wie bei den Waffen), k 0.6 für die
kleinen Spieler-Projektile (dünnere Kontur, damit bei 18 px Höhe Farbe sichtbar bleibt). Leuchtende Teile mit
weichem Glow innerhalb des Bildes. Unverändert bleiben die Partikel-Vorlagen particle_dot/particle_shard
(weiß, werden im Spiel eingefärbt) und der Boden.
"""
from figure_kit import Figure, blob, ellipse_points, f
from figures_items import BATTERY, BATTERY_LIGHT, BATTERY_SHADE, BATTERY_TOP, BATTERY_TOP_SHADE, bolt, flame as flame_shape
from figures_weapons import (BLUE, BLUE_LIGHT, BLUE_SHADE, CRYSTAL, CRYSTAL_LIGHT, CRYSTAL_SHADE, DARK, DARK_LIGHT,
                             DARK_SHADE, GREEN, GREEN_SHADE, INK_LINE, LEAF, LEAF_LIGHT, LEAF_SHADE, METAL, METAL_LIGHT,
                             METAL_SHADE, ORANGE, ORANGE_LIGHT, ORANGE_SHADE, PURPLE, PURPLE_LIGHT, PURPLE_SHADE, RED,
                             RED_LIGHT, RED_SHADE, SOUL, SOUL_CORE, SPARK, SPARK_LIGHT, SPARK_SHADE, WHITE, WHITE_SHADE,
                             circle, line, rot, rrect, star)

CARDBOARD = "#C8925A"
CARDBOARD_SHADE = "#9E6C3A"
CARDBOARD_LIGHT = "#E3B884"
TAPE = "#EBD9B0"
GOLD = "#FFD43B"
GOLD_SHADE = "#C99A0E"
ROCK = "#5A5F70"
ROCK_SHADE = "#41444F"
ROCK_LIGHT = "#767C90"
CURSE = "#C9A3F2"
CURSE_SHADE = "#8E5BC8"
FROST = "#CFF4FF"
ENEMY_ORB = "#E0559A"
ENEMY_ORB_SHADE = "#A8306E"
ENEMY_ORB_LIGHT = "#FF9CCB"
SPLAT = "#2A1E3E"


def new(name, w, h, seed, k=0.75):
    return Figure(name, w / k, h / k, seed=seed, scale=k)


def proj(name, seed):
    """Spieler-Projektil 32 x 18 (Koordinaten 53.3 x 30, Mitte 26.7 / 15)."""
    fig = new(name, 32, 18, seed, 0.6)
    return fig, fig.part("shot")


CX, CY = 32 / 0.6 / 2.0, 15.0


# --- Pickups ---

def battery():
    fig = new("battery", 28, 36, 501)
    fig.ground_shadow(18.7, 45.5, 13, 2.2, 0.32)
    p = fig.part("body")
    p.glow(18.7, 26, 18, 22, BATTERY_LIGHT, 0.35)
    p.shape(rrect(13, 3, 24.4, 10, 1.8), METAL, METAL_SHADE, kind="polygon", shift=(0.4, 0.7))
    p.shape(rrect(7, 9, 30.4, 44, 5), BATTERY, BATTERY_SHADE, kind="polygon", shift=(1.4, 1.8),
            light=[(rrect(10, 21, 14, 41, 1.6, 2), BATTERY_LIGHT)],
            details=['<rect x="7" y="9" width="23.4" height="10" fill="%s"/>' % BATTERY_TOP,
                     '<rect x="7" y="17" width="23.4" height="2" fill="%s"/>' % BATTERY_TOP_SHADE])
    bolt(p, 18.7, 31, 0.62, "#FFFFFF", WHITE_SHADE)
    return fig


def crate():
    fig = new("crate", 44, 40, 502)
    fig.ground_shadow(29.3, 50.5, 24, 3, 0.35)
    p = fig.part("body")
    p.shape([(6, 18), (12, 8), (52, 8), (52, 18)], CARDBOARD_LIGHT, CARDBOARD, kind="polygon", shift=(0.6, 1),
            details=['<path d="M27,8 L33,8 L33,18 L27,18 Z" fill="%s"/>' % TAPE])
    p.shape(rrect(6, 17, 52, 49, 2.5), CARDBOARD, CARDBOARD_SHADE, kind="polygon", shift=(1.4, 2),
            light=[(rrect(9, 19, 24, 22, 1, 2), CARDBOARD_LIGHT)],
            details=['<rect x="27" y="17" width="6" height="32" fill="%s"/>' % TAPE, line(6, 24, 52, 24, CARDBOARD_SHADE, 1)])
    # Glühbirnen-Stempel
    p.shape(circle(16.5, 33, 5.5, 12), "#FFE066", "#F2B83A", shift=(0.5, 0.7), edge=1,
            details=['<rect x="14" y="38" width="5" height="4" fill="%s"/>' % METAL])
    p.raw(line(14, 38.5, 19, 38.5, INK_LINE, 1) + line(13.5, 42, 19.5, 42, INK_LINE, 1))
    p.raw('<path d="M40,30 L46,30 M40,34 L46,34 M40,38 L44,38" stroke="%s" stroke-width="1.4" stroke-linecap="round"/>' % CARDBOARD_SHADE)
    return fig


def legendary_crate():
    fig = new("legendary_crate", 48, 44, 503)
    fig.ground_shadow(32, 55.5, 26, 3, 0.35)
    p = fig.part("body")
    p.glow(32, 32, 31, 28, GOLD, 0.45)
    p.shape([(8, 20), (14, 10), (56, 10), (56, 20)], RED_LIGHT, RED, kind="polygon", shift=(0.6, 1),
            details=['<path d="M28,10 L36,10 L36,20 L28,20 Z" fill="%s"/>' % GOLD])
    p.shape(rrect(8, 19, 56, 54, 3), RED, RED_SHADE, kind="polygon", shift=(1.4, 2),
            light=[(rrect(11, 21, 26, 24, 1, 2), RED_LIGHT)],
            details=['<rect x="28" y="19" width="8" height="35" fill="%s"/>' % GOLD, line(8, 26, 56, 26, RED_SHADE, 1),
                     '<rect x="35" y="19" width="1.4" height="35" fill="%s"/>' % GOLD_SHADE])
    p.shape(star(19, 38, 8.5, 3.6, 5, 0), GOLD, GOLD_SHADE, kind="polygon", shift=(0.6, 0.8), edge=1,
            light=[(circle(17.5, 36, 2.2, 6), SPARK_LIGHT)])
    for x, y, r in ((49, 34, 2.4), (45, 46, 1.8)):
        p.shape(star(x, y, r * 1.8, r * 0.6, 4, 0), "#FFFFFF", SPARK, kind="polygon", shift=(0.2, 0.3), ink=False, edge=0.6)
    return fig


def spark():
    fig = new("spark", 28, 28, 504)
    c = 28 / 0.75 / 2.0
    p = fig.part("gem")
    p.glow(c, c, 18, 18, SPARK, 0.7)
    gem = [(c, 4), (c + 10, c), (c, 33.3), (c - 10, c)]
    p.shape(gem, SPARK, SPARK_SHADE, kind="polygon", shift=(1, 1.2),
            light=[([(c, 5), (c, c), (c - 9, c)], SPARK_LIGHT)],
            details=[line(c - 10, c, c + 10, c, SPARK_SHADE, 0.9), line(c, 5, c, 32, SPARK_SHADE, 0.7)])
    p.spot(circle(c - 3, c - 5, 1.4, 6), "#FFFFFF")
    return fig


def crystal():
    fig = new("crystal", 56, 72, 505)
    fig.ground_shadow(37.3, 90, 30, 4.5)
    glow = fig.part("glow")
    glow.glow(37.3, 46, 34, 40, CRYSTAL, 0.4)
    p = fig.part("body")
    for pts, base, shade, light in (
            ([(16, 70), (13, 48), (19, 38), (25, 48), (26, 70)], CRYSTAL_SHADE, "#2E7FAF", [(16, 68), (14, 48), (19, 39), (19, 68)]),
            ([(48, 70), (49, 44), (56, 34), (62, 46), (59, 70)], CRYSTAL_SHADE, "#2E7FAF", [(50, 68), (50, 44), (56, 35), (55, 68)]),
            ([(26, 74), (25, 30), (37, 8), (49, 30), (48, 74)], CRYSTAL, CRYSTAL_SHADE, [(27, 72), (26, 30), (37, 9), (37, 72)])):
        p.shape(pts, base, shade, kind="polygon", shift=(1.4, 1.6), light=[(light, CRYSTAL_LIGHT if base == CRYSTAL else CRYSTAL)])
    p.raw(line(37, 9, 37, 73, CRYSTAL_SHADE, 1) + line(25.5, 30, 48.5, 30, CRYSTAL_SHADE, 0.8))
    p.spot(ellipse_points(31, 36, 1.6, 7, 8), "#FFFFFF", 0.85)
    rock = fig.part("rock")
    rock.shape([(8, 80), (12, 70), (28, 66), (48, 66), (64, 70), (68, 80), (60, 88), (16, 88)], ROCK, ROCK_SHADE, shift=(1.6, 2),
               light=[([(13, 72), (28, 68), (44, 68), (30, 73), (14, 77)], ROCK_LIGHT)],
               details=[line(30, 78, 38, 82, ROCK_SHADE, 1.2), line(50, 74, 56, 79, ROCK_SHADE, 1.2)])
    return fig


# --- Status-Grafiken ---

def burn_flames():
    fig = new("burn_flames", 40, 34, 511)
    p = fig.part("flames")
    p.glow(26.7, 26, 24, 18, "#FFB347", 0.45)
    for cx, cy, s in ((12, 30, 0.75), (41, 30, 0.75), (26.7, 24, 1.05)):
        flame_shape(p, cx, cy, s, glow=None)
    return fig


def curse_mark():
    fig = new("curse_mark", 26, 26, 512)
    c = 26 / 0.75 / 2.0
    p = fig.part("mark")
    p.glow(c, c, 17, 17, PURPLE_LIGHT, 0.5)
    p.shape([(c, 3), (c + 14, c), (c, c * 2 - 3), (c - 14, c)], CURSE, CURSE_SHADE, kind="polygon", shift=(1, 1.3),
            light=[([(c, 4.5), (c, c), (c - 12, c)], "#E8D6FF")])
    p.shape(ellipse_points(c, c, 8, 4.6, 14), "#F4ECD2", None, ink=False, edge=1.1,
            details=['<circle cx="%s" cy="%s" r="3" fill="%s"/><circle cx="%s" cy="%s" r="1" fill="#FFFFFF"/>'
                     % (f(c), f(c), "#3A1E5C", f(c - 1), f(c - 1))])
    return fig


def ice_crystals():
    fig = new("ice_crystals", 64, 38, 513)
    p = fig.part("ice")
    p.glow(42.7, 36, 40, 16, FROST, 0.4)
    for x, h, w, tilt in ((14, 18, 6, -14), (27, 30, 7, -6), (42.7, 40, 8, 0), (58, 28, 7, 7), (71, 17, 6, 15)):
        pts = rot([(x - w, 48), (x - w * 0.6, 48 - h * 0.55), (x, 48 - h), (x + w * 0.6, 48 - h * 0.55), (x + w, 48)], x, 48, tilt)
        p.shape(pts, FROST, CRYSTAL_SHADE, kind="polygon", shift=(0.8, 1), light=[(rot([(x - w + 1, 47), (x, 48 - h + 2), (x, 47)], x, 48, tilt), "#FFFFFF")])
    p.shape(star(42.7, 6, 4.5, 1.6, 4, 0), "#FFFFFF", CRYSTAL, kind="polygon", shift=(0.3, 0.4), edge=0.8)
    return fig


def root_vines():
    fig = new("root_vines", 64, 44, 514)
    cx = 42.7
    back = fig.part("back")
    back.limb([(10, 34), (24, 20), (cx, 17), (61, 20), (76, 34)], [4, 4.6, 4.6, 4.6, 4], "#4E9E33", "#356E25", steps=8)
    front = fig.part("front")
    front.limb([(6, 36), (20, 50), (cx, 54), (65, 50), (80, 36)], [4.4, 5.6, 6, 5.6, 4.4], GREEN, GREEN_SHADE, steps=8,
               light=[(ellipse_points(30, 50, 9, 1.2, 8, 12), LEAF)])
    front.limb([(20, 50), (16, 42), (12, 38)], [3, 2.4, 1.6], GREEN, GREEN_SHADE, steps=4)
    front.limb([(64, 50), (70, 42), (74, 40)], [3, 2.4, 1.6], GREEN, GREEN_SHADE, steps=4)
    for lx, ly, turn in ((30, 53, 20), (56, 53, -25), (cx, 17, 0)):
        leaf = rot([(lx - 6, ly), (lx, ly - 3.4), (lx + 6, ly), (lx, ly + 3.4)], lx, ly, turn)
        front.shape(leaf, LEAF, LEAF_SHADE, shift=(0.4, 0.6), light=[(circle(lx - 1.5, ly - 1, 1.4, 6), LEAF_LIGHT)])
    for x, y in ((14, 33), (71, 33)):
        front.glow(x, y, 6, 6, SPARK, 0.6)
        front.shape(circle(x, y, 3, 8), SPARK, SPARK_SHADE, shift=(0.3, 0.4), edge=0.8)
    return fig


# --- Spieler-Projektile (32 x 18, nach rechts) ---

def projectile_beam():
    fig, p = proj("projectile_beam", 521)
    p.glow(29, CY, 23, 14, SPARK_LIGHT, 0.6)
    p.shape([(4, 12), (49, 3), (51, 15), (49, 27), (4, 18)], "#FFF4B8", "#F2D77A", kind="polygon", shift=(0, 1), opacity=0.85, edge=0.9)
    p.spot([(6, 14), (48, 9), (49, 15), (6, 16)], "#FFFFFF", 0.9)
    return fig


def projectile_bolt():
    fig, p = proj("projectile_bolt", 522)
    p.glow(CX + 4, CY, 22, 14, BLUE_LIGHT, 0.6)
    p.stroke([(4, CY), (14, CY - 3), (22, CY + 2)], [0.6, 2, 2.6], "#BFE3FF", opacity=0.8)
    p.shape(circle(CX + 6, CY, 10, 14), "#DDF2FF", BLUE_LIGHT, shift=(1.2, 1.4), gloss=[ellipse_points(CX + 3, CY - 4, 2.6, 1.6, 8, -30)])
    p.shape(bolt_small(CX + 6, CY), SPARK, SPARK_SHADE, kind="polygon", shift=(0.4, 0.5), edge=0.8)
    return fig


def bolt_small(cx, cy, s=0.55):
    pts = [(2, -14), (-7, 2), (-1, 2), (-4, 14), (7, -3), (1, -3), (4, -14)]
    return [(cx + x * s, cy + y * s) for x, y in pts]


def projectile_crystal():
    fig, p = proj("projectile_crystal", 523)
    p.glow(CX, CY, 26, 14, CRYSTAL, 0.5)
    pts = [(5, CY), (18, 5), (38, 6), (50, CY), (38, 24), (18, 25)]
    p.shape(pts, CRYSTAL, CRYSTAL_SHADE, kind="polygon", shift=(1, 1.2), light=[([(6, CY), (18, 6), (38, 7), (49, CY)], CRYSTAL_LIGHT)],
            details=[line(18, 5.5, 38, 24, CRYSTAL_SHADE, 0.8), line(5, CY, 50, CY, CRYSTAL_SHADE, 0.6)])
    return fig


def projectile_firefly():
    fig, p = proj("projectile_firefly", 524)
    p.glow(20, CY + 2, 18, 13, SPARK, 0.7)
    for i, (x, r) in enumerate(((4, 1.4), (9, 1.8))):
        p.spot(circle(x, CY + 3, r, 6), SPARK_LIGHT, 0.7)
    for turn in (-35, 35):
        p.shape(rot(ellipse_points(30, CY - 6, 7, 3.4, 10), 30, CY - 2, turn), "#E6F4FF", "#A9C9E0", shift=(0.3, 0.4), edge=0.8, opacity=0.9)
    p.shape(ellipse_points(22, CY + 2, 8, 6.5, 12), SPARK, SPARK_SHADE, shift=(0.6, 0.8), gloss=[ellipse_points(20, CY, 2, 1.2, 6)])
    p.shape(circle(34, CY + 1, 6, 12), DARK, DARK_SHADE, shift=(0.5, 0.6),
            details=['<circle cx="35.6" cy="%s" r="1.5" fill="#FFFFFF"/>' % f(CY), '<circle cx="38.4" cy="%s" r="1.3" fill="#FFFFFF"/>' % f(CY + 1.5)])
    return fig


def projectile_flame():
    fig, p = proj("projectile_flame", 525)
    p.glow(CX, CY, 26, 14, "#FFB347", 0.55)
    p.shape([(4, CY), (16, 5), (34, 3), (50, CY), (34, 27), (16, 25)], "#FF8C42", "#E0582A", shift=(1, 1.2),
            light=[(ellipse_points(30, CY - 1, 14, 7, 12), SPARK)])
    p.spot(ellipse_points(34, CY - 1, 7, 3.5, 10), SPARK_LIGHT)
    return fig


def projectile_heal():
    fig, p = proj("projectile_heal", 526)
    p.glow(CX + 3, CY, 22, 14, "#9BF08F", 0.6)
    for x, r in ((6, 1.6), (12, 2.2)):
        p.spot(circle(x, CY, r, 6), "#C4F5B4", 0.8)
    p.shape(circle(CX + 5, CY, 11, 14), "#7CE06A", GREEN_SHADE, shift=(1.2, 1.4))
    x, y = CX + 5, CY
    p.shape([(x - 2.6, y - 7), (x + 2.6, y - 7), (x + 2.6, y - 2.6), (x + 7, y - 2.6), (x + 7, y + 2.6), (x + 2.6, y + 2.6), (x + 2.6, y + 7),
             (x - 2.6, y + 7), (x - 2.6, y + 2.6), (x - 7, y + 2.6), (x - 7, y - 2.6), (x - 2.6, y - 2.6)], "#FFFFFF", WHITE_SHADE,
            kind="polygon", shift=(0.3, 0.4), ink=False, edge=0.9)
    return fig


def projectile_laser():
    fig, p = proj("projectile_laser", 527)
    p.glow(CX, CY, 28, 10, RED, 0.7)
    p.shape(rrect(4, CY - 4.5, 50, CY + 4.5, 4.5), RED, RED_SHADE, kind="polygon", shift=(0.4, 0.8), edge=0.8)
    p.spot(rrect(8, CY - 1.6, 47, CY + 1.2, 1.4, 2), "#FFD6CF")
    return fig


def projectile_needle():
    fig, p = proj("projectile_needle", 528)
    p.limb([(10, CY), (30, CY), (51, CY)], [3.6, 2.8, 0.8], METAL, METAL_SHADE, steps=3, light=[(ellipse_points(30, CY - 0.8, 16, 0.5, 6), METAL_LIGHT)])
    p.stroke([(14, CY + 1), (10, CY + 5), (4, CY + 6)], [1.4, 1.2, 0.8], RED)
    p.shape(circle(10, CY, 6.5, 12), PURPLE, PURPLE_SHADE, shift=(0.8, 1), gloss=[ellipse_points(8, CY - 2.6, 1.8, 1.1, 6, -30)])
    return fig


def projectile_pellet():
    fig, p = proj("projectile_pellet", 529)
    for x in (4, 8):
        p.raw(line(x, CY - 4 + (x - 4), x + 6, CY - 4 + (x - 4), "#C9F2A8", 1.4, 0.7))
    p.shape(rrect(12, CY - 7, 40, CY + 7, 3), BATTERY, BATTERY_SHADE, kind="polygon", shift=(0.8, 1.2),
            light=[(rrect(15, CY - 5.4, 34, CY - 3, 1, 2), BATTERY_LIGHT)])
    p.shape(rrect(38, CY - 6, 46, CY + 6, 2), BATTERY_TOP, BATTERY_TOP_SHADE, kind="polygon", shift=(0.4, 0.7))
    p.shape(rrect(45.5, CY - 2.6, 49.5, CY + 2.6, 1), METAL, METAL_SHADE, kind="polygon", shift=(0.2, 0.4), edge=0.8)
    return fig


def projectile_prism():
    fig, p = proj("projectile_prism", 530)
    p.glow(CX, CY, 26, 13, "#FFFFFF", 0.5)
    for dy, col in ((-3.6, RED), (0, SPARK), (3.6, BLUE_LIGHT)):
        p.raw(line(3, CY + dy * 1.4, 18, CY + dy * 0.6, col, 2.2, 0.85))
    p.shape([(14, CY), (30, 5), (48, CY), (30, 25)], "#F4F0FF", "#B8A8E6", kind="polygon", shift=(0.8, 1),
            light=[([(15, CY), (30, 6), (30, CY)], "#FFFFFF")], details=[line(14, CY, 48, CY, "#B8A8E6", 0.7)])
    return fig


def projectile_rocket():
    fig, p = proj("projectile_rocket", 531)
    p.glow(8, CY, 10, 9, "#FFB347", 0.7)
    p.shape([(2, CY), (9, CY - 5), (14, CY), (9, CY + 5)], SPARK, "#FF8C42", kind="polygon", shift=(0.3, 0.4), edge=0.8)
    for side in (-1, 1):
        p.shape([(14, CY + side * 5), (22, CY + side * 5), (16, CY + side * 11)], RED_SHADE, "#7E1F17", kind="polygon", shift=(0.3, 0.4), edge=0.8)
    p.shape([(13, CY - 6), (38, CY - 6), (50, CY), (38, CY + 6), (13, CY + 6)], RED, RED_SHADE, kind="polygon", shift=(0.6, 1),
            light=[([(15, CY - 4.6), (37, CY - 4.6), (42, CY - 2), (15, CY - 2)], RED_LIGHT)])
    p.raw(line(32, CY - 6, 32, CY + 6, WHITE, 2))
    return fig


def projectile_shard():
    fig, p = proj("projectile_shard", 532)
    p.glow(CX, CY, 18, 11, CRYSTAL, 0.5)
    pts = [(14, CY), (24, 8), (40, CY - 1), (24, 22)]
    p.shape(pts, CRYSTAL, CRYSTAL_SHADE, kind="polygon", shift=(0.8, 1), light=[([(15, CY), (24, 9), (24, CY)], CRYSTAL_LIGHT)])
    return fig


def projectile_soul():
    fig, p = proj("projectile_soul", 533)
    p.glow(CX + 4, CY, 22, 14, SOUL, 0.6)
    wisp = [(3, CY + 2), (12, CY - 4), (24, CY - 9), (36, CY - 10), (46, CY - 4), (47, CY + 4), (38, CY + 10), (26, CY + 9), (14, CY + 6)]
    p.shape(wisp, SOUL, "#3FA8E0", shift=(0.8, 1), light=[(ellipse_points(36, CY - 2, 8, 6, 10), SOUL_CORE)])
    p.spot(ellipse_points(36, CY - 1, 1.6, 2.4, 6), "#1F4A6B")
    p.spot(ellipse_points(42, CY - 1, 1.6, 2.4, 6), "#1F4A6B")
    return fig


def projectile_spark():
    fig, p = proj("projectile_spark", 534)
    p.glow(CX + 6, CY, 20, 14, SPARK, 0.75)
    p.stroke([(3, CY + 1), (14, CY), (26, CY)], [0.6, 2.6, 4.4], SPARK, opacity=0.75)
    p.shape(star(CX + 8, CY, 11, 4.6, 4, 0), SPARK, SPARK_SHADE, kind="polygon", shift=(0.6, 0.8), edge=0.9)
    p.shape(circle(CX + 8, CY, 4.4, 10), SPARK_LIGHT, SPARK, shift=(0.3, 0.4), ink=False, edge=0.7)
    return fig


# --- Gegnergeschosse und Effekte ---

def enemy_projectile():
    fig = new("enemy_projectile", 38, 38, 541)
    c = 38 / 0.75 / 2.0
    p = fig.part("orb")
    p.glow(c, c, 25, 25, ENEMY_ORB, 0.55)
    p.shape(circle(c, c, 14, 16), ENEMY_ORB, ENEMY_ORB_SHADE, shift=(1.8, 2.2), light=[(circle(c - 3, c - 3, 8, 12), ENEMY_ORB_LIGHT)],
            gloss=[ellipse_points(c - 5, c - 6, 3.4, 2, 8, -30)])
    p.raw('<circle cx="%s" cy="%s" r="9" fill="none" stroke="%s" stroke-width="1.2" opacity="0.7"/>' % (f(c), f(c), ENEMY_ORB_SHADE))
    return fig


def boss_orb():
    fig = new("boss_orb", 30, 30, 542)
    c = 30 / 0.75 / 2.0
    p = fig.part("orb")
    p.glow(c, c, 19, 19, "#FF8C42", 0.6)
    p.shape(circle(c, c, 11, 16), ORANGE, ORANGE_SHADE, shift=(1.4, 1.8), light=[(circle(c - 2.5, c - 2.5, 6, 10), ORANGE_LIGHT)],
            gloss=[ellipse_points(c - 4, c - 5, 2.6, 1.5, 8, -30)])
    return fig


def enemy_slash():
    fig = new("enemy_slash", 40, 28, 543)
    p = fig.part("slash")
    p.glow(28, 18.7, 23, 16, "#B7A0E6", 0.45)
    arc = [(10, 4), (30, 6), (44, 14), (50, 22), (44, 26), (34, 32), (18, 34), (30, 26), (36, 19), (30, 11)]
    p.shape(arc, "#F4ECFF", "#B7A0E6", shift=(0.8, 1.2), light=[([(14, 5), (30, 7.5), (42, 15), (32, 12)], "#FFFFFF")])
    return fig


def fireball():
    fig = new("fireball", 44, 28, 544)
    p = fig.part("ball")
    p.glow(38, 18.7, 21, 17, "#FFB347", 0.55)
    tail = [(4, 18.7), (14, 10), (28, 6), (44, 5), (54, 12), (56, 20), (50, 29), (36, 32), (22, 29), (12, 24)]
    p.shape(tail, "#FF8C42", "#E0582A", shift=(1.2, 1.6), light=[(blob(40, 17, 12, 9, fig.rng, 10, 0.04), SPARK)])
    p.spot(ellipse_points(43, 16, 6, 4.4, 10), SPARK_LIGHT)
    return fig


def spawn_marker():
    fig = new("spawn_marker", 48, 48, 545)
    p = fig.part("x")
    p.glow(32, 32, 28, 28, RED, 0.3)
    for a, b in (((12, 12), (52, 52)), ((52, 12), (12, 52))):
        p.limb([a, ((a[0] + b[0]) / 2.0, (a[1] + b[1]) / 2.0), b], [6, 8, 6], RED, RED_SHADE, steps=4,
               light=[(rot(ellipse_points(30, 30, 12, 1.2, 8), 30, 30, 45 if a[0] < b[0] else -45), RED_LIGHT)])
    return fig


def splat():
    """Dunkler Fleck am Boden (verblasst); ohne Kontur, damit er wie Schatten wirkt."""
    fig = Figure("splat", 56, 36, seed=546)
    p = fig.part("splat")
    p.spot(blob(28, 18, 20, 11, fig.rng, 16, 0.12), SPLAT, 0.95)
    p.spot(blob(26, 16, 12, 6, fig.rng, 12, 0.1), "#3A2A55", 0.8)
    for x, y, r in ((6, 10, 2.4), (50, 26, 2.8), (47, 8, 1.8), (9, 28, 1.6)):
        p.spot(circle(x, y, r, 8), SPLAT, 0.9)
    return fig


PICKUPS = [battery, crate, legendary_crate, spark]
WORLD = [crystal]
FX = [burn_flames, curse_mark, ice_crystals, root_vines, projectile_beam, projectile_bolt, projectile_crystal,
      projectile_firefly, projectile_flame, projectile_heal, projectile_laser, projectile_needle, projectile_pellet,
      projectile_prism, projectile_rocket, projectile_shard, projectile_soul, projectile_spark, enemy_projectile, boss_orb,
      enemy_slash, fireball, spawn_marker, splat]
