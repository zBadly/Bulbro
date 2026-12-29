# Phase 16 – Analyse, neue Inhalte, Grafik

Laufendes Arbeitsdokument: Ziele, Erkenntnisse, Entscheidungen und Fortschritt. Wird in jeder Stufe fortgeschrieben.

## Ziele

- **Stufe 1 – Analyse:** Balancing (Simulator: alle Charaktere auf Spannung 0/3/5 und Endlos; Waffen, Items, Einzigartige, Begleiter, Türme), Spielgefühl (eigene Admin-Runs mit Screenshots), Technik, UX, Inhaltslücken. Priorisierte Tabelle. STOPP: Top 15, Auswahl durch den Spieler.
- **Stufe 4a – Verbesserungen aus Stufe 1** (Auswahl des Spielers, Reihenfolge siehe Entscheidungen).
- **Stufe 3 – Grafik** (vorgezogen, damit neue Inhalte gleich im neuen Stil entstehen): Stilstudie, Werkzeugwahl, Prototyp mit Vorher/Nachher; eigener, cartooniger Stil mit kräftigen handgezeichneten Konturen und eigenen Motiven. STOPP: OK des Spielers. Danach 4c: alle Grafiken in Gruppen.
- **Stufe 2 – Recherche:** 8 neue Charaktere, 8 neue Gegner, 2 neue Elites (optional bis zu 3 Waffen), nur Mechaniken übernehmen, mit Quellen. STOPP: Auswahl durch den Spieler. Danach 4b: Umsetzung im neuen Stil.

Regeln: Läufe mit Fenster mit `--mute`, nie der echte Spielstand, Admin-Runs zählen nicht, 60 FPS bei 100 Gegnern. Balancing-Änderungen erst nach OK des Spielers.

## Fortschritt

| Datum | Stufe | Stand |
|---|---|---|
| 27.12.2026 | 1 | Analyse fertig (Simulator, eigene Runs, Code, UX); Top 15 vorgelegt |
| 27.12.2026 | 4a | Auswahl erhalten; #14 Abgleich Simulator gegen Spiel fertig (Mehrfachtreffer-Modell muss kalibriert werden) |
| 27.12.2026 | 4a | #15 Tests (Gegnerverhalten, Menüs, Arena-Lebenszyklus) und Fix Splitter |
| 27.12.2026 | 4a | #8 Boden außerhalb der Arena |
| 27.12.2026 | 4a | #9 Level-up-Bildschirm |
| 27.12.2026 | 4a | #10 Start von Welle 1 |
| 27.12.2026 | 4a | #13 Shop |
| 27.12.2026 | 4a | Simulator kalibriert (Treffer je Angriff aus echten Wellen); Auswertung neu: Ranking dreht sich, absolute Werte unsicher |
| 27.12.2026 | 4a | Verteidigung mit zwei Bots gemessen, Historie abgeglichen, Balancing-Tabelle vorgelegt und freigegeben |
| 27.12.2026 | 4a | Balancing umgesetzt; warte auf die 4 Runs des Spielers |
| 28.12.2026 | 4a | Runs ausgewertet, Verteidigung „Mensch“ eingeordnet, Simulator-Sonderwellen korrigiert, Vorschläge #2 und offene Punkte vorgelegt |
| 28.12.2026 | 3 | Stilstudie (4 Varianten), Werkzeugwahl (Python-Stilfilter), Prototyp Vorher/Nachher; vom Spieler verworfen |
| 28.12.2026 | 3 | Neuer Ansatz: Figuren-Generator, 8 Prototyp-Figuren, Szenen Welle 8 und Boss; hellere Randdunkelheit und größere Gegnerprojektile übernommen |
| 28.12.2026 | 4c | Freigabe; Gruppe 1 (8 Prototyp-Figuren) im Spiel aktiv, Blinzeln/Wackeln, Spieler über den Gegnern, Hitboxen unverändert |
| 28.12.2026 | 4c | Gruppe 2 (7 normale Gegner + Trainings-Dummy) im Spiel aktiv |
| 28.12.2026 | 4c | Gruppe 3 (Elites Rußmutter, Schattenweber und Boss Die Finsternis) im Spiel aktiv; alle Gegner neu |
| 28.12.2026 | 4c | Gruppe 4 (21 Charaktere + Kronleuchter-Kristalle, Porträts) im Spiel aktiv; Kontur-Fehler im Baukasten behoben |
| 28.12.2026 | 4c | Gruppe 5a (alle 22 Waffen) im Spiel aktiv |
| 28.12.2026 | 4c | Gruppe 5b (alle 58 Item-Icons) im Spiel aktiv |
| 28.12.2026 | 4c | Gruppe 5c (5 Begleiter, 7 Türme/Bauten und Mine) im Spiel aktiv, mit Blinzeln/Wackeln |
| 28.12.2026 | 4c | Gruppe 5d (16 Stat-Icons, 11 Erfolgs-Abzeichen, Uhr, Schloss) im Spiel aktiv; Stufe 4c abgeschlossen |
| 28.12.2026 | – | Sitzungsende. Als Nächstes: restliche Grafiken (Pickups, Effekte/Projektile, Leuchtkristall; Boden bleibt), dann Stufe 2 mit festem Wunsch „Grablicht“ (siehe unten), offene Balancing-Runde nach den 2 Nahkampf-Runs |
| 29.12.2026 | 4c | Restliche Grafiken (4 Pickups, Leuchtkristall, 24 Effekte und Projektile) im neuen Stil und im Spiel aktiv; Boden und Partikel-Vorlagen unverändert |
| 29.12.2026 | 2 | Recherche und Vorschläge (9 Charaktere inkl. Grablicht, 3 Waffen, 8 Gegner, 2 Elites); STOPP für die Auswahl |

## Stufe 1: Analyse (27.12.2026)

Grundlage: Simulator (`tools/balance_sim.tscn`, 200 Runs je Charakter, Seed 4242) auf Spannung 0/3/5 und Endlos, Waffen-, Item-, Einzigartigen-, Begleiter-, Turm- und Startwaffen-Vergleich, Wellen-Tabelle S0/S3; zwei per Skript gespielte Admin-Runs mit Fenster (`--mute`, eigener Spielstand) mit Screenshots von Welle 1, 8, 15, Bosswelle, Level-up, Shop, Pause und Run-Ende; Code-Durchsicht (Dateigrößen, Testabdeckung, riskante Muster).
Der Simulator ist ein Modell (keine echte Steuerung, Treffer über Anteile); Aussagen zu kleinen Unterschieden (unter 5 Punkten) sind nicht belastbar.

### Balancing

**Siegquoten je Charakter (Simulator, 200 Runs):**

| Charakter | S0 | S3 | S5 | Endlos Median | scheitert meist |
|---|---|---|---|---|---|
| Standardbirne | 89 % | 62 % | 39 % | W30 | Boss |
| Glühfaden-Boxer | 95 % | 76 % | 47 % | W30 | Boss |
| Neonröhre | 93 % | 73 % | 48 % | W30 | Boss |
| LED-Schütze | 91 % | 75 % | 52 % | W30 | Boss |
| Lavalampe | 94 % | 81 % | 62 % | W30 | Boss |
| **Taschenlampe** | 71 % | **44 %** | **18 %** | W29 | Boss |
| Discokugel | 77 % | 56 % | 33 % | W30 | Boss |
| Lichterkette | 96 % | 77 % | 52 % | W35 | Boss |
| Halogenstrahler | 90 % | 70 % | 45 % | W30 | Boss |
| **Nachtlicht** | 92 % | **53 %** | **29 %** | W25 | Welle 12 (S3+) |
| Blitzlicht | 89 % | 72 % | 43 % | W30 | Boss |
| Kerze | 94 % | 65 % | 38 % | W26 | Boss / Welle 12 (S5) |
| **Irrlicht** | 82 % | **50 %** | **27 %** | W30 | Boss |
| **Zündkerze** | **96 %** | **88 %** | **75 %** | **W40** | Boss |
| Kronleuchter | 92 % | 77 % | 58 % | W30 | Boss |
| Schwarzlicht | 94 % | 81 % | 62 % | W30 | Boss |
| Gewächshauslampe | 90 % | 61 % | 30 % | W28 | Welle 12 (S3+) |
| Smartbulb | 95 % | 82 % | 62 % | W34 | Boss |
| Drohnenleuchte | 85 % | 68 % | 38 % | W30 | Boss |
| Stroboskop | 92 % | 71 % | 50 % | W30 | Boss |
| **Vampirbirne** | 92 % | **44 %** | **13 %** | W30 | **Welle 3 (S3+)** |
| Spiegelkugel | 92 % | 79 % | 57 % | W30 | Boss |
| **Schnitt** | **90 %** | **68 %** | **44 %** | W30 | |

Erkenntnisse:
- **Vampirbirne bricht ab Spannung 3 ein:** Sie stirbt meist schon in Welle 3 (Ø Welle 13,2 auf S3, 7,2 auf S5). Der HP-Verlust (1 HP pro 4 s, nie unter 1) trifft am Anfang, bevor Lebensraub trägt. Mit Glasscherbe/Funkenfaust 39 %/33 % auf S3 (Kabelpeitsche 71 %).
- **Zündkerze dominiert** auf jeder Stufe (S5 75 % gegen Schnitt 44 %, Endlos Median Welle 40 gegen 30). Ursache: Brand plus Explosion beim brennenden Tod skalieren mit der Gegnerdichte, dazu ihre Startwaffe Feuerzeugwerfer (+76 % über dem Klassenschnitt).
- **Schwach:** Taschenlampe (S5 18 %), Irrlicht (27 %), Nachtlicht (29 %), Gewächshauslampe (30 %). Nachtlicht, Gewächshauslampe und Kerze scheitern auffällig oft an der Elite-/Hordewelle 12.
- **Schwierigkeitskurve:** Spannung 0 mit 90 % ist sehr leicht (frühere Zielmarke ~80 %). Auf allen Stufen scheitern die meisten Runs am Boss in Welle 20, kaum unterwegs. Die Wellen-Tabelle bewertet auf S0 12 von 19 Wellen als „zu leicht“ (Build-DPS 2,5- bis 4,8-fach über dem Bedarf, besonders Welle 1, 4, 6–13, 16–17). Folge: lange Strecken ohne Druck, dann eine harte Wand. Im Endlos-Modus dasselbe Muster: 38 % aller Tode in Endlos 10 (erster Doppelboss), 43 % sterben in einer Bosswelle.
- **Waffen** (DPS Tier IV gegen Klassenschnitt): zu stark Voodoo-Nadel (+86 %), Feuerzeugwerfer (+76 %), Leuchtrakete (+66 %), Blitzwerfer (+55 %), Dornenranke (+49 %); zu schwach Seelenlaterne (-49 %), Heilstrahl (-46 %, eine Unterstützungswaffe), Ast (-42 %), Lötkolben (-39 %), Glasscherbe/Glühwürmchen-Stab (je -32 %), Funkenpistole (-28 %). Funkensieb (Unterstützung) und Heilstrahl haben pro 100 Funken nur ein Drittel des Schadens anderer Waffen; ihr Nutzen liegt woanders, wird im Shop aber nicht so erklärt.
- **Startwaffen-Fallen** (mehr als 15 Punkte unter der besten, S3): Standardbirne mit Glasscherbe/Kabelpeitsche/Funkenfaust, Kerze–Ast, Kronleuchter–Kristallstab, Drohnenleuchte–Schraubenzieher, Vampirbirne–Glasscherbe/Funkenfaust. Gemeinsamer Nenner: Nahkampf-Starts liegen auf S3 deutlich hinten (offener Punkt aus Phase 15).
- **Items** (Kauf in Welle 8, 4 Referenz-Charaktere). Auf S0 ändern Items die Siegquote kaum (Grundquote 92 %), deshalb zählt S3 (Grundquote 73 %):
  - **Fallen, also schlechter als kein Kauf:** Prismenlinse (-4 Punkte, -1,42 je 100 Funken), Glasfaser (-3), Werkstattkoffer (-3), Überspannung (-3), Zündspule (-2), Discosplitter (-2), Geisterkerze (-2). Bis auf Überspannung sind das alles **Sieg-Items**, also Belohnungen für einen Sieg mit einem Charakter: Die Freischaltung fühlt sich als Belohnung an, schadet im Run aber.
  - **Wirkungslos:** Blitzableiter (Tier IV, 110 Funken, +0), Wartungsdrohne (+0), Glücksfassung und Hochspannungsspeicher ohne passenden Build (+0).
  - **Stark:** Kernreaktor (+12), Hochspannungsschild (+10), Reservebatterie (+10), Blutrote Fassung (+8).
  - Sieg-Items im Schnitt +0,17 Wertung, Einzigartige +0,98.
  - **Einzigartige:** Schwungrad im Nahkampf-/Tempo-Build +19 Punkte (+3,2 Wertung, 2,8 Standardabweichungen über dem Schnitt), sonst +0. Sparlampe auf S0 leicht negativ, auf S3 +0.
- **Begleiter:** Lampenschirm-Schildkröte Ausreißer nach oben (S3 +7 Punkte, +1,26 je 100 Funken, Schnitt +0,88), Leuchtkäfer am schwächsten (+0,57).
- **Türme:** Heilturm Ausreißer nach oben (je 100 Funken +0,85 gegen Schnitt +0,40; bei Taschenlampe 3 Heiltürme +14 Punkte). Stolperdraht nahezu wirkungslos (meist +0 bis +3).

### Spielgefühl (eigene Runs, Screenshots)

- **Leerer Start:** Welle 1 hat in den ersten 4 s drei Gegner, nach 16 s elf Kills. Die ersten Sekunden jedes Runs passiert wenig.
- **Kamera zeigt Leere außerhalb der Arena:** Die Arena (2000 × 1300) ist kaum höher als das Bild, die Kamera darf 150 px über den Rand. Unten und rechts sieht man einen grauen Streifen ohne Boden; das wirkt unfertig.
- **Gegner schwer zu lesen:** Fast alle Gegner sind violette Blobs auf dunklem Boden, am Bildrand zusätzlich durch die Dunkelheit gedimmt. In dichten Wellen (Welle 15) verschwimmen Typen und Silhouetten; gegnerische Projektile (kleine rosa Punkte) gehen unter.
- **Unruhe in dichten Wellen:** HP-Leisten unter vielen angeschlagenen Gegnern stapeln sich zu einem roten Teppich.
- **Level-up:** Bei mehreren Level-ups steht „Level 1 erreicht!“, obwohl der Spieler Level 4 ist (es ist die erste von vier Auswahlen, aber ohne „1/4“). Die Karten sind groß und fast leer (eine Zeile Text, kein Icon, kein „aktuell → neu“).
- **Shop:** Item-Karten mit viel Leerraum; besessene Waffen nur als kleines Icon mit Tier, ohne Namen; der Bereich „Items“ bleibt leer ohne Hinweis.
- **Pause und Run-Ende:** Das Pausemenü dimmt das Spiel kaum, der Spieler-Sprite liegt sichtbar unter der Inventarzeile. Die Übersicht am Run-Ende ist bei kurzen Runs zu zwei Dritteln leer.
- **Leistung:** In allen Szenen 144 FPS (VSync-Grenze), auch Welle 15 und Bosswelle.

### Technik

- **Simulator parallel unzuverlässig:** Mit 12 gleichzeitigen Godot-Prozessen brach der Einzigartigen-Vergleich einmal mit `Nonexistent function 'attack_cooldown' in base 'GDScript'` (`weapon.gd:90`) ab; der Einzellauf lief fehlerfrei. Simulator-Läufe also nicht massiv parallel starten (oder nur mit getrennten Projekt-Kopien).
- **Formel-Duplikate:** `character_sim.gd` (959 Zeilen) bildet die Spielformeln nach (Geister-Uptime, Treffermodell, Reichweite). Jede neue Mechanik muss doppelt gepflegt werden; die Gefahr, dass Simulator und Spiel auseinanderlaufen, wächst mit jedem Paket.
- **Ohne Tests:** alle Gegner-Verhaltenskomponenten (Verfolgen, Ansturm, Flucht, Schütze, Kreisschütze), Pausemenü, Optionen, Hauptmenü, `NeutralSpawner`/Kristalle, `PetSlots`, Turm-Auren, FX. Getestet sind vor allem Daten, Formeln und Systeme.
- **Asynchrones Wellenende:** `arena._on_wave_ended` wartet per Timer (`await`) und prüft danach nur `player.is_dead`. Verlässt man die Szene in diesen 1–2 s, läuft die Funktion auf einem gelöschten Objekt weiter (nicht reproduziert, aber riskant).
- **Große Dateien:** `lexicon.gd` (856 Zeilen) baut alle Reiter in einer Klasse; `enemy.gd`/`player.gd` je rund 590 Zeilen mit vielen Achievement- und Statistik-Hooks.
- **Leistung:** keine Spitzen gefunden; frühere Messungen (100 Gegner, 6 T4-Waffen, Verbündete, Begleiter) halten 60 FPS deutlich.

### UX

- Gamepad: Reiter in Statistik und Lexikon sind nicht fokussierbar (nur Q/E bzw. LB/RB), Tabellen im Statistik-Bildschirm nur per Stick scrollbar; Level-up- und Shop-Karten funktionieren mit Fokus.
- Lexikon: Wird ein Filter per Code gesetzt, zeigt das Auswahlfeld weiter „Alle“ (bekannt, nur Skripte).
- Texte: Unterstützungswaffen (Funkensieb, Heilstrahl) zeigen nur Schaden; ihr eigentlicher Nutzen fehlt im Vergleich. Item-Fallen sind im Shop nicht erkennbar.

### Inhaltslücken

- **Spielstile, die fehlen:** Wirtschaft/Gier (Zinsen auf Funken, Risiko für Belohnung), Mobilität (Dash, Bewegung als Waffe), ein einzelnes starkes Geschütz statt sechs Waffen, Rückstoß-/Abprall-Builds, Krit-Spezialist, freiwilliger Fluch auf sich selbst für Stärke, „Fallen legen“ jenseits der Türme.
- **Gegner, die fehlen:** Schild von vorne (zwingt zum Umlaufen), Teiler beim Tod, Teleporter/Blinzler, Gegner, die das Licht dimmen (die Dunkelheit ist bisher nur Kulisse), Flächenverweigerung (Pfützen, Zonen), gekoppelte Paare, Gegner, die Funken vom Boden fressen. Heiler, Verstärker und Beschwörer gibt es je einmal (Flackerer, Verstärker, Rußmutter); die Bausteine ließen sich für Varianten wiederverwenden.

### Prioritäten (alle Funde)

Auswirkung und Aufwand: hoch / mittel / niedrig bzw. klein / mittel / groß. Nummer = Rang.

| # | Problem | Auswirkung | Aufwand | Vorschlag |
|---|---|---|---|---|
| 1 | Vampirbirne stirbt ab S3 meist in Welle 3 (S3 44 %, S5 13 %) | hoch | klein | HP-Verlust erst ab Welle 4 oder abhängig vom Lebensraub; mehr Start-Lebensraub. Simulator-Varianten zeigen |
| 2 | Schwierigkeitskurve: Mitte zu leicht (S0 12 von 19 Wellen „zu leicht“), fast alle Runs scheitern erst am Boss; S0 mit 90 % sehr leicht | hoch | mittel | Wellen 4–17 dichter (Simulator-Vorschlag x0,75 Spawn-Intervalle, gezielt), Bosswelle leicht entschärfen; Ziel S0 ~80 %, S3 ~55 %, S5 ~35 % |
| 3 | Sieg-Items als Fallen (Prismenlinse, Glasfaser, Werkstattkoffer, Zündspule, Discosplitter, Geisterkerze), Blitzableiter wirkungslos | hoch | mittel | Werte anheben bzw. Effekte umbauen, bis jede Belohnung ein guter Kauf für einen Build ist |
| 4 | Schwache Charaktere: Taschenlampe (S5 18 %), Irrlicht 27 %, Nachtlicht 29 %, Gewächshauslampe 30 %; die letzten beiden scheitern an Welle 12 | hoch | mittel | Je Charakter 1–2 Stellschrauben per Simulator, Elitewelle 12 für Verteidigungs-Builds prüfen |
| 5 | Gegner schwer lesbar: violett auf dunklem Boden, Dunkelheit am Rand, kleine Projektile, ähnliche Silhouetten | hoch | mittel | Teil von Stufe 3 (Kontrast, Farbcodes je Gegnerrolle, größere/hellere Projektile, schwächere Randdunkelheit) |
| 6 | Zündkerze dominiert (S5 75 %, Endlos Median W40) | mittel | klein | Feuerzeugwerfer und Explosion beim brennenden Tod senken |
| 7 | Waffen-Ausreißer: Voodoo-Nadel +86 %, Feuerzeugwerfer +76 %, Leuchtrakete +66 %, Blitzwerfer +55 % gegen Seelenlaterne -49 %, Ast -42 %, Lötkolben -39 % | mittel | klein | Je Waffe Schaden/Abklingzeit auf ±25 % zum Klassenschnitt |
| 8 | Kamera zeigt grauen Bereich außerhalb der Arena | mittel | klein | Kamera auf die Arena begrenzen oder Außenbereich gestalten (Wand, Rand) |
| 9 | Level-up: „Level 1 erreicht!“ bei mehreren Level-ups, Karten fast leer, kein „aktuell → neu“ | mittel | klein | „Level 4 (1/4)“, Icon und Wertvorschau je Karte, kompaktere Karten |
| 10 | Leerer Start: Welle 1 nach 4 s drei Gegner | mittel | klein | Erste Gruppe sofort, Welle 1 etwas dichter |
| 11 | Nahkampf-Startwaffen sind auf S3 Fallen (Standardbirne 47–59 % gegen 79 %, Kerze–Ast, Vampirbirne) | mittel | mittel | Erst mit echten Runs prüfen, ob Simulator-Artefakt; dann Nahkampf-Werte anheben |
| 12 | Ausreißer: Schildkröte und Heilturm zu stark, Stolperdraht und Leuchtkäfer zu schwach, Schwungrad im Nahkampf-Build +19 Punkte | mittel | klein | Werte angleichen (Simulator-Tabellen) |
| 13 | Shop: Karten mit viel Leerraum, besessene Waffen ohne Namen, Nutzen von Unterstützungswaffen (Funkensieb, Heilstrahl) nicht erklärt | mittel | klein | Kartenlayout straffen, Namen anzeigen, Unterstützungswert im Text |
| 14 | Simulator bildet Spielformeln nach; Abweichungen fallen erst spät auf | mittel | mittel | Abgleichtest: gleiche Situation im Spiel (Headless) und im Simulator, Toleranz prüfen |
| 15 | Keine Tests für Gegner-Verhalten und Menüs; `await` am Wellenende ohne Schutz beim Szenenwechsel | mittel | mittel | Tests für die 5 Verhaltenskomponenten und Pause/Optionen; `is_inside_tree()` nach dem Timer |
| 16 | HP-Leisten stapeln sich in dichten Wellen | niedrig | klein | Leiste nach 1–2 s ohne Treffer ausblenden |
| 17 | Endlos: 38 % aller Tode beim ersten Doppelboss (Endlos 10) | mittel | klein | Zyklus-1-Bonus senken oder Vorbereitung (Hinweis/Karton davor) |
| 18 | Pausemenü dimmt kaum (Spieler unter dem Inventar sichtbar), Run-Ende-Übersicht bei kurzen Runs leer | niedrig | klein | Stärker abdunkeln, Übersicht kompakter |
| 19 | Gamepad: Reiter nicht fokussierbar, Tabellen nur per Stick | niedrig | klein | Fokus-Reihenfolge ergänzen |
| 20 | Simulator mit vielen parallelen Prozessen unzuverlässig | niedrig | klein | In der Werkzeug-Doku festhalten |
| 21 | Fehlende Spielstile (Wirtschaft, Mobilität, Einzelgeschütz, Rückstoß, Krit, Selbstfluch) | hoch | groß | Stufe 2 |
| 22 | Fehlende Gegnertypen (Schild vorne, Teiler, Teleporter, Lichtfresser, Zonen, Paare, Funkenfresser) | hoch | groß | Stufe 2 |

