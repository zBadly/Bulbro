# BULBRO – Entwicklungsstand

Ergänzt [GDD.md](GDD.md) und [ART_STYLE.md](ART_STYLE.md). Hier stehen der Stand je Phase, Entscheidungen, die das GDD offenlässt (Startwerte), und offene Punkte. Bei Änderungen an Werten oder Regeln bitte mitpflegen.

## Nächste Sitzung

Stand 27.12.2026: **Phase 16 läuft**, Arbeitsdokument [PHASE_16.md](PHASE_16.md). Stufe 1 (Analyse) fertig, Auswahl des Spielers in PHASE_16.md (Entscheidungen). Stufe 4a läuft: #14 (Abgleich Simulator gegen Spiel), #15 (Tests, Fix Splitter), #8 (Boden außerhalb der Arena), #9 (Level-up), #10 (Start Welle 1) und #13 (Shop) fertig, je ein Commit. Simulator kalibriert (Treffer je Angriff aus Messungen in echten Wellen, PHASE_16.md „Kalibrierung“). Auswertungen mit dem kalibrierten Modell sind neu gerechnet (PHASE_16.md „Auswertung mit dem kalibrierten Simulator“): Offensive gemessen, Verteidigung noch alt abgestimmt, absolute Siegquoten deshalb unsicher. Verteidigung mit zwei Bots gemessen (Quadrat-Bot pessimistisch, Ausweich-Bot optimistisch, Standard bleibt die Mitte), Run-Historie abgeglichen, Balancing-Tabelle mit Rücknahme-Markierungen in PHASE_16.md. Tabelle freigegeben und umgesetzt (PHASE_16.md „Umsetzung der Balancing-Tabelle“). Stand 28.12.: Die 4 Runs des Spielers sind ausgewertet (PHASE_16.md „Runs des Spielers, Verteidigung „Mensch“, Vorschläge“): Verteidigung „Mensch“ zwischen den Bots eingeordnet (t 0,4, Nahkampf-Faktor 2,0, grobe Unsicherheit), Simulator würfelt Sonderwellen jetzt wie das Spiel, Vorschlagstabelle für #2 und die offenen Punkte vorgelegt. Tabelle freigegeben und umgesetzt (Schnitt 79 / 46 / 24 %). Brand-Messung fertig (PHASE_16.md „Brand-Messung“): Brand tickt im Spiel nur etwa 10–15 % dessen, was das alte Modell annahm (erster Tick erst nach 1 s, Gegner sterben vorher), Explosion bei Kill etwa 20 %; Faktoren je Welle in `sim_calibration.tres` (`burn`, `burning_kill`), vom Simulator genutzt, Kontrollmessung im Mittel passend, je Build große Streuung.
Danach in dieser Reihenfolge (Auftrag des Spielers vom 28.12.):
1. Erledigt 28.12. (Brand-Mechanik, Feuerzeugwerfer, Zündkerze -35 %, Flammenzunge; PHASE_16.md). Ursprünglich: Zündkerze, Flammenturm und Zündspule mit kalibriertem Brand neu bewerten, Vorschläge zeigen. Präzisiert am 28.12.: zuerst die Brand-Mechanik selbst prüfen, damit Brand spürbar wird, erst dann Einzelwerte. Mindestens rechnen (kalibrierter Simulator), die vielversprechendste im echten Spiel nachmessen: (a) erster Tick sofort beim Anzünden; (b) `burn_interval` 1,0 → 0,5 s bei gleichem Gesamtschaden; (c) Brand springt beim Tod eines brennenden Gegners auf den nächsten in der Nähe über (vorhandene Ausbreitung nutzen). Je Variante Wirkung auf alle Brand-Quellen zeigen (Zündkerze, Feuerzeugwerfer, Lötkolben, Flammenturm, Zündspule, Kronleuchter-Feuerball), dann Mechanik plus Wertänderungen vorschlagen: Brand-Charaktere im Zielbereich 80 / 45 / 25 %, Brand als spürbarer Teil des Schadens. Zeigen, auf OK warten.
2. Taschenlampe, Vampirbirne und Startwaffen-Runde erledigt 28.12. (Schnitt 80 / 48 / 22 %). Taschenlampe: (Lötkolben +100 % Technik, Taschenlampe +30 Technik, +3 Rüstung). Vampirbirne in die Startwaffen-Runde verschoben (Offene Punkte).
3. Erledigt 28.12. (PHASE_16.md „UI-Paket 3a/3b“). UI-Paket: a) zu jedem Eintrag in Listen ein Bild (Lexikon-Raster und -Details, Statistik-Reiter, Run-Historie-Details, Admin-Listen; Charaktere, Waffen, Items, Begleiter, Türme, Gegner inkl. Elites/Bosse, Achievements), immer aus der Resource, gesperrt als Silhouette außer bei „Alles anzeigen“; b) eigener Charakter im Shop (Porträt beim Stat-Panel), Tooltip bei Hover/Gamepad-Fokus mit Sondereigenschaften, Vor-/Nachteilen, Stat-Modifikatoren und Fortschritt (Seelenglas, Kondensator) über dieselbe Textfunktion wie das Lexikon, passt in 1280x720. Tests, Screenshots mit --mute, Commit, Push.
4. Stufe 3 (Grafik) freigegeben 28.12., Stufe 4c abgeschlossen 28.12. (PHASE_16.md „Stufe 4c“): alle Gegner inkl. Elites, Boss und Trainings-Dummy, alle 22 Charaktere mit Porträts, alle 22 Waffen, alle 58 Item-Icons, Begleiter, Türme und Bauten (animiert) sowie Stat-Icons, Erfolgs-Abzeichen und UI-Symbole sind neu und im Spiel aktiv; Spieler samt Waffen über den Gegnern, Blinzeln/Wackeln. Noch im alten Stil: Pickups, Effekte/Projektile, Leuchtkristall, Boden (nicht Teil der freigegebenen Gruppen). Dann Stufe 2.

Phase 15 (abgeschlossen), Spezifikation in [PHASE_15.md](PHASE_15.md):

- **Erledigt:** Paket 1 (Crash nach Bosssieg, `a4c51cb`, Nacharbeit typisierte Literale `89833f1`) und Paket 2 (Lexikon-Erweiterungen, `55bf4bc`).
- **Crash-Fix im echten Spiel bestätigt:** Bosssieg mit LED-Schütze auf Spannung 0. „Glasfaser“ wurde freigeschaltet, Sieg, Challenge und Statistik sind gespeichert, der Fortsetzen-Stand wurde gelöscht.
- **Erledigt 22.10.:** Spielstand-Trennung für Headless-Checks/Tests (`38855c5`), Paket 3 (Admin-Modus, `7211a38`), Paket 4 (HUD und Tooltips, `5d3fadf`) und Paket 5 (Run-Statistiken und Run-Ende, inkl. der beiden Zusatzpunkte: Schadenszahlen verschwinden, „Nochmal“ bleibt).
- **Erledigt 22./23.10.:** Audio-Leak beim Beenden (`35963db`) und Paket 6 (Endlos-Modus, Punkte 1–6 inkl. der Ergänzungen Boss-Kartons und Banner „Bosse besiegt!“ mit Zähler „Besiegte Boss-Zyklen“).
- **Erledigt 23.–28.10.:** Paket 6 Punkt 7, Simulator-Auswertung (`3219a3d`) und Balancing des Endlos-Modus nach OK des Spielers (Commit „Balancing: Endlos-Modus“). Werte und Simulator-Tabelle im Abschnitt „Endlos-Modus“.
- Falle: Zugriffe wie `CONFIG.wert` auf eine `const`-Resource wertet GDScript beim Kompilieren aus; Laufzeit-Änderungen (Simulator-Overrides) sehen nur Zugriffe über eine Variable (`EndlessRules.config`).
- **Erledigt 28.10.:** Paket 7 (Boss-Phasen sichtbar, Commit „Feature: Boss-Phasen sichtbar (Phase 15, Paket 7)“) inkl. der Ergänzungen: Uhr-Icon statt Emoji, graues „Immun“, Prüfung aller UI-Zeichen gegen die Schrift (Pfeile ersetzt, neuer Test `test_font_glyphs.gd`), Fix Fehlermeldung `zone_attack.gd` beim Verlassen eines Bosskampfs. Details im Abschnitt „Boss-Phasen“.
- **Erledigt 28.10.:** Stummer Start für Läufe mit Fenster: `-- --mute` oder `BULBRO_MUTE=1` schaltet nur den Master-Bus stumm (`SaveManager.force_mute`), gespeicherte Lautstärken bleiben; Regel in CLAUDE.md, Test `test_mute_start.gd`.
- **Erledigt 28.10.:** Paket 8, Teil „Einzigartige Items“ (Commit „Feature: Einzigartige Items (Phase 15, Paket 8)“): Seltenheit Einzigartig (Tier 5, Gold), 10 Items, vier neue allgemeine Effekttypen, HUD-Anzeigen, Simulator-Auswertung. Details und geprüfte Tier-Stellen im Abschnitt „Einzigartige Items“.
- **Erledigt 28.10.:** Paket 8, Teil „Begleiter“ (Commit „Feature: Begleiter (Phase 15, Paket 8)“): eigener Item-Typ mit Tiers I–IV, höchstens 2, Kombinieren, Ersetzen mit Rückfrage (25 % zurück), 5 Begleiter mit SVG und Animation, Lexikon-Reiter, Run-Statistik, Admin, Fortsetzen, Simulator `--pets`. Details im Abschnitt „Begleiter“.
- **Erledigt 30.10.:** Paket 8, Teil „Türme“ (Commit „Feature: Türme (Phase 15, Paket 8)“): Flammenturm, Frostturm, Heilturm, Stolperdraht als stapelbare Items, `TowerBuilder` mit Ring-Platzierung und Obergrenzen (12 Türme, 24 Minen), Freischaltungen zählen nur Lampentürme (Entscheidung des Spielers, Test „5 Frosttürme schalten die Drohnenleuchte nicht frei“), Simulator `--towers`, Performance gemessen. Details im Abschnitt „Türme“.
- **Erledigt 31.10.:** Paket 8d, Balancing der neuen Inhalte (Commit „Balancing: neue Inhalte“): Simulator erweitert (Tempo ×6, gezielte Builds, Reichweite, Salven-Modell der Schildkröte mit Fix der Schützen-Erkennung, Flammenstrahl mit `beam_max_targets` und Gegnerdichte, `--combos`, `--set`), Werte nach OK des Spielers geändert. Details, Tabellen und Kombinationen im Abschnitt „Balancing der neuen Inhalte (Paket 8d)“.
- **Erledigt 31.10.:** Paket 9, Teil „Startwaffen je Charakter“ (Commit „Feature: Startwaffen je Charakter (Phase 15, Paket 9)“): 22 Listen aus PHASE_15 ohne Konflikt mit den Einschränkungen, Auswahl mit Werten, Klassen, ehrlichem Synergie-Hinweis und Tooltip inkl. Charakter-Boni, gespeicherte Wahl je Charakter, „Nochmal“ mit Charakter und Startwaffe des Run-Starts, Simulator `--start-weapons`. Details, Tabelle und Austauschvorschläge im Abschnitt „Startwaffen je Charakter“.
- **Erledigt 31.10.:** Startwaffen-Tausch nach Simulator-Prüfung (Commit „Balancing: Startwaffen getauscht (Phase 15, Paket 9)“): 13 Charaktere mit geänderter Liste, neue Simulator-Tabelle und Prüfung der Kerze-Freischaltung im Abschnitt „Startwaffen je Charakter“.
- **Erledigt 01.11.:** Paket 9, Teil „Gesamtstatistiken und Achievements“ (Commit „Feature: Gesamtstatistiken und Achievements (Phase 15, Paket 9)“): 45 Achievements nach Liste und OK des Spielers, Statistik-Bildschirm mit 6 Reitern, Lexikon-Reiter, gestapelte Popups, einmalige rückwirkende Gutschrift. Details im Abschnitt „Gesamtstatistiken und Achievements“.
- **Erledigt 01.11.:** „Geisterheer“ neu: Schattengeister besiegen 900 Gegner in einem Run (Simulator, Spannung 0; vorgeschlagen waren 300, die schafft praktisch jeder Run). Irrlicht-Texte nennen jetzt die erreichbaren 4 gleichzeitigen Geister statt der Grenze 8. Details im Abschnitt „Gesamtstatistiken und Achievements“.
- **Als Nächstes:** Paket 9 ist damit fertig. Danach die offenen Balancing-Punkte unten (Nahkampf auf Spannung 3, Vampirbirne) bzw. das nächste Paket aus PHASE_15.

Offene Punkte:
- **Nahkampf-Faktor bestätigen (Auftrag 28.12.2026):** Die Verteidigung „Mensch“ rechnet Nahkampf mit Faktor 2,0 (doppelt so viele Treffer am Spieler). Mit 2 echten Nahkampf-Runs des Spielers bestätigen; beide Spannung 3, nach der Startwaffen-Runde: Glühfaden-Boxer mit Funkenfaust und Standardbirne mit Kabelpeitsche; je Run erreichte Welle, Todesursache, Sonderwelle 11/12 notieren.
- **Startwaffen-Runde erledigt (28.12.2026):** PHASE_16.md „Startwaffen-Runde“ und „Teil 2“, Schnitt 80 / 48 / 22 %. Offen für eine spätere Runde: 13 Kombinationen über 90 / 60 / 35 % (vor allem Blitzwerfer, Voodoo-Nadel, Boxer–Funkenfaust, Smartbulb), Lampenhammer-Fallen nach dem Nahkampf-Faktor, schwach auf S5: Gewächshauslampe 9 %, Irrlicht 11 %.
- **Spätere gemeinsame Balancing-Runde (Auftrag 28.12.2026), erst nach den 2 Nahkampf-Runs des Spielers (Faktor bestätigt):** Die 13 Kombinationen über 90 / 60 / 35 % bleiben bis dahin. Dann in einer Runde: zuerst Blitzwerfer und Voodoo-Nadel als Waffe ansetzen (stecken in 5 der 13 Fälle), dazu Boxer–Funkenfaust, Smartbulb und Discokugel mit Fernkampf, Lampenhammer-Fallen (Boxer, Halogenstrahler, Blitzlicht), Lichterkette–Funkenpistole, Vampirbirne auf S5 (14 %).
- **Feuerzeugwerfer-Gefühl (28.12.2026):** Mit 0,53 s Abklingzeit wirkte er wie einzelne Stöße. Gelöst mit der Flammenzunge (nur Optik, PHASE_16.md „Flammenzunge“): 0 % Frames ohne sichtbare Flamme.
- **Balancing für den Abschluss (1): Nahkampf auf Spannung 3.** In `--start-weapons` liegen Nahkampf-Startwaffen auf Spannung 3 allgemein hinter Fernkampf und Strom (z. B. Standardbirne: Glasscherbe 59 %, Funkenfaust 47 % gegen Funkenpistole 79 %). Prüfen, ob das echt ist oder ein Simulator-Artefakt (Treffer- und Schadensmodell für Nahkampf, Kontaktschaden in der Nähe, Reichweite), am besten mit echten Runs auf Spannung 3; falls echt, Nahkampf-Waffen oder -Stats anheben.
- **Balancing für den Abschluss (2): Vampirbirne auf Spannung 3 zu schwach.** Glasscherbe 39 %, Funkenfaust 33 % gegen Kabelpeitsche 71 %; kein Startwaffen-Tausch innerhalb von 15 Punkten gefunden (Prisma 99 % wäre zu stark). Den Charakter selbst anpassen (z. B. Lebensraub, HP-Verlust), Zusammenhang mit Punkt (1) beachten.
- Echter Endlos-Run zur Bestätigung von Welle 25 und 30 steht aus.
- `stats.runs` = 2 im echten Spielstand ist geklärt (22.10.): Die 6.014 Kills übersteigen, was ein einzelner Run auf Spannung 0 liefern kann (rund 4.850 Gegner in den Wellen 1–19 plus Bosswelle). Es sind also zwei echte Runs mit Kills zu Ende gegangen, vermutlich der in der Sicherung vom 21.10. gespeicherte, unterbrochene Run (per „Fortsetzen“) und der Sieg mit dem LED-Schützen. Headless-Check und Tests können seit dem 22.10. ohnehin nicht mehr in den echten Spielstand schreiben.
- Runs, die zwischen dem 21.10. 14:10 (Fehler eingeführt) und dem Fix endeten, fehlen in der Statistik und lassen sich nicht nachtragen.
- Schwungrad, Heilturm-Stapel und Schildkröte im echten Spiel prüfen.
- Neonröhre und LED-Schütze liegen seit dem Reichweiten-Modell (8d) auf Spannung 3 deutlich höher (50 → 67 %, 60 → 68 %); beide haben viel Reichweite (+100 bzw. +50). Nichts geändert, bei Gelegenheit im echten Spiel prüfen.
- Lexikon: Wird der Filter per Code gesetzt (`set_filter`), zeigt das Auswahlfeld weiter „Alle“, obwohl korrekt gefiltert wird. Betrifft nur Skripte, nicht die Bedienung.
- `piercing_dmg_pct` und `boss_dmg_pct` wirken seit Paket 2, aber noch kein Item gibt diese Stats (Kandidaten für Paket 8).
- Der Run-Ende-Bildschirm wurde mit nachgestellten Run-Daten geprüft (Screenshots 1920×1080 und 1280×720, Sieg und Tod im Endlos-Modus). Ein echter Sieg im Spiel mit Blick auf DPS-Werte und Diagramm steht noch aus.
- Erledigt 22.10.: „ObjectDB instances leaked“ im Headless-Check der Run-Szene. Betroffen waren nur `AudioStreamWAV` und `AudioStreamPlaybackWAV`: Effekte, die beim Beenden noch liefen. `stop()` übergibt das Stoppen asynchron an den Mixer-Thread; endet das Programm vorher, hält der AudioServer die Wiedergabe fest. Jetzt spielt der AudioManager headless keine Effekte (`output_enabled`), und „Beenden“ bzw. Fenster schließen laufen über `AudioManager.quit_game()` (alles stoppen, 0,1 s warten). Messung mit Unendlich HP über 20 Endloswellen (21–41): Nodes konstant 5.227, Objekte 11.430 ± 30, Resources konstant 1.276. Während eines Runs bleibt nichts liegen; die Zunahme in den ersten Wellen sind neue Gegner-Pools (je Gegnertyp 30 vorgewärmte Gegner, 271 Nodes).

