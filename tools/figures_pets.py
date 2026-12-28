"""Begleiter und Bauten für tools/make_figures.py (Phase 16, Stufe 4c Gruppe 5c).

Begleiter (art/pets) und Türme/Bauten (art/world) stehen im Spiel auf dem Boden: Bodenschatten, Füße am unteren
Rand, Texturgröße wie bisher (Sprite-Offset, Mündung und Wirkradien hängen an der Höhe). Gezeichnet in
Koordinaten = Pixel / 0.75 und mit scale 0.75 ausgegeben, damit die Kontur so kräftig ist wie bei den Waffen.
Gesichter blinzeln, Flügel, Flammen, Rotoren und Ranken haben ein Wackelbild (FigureAnimator in pet.gd und
structure.gd). Kein Randlicht: alles gehört zum Spieler.
"""
import math

from figure_kit import INK, Figure, blob, ellipse_points, f
from figures_characters import eyes, smile
from figures_items import flame as flame_shape, socket
from figures_weapons import (BLUE_LIGHT, COPPER, COPPER_SHADE, CRYSTAL, CRYSTAL_LIGHT, CRYSTAL_SHADE, DARK, DARK_LIGHT,
                             DARK_SHADE, GREEN, GREEN_SHADE, LEAF, LEAF_LIGHT, LEAF_SHADE, METAL, METAL_LIGHT,
                             METAL_SHADE, ORANGE, ORANGE_SHADE, RED, RED_LIGHT, RED_SHADE, SPARK, SPARK_LIGHT,
                             SPARK_SHADE, WHITE, WHITE_SHADE, circle, line, rrect, sparkle, star)

SCALE = 0.75
CHEEK = "#FF8E6E"
BULB = "#FFE066"
BULB_SHADE = "#F2B83A"
BULB_LIGHT = "#FFF4B8"
BULB_LID = "#FFE27A"
BIRD = "#FFC23D"
BIRD_SHADE = "#E0951C"
BIRD_LIGHT = "#FFE38A"
SPINE = "#7A5030"
SPINE_SHADE = "#4E321E"
FUR = "#E3B884"
FUR_SHADE = "#B88A55"
FUR_LIGHT = "#F5D7A8"
BEETLE = "#4B3A78"
BEETLE_SHADE = "#2E2350"
BEETLE_LIGHT = "#6E5AA6"
GLOW_GREEN = "#D8F25A"
GLOW_GREEN_SHADE = "#A8C42A"
TURTLE = "#7CC46A"
TURTLE_SHADE = "#4E9442"
SHADE_CLOTH = "#F4E6C8"
SHADE_CLOTH_SHADE = "#CDB98E"
STONE = "#6E7385"
STONE_SHADE = "#4A4E5E"
STONE_LIGHT = "#959BB0"


def new(name, width_px, height_px, seed):
    """Figur in Pixelgröße des Spiels; Koordinaten sind Pixel / SCALE."""
    return Figure(name, width_px / SCALE, height_px / SCALE, seed=seed, scale=SCALE)


def cheeks(part, cx, cy, gap, rx=3.2, ry=2):
    for side in (-1, 1):
        part.spot(ellipse_points(cx + side * gap, cy, rx, ry, 8), CHEEK, 0.6)


# --- Begleiter ---