Die Punkte 21 und 22 sind Inhalt von Stufe 2 und stehen deshalb nicht in den Top 15.

**STOPP:** Top 15 dem Spieler gezeigt; Auswahl siehe Entscheidungen.

## Entscheidungen

- **27.12.2026, Auswahl aus Stufe 1:** umsetzen 1–4, 6–10, 12–15. #5 (Lesbarkeit der Gegner) in Stufe 3. #11 (Nahkampf auf S3) erst nach eigenen Nahkampf-Runs des Spielers.
- **Reihenfolge 4a:** zuerst #14 (Abgleich Simulator gegen Spiel), dann Technik/UX 15, 8, 9, 10, 13 (je ein Commit), dann Balancing 1, 2, 3, 4, 6, 7, 12 mit dem geprüften Simulator, alle Vorschläge gesammelt als Tabelle alt → neu, Umsetzung erst nach OK.
- **Stufe 3 vor Stufe 2.** Grafik: eigene Motive, eigener Stil, cartoonig mit kräftigen handgezeichneten Konturen.

## Stufe 4a

### #14 Abgleich Simulator gegen Spiel (27.12.2026)

Neu: `tools/sim_check.tscn` (Aufruf in ENTWICKLUNG.md, Werkzeuge) und Test `tests/unit/test_sim_check.gd` (Stichprobe von 3 Waffen). Das Werkzeug spielt dieselbe Situation im echten Spiel (headless, Spieltempo x4 mit 4-mal so vielen Physikschritten, damit jeder Schritt 1/60 s bleibt) und vergleicht mit dem Modell. Das Schadensmodell je Waffe steht jetzt in `CharacterSim.weapon_model`, das Simulator und Abgleich gemeinsam nutzen (Simulator-Ergebnisse unverändert, per Trace geprüft).

**Ergebnisse:**
- **Einzelziel-Schaden je Waffe:** alle 22 Waffen, Tier I und IV, Grundwerte und späte Werte (+40 Schadenswert, +60 % Schaden, +40 % Angriffstempo, +15 % Krit): 0 von 88 Messungen außerhalb ±20 %, größte Abweichung 16 %. Schadensformel, Skalierung, Abklingzeit und Krit im Simulator stimmen.
- **Wellen (Gegnerzahl und HP):** Spannung 0 und 3, Wellen 1–19: fast überall innerhalb ±13 %. Ausnahme Welle 11 auf Spannung 3 mit +91 %: das ist die zufällige Hordewelle, die der Simulator in Runs über den Hordefaktor einrechnet, die Wellen-Tabelle (`balance_sim -- <Spannung>`) aber nicht.
- **Mehrfachtreffer (Treffer je Angriff):** hier liegt der Simulator daneben. Er rechnet mit festen Faktoren (`BalanceModel.targets_per_attack`: Stoß 1, Schwung 1,5, Durchschlag/Abpraller/Kette/Explosion als Zuschläge). Gemessen gegen 7 Dummys:

| Waffenart | Modell | Spiel, dichte Gruppe (44 px) | Spiel, lockere Gruppe (88 px) |
|---|---|---|---|
| Nahkampf-Stoß (Ast, Funkenfaust, Glasscherbe, Lötkolben, Funkensieb) | 1,0 | 6,6–6,9 | 0,9–1,15 |
| Nahkampf-Schwung (Kabelpeitsche, Lampenhammer, Schraubenzieher, Dornenranke) | 1,5 | 6,6–7,8 | 2,9–3,1 |
| Funkenpistole, Batterie-Schleuder (Durchschlag) | 1,5 | 2,0–2,1 | 1,9–2,0 |
| Leuchtrakete (Explosion) | 2,5 | 4,2 | 2,1 |
| Feuerzeugwerfer (Kegel) | 2,5 | 3,6 | 1,9 |
| Prisma (Fächer) | 3,0 | 1,9 | 2,1 |
| Taschenlampenstrahl | 2,5 | 2,0 | 1,9 |
| Voodoo-Nadel | 2,0 | 2,1 | 1,0 |
| Blitzwerfer (Kette) | 2,6 | 3,1 | 3,0 |
| Einzelziel (Laserpointer, Glühwürmchen-Stab, Seelenlaterne, Heilstrahl) | 1,0 | 0,9–1,0 | 1,0 |

  Der Nahkampf-Treffer ist ein Kreis (26 px Radius), der den ganzen Stoß bzw. Schwung entlangfährt und alles trifft, was er berührt. In dichten Gruppen trifft Nahkampf deshalb fast alle Gegner; das Modell unterschätzt ihn dort um ein Vielfaches. Schwungwaffen treffen auch locker doppelt so viele wie angenommen, Fächer- und Kegelwaffen dagegen weniger. Wie dicht echte Gruppen im Mittel sind, misst dieser Abgleich noch nicht; das wird vor dem Balancing kalibriert (Mehrfachtreffer abhängig von der Dichte statt fester Faktoren).

**Der Simulator-Fehler aus der Analyse:** Beim Start von 12 Simulator-Prozessen gleichzeitig brach einer bei Kondensator mit `Nonexistent function 'attack_cooldown' in base 'GDScript'` ab. Das war kein Rechenfehler: Ein Prozess fand eine vorhandene Funktion von `CombatMath` nicht, offenbar weil sich die gleichzeitig startenden Prozesse beim Laden der Skripte in die Quere kamen. Der Einzellauf lief fehlerfrei und ergab dieselben Zahlen, nur die Zeile „Kondensator, gezielter Build“ hatte im parallelen Lauf gefehlt. Alle Simulator-Läufe früherer Pakete liefen einzeln; keine frühere Entscheidung beruht auf diesem Abbruch. Regel: Simulator-Läufe nicht massiv parallel starten.

