"""Diener des Grablichts (Phase 16, Stufe 2): färbt die Gegnerfiguren als Skelett, Ghul oder Geist um.

Aufruf aus dem Projektordner:  python tools/make_servants.py
Liest art/enemies/<id>.svg, schreibt art/allies/servants/<id>.svg und trägt die Grafik als servant_texture in
data/enemies/<id>.tres ein. Die Silhouette bleibt die des Gegnertyps (man erkennt, wer da kämpft); die Farben werden
nach Helligkeit auf die Palette der Art abgebildet, kräftige Akzente (Augen, Glut) werden zu fahlgrünem Leuchten.
Elites, Bosse und Trugbilder werden übersprungen, sie können keine Diener werden.
"""
import colorsys
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENEMY_ART = os.path.join(ROOT, "art", "enemies")
OUT = os.path.join(ROOT, "art", "allies", "servants")
DATA = os.path.join(ROOT, "data", "enemies")

# Helligkeitsrampen je Art: (dunkel, mittel, hell), Tusche, Leuchtfarbe der Augen, Deckkraft.
STYLES = {
    "skelett": {"ramp": ("#4A463C", "#CFC8AE", "#FFFBEA"), "ink": "#1E1C18", "glow": "#8DFFB8", "opacity": 1.0},
    "ghul": {"ramp": ("#24362A", "#7C9A72", "#D2E8BE"), "ink": "#121C15", "glow": "#C6FF6B", "opacity": 1.0},
    "geist": {"ramp": ("#355049", "#A9DCC8", "#F2FFF9"), "ink": "#1A2A26", "glow": "#9BFFD6", "opacity": 0.8},
}

# Art je Gegnertyp (Vorschlag C0: Skelett für Läufer und Schwärme, Ghul für Schwere und Sprinter, Geist für Schützen).
KIND = {
    "schattenling": "skelett", "motte": "skelett", "helmmotte": "skelett", "funkendieb": "skelett",
    "schirmling": "skelett", "schattenspringer": "skelett",
    "rammkaefer": "ghul", "schattenklotz": "ghul", "hetzer": "ghul", "brutsack": "ghul", "verstaerker": "ghul",
    "funkenfresser": "ghul", "teerschnecke": "ghul",
    "russspucker": "geist", "russschuetze": "geist", "flackerer": "geist", "lichtfresser": "geist",
    "klecks": "geist", "klecks_mittel": "geist", "klecks_klein": "geist", "russzwilling": "geist",
}

HEX = re.compile(r"#([0-9A-Fa-f]{6})\b")


def _rgb(h):
    return tuple(int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4))


def _hex(rgb):
    return "#%02X%02X%02X" % tuple(max(0, min(255, round(c * 255))) for c in rgb)


def _mix(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(3))


def remap(color, style):
    r, g, b = _rgb(color)
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    if l < 0.16:
        return style["ink"]
    # kräftige, helle Akzente (Augen, Glut, Gold) leuchten fahlgrün
    if s > 0.55 and l > 0.5 and not (0.65 < h < 0.85):
        return style["glow"]
    dark, mid, light = (_rgb(c[1:]) for c in style["ramp"])
    t = min(1.0, max(0.0, (l - 0.16) / 0.74))
    return _hex(_mix(dark, mid, t / 0.5) if t < 0.5 else _mix(mid, light, (t - 0.5) / 0.5))


def convert(svg, style):
    out = HEX.sub(lambda m: remap(m.group(1), style), svg)
    if style["opacity"] < 1.0:
        out = re.sub(r"(<svg[^>]*>)", r'\1<g opacity="%s">' % style["opacity"], out, count=1)
        out = out.replace("</svg>", "</g></svg>")
    return out


def link(enemy_id):
    path = os.path.join(DATA, enemy_id + ".tres")
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    res_path = "res://art/allies/servants/%s.svg" % enemy_id
    if res_path in text:
        return
    ext = '[ext_resource type="Texture2D" path="%s" id="servant_tex"]\n' % res_path
    first_sub = text.find("\n[sub_resource")
    first_res = text.find("\n[resource]")
    cut = first_sub if first_sub >= 0 else first_res
    text = text[:cut].rstrip("\n") + "\n" + ext + "\n" + text[cut:].lstrip("\n")
    # nach der script-Zeile, sonst setzt Godot den Wert vor dem Skript und verwirft ihn
    text = re.sub(r"(\n\[resource\]\nscript = [^\n]*\n)", lambda m: m.group(1) + 'servant_texture = ExtResource("servant_tex")\n', text, count=1)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def main():
    os.makedirs(OUT, exist_ok=True)
    for enemy_id, kind in sorted(KIND.items()):
        with open(os.path.join(ENEMY_ART, enemy_id + ".svg"), encoding="utf-8") as fh:
            svg = fh.read()
        svg = svg.replace("tools/make_figures.py", "tools/make_servants.py (aus der Gegnerfigur)")
        svg = svg.replace('id="%s-' % enemy_id, 'id="diener-%s-' % enemy_id).replace("#%s-" % enemy_id, "#diener-%s-" % enemy_id)
        with open(os.path.join(OUT, enemy_id + ".svg"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(convert(svg, STYLES[kind]))
        link(enemy_id)
    print("%d Diener geschrieben" % len(KIND))
    return 0


if __name__ == "__main__":
    sys.exit(main())