def funkenspatz():
    fig = new("funkenspatz", 52, 48, 301)
    fig.ground_shadow(34, 60, 20, 4)
    body = fig.part("body")
    body.limb([(17, 36), (9, 31), (5, 26)], [7, 6, 3], BIRD_SHADE, "#B8740F", steps=4)
    body.limb([(17, 40), (8, 39), (4, 35)], [6, 5, 2.4], BIRD_SHADE, "#B8740F", steps=4)
    for x in (30, 39):
        body.stroke([(x, 54), (x - 1, 60), (x - 4, 61.5)], [1.8, 1.6, 1.2], ORANGE_SHADE)
        body.stroke([(x - 1, 60), (x + 2.5, 61.5)], [1.4, 1.2], ORANGE_SHADE)
    body.shape([(31, 20), (32, 13), (35, 17), (38, 11), (40, 17), (43, 13), (44, 20)], SPARK, SPARK_SHADE, kind="polygon", shift=(0.5, 0.8),
               details=['<circle cx="38" cy="17.5" r="1.2" fill="%s"/>' % RED])
    body.shape(blob(35, 38, 21, 18, fig.rng, 16, 0.02), BIRD, BIRD_SHADE, shift=(2, 2.4),
               light=[(ellipse_points(30, 31, 11, 7, 10, -15), BIRD_LIGHT)],
               details=['<ellipse cx="38" cy="46" rx="11" ry="7" fill="#FFF0C2"/>'])
    body.shape([(53, 34), (64, 37.5), (53, 41)], ORANGE, ORANGE_SHADE, kind="polygon", shift=(0.6, 0.9))
    # Zorro-Maske mit Augen (weiße Augen mit Pupille, blinzeln)
    body.shape([(27, 30), (36, 28), (45, 28), (54, 30), (53, 37), (45, 38), (36, 37), (28, 37)], DARK, DARK_SHADE, shift=(0.6, 0.9))
    body.stroke([(27, 33), (21, 31), (18, 34)], [2.4, 1.8, 1.2], DARK)
    for x in (38, 48):
        body.eye(x, 33, 3.4, 3.6, iris=None, sclera="#FFFFFF", lid_color=DARK, look=(0.5, 0.1), edge=0.8)
    cheeks(body, 43, 41.5, 8, 2.6, 1.6)
    wing = fig.part("wing")
    wing.shape([(16, 42), (24, 39), (32, 42), (31, 49), (24, 54), (16, 51)], BIRD_SHADE, "#B8740F", shift=(0.8, 1.2),
               light=[(ellipse_points(22, 43, 5, 2.2, 8, -15), BIRD)],
               details=[line(19, 50, 28, 46, "#B8740F", 1.1), line(19, 53, 26, 50, "#B8740F", 1.1)])
    return fig


def igel():
    fig = new("igel", 52, 48, 302)
    fig.ground_shadow(34, 60, 24, 4)
    spikes = fig.part("spikes")
    pts = []
    for i in range(23):
        t = i / 22.0
        a = math.radians(170 + t * 210)
        r = 27 if i % 2 == 0 else 20
        pts.append((32 + r * math.cos(a) * 1.0, 40 + r * math.sin(a) * 0.85))
    spikes.shape(pts, SPINE, SPINE_SHADE, kind="polygon", shift=(1.4, 1.8),
                 light=[(ellipse_points(24, 24, 10, 4, 10, -20), "#9C6E48")])
    body = fig.part("body")
    for x in (24, 42):
        body.shape(rrect(x - 4, 52, x + 4, 60, 3), FUR_SHADE, "#8E6638", kind="polygon", shift=(0.4, 0.7))
    body.shape(blob(36, 43, 21, 15, fig.rng, 14, 0.02), FUR, FUR_SHADE, shift=(1.6, 2),
               light=[(ellipse_points(40, 36, 10, 5, 10), FUR_LIGHT)])
    body.shape([(52, 38), (62, 42), (60, 46), (52, 47)], FUR, FUR_SHADE, shift=(0.6, 0.9))
    body.shape(circle(62, 43, 2.6, 8), DARK, DARK_SHADE, shift=(0.3, 0.4), edge=0.8, gloss=[ellipse_points(61.3, 42.2, 0.8, 0.5, 6)])
    # Batteriegürtel
    body.shape(rrect(18, 46, 52, 54, 2.5), "#6CCB4A", "#4E9E33", kind="polygon", shift=(0.6, 1),
               details=['<rect x="40" y="46" width="8" height="8" fill="#E8E04A"/>',
                        '<path d="M28,50 H34 M31,47 V53" stroke="#FFFFFF" stroke-width="1.6" stroke-linecap="round"/>'])
    eyes(fig, body, 47, 38, 5, 2.6, 3.6, FUR)
    cheeks(body, 47, 43.5, 7, 2.2, 1.4)
    return fig