**Was eventuell auf dem ungenauen Mehrfachtreffer-Modell beruht** (Verzerrung Richtung Fernkampf, Nahkampf und Schwungwaffen unterschätzt, Fächer/Kegel überschätzt):
- Phase 15, Startwaffen-Tausch (13 Charaktere) und der offene Punkt „Nahkampf auf Spannung 3“ (#11): Nahkampf-Starts galten auf S3 als Fallen. Das ist vermutlich ganz oder teilweise ein Modellfehler; die eigenen Nahkampf-Runs des Spielers sind damit doppelt wichtig.
- Vampirbirne: ihre Startwaffen-Vergleiche (Glasscherbe, Funkenfaust gegen Kabelpeitsche) betreffen genau diese Waffenarten; ihr Einbruch in Welle 3 hängt aber am HP-Verlust und bleibt plausibel.
- Phase 14c-5 und 8d: Feuerzeugwerfer-Abschwächung und Zündkerze, Flammenturm-Treffer (dort schon mit Gegnerdichte modelliert), Schwungrad im Nahkampf-Build.
- Analyse #7 (Waffen-Ausreißer): Prisma und Taschenlampenstrahl sind eher schwächer, Kabelpeitsche, Lampenhammer, Dornenranke eher stärker als dort ausgewiesen. Die Liste wird nach der Kalibrierung neu erstellt.

**Nebenbei gefunden:** `Projectile._split` (Splitter des Kristallstabs) bricht mit einem Skriptfehler ab, wenn die auslösende Waffe entfernt wurde, während das Projektil noch fliegt (z. B. Admin „Waffe entfernen“ mitten in der Welle). Fix kommt mit #15.

### #15 Tests und Absicherungen (27.12.2026)

- **Neue Tests:** `test_enemy_behaviors.gd` (Verfolgen, Ansturm mit Ausholen und starrer Sprintrichtung, Flucht inkl. Wand und ruhigem Tempo, Schütze mit Wunschabstand und Schuss nur in Reichweite, Kreisschütze auf seiner Bahn), `test_menus.gd` (Pause per Taste, nur in der Welle und wenn erlaubt, Aufgeben, Optionen speichern und melden), `test_arena_lifecycle.gd`, `test_projectile_split.gd`.
- **Wartezeit am Wellenende:** Das Risiko aus der Analyse ist widerlegt. Wird die Arena während der Wartezeit nach dem Wellenende oder nach dem Tod entfernt, verwirft Godot 4.7 die wartende Funktion still; der Spielzustand bleibt unberührt (Test). Kein Umbau nötig.
- **Fix Splitter:** `Projectile._split` übernimmt die Quelle nur noch, wenn die Waffe noch existiert; sonst fliegen die Splitter ohne Quelle, die Herkunft für die Statistik bleibt.

### #8 Boden außerhalb der Arena (27.12.2026)

- Unter dem Arenaboden liegt jetzt ein abgedunkelter Boden (`OutsideFloor`), der 1.400 px über den Rand reicht (`ArenaConfig.outside_margin`, Abdunklung `outside_tint`). Die Kamera darf weiter 150 px über den Rand schauen; dort sieht man jetzt Gelände statt einer leeren grauen Fläche, auch auf sehr breiten Bildschirmen. Der Rand selbst bleibt als helle Linie klar erkennbar.
- Test in `test_arena_lifecycle.gd` (Abdeckung größer als der Kamera-Spielraum, liegt unter dem Arenaboden).

### #9 Level-up-Bildschirm (27.12.2026)

- Titel bei mehreren Level-ups nach einer Welle mit Zähler: „Level 2 erreicht! (2/3)“. Die Levelzahl ist das Level, dessen Belohnung gewählt wird; vorher fehlte der Zähler, deshalb wirkte „Level 1“ bei Level 4 falsch.
- Karten 380 statt 500 px hoch, mit Icon, Zuwachs und Vorschau „Aktuell: 3 » 5“ (neuer Wert grün bzw. rot).
- 16 Stat-Icons (`art/ui/stats/`), erzeugt mit `python tools/make_stat_icons.py`, das sie auch in `data/upgrades/*.tres` einträgt. Sie werden in Stufe 3 im neuen Stil neu gezeichnet.
- Test `test_level_up_ui.gd` (Icons aller Upgrades, Vorschau, Zähler über mehrere Wellenenden).

### #10 Start von Welle 1 (27.12.2026)

- Welle 1: erste Gruppe sofort (Start 0,5 → 0 s, mit 1 s Vorwarnung erscheint sie nach 1 s statt 1,5 s), Takt 2,2 → 1,7 s (Vorschlag der Wellen-Tabelle, ×0,77). Gegner in Welle 1: 23 → 30, HP gesamt 68 → 90. Die Wellen-Tabelle bewertet Welle 1 weiter als leicht (Einstieg); die übrigen Wellen folgen mit dem Balancing (#2).
- Nach 4 s Spielzeit vorher drei Gegner insgesamt, jetzt zwei besiegt, zwei im Anmarsch, drei angekündigt.

### #13 Shop (27.12.2026)

- Item- und Begleiter-Karten zeigen unter der Wirkung ihren Spruch (füllt den Leerraum), Icons auf allen Angebotskarten 80 statt 64 px.
- Besessene Waffen mit Namen unter dem Icon (gekürzt, wenn zu lang); leere Item-Liste mit „Noch keine“.
- Korrektur zur Analyse: Funkensieb und Heilstrahl nannten ihren Nutzen schon („15 % Chance +1 Funke bei Kill“, „10 % Chance +1 HP pro Treffer“). Neu ist die Größenordnung beim Heilstrahl: „etwa 0.1 HP pro Sekunde“ (Chance durch Grund-Abklingzeit, ein Ziel).
- Test `test_shop_ui.gd`.
- Beim Screenshot schien die Wellenuhr des HUD hinter „Funken“ durch; das lag am Skript (Shop mitten in der angehaltenen Welle geöffnet). Im echten Ablauf ist die Uhr beim Shop leer.

### Kalibrierung des Simulators (27.12.2026)

Die Dummy-Gruppen aus #14 zeigten nur, dass Treffer je Angriff von der Dichte abhängen. Deshalb jetzt die Messung in echten Wellen (`tools/sim_check.tscn -- field`): je Waffe derselbe Build wie im Simulator (Wachstum bis zur Welle, Anzahl und Tier nach Formel, nur Kopien dieser Waffe), Spieler läuft im Quadrat, Wellen 3, 8, 13, 18 auf Spannung 0, je bis zu 30 s. Gemessen: verursachter Schaden der Waffe geteilt durch Angriffe mal Modellschaden je Treffer, also effektive Treffer je Angriff samt echter Dichte, Fehlschüssen und verlorenem Überschuss-Schaden. Brand ist herausgerechnet (der Simulator rechnet ihn getrennt).

| Waffe | Modell vorher | Spiel W3 / W8 / W13 / W18 |
|---|---|---|
| Ast | 1,00 | 1,18 / 0,97 / 0,90 / 1,09 |
| Funkenfaust | 1,00 | 1,37 / 1,10 / 1,11 / 1,09 |
| Glasscherbe | 1,00 | 1,03 / 0,81 / 0,89 / 0,90 |
| Lötkolben | 1,00 | 0,99 / 0,98 / 1,07 / 1,18 |
| Funkensieb | 1,00 | 1,66 / 1,35 / 1,38 / 1,73 |
| Kabelpeitsche | 1,50 | 1,27 / 1,00 / 0,82 / 1,06 |
| Dornenranke | 1,50 | 0,99 / 1,11 / 0,93 / 1,17 |
| Schraubenzieher | 1,50 | 1,10 / 0,73 / 0,86 / 1,14 |
| Lampenhammer | 1,50 | 0,42 / 0,46 / 0,57 / 0,64 |
| Funkenpistole | 1,50 | 0,46 / 0,65 / 0,62 / 0,68 |
| Batterie-Schleuder | 1,50 | 0,75 / 0,78 / 0,75 / 0,85 |
| Laserpointer | 1,00 | 0,63 / 0,59 / 0,55 / 0,56 |
| Heilstrahl | 1,00 | 0,42 / 0,59 / 0,55 / 0,61 |
| Glühwürmchen-Stab | 1,00 | 0,27 / 0,44 / 0,53 / 0,50 |
| Seelenlaterne | 1,00 | 0,25 / 0,46 / 0,48 / 0,50 |
| Kristallstab | 1,45 | 0,83 / 0,59 / 0,58 / 0,62 |
| Prisma | 3,00 | 1,21 / 0,93 / 1,02 / 1,07 |
| Leuchtrakete | 2,50 | 0,72 / 0,54 / 0,56 / 0,71 |
| Feuerzeugwerfer | 2,50 | 1,56 / 1,04 / 1,05 / 1,06 |
| Taschenlampenstrahl | 2,50 | 1,06 / 0,71 / 0,52 / 0,75 |
| Blitzwerfer | 2,60 | 1,51 / 1,00 / 0,88 / 1,06 |
| Voodoo-Nadel | 2,00 | 1,38 / 0,83 / 0,87 / 0,93 |

Einzelmessungen streuen um etwa ±15 %. Das Muster ist eindeutig: Nahkampf-Stoß trifft wie angenommen, Fernkampf verliert viel (Projektile verfehlen bewegte Gegner oder fliegen an schon getöteten vorbei, Überschuss-Schaden an schwachen Gegnern), langsame und zielsuchende Geschosse am meisten. Der alte Simulator überschätzte Fernkampf gegenüber Nahkampf grob um den Faktor 2. Das stützt den Verdacht zu #11 und passt zum echten Spielstand (1 Sieg aus 5 Runs bei angeblich 90 % auf Spannung 0).

Umsetzung: `SimCalibration` (`data/config/sim_calibration.tres`, geschrieben mit `field --apply`), linear zwischen den Messwellen, außerhalb der Randwert. `CharacterSim.weapon_model` und die Waffen-Tabelle nutzen die Messwerte, sobald eine Welle bekannt ist; der Bosskampf rechnet weiter mit Einzelziel-Schaden (großes Ziel, kein Überschuss). Neue Waffen brauchen einen neuen `field --apply`-Lauf, sonst gelten die festen Faktoren. Test `test_sim_calibration.gd`.

Grenzen: Der Spieler läuft im Quadrat statt gezielt zu weichen; gemessen nur auf Spannung 0 und mit reinen Kopien einer Waffe; Brand-Waffen ohne Brand gemessen.

### Auswertung mit dem kalibrierten Simulator (27.12.2026)

Alle Simulator-Auswertungen neu, nacheinander (Rohdaten im Scratchpad, Kernzahlen hier):

- **Siegquote Schnitt:** Spannung 0 / 3 / 5 jetzt etwa 66 / 24 / 12 % (vorher 90 / 68 / 44 %). Viele Runs scheitern laut Modell schon in Welle 3: Ein einzelnes Fernkampf-Geschoss tötet früh nur einen Gegner pro Treffer und verschwendet den Rest des Schadens, die Wellen-Anforderung (alle HP in der Wellendauer) wird knapp, und das Verteidigungsmodell bestraft knappe Wellen stark.
- **Ranking dreht sich:** Funkenfaust wird zur stärksten Startwaffe (Glühfaden-Boxer 95 / 85 %, Vampirbirne mit Funkenfaust 93 / 83 %, Standardbirne 87 / 69 %), Funkenpistole wird zur Falle (Standardbirne 27 / 0 %, Smartbulb 5 / 0 %), Lampenhammer und Heilstrahl ebenfalls. Waffen-Tabelle: Lötkolben +68 %, Voodoo-Nadel +73 %, Dornenranke +61 %, Feuerzeugwerfer +49 % über dem Klassenschnitt; Heilstrahl -58 %, Seelenlaterne -46 %, Schraubenzieher -45 %.
- **Einordnung:** Die Offensive ist jetzt gemessen, die Verteidigung (Druck, erlittene Treffer bei knappen Wellen) aber noch nach dem alten Modell abgestimmt, das zur überschätzten Offensive passte. Absolute Siegquoten sind deshalb im Moment nicht belastbar; relative Vergleiche (Charaktere, Waffen, Startwaffen untereinander) schon eher. Die Ausschläge in beide Richtungen sind größer, als echte Spieler sie erleben dürften (z. B. 0 % mit Funkenpistole auf Spannung 3).
- **STOPP:** Entscheidung des Spielers nötig, wie die absolute Schwierigkeit kalibriert wird (Verteidigung ebenfalls im echten Spiel messen, Spieltests oder Mischung), bevor die Balancing-Tabelle (inkl. #11 und Markierung früherer Änderungen) erstellt wird.

### Verteidigung mit zwei Bots, Abgleich mit der Run-Historie, Balancing-Vorschläge (27.12.2026)

Entscheidung des Spielers: Option 3 (Verteidigung im echten Spiel messen, dazu Abgleich mit seinen Runs).

**Verteidigung** (`tools/sim_check.tscn -- defense`): Trefferversuche pro Sekunde in echten Wellen 3/8/13/18 auf Spannung 0 und 3, je 5 Waffen (Funkenpistole, Laserpointer, Funkenfaust, Glasscherbe, Lampenhammer) mit dem Simulator-Build, 80 Messungen.

| Bot | Versuche pro Sekunde (Schnitt) | Messungen ohne Treffer | Rate / Druck-Exponent / Nahkampf-Faktor |
|---|---|---|---|
| Quadrat (läuft stur im Quadrat, pessimistisch) | 0,231 | 0 von 40 | 0,285 / 0,90 / 0,90 |
| Ausweichend (Abstand zu Gegnern, kreist am Rand, weicht Projektilen aus) | 0,018 | 29 von 40 | 0,027 / 0,80 / 0,60 |
| bisheriger Simulator (Mitte) | 0,122 | – | 0,120 / 1,50 / 1,30 |

Beide Sätze stehen in `sim_calibration.tres` (`balance_sim --bot square|evasive`); ohne Flag rechnet der Simulator weiter mit der Mitte. Siegquote im Schnitt aller Charaktere (Offensive kalibriert): Quadrat-Bot 15 / 3 / 1 %, Mitte 66 / 24 / 12 %, Ausweich-Bot 97 / 90 / 78 % auf Spannung 0 / 3 / 5. Ein Mensch liegt dazwischen; wo genau, klären die Runs des Spielers.

**Abgleich mit der Run-Historie** (echter Spielstand, nur gelesen; die Historie enthielt bis jetzt keine Startwaffe, sie wird ab sofort gespeichert):

| Run | Ergebnis | Mitte | Quadrat-Bot | Ausweich-Bot |
|---|---|---|---|---|
| Smartbulb, Funkenpistole, S0 | Tod in Welle 1 nach 13 s | 10 % Sieg, 0 % Tod bis Welle 1 | 0 % Sieg, 9 % Tod bis Welle 1 | 97 % Sieg |
| Spiegelkugel, Funkenpistole, S0 | Tod in Welle 2 | 51 % Sieg, 0 % Tod bis Welle 2 | 0 % Sieg, 31 % Tod bis Welle 2 | 96 % Sieg |
| LED-Schütze, Laserpointer (aus den Kills erschlossen), S0 | Sieg | 66 % Sieg | 0 % Sieg | 96 % Sieg |

Die beiden sehr frühen Tode erklärt nur der Quadrat-Bot (und selbst der kaum für Welle 1), den Sieg nur die Mitte oder der Ausweich-Bot. Vermutlich waren die frühen Tode kurze Tests ohne volle Aufmerksamkeit; belastbar ist die Historie mit 3 Runs nicht.

**Empfohlene Runs des Spielers** (aktueller Stand, vor den Balancing-Änderungen; Vorhersage Mitte / Quadrat / Ausweichen):

| Run | Typ | Spannung | Siegquote laut Simulator |
|---|---|---|---|
| Standardbirne, Funkenpistole | Fernkampf | 0 | 27 % / 0 % / 94 % |
| Standardbirne, Funkenfaust | Nahkampf | 0 | 87 % / 55 % / 99 % |
| Glühfaden-Boxer, Funkenfaust | Nahkampf | 3 | 85 % / 29 % / 100 % |
| LED-Schütze, Laserpointer | Fernkampf | 3 | 12 % / 0 % / 91 % |

**Balancing-Vorschläge** (Simulator mit kalibrierter Offensive und mittlerer Verteidigung; Waffenänderungen im echten Spiel nachgemessen und mit den neuen Treffern je Angriff gerechnet; alle Vorschläge gemeinsam). R = nimmt eine frühere, simulatorgestützte Änderung ganz oder teilweise zurück.

| Nr. | Bereich | Wert | alt | neu | Wirkung (Siegquote S0 / S3 / S5, vorher → nachher) | R |
|---|---|---|---|---|---|---|
| 1 | Vampirbirne | – | – | keine Änderung am Charakter | Charakter 77 / 35 / 20 % liegt über dem Schnitt; das Problem waren die Startwaffen (Funkenfaust 94 / 77 %, Glasscherbe 13 % auf S3); getestet und verworfen: HP-Verlust alle 6 statt 4 s (80 / 35 / 16 %) | |
| 7, 11 | Funkenpistole | Schaden / Abklingzeit | 12/18/26/38, 1,20/1,10/1,02/0,94 s | 9/14/20/29, 0,85/0,78/0,72/0,67 s | gleicher Schaden pro Sekunde (+6 %), 40 % mehr Treffer, weniger Überschuss; Standardbirne mit Pistole 27 / 0 / 0 → 68 / 9 / 2 %, LED-Schütze 23 → 65 % (S0) | |
| 7, 11 | Glühwürmchen-Stab | Schaden / Abklingzeit | 12/18/26/38, 1,20/1,10/1,02/0,94 s | 9/14/20/29, 0,85/0,78/0,72/0,67 s | Irrlicht mit Stab 37 / 3 → 59 / 9 % | |
| 7 | Seelenlaterne | Abklingzeit | 1,10/1,01/0,94/0,86 s | 0,85/0,78/0,72/0,66 s | Irrlicht mit Laterne 45 / 6 → 66 / 15 % | (Buff aus 14c-5 bleibt) |
| 7, 11 | Lampenhammer | Abklingzeit | 2,20/2,02/1,87/1,72 s | 1,70/1,56/1,44/1,33 s | Boxer 5 → 49 % (S0), Blitzlicht 77 / 5 → 85 / 17 %, Halogenstrahler 7 → 59 % (S0) | |
| 7 | Heilstrahl | Schaden | 8/12/18/26 | 10/15/22/32 | Nachtlicht mit Heilstrahl 37 / 1 → 55 / 3 % | |
| 7 | Kristallstab | Schaden | 10/15/22/32 | 12/17/25/37 | Waffen-Tabelle -34 → -32 % (noch schwach) | |
| 7 | Taschenlampenstrahl | Schaden | 8/12/18/26 | 10/14/21/31 | Lavalampe 71 / 16 → 74 / 23 %, Halogenstrahler 55 / 4 → 64 / 9 % | |
| 7 | Batterie-Schleuder | Schaden | 10/15/22/32 | 11/17/25/37 | Waffen-Tabelle -25 → -24 % | |
| 7 | Voodoo-Nadel | Schaden | 5/8/11/16 | 4/6,5/9/13 | Waffen-Tabelle +73 → +26 % | (Abschwächung aus 14c-5 bleibt) |
| 7 | Lötkolben | Schaden | 10/15/22/32 | 9/13/19/28 | Waffen-Tabelle +68 → +63 % (Klassenschnitt verschiebt sich mit) | |
| 7 | Dornenranke | Schaden | 12/18/26/38 | 10/15/22/32 | Waffen-Tabelle +61 → +60 % | |
| 6, 7 | Feuerzeugwerfer | Schaden | 2/3/4/6 | 2/2,5/3,5/5 | Waffen-Tabelle +49 → +45 % | (Abschwächung aus 14c-5 bleibt) |
| 7, 11 | Funkenfaust | Schaden | 8/12/18/26 | 7/11/16/23 | Boxer 95 / 85 → 93 / 85 %, Vampirbirne 93 / 83 → 94 / 77 %, Standardbirne 87 / 69 → 88 / 67 %; reicht nicht, eine zweite Stufe (etwa -20 %) erst nach den Runs | |
| 11 | Startwaffen Lavalampe | Liste | Taschenlampenstrahl, Blitzwerfer, Voodoo-Nadel, Kristallstab | Lötkolben statt Taschenlampenstrahl | 74 / 23 → 71 / 41 % | R (Tausch Phase 15) |
| 11 | Startwaffen Smartbulb | Liste | Funkenpistole, Leuchtrakete, Laserpointer | Funkensieb statt Leuchtrakete | 73 / 8 → 78 / 14 % | R (Tausch Phase 15) |
| 11 | Startwaffen Spiegelkugel | Liste | Prisma, Funkenpistole, Laserpointer | Glasscherbe statt Funkenpistole | 75 / 19 → 75 / 29 % | R (Tausch Phase 15) |
| 11 | Startwaffen Gewächshauslampe | Liste | Dornenranke, Kabelpeitsche, Heilstrahl | Ast statt Kabelpeitsche | Kabelpeitsche 68 / 9 → Ast 73 / 15 % | R (Tausch Phase 15) |
| 11 | Startwaffen Blitzlicht, Boxer, Standardbirne, Lichterkette, Neonröhre | Liste | – | unverändert | mit dem schnelleren Lampenhammer ist der Tausch beim Blitzlicht richtig; Ast bzw. Kabelpeitsche liegen bei den anderen gleichauf | (geprüft, keine Rücknahme) |
| 4 | Smartbulb | Schaden % | -15 | 0 | 44 / 2 / 0 → 79 / 20 / 5 % (mit Pistole und Liste) | R (14c-5) |
| 4 | Nachtlicht | Schaden % | -15 | 0 | 60 / 11 / 2 → 72 / 17 / 9 % | R (14c-5) |
| 4 | Halogenstrahler | Schaden % | +30 | +40 | 35 / 2 / 1 → 60 / 7 / 1 % | |
| 4 | Discokugel | Angriffstempo % | -40 | -25 | 59 / 14 / 3 → 70 / 25 / 7 % | R teilweise (14c-5) |
| 4 | Stroboskop | Blitz alle | 10 s | 8 s | 48 / 3 / 1 → 55 / 4 / 1 %; reicht nicht, weiterer Hebel nach den Runs | |
| 4 | Irrlicht, LED-Schütze, Lichterkette, Gewächshauslampe | – | – | über die Waffen | Irrlicht 45 / 6 → 67 / 17 %, LED 59 / 6 → 70 / 8 %, Lichterkette 52 / 8 → 60 / 10 %, Gewächshauslampe 62 / 10 → 61 / 13 % | |
| 6 | Zündkerze | Brandschaden % | +50 | +30 | 92 / 75 / 56 → 93 / 75 / 57 %: wirkungslos, deshalb nicht übernehmen; anderer Hebel (Explosion beim brennenden Tod) nach den Runs | |
| 6 | Drohnenleuchte | Technik | +30 | +15 | 84 / 59 / 28 → 79 / 46 / 21 % | R teilweise (14c-5) |
| 12 | Batterie-Igel | Schaden | 10/15/22/32 | 8/12/18/26 | Wertung je 100 Funken +1,91 → +1,42 (Schnitt +1,3) | R (8d) |
| 12 | Lampenschirm-Schildkröte | Abklingzeit | 3,0/2,6/2,2/1,8 s | 2,5/2,15/1,8/1,5 s | +0,77 → +0,92, noch schwächster Begleiter | |
| 12 | Kondensator | Kills bis Ladung | 13 | 15 | +10 → +9 Punkte | R (8d) |
| 12 | Gleichrichter | Strom pro x % Angriffstempo | 5 | 6 | gezielter Build +19 → +16 Punkte, noch Ausreißer | |
| 12 | Flammenturm | Grundschaden | 2,0 | 1,8 | Taschenlampe +17 Punkte, weiter Ausreißer; stärkere Absenkung nach den Runs | |
| 12 | Schwungrad | – | pro 6 % Tempo | unverändert | gezielter Build +13 Punkte, im Rahmen | (Abschwächung aus 8d bleibt) |
| 3 | Sieg-Items | – | – | vorerst keine Änderung | Die „Fallen“ sind größtenteils Artefakte: Der Simulator rechnet Durchschlag und Abpraller aus Items nicht (Prismenlinse, Glasfaser gehen nur mit ihrem Schadensmalus ein), Werkstattkoffer und Zündspule wurden an Charakteren ohne Türme bzw. Brand getestet. Zuerst Durchschlag/Abpraller messen und mit passenden Builds testen. Blitzableiter (+1 Punkt) bleibt ein Kandidat. | |
| 2 | Schwierigkeitskurve | Zielwerte | – | Vorschlag S0 ~80 %, S3 ~50 %, S5 ~30 % | mit allen Vorschlägen (Mitte) 74 / 29 / 13 %; endgültige Ziele und Hebel nach den Runs | |

### Umsetzung der Balancing-Tabelle (27.12.2026)

Vom Spieler freigegeben und umgesetzt (Commit „Balancing: kalibrierter Simulator (Phase 16)“). Abweichungen von der Tabelle:
- **Tier-Faustregel** (T2/T3/T4 = T1 × 1,5 / 2,2 / 3,2, gerundet, Tier I ganzzahlig; Test `test_new_weapons.gd`) eingehalten, deshalb leicht gerundet: Kristallstab 12/18/26/38, Voodoo-Nadel 4/6/9/13, Taschenlampenstrahl 10/15/22/32, Lötkolben 9/14/20/29, Batterie-Schleuder 11/17/24/35, Funkenfaust 7/11/15/22 (höchstens ±4 % zur Tabelle).
- **Feuerzeugwerfer:** Tier I bleibt 2 (ganzzahlig), die Abschwächung (−14 % Schaden pro Sekunde) läuft über die Abklingzeit 0,25/0,23/0,21/0,20 → 0,29/0,27/0,25/0,23 s.
- Nicht übernommen (wie in der Tabelle vermerkt): Vampirbirne-HP-Verlust, Zündkerze-Brandschaden.
- Texte angepasst: Synergie-Hinweise (Smartbulb ohne Schadensmalus, Discokugel −25 %, Halogenstrahler +40 %, Drohnenleuchte +15 Technik, Lampenhammer 1,7 s), vier neue Hinweise für die zurückgetauschten Startwaffen, GDD Abschnitt 10.
- Kalibrierung: nachgemessene Treffer je Angriff der geänderten Waffen übernommen (Feuerzeugwerfer behält die Originalwerte, weil der Schaden je Treffer gleich blieb).

**Endstand** (kalibrierte Offensive, mittlere Verteidigung): Schnitt 74 / 29 / 12 % auf Spannung 0 / 3 / 5 (vorher 66 / 24 / 12 %). Größte Ausreißer weiterhin: Zündkerze 93 / 75 / 53 %, Blitzlicht 87 / 51 %; schwach Stroboskop 56 / 5 %, Halogenstrahler 61 / 7 %, LED-Schütze 69 / 8 %, Lichterkette 61 / 10 %.

**Vorhersage für die 4 Runs des Spielers auf dem neuen Stand** (Siegquote Mitte / Quadrat-Bot / Ausweich-Bot):

| Run | Spannung | Vorhersage |
|---|---|---|
| Standardbirne, Funkenpistole | 0 | 68 / 1 / 95 % |
| Standardbirne, Funkenfaust | 0 | 85 / 52 / 99 % |
| Glühfaden-Boxer, Funkenfaust | 3 | 85 / 25 / 100 % |
| LED-Schütze, Laserpointer | 3 | 12 / 0 / 91 % |

Nach den Runs: Verteidigung zwischen den Grenzen festlegen, dann Zielwerte #2 und die offenen Hebel (Funkenfaust Stufe 2, Zündkerze, Stroboskop, Flammenturm, Sieg-Items mit Durchschlag/Abprall im Simulator).

### Runs des Spielers, Verteidigung „Mensch“, Vorschläge (28.12.2026)

**Die 4 Runs** (Run-Historie, nur gelesen; Einschätzung des Spielers: Run 1 Shop-Pech, Run 3 und 4 unter Niveau gespielt):

| Run | Ergebnis | Vorhersage vorher (Mitte / Quadrat / Ausweichen) | Modell „Mensch“: Siegquote, Anteil der Runs, die so früh oder früher enden |
|---|---|---|---|
| Standardbirne, Funkenpistole, S0 | Tod in Welle 6 (Level 7, Begleiter Leuchtkäfer und Mini-Birne gekauft) | 68 / 1 / 95 % | 69 %, 4 % |
| Standardbirne, Funkenfaust, S0 | Tod im Boss, Welle 20 (Level 26, 5.167 Kills; Funkenfaust, Tesla-Spule, Kondensator) | 85 / 52 / 99 % | 52 %, 48 % |
| Glühfaden-Boxer, Funkenfaust, S3 | Tod in Welle 7 | 85 / 25 / 100 % | 33 %, 30 % |
| LED-Schütze, Laserpointer, S3 | Tod in Welle 11 (Level 13) | 12 / 0 / 91 % | 16 %, 66 % (Median des Modells Welle 9) |

**Einordnung zwischen den Bots** (Raster: Verteidigungsstufe t von Quadrat t = 0 bis Ausweichen t = 1, Trefferrate geometrisch, Druck-Exponent linear, dazu der Nahkampf-Faktor; je Zelle 150 Runs; Run 1, 3 und 4 als verzerrt gewertet: ein normaler Run wäre bis zu 4 Wellen später gescheitert, Gewicht 0,5):
- Ein einzelner Wert reicht nicht: Die Nahkampf-Runs passen nur zum Quadrat-Bot, der Fernkampf-Run nur zur Mitte. Erst ein höherer Nahkampf-Faktor erklärt alle vier. Plausibel: Die Bots laufen mit Nahkampfwaffen dieselben Wege wie mit Fernkampf, ein Mensch muss mit Nahkampf in die Gegner hinein.
- Bester Wert **t = 0,4 (Trefferrate 0,111, Exponent 0,86), Nahkampf-Faktor 2,0**; plausibles Band t 0,3–0,5 und Nahkampf 1,5–2,5 (Likelihood mindestens halb so groß wie beim besten Wert). Bei 4 Runs ist das eine grobe Einordnung; der Nahkampf-Faktor ist die größte Unsicherheit.
- Siegquote im Schnitt aller Charaktere mit diesem Modell (Stand vor den Vorschlägen): S0 / S3 / S5 = 59 / 20 / 7 % (Band 40–72 / 9–33 / 4–16 %).

**Run 1 und der Shop** (echte Angebotslogik `Shop`, 20.000 Runs, Shops nach Welle 1–4, grobe Funken 35/45/55/60 je Welle):

| Bis Welle 5 nie angeboten … | ohne Reroll | mit 1 Reroll je Shop |
|---|---|---|
| eine weitere Fernkampfwaffe | 1,6 % | 0,0 % |
| eine bezahlbare Fernkampfwaffe | 2,5 % | 0,1 % |
| eine bezahlbare Schusswaffe (Klasse der Funkenpistole) | 21 % | 4,5 % |
| eine zweite Funkenpistole (zum Kombinieren) | 65 % | 42 % |
| ein Item mit Tag Fernkampf/Reichweite/Schaden | 46 % | 20 % |
| zum Vergleich Funkenfaust: eine zweite Funkenfaust | 34 % | 11 % |

Keine zweite Fernkampfwaffe ist selten, kein passendes Angebot derselben Klasse kommt dagegen in etwa jedem fünften Run ohne Reroll vor. Run 1 liegt im Modell „Mensch“ unter den schlechtesten 4 % (Tod bis Welle 6); Pech und Käufe (zwei Begleiter statt Waffen) erklären das, ein grundsätzlicher Fehler der Funkenpistole folgt daraus nicht.

**Simulator-Korrektur:** Die Sonderwellen werden jetzt wie im Spiel gewürfelt (`CharacterSim._special_waves`, wie `WaveManager._roll_special_waves`): alle Wellenpaare (S4/S5 drei statt einem), je Paar Elite oder Horde (`horde_chance`, Horde = doppelte Gegnerzahl), Elites nur in Welle 11/12 mit 75 % HP. Vorher rechnete der Simulator nur das erste Paar und immer als Elite, S3–S5 waren dadurch zu leicht (Modell „Mensch“: S3 19 → 17 %, S5 7,5 → 5 %).

**Kurve und Hebel (#2)** (Modell „Mensch“, alle Charaktere, 60–100 Runs je Charakter; Tode je Welle in % aller Runs):
- Grundlinie 55 / 17 / 5 %. S0: Tode verteilt, Boss 11,5 % aller Runs. S3/S5: zwei Wände, Welle 3–6 (S3 28 % aller Runs) und Sonderwelle 11/12 (S3 20 %).
- Spawn-Intervalle wirken kaum (Wellen 2–6 x1,15 bzw. x1,25, Wellen 7–19 x1,1: +0–2 Punkte). In den mittleren Wellen liegt der Druck schon am Minimum; Tode entstehen durch Schaden je Treffer gegen HP und Heilung. Boss-HP −10 %: +2 Punkte auf S0.
- Wirksam: Gegnerschaden (x0,8: 70 / 33 / 11 %, x0,75: 74 / 33 / 10 %), dazu für S3/S5 HP-Zuschlag je Stufe, Elite-HP und Hordechance.
- Welle 3 ist zum Teil ein Modell-Artefakt: Der Simulator-Build bekommt die zweite Waffe erst in Welle 4, echte Spieler kaufen meist früher (Shop-Studie).

**Offene Punkte, Befunde** (Modell „Mensch“ mit dem Paket für #2):
- **Zündkerze** bleibt der Ausreißer (92 / 86 / 74 %). Effekte einzeln abgeschaltet (Brandschaden +50 %, Brandausbreitung, Brand bei Treffer 10 %, Explosion) ändern S3 kaum (87 → 79–86 %), ebenso −30 % Schaden pro Sekunde an Feuerzeugwerfer und Blitzwerfer (87 → 82 %). Die Standardbirne mit Feuerzeugwerfer erreicht ebenfalls 92 / 88 / 61 %. Ursache ist das Brand-Modell: bis zu 25 Gegner brennen gleichzeitig, unabhängig davon, wie schnell sie sterben; Brand ist der einzige nicht im Spiel kalibrierte Schadensteil (die Feldmessung hat ihn herausgerechnet). Erst Brand im echten Spiel messen, dann entscheiden. Das gilt auch für Flammenturm und Zündspule.
- **Funkenfaust:** Faust-Charaktere liegen jetzt unter dem Schnitt (Boxer 61 / 33 / 22 % gegen 79 / 46 / 24 %). Die alten Werte 8/12/18/26 brächten nur +0–3 Punkte.
- **Halogenstrahler:** Mit Leuchtrakete oder Taschenlampenstrahl im Schnitt, mit Lampenhammer 40 / 1 / 0 %. Der Lampenhammer-Start hängt am Nahkampf-Faktor (#11).
- **Sieg-Items:** Durchschlag und Abpraller im echten Spiel gemessen (`sim_check -- field` mit `--set`, Funkenpistole und Laserpointer, Wellen 3/8/13/18). +1 Durchschlag: Treffer je Angriff +9 % (Funkenpistole) bzw. +33 % (Laserpointer); +1 Abpraller: +15 % bzw. +54 %. Mit −8 % (Glasfaser) bzw. −15 % (Prismenlinse) Schaden bleibt die Funkenpistole bei etwa ±0. Der Simulator rechnet Durchschlag und Abpraller aus Items weiter nicht; Werkstattkoffer und Zündspule wirken nur in Turm- bzw. Brand-Builds, die der Item-Vergleich nicht abdeckt.
- **Neu aufgefallen:** Taschenlampe 54 / 18 / 5 %, Vampirbirne 57 / 20 / 6 %, Gewächshauslampe S5 8 %.

**Vorschläge** (Wirkung im Modell „Mensch“, S0 / S3 / S5; Charakterwerte mit Startwaffe nach Zufall aus der Liste, 100 Runs):

| Nr. | Bereich | Wert | alt | neu | Wirkung |
|---|---|---|---|---|---|
| – | Simulator | Verteidigung Standard | Mitte 0,120 / 1,50 / 1,30 | „Mensch“ 0,111 / 0,86 / 2,0 (Eintrag `human` in `sim_calibration.tres`) | Schnitt 74 / 29 / 12 → 59 / 20 / 7 % (Stand vor den Vorschlägen) |
| 2 | Zielwerte | Siegquote | Vorschlag 80 / 50 / 30 % (Modell Mitte) | 80 / 45 / 25 % (Modell „Mensch“) | Paket: 79 / 46 / 24 % (Band 63–86 / 28–59 / 10–34 %) |
| 2 | Zielwerte | Verlauf | – | Tode in Welle 1–5 höchstens 3 % (S0) bzw. 10 % (S3); Sonderwelle 11/12 höchstens 16 % der S3-Runs; Boss 30–50 % der Niederlagen auf S0 | Paket: 2,6 % / 8,7 %; 15,4 %; 40 % |
| 2 | Gegner | Schaden (Kontakt und Projektil, Grundwert und Zuwachs je Welle, alle Gegner inkl. Elites und Bosse) | x1 | x0,75 | allein: 55 / 17 / 5 → 74 / 33 / 10 % |
| 2 | Spannung 1–5 | HP-Zuschlag je Stufe | +8 % (S3 24, S5 40) | +6 % (S3 18, S5 30); Schaden-Zuschlag bleibt +8 % | im Paket S3 +4, S5 +2 |
| 2 | Elites | HP pro Welle | 750 | 600 | im Paket mit Hordechance S3 +1, S5 +1 |
| 2 | Spannung 1–5 | Hordechance der Sonderwellen | 40 % | 25 % (Endlos unverändert) | siehe Elites |
| 2 | Wellen | Spawn-Intervalle, Boss-HP | – | unverändert | getestet, kaum Wirkung (+0–2) |
| 11 | Funkenfaust | Stufe 2 | geplant etwa −20 % | entfällt; Stufe 1 bleibt bis zu weiteren Nahkampf-Runs | Boxer 61 / 33 / 22 % |
| 6 | Zündkerze | – | – | vorerst keine Änderung; zuerst Brand im echten Spiel messen | 92 / 86 / 74 % |
| 4 | Blitzlicht | – | – | keine Änderung | 70 / 41 / 18 % |
| 4 | Stroboskop | Blitz alle / Einfrieren | 8 s / 1,0 s | 6 s / 1,5 s | 76 / 33 / 5 → 85 / 46 / 20 % |
| 4 | Halogenstrahler | Schaden / Zusatzgegner / Ausweichen | +40 / +25 / −10 % | +50 / +10 / −5 % | 58 / 20 / 3 → 64 / 28 / 12 %; Lampenhammer-Start bleibt Falle (#11) |
| 4 | LED-Schütze | – | – | keine Änderung | 89 / 49 / 19 % |
| 4 | Lichterkette | Schaden je Waffe | −5 % | −4 % | 80 / 39 / 14 → 85 / 52 / 14 % (−3 %: 89 / 62 / 21 %, zu viel) |
| 12 | Flammenturm | – | 1,8 | vorerst keine Änderung; mit der Brand-Messung | je 100 Funken +2,8 Punkte, im Rahmen der starken Items; bei der Taschenlampe +6 je 100 Funken |
| 3 | Glasfaser | Schaden | −8 % | 0 | Spiel: +9 % (Pistole) bis +33 % (Laserpointer) Treffer |
| 3 | Prismenlinse | Schaden | −15 % | −5 % | Spiel: Pistole etwa +10 %, Laserpointer etwa +46 % Schaden |
| 3 | Werkstattkoffer | Angriffstempo | −8 % | 0 | Item-Vergleich −4 → 0 Punkte (ohne Türme) |
| 3 | Zündspule | Angriffstempo | −5 % | 0 | −2 → 0 Punkte (ohne Brand-Build) |
| 3 | Discosplitter | Lebensraub | −2 | 0 | +1 → +8 Punkte |
| 3 | Geisterkerze | Chance / Rüstung | 25 % / −1 | 35 % / 0 | +1 → +6 Punkte |
| 3 | Blitzableiter | Chance bei erlittenem Treffer | 50 % | 100 % | +0 → +2 Punkte; bleibt schwach, Auslöser-Umbau als nächster Schritt |

Rohdaten und das Auswertungs-Skript liegen im Scratchpad der Sitzung; das Skript kann bei Bedarf als Werkzeug-Modus übernommen werden (Raster der Verteidigung, Kurve je Welle, Shop-Studie).

Entscheidung des Spielers (28.12.): W1, W4, W6, W7 (Blitzwerfer 0,80 s), L1 und V1 umgesetzt (Daten, Hinweis-Texte, GDD, Tests). W2, W3, W5 in kleineren Schritten: keine Kombination über 90 / 60 / 35 %, lieber leicht unter dem Ziel (Nahkampf-Faktor 2,0 unbestätigt). Dazu Korrektur für Drohnenleuchte/Funkenpistole (95 / 76 / 47 %) vorschlagen, dann Schnitt aller Charaktere; liegt er deutlich über 80 / 45 / 25 %, globalen Hebel vorschlagen statt Waffen wieder abzuschwächen.

### Umsetzung der Vorschläge (28.12.2026)

Vom Spieler freigegeben und umgesetzt (Commit „Balancing: Schwierigkeitskurve und Modell Mensch (Phase 16)“), alle Zeilen der Tabelle wie vorgeschlagen:
- Simulator: Standard-Verteidigung `human` (0,111 / 0,86 / 2,0) in `sim_calibration.tres`, `CharacterSim.DEFAULT_DEFENSE_BOT`; `--bot square|evasive|mid` wählt die Grenzen bzw. die alten Werte.
- Gegnerschaden x0,75 in allen 17 Gegnerdaten (Kontakt und Projektil, Grundwert und Zuwachs; Treffer werden weiter gerundet, mindestens 1). Spannung: HP-Zuschlag +6 % je Stufe, Hordechance 25 %. Elites 600 HP pro Welle.
- Stroboskop 6 s / 1,5 s, Halogenstrahler +50 / +10 / −5 %, Lichterkette −4 % je Waffe. Glasfaser, Werkstattkoffer, Zündspule und Discosplitter ohne Nachteil, Geisterkerze 35 % ohne Rüstungsmalus, Prismenlinse −5 %, Blitzableiter 100 %.
- Texte: Synergie-Hinweise Lichterkette und Halogenstrahler, Beschreibungen Spannung 1–5 (HP und Schaden getrennt), GDD Abschnitte 2, 9, 10, 11. Tests auf die neuen Werte angepasst.
- Gegenprobe ohne Overrides (`balance_sim -- <S> --characters --runs 100`): Schnitt 79 / 46 / 24 % auf S0 / S3 / S5.

### Brand-Messung (28.12.2026)

Neu: `tools/sim_check.tscn -- burn [spannung=N] [--apply]` misst mit echtem Charakter und Simulator-Build in den Wellen 3/8/13/18 den Schaden je Quelle (Direkttreffer der Waffe, Brand, Bei Kill, Turm) und vergleicht mit den Modell-Anteilen von `CharacterSim._offense`. Fälle: Standardbirne/Feuerzeugwerfer, Zündkerze/Feuerzeugwerfer, Zündkerze/Blitzwerfer, Standardbirne/Funkenpistole + 3 Flammentürme, Taschenlampe/Taschenlampenstrahl + 3 Flammentürme. Dafür neues Signal `Events.enemy_burn_damaged` (Brand-Ticks zusätzlich zu `enemy_damaged`). `SimCalibration` hat die Felder `burn` und `burning_kill` (Faktor je Welle, `factor_for`, linear zwischen den Messwellen). `CharacterSim._offense` skaliert damit den Brand-Anteil und den Anteil brennender Gegner (Explosion bei Kill und andere Effekte nur auf brennende Gegner); der Bosskampf (Einzelziel) bleibt ungekürzt. `--apply` multipliziert die gespeicherten Faktoren mit der neuen Messung, eine zweite Messung verfeinert also.

Erster Lauf (Spannung 0, Türme noch nicht gebaut, absolute DPS):
- Brand im Spiel 1–8 % des Schadens, im Modell 13–38 %. Direkte Treffer töten meist vor dem ersten Tick. Zündkerze/Blitzwerfer: Brand praktisch 0.
- Explosion der Zündkerze (Bei Kill) im Spiel 7–8 % des Schadens, im Modell 20–24 %.
- In lockeren Wellen macht ein Build nur so viel Schaden, wie Gegner-HP da ist (Modell-Waffenschaden bis 2x über dem Spiel). Deshalb rechnen die Faktoren jetzt über den Anteil am Gesamtschaden (`_share_factor`).
- Fix danach: Turm-Items müssen auch in `GameState.items` (`GameState.add_item`), sonst baut der `TowerBuilder` nichts.

Läufe auf Spannung 0 und 3 (Faktor = Anteil im Spiel / Anteil im Modell, Median über die Fälle):

| Welle | 3 | 8 | 13 | 18 |
|---|---|---|---|---|
| Brand, Spannung 0 | 0,07 | 0,02 | 0,16 | 0,12 |
| Brand, Spannung 3 | 0,11 | 0,09 | 0,15 | 0,18 |
| Explosion bei Kill, Spannung 0 | 0,37 | 0,13 | 0,17 | 0,16 |
| Explosion bei Kill, Spannung 3 | 0,93 | 0,30 | 0,27 | 0,17 |
| **eingetragen** (Median über beide Spannungen) Brand | 0,10 | 0,09 | 0,16 | 0,15 |
| **eingetragen** Explosion bei Kill | 0,58 | 0,23 | 0,17 | 0,17 |

- Ursache ist kein Fehler: Der erste Brand-Tick kommt erst nach `burn_interval` = 1 s, die meisten Gegner sterben vorher an den Direkttreffern. Das Modell nahm 25 gleichzeitig brennende Gegner an. Brand wird bei Zündkerze/Blitzwerfer gesetzt (Herkunft `character/zuendkerze` vorhanden), tickt aber fast nie.
- Spannung 0 streut stärker (Gegner sterben schneller), deshalb der gemeinsame Median. Die Explosion bei Kill hat nur 4 Fälle (Zündkerze) und ist unsicherer.
- Flammenturm-Direktschaden: Modell zu hoch, Faktor 0,33–1,2, in späten Wellen meist 0,4–0,7. Dafür gibt es noch keinen eigenen Faktor; bei der Bewertung des Flammenturms beachten.

Kontrollmessung mit den eingetragenen Faktoren (Restfaktor = Spiel / Modell, Median über die Fälle):

| Welle | 3 | 8 | 13 | 18 |
|---|---|---|---|---|
| Brand, Spannung 0 / 3 | 0,3 / 1,1 | 1,1 / 1,3 | 0,75 / 0,8 | 0,7 / 0,7 |
| Explosion bei Kill, Spannung 0 / 3 | 0,3 / 0,8 | 0,3 / 0,5 | 0,5 / 0,8 | 0,8 / 0,8 |

- Im Mittel passt das Modell ab Welle 8 (Brand 0,7–1,3). Eine zweite Verfeinerung lohnt nicht, sie liegt im Rauschen; die Faktoren bleiben wie eingetragen.
- Je Build bleibt eine große Streuung, die ein Faktor je Welle nicht abbilden kann: Wie viel Brand tickt, hängt davon ab, wie schnell der Build tötet. Turm-Builds (Flammenturm brennt, tötet aber langsam): Modell ×1,3–2,2 zu niedrig. Zündkerze/Feuerzeugwerfer: 0,4–1,2 (Explosion 0,6–1,7), also passend. Zündkerze/Blitzwerfer: 0,03–0,2 (Explosion fast 0), Modell zu hoch.
- Für die Mechanik-Varianten heißt das: Ergebnisse für Turm- und Blitz-Builds mit dieser Unsicherheit lesen und die vielversprechendste Variante im echten Spiel nachmessen.

### Brand-Mechanik: Varianten und Vorschlag (28.12.2026, wartet auf OK)

Auftrag: zuerst die Mechanik selbst prüfen, dann Werte; Ziel Brand-Charaktere 80 / 45 / 25 %, Brand als spürbarer Teil des Schadens.

Umgesetzt (alles standardmäßig aus, Spiel unverändert):
- `CombatConfig`: `burn_first_tick_immediate` (a), `burn_tick_split` (b, Teil-Ticks bei gleichem Gesamtschaden, Rundungsrest wird mitgezählt), `burn_jump_on_death` (c, Rest springt auf den nächsten nicht brennenden Gegner im Ausbreitungsradius). Zugriff über `BurnRules.config`, damit Mess- und Simulator-Läufe Varianten setzen können (`--set res://data/config/combat_config.tres:burn_first_tick_immediate=true`).
- Bei a tickt nur direktes Anzünden sofort; Ausbreitung und Überspringen warten. Erste Messung ohne diese Regel: Zündkerze-Ausbreitung (2) lief als Flächenbrand in wenigen Frames durch die ganze Gruppe (Brand in Welle 18 x9).
- `WeaponTierStats.burn_scalings` (Brand der Waffen mit Stat-Skalierung wie beim Flammenturm, leer = fester Wert).
- Simulator: Überlebensmodell für angezündete Gegner (`CharacterSim.burn_outcome`, `burn_survival`). Aus den Messungen heute (`burn`) und mit a (`burn_immediate`, `burning_kill_immediate`) trennt es den Anteil der Anzündungen, deren Gegner am anzündenden Treffer stirbt (70–85 %), von der Restlebensdauer der übrigen (etwa 2,5–5 s). Beide Messungen gibt es genau wieder.
- `balance_sim -- --burn-variants` (Varianten x Brand-Quellen), Paar-Modus mit Brand-/Explosionsanteil, `--set` für Dictionary-Einträge, bool und StringName.

Ergebnisse:
- Simulator, Variante allein (Spannung 3, Brand / Explosion): Zündkerze heute 10 / 7 %, a 13 / 12 %, b 11 / 7 %, c 15 / 11 %. Andere Quellen +1–2 Punkte. Die Mechanik allein reicht nicht: Die meisten angezündeten Gegner sterben am Treffer selbst.
- Gemessen a (Spannung 3, Welle 18): Zündkerze/Feuerzeugwerfer Brand 36 -> 86, Explosion 66 -> 97; Blitzwerfer 3 -> 21; Feuerzeugwerfer ohne Zündkerze 5 -> 18; Flammenturm kaum.
- Warum die Zündkerze zu stark ist (heute 91 / 77 / 58 %): Sie tötet 2–3x schneller als nötig, Druck liegt dann am Minimum, sie wird kaum getroffen. Kleine Schadensänderungen bewegen die Siegquote nicht; Grundschaden ist ab der Run-Mitte unwichtig, weil der Schaden mit Elementar skaliert und der Waffen-Brand fest ist.
- Vorschlag (a + Feuerzeugwerfer Brand +0,3 Elementar je Tick, Direkt 0,4 -> 0,3 Elementar + Zündkerze Schaden -50 %), im echten Spiel nachgemessen (Spannung 3): Zündkerze/Feuerzeugwerfer Brand 23 % / Explosion 12 % (Welle 13), 20 % / 12 % (Welle 18); Modell dort ±30 % genau, beim Blitzwerfer Brand 2x zu hoch.
- Simulator mit Vorschlag: Zündkerze 83 / 44 / 31 % (Feuerzeugwerfer 83 / 58 / 30, Blitzwerfer 78 / 37 / 21), Standardbirne/Feuerzeugwerfer 91 / 82 / 53 %, Lötkolben, Flammenturm unverändert, Zündspule mit Zündkerze 83 / 61 / 32 %, Kronleuchter unverändert (Feuerball ist eine Explosion ohne Brand).

Entscheidung des Spielers (28.12.): 1 (erster Tick sofort) und 2 (Feuerzeugwerfer-Brand +0,3 Strom je Tick) umgesetzt, inkl. Tooltip (Skalierung), Lexikon-Text Brand, GDD. 3 und 4 noch nicht: Zuerst den Feuerzeugwerfer selbst abschwächen, bis die Standardbirne damit etwa im Schnitt ihrer anderen Startwaffen liegt (z. B. über die Abklingzeit, Brand-Chance oder -Skalierung etwas höher), dann den kleinsten Zündkerze-Malus für den Zielbereich suchen; neue Tabelle mit allen Brand-Quellen zeigen. Lötkolben und Flammenturm beim Taschenlampen-Vorschlag.

Neuer Vorschlag 3 und 4 (Simulator, 150 Runs, wartet auf OK):
- Vergleich Standardbirne mit ihren Startwaffen: Funkenpistole 87 / 49 / 17 %, Glasscherbe 71 / 13 / 5 %, Kabelpeitsche 56 / 8 / 1 %, Funkenfaust 79 / 37 / 8 %, Schnitt 73 / 27 / 8 % (selbst unter dem Ziel). Mit Feuerzeugwerfer (nach 1+2) 93 / 85 / 57 %.
- Feuerzeugwerfer-Versuche (Standardbirne / Zündkerze mit Feuerzeugwerfer): Abklingzeit x1,25 75 / 41 (S3/S5), x1,5 63 / 33, x1,75 49 / 25, x2 mit Brandchance 30 % und Brand +0,5 Strom 85 / 45 / 18 % (etwa Funkenpistole), x2,5 ebenso 77 / 28 / 9 % (etwa Schnitt). Brandchance und Brand-Skalierung allein ändern die Siegquote kaum, heben aber den Brand-Anteil.
- 3 neu: Feuerzeugwerfer Abklingzeit 0,29/0,27/0,25/0,23 -> 0,58/0,54/0,50/0,46 s, Brandchance 20 -> 30 %, Brand +0,3 -> +0,5 Strom.
- 4 neu: Zündkerze Schaden -35 % (kleinster Malus im Ziel; -30 %: 80 / 52 / 25, -35 %: 78 / 47 / 23 im Schnitt der Paare).
- Alle Brand-Quellen mit dem Vorschlag (vorher -> nachher, S0 / S3 / S5, Brand / Explosion S3): Zündkerze 93 / 79 / 57, 15 / 12 % -> 81 / 42 / 21, 20 / 13 %; Zündkerze+Feuerzeugwerfer 94 / 83 / 63 -> 74 / 43 / 20 (Brand 27 %, Explosion 17 %); Zündkerze+Blitzwerfer 91 / 75 / 46 -> 82 / 51 / 26; Standardbirne+Feuerzeugwerfer 93 / 85 / 57 -> 85 / 45 / 18 (Brand 5 -> 8 %); Zündspule mit Zündkerze 94 / 83 / 65 -> 75 / 49 / 25, mit Standardbirne 94 / 87 / 59 -> 89 / 53 / 24; Lötkolben, Flammenturm, Kronleuchter kaum verändert (nur über den Feuerzeugwerfer im Waffenpool).

Entscheidung des Spielers (28.12.): 3 und 4 umgesetzt (Feuerzeugwerfer Abklingzeit x2 = 0,58 / 0,53 / 0,49 / 0,45 s, Brand-Chance 30 %, Brand +0,5 x Strom; Zündkerze Schaden -35 % als eigener Modifikator, gilt nicht für den Brand der Waffen). Nachmessung im Spiel (Spannung 3): Zündkerze/Feuerzeugwerfer Welle 13 Brand 29 %, Explosion 17 %; Welle 18 Brand 23 %, Explosion 17 %; Modellfaktor etwa 0,8–1,2. Standardbirne/Feuerzeugwerfer Brand 12–13 %. Blitzwerfer: Modell überschätzt den Brand (etwa 0,3).

### Flammenzunge des Feuerzeugwerfers (28.12.2026)

Nur Optik, keine Wertänderung. `WeaponData.flame_tongue` schaltet für die Waffe eine `FlameTongue` (`scenes/weapons/flame_tongue.gd`, Werte in `data/config/flame_tongue_config.tres`) ein: zwei Kegel (außen und Kern) in Richtung des aktuellen Ziels, Länge = tatsächliche Reichweite (`get_range()`, mit Stats), Breite = Streuung (30°), additiv und unbeleuchtet (die Arena ist abgedunkelt). Sichtbar, solange ein Ziel in Reichweite ist, Einblenden 0,08 s, Ausblenden 0,15 s, leichtes Flackern. „Effekte reduzieren“: Deckkraft x0,45, kein Flackern. Die Flammen-Projektile wachsen beim Flug von x1,25 auf x1,8 (nur Grafik, Trefferzone unverändert).

- Frames mit Ziel in Reichweite ohne sichtbare Flamme (Welle 3): 1 Waffe 52 % -> 0 %, 3 Waffen 9 % -> 0 %, 3 Waffen mit „Effekte reduzieren“ 0 %.
- Performance: 6 Feuerzeugwerfer plus Spiegelbild (12 Zungen), 100 Gegner, je 3 Läufe abwechselnd: mit Zunge etwa 119 FPS, ohne etwa 131 FPS (Streuung ±30 %, alle Läufe über 100 FPS).

### Vorschläge Taschenlampe und Vampirbirne (28.12.2026, wartet auf OK)

Ausgangslage (Modell „Mensch“, 100–150 Runs, S0 / S3 / S5): Taschenlampe 46 / 9 / 0 % (schwächster Charakter; Schraubenzieher 35 / 10 / 1, Lötkolben 45 / 4 / 1), Vampirbirne 57 / 20 / 6 % (Glasscherbe 53 / 6 / 1, Kabelpeitsche 33 / 1 / 0, Funkenfaust 89 / 50 / 10). `--try` rechnet jetzt auch Spannung 5.

Taschenlampe: Kleine Stat-Boni bringen wenig (+20 Technik +6 / +3, Technik-Modifikationen +50 % statt +25 % +2 / +1). Engpass sind die Sonderwelle 11 (DPS-Verhältnis fällt auf 1,1) und der Lötkolben, der ihre Technik nicht nutzt.

| Nr. | Bereich | Wert | alt | neu | Wirkung |
|---|---|---|---|---|---|
| T1 | Lötkolben (alle Tiers) | Skalierung | 100 % Strom | 100 % Strom + 100 % Technik | Taschenlampe 46 / 9 / 0 -> 65 / 25 / 9 %; Lavalampe mit Lötkolben unverändert (Technik-Modifikationen -100 %); übrige Charaktere S3: Drohnenleuchte +5, sonst ±2 |
| T2 | Taschenlampe | Technik / Rüstung | +20 / 0 | +30 / +3 | mit T1: 82 / 47 / 21 % (Schraubenzieher 76 / 47 / 9, Lötkolben 78 / 57 / 23) |
| – | Flammenturm | – | 1,8 | keine Änderung | Taschenlampe +2,8 je 100 Funken (Schnitt aller Türme +1,5); fast ganz aus dem Brand, Direktschaden auf das gemessene Niveau (1,0) ändert nichts; Turm-Brand wird im Modell eher unterschätzt |

Vampirbirne: Sie stirbt meist in Welle 3, weil ihre Nahkampf-Starts in den Wellen 1–3 nur 11–17 DPS haben (DPS-Verhältnis 1,2–1,5). Ohne HP-Verlust: Glasscherbe S3 nur 18 %, der Verlust ist also nicht die Ursache. Jeder Charakter-Hebel (Lebensraub, Rüstung, Max HP, Angriffstempo) hebt vor allem die Funkenfaust (Lebensraub 20 %: 99 / 85 / 57 %); Glasscherbe und Kabelpeitsche bleiben Fallen, wie bei der Standardbirne.

| Nr. | Bereich | Wert | alt | neu | Wirkung |
|---|---|---|---|---|---|
| V1 | Vampirbirne | Angriffstempo / Rüstung | 0 / 0 | +15 % / +2 | 62 / 21 / 5 -> 81 / 43 / 22 % (Glasscherbe 87 / 37 / 10, Kabelpeitsche 73 / 13 / 4, Funkenfaust 97 / 79 / 54) |
| V2 | Glasscherbe, Kabelpeitsche | – | – | in der Startwaffen-Runde | Schaden x1,5 allein: Standardbirne Glasscherbe 13 -> 43 %, Kabelpeitsche 8 -> 25 % (S3); Vampirbirne nur 6 -> 21 % bzw. 1 -> 9 % |

Verworfen: Lebensraub 16 % + Rüstung +3 (Funkenfaust 99 / 84 / 58 %), nur Rüstung +3/+4 (Kabelpeitsche 7–9 % auf S3), HP-Verlust alle 6/8 s (+5 / +7 Punkte S3).

Entscheidung des Spielers (28.12.): T1 und T2 umgesetzt (Lötkolben +100 % Technik in allen Tiers; Taschenlampe +30 Technik, +3 Rüstung; Tipp-Texte, GDD, Test). Flammenturm bleibt. V1 nicht: Der Schnitt täuscht (Funkenfaust 97 / 79 / 54 %, Kabelpeitsche 13 % auf S3). Die Vampirbirne kommt in die Startwaffen-Runde: erst Glasscherbe, Kabelpeitsche und alle Kombinationen mehr als 20 Punkte unter der besten des Charakters reparieren, dann neu rechnen. Ziel: alle drei Startwaffen der Vampirbirne in 80 / 45 / 25 %, keine über 90 / 60 / 35 %; falls die Funkenfaust weiter herausragt, eigene Lösung vorschlagen (z. B. Lebensraub-Limit, Startwaffen-Liste).

### Startwaffen-Runde (28.12.2026, wartet auf OK)

`balance_sim -- --start-weapons` (150 Runs, S0 / S3 / S5, Fallen-Grenze jetzt 20 Punkte wie vom Spieler vorgegeben). Vorher 14 Fallen: Standardbirne–Glasscherbe/Kabelpeitsche, Boxer–Lampenhammer, Lavalampe–Lötkolben/Kristallstab, Halogenstrahler–Lampenhammer, Blitzlicht–Lampenhammer, Kronleuchter–Kristallstab/Taschenlampenstrahl (S5), Smartbulb–Funkensieb, Drohnenleuchte–Schraubenzieher, Vampirbirne–Glasscherbe/Kabelpeitsche, Spiegelkugel–Glasscherbe. Gemeinsamer Nenner: Nahkampf-Starts (Treffer je Angriff gemessen: Lampenhammer 0,44, Glasscherbe 0,8–1,0) und der Blitzwerfer als Ausreißer nach oben.

| Nr. | Waffe / Charakter | alt | neu (Tier-Faustregel) | Wirkung (S0 / S3 / S5, vorher -> nachher) |
|---|---|---|---|---|
| W1 | Glasscherbe Schaden | 6/9/13/19 | 9/14/20/29 | Standardbirne 71/13/5 -> 83/49/17, Spiegelkugel 70/23/8 -> 84/54/18, Neonröhre 71/21/8 -> 85/57/21, Blitzlicht 76/42/15 -> 85/60/24, Lichterkette 84/39/12 -> 91/63/31 |
| W2 | Kabelpeitsche Schaden / Abklingzeit | 10/15/22/32, 1,10 s | 18/27/40/58, 0,94/0,86/0,80/0,73 s | Standardbirne 56/8/1 -> 83/47/17 |
| W3 | Lampenhammer Schaden / Abklingzeit | 30/45/66/96, 1,70 s | 45/68/99/144, 1,19/1,09/1,01/0,93 s | Boxer 27/1/0 -> 94/50/15, Halogenstrahler 43/2/0 -> 95/59/25, Blitzlicht 57/7/0 -> 97/65/29 |
| W4 | Funkensieb Schaden | 6/9/13/19 | 11/17/24/35 | Smartbulb 56/10/1 -> 80/53/21 |
| W5 | Schraubenzieher Schaden / Abklingzeit | 12/18/26/38, 1,70 s | 17/26/37/54, 1,28/1,18/1,09/1,00 s | Drohnenleuchte 66/29/5 -> 75/45/10, Taschenlampe 76/47/9 -> 84/55/22 |
| W6 | Kristallstab Schaden | 12/18/26/38 | 15/23/33/48 | Lavalampe 77/40/14 -> 86/50/18, Kronleuchter 80/59/21 -> 88/64/26, Neonröhre 75/35/13 -> 87/47/20 |
| W7 | Blitzwerfer Abklingzeit (optional) | 0,70/0,64/0,60/0,55 s | 0,80/0,74/0,68/0,62 s | Lavalampe 92/78/47 -> 91/71/38, Kronleuchter 90/75/45 -> 87/73/37, Schwarzlicht 88/73/35 -> 86/63/33, Zündkerze 82/51/27 -> 79/45/20 |
| L1 | Lavalampe Startwaffen | Lötkolben, Blitzwerfer, Voodoo-Nadel, Kristallstab | Feuerzeugwerfer statt Lötkolben | 57/22/5 -> 87/57/27 (Lötkolben 150 % Strom brächte nur 69/33/12 und hebt die Taschenlampe über 60 % S3) |
| V1 | Vampirbirne | – | Präzise-Waffen +10 % Angriffstempo (Klassenbonus wie bei der Neonröhre) | Glasscherbe 53/4/1 -> 89/47/14, Kabelpeitsche 35/1/0 -> 91/59/19, Funkenfaust 87/53/11 (unverändert) |

Vampirbirne: S0 und S3 im Ziel, keine Startwaffe über 90 / 60 / 35 % (Kabelpeitsche S0 91 % knapp). Die Funkenfaust ragt nicht mehr heraus, eine Sonderlösung ist nicht nötig. S5 bleibt mit 11–19 % unter 25 %; +5 Max HP zusätzlich brächte 16–23 %, hebt aber die Kabelpeitsche auf 66 % S3. Varianten: Präzise +20 % Angriffstempo 92/62/25 bzw. 93/73/29 (zu viel), Rüstung +2 statt Klassenbonus hebt vor allem die Funkenfaust (91/63/25).

Restliche Fallen mit allen Vorschlägen (W1–W7, L1, V1): Boxer–Lampenhammer (S3 50 statt 71 %, Funkenfaust ist mit +50 % Angriffstempo für Unbewaffnet sein Kern), Lavalampe–Kristallstab (S3 50 statt 71 %), Lichterkette–Funkenpistole (41 statt 63 %, weil die Glasscherbe bei ihr jetzt stark ist), Drohnenleuchte–Schraubenzieher (45 statt 76 %; die Funkenpistole ist bei ihr mit 95 / 76 / 47 % der Ausreißer).

Charaktere (Zufalls-Startwaffe, 100 Runs; vorher = Stand vor T1/T2): Standardbirne 73/38/10 -> 86/56/20, Boxer 61/33/22 -> 96/62/34, Neonröhre 80/39/10 -> 85/49/22, Lavalampe 86/45/28 -> 89/60/38, Taschenlampe 46/9/0 -> 89/62/25, Halogenstrahler 64/28/11 -> 89/56/27, Blitzlicht 70/41/18 -> 85/63/31, Smartbulb 79/42/26 -> 93/64/33, Drohnenleuchte 78/58/28 -> 87/69/30, Vampirbirne 57/20/6 -> 87/55/18, Spiegelkugel 80/45/21 -> 90/53/27, Zündkerze 81/45/26 -> 81/43/24; ohne betroffene Startwaffe unverändert (LED-Schütze, Nachtlicht, Kerze, Irrlicht, Gewächshauslampe), der Shop-Effekt der Änderungen ist also klein. Der Schnitt steigt, weil die Fallen den Zufalls-Schnitt bisher nach unten gezogen haben.

**STOPP:** Tabelle dem Spieler gezeigt, Umsetzung erst nach OK.

### Startwaffen-Runde Teil 2 und globaler Hebel (28.12.2026, wartet auf OK)

Kleinere Schritte für Nahkampf (keine Kombination über 90 / 60 / 35 %, lieber leicht unter dem Ziel), Drohnenleuchte, danach Schnitt aller Charaktere und globaler Hebel. Werte nach Tier-Faustregel.

| Nr. | Bereich | alt | neu | Wirkung (S0 / S3 / S5) |
|---|---|---|---|---|
| W2 | Kabelpeitsche Schaden / Abklingzeit | 10/15/22/32, 1,10 s | 16/24/35/51, 0,94/0,86/0,80/0,73 s | Standardbirne 56/8/1 -> 79/42/14, Vampirbirne 35/1/0 -> 89/51/16 |
| W3 | Lampenhammer Schaden / Abklingzeit | 30/45/66/96, 1,70 s | 36/54/79/115, 1,36/1,25/1,16/1,06 s | Boxer 27/1/0 -> 78/14/1, Halogenstrahler 43/2/0 -> 85/23/1, Blitzlicht 57/7/0 -> 89/34/6 |
| W5 | Schraubenzieher Schaden / Abklingzeit | 12/18/26/38, 1,70 s | 14/21/31/45, 1,45/1,33/1,23/1,13 s | Taschenlampe 76/47/9 -> 79/50/17, Drohnenleuchte 66/29/5 -> 72/36/7 |
| D1 | Drohnenleuchte Startwaffen | Schraubenzieher, Funkenpistole | Batterie-Schleuder statt Funkenpistole | 95/76/47 -> 84/53/21; Schraubenzieher keine Falle mehr |
| G1 | Gegnerschaden je Spannung | 0/8/16/24/32/40 % | 8/16/24/32/35/38 % | Schnitt 85/50/21 -> 81/46/25 (gerechnet S0, S3, S5; S1, S2, S4 dazwischen) |

Geprüft und verworfen:
- Lampenhammer x1,3 / Abklingzeit x0,75: S0 93 % bei Halogenstrahler und Blitzlicht. Höhere Nahkampf-Skalierung (2,5 / 3,0) wirkt kaum, weil der Hammer früh stark und spät schwach ist.
- Drohnenleuchte mit Funkenpistole und Malus (Fern-Modifikationen -50/-100 %, Schaden -10 %, Fernkampf -3, Angriffstempo -10 %): bestenfalls 92/63/30, über der Grenze. Ihre Stärke sind die Drohnen. Laserpointer, Prisma und Taschenlampenstrahl als Tausch sind ebenfalls zu stark (92–96 % S0).
- Globaler Hebel: gleichmäßig +8 auf allen Stufen (81/46/19) senkt S5 unter das Ziel. Grundwert +8 mit +6 je Stufe (81/50/25), +10/+5 (80/51/26) und +12/+4 (79/52/28) lassen S3 zu leicht. Darum G1: bis S3 +8 je Stufe, danach +3.

Charaktere mit allem (W2, W3, W5, D1, G1), S0 / S3 / S5: Standardbirne 80/47/18, Boxer 79/36/24, Neonröhre 78/43/22, LED-Schütze 84/43/22, Lavalampe 87/56/40, Taschenlampe 83/52/25, Discokugel 83/51/43, Lichterkette 86/55/22, Halogenstrahler 78/34/19, Nachtlicht 83/48/22, Blitzlicht 80/48/24, Kerze 78/40/19, Irrlicht 75/32/14, Zündkerze 77/38/24, Kronleuchter 87/56/41, Schwarzlicht 88/58/41, Gewächshauslampe 75/33/8, Smartbulb 87/55/34, Drohnenleuchte 74/48/13, Stroboskop 83/44/22, Vampirbirne 82/43/18, Spiegelkugel 82/50/28.

Restliche Fallen (gerechnet ohne G1): Lampenhammer bei Boxer, Halogenstrahler und Blitzlicht (bewusst unter dem Ziel, Nahkampf-Faktor offen), Lavalampe–Kristallstab, Lichterkette–Funkenpistole. Über 90/60/35 lagen ohne G1 nur Kombinationen, die diese Runde nicht ändert (Boxer–Funkenfaust 91/71/43, Smartbulb–Funkenpistole/Laserpointer, Lavalampe–Blitzwerfer/Voodoo-Nadel, Kronleuchter, Schwarzlicht, Discokugel); mit G1 sinken sie. Danach auffällig: S5 stark bei Discokugel, Kronleuchter, Schwarzlicht, Lavalampe (40–43 %), schwach bei Gewächshauslampe (8 %), Drohnenleuchte (13 %), Irrlicht (14 %).

Nahkampf-Faktor bestätigen (Vorschlag für die 2 Runs des Spielers, beide Spannung 3): Glühfaden-Boxer mit Funkenfaust (reiner Nahkampf, Modell nach G1 etwa 79/36/24 für den Charakter) und Standardbirne mit Kabelpeitsche (nach W2: 79/42/14). Notieren: erreichte Welle, Todesursache, ob Sonderwelle 11/12.

Entscheidung des Spielers (28.12.): Variante mit dem kleinsten Abstand über alle drei Stufen, bei ähnlichem Ergebnis die einfachere Formel; Unterschiede unter 5 Punkten sind Rauschen. Gewählt: B (Grund +8, je Stufe +6: 8/14/20/26/32/38 %; Abstand 6 Punkte, E nur 4 Punkte besser auf S3 mit gestückelter Formel). Umgesetzt mit W2, W3, W5, D1 (Daten, Hinweis-Texte inkl. Lampenhammer 1,36 s, Spannungs-Beschreibungen, GDD, Tests).

**Abschluss-Tabelle** (echte Daten, `--characters`, 150 Runs, S0 / S3 / S5; Schnitt **80 / 48 / 22 %**):

| Charakter | Sieg | Charakter | Sieg |
|---|---|---|---|
| Standardbirne | 81 / 49 / 15 | Nachtlicht | 82 / 49 / 21 |
| Glühfaden-Boxer | 77 / 43 / 21 | Blitzlicht | 79 / 51 / 19 |
| Neonröhre | 79 / 44 / 19 | Kerze | 78 / 41 / 15 |
| LED-Schütze | 81 / 48 / 19 | Irrlicht | 71 / 35 / 11 |
| Lavalampe | 87 / 59 / 34 | Zündkerze | 75 / 39 / 21 |
| Taschenlampe | 79 / 48 / 24 | Kronleuchter | 87 / 59 / 33 |
| Discokugel | 83 / 55 / 36 | Schwarzlicht | 89 / 63 / 33 |
| Lichterkette | 83 / 51 / 21 | Gewächshauslampe | 73 / 34 / 9 |
| Halogenstrahler | 76 / 38 / 17 | Smartbulb | 87 / 60 / 31 |
| Drohnenleuchte | 69 / 49 / 15 | Stroboskop | 83 / 45 / 21 |
| Vampirbirne | 83 / 47 / 14 | Spiegelkugel | 83 / 50 / 25 |

Vampirbirne je Startwaffe (`--start-weapons`): siehe Startwaffen-Tabelle; alle drei unter 90 / 60 / 35 %.

Über 90 / 60 / 35 % (keine mit einer in Teil 2 geänderten Waffe; alle außer zwei lagen schon vorher darüber und sind durch G1 gesunken): Boxer–Funkenfaust 87/68/45, Lavalampe–Blitzwerfer 89/68/39, Lavalampe–Voodoo-Nadel 91/65/33, Discokugel–Funkenpistole 78/63/27, Discokugel–Prisma 75/61/27, Lichterkette–Glasscherbe 87/62/33 (W1, 2 Punkte drüber), Blitzlicht–Funkenfaust 79/62/33, Kronleuchter–Kristallstab 81/63/26 (W6, 3 Punkte drüber), Kronleuchter–Blitzwerfer 85/69/38, Schwarzlicht–Voodoo-Nadel 85/63/31, Schwarzlicht–Blitzwerfer 83/61/33, Smartbulb–Funkenpistole 91/63/30, Smartbulb–Laserpointer 91/64/33. Restliche Fallen: Lampenhammer bei Boxer, Halogenstrahler, Blitzlicht (bewusst unter dem Ziel bis zum Nahkampf-Faktor), Lichterkette–Funkenpistole.

### UI-Paket 3a/3b (28.12.2026)

a) Bilder in allen Listen, immer aus der Resource (`DataIcons`, `scripts/core/data_icons.gd`: Charakter = Porträt, Item/Achievement = Icon, sonst Textur), gesperrt als schwarze Silhouette wie im Lexikon:
- Lexikon (Raster und Details) und Achievements hatten schon zu jedem Eintrag ein Bild (geprüft: alle 201 Einträge der 8 Reiter), ebenso die Run-Statistik am Run-Ende.
- Statistik-Bildschirm: Reiter Charaktere (gesperrte als Silhouette, Lieblingswaffe mit Bild), Waffen/Items, Gegner (inkl. Elites und Bosse); Run-Historie: Listen-Schaltflächen mit Charakter-Porträt, Details mit Charakter und Startwaffe, stärkste Quellen mit Bild. Umsetzung als BBCode-Bild in den Tabellenzellen (`StatTable` unverändert).
- Admin-Menü: Auswahllisten für Charakter, Gegner, Waffen, Items, Begleiter, besessene Waffen/Items/Begleiter und Shop-Angebote mit Bild (höchstens 30 px).
- Gegner haben wie im Lexikon keinen Sperrzustand.

b) Shop: Kopfzeile im Stat-Panel mit Porträt und Name des eigenen Charakters; Tooltip bei Maus und Gamepad-Fokus (`TooltipText.character`) mit Stat-Modifikatoren und Besonderheiten über dieselben Textfunktionen wie das Lexikon (`TextFormat.describe_character_stats`, `character_special_lines`) und Fortschritt aufladender Effekte (Seelenglas, Kondensator: Kills bis zur Ladung). Passt in 1280 x 720 (Screenshots Irrlicht und Vampirbirne).

Tests: `tests/unit/test_ui_icons.gd` (Bildquelle, Silhouette, jede Resource hat ein Bild, Statistik-Tabellen, Run-Historie, Tooltip-Inhalt inkl. Seelenglas, Kopfzeile fokussierbar).


## Stufe 3: Grafik (28.12.2026)

### Erster Versuch: Stilfilter (verworfen)

### Stilstudie

Ausgangslage: Alle 200+ SVGs sind von Hand geschrieben und sehr einheitlich (Kontur `#2A1E2E` als eigene Ebene, Strich 3/4 px, keine `style`-Attribute, keine Filter). Nur `particle_dot`, `particle_shard`, `splat` und `floor_tile` haben keine Kontur. Heute wirkt der Stil sauber, aber dünn und „vektorig“: Alle Linien sind gleich stark, im Gewimmel verschwimmen die violetten Gegner auf dem dunklen Boden, und die Gegnerprojektile sind klein.

Vier Varianten, automatisch aus den vorhandenen Dateien erzeugt (Board `docs/art_study/stilstudie.png`, 2-fach auf dem abgedunkelten Arenaboden; Zeilen von oben nach unten):

| Variante | Idee | Eindruck |
|---|---|---|
| Heute | unverändert | sauber, aber dünne, gleich starke Linien |
| A „Kräftige Kontur“ | dunkle Silhouette unter der Figur, nach unten rechts versetzt (Schattenseite dicker), Innenlinien 15 % dünner: Linienhierarchie wie bei Tusche | deutlich „gezeichneter“, Figuren stehen fester auf dem Boden |
| B „Skizze“ | A + Konturen leicht neben der Farbe (Versatz/Drehung je Datei fest) | handgemacht, bei 1× aber kaum sichtbar und bei kleinen Motiven unruhig |
| C „Sticker“ | A + farbiger Außenrand in der Rollen-Akzentfarbe (Spieler/Waffen creme) | beste Lesbarkeit: Heiler grün, Buffer rot, Fernkampf orange, Sprinter türkis, Schwarm lavendel, Nahkampf ohne Rand |

### Werkzeugwahl

| Werkzeug | Vorteile | Nachteile | Urteil |
|---|---|---|---|
| **Python-Stilfilter `tools/art_style.py`** + Nachzeichnen von Hand | wirkt auf alle 200+ Dateien gleich, deterministisch, Farbe/Form bleiben, nur Standardbibliothek; Schlüsselmotive danach gezielt von Hand verbessern | echte Strichvariation (an- und abschwellende Linien) nur durch Nachzeichnen | **Empfehlung** |
| Godot-Outline-Shader | ein Shader für alles, zur Laufzeit umschaltbar | gleichmäßig dicker Rand ohne Handzeichnungs-Gefühl, kostet Leistung bei 200+ Gegnern, Portraits/UI nicht abgedeckt | nein |
| Alles neu zeichnen (Inkscape/Krita) | volle Kontrolle | Wochen Arbeit für 200+ Grafiken, Stil driftet zwischen Gruppen | nur für Schlüsselmotive |
| KI-Bildgenerierung | schnell | Rasterbilder statt SVG, uneinheitlich, Herkunft unklar | ausgeschlossen |

### Prototyp mit Vorher/Nachher

`docs/art_study/vorher_nachher.png` (Ausschnitt), volle Bilder `arena_vorher.png` / `arena_nachher.png`: gleiche Szene (Welle 4, fester Seed, Standardbirne), im Nachher alle Sprites zur Laufzeit gegen die Filter-Ausgabe getauscht (keine Datenänderung):
- Spieler, Waffen, Charaktere: Variante C mit cremefarbenem Rand; Gegner mit Rolle: C in der Akzentfarbe aus ART_STYLE.md; übrige Gegner, Effekte und Pickups: A.
- Lesbarkeit (#5 aus Stufe 1): Randdunkelheit heller (`darkness_color` 0,64 → 0,80, Rand gemessen etwa 25 % heller), Gegnerprojektile 35 % größer mit orangefarbenem Rand.

### Vorschlag für 4c (nach OK)

1. Filter fest in den Grafikablauf: Quell-SVGs bleiben, `tools/art_style.py --dir` schreibt den Stil; Rolle und Randfarbe pro Gegner aus einer kleinen Tabelle im Werkzeug (bzw. aus `EnemyData`), damit neue Gegner automatisch passen.
2. Gruppen: Spieler/Charaktere/Porträts → Gegner/Elites/Bosse → Waffen/Projektile/Effekte → Items/Pickups/Begleiter/Türme → UI- und Stat-Icons (`tools/make_stat_icons.py` im neuen Stil) → Boden. Je Gruppe Screenshot-Abgleich und Nachzeichnen der Motive, bei denen der Filter nicht trägt (z. B. Kolbengolem, sehr dünne Waffen).
3. `darkness_color` 0,80 und Projektilgröße in die Daten (`arena_config.tres`, Gegner-`.tres`), ART_STYLE.md um Linienhierarchie und Rand-Regel ergänzen.

Entscheidung des Spielers: zu nah am alten Look, Gegner kaum verändert, fast alle Gegner sind ein Kreis mit Augen. Behalten werden nur die hellere Randdunkelheit und die größeren Gegnerprojektile; die Figuren werden neu gestaltet.

### Zweiter Ansatz: Figuren neu gestalten (wartet auf OK)

**Werkzeug:** Python-Generator `tools/make_figures.py` mit Baukasten `tools/figure_kit.py` (nur Standardbibliothek), Ausgabe SVG. Begründung: SVGs bleiben in jeder Größe scharf (Spiel 1x, Lexikon, Porträts, Shop), passen in die bestehende Pipeline (Godot importiert SVG, `make_portraits.py` arbeitet darauf), sind per Skript reproduzierbar und brauchen keine Installation. Blender mit Toon-Shading verworfen: 3D-Look passt nicht zum flachen Cartoon-Stil, in 48–64 px werden gerenderte Details matschig, und jede Figur bräuchte ein 3D-Modell. Inkscape nicht nötig (keine Pfad-Booleans, Schattierung über clipPath).

Der Baukasten liefert:
- unregelmäßige Silhouetten (`blob` mit gezielten Ausbeulungen) und spitz zulaufende Pinselformen (`limb`/`stroke`) für Hörner, Tentakel, Beine, Fühler, Risse und Brauen,
- Kontur in zwei Stufen: Tusche-Silhouette aller Außenformen (4,2 px, leicht verzittert und nach unten rechts versetzt, dadurch außen dick und auf der Schattenseite dicker), Innenlinien 1,1–1,4 px,
- Schattierung je Form: Grundfarbe, Schattenseite (Halbmond unten rechts), Glanzlicht oben links, dazu ein weicher Bodenschatten (Ellipse mit Verlauf),
- Bausteine für Augen (Iris, Schlitzpupille, schiefe/böse Lider mit Braue, Augenringe, Glühen) und Mäuler (Zähne oben/unten, Fangzähne, Zunge),
- jedes Teil als eigene Gruppe (`body`, `eyes`, `mouth`, `arms`, `tentacles`, `wings` ...); mit `--parts` zusätzlich je Teil eine deckungsgleiche SVG (`art/proto/figures/parts/`), damit juice.gd später einzelne Teile animieren kann (Blinzeln, Wackeln).

**Prototyp (8 Figuren, `art/proto/figures/`, im Spiel noch nicht aktiv):**

| Figur | Silhouette und Details | Rollenfarbe in der Figur |
|---|---|---|
| Bulbro (Standardbirne) | Glaskolben mit sichtbarem Glühfaden und Haltedrähten, Glasreflexe (Streifen, Fenster, Punkt), Gewindesockel mit Rillen und Kontaktspitze, rotes Halstuch | warmes Gelb, Glühen |
| Schattenling | tropfender Kobold-Blob, zwei schiefe Hörner (eins geknickt), Krallenärmchen, Ruß-Flecken, Riss, irres Glubschauge + böses Auge, Zahngrinsen mit Zunge | Nahkampf: keine |
| Rammkäfer | breiter Panzer mit Mittelnaht, Nieten und Kratzern, sechs Beine, Kneifzangen, kleiner Kopf mit bösen roten Augen | türkises, angeknackstes Horn und Panzerstreifen |
| Rußspucker | dickbäuchiger Ofen mit Schornstein und Rauchwölkchen, aufgenietete Blechplatte, Ruß, müde-böse Augen mit Augenringen | glühendes Rundmaul, Glutrisse, orange Iris |
| Flackerer | schmaler schwebender Geist mit vier Tentakeln, Verbände mit Stichen, drei Augen | grüne Dochtflamme, grünes Pflaster-Kreuz, Heilfunke in der Hand |
| Motte | vier Flügel mit Augenflecken, Adern und Rissen, Pelzbrust, gestreifter Hinterleib, Federfühler, Facettenaugen, Fangzähnchen | Lavendel |
| Kolbengolem (Elite) | buckliger Steinkörper, Kolbenarme mit Bändern und Steinfäusten, Schulterpanzer mit Nieten, Glassplitter auf der anderen Schulter, Kabel, Bauchplatte, Helm mit Zacke, Hauer | goldene Glutrisse und Augen ohne Pupille |
| Der Dimmer (Boss) | geriffelter Drehregler-Rand, Skala mit hellerwerdenden Strichen, Zeigerhorn, zwei Hörner, fünf Augen, Zahnmaul mit Zunge, fünf Saugnapf-Tentakel, zwei Klauenarme, Risse | gelbes Zeigerhorn und Augen, violette Risse |

Spielgröße: alle Figuren in 1x geprüft (Übersicht Spalten 1–2 und Spielszene). Normale Gegner werden 15 % größer gezeichnet (`ENEMY_SCALE`), die Hitboxen (`collision_radius`) bleiben unverändert; Elite und Boss behalten ihre Größe.

**Bilder:** `docs/art_study/figuren_vorher_nachher.png` (je Figur: alt 1x, neu 1x, alt groß, neu groß), Spielszene Welle 8 mit vielen Gegnern in echter Größe `welle8_vorher.png` / `welle8_nachher.png`, Bosskampf `boss_vorher.png` / `boss_nachher.png` (Texturen für die Aufnahme zur Laufzeit getauscht).

**Übernommen aus dem ersten Versuch (freigegeben):** `darkness_color` 0,64 → 0,80 (`arena_config.tres`), Gegnerprojektil 28 → 38 px (`art/fx/enemy_projectile.svg`, Hitbox unverändert 9 px).

### Nachbesserungen am Prototyp (28.12.2026, wartet auf OK)

Rückmeldung des Spielers: Stil passt grundsätzlich (Dimmer, Kolbengolem, Rammkäfer, Motte, Bulbro sehr gut); vor der Serie drei Nachbesserungen.

1. **Silhouette in Spielgröße:** Schattenling neu als schmaler, nach oben spitz zulaufender Schattentropfen mit großen Sichelhörnern (Umriss wie ein Dreizack); Rußspucker neu als breiter, kantiger Ofen mit Deckplatte, vier Klauenfüßen, hohem Schornstein (seitlich versetzt, glühende Öffnung) und Rauchwolke, Maul als glühende Ofentür mit Gitterstäben. **Regel für alle weiteren Gegner:** Jeder Typ muss allein am Umriss (als schwarze Silhouette) erkennbar sein; Prüfung mit dem Silhouetten-Test-Bild aller Gegner in Spielgröße (`docs/art_study/silhouetten_neu.png`, oben 1x, unten 2x; zum Vergleich `silhouetten_alt.png`).
2. **Kontrast zum Boden:** Randlicht-Saum in hellem Violett (`#CDB8F7`) an der Oberseite jeder Form mit Kontur (Form minus nach unten rechts verschobene Form; Metall, Knochen und Glas ausgenommen), Glanzlichter heller (Deckkraft 0,55 → 0,82). Arena unverändert.
3. **Flackerer:** 40 % größer gezeichnet als früher (`HEALER_SCALE`, andere normale Gegner 15 %, Hitbox unverändert), Dochtflamme etwa doppelt so groß mit hellerem Kern und stärkerem Glühen, Pflaster-Kreuz und Heilfunke größer mit Glühen. Rollen-Akzente großflächiger: Rußspucker mit großer glühender Ofentür, Glutrissen, glühendem Schornstein und orangen Nieten.

Bilder neu: `figuren_vorher_nachher.png`, `silhouetten_neu.png`, `welle8_vorher.png` / `welle8_nachher.png`, `boss_vorher.png` / `boss_nachher.png`.

**STOPP:** Prototyp dem Spieler gezeigt. Nach OK: restliche Figuren (Gegner, Elites, Bosse, Charaktere, Porträts), dann Waffen, Items und UI in Gruppen; dabei Figuren aus `art/proto` an ihre Plätze übernehmen und `tools/art_style.py` entfernen.

## Stufe 4c: Grafik in Gruppen

Freigabe des Spielers (28.12.2026): restliche Figuren in Gruppen (übrige Gegner, Elites, Bosse, Charaktere und Porträts, dann Waffen, Items, Begleiter, Türme und UI), nach jeder Gruppe Silhouetten-Test, Vorher/Nachher und Spielszene, Commit, Push; Gruppen sofort im Spiel aktivieren. Ergänzungen: Spielfigur immer sichtbar (gilt für alle Charaktere, später alle Spieler im Koop); Teile-Ausgabe für leichte Animationen nutzen.

### Gruppe 1: Prototyp-Figuren im Spiel (28.12.2026)

- Bulbro (Standardbirne), Schattenling, Rammkäfer, Rußspucker, Flackerer, Motte, Kolbengolem, Der Dimmer aus `tools/make_figures.py` an ihren Plätzen (`art/enemies`, `art/characters`), Porträt neu (`make_portraits.py` passt jetzt die viewBox des Sprites ein).
- **Spieler immer sichtbar:** `ArenaConfig.player_z_index` = 3, der Spieler samt Waffen liegt über allen Gegnern (z 0) und unter den Projektilen (z 5), damit Treffer sichtbar bleiben. Gewählt statt einer durchscheinenden Kontur: einfacher, ohne Shader-Kosten, gilt automatisch für jeden Charakter (und später jeden Spieler). Bild: `docs/art_study/gruppe1_welle8_spieler_oben.png`.
- **Animation:** Der Generator erzeugt aus den Teilen ein Blinzel-Bild (Augen zu) und ein Wackel-Bild (z. B. Tentakel geneigt, Flügel geschlagen, Rauch gestiegen, Halstuch weht). `FigureAnimator` wechselt Grundbild und Wackel-Bild (0,32 s ± 25 % je Figur) und blinzelt alle 2,2–5,5 s für 0,13 s; eigener Zufall, beeinflusst keine Seeds. Eingefrorene Gegner stehen still. Felder `anim_frames`, `blink_texture` in `EnemyData`/`CharacterData`, Werte in `data/config/figure_anim_config.tres`.
- **Hitboxen unverändert:** neues Feld `EnemyData.hit_height` (Körpermitte über den Füßen, 0 = halbe Texturhöhe); der Generator trägt beim ersten Mal die halbe alte Texturhöhe ein.
- Werkzeug `tools/figure_scene.tscn` für die Spielszenen (Welle, Gegnerliste, Charakter), Tests `tests/unit/test_figures.gd`.

### Gruppe 2: übrige normale Gegner (28.12.2026)

| Figur | Silhouette und Details | Rollenfarbe |
|---|---|---|
| Brutsack | zugebundener Sack mit Zipfel und Kordel, sechs Stummelbeine, Warzen, Hängelider, Sabber | fünf glühende Eier in Fenstern |
| Funkendieb | dürrer Kobold mit Räubermaske (wehende Bänder), langen Spitzohren, Ringelschwanz | goldener Beutesack mit Münzen, fallende Funken |
| Helmmotte | dicke Pelzmotte mit verbeultem Topfhelm (Nieten, Sehschlitz mit glühenden Augen), Fühler durch den Helm, Stummelflügel mit Augenflecken | Lavendel |
| Hetzer | langgestreckter Vierbeiner, zurückgelegte Ohren, Glubschaugen, Zahnmaul mit hängender Zunge | Magenta-Streifen, Schwanzspitze, Iris |
| Rußschütze | kleiner Rußball mit spitzen Fledermausflügeln und Fliegerbrille | glühendes Blasrohr |
| Schattenklotz | Bison-Klotz mit Buckel, Ringelhörnern, Nasenring, vier Säulenbeinen | türkise Stirnplatte und Schulterpanzer |
| Verstärker | kleiner Wicht mit Antenne und großem Grammophon-Trichter | roter Trichter, rote Antennenlampe, Schallwellen |
| Trainings-Dummy | Strohsack am Pfahl mit Querholz, Strohbüscheln, Kreuz- und Knopfauge, Flicken | Zielscheibe (bleibt 56 x 72 px wie in der Szene festgelegt) |

Silhouetten-Test aller bisher neu gezeichneten Gegner: `docs/art_study/gruppe2_silhouetten.png` (Rußschütze danach mit spitzeren, hochgezogenen Flügeln und längerem Rohr, damit er sich von der Motte abhebt). Vorher/Nachher `gruppe2_vorher_nachher.png`, Spielszene Welle 12 `gruppe2_szene_vorher.png` / `gruppe2_szene_nachher.png`. Alle mit Blinzeln und Wackeln (Flügel, Schwanz, Beine, Zipfel, Schallwellen), Hitboxen unverändert.

### Gruppe 3: Elites und Boss (28.12.2026)

| Figur | Silhouette und Details | Rollenfarbe |
|---|---|---|
| Rußmutter (Elite) | massiger Ofenleib mit drei rauchenden Schornsteinen, Schürze mit Ofenklappe, Krallenhände, drei kleine Rußkinder auf den Schultern | glühendes Zahnmaul, Glutrisse |
| Schattenweber (Elite) | Spinne mit acht langen Gliederbeinen, Netzmuster auf dem Hinterleib, Augentraube, Giftzähne, Faden mit Kokon | Lavendel-Augen, grüner Gifttropfen |
| Die Finsternis (Boss) | riesige Schattenkugel mit Dornenkrone, vier gekrallten Armen, Sternenfunkeln im Körper, viele Nebenaugen | rote Augen und Rachen, eigenes dunkleres Randlicht |

Silhouetten-Test aller 17 Gegner: `docs/art_study/gruppe3_silhouetten.png` (alle Typen unterscheidbar; Dimmer mit Tentakeln unten, Finsternis mit Armen und Krone oben). Vorher/Nachher `gruppe3_vorher_nachher.png`, Spielszene Welle 15 `gruppe3_szene_vorher.png` / `gruppe3_szene_nachher.png`. Wackeln: Rauch und Rußkinder, Beine und Faden, Arme und Krone; alle blinzeln. Hitboxen unverändert (75 / 70 / 115). `tools/figure_scene.gd` kann den Ring-Radius setzen (`radius=`).

### Gruppe 4: Charaktere und Porträts (28.12.2026)

Alle 21 übrigen Charaktere neu in `tools/figures_characters.py` (eingebunden in `make_figures.py`), Porträts mit `make_portraits.py` neu erzeugt. Jede Figur behält Grundform und Farbe von früher und bekommt Details und ein Accessoire:

| Charakter | Neu |
|---|---|
| Blitzlicht | Aufsteckblitz mit geripptem Blitzfenster, Griff mit Rillen und Kontroll-LED, Blitzschuh, leuchtender Blitz |
| Discokugel | Kachelraster, bunte Lichtflecken, Aufhängeöse, Funkelsterne |
| Drohnenleuchte | Rotor auf dem Kopf, Fliegerbrille mit Lederband |
| Gewächshauslampe | Blätter am Sockel, Keimling oben, Ranke statt Glühwendel |
| Glühfaden-Boxer | Stirnband mit Enden, Glühfaden-Schnauzer, grimmiger Blick, Boxhandschuhe |
| Halogenstrahler | Gehäuse, Leuchtscheibe mit Gitter, Bügel auf Standfuß, Lichtstrahlen |
| Irrlicht | Flammenzungen, heller Kern, schwebende Flämmchen |
| Kerze | Laufnasen, Docht, Messingteller mit Griff |
| Kronleuchter | Glaskugel im Goldrahmen mit Edelsteinband, Kette, zwei Kerzenarme, Spitze; Kristalle als Schwingteil |
| Lavalampe | Metallfuß und Kappe, Wachsblasen (wandern im Wackelbild) |
| LED-Schütze | Kuppel mit Reflektor-Napf, Kragen, gebogenes Anodenbein, Zielfernrohr-Monokel |
| Lichterkette | Fassung, Kabel zu blauer und grüner Nachbarbirne, Glühwendel |
| Nachtlicht | Mondsichel mit Kratern, Schlafmütze, müde Augen, „Zz“, Steckerfuß |
| Neonröhre | Metallkappen mit Stiften, Elektroden, Summ-Striche |
| Schwarzlicht | Gehäuse mit Schrauben, fluoreszierender Staub |
| Smartbulb | WLAN-Zeichen, Antenne mit LED, Platine statt Wendel, Brille, Regenbogen-Ring |
| Spiegelkugel | Facetten in Eis- und Fliedertönen, Funkeln, Ständer |
| Stroboskop | Bildschirm-Gesicht, Blitz-Aufkleber, Knöpfe, Bügel, Strahlen |
| Taschenlampe | Lichtkegel, Linse, Griffrillen, roter Knopf |
| Vampirbirne | Umhang mit rotem Futter und Stehkragen, Eckzähne, finstere Lider |
| Zündkerze | Anschlussmutter, gerippter Isolator, Sechskant, Gewinde, Elektrode, Funken |

Alle blinzeln und haben ein Wackelbild (Rotor, Blätter, Flamme, Umhang, Funken ...). Silhouetten-Test `docs/art_study/gruppe4_silhouetten.png` (Smartbulb bekam die Antenne, damit sie sich von Bulbro abhebt), Vorher/Nachher `gruppe4_vorher_nachher_1..3.png`, Charakterauswahl `gruppe4_auswahl_vorher.png` / `gruppe4_auswahl_nachher.png`, Spielszene Kronleuchter Welle 8 `gruppe4_szene_vorher.png` / `gruppe4_szene_nachher.png`.

Baukasten-Fehler behoben: Der `clip-path` saß auf dem verschobenen Grundfarben-Pfad und wanderte laut SVG-Regel mit; dadurch ragte die Grundfarbe oben links um den Versatz über die Kontur (bei Glaskolben deutlich sichtbar). Jetzt sitzt der Clip auf einer umschließenden Gruppe. Alle Gegner und Bulbro wurden damit neu erzeugt (sauberere Konturen, Randlicht unverändert), Vergleich `gruppe4_kontur_fix.png`. Tests: alle Charaktere blinzeln und bewegen sich, Schwingteile sind deckungsgleich.

### Gruppe 5a: Waffen (28.12.2026)

Gruppe 5 ist aufgeteilt: 5a Waffen, 5b Items, 5c Begleiter und Türme, 5d UI (Stat-Icons). Alle 22 Waffen neu in `tools/figures_weapons.py` (eingebunden in `make_figures.py`, Ordner `art/weapons`). Gezeichnet auf einem 64er-Raster und mit `scale` 0.75 als 48 x 48 ausgegeben: Format, Drehpunkt (Mitte), Ausrichtung (nach rechts, Ast und Glasscherbe schräg wie bisher) und damit alle Resources bleiben unverändert. Gleicher Stil wie die Figuren (Tusche-Silhouette, Schattensichel, Glanz, kleiner Glow an leuchtenden Teilen), kein Randlicht. Glows bleiben innerhalb des Bildes, damit die Tier-Kontur (`outline.gdshader`) nicht an abgeschnittenen Kanten hängt. Keine Animation: Waffen drehen, schwingen und rucken bereits; ein eigener Animator lohnt sich hier nicht.

Neu je Waffe u. a.: Ast mit Seitentrieb und Blättern, Schleuder mit Lederschlaufe und Batterie, Blitzwerfer mit Kupferspulen und Blitzkugel, Dornenranke mit Dornen und Leuchtknospe, Feuerzeug mit Reibrad und Flamme, Boxhandschuh mit Manschette, Funkenpistole mit Finne und Holzgriff, Sieb mit glimmenden Löchern, Glasscherbe mit Facetten und Wicklung, Glühwürmchen-Stab mit Glühwürmchen, Heilstrahler mit grünem Kreuz, Kabelpeitsche mit Stecker, Kristallstab mit Fassung, Lampenhammer mit Gewindekopf und Glaskolben, Laserpointer mit Clip und Punkt, Leuchtpistole mit Rakete, Lötkolben mit Kabel und glühender Spitze, Prisma mit Regenbogen, Schraubenzieher mit Rillengriff, Seelenlaterne mit Seelenflamme, Taschenlampe mit Reflektor, Voodoo-Nadel mit rotem Faden.

`tools/figure_scene.gd` hat dafür das Argument `weapons=` bekommen. Bilder: `docs/art_study/gruppe5a_vorher_nachher_1..3.png`, `gruppe5a_silhouetten.png`, `gruppe5a_szene_vorher.png` / `_nachher.png` (Welle 8, sechs Waffen) und je `_zoom.png` (Ausschnitt 2x).

### Gruppe 5b: Items (28.12.2026)

Alle 58 Item-Icons neu in `tools/figures_items.py` (Ordner `art/items`). 80er-Raster mit `scale` 0.8 = 64 x 64 wie bisher, Konturstärke wie bei den Waffen; Resources unverändert. Jedes Icon behält Motiv und Hauptfarbe, bekommt Schattierung, Glanz und Details (z. B. Gewinderillen an Fassungen, Mauerwerk an den Turm-Items, Würfel in Schrägansicht, Glühwürmchen im Glas, Atom mit drei Bahnen, Schwungrad mit Speichen, Sparschwein mit Münze). Gemeinsame Bausteine: Batterie, Blitz, Herz, Schild, Turmschaft, Fassung, Münze, Flamme. Silhouetten: Hochspannungsschild, Panzerglas und Recyclingschild teilen die Schildform und unterscheiden sich über Farbe und Symbol; das reicht für reine Interface-Icons.

`tools/figure_scene.gd` kann jetzt auch ein Shop-Bild machen (`items=` Besitz, `offers=` Angebote). Bilder: `docs/art_study/gruppe5b_vorher_nachher_1..2.png` (je Zelle alt oben, neu unten), `gruppe5b_silhouetten.png`, `gruppe5b_shop_vorher.png` / `_nachher.png`.

### Gruppe 5c: Begleiter und Türme (28.12.2026)

Alle 5 Begleiter (`art/pets`) und alle Bauten (`art/world`: Lampen-, Flammen-, Frost- und Heilturm, Drohne, Lichtranke, Stolperdraht, Mine) neu in `tools/figures_pets.py`. Texturgrößen unverändert (Sprite-Offset, Mündung und Körpermitte hängen an der Höhe); gezeichnet in Pixel / 0.75 mit `scale` 0.75, Bodenschatten, kein Randlicht. Die Türme stehen jetzt auf einem gemauerten Schaft mit Metallplattform (wie die Turm-Items), die Begleiter bekommen Bulbro-Gesichter bzw. Augen mit Pupille.

Animation: `PetData` und `StructureData` haben jetzt `anim_frames` und `blink_texture`, `pet.gd` und `structure.gd` spielen sie mit dem `FigureAnimator` ab; die Mine bekommt `StructureData.mine_anim_frames` (pulsierendes Licht, erst wenn scharf). Wackelbilder: Spatzenflügel, Igelstacheln, Käferflügel, Mini-Birne, Schildkrötenkopf, Lampenglow, Flamme, Frostfunkeln, Heilkreuz, Rotoren, Ranken, Alarmlicht. Gesichter blinzeln.

Baukasten/Generator: Ordner und Wackelbilder werden jetzt über die Erzeugerfunktion zugeordnet (`FOLDER_BY_MAKE`), weil Item-Icons und Bauten gleich heißen (flammenturm, frostturm, heilturm, stolperdraht); Waffen und Items bekommen nie Animationsbilder. Ausgabe in einen Ordner landet unter `<ordner>/<art>/`, `art/world` wird in `data/structures` verknüpft, die viewBox darf Kommazahlen haben. `tools/figure_scene.gd` kann Begleiter (`pets=`) und Türme (`towers=`) setzen.

Bilder: `docs/art_study/gruppe5c_vorher_nachher.png` (je Zelle alt oben, neu unten), `gruppe5c_silhouetten.png`, `gruppe5c_szene_vorher.png` / `_nachher.png` (Welle 8, sieben Bauten, zwei Begleiter) und je `_zoom.png`.

### Gruppe 5d: UI (28.12.2026)

16 Stat-Icons (`art/ui/stats`), 11 Erfolgs-Abzeichen (`art/achievements`) sowie Uhr (Boss-Leiste) und Schloss (gesperrte Einträge) neu in `tools/figures_ui.py`, Größen unverändert. Motive wie bisher, jetzt mit Tusche-Kontur, Schattierung und Glanz; die Abzeichen auf einer gemeinsamen runden Plakette. `python tools/make_stat_icons.py` bleibt der Befehl für die Stat-Icons: Es zeichnet sie über den Baukasten und trägt sie wie bisher in `data/upgrades/*.tres` ein. Die Sortierpfeile (20 px) bleiben schlichte Dreiecke. `tools/figure_scene.gd` kann die Level-up-Auswahl fotografieren (`screen=level_up`).

Bilder: `docs/art_study/gruppe5d_vorher_nachher.png` (je Zelle alt oben, neu unten), `gruppe5d_levelup_vorher.png` / `_nachher.png`, `gruppe5d_erfolge_vorher.png` / `_nachher.png`.

Damit ist Stufe 4c abgeschlossen: Gegner, Elites, Boss, Charaktere, Porträts, Waffen, Items, Begleiter, Bauten und UI-Grafiken sind neu. Noch im alten Stil: Pickups (`art/pickups`), Effekte und Projektile (`art/fx`), Leuchtkristall und Boden (`art/world/crystal.svg`, `floor_tile.svg`); sie waren nicht Teil der freigegebenen Gruppen.

### Restliche Grafiken (29.12.2026)

Pickups (Batterie, Kiste, Legendäre Kiste, Funke), Leuchtkristall und 24 Effekte und Projektile neu in `tools/figures_fx.py`, Größen und Hitboxen unverändert: 14 Spieler-Projektile (`projectile_*`), Gegnerschuss, Boss-Kugel, Gegnerhieb, Feuerball, Statussymbole (Brand, Fluch, Eis, Ranken), Spawn-Markierung und Fleck (ohne Tusche, weil er als Bodenfleck liegt). Projektile sind mit Glow und hellem Kern auch im Getümmel gut lesbar. Unverändert bleiben der Boden (`floor_tile.svg`) und die Partikel `particle_dot`/`particle_shard`: Das sind weiße Vorlagen, die das Spiel einfärbt. Damit sind alle Spielgrafiken außer dem Boden im neuen Stil.

`tools/figure_scene.gd` kann Waffen feuern lassen (`fire=1`) und mehrere Bilder zu festen Zeiten aufnehmen (`shots=2.2,3.0,3.8`). Neuer Test `test_pickups_and_effects_come_from_the_kit`.

Bilder: `docs/art_study/rest_vorher_nachher_1.png` (Pickups, Kristall, Gegnerschüsse, Status; je Zelle alt oben, neu unten), `rest_vorher_nachher_2.png` (Projektile), `rest_silhouetten.png`, `rest_szene_vorher.png` / `_nachher.png` (Welle 8, fünf Fernkampfwaffen, Schützen) und je `_zoom.png`.

## Stufe 2: Vorschläge (29.12.2026)

Nur Mechaniken aus den genannten Spielen, Namen, Optik und Texte eigen (Licht und Schatten). Werte sind Startwerte im GDD-Format. Die Simulator-Einschätzung stützt sich auf Analogien zu Charakteren und Bausteinen, die es schon gibt; Ziel ist S0 ~80 / S3 ~55 / S5 ~35 % (Schnitt Startwaffen-Runde: 80 / 48 / 22 %). „Messbar“ heißt: Der Simulator kann es nach der Umsetzung mit vorhandenen Bausteinen rechnen. „Neu“ heißt: Er braucht ein eigenes Modell.

### Charaktere

| # | Name (Spielstil) | Mechanik | Nachteil | Startwaffen | Freischaltung | Inspiration | Optik (Lichtquelle, Accessoire, Silhouette) | Simulator (grob) |
|---|---|---|---|---|---|---|---|---|
| C0 | **Grablicht** (Nekromant, fest) | Getötete Gegner stehen automatisch als Diener auf: 35 % ihres Kontaktschadens (+Strom), unsterblich, solange das Grablicht lebt, bleiben über Wellen; höchstens 6, neue ersetzen den schwächsten; keine Elites/Bosse. Optik je Gegnertyp: Skelett (Schattenling, Motte), Ghul (Käfer, Klotz, Hetzer), Geist (Schützen, Spucker) | Waffen -20 % Schaden, Max-HP-Modifikationen -20 % | Seelenlaterne, Dornenranke, *Totenglocke (neu)* | Mit dem Irrlicht Welle 15 erreichen | Wunsch des Spielers; Abgrenzung zum Irrlicht: dort 10-s-Geister mit blauer Kontur | Rote Grabkerze im Glasbecher mit Messingdeckel, Efeuranke; gedrungener Becher mit Deckelspitze; Diener fahl grünweiß | Neu (Dienermodell, ähnlich Irrlicht-Geister). Irrlicht liegt bei S3 27 %; mit 6 dauerhaften Dienern grob S3 50–60 %. Risiko: Endlos (unsterblich, Strom) |
| C1 | **Sparlampe** (Gier, Wirtschaft) | Am Wellenende +10 % Zinsen auf gehortete Funken (höchstens +40); +1 % Schaden je 20 gehortete Funken (höchstens +60 %) | Shoppreise +10 %, Aufladung-Modifikationen -50 % | Funkensieb, Funkenpistole, Batterie-Schleuder | Eine Welle mit 300 Funken im Besitz beenden | Brotato „Saver“ (Schaden je Material) und Sparschwein | Energiespar-Spirale, Sparschwein-Schlitz im Sockel, Münzbörse; hohe schmale Spirale | Teils messbar (Schaden-%, Funken). Wie Saver Schwäche in Welle 9–15: S3 45–55 %; Endlos-Ausreißer möglich, daher Obergrenzen |
| C2 | **Knicklicht** (Bewegung als Waffe) | Hinterlässt beim Laufen eine Leuchtspur (2 s, länger mit Tempo): 3 (+60 % Strom) alle 0,5 s, 20 % langsamer; +15 % Tempo | Waffen -25 % Schaden; nach 1 s Stillstand erlischt die Spur | Blitzwerfer, Glühwürmchen-Stab, Funkenfaust | Welle 10 erreichen, ohne länger als 3 s stillzustehen | 20 Minutes Till Dawn „Hina“ (Dash schadet), Risk of Rain Returns Acrid „Caustic Sludge“ (Spur verlangsamt) | Giftgrüner Knickstab mit Knick in der Mitte, Schweißband; gebogene schmale Silhouette | Neu (Spurmodell). Fläche hinter sich wie Feuerzeugwerfer-Kegel; S3 50–60 %, stark beim Kiten, schwach gegen Bosse |
| C3 | **Leuchtturm** (ein einziges Geschütz) | Nur 1 Waffenslot; die Waffe bekommt +150 % Schaden, +50 % Angriffstempo, +150 Reichweite, +1 Durchschlag; Kopien über Tier IV geben +15 % Schaden (Überladung) | Keine Set-Boni, -20 % Tempo | Funkenpistole, Taschenlampenstrahl, Leuchtrakete, Lampenhammer | Welle 12 mit nur einer Waffe erreichen | Brotato „One Armed“, Risk of Rain 2 Railgunner (ein starker Schuss) | Rot-weiß geringelter Turm mit Laternenkopf und Drehspiegel; hoch, breiter Fuß | Messbar (Slots und Boni gibt es). Große Spreizung je Startwaffe: Taschenlampenstrahl/Leuchtrakete S3 ~55–60 %, Funkenpistole ~40 %; Mottenwellen kritisch |
| C4 | **Flipperbirne** (Rückstoß, Abprall) | Rückstoß x2; Gegner, die durch Rückstoß gegen Gegner oder den Rand prallen, nehmen 6 (+100 % Nah) Aufprallschaden, der getroffene Nachbar auch; Projektile +1 Abprall | Direkter Schaden -20 % | Lampenhammer, Batterie-Schleuder, *Flipperhebel (neu)* | In einem Run Rückstoß 30 erreichen | Hades: Wandaufprall-Schaden und Poseidons „Typhoon's Fury“ | Flipper-Bumper: runder Pilzkopf mit Gummiring und Sternlichtern; rund und breit | Neu (Aufprall braucht Dichtemodell wie Brandausbreitung). S3 45–55 %; Bosse widerstehen Rückstoß, daher eher schwach auf S5 |
| C5 | **Brennglas** (Krit-Spezialist) | Krit-Modifikationen +50 %; Krit über 100 % wird 1:1 zu Krit-Schaden; ein Krit markiert den Gegner 2 s als Brennpunkt (nächster Krit auf ihn +50 %) | Treffer ohne Krit -40 % Schaden | Glasscherbe, Laserpointer, *Brennlinse (neu)* | In einem Run 50 % Krit erreichen | Risk of Rain 2 Railgunner (Krit nur über Schwachpunkte) und „Laser Scope“ | Lupe mit Holzgriff, gebündelter Lichtpunkt als Kopf; Ring mit Stiel | Messbar (Krit-Formel vorhanden). Steile Kurve: früh schwach, spät stark; S3 45–55 %, S5 ~30 %; Ausreißer-Gefahr mit Glasscherbe |
| C6 | **Hochvoltbirne** (freiwilliger Fluch) | Zu Beginn jeder Welle +1 Überlast (höchstens 10): je Stufe +6 % Schaden, +4 % Angriffstempo, +5 % Funken | Je Stufe +6 % Gegner und +3 % Gegnertempo; -2 Rüstung | Blitzwerfer, Prisma, Lampenhammer | Einen Run auf Spannung 3 gewinnen | Vampire Survivors „Curse“ (mehr und schnellere Gegner für mehr Beute), Hades „Pact of Punishment“ | Industriebirne im Schutzgitter mit gelbem Warnblitz-Schild, sprühende Funken; Käfig-Silhouette | Messbar (Gegner-% und Gegnertempo sind Stats). Leicht bis Welle 8, hart ab 15: S3 ~50 %, S5 ~25 % |
| C7 | **Anglerlicht** (Köder) | Wirft alle 8 s eine Köderkugel 150 px voraus; Gegner im Umkreis von 280 px greifen 3 s lang nur den Köder an, dann explodiert er: 12 (+100 % Strom), Radius 110 | Max HP -15 %, Aufsammelradius -25 % | Leuchtrakete, Batterie-Schleuder, Schraubenzieher | 100 Gegner in einem Run durch Explosionen töten | Binding of Isaac „Best Friend“ (Köder, den Gegner angreifen, dann Explosion) | Tiefsee-Anglerbirne: freundliches Gesicht, gebogene Angelantenne mit Leuchtkugel; Antenne nach vorn | Neu (Köderzeit = weniger Kontaktschaden). S3 55–65 %; Risiko zu stark wie Stroboskop, Stellschraube Abklingzeit |
| C8 | **Ampel** (Haltungswechsel) | Wechselt alle 6 s Grün → Gelb → Rot. Grün: +30 % Tempo, +25 % Angriffstempo. Gelb: +20 % Krit, +50 Reichweite. Rot: +40 % Schaden, +5 Rüstung, -40 % Tempo | Der Rhythmus ist fest, Rot zwingt zum Standhalten | Funkenpistole, Kabelpeitsche, Lampenhammer | Einen Run mit Waffen aus 3 verschiedenen Klassen gewinnen | Binding of Isaac „Tainted Lazarus“ (Wechsel zwischen zwei Formen) | Ampelgehäuse mit drei Lampen, die aktive leuchtet (passt zur Baukasten-Animation), Schirmblenden; schmal und hoch | Messbar (zeitgewichteter Mittelwert der Stats). S3 ~55 % |

### Neue Waffen (nur für neue Charaktere)

| Waffe | Für | Art, Klassen | Werte (Tier I) | Besonderes |
|---|---|---|---|---|
| Totenglocke | Grablicht | Nah (Ring um den Spieler), Ätherisch, Stumpf | 9 (80 % Strom), 1,5 s, Radius 130, Preis 30 | Schallring trifft alle im Radius, 20 % langsamer für 1 s |
| Brennlinse | Brennglas | Fern (Dauerstrahl), Präzise, Elementar | 3 (60 % Strom), 0,25 s, Reichweite 380, Krit x3, Preis 35 | Jeder Treffer auf dasselbe Ziel +10 % Krit (bis +50 %), Zielwechsel setzt zurück |
| Flipperhebel | Flipperbirne | Nah, Schwung, Stumpf, Werkzeug | 12 (100 % Nah), 1,1 s, Reichweite 170, Rückstoß 60, Preis 25 | Schleudert Gegner weit; startet Aufprallketten |

### Gegner

| # | Name | Verhalten | HP (+/Welle) | Tempo | Schaden (+/Welle) | Funken | ab Welle | Konter | Silhouette | Inspiration | Simulator (grob) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| G1 | **Lichtfresser** | Hält 250 px Abstand; Aura 220 px dimmt das Licht des Spielers sichtbar, solange er drin steht: Waffenreichweite -30 % | 10 (+5) | 170 | 0,75 (+0,5) | 2 | 6 | Hinlaufen, Nahkampf, zielsuchend | Schwarzer Schwamm-Blob mit Saugrüssel, Lichtteilchen strömen hinein | 20 Minutes Till Dawn: Sicht als Stat und Dunkelheit | Neu (Reichweite in Aura). Fernkampf-Builds S3 etwa -2 bis -4 Punkte |
| G2 | **Funkenfresser** (der bestehende Funkendieb flieht nur) | Läuft zu liegenden Funken und frisst sie (+2 HP und etwas größer je Funke, höchstens 30), meidet den Spieler; Tod gibt das 1,5-Fache zurück | 6 (+4) | 260 | 0,75 (+0,45) | gefressen x1,5 | 5 | Aufsammelradius, schnell töten lohnt sich | Dicker Käfer mit Beutelbauch, leuchtet heller, je voller er ist | Binding of Isaac „Greed“ / „Greed Gaper“ (Münzen verlieren) | Neu. Fast neutral: 0–3 % weniger Funken, wenn er entkommt |
| G3 | **Spiegelschabe** | Spiegelpanzer lädt sich alle 4 s auf und wirft die nächsten 3 Projektile zum Spieler zurück (50 % Schaden, höchstens ihr Kontaktschaden); Nahkampf, Strahlen, Ketten und Explosionen wirken normal | 12 (+6) | 240 | 0,75 (+0,6) | 2 | 9 | Nahkampf, Blitzwerfer, Strahlen; schießen, wenn der Panzer matt ist | Flache Schabe mit glänzender Spiegel-Rückenplatte | Bloons TD 6 „Lead Bloon“ (immun gegen eine Schadensart) | Neu. Reine Projektil-Builds (LED-Schütze) S3 -4 bis -6 Punkte |
| G4 | **Schirmling** | Schirm vorne (120°) blockt alle Treffer, dreht sich mit 90°/s zum Spieler | 18 (+10) | 210 | 1,0 (+0,6) | 3 | 10 | Umlaufen, Abprall, zielsuchend, Explosionen, Türme, Brand | Wandelnder Lampenschirm mit Fransen vor einem dunklen Körper | Hades: Großschild-Gegner blocken frontal, „Unblockable“ | Neu. Effektiv etwa 2,5-fache HP gegen Direktfeuer, S3 -2 bis -3 Punkte |
| G5 | **Klecks** (Teiler) | Teilt sich beim Tod in 2 mittlere (45 % HP), diese in je 2 kleine (20 % HP); jede Stufe schneller | 14 (+6) | 180 / 240 / 320 | 0,75 (+0,45) | 1 je kleiner Klecks | 7 | Flächen, Durchschlag, Abprall | Runder Tintenblob mit zwei Augen, kleine als Tröpfchen | Bloons TD 6: Ballons platzen in Kinder | Messbar (Wellen-HP-Modell: Summe etwa 2,7 x HP). Einzelziel-Builds etwa -2 Punkte |
| G6 | **Schattenspringer** | Alle 3,5 s Markierung (0,7 s) neben dem Spieler, dann Teleport und Hieb mit 1,5-fachem Schaden | 9 (+7) | 220 | 0,75 (+0,75) | 2 | 12 | In Bewegung bleiben, Ausweichen, Rüstung | Dünne Schattengestalt mit langen Krallen und Rauchschweif | Risk of Rain 2 „Imp“ (Blinzeln zum Ziel) | Neu, Druck ähnlich wie der Hetzer. Verteidigungs-Builds -2 bis -3 Punkte |
| G7 | **Teerschnecke** | Langsam, hinterlässt 4 s Teerspur: Spieler darin -35 % Tempo | 16 (+7) | 110 | 0,75 (+0,5) | 2 | 9 | Fernkampf, Spur umgehen | Schnecke mit qualmendem Schornsteinhaus, dicke Kriechspur | Binding of Isaac „Creep“ (Pfützen) und „Dump Head“ | Neu (Flächen). Kiting-Builds (Blitzlicht) -1 bis -3 Punkte |
| G8 | **Rußzwillinge** | Kommen paarweise, verbunden durch ein Schattenband (höchstens 260 px), das bei Berührung trifft; stirbt einer, rast der andere (+60 % Tempo, +30 % Schaden) | je 20 (+9) | 260 | 0,75 (+0,6) | je 2 | 15 | Einen fokussieren, dann Abstand halten; Band nicht queren | Zwei Rußkugeln, verbunden durch eine Schattenkette | Binding of Isaac „Gemini“ (Zwilling greift nach dem Tod des anderen an) | Neu. Wie zwei Hetzer, S3 -2 bis -4 Punkte |

### Elites (Spannung 2+, HP-Basis wie die bestehenden Elites)

| # | Name | Phase 1 | Phase 2 (bei 60 % HP oder nach 25 s) | Konter | Silhouette | Inspiration | Simulator (grob) |
|---|---|---|---|---|---|---|---|
| E1 | **Nachtschlund** | „Sog“: zieht Spieler (120 px/s) und liegende Funken an, frisst Funken (heilt 1 % je Funke), Projektilringe | „Neumond“: die Arena wird dunkel bis auf 260 px um den Spieler; der Schlund taucht ab und schießt mit Vorwarnung Salven aus dem Dunkel | Gegen den Sog laufen (Tempo), Funken vorher einsammeln, Ausweichen | Riesiges Maul aus Finsternis mit Lichtsplittern als Zähnen | 20 Minutes Till Dawn: Dunkelheit; Binding of Isaac „Greed“ | Auf die Zeit bis zum Sieg der Rußmutter einstellen, ±3 Punkte auf Welle 11/12 |
| E2 | **Zerrspiegel** | „Spiegelwand“: 4 kreisende Spiegelscherben werfen Projektile zurück, Schussfächer | „Scherbenbild“: teilt sich in 3 Bilder, nur eines ist echt (wirft einen Schatten), Fälschungen zerplatzen bei einem Treffer zu Splitterringen | Nahkampf und Strahlen in Phase 1, echtes Bild finden | Hoher Spiegelrahmen mit verzerrtem Gesicht | Binding of Isaac „Vanishing Twin“ (Doppelgänger), Bloons „Lead Bloon“ | Projektil-Builds brauchen länger, auf Elite-Zeitziel einstellen |

### Quellen

- Brotato: [Saver](https://brotato.wiki.spellsandguns.com/Saver), [One Armed](https://brotato.wiki.spellsandguns.com/One_Armed)
- Vampire Survivors: [Curse](https://vampire-survivors.fandom.com/wiki/Curse)
- 20 Minutes Till Dawn: [Darkness](https://20minutestilldawn.wiki.gg/wiki/Darkness), [Glare](https://20minutestilldawn.wiki.gg/wiki/Glare), [Hina](https://20-minutes-till-dawn.fandom.com/wiki/Hina)
- Halls of Torment: [Shield Maiden (Block durch Bewegung)](https://primagames.com/tips/best-shield-maiden-build-in-halls-of-torment-shield-maiden-build-guide), als Nebenquelle für Knicklicht (Bewegung wird belohnt)
- Bloons TD 6: [Bloon (Kinder)](https://bloons.fandom.com/wiki/Bloon), [Lead Bloon](https://www.bloonswiki.com/Lead_Bloon_(BTD6))
- Risk of Rain: [Imp](https://riskofrain2.wiki.gg/wiki/Imp), [Railgunner](https://riskofrain2.wiki.gg/wiki/Railgunner), [Acrid in Risk of Rain Returns](https://www.gameskinny.com/tips/risk-of-rain-returns-best-acrid-build-and-loadout/)
- Binding of Isaac: [Best Friend](https://bindingofisaacrebirth.wiki.gg/wiki/Best_Friend), [Tainted Lazarus](https://bindingofisaacrebirth.wiki.gg/wiki/Tainted_Lazarus), [Greed Gaper](https://bindingofisaacrebirth.wiki.gg/wiki/Greed_Gaper), [Creep](https://bindingofisaacrebirth.wiki.gg/wiki/Creep), [Gemini](https://www.supercheats.com/the-binding-of-isaac-rebirth/walkthrough/gemini), [Vanishing Twin](https://bindingofisaacrebirth.wiki.gg/wiki/Vanishing_Twin)
- Hades: [Unblockable / Großschild](https://hades.fandom.com/wiki/Unblockable), [Poseidon (Wandaufprall)](https://hades.wiki.fextralife.com/Poseidon), [Heat / Pact of Punishment](https://hades.fandom.com/wiki/Heat)

**STOPP:** Vorschläge dem Spieler gezeigt; Auswahl abwarten.


### Auswahl des Spielers (29.12.2026)

- Charaktere alle 9 in zwei Etappen. Etappe 1: Grablicht, Signalfeuer (statt „Leuchtturm“, das ist ein Einzigartiges Item), Brennglas, Hochvoltbirne, Ampel. Etappe 2: Sparbirne (statt „Sparlampe“, ein Item), Knicklicht, Flipperbirne, Anglerlicht. Alle neuen Namen gegen Charaktere, Items, Waffen und Gegner geprüft: keine Dopplung.
- Waffen alle 3, je mit der Etappe ihres Charakters.
- Gegner G1, G2, G4–G8; G3 Spiegelschabe gestrichen (genug Konter gegen Fernkampf).
- Elites E1 Nachtschlund und E2 Zerrspiegel; die Scherben werfen nur jedes zweite Projektil zurück.
- Nach Etappe 1 Balancing-Runde mit Tabelle, STOPP für das OK, dann Etappe 2.

### Umsetzung: Gegner und Elites (29.12.2026)

Alle 7 Gegner und 2 Elites mit Werten wie in der Tabelle (Ausnahmen: Neumond-Lichtkreis 280 px, Zerrspiegel mit 2 Trugbildern statt 3 Bildern, damit das echte Bild durch Größe und HP-Leiste erkennbar bleibt), Grafik im Baukasten (`tools/figures_enemies.py`, Blinzeln/Wackeln), Texte, Lexikon (Klecks-Teile und Trugbild ausgeblendet über `hide_in_lexicon`) und Wellen (Funkenfresser ab 5, Lichtfresser 6, Klecks 7, Teerschnecke 9, Schirmling 10, Schattenspringer 12, Rußzwillinge 15).

Technik:
- Gegnerverhalten als neue `BehaviorData`/`EnemyBehavior`-Paare (`light_eater`, `spark_eater`, `shield`, `blink`, `tar_trail`, `twin`). Neue Haken in `EnemyBehavior`: `blocks_hit`, `bonus_sparks`, `on_removed`.
- Schwächungen des Spielers über `PlayerDebuffs` (Reichweite, Tempo; stärkster Faktor zählt, kurze Nachwirkung).
- Elite-Phasen haben passive Effekte (`PhasePassiveData`: Sog, Dunkelheit, Spiegelscherben, Trugbilder), die beim Phasenwechsel und beim Entfernen sauber beendet werden.
- `DamageInfo.is_area` für Explosionen (Schirm blockt sie nicht), `EnemyData.death_attack`, `no_drops`, `hide_hp_bar`, `hide_in_lexicon`; Signal `extra_sparks_dropped`.
- Tests: `tests/unit/test_new_enemies.gd`; bestehende Zähl-Tests angepasst (29 Gegner-Resources, 5 Elites).
- Bilder: [Silhouetten](art_study/stufe2_silhouetten.png), [Figuren](art_study/stufe2_gegner.png), [Spielszene](art_study/stufe2_szene.png), [Nachtschlund](art_study/stufe2_nachtschlund.png), [Zerrspiegel](art_study/stufe2_zerrspiegel.png).

### Umsetzung: Etappe 1, Charaktere und Waffen (29.12.2026)

Grablicht, Signalfeuer, Brennglas, Hochvoltbirne und Ampel mit Totenglocke und Brennlinse, Werte wie in der Tabelle (Startwerte, Balancing folgt), Grafik im Baukasten (`tools/figures_characters2.py`, Porträts, Blinzeln/Wackeln), Lexikon, Freischaltungen, Sieg-Items, Achievements und Simulator-Modelle.

Regeln und Abweichungen:
- **Grablicht:** Ein Kill füllt die Dienerliste (`GameState.servants`, gespeichert beim Fortsetzen). Bei 6 Dienern ersetzt ein neuer nur dann den schwächsten, wenn er stärker ist (Kontaktschaden der aktuellen Welle). Diener stehen zu Wellenbeginn alle um den Spieler auf und verschwinden am Wellenende. Optik: eigene Diener-Grafik je Gegnertyp (`art/allies/servants/`, Farbumbau mit `tools/make_servants.py`: Skelett knochenweiß, Ghul fahlgrün, Geist blassgrün-weiß durchscheinend), dazu Kontur/Schweif über `AllyLook`. 21 normale Gegner können dienen, Elites, Bosse und Lexikon-versteckte Teile nicht.
- **Signalfeuer:** 1 Slot; eine weitere Kopie einer Waffe auf Tier IV ist eine Überladung (+15 % Schaden als Run-Modifikator), keine Set-Boni.
- **Brennglas:** Krit-Chance über 100 % wird 1:1 Krit-Schaden; Brennpunkt-Markierung pro Gegner (2 s).
- **Hochvoltbirne:** Überlast = aktuelle Welle (max. 10), wirkt auch im Endlos-Modus nicht weiter.
- **Ampel:** Phasen mit eigener Figur (grün/gelb/rot).
- **Abweichung Ampel-Freischaltung:** „Sieg mit Waffen aus 3 verschiedenen Klassen“ wäre trivial, weil jede Waffe 2 Klassen hat (schon eine Startwaffe erfüllt fast 3). Umgesetzt als **6 verschiedene Klassen** gleichzeitig beim Sieg. Bitte bestätigen oder einen anderen Wert nennen.
- Freischaltungen: neue Bedingungen „Welle mit Charakter“, „Welle mit nur einer Waffe“, „Krit-Chance %“, „Sieg mit verschiedenen Klassen“; Hochvoltbirne nutzt „Sieg auf Spannung“.
- Sieg-Items (Tier III, 70): Grabgesteck, Nebelhorn, Sammellinse, Starkstromkabel, Zebrastreifen.
- Achievements: Totenwache (6 Diener gleichzeitig), Überladen (5 Überladungen), Brennpunkt (100 % Krit), Kurzschluss (10 Überlast).
- Charakterauswahl jetzt 8 Spalten (27 Charaktere in 4 Reihen).

Prüfungen:
- Performance (Fenster, Welle 15, 100 Gegner, 10 s): mit 6 Dienern 25,5 ms Prozess / 13,1 ms Physik, ohne Diener 25,5 / 12,9, Standardbirne 26,1 / 12,1. Die Diener kosten praktisch nichts (ca. 0,1 ms).
- Endlos (Simulator, 60 Runs je Charakter, Spannung 0): Grablicht Median Endlos 4, P90 8; kein Ausreißer, weil die Diener auf 6 begrenzt sind und nur mit dem Kontaktschaden der Welle wachsen. Hochvoltbirne P90 17 (höchster Wert, Überlast endet bei 10).
- Simulator-Modelle: Diener (Kontaktanteil 50 %), Überladung (0,7 pro Welle ab Tier IV), Dauerstrahl-Serie, Brennpunkt, Phasen-Mittel der Ampel, Puls der Totenglocke; Feldmessung Treffer je Angriff für Brennlinse und Totenglocke in `sim_calibration.tres`. Neu: weniger als 6 Slots steigern das Waffen-Tier schneller und geben das gesparte Waffengeld anteilig in Items (`SLOT_TIER_SPEEDUP`, `FREED_WEAPON_BUDGET`), sonst lag das Signalfeuer künstlich bei 0 %.
- Tests: `tests/unit/test_stage2_characters.gd`; Zähl-Tests angepasst (27 Charaktere, 24 Waffen, 63 Items, 49 Challenges, 49 Achievements).
- Bilder: [Silhouetten](art_study/stufe2_etappe1_silhouetten.png), [Figuren](art_study/stufe2_etappe1_figuren.png), [Diener](art_study/stufe2_etappe1_diener.png), [Waffen und Items](art_study/stufe2_etappe1_waffen_items.png), [Szene Grablicht](art_study/stufe2_etappe1_szene_grablicht.png), [Szene Brennlinse](art_study/stufe2_etappe1_szene_brennlinse.png), [Auswahl](art_study/stufe2_etappe1_auswahl.png).

### Balancing-Runde Etappe 1 (29.12.2026, übernommen)

Simulator, 150 Runs je Paar, Siegquote S0 / S3 / S5. Ziel wie in der Startwaffen-Runde (Schnitt 80 / 48 / 22 %). Varianten nur per `--set`, nichts geändert.

| Charakter | Startwaffe | Jetzt | Vorschlag | Änderung |
|---|---|---|---|---|
| Signalfeuer | Funkenpistole | 35 / 6 / 1 | 85 / 55 / 18 | Schaden +150 → +300 %, Angriffstempo +50 → +75 %, Tempo -20 → -10 % |
| Signalfeuer | Leuchtrakete | 28 / 2 / 1 | 83 / 45 / 11 | (wie oben) |
| Signalfeuer | Taschenlampenstrahl | 19 / 2 / 1 | 73 / 36 / 9 | (wie oben) |
| Signalfeuer | Lampenhammer | 19 / 2 / 0 | 71 / 31 / 7 | (wie oben) |
| Hochvoltbirne | Blitzwerfer | 97 / 87 / 56 | 97 / 81 / 49 | Schaden je Stapel 6 → 4 % |
| Hochvoltbirne | Prisma | 95 / 62 / 29 | 89 / 49 / 19 | (wie oben) |
| Hochvoltbirne | Lampenhammer | 43 / 7 / 0 | 33 / 3 / 0 | (Nahkampf-Falle, siehe offene Runde) |
| Grablicht | Seelenlaterne | 59 / 23 / 4 | 78 / 41 / 14 | Dieneranteil 35 → 60 %, Waffenschaden -20 % → 0 % |
| Grablicht | Dornenranke | 17 / 1 / 0 | 37 / 8 / 1 | (wie oben) |
| Grablicht | Totenglocke | 13 / 3 / 0 | 55 / 17 / 6 | dazu Totenglocke neu |
| Brennglas | Brennlinse | 64 / 26 / 6 | 78 / 43 / 22 | ohne Krit -40 → -20 %, Brennpunkt +50 → +100 %, Krit-Modifikationen +50 → +75 % |
| Brennglas | Glasscherbe | 48 / 10 / 3 | 71 / 27 / 7 | (wie oben) |
| Brennglas | Laserpointer | 36 / 4 / 1 | 63 / 17 / 5 | (wie oben) |
| Ampel | Funkenpistole | 84 / 48 / 19 | 85 / 51 / 22 | Rot +40 → +50 % Schaden, Gelb +20 → +25 % Krit (optional) |
| Ampel | Kabelpeitsche | 77 / 37 / 14 | 77 / 41 / 15 | (wie oben) |
| Ampel | Lampenhammer | 40 / 5 / 1 | 43 / 5 / 1 | (Nahkampf-Falle) |

Totenglocke als Waffe (Standardbirne): jetzt 5 / 1 / 0 (Kabelpeitsche 67 / 29 / 5). Im Radius 130 stehen zu selten Gegner. Vorschlag: Radius 130 → 180 (Tier I–IV 180/185/190/195), Schaden 9/14/20/29 → 14/21/30/44, Abklingzeit 1,5 → 1,3 s: 42 / 5 / 1. Feldmessung bei Radius 180: 1,42 / 0,90 / 1,30 / 1,65 Treffer je Schlag. Sie bleibt eine Nahkampfwaffe und hängt wie Lampenhammer am noch unbestätigten Nahkampf-Faktor 2,0.

Modellkorrektur (schon umgesetzt, keine Spielwerte): Charaktere mit weniger als 6 Slots steigern das Tier schneller und geben gespartes Waffengeld anteilig in Items (`SLOT_TIER_SPEEDUP` 0,5, `FREED_WEAPON_BUDGET` 0,3). Signalfeuer vorher 3 / 0 / 0.

**Entscheidung des Spielers (29.12.):** alle Vorschläge übernommen (Hochvoltbirne 4 % je Stapel, Ampel-Variante), Ampel-Freischaltung mit 6 Klassen bleibt. Totenglocke Abklingzeit je Tier 1,3 / 1,3 / 1,2 / 1,1 s. Dornenranke beim Grablicht ersetzt; Kandidaten mit den neuen Werten (S0 / S3 / S5): Seelenlaterne 79 / 42 / 16, **Glühwürmchen-Stab 73 / 35 / 12 (gewählt)**, Voodoo-Nadel 78 / 44 / 21 (steht auf der Liste zu starker Waffen), Kristallstab 75 / 47 / 20, Heilstrahl 61 / 19 / 3, Totenglocke 53 / 15 / 4. Die Blitzwerfer-Runde (auch Hochvoltbirne mit Blitzwerfer) kommt mit dem Nahkampf-Faktor nach den 2 Nahkampf-Runs des Spielers, danach Etappe 2.

### Neue Kalibrierung nach den neuen Gegnern (29.12.2026, wartet auf Entscheidung)

Auftrag: Feld- und Verteidigungs-Kalibrierung neu messen, Schnitt aller 27 Charaktere, Verschiebung der Gesamtschwierigkeit.

Schnitt `--characters` (Zufalls-Startwaffe, 150 Runs, Modell „Mensch“), Siegquote S0 / S3 / S5:

| Stand | 22 bisherige Charaktere | 5 neue | alle 27 |
|---|---|---|---|
| vor den neuen Gegnern (Commit `bc3f746`, Worktree) | 80 / 48 / 22 | – | – |
| neue Gegner, alte Kalibrierung | 73 / 36 / 14 | 72 / 36 / 13 | 73 / 36 / 14 |
| neue Gegner, neue Kalibrierung („Mensch“ unverändert) | 72 / 38 / 17 | 70 / 36 / 15 | **72 / 37 / 17** |
| dazu „Mensch“ +20 % Treffer (wie gemessen beim Quadrat-Bot) | 60 / 22 / 8 | 55 / 24 / 8 | 59 / 23 / 8 |

Befund:
- **Die neuen Gegner machen das Spiel spürbar schwerer.** Ursache: Sie kommen ab Welle 5 zusätzlich zu den bisherigen Gegnern, statt einen Teil zu ersetzen. Ab Welle 7 sind es rund 9 % mehr Gegner mit 20–38 % mehr Gesamt-HP (Welle 10: 4.135 → 5.719 HP, Welle 19: 37.401 → 45.121).
- Offensive (Treffer je Angriff) im Mittel fast gleich (Wellen 3/8/13/18: ×0,96 / 1,06 / 1,02 / 1,06), einzelne Waffen streuen (Feuerzeugwerfer höher, Kabelpeitsche niedriger). Totenglocke mit den neuen Werten 0,53 / 0,72 / 1,03 / 1,19 (mehr Overkill durch höheren Schaden).
- Verteidigung: Der Quadrat-Bot wird in den neuen Wellen öfter angegriffen (0,231 → 0,278 Versuche/s, +20 %), der Ausweich-Bot 0,018 → 0,028 (wenige Treffer, unsicher). Beide Fits landen am Rand des Suchbereichs (Exponent 0,30): Der Druck hängt in den neuen Wellen kaum noch vom DPS-Verhältnis ab (Fähigkeiten wie Teerspur, Sprung, Lichtfresser treffen auch gut aufgestellte Spieler). Neue Bot-Werte gespeichert, „Mensch“ (0,111 / 0,86 / 2,0) bleibt, bis die Nahkampf-Runs des Spielers vorliegen.
- Grablicht mit Zufalls-Startwaffe jetzt 70 / 29 / 10 (Totenglocke-Messung niedriger), Hochvoltbirne 64 / 46 / 27.

Nebenbei behoben:
- `Weapon`: Ein freigegebenes Ziel (Leuchtkristall wird beim Zerstören gelöscht) scheiterte am typisierten Parameter von `_is_valid_target` (SCRIPT ERROR im Spiel möglich); jetzt vorher `is_instance_valid`, ebenso beim Brennpunkt-Ziel.
- `sim_check -- field --apply` begann mit einer leeren Tabelle und löschte Verteidigung („human“) und Brand-Kalibrierung; jetzt werden nur Wellen und Treffer je Angriff ersetzt. „human“ und Brand aus der Sicherung wiederhergestellt.

**Entscheidung nötig:** Gesamtschwierigkeit lassen (jetzt 72 / 37 / 17) oder die Wellen-Last zurücknehmen (neue Gegner ersetzen einen Teil der bisherigen), Ziel wieder etwa 80 / 48 / 22.

## Nächste Schritte (Stand 29.12.2026)

1. ~~Restliche Grafiken im neuen Stil~~ (erledigt 29.12., siehe oben).
2. **Stufe 2, Etappe 1:** Gegner, Elites und die 5 Charaktere mit Totenglocke und Brennlinse fertig (29.12.); als Nächstes Balancing-Tabelle und STOPP; danach Etappe 2.
   - **Fester Wunsch „Grablicht“ (Grabkerze), echter Nekromant, getrennt vom Irrlicht:** getötete Gegner werden automatisch wiederbelebt und kämpfen auf seiner Seite; 35 % ihres Kontaktschadens (Startwert, skaliert mit Strom); unsterblich, solange der Nekromant lebt; bleiben über Wellen erhalten; Optik je Gegnertyp Skelett, Ghul oder Geist (klar anders als die Schattengeister des Irrlichts); höchstens 6 Diener (Startwert), neue ersetzen die schwächsten; keine Elites/Bosse; im späteren Koop zerfallen die Diener, wenn der Nekromant niedergeschlagen wird.
3. **Balancing-Runde nach den 2 Nahkampf-Runs des Spielers** (Boxer + Funkenfaust S3, Standardbirne + Kabelpeitsche S3): Nahkampf-Faktor bestätigen, dann Blitzwerfer, Voodoo-Nadel und die übrigen Kombinationen über 90 / 60 / 35 %, Lampenhammer-Fallen, Lichterkette–Funkenpistole, Vampirbirne auf S5.
4. **Später Phase 17:** lokaler Koop bis 4 Spieler und Versus mit Splitscreen und Sabotage-Shop, erst nach Abschluss von Phase 16.
