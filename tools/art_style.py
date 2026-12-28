"""Stilfilter für BULBRO-SVGs (Phase 16, Stufe 3): überträgt einen Konturstil automatisch auf vorhandene Grafiken.

Alle Sprites zeichnen ihre Kontur als eigene Ebene in #2A1E2E (siehe docs/ART_STYLE.md). Der Filter liest diese
Ebenen und baut daraus den neuen Stil, ohne die Farbflächen anzufassen:

  heute   unverändert (nur Rand, damit alle Varianten gleich groß sind)
  kontur  kräftige Außenkontur: dunkle Silhouette unter der Figur, nach unten rechts versetzt (dicker auf der
          Schattenseite), Innenlinien etwas dünner -> Linienhierarchie wie bei Tusche
  skizze  wie kontur, dazu leicht verrutschte Konturen (Zeichnung neben der Farbe, deterministisch je Datei)
  sticker wie kontur, dazu ein farbiger Rand außen (Lesbarkeit auf dunklem Boden; Farbe per --rim)

Nutzung:
  python tools/art_style.py <variante> <eingabe.svg> <ausgabe.svg> [--rim=#RRGGBB]
  python tools/art_style.py <variante> --dir <eingabe-ordner> <ausgabe-ordner> [--rim=#RRGGBB]

Nur Standardbibliothek. Godot unterstützt keine SVG-Filter, deshalb arbeitet alles mit Formen und Strichen.
"""

import copy
import os
import random
import re
import sys
import xml.etree.ElementTree as ET

SVG_NS = "http://www.w3.org/2000/svg"
XLINK_NS = "http://www.w3.org/1999/xlink"
ET.register_namespace("", SVG_NS)
ET.register_namespace("xlink", XLINK_NS)

OUTLINE = "#2a1e2e"
SHAPES = {"path", "use", "circle", "ellipse", "rect", "polygon", "polyline", "line"}
VARIANTS = ("heute", "kontur", "skizze", "sticker")

# Rand um die Grafik, damit die breitere Kontur nicht abgeschnitten wird (Pixel je Seite).
PADDING = 5.0
# Dunkle Silhouette unter der Figur: Strichbreite und Versatz nach unten rechts.
INK_WIDTH = 10.0
INK_OFFSET = (1.5, 2.2)
# Innenlinien (Strich unter 4 px) werden um diesen Faktor dünner, Außenkonturen bleiben.
INNER_FACTOR = 0.85
MAIN_MIN_WIDTH = 4.0
# Skizze: Konturen verrutschen um höchstens so viele Pixel bzw. Grad.
WOBBLE_SHIFT = 1.4
WOBBLE_ANGLE = 2.5
# Sticker: Breite des farbigen Außenrands.
RIM_WIDTH = 9.0
DEFAULT_RIM = "#F4EDE0"


def tag(element):
    return element.tag.split("}")[-1]


def number(text, default=0.0):
    try:
        return float(re.sub(r"[^0-9.eE+\-]", "", text))
    except (TypeError, ValueError):
        return default


def walk(element, inherited, out):
    """Sammelt alle Formen mit Konturfarbe samt geerbten Attributen (stroke, stroke-width, fill)."""
    attrs = dict(inherited)
    for key in ("stroke", "stroke-width", "fill", "stroke-linecap", "stroke-linejoin", "transform"):
        if key in element.attrib and key != "transform":
            attrs[key] = element.attrib[key]
    if tag(element) == "defs" or tag(element) == "clipPath":
        return
    if tag(element) in SHAPES and attrs.get("stroke", "").lower() == OUTLINE:
        out.append((element, attrs))
    for child in list(element):
        walk(child, attrs, out)


def parents_of(root):
    return {child: parent for parent in root.iter() for child in parent}


def group_transforms(element, parents):
    """Transforms der umgebenden Gruppen von außen nach innen (für Kopien an anderer Stelle)."""
    chain = []
    node = parents.get(element)
    while node is not None and tag(node) != "svg":
        if "transform" in node.attrib:
            chain.insert(0, node.attrib["transform"])
        node = parents.get(node)
    return " ".join(chain)


def clean_copy(element):
    clone = copy.deepcopy(element)
    for node in clone.iter():
        node.attrib.pop("id", None)
        node.attrib.pop("clip-path", None)
        node.attrib.pop("opacity", None)
    return clone


