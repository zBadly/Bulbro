"""Neue Gegner aus Phase 16, Stufe 2 (Lichtfresser, Funkenfresser, Schirmling, Klecks, Schattenspringer, Teerschnecke,
Rußzwillinge) im Baukasten-Stil. Palette wie in make_figures.py: Violett-Grundton, eine Akzentfarbe je Verhalten.
"""

import math

from figure_kit import INK, Figure, blob, ellipse_points, mirror

V_DEEP = "#1F1530"
V_DARK = "#2E2147"
V_SHADE = "#3D2C60"
V_BASE = "#58408A"
V_MID = "#6F55A6"
V_LIGHT = "#8C72C4"
V_PALE = "#B7A0E6"
SOOT = "#241A2E"
EYE_YELLOW = "#F7E7A6"
AMBER = "#F5B83D"
TONGUE = "#D65A86"
BONE = "#EDE3C8"
METAL = "#8E949B"
METAL_SHADE = "#5E636A"
METAL_LIGHT = "#C9CED3"
GOLD = "#FFD43B"
GOLD_SHADE = "#C8963E"
RIM = "#CDB8F7"
NO_RIM = ("#8E949B", "#5E636A", "#C9CED3", "#EDE3C8", "#E8D9B5", "#1A1220", "#2B2240")
ENEMY_SCALE = 1.15

# Akzente der neuen Rollen
LIGHT_SUCK = "#9FE7FF"      # Lichtfresser: eingesogenes Licht
LIGHT_SUCK_PALE = "#E6FAFF"
SHADE_CLOTH = "#E8D9B5"     # Schirmling: Lampenschirm-Stoff
SHADE_CLOTH_DARK = "#B9A57A"
SHADE_CLOTH_LIGHT = "#FFF4D6"
FRINGE = "#C9A45C"
CRACK = "#FFF3B0"           # Klecks: leuchtender Riss (teilt sich)
INK_BLOB = "#3A2F7A"
INK_BLOB_SHADE = "#241C55"
INK_BLOB_LIGHT = "#5A4CA8"
CLAW = "#EAF2FF"            # Schattenspringer: helle Krallen
TAR = "#3A2E52"             # Teerschnecke: glänzender Teer (heller als der Boden)
TAR_SHADE = "#1F1830"
TAR_SHEEN = "#8F86B8"
BRICK = "#7A5A55"
BRICK_SHADE = "#4E3A38"
BRICK_LIGHT = "#A07C72"
EMBER = "#FF7A59"
CHAIN = "#B388FF"           # Rußzwillinge: Schattenband


