"""Neue Charaktere aus Phase 16, Stufe 2 (Etappe 1) für tools/make_figures.py.

Gleicher Stil wie figures_characters.py (Format 72 x 96, Füße bei y 92, kein Randlicht). Die Ampel gibt es in
drei Phasen (grün, gelb, rot): Die aktive Lampe leuchtet und trägt das Gesicht.
"""
from figure_kit import Figure, INK, blob, ellipse_points, f
from figures_characters import (METAL, METAL_SHADE, METAL_LIGHT, GOLD, GOLD_SHADE, GOLD_LIGHT, RED, RED_SHADE, RED_LIGHT,
                                PLASTIC, PLASTIC_SHADE, PLASTIC_LIGHT, FLAME, FLAME_HOT, WAX, WAX_SHADE, LEATHER,
                                LEATHER_SHADE, BULB, screw_base, bulb, filament, shine, streak, cheeks, eyes, brows, smile,
                                open_mouth, spark, bolt)

IVY = "#5FA04E"
IVY_SHADE = "#3A6E30"
IVY_LIGHT = "#9FD87F"
GRAVE_RED = "#C8323C"
GRAVE_RED_SHADE = "#86202A"
GRAVE_RED_LIGHT = "#F27A72"


def grablicht():
    """Rote Grabkerze im Glasbecher mit gelochtem Messingdeckel und Efeuranke."""
    fig = Figure("grablicht", 72, 96, seed=201, top=2)
    fig.ground_shadow(36, 92, 20, 3.4)
    glow = fig.part("glow")
    glow.glow(36, 46, 30, 30, "#FF8C5A", 0.35)
    cup = fig.part("cup")
    cup.shape([(17, 34), (55, 34), (53, 84), (49, 89), (23, 89), (19, 84)], GRAVE_RED, GRAVE_RED_SHADE, kind="polygon",
              shift=(3.4, 0), light=[([(20, 36), (25, 36), (25.5, 86), (22, 85)], GRAVE_RED_LIGHT)],
              details=['<ellipse cx="36" cy="46" rx="12" ry="10" fill="%s" opacity="0.35"/>' % FLAME_HOT,
                       '<path d="M36,37 C39,41 41.5,44 41.5,47.5 C41.5,50.5 39,52.5 36,52.5 C33,52.5 30.5,50.5 30.5,47.5 '
                       'C30.5,44 33,41 36,37 Z" fill="%s" opacity="0.9"/>' % FLAME_HOT,
                       '<path d="M36,43 C37.6,45 38.6,46.5 38.6,48.3 C38.6,49.8 37.4,50.8 36,50.8 C34.6,50.8 33.4,49.8 33.4,48.3 '
                       'C33.4,46.5 34.4,45 36,43 Z" fill="#FFF6CF"/>',
                       '<path d="M19,80 H53" stroke="%s" stroke-width="1.2"/>' % GRAVE_RED_SHADE])
    lid = fig.part("lid")
    lid.shape([(15, 36), (57, 36), (55, 30), (46, 22), (26, 22), (17, 30)], GOLD, GOLD_SHADE, kind="smooth", shift=(1.6, 1.8),
              light=[(ellipse_points(27, 27, 6, 1.8, 8, -20), GOLD_LIGHT)],
              details=['<circle cx="%s" cy="30" r="1.5" fill="#5A3A12"/>' % f(x) for x in (24, 30, 36, 42, 48)])
    lid.shape([(32, 22), (40, 22), (37.5, 12), (36, 6), (34.5, 12)], GOLD, GOLD_SHADE, kind="polygon", shift=(0.8, 1))
    lid.glow(36, 18, 8, 7, FLAME, 0.5)
    ivy = fig.part("ivy")
    ivy.stroke([(58, 30), (61, 44), (57, 58), (60, 72), (55, 86)], [1.2, 1.8, 1.8, 1.6, 1.0], IVY_SHADE)
    for cx, cy, rot in ((61, 40, 30), (56, 54, -30), (61, 68, 20), (55, 82, -20), (14, 74, 10)):
        leaf = [(cx, cy - 5), (cx + 4, cy - 2), (cx + 3, cy + 3), (cx, cy + 5), (cx - 3, cy + 3), (cx - 4, cy - 2)]
        ivy.shape(leaf, IVY, IVY_SHADE, shift=(0.6, 0.8), edge=1.0, light=[(ellipse_points(cx - 1, cy - 1.5, 1.4, 1, 6), IVY_LIGHT)])
    ivy.stroke([(18, 82), (14, 74), (16, 66)], [1.0, 1.4, 0.8], IVY_SHADE)
    face = fig.part("face")
    cheeks(face, 36, 70, 11, 3.6, 2.2, "#FF9A8A", 0.5)
    eyes(fig, face, 36, 62, 7, 4.4, 6.0, lid=GRAVE_RED)
    smile(face, 36, 70, 3.8)
    return fig