Hinweise für den Neustart:
- Admin-Modus: `GameState.admin.used` sperrt `Unlocks.check` und `Unlocks.evaluate_run_end`. Neue Zähler (Achievements in Paket 9, Endlos-Bestwert in Paket 6) müssen dieselbe Sperre beachten.
- `Player.rebuild()` baut alle Werte neu auf (Charakter, Items, Run-Modifikatoren, Set-Boni); `test_player_rebuild.gd` vergleicht das für alle 22 Charaktere mit dem normalen Aufbau. Neue Effekt-Arten müssen dort weiter exakt gleich herauskommen.
- Der echte Spielstand liegt unter `%APPDATA%\Godot\app_userdata\Bulbro\save.json` (Sicherung `save.backup_2026-10-21.json`). Nie ohne OK des Spielers ändern. Tests nutzen `test_save.json` (`tests/pre_run_hook.gd`), Screenshot-Skripte sollen `SaveManager.use_path("user://shot_save.json")` setzen.
- Läufe mit Fenster (Screenshots, Messungen) immer mit `-- --mute` starten (Regel in CLAUDE.md).
- Spielstand-Trennung (22.10.): Ohne Bildschirm nutzt das Spiel automatisch `user://headless_save.json` (frisch bei jedem Start), Tests zusätzlich `test_save.json`. Skripte mit Bildschirm setzen `-- --save=user://<name>.json` oder `BULBRO_SAVE`. Abgesichert durch `tests/unit/test_save_isolation.gd`.
- Leere Literale `{}`/`[]` nie in Ternär-Ausdrücken an typisierte Variablen geben; `tests/unit/test_typed_literals.gd` schlägt sonst fehl.
- Screenshots in echter Größe 1920×1080 gehen nur im Vollbild, gesetzt im Skript (`DisplayServer.window_set_mode`). `--resolution` allein ergibt wegen der Taskleiste 1920×1061.

## Bedienung zum Testen

| Taste | Funktion |
|---|---|
| F5 (Godot) | Spiel starten (Hauptmenü → Charakter → Startwaffe → Spannung → Run) |
| WASD / Pfeile / Stick | Bewegen |
| Esc / Start | Pause (Weiter, Optionen, Aufgeben) |
| F3 | Debug-Overlay mit allen Stats, FPS und Gegnerzahl |
| F10 | Admin-Menü (Optionen → Erweitert → Admin-Modus): Welle/Endlos wählen, Zeit anhalten/überspringen, Türme neu bauen, Geschwindigkeit, Hitboxen, Charakter wechseln, Level/Funken setzen, Unverwundbar, Unendlich HP, Schaden x10, Gegner spawnen (auch Elites/Bosse)/entfernen/Arena füllen, Waffen/Items/Begleiter geben und entfernen, Shop kostenlos/Reroll gratis/Angebot platzieren, alle Charaktere freischalten |

Bosse testen: F10 → Run → Welle 20 starten; bei Spannung 5 erscheinen beide Bosse. Admin-Runs zählen nicht für Freischaltungen und Statistiken (Abzeichen „ADMIN“ im HUD).

## Stand je Phase

| Phase | Inhalt |
|---|---|
| 0 | Projektgerüst, Autoloads, Input-Map, GUT, CLAUDE.md |
| 1 | Art-Pipeline: SVG-Stil, Shader (Hit-Flash, Kontur), Juice-Animationen |
| 2 | Stat-System (FLAT, PERCENT, X-Modifikationen), Kampfformeln, Spieler, Arena, Debug-Overlay |
| 3 | Waffen-Grundsystem: Nah-/Fernkampf, gepoolte Projektile, Schadenszahlen |
| 4 | Gegner mit Verhaltens-Komponenten, 20 Wellen, rotes X, 100-Gegner-Limit, HUD, Game Over |
| 5 | Funken, Beutel, XP/Level, Batterien, Kartons, Leuchtkristalle, Funkendieb, Aufladung |
| 6 | Wellenende als State Machine: Kartons → Level-ups → Shop |
| 7 | Shop: Seltenheit, Sperren, Reroll, Inflation, Kombinieren, Stat-Vorschau |
| 8 | Effektsystem; alle 17 Waffen, 34 Items, 13 Set-Boni, Lampenturm; Debug-Menü; Datenprüfung |
| 9 | 12 Charaktere mit Sonderregeln und Freischaltungen; Hauptmenü, Auswahl, Optionen, Run-Ende |
| 10 | Restliche Gegner, Phasensystem, 3 Elites, 2 Bosse, Elite-/Hordewellen, legendäre Kartons |
| 11 | Partikel, Screenshake, Hit-Stop, Bodenflecken, synthetisierte Sounds, Musik-Loop, AudioManager |
| 12 | Versionierter JSON-Spielstand, Challenges mit Popup, gesperrte Items, Barrierefreiheit, manuelles Zielen, Run fortsetzen |
| 13 | Balancing-Simulator, Endlos-Modus, Übersetzungsprüfung (DE/EN), Performance-Pass, Windows-Export-Preset |
| 14a | Feste Angebotskarten (Kopf/Mitte/Fuß, gleiche Höhe, Schrift schrumpft statt Karte), Charakterauswahl mit festen Bereichen (Raster 4 Reihen, Infopanel scrollt intern) |
| 14c-3 | 10 neue Charaktere, Freischaltungen mit Fortschritt (Bestwert/Summe), 10 Sieg-Items, Debug: alle Charaktere freischalten |
| 14c-2 | 5 neue Startwaffen: Seelenlaterne, Feuerzeugwerfer, Kristallstab, Voodoo-Nadel, Dornenranke (auch im Shop) |
| 15-3 | Admin-Modus (F10, Optionen → Erweitert): Admin-Menü mit 6 Reitern, Admin-Runs zählen nicht, `Player.rebuild()` mit Regressionstest für alle 22 Charaktere |
| 15-4 | HUD und Tooltips: HP-Leisten unter normalen Gegnern (Option Immer/Nur bei Schaden/Aus), Tooltips für Waffen, Items, Set-Boni und Stats in Shop, Pause und Run-Ende (Maus und Gamepad, nie abgeschnitten), Stat-Panel mit Farben und Obergrenzen, Leiste „Aktive Set-Boni“, Tier-Kontur der schwebenden Waffen, Kills/Schaden je Waffe/Item/Effekt |
| 15-6 | Endlos-Modus überarbeitet: eigene `EndlessConfig` und `EndlessRules`, Dichte-Zuwachs, schwindende Aufladung, Doppelboss alle 10 Wellen mit linearem Zyklus-Bonus und legendären Kartons, Elite-/Hordewellen in Welle 25/35/…, Banner „Bosse besiegt! Zyklus n geschafft“, Zähler „Besiegte Boss-Zyklen“ (Run-Statistik und Historie), HUD „Endlos 7 (Welle 27)“, Shop-Hinweis „Nächste Welle: Bosse“, Bestwert „Höchste Endlos-Welle“ je Charakter (Charakterauswahl, Lexikon), Lexikon-Thema „Endlos-Modus“ |
| 15-5 | Run-Statistiken und Run-Ende: Reiter „Übersicht“/„Statistiken“ (Q/E, LB/RB), Zusammenfassung (Kampfzeit, Welle, Level, Kills, Funken gesammelt/ausgegeben, erlittener Schaden, geheilte HP, Ausweichen, Rerolls), Tabelle je Quelle mit Kills, Schaden, Anteil und DPS seit dem ersten Treffer, sortierbar (Spaltenkopf, R/X), MVP-Abzeichen, Diagramm „Schaden pro Welle“, Run-Historie der letzten 20 Runs, Schadenszahlen verschwinden beim Run-Ende |
| 15-8a | Einzigartige Items: Seltenheit „Einzigartig“ (Tier 5, Gold `#F5A623`, eigene Kartenfarbe und Kontur, Lexikon-Filter), max. 1 pro Run, eigener Shop-Wurf ab Welle 5, nie in Kartons; 10 Items mit Icons und Sprüchen; Effekttypen Stat pro Stat/Level/Funken (live, Obergrenze, Herkunft im Stat-Tooltip), Bonus unter X % HP, tödlichen Treffer überleben, verstärkter Angriff nach N Kills; HUD-Anzeigen Reservebatterie/Kondensator, „Gerettet!“ |
| 15-8b | Begleiter: eigener Item-Typ „Begleiter“ mit Tiers I–IV (Kombinieren wie Waffen), höchstens 2, beim dritten fragt der Shop, wer ersetzt wird (25 % zurück); Leuchtkäfer, Funkenspatz, Lampenschirm-Schildkröte, Batterie-Igel, Mini-Birne mit SVGs und Juice-Animationen (flattern, rollen, ducken, hüpfen); Verbündeten-Ebene, unverwundbar, kein Gegnerlimit; Lexikon-Reiter, Tooltips, Kills/Schaden in der Run-Statistik, Admin, Fortsetzen; Simulator `--pets` |
| 15-8c | Türme: Flammenturm (Strahl mit Brand), Frostturm (30 % langsamer in der Aura), Heilturm (grüne Aura, grüne Heilzahl), Stolperdraht (Minen mit ExplosionAction) als stapelbare Items; Ring-Platzierung zu Wellenbeginn, höchstens 12 Türme und 24 Minen; SVGs, Tooltips, Lexikon-Tabelle „Türme“, Run-Statistik, Admin „Türme neu bauen“, Fortsetzen; Freischaltungen zählen nur Lampentürme; Simulator `--towers` |
| 15-9b | Gesamtstatistiken und Achievements: 45 Achievements (`AchievementData` erweitert `ChallengeData`, 11 Kategorien, leicht/mittel/schwer) mit Icons, Fortschritt („6.053/10.000“) und Datum; Prüfung über `Unlocks.check` inkl. Admin-Sperre; Popups stapeln sich (bis 4, Rest wartet); Hauptmenü „Statistiken“ mit Reitern Allgemein, Charaktere, Waffen/Items, Gegner, Run-Historie (anklickbar), Achievements (Filter mit Zähler je Kategorie); Lexikon-Reiter „Achievements“; einmalige rückwirkende Gutschrift aus dem Spielstand |
| 15-9a | Startwaffen je Charakter: 2–4 Startwaffen für alle 22 Charaktere, Auswahl mit gleich großen Karten (Werte, Klassen, Synergie-Hinweis), Tooltip mit Werten inkl. Charakter-Boni (Maus und Gamepad), letzte Wahl je Charakter gespeichert und vorausgewählt, „Nochmal“ nimmt Charakter und Startwaffe des Run-Starts (auch nach Admin-Charakterwechsel), Simulator `--start-weapons` |
| 15-7 | Boss-Phasen sichtbar: Phasennamen in den Daten, HP-Leiste mit Markierungen an den HP-Schwellen, „Phase 2/3: Name“ und Uhr mit Restzeit bei Zeitwechsel, kompakte Doppelleiste bei zwei Bossen, Banner beim Wechsel, Aura in Phasenfarbe, Screenshake (Option), 0,5 s Unverwundbarkeit mit Schimmern und grauem „Immun“; Lexikon mit Phasennamen; alle UI-Zeichen in der Schrift (Test) |
| 14c-5 | Charakter-Simulator; Balancing in zwei Runden: neue Charaktere und Waffen, schwache alte Charaktere (Kerze, Taschenlampe, Discokugel, Nachtlicht), Drohnenleuchte |
| 14c-4 | Eigene Grafiken für die Charaktere 13–22, Porträts (alle 22), Lichtfarben, Schweben/Flackern (Irrlicht), pendelnde Kristalle (Kronleuchter), Effekt-Blitz (Stroboskop); Fluch-Symbol, Geister, Frost/Eis, Ranken, Flammen, Spiegelglanz, Feuerball, Frostnova-Ring, Kettenblitz, Licht-Drohne, Lichtranke; Option „Blitzeffekte reduzieren“ |
| 6 (Lexikon) | Hauptmenüpunkt „Lexikon“ mit 6 Reitern (Charaktere, Waffen, Items, Gegner, Waffenklassen, Spielmechaniken), Suche über alle Reiter, Filter, Sprüche (`lore_text`) für alle Einträge |
| 14c-1 | Systeme für 10 neue Charaktere: Fluch, Verlangsamen/Einfrieren/Festhalten, Verbündete (Schattengeister), Seelenglas, Zauberzyklus, Spiegelbild, Drohnen, Lichtranke, Brand-Erweiterungen, Vampirbirnen-Effekte |
| 15-1 | Fix: Absturz am Run-Ende (Sieg und Niederlage). `Unlocks.make_context` wies nach `end_run()` ein ungetyptes `{}` an `Dictionary[String, int]` zu; Challenges, Speichern und `clear_run` fielen aus. Regressionstest `test_boss_victory.gd` (inkl. Arena-Bosssieg mit Spiegelkugel auf Spannung 5) |
| 15-2 | Lexikon: Umschalter „Alles anzeigen“ (F / Y, im Spielstand gespeichert) deckt gesperrte Charaktere und Items vollständig auf; Schloss-Abzeichen auf der Karte, Kasten „Noch gesperrt“ mit Bedingung im Detail. Alle 39 Stats im Reiter Spielmechaniken mit Wirkung, Formel, Beispiel und Grenze; Beispielzahlen werden aus den Formeln und Configs berechnet (`Lexicon.stat_values`). Durchschlag-Schaden % und Boss-Schaden % wirken jetzt (vorher ohne Funktion). Fix: kein Sound-Leak mehr beim Beenden |

Leistung (Radeon RX 590, 1080p, VSync 144 Hz): 100 Gegner aller Typen mit 6 Tier-IV-Fernwaffen min. 118 FPS; 100 Gegner + 300 Projektile konstant 144 FPS.
100 Gegner + 8 Verbündete + Spiegelbild mit 6 Waffen (Welle 14): mit VSync Ø 143, min. 137 FPS; ohne VSync Ø 311, min. 214 FPS.
Paket 4 (neue Partikel und Status-Grafiken, Welle 14, 100 Gegner, VSync): Kronleuchter mit 6 Kristallstäben T4 Ø 138, min. 122 FPS; Spiegelkugel mit 6 Fernwaffen T4 Ø 140, min. 123 FPS.
Phase 15, Paket 6 (Endlos-Welle 49 und Bosswelle 50 per Admin, Arena ständig auf 100 Gegner aufgefüllt, 6 Fernwaffen T4, Standardbirne, zwei Läufe): Welle 49 mit VSync Ø 144–146, min. 117–124 FPS, ohne VSync Ø 451–548, min. 360–414; Welle 50 (beide Bosse + Begleiter) mit VSync Ø 145–148, min. 141–144, ohne VSync Ø 477–547, min. 403–491. Die stärkeren Gegner kosten nichts; das Limit von 100 Gegnern bleibt die Obergrenze.
Phase 15, Paket 8 (Begleiter; Spiegelkugel mit 6 Waffen T4 und Spiegelbild, 8 Schattengeister, 100 Gegner ständig aufgefüllt, Welle 14 mit angehaltener Zeit, liegende Funken laufend entfernt; abwechselnd je 10 s mit Leuchtkäfer T4 + Mini-Birne T4 und ohne Begleiter): mit VSync Ø 152–153, min. 142 FPS mit Begleitern bzw. Ø 152–153, min. 97–144 ohne; ohne VSync Ø 230–263, min. 187–237 mit bzw. Ø 229–255, min. 147–220 ohne. Der Stand vor dem Paket (gleicher Aufbau ohne Begleiter) lag ohne VSync bei Ø 199, min. 147–158. Die Begleiter kosten messbar nichts; zwischen zwei Läufen schwanken die Werte um bis zu 30 %. Falle bei solchen Messungen: Bei angehaltener Zeit sammeln sich die Funken am Boden und drücken die Bildrate über Minuten deutlich. Deshalb hier laufend entfernt.
Phase 15, Paket 4 (HP-Leisten unter Gegnern, Welle 14, 100 Gegner ständig aufgefüllt, 6 Fernwaffen T4, zwei Läufe): Leisten „Immer“ (100 sichtbar) mit VSync Ø 142–143, min. 113–128 FPS, ohne VSync Ø 346–390, min. 235–355; Leisten „Aus“ mit VSync Ø 144, min. 143–144, ohne VSync Ø 315–373, min. 218–266. Die Leisten kosten messbar nichts; die Minima mit VSync fallen in den ersten Messblock direkt nach dem Wellensprung.