def underlay(outlines, parents, width_extra, color, offset):
    """Gruppe aus Kopien aller Konturformen, gefüllt und breit gestrichen (Silhouette unter der Figur)."""
    group = ET.Element("{%s}g" % SVG_NS)
    if offset != (0.0, 0.0):
        group.set("transform", "translate(%.2f %.2f)" % offset)
    for element, attrs in outlines:
        width = number(attrs.get("stroke-width", "4"), 4.0)
        clone = clean_copy(element)
        closed = attrs.get("fill", "none").lower() != "none" or tag(element) in ("circle", "ellipse", "rect", "polygon")
        closed = closed or (tag(element) in ("use", "path") and "Z" in element.attrib.get("d", "Z").upper())
        clone.set("fill", color if closed else "none")
        clone.set("stroke", color)
        clone.set("stroke-width", "%.2f" % (width + width_extra))
        clone.set("stroke-linejoin", "round")
        clone.set("stroke-linecap", "round")
        chain = group_transforms(element, parents)
        if chain:
            wrapper = ET.SubElement(group, "{%s}g" % SVG_NS)
            wrapper.set("transform", chain)
            wrapper.append(clone)
        else:
            group.append(clone)
    return group


def bbox_center(root):
    box = root.get("viewBox", "0 0 64 64").split()
    x, y, w, h = (float(v) for v in box)
    return x + w / 2.0, y + h / 2.0


def apply(variant, source, target, rim=DEFAULT_RIM):
    tree = ET.parse(source)
    root = tree.getroot()
    width = number(root.get("width", "64"), 64.0)
    height = number(root.get("height", "64"), 64.0)
    box = [float(v) for v in root.get("viewBox", "0 0 %g %g" % (width, height)).split()]
    scale = box[2] / width if width else 1.0
    pad = PADDING * scale
    root.set("width", "%g" % (width + 2 * PADDING))
    root.set("height", "%g" % (height + 2 * PADDING))
    root.set("viewBox", "%g %g %g %g" % (box[0] - pad, box[1] - pad, box[2] + 2 * pad, box[3] + 2 * pad))
    if variant == "heute":
        tree.write(target, encoding="unicode")
        return
    outlines = []
    walk(root, {}, outlines)
    parents = parents_of(root)
    # defs nach vorn holen, damit die Unterlagen ihre Verweise schon kennen (Godot löst sie der Reihe nach auf).
    insert_at = 0
    for child in list(root):
        if tag(child) == "defs":
            root.remove(child)
            root.insert(insert_at, child)
            insert_at += 1
    layers = []
    if variant == "sticker":
        layers.append(underlay(outlines, parents, RIM_WIDTH, rim, (0.0, 0.0)))
    layers.append(underlay(outlines, parents, INK_WIDTH - MAIN_MIN_WIDTH, OUTLINE, INK_OFFSET))
    for offset, layer in enumerate(layers):
        root.insert(insert_at + offset, layer)
    rng = random.Random(os.path.basename(source))
    for element, attrs in outlines:
        width = number(attrs.get("stroke-width", "4"), 4.0)
        if width < MAIN_MIN_WIDTH:
            element.set("stroke-width", "%.2f" % (width * INNER_FACTOR))
        if variant == "skizze":
            cx, cy = bbox_center(root)
            shift = (rng.uniform(-WOBBLE_SHIFT, WOBBLE_SHIFT), rng.uniform(-WOBBLE_SHIFT, WOBBLE_SHIFT))
            wobble = "translate(%.2f %.2f) rotate(%.2f %.1f %.1f)" % (shift[0], shift[1],
                rng.uniform(-WOBBLE_ANGLE, WOBBLE_ANGLE), cx, cy)
            old = element.get("transform", "")
            element.set("transform", (wobble + " " + old).strip())
    tree.write(target, encoding="unicode")


def main(argv):
    if len(argv) < 4 or argv[1] not in VARIANTS:
        print(__doc__)
        return 1
    rim = DEFAULT_RIM
    args = []
    for arg in argv[2:]:
        if arg.startswith("--rim="):
            rim = arg.split("=", 1)[1]
        else:
            args.append(arg)
    if args[0] == "--dir":
        source_dir, target_dir = args[1], args[2]
        os.makedirs(target_dir, exist_ok=True)
        for name in sorted(os.listdir(source_dir)):
            if name.endswith(".svg"):
                apply(argv[1], os.path.join(source_dir, name), os.path.join(target_dir, name), rim)
        return 0
    apply(argv[1], args[0], args[1], rim)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
