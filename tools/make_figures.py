"""Erzeugt die neu gestalteten Figuren (Phase 16, Stufe 3) als SVG mit dem Baukasten tools/figure_kit.py.

  python tools/make_figures.py [namen ...] [ausgabe-ordner] [--parts]

Ohne Ordner landen die Figuren im Spiel (art/<art>/, z. B. art/enemies, art/items) samt Animationsbildern, mit
Ordner unter <ordner>/<art>/. Charaktere, Waffen, Items sowie Begleiter und Bauten stehen in
tools/figures_characters.py, figures_characters2.py (Etappe-1-Charaktere), figures_enemies.py (neue Gegner aus Stufe 2), figures_weapons.py, figures_items.py, figures_pets.py, figures_ui.py und figures_fx.py (Pickups, Kristall, Effekte). Mit --parts zusätzlich je Teil eine eigene SVG (gleiche Größe,
deckungsgleich), damit juice.gd später einzelne Teile animieren kann (Blinzeln, Wackeln).
Licht kommt von oben links: Schattenseite unten rechts, Glanzlicht oben links.
"""

import math
import os
import random
import re
import sys

from figure_kit import INK, Figure, blob, ellipse_points, mirror
import figures_characters
import figures_characters2
import figures_enemies
import figures_fx
import figures_items
import figures_pets
import figures_ui
import figures_weapons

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
# Randlicht-Saum an der Oberseite aller Gegner (Kontrast zum dunklen Boden).
RIM = "#CDB8F7"
NO_RIM = ("#8E949B", "#5E636A", "#C9CED3", "#6F757C", "#EDE3C8", "#CFE8F5")
# Heiler sollen im Getümmel auffallen: deutlich größer als andere normale Gegner.
HEALER_SCALE = 1.4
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
    """Nahkampf-Grundgegner: schmaler, nach oben spitz zulaufender Schattentropfen mit großen Sichelhörnern."""
    fig = Figure("schattenling", 60, 64, seed=11, scale=ENEMY_SCALE, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(30, 59, 16, 4.2)
    horns = fig.part("horns")
    horns.limb([(21, 30), (12, 24), (6, 14), (5, 5), (9, 1)], [7.5, 6, 4, 2.2, 0.6], V_MID, V_SHADE,
               light=[(ellipse_points(8, 15, 1.4, 5, 8, 15), V_PALE)])
    horns.limb([(39, 30), (48, 24), (54, 14), (55, 5), (51, 1)], [7.5, 6, 4, 2.2, 0.6], V_MID, V_SHADE)
    horns.stroke([(52.5, 12), (55, 14.5), (53.4, 16.5)], [0.9, 0.7, 0.3])
    arms = fig.part("arms")
    arms.limb([(18, 42), (11, 46), (8, 51)], [5, 3.8, 3], V_BASE, V_SHADE)
    arms.limb([(42, 40), (49, 36), (51, 31)], [5, 3.8, 3], V_BASE, V_SHADE)
    for x, y, dx, dy in ((8, 51, -1.8, 2.5), (8, 51, 0.4, 3.2), (51, 31, 1.6, -2.6), (51, 31, -0.6, -3.2)):
        arms.stroke([(x, y), (x + dx, y + dy)], [1.6, 0.4], BONE, steps=2)
    body = fig.part("body")
    outline = [(31, 3), (34, 9), (37, 16), (41, 24), (44, 32), (46, 40), (45, 47), (43, 52), (40, 56), (37, 53),
               (34, 58), (30, 54), (26, 58), (23, 53), (20, 56), (17, 51), (15, 46), (14, 39), (16, 31), (19, 23),
               (23, 15), (27, 9), (29, 5)]
    body.shape(outline, V_BASE, V_SHADE, shift=(2.4, 2.8),
               light=[(blob(24, 28, 6, 9, rng, 10, 0.06, rotate=15), V_MID)],
               gloss=[ellipse_points(24, 22, 2.2, 4, 8, 25)],
               details=['<path d="M40,46 L43,42 L42,38" fill="none" stroke="%s" stroke-width="0.9" stroke-linecap="round"/>' % INK,
                        '<ellipse cx="19" cy="48" rx="2.6" ry="1.8" fill="%s" opacity="0.7"/>' % SOOT,
                        '<ellipse cx="27" cy="53" rx="2.2" ry="1.4" fill="%s" opacity="0.7"/>' % SOOT])
    eyes = fig.part("eyes")
    eyes.eye(24.5, 34, 5.4, 6.0, AMBER, look=(0.6, 0.3), sclera=EYE_YELLOW, bags=V_SHADE)
    eyes.eye(37, 35, 4.0, 4.4, AMBER, look=(0.2, 0.2), sclera=EYE_YELLOW, lid=(-0.15, -0.7), lid_color=V_BASE, brow=1.9)
    mouth = fig.part("mouth")
    mouth.mouth([(19, 43), (25, 45), (31, 45.5), (37, 44), (42, 41), (40, 47), (35, 50.5), (28, 51), (22, 49)],
                teeth_top=5, teeth_bottom=3, fangs=True)
    mouth.shape([(32, 48), (37, 47.5), (39, 52), (37, 56), (33.5, 55), (32, 51)], TONGUE, "#A23E66",
                shift=(0.8, 0.8), ink=False, edge=1.0,
                details=['<path d="M35.5,49 L35.8,53" stroke="#A23E66" stroke-width="0.7" stroke-linecap="round"/>'])
    return fig



def rammkaefer():
    """Sprinter: gepanzerter Käfer mit türkisem, angeknackstem Horn, sechs Beinen und Kneifzangen."""
    fig = Figure("rammkaefer", 70, 60, seed=23, scale=ENEMY_SCALE, rim=RIM, no_rim=NO_RIM)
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
    """Fernkämpfer: breiter, kantiger Ofen auf Klauenfüßen, hoher Schornstein mit Rauchwolke, glühende Ofentür als Maul."""
    fig = Figure("russspucker", 66, 64, seed=37, scale=ENEMY_SCALE, top=18, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(33, 60, 25, 4.5)
    smoke = fig.part("smoke")
    for cx, cy, r, color in ((44, -6, 5.5, "#4A4152"), (37, -9, 4.4, "#5A5263"), (51, -10, 4, "#5A5263"), (44, -12.5, 3.4, "#6A6274")):
        smoke.shape(blob(cx, cy, r, r * 0.85, rng, 10, 0.1), color, "#3B3443", shift=(0.8, 0.9), edge=1.0,
                    light=[(ellipse_points(cx - r * 0.3, cy - r * 0.35, r * 0.4, r * 0.25, 8), "#7D7588")], rim=False)
    legs = fig.part("legs")
    for x in (13, 24, 42, 53):
        legs.limb([(x, 52), (x + (1 if x > 33 else -1), 58), (x + (3 if x > 33 else -3), 60.5)], [5, 4, 2], V_DARK, V_DEEP, steps=4)
    chimney = fig.part("chimney")
    chimney.shape([(39, 22), (38.5, 2), (49.5, 2), (49, 22)], METAL_SHADE, "#43474D", kind="polygon", shift=(1.6, 0), rim=False,
                  light=[(ellipse_points(41, 12, 1.3, 8, 8), METAL)],
                  details=['<path d="M38,8 Q44,9.5 50,8 M38,15 Q44,16.5 50,15" fill="none" stroke="%s" stroke-width="1"/>' % INK])
    chimney.shape(blob(44, 2, 8, 3, rng, 12, 0.03), METAL, METAL_SHADE, shift=(0.8, 1.0), rim=False,
                  light=[(ellipse_points(41, 1, 3, 1, 8), METAL_LIGHT)])
    chimney.glow(44, 1.6, 7, 4, ORANGE, 0.8)
    chimney.raw('<ellipse cx="44" cy="1.6" rx="5.4" ry="1.5" fill="#1A1016"/><ellipse cx="44.6" cy="1.8" rx="3" ry="0.9" fill="%s"/>' % ORANGE)
    body = fig.part("body")
    outline = [(9, 21), (13, 19.5), (33, 19.5), (53, 19.5), (57, 21), (58.5, 25), (58.5, 38), (58, 48), (56, 52),
               (52, 53.5), (33, 53.5), (14, 53.5), (10, 52), (8, 48), (7.5, 38), (7.5, 25)]
    body.shape(outline, "#5A4680", "#382A58", shift=(3, 3.2),
               light=[(blob(20, 28, 10, 6, rng, 10, 0.05), "#7460A0")],
               gloss=[ellipse_points(16, 25, 4.4, 1.5, 8, -10)],
               details=['<path d="M8,47 Q20,55 34,53 L8,54 Z" fill="%s" opacity="0.8"/>' % SOOT,
                        '<ellipse cx="52" cy="27" rx="3" ry="1.8" fill="%s" opacity="0.7"/>' % SOOT,
                        '<path d="M7,29 L59,29" stroke="%s" stroke-width="1" opacity="0.8"/>' % INK])
    body.shape([(5, 17), (61, 17), (61, 22), (5, 22)], METAL, METAL_SHADE, kind="polygon", shift=(0, 1.6), rim=False,
               light=[([(6, 17.5), (60, 17.5), (60, 18.6), (6, 18.6)], METAL_LIGHT)])
    for x in (9, 57):
        body.raw('<circle cx="%d" cy="19.6" r="1.1" fill="%s" stroke="%s" stroke-width="0.5"/>' % (x, ORANGE, INK))
    body.glow(51, 45, 8, 7, ORANGE, 0.6)
    body.stroke([(48, 41), (51, 44), (50, 47), (53, 50)], [2, 1.8, 1.4, 0.4], ORANGE)
    body.stroke([(13, 33), (16, 37), (14, 40)], [1.6, 1.3, 0.3], ORANGE)
    mouth = fig.part("mouth")
    mouth.glow(33, 43, 16, 11, ORANGE, 0.75)
    mouth.shape([(21, 36), (45, 36), (46, 50), (20, 50)], "#3B2B5C", V_DEEP, kind="polygon", shift=(1.2, 1.4), ink=False,
                light=[([(22, 36.5), (44, 36.5), (44, 37.8), (22, 37.8)], "#6A56A0")])
    mouth.shape(ellipse_points(33, 44, 10, 5.2, 14), "#4A1206", ink=False, edge=1.2,
                details=['<ellipse cx="33" cy="45.5" rx="8" ry="3.6" fill="%s"/>' % ORANGE,
                         '<ellipse cx="33" cy="46.2" rx="4.6" ry="1.9" fill="%s"/>' % ORANGE_HOT])
    for x in (26, 30, 34, 38):
        mouth.raw('<path d="M%d,39 L%d,49" stroke="%s" stroke-width="1.3"/>' % (x + 1, x + 1, INK))
    eyes = fig.part("eyes")
    eyes.eye(22, 27, 4.2, 3.8, ORANGE, look=(0.4, 0.3), sclera=EYE_YELLOW, lid=(0.0, -0.45), lid_color="#5A4680",
             brow=1.8, bags="#382A58")
    eyes.eye(44, 27, 4.4, 4.0, ORANGE, look=(-0.2, 0.3), sclera=EYE_YELLOW, lid=(-0.45, 0.1), lid_color="#5A4680",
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
    fig = Figure("flackerer", 60, 76, seed=41, scale=HEALER_SCALE, top=12, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(30, 72, 13, 3.2, 0.3)
    tentacles = fig.part("tentacles")
    for pts in ([(22, 46), (18, 54), (21, 60), (17, 66)], [(28, 48), (27, 56), (30, 62), (27, 68)],
                [(34, 48), (36, 56), (33, 62), (36, 67)], [(40, 45), (44, 52), (42, 58), (46, 63)]):
        tentacles.limb(pts, [6, 4.5, 3, 1], V_SHADE, V_DARK, steps=6)
    arms = fig.part("arms")
    arms.limb([(18, 36), (12, 40), (9, 36)], [4.5, 3.2, 2.6], V_MID, V_SHADE)
    arms.limb([(42, 37), (47, 42), (50, 40)], [4.5, 3.2, 2.6], V_MID, V_SHADE)
    arms.glow(8.5, 34, 9, 9, GREEN, 0.9)
    arms.raw('<path d="M8.5,29.5 L8.5,38.5 M4,34 L13,34" stroke="%s" stroke-width="2.2" stroke-linecap="round"/>' % GREEN_LIGHT)
    flame = fig.part("flame")
    flame.glow(30, 3, 20, 15, GREEN, 0.85)
    flame.stroke([(30, 19), (29.5, 14)], [1.8, 1.2])
    flame.shape([(30, -11), (34, -4), (38.5, 3), (37.5, 10), (33, 15), (27, 15), (22.5, 10), (22, 4), (24.5, -1), (26, 3), (27.5, -4)],
                GREEN, GREEN_SHADE, shift=(1.6, 1.6), rim=False,
                light=[(ellipse_points(29.5, 7, 4, 6, 8), "#B8F59A"), (ellipse_points(29.5, 9, 2.2, 3.6, 8), "#F4FFE8")])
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
    body.glow(38.5, 43, 7, 7, GREEN, 0.6)
    body.raw('<path d="M33.5,41.5 h3.6 v-3.6 h3.2 v3.6 h3.6 v3.2 h-3.6 v3.6 h-3.2 v-3.6 h-3.6 Z" fill="%s" stroke="%s" stroke-width="0.8" transform="rotate(16 38.5 43)"/>'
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
    fig = Figure("motte", 56, 56, seed=53, scale=ENEMY_SCALE, rim=RIM, no_rim=NO_RIM)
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
    fig = Figure("kolbengolem", 160, 162, seed=67, rim=RIM, rim_offset=(2.2, 4.4), no_rim=NO_RIM)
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
    fig = Figure("dimmer", 240, 244, seed=79, rim=RIM, rim_offset=(3.0, 6.0), no_rim=NO_RIM + ("#FFD43B",))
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


MAGENTA = "#E056A0"
MAGENTA_SHADE = "#A23674"
RED = "#E74C3C"
RED_SHADE = "#A8322A"
RED_LIGHT = "#FF8A7A"
WOOD = "#8B6B4A"
WOOD_SHADE = "#5E4630"
WOOD_LIGHT = "#B08A62"
STRAW = "#E8C66A"


def brutsack():
    """Langsamer Brüter: zugebundener Sack mit Zipfel, glühenden Eiern, Warzen, Hängelidern und Sabber."""
    fig = Figure("brutsack", 72, 70, seed=101, scale=ENEMY_SCALE, top=6, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(36, 66, 25, 4.5)
    legs = fig.part("legs")
    for x in (18, 27, 45, 54):
        legs.limb([(x, 58), (x + (-2 if x < 36 else 2), 63), (x + (-3 if x < 36 else 3), 65)], [5, 4, 2.4], V_DARK, V_DEEP, steps=4)
    tip = fig.part("tip")
    tip.shape([(34, 13), (30, 7), (27, 1), (30, -4), (35, -2), (39, 4), (40, 12)], "#5E4A7E", "#3A2C55", shift=(1, 1),
              light=[(ellipse_points(31, 0, 1.5, 3, 8, -20), "#7C66A6")])
    body = fig.part("body")
    outline = [(33, 13), (40, 13), (44, 17), (52, 21), (60, 29), (64, 39), (63, 49), (58, 57), (47, 62), (36, 63),
               (25, 62), (14, 57), (9, 49), (8, 39), (12, 29), (20, 21), (29, 17)]
    eggs = [(16, 44, 5, 6), (56, 44, 5.5, 6.5), (24, 55, 5, 3.6), (48, 55, 5, 3.6), (53, 28, 4, 4.5)]
    details = ['<path d="M18,27 Q24,33 22,40 M50,58 Q54,52 60,52" fill="none" stroke="%s" stroke-width="0.8" opacity="0.7"/>' % INK]
    for x, y, rx, ry in eggs:
        details.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#3A1A10" stroke="%s" stroke-width="0.8"/>' % (x, y, rx + 1.2, ry + 1.2, INK))
        details.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/>' % (x, y, rx, ry, ORANGE))
        details.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/>' % (x - rx * 0.2, y - ry * 0.2, rx * 0.5, ry * 0.45, ORANGE_HOT))
        details.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#5A2410" opacity="0.7"/>' % (x + rx * 0.25, y + ry * 0.2, rx * 0.3, ry * 0.3))
    body.shape(outline, "#5E4A7E", "#3A2C55", shift=(3, 3.2), light=[(blob(24, 26, 9, 6, rng, 10, 0.05), "#7C66A6")],
               gloss=[ellipse_points(21, 24, 3.4, 1.6, 8, -30)], details=details)
    for x, y, rx, ry in eggs:
        body.glow(x, y, rx * 2, ry * 2, ORANGE, 0.45)
    for x, y in ((40, 20), (60, 37), (12, 36), (30, 58)):
        body.raw('<circle cx="%d" cy="%d" r="1.3" fill="#7C66A6" stroke="%s" stroke-width="0.5"/>' % (x, y, INK))
    body.shape([(30, 11.5), (43, 11.5), (43.5, 15.5), (29.5, 15.5)], WOOD, WOOD_SHADE, kind="polygon", shift=(0, 1), rim=False,
               details=['<path d="M33,11 L32,16 M37,11 L36,16 M41,11 L40,16" stroke="%s" stroke-width="0.6"/>' % WOOD_SHADE])
    eyes = fig.part("eyes")
    eyes.eye(28, 31, 4.6, 3.8, ORANGE, look=(0.2, 0.4), sclera=EYE_YELLOW, lid=(-0.1, 0.05), lid_color="#5E4A7E", brow=1.6, bags="#3A2C55")
    eyes.eye(43, 30, 4.8, 4.0, ORANGE, look=(-0.1, 0.4), sclera=EYE_YELLOW, lid=(0.05, -0.15), lid_color="#5E4A7E", brow=1.6, bags="#3A2C55")
    mouth = fig.part("mouth")
    mouth.mouth([(25, 41), (35, 42.5), (46, 40), (44, 45.5), (35, 48), (27, 45.5)], teeth_bottom=2, tooth_size=1.3, tongue=TONGUE)
    mouth.stroke([(44, 44.5), (45, 48), (44.6, 51)], [1.6, 1.4, 1.8], "#B9C7D8", opacity=0.9)
    return fig


def funkendieb():
    """Fliehender Dieb: dürrer Kobold mit Räubermaske, Spitzohren, Ringelschwanz und glühendem Beutesack."""
    fig = Figure("funkendieb", 64, 62, seed=113, scale=ENEMY_SCALE, rim=RIM, no_rim=NO_RIM + ("#C8963E",))
    rng = fig.rng
    fig.ground_shadow(30, 58, 18, 3.8)
    tail = fig.part("tail")
    tail.limb([(22, 44), (12, 47), (5, 41), (7, 33), (12, 33)], [4.5, 3.4, 2.4, 1.6, 0.8], V_SHADE, V_DARK)
    legs = fig.part("legs")
    legs.limb([(26, 47), (20, 53), (14, 55.5)], [4.4, 3.4, 2.6], V_SHADE, V_DARK, steps=5)
    legs.limb([(33, 47), (38, 53), (44, 56)], [4.4, 3.4, 2.6], V_SHADE, V_DARK, steps=5)
    bag = fig.part("bag")
    bag.glow(46, 18, 14, 10, GOLD, 0.6)
    bag.shape(blob(47, 28, 13, 12, rng, 12, 0.06, bumps=((270, 0.12, 30),)), "#C8963E", "#8F6424", shift=(2, 2.2),
              light=[(ellipse_points(42, 23, 5, 3, 8, -20), "#E8BA62")],
              details=['<path d="M50,32 h6 v5 h-6 Z" fill="#A87A34" stroke="%s" stroke-width="0.6"/>' % INK,
                       '<path d="M51,33 l4,3 M55,33 l-4,3" stroke="%s" stroke-width="0.5"/>' % INK])
    for x, y, r in ((42, 16, 2.6), (47, 14.5, 2.4), (51.5, 16.5, 2.2), (45, 12, 1.8)):
        bag.raw('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="0.6"/><circle cx="%s" cy="%s" r="%s" fill="#FFF6C2"/>'
                % (x, y, r, GOLD, INK, x - r * 0.3, y - r * 0.3, r * 0.35))
    bag.stroke([(39, 18), (47, 19.5), (55, 18)], [1.4, 1.6, 1.4], WOOD_SHADE)
    for x, y in ((36, 52), (56, 46), (41, 57)):
        bag.raw('<path d="M%s,%s l1,2.4 l2.4,1 l-2.4,1 l-1,2.4 l-1,-2.4 l-2.4,-1 l2.4,-1 Z" fill="%s" stroke="%s" stroke-width="0.4"/>' % (x, y - 3.4, GOLD, INK))
    body = fig.part("body")
    body.shape([(28, 23), (34, 25), (37, 33), (37, 42), (33, 49), (26, 50), (21, 45), (20, 36), (22, 28)], V_BASE, V_SHADE,
               shift=(1.8, 2), light=[(ellipse_points(25, 31, 3, 5, 8, 10), V_MID)])
    body.limb([(34, 29), (39, 22), (42, 17)], [4.2, 3.4, 3], V_MID, V_SHADE)
    head = fig.part("head")
    head.limb([(21, 17), (13, 10), (8, 4)], [6, 3.6, 0.6], V_MID, V_SHADE)
    head.limb([(33, 15), (38, 8), (43, 3)], [6, 3.6, 0.6], V_MID, V_SHADE)
    head.shape(blob(27, 20, 9.5, 8, rng, 12, 0.04), V_BASE, V_SHADE, shift=(1.6, 1.8),
               light=[(ellipse_points(23, 15, 3.4, 2, 8, -20), V_MID)], gloss=[ellipse_points(22, 14.5, 1.6, 0.9, 6, -20)])
    mask = fig.part("mask")
    mask.limb([(18, 18.5), (11, 22), (6, 20)], [3.4, 2.6, 1.2], V_DEEP, rim=False)
    mask.shape([(17, 16), (37, 15.5), (37.5, 22), (17.5, 22.5)], V_DEEP, ink=False, edge=0.9)
    eyes = fig.part("eyes")
    eyes.eye(23, 19, 3.1, 2.7, GOLD, look=(0.5, 0.1), sclera=EYE_YELLOW, lid=(-0.3, -0.6), lid_color=V_DEEP, brow=1.3)
    eyes.eye(31.5, 19, 3.1, 2.7, GOLD, look=(0.5, 0.1), sclera=EYE_YELLOW, lid=(-0.6, -0.3), lid_color=V_DEEP, brow=1.3)
    mouth = fig.part("mouth")
    mouth.mouth([(22, 25), (27, 26.6), (33, 24.4), (31, 28), (26, 28.4)], teeth_top=2, tooth_size=1.1, edge=1.0)
    return fig


def helmmotte():
    """Robuster Flieger: dicke Pelzmotte mit verbeultem Topfhelm, Sehschlitz, Fühlern durch den Helm und Stummelflügeln."""
    fig = Figure("helmmotte", 64, 62, seed=127, scale=ENEMY_SCALE, top=4, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(32, 58, 15, 3.4, 0.3)
    wings = fig.part("wings")
    left = [(24, 32), (16, 24), (6, 20), (2, 26), (4, 32), (2, 36), (8, 40), (18, 40), (25, 37)]
    for flip in (False, True):
        pts = mirror(left, 32) if flip else left
        cx = 64 - 11 if flip else 11
        wings.shape(pts, "#8B70C0", "#5E4592", shift=(1.6, 1.8), light=[(ellipse_points(cx - 1, 27, 4, 2.4, 8, -15), "#B49BE0")],
                    details=['<circle cx="%s" cy="32" r="3" fill="%s"/><circle cx="%s" cy="32" r="1.6" fill="#E6D8FF"/><circle cx="%s" cy="32" r="0.7" fill="%s"/>'
                             % (cx, V_DARK, cx, cx, V_DARK)])
    body = fig.part("body")
    body.shape(blob(32, 42, 12, 12.5, rng, 22, 0.1), "#6A529C", V_SHADE, shift=(2, 2),
               light=[(ellipse_points(28, 38, 4, 3, 8), "#8B72C4")],
               details=['<path d="M21,44 Q32,48 43,44 M22,49 Q32,53 42,49" fill="none" stroke="%s" stroke-width="1.6"/>' % V_DEEP])
    for x in (25, 30, 35, 40):
        body.limb([(x, 52), (x + (-1 if x < 32 else 1), 56)], [2.4, 1.6], V_DARK, steps=2)
    antennae = fig.part("antennae")
    for flip in (False, True):
        pts = [(25, 12), (19, 4), (13, 0)]
        pts = mirror(pts, 32) if flip else pts
        antennae.stroke(pts, [1.5, 1.1, 0.5], ink=True)
        for i in range(4):
            t = i / 4.0
            x, y = (25 - 12 * t, 12 - 12 * t)
            if flip:
                antennae.stroke([(64 - x, y), (64 - x + 2, y + 1)], [0.7, 0.2], steps=2)
            else:
                antennae.stroke([(x, y), (x - 2, y + 1)], [0.7, 0.2], steps=2)
    helmet = fig.part("helmet")
    helmet.shape([(19, 33), (18.5, 18), (22, 10), (32, 6.5), (42, 10), (45.5, 18), (45, 33), (40, 35.5), (24, 35.5)],
                 METAL, METAL_SHADE, shift=(2.4, 2.4), light=[(ellipse_points(25, 16, 3, 6, 8, 12), METAL_LIGHT)],
                 gloss=[ellipse_points(24.5, 13.5, 1.4, 2.6, 6, 15)],
                 details=['<path d="M32,7 L32,17 M32,26 L32,35" stroke="%s" stroke-width="1"/>' % INK,
                          '<path d="M39,28 q2,-1 3,1" fill="none" stroke="%s" stroke-width="0.8"/>' % INK,
                          '<path d="M38,11 L41,14" stroke="%s" stroke-width="0.7"/>' % METAL_LIGHT])
    for x, y in ((21.5, 30), (42.5, 30), (22, 20), (42, 20)):
        helmet.raw('<circle cx="%s" cy="%s" r="1.1" fill="%s" stroke="%s" stroke-width="0.5"/>' % (x, y, METAL_LIGHT, INK))
    eyes = fig.part("eyes")
    eyes.shape([(21, 19), (43, 19), (43, 25), (21, 25)], "#140C1C", ink=False, edge=1.0, kind="polygon")
    eyes.glow(32, 22, 12, 5, LAVENDER, 0.7)
    eyes.raw('<path d="M24,21 L30,22.6 L30,24 L24,23.2 Z M40,21 L34,22.6 L34,24 L40,23.2 Z" fill="#E9DAFF"/>')
    fig.add_blink("eyes", 27, 22.6, 3.6, 1.4, "#140C1C")
    fig.add_blink("eyes", 37, 22.6, 3.6, 1.4, "#140C1C")
    return fig


def hetzer():
    """Wird schneller: langgestreckter Hetzläufer mit Magenta-Streifen, zurückgelegten Ohren und hängender Zunge."""
    fig = Figure("hetzer", 78, 58, seed=131, scale=ENEMY_SCALE, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(38, 55, 26, 3.8)
    tail = fig.part("tail")
    tail.limb([(18, 30), (9, 25), (3, 27), (1, 31)], [6, 4.4, 2.6, 1], V_SHADE, V_DARK,
              light=[(ellipse_points(6, 26, 2.4, 1, 6, -20), V_MID)])
    tail.stroke([(4.5, 25.5), (2, 29.5)], [2.4, 1.4], MAGENTA)
    legs = fig.part("legs")
    for pts in ([(24, 37), (17, 45), (20, 53)], [(31, 39), (28, 47), (33, 53)], [(51, 37), (57, 45), (55, 53)], [(45, 39), (47, 47), (42, 53)]):
        legs.limb(pts, [6, 4, 2.6], V_SHADE, V_DARK, steps=5)
    body = fig.part("body")
    stripes = "".join('<path d="M%s,21 Q%s,28 %s,36" fill="none" stroke="%s" stroke-width="2.6" stroke-linecap="round"/>' % (x, x + 3, x + 1, MAGENTA)
                      for x in (27, 35, 43))
    body.shape([(16, 30), (24, 24), (36, 22), (48, 23), (56, 27), (58, 34), (52, 40), (38, 42), (24, 41), (16, 37)],
               V_BASE, V_SHADE, shift=(2, 2.4), light=[(ellipse_points(30, 26, 9, 2.5, 8, -4), V_MID)], details=[stripes])
    head = fig.part("head")
    head.limb([(58, 20), (50, 13), (43, 11)], [5.4, 3.4, 0.6], V_MID, V_SHADE)
    head.limb([(63, 19), (58, 10), (52, 6)], [5.4, 3.4, 0.6], V_MID, V_SHADE)
    head.shape(blob(63, 26, 10.5, 8, rng, 12, 0.04, bumps=((10, 0.22, 25),), rotate=-8), V_BASE, V_SHADE, shift=(1.8, 2),
               light=[(ellipse_points(59, 21, 4, 2, 8, -15), V_MID)], gloss=[ellipse_points(58, 20, 1.8, 1, 6, -15)],
               details=['<path d="M57,19 Q61,24 59,30" fill="none" stroke="%s" stroke-width="2.4"/>' % MAGENTA])
    eyes = fig.part("eyes")
    eyes.eye(61, 23.5, 3.2, 3.6, MAGENTA, look=(0.6, 0.2), sclera=EYE_YELLOW, bags=V_SHADE, iris_scale=0.55)
    eyes.eye(67.5, 23, 2.9, 3.3, MAGENTA, look=(0.6, 0.2), sclera=EYE_YELLOW, iris_scale=0.55)
    mouth = fig.part("mouth")
    mouth.mouth([(58, 29.5), (64, 31), (73, 28.5), (70.5, 33.5), (64, 35), (59.5, 33)], teeth_top=4, teeth_bottom=3, edge=1.1)
    mouth.shape([(63, 33), (67, 33), (68, 39), (66, 42), (63.5, 40)], TONGUE, "#A23E66", shift=(0.6, 0.6), ink=False, edge=0.9)
    return fig


def russschuetze():
    """Kreisender Schütze: fliegender Rußball mit Fledermausflügeln, Fliegerbrille und glühendem Blasrohr."""
    fig = Figure("russschuetze", 58, 54, seed=137, scale=ENEMY_SCALE, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(29, 51, 11, 2.6, 0.28)
    wings = fig.part("wings")
    left = [(21, 24), (15, 13), (9, 2), (8, 11), (2, 13), (5, 20), (0.5, 26), (10, 27), (20, 31)]
    for flip in (False, True):
        pts = mirror(left, 29) if flip else left
        wings.shape(pts, V_SHADE, V_DARK, shift=(1.2, 1.4), light=[(ellipse_points(58 - 12 if flip else 12, 14, 3, 4, 8, -30), V_BASE)],
                    details=['<path d="%s" fill="none" stroke="%s" stroke-width="0.9"/>'
                             % ("M21,24 L9,4 M20,27 L3,14 M20,29 L2,26" if not flip else "M37,24 L49,4 M38,27 L55,14 M38,29 L56,26", V_PALE)])
    body = fig.part("body")
    body.limb([(24, 38), (23, 43)], [2.4, 1.6], V_DARK, steps=2)
    body.limb([(32, 38), (33, 43)], [2.4, 1.6], V_DARK, steps=2)
    body.shape(blob(29, 30, 10.5, 10, rng, 20, 0.1), "#4A3D62", "#2E2540", shift=(1.8, 2),
               light=[(ellipse_points(25, 25, 3.4, 2.4, 8, -20), "#685A84")], gloss=[ellipse_points(24, 24, 1.5, 0.9, 6, -20)])
    gun = fig.part("gun")
    gun.glow(53, 38, 7, 7, ORANGE, 0.85)
    gun.limb([(33, 33), (43, 38), (52.5, 38)], [6, 5, 5], METAL_SHADE, "#43474D", rim=False,
             light=[(ellipse_points(41, 34.6, 4, 0.8, 6, 18), METAL)])
    gun.shape(ellipse_points(53, 38, 2.4, 3.2, 10), "#3A0E0A", ink=False, edge=1.0,
              details=['<ellipse cx="53" cy="38" rx="1.6" ry="2.2" fill="%s"/><ellipse cx="53" cy="38" rx="0.8" ry="1.1" fill="%s"/>' % (ORANGE, ORANGE_HOT)])
    eyes = fig.part("eyes")
    for cx in (24.5, 32):
        eyes.raw('<circle cx="%s" cy="27" r="4.3" fill="%s" stroke="%s" stroke-width="1"/>' % (cx, METAL, INK))
    eyes.eye(24.5, 27, 3.1, 3.1, ORANGE, look=(0.5, 0.3), sclera=EYE_YELLOW, lid=(-0.2, -0.5), lid_color="#4A3D62", brow=1.2)
    eyes.eye(32, 27, 3.1, 3.1, ORANGE, look=(0.5, 0.3), sclera=EYE_YELLOW, lid=(-0.5, -0.2), lid_color="#4A3D62", brow=1.2)
    eyes.stroke([(19, 25.5), (17.5, 26.5)], [1.4, 1.2], METAL_SHADE)
    eyes.stroke([(37.5, 25.5), (39.5, 26.5)], [1.4, 1.2], METAL_SHADE)
    return fig


def schattenklotz():
    """Sprinter, schwer: Bison-Klotz mit türkiser Stirnplatte, Schulterpanzern, Ringelhörnern und Nasenring."""
    fig = Figure("schattenklotz", 80, 70, seed=139, scale=ENEMY_SCALE, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(40, 66, 30, 4.8)
    legs = fig.part("legs")
    for x, dx in ((22, -2), (32, -1), (48, 1), (58, 2)):
        legs.limb([(x, 54), (x + dx, 63)], [10, 9], V_DARK, V_DEEP, steps=3)
        legs.shape([(x + dx - 5, 62), (x + dx + 5, 62), (x + dx + 5.5, 65.5), (x + dx - 5.5, 65.5)], V_DEEP, kind="polygon", shift=(0, 0.8))
    body = fig.part("body")
    body.shape(blob(40, 38, 27, 22, rng, 20, 0.05, bumps=((270, 0.12, 40),)), "#4E3A7A", V_DARK, shift=(3.2, 3.4),
               light=[(blob(30, 26, 12, 6, rng, 10, 0.05), "#6A529C")],
               details=['<path d="M16,46 l3,3 M20,50 l3,2 M60,48 l-3,3 M56,52 l-3,2" stroke="%s" stroke-width="0.9"/>' % INK])
    plates = fig.part("plates")
    for flip in (False, True):
        pts = [(13, 34), (22, 24), (26, 37), (16, 43)]
        plates.shape(mirror(pts, 40) if flip else pts, TEAL, TEAL_SHADE, kind="polygon", shift=(1.2, 1.4),
                     light=[(ellipse_points(58 if flip else 20, 29, 2.4, 1.4, 6, -30), TEAL_LIGHT)])
    plates.shape([(27, 24), (53, 24), (56, 38), (40, 45), (24, 38)], TEAL, TEAL_SHADE, kind="polygon", shift=(1.6, 2),
                 light=[(ellipse_points(33, 28, 5, 2, 8, -10), TEAL_LIGHT)],
                 details=['<path d="M44,26 L41,31 L44,34 L41,38" fill="none" stroke="%s" stroke-width="0.9"/>' % INK])
    for x, y in ((30, 27), (50, 27), (40, 41)):
        plates.raw('<circle cx="%s" cy="%s" r="1.3" fill="%s" stroke="%s" stroke-width="0.5"/>' % (x, y, METAL_LIGHT, INK))
    horns = fig.part("horns")
    for flip in (False, True):
        pts = [(27, 28), (16, 21), (7, 26), (8, 35), (13, 37)]
        horns.limb(mirror(pts, 40) if flip else pts, [8, 7, 5, 3, 1.2], BONE, BONE_SHADE,
                   light=[(ellipse_points(72 - 13 if flip else 13, 22, 3, 1.2, 6, -20), "#FFFFFF")])
    face = fig.part("face")
    face.shape(blob(40, 51, 10, 6.5, rng, 12, 0.03), "#6A529C", "#4E3A7A", shift=(1.2, 1.4),
               details=['<ellipse cx="36.5" cy="51" rx="1.6" ry="1.2" fill="%s"/><ellipse cx="43.5" cy="51" rx="1.6" ry="1.2" fill="%s"/>' % (V_DEEP, V_DEEP)])
    face.raw('<circle cx="40" cy="56.5" r="3.2" fill="none" stroke="%s" stroke-width="2.6"/><circle cx="40" cy="56.5" r="3.2" fill="none" stroke="%s" stroke-width="1.4"/>' % (INK, METAL_LIGHT))
    eyes = fig.part("eyes")
    eyes.eye(32.5, 44, 3.2, 2.6, "#FF6B5B", look=(0.3, 0.1), sclera=EYE_YELLOW, lid=(-0.6, 0.15), lid_color="#4E3A7A", brow=1.6, iris_scale=0.7)
    eyes.eye(47.5, 44, 3.2, 2.6, "#FF6B5B", look=(-0.3, 0.1), sclera=EYE_YELLOW, lid=(0.15, -0.6), lid_color="#4E3A7A", brow=1.6, iris_scale=0.7)
    return fig


def verstaerker():
    """Buffer: kleiner Wicht mit großem rotem Grammophon-Trichter, Antenne mit rotem Licht und Schallringen."""
    fig = Figure("verstaerker", 62, 70, seed=149, scale=ENEMY_SCALE, top=8, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(28, 66, 15, 3.6)
    antenna = fig.part("antenna")
    antenna.stroke([(20, 46), (15, 24), (12, 4)], [2.4, 1.8, 1.4], METAL_SHADE, ink=True)
    antenna.glow(12, 0, 9, 9, RED, 0.85)
    antenna.shape(ellipse_points(12, 0.5, 3.6, 3.6, 10), RED, RED_SHADE, shift=(0.8, 0.8), light=[(ellipse_points(11, -0.6, 1.4, 1.2, 6), "#FFD2CC")])
    waves = fig.part("waves")
    for r, op in ((22, 0.9), (28, 0.6)):
        waves.raw('<path d="M%s,%s A%s,%s 0 0 1 %s,%s" fill="none" stroke="%s" stroke-width="2.2" stroke-linecap="round" opacity="%s"/>'
                  % (40 + r * 0.55, 18 - r * 0.6, r * 0.7, r * 0.7, 40 + r * 0.75, 18 + r * 0.1, RED, op))
    horn = fig.part("horn")
    horn.limb([(29, 44), (31, 36), (34, 28)], [6, 6.5, 8], "#C9A35A", "#8F6E30", rim=False)
    horn.shape([(31, 30), (34, 22), (38, 12), (44, 4), (55, 4), (58, 11), (54, 20), (44, 26), (36, 32)], RED, RED_SHADE, shift=(2, 2.2),
               light=[(ellipse_points(41, 13, 2, 6, 8, 30), RED_LIGHT)])
    horn.shape(ellipse_points(50.5, 9, 7, 4.4, 12, 25), "#5A1410", ink=False, edge=1.1,
               details=['<ellipse cx="50.5" cy="9.5" rx="4" ry="2.4" fill="#2A0806" transform="rotate(25 50.5 9.5)"/>'])
    body = fig.part("body")
    body.limb([(23, 59), (21, 64)], [3.6, 2.6], V_DARK, steps=2)
    body.limb([(33, 59), (35, 64)], [3.6, 2.6], V_DARK, steps=2)
    body.shape(blob(28, 51, 12.5, 10.5, rng, 14, 0.04), V_BASE, V_SHADE, shift=(2, 2.2),
               light=[(ellipse_points(23, 46, 4, 2.4, 8, -20), V_MID)], gloss=[ellipse_points(22, 45, 1.8, 1, 6, -20)],
               details=['<path d="M18,57 Q28,61 38,57" fill="none" stroke="%s" stroke-width="2" opacity="0.9"/>' % RED])
    body.limb([(17, 50), (11, 46), (9, 41)], [3.4, 2.6, 2.2], V_MID, V_SHADE)
    eyes = fig.part("eyes")
    eyes.eye(24, 48, 3.4, 3.8, RED, look=(0.4, -0.3), sclera=EYE_YELLOW, iris_scale=0.6, bags=V_SHADE)
    eyes.eye(32, 47.5, 3.2, 3.6, RED, look=(0.4, -0.3), sclera=EYE_YELLOW, iris_scale=0.6)
    mouth = fig.part("mouth")
    mouth.mouth(ellipse_points(28.5, 55, 3.4, 2.6, 10), teeth_top=2, tooth_size=0.9, edge=1.0)
    return fig


def training_dummy():
    """Trainings-Dummy (kein Gegner im Kampf): Strohsack am Pfahl mit Querholz, Zielscheibe, Kreuz- und Knopfauge."""
    fig = Figure("training_dummy", 56, 72, seed=151)
    rng = fig.rng
    fig.ground_shadow(28, 69, 13, 3)
    post = fig.part("post")
    post.shape([(25, 44), (31, 44), (31.5, 70), (24.5, 70)], WOOD, WOOD_SHADE, kind="polygon", shift=(1.6, 0),
               light=[([(25.5, 44), (27, 44), (27, 70), (25.5, 70)], WOOD_LIGHT)])
    post.limb([(5, 34), (28, 33), (51, 32)], [5, 5, 5], WOOD, WOOD_SHADE, steps=3)
    for x, y, sign in ((5, 34, -1), (51, 32, 1)):
        for dy in (-2.4, 0, 2.4):
            post.stroke([(x, y + dy * 0.4), (x + sign * 4.5, y + dy)], [1.4, 0.3], STRAW, steps=2)
    body = fig.part("body")
    target = ('<circle cx="28" cy="38" r="8" fill="%s"/><circle cx="28" cy="38" r="5.4" fill="#F4ECD2"/><circle cx="28" cy="38" r="2.8" fill="%s"/>'
              % (RED, RED))
    body.shape(blob(28, 31, 15.5, 18.5, rng, 14, 0.04), "#C9A877", "#9C7E52", shift=(2.2, 2.4),
               light=[(ellipse_points(22, 22, 5, 4, 8, -20), "#E3C796")],
               details=[target, '<path d="M28,13 L28,24 M28,48 L28,50" stroke="%s" stroke-width="0.8" stroke-dasharray="1.6 1.2"/>' % INK,
                        '<path d="M37,43 h6 v6 h-6 Z" fill="#A8885A" stroke="%s" stroke-width="0.6"/>' % INK])
    for dx in (-5, -2, 1, 4):
        body.stroke([(28 + dx, 13.5), (28 + dx * 1.6, 7.5)], [1.6, 0.4], STRAW, steps=2)
    face = fig.part("face")
    face.raw('<path d="M18.5,20 L23.5,25 M23.5,20 L18.5,25" stroke="%s" stroke-width="1.6" stroke-linecap="round"/>' % INK)
    face.raw('<circle cx="34" cy="22.5" r="3.2" fill="#7A2E2A" stroke="%s" stroke-width="1"/>' % INK)
    face.raw("".join('<circle cx="%s" cy="%s" r="0.55" fill="%s"/>' % (34 + dx, 22.5 + dy, "#F4ECD2") for dx, dy in ((-0.9, -0.9), (0.9, -0.9), (-0.9, 0.9), (0.9, 0.9))))
    face.raw('<path d="M21,29 Q27,32 33,29" fill="none" stroke="%s" stroke-width="1.1"/>' % INK)
    face.raw("".join('<path d="M%s,%s l0,2.2" stroke="%s" stroke-width="0.8"/>' % (x, 29.3 + (1.2 if 24 < x < 31 else 0.5), INK) for x in (23, 26, 29, 32)))
    return fig


WEB_GLOW = "#D9A8FF"
VOID = "#2A1D40"
VOID_SHADE = "#170F26"
VOID_LIGHT = "#44306A"
BLOOD = "#FF5C6A"


def _star(cx, cy, r, color):
    return ('<path d="M%s,%s L%s,%s L%s,%s L%s,%s L%s,%s L%s,%s L%s,%s L%s,%s Z" fill="%s"/>'
            % (f2(cx), f2(cy - r), f2(cx + r * 0.25), f2(cy - r * 0.25), f2(cx + r), f2(cy), f2(cx + r * 0.25), f2(cy + r * 0.25),
               f2(cx), f2(cy + r), f2(cx - r * 0.25), f2(cy + r * 0.25), f2(cx - r), f2(cy), f2(cx - r * 0.25), f2(cy - r * 0.25), color))


def russmutter():
    """Elite: Ofen-Matrone mit drei Schornsteinen als Krone, Schürze, Ofengitter-Maul, drei Augen und Rußkindern."""
    fig = Figure("russmutter", 160, 160, seed=163, top=16, rim=RIM, rim_offset=(2.2, 4.4), no_rim=NO_RIM + ("#5E5048",))
    rng = fig.rng
    fig.ground_shadow(80, 155, 56, 7)
    smoke = fig.part("smoke")
    for cx, cy, r in ((36, -2, 7), (80, -8, 8), (126, -2, 7), (46, -10, 5), (90, -14, 5.5)):
        smoke.shape(blob(cx, cy, r, r * 0.85, rng, 10, 0.1), "#4A4152", "#3B3443", shift=(1, 1.2), edge=1.2, rim=False,
                    light=[(ellipse_points(cx - r * 0.3, cy - r * 0.35, r * 0.4, r * 0.25, 8), "#6A6274")])
    feet = fig.part("feet")
    for x in (58, 102):
        feet.shape(blob(x, 152, 13, 6, rng, 10, 0.05), V_DARK, V_DEEP, shift=(1.4, 1.4))
    chimneys = fig.part("chimneys")
    for base_x, top_x, top_y in ((50, 38, 8), (80, 80, 2), (110, 124, 8)):
        dx = top_x - base_x
        chimneys.shape([(base_x - 8, 42), (top_x - 7, top_y), (top_x + 7, top_y), (base_x + 8, 42)], METAL_SHADE, "#43474D",
                       kind="polygon", shift=(2, 0), light=[(ellipse_points((base_x + top_x) / 2 - 3, (42 + top_y) / 2, 1.8, 12, 8, -dx * 0.8), METAL)],
                       details=['<path d="M%s,%s L%s,%s" stroke="%s" stroke-width="1.2"/>' % (base_x - 8 + dx * 0.4, 42 - (42 - top_y) * 0.4, base_x + 8 + dx * 0.4, 42 - (42 - top_y) * 0.4, INK)])
        chimneys.shape(blob(top_x, top_y, 10, 3.6, rng, 12, 0.03), METAL, METAL_SHADE, shift=(1, 1.2),
                       light=[(ellipse_points(top_x - 4, top_y - 1, 3.4, 1, 8), METAL_LIGHT)])
        chimneys.glow(top_x, top_y, 9, 5, ORANGE, 0.85)
        chimneys.raw('<ellipse cx="%s" cy="%s" rx="7" ry="2" fill="#1A1016"/><ellipse cx="%s" cy="%s" rx="4" ry="1.2" fill="%s"/>' % (top_x, top_y, top_x + 0.6, top_y + 0.2, ORANGE))
    arms = fig.part("arms")
    for flip in (False, True):
        def m(pts):
            return mirror(pts, 80) if flip else pts
        arms.limb(m([(26, 88), (10, 110), (10, 134)]), [14, 10, 8], "#5A4680", "#382A58",
                  light=[(m(ellipse_points(16, 100, 2.4, 7, 8, 35)), "#7460A0")])
        for dx, dy in ((-7, 8), (-1, 11), (5, 9)):
            arms.limb(m([(10, 134), (10 + dx * 0.6, 134 + dy * 0.6), (10 + dx, 134 + dy)]), [3.8, 2.8, 0.7], BONE, BONE_SHADE, steps=3)
    body = fig.part("body")
    outline = [(80, 30), (104, 34), (124, 48), (138, 72), (144, 100), (140, 126), (126, 143), (104, 152), (80, 154),
               (56, 152), (34, 143), (20, 126), (16, 100), (22, 72), (36, 48), (56, 34)]
    body.shape(outline, "#5A4680", "#382A58", shift=(5, 5.5), light=[(blob(56, 62, 22, 15, rng, 10, 0.05), "#7460A0")],
               gloss=[ellipse_points(48, 54, 7, 3, 8, -30)],
               details=['<ellipse cx="128" cy="84" rx="6" ry="9" fill="%s" opacity="0.6"/>' % SOOT])
    body.glow(124, 112, 12, 14, ORANGE, 0.5)
    body.stroke([(126, 100), (121, 108), (127, 114), (122, 122)], [2.4, 2.2, 1.8, 0.5], ORANGE)
    body.stroke([(30, 104), (35, 110), (31, 116)], [2, 1.6, 0.4], ORANGE)
    apron = fig.part("apron")
    apron.shape([(48, 108), (112, 108), (120, 146), (80, 152), (40, 146)], "#5E5048", "#3E342E", kind="polygon", shift=(2, 2),
                light=[([(50, 109), (110, 109), (110, 112), (50, 112)], "#7A6A5E")],
                details=['<ellipse cx="62" cy="132" rx="7" ry="4" fill="%s" opacity="0.8"/>' % SOOT,
                         '<path d="M90,124 h14 v12 h-14 Z" fill="#4E423A" stroke="%s" stroke-width="0.9"/>' % INK,
                         '<path d="M92,124 l2,-2 M98,124 l1,-2" stroke="%s" stroke-width="0.8"/>' % INK,
                         '<path d="M70,140 l4,3 M74,140 l-4,3" stroke="%s" stroke-width="0.8"/>' % INK])
    apron.stroke([(48, 108), (40, 96), (36, 82)], [2.6, 2.4, 2.2], "#3E342E")
    apron.stroke([(112, 108), (120, 96), (124, 82)], [2.6, 2.4, 2.2], "#3E342E")
    mouth = fig.part("mouth")
    mouth.glow(80, 92, 30, 16, ORANGE, 0.8)
    mouth.mouth([(56, 86), (80, 89), (104, 86), (102, 100), (80, 104), (58, 100)], inner="#4A1206", teeth_top=6, teeth_bottom=5,
                fangs=True, tooth_size=1.1, edge=1.6)
    mouth.raw('<ellipse cx="80" cy="96" rx="15" ry="4.6" fill="%s"/><ellipse cx="80" cy="96.6" rx="8" ry="2.2" fill="%s"/>' % (ORANGE, ORANGE_HOT))
    eyes = fig.part("eyes")
    eyes.eye(60, 68, 10, 8.6, ORANGE, look=(0.3, 0.4), sclera=EYE_YELLOW, lid=(-0.7, 0.05), lid_color="#5A4680", brow=3.4, bags="#382A58", edge=1.6)
    eyes.eye(100, 68, 10, 8.6, ORANGE, look=(-0.3, 0.4), sclera=EYE_YELLOW, lid=(0.05, -0.7), lid_color="#5A4680", brow=3.4, bags="#382A58", edge=1.6)
    eyes.eye(80, 52, 6, 6, ORANGE, look=(0, 0.4), sclera=EYE_YELLOW, edge=1.4)
    kids = fig.part("kids")
    for cx, cy, r in ((30, 60, 8), (134, 58, 8.5), (118, 40, 6.5)):
        kids.shape(blob(cx, cy, r, r * 0.95, rng, 16, 0.1), "#4A3D62", "#2E2540", shift=(1.2, 1.4),
                   light=[(ellipse_points(cx - r * 0.35, cy - r * 0.4, r * 0.35, r * 0.22, 6, -20), "#685A84")])
        kids.eye(cx - r * 0.32, cy - r * 0.05, r * 0.3, r * 0.34, ORANGE, sclera=EYE_YELLOW, edge=0.8, iris_scale=0.6)
        kids.eye(cx + r * 0.32, cy - r * 0.05, r * 0.3, r * 0.34, ORANGE, sclera=EYE_YELLOW, edge=0.8, iris_scale=0.6)
    return fig


def schattenweber():
    """Elite: Spinne mit acht Stachelbeinen, glühendem Netzmuster, acht Augen, Giftklauen und eingesponnener Motte."""
    fig = Figure("schattenweber", 150, 144, seed=173, rim=RIM, rim_offset=(1.8, 3.6), no_rim=NO_RIM + ("#E4DCEE",))
    rng = fig.rng
    fig.ground_shadow(75, 138, 56, 6)
    legs = fig.part("legs")
    left = [[(62, 70), (40, 42), (22, 44), (8, 68)], [(60, 76), (34, 58), (14, 74), (6, 100)],
            [(62, 84), (36, 84), (22, 104), (18, 128)], [(66, 90), (50, 104), (42, 122), (40, 138)]]
    for leg in left:
        for pts in (leg, mirror(leg, 75)):
            legs.limb(pts, [8, 6.5, 4.5, 1.4], V_DARK, V_DEEP, steps=6, light=[(ellipse_points(pts[1][0], pts[1][1] - 1.5, 4, 1.4, 6), V_SHADE)])
            for t in (0.35, 0.65):
                p = (pts[1][0] + (pts[2][0] - pts[1][0]) * t, pts[1][1] + (pts[2][1] - pts[1][1]) * t)
                legs.stroke([p, (p[0] + (3 if pts[2][0] > 75 else -3) * 0.5, p[1] - 4)], [1.4, 0.2], V_DEEP, steps=2)
    thread = fig.part("thread")
    thread.raw('<path d="M130,46 Q131,70 132,88" fill="none" stroke="#E4DCEE" stroke-width="1" opacity="0.85"/>')
    thread.shape([(132, 88), (137, 92), (138, 102), (134, 110), (129, 104), (128, 93)], "#E4DCEE", "#B6A9C8", shift=(1.4, 1.4),
                 details=['<path d="M128,95 L138,93 M128,100 L138,98 M129,105 L137,103" stroke="#9C8EB2" stroke-width="0.8"/>',
                          '<path d="M127,95 L122,93 M138,96 L143,94" stroke="%s" stroke-width="1"/>' % V_PALE])
    thread.eye(133, 96, 1.6, 1.6, LAVENDER, sclera=EYE_WHITE, edge=0.6, iris_scale=0.6)
    abdomen = fig.part("abdomen")
    web = []
    for i in range(10):
        a = 2 * math.pi * i / 10
        web.append('<path d="M75,46 L%s,%s" stroke="%s" stroke-width="1.1" opacity="0.8"/>' % (f2(75 + 34 * math.cos(a)), f2(46 + 30 * math.sin(a)), WEB_GLOW))
    for r in (9, 17, 25):
        pts = [(75 + r * math.cos(2 * math.pi * i / 10) * 1.1, 46 + r * math.sin(2 * math.pi * i / 10)) for i in range(10)]
        web.append('<path d="%s" fill="none" stroke="%s" stroke-width="1" opacity="0.75"/>' % (smooth_poly(pts), WEB_GLOW))
    abdomen.glow(75, 46, 34, 30, "#9B59B6", 0.45)
    abdomen.shape(blob(75, 46, 31, 27, rng, 18, 0.03), "#4A3570", V_DARK, shift=(4, 4.4),
                  light=[(ellipse_points(64, 36, 10, 6, 8, -25), "#634894")], gloss=[ellipse_points(60, 32, 4.4, 2, 8, -30)],
                  details=["".join(web)])
    body = fig.part("body")
    body.limb([(70, 98), (66, 106), (67, 112)], [6, 4.4, 1], BONE, BONE_SHADE, steps=4)
    body.limb([(80, 98), (84, 106), (83, 112)], [6, 4.4, 1], BONE, BONE_SHADE, steps=4)
    body.stroke([(67, 112), (67.2, 116)], [1.4, 1.8], "#9BE36A", opacity=0.9)
    body.shape(blob(75, 84, 22, 17, rng, 14, 0.04), V_BASE, V_SHADE, shift=(2.6, 2.8),
               light=[(ellipse_points(67, 77, 7, 3.4, 8, -20), V_MID)])
    eyes = fig.part("eyes")
    for cx, cy, r in ((66, 82, 5.4), (84, 82, 5.4)):
        eyes.eye(cx, cy, r, r * 1.05, "#E056A0", look=(0, 0.4), sclera=EYE_YELLOW, glow="#D98BFF", edge=1.3, iris_scale=0.7)
    for cx, cy, r in ((58, 74, 3.2), (92, 74, 3.2), (68, 72, 2.6), (82, 72, 2.6), (60, 89, 2.2), (90, 89, 2.2)):
        eyes.eye(cx, cy, r, r, "#E056A0", sclera=EYE_YELLOW, edge=0.9, iris_scale=0.7)
    return fig


def finsternis():
    """Boss: wabernde Schattenwolke mit Dornenkrone, Sternen im Inneren, vielen roten Augen, Sichelmaul und Schattenarmen."""
    fig = Figure("finsternis", 260, 240, seed=181, top=24, rim="#B9A2EE", rim_offset=(3.0, 6.0), no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(130, 232, 100, 9)
    aura = fig.part("aura")
    aura.glow(130, 124, 128, 118, "#7A2E8C", 0.55)
    arms = fig.part("arms")
    left = [[(70, 92), (36, 64), (18, 34), (26, 12)], [(52, 128), (22, 134), (6, 120)], [(76, 178), (44, 204), (16, 214)]]
    for arm in left:
        for pts in (arm, mirror(arm, 130)):
            arms.limb(pts, [24, 16, 9, 3], VOID, VOID_SHADE, steps=8, light=[(ellipse_points(pts[1][0], pts[1][1] - 4, 7, 2.4, 8), VOID_LIGHT)])
            tip = pts[-1]
            prev = pts[-2]
            dx, dy = tip[0] - prev[0], tip[1] - prev[1]
            length = math.hypot(dx, dy) or 1.0
            ux, uy = dx / length, dy / length
            for angle in (-0.6, 0.0, 0.6):
                ca, sa = math.cos(angle), math.sin(angle)
                vx, vy = ux * ca - uy * sa, ux * sa + uy * ca
                arms.limb([tip, (tip[0] + vx * 5, tip[1] + vy * 5), (tip[0] + vx * 10, tip[1] + vy * 10)], [3.4, 2.4, 0.5], BONE, BONE_SHADE, steps=3)
    crown = fig.part("crown")
    for i in range(7):
        a = math.radians(220 + i * 100 / 6.0)
        bx, by = 130 + 84 * math.cos(a), 124 + 78 * math.sin(a)
        length = 46 if i % 2 == 0 else 32
        tx, ty = 130 + (84 + length) * math.cos(a), 124 + (78 + length) * math.sin(a)
        crown.limb([(bx, by), ((bx + tx) / 2 + 3, (by + ty) / 2), (tx, ty)], [18, 9, 0.8], VOID_LIGHT, VOID_SHADE, steps=4,
                   light=[(ellipse_points((bx + tx) / 2, (by + ty) / 2, 2, 6, 6, math.degrees(a) + 90), "#6A4E96")])
    body = fig.part("body")
    bumps = tuple((a, 0.1, 13) for a in (195, 235, 275, 305, 340, 15, 50, 90, 130, 160))
    stars = "".join(_star(x, y, r, "#E8DEFF") for x, y, r in
                    ((70, 100, 3), (196, 104, 2.6), (90, 190, 2.4), (176, 186, 3), (150, 62, 2.2), (54, 156, 2), (206, 150, 2.4), (110, 60, 1.8)))
    body.shape(blob(130, 126, 92, 84, rng, 28, 0.04, bumps=bumps), VOID, VOID_SHADE, shift=(6, 7),
               light=[(blob(104, 96, 48, 34, rng, 12, 0.06), VOID_LIGHT)], gloss=[ellipse_points(86, 76, 12, 4, 8, -30)],
               details=[stars, '<ellipse cx="130" cy="134" rx="60" ry="44" fill="#5A1E4A" opacity="0.35"/>'])
    eyes = fig.part("eyes")
    eyes.eye(106, 112, 16, 12, BLOOD, look=(0.3, 0.4), sclera="#FFE6C8", lid=(-0.9, -0.05), lid_color=VOID, brow=5, glow=BLOOD, slit=True, edge=2, iris_scale=0.7)
    eyes.eye(154, 112, 16, 12, BLOOD, look=(-0.3, 0.4), sclera="#FFE6C8", lid=(-0.05, -0.9), lid_color=VOID, brow=5, glow=BLOOD, slit=True, edge=2, iris_scale=0.7)
    for cx, cy, r, lid in ((82, 84, 6.4, None), (178, 88, 7.2, (-0.3, 0.2)), (130, 72, 8.4, None), (68, 138, 5.2, (0.1, 0.1)),
                           (192, 138, 5.6, None), (104, 64, 4.4, None), (158, 64, 4.8, (0.0, -0.3))):
        eyes.eye(cx, cy, r, r * 0.9, BLOOD, look=(0, 0.4), sclera="#FFE6C8", lid=lid, lid_color=VOID, brow=1.8 if lid else None,
                 glow=BLOOD, slit=True, edge=1.4, iris_scale=0.68)
    mouth = fig.part("mouth")
    mouth.glow(130, 156, 46, 18, "#C0306A", 0.6)
    mouth.mouth([(86, 144), (108, 154), (130, 157), (152, 154), (174, 143), (168, 162), (150, 174), (130, 178), (110, 174), (92, 162)],
                inner="#24060F", teeth_top=10, teeth_bottom=8, fangs=True, tongue="#B83A6A", tooth_size=1.0, edge=2)
    return fig


FIGURES = [standardbirne, schattenling, rammkaefer, russspucker, flackerer, motte, kolbengolem, dimmer,
           brutsack, funkendieb, helmmotte, hetzer, russschuetze, schattenklotz, verstaerker, training_dummy,
           russmutter, schattenweber, finsternis] + figures_characters.CHARACTERS + figures_characters2.CHARACTERS + figures_weapons.WEAPONS
FIGURES += figures_items.ITEMS + figures_pets.PETS + figures_pets.STRUCTURES
FIGURES += figures_ui.STATS + figures_ui.BADGES + figures_ui.SYMBOLS
FIGURES += figures_fx.PICKUPS + figures_fx.WORLD + figures_fx.FX
FIGURES += figures_enemies.ENEMIES


# Ablageort im Projekt je Figur (art/<ordner>/<name>.svg, Animationsbilder in art/<ordner>/anim/).
FOLDER = {"standardbirne": "characters"}
FOLDER.update({make.__name__: "characters" for make in figures_characters.CHARACTERS + figures_characters2.CHARACTERS})
# Waffen, Items, Begleiter und Bauten nach Erzeugerfunktion, weil Item-Icons und Bauten gleich heißen (flammenturm ...).
FOLDER_BY_MAKE = {make: "weapons" for make in figures_weapons.WEAPONS}
FOLDER_BY_MAKE.update({make: "items" for make in figures_items.ITEMS})
FOLDER_BY_MAKE.update({make: "pets" for make in figures_pets.PETS})
FOLDER_BY_MAKE.update({make: "world" for make in figures_pets.STRUCTURES})
FOLDER_BY_MAKE.update({make: "ui/stats" for make in figures_ui.STATS})
FOLDER_BY_MAKE.update({make: "achievements" for make in figures_ui.BADGES})
FOLDER_BY_MAKE.update({make: "ui" for make in figures_ui.SYMBOLS})
FOLDER_BY_MAKE.update({make: "pickups" for make in figures_fx.PICKUPS})
FOLDER_BY_MAKE.update({make: "world" for make in figures_fx.WORLD})
FOLDER_BY_MAKE.update({make: "fx" for make in figures_fx.FX})
# Ordner ohne Animation (reine Icons bzw. Waffen).
STILL_FOLDERS = ("weapons", "items", "ui", "ui/stats", "achievements", "pickups", "fx")
# Ordner ohne eigene Resource je Grafik (Interface): nichts zu verknüpfen.
UNLINKED_FOLDERS = ("ui", "ui/stats", "achievements", "pickups", "fx")
# Lidfarbe für Augen ohne eigenes Lid (Blinzel-Bild).
BLINK_COLOR = {
    "schattenling": V_BASE, "rammkaefer": V_DARK, "russspucker": "#5A4680", "flackerer": "#6A4F9C",
    "kolbengolem": V_SHADE, "dimmer": V_BASE, "hetzer": V_BASE, "verstaerker": V_BASE,
    "russmutter": "#5A4680", "schattenweber": V_BASE, "finsternis": VOID,
}
# Zweites Bild für leichte Bewegung: Teil -> SVG-Transform (wechselt im Takt mit dem Grundbild).
WOBBLE = {
    "schattenling": {"arms": "translate(0 -1.4)", "horns": "rotate(-2.5 30 30)"},
    "rammkaefer": {"legs": "translate(0 -1.1)", "horn": "rotate(2 35 39)"},
    "russspucker": {"smoke": "translate(1.6 -2.2)", "legs": "translate(0 -0.8)"},
    "flackerer": {"tentacles": "translate(30 46) skewX(7) translate(-30 -46)", "flame": "translate(30 15) scale(0.9 1.1) translate(-30 -15)"},
    "motte": {"wings": "translate(28 0) scale(0.82 1) translate(-28 0)"},
    "kolbengolem": {"cables": "translate(0 2)", "arms": "translate(0 -1.5)"},
    "dimmer": {"tentacles": "translate(120 170) skewX(5) translate(-120 -170)", "arms": "translate(0 -3)"},
    "standardbirne": {"scarf": "translate(51 64) skewY(-6) translate(-51 -64)"},
    "brutsack": {"tip": "rotate(-7 36 13)", "legs": "translate(0 -0.8)"},
    "funkendieb": {"tail": "rotate(9 22 44)", "legs": "translate(1 -1)"},
    "helmmotte": {"wings": "translate(32 0) scale(0.84 1) translate(-32 0)", "antennae": "rotate(-3 32 12)"},
    "hetzer": {"legs": "translate(1.6 -0.8)", "tail": "rotate(-9 18 30)"},
    "russschuetze": {"wings": "translate(29 0) scale(0.78 1) translate(-29 0)"},
    "schattenklotz": {"legs": "translate(0 -1)"},
    "verstaerker": {"waves": "translate(2 -2)", "antenna": "rotate(-3 20 46)"},
    "russmutter": {"smoke": "translate(2 -3)", "kids": "translate(0 -1.6)"},
    "schattenweber": {"legs": "translate(0 -1.4)", "thread": "rotate(4 130 46)"},
    "finsternis": {"arms": "translate(130 124) scale(1.04 0.97) translate(-130 -124)", "crown": "translate(0 -1.5)"},
}
WOBBLE.update(figures_characters.WOBBLE)
WOBBLE.update(figures_characters2.WOBBLE)
WOBBLE.update(figures_enemies.WOBBLE)
BLINK_COLOR.update(figures_enemies.BLINK_COLOR)
WOBBLE.update(figures_pets.WOBBLE)


def build(make):
    fig = make()
    fig.blink_color = BLINK_COLOR.get(fig.name)
    fig.wobble = {} if folder_of(make, fig) in STILL_FOLDERS else WOBBLE.get(fig.name, {})
    if fig.name == "standardbirne":
        fig.add_blink("face", 27, 28, 5.8, 8, "#FFE27A")
        fig.add_blink("face", 45, 28, 5.8, 8, "#FFE27A")
    return fig


def folder_of(make, fig):
    return FOLDER_BY_MAKE.get(make) or FOLDER.get(fig.name, "enemies")


def _svg_height(path):
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as handle:
        match = re.search(r'<svg[^>]*\sheight="([0-9.]+)"', handle.read())
    return float(match.group(1)) if match else None


# Resource-Ordner, wenn er vom Grafik-Ordner abweicht (art/world -> data/structures).
DATA_FOLDER = {"world": "structures"}


def link(name, folder, written, old_height):
    """Trägt Animationsbilder und (bei Gegnern einmalig) die bisherige Hitbox-Höhe in die Resource ein."""
    tres = os.path.join("data", DATA_FOLDER.get(folder, folder), name + ".tres")
    if not os.path.exists(tres):
        print("  ohne Resource: %s" % tres)
        return
    with open(tres, encoding="utf-8") as handle:
        text = handle.read()
    head, body = text.split("[resource]", 1)
    props = {}
    for path in written[1:]:
        kind = "blink" if path.endswith("_blink.svg") else "wobble"
        res_path = "res://" + path.replace(os.sep, "/")
        ext_id = "fig_%s" % kind
        if res_path not in head:
            head = re.sub(r'(\[ext_resource [^\n]*\]\n)(?!\[ext_resource)', r'\1[ext_resource type="Texture2D" path="%s" id="%s"]\n' % (res_path, ext_id), head, count=1)
        if kind == "blink":
            props["blink_texture"] = 'ExtResource("%s")' % ext_id
        else:
            props["anim_frames"] = 'Array[Texture2D]([ExtResource("%s")])' % ext_id
    if folder == "enemies" and "hit_height = " not in body and old_height:
        props["hit_height"] = "%s" % (old_height / 2.0)
    lines = [line for line in body.split("\n") if not any(line.startswith(key + " = ") for key in props)]
    out = []
    for line in lines:
        out.append(line)
        if line.startswith("texture = "):
            out.extend("%s = %s" % (key, value) for key, value in sorted(props.items()))
    with open(tres, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(head + "[resource]" + "\n".join(out))


def main(argv):
    """Ohne Ordner: Figuren an ihre Plätze im Spiel (art/enemies bzw. art/characters) samt Animationsbildern und
    Eintrag in die Resources (data/<ordner>/<name>.tres). Mit einem Ordner als Argument: nur Dateien dorthin
    (Prototyp). --parts: zusätzlich jedes Teil einzeln. Weitere Argumente ohne -- und ohne / wählen Figuren aus."""
    out_dir = None
    parts = "--parts" in argv
    only = []
    for arg in argv[1:]:
        if arg.startswith("--"):
            continue
        if "/" in arg or "\\" in arg:
            out_dir = arg
        else:
            only.append(arg)
    count = 0
    for make in FIGURES:
        fig = build(make)
        if only and fig.name not in only:
            continue
        folder_name = folder_of(make, fig)
        folder = os.path.join(out_dir or "art", folder_name)
        target = os.path.join(folder, fig.name + ".svg")
        old_height = _svg_height(target)
        written = fig.write(target, os.path.join(folder, "parts") if parts else None, os.path.join(folder, "anim"))
        if not out_dir and folder_name not in UNLINKED_FOLDERS:
            link(fig.name, folder_name, written, old_height)
        count += 1
    print("%d Figuren geschrieben" % count)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