def leuchtkaefer():
    fig = new("leuchtkaefer", 52, 48, 303)
    fig.ground_shadow(35, 61, 16, 3.2, 0.28)
    wings = fig.part("wings")
    for side in (-1, 1):
        wings.shape(ellipse_points(35 + side * 16, 20, 14, 7, 14, side * -25), "#E6F4FF", "#A9C9E0", shift=(0.6, 0.9), opacity=0.92,
                    details=[line(35 + side * 6, 23, 35 + side * 26, 16, "#A9C9E0", 1)])
    body = fig.part("body")
    body.glow(35, 45, 20, 18, GLOW_GREEN, 0.6)
    body.shape(blob(35, 45, 12, 12, fig.rng, 12, 0.02), GLOW_GREEN, GLOW_GREEN_SHADE, shift=(1.2, 1.6),
               light=[(ellipse_points(32, 41, 5, 4, 8), "#F4FFC2")],
               details=[line(25, 47, 45, 47, GLOW_GREEN_SHADE, 1.1), line(26, 52, 44, 52, GLOW_GREEN_SHADE, 1.1)])
    for side in (-1, 1):
        body.stroke([(35 + side * 4, 16), (35 + side * 8, 7), (35 + side * 12, 4)], [1.2, 1.1, 0.9])
        body.glow(35 + side * 12, 4, 4, 4, SPARK, 0.8)
        body.spot(circle(35 + side * 12, 4, 1.8, 8), SPARK)
    body.shape(blob(35, 27, 12, 11, fig.rng, 12, 0.02), BEETLE, BEETLE_SHADE, shift=(1.2, 1.4),
               light=[(ellipse_points(31, 22, 5, 3, 8, -20), BEETLE_LIGHT)])
    eyes(fig, body, 35, 27, 5, 3.4, 4.2, BEETLE)
    body.raw('<circle cx="%s" cy="27" r="3.2" fill="none" stroke="#FFFFFF" stroke-width="0.9" opacity="0.6"/>' % f(30))
    body.raw('<circle cx="%s" cy="27" r="3.2" fill="none" stroke="#FFFFFF" stroke-width="0.9" opacity="0.6"/>' % f(40))
    return fig


def mini_birne():
    fig = new("mini_birne", 38, 50, 304)
    cx = 38 / SCALE / 2.0
    fig.ground_shadow(cx, 64, 11, 2.6, 0.3)
    glass = fig.part("glass")
    glass.glow(cx, 22, 24, 22, BULB, 0.35)
    bulb = [(cx, 3), (cx + 12, 6), (cx + 19, 15), (cx + 19, 27), (cx + 13, 37), (cx + 9, 44), (cx - 9, 44), (cx - 13, 37),
            (cx - 19, 27), (cx - 19, 15), (cx - 12, 6)]
    glass.shape(bulb, BULB, BULB_SHADE, shift=(2.4, 2.6), light=[(ellipse_points(cx - 3, 19, 12, 11, 12), BULB_LIGHT)],
                gloss=[ellipse_points(cx - 10, 13, 3, 4.6, 8, 25)])
    eyes(fig, glass, cx, 22, 6, 3.6, 5, BULB_LID)
    cheeks(glass, cx, 29, 10, 2.6, 1.6)
    smile(glass, cx, 30, 3.2, 1.3)
    tip = fig.part("base")
    socket(tip, cx, 43, 58, 9)
    tip.shape([(cx - 4, 57), (cx + 4, 57), (cx + 3, 61), (cx, 63), (cx - 3, 61)], "#5A5F66", "#3E4248", kind="polygon", shift=(0.4, 0.6))
    return fig


