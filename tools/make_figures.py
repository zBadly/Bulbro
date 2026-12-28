"""Erzeugt die neu gestalteten Figuren (Phase 16, Stufe 3) als SVG mit dem Baukasten tools/figure_kit.py.

  python tools/make_figures.py [ausgabe-ordner] [--parts]

Standard-Ausgabe: art/proto/figures (Prototyp). Mit --parts zusätzlich je Teil eine eigene SVG (gleiche Größe,
deckungsgleich), damit juice.gd später einzelne Teile animieren kann (Blinzeln, Wackeln).
Licht kommt von oben links: Schattenseite unten rechts, Glanzlicht oben links.
"""

import math
import os
import random
import sys

from figure_kit import INK, Figure, blob, ellipse_points, mirror

# Gegner-Palette: dunkles Violett mit mehreren Tonwerten.
V_DEEP = "#1F1530"
V_DARK = "#2E2147"
V_SHADE = "#3D2C60"
V_BASE = "#58408A"
V_MID = "#6F55A6"
V_LIGHT = "#8C72C4"
V_PALE = "#B7A0E6"
SOOT = "#241A2E"
EYE_WHITE = "#F4ECD2"
EYE_YELLOW = "#F7E7A6"
AMBER = "#F5B83D"
TONGUE = "#D65A86"
MOUTH = "#2A0F1F"
BONE = "#EDE3C8"
BONE_SHADE = "#BFB197"
METAL = "#8E949B"
METAL_SHADE = "#5E636A"
METAL_LIGHT = "#C9CED3"
# Normale Gegner werden im Spiel 15 % größer gezeichnet als früher; Hitboxen (collision_radius) bleiben gleich.
ENEMY_SCALE = 1.15
# Rollenfarben aus docs/ART_STYLE.md.
TEAL = "#4FC1B5"
TEAL_SHADE = "#2D8A80"
TEAL_LIGHT = "#A6EDE4"
ORANGE = "#FF8C42"
ORANGE_HOT = "#FFD08A"
GREEN = "#7ED957"
GREEN_SHADE = "#3E9E4A"
GREEN_LIGHT = "#D9FFC2"
LAVENDER = "#A98BDB"
GOLD = "#FFD43B"


def schattenling():
    """Nahkampf-Grundgegner: tropfender Schattenkobold mit schiefen Hörnern, irrem Blick und Zunge."""
    fig = Figure("schattenling", 60, 62, seed=11, scale=ENEMY_SCALE)
    rng = fig.rng
    fig.ground_shadow(30, 57, 20, 4.5)
    horns = fig.part("horns")
    horns.limb([(21, 20), (16, 13), (12, 6), (13, 3)], [6.5, 4, 2, 0.8], V_MID, V_SHADE)
    horns.limb([(39, 19), (43, 13), (48, 11), (51, 13)], [6, 3.6, 2, 0.8], V_MID, V_SHADE)
    arms = fig.part("arms")
    arms.limb([(15, 38), (9, 42), (6, 47)], [6, 4.5, 3.5], V_BASE, V_SHADE)
    arms.limb([(46, 35), (52, 30), (54, 25)], [6, 4.5, 3.5], V_BASE, V_SHADE)
    for x, y, dx, dy in ((6, 47, -1.8, 2.5), (6, 47, 0.4, 3.2), (54, 25, 1.6, -2.6), (54, 25, -0.6, -3.2)):
        arms.stroke([(x, y), (x + dx, y + dy)], [1.6, 0.4], BONE, steps=2)
    body = fig.part("body")
    outline = [(31, 15), (38, 16), (44, 20), (48, 27), (50, 35), (50, 43), (48, 49), (45, 53), (42, 50), (39, 55),
               (35, 51), (31, 56), (27, 51), (23, 55), (20, 50), (16, 53), (13, 47), (11, 40), (11, 32), (13, 25),
               (18, 19), (24, 16)]
    body.shape(outline, V_BASE, V_SHADE, shift=(2.4, 2.8),
               light=[(blob(21, 26, 8, 6, rng, 10, 0.06), V_MID)],
               gloss=[ellipse_points(19, 23, 3.2, 1.8, 8, -35)],
               details=['<path d="M40,44 L43,40 L42,36" fill="none" stroke="%s" stroke-width="0.9" stroke-linecap="round"/>' % INK,
                        '<ellipse cx="17" cy="46" rx="3" ry="2" fill="%s" opacity="0.7"/>' % SOOT,
                        '<ellipse cx="44" cy="28" rx="1.6" ry="1.2" fill="%s" opacity="0.7"/>' % SOOT,
                        '<ellipse cx="26" cy="51" rx="2.2" ry="1.4" fill="%s" opacity="0.7"/>' % SOOT])
    eyes = fig.part("eyes")
    eyes.eye(23, 30, 6.2, 6.8, AMBER, look=(0.6, 0.3), sclera=EYE_YELLOW, bags=V_SHADE)
    eyes.eye(38, 31, 4.6, 5.0, AMBER, look=(0.2, 0.2), sclera=EYE_YELLOW, lid=(-0.15, -0.65), lid_color=V_BASE, brow=2.0)
    mouth = fig.part("mouth")
    mouth.mouth([(18, 40), (24, 42), (31, 42.5), (38, 41), (43, 38), (41, 44), (35, 48), (28, 48.5), (22, 46)],
                teeth_top=6, teeth_bottom=3, fangs=True)
    mouth.shape([(33, 45), (38, 44.5), (40, 49), (38, 53), (34.5, 52), (33, 48)], TONGUE, "#A23E66",
                shift=(0.8, 0.8), ink=False, edge=1.0,
                details=['<path d="M36.5,46 L36.8,50" stroke="#A23E66" stroke-width="0.7" stroke-linecap="round"/>'])
    return fig


