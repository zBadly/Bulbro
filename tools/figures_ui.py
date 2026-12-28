"""Interface-Grafiken für tools/make_figures.py (Phase 16, Stufe 4c Gruppe 5d).

Stat-Icons (art/ui/stats, 64 x 64), Erfolgs-Abzeichen (art/achievements, 64 x 64) und die UI-Symbole Uhr (32) und
Schloss (40) im Stil der Items: 80er-Raster bzw. Pixel / 0.8, scale 0.8, Tusche-Kontur, Schattensichel, Glanz.
Die Sortierpfeile (20 px) bleiben schlichte Dreiecke. Keine Animation, kein Bodenschatten.
"""
import math

from figure_kit import Figure, blob, ellipse_points, f
from figures_items import BATTERY, BATTERY_LIGHT, BATTERY_SHADE, bolt, heart_pts, ink_line, shield, shield_pts
from figures_weapons import (BLUE, BLUE_LIGHT, BLUE_SHADE, CRYSTAL, CRYSTAL_LIGHT, CRYSTAL_SHADE, DARK, DARK_LIGHT,
                             DARK_SHADE, GREEN, GREEN_SHADE, LEAF, LEAF_LIGHT, LEAF_SHADE, METAL, METAL_LIGHT,
                             METAL_SHADE, ORANGE, ORANGE_LIGHT, ORANGE_SHADE, PURPLE, PURPLE_LIGHT, PURPLE_SHADE, RED,
                             RED_LIGHT, RED_SHADE, SPARK, SPARK_LIGHT, SPARK_SHADE, WOOD, WOOD_LIGHT, WOOD_SHADE,
                             circle, line, rrect, sparkle, star)

SCALE = 0.8
BADGE = "#3B3452"
BADGE_SHADE = "#2A2440"
BADGE_LIGHT = "#544A72"
BULB = "#FFE066"
BULB_SHADE = "#F2B83A"
BULB_LIGHT = "#FFF4B8"
GHOST = "#6F55A6"
GHOST_SHADE = "#4A3878"


def new(name, px, seed):
    return Figure(name, px / SCALE, px / SCALE, seed=seed, scale=SCALE)


def plus(cx, cy, arm, half):
    return [(cx - half, cy - arm), (cx + half, cy - arm), (cx + half, cy - half), (cx + arm, cy - half), (cx + arm, cy + half),
            (cx + half, cy + half), (cx + half, cy + arm), (cx - half, cy + arm), (cx - half, cy + half), (cx - arm, cy + half),
            (cx - arm, cy - half), (cx - half, cy - half)]


def chevron(cx, cy, w, h, t):
    return [(cx - w * 0.5, cy - h), (cx - w * 0.5 + t, cy - h), (cx + w * 0.5, cy), (cx - w * 0.5 + t, cy + h), (cx - w * 0.5, cy + h),
            (cx + w * 0.5 - t, cy)]


def speed_lines(part, x0, ys, length, color):
    for i, y in enumerate(ys):
        part.raw(ink_line([(x0 + i * 3, y), (x0 + i * 3 + length, y)], 3, color, 2.4))


# --- Stat-Icons ---

def armor():
    fig = new("armor", 64, 401)
    p = fig.part("icon")
    shield(p, 40, 6, 56, 68, "#B9C0C8", "#848C96", "#E4E8EC", "#7A8497", "#4E5566")
    p.raw(line(40, 14, 40, 66, "#848C96", 1.4))
    p.spot(rrect(26, 20, 34, 23, 1.4, 2), "#FFFFFF", 0.8)
    return fig


def attack_speed():
    fig = new("attack_speed", 64, 402)
    p = fig.part("icon")
    for cx in (28, 48):
        p.shape(chevron(cx, 40, 24, 20, 9), SPARK, SPARK_SHADE, kind="polygon", shift=(1, 1.4),
                light=[([(cx - 12, 20), (cx - 5, 20), (cx + 6, 34), (cx, 34)], SPARK_LIGHT)])
    p.glow(70, 40, 6, 6, SPARK, 0.8)
    p.spot(circle(70, 40, 2.6, 8), ORANGE)
    return fig


