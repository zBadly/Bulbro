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
| 27.12.2026 | 4a | Simulator kalibriert (Treffer je Angriff aus echten Wellen); Auswertung neu: Ranking dreht sich, absolute Werte unsicher, Entscheidung zur Verteidigungs-Kalibrierung offen |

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