def rammkaefer():
    """Sprinter: gepanzerter Käfer mit türkisem, angeknackstem Horn, sechs Beinen und Kneifzangen."""
    fig = Figure("rammkaefer", 70, 60, seed=23, scale=ENEMY_SCALE)
    rng = fig.rng
    fig.ground_shadow(35, 55, 26, 4.5)
    legs = fig.part("legs")
    left_legs = [[(24, 35), (12, 30), (6, 36)], [(23, 42), (10, 43), (5, 50)], [(27, 48), (17, 52), (13, 57)]]
    for leg in left_legs:
        for points in (leg, mirror(leg, 35)):
            legs.limb(points, [4, 3, 1.6], V_DARK, V_DEEP, steps=6)
    shell = fig.part("shell")
    shell_pts = [(35, 15), (47, 17), (56, 23), (61, 32), (60, 42), (53, 49), (43, 52), (35, 52), (27, 52), (17, 49),
                 (10, 42), (9, 32), (14, 23), (23, 17)]
    shell.shape(shell_pts, V_BASE, V_DARK, shift=(3.0, 3.4),
                light=[(blob(24, 24, 11, 6, rng, 10, 0.04, rotate=-20), V_MID)],
                gloss=[ellipse_points(20, 22, 5.5, 1.6, 8, -30), ellipse_points(47, 21, 3.2, 1.1, 8, 25)],
                details=['<path d="M35,15 L35,52" stroke="%s" stroke-width="1.5"/>' % INK,
                         '<path d="M14,36 Q24,40 35,38 Q46,40 56,36" fill="none" stroke="%s" stroke-width="0.9" opacity="0.8"/>' % INK,
                         '<path d="M16,40 Q24,44 33,42" fill="none" stroke="%s" stroke-width="2.2" opacity="0.9"/>' % TEAL,
                         '<path d="M37,42 Q46,44 54,40" fill="none" stroke="%s" stroke-width="2.2" opacity="0.9"/>' % TEAL,
                         '<path d="M49,27 L53,31 M51,25 L54,28" stroke="%s" stroke-width="0.8" stroke-linecap="round"/>' % V_LIGHT])
    for x, y in ((22, 30), (48, 30), (27, 46), (43, 46)):
        shell.raw('<circle cx="%d" cy="%d" r="1.5" fill="%s" stroke="%s" stroke-width="0.6"/><circle cx="%s" cy="%s" r="0.5" fill="%s"/>'
                  % (x, y, METAL_SHADE, INK, x - 0.4, y - 0.4, METAL_LIGHT))
    head = fig.part("head")
    head.stroke([(29, 47), (25, 52), (27, 55)], [2.6, 2.2, 0.8], BONE, ink=True)
    head.stroke([(41, 47), (45, 52), (43, 55)], [2.6, 2.2, 0.8], BONE, ink=True)
    head.shape(blob(35, 43, 11, 7.5, rng, 12, 0.03), V_DARK, V_DEEP, shift=(1.4, 1.6),
               light=[(ellipse_points(31, 40, 4, 2, 8), V_SHADE)])
    horn = fig.part("horn")
    horn.limb([(35, 39), (35, 28), (37, 16), (41, 8), (45, 6)], [9, 8, 6, 3, 0.8], TEAL, TEAL_SHADE,
              light=[(ellipse_points(33, 26, 1.6, 6, 8, 8), TEAL_LIGHT)])
    horn.stroke([(33.5, 22), (36, 23.5), (35, 25.5), (37.6, 27)], [0.9, 0.7, 0.7, 0.3])
    eyes = fig.part("eyes")
    eyes.eye(29.5, 43, 3.6, 3.0, "#FF6B5B", look=(0.3, 0.2), sclera=EYE_YELLOW, lid=(-0.6, 0.1), lid_color=V_DARK, brow=1.6, iris_scale=0.7)
    eyes.eye(40.5, 43, 3.6, 3.0, "#FF6B5B", look=(-0.3, 0.2), sclera=EYE_YELLOW, lid=(0.1, -0.6), lid_color=V_DARK, brow=1.6, iris_scale=0.7)
    return fig