def lichtfresser():
    """Saugt Licht: stacheliger Schwamm-Blob mit Saugrüssel; helle Lichtstreifen strömen hinein."""
    fig = Figure("lichtfresser", 64, 62, seed=301, scale=ENEMY_SCALE, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(32, 58, 18, 4)
    spikes = fig.part("spikes")
    for angle, length in ((-150, 12), (-120, 14), (-90, 15), (-60, 14), (-30, 12), (-175, 9), (-5, 9)):
        a = math.radians(angle)
        bx, by = 32 + math.cos(a) * 17, 30 + math.sin(a) * 15
        tx, ty = 32 + math.cos(a) * (17 + length), 30 + math.sin(a) * (15 + length)
        spikes.limb([(bx, by), ((bx + tx) / 2, (by + ty) / 2), (tx, ty)], [6, 3.4, 0.6], V_SHADE, V_DARK)
    body = fig.part("body")
    body.shape(blob(32, 33, 19, 17, rng, 16, 0.08), V_BASE, V_SHADE, shift=(2.4, 2.8),
               light=[(blob(25, 25, 7, 5, rng, 10, 0.05, rotate=-20), V_MID)],
               gloss=[ellipse_points(24, 22, 2.6, 1.4, 8, -25)],
               details=['<circle cx="%s" cy="%s" r="%s" fill="%s" opacity="0.8"/>' % (x, y, r, V_DEEP)
                        for x, y, r in ((40, 26, 1.6), (44, 33, 1.2), (21, 36, 1.4), (37, 42, 1.1), (27, 41, 1.0))])
    streaks = fig.part("streaks")
    for points in (((6, 10), (16, 22), (26, 38)), ((58, 12), (48, 24), (38, 38)), ((3, 34), (14, 37), (27, 41))):
        streaks.stroke(list(points), [2.4, 1.6, 0.4], LIGHT_SUCK, opacity=0.85)
    for x, y, r in ((7, 11, 1.8), (57, 13, 1.6), (4, 34, 1.5)):
        streaks.glow(x, y, r * 3, r * 3, LIGHT_SUCK, 0.7)
        streaks.raw('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, LIGHT_SUCK_PALE))
    trunk = fig.part("trunk")
    trunk.limb([(31, 40), (30, 47), (33, 53)], [9, 7, 7.5], V_MID, V_SHADE)
    trunk.raw('<ellipse cx="33.4" cy="53.6" rx="3.6" ry="2.4" fill="%s" stroke="%s" stroke-width="1"/>' % (TAR, INK))
    trunk.glow(33.4, 53.6, 6, 4, LIGHT_SUCK, 0.6)
    eyes = fig.part("eyes")
    eyes.eye(25, 31, 4.2, 4.6, LIGHT_SUCK, look=(0.2, 0.4), sclera=EYE_YELLOW, lid=(-0.2, -0.5), lid_color=V_BASE, brow=1.6)
    eyes.eye(38, 31, 4.2, 4.6, LIGHT_SUCK, look=(-0.2, 0.4), sclera=EYE_YELLOW, lid=(-0.5, -0.2), lid_color=V_BASE, brow=1.6)
    return fig


def funkenfresser():
    """Frisst Funken: dicker Käfer mit offenem Kiefer und durchscheinendem, golden glühendem Beutelbauch."""
    fig = Figure("funkenfresser", 60, 54, seed=307, scale=ENEMY_SCALE, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(30, 50, 20, 4)
    legs = fig.part("legs")
    for leg in ([(20, 34), (11, 36), (7, 43)], [(23, 40), (14, 45), (12, 51)]):
        for points in (leg, mirror(leg, 30)):
            legs.limb(points, [3.6, 2.8, 1.5], V_DARK, V_DEEP, steps=6)
    belly = fig.part("belly")
    belly.glow(30, 36, 18, 13, GOLD, 0.55)
    belly.shape(blob(30, 35, 16, 13, rng, 14, 0.04), "#E9B949", GOLD_SHADE, shift=(2, 2.2),
                light=[(ellipse_points(25, 31, 6, 4, 8, -20), "#FFE38A")])
    for x, y, r in ((24, 36, 2.2), (31, 39, 2.6), (36, 33, 1.9), (28, 31, 1.6)):
        belly.raw('<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="0.5"/><circle cx="%s" cy="%s" r="%s" fill="#FFF6C2"/>'
                  % (x, y, r, GOLD, INK, x - r * 0.3, y - r * 0.3, r * 0.4))
    shell = fig.part("shell")
    shell.shape([(10, 30), (14, 19), (22, 12), (30, 10), (38, 12), (46, 19), (50, 30), (45, 27), (38, 24), (30, 23),
                 (22, 24), (15, 27)], V_BASE, V_SHADE, shift=(2, 2.4),
                light=[(ellipse_points(22, 17, 6, 2.4, 8, -20), V_MID)], gloss=[ellipse_points(21, 16, 2.6, 1, 6, -25)],
                details=['<path d="M30,10 L30,23" stroke="%s" stroke-width="1.2"/>' % INK])
    head = fig.part("head")
    head.shape(blob(30, 15, 9, 6.5, rng, 12, 0.03), V_DARK, V_DEEP, shift=(1.2, 1.4))
    jaw = fig.part("jaw")
    jaw.limb([(24, 18), (20, 6), (25, 2)], [3.6, 2.6, 0.8], BONE, "#BFB197")
    jaw.limb([(36, 18), (40, 6), (35, 2)], [3.6, 2.6, 0.8], BONE, "#BFB197")
    jaw.mouth([(25, 16), (30, 15), (35, 16), (33, 20), (27, 20)], teeth_top=3, tooth_size=0.8, edge=1.0)
    eyes = fig.part("eyes")
    eyes.eye(25.5, 11.5, 2.6, 2.6, GOLD, look=(0.2, -0.3), sclera=EYE_YELLOW, iris_scale=0.75)
    eyes.eye(34.5, 11.5, 2.6, 2.6, GOLD, look=(-0.2, -0.3), sclera=EYE_YELLOW, iris_scale=0.75)
    return fig


def schirmling():
    """Körper des Schirmlings: gedrungener Schattenkerl mit Lampenfuß-Hals und leerer Fassung auf dem Kopf.
    Den Schirm trägt er als eigenes Teil (schirmling_schirm), das sich zum Spieler dreht."""
    fig = Figure("schirmling", 60, 64, seed=311, scale=ENEMY_SCALE, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(30, 60, 18, 4)
    legs = fig.part("legs")
    legs.limb([(23, 50), (20, 56), (15, 59)], [6, 5, 4], V_SHADE, V_DARK, steps=5)
    legs.limb([(37, 50), (40, 56), (45, 59)], [6, 5, 4], V_SHADE, V_DARK, steps=5)
    body = fig.part("body")
    body.shape(blob(30, 40, 16, 14, rng, 14, 0.05), V_BASE, V_SHADE, shift=(2.2, 2.6),
               light=[(blob(24, 34, 6, 5, rng, 10, 0.05), V_MID)], gloss=[ellipse_points(23, 32, 2.4, 1.3, 8, -25)])
    stand = fig.part("stand")
    stand.limb([(30, 28), (30, 18), (30, 12)], [4, 3.4, 3.4], METAL, METAL_SHADE)
    stand.shape([(24, 12), (36, 12), (35, 4), (25, 4)], METAL, METAL_SHADE, shift=(1, 1.2),
                light=[(ellipse_points(27, 7, 1.4, 2.6, 8), METAL_LIGHT)], kind="polygon",
                details=['<path d="M25,7 H35 M25,9.5 H35" stroke="%s" stroke-width="0.7"/>' % METAL_SHADE])
    arms = fig.part("arms")
    arms.limb([(16, 38), (8, 36), (5, 30)], [5, 4, 3.4], V_MID, V_SHADE)
    arms.limb([(44, 38), (52, 36), (55, 30)], [5, 4, 3.4], V_MID, V_SHADE)
    eyes = fig.part("eyes")
    eyes.eye(24.5, 39, 3.6, 3.2, AMBER, look=(0.3, 0.1), sclera=EYE_YELLOW, lid=(-0.5, -0.1), lid_color=V_BASE, brow=1.6)
    eyes.eye(35.5, 39, 3.6, 3.2, AMBER, look=(0.3, 0.1), sclera=EYE_YELLOW, lid=(-0.1, -0.5), lid_color=V_BASE, brow=1.6)
    mouth = fig.part("mouth")
    mouth.mouth([(25, 46), (30, 47.5), (35, 46), (33, 49.5), (27, 49.5)], teeth_top=2, tooth_size=0.9, edge=1.0)
    return fig


def schirmling_schirm():
    """Der Schirm: gewölbter Lampenschirm-Abschnitt, zeigt nach rechts (Drehung im Spiel), symmetrisch zur
    Waagerechten, mit Falten und Fransen an der Außenkante."""
    fig = Figure("schirmling_schirm", 30, 72, seed=313, scale=ENEMY_SCALE, no_rim=NO_RIM)
    cloth = fig.part("cloth")
    outer = [(9, 2), (17, 8), (23, 20), (25, 36), (23, 52), (17, 64), (9, 70), (6, 64), (11, 52), (13, 36), (11, 20), (6, 8)]
    cloth.shape(outer, SHADE_CLOTH, SHADE_CLOTH_DARK, shift=(-1.6, 1.6),
                light=[(ellipse_points(16, 24, 2.2, 9, 8, -12), SHADE_CLOTH_LIGHT)],
                details=['<path d="M%s,%s Q%s,36 %s,%s" fill="none" stroke="%s" stroke-width="0.8" opacity="0.7"/>'
                         % (x0, y0, xm, x0, 72 - y0, SHADE_CLOTH_DARK) for x0, y0, xm in ((10, 6, 18), (13, 12, 21), (16, 18, 23))])
    fringe = fig.part("fringe")
    for i in range(13):
        y = 8 + i * 4.7
        x = 25 - abs(y - 36) * 0.28
        fringe.stroke([(x - 1, y), (x + 3.2, y + 0.6)], [1.3, 0.5], FRINGE)
    return fig


def _klecks(name, size, seed, eye_scale, crack):
    w, h = size
    fig = Figure(name, w, h, seed=seed, scale=ENEMY_SCALE, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    cx = w / 2.0
    fig.ground_shadow(cx, h - 3, w * 0.36, 3.5)
    drops = fig.part("drops")
    for dx, dy, r in ((-0.42, 0.78, 0.07), (0.46, 0.7, 0.06)):
        drops.shape(blob(cx + dx * w, h * dy, w * r, w * r * 1.1, rng, 8, 0.05), INK_BLOB, INK_BLOB_SHADE, shift=(0.8, 1))
    body = fig.part("body")
    pts = blob(cx, h * 0.55, w * 0.4, h * 0.38, rng, 16, 0.07, bumps=((90, 0.1, 40), (250, 0.12, 30)))
    details = []
    if crack:
        # Riss quer über die Stirn (zeigt die Teilung an), nicht zwischen den Augen
        zig = [(cx - w * 0.3, h * 0.36), (cx - w * 0.15, h * 0.28), (cx - w * 0.04, h * 0.36), (cx + w * 0.08, h * 0.27),
               (cx + w * 0.2, h * 0.34), (cx + w * 0.3, h * 0.29)]
        details.append('<path d="M%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"/>'
                       % (" L".join("%.1f,%.1f" % p for p in zig), CRACK, w * 0.035))
    body.shape(pts, INK_BLOB, INK_BLOB_SHADE, shift=(w * 0.04, w * 0.05),
               light=[(blob(cx - w * 0.15, h * 0.4, w * 0.13, h * 0.1, rng, 10, 0.05), INK_BLOB_LIGHT)],
               gloss=[ellipse_points(cx - w * 0.17, h * 0.36, w * 0.05, h * 0.03, 8, -25),
                      ellipse_points(cx + w * 0.2, h * 0.32, w * 0.025, h * 0.02, 6)], details=details)
    if crack:
        body.glow(cx, h * 0.31, w * 0.34, h * 0.08, CRACK, 0.4)
    eyes = fig.part("eyes")
    eyes.eye(cx - w * 0.14, h * 0.52, w * 0.09 * eye_scale, w * 0.1 * eye_scale, CRACK, look=(0.2, 0.3), sclera=EYE_YELLOW)
    eyes.eye(cx + w * 0.14, h * 0.52, w * 0.09 * eye_scale, w * 0.1 * eye_scale, CRACK, look=(-0.2, 0.3), sclera=EYE_YELLOW)
    mouth = fig.part("mouth")
    mouth.mouth([(cx - w * 0.08, h * 0.7), (cx + w * 0.08, h * 0.7), (cx, h * 0.76)], edge=0.9)
    return fig


def klecks():
    """Großer Tintenklecks mit leuchtendem Riss in der Mitte: zeigt, dass er sich teilt."""
    return _klecks("klecks", (64, 56), 317, 1.0, True)


def klecks_mittel():
    return _klecks("klecks_mittel", (46, 42), 319, 1.05, True)


def klecks_klein():
    return _klecks("klecks_klein", (32, 30), 323, 1.2, False)


def schattenspringer():
    """Teleportiert: dürre, hohe Schattengestalt mit langen hellen Krallen und Rauchschweif statt Beinen."""
    fig = Figure("schattenspringer", 54, 74, seed=331, scale=ENEMY_SCALE, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(27, 70, 12, 3)
    smoke = fig.part("smoke")
    smoke.limb([(27, 50), (24, 58), (29, 64), (25, 70)], [11, 8, 5, 1.2], V_SHADE, V_DARK)
    for x, y, r in ((18, 62, 2.4), (33, 66, 1.8), (21, 69, 1.4)):
        smoke.shape(ellipse_points(x, y, r, r, 8), V_SHADE, ink=False, edge=0.8)
    body = fig.part("body")
    body.shape([(27, 6), (33, 12), (35, 22), (34, 34), (31, 46), (27, 52), (23, 46), (20, 34), (19, 22), (21, 12)],
               V_BASE, V_SHADE, shift=(1.8, 2.2), light=[(ellipse_points(24, 18, 2.6, 6, 8, 8), V_MID)],
               gloss=[ellipse_points(23.5, 14, 1.2, 2.4, 6, 10)])
    ears = fig.part("ears")
    ears.limb([(23, 10), (17, 3), (14, 0)], [4, 2.2, 0.5], V_MID, V_SHADE)
    ears.limb([(31, 10), (37, 3), (40, 0)], [4, 2.2, 0.5], V_MID, V_SHADE)
    arms = fig.part("arms")
    for side in (-1, 1):
        sx = 27 + side * 6
        arm = [(sx, 24), (27 + side * 15, 30), (27 + side * 20, 40)]
        arms.limb(arm, [4, 3, 2.4], V_MID, V_SHADE)
        for k in (-1, 0, 1):
            tip = (27 + side * (24 + k * 3.5), 53 - abs(k) * 2.5)
            arms.limb([(27 + side * 20, 39), (27 + side * (22 + k * 2), 46), tip], [3.4, 2.4, 0.5], CLAW, "#AFC3E0")
    eyes = fig.part("eyes")
    eyes.eye(23.5, 18, 2.6, 2.0, CLAW, sclera=V_DEEP, pupil=None, glint=False, glow=CLAW, iris_scale=0.9)
    eyes.eye(30.5, 18, 2.6, 2.0, CLAW, sclera=V_DEEP, pupil=None, glint=False, glow=CLAW, iris_scale=0.9)
    return fig


def teerschnecke():
    """Hinterlässt Teer: Schnecke aus glänzendem Teer mit einem gemauerten, qualmenden Schornstein als Haus."""
    fig = Figure("teerschnecke", 78, 58, seed=337, scale=ENEMY_SCALE, top=16, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(37, 53, 30, 4)
    foot = fig.part("foot")
    foot.shape([(6, 50), (14, 44), (30, 42), (50, 42), (64, 44), (70, 49), (64, 53), (40, 54), (16, 54)], TAR, TAR_SHADE,
               shift=(1.4, 1.8),
               details=['<path d="M14,48 Q30,46 46,48" fill="none" stroke="%s" stroke-width="1.2" opacity="0.8"/>' % TAR_SHEEN,
                        '<ellipse cx="22" cy="46.5" rx="5" ry="1" fill="#FFFFFF" opacity="0.35"/>'])
    head = fig.part("head")
    head.limb([(60, 46), (64, 36), (66, 28)], [10, 8.5, 8], TAR, TAR_SHADE)
    head.limb([(64, 30), (61, 20), (59, 16)], [2.4, 1.8, 1.4], TAR, TAR_SHADE)
    head.limb([(68, 30), (71, 20), (73, 17)], [2.4, 1.8, 1.4], TAR, TAR_SHADE)
    head.raw('<ellipse cx="62.6" cy="35" rx="1.6" ry="3" fill="#FFFFFF" opacity="0.35"/>')
    shell = fig.part("shell")
    shell.shape([(16, 44), (16, 22), (48, 22), (48, 44)], BRICK, BRICK_SHADE, shift=(2, 2), kind="polygon",
                light=[([(17, 23), (24, 23), (24, 43), (17, 43)], BRICK_LIGHT)],
                details=['<path d="M16,%d H48" stroke="%s" stroke-width="0.9"/>' % (y, INK) for y in (29, 36)] +
                        ['<path d="M%d,%d V%d" stroke="%s" stroke-width="0.9"/>' % (x, y0, y0 + 7, INK)
                         for x, y0 in ((26, 22), (38, 22), (20, 29), (32, 29), (44, 29), (26, 36), (38, 36))])
    shell.shape([(30, 22), (30, 8), (40, 8), (40, 22)], BRICK, BRICK_SHADE, shift=(1.4, 1.4), kind="polygon",
                details=['<path d="M30,15 H40" stroke="%s" stroke-width="0.9"/>' % INK])
    shell.shape([(28, 8), (28, 4), (42, 4), (42, 8)], BRICK_SHADE, kind="polygon")
    shell.raw('<ellipse cx="35" cy="5" rx="5" ry="1.4" fill="%s"/>' % TAR)
    shell.glow(35, 5, 7, 3, EMBER, 0.5)
    smoke = fig.part("smoke")
    for x, y, r in ((34, -1, 4), (39, -6, 5), (33, -11, 4.2)):
        smoke.shape(blob(x, y, r, r * 0.85, rng, 10, 0.08), "#4A3E58", "#2B2240", shift=(0.8, 0.8))
    eyes = fig.part("eyes")
    eyes.eye(59, 18, 2.4, 2.4, EMBER, look=(0.3, 0.2), sclera=EYE_YELLOW, iris_scale=0.7)
    eyes.eye(73, 19, 2.2, 2.2, EMBER, look=(0.3, 0.2), sclera=EYE_YELLOW, iris_scale=0.7)
    return fig


def russzwilling():
    """Ein Rußzwilling: zottelige Rußkugel mit einem großen Auge und einer Fessel mit abgerissener Kette;
    das Paar verbindet im Spiel ein Schattenband."""
    fig = Figure("russzwilling", 56, 56, seed=341, scale=ENEMY_SCALE, rim=RIM, no_rim=NO_RIM)
    rng = fig.rng
    fig.ground_shadow(28, 52, 16, 3.6)
    fluff = fig.part("fluff")
    outline = []
    for i in range(22):
        a = math.tau * i / 22
        r = 19 + (4.2 if i % 2 == 0 else 0) + rng.uniform(-1, 1)
        outline.append((28 + math.cos(a) * r, 29 + math.sin(a) * r * 0.92))
    fluff.shape(outline, SOOT, V_DEEP, shift=(2, 2.4), kind="polygon", rim=RIM,
                light=[(blob(21, 21, 7, 5, rng, 10, 0.06), V_SHADE)])
    body = fig.part("body")
    body.shape(blob(28, 30, 15, 14, rng, 14, 0.05), V_DARK, V_DEEP, shift=(1.8, 2.2),
               light=[(ellipse_points(23, 25, 5, 3.4, 8, -20), V_SHADE)], gloss=[ellipse_points(22, 23, 1.8, 1, 6, -25)])
    shackle = fig.part("shackle")
    shackle.raw('<rect x="38" y="36" width="9" height="6" rx="2" fill="%s" stroke="%s" stroke-width="1.1"/>' % (METAL, INK))
    for i, (x, y) in enumerate(((49, 40), (53, 43), (55.5, 47.5))):
        shackle.raw('<ellipse cx="%s" cy="%s" rx="2.6" ry="1.7" transform="rotate(%d %s %s)" fill="none" stroke="%s" stroke-width="1.6"/>'
                    % (x, y, 35 + i * 12, x, y, CHAIN))
    shackle.glow(52, 44, 6, 5, CHAIN, 0.55)
    eyes = fig.part("eyes")
    eyes.eye(28, 28, 7, 7.4, EMBER, look=(0.2, 0.3), sclera=EYE_YELLOW, lid=(-0.35, -0.35), lid_color=V_DARK, brow=2.0,
             bags=V_DEEP)
    mouth = fig.part("mouth")
    mouth.mouth([(22, 38), (28, 40), (34, 38), (31, 42), (25, 42)], teeth_bottom=3, tooth_size=0.9, edge=1.0)
    return fig


ENEMIES = [lichtfresser, funkenfresser, schirmling, schirmling_schirm, klecks, klecks_mittel, klecks_klein,
           schattenspringer, teerschnecke, russzwilling]

BLINK_COLOR = {"lichtfresser": V_BASE, "funkenfresser": V_DARK, "schirmling": V_BASE, "klecks": INK_BLOB,
               "klecks_mittel": INK_BLOB, "klecks_klein": INK_BLOB, "teerschnecke": TAR, "russzwilling": V_DARK}

WOBBLE = {
    "lichtfresser": {"spikes": "translate(32 30) scale(1.06) translate(-32 -30)", "streaks": "translate(1 1.5)"},
    "funkenfresser": {"legs": "translate(0 -1)", "jaw": "translate(30 12) scale(1.08 1) translate(-30 -12)"},
    "schirmling": {"arms": "translate(0 -1.5)", "legs": "translate(0 -0.8)"},
    "klecks": {"body": "translate(32 50) scale(1.04 0.96) translate(-32 -50)", "drops": "translate(0 1)"},
    "klecks_mittel": {"body": "translate(23 38) scale(1.05 0.95) translate(-23 -38)"},
    "klecks_klein": {"body": "translate(16 27) scale(1.06 0.94) translate(-16 -27)"},
    "schattenspringer": {"smoke": "translate(27 50) skewX(8) translate(-27 -50)", "arms": "translate(0 -1.2)"},
    "teerschnecke": {"smoke": "translate(1.4 -2)", "head": "rotate(-3 62 46)"},
    "russzwilling": {"fluff": "translate(28 29) rotate(6) translate(-28 -29)", "shackle": "rotate(5 42 39)"},
}


# --- Elites ---------------------------------------------------------------------------------------------------
VOID = "#2A1D40"
VOID_SHADE = "#170F26"
VOID_LIGHT = "#44306A"
MAW = "#120A1C"
TOOTH_LIGHT = "#F4FBFF"
MIRROR = "#C9C3F0"
MIRROR_SHADE = "#8A80C0"
MIRROR_LIGHT = "#F2FAFF"
FRAME = "#8A6A3A"
FRAME_SHADE = "#5E4630"
FRAME_LIGHT = "#C9A45C"
GLASS_PINK = "#F0B8E8"


def nachtschlund():
    """Elite: riesiges Maul aus Finsternis mit Zähnen aus Lichtsplittern, Rauchschwaden-Armen und kleinen
    Glutaugen über dem Schlund; Lichtstreifen werden hineingezogen."""
    fig = Figure("nachtschlund", 150, 140, seed=401, rim=RIM, rim_offset=(1.8, 3.6), no_rim=NO_RIM + (MAW, TOOTH_LIGHT))
    rng = fig.rng
    fig.ground_shadow(75, 134, 54, 6)
    arms = fig.part("arms")
    for pts in ([(40, 80), (18, 70), (8, 50), (14, 32)], [(110, 80), (132, 70), (142, 50), (136, 32)],
                [(46, 104), (24, 114), (12, 130)], [(104, 104), (126, 114), (138, 130)]):
        arms.limb(pts, [16, 12, 7, 2] if len(pts) == 4 else [14, 9, 2], VOID, VOID_SHADE,
                  light=[(ellipse_points(pts[1][0], pts[1][1] - 3, 5, 2, 6), VOID_LIGHT)])
    body = fig.part("body")
    body.shape(blob(75, 80, 52, 50, rng, 18, 0.05, bumps=((270, 0.06, 60),)), VOID, VOID_SHADE, shift=(4, 4.6),
               light=[(blob(55, 52, 20, 12, rng, 12, 0.05, rotate=-25), VOID_LIGHT)],
               gloss=[ellipse_points(52, 46, 7, 3, 8, -25)])
    streaks = fig.part("streaks")
    for pts in (((4, 8), (30, 40), (58, 76)), ((146, 10), (120, 42), (94, 76)), ((75, 0), (75, 30), (75, 60))):
        streaks.stroke(list(pts), [3.2, 2, 0.5], LIGHT_SUCK, opacity=0.8)
    maw = fig.part("maw")
    mouth = blob(75, 90, 34, 24, rng, 16, 0.04)
    teeth = []
    for i in range(9):
        x = 46 + i * 7.2
        top = 70 + abs(i - 4) * 1.6
        teeth.append('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" fill="%s" stroke="%s" stroke-width="0.8"/>'
                     % (x - 3, top - 4, x + 3, top - 4, x, top + 9 - abs(i - 4) * 0.6, TOOTH_LIGHT, INK))
    for i in range(7):
        x = 51 + i * 8
        bottom = 110 - abs(i - 3) * 1.6
        teeth.append('<path d="M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" fill="%s" stroke="%s" stroke-width="0.8"/>'
                     % (x - 3, bottom + 4, x + 3, bottom + 4, x, bottom - 8, LIGHT_SUCK_PALE, INK))
    maw.shape(mouth, MAW, ink=False, edge=1.6, details=teeth + [
        '<ellipse cx="75" cy="92" rx="14" ry="8" fill="%s" opacity="0.35"/>' % LIGHT_SUCK])
    maw.glow(75, 92, 24, 14, LIGHT_SUCK, 0.4)
    eyes = fig.part("eyes")
    for x, y, r in ((56, 50, 5), (75, 44, 6), (94, 50, 5)):
        eyes.eye(x, y, r, r * 0.8, LIGHT_SUCK, sclera=MAW, pupil=None, glint=False, glow=LIGHT_SUCK, iris_scale=0.85)
    return fig


def _zerrspiegel(name, shadow):
    """Elite: hoher Spiegel im verschnörkelten Holzrahmen auf Krallenfüßen; im Glas ein verzerrtes Grinsen."""
    fig = Figure(name, 130, 150, seed=409, rim=RIM, rim_offset=(1.8, 3.6), no_rim=NO_RIM + (MIRROR, FRAME, FRAME_SHADE))
    rng = fig.rng
    if shadow:
        fig.ground_shadow(65, 144, 46, 6)
    feet = fig.part("feet")
    for x in (40, 90):
        feet.limb([(x, 128), (x - 8, 138), (x - 14, 142)], [8, 6, 3], FRAME, FRAME_SHADE)
        feet.limb([(x, 128), (x + 8, 138), (x + 14, 142)], [8, 6, 3], FRAME, FRAME_SHADE)
    frame = fig.part("frame")
    outer = [(65, 4), (88, 10), (104, 26), (110, 52), (110, 96), (104, 118), (88, 130), (65, 134), (42, 130), (26, 118),
             (20, 96), (20, 52), (26, 26), (42, 10)]
    frame.shape(outer, FRAME, FRAME_SHADE, shift=(3, 3.4), light=[(ellipse_points(34, 40, 4, 16, 8, 8), FRAME_LIGHT)],
                details=['<circle cx="%s" cy="%s" r="3" fill="%s" stroke="%s" stroke-width="0.8"/>' % (x, y, FRAME_LIGHT, INK)
                         for x, y in ((65, 9), (24, 74), (106, 74), (65, 130))])
    glass = fig.part("glass")
    inner = [(65, 16), (84, 21), (96, 34), (100, 56), (100, 94), (95, 112), (82, 122), (65, 125), (48, 122), (35, 112),
             (30, 94), (30, 56), (34, 34), (46, 21)]
    glass.shape(inner, MIRROR, MIRROR_SHADE, shift=(-3, 2.6), ink=False, edge=1.4,
                light=[([(40, 30), (52, 22), (46, 70), (36, 92)], MIRROR_LIGHT), ([(86, 98), (94, 84), (92, 108)], GLASS_PINK)],
                details=['<path d="M58,40 L72,58 L64,76 L80,96" fill="none" stroke="%s" stroke-width="1.2" opacity="0.6"/>' % MIRROR_SHADE])
    face = fig.part("face")
    face.eye(52, 62, 7, 9, GLASS_PINK, look=(0.3, 0.1), sclera=VOID, pupil=None, glint=False, glow=GLASS_PINK, iris_scale=0.7)
    face.eye(80, 56, 9, 6, GLASS_PINK, look=(-0.2, 0.2), sclera=VOID, pupil=None, glint=False, glow=GLASS_PINK, iris_scale=0.7)
    face.mouth([(40, 88), (56, 96), (72, 92), (90, 84), (86, 98), (70, 106), (52, 104)], inner=VOID, teeth_top=6,
               teeth_bottom=4, tooth=MIRROR_LIGHT, edge=1.2)
    return fig


def zerrspiegel():
    return _zerrspiegel("zerrspiegel", True)


def zerrspiegel_bild():
    """Spiegelbild des Zerrspiegels: gleiches Bild, aber ohne Bodenschatten (so erkennt man das Original)."""
    return _zerrspiegel("zerrspiegel_bild", False)


def zerrspiegel_scherbe():
    """Kreisende Spiegelscherbe (zeigt nach oben, wird im Spiel gedreht)."""
    fig = Figure("zerrspiegel_scherbe", 22, 34, seed=419, no_rim=NO_RIM + (MIRROR,))
    shard = fig.part("shard")
    shard.glow(11, 17, 11, 16, MIRROR_LIGHT, 0.45)
    shard.shape([(11, 2), (19, 12), (16, 31), (5, 27), (3, 11)], MIRROR, MIRROR_SHADE, shift=(-1.4, 1.2),
                light=[([(6, 12), (10, 5), (9, 20)], MIRROR_LIGHT)], kind="polygon")
    return fig


ELITES = [nachtschlund, zerrspiegel, zerrspiegel_bild, zerrspiegel_scherbe]
ENEMIES += ELITES
WOBBLE.update({
    "nachtschlund": {"arms": "translate(75 80) scale(1.04 0.97) translate(-75 -80)", "streaks": "translate(0 2)"},
    "zerrspiegel": {"face": "translate(65 80) skewX(4) translate(-65 -80)", "feet": "translate(0 -1.2)"},
    "zerrspiegel_bild": {"face": "translate(65 80) skewX(4) translate(-65 -80)", "feet": "translate(0 -1.2)"},
})