def signalfeuer():
    """Rot-weiß geringelter Turm mit Galerie, Laternenkopf und rotem Kuppeldach."""
    fig = Figure("signalfeuer", 72, 96, seed=202, top=6)
    fig.ground_shadow(36, 92, 22, 3.6)
    beams = fig.part("beams")
    beams.raw('<path d="M44,20 L72,10 L72,32 Z" fill="#FFF4B8" opacity="0.35"/><path d="M28,20 L0,10 L0,32 Z" fill="#FFF4B8" opacity="0.25"/>')
    beams.glow(36, 21, 22, 12, "#FFE066", 0.6)
    tower = fig.part("tower")
    body = [(25, 36), (47, 36), (54, 86), (18, 86)]
    stripes = []
    for y0, y1 in ((36, 48), (60, 72)):
        def x_at(y, left):
            t = (y - 36) / 50.0
            return 25 - 7 * t if left else 47 + 7 * t
        stripes.append('<path d="M%s,%s L%s,%s L%s,%s L%s,%s Z" fill="%s"/>'
                       % (f(x_at(y0, 1)), y0, f(x_at(y0, 0)), y0, f(x_at(y1, 0)), y1, f(x_at(y1, 1)), y1, RED))
    tower.shape(body, "#F4F1EA", "#C9C2B4", kind="polygon", shift=(3.4, 0), details=stripes,
                light=[([(26.5, 37), (30, 37), (24, 84), (21, 84)], "#FFFFFF")])
    tower.shape([(14, 84), (58, 84), (60, 91), (12, 91)], "#7A6A5E", "#54483F", kind="polygon", shift=(1, 1.2))
    tower.shape([(27, 76), (33, 76), (33, 86), (27, 86)], "#6E4726", "#4A2E18", kind="polygon", shift=(0.6, 0.6))
    head = fig.part("head")
    head.shape([(20, 33), (52, 33), (52, 37), (20, 37)], PLASTIC, PLASTIC_SHADE, kind="polygon", shift=(0.8, 1))
    head.raw(''.join('<path d="M%s,33 V28" stroke="%s" stroke-width="1.2"/>' % (f(x), INK) for x in (22, 28, 44, 50)))
    head.raw('<path d="M21,28 H51" stroke="%s" stroke-width="1.4"/>' % INK)
    head.shape([(27, 14), (45, 14), (45, 33), (27, 33)], "#FFF4B8", "#F2D878", kind="polygon", shift=(1.4, 1.4),
               details=['<path d="M33,14 V33 M39,14 V33" stroke="%s" stroke-width="1.1"/>' % INK,
                        '<circle cx="36" cy="23" r="4" fill="#FFFFFF" opacity="0.9"/>'])
    head.shape([(24, 15), (48, 15), (44, 7), (36, 4), (28, 7)], RED, RED_SHADE, shift=(1.4, 1.4),
               light=[(ellipse_points(31, 9, 3, 1.4, 8, -20), RED_LIGHT)])
    head.shape(ellipse_points(36, 2.5, 2.4, 2.4, 8), GOLD, GOLD_SHADE, shift=(0.5, 0.5), edge=1.0)
    face = fig.part("face")
    cheeks(face, 36, 61, 10, 3.4, 2.0, "#FF9A8A", 0.55)
    eyes(fig, face, 36, 54, 6.5, 4.0, 5.6, lid="#F4F1EA")
    smile(face, 36, 61.5, 3.4)
    return fig