def russspucker():
    """Fernkämpfer: dickbäuchiger Ofen mit Schornstein, glühendem Rundmaul, Glutrissen und Augenringen."""
    fig = Figure("russspucker", 64, 68, seed=37, scale=ENEMY_SCALE)
    rng = fig.rng
    fig.ground_shadow(32, 63, 22, 4.5)
    feet = fig.part("feet")
    feet.shape(blob(22, 60, 7, 4, rng, 10, 0.05), V_DARK, V_DEEP, shift=(1, 1))
    feet.shape(blob(43, 60, 7, 4, rng, 10, 0.05), V_DARK, V_DEEP, shift=(1, 1))
    chimney = fig.part("chimney")
    chimney.spot(blob(38, 6, 3.4, 3, rng, 9, 0.12), "#4A4152")
    chimney.spot(blob(43, 3, 2.4, 2.1, rng, 9, 0.12), "#5A5263")
    chimney.shape([(24, 27), (23.5, 12), (33.5, 11), (35, 26)], METAL_SHADE, "#43474D", kind="polygon", shift=(1.4, 0),
                  light=[(ellipse_points(26, 18, 1.2, 6, 8), METAL)],
                  details=['<path d="M23,17 Q29,18.5 35,17 M23,22 Q29,23.5 35,22" fill="none" stroke="%s" stroke-width="0.9"/>' % INK])
    chimney.shape(blob(28.5, 11, 8, 3.2, rng, 12, 0.03), METAL, METAL_SHADE, shift=(0.8, 1.0),
                  light=[(ellipse_points(25, 10, 3, 1, 8), METAL_LIGHT)])
    chimney.raw('<ellipse cx="28.5" cy="10.4" rx="5.2" ry="1.5" fill="#1A1016"/><ellipse cx="29.5" cy="10.6" rx="2.2" ry="0.7" fill="%s"/>' % ORANGE)
    body = fig.part("body")
    outline = [(32, 23), (42, 24), (50, 30), (55, 39), (56, 48), (52, 56), (42, 61), (24, 61), (13, 56), (8, 48),
               (9, 39), (14, 30), (22, 24)]
    body.shape(outline, "#5A4680", "#382A58", shift=(2.8, 3.2),
               light=[(blob(22, 33, 10, 6, rng, 10, 0.05), "#7460A0")],
               gloss=[ellipse_points(18, 31, 3.6, 1.6, 8, -30)],
               details=['<path d="M10,52 Q16,62 30,61 Q14,64 9,54 Z" fill="%s" opacity="0.8"/>' % SOOT,
                        '<ellipse cx="47" cy="30" rx="3" ry="1.8" fill="%s" opacity="0.7"/>' % SOOT,
                        '<ellipse cx="41" cy="57" rx="4" ry="2" fill="%s" opacity="0.6"/>' % SOOT])
    body.glow(46, 52, 8, 6, ORANGE, 0.5)
    body.stroke([(43, 49), (46, 52), (45, 55), (48, 57)], [1.6, 1.4, 1.2, 0.4], ORANGE)
    body.stroke([(49, 45), (51, 48)], [1.2, 0.3], ORANGE)
    body.stroke([(15, 50), (18, 53), (17, 56)], [1.2, 1, 0.3], ORANGE)
    body.shape([(10, 39), (17, 38), (18, 47), (11, 48)], METAL_SHADE, "#43474D", kind="polygon", shift=(0.8, 0.8),
               light=[(ellipse_points(12, 40, 1.5, 1, 6), METAL)])
    body.raw('<circle cx="12" cy="40.5" r="0.9" fill="%s" stroke="%s" stroke-width="0.4"/><circle cx="16" cy="46" r="0.9" fill="%s" stroke="%s" stroke-width="0.4"/>'
             % (METAL_LIGHT, INK, METAL_LIGHT, INK))
    mouth = fig.part("mouth")
    mouth.shape(blob(34, 46, 9.5, 8.5, rng, 14, 0.03), "#3B2B5C", V_DEEP, shift=(1.2, 1.4),
                light=[(ellipse_points(31, 41, 4.5, 1.6, 8, -15), "#5A4686")], ink=False)
    mouth.glow(34, 46.5, 9, 8, ORANGE, 0.7)
    mouth.mouth(ellipse_points(34, 46.5, 6, 5.2, 12), inner="#3A0E0A", teeth_top=4, tooth_size=0.8)
    mouth.raw('<ellipse cx="34" cy="47.5" rx="3.2" ry="2.6" fill="%s"/><ellipse cx="34" cy="48" rx="1.6" ry="1.2" fill="%s"/>' % (ORANGE, ORANGE_HOT))
    eyes = fig.part("eyes")
    eyes.eye(25, 35, 4.2, 3.8, ORANGE, look=(0.4, 0.3), sclera=EYE_YELLOW, lid=(0.0, -0.45), lid_color="#5A4680",
             brow=1.8, bags="#382A58", glow=None)
    eyes.eye(42, 34, 4.6, 4.2, ORANGE, look=(-0.2, 0.3), sclera=EYE_YELLOW, lid=(-0.45, 0.1), lid_color="#5A4680",
             brow=1.8, bags="#382A58")
    return fig