## Entscheidungen und Startwerte

Alle Werte liegen als `.tres` unter `data/` und lassen sich ohne Code ändern.

### Kampf und Stats
- Negative Rüstung: jeder Punkt +1/15 mehr Schaden (Gegenstück zu 6,66 % pro positivem Punkt).
- Negatives Angriffstempo wirkt halb so stark wie positives.
- „X-Modifikationen +Y %“ wirken nur auf Zuwächse (Items, Upgrades, Set-Boni), nicht auf Basiswerte. Startboni eines Charakters zählen zur Basis.
- Mehr Max HP heilt um denselben Betrag.
- Waffen ohne eigene Angabe: 3 % Krit-Chance, Krit x2.
- Durchschlag-Schaden %: nach jedem Durchschlag Schaden x (1 + Wert/100), mehrfach bei mehreren Durchschlägen; ohne Stat kein Abzug.
- Boss-Schaden %: Waffentreffer und Explosionen gegen Elites und Bosse x (1 + Wert/100). Noch kein Item gibt diese beiden Stats.
- Brand-Ticks werden durch negatives Brand-Tempo höchstens auf 10 % gebremst (`CombatMath.BURN_SPEED_MIN_FACTOR`).

### Gegner und Wellen
- Rammkäfer: GDD-Tempo 400 als Sprint-Klasse gelesen (verfolgt mit 220–260 px/s, sprintet mit 800 px/s).
- Gruppengrößen und Spawn-Intervalle steigen pro Gegnertyp linear von seiner ersten Welle bis Welle 20.
- Elites: Kontaktschaden 3 (+1 pro Welle), Projektile 2 (+0,8), 20 Funken, legendärer Karton.
- Bosse: 29.000 HP, Kontaktschaden 30, Projektile 23. Welle 20 endet erst mit dem Tod aller Bosse; nach Ablauf des Timers spawnen keine normalen Gruppen mehr.
- Hordewelle: doppelte Gruppengröße.
- Spannung: +8 % Gegner-HP/-Schaden pro Stufe (bis +40 %); alle Stufen sofort wählbar.

### Wirtschaft und Shop
- Verbrauchsgegenstand: 2 % pro Kill, davon anfangs 35 % Kartons.
- Leuchtkristalle: 25 % Spawnchance alle 10 s, höchstens 4; HP 10 + 5 pro Welle ab Welle 2.
- Seltenheit: Tier II +6 %, Tier III +2 %, Tier IV +0,23 % pro Welle; Deckel 60 % / 25 % / 8 %.
- Reroll-Zuschlag: max(1, halbe Wellennummer).
- 35 % der Shop-Angebote sind Waffen.
- Upgrades „analog ergänzt“: Ausweichen und Tempo 3/6/9/12, Aufladung 5/8/10/12.

### Waffen und Items
- Lötkolben: Brand 3 Schaden x3 Ticks (skaliert mit Tier); Brandausbreitung im Radius 140 px.
- Blitzwerfer: Ketten-Reichweite 220 px. Glühwürmchen-Stab: Zielsuche 360°/s.
- Lampenturm: Abklingzeit 1,0 / 0,85 / 0,72 / 0,6 s je Tier des Schraubenziehers, gebaut zu Wellenbeginn.
- Supernova: Explosionsradius 90 px.
- Durchschlag und Abprall von Items laufen über die Stats `piercing` und `bounces` (kein eigener ProjectileModEffect).
- Waffen-Grafiken (48 px) dienen auch als Icons; Items haben eigene 64-px-Icons.

### Charaktere und Meta-Progression
- Startwaffe „beliebig“ = Auswahl aus den 4 Standard-Startwaffen (Funkenpistole, Glasscherbe, Ast, Funkenfaust).
- Freischaltungen sind Challenges (`data/challenges`): 7 Charakter-Bedingungen aus dem GDD und 12x „Sieg mit Charakter X schaltet Item Y frei“.
- Sieg-Items (anfangs gesperrt): Standardbirne → Sonnenkollektor, Glühfaden-Boxer → Ewige Flamme, Neonröhre → Prismenlinse, LED-Schütze → Glasfaser, Lavalampe → Blitzableiter, Taschenlampe → Werkstattkoffer, Discokugel → Discosplitter, Lichterkette → Verlängerungskabel, Halogenstrahler → Supernova, Nachtlicht → Ladestation, Blitzlicht → Schmierfett, Kerze → Recyclingschild. Kernreaktor und Laserzielfernrohr bleiben frei, damit legendäre Kartons immer Tier IV liefern.
- Spielstand `user://save.json` (Version 2), Migration aus `save.cfg` und Version 1; Tests nutzen eigene Dateien (GUT-Pre-Run-Hook).
- Run fortsetzen: Speichern am Shop-Beginn; die Shop-Angebote bleiben beim Laden unverändert.
- Barrierefreiheit (Gegner-HP/-Schaden/-Tempo 25–100 %) wirkt ab dem nächsten Run.

### Juice und Audio
- Hit-Stop 30 ms mit 0,15 s Abklingzeit, damit Krit-Serien nicht ruckeln.
- Im Headless-Modus wird keine Musik gestartet (kein Ton, vermeidet Warnungen beim Beenden).

### Status-Effekte und Charakter-Systeme (Paket 14c-1)
Gemeinsame Werte in `data/config/status_config.tres`, effektspezifische Zahlen in den Effekt-Resources.
- Neue Trigger-Haken im `ItemEffect`: Waffenangriff, Waffentreffer, brennender Tod, Überheilung, Wellenende. Zustand pro Exemplar in `TriggerEntry.state`.
- **Fluch** (`CurseStatus`): +1 Stapel pro Treffer (max. aus dem Effekt), Dauer wird zurückgesetzt, Schaden pro Sekunde x Stapel, erlittener Schaden +x % pro Stapel (wirkt auf jeden Schaden, auch Brand und Fluch-Ticks).
- **Verlangsamen/Einfrieren/Festhalten** (`SlowStatus`): stärkere Verlangsamung gewinnt; Faktor 0 stoppt Bewegung, Verhalten (auch Schießen) und Kontaktschaden. Elites/Bosse halten Status nur 50 % der Dauer. Nach dem Festhalten 1,5 s Schutz.
- Farbton nach Priorität: Frost vor Brand vor Fluch, als Shader-Parameter `tint_color` (Alpha = Stärke; dunkle Konturen bleiben dunkel). Festgehaltene Gegner bekommen keinen Frostton, sondern Ranken.
- **Verbündete** (`Ally`, Ebene „allies“): unverwundbar, Gegner ignorieren sie, nicht in der Gegnergruppe (Waffen zielen nicht darauf, kein Gegnerlimit). Kontaktschaden alle 0,5 s, Mindesttempo 260. Globales Limit 16, Pool 8.
- **Seelenglas** (`SoulCounter` in `GameState.souls`, beim Fortsetzen gespeichert): Seelen werden beim Beschwören nicht verbraucht, max. aus dem Effekt (100).
- **Spiegelbild**: Kopien aller Waffen mit eigenem Schadensfaktor, kein Lebensraub, keine Angriffs-Effekte; folgt mit 90 px Abstand. Wird zu Wellenbeginn mit den aktuellen Waffen gebaut.
- **Drohnen**: Strukturen (`data/structures/drohne.tres`), kreisen mit 95 px Radius und 120 °/s; Level-ups während der Welle fügen sofort Drohnen hinzu.
- **Lichtranke**: Struktur-Art ROOT (`data/structures/lichtranke.tres`): Radius 70, hält 1,5 s fest, höchstens 5, zählt nicht als Lampenturm.
- **Brand**: neuer Stat Brandschaden %; Brandchance pro Treffer als Effekt; `OnKillEffect.only_burning` für Explosionen brennend sterbender Gegner; Brand-Kills werden gezählt.
- Neue Stats: `burn_dmg_pct`, `kill_spark_pct`. Sonderregeln am Spieler: kein HP-Regen, keine Krits. Lebensraub-Limit per Faktor.
- Periodische Effekte (Stroboskop-Blitz, Lichtranke) sind `TimedSpawnEffect` mit `FreezeEnemiesAction` bzw. `BuildStructureAction`.

### Neue Waffen (Paket 14c-2)
- Neue Tier-Felder statt Sondercode: `burn_chance` (Brand zündet pro Treffer nur mit Chance), `extra_souls` (Seelenglas), `root_chance`/`root_duration` (Festhalten über `Enemy.root`, mit Schutzzeit), `split_count`/`split_damage_pct` (Splitter).
- Feuerzeugwerfer: Kegel als zufällige Streuung von 30°, Projektil 700 px/s, Brand 2 x 3 Ticks (skaliert mit Tier wie der Schaden).
- Kristallstab: 3 Splitter im 70°-Fächer, 200 px Flugweite (`combat_config.tres`), treffen das zersplitterte Ziel nicht erneut und splittern nicht weiter.
- Seelenlaterne: Bonus-Seele wirkt nur, wenn ein Seelenglas-Effekt aktiv ist (Irrlicht).

### Charaktere 13–22 und Freischaltungen (Paket 14c-3)
- Werte stehen im GDD Abschnitt 10.
- Abweichung vom ursprünglichen Plan: Schwarzlicht wird über 300 Kills mit der Voodoo-Nadel freigeschaltet (50 gleichzeitig Verfluchte wären ohne Schwarzlicht nicht erreichbar). Vampirbirne: 200 statt 300 geheilte HP.
- Zündkerze: Brandchance-Schaden 3 (+50 % Strom) über 3 Ticks, Explosion beim brennenden Tod 3 (+50 % Strom), Radius 50. Kronleuchter: Feuerball 8 (+100 % Strom, Radius 70), Frostnova 4 (+50 % Strom, Radius 110), Kettenblitz 6 (+80 % Strom, 3 Sprünge, 220 px).
- Fortschritt: `progress.challenge_best` im Spielstand (Bestwert bei Run-Bedingungen), Gesamtwerte als Statistik (`burn_kills`, `crystals`, `kills_<waffe>`). Zuwächse eines Runs zählen nur einmal (`GameState.reported_totals`).
- „Run beenden“ (Drohnenleuchte) zählt die Lampentürme, die beim Run-Ende stehen; der Zähler bleibt nach dem Wellenende (Sieg in Welle 20) stehen, bis die nächste Welle neu baut.

### Grafiken und Effekte (Paket 4)
- Porträts (128 x 128) erzeugt `python tools/make_portraits.py` aus den Spielsprites (Lichthof in der Lichtfarbe der Figur); nach Sprite-Änderungen neu ausführen. Charakterauswahl und Run-Ende zeigen Porträts.
- `CharacterData`: `portrait`, `light_color` (Farbe des Spielerlichts), `idle_style` (Hüpfen oder Schweben mit Flackern), `swing_texture`/`swing_pivot` (Kronleuchter-Kristalle pendeln per `Juice.swing`).
- Status auf Gegnern: Flammen (flackern), Eiskristalle beim Einfrieren (mit Eis-Pop), Eiskristall-Partikel beim Verlangsamen (alle 0,45 s), Ranken beim Festhalten, Fluch-Symbol mit Stapelzahl (1,25-fach). Größen in `status_config.tres`.
- Schattengeister: helle Cyan-Tönung, Kontur 4 px, 78 % Deckkraft, Flackern und aufsteigende Partikelschleppe. Spiegelbild: bläulich, 60 % Deckkraft, wandernder Glanz (`mirror_sheen.gdshader`).
- Feuerball fliegt mit 1100 px/s und explodiert erst beim Ankommen (`ExplosionAction.travel_speed`); Frostnova als Eisring mit Zacken und Splittern; Kettenblitz unregelmäßig gezackt mit Funken an jedem Ziel.
- Stroboskop-Blitz: Bildschirm 32 % weiß für 0,16 s, mit „Blitzeffekte reduzieren“ 30 % davon; die Figur leuchtet kurz auf.

### Balancing der neuen Charaktere (Paket 5)
Grundlage: `--characters`, `--weapons`, `--items` (200 Runs, Vergleichswerte).
- Feuerzeugwerfer 80 % → 40 % Strom (er griff 5-mal pro Sekunde mit voller Skalierung an); Voodoo-Nadel Abklingzeit 0,50 → 0,65 s (Tiers 0,60/0,55/0,51); Seelenlaterne Grundschaden 8 → 11 (17/24/35); Blitzwerfer Abklingzeit 0,60 → 0,70 s (0,64/0,60/0,55).
- Drohnenleuchte 5 statt 4 Waffenslots, Drohnen 6 statt 4 Grundschaden (auch Wartungsdrohne); Vampirbirne +12 % Lebensraub, HP-Verlust 1 pro 4 s; Stroboskop-Blitz alle 10 s; Smartbulb -15 % Schaden.
- Blitzwürfel ohne Nachteil; Geisterkerze 25 % Chance, -1 Rüstung.
- Runde 2: Schwarzlicht -2 Rüstung, Kronleuchter Max-HP-Modifikationen -25 % (Schaden kürzen wirkte laut Simulator kaum, beide hatten große Schadensreserven); Feuerzeugwerfer Abklingzeit 0,20 → 0,25 s (0,23/0,21/0,20).
- Runde 2, alte Charaktere: Kerze +5 HP-Regen, +2 Rüstung (scheiterte vorher meist in Welle 3); Taschenlampe +20 Technik, kein Schadensmalus; Discokugel +125 Glück, -40 % Angriffstempo; Nachtlicht +7 HP-Regen, -15 % Schaden.
- Drohnenleuchte (Ziel ~80 % / 50 % Siegquote auf Spannung 0 / 3): Drohnen schießen alle 0,6 statt 1,0 s (gilt auch für die Wartungsdrohne), Start mit 3 Drohnen, +30 Technik. Getestet und verworfen: nur kürzere Abklingzeit, +50 % Fern-Skalierung (wirkungslos ohne Fern-Waffen), nur 3 Drohnen, 4 Drohnen + 40 Technik (77 % / 50 %).
- Bewusst nicht geändert: Zündkerze-Brandschaden, Fluch-Verstärkung, Kronleuchter-Zauberzyklus, Spawn-Intervalle auf Spannung 0 (Einsteigerstufe darf leicht sein).
- Siegquote im Schnitt aller Charaktere je Spannung 0–5 laut Simulator nach Runde 1: 82 / 74 / 63 / 52 / 43 / 31 %; nach Runde 2 auf Spannung 0 / 3: 85 % / 57 % (alte 12: 83 / 54 %, neue 10: 87 / 60 %).

### Lexikon (Paket 6)
- Einträge baut `Lexicon` (`scripts/systems/lexicon.gd`) aus der DataRegistry; neue `.tres` erscheinen automatisch. Effekttexte nutzen dieselben Funktionen wie der Shop (`ItemData.get_description`, `TextFormat.weapon_special_lines`, `TextFormat.describe_character_stats`).
- Neue Felder (alle Übersetzungsschlüssel): `lore_text` an Charakter, Waffe, Item, Gegner, Set-Bonus, Spannung und Lexikon-Thema; `CharacterData.tip_key`; `EnemyData.behavior_key`/`counter_key`; `BossPhaseData.description_key`.
- Spielmechaniken sind `LexiconTopicData` unter `data/lexicon` (Kategorie „lexicon“ der DataRegistry, ebenso neu: „difficulties“). Jeder Stat gehört zu genau einem Thema und wird mit `STAT_INFO_<STAT>` erklärt; Zahlen in den Texten kommen aus Formeln und Configs.
- „Ab Welle“ wird aus den Wellen berechnet (Funkendieb: `drop_config`, Rußschütze: auch über Brutsack, Elites: Sonderwellen der Spannungen, Bosse: Bosswelle). Beispielwerte gelten für Welle 20, bei Elites für ihre letzte mögliche Welle.
- Gesperrte Charaktere und Items: Silhouette, Name, Bedingung mit Fortschritt; die Suche findet bei ihnen nur Name und Bedingung.
- Komponenten: `EntryCard` (feste Größe, Schrift schrumpft bei langen Namen), `DetailPanel` (Kopf fest, Inhalt scrollt), `StatTable`. Reiter: Maus, Q/E, LB/RB (Aktionen `tab_prev`/`tab_next`); rechter Stick bzw. Bild auf/ab scrollt das Detailpanel.