def brennglas():
    """Lupe mit Messingring und Holzgriff; durch das Glas wirken die Augen groß, darüber ein heller Brennpunkt."""
    fig = Figure("brennglas", 72, 96, seed=203, top=2)
    fig.ground_shadow(36, 92, 14, 3)
    handle = fig.part("handle")
    handle.shape([(31, 58), (41, 58), (42, 84), (39, 89), (33, 89), (30, 84)], "#9C6B3F", "#6E4726", kind="polygon",
                 shift=(2, 0), light=[([(32, 60), (34.5, 60), (34.5, 86), (32.5, 85)], "#C08A57")],
                 details=['<path d="M30,%s H42" stroke="#6E4726" stroke-width="1.4"/>' % y for y in (70, 76)])
    handle.shape([(29, 54), (43, 54), (43, 61), (29, 61)], GOLD, GOLD_SHADE, kind="polygon", shift=(0.8, 1))
    lens = fig.part("lens")
    lens.glow(36, 32, 32, 32, "#FFE9A8", 0.35)
    lens.shape(ellipse_points(36, 32, 26, 26, 28), GOLD, GOLD_SHADE, shift=(2, 2.4),
               light=[(ellipse_points(24, 14, 7, 2.2, 10, -40), GOLD_LIGHT)])
    lens.shape(ellipse_points(36, 32, 20.5, 20.5, 28), "#CFF3FF", "#8FCDE8", shift=(2.4, 2.8), edge=1.3,
               light=[(ellipse_points(28, 23, 6, 3.4, 10, -40), "#FFFFFF")])
    face = fig.part("face")
    cheeks(face, 36, 42, 12, 3.8, 2.2, "#FF9A8A", 0.5)
    eyes(fig, face, 36, 31, 8.5, 6.2, 8.4, lid="#CFF3FF")
    smile(face, 36, 42, 4)
    focus = fig.part("focus")
    focus.glow(52, 12, 9, 9, FLAME_HOT, 0.9)
    spark(focus, 52, 12, 6.5, "#FFFFFF")
    spark(focus, 52, 12, 3.6, FLAME_HOT)
    return fig


def hochvoltbirne():
    """Industriebirne im Schutzgitter mit gelbem Warnschild am Sockel und sprühenden Funken."""
    fig = Figure("hochvoltbirne", 72, 96, seed=204, top=4)
    fig.ground_shadow(36, 92, 16, 3.2)
    screw_base(fig)
    bulb(fig, "#FFF0A0", "#E8C24A", "#FFFBE0", glow="#FFE066")
    filament(fig.part("filament"), 36, 52, color="#E8731C", glow="#FFD43B")
    shine(fig.part("reflections"))
    cage = fig.part("cage")
    bars = ''.join('<path d="M%s,%s Q%s,%s %s,%s" stroke="%s" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
                   % (f(36 + dx * 0.35), 5, f(36 + dx), 30, f(36 + dx * 0.55), 64, "#4A4E55", ) for dx in (-26, -13, 13, 26))
    cage.raw(bars)
    cage.raw('<path d="M36,5 V64" stroke="#4A4E55" stroke-width="2.4" stroke-linecap="round"/>')
    for y, w in ((22, 25.5), (44, 25)):
        cage.raw('<ellipse cx="36" cy="%s" rx="%s" ry="3" stroke="#4A4E55" stroke-width="2.4" fill="none"/>' % (y, f(w)))
    cage.raw('<ellipse cx="36" cy="5" rx="6" ry="2.4" fill="%s" stroke="%s" stroke-width="1.2"/>' % (METAL, INK))
    sign = fig.part("sign")
    sign.shape([(36, 64), (47, 82), (25, 82)], "#FFD43B", "#E0A21A", kind="polygon", shift=(0.8, 1.2), edge=1.2)
    bolt(sign, 35.4, 69, 0.62, color=INK, shade=INK)
    sparks = fig.part("sparks")
    for cx, cy, r in ((9, 22, 4.5), (64, 30, 4), (62, 8, 3)):
        sparks.glow(cx, cy, r * 1.8, r * 1.8, FLAME_HOT, 0.6)
        spark(sparks, cx, cy, r, "#FFF4B8")
    face = fig.part("face")
    cheeks(face, 36, 40, 15, 4, 2.4, "#FF8E6E", 0.5)
    brows(face, 36, 22, 9, 5, 1.5, 1.8)
    eyes(fig, face, 36, 31, 9, 5.2, 7, lid="#FFF0A0")
    open_mouth(face, 36, 39, 4.5)
    return fig