def schildkroete():
    fig = new("schildkroete", 60, 48, 305)
    fig.ground_shadow(38, 60, 30, 4)
    head = fig.part("head")
    head.limb([(56, 46), (63, 42), (68, 38)], [8, 8, 7], TURTLE, TURTLE_SHADE, steps=4)
    head.shape(blob(68, 36, 8, 7.5, fig.rng, 12, 0.02), TURTLE, TURTLE_SHADE, shift=(1, 1.2),
               light=[(ellipse_points(66, 33, 3.5, 2.4, 8), "#A8E096")])
    eyes(fig, head, 69, 34.5, 3.4, 2.2, 3, TURTLE)
    head.stroke([(66, 40), (69, 41), (73, 39.5)], [0.4, 1, 0.4])
    body = fig.part("body")
    for x in (20, 30, 46, 56):
        body.shape(rrect(x - 4, 48, x + 4, 59, 3), TURTLE, TURTLE_SHADE, kind="polygon", shift=(0.4, 0.8))
    body.limb([(12, 50), (6, 52), (3, 50)], [4, 3, 1.6], TURTLE, TURTLE_SHADE, steps=4)
    # Panzer: Lampenschirm mit rotem Band und Fransen
    tassels = ''.join('<path d="M%s,51 V56" stroke="%s" stroke-width="2.2" stroke-linecap="round"/>' % (f(x), RED) for x in range(14, 64, 6))
    body.raw(tassels.replace(RED, INK).replace('stroke-width="2.2"', 'stroke-width="4"'))
    body.raw(tassels)
    body.shape([(24, 14), (52, 14), (63, 51), (13, 51)], SHADE_CLOTH, SHADE_CLOTH_SHADE, kind="polygon", shift=(2, 1.6),
               light=[([(25, 16), (32, 16), (25, 49), (16, 49)], "#FFF7E4")],
               details=['<path d="M17,38 L59,38 L60.5,43 L15.5,43 Z" fill="%s"/>' % RED,
                        line(30, 15, 27, 50, SHADE_CLOTH_SHADE, 0.9), line(46, 15, 49, 50, SHADE_CLOTH_SHADE, 0.9)])
    body.shape(rrect(30, 8, 46, 15, 2.5), METAL, METAL_SHADE, kind="polygon", shift=(0.5, 0.8))
    body.shape(circle(38, 6, 3, 8), METAL_LIGHT, METAL, shift=(0.4, 0.5), edge=0.9)
    return fig


# --- Bauten ---

TOWER_W, TOWER_H = 48, 64


def pedestal(fig, cx=32, top=46):
    """Turmschaft aus Stein mit Metallplattform, Fuß unten bei y 82."""
    base = fig.part("base")
    base.shape(rrect(cx - 20, 74, cx + 20, 83, 3), STONE, STONE_SHADE, kind="polygon", shift=(1, 1.6),
               light=[(rrect(cx - 17, 75, cx + 6, 77, 1, 2), STONE_LIGHT)])
    shaft = [(cx - 10, top + 4), (cx + 10, top + 4), (cx + 13, 75), (cx - 13, 75)]
    bricks = [line(cx - 16, y, cx + 16, y, STONE_SHADE, 1.2) for y in (top + 12, top + 20)]
    bricks += [line(x, top + 4, x, top + 12, STONE_SHADE, 1.2) for x in (cx - 2, cx + 6)]
    bricks += [line(x, top + 12, x, top + 20, STONE_SHADE, 1.2) for x in (cx - 6, cx + 3)]
    bricks += [line(x, top + 20, x, 75, STONE_SHADE, 1.2) for x in (cx - 1, cx + 7)]
    base.shape(shaft, STONE, STONE_SHADE, kind="polygon", shift=(1.4, 1.6), details=bricks,
               light=[([(cx - 9, top + 5), (cx - 5, top + 5), (cx - 7, 74), (cx - 11.5, 74)], STONE_LIGHT)])
    base.shape(rrect(cx - 16, top - 2, cx + 16, top + 6, 2), DARK_LIGHT, DARK, kind="polygon", shift=(0.8, 1.2),
               details=[line(x, top - 2, x, top + 6, DARK, 1.2) for x in (cx - 8, cx, cx + 8)])
    return base


