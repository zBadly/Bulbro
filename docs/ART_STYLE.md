# BULBRO – Art Style Guide

Ergänzt [GDD.md](GDD.md) Abschnitt 12. Alle Sprites sind handgeschriebene SVGs, Godot importiert sie direkt als Textur.

## Palette

| Rolle | Grundton | Schatten | Glanz | Verwendung |
|---|---|---|---|---|
| Outline | `#2A1E2E` | – | – | Alle Konturen, Augen, Mund |
| Bulbro Glas | `#FFE066` | `#F2B83A` | `#FFFFFF` | Spielerkolben |
| Bulbro Sockel | `#9AA0A6` | `#6F757C` | `#C9CED3` | Schraubsockel, Metall allgemein |
| Kontakt | `#5A5F66` | – | – | Sockelspitze |
| Wangen | `#FF9E7A` | – | – | Bulbro, 60 % Deckkraft |
| Gegner Körper | `#5B3F8C` | `#3A2A5C` | `#8A6BC0` | Alle Schattenwesen |
| Gegner Augen | `#F7F0FF` | – | – | Augenweiß |
| Gegner Tiefe | `#1A1220` | – | – | Öffnungen (Rußspucker-Schlund) |
| Funke | `#FFD43B` | `#E0A800` | `#FFF4B8` | Funken, Mündungsblitz |
| Batterie | `#6CCB4A` / `#E8E04A` | `#4E9E33` | `#C9F2A8` | Heil-Pickup |
| Karton | `#C8925A` | `#9E6C3A` | `#E3B884` | Ersatzteil-Karton, Klebeband `#EBD9B0` |
| Kristall | `#8FE3FF` | `#4FB3E0` | `#E6FAFF` | Leuchtkristall |
| Fels | `#5A5F70` | `#41444F` | `#767C90` | Kristallsockel |
| Holz | `#9C6B3F` | `#734B28` | `#C08A57` | Ast, Griffe |
| Blatt | `#7ED957` | `#55A838` | – | Ast-Blatt |
| Waffe orange | `#F28C38` | `#C9651C` | `#FFB574` | Funkenpistole |
| Glas | `#BFEFFF` | `#7FC8E8` | `#FFFFFF` | Glasscherbe |
| Handschuh | `#FFB347` | `#E08A1E` | `#FFD699` | Funkenfaust |
| Boden | `#2B2F3A` | – | `#2F3340` / `#333846` | Bodentextur und Flecken |
| Spawn-X | `#E74C3C` | – | – | Spawn-Marker, Buff-Kontur |
| UI Panel | `#1B1B24` @ 85 % | – | – | Alle Panels |
| Tier I–IV | `#8A8A8A` | `#4A90E2` | `#9B59B6` | `#E74C3C` (IV) |

## Outline-Regeln

- Farbe immer `#2A1E2E`, nie Schwarz.
- Strichstärke: **4 px** für Figuren, Gegner und Waffen; **3 px** für kleine Pickups (unter 32 px) und Details (Mund, Fühler, Gewinde).
- `stroke-linejoin="round"` und `stroke-linecap="round"` überall.
- Die Outline wird als **letzte** Ebene einer Form gezeichnet (`fill="none"`), damit Schatten und Glanz sie nie überdecken.
- Mindestens 2 px transparenter Rand zum ViewBox-Rand (halbe Strichstärke ragt nach außen).
- Der Boden hat keine Outline, nur die Arena-Begrenzung (dicke Linie).

## Schattierung

Pro Form genau ein Grundton, ein Schattenton, ein Glanzlicht. Licht kommt von **oben links**.
Technik: Form mit Schattenton füllen, Grundton als nach oben links verschobene Form per `clipPath` darüberlegen. Dadurch entsteht unten rechts eine Schattensichel. Glanz als kleine helle Ellipse oben links. Keine Verläufe, außer `radialGradient` für Glow (Funke, Kristall).

## Größen