def standardbirne():
    """Bulbro: Glaskolben mit Glühfaden, Reflexen, Gewindesockel, Halstuch als Accessoire."""
    fig = Figure("standardbirne", 72, 96, seed=5)
    rng = fig.rng
    fig.ground_shadow(36, 92, 18, 3.6)
    base = fig.part("base")
    base.shape([(30, 83), (42, 83), (41.5, 88.5), (36, 91), (30.5, 88.5)], "#5A5F66", "#3E4248", shift=(1, 1),
               light=[(ellipse_points(32.5, 85.5, 2, 1, 6), "#8A9097")])
    base.shape([(24, 62), (48, 62), (47, 80), (43, 85), (29, 85), (25, 80)], METAL, METAL_SHADE, kind="polygon",
               shift=(3, 0), light=[([(27, 63), (30.5, 63), (30.5, 84), (28, 83)], METAL_LIGHT)])
    for y in (69.5, 75.5):
        base.limb([(22.5, y + 1), (36, y), (49.5, y - 1)], [3.4, 3.8, 3.4], METAL, METAL_SHADE,
                  light=[(ellipse_points(30, y - 0.6, 6, 0.8, 8, -4), METAL_LIGHT)], steps=4)
    base.limb([(26, 81.2), (36, 80.6), (46, 80)], [2.6, 3, 2.6], METAL, METAL_SHADE, steps=4)
    glass = fig.part("glass")
    glass.glow(36, 34, 33, 31, "#FFE066", 0.35)
    glass_pts = [(36, 6), (48, 9), (58, 18), (63, 31), (61, 44), (54, 54), (49, 60), (48, 66), (24, 66), (23, 60),
                 (18, 54), (11, 44), (9, 31), (14, 18), (24, 9)]
    glass.shape(glass_pts, "#FFE27A", "#F2B23A", shift=(3.4, 3.4),
                light=[(blob(31, 28, 19, 17, rng, 12, 0.03), "#FFF0A8")],
                details=['<path d="M31,66 L30,52 M41,66 L42,52" stroke="#8A6A3A" stroke-width="1.1" fill="none"/>',
                         '<ellipse cx="36" cy="51" rx="10" ry="5" fill="#FFFFFF" opacity="0.35"/>'])
    filament = fig.part("filament")
    filament.glow(36, 51, 12, 7, "#FFB347", 0.8)
    coil = []
    for i in range(13):
        coil.append((29.5 + i * 1.08, 50.5 + (-2.2 if i % 2 else 2.2) * (0.6 + 0.4 * math.sin(i / 12.0 * math.pi))))
    filament.stroke(coil, [1.6] * 3, "#E8731C", steps=4)
    filament.stroke(coil, [0.7] * 3, "#FFF6CF", steps=4)
    glass_fx = fig.part("reflections")
    glass_fx.stroke([(17, 20), (13, 28), (12.5, 37), (14.5, 44)], [1.0, 3.2, 2.6, 0.6], "#FFFFFF", opacity=0.9)
    glass_fx.raw('<circle cx="18" cy="49" r="1.6" fill="#FFFFFF" opacity="0.85"/>')
    glass_fx.raw('<rect x="46" y="14" width="3.4" height="5.4" rx="1.2" fill="#FFFFFF" opacity="0.7" transform="rotate(28 47 17)"/>'
                 '<rect x="50.5" y="17.5" width="2.6" height="4.4" rx="1" fill="#FFFFFF" opacity="0.6" transform="rotate(28 52 19)"/>')
    scarf = fig.part("scarf")
    scarf.limb([(51, 62), (57, 66), (62, 64), (66, 67)], [5, 4.4, 3.4, 1.4], "#E74C3C", "#A8322A", steps=6)
    scarf.limb([(51, 64), (55, 70), (60, 72), (63, 76)], [4.6, 4, 3, 1.2], "#E74C3C", "#A8322A", steps=6)
    scarf.shape([(21, 60), (36, 62.5), (51, 60), (52, 65), (36, 68), (20, 65)], "#E74C3C", "#A8322A", shift=(0.6, 1.8),
                light=[(ellipse_points(28, 62, 5, 1, 8, 5), "#FF7A6B")],
                details=['<circle cx="27" cy="64.5" r="0.8" fill="#FFE1D6"/><circle cx="33" cy="65.3" r="0.8" fill="#FFE1D6"/>'
                         '<circle cx="40" cy="65.2" r="0.8" fill="#FFE1D6"/><circle cx="46" cy="64" r="0.8" fill="#FFE1D6"/>'])
    scarf.shape(blob(51, 63, 3.6, 3.4, rng, 9, 0.05), "#D63F30", "#A8322A", shift=(0.6, 0.8))
    face = fig.part("face")
    face.raw('<ellipse cx="18.5" cy="38" rx="4.5" ry="2.6" fill="#FF8E6E" opacity="0.6"/>'
             '<ellipse cx="53.5" cy="38" rx="4.5" ry="2.6" fill="#FF8E6E" opacity="0.6"/>')
    face.shape(ellipse_points(27, 28, 5.8, 8, 12), INK, ink=False, edge=0,
               details=['<circle cx="29" cy="24.5" r="2.4" fill="#FFFFFF"/><circle cx="25.5" cy="32" r="1.1" fill="#FFFFFF"/>'])
    face.shape(ellipse_points(45, 28, 5.8, 8, 12), INK, ink=False, edge=0,
               details=['<circle cx="47" cy="24.5" r="2.4" fill="#FFFFFF"/><circle cx="43.5" cy="32" r="1.1" fill="#FFFFFF"/>'])
    face.stroke([(22, 17.5), (27, 16), (31, 17.5)], [0.6, 1.6, 0.6])
    face.stroke([(41, 17.5), (45, 16), (50, 17.5)], [0.6, 1.6, 0.6])
    face.mouth([(30, 39), (36, 40.5), (42, 39), (40, 43.5), (36, 45), (32, 43.5)], inner="#5A1A1A", tongue="#E86A6A", edge=1.1)
    return fig