def crit_chance():
    fig = new("crit_chance", 64, 403)
    p = fig.part("icon")
    ring = '<circle cx="40" cy="40" r="22" fill="none" stroke="%s" stroke-width="%s"/>'
    p.raw(ring % ("#1F1529", 9) + ring % (RED, 5))
    for x0, y0, x1, y1 in ((40, 6, 40, 22), (40, 58, 40, 74), (6, 40, 22, 40), (58, 40, 74, 40)):
        p.raw(ink_line([(x0, y0), (x1, y1)], 4, "#F4F1EA", 2.6))
    p.glow(40, 40, 9, 9, RED, 0.6)
    p.shape(circle(40, 40, 4.5, 10), RED, RED_SHADE, shift=(0.4, 0.6), edge=1)
    return fig


def damage_pct():
    fig = new("damage_pct", 64, 404)
    p = fig.part("icon")
    p.glow(40, 40, 30, 30, ORANGE, 0.4)
    p.shape(star(40, 40, 32, 13, 8, 0), ORANGE, ORANGE_SHADE, kind="polygon", shift=(1.4, 1.8),
            light=[(star(37, 37, 18, 8, 8, 0), ORANGE_LIGHT)])
    p.shape(circle(40, 40, 9, 14), SPARK, SPARK_SHADE, shift=(0.8, 1), ink=False, edge=1.1, gloss=[ellipse_points(37, 37, 2.4, 1.4, 6, -30)])
    return fig


def dodge():
    fig = new("dodge", 64, 405)
    p = fig.part("icon")
    speed_lines(p, 8, (44, 54), 12, "#F4F1EA")
    swoosh = [(28, 66), (44, 56), (56, 40), (64, 20), (72, 12), (70, 28), (62, 46), (48, 62), (34, 70)]
    p.shape(swoosh, "#8FDDFF", "#4FA8D8", shift=(1.2, 1.6), light=[([(44, 58), (58, 40), (66, 22), (70, 16), (62, 38), (48, 56)], "#D8F4FF")])
    return fig


def elemental_dmg():
    fig = new("elemental_dmg", 64, 406)
    p = fig.part("icon")
    bolt(p, 40, 40, 2.3, glow=SPARK)
    return fig


def engineering():
    fig = new("engineering", 64, 407)
    p = fig.part("icon")
    p.limb([(14, 66), (34, 46), (48, 32)], [11, 10, 10], METAL, METAL_SHADE, light=[(ellipse_points(28, 48, 12, 1.4, 6, -45), METAL_LIGHT)])
    head = [(44, 24), (50, 12), (62, 6), (60, 16), (66, 22), (74, 18), (70, 30), (58, 38), (46, 38)]
    p.shape(head, METAL, METAL_SHADE, shift=(1.2, 1.6), light=[([(48, 22), (54, 13), (60, 10), (56, 22)], METAL_LIGHT)])
    p.shape(circle(18, 62, 3, 8), DARK, None, ink=False, edge=0.8)
    return fig


def harvesting():
    fig = new("harvesting", 64, 408)
    p = fig.part("icon")
    p.shape(rrect(32, 6, 48, 14, 2), METAL, METAL_SHADE, kind="polygon", shift=(0.5, 0.8))
    p.shape(rrect(18, 12, 62, 72, 7), BATTERY, BATTERY_SHADE, kind="polygon", shift=(1.6, 2),
            light=[(rrect(22, 16, 27, 66, 2, 2), BATTERY_LIGHT)])
    bolt(p, 40, 42, 1.5)
    return fig


def hp_regen():
    fig = new("hp_regen", 64, 409)
    p = fig.part("icon")
    p.glow(40, 40, 30, 30, "#9BF08F", 0.35)
    p.shape(plus(40, 40, 30, 11), "#7CE06A", GREEN_SHADE, kind="polygon", shift=(1.6, 2),
            light=[([(30, 11), (36, 11), (36, 36), (30, 36)], "#C4F5B4")])
    return fig


