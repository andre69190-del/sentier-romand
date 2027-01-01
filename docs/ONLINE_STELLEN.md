# Sentier Romand online stellen (gleiches Vorgehen wie bei English Trail)

Ziel: https://sentier.arndt-software.de. Dauer etwa 10 Minuten. DNS ist nicht nötig, der Wildcard-Eintrag `*.arndt-software.de` zeigt schon auf den Server.

## 1. GitHub: leeres Repo anlegen
1. https://github.com/new öffnen, Owner `andre69190-del`
2. Repository name: `sentier-romand`
3. **Public** wählen. README, .gitignore und Lizenz **nicht** ankreuzen
4. **Create repository**

## 2. PC: hochladen
1. Ordner `Desktop\Cowork\SentierRomand` öffnen
2. `einrichten_github.bat` doppelklicken, bei Nachfrage im Browser bei GitHub anmelden
3. Am Ende muss „Fertig“ stehen. Das Skript richtet auch die Windows-Aufgabe „Sentier Romand Auto-Upload“ ein (alle 10 Minuten, nur wenn RELEASE.txt neu ist)

## 3. Coolify: App anlegen
1. https://coolify.arndt-software.de → das Projekt, in dem English Trail liegt → **+ New** → **Public Repository**
2. URL `https://github.com/andre69190-del/sentier-romand`, Branch `main`, Build Pack **Dockerfile**, Base Directory `/` → **Continue**
3. **Domains:** Feld ganz leeren (Strg+A, Entf), dann `https://sentier.arndt-software.de`. Steht dort `http://https://`, kommt „Invalid URL“
4. **Ports Exposes:** `80` → **Save** → **Deploy**, warten bis „Running“

## 4. Webhook: Updates automatisch veröffentlichen
1. Coolify → App → **Webhooks** → Manual Git Webhooks → GitHub: eigenes langes Geheimwort eintragen → **Save**, URL kopieren
2. GitHub → Repo → **Settings → Webhooks → Add webhook**: Payload URL = kopierte URL, Content type `application/json`, Secret = dasselbe Geheimwort, „Just the push event“ → **Add webhook**
3. In der Liste muss ein grüner Haken stehen. Ohne Webhook bleibt die Seite auf der alten Version stehen (war bei English Trail so)
4. Das Geheimwort nie in eine Datei im Repo schreiben, das Repo ist öffentlich

## 5. Supabase: zwei Zusatzschritte für Version 0.5
Ohne diese Schritte läuft die App vollständig, nur „Klasse gegen Klasse“ meldet „noch nicht eingerichtet“, und der Prüfer stellt feste Fragen statt KI-Fragen.

### 5a. Tabellen für „Klasse gegen Klasse“ und das KI-Limit (2 Minuten)
1. Supabase Studio → **SQL Editor**
2. Ganzen Inhalt von `deploy/supabase_sentier.sql` einfügen → **Run**. Nochmal ausführen schadet nicht

### 5b. KI-Prüfer (5 Minuten, wenn das KI-Gespräch von English Trail schon läuft)
1. Coolify → Ressource **Supabase** → Dienst **supabase-edge-functions** → **Storages** → **+ Add** → **File Mount**
2. Destination Path: `/home/deno/functions/sr-exam/index.ts`
3. Content: ganzer Inhalt von `deploy/functions/sr-exam/index.ts` → **Save**
4. Die Variablen `LLM_BASE_URL`, `LLM_API_KEY`, `LLM_MODEL` sind dieselben wie bei English Trail. Fehlen sie noch: dort `docs/KI_GESPRAECH.md`, Schritte 2 und 3b
5. Oben bei Supabase **Redeploy** (nicht nur Restart)

Grenzen: 30 KI-Antworten pro Gerät und Tag, 400 für alle zusammen. Ändern mit `EXAM_DAILY_LIMIT` und `EXAM_DAILY_TOTAL` (wie die LLM-Zeilen im Compose ergänzen). Das Kontingent beim KI-Anbieter teilen sich Prüfer und English Trail.

Der KI-Schlüssel gehört nur in Coolify, nie in eine Datei im Repo.

## 6. Prüfen
- https://sentier.arndt-software.de am Handy öffnen, „Zum Startbildschirm hinzufügen“
- Live-Duell mit zwei Handys
- Spielen → Klasse gegen Klasse: Code erzeugen, am zweiten Handy beitreten
- Schreiben → Mit dem Prüfer üben → „Mit KI“
- Ich → Meine Wörter → Foto oder Liste: eine Wörterliste fotografieren
- Danach Karte auf der Startseite arndt-software.de ergänzen (homepage/index.html, sitemap.xml)