def tower(name, seed):
    fig = new(name, TOWER_W, TOWER_H, seed)
    fig.ground_shadow(32, 82, 22, 4)
    pedestal(fig)
    return fig


def lampenturm():
    fig = tower("lampenturm", 311)
    glow = fig.part("glow")
    glow.glow(32, 24, 22, 21, BULB, 0.45)
    head = fig.part("head")
    head.shape(rrect(24, 38, 40, 46, 2), METAL, METAL_SHADE, kind="polygon", shift=(0.5, 0.8),
               details=[line(24, 41, 40, 40, METAL_SHADE, 1.4)])
    head.shape(blob(32, 24, 17, 16, fig.rng, 14, 0.015), BULB, BULB_SHADE, shift=(2, 2.4),
               light=[(ellipse_points(28, 19, 10, 8, 10), BULB_LIGHT)], gloss=[ellipse_points(22, 15, 2.6, 4, 8, 25)])
    eyes(fig, head, 32, 23, 6, 3.4, 4.8, BULB_LID)
    cheeks(head, 32, 30, 10, 2.6, 1.6)
    smile(head, 32, 31, 2.6, 1.2)
    return fig


def flammenturm():
    fig = tower("flammenturm", 312)
    bowl = fig.part("bowl")
    bowl.shape([(14, 36), (50, 36), (44, 46), (20, 46)], METAL, METAL_SHADE, kind="polygon", shift=(1, 1.4),
               light=[([(16, 37), (30, 37), (28, 40), (18, 40)], METAL_LIGHT)])
    bowl.shape(rrect(12, 33, 52, 38, 2), DARK_LIGHT, DARK, kind="polygon", shift=(0.5, 0.8))
    flame_shape(fig.part("flame"), 32, 22, 1.1)
    return fig


def frostturm():
    fig = tower("frostturm", 313)
    gem = fig.part("gem")
    gem.glow(32, 24, 22, 22, CRYSTAL, 0.5)
    pts = [(32, 3), (44, 15), (41, 36), (32, 44), (23, 36), (20, 15)]
    gem.shape(pts, CRYSTAL, CRYSTAL_SHADE, kind="polygon", shift=(1.2, 1.4),
              light=[([(32, 4), (32, 43), (23.5, 35), (21, 15)], CRYSTAL_LIGHT)], details=[line(20, 15, 44, 15, CRYSTAL_SHADE, 0.9)])
    eyes(fig, gem, 32, 25, 5, 2.6, 3.6, CRYSTAL)
    sparkles = fig.part("sparkles")
    sparkle(sparkles, 11, 14, 3.4, "#FFFFFF", CRYSTAL, CRYSTAL)
    sparkle(sparkles, 53, 26, 3, "#FFFFFF", CRYSTAL, CRYSTAL)
    sparkle(sparkles, 50, 6, 2.4, "#FFFFFF", CRYSTAL, CRYSTAL)
    return fig


def heilturm():
    fig = tower("heilturm", 314)
    box = fig.part("box")
    box.glow(32, 24, 26, 24, "#9BF08F", 0.4)
    box.shape(rrect(14, 6, 50, 44, 7), GREEN, GREEN_SHADE, kind="polygon", shift=(1.6, 2),
              light=[(rrect(18, 9, 40, 13, 1.6, 2), "#9BF08F")])
    eyes(fig, box, 32, 34, 6, 2.8, 3.8, GREEN)
    cross = fig.part("cross")
    cross.shape([(28, 11), (36, 11), (36, 17), (42, 17), (42, 25), (36, 25), (36, 31), (28, 31), (28, 25), (22, 25), (22, 17), (28, 17)],
                WHITE, WHITE_SHADE, kind="polygon", shift=(0.6, 0.9), edge=1)
    return fig