def lifesteal():
    fig = new("lifesteal", 64, 410)
    p = fig.part("icon")
    drop = [(40, 6), (52, 26), (60, 44), (58, 60), (48, 72), (32, 72), (22, 60), (20, 44), (28, 26)]
    p.shape(drop, "#C0392B", "#7E1F17", shift=(1.8, 2.2), light=[(ellipse_points(34, 48, 8, 14, 10), "#E0584A")],
            gloss=[ellipse_points(31, 50, 2.6, 5, 8, 10)])
    return fig


def luck():
    fig = new("luck", 64, 411)
    p = fig.part("icon")
    p.limb([(40, 42), (46, 58), (54, 72)], [4, 3.6, 3], LEAF_SHADE, "#356E25", steps=4)
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        cx, cy = 40 + dx * 14, 36 + dy * 14
        leaf = blob(cx, cy, 14, 14, fig.rng, 12, 0.02, bumps=((math.degrees(math.atan2(-dy, -dx)), -0.45, 30),))
        p.shape(leaf, LEAF, LEAF_SHADE, shift=(1.2, 1.4), light=[(circle(cx - 4, cy - 4, 5, 8), LEAF_LIGHT)])
    p.spot(circle(40, 36, 3, 8), LEAF_SHADE)
    return fig


def max_hp():
    fig = new("max_hp", 64, 412)
    p = fig.part("icon")
    p.shape(heart_pts(40, 42, 2.9), RED, RED_SHADE, shift=(2, 2.4), light=[(heart_pts(36, 38, 1.9), RED_LIGHT)],
            gloss=[ellipse_points(24, 24, 5, 3, 8, -30)])
    return fig


def melee_dmg():
    fig = new("melee_dmg", 64, 413)
    p = fig.part("icon")
    blade = [(30, 44), (62, 12), (72, 8), (68, 18), (36, 50)]
    p.shape(blade, "#D8F4FF", "#8FC6E0", kind="polygon", shift=(1, 1.2), light=[([(31, 44), (62, 13), (70, 9), (34, 46)], "#FFFFFF")])
    p.limb([(20, 34), (28, 42), (38, 52)], [5, 5, 5], SPARK_SHADE, "#A87C00", steps=3)
    p.limb([(30, 48), (20, 58), (12, 66)], [6.4, 6, 6], WOOD, WOOD_SHADE, steps=3)
    p.shape(circle(11, 67, 4, 10), SPARK, SPARK_SHADE, shift=(0.4, 0.6), edge=0.9)
    return fig


def range_():
    fig = Figure("range", 64 / SCALE, 64 / SCALE, seed=414, scale=SCALE)
    p = fig.part("icon")
    for x in (28, 36, 44, 52):
        p.shape(rrect(x - 2.5, 37, x + 2.5, 43, 1.2), BLUE_LIGHT, BLUE, kind="polygon", shift=(0.3, 0.5), edge=0.9)
    for side in (-1, 1):
        tip = 40 + side * 34
        p.shape([(tip, 40), (tip - side * 16, 26), (tip - side * 16, 54)], BLUE, BLUE_SHADE, kind="polygon", shift=(1, 1.4),
                light=[([(tip - side * 3, 38), (tip - side * 14, 28), (tip - side * 14, 36)], BLUE_LIGHT)])
    return fig


