# Sentier Romand (Französisch-App) – Projektstand

> Neue Session? Zuerst diese Datei lesen. Nach jedem Schritt pflegen.
> Status 01.01.2027: **Version 0.5: Belohnungen, Krimi, Klasse gegen Klasse, Prüfer, Wörter per Foto. Automatisch getestet, nicht auf echten Handys. Noch nicht auf arndt-software.de.**

## 1. Auftrag (Andre)
- Französisch-App ähnlich wie English Trail und Polski Szlak
- Für Schüler in der französischen Schweiz, die nicht mit Französisch aufgewachsen sind, bis zur Matura
- Start mit **Genf**, dafür alles fertig machen
- Erklärungen auf **Deutsch und Englisch**
- Immer Notizen machen

## 2. Entscheidungen
| Thema | Entscheidung | Von |
|---|---|---|
| Kanton | Genf zuerst | Andre |
| Hilfssprachen | Deutsch, Englisch | Andre |
| Dritte Wahl | einfaches Französisch, für alle anderen Muttersprachen | Vorschlag Claude |
| Klasse 10 und 11 | als 1. und 2. Jahr des Collège umgesetzt (nicht 10H/11H des Cycle d'orientation) | Andre sagte „passt“, Auslegung Claude |
| Name, Adresse | Sentier Romand, sentier.arndt-software.de | von Andre bestätigt (28.12.) |
| Technik | neu und schlank statt Vollkopie: Lernprinzip, Schrift und Bauweise von English Trail | Claude |
| Texte | nur gemeinfreie Auszüge, keine Verlagstexte | Claude |
| Polski Szlak, English Trail | nicht verändert | Regel |

## 3. Inhalt Version 0.1
- 12 Stationen in Genf, 192 Wörter mit Definition, 60 Sätze
- 18 Grammatikthemen, 144 Aufgaben; 28 Verben in 6 Zeiten und Formen
- 38 Fachbegriffe, 20 Stilmittel-Aufgaben, 14 Epochen, 6 Autoren aus der Romandie
- 10 Textauszüge mit Fragen, Analyse, Musterabsatz und mündlichen Fragen
- 7 Themen mit Leitfrage, Aufbau, Einleitung, Absatz und Schluss; nützliche Sätze
- Startcheck, Probeprüfung je Jahr, schriftliche (4 Std.) und mündliche Probe-Matura
- Wiederholung nach Zeitplan, Fehlerliste, eigene Wörter, Sicherungscode, offline nutzbar

## 3b. Neu in Version 0.2 (Jahre 1 und 2)
- 10 neue Orte (160 Wörter, 50 Sätze), 14 Grammatikthemen (112 Aufgaben), 70 Fachbegriffe aus dem Genfer Programm, 19 Stilmittel-Aufgaben
- 10 neue Texte: Villon, Ronsard, Labé, Maupassant, Rimbaud / Montaigne, Corneille, Racine, Pascal, La Bruyère
- 4 neue Aufsatzthemen; 15 Textsorten und Sprechformen mit Schritten, Beispiel, Aufgabe und Checkliste
- Lesetagebuch mit Lesevorschlägen (Programm verlangt mindestens 4 Werke pro Jahr), Jahresübersicht auf der Startseite, gemischte Grammatikübung
- Probeprüfung mit Schwerpunkt auf dem gewählten Jahr

## 3c. Neu in Version 0.3 (Jahre 3 und 4, Auftrag 31.12.: „baue für Genf alles fertig“)
- 10 neue Orte (160 Wörter, 50 Sätze), 17 Grammatikthemen (136 Aufgaben), 20 Stilmittel-Aufgaben, neue Fachbegriffe samt Bereich „Registres“
- 10 neue Texte: Montesquieu, Rousseau (Inégalité), Beaumarchais, Lamartine, Flaubert / Verlaine, Zola (J'accuse), Apollinaire, Valéry, Ramuz (Aline)
- 5 neue Aufsatzthemen; 12 Textsorten und Prüfungsformen, darunter Maturaarbeit, 4-Stunden-Plan, eigene Fehler korrigieren, mündliche Matura
- Seite „Die Maturaprüfung in Französisch“, Maturaliste im Lesetagebuch, 20-Minuten-Sprechtimer
- 12 weitere Lesevorschläge, je Jahr mindestens ein Autor aus der Westschweiz (das verlangt das Programm in Jahr 3 und 4)

## 3d. Neu in Version 0.4 (Wünsche 31.12.: „besser als Duolingo“, „gegeneinander“, „Linien verbinden“, „süchtig machen, mit der App zu lernen“)
- **Linien von Genf** (`src/play.js`): 21 Stationen, je 8 Züge, Stern-Stationen 3 Punkte, 3 richtige hintereinander +2. Gegen Computer (3 Stufen), zu zweit an einem Handy, Karte des Tages. Idee aus BIOGLOW „Grüne Wege“ (Runde 19), Karte und Regeln eigene
- **Live-Duell** über supabase.arndt-software.de (Kanal `sr_live_<Code>`, nichts wird gespeichert). Mit zwei Fenstern über den echten Server getestet
- **Duell mit Code**, **Wochen-Challenge** (`SEMAINE-nnn-Jahr`), Rangliste auf dem Gerät
- Stationen sammeln, 6 Ränge, Revanche. Bewusst keine Serien, Herzen, Strafen oder Push-Nachrichten
- Fragen wiederholen sich seltener (Idee aus BIOGLOW Runde 18): erst Neues, dann das, was am längsten her ist
- Codes hängen an Inhalt und Reihenfolge: Beide Handys brauchen dieselbe Version, sonst Hinweis
- Upload-Skripte wie bei English Trail, Anleitung: `docs/ONLINE_STELLEN.md`. **RELEASE.txt immer als letzte Datei schreiben, sie löst den Upload aus**

## 3e. Neu in Version 0.5 (Auftrag 01.01.2027: „setze alles um“, alle fünf Ideen)
- **Belohnungen** (`src/extra.js`, `REW`): 16 Linienfarben, Zeichen und Karten. Reine Optik, kein Vorteil im Spiel, nichts geht verloren
- **Krimi „L'Heure bleue“** (`content/krimi.py`): 8 Folgen, eigene Geschichte, Museum und Personen erfunden. Jede Folge braucht 3 von 4 richtigen Antworten. Nächste Folge am Montag oder beim Erreichen des Wochenziels
- **Klasse gegen Klasse:** Team-Code, zwei Teams, Woche Montag bis Sonntag. Server: `deploy/supabase_sentier.sql`. Je Gerät höchstens 30 Stationen am Tag, 80 Geräte je Code, Teamwechsel erst nächste Woche, Löschung nach 30 Tagen. Keine Namen
- **Prüfer für die mündliche Matura:** zu jedem Text 6 Antworten, danach Rückmeldung. Mit KI nur nach Zustimmung (`deploy/functions/sr-exam`), sonst feste Fragen. Bei Ausfall oder Tageslimit geht es mit festen Fragen weiter. Gespräche werden nicht gespeichert
- **Wörter per Foto oder Liste:** Texterkennung läuft auf dem Handy (`ocr/`, aus English Trail, dazu Französisch). Das Foto verlässt das Gerät nicht. Die Artifact-Vorschau kann nur die Liste
- Fehler beim Test gefunden und behoben: Ein Wort ohne Bedeutung wurde als fertig gespeichert
- Prüfungen: 27 Kernlogik, 196 Oberfläche 0.5 (`tests/extra_test.py`), 32 Server (`tests/server_test.mjs`). KI-Antworten nur mit nachgebautem Anbieter getestet, Team-Server nur lokal

## 4. Noch nicht enthalten (gegenüber English Trail)
Freies KI-Gespräch, Konto und Geräte-Abgleich, Sprechtest, Eltern-Bereich.

## 5. Quellen
- Collège de Genève, Programme de français, Version 2021 (edu.ge.ch): Epochen, Begriffe, Textsorten je Jahr
- Directives maturité Juin 2024, Collège Rousseau: schriftlich 4 Stunden, Notenskala 1–6. Regeln speziell für Französisch stehen dort nicht.
- Auszüge Zola, Molière, Voltaire mit Online-Ausgaben verglichen. Am 28.12. auch alle Texte der Jahre 1 und 2 verglichen (teils nur anhand von Suchauszügen). Am 31.12. die übrigen vier alten und alle zehn neuen Texte verglichen (teils nur anhand von Suchauszügen).
- Collège de Genève, Dispositions internes examens de maturité, 06.12.2022: schriftlich 4 Std., mündlich 20 Min., Vorbereitung 20 oder 40 Min., Stoff Jahr 3 und 4 (vor allem 4), liste de maturité. Das Dokument war nur in Auszügen lesbar: **Form der Aufgaben und erlaubte Hilfsmittel in Französisch sind offen.**

## 6. Technik
- Inhalte: `content/*.py`, Englisch: `content/en.py` (gleiche Reihenfolge, Build bricht bei fehlender Zeile ab)
- Ausbau 0.2: `content/j12_*.py` (Englisch steht direkt in jeder Zeile), Oberflächentexte Englisch: `content/ui2.py`
- Ausbau 0.3: `content/j34_*.py` (hängt an die Listen aus `j12_*.py` an)
- `checks/ids_v01.json` und `ids_v02.json` sichern die alte Reihenfolge, damit Lernstände gültig bleiben
- Code: `src/core.js` (Logik), `src/app.js` (Oberfläche), `src/app.css`
- Build: `python3 build.py`; alles prüfen: `bash checks/run_all.sh --ui`; Live-Duell über den echten Server: `REAL=1 python3 tests/play_test.py`
- Speicher-Schlüssel `sentier_romand_v1` nie ändern. Wörter, Aufgaben und IDs nur hinten anhängen.
- Spiele: `src/play.js`, Neues aus 0.5: `src/extra.js` (werden beim Build in app.js eingesetzt)
- Release: `VER` in app.js und Cache-Name in sw.js erhöhen

## 7. Offen
1. Muttersprachler, am besten eine Lehrperson aus Genf, prüft Texte und Musterlösungen
2. Bei einer Lehrperson klären: genaue Form der schriftlichen Matura, erlaubte Hilfsmittel, 20 oder 40 Minuten Vorbereitung
3. Veröffentlichen: leeres GitHub-Repo `sentier-romand` anlegen und weiter nach `docs/ONLINE_STELLEN.md`
4. Danach: KI-Gespräch, Sprechtest, mehr Texte des 20. Jahrhunderts
3b. Server für 0.5: SQL und Edge Function `sr-exam` nach `docs/ONLINE_STELLEN.md`, Punkt 5
4b. Französisch und Lösung des Krimis von einem Muttersprachler gegenlesen lassen
4c. Auf echten Handys testen: Foto, Live-Duell, Team
5. Weitere Kantone (Waadt recherchiert: 1.–3. Jahr, ebenfalls Dissertation und mündliche Textanalyse)