def flackerer():
    """Heiler: schwebender, schmaler Geist mit grüner Dochtflamme, Verbänden, drei Augen und Tentakeln."""
    fig = Figure("flackerer", 60, 76, seed=41, scale=ENEMY_SCALE)
    rng = fig.rng
    fig.ground_shadow(30, 72, 13, 3.2, 0.3)
    tentacles = fig.part("tentacles")
    for pts in ([(22, 46), (18, 54), (21, 60), (17, 66)], [(28, 48), (27, 56), (30, 62), (27, 68)],
                [(34, 48), (36, 56), (33, 62), (36, 67)], [(40, 45), (44, 52), (42, 58), (46, 63)]):
        tentacles.limb(pts, [6, 4.5, 3, 1], V_SHADE, V_DARK, steps=6)
    arms = fig.part("arms")
    arms.limb([(18, 36), (12, 40), (9, 36)], [4.5, 3.2, 2.6], V_MID, V_SHADE)
    arms.limb([(42, 37), (47, 42), (50, 40)], [4.5, 3.2, 2.6], V_MID, V_SHADE)
    arms.glow(8.5, 34, 6, 6, GREEN, 0.8)
    arms.raw('<path d="M8.5,31 L8.5,37 M5.5,34 L11.5,34" stroke="%s" stroke-width="1.6" stroke-linecap="round"/>' % GREEN_LIGHT)
    flame = fig.part("flame")
    flame.glow(30, 11, 15, 13, GREEN, 0.6)
    flame.stroke([(30, 19), (29.5, 15)], [1.6, 1.0])
    flame.shape([(30, 1.5), (33.5, 6), (35, 10.5), (32.5, 14.5), (27.5, 14.5), (25, 10.5), (26.5, 6.5), (28.5, 5.5)],
                GREEN, GREEN_SHADE, shift=(1.2, 1.2), light=[(ellipse_points(29.5, 10.5, 2.4, 3.4, 8), GREEN_LIGHT)])
    body = fig.part("body")
    outline = [(30, 17), (37, 19), (41, 25), (43, 33), (44, 42), (42, 49), (36, 51), (30, 50), (24, 51), (18, 49),
               (16, 42), (17, 33), (19, 25), (23, 19)]
    band = [(16, 29), (44, 37), (43.5, 42), (15.5, 34)]
    stitches = "".join('<path d="M%s,%s l1.4,1.6" stroke="%s" stroke-width="0.6"/>' % (x, 30.5 + (x - 16) * 0.29, INK)
                       for x in (20, 25, 30, 35, 40))
    body.shape(outline, "#6A4F9C", "#43316B", shift=(2.2, 2.4),
               light=[(blob(25, 27, 7, 8, rng, 10, 0.05), "#8B70C2")],
               gloss=[ellipse_points(22, 24, 2.4, 1.4, 8, -40)],
               details=['<path d="%s" fill="#E8DCC4" stroke="%s" stroke-width="0.9"/>' % (smooth_poly(band), INK),
                        '<path d="M16,33 L44,41 L43.6,42 L15.6,34 Z" fill="#BFAF94"/>', stitches,
                        '<path d="M17,44 L28,47 L27.6,49.6 L16.8,46.8 Z" fill="#E8DCC4" stroke="%s" stroke-width="0.8"/>' % INK,
                        '<ellipse cx="40" cy="47" rx="2" ry="1.2" fill="%s" opacity="0.5"/>' % SOOT])
    body.raw('<path d="M36,42.5 h2.4 v-2.4 h2 v2.4 h2.4 v2 h-2.4 v2.4 h-2 v-2.4 h-2.4 Z" fill="%s" stroke="%s" stroke-width="0.6" transform="rotate(16 39 43)"/>'
             % (GREEN, INK))
    eyes = fig.part("eyes")
    eyes.eye(25, 30, 3.6, 4.3, GREEN, look=(0.2, 0.3), sclera=EYE_WHITE, bags="#43316B", iris_scale=0.66)
    eyes.eye(35.5, 29.5, 3.2, 3.9, GREEN, look=(-0.2, 0.3), sclera=EYE_WHITE, bags="#43316B", iris_scale=0.66)
    eyes.eye(30.2, 22.5, 2.3, 2.6, GREEN, look=(0, 0.4), sclera=EYE_WHITE, lid=(-0.2, -0.2), lid_color="#6A4F9C", iris_scale=0.7)
    mouth = fig.part("mouth")
    mouth.mouth([(26.5, 36.5), (29, 35.6), (31.5, 36.2), (34, 35.6), (33, 38.6), (30, 39.2), (27.5, 38.6)],
                teeth_top=2, tooth_size=0.9)
    return fig


def smooth_poly(points):
    from figure_kit import polygon
    return polygon(points)