def ranged_dmg():
    fig = new("ranged_dmg", 64, 415)
    p = fig.part("icon")
    for i, y in enumerate((52, 60, 68)):
        p.raw(ink_line([(8 + i * 4, y + 4), (26 + i * 4, y - 6)], 3.4, SPARK, 2.4))
    p.limb([(20, 60), (40, 40), (58, 22)], [3.6, 3.4, 3.2], WOOD, WOOD_SHADE, steps=3)
    p.shape([(54, 18), (72, 8), (62, 26)], ORANGE, ORANGE_SHADE, kind="polygon", shift=(0.6, 0.9), light=[([(57, 18), (68, 11), (62, 20)], ORANGE_LIGHT)])
    p.shape([(24, 56), (14, 52), (18, 60)], RED, RED_SHADE, kind="polygon", shift=(0.4, 0.6), edge=0.9)
    p.shape([(24, 56), (28, 66), (20, 62)], RED, RED_SHADE, kind="polygon", shift=(0.4, 0.6), edge=0.9)
    return fig


def speed():
    fig = new("speed", 64, 416)
    p = fig.part("icon")
    speed_lines(p, 6, (28, 40, 52), 16, LEAF)
    p.shape(circle(50, 40, 22, 18), "#7CE06A", GREEN_SHADE, shift=(1.8, 2.2), light=[(circle(46, 35, 14, 12), "#C4F5B4")])
    p.shape(chevron(52, 40, 16, 13, 6), "#FFFFFF", "#D6E8D0", kind="polygon", shift=(0.5, 0.7), edge=1)
    return fig


range_.__name__ = "range"

# --- Erfolgs-Abzeichen ---


def badge(name, seed):
    fig = new(name, 64, seed)
    plate = fig.part("plate")
    plate.shape(circle(40, 40, 34, 24), BADGE, BADGE_SHADE, shift=(2, 2.4), light=[(circle(36, 35, 26, 18), BADGE_LIGHT)],
                details=['<circle cx="40" cy="40" r="29" fill="none" stroke="%s" stroke-width="1.4" opacity="0.8"/>' % BADGE_SHADE])
    plate.spot(ellipse_points(26, 18, 7, 3.5, 10, -30), "#FFFFFF", 0.18)
    return fig, fig.part("motif")


def bosses():
    fig, p = badge("bosses", 421)
    p.shape(blob(40, 48, 15, 14, fig.rng, 14, 0.03), GHOST, GHOST_SHADE, shift=(1.2, 1.6), light=[(circle(36, 44, 7, 8), "#8C72C4")])
    p.stroke([(30, 44), (38, 48)], [1.4, 2.6], "#F4ECD2")
    p.stroke([(42, 48), (50, 44)], [2.6, 1.4], "#F4ECD2")
    p.shape([(26, 34), (27, 18), (33, 26), (40, 14), (47, 26), (53, 18), (54, 34)], SPARK, SPARK_SHADE, kind="polygon", shift=(0.8, 1.1),
            light=[([(28, 32), (28, 21), (33, 28), (38, 20), (38, 32)], SPARK_LIGHT)], details=['<circle cx="40" cy="29" r="2.2" fill="%s"/>' % RED])
    return fig


def characters():
    fig, p = badge("characters", 422)
    for cx, color, shade, light in ((31, "#BFEFFF", "#7FC8E8", "#E6FAFF"), (49, BULB, BULB_SHADE, BULB_LIGHT)):
        p.shape(rrect(cx - 5, 46, cx + 5, 56, 2), METAL, METAL_SHADE, kind="polygon", shift=(0.4, 0.7),
                details=[line(cx - 5, 50, cx + 5, 49, METAL_SHADE, 1.2)])
        p.shape(circle(cx, 36, 11, 14), color, shade, shift=(1, 1.4), light=[(circle(cx - 2.5, 33, 6, 8), light)])
        for ex in (cx - 3.5, cx + 3.5):
            p.spot(ellipse_points(ex, 36, 1.4, 2, 6), DARK)
    return fig


def combat():
    fig, p = badge("combat", 423)
    bolt(p, 40, 40, 1.8, glow=SPARK)
    return fig