def drohne():
    fig = new("drohne", 52, 44, 315)
    fig.ground_shadow(34.7, 56, 14, 2.6, 0.25)
    frame = fig.part("frame")
    frame.raw(line(8, 14, 61, 14, INK, 5) + line(8, 14, 61, 14, METAL, 2.6))
    frame.shape(rrect(20, 12, 49, 24, 5), DARK_LIGHT, DARK, kind="polygon", shift=(1, 1.4),
                light=[(rrect(23, 13.5, 38, 16, 1, 2), "#7A7486")])
    frame.limb([(34.7, 12), (34.7, 6)], [1.6, 1.4], METAL, None, steps=2, edge=0.8)
    frame.glow(34.7, 4.5, 5, 5, RED, 0.8)
    frame.shape(circle(34.7, 4.5, 2.2, 8), RED, RED_SHADE, shift=(0.3, 0.4), edge=0.8)
    face = fig.part("face")
    face.shape(circle(34.7, 35, 13, 16), BULB, BULB_SHADE, shift=(1.6, 2), light=[(circle(31.5, 31, 8, 12), BULB_LIGHT)])
    eyes(fig, face, 34.7, 34, 5, 2.8, 3.8, BULB_LID)
    smile(face, 34.7, 40, 2.4, 1.1)
    rotor = fig.part("rotor")
    for x in (8, 61):
        rotor.shape(ellipse_points(x, 11, 8, 2.4, 12), DARK_LIGHT, DARK, shift=(0.3, 0.5), edge=0.9)
        rotor.shape(circle(x, 13, 2, 8), METAL, METAL_SHADE, shift=(0.2, 0.3), edge=0.8)
    return fig


def lichtranke():
    fig = new("lichtranke", 64, 60, 316)
    fig.ground_shadow(42.7, 74, 32, 4.5)
    ground = fig.part("ground")
    ground.shape([(10, 76), (18, 66), (34, 62), (52, 62), (68, 66), (76, 76)], "#4E9E33", "#356E25", shift=(1, 1.4),
                 light=[([(16, 68), (34, 63.5), (44, 64), (24, 69)], "#7ED957")])
    vines = fig.part("vines")
    for (bx, tip, bend), leaf_side in ((((28, 66), (18, 22), (18, 46)), -1), (((43, 64), (43, 14), (48, 40)), 1),
                                        (((58, 66), (66, 26), (70, 48)), 1)):
        vines.limb([bx, bend, tip], [4.4, 3.6, 3], GREEN, GREEN_SHADE, steps=8, edge=0.9)
        lx, ly = (bx[0] + bend[0]) / 2.0, (bx[1] + bend[1]) / 2.0
        leaf = [(lx, ly), (lx + leaf_side * 6, ly - 5), (lx + leaf_side * 11, ly - 3), (lx + leaf_side * 6, ly + 2)]
        vines.shape(leaf, LEAF, LEAF_SHADE, shift=(0.5, 0.8), light=[(circle(lx + leaf_side * 6, ly - 2.4, 1.6, 6), LEAF_LIGHT)])
        tx, ty = tip
        vines.glow(tx, ty - 3, 10, 10, BULB, 0.6)
        vines.shape(rrect(tx - 4, ty + 1, tx + 4, ty + 6, 1.4), METAL, METAL_SHADE, kind="polygon", shift=(0.3, 0.5))
        vines.shape(blob(tx, ty - 4, 6, 6.5, fig.rng, 10, 0.02), BULB, BULB_SHADE, shift=(0.8, 1),
                    light=[(circle(tx - 1.5, ty - 6, 2.6, 6), BULB_LIGHT)])
    return fig