| Objekt | Größe (px) | Datei |
|---|---|---|
| Spieler | 72 × 96 | `art/player/bulbro.svg` |
| Normale Gegner | 48–64 | `art/enemies/*.svg` |
| Elites | 120–160 | `art/enemies/elite_*.svg` |
| Bosse | 200+ | `art/enemies/boss_*.svg` |
| Waffen | 48 × 48 | `art/weapons/*.svg` |
| Item-Icons | 64 × 64 | `art/items/*.svg` |
| Charakter-Porträts | 128 × 128 (erzeugt) | `art/portraits/*.svg` |
| Status-Grafiken | 26–64 | `art/fx/curse_mark.svg`, `ice_crystals.svg`, `root_vines.svg`, `burn_flames.svg` |
| Pickups | 28–44 | `art/pickups/*.svg` |
| Neutrale Objekte | ca. 56 × 72 | `art/world/*.svg` |
| Spawn-Marker | 48 × 48 | `art/fx/spawn_marker.svg` |
| Bodenkachel | 256 × 256, kachelbar | `art/world/floor_tile.svg` |

Ankerpunkt: Figuren werden in Godot mit `offset.y = -Höhe/2` platziert, damit Squash und Hüpfen von den Füßen aus wirken.

## Beispiel-SVG-Struktur

```xml
<svg xmlns="http://www.w3.org/2000/svg" width="56" height="56" viewBox="0 0 56 56">
  <defs>
    <!-- Körperform einmal definieren, mehrfach verwenden -->
    <path id="body" d="M28,12 C40,12 49,21 49,36 ... Z"/>
    <clipPath id="body-clip"><use href="#body"/></clipPath>
  </defs>
  <!-- 1. Hintere Teile (Fühler, Flügel) mit eigener Outline -->
  <!-- 2. Form im Schattenton -->
  <use href="#body" fill="#3A2A5C"/>
  <!-- 3. Grundton, nach oben links verschoben, geclippt -->
  <ellipse cx="25" cy="30" rx="22" ry="20" fill="#5B3F8C" clip-path="url(#body-clip)"/>
  <!-- 4. Glanzlicht -->
  <ellipse cx="19" cy="22" rx="5" ry="3.5" fill="#8A6BC0" transform="rotate(-30 19 22)"/>
  <!-- 5. Outline als letzte Ebene der Form -->
  <use href="#body" fill="none" stroke="#2A1E2E" stroke-width="4" stroke-linejoin="round"/>
  <!-- 6. Gesicht obenauf -->
</svg>
```

## Animation (per Code, siehe `scripts/core/juice.gd`)

| Zustand | Umsetzung |
|---|---|
| Idle | Squash/Stretch-Hüpfen, 0,6 s pro Zyklus |
| Laufen | Neigung ±8° zur Laufrichtung, Hüpfen doppelt so schnell |
| Treffer | `hit_flash.gdshader`, 0,1 s weiß |
| Tod | Squash, Pop auf 0, danach Partikel und Fleck (spätere Phase) |
| Spawn | Rotes X pulsiert 1 s, dann Pop-in mit Überschwingen |
| Buff | `outline.gdshader` mit roter Kontur |
| Schweben (Irrlicht) | `Juice.hover` statt Hüpfen, dazu `Juice.flicker` |
| Nachschwingen | `Juice.swing` für angehängte Teile (Kronleuchter-Kristalle) |
| Status-Farbton | Shader-Parameter `tint_color` (Alpha = Stärke), Konturen bleiben dunkel |

## Charaktere als Lichtquellen

Jede Figur ist ein eigenes Leuchtmittel mit eigener Silhouette, nicht nur eine umgefärbte Birne. Sie bekommt eine passende Lichtfarbe (`CharacterData.light_color`), einen `radialGradient`-Glow im Sprite und den Bulbro-Gesichtsstil (große ovale Augen mit Glanzpunkt, kleiner Mund, Wangen). Porträts entstehen automatisch aus dem Sprite (`tools/make_portraits.py`).

## Gegner unterscheidbar machen

Alle Gegner bleiben im Violett/Indigo-Grundton, damit sie sich klar vom warmen Spieler abheben. Unterschieden werden sie über drei Kanäle, die sich gegenseitig verstärken. Eine Rolle muss auch ohne Farbe allein an der Silhouette erkennbar sein (Farbenblindheit).