AMPEL_LAMPS = (("#E74C3C", "#4A1A1A"), ("#FFD43B", "#4A3E12"), ("#5CD65A", "#173A1A"))


def _ampel(name, active):
    """Ampelgehäuse mit drei Lampen unter Schirmblenden; die aktive Lampe leuchtet und trägt das Gesicht."""
    fig = Figure(name, 72, 96, seed=205, top=2)
    fig.ground_shadow(36, 92, 14, 3)
    pole = fig.part("pole")
    pole.shape([(32, 80), (40, 80), (40, 90), (32, 90)], METAL, METAL_SHADE, kind="polygon", shift=(1, 0))
    pole.shape(ellipse_points(36, 90, 10, 2.6, 12), METAL_LIGHT, METAL_SHADE, shift=(0.6, 0.8))
    box = fig.part("box")
    box.shape([(17, 4), (55, 4), (57, 8), (57, 78), (53, 82), (19, 82), (15, 78), (15, 8)], "#2F5E3A", "#1E3E26",
              kind="polygon", shift=(3, 0), light=[([(17, 6), (21, 6), (21, 80), (17, 78)], "#4F8A5A")])
    lamps = fig.part("lamps")
    for i, (lit, dark) in enumerate(AMPEL_LAMPS):
        cy = 18 + i * 24
        on = i == active
        if on:
            lamps.glow(36, cy, 22, 18, lit, 0.7)
        lamps.shape(ellipse_points(36, cy, 11, 11, 18), lit if on else dark, INK if not on else lit, shift=(1.4, 1.6),
                    light=[(ellipse_points(32, cy - 4, 3.6, 2.2, 8, -30), "#FFFFFF" if on else "#6A6A6A")])
        lamps.shape([(22, cy - 9), (50, cy - 9), (48, cy - 13), (24, cy - 13)], PLASTIC, PLASTIC_SHADE, kind="polygon",
                    shift=(0.6, 0.8), edge=1.0)
    face = fig.part("face")
    cy = 18 + active * 24
    eyes(fig, face, 36, cy - 1, 4.4, 2.8, 3.8, lid=AMPEL_LAMPS[active][0])
    smile(face, 36, cy + 4.5, 2.6, 1.4)
    return fig


def ampel():
    return _ampel("ampel", 2)


def ampel_gelb():
    return _ampel("ampel_gelb", 1)


def ampel_rot():
    return _ampel("ampel_rot", 0)


CHARACTERS = [grablicht, signalfeuer, brennglas, hochvoltbirne, ampel, ampel_gelb, ampel_rot]

WOBBLE = {
    "grablicht": {"glow": "translate(36 46) scale(1.12) translate(-36 -46)", "ivy": "rotate(-2 58 30)"},
    "signalfeuer": {"beams": "translate(36 21) scale(1.1 0.9) translate(-36 -21)"},
    "brennglas": {"focus": "translate(52 12) rotate(20) scale(1.15) translate(-52 -12)"},
    "hochvoltbirne": {"sparks": "translate(1.5 -1.5)"},
    "ampel": {"face": "translate(0 -0.8)"},
    "ampel_gelb": {"face": "translate(0 -0.8)"},
    "ampel_rot": {"face": "translate(0 -0.8)"},
}
