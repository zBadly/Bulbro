"""Baukasten für handgezeichnete BULBRO-Figuren als SVG (Phase 16, Stufe 3).

Eine Figur besteht aus benannten Teilen (Körper, Augen, Maul, Arme ...), jedes Teil aus Formen. Beim Schreiben entsteht:
  1. ein weicher Bodenschatten (Ellipse mit Verlauf),
  2. eine Tusche-Silhouette aller Formen mit Konturpflicht: breit, leicht unregelmäßig und nach unten rechts versetzt,
     dadurch außen dicke Kontur, Schattenseite dicker,
  3. die Teile in Reihenfolge: Grundfarbe, Schattenseite (Halbmond unten rechts), Glanzlicht, Details, dünne Innenkontur.
Jedes Teil ist eine eigene Gruppe mit id, damit es später als einzelne Textur ausgegeben und animiert werden kann.

Nur Standardbibliothek; Ausgabe deterministisch (Zufall mit festem Seed je Figur).
"""

import math
import os
import random

INK = "#1F1529"
OUTER_WIDTH = 4.2
INNER_WIDTH = 1.3
INK_SHIFT = (0.55, 0.85)
INK_JITTER = 0.35
GLOSS_OPACITY = 0.82
RIM_OPACITY = 0.9


def f(value):
    text = "%.2f" % value
    return text.rstrip("0").rstrip(".") if "." in text else text


def lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


# --- Kurven -----------------------------------------------------------------------------------------------------

def _segments(points, closed):
    n = len(points)
    count = n if closed else n - 1
    for i in range(count):
        p0 = points[(i - 1) % n] if (closed or i > 0) else points[0]
        p1 = points[i]
        p2 = points[(i + 1) % n]
        p3 = points[(i + 2) % n] if (closed or i + 2 < n) else points[-1]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6.0, p1[1] + (p2[1] - p0[1]) / 6.0)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6.0, p2[1] - (p3[1] - p1[1]) / 6.0)
        yield p1, c1, c2, p2


def smooth(points, closed=True):
    """Catmull-Rom durch alle Punkte als SVG-Pfad."""
    d = ["M%s,%s" % (f(points[0][0]), f(points[0][1]))]
    for _, c1, c2, p2 in _segments(points, closed):
        d.append("C%s,%s %s,%s %s,%s" % (f(c1[0]), f(c1[1]), f(c2[0]), f(c2[1]), f(p2[0]), f(p2[1])))
    if closed:
        d.append("Z")
    return " ".join(d)


def polygon(points):
    return "M" + " L".join("%s,%s" % (f(x), f(y)) for x, y in points) + " Z"


def sample(points, closed=False, steps=8):
    """Punkte entlang der geglätteten Kurve."""
    out = []
    for p1, c1, c2, p2 in _segments(points, closed):
        for k in range(steps):
            t = k / float(steps)
            u = 1.0 - t
            out.append((u * u * u * p1[0] + 3 * u * u * t * c1[0] + 3 * u * t * t * c2[0] + t * t * t * p2[0],
                        u * u * u * p1[1] + 3 * u * u * t * c1[1] + 3 * u * t * t * c2[1] + t * t * t * p2[1]))
    out.append(points[0] if closed else points[-1])
    return out


def brush_points(points, widths, steps=8):
    """Umriss eines Pinselstrichs: Breite wird zwischen den Werten in widths entlang des Strichs interpoliert."""
    line = sample(points, False, steps)
    n = len(line)
    left, right = [], []
    for i, p in enumerate(line):
        a = line[max(0, i - 1)]
        b = line[min(n - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        length = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / length, dx / length
        u = i / float(n - 1) * (len(widths) - 1)
        k = min(int(u), len(widths) - 2)
        w = widths[k] + (widths[k + 1] - widths[k]) * (u - k)
        left.append((p[0] + nx * w / 2.0, p[1] + ny * w / 2.0))
        right.append((p[0] - nx * w / 2.0, p[1] - ny * w / 2.0))
    return left + right[::-1]


def ellipse_points(cx, cy, rx, ry, n=12, rotate=0.0):
    r = math.radians(rotate)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        x, y = rx * math.cos(a), ry * math.sin(a)
        pts.append((cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)))
    return pts


def blob(cx, cy, rx, ry, rng, n=14, noise=0.05, bumps=(), rotate=0.0):
    """Unregelmäßige Form; bumps = [(winkel_grad, stärke, breite_grad)] beult gezielt aus (0 = rechts, 90 = unten)."""
    pts = []
    r = math.radians(rotate)
    for i in range(n):
        deg = 360.0 * i / n
        factor = 1.0 + rng.uniform(-noise, noise)
        for angle, amount, width in bumps:
            diff = (deg - angle + 180.0) % 360.0 - 180.0
            factor += amount * math.exp(-(diff / width) ** 2)
        a = math.radians(deg)
        x, y = rx * factor * math.cos(a), ry * factor * math.sin(a)
        pts.append((cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)))
    return pts