### Admin-Modus (Phase 15, Paket 3)
- Merker `GameState.admin.used` ab der ersten ausgeführten Aktion (Öffnen allein zählt nicht), gespeichert im Fortsetzen-Stand; in der Shop-Phase wird der Fortsetzen-Stand sofort neu geschrieben.
- Admin-Run: keine Challenges, keine Bestwerte, keine Gesamtstatistik, kein Sieg; der Fortsetzen-Stand wird am Ende trotzdem gelöscht.
- Schaden x10 wirkt in `Enemy.take_damage` auf jeden Schaden an Gegnern. Unendlich HP: Treffer kommen an (Blitz, Trigger), ziehen aber keine HP ab. Wellen über 20 starten als Endloswellen.
- Spielgeschwindigkeit 0,5x/1x/2x/4x; der Hit-Stop kehrt zur gewählten Geschwindigkeit zurück. Hitboxen: Farbe nach Kollisionsebene.
- Level setzen passt den +1-Max-HP-Bonus pro Level an, ohne Upgrade-Karten. Item entfernen und Charakterwechsel bauen den Spieler mit `Player.rebuild()` neu auf.
- Charakterwechsel: Werte neu, Waffen bleiben (auch über dem Slot-Limit), aktuelle HP bleiben (höchstens Max HP). Effekte des alten Charakters enden (Drohnen, Spiegelbild, Geister verschwinden), die des neuen starten sofort. Das Seelenglas (`GameState.souls`) bleibt erhalten. Trigger von Items behalten ihren Zustand (Timer, Zähler); das gilt künftig auch für Kondensator-Zähler und Reservebatterie aus Paket 8.
- F4-Debug-Menü und F6-Arena-Füller gibt es nicht mehr; beides steckt im Admin-Menü.

### HUD und Tooltips (Phase 15, Paket 4)
- HP-Leisten nur unter normalen Gegnern; Elites und Bosse behalten die große Leiste oben (dort zeigt Paket 7 die Phasen). Standard „Nur bei Schaden“, Option unter Optionen → „HP-Leisten der Gegner“ (`enemy_hp_bars`, Index von `EnemyHpBar.Mode`). Größe, Abstand, Farben und Waffen-Kontur in `data/config/hud_config.tres` (Startwerte: Höhe 5 px, Breite 1,6 × Kollisionsdurchmesser, 28–72 px, Kontur 2,5 px mit 90 % Deckkraft).
- Tooltips (`GameTooltip`) hängen am Element, nicht an der Maus: rechts daneben, sonst links, sonst darunter oder darüber, zuletzt an den Rand geklemmt (8 px Abstand). Inhalte in `TooltipText`. Stat-Zeilen zeigen den Tooltip nur bei Maus-Hover, damit der Gamepad-Fokus nicht durch 30 Zeilen wandert. Im Shop zeigen die Kombinieren-/Recyceln-Buttons beim Fokus den Tooltip ihrer Waffe.
- Waffen-Tooltip: aktueller Schaden ohne Krit als „Summe = Grundschaden + x % von Stat“, dazu Schaden-% und Schadensfaktor (Spiegelbild); Abklingzeit, Reichweite und Krit mit allen Stats des Spielers. Set-Boni je Klasse mit Stufen 2–6, Set-Multiplikator des Charakters eingerechnet.
- Kills und Schaden je Herkunft: gezählt wird der Schaden, den ein Gegner tatsächlich verliert (ohne Overkill). Brand und Fluch zählen für die Waffe oder das Item, das sie ausgelöst hat; Explosionen von Projektilen und Splitter für ihre Waffe; Item-Aktionen für ihr Item; Charakter-Effekte als `character/<id>`; Strukturen und Drohnen als `structure/<id>`. Zwei gleiche Waffen teilen sich die Werte (Tooltip „alle 2 zusammen“).
- Obergrenzen im Stat-Panel (`CombatMath.stat_cap`): Ausweichen (`dodge_cap`), Krit-Chance, Lebensraub und Doppelte Funken je 100. Die Erklärung im Tooltip kommt aus denselben Texten wie im Lexikon (`Lexicon.stat_text`).
- Im Shop stehen die aktiven Set-Boni in der Kopfzeile „Waffen (x/y)“, damit auch 22 Items in zwei Reihen und die Wellen-Vorschau in 1280×720 sichtbar bleiben.

### Run-Statistik und Run-Ende (Phase 15, Paket 5)
- Quelle der Tabelle sind nur `RunStats.source_kills`/`source_damage` (Paket 4). Neu erfasst werden nur Werte, die es vorher nicht gab: Kampfzeit je Welle (`wave_times`), erlittener Schaden (nach Rüstung, auch bei „Unendlich HP“), ausgewichene Treffer, ausgegebene Funken (jede erfolgreiche `GameState.spend`) und Rerolls (Shop und Level-up, auch gratis). Geheilte HP gab es schon (`healed`).
- Kampfzeit: Der WaveManager zählt nur in der laufenden Welle, solange der Spieler lebt (Shop, Kartons, Pause und Zwischenzeit zählen nicht; Admin-„Zeit anhalten“ hält nur den Wellen-Timer an, nicht die Kampfzeit). Ein Tod mitten in der Welle schließt sie mit der bisherigen Zeit ab.
- Schaden pro Welle (`wave_damage`) ist keine eigene Zählung: Am Wellenende wird der Zuwachs der Summe von `source_damage` gespeichert.
- DPS je Quelle = Schaden / (Kampfzeit jetzt − Kampfzeit beim ersten Treffer dieser Quelle), mindestens 1 s (`min_dps_time`). `first_hit_time` steht im Fortsetzen-Stand. Spät gekaufte Waffen werden so nicht kleingerechnet.
- MVP ist die Quelle mit dem meisten Schaden (bei Gleichstand mehr Kills). Sortierung: Klick auf den Spaltenkopf (nochmal = Richtung umkehren), Taste R bzw. X am Gamepad (Aktion `stats_sort`) schaltet Schaden → DPS → Kills → Anteil → Name → Art durch. Zahlen mit Tausender- und Dezimalzeichen der Sprache (DE „1.234“ und „12,3 %“).
- Run-Historie (`run_history` im Spielstand): höchstens 20 Einträge (`history_size`), Top-3-Quellen (`history_top_sources`), geschrieben in `Unlocks.evaluate_run_end`. Admin-Runs fehlen. Ein Endlos-Run nach dem Sieg ersetzt seinen Eintrag (gleiche `GameState.run_id`, steht im Fortsetzen-Stand); ein Tod im Endlos-Modus bleibt Ergebnis „victory“ mit `endless_wave`.
- Startwerte in `data/config/run_stats_config.tres`: Historie 20, Top-Quellen 3, DPS-Mindestzeit 1 s.
- Schadenszahlen: Arena gibt den Pool beim Sieg und nach der Todesverzögerung frei, bevor der Bildschirm erscheint.

### Endlos-Modus (Phase 13, überarbeitet in Phase 15, Paket 6)
- Alle Werte in `data/config/endless_config.tres` (`EndlessConfig`), gerechnet in `EndlessRules` (Spiel, Shop, Lexikon und Simulator nutzen dieselben Formeln). „Endlos-Stufe“ = Wellen seit dem Sieg (Welle 21 = 1).
- Nach dem Sieg in Welle 20: „Endlos weiterspielen“. Endloswellen dauern 60 s und nutzen die Gegnergruppen von Welle 19.
- Pro Endloswelle (Zinseszins): Gegner-HP +6 %, Schaden +5 %, Tempo +3 % (höchstens +60 %), Gruppen erscheinen um 1 % häufiger (höchstens +100 %, Intervall geteilt durch den Faktor). Zusätzlich wachsen HP und Schaden weiter linear mit der Wellennummer wie in Welle 1–20. Das Limit von 100 Gegnern bleibt; die Schwierigkeit kommt aus stärkeren, nicht aus mehr Gegnern.
- Aufladung: Stufe 1 zahlt 50 % aus, danach je Welle 2 Prozentpunkte weniger, mindestens 10 %.
- Bosswellen: Stufe 10, 20, 30 … (Welle 30, 40, 50 …) nach Vorlage von Welle 20 (Begleitgruppen in den ersten 90 s). Beide Bosse mit vollen HP (keine 75 % wie bei Spannung 5), Endlos-Faktor plus linearer Zyklus-Bonus: Zyklus n = +40 % · n HP und +15 % · n Schaden (`Enemy.damage_multiplier`). Die Welle endet erst mit dem Tod aller Bosse, danach Kartons, Level-ups und Shop wie gewohnt; kein Sieg-Bildschirm.
- Jeder Endlos-Boss lässt 1 legendären Karton fallen (`boss_legendary_crates`).
- Nach dem Bosssieg: goldenes Banner „Bosse besiegt! Zyklus n geschafft“ (2 s, kleiner Sprung) mit Level-up-Klang, Partikeln, goldenem Ring und leichtem Bildschirmwackeln. `RunStats.boss_cycles` zählt mit (Run-Statistik nur im Endlos-Modus, Run-Historie `boss_cycles`, Fortsetzen-Stand).
- Sonderwellen auf jeder Spannung: Stufe 5, 15, 25 … (Welle 25, 35 …) ist Elite- oder Hordewelle, 40 % Horde. Hordewelle: Gruppen x1,5 (`horde_factor`; im normalen Run x2), Elite mit 75 % HP (`elite_hp_factor`). Ausgewürfelt mit dem Run-RNG jeweils für den nächsten 10er-Block (beim Weiterspielen und bei jedem Wellenstart), gespeichert in `GameState.special_waves`.
- HUD: „Endlos 7 (Welle 27)“. Shop: Vorschau mit Endlos-Boss- und Sonderwellen, vor jeder Bosswelle „Nächste Welle: Bosse“ (Welle 20: „Nächste Welle: Boss“).
- Bestwert „Höchste Endlos-Welle“ je Charakter (`progress.endless_best`, kein Versionssprung): zählt beim Erreichen einer Endloswelle (wie „Endlos-Welle n erreicht“ am Run-Ende), nicht in Admin-Runs. Angezeigt im Infopanel der Charakterauswahl und im Lexikon-Eintrag des Charakters.
- Ein Run wird in der Gesamtstatistik nur einmal gezählt; Funken und Kills nur als Zuwachs.
- Balancing 28.10. (Simulator `--endless`, 40 Runs je Charakter, Seed 4242): Die Startwerte (HP +15 %, Schaden +10 %, Dichte +2 %, Aufladung −4 Punkte, Horde x2, Elite 100 %) waren viel zu steil. Die benötigte DPS stieg ab Welle 21 um etwa 22 % pro Welle, der Build nur um etwa 5 %; Sieger starben im Median in Endlos 5 (Welle 25), 40 % an der ersten Elite-/Hordewelle, nur 5 % überlebten Welle 30. Ziel: Ø Build etwa Endlos 8–12, starke Builds etwa 20–30, der erste Doppelboss als echte Hürde.

| Alle Sieger | schwach (P10) | Ø Build (Median) | stark (P90) | überleben Welle 30 / 40 / 50 | häufigster Tod |
|---|---|---|---|---|---|
| Startwerte, Spannung 0 | Endlos 3 | Endlos 5 | Endlos 9 | 5 % / 0 % / 0 % | Endlos 5: 40 % |
| Startwerte, Spannung 3 | Endlos 2 | Endlos 5 | Endlos 7 | 3 % / 0 % / 0 % | Endlos 5: 33 % |
| **Neu, Spannung 0** | Endlos 5 | Endlos 10 | Endlos 20 | 29 % / 9 % / 3 % | Endlos 10: 28 %, Endlos 5: 16 % |
| **Neu, Spannung 3** | Endlos 3 | Endlos 7 | Endlos 15 | 23 % / 4 % / 2 % | Endlos 5: 21 %, Endlos 10: 19 % |

Je Charakter mit den neuen Werten, Spannung 0 (Siegquote = Anteil der Runs, die Welle 20 gewinnen; Endlos-Werte nur über die Sieger):

| Charakter | Siegquote | schwach (P10) | Ø Build (Median) | stark (P90) | Tod in Bosswelle |
|---|---|---|---|---|---|
| Standardbirne | 80 % | 5 (W25) | 9 (W29) | 15 (W35) | 22 % |
| Glühfaden-Boxer | 98 % | 5 (W25) | 10 (W30) | 15 (W35) | 36 % |
| Neonröhre | 80 % | 5 (W25) | 10 (W30) | 13 (W33) | 38 % |
| LED-Schütze | 78 % | 7 (W27) | 10 (W30) | 20 (W40) | 61 % |
| Lavalampe | 90 % | 9 (W29) | 10 (W30) | 28 (W48) | 50 % |
| Taschenlampe | 60 % | 2 (W22) | 6 (W26) | 10 (W30) | 13 % |
| Discokugel | 50 % | 4 (W24) | 5 (W25) | 10 (W30) | 20 % |
| Lichterkette | 85 % | 5 (W25) | 11 (W31) | 25 (W45) | 29 % |
| Halogenstrahler | 75 % | 3 (W23) | 6 (W26) | 11 (W31) | 17 % |
| Nachtlicht | 100 % | 2 (W22) | 6 (W26) | 12 (W32) | 3 % |
| Blitzlicht | 85 % | 5 (W25) | 9 (W29) | 15 (W35) | 24 % |
| Kerze | 90 % | 4 (W24) | 6 (W26) | 10 (W30) | 8 % |
| Irrlicht | 73 % | 5 (W25) | 10 (W30) | 20 (W40) | 41 % |
| Zündkerze | 90 % | 10 (W30) | 25 (W45) | 35 (W55) | 28 % |
| Kronleuchter | 85 % | 10 (W30) | 10 (W30) | 23 (W43) | 50 % |
| Schwarzlicht | 88 % | 9 (W29) | 10 (W30) | 23 (W43) | 46 % |
| Gewächshauslampe | 88 % | 5 (W25) | 8 (W28) | 12 (W32) | 17 % |
| Smartbulb | 85 % | 5 (W25) | 10 (W30) | 24 (W44) | 32 % |
| Drohnenleuchte | 90 % | 4 (W24) | 7 (W27) | 10 (W30) | 22 % |
| Stroboskop | 85 % | 5 (W25) | 10 (W30) | 15 (W35) | 24 % |
| Vampirbirne | 90 % | 5 (W25) | 10 (W30) | 14 (W34) | 25 % |
| Spiegelkugel | 75 % | 5 (W25) | 10 (W30) | 15 (W35) | 43 % |

Getestete Alternativen (20 Runs, Spannung 0): HP 8 %/Schaden 6 % → Median 8, P90 14, Welle 25 weiter eine Wand (30 % der Tode); HP 5 %/Schaden 4 % mit milderen Sonderwellen → Median 10, P90 28; Zyklus-Bonus 30 % statt 40 % ändert Welle 30 kaum (34 % statt 32 % überleben). Die Zahlen sind Vergleichswerte: Wie Builds nach Welle 20 weiterwachsen, schätzt der Simulator.