| Kanal | Regel |
|---|---|
| Umriss = Typ | Jeder Gegnertyp muss allein als schwarze Silhouette in Spielgröße erkennbar sein (Silhouetten-Test, siehe PHASE_16.md). |
| Akzentfarbe = Verhalten | Ein leuchtendes Detail pro Gegner verrät, was er tut (Tabelle unten). |
| Silhouette = Bewegung | Nahkämpfer rund und tropfenförmig, Sprinter mit Hörnern/Panzer, Flieger mit Flügeln, Schützen mit Rohr/Öffnung, Unterstützer mit Antenne/Heiligenschein. |
| Größe = Bedrohung | Schwache Massengegner 40–48 px, Standard 56 px, robuste 64 px, Elites 120+ px. |
| Augen = Charakter | Rund und neugierig (harmlos), schmal mit Brauen (Schütze), leuchtend ohne Pupille (gefährlich/Elite). |

| Rolle | Akzent | Beispiel |
|---|---|---|
| Nahkampf, verfolgt | keiner (reines Violett) | Schattenling, Helmmotte (grauer Helm) |
| Schwarm/schnell | helles Lavendel `#A98BDB` | Mottenschwarm |
| Sprint/Ansturm | Horn/Panzer in Türkis `#4FC1B5` | Rammkäfer, Schattenklotz |
| Fernkampf | glühendes Orange `#FF8C42` an Rohr/Mund | Rußspucker (Schlund glüht), Rußschütze |
| Heilen | Grün `#7ED957` mit Glow | Flackerer |
| Buffen | Rot `#E74C3C` (passend zur Buff-Kontur) | Verstärker |
| Beute/Fliehen | Gold `#FFD43B` (trägt Funken) | Funkendieb |
| Wird schneller | Magenta `#E056A0`, Streifen | Hetzer |
| Licht schwächen | Eisblau `#9FE7FF`, eingesogene Lichtfäden, dunkle Aura am Boden | Lichtfresser |
| Funken fressen | Gold `#FFD43B` im prallen Bauch | Funkenfresser |
| Frontal blocken | Lampenschirm-Stoff `#E8D9B5` mit Fransen `#C9A45C` | Schirmling |
| Teilen | leuchtender Zickzack-Riss `#FFF3B0` auf der Stirn, Tintenblau `#3A2F7A` | Klecks |
| Teleport | helle Krallen `#EAF2FF`, Rauchschweif | Schattenspringer |
| Bodenspur | glänzender Teer `#3A2E52` (heller als der Boden), Ziegel-Schornstein | Teerschnecke |
| Paar/Band | Kette am Körper, Band in Lavendel | Rußzwillinge |

Die Projektile der Fernkämpfer übernehmen deren Akzentfarbe, damit der Spieler sieht, woher die Gefahr kommt. Gegnerprojektile sind 38 px groß (Hitbox 9 px), damit sie im Gewimmel auffallen.

## Do's

- Runde, weiche Silhouetten; große Augen; klare Lesbarkeit bei 1× Zoom.
- Gegner immer violett/indigo, Spieler und Pickups warm und hell. So bleibt der Kontrast im Gewimmel erhalten.
- Gleiche Strichstärke innerhalb einer Objektgruppe.
- IDs und `clipPath`-Namen pro Datei eindeutig halten.

## Don'ts

- Keine Verläufe auf Flächen, keine Schlagschatten im SVG, keine Filter (`<filter>` wird von Godot nicht unterstützt).
- Kein Text im SVG; alle Texte laufen über die Übersetzungstabelle.
- Keine reinen Schwarz- oder Weißflächen außer Glanzpunkten.
- Keine Motive, Formen oder Farben, die Brotato-Assets direkt nachbilden.
- Keine externen Referenzen (Bilder, Fonts) im SVG.

## Figuren ab Phase 16 (Generator)