def mirror(points, axis):
    return [(2 * axis - x, y) for x, y in points]


def jitter(points, rng, amount):
    return [(x + rng.uniform(-amount, amount), y + rng.uniform(-amount, amount)) for x, y in points]


# --- Figur ------------------------------------------------------------------------------------------------------

class Shape:
    def __init__(self, points, closed=True, kind="smooth"):
        self.points = points
        self.closed = closed
        self.kind = kind

    def d(self, points=None):
        pts = points if points is not None else self.points
        return polygon(pts) if self.kind == "polygon" else smooth(pts, self.closed)


class Part:
    def __init__(self, figure, name):
        self.figure = figure
        self.name = name
        self.items = []
        self.inks = []

    def _clip(self, d):
        return self.figure.clip(d)

    def shape(self, points, base, shadow=None, light=None, gloss=None, shift=(1.6, 2.0), ink=True,
              edge=INNER_WIDTH, kind="smooth", details=None, opacity=None, rim=None):
        """Form mit Grundfarbe; shadow = Farbe der Schattenseite (unten rechts), light = [(punkte, farbe)] Glanz."""
        shape = Shape(points, True, kind)
        d = shape.d()
        if ink:
            self.inks.append(shape)
        extra = ' opacity="%s"' % f(opacity) if opacity is not None else ""
        clip = None
        rim_color = self.figure.rim if (rim is None and ink and base.upper() not in self.figure.no_rim) else (rim or None)
        if shadow or light or gloss or details or rim_color:
            clip = self._clip(d)
        if shadow:
            self.items.append('<path d="%s" fill="%s"%s/>' % (d, shadow, extra))
            # Clip auf der Gruppe, nicht auf dem verschobenen Pfad: sonst wandert der Clip mit und die Grundfarbe
            # ragt oben links über die Kontur hinaus.
            self.items.append('<g clip-path="url(#%s)"><path d="%s" fill="%s" transform="translate(%s %s)"%s/></g>'
                              % (clip, d, base, f(-shift[0]), f(-shift[1]), extra))
        else:
            self.items.append('<path d="%s" fill="%s"%s/>' % (d, base, extra))
        for pts, color in (light or []):
            self.items.append('<path d="%s" fill="%s" clip-path="url(#%s)"/>' % (smooth(pts), color, clip))
        for svg in (details or []):
            self.items.append('<g clip-path="url(#%s)">%s</g>' % (clip, svg))
        if gloss:
            for pts in gloss:
                self.items.append('<path d="%s" fill="#FFFFFF" opacity="%s" clip-path="url(#%s)"/>' % (smooth(pts), f(GLOSS_OPACITY), clip))
        if rim_color:
            # Randlicht-Saum oben links: Form minus die nach unten rechts verschobene Form (evenodd), auf die Form geschnitten.
            ox, oy = self.figure.rim_offset
            moved = shape.d([(x + ox, y + oy) for x, y in points])
            frame = "M-50,%d H%d V%d H-50 Z " % (-self.figure.top - 50, self.figure.width + 50, self.figure.height + 50)
            self.items.append('<path d="%s%s" fill="%s" fill-rule="evenodd" opacity="%s" clip-path="url(#%s)"/>'
                              % (frame, moved, rim_color, f(RIM_OPACITY), clip))
        if edge:
            self.items.append('<path d="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>'
                              % (d, INK, f(edge)))
        return clip

    def stroke(self, points, widths, color=INK, steps=8, ink=False, opacity=None):
        """Spitz zulaufender Pinselstrich (gefüllte Form), z. B. Brauen, Risse, Fühler."""
        pts = brush_points(points, widths, steps)
        if ink:
            self.inks.append(Shape(pts, True, "polygon"))
        extra = ' opacity="%s"' % f(opacity) if opacity is not None else ""
        self.items.append('<path d="%s" fill="%s"%s/>' % (polygon(pts), color, extra))

    def limb(self, points, widths, base, shadow=None, light=None, steps=8, edge=INNER_WIDTH, ink=True, rim=None):
        """Arm, Bein, Tentakel oder Horn als Pinselform mit Schattierung."""
        return self.shape(brush_points(points, widths, steps), base, shadow=shadow, light=light, kind="polygon",
                          shift=(1.0, 1.3), edge=edge, ink=ink, rim=rim)

    def raw(self, svg):
        self.items.append(svg)

    def glow(self, cx, cy, rx, ry, color, opacity=0.6):
        gid = self.figure.gradient(color, opacity)
        self.items.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#%s)"/>' % (f(cx), f(cy), f(rx), f(ry), gid))

    def spot(self, points, color, opacity=None):
        extra = ' opacity="%s"' % f(opacity) if opacity is not None else ""
        self.items.append('<path d="%s" fill="%s"%s/>' % (smooth(points), color, extra))

    # --- Gesichter ---

    def eye(self, cx, cy, rx, ry, iris="#F5B83D", look=(0.0, 0.0), sclera="#F4ECD2", pupil=INK, iris_scale=0.62,
            lid=None, lid_color=None, brow=None, bags=None, glow=None, slit=False, edge=1.1, glint=True):
        """Auge mit Iris, Pupille und Glanzpunkt. lid = (links_y, rechts_y) relativ (-1 oben .. 1 unten) für
        schiefe/böse Lider; brow = Breite der Braue (Tuschestrich über dem Lid); bags = Farbe der Augenringe."""
        rng = self.figure.rng
        self.figure.add_blink(self.name, cx, cy, rx, ry, lid_color)
        if glow:
            self.glow(cx, cy, rx * 2.2, ry * 2.2, glow, 0.55)
        if bags:
            self.stroke([(cx - rx * 0.9, cy + ry * 0.9), (cx, cy + ry * 1.35), (cx + rx * 0.9, cy + ry * 0.9)],
                        [0.3, ry * 0.35, 0.3], bags)
        pts = jitter(ellipse_points(cx, cy, rx, ry, 12), rng, min(rx, ry) * 0.04)
        details = []
        ir = min(rx, ry) * iris_scale
        ix, iy = cx + look[0] * rx * 0.35, cy + look[1] * ry * 0.35
        if iris:
            details.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/>' % (f(ix), f(iy), f(ir), f(ir * 1.05), iris))
        if pupil:
            if slit:
                details.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/>' % (f(ix), f(iy), f(ir * 0.28), f(ir * 0.85), pupil))
            else:
                details.append('<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (f(ix), f(iy), f(ir * 0.5), pupil))
        if glint:
            details.append('<circle cx="%s" cy="%s" r="%s" fill="#FFFFFF"/>' % (f(ix - ir * 0.35), f(iy - ir * 0.4), f(max(0.6, ir * 0.3))))
        if lid:
            ly0 = cy + lid[0] * ry
            ly1 = cy + lid[1] * ry
            lid_pts = [(cx - rx * 1.3, cy - ry * 1.5), (cx + rx * 1.3, cy - ry * 1.5), (cx + rx * 1.3, ly1), (cx - rx * 1.3, ly0)]
            details.append('<path d="%s" fill="%s"/>' % (polygon(lid_pts), lid_color or "#5B3F8C"))
        self.shape(pts, sclera, ink=False, edge=edge, details=details)
        if lid:
            width = brow if brow else edge * 1.6
            self.stroke([(cx - rx * 1.15, ly0 + (ly0 - ly1) * 0.1), (cx, (ly0 + ly1) / 2.0), (cx + rx * 1.15, ly1 + (ly1 - ly0) * 0.1)],
                        [width * 0.5, width, width * 0.5])

    def mouth(self, points, inner="#2A0F1F", teeth_top=0, teeth_bottom=0, tooth="#F4ECD2", tongue=None, tooth_size=1.0,
              fangs=False, edge=1.2):
        """Maul aus Umrisspunkten; Zähne oben/unten gleichmäßig verteilt, optional Zunge unten."""
        xs = [p[0] for p in points]
        ys = [p[1] for p in points]
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        details = []
        h = (y1 - y0)
        for row, count in (("top", teeth_top), ("bottom", teeth_bottom)):
            if not count:
                continue
            step = (x1 - x0) / count
            for i in range(count):
                tx = x0 + step * (i + 0.5)
                size = step * 0.5 * tooth_size
                length = h * (0.55 if fangs and i in (0, count - 1) else 0.38) * tooth_size
                if row == "top":
                    tri = [(tx - size, y0 - 2), (tx + size, y0 - 2), (tx, y0 + length + self._edge_at(points, tx, True) - y0)]
                else:
                    tri = [(tx - size, y1 + 2), (tx + size, y1 + 2), (tx, self._edge_at(points, tx, False) - length)]
                details.append('<path d="%s" fill="%s" stroke="%s" stroke-width="0.6" stroke-linejoin="round"/>' % (polygon(tri), tooth, INK))
        if tongue:
            tw = (x1 - x0) * 0.28
            details.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/>' % (f((x0 + x1) / 2.0 + tw * 0.3), f(y1), f(tw), f(h * 0.45), tongue))
            details.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="#FFFFFF" opacity="0.35"/>' % (f((x0 + x1) / 2.0 + tw * 0.1), f(y1 - h * 0.2), f(tw * 0.35), f(h * 0.12)))
        self.shape(points, inner, ink=False, edge=edge, details=details)

    @staticmethod
    def _edge_at(points, x, top):
        """y-Wert des oberen bzw. unteren Maulrands bei x (aus dem Polygon genähert)."""
        best = None
        line = sample(points, True, 6)
        for a, b in zip(line, line[1:]):
            if (a[0] - x) * (b[0] - x) <= 0 and a[0] != b[0]:
                t = (x - a[0]) / (b[0] - a[0])
                y = a[1] + (b[1] - a[1]) * t
                if best is None or (top and y < best) or (not top and y > best):
                    best = y
        return best if best is not None else (min(p[1] for p in points) if top else max(p[1] for p in points))


class Figure:
    def __init__(self, name, width, height, seed=1, scale=1.0, top=0, rim=None, rim_offset=(1.1, 2.4), no_rim=()):
        """scale vergrößert nur die Ausgabe (Texturgröße im Spiel), Koordinaten bleiben gleich."""
        self.name = name
        self.scale = scale
        # top: zusätzlicher Platz über der Figur (negative viewBox-Oberkante), z. B. für Flammen oder Rauch.
        self.top = top
        # rim: Farbe des Randlicht-Saums an der Oberseite aller Formen mit Kontur (Kontrast zum dunklen Boden).
        self.rim = rim
        self.rim_offset = rim_offset
        # Grundfarben ohne Randlicht (z. B. Metall, Knochen, Glas).
        self.no_rim = set(c.upper() for c in no_rim)
        self.width = width
        self.height = height
        self.rng = random.Random(seed)
        self.parts = []
        self.defs = []
        self.shadow = None
        self._ids = 0
        # Animation: wobble = {teil: transform} für das zweite Bild, blinks = geschlossene Augen für das Blinzel-Bild.
        self.wobble = {}
        self.blinks = []
        self.blink_color = None

    def new_id(self, prefix):
        self._ids += 1
        return "%s-%s%d" % (self.name, prefix, self._ids)

    def clip(self, d):
        cid = self.new_id("c")
        self.defs.append('<clipPath id="%s"><path d="%s"/></clipPath>' % (cid, d))
        return cid

    def gradient(self, color, opacity):
        gid = self.new_id("g")
        self.defs.append('<radialGradient id="%s"><stop offset="0" stop-color="%s" stop-opacity="%s"/>'
                         '<stop offset="1" stop-color="%s" stop-opacity="0"/></radialGradient>' % (gid, color, f(opacity), color))
        return gid

    def part(self, name):
        part = Part(self, name)
        self.parts.append(part)
        return part

    def ground_shadow(self, cx, cy, rx, ry, opacity=0.38):
        self.shadow = (cx, cy, rx, ry, opacity)

    def add_blink(self, part, cx, cy, rx, ry, color=None):
        """Auge, das im Blinzel-Bild geschlossen gezeichnet wird (Lid in color bzw. blink_color)."""
        self.blinks.append((part, cx, cy, rx, ry, color))

    def _closed_eyes(self, part_name):
        out = []
        for part, cx, cy, rx, ry, color in self.blinks:
            if part != part_name:
                continue
            lid = color or self.blink_color or "#58408A"
            out.append('<ellipse cx="%s" cy="%s" rx="%s" ry="%s" fill="%s"/>' % (f(cx), f(cy), f(rx * 1.12), f(ry * 1.12), lid))
            pts = brush_points([(cx - rx * 1.05, cy - ry * 0.05), (cx, cy + ry * 0.35), (cx + rx * 1.05, cy - ry * 0.05)],
                               [0.4, max(0.9, ry * 0.28), 0.4], 6)
            out.append('<path d="%s" fill="%s"/>' % (polygon(pts), INK))
        return "".join(out)

    def _ink(self, parts, transforms):
        rng = random.Random(self.name)
        out = []
        for part in parts:
            if transforms.get(part.name):
                out.append('<g transform="%s">' % transforms[part.name])
            for shape in part.inks:
                pts = jitter(shape.points, rng, INK_JITTER)
                out.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round" transform="translate(%s %s)"/>'
                           % (shape.d(pts), INK, INK, f(OUTER_WIDTH), f(INK_SHIFT[0]), f(INK_SHIFT[1])))
                out.append('<path d="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"/>'
                           % (shape.d(), INK, INK, f(OUTER_WIDTH * 0.72)))
            if transforms.get(part.name):
                out.append('</g>')
        return out

    def _svg(self, parts, with_shadow, transforms=None, blink=False):
        transforms = transforms or {}
        body = []
        if with_shadow and self.shadow:
            cx, cy, rx, ry, opacity = self.shadow
            gid = "%s-shadow" % self.name
            body.append('<defs><radialGradient id="%s"><stop offset="0.55" stop-color="#000000" stop-opacity="%s"/>'
                        '<stop offset="1" stop-color="#000000" stop-opacity="0"/></radialGradient></defs>' % (gid, f(opacity)))
            body.append('<ellipse id="shadow" cx="%s" cy="%s" rx="%s" ry="%s" fill="url(#%s)"/>' % (f(cx), f(cy), f(rx), f(ry), gid))
        body.append('<g id="ink">%s</g>' % "".join(self._ink(parts, transforms)))
        for part in parts:
            extra = ' transform="%s"' % transforms[part.name] if transforms.get(part.name) else ""
            closed = self._closed_eyes(part.name) if blink else ""
            body.append('<g id="%s"%s>%s%s</g>' % (part.name, extra, "".join(part.items), closed))
        text = "".join(body)
        defs = [d for d in self.defs if 'id="%s"' % d.split('id="', 1)[1].split('"', 1)[0] and
                "#%s)" % d.split('id="', 1)[1].split('"', 1)[0] in text]
        return ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 %s %s %s">\n'
                '<!-- Erzeugt von tools/make_figures.py, nicht von Hand bearbeiten -->\n<defs>%s</defs>\n%s\n</svg>\n'
                % (round(self.width * self.scale), round((self.height + self.top) * self.scale), f(-self.top), f(self.width),
                   f(self.height + self.top),
                   "".join(defs), "\n".join(body)))

    def write(self, path, parts_dir=None, anim_dir=None):
        """Schreibt die Figur; mit anim_dir zusätzlich <name>_blink.svg (Augen zu) und <name>_wobble.svg (zweites Bild)."""
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(self._svg(self.parts, True))
        written = [path]
        if anim_dir and (self.blinks or self.wobble):
            os.makedirs(anim_dir, exist_ok=True)
            if self.blinks:
                target = os.path.join(anim_dir, "%s_blink.svg" % self.name)
                with open(target, "w", encoding="utf-8", newline="\n") as handle:
                    handle.write(self._svg(self.parts, True, blink=True))
                written.append(target)
            if self.wobble:
                target = os.path.join(anim_dir, "%s_wobble.svg" % self.name)
                with open(target, "w", encoding="utf-8", newline="\n") as handle:
                    handle.write(self._svg(self.parts, True, transforms=self.wobble))
                written.append(target)
        if parts_dir:
            os.makedirs(parts_dir, exist_ok=True)
            for part in self.parts:
                with open(os.path.join(parts_dir, "%s__%s.svg" % (self.name, part.name)), "w", encoding="utf-8", newline="\n") as handle:
                    handle.write(self._svg([part], False))
        return written