### Boss-Phasen (Phase 15, Paket 7)
- Namen und Aura je Phase in `BossPhaseData` (`name_key`, `aura_color`; Phase 1 ohne Aura, dann Orange `#F28C38`, dann Rot `#E74C3C`). Dimmer: Jagd, Sturm. Finsternis: Schatten, Ausbreitung, Raserei. Kolbengolem: Anlauf, Überdruck. Rußmutter: Klingentanz, Brut. Schattenweber: Gespinst, Spirale.
- Ablauf: `PhasedBehavior` wechselt wie bisher (HP-Schwelle oder Zeit), ruft `Enemy.begin_phase` (Unverwundbarkeit, Aura, Zusammendrücken) und sendet `Events.boss_phase_changed`. Das HUD zeigt das Banner, `JuiceHooks` spielt den Warnton (gemeinsame Abklingzeit mit dem Boss-Spawn) und wackelt über `Fx.shake`, das die Option „Screenshake“ respektiert.
- Während der Unverwundbarkeit prüft der Gegner keinen weiteren Wechsel. Ein großer Treffer über zwei Schwellen (Finsternis 75 % und 40 %) zeigt so jede Phase mindestens 0,5 s. Treffer in dieser Zeit verursachen keinen Schaden (auch Brand nicht) und zeigen höchstens alle 0,3 s ein graues „Immun“ je Gegner.
- Erkennbar ohne Farbe: Phasennummer und -name stehen in der Leiste und im Banner, die Markierungen erreichter Schwellen werden blasser. Bei Elites, die nach Zeit wechseln, wird die Markierung blass, sobald die Phase gewechselt hat, auch wenn die HP noch darüber liegen.
- HP-Leiste (`BossBar`): 720×26, Schrift 24; ab zwei Leisten kompakt 640×18, Schrift 20 (Doppelboss auf Spannung 5 und Endlos-Bosswellen; beide passen in 1280×720). Uhr-Symbol `art/ui/clock.svg` mit „24 s“, solange die Phase ein Zeitlimit hat.
- Startwerte in `data/config/boss_phase_config.tres`: Unverwundbarkeit 0,5 s, Schimmern 8/s mit 75 %, Trauma Boss 0,5/Elite 0,3, Aura 5 px; Banner Boss 56 px/1,8 s, Elite 38 px/1,2 s, 250 px über der Bildmitte; „Immun“ alle 0,3 s in `#9E9EA8`.
- Schrift: LilitaOne hat keine Pfeile (→ ▲ ▼ ▶) und keine Emoji. Ersetzt durch » (Stat-Vorschau, aktive Set-Stufe) und Icons `art/ui/sort_down.svg`/`sort_up.svg` (Sortierung der Run-Statistik). `tests/unit/test_font_glyphs.gd` prüft alle Übersetzungen und String-Literale im Code gegen die Schrift.

### Einzigartige Items (Phase 15, Paket 8)
- Seltenheit: `ItemData.UNIQUE_TIER = 5`, Anzeige überall „Einzigartig“ (`TIER_5`), Farbe Gold `#F5A623` als fünfte Tier-Farbe. Angebotskarten: dickere Goldkontur (6 px), leicht goldener Hintergrund (14 %), Schein. Lexikon: Filter „Tier“ bietet „Einzigartig“, Einträge mit Abschnitt „Einzigartig“ (Regeln).
- Shop (`data/config/shop_config.tres`): pro neu gezogenem Angebotsplatz ab Welle 5 ein eigener Wurf, Chance 4 % × (1 + Glück/100 × 0,5), höchstens 8 %, nie unter 0. Höchstens ein Einzigartiges pro Angebot (gesperrte zählen mit), nur Items, die weder besessen noch schon angeboten sind (`limit = 1`). Preis wie alle Items über `Economy.inflated_price`.
- Items (Startwerte, Preise vor Inflation): Panzerglas 110 (+1 Schaden % pro 1 Rüstung), Schwungrad 105 (+1 Nah pro 6 % Tempo, vor 8d pro 3), Glücksfassung 95 (+1 % Krit pro 6 Glück, vor 8d pro 10), Hochspannungsspeicher 115 (+1 Schaden % pro 4 Max HP, -1 HP-Regen, vor 8d -2), Gleichrichter 105 (+1 Strom pro 5 % Angriffstempo), Leuchtturm 90 (+3 Reichweite pro Level), Reservebatterie 115 (einmal pro Welle tödlichen Treffer mit 1 HP überleben), Thermosicherung 95 (unter 30 % HP +40 % Angriffstempo, +20 % Tempo), Kondensator 120 (nach je 13 Kills doppelter Schaden für den nächsten Angriff jeder Waffe, vor 8d 15), Sparlampe 85 (+1 Schaden % pro 10 Funken im Besitz, max. +30, Item-Preise +5 %, vor 8d pro 20 und +10 %).
- Effekttypen (allgemein, für spätere Items): `StatConversionEffect` (erweitert: Quelle auch `Stats.SOURCE_LEVEL`/`SOURCE_SPARKS`, `max_gain`, Herkunft), `LowHpStatEffect` (Bonus unter X % HP), `SurviveLethalEffect` (Ladungen pro Welle, Rest-HP; Hook `ItemEffect.on_lethal_hit`), `KillChargeEffect` (nach N Kills Faktor für den nächsten Angriff jeder Waffe). HUD-Anzeige über `ItemEffect.hud_charge` (0..1, negativ = keine).
- Umrechnungen rechnen live im `StatSystem`: `floor(Ausgang / per) × gain`, mit kleinem Zuschlag gegen Rundungsfehler (9 Tempo / 3 = 3), negative Ausgangswerte zählen als 0. Der Stat-Tooltip zeigt jede Umrechnung: „+12 Schaden % durch Panzerglas (aus 12 Rüstung)“. Level und Funken setzt der Spieler über `Events.xp_changed`/`level_up`/`sparks_changed` und beim Aufbau (`rebuild`).
- Reservebatterie: „Gerettet!“ in Gold über dem Spieler, Bildschirmblitz (gedämpft mit „Effekte reduzieren“), goldener Ring, Screenshake, Ton `heal`. HUD (unter den Funken): Icon voll = verfügbar, blass = in dieser Welle verbraucht. Kondensator: Icon mit Ladeleiste (Kills/15, hellblau), gold und voll, solange noch Waffen geladen sind; die Waffe blitzt beim verstärkten Angriff.
- Run-Statistik: Der Zusatzschaden eines verstärkten Angriffs zählt für den Kondensator, der Grundschaden für die Waffe. Tötet erst der Zusatzschaden, zählt der Kill für den Kondensator. Die anderen neun Items machen keinen eigenen Schaden.
- Geprüfte Tier-Stellen (grep nach „tier“), damit Tier 5 nirgends als „höheres Tier IV“ gilt:
  - Anzeige: `TextFormat.tier_name` (Shop-Karte, Tooltip-Titel, Lexikon-Untertitel und Filter, Admin-Listen) liefert „Einzigartig“, nie „Tier V“; `UiStyle.tier_color` (Karten, Build-Icons, Lexikon-Rahmen) liefert Gold. Test.
  - Kartons und legendäre Kartons: `Rarity.roll_tier` würfelt nur Tier 1–4, `Loot.pick_item` weicht nur innerhalb 1–4 aus; Einzigartige kommen nie aus Kartons, auch wenn alle Tier-IV-Items am Limit sind. Test.
  - Level-up-Seltenheit: `Rarity.roll_tier`/`guaranteed_tier` bleiben bei höchstens IV, Upgrades haben 4 Tier-Werte. Test.
  - Glücks-Tabellen: `RarityConfig` (Freischaltung, Zuwachs, Obergrenze je Tier) und die Lexikon-Tabelle haben nur 4 Einträge; Einzigartige nutzen eigene Werte in der ShopConfig.
  - Kombinieren: nur Waffen, Obergrenze `WeaponData.MAX_TIER` (IV); Items werden nie kombiniert. Test.
  - Recycling: Items lassen sich nur aus Kartons recyceln, Einzigartige kommen dort nie vor; Waffen-Recycling nutzt das Waffen-Tier (I–IV).
  - Inflation: nutzt den Item-Preis aus den Daten, nicht das Tier. Test.
  - Waffen-Kontur (`Weapon.tier_outline_material`), Strukturen, Admin-Waffen-Tier (1–4): betreffen nur Waffen.
  - Datenprüfung: Items Tier 1–5, Einzigartige müssen `limit = 1` haben, Umrechnungen nur mit gültigen Stats/Quellen.
- Simulator: `… -- 3 --items --uniques` (Kauf in Welle 8, Spannung 3, 200 Runs je Referenzcharakter) mit Spalte „Einzigartig“ und Ausreißern (mehr als 1,5 Standardabweichungen vom Schnitt der Einzigartigen). Modellierung im `CharacterSim`: Umrechnungen über echte Spieler-Stats (Level aus dem XP-Modell, 60 Funken im Besitz), Thermosicherung mit 20 % Zeitanteil unter der Schwelle, Reservebatterie als ein zusätzlicher Treffer Puffer pro Ladung, Kondensator als Zusatzschaden je Waffenangriff nach Kill-Rate.

Simulator-Ergebnis 28.10. (`-- 3 --items --uniques`, Referenz ohne Item: Siegquote 67 %, Ø Welle 18,8; Wertung = Δ Ø Welle + Δ Siegquote/10), altes Modell vor 8d; aktuelle Werte im Abschnitt „Balancing der neuen Inhalte (Paket 8d)“:

| Item | Preis | Δ Siegquote | Δ Ø Welle | Δ je 100 Funken | Befund |
|---|---|---|---|---|---|
| Reservebatterie | 115 | +12 | +0,36 | +1,35 | **Ausreißer stark** (+2,1 SD) |
| Thermosicherung | 95 | +5 | +0,33 | +0,86 | |
| Kondensator | 120 | +5 | +0,52 | +0,82 | |
| Schwungrad | 105 | +1 | +0,10 | +0,20 | schwach |
| Panzerglas | 110 | +1 | +0,06 | +0,16 | schwach |
| Gleichrichter | 105 | +1 | +0,05 | +0,14 | schwach |
| Glücksfassung | 95 | 0 | 0,00 | 0,00 | nicht bewertbar: Simulator-Builds haben kein Glück |
| Leuchtturm | 90 | 0 | 0,00 | 0,00 | nicht bewertbar: Reichweite wirkt im Simulator nicht (kein Raum) |
| Sparlampe | 85 | -3 | -0,02 | -0,32 | schwach (+3 % Schaden bei 60 Funken, Preise +10 %) |
| Hochspannungsspeicher | 115 | -3 | -0,30 | -0,50 | schwach, negativ: -2 HP-Regen wiegt mehr als +5–8 Schaden % |

Schnitt der Einzigartigen: Wertung +0,31 (Streuung 0,60), je 100 Funken +0,27. Zum Vergleich die Tier-III-Sieg-Items aus `--items` (gleicher Lauf, Tier IV wurde wegen des 20-Minuten-Limits nicht erreicht): Wertung im Schnitt +0,43. Die Einzigartigen sind also im Schnitt schwächer als die billigeren Tier-III-Sieg-Items; nur Reservebatterie, Thermosicherung und Kondensator liegen darüber. Die „Stat pro Stat“-Items hängen am Ausgangs-Stat: Die Simulator-Builds haben wenig Rüstung, Tempo und Glück, ein gezielter Build bekäme mehr heraus.

### Begleiter (Phase 15, Paket 8)
- Daten: `PetData` unter `data/pets` (Kategorie „pets“ der DataRegistry) mit `PetTierStats` je Tier (Schaden, Skalierung, Abklingzeit, Reichweite, Radius, Schadensfaktor, Rückstoß, Preis) und einem `PetBehavior` (Baustein wie Effekte bei Items: `PetShootBehavior`, `PetCollectBehavior`, `PetBlockBehavior`, `PetRollBehavior`, `PetWeaponCopyBehavior`). Gemeinsame Werte in `data/config/pet_config.tres`: höchstens 2, Angebotsanteil 8 %, Rückgabe 25 %, Ruheplätze (−105/55) und (105/55) neben dem Spieler, Folgeverzögerung 5 (pro Frame 1 − e^(−5·Δt) des Abstands), Mindestabstand 60 px, Trefferabstand 36 px, Suchintervall 0,1 s.
- Startwerte (Tier I/II/III/IV, Preise vor Inflation wie bei Waffen ×1/×2/×3,6/×6,5):
  - Leuchtkäfer: 5/8/11/16 (+50 % Fern; vor 8d 4/6/9/13) alle 1,0/0,92/0,85/0,78 s, Reichweite 380, kreist mit 26 px um seinen Platz; 30/60/108/195 Funken.
  - Funkenspatz: zieht Funken im Umkreis von 300/360/430/520 px um sich zum Spieler; 25/50/90/162.
  - Lampenschirm-Schildkröte: blockt alle 3,0/2,6/2,2/1,8 s das nächste Gegnerprojektil im Umkreis von 180/195/210/230 px um den Spieler; 35/70/126/228.
  - Batterie-Igel: rollt auf Gegner bis 320/340/360/380 px um den Spieler, 10/15/22/32 (+60 % Nah; vor 8d 8/12/18/26) alle 0,9/0,83/0,77/0,7 s, Rückstoß 20/25/30/35; 30/60/108/195.
  - Mini-Birne: Kopie der aktuell ersten Waffe mit 25/35/50/70 % Schaden; 40/80/144/260.
- Laufzeit: `PetSlots` (Kind des Spielers) verwaltet die Begleiter; die `Pet`-Knoten stehen wie Spiegelbild und Drohnen im Elternknoten des Spielers, auf der Physik-Ebene „allies“, nicht in der Gruppe der Ziele (kein Gegnerlimit, Waffen zielen nicht darauf), unverwundbar. Sie handeln nur während der Welle und folgen sonst. `Player.rebuild()` fasst sie nicht an; der Rebuild-Test prüft gleiche Knoten, keine doppelten Begleiter und genau eine Waffenkopie der Mini-Birne, auch nach einem Charakterwechsel.
- Mini-Birne: eigene `WeaponSlots` mit einer Kopie (`is_clone`, kein Lebensraub, keine Angriffs-Effekte); baut neu, sobald sich Datentyp oder Tier der ersten Waffe ändern (`weapons_changed`). `Weapon.origin_override` lässt Schaden und Kills für die Mini-Birne zählen; Waffen-Freischaltungen (`kills_<waffe>`) zählen ihre Kills nicht.
- Shop: Angebote ziehen mit 8 % einen Begleiter (vom Item-Anteil, der Waffenanteil bleibt 35 %), Tier wie bei Waffen nach Welle und Glück, bevorzugte Tags des Charakters zählen doppelt. Kauf bei freiem Platz → hinzufügen; Plätze voll und gleicher Begleiter gleichen Tiers vorhanden → automatisch kombinieren; sonst Rückfrage „Wen ersetzt …?“ mit Rückgabe je Begleiter (25 % des aktuellen Preises plus Recycling-Stat) und „Abbrechen“ (auch Esc/B). Inventar „Begleiter (x/2)“ neben den Waffen mit Kombinieren und Recyceln.
- Run-Statistik: Herkunft `pet/<id>`, Art „Begleiter“ (Farbe `#F78FB3`); Sonderzähler `RunStats.pet_events` (eingesammelte Funken, geblockte Projektile) im Tooltip und im Fortsetzen-Stand. Tooltip zeigt Wirkung im Tier, aktuellen Schaden mit allen Stats bzw. die kopierte Waffe, Zähler und Run-Werte.
- Lexikon: eigener Reiter „Begleiter“ zwischen Items und Gegnern (Reiter jetzt 206 px breit), Wirkung je Tier, Preise, Regeln, Spruch.
- Animationen (`Juice`): `flutter` (Leuchtkäfer), `roll` (Igel, dreht sich beim Rollen und richtet sich im Stand auf), `duck` (Schildkröte beim Blocken, mit Ring und Partikeln), `hop` (Funkenspatz beim Einsammeln).
- Simulator: `… -- 3 --pets` (Kauf in Welle 8 als Tier II, danach Tier wie bei Waffen; 150 Runs je Referenzcharakter, Laufzeit etwa 5,5 Minuten). Modell im `CharacterSim`: Leuchtkäfer und Igel als Einzelziel-DPS (Igel 60 % Zeitanteil), Mini-Birne als Anteil der ersten Waffe, Schildkröte senkt Projektiltreffer (Salven-Modell seit 8d, siehe dort), Funkenspatz senkt Treffer um 1,5 % je 100 px Radius (Funken gehen ohne ihn nicht verloren, er spart Laufwege).

Simulator-Ergebnis 28.10. (`-- 3 --pets`, Referenz ohne Begleiter: Siegquote 66 %, Ø Welle 18,8; Wertung = Δ Ø Welle + Δ Siegquote/10), altes Modell vor 8d (Schildkröte durch den Fehler bei der Schützen-Erkennung überschätzt); aktuelle Werte im Abschnitt „Balancing der neuen Inhalte (Paket 8d)“:

| Begleiter | Preis beim Kauf (Tier II) | Δ Siegquote | Δ Ø Welle | Wertung | je 100 Funken | Befund |
|---|---|---|---|---|---|---|
| Lampenschirm-Schildkröte | 70 | +27 | +0,99 | +3,64 | +5,20 | **Ausreißer stark** (+2,0 SD), Modell überschätzt vermutlich (keine Salven) |
| Mini-Birne | 80 | +4 | +0,36 | +0,77 | +0,96 | |
| Funkenspatz | 50 | +4 | +0,22 | +0,65 | +1,31 | hängt an der geschätzten Trefferentlastung |
| Batterie-Igel | 60 | +2 | +0,24 | +0,47 | +0,78 | |
| Leuchtkäfer | 60 | +1 | +0,14 | +0,26 | +0,43 | schwächster |