def endless():
    fig, p = badge("endless", 424)
    d = "M40,40 C34,30 20,28 18,40 C20,52 34,50 40,40 C46,30 60,28 62,40 C60,52 46,50 40,40 Z"
    p.raw('<path d="%s" stroke="#1F1529" stroke-width="10" fill="none" stroke-linejoin="round"/>' % d)
    p.raw('<path d="%s" stroke="%s" stroke-width="6" fill="none" stroke-linejoin="round"/>' % (d, CRYSTAL))
    p.raw('<path d="M22,37 C25,32 30,32 34,35" stroke="%s" stroke-width="1.8" fill="none" stroke-linecap="round"/>' % CRYSTAL_LIGHT)
    return fig


def enemies():
    fig, p = badge("enemies", 425)
    ghost = [(40, 16), (52, 22), (58, 36), (58, 60), (52, 55), (46, 61), (40, 55), (34, 61), (28, 55), (22, 60), (22, 36), (28, 22)]
    p.shape(ghost, GHOST, GHOST_SHADE, shift=(1.4, 1.8), light=[(ellipse_points(34, 30, 8, 6, 10), "#8C72C4")])
    for x in (33, 47):
        p.spot(ellipse_points(x, 36, 4, 5, 10), "#F4ECD2")
        p.spot(circle(x + 1, 37, 2, 8), DARK)
    return fig


def gear():
    fig, p = badge("gear", 426)
    p.limb([(30, 32), (42, 48), (54, 64)], [6, 6, 6], WOOD, WOOD_SHADE, light=[(ellipse_points(42, 46, 8, 1, 6, 53), WOOD_LIGHT)], steps=3)
    p.shape([(16, 30), (34, 16), (44, 28), (26, 42)], METAL, METAL_SHADE, kind="polygon", shift=(1, 1.4),
            light=[([(18, 30), (33, 18), (36, 21), (21, 33)], METAL_LIGHT)])
    return fig


def pets():
    fig, p = badge("pets", 427)
    p.shape(blob(40, 48, 12, 10, fig.rng, 12, 0.03), ORANGE, ORANGE_SHADE, shift=(1, 1.4), light=[(circle(37, 45, 5, 8), ORANGE_LIGHT)])
    for cx, cy in ((25, 36), (34, 26), (46, 26), (55, 36)):
        p.shape(ellipse_points(cx, cy, 5, 6, 10), ORANGE, ORANGE_SHADE, shift=(0.6, 0.9))
    return fig


def progress():
    fig, p = badge("progress", 428)
    p.glow(40, 32, 22, 20, BULB, 0.45)
    p.shape(rrect(33, 46, 47, 60, 2.5), METAL, METAL_SHADE, kind="polygon", shift=(0.5, 0.8),
            details=[line(33, 51, 47, 50, METAL_SHADE, 1.4), line(33, 55, 47, 54, METAL_SHADE, 1.4)])
    p.shape(circle(40, 32, 15, 16), BULB, BULB_SHADE, shift=(1.4, 1.8), light=[(circle(36, 28, 8, 10), BULB_LIGHT)],
            gloss=[ellipse_points(33, 25, 2.4, 3.6, 8, 25)])
    return fig


def towers():
    fig, p = badge("towers", 429)
    p.shape([(28, 26), (52, 26), (54, 62), (26, 62)], METAL, METAL_SHADE, kind="polygon", shift=(1.2, 1.6),
            light=[([(30, 27), (35, 27), (34, 60), (28, 60)], METAL_LIGHT)])
    p.shape([(24, 16), (30, 16), (30, 20), (37, 20), (37, 16), (43, 16), (43, 20), (50, 20), (50, 16), (56, 16), (56, 28), (24, 28)],
            METAL, METAL_SHADE, kind="polygon", shift=(0.8, 1.2))
    p.glow(40, 40, 8, 8, SPARK, 0.8)
    p.shape(circle(40, 40, 4.5, 10), SPARK, SPARK_SHADE, shift=(0.4, 0.6), edge=1)
    p.shape(rrect(34, 50, 46, 62, 4), DARK, DARK_SHADE, kind="polygon", shift=(0.4, 0.6), ink=False, edge=1)
    return fig