def motte():
    """Schwarm: Motte mit großen Flügeln, Augenflecken, Rissen, Federfühlern und Facettenaugen."""
    fig = Figure("motte", 56, 56, seed=53, scale=ENEMY_SCALE)
    rng = fig.rng
    fig.ground_shadow(28, 52, 12, 2.8, 0.28)
    wings = fig.part("wings")
    upper = [(25, 25), (19, 15), (10, 9), (4, 11), (2.5, 16), (5, 18), (2.5, 21), (4, 26), (9, 29.5), (17, 30), (24, 29)]
    lower = [(25, 31), (16, 32), (9, 37), (8.5, 43), (13, 45), (19, 42), (25, 36)]
    for flip in (False, True):
        u = mirror(upper, 28) if flip else upper
        l = mirror(lower, 28) if flip else lower
        if flip:
            u = [(x + (1.5 if y < 14 else 0), y) for x, y in u]
        sx = 56 - 10 if flip else 10
        wings.shape(l, "#8A6CC0", "#5E4592", shift=(1.4, 1.6), light=[(ellipse_points(sx + (3 if flip else -3) * 0, 37, 4, 2.5, 8), LAVENDER)])
        cx = 56 - 12 if flip else 12
        wings.shape(u, LAVENDER, "#7558AC", shift=(1.8, 2.0),
                    light=[(ellipse_points(cx - 2, 15, 6, 3, 8, -20), "#CDB8F0")],
                    details=['<path d="M%s,%s Q%s,%s %s,%s M%s,%s Q%s,%s %s,%s" fill="none" stroke="%s" stroke-width="0.7" opacity="0.8"/>'
                             % (((25, 26, 18, 18, 8, 12, 25, 27, 16, 25, 5, 23) if not flip else
                                 (31, 26, 38, 18, 48, 12, 31, 27, 40, 25, 51, 23)) + (INK,)),
                             '<circle cx="%s" cy="21" r="3.6" fill="%s"/><circle cx="%s" cy="21" r="2.4" fill="%s"/><circle cx="%s" cy="21" r="1.2" fill="%s"/>'
                             '<circle cx="%s" cy="20.3" r="0.5" fill="#FFFFFF"/>'
                             % (cx, V_DARK, cx, "#F0E2FF", cx, V_DARK, cx - 0.4)])
    body = fig.part("body")
    body.shape(ellipse_points(28, 38, 4.4, 9, 12), V_BASE, V_DARK, shift=(1.2, 1.2),
               light=[(ellipse_points(26.5, 34, 1.4, 4, 8), V_MID)],
               details=['<path d="M23,36 Q28,38 33,36 M23,40 Q28,42 33,40 M24,44 Q28,46 32,44" fill="none" stroke="%s" stroke-width="1.2"/>' % V_DEEP])
    body.shape(blob(28, 26, 6, 5.2, rng, 18, 0.14), "#7B62AE", V_SHADE, shift=(1.2, 1.2),
               light=[(ellipse_points(26, 24, 2.4, 1.6, 8), V_PALE)])
    head = fig.part("head")
    head.stroke([(26, 16), (22, 10), (17, 7)], [1.4, 1.0, 0.5], ink=True)
    head.stroke([(30, 16), (34, 10), (39, 7)], [1.4, 1.0, 0.5], ink=True)
    for i in range(4):
        t = i / 4.0
        x, y = 22 - 5 * t, 10 - 3 * t
        head.stroke([(x, y), (x - 1.8, y + 1.2)], [0.7, 0.2], steps=2)
        head.stroke([(56 - x, y), (56 - x + 1.8, y + 1.2)], [0.7, 0.2], steps=2)
    head.shape(blob(28, 18.5, 7, 5.8, rng, 12, 0.04), V_BASE, V_DARK, shift=(1.2, 1.2))
    eyes = fig.part("eyes")
    for cx in (24.6, 31.4):
        eyes.shape(ellipse_points(cx, 18, 3.5, 3.8, 10), "#3A2766", ink=False, edge=0.9,
                   details=['<circle cx="%s" cy="18.6" r="2.6" fill="%s"/>' % (cx + 0.3, "#7E5FC0"),
                            '<path d="M%s,15 L%s,21.8 M%s,18.2 L%s,18.2" stroke="%s" stroke-width="0.4" opacity="0.6"/>' % (cx, cx, cx - 3.5, cx + 3.5, V_DEEP),
                            '<circle cx="%s" cy="16.6" r="1.2" fill="#FFFFFF"/><circle cx="%s" cy="19.8" r="0.5" fill="#FFFFFF"/>' % (cx - 1.1, cx + 1.2)])
    eyes.raw('<path d="M26.3,22.6 L27.1,25.4 L27.9,22.8 Z M29.7,22.6 L28.9,25.4 L28.1,22.8 Z" fill="%s" stroke="%s" stroke-width="0.4"/>' % (BONE, INK))
    return fig