Schnitt der Begleiter: Wertung +1,16 (Streuung 1,25), je 100 Funken +1,74. Ohne die Schildkröte liegen die vier anderen bei +0,26 bis +0,77, also im Bereich der Tier-III-Sieg-Items (+0,43).

### Türme (Phase 15, Paket 8)
- Daten: `StructureData` hat die neuen Arten FLAME, FROST, HEAL und MINE_LAYER (an die bestehenden TURRET und ROOT angehängt) mit den Gruppen Aura, Flamme, Frost, Heilung und Mine sowie den Rechenfunktionen `cooldown`, `damage`, `burn_tick`, `heal`, `aura`, `mine_damage` und `describe` (Tooltips, Lexikon, Simulator nutzen dieselben). Die Items unter `data/items` tragen einen `TowerItemEffect` (kein Trigger, `Player.rebuild()` bleibt unverändert). Gemeinsame Werte in `data/config/tower_config.tres`: Ring 110–230 px, Mindestabstand 70 px, 24 Platzierungsversuche, Randabstand 60 px, höchstens 12 Türme und 24 Minen, Minen-Prüfintervall 0,1 s, Heilzahl `#7ED957` in Größe 30 über dem Kopf, Aura-Deckkraft 12 %, Flammen sichtbar 0,18 s. `CombatConfig.structure_spawn_radius` ist entfallen.
- Startwerte (Tier, Preis): Flammenturm III/65: alle 0,6 s 2 (+50 % Technik) an bis zu 5 Gegnern (die nächsten zur Mündung) auf dem Strahl, Reichweite 220, Breite 36, Brand 2 (+20 % Technik) × 3 Ticks. Frostturm II/40: alle 0,25 s 30 % langsamer für 0,5 s im Radius 150 (+1 px pro Technik). Heilturm II/40: alle 5 s (vor 8d 4 s) 1 HP (+5 % Technik, abgerundet) im Radius 130 (+0,5 px pro Technik), erste Heilung nach der ersten Abklingzeit. Stolperdraht II/45: alle 6 s (vor 8d 8 s) eine Mine bis 110 px um den Turm, scharf nach 0,6 s, Auslöser 30 px, Explosion 15 (+100 % Technik) im Radius 80.
- Laufzeit: Die Arena hat einen `TowerBuilder` (`scenes/structures/tower_builder.gd`). Zu Wellenbeginn baut er die Lampentürme der Waffen (Tier der Waffe) und danach je Exemplar eines Turm-Items einen Turm (Kaufreihenfolge), bis zur Obergrenze. Platz: zufällig im Ring um den Spieler, auf die Arena (minus Randabstand) begrenzt; findet sich in 24 Versuchen kein Platz mit Mindestabstand, nimmt er den mit dem größten Abstand. Ranken (Gewächshauslampe) laufen weiter über `Events.structure_requested` und ihre eigene Höchstzahl. Auren liegen auf dem Boden (Kind von `Floor`), Minen sind eigene Knoten (`Mine`), die älteste verschwindet bei voller Obergrenze. Strukturschaden ohne Schaden-%: `EffectContext.structure_damage` für die Mine, Brand über den normalen Treffer (`Hits.apply_weapon_hit` ohne Lebensraub, mit Brandschaden-%).
- Freischaltungen: `TowerBuilder.UNLOCK_TOWER_ID = &"lampenturm"`; nur Lampentürme setzen `GameState.max_structures` (Taschenlampe: 3 gleichzeitig) und `RunStats.current_turrets` (Drohnenleuchte: 5 am Run-Ende). Texte unverändert. Entscheidung des Spielers vom 30.10.; abgesichert in `test_towers.gd`.
- Synergien: Werkzeug-Set gibt Technik, Taschenlampe (+20 Technik, ×1,25) und Drohnenleuchte (+30 Technik) profitieren direkt; beide bevorzugen Tag `structure`, der Shop bietet ihnen die Turm-Items häufiger an. Tipps der beiden Charaktere nennen die Turm-Items.
- Run-Statistik: Herkunft `structure/<id>` für Strahl, Brand und Minen (Art „Struktur“). Admin: „Türme neu bauen“ im Reiter Run; Turm-Items über „Item geben“. Fortsetzen: Items stehen im Fortsetzen-Stand, Türme entstehen zur nächsten Welle neu.
- Lexikon: Thema „Technik und Strukturen“ mit Erklärtext (Ring, Obergrenzen, Freischaltung), Tabelle „Türme“ (Quelle, Abklingzeit, Wert, Radius) und Wirkung je Turm.
- Performance (30.10., Fenster 1920×1080 mit `--mute`, Vsync aus, 100 Gegner mit 1000-fachen HP, damit nur die Turmarbeit zählt, Blöcke je 6 s abwechselnd): ohne Türme 541 FPS, 12 Türme gemischt + 24 Minen 320 FPS, 12 Stolperdrähte + 24 Minen 436 FPS. Je Art (12 gleiche): Lampenturm 480, Flammenturm 328, Frostturm 379, Heilturm 452, Stolperdraht 473 FPS. Vor der Grenze von 5 Treffern pro Strahl lagen 12 Flammentürme bei 69 FPS (jeder Treffer erzeugt Partikel, Hit-Flash, Ton und Schadenszahl); daher `beam_max_targets`.
- Simulator: `… -- 3 --towers` (120 Runs je Variante, Laufzeit 320 s). Modell im `CharacterSim`: Flamme mit Zielen nach Gegnerdichte (seit 8d, siehe dort) plus Brandquelle, Frost senkt Treffer über den Anteil der Gegner in der Aura (12 % bei Radius 150, wächst mit der Fläche), Heilung mit 35 % Zeit im Radius, Minen treffen zu 80 % mit dem Wert der ExplosionAction (ohne Schaden-%). Turm-Items zählen bis zur Obergrenze nach den Lampentürmen.

Simulator-Ergebnis 30.10. (`-- 3 --towers`; 1 Exemplar in Welle 8, 3 Exemplare in Welle 5/8/11; Wertung = Δ Ø Welle + Δ Siegquote/10; Turmanteil ohne den Brand des Flammenturms), altes Modell vor 8d; aktuelle Werte im Abschnitt „Balancing der neuen Inhalte (Paket 8d)“:

| Charakter (ohne Türme) | Turm | 1 Exemplar: Δ Sieg / Δ Welle / je 100 Funken | 3 Exemplare: Δ Sieg / Δ Welle / je 100 Funken | Turmanteil (3) |
|---|---|---|---|---|
| Taschenlampe (26 %, 17,8) | Flammenturm | +13 / +1,89 / +4,96 | +19 / +2,23 / +2,12 | 21 % |
| | Frostturm | +5 / +0,27 / +1,94 | +13 / +0,73 / +1,72 | – |
| | Heilturm | +15 / +0,98 / **+6,19** (Ausreißer stark, +1,8 SD) | +32 / +1,90 / +4,22 | – |
| | Stolperdraht | +3 / +0,34 / +1,50 | +8 / +0,83 / +1,23 | 7 % |
| Drohnenleuchte (54 %, 19,9) | Flammenturm | +4 / +0,04 / +0,71 | +7 / +0,07 / +0,38 | 15 % |
| | Frostturm | +5 / +0,14 / +1,60 | +11 / +0,37 / +1,21 | – |
| | Heilturm | +11 / +0,43 / **+3,79** (Ausreißer stark, +2,1 SD) | +22 / +0,77 / +2,45 | – |
| | Stolperdraht | +1 / +0,01 / +0,20 | +3 / +0,03 / +0,27 | 4 % |
| Standardbirne (50 %, 15,6) | Flammenturm | +1 / +0,31 / +0,60 | +11 / +2,24 / **+1,71** (Ausreißer stark, +2,0 SD) | 3 % |
| | Frostturm | +0 / +0,00 / +0,00 | +1 / +0,09 / +0,15 | – |
| | Heilturm | +1 / +0,11 / +0,48 | +6 / +0,93 / +1,26 | – |
| | Stolperdraht | +0 / +0,01 / +0,02 | +2 / +0,55 / +0,53 | 2 % |

Schnitt aller Charaktere je 100 Funken: +1,64 (Streuung 0,92); Heilturm +3,07 (Ausreißer stark, +1,6 SD). Befund: Türme lohnen sich klar für Technik-Builds (Taschenlampe Schnitt +2,99, Drohnenleuchte +1,33, Standardbirne +0,59). Der Heilturm ist in allen Varianten der beste Kauf je Funke, der Stolperdraht der schwächste. Der Simulator lief vor der Grenze von 5 Treffern pro Strahl; das Modell rechnet ohnehin mit 2 Zielen, die Werte gelten unverändert.

### Balancing der neuen Inhalte (Phase 15, Paket 8d)
Simulator-Änderungen (`scripts/systems/character_sim.gd`, `tools/balance_sim.gd`):
- Tempo: Der Zuwachs pro Welle ist jetzt ein FLAT-Run-Modifikator je Stat (Summe), Waffen werden nur bei geänderter Anzahl oder Tier neu gebaut. Vorher leerte jeder einzelne Modifikator den Stat-Cache, der Run wurde quadratisch langsam. 13 statt 82 ms pro Run; voller `--items`-Lauf 568 s statt über 40 Minuten.
- Gezielte Builds (`FOCUS_BUILDS` im Simulator, Option `"focus"`): zusätzlicher Zuwachs pro Welle auf den Ausgangs-Stat, alle übrigen Zuwächse −30 % (`FOCUS_TRADE`, der Build kauft den Fokus-Stat statt anderer). Vergleich gegen denselben Build ohne Item; die Item-Wertung ist die bessere aus Standard- und gezieltem Build. Panzerglas: Rüstung +0,7, Schwungrad: Tempo +2 (Glühfaden-Boxer, Blitzlicht mit Funkenfaust), Glücksfassung: Glück +3, Hochspannungsspeicher: Max HP +2, Gleichrichter: Angriffstempo +3 (Lavalampe, Zündkerze, Kronleuchter), Leuchtturm: Nahkampf ohne Fokus.
- Reichweite: Fernwaffen −30 % Treffer pro +100 % Reichweite (`RANGED_RANGE_HIT_RELIEF`, Anteil je Waffe), Nahkampf +50 % Schaden pro +100 % (`MELEE_RANGE_DPS_FACTOR`), beides höchstens ±30 % (`RANGE_EFFECT_MAX`), auch negativ (Spiegelscherbe, Prismenlinse).
- Schildkröte: Schützen werden am Verhalten erkannt (Projektilgeschwindigkeit). Vorher fiel `projectile_damage_for_wave` auf den Kontaktschaden zurück, jeder Gegner zählte als Schütze; daher kam der +27-%-Ausreißer. Salven-Modell: verhindert werden Projektiltreffer × min(1, 2 / (P × Abklingzeit)), P = Projektile pro Sekunde nahe am Spieler aus den Feuerintervallen der Schützen, Bosse 2,5/s (`PET_BLOCK_AIM_BIAS`, `BOSS_NEAR_PROJECTILES_PER_SECOND`).
- Flammenstrahl: Ziele = 1 + lebende Gegner × Strahlfläche / Kampffläche (Radius 350) × Ballung 2, höchstens `beam_max_targets` (meist etwa 3, bei Horden mehr).
- Neu: `--combos` (Kombinationen, Synergie = Kombi − Summe der Teile) und `--set res://….tres:feld.0.wert=x` (Datenwerte nur für diesen Lauf).
- Grenze: Ab DPS-Verhältnis ~2 sinkt der Trefferdruck nicht weiter (`PRESSURE_MIN`); reiner Zusatzschaden bringt in starken Builds kaum etwas, Schaden-Items und -Begleiter werden eher unterschätzt.

Geändert nach OK des Spielers (rein nach Simulator, ohne Spielgefühl): Schwungrad pro 3 → 6 % Tempo, Kondensator 15 → 13 Kills, Glücksfassung pro 10 → 6 Glück, Sparlampe pro 20 → 10 Funken und Preise +10 → +5 %, Hochspannungsspeicher HP-Regen −2 → −1; Heilturm 4 → 5 s, Stolperdraht 8 → 6 s; Leuchtkäfer 4/6/9/13 → 5/8/11/16, Batterie-Igel 8/12/18/26 → 10/15/22/32 (Tier-Faustregel). Schildkröte unverändert, keine Sonderregel für überlappende Heiltürme.

Ergebnis 31.10. mit den neuen Werten (Spannung 3; Wertung = Δ Ø Welle + Δ Siegquote/10; Einzigartige: bessere Wertung aus Standard und gezieltem Build):

| Inhalt | Δ Siegquote | Wertung | je 100 Funken | Bemerkung |
|---|---|---|---|---|
| Schwungrad (Tempo, Nahkampf) | +19 | +3,22 | +3,07 | stärkstes Einzigartiges (+2,8 SD), vorher +29 / +4,82; im Standard-Build fast wirkungslos |
| Reservebatterie | +11 | +1,38 | +1,19 | |
| Hochspannungsspeicher (Max HP) | +6 | +0,99 | +0,86 | vorher −0,41 |
| Panzerglas (Rüstung) | +6 | +0,98 | +0,89 | |
| Gleichrichter (Angriffstempo, Strom) | +6 | +0,84 | +0,80 | |
| Glücksfassung (Glück) | +4 | +0,80 | +0,84 | vorher +0,37 |
| Kondensator | +4 | +0,75 | +0,63 | vorher +0,41 |
| Thermosicherung | +4 | +0,63 | +0,66 | |
| Leuchtturm (Nahkampf) | +4 | +0,47 | +0,52 | |
| Sparlampe | +1 | +0,16 | +0,19 | vorher −0,22; das Modell rechnet fest 60 Funken im Besitz |
| Schildkröte (Tier II, 70) | +9 | +1,12 | +1,60 | bester Begleiter (+1,8 SD) |
| Funkenspatz (50) | +5 | +0,61 | +1,21 | |
| Mini-Birne (80) | +3 | +0,56 | +0,70 | |
| Batterie-Igel (60) | +1 | +0,27 | +0,44 | Schaden-Buff im Modell kaum sichtbar (Sättigung) |
| Leuchtkäfer (60) | +1 | +0,23 | +0,39 | dito |

Schnitt der Einzigartigen +1,03 (ohne Schwungrad +0,78), Ziel ≥ 0,43 erreicht; Sieg-Items im neuen Modell +0,24, alle Tier-III-Items +0,29. Begleiter Schnitt +0,56. Kein einzelner Kauf hebt die Siegquote um mehr als +20 Punkte (höchste: Schwungrad gezielt +19, Flammenturm bei der Taschenlampe +14, Heilturm bei der Taschenlampe +13, Reservebatterie +11).

Türme, 1 Exemplar (Δ Siegquote / je 100 Funken; Taschenlampe 26 %, Drohnenleuchte 54 %, Standardbirne 50 % ohne Türme):

| Turm | Taschenlampe | Drohnenleuchte | Standardbirne | 3 Exemplare, Taschenlampe |
|---|---|---|---|---|
| Flammenturm | +14 / +5,38 | +5 / +0,85 | +3 / +1,44 | +19 / +2,13 |
| Heilturm | +13 / +5,35 (vorher +15 / +6,19) | +8 / +2,88 (vorher +11 / +3,79) | +0 / +0,21 | +25 / +3,46 (vorher +32) |
| Frostturm | +5 / +1,94 | +5 / +1,60 | +0 / 0 | +13 / +1,72 |
| Stolperdraht | +4 / +1,91 (vorher +3 / +1,50) | +1 / +0,20 | +0 / +0,02 | +10 / +1,49 |

Kombinationen (`--combos`, 150 Runs je Charakter):

| Kombination | ohne | Δ Siegquote | Wertung | Preis | Synergie |
|---|---|---|---|---|---|
| Panzerglas + 3 Hochspannungsschilde (Rüstungs-Build) | 63 % | +24 (A +6, B +21) | +3,99 | 335 | −0,40 (keine) |
| Taschenlampe, je 1 Turm | 30 % | +22 | +4,54 | 190 | – |
| Taschenlampe, je 3 Türme (Obergrenze) | 30 % | +34 | +5,97 | 570 | – |
| Taschenlampe, 3 / 5 / 8 Heiltürme | 30 % | +22 / +35 / +45 | +3,87 / +5,61 / +7,13 | 120 / 200 / 320 | – |
| Lichterkette + 1 / 3 Spiegelscherben | 54 % | +9 / +24 | +1,93 / +4,93 | 70 / 210 | – |
| Lichterkette + Kondensator | 54 % | +13 (Standard-Builds +4) | +3,10 | 120 | deutlich positiv |
| Schildkröte + Reservebatterie | 67 % | +16 (A +9, B +11) | +2,01 | 185 | −0,48 (keine) |
| Vampirbirne + 1 / 3 Heiltürme | 39 % | +1 / +2 | +0,07 / +0,43 | 40 / 120 | wirkt kaum |

