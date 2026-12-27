"""Stat-Icons (64 x 64) für Upgrade-Karten und Werte-Anzeigen erzeugen.

Aufruf: python tools/make_stat_icons.py
Schreibt art/ui/stats/<stat>.svg und trägt das Icon in data/upgrades/<stat>.tres ein (falls noch nicht vorhanden).
Stil nach docs/ART_STYLE.md: Kontur #2A1E2E als letzte Ebene, Grundton mit dunklerem Schatten, heller Glanz.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "art", "ui", "stats")
UPGRADES = os.path.join(ROOT, "data", "upgrades")
O = "#2A1E2E"
W = 'stroke="%s" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"' % O


def svg(body):
    return ('<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">\n'
            + body.strip("\n") + "\n</svg>\n")


ICONS = {
    "max_hp": """
  <path d="M32 54 C14 42 8 32 8 23 C8 15 14 10 21 10 C26 10 30 13 32 17 C34 13 38 10 43 10 C50 10 56 15 56 23 C56 32 50 42 32 54 Z" fill="#B83A2E"/>
  <path d="M32 50 C16 39 11 31 11 23 C11 16 16 12 21 12 C26 12 29 15 32 19 C35 15 38 12 43 12 C48 12 53 16 53 22 C53 31 48 39 32 50 Z" fill="#E74C3C"/>
  <ellipse cx="20" cy="20" rx="4" ry="2.5" fill="#FF9E8F"/>
  <path d="M32 54 C14 42 8 32 8 23 C8 15 14 10 21 10 C26 10 30 13 32 17 C34 13 38 10 43 10 C50 10 56 15 56 23 C56 32 50 42 32 54 Z" fill="none" %s/>""" % W,
    "hp_regen": """
  <path d="M24 10 H40 V24 H54 V40 H40 V54 H24 V40 H10 V24 H24 Z" fill="#4E9E33"/>
  <path d="M26 12 H38 V26 H52 V38 H38 V50 H26 V38 H12 V26 H26 Z" fill="#7ED957"/>
  <path d="M28 16 V22" stroke="#C9F2A8" stroke-width="3" stroke-linecap="round"/>
  <path d="M24 10 H40 V24 H54 V40 H40 V54 H24 V40 H10 V24 H24 Z" fill="none" %s/>""" % W,
    "lifesteal": """
  <path d="M32 8 C40 22 48 30 48 40 C48 49 41 56 32 56 C23 56 16 49 16 40 C16 30 24 22 32 8 Z" fill="#8E2A22"/>
  <path d="M32 12 C39 24 45 31 45 40 C45 47 39 53 32 53 C25 53 19 47 19 40 C19 31 25 24 32 12 Z" fill="#C0392B"/>
  <ellipse cx="25" cy="38" rx="3" ry="5" fill="#F08A7E"/>
  <path d="M32 8 C40 22 48 30 48 40 C48 49 41 56 32 56 C23 56 16 49 16 40 C16 30 24 22 32 8 Z" fill="none" %s/>""" % W,
    "damage_pct": """
  <path d="M32 6 L38 22 L56 18 L44 32 L56 46 L38 42 L32 58 L26 42 L8 46 L20 32 L8 18 L26 22 Z" fill="#C9651C"/>
  <path d="M32 11 L37 24 L51 21 L42 32 L51 43 L37 40 L32 53 L27 40 L13 43 L22 32 L13 21 L27 24 Z" fill="#F28C38"/>
  <circle cx="32" cy="32" r="6" fill="#FFD43B"/>
  <path d="M32 6 L38 22 L56 18 L44 32 L56 46 L38 42 L32 58 L26 42 L8 46 L20 32 L8 18 L26 22 Z" fill="none" %s/>""" % W,
    "melee_dmg": """
  <path d="M46 8 L56 8 L56 18 L28 46 L18 36 Z" fill="#7FC8E8"/>
  <path d="M48 10 L54 10 L54 16 L28 42 L22 36 Z" fill="#BFEFFF"/>
  <path d="M46 14 L30 30" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round"/>
  <path d="M14 34 L30 50 M20 44 L10 54" stroke="%s" stroke-width="9" stroke-linecap="round"/>
  <path d="M14 34 L30 50 M20 44 L10 54" stroke="#9C6B3F" stroke-width="4" stroke-linecap="round"/>
  <path d="M46 8 L56 8 L56 18 L28 46 L18 36 Z" fill="none" %s/>""" % (O, W),
    "ranged_dmg": """
  <path d="M8 40 L26 34 M10 48 L28 40 M14 56 L30 46" stroke="#FFD43B" stroke-width="3" stroke-linecap="round"/>
  <path d="M26 44 L44 16 C48 10 56 8 56 8 C56 8 54 16 48 20 L20 38 Z" fill="#C9651C"/>
  <path d="M28 40 L44 18 C47 14 52 12 52 12 C52 12 50 17 46 20 L24 37 Z" fill="#F28C38"/>
  <path d="M26 44 L44 16 C48 10 56 8 56 8 C56 8 54 16 48 20 L20 38 Z" fill="none" %s/>""" % W,
    "elemental_dmg": """
  <path d="M36 6 L18 34 H30 L26 58 L46 28 H34 Z" fill="#E0A800"/>
  <path d="M35 10 L21 32 H32 L29 50 L43 30 H31 Z" fill="#FFD43B"/>
  <path d="M33 14 L26 26" stroke="#FFF4B8" stroke-width="2.4" stroke-linecap="round"/>
  <path d="M36 6 L18 34 H30 L26 58 L46 28 H34 Z" fill="none" %s/>""" % W,
    "attack_speed": """
  <path d="M10 14 L28 32 L10 50 M30 14 L48 32 L30 50" fill="none" stroke="%s" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M10 14 L28 32 L10 50 M30 14 L48 32 L30 50" fill="none" stroke="#FFD43B" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="54" cy="32" r="4" fill="#F28C38" %s/>""" % (O, W),
    "crit_chance": """
  <circle cx="32" cy="32" r="21" fill="none" stroke="%s" stroke-width="9"/>
  <circle cx="32" cy="32" r="21" fill="none" stroke="#E74C3C" stroke-width="4"/>
  <path d="M32 4 V18 M32 46 V60 M4 32 H18 M46 32 H60" stroke="%s" stroke-width="8" stroke-linecap="round"/>
  <path d="M32 4 V18 M32 46 V60 M4 32 H18 M46 32 H60" stroke="#F4F0EA" stroke-width="3" stroke-linecap="round"/>
  <circle cx="32" cy="32" r="5" fill="#E74C3C" %s/>""" % (O, O, W),
    "engineering": """
  <path d="M42 8 C35 8 30 14 31 21 L10 42 C7 45 7 50 10 53 C13 56 18 56 21 53 L42 32 C49 33 55 28 55 21 L48 26 L41 22 L40 15 L46 9 C45 8 43 8 42 8 Z" fill="#6F757C"/>
  <path d="M42 11 C37 11 33 16 34 21 L12 43 C10 45 10 48 12 50 C14 52 17 52 19 50 L41 28 C46 29 51 26 52 22 L47 26 L39 22 L38 14 L43 11 Z" fill="#9AA0A6"/>
  <circle cx="15" cy="48" r="2.5" fill="%s"/>
  <path d="M42 8 C35 8 30 14 31 21 L10 42 C7 45 7 50 10 53 C13 56 18 56 21 53 L42 32 C49 33 55 28 55 21 L48 26 L41 22 L40 15 L46 9 C45 8 43 8 42 8 Z" fill="none" %s/>""" % (O, W),
    "range": """
  <path d="M8 32 H56" stroke="%s" stroke-width="10" stroke-linecap="round"/>
  <path d="M8 32 H56" stroke="#4A90E2" stroke-width="4" stroke-linecap="round"/>
  <path d="M18 20 L6 32 L18 44 Z M46 20 L58 32 L46 44 Z" fill="#4A90E2" %s/>
  <path d="M28 24 V40 M36 24 V40" stroke="%s" stroke-width="3" stroke-linecap="round"/>""" % (O, W, O),
    "armor": """
  <path d="M32 6 L54 14 V30 C54 44 44 53 32 58 C20 53 10 44 10 30 V14 Z" fill="#5A5F66"/>
  <path d="M32 10 L50 17 V30 C50 42 42 50 32 54 C22 50 14 42 14 30 V17 Z" fill="#9AA0A6"/>
  <path d="M32 10 V54" stroke="#6F757C" stroke-width="3"/>
  <path d="M20 20 L26 18" stroke="#C9CED3" stroke-width="3" stroke-linecap="round"/>
  <path d="M32 6 L54 14 V30 C54 44 44 53 32 58 C20 53 10 44 10 30 V14 Z" fill="none" %s/>""" % W,
    "dodge": """
  <path d="M10 46 C22 46 30 38 34 26 C38 14 46 10 56 10 C50 16 48 22 46 30 C42 44 30 54 10 46 Z" fill="#4FB3E0"/>
  <path d="M15 46 C26 45 32 37 36 27 C39 18 45 14 51 13 C47 18 45 24 43 31 C40 42 30 49 15 46 Z" fill="#8FE3FF"/>
  <path d="M8 30 H20 M6 38 H16" stroke="#E6FAFF" stroke-width="3" stroke-linecap="round"/>
  <path d="M10 46 C22 46 30 38 34 26 C38 14 46 10 56 10 C50 16 48 22 46 30 C42 44 30 54 10 46 Z" fill="none" %s/>""" % W,
    "speed": """
  <path d="M6 24 H20 M4 32 H18 M6 40 H20" stroke="%s" stroke-width="7" stroke-linecap="round"/>
  <path d="M6 24 H20 M4 32 H18 M6 40 H20" stroke="#7ED957" stroke-width="3" stroke-linecap="round"/>
  <circle cx="40" cy="32" r="17" fill="#4E9E33"/>
  <circle cx="39" cy="31" r="15" fill="#7ED957"/>
  <path d="M34 22 L46 32 L34 42" fill="none" stroke="#C9F2A8" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
  <circle cx="40" cy="32" r="17" fill="none" %s/>""" % (O, W),
    "luck": """
  <g fill="#55A838">
    <circle cx="22" cy="22" r="11"/><circle cx="42" cy="22" r="11"/><circle cx="22" cy="40" r="11"/><circle cx="42" cy="40" r="11"/>
  </g>
  <g fill="#7ED957">
    <circle cx="21" cy="21" r="9"/><circle cx="41" cy="21" r="9"/><circle cx="21" cy="39" r="9"/><circle cx="41" cy="39" r="9"/>
  </g>
  <path d="M32 32 C34 44 40 52 46 58" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round"/>
  <path d="M32 32 C34 44 40 52 46 58" fill="none" stroke="#55A838" stroke-width="3" stroke-linecap="round"/>
  <g fill="none" %s>
    <circle cx="22" cy="22" r="11"/><circle cx="42" cy="22" r="11"/><circle cx="22" cy="40" r="11"/><circle cx="42" cy="40" r="11"/>
  </g>""" % (O, W),
    "harvesting": """
  <rect x="14" y="14" width="36" height="42" rx="6" fill="#4E9E33"/>
  <rect x="16" y="16" width="31" height="38" rx="5" fill="#6CCB4A"/>
  <rect x="25" y="7" width="14" height="8" rx="2" fill="#9AA0A6" %s/>
  <path d="M35 22 L25 38 H32 L29 50 L40 33 H33 Z" fill="#FFD43B" stroke="%s" stroke-width="2" stroke-linejoin="round"/>
  <rect x="14" y="14" width="36" height="42" rx="6" fill="none" %s/>""" % (W, O, W),
}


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
    os.makedirs(OUT, exist_ok=True)
    registered = 0
    for stat, body in ICONS.items():
        with open(os.path.join(OUT, stat + ".svg"), "w", encoding="utf-8", newline="\n") as f:
            f.write(svg(body))
        registered += 1 if register(stat) else 0
    print("%d Icons geschrieben, %d Upgrades ergänzt" % (len(ICONS), registered))


if __name__ == "__main__":
    main()