Gegner und Charaktere werden nicht mehr von Hand als SVG geschrieben, sondern mit `tools/make_figures.py` (Baukasten `tools/figure_kit.py`) erzeugt: `python tools/make_figures.py [name ...]` schreibt `art/<ordner>/<name>.svg`, die Animationsbilder `art/<ordner>/anim/<name>_blink.svg` / `<name>_wobble.svg` und trägt sie in `data/<ordner>/<name>.tres` ein (beim ersten Mal auch `hit_height` = halbe alte Texturhöhe, damit die Hitbox gleich bleibt). Danach `python tools/make_portraits.py` für Charaktere und `--import`.

| Regel | Umsetzung |
|---|---|
| Silhouette | Jeder Gegnertyp allein am Umriss erkennbar (Silhouetten-Test in Spielgröße); weg vom Kreis: Tropfen, Kästen, Insekten, Tentakel, Rüstung. |
| Kontur | Tusche-Silhouette außen 4,2 px (leicht verzittert, nach unten rechts versetzt), Innenlinien 1,1–1,4 px, Farbe `#1F1529`. |
| Schattierung | Grundfarbe, Schattenseite unten rechts, Glanzlicht oben links (weiß, Deckkraft 0,82), weicher Bodenschatten. |
| Randlicht | Gegner: heller violetter Saum `#CDB8F7` oben links an jeder Form mit Kontur (nicht Metall, Knochen, Glas). |
| Rollenfarbe | als großflächiges Detail in der Figur (Flamme, Ofentür, Horn), nicht nur als Rand. |
| Größe | normale Gegner 15 % größer als früher (`ENEMY_SCALE`), Heiler 40 % (`HEALER_SCALE`); Hitboxen bleiben. |
| Teile | jede Figur aus benannten Teilen (`body`, `eyes`, `mouth`, `arms`, `tentacles`, `wings` ...); daraus entstehen das Blinzel-Bild (Augen zu) und das Wackel-Bild (Teile leicht verschoben), abgespielt von `FigureAnimator` (Werte in `figure_anim_config.tres`). |
| Spieler | wird immer über den Gegnern gezeichnet (`player_z_index` in `arena_config.tres`), unter den Projektilen. |
| Charaktere | in `tools/figures_characters.py`, Format 72 x 96 (Füße bei y 92, `top` für Platz nach oben). Bulbro-Gesicht (dunkle Kulleraugen mit zwei Glanzpunkten, Wangen), sichtbarer Glühfaden oder Leuchtkörper, Glasreflexe, je ein eigenes Accessoire; kein Randlicht. Schwingteile (`kronleuchter_kristalle`) im selben Format ohne Kopfraum, damit `swing_pivot` gilt. |
| Waffen | in `tools/figures_weapons.py`, 64er-Raster mit `scale` 0.75 = 48 x 48. Zeigt nach rechts, Griff links, Mitte ist der Drehpunkt; Glows innerhalb des Bildes (Tier-Kontur); kein Randlicht. |
| Items | in `tools/figures_items.py`, 80er-Raster mit `scale` 0.8 = 64 x 64. Motiv mittig, ca. 6 Einheiten Rand; nur Interface, daher ohne Bodenschatten und Randlicht. |
| Begleiter und Bauten | in `tools/figures_pets.py`, Texturgröße wie bisher (Koordinaten = Pixel / 0.75, `scale` 0.75), Füße am unteren Rand, Bodenschatten; Türme auf gemauertem Schaft; Blinzeln und Wackelbild über `anim_frames`/`blink_texture` in `PetData`/`StructureData`. |
| UI | in `tools/figures_ui.py`: Stat-Icons und Erfolgs-Abzeichen 64 x 64 (Abzeichen auf runder Plakette `#3B3452`), Uhr 32, Schloss 40; Stat-Icons über `python tools/make_stat_icons.py`. |
| Pickups und Effekte | in `tools/figures_fx.py`, Texturgröße wie bisher (Koordinaten = Pixel / 0.75, Spieler-Projektile / 0.6), ohne Animation und ohne `.tres`-Verknüpfung; Projektile zeigen nach rechts, Glow plus heller Kern; Fleck ohne Tusche; Partikel bleiben weiße Vorlagen zum Einfärben. |