Charakter-Tabelle mit dem Reichweiten-Modell (200 Runs): Spannung 0 Schnitt 85 % wie vorher (alte 12: 84 %, neue 10: 87 %), Spannung 3 Schnitt 58 % (vorher 57 %; alte 12: 56 %, neue 10: 60 %). Mehr als 5 Punkte verschieben sich nur auf Spannung 3: Neonröhre 50 → 67 % (+100 Reichweite) und LED-Schütze 60 → 68 % (+50 Reichweite). Nicht geändert (Entscheidung des Spielers), offener Punkt oben.

### Startwaffen je Charakter (Phase 15, Paket 9)

- **Listen:** wie in PHASE_15 (Paket 9) mit den Tauschen unten, Reihenfolge = Kartenreihenfolge, abgesichert durch `tests/unit/test_start_weapons.gd`. Alle bestehen `CharacterData.can_use_weapon` (LED-Schütze nur Fernkampf, Kerze ohne Elementar, Zündkerze ohne Medizinisch). Die früheren „beliebig“-Charaktere (Discokugel, Lichterkette, Halogenstrahler, Blitzlicht, Smartbulb, Spiegelkugel) haben jetzt eigene Listen; GDD Abschnitt 10 ist angepasst.
- **Hinweise:** `CharacterData.start_weapon_hints` (Waffen-ID → Schlüssel `HINT_<CHARAKTER>_<WAFFE>`), 62 Texte auf Deutsch und Englisch, von Hand. Schwächere Kombinationen sagen, was fehlt (Boxer mit Lampenhammer „Kein Unbewaffnet-Bonus“, Taschenlampe mit Lötkolben „Kein Strom-Bonus“, Neonröhre mit Strom-Waffen „Strom startet bei 0“), Charaktere ohne passende Regel „Keine Charakter-Synergie“.
- **Auswahl:** Karten 300×620 (feste Größe für 2–4 Karten), Beschreibung mit Werten und Klassen, darunter ein Fuß „Synergie“ mit fester Höhe (7 Zeilen, Schrift wird bei Bedarf kleiner). Tooltip aus Paket 4 an der Karte, ausgelöst über den Fokus des „Wählen“-Buttons; Maus über der Karte setzt den Fokus, dadurch verhalten sich Maus und Gamepad gleich. Die Werte im Tooltip kommen von je einem unsichtbaren Vorschau-Spieler pro Waffe (`Player.preview`: nicht in der Spielergruppe, ändert keine Run-Werte), ohne die Zeile „In diesem Run“. Geprüft mit Screenshots bei 1280×720 (2, 3 und 4 Karten).
- **Freischaltungen:** Waffen haben keine; alle Startwaffen sind wählbar, keine Silhouetten.
- **Speichern:** `progress.start_weapons` (`SaveManager.get_start_weapon`/`set_start_weapon`), geschrieben beim Run-Start, auch in späteren Admin-Runs (Einstellung, keine Leistung). Ungültige oder entfernte Waffe → erste der Liste (`CharacterData.find_starting_weapon`). Keine neue Spielstand-Version nötig, die Migration ergänzt das Feld.
- **„Nochmal“:** `GameState.setup_character`/`setup_weapon` merken den Run-Start, `restore_run_setup()` vor dem Neuladen. Vorher hätte ein Admin-Charakterwechsel den neuen Charakter mit in den nächsten Run genommen.

Simulator `--start-weapons` (150 Runs je Waffe und Stufe, Seed 4242, Vergleich mit der besten Startwaffe des Charakters; Siegquoten sind Vergleichswerte).

Erste Prüfung mit den Listen aus PHASE_15: 21 Fallen bei 18 Charakteren, die meisten nur auf Spannung 3, die schlimmsten Neonröhre mit Laserpointer (1 %/0 % statt 87 %/68 %), Smartbulb mit Funkensieb (6 %/0 %), Boxer mit Ast (41 %/7 %), Discokugel mit Funkensieb (30 %/0 %) und Standardbirne mit Ast (74 %/15 %). Kandidaten für einen Austausch (nur für den Lauf gesetzt):


| Charakter | Kandidat | S0 Sieg | S3 Sieg |
|---|---|---|---|
| Standardbirne | Batterie-Schleuder | 78 % | 46 % |
| Standardbirne | Kabelpeitsche | 84 % | 57 % |
| Standardbirne | Prisma | 91 % | 85 % |
| Glühfaden-Boxer | Kabelpeitsche | 75 % | 41 % |
| Glühfaden-Boxer | Glasscherbe | 79 % | 34 % |
| Glühfaden-Boxer | Dornenranke | 66 % | 22 % |
| Neonröhre | Kristallstab | 89 % | 78 % |
| Neonröhre | Taschenlampenstrahl | 89 % | 81 % |
| Lavalampe | Seelenlaterne | 87 % | 71 % |
| Lavalampe | Taschenlampenstrahl | 89 % | 83 % |
| Lavalampe | Feuerzeugwerfer | 97 % | 95 % |
| Lavalampe | Voodoo-Nadel | 89 % | 84 % |
| Discokugel | Laserpointer | 69 % | 53 % |
| Discokugel | Batterie-Schleuder | 52 % | 30 % |
| Discokugel | Leuchtrakete | 66 % | 49 % |
| Lichterkette | Funkenfaust | 80 % | 35 % |
| Lichterkette | Prisma | 95 % | 83 % |
| Lichterkette | Laserpointer | 94 % | 76 % |
| Blitzlicht | Dornenranke | 83 % | 60 % |
| Blitzlicht | Lampenhammer | 87 % | 75 % |
| Kerze | Dornenranke | 93 % | 73 % |
| Zündkerze | Blitzwerfer | 91 % | 86 % |
| Zündkerze | Seelenlaterne | 85 % | 69 % |
| Zündkerze | Taschenlampenstrahl | 87 % | 76 % |
| Kronleuchter | Seelenlaterne | 83 % | 66 % |
| Kronleuchter | Feuerzeugwerfer | 96 % | 95 % |
| Schwarzlicht | Seelenlaterne | 84 % | 64 % |
| Schwarzlicht | Blitzwerfer | 91 % | 86 % |
| Schwarzlicht | Kristallstab | 85 % | 66 % |
| Gewächshauslampe | Batterie-Schleuder | 88 % | 59 % |
| Gewächshauslampe | Blitzwerfer | 94 % | 93 % |
| Gewächshauslampe | Kabelpeitsche | 85 % | 65 % |
| Smartbulb | Prisma | 94 % | 90 % |
| Smartbulb | Batterie-Schleuder | 83 % | 53 % |
| Smartbulb | Leuchtrakete | 94 % | 89 % |
| Drohnenleuchte | Laserpointer | 95 % | 81 % |
| Vampirbirne | Dornenranke | 85 % | 37 % |
| Vampirbirne | Lampenhammer | 79 % | 51 % |
| Vampirbirne | Prisma | 99 % | 99 % |
| Spiegelkugel | Laserpointer | 88 % | 79 % |
| Spiegelkugel | Batterie-Schleuder | 75 % | 50 % |
| Spiegelkugel | Leuchtrakete | 87 % | 76 % |

Nach Entscheidung des Spielers getauscht (alt -> neu; Hinweistexte, GDD Abschnitt 10 und Tests angepasst):
- Standardbirne: Ast -> Kabelpeitsche
- Glühfaden-Boxer: Ast gestrichen (Funkenfaust, Lampenhammer)
- Neonröhre: Kabelpeitsche -> Taschenlampenstrahl, Laserpointer -> Kristallstab
- Lavalampe: Lötkolben -> Taschenlampenstrahl, Glühwürmchen-Stab -> Voodoo-Nadel
- Discokugel: Funkensieb -> Laserpointer
- Lichterkette: Ast -> Laserpointer
- Blitzlicht: Kabelpeitsche -> Lampenhammer
- Kerze: Dornenranke als dritte Option (Ast, Batterie-Schleuder, Dornenranke)
- Zündkerze: Lötkolben -> Blitzwerfer
- Schwarzlicht: Glühwürmchen-Stab -> Blitzwerfer
- Gewächshauslampe: Ast -> Kabelpeitsche
- Smartbulb: Funkensieb -> Leuchtrakete
- Spiegelkugel: Glasscherbe -> Laserpointer
- Unverändert: Kronleuchter (Kristallstab ist die GDD-Startwaffe), Drohnenleuchte (Türme sind der Kern), Vampirbirne (eher ein Balancing-Punkt des Charakters, siehe Offene Punkte).

Kettensprünge des Blitzwerfers laufen über `Hits.apply_weapon_hit`; Brandchance der Zündkerze und Fluch des Schwarzlichts wirken also auch auf die übersprungenen Gegner (so in den Hinweisen).

Neue Tabelle nach dem Tausch:

| Charakter | Startwaffe | S0 Sieg | S0 Ø Welle | S0 Abstand | S3 Sieg | S3 Ø Welle | S3 Abstand | Falle |
|---|---|---|---|---|---|---|---|---|
| Standardbirne | Funkenpistole | 91 % | 20.9 | – | 79 % | 20.3 | – | |
| Standardbirne | Glasscherbe | 88 % | 20.8 | -3 | 59 % | 17.0 | -21 | **ja** |
| Standardbirne | Kabelpeitsche | 84 % | 20.8 | -7 | 57 % | 18.7 | -23 | **ja** |
| Standardbirne | Funkenfaust | 85 % | 20.8 | -5 | 47 % | 15.9 | -32 | **ja** |
| Glühfaden-Boxer | Funkenfaust | 93 % | 20.9 | – | 84 % | 20.2 | – | |
| Glühfaden-Boxer | Lampenhammer | 87 % | 20.9 | -6 | 73 % | 20.4 | -11 | |
| Neonröhre | Glasscherbe | 87 % | 20.7 | -2 | 68 % | 19.0 | -13 | |
| Neonröhre | Taschenlampenstrahl | 89 % | 20.9 | – | 81 % | 20.7 | – | |
| Neonröhre | Kristallstab | 89 % | 20.9 | – | 78 % | 20.1 | -3 | |
| LED-Schütze | Funkenpistole | 85 % | 20.8 | -5 | 68 % | 20.1 | -12 | |
| LED-Schütze | Laserpointer | 89 % | 20.9 | – | 80 % | 20.0 | – | |
| LED-Schütze | Batterie-Schleuder | 87 % | 20.9 | -3 | 70 % | 20.0 | -10 | |
| LED-Schütze | Prisma | 87 % | 20.8 | -3 | 77 % | 20.6 | -3 | |
| Lavalampe | Taschenlampenstrahl | 89 % | 20.9 | -5 | 83 % | 20.6 | -5 | |
| Lavalampe | Blitzwerfer | 93 % | 20.9 | – | 88 % | 20.8 | – | |
| Lavalampe | Voodoo-Nadel | 89 % | 20.9 | -4 | 84 % | 20.6 | -4 | |
| Lavalampe | Kristallstab | 88 % | 20.8 | -5 | 79 % | 20.2 | -9 | |
| Taschenlampe | Schraubenzieher | 66 % | 20.4 | -4 | 30 % | 17.8 | -15 | |
| Taschenlampe | Lötkolben | 70 % | 20.6 | – | 45 % | 18.0 | – | |
| Discokugel | Funkenpistole | 66 % | 20.6 | -3 | 48 % | 20.0 | -5 | |
| Discokugel | Prisma | 67 % | 20.6 | -1 | 51 % | 20.3 | -1 | |
| Discokugel | Laserpointer | 69 % | 20.7 | – | 53 % | 19.5 | – | |
| Lichterkette | Funkenpistole | 91 % | 20.9 | -4 | 79 % | 20.1 | – | |
| Lichterkette | Glasscherbe | 95 % | 20.9 | – | 76 % | 19.1 | -3 | |
| Lichterkette | Laserpointer | 94 % | 20.9 | -1 | 76 % | 19.5 | -3 | |
| Halogenstrahler | Lampenhammer | 85 % | 20.7 | -3 | 67 % | 20.3 | -9 | |
| Halogenstrahler | Leuchtrakete | 87 % | 20.8 | – | 72 % | 20.6 | -4 | |
| Halogenstrahler | Taschenlampenstrahl | 87 % | 20.8 | – | 76 % | 20.6 | – | |
| Nachtlicht | Heilstrahl | 95 % | 20.8 | – | 50 % | 16.9 | -6 | |
| Nachtlicht | Dornenranke | 89 % | 20.8 | -7 | 56 % | 18.1 | – | |
| Blitzlicht | Funkenfaust | 88 % | 20.7 | – | 77 % | 20.1 | – | |
| Blitzlicht | Glasscherbe | 87 % | 20.8 | -1 | 72 % | 19.6 | -5 | |
| Blitzlicht | Lampenhammer | 87 % | 20.7 | -1 | 75 % | 20.4 | -1 | |
| Kerze | Ast | 87 % | 20.8 | -5 | 50 % | 17.2 | -24 | **ja** |
| Kerze | Batterie-Schleuder | 93 % | 20.9 | – | 74 % | 19.7 | – | |
| Kerze | Dornenranke | 93 % | 20.9 | – | 73 % | 19.4 | -1 | |
| Irrlicht | Seelenlaterne | 77 % | 20.7 | – | 50 % | 18.5 | – | |
| Irrlicht | Glühwürmchen-Stab | 71 % | 20.6 | -6 | 39 % | 17.6 | -11 | |
| Zündkerze | Feuerzeugwerfer | 94 % | 20.9 | – | 94 % | 20.9 | – | |
| Zündkerze | Blitzwerfer | 91 % | 20.9 | -3 | 86 % | 20.7 | -8 | |
| Kronleuchter | Kristallstab | 85 % | 20.8 | -5 | 68 % | 20.0 | -18 | **ja** |
| Kronleuchter | Blitzwerfer | 91 % | 20.9 | – | 86 % | 20.7 | – | |
| Kronleuchter | Taschenlampenstrahl | 86 % | 20.8 | -5 | 75 % | 20.6 | -11 | |
| Schwarzlicht | Voodoo-Nadel | 87 % | 20.8 | -4 | 79 % | 20.7 | -7 | |
| Schwarzlicht | Blitzwerfer | 91 % | 20.9 | – | 86 % | 20.7 | – | |
| Gewächshauslampe | Dornenranke | 89 % | 20.8 | -6 | 61 % | 18.5 | -3 | |
| Gewächshauslampe | Kabelpeitsche | 85 % | 20.8 | -10 | 65 % | 19.4 | – | |
| Gewächshauslampe | Heilstrahl | 95 % | 20.8 | – | 50 % | 17.0 | -15 | |
| Smartbulb | Funkenpistole | 93 % | 20.9 | -1 | 85 % | 20.2 | -4 | |
| Smartbulb | Leuchtrakete | 94 % | 20.9 | – | 89 % | 20.8 | – | |
| Smartbulb | Laserpointer | 93 % | 20.8 | -1 | 79 % | 19.3 | -9 | |
| Drohnenleuchte | Schraubenzieher | 79 % | 20.6 | -13 | 54 % | 19.7 | -24 | **ja** |
| Drohnenleuchte | Funkenpistole | 92 % | 20.9 | – | 78 % | 20.7 | – | |
| Stroboskop | Laserpointer | 86 % | 20.8 | – | 63 % | 18.0 | -12 | |
| Stroboskop | Prisma | 85 % | 20.8 | -1 | 69 % | 20.3 | -5 | |
| Stroboskop | Taschenlampenstrahl | 86 % | 20.8 | – | 75 % | 20.6 | – | |
| Vampirbirne | Glasscherbe | 93 % | 20.5 | -1 | 39 % | 10.7 | -32 | **ja** |
| Vampirbirne | Kabelpeitsche | 93 % | 20.9 | – | 71 % | 18.4 | – | |
| Vampirbirne | Funkenfaust | 91 % | 20.8 | -2 | 33 % | 10.4 | -37 | **ja** |
| Spiegelkugel | Prisma | 87 % | 20.8 | -1 | 78 % | 20.7 | -1 | |
| Spiegelkugel | Funkenpistole | 85 % | 20.8 | -3 | 71 % | 20.4 | -8 | |
| Spiegelkugel | Laserpointer | 88 % | 20.8 | – | 79 % | 20.2 | – | |

Fallen (mehr als 15 Punkte unter der besten Startwaffe):
- Standardbirne – Glasscherbe: S3 (59 % statt 79 % mit Funkenpistole)
- Standardbirne – Kabelpeitsche: S3 (57 % statt 79 % mit Funkenpistole)
- Standardbirne – Funkenfaust: S3 (47 % statt 79 % mit Funkenpistole)
- Kerze – Ast: S3 (50 % statt 74 % mit Batterie-Schleuder)
- Kronleuchter – Kristallstab: S3 (68 % statt 86 % mit Blitzwerfer)
- Drohnenleuchte – Schraubenzieher: S3 (54 % statt 78 % mit Funkenpistole)
- Vampirbirne – Glasscherbe: S3 (39 % statt 71 % mit Kabelpeitsche)
- Vampirbirne – Funkenfaust: S3 (33 % statt 71 % mit Kabelpeitsche)

