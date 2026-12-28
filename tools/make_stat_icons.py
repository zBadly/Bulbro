"""Stat-Icons (64 x 64) für Upgrade-Karten und Werte-Anzeigen erzeugen.

Aufruf: python tools/make_stat_icons.py
Zeichnet die Icons mit dem Figuren-Baukasten (Motive in tools/figures_ui.py, Phase 16 Gruppe 5d) nach
art/ui/stats/<stat>.svg und trägt das Icon in data/upgrades/<stat>.tres ein (falls noch nicht vorhanden).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import figures_ui  # noqa: E402
import make_figures  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPGRADES = os.path.join(ROOT, "data", "upgrades")


def register(stat):
    path = os.path.join(UPGRADES, stat + ".tres")
    if not os.path.exists(path):
        return False
    text = open(path, encoding="utf-8").read()
    if re.search(r"^icon = ", text, re.M):
        return False
    res_path = "res://art/ui/stats/%s.svg" % stat
    text = text.replace('[resource]', '[ext_resource type="Texture2D" path="%s" id="2_icon"]\n\n[resource]' % res_path, 1)
    text = text.rstrip("\n") + '\nicon = ExtResource("2_icon")\n'
    open(path, "w", encoding="utf-8", newline="\n").write(text)
    return True


def main():
    os.chdir(ROOT)
    stats = [make.__name__ for make in figures_ui.STATS]
    make_figures.main(["make_figures.py"] + stats)
    registered = sum(1 for stat in stats if register(stat))
    print("%d Icons geschrieben, %d Upgrades ergänzt" % (len(stats), registered))


if __name__ == "__main__":
    main()