def mine():
    fig = new("mine", 32, 32, 317)
    c = 32 / SCALE / 2.0
    fig.ground_shadow(c, 31, 17, 4, 0.3)
    body = fig.part("body")
    body.shape(ellipse_points(c, 26, 17, 9, 16), METAL, METAL_SHADE, shift=(1.2, 1.6), light=[(ellipse_points(c - 5, 23, 8, 3, 10), METAL_LIGHT)],
               details=['<ellipse cx="%s" cy="26" rx="11" ry="5.6" fill="none" stroke="%s" stroke-width="1.2"/>' % (f(c), METAL_SHADE)])
    for dx in (-12, 12):
        body.spot(circle(c + dx, 27, 1.3, 6), METAL_SHADE)
    light = fig.part("light")
    light.glow(c, 20, 10, 9, RED, 0.75)
    light.shape(ellipse_points(c, 21, 5.4, 4.6, 12), RED, RED_SHADE, shift=(0.6, 0.8), gloss=[ellipse_points(c - 1.8, 19.5, 1.4, 0.9, 6)])
    return fig


def stolperdraht():
    fig = new("stolperdraht", 48, 64, 318)
    fig.ground_shadow(32, 82, 20, 4)
    legs = fig.part("legs")
    for x0, x1 in ((24, 14), (40, 50), (32, 32)):
        legs.limb([(x0, 50), (x1, 82)], [3.6, 3.2], DARK_LIGHT, DARK, steps=2)
    body = fig.part("body")
    rings = ''.join('<circle cx="32" cy="38" r="%s" fill="none" stroke="%s" stroke-width="2.6"/>' % (r, RED) for r in (14, 8))
    body.shape(circle(32, 38, 17, 18), ORANGE, ORANGE_SHADE, shift=(1.6, 2), light=[(circle(28, 33, 10, 12), "#FFB574")],
               details=[rings, '<circle cx="32" cy="38" r="3.6" fill="%s"/>' % DARK])
    body.shape(rrect(27, 17, 37, 23, 1.6), METAL, METAL_SHADE, kind="polygon", shift=(0.4, 0.7))
    alarm = fig.part("alarm")
    alarm.glow(32, 10, 13, 12, RED, 0.7)
    alarm.shape([(25, 18), (25, 10), (28, 5), (32, 4), (36, 5), (39, 10), (39, 18)], RED, RED_SHADE, shift=(0.8, 1),
                gloss=[ellipse_points(29, 9, 1.4, 2.4, 6)])
    return fig


PETS = [funkenspatz, igel, leuchtkaefer, mini_birne, schildkroete]
STRUCTURES = [lampenturm, flammenturm, frostturm, heilturm, drohne, lichtranke, mine, stolperdraht]

WOBBLE = {
    "funkenspatz": {"wing": "rotate(-20 30 44)"},
    "igel": {"spikes": "translate(34 56) scale(1.03 1.06) translate(-34 -56)"},
    "leuchtkaefer": {"wings": "translate(35 22) scale(1 0.55) translate(-35 -22)", "body": "translate(0 -1)"},
    "mini_birne": {"glass": "translate(25.3 44) scale(1.03 0.98) translate(-25.3 -44)"},
    "schildkroete": {"head": "translate(1.2 -1.4)"},
    "lampenturm": {"glow": "translate(32 24) scale(1.12) translate(-32 -24)"},
    "flammenturm": {"flame": "translate(32 36) scale(0.9 1.1) translate(-32 -36)"},
    "frostturm": {"sparkles": "translate(32 18) rotate(10) translate(-32 -18)"},
    "heilturm": {"cross": "translate(32 21) scale(1.12) translate(-32 -21)"},
    "drohne": {"rotor": "translate(34.7 0) scale(0.55 1) translate(-34.7 0)"},
    "lichtranke": {"vines": "translate(42.7 66) skewX(-5) translate(-42.7 -66)"},
    "mine": {"light": "translate(21.3 21) scale(1.3) translate(-21.3 -21)"},
    "stolperdraht": {"alarm": "translate(32 18) scale(1.15) translate(-32 -18)"},
}