Kerze-Freischaltung („Run nur mit Primitiv-Waffen gewinnen“) nach dem Tausch: Von Beginn an spielbar sind Standardbirne, Glühfaden-Boxer, Neonröhre, LED-Schütze und Lavalampe. Eine Primitiv-Startwaffe hat nur noch der LED-Schütze (Batterie-Schleuder); vorher auch Standardbirne und Boxer (Ast). Weil `RunStats.primitive_only` schon mit der Startwaffe auf falsch fällt, führt der Weg nur über diesen Start. Der Simulator rüstet beim LED-Schützen mit Batterie-Schleuder nur Primitiv-Waffen nach (für ihn gibt es keine weitere, Ast und Dornenranke sind Nahkampf), seine Zahl ist also der Primitiv-Run: 87 % auf Spannung 0, 70 % auf Spannung 3. Die alten Wege lagen im selben Modell niedriger (Standardbirne mit Ast 74 %, Boxer mit Ast 41 % auf Spannung 0). Einschränkung: Im echten Spiel muss der Shop genug Batterie-Schleudern anbieten, der Simulator nimmt Kopien als verfügbar an. Ergebnis: gut erreichbar, aber nur noch über einen Weg; die Bedingung der Kerze nennt ihn nicht.

### Gesamtstatistiken und Achievements (Phase 15, Paket 9)
- **Kein zweites System:** `AchievementData` (`data/achievements`, 45 Stück) erweitert `ChallengeData` um Name, Beschreibung, Icon, Kategorie, Schwierigkeit und Reihenfolge. `Unlocks.check` prüft Challenges und Achievements gemeinsam (`all_checks()`); Bestwerte, Fortschritt, Admin-Sperre und Popup (`Events.challenge_completed`) laufen genauso. `SaveManager.complete_challenge` merkt sich jetzt das Datum (`progress.completed_dates`).
- **Neue Bedingungen** (am Ende des Enums, alte Nummern unverändert): `TOTAL_STAT` (beliebiger Statistik-Schlüssel), `RUN_VALUE` (beliebiges Zahlenfeld von `RunStats`), `WIN_ON_DIFFICULTY`, `WON_DIFFICULTIES`, `WON_CHARACTERS`, `UNLOCKED_CHARACTERS`, `COLLECTION` (Anzahl oder bestimmter Eintrag), `WIN_NO_REROLL`, `WIN_MAX_WEAPONS`, `BOSS_KILL_TIME`, `ENDLESS_WAVE` (Gesamtwelle, Text zeigt „Welle 25 (Endlos 5)“). Meta-Bedingungen (`is_meta()`) lesen den Spielstand und sind auch außerhalb eines Runs prüfbar.
- **Beschreibungen** nutzen Platzhalter `{value}` (mit Tausenderpunkt), `{endless}` und `{cycle_wave}` (Welle des n-ten Endlos-Boss-Zyklus aus `EndlessRules.config`), damit keine Zahl doppelt gepflegt wird. Ziele von 1 zeigen keinen Zahlenfortschritt.
- **Neue Zähler in `RunStats`** (beim Fortsetzen gespeichert): höchste Waffenzahl, Waffen gleicher Klasse, gekaufte und kombinierte Tier-IV-Waffen, Einzigartige gleichzeitig, Begleiter-Tier, Türme gleichzeitig, beste Welle ohne Schaden, größter Treffer, Schattengeister gleichzeitig, Kills durch Schattengeister (`ally_kills`), gleichzeitig Eingefrorene/Festgehaltene (einmal je Bild gezählt), verflucht gestorben, Elite- und Bosskills, schnellster Bosskill, Kills je Gegnertyp, Käufe je ID, Spielzeit (inkl. Shop, ohne Pausemenü), Sammlungen (Einzigartige, Begleiter, Bosse, Boss-Phasen).
- **Gesamtstatistik:** Alles läuft über `GameState.run_totals()` und `reported_totals`, zählt also im Endlos-Modus nicht doppelt und nie in Admin-Runs. Neue Schlüssel: `play_time`, `elite_kills`, `boss_kills`, `cursed_kills`, `tower_kills` (nur `TowerConfig.tower_kill_ids`, also ohne Drohnen und Ranken), `enemy_kills_<id>`, `source_kills_<herkunft>`, `buys_<id>`, `char_runs_<charakter>`, `char_kills_<charakter>/<waffe>`. Sammlungen und Bestzeiten (schnellster Sieg je Spannung, schnellster Bosskill) gehen am Run-Ende in `progress.collections` bzw. `progress.records`. Der Shop prüft nach Kauf und Kombinieren sofort, damit Achievements nicht erst in der nächsten Welle kommen.
- **Statistik-Bildschirm** (`scenes/ui/stats_screen.tscn`, Werte aus `MetaStats`): Allgemein (Runs, Siege mit Quote, Spielzeit, Kills, Elites, Bosse, Funken, Kristalle, Brand-Kills, Lieblingscharakter = meiste Runs, Lieblingswaffe = meiste Kills, höchste Endlos-Welle, Achievements) mit Bestzeiten; Charaktere (Runs, Siege je Spannung als 0–5 grün/grau, Endlos-Bestwert, Lieblingswaffe je Charakter); Waffen/Items (Kills, Käufe; Items und Begleiter nur mit Kills oder Käufen); Gegner (alle Typen mit Art und Kills); Run-Historie (Liste der letzten 20, Auswahl zeigt Details und stärkste Quellen); Achievements (`AchievementList`: Filter mit Zähler je Kategorie, Fortschrittsbalken, Datum). Waffen-Kills alter Stände kommen aus `kills_<waffe>`.
- **Lexikon:** Reiter „Achievements“ (Tab 8, Reiterbreite 186 px), nie verborgen; offene gedämpft und grau, erreichte in Bronze/Silber/Gold; Filter „Kategorie“ mit Zählern. Achievements haben keinen Spruch (Test ausgenommen).
- **Popups:** `UnlockToast` stapelt bis zu 4 untereinander (versetzt hereinfahrend), weitere warten; Achievements mit Titel „Achievement erreicht!“ und Rahmen in der Schwierigkeitsfarbe. Läuft auch im Hauptmenü. Am Run-Ende stehen sie als „Achievement erreicht: …“ unter den Freischaltungen.
- **Rückwirkende Gutschrift:** einmalig beim ersten Hauptmenü-Start (`Unlocks.backfill_achievements`, Merker `progress.achievements_backfilled`, kein neuer Speicherstand-Version nötig, weil die Migration fehlende Felder ergänzt). Gutgeschrieben wird, was sich ableiten lässt: Gesamtwerte (Runs, Kills, Funken, Kristalle, Brand-Kills, Siege), Siege je Spannung und Charakter, Freischaltungen, Endlos-Bestwert; aus der Run-Historie die Bestwerte „Kills in einem Run“ und „Boss-Zyklen“, Bestzeiten, Runs und Waffen-Kills je Charakter (nur so weit die Historie reicht). Nicht ableitbar und deshalb bei 0: Kills je Gegnertyp, Elites, welcher Boss besiegt wurde, Sammlungen, Spielzeit. Mit dem echten Spielstand (Kopie, Screenshots) ergibt das 3 Achievements: Erster Funke, Schattenjäger, Hell erleuchtet; Endlos-Bestwert ist dort leer, #36/#38 also nicht.
- **Erreichbarkeit** (Test `test_achievements.gd` prüft die Datenseite): Gesamtwerte werden gezählt, `RUN_VALUE`-Felder existieren, Sammlungsziele = Datenmenge (10 Einzigartige, 5 Begleiter, 5 Boss-Phasen, Bosse existieren), 22 Charaktere, 6 Spannungen, 12 Türme = Obergrenze, Begleiter-Tier IV, 6 Waffen einer Klasse ≤ Waffenplätze, Einzigartige ≤ Zahl der Shops ab Welle 5, Geister ≤ Irrlicht-Maximum, Elitewellen vorhanden, alle Turm-Items zählen für Minenleger. Zusätzlich geprüft:
  - Minimalist (2 Waffen): Simulator mit 2 Waffenplätzen, Spannung 0, 60 Runs: Standardbirne 3 %, Glühfaden-Boxer 8 %, LED-Schütze 23 % Siegquote. Schwer, aber möglich.
  - Kurzer Prozess (Boss ≤ 30 s): Simulator-Trace LED-Schütze Spannung 0: 29.000 HP bei 1.076 DPS Einzelziel = 27 s.
  - Goldrausch (3 Einzigartige): 4 % je Angebotsplatz ab Welle 5 (mit Glück bis 8 %), höchstens 1 je Shop; ohne Rerolls in 15 Shops rund 40 % Chance auf mindestens 3 Angebote, mit Rerolls mehr.
  - Volltreffer (1.000): Lampenhammer Tier IV 96 + 200 % Nah; mit 60 Nah, +100 % Schaden und Krit x2 rund 860, ab etwa 77 Nah über 1.000.
  - Eiszeit (30 gleichzeitig): Stroboskop-Blitz friert alle sichtbaren Gegner ein.
  - Geisterheer („Schattengeister besiegen N Gegner in einem Run“, Zähler `RunStats.ally_kills`, Herkunft `ally`): Der Simulator kennt keine Kills je Quelle; geschätzt als Kills des Runs × Schadensanteil „Geister“. Irrlicht, Spannung 0, 200 Runs je Startwaffe: Median 799 (Seelenlaterne) bzw. 887 (Glühwürmchen-Stab) Geister-Kills, P10 623/757, P90 965/999. Anteil der Runs ab 300: 100/99 %, ab 800: 49/77 %, ab 900: 21/43 %, ab 1.000: 5/9 %. Gewählt: 900 (rund ein Drittel der Runs, also machbar, aber nicht nebenbei). Unsicher ist die Schätzung über den Schadensanteil (Überschuss-Schaden, Geister treffen eher Einzelne); im echten Spiel zeigt die Run-Statistik die Kills der Verbündeten, damit lässt sich die Zahl nachprüfen. `CharacterSim` liefert dafür jetzt `kills` im Ergebnis.
- **Nicht erreichbare Grenzen in Texten:** Das Irrlicht hat `max_allies = 8`, schafft aber nur 4 gleichzeitig (alle 3 s ein Geist, der 10 s lebt). Effekttext und Lexikon-Thema „Verbündete“ (vorher das globale Limit 16) nennen jetzt den erreichbaren Wert (`ReanimateEffect.max_at_once()`, `Lexicon.max_allies_at_once()`, Test), GDD angepasst. Geprüft ohne Befund: Türme 12 und Minen 24 (stapelbare Turm-Items), Begleiter 2, Leuchtkristalle, Seelenglas 100, Lichtranke 5 (alle 12 s eine, bleiben die Welle über; kein Text nennt die Zahl), Einzigartige 1 je Run.

## Werkzeuge

| Befehl | Zweck |
|---|---|
| `godot --headless --path . res://tools/balance_sim.tscn -- <Spannung>` | Balancing-Tabelle: Gegner-HP pro Welle gegen DPS von drei Builds (Fern, Nah, Strom) |
| `… -- <Spannung> --apply` | Vorgeschlagene Intervall-Faktoren in die Wellen-`.tres` schreiben |
| `… -- <Spannung> --characters [--runs 200] [--ablate]` | Run-Simulation je Charakter: Siegquote, Ø Welle, Scheiter-Welle, Schadensanteile, stärkster Effekt (Ablation) |
| `… -- 0 --weapons` / `… -- 3 --items [--uniques]` | DPS aller Waffen gegen die eigene Klasse / Wirkung der Tier-III/IV-Items und Einzigartigen auf Siegquote, Einzigartige zusätzlich im gezielten Build (mit `--uniques` nur die Einzigartigen, Ausreißer markiert). Voller Lauf etwa 9,5 Minuten, `--uniques` etwa 4,5 |
| `… -- 3 --combos [--runs 150]` | Starke Kombinationen (Liste `COMBOS` im Simulator): Teil A, Teil B, beides, Synergie; ändert nichts. Etwa 3 Minuten |
| `… --set res://pfad.tres:feld.0.wert=x [...] --<modus>` | Datenwerte nur für diesen Lauf ändern (Vorschläge prüfen); Pfadteile sind Eigenschaften oder Array-Indizes, `--set` vor dem Modus-Flag |
| `… -- 3 --pets [--runs 150]` | Wirkung der Begleiter (Kauf in Welle 8, Tier wächst wie bei Waffen) auf Siegquote und Wellen, Ausreißer markiert; ändert nichts. Etwa 1,5 Minuten |
| `… -- 3 --towers [--runs 120]` | Turm-Items (1 und 3 Exemplare) für Taschenlampe, Drohnenleuchte und Standardbirne: Δ Siegquote, Δ Ø Welle, Wertung je 100 Funken, Turmanteil, Ausreißer; ändert nichts. Etwa 1,5 Minuten |
| `… -- --start-weapons [--runs 150]` | Siegquote und Ø Welle je Charakter und Startwaffe auf Spannung 0 und 3, Abstand zur besten Startwaffe des Charakters, Fallen (mehr als 15 Punkte darunter) markiert; ändert nichts |
| `… -- <Spannung> --trace <charakter-id>` | Einen Run Welle für Welle ausgeben (Kalibrierung) |
| `python tools/make_stat_icons.py` | Stat-Icons (`art/ui/stats/`, Motive in `tools/figures_ui.py`) mit dem Baukasten erzeugen und in die Upgrades eintragen |
| `godot --headless --path . res://tools/sim_check.tscn -- field [--apply]` | Treffer je Angriff je Waffe in echten Wellen mit dem Simulator-Build messen; `--apply` schreibt `data/config/sim_calibration.tres`, die der Simulator nutzt. Nach neuen oder geänderten Waffen neu ausführen (etwa 25 Minuten) |
| `godot --headless --path . res://tools/sim_check.tscn -- [weapons] [crowd] [waves] [spannung=0] [spacing=44]` | Abgleich Simulator gegen Spiel im echten Spiel (Spieltempo x4, Physik unverfälscht): Einzelziel-DPS aller Waffen am Dummy, Treffer je Angriff gegen eine Dummy-Gruppe, Gegnerzahl und HP je Welle. Ohne Angabe alles (etwa 15 Minuten); nicht parallel zu anderen Godot-Läufen starten |
| `… -- <Spannung> --endless [--runs 40] [key=wert …]` | Endlos-Modus: Sieger spielen weiter bis zum Tod; je Charakter P10/Median/P90 der erreichten Endlos-Stufe, Anteil Tod in Bosswellen, häufigste Todesstufen. `key=wert` setzt `EndlessConfig`-Werte nur für diesen Lauf (z. B. `hp_growth=0.06`). Mit `--trace <id> --endless` auch Welle für Welle |
| `python tools/make_portraits.py` | Charakter-Porträts aus den Spielsprites erzeugen |
| `godot --headless --path . --export-release "Windows Desktop" build/windows/Bulbro.exe` | Windows-Build (benötigt installierte Export-Vorlagen) |

Annahmen des Simulators (Waffenzahl, Tier und Stat-Zuwachs pro Welle) stehen als Konstanten in `scripts/systems/balance_model.gd`. Die Charakter-Simulation (`scripts/systems/character_sim.gd`) nutzt echte Spieler-Objekte und liest Sondereffekte aus den Daten; ihre Vereinfachungen und Kalibrierung (Schnitt der 12 alten Charaktere ≈ 80 % Siegquote auf Spannung 0) stehen dort im Kopf. Die Siegquoten sind Vergleichswerte, keine echten Quoten.

## Offene Punkte

- Gegner überlappen sich (keine gegenseitige Abstoßung, bewusst für die Performance).
- Upgrade-Karten haben keine Icons.
- Musik ist ein synthetisierter Platzhalter; CC0-Tracks nach `audio/music` legen und in `data/config/audio_config.tres` eintragen.
- Balancing: Spannung 0 ist laut Wellenmodell in 14 von 19 Wellen leicht (gewollt). Zündkerze, Schwarzlicht und Kronleuchter liegen laut Charakter-Simulator weiter über dem Schnitt; Kerze, Taschenlampe, Discokugel und Nachtlicht darunter (Vorschläge offen). Strom-Waffen (Blitzwerfer, Feuerzeugwerfer) bleiben die stärkste Klasse.
- Windows-Build läuft (Export-Vorlagen 4.7.2 installiert); Ergebnis `build/windows/Bulbro.exe` (nicht im Git).