def kolbengolem():
    """Elite: buckliger Stein-Golem mit Kolbenarmen, Schulterpanzer, Glassplittern, Kabeln und Glutrissen."""
    fig = Figure("kolbengolem", 160, 162, seed=67)
    rng = fig.rng
    fig.ground_shadow(80, 155, 58, 7)
    legs = fig.part("legs")
    for x in (64, 96):
        legs.shape(blob(x, 136, 13, 16, rng, 12, 0.05), V_SHADE, V_DARK, shift=(2, 2))
        legs.shape([(x - 15, 146), (x + 15, 146), (x + 17, 153), (x - 17, 153)], METAL_SHADE, "#43474D", shift=(2, 1.5),
                   light=[(ellipse_points(x - 8, 147.5, 5, 1.2, 8), METAL)])
    cables = fig.part("cables")
    cables.stroke([(52, 58), (40, 52), (30, 62), (26, 74)], [3.2] * 4, "#2B2233", ink=True)
    cables.stroke([(108, 58), (122, 50), (132, 60), (135, 72)], [3.2] * 4, "#2B2233", ink=True)
    cables.stroke([(104, 64), (124, 66), (132, 82)], [2.6] * 3, "#A8322A", ink=True)
    arms = fig.part("arms")
    for flip in (False, True):
        def m(pts):
            return mirror(pts, 80) if flip else pts
        arms.limb(m([(30, 66), (24, 86), (21, 102)]), [20, 18, 17], "#6F757C", "#4A4F55",
                  light=[(m(ellipse_points(23, 82, 2.5, 12, 8, 12)), METAL_LIGHT if not flip else METAL)])
        for y in (76, 92):
            arms.limb(m([(15, y + 1), (25, y + 3), (34, y + 4)]), [3, 3.2, 3], METAL, METAL_SHADE, steps=4)
        arms.limb(m([(21, 102), (20, 114)]), [7, 7], METAL_LIGHT, METAL, steps=3)
        arms.shape(m(blob(19, 124, 15, 12.5, rng, 14, 0.06, bumps=((90, 0.12, 40),))), V_BASE, V_SHADE, shift=(2.6, 2.6),
                   light=[(m(ellipse_points(14, 119, 5, 3, 8, -20)), V_MID)],
                   details=['<path d="%s" fill="none" stroke="%s" stroke-width="1.2"/>'
                            % ("M10,126 Q12,132 13,134 M17,128 Q19,134 19,136 M24,127 Q26,132 26,134" if not flip else
                               "M150,126 Q148,132 147,134 M143,128 Q141,134 141,136 M136,127 Q134,132 134,134", INK)])
    torso = fig.part("torso")
    outline = [(80, 38), (104, 41), (122, 52), (130, 72), (127, 98), (115, 120), (97, 133), (63, 133), (45, 120),
               (33, 98), (30, 72), (38, 52), (56, 41)]
    torso.shape(outline, V_BASE, V_SHADE, shift=(5, 5.5),
                light=[(blob(62, 66, 22, 16, rng, 10, 0.05), V_MID)],
                gloss=[ellipse_points(52, 58, 7, 3, 8, -30)],
                details=['<path d="M60,104 Q80,110 100,104 L98,124 Q80,128 62,124 Z" fill="%s" stroke="%s" stroke-width="1.4"/>' % (METAL_SHADE, INK),
                         '<path d="M63,106 Q80,111 97,106" fill="none" stroke="%s" stroke-width="1.4"/>' % METAL_LIGHT,
                         '<ellipse cx="45" cy="104" rx="6" ry="4" fill="%s" opacity="0.7"/>' % SOOT,
                         '<ellipse cx="114" cy="90" rx="5" ry="7" fill="%s" opacity="0.6"/>' % SOOT])
    for x, y in ((64, 110), (96, 110), (66, 121), (94, 121)):
        torso.raw('<circle cx="%d" cy="%d" r="2" fill="%s" stroke="%s" stroke-width="0.7"/>' % (x, y, METAL_LIGHT, INK))
    torso.glow(104, 84, 14, 14, GOLD, 0.45)
    torso.stroke([(96, 70), (102, 78), (99, 84), (107, 92), (104, 100)], [2.4, 2.2, 2, 1.6, 0.5], GOLD)
    torso.stroke([(48, 84), (54, 90), (51, 96)], [2, 1.6, 0.4], GOLD)
    shoulders = fig.part("shoulders")
    shoulders.shape(blob(44, 56, 21, 14, rng, 14, 0.03, rotate=-12), METAL, METAL_SHADE, shift=(2.4, 3),
                    light=[(ellipse_points(38, 50, 9, 3.5, 8, -15), METAL_LIGHT)],
                    details=['<path d="M28,60 Q44,52 62,56" fill="none" stroke="%s" stroke-width="1.2"/>' % INK,
                             '<path d="M42,47 L48,52 M45,46 L50,50" stroke="%s" stroke-width="1" stroke-linecap="round"/>' % METAL_SHADE])
    for x, y in ((32, 58), (44, 52), (56, 55)):
        shoulders.raw('<circle cx="%d" cy="%d" r="1.8" fill="%s" stroke="%s" stroke-width="0.6"/>' % (x, y, METAL_LIGHT, INK))
    for pts in ([(104, 52), (112, 30), (118, 50)], [(114, 56), (128, 38), (126, 60)], [(120, 64), (138, 56), (128, 72)]):
        shoulders.shape(pts, "#CFE8F5", "#86AFC4", kind="polygon", shift=(1.6, 1.6),
                        light=[([pts[0], pts[1], lerp_point(pts[0], pts[2], 0.4)], "#FFFFFF")])
    head = fig.part("head")
    head.shape(blob(80, 50, 18, 13, rng, 12, 0.04), V_SHADE, V_DARK, shift=(2, 2),
               light=[(ellipse_points(74, 45, 7, 3.5, 8), V_BASE)])
    head.shape([(62, 44), (70, 33), (80, 30), (90, 33), (98, 44), (90, 41), (80, 40), (70, 41)], METAL, METAL_SHADE,
               shift=(1.6, 1.6), light=[(ellipse_points(72, 36, 5, 1.6, 8, -20), METAL_LIGHT)])
    head.limb([(80, 32), (80, 22), (84, 17)], [6, 4.4, 1.2], METAL_SHADE, "#43474D")
    face = fig.part("face")
    face.glow(80, 50, 22, 12, GOLD, 0.55)
    for cx, lid in ((72, (-0.9, 0.2)), (88, (0.2, -0.9))):
        face.eye(cx, 50, 4.8, 3.6, None, pupil=None, glint=False, sclera=GOLD, lid=lid, lid_color=V_SHADE, brow=3.2, edge=1.2)
    face.mouth([(70, 58), (80, 59.5), (90, 58), (88, 62), (80, 63), (72, 62)], teeth_bottom=2, tooth_size=1.6, edge=1.2)
    return fig