def uniques():
    fig, p = badge("uniques", 430)
    gem = [(26, 28), (34, 18), (46, 18), (54, 28), (40, 62)]
    p.shape(gem, "#FFB347", "#D9831C", kind="polygon", shift=(1, 1.4),
            light=[([(27, 28), (34, 19), (40, 19), (40, 61)], "#FFD699")],
            details=[line(26, 28, 54, 28, "#D9831C", 1.2), line(34, 18, 38, 28, "#D9831C", 1), line(46, 18, 42, 28, "#D9831C", 1)])
    sparkle(p, 56, 18, 3.4, "#FFFFFF", SPARK, "#FFFFFF")
    return fig


def victories():
    fig, p = badge("victories", 431)
    for side in (-1, 1):
        p.raw('<path d="M%s,24 C%s,24 %s,38 %s,40" stroke="#1F1529" stroke-width="6" fill="none"/>' % (40 + side * 12, 40 + side * 22, 40 + side * 20, 40 + side * 11)
              + '<path d="M%s,24 C%s,24 %s,38 %s,40" stroke="%s" stroke-width="3" fill="none"/>' % (40 + side * 12, 40 + side * 22, 40 + side * 20, 40 + side * 11, SPARK_SHADE))
    p.shape(rrect(30, 54, 50, 62, 2), DARK_LIGHT, DARK, kind="polygon", shift=(0.6, 0.9))
    p.shape(rrect(37, 44, 43, 55, 1.5), SPARK_SHADE, "#A87C00", kind="polygon", shift=(0.4, 0.6))
    p.shape([(27, 18), (53, 18), (51, 32), (44, 44), (36, 44), (29, 32)], SPARK, SPARK_SHADE, shift=(1.4, 1.8),
            light=[([(30, 20), (38, 20), (38, 40), (32, 32)], SPARK_LIGHT)])
    return fig


# --- UI-Symbole ---

def clock():
    fig = new("clock", 32, 441)
    p = fig.part("icon")
    p.shape(circle(20, 20, 15.5, 18), "#F4F1EA", "#C9C2B4", shift=(1, 1.3),
            details=[line(20, 7, 20, 9.5, DARK, 1.4), line(20, 30.5, 20, 33, DARK, 1.4), line(7, 20, 9.5, 20, DARK, 1.4), line(30.5, 20, 33, 20, DARK, 1.4),
                     line(20, 20, 20, 11.5, DARK, 2.2), line(20, 20, 26, 23, DARK, 2.2), '<circle cx="20" cy="20" r="1.8" fill="%s"/>' % RED])
    return fig


def lock():
    fig = new("lock", 40, 442)
    p = fig.part("icon")
    p.raw('<path d="M15,25 V16 C15,6 35,6 35,16 V25" stroke="#1F1529" stroke-width="9" fill="none"/>'
          '<path d="M15,25 V16 C15,6 35,6 35,16 V25" stroke="%s" stroke-width="4.6" fill="none"/>' % METAL)
    p.raw('<path d="M17,23 V16 C17,10 22,8 25,8" stroke="%s" stroke-width="1.6" fill="none" stroke-linecap="round"/>' % METAL_LIGHT)
    p.shape(rrect(8, 22, 42, 45, 4), METAL, METAL_SHADE, kind="polygon", shift=(1.4, 1.8),
            light=[(rrect(11, 24, 30, 27, 1.2, 2), METAL_LIGHT)],
            details=['<circle cx="25" cy="31.5" r="3.4" fill="%s"/><path d="M23.2,32 L26.8,32 L27.6,39.5 L22.4,39.5 Z" fill="%s"/>' % (DARK, DARK)])
    return fig


STATS = [armor, attack_speed, crit_chance, damage_pct, dodge, elemental_dmg, engineering, harvesting, hp_regen, lifesteal,
         luck, max_hp, melee_dmg, range_, ranged_dmg, speed]
BADGES = [bosses, characters, combat, endless, enemies, gear, pets, progress, towers, uniques, victories]
SYMBOLS = [clock, lock]