def lerp_point(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


def dimmer():
    """Boss: Drehregler-Ungetüm mit geriffeltem Rand, Skala, Zeigerhorn, fünf Augen, Zahnmaul, Tentakeln und Klauen."""
    fig = Figure("dimmer", 240, 244, seed=79)
    rng = fig.rng
    fig.ground_shadow(120, 234, 96, 9)
    aura = fig.part("aura")
    aura.glow(120, 122, 118, 116, "#9B59B6", 0.5)
    tentacles = fig.part("tentacles")
    for pts in ([(80, 170), (46, 192), (22, 210), (6, 214)], [(100, 186), (80, 214), (58, 232), (44, 234)],
                [(140, 186), (160, 214), (182, 230), (196, 232)], [(160, 170), (194, 190), (218, 206), (234, 208)],
                [(176, 120), (210, 112), (228, 92), (222, 74)]):
        tentacles.limb(pts, [26, 18, 10, 2], V_SHADE, V_DARK, steps=8,
                       light=[(ellipse_points(pts[1][0], pts[1][1] - 3, 7, 2.5, 8), V_BASE)])
        for i in range(1, len(pts) - 1):
            p = pts[i]
            tentacles.raw('<circle cx="%s" cy="%s" r="2.6" fill="%s" stroke="%s" stroke-width="0.8"/><circle cx="%s" cy="%s" r="1.8" fill="%s" stroke="%s" stroke-width="0.7"/>'
                          % (p[0] + 3, p[1] + 4, V_PALE, INK, (p[0] + pts[i + 1][0]) / 2 + 2, (p[1] + pts[i + 1][1]) / 2 + 3, V_PALE, INK))
    arms = fig.part("arms")
    for flip in (False, True):
        def m(pts):
            return mirror(pts, 120) if flip else pts
        arms.limb(m([(44, 128), (20, 140), (12, 162)]), [20, 15, 11], V_BASE, V_SHADE,
                  light=[(m(ellipse_points(28, 134, 7, 2.5, 8, -25)), V_MID)])
        for dx, dy in ((-8, 8), (-1, 11), (6, 9)):
            arms.limb(m([(12, 162), (12 + dx * 0.6, 162 + dy * 0.6), (12 + dx, 162 + dy)]), [4.4, 3.2, 0.8], BONE, BONE_SHADE, steps=3)
    horns = fig.part("horns")
    horns.limb([(62, 52), (44, 30), (40, 12), (48, 4)], [16, 10, 5, 1], V_MID, V_SHADE, light=[(ellipse_points(46, 28, 2, 7, 8, 20), V_PALE)])
    horns.limb([(178, 52), (196, 32), (204, 20), (214, 18)], [16, 10, 5, 1], V_MID, V_SHADE)
    horns.stroke([(198, 27), (203, 30), (200, 33)], [1.4, 1.2, 0.4])
    body = fig.part("body")
    rim = []
    for i in range(72):
        a = 2 * math.pi * i / 72
        r = 98 if i % 2 == 0 else 92
        rim.append((120 + r * math.cos(a), 122 + r * 0.97 * math.sin(a)))
    body.shape(rim, V_DARK, V_DEEP, kind="polygon", shift=(5, 6), light=[(blob(92, 82, 52, 40, rng, 10, 0.04), V_SHADE)])
    ticks = []
    for i in range(15):
        a = math.radians(135 + i * 270 / 14.0)
        r0, r1 = 68, 68 + 4 + i * 0.6
        ticks.append('<path d="M%s,%s L%s,%s" stroke="%s" stroke-width="%s" stroke-linecap="round" opacity="%s"/>'
                     % (f2(120 + r0 * math.cos(a)), f2(122 + r0 * math.sin(a)), f2(120 + r1 * math.cos(a)), f2(122 + r1 * math.sin(a)),
                        "#E0C8FF", f2(2.4 + i * 0.12), f2(0.35 + i * 0.045)))
    body.shape(blob(120, 122, 78, 76, rng, 20, 0.015), V_BASE, V_SHADE, shift=(6, 7),
               light=[(blob(100, 98, 42, 34, rng, 12, 0.05), V_MID)],
               gloss=[ellipse_points(84, 76, 14, 5, 10, -35)],
               details=["".join(ticks),
                        '<ellipse cx="160" cy="156" rx="12" ry="7" fill="%s" opacity="0.6"/>' % SOOT,
                        '<ellipse cx="70" cy="160" rx="9" ry="5" fill="%s" opacity="0.6"/>' % SOOT])
    body.glow(164, 112, 18, 22, "#B07CE8", 0.5)
    body.stroke([(170, 92), (162, 104), (168, 114), (158, 128), (163, 136)], [3, 2.6, 2.2, 1.8, 0.6], "#C9A2F5")
    body.stroke([(70, 112), (78, 120), (74, 128)], [2.4, 2, 0.5], "#C9A2F5")
    pointer = fig.part("pointer")
    pointer.glow(120, 32, 22, 28, GOLD, 0.7)
    pointer.shape([(111, 62), (114, 30), (120, 6), (126, 30), (129, 62)], GOLD, "#D69A1A", shift=(2.4, 2),
                  light=[(ellipse_points(116, 30, 2, 10, 8, 4), "#FFF1A8")])
    pointer.stroke([(122, 20), (119, 27), (123, 32), (120, 38)], [1.5, 1.3, 1.1, 0.4])
    eyes = fig.part("eyes")
    eyes.eye(97, 110, 15, 17, "#FFD43B", look=(0.3, 0.4), sclera=EYE_YELLOW, lid=(-0.95, -0.1), lid_color=V_BASE, brow=5,
             bags=V_SHADE, glow="#FFE066", iris_scale=0.66, slit=True, edge=2)
    eyes.eye(144, 110, 15, 17, "#FFD43B", look=(-0.3, 0.4), sclera=EYE_YELLOW, lid=(-0.1, -0.95), lid_color=V_BASE, brow=5,
             bags=V_SHADE, glow="#FFE066", iris_scale=0.66, slit=True, edge=2)
    for cx, cy, r in ((98, 82, 5.6), (142, 82, 5.6), (120, 76, 5.0)):
        eyes.eye(cx, cy, r, r * 1.05, "#E056A0", look=(0, 0.5), sclera=EYE_YELLOW, iris_scale=0.68, edge=1.4)
    mouth = fig.part("mouth")
    mouth.mouth([(78, 138), (98, 146), (120, 148), (142, 146), (162, 137), (158, 156), (140, 170), (120, 174), (100, 170), (82, 156)],
                teeth_top=9, teeth_bottom=7, fangs=True, tongue=TONGUE, tooth_size=1.0, edge=2)
    return fig


def f2(value):
    return ("%.2f" % value).rstrip("0").rstrip(".")


FIGURES = [standardbirne, schattenling, rammkaefer, russspucker, flackerer, motte, kolbengolem, dimmer]


def main(argv):
    out_dir = "art/proto/figures"
    parts = "--parts" in argv
    for arg in argv[1:]:
        if not arg.startswith("--"):
            out_dir = arg
    for make in FIGURES:
        fig = make()
        fig.write(os.path.join(out_dir, fig.name + ".svg"), os.path.join(out_dir, "parts") if parts else None)
    print("%d Figuren nach %s" % (len(FIGURES), out_dir))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
