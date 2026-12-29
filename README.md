# docs.atrion.ch

Öffentliche Dokumentation von atrion, der offenen Liegenschaftsverwaltung auf Odoo 20. Gebaut mit [Zensical](https://zensical.org), Inhalte in Markdown, veröffentlicht über GitHub Pages.

## Lokal starten

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
zensical serve          # http://localhost:8000
```

### Nur lokal: Entwickler und Installation

Die Reiter **Entwickler** und **Installation** erscheinen vorerst nicht auf docs.atrion.ch: Die Konfigurationen `zensical*.toml` schliessen sie aus (`exclude_docs`, kein Menüeintrag), also keine Seiten, keine Sitemap, keine Suche, nicht in `llms.txt` und nicht im MCP-Wissen von core.atrion.ch (`site/knowledge.json` folgt dem Menü). Die CI baut sie bei jedem Pull Request genauso streng, nach `site-lokal/`, damit sie aktuell bleiben. Öffentliche Seiten dürfen sie nicht verlinken (CI-Regel R14). Lokal mit allen Reitern:

```bash
python scripts/gen_nav.py --lokal         # schreibt zensical.lokal*.toml (von Git ignoriert)
python scripts/bauen.py --kopieren
zensical serve -f zensical.lokal.toml     # Deutsch; Englisch: -f zensical.lokal.en.toml
python scripts/bauen.py --lokal           # oder alles nach site-lokal/ bauen
```

Wieder freigeben: den Ordner in `NUR_LOKAL` in `scripts/sprachen.py` streichen, `python scripts/gen_nav.py` ausführen und die Karten auf `index.md` sowie die Links auf Einrichtung und Vorprüfung wieder setzen.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `docs/installation/` | Weg der Kundin zu atrion: Pre-check, Abhängigkeiten (`audit_trail` zuerst), `atrion`, `atrion_api`. Je Schritt eine Seite mit Screenshot pro Schritt |
| `docs/benutzer/<bereich>/<thema>/` | Grundfunktionen, wie man sie in atrion bedient, je eine Seite mit Screenshot pro Schritt. Bereiche: `erste-schritte`, `im-alltag`, `administration`; darunter Themen wie `passwort` oder `finden-und-ordnen`. Jeder Ordner hat eine `index.md` mit Karten zu seinen Seiten; ihre Reihenfolge ist die Reihenfolge im Menü |
| `docs/<bereich>/…/<modul>.md` | Je atrion-Modul eine App-Seite bei ihrem Bereich (Frontmatter `modul`), Dateiname = technischer Modulname; Übersicht in `docs/entwickler/apps.md` |
| `docs/api/` | REST-API: `einrichten/` (Anleitungen mit Screenshots), `grundlagen.md`, `referenz/` (erzeugt) |
| `docs/mcp/` | MCP für KI-Agenten: `einrichten/` (Anleitungen), `mcp-server.md`, `werkzeuge/` (erzeugt, je Bereich eine Seite) |
| `docs/entwickler/` | `aufbau.md` (atrion und Odoo), `datenmodell.md` (erzeugt), `apps.md` (Übersicht der Module) |
| `docs/assets/illustration/` | Illustrationen als SVG, eingebettet per `--8<--`, Farben nur über die `ai-*`-Klassen in `atrion.css`. Wie man sie zeichnet: Skill `.claude/skills/atrion-illustration/` |
| `docs/assets/screenshots/<slug>/` | Screenshots je Seite, erzeugt von `scripts/capture_screenshots.py` |
| `docs/register.yaml` | Register: Funktion → Seite, Modul, Kontexthilfe-Sichten, Screenshot-Ordner, Vimeo-ID |
| `scripts/capture_screenshots.py` | Nimmt Screenshots und Videos aus einer laufenden atrion-Instanz auf |
| `scripts/demo_db.py` | Baut die Demodatenbank auf, sichert ihren Stand und setzt sie vor jedem Lauf zurück |
| `scripts/ui_texte.py` | Liest die Texte der Oberfläche je Sprache aus dem Odoo-Container; `capture_screenshots.py` findet damit Menüs und Knöpfe |
| `scripts/upload_vimeo.py` | Lädt geänderte Videos auf Vimeo und bettet sie ein |
| `scripts/seed_docs_db.py` | Fiktive Demodaten für die Screenshot-Datenbank |
| `docs/media.lock.json` | Hashes von Eingaben, Screenshots und Videos, Vimeo-IDs |
| `scripts/check_docs.py` | Abdeckungsprüfung (CI-Gate) |
| `scripts/uebersetzungen.py` | Meldet deutsche Seiten, die sich ohne ihre Übersetzungen geändert haben (Regel R15 in `check_docs.py`). Übersetzung nachführen, dann `--geprueft <seite>`: Das hält in `sprachen/stand.json` den Hash der deutschen Seite fest |
| `scripts/gen_nav.py` | Erzeugt die Navigation in `zensical.toml` (ohne die Reiter in `NUR_LOKAL`; mit `--lokal` zusätzlich `zensical.lokal*.toml` mit allen) |
| `scripts/abzug.py` | Übernimmt die API-Beschreibung von core (`addons/atrion_api/api/openapi.json`) und liest das Datenmodell aus dem laufenden Code: Wegwerf-Datenbank mit allen Modulen von `../core.atrion.ch` (Docker), danach die beiden nächsten Skripte. Mit `--check` nur vergleichen, mit `--nur-api` nur die API, ohne Docker. Nach jeder Änderung an Modellen, Operationen oder Abhängigkeiten in core laufen lassen |
| `scripts/gen_datenmodell.py` | Erzeugt `entwickler/datenmodell.md` und die Spalte der Abhängigkeiten in `entwickler/apps.md` aus `datenmodell.json` |
| `scripts/gen_api_referenz.py` | Erzeugt API-Referenz und MCP-Werkzeuge aus `docs/api/openapi.json` |
| `scripts/gen_fehler.py` | Erzeugt `api/errors/`: eine Seite je Fehlertyp, Texte in `fehler_texte.py`. Mit `--check --core ../core.atrion.ch` auch der Vergleich mit dem Code |
| `scripts/begriffe.py` | Prüft die Fachbegriffe gegen `begriffe.json`; `--export ../core.atrion.ch` liest die Liste neu aus den Übersetzungen des Produkts. `www.atrion.ch` hat eine Kopie der Liste |
| `scripts/gen_agenten.py` | Nach dem Bau: jede Seite als Markdown (`site/<pfad>.md`), `llms.txt` und `llms-full.txt` für KI-Agenten, dazu `knowledge.json`: alle Seiten in allen Sprachen mit dem Commit, aus dem sie gebaut sind. `docker/sync_docs.py` in core.atrion.ch holt dieses Bündel für den MCP-Server; aufbereitet wird nur hier |

Dokumentiert wird nur, was in atrion schon bedienbar ist. Neue Bereiche kommen mit den atrion-Apps dazu.

## Seitenarten

| Bereich | Pflichtabschnitte | Screenshot | Besonderes |
|---|---|---|---|
| `benutzer/` | Wer darf das, Schritte, Hinweise | Pflicht | |
| `installation/` | Voraussetzungen, Schritte, Ergebnis, Hinweise | Pflicht | Reihenfolge wie auf `installation/index.md` |
| App-Seiten (`modul:` im Frontmatter) | Zweck, Installation, Funktionen, Einstellungen, Rechte | nein | Frontmatter `modul`, `version` (aus dem Manifest), `quelle` (Commit in core.atrion.ch, den die Seite beschreibt) |

Registereinträge können `modul:` tragen (ein Name oder eine Liste): das Odoo- oder atrion-Modul, das die Funktion bringt. Gibt es dafür eine Modulseite, muss sie die Seite unter **Funktionen** verlinken (CI-Regel R10).

## Abgleich mit core.atrion.ch

Die Doku folgt dem Code. In core.atrion.ch liegt der Claude-Code-Skill `atrion-docs` (`.claude/skills/atrion-docs/`). Er läuft, wenn dort eine Funktion dazukommt oder sich ändert, und

1. vergleicht je Modul in `addons/` das Frontmatter `quelle` der Modulseite mit dem Stand des Codes (`doc_status.py`),
2. ordnet die Änderungen den drei Bereichen zu: Modulseite, Einrichtung, Benutzerseiten,
3. schreibt die Seiten nach den Regeln hier, nimmt Screenshots auf und setzt `quelle` neu,
4. lässt `check_docs.py`, `gen_nav.py --check`, `gen_api_referenz.py --check`, `gen_datenmodell.py --check`, `begriffe.py`, `bauen.py --strict` und `bauen.py --lokal --strict` laufen und öffnet einen Pull Request in diesem Repo.

## Neue Seite anlegen

1. In `scripts/capture_screenshots.py` eine Funktion mit `@seite` ergänzen, die die Schritte ausführt und je Schritt `a.bild(...)` aufruft.
2. Markdown-Datei im passenden Thema anlegen, zum Beispiel `docs/benutzer/im-alltag/finden-und-ordnen/<slug>.md`, und auf der `index.md` des Themas als Karte verlinken. Die Datei enthält Titel, ein Satz Zweck, Abschnitte **Wer darf das**, **Schritte** (nummeriert, unter jedem Schritt der Screenshot) und **Hinweise**. Menünamen so schreiben, wie sie auf dem Screenshot stehen.
3. Eintrag in `docs/register.yaml` ergänzen (mit `modul:`, wenn die Funktion aus einem bestimmten Modul kommt) und die Seite auf `index.md` des Bereichs verlinken (bestimmt die Reihenfolge im Menü).
4. Dieselbe Seite unter `sprachen/en`, `fr` und `it` anlegen und mit `python scripts/uebersetzungen.py --geprueft <seite>` festhalten. Das gilt auch nach jeder Änderung an einer deutschen Seite.
5. `python scripts/gen_nav.py` ausführen.
6. `python scripts/check_docs.py && zensical build --strict` muss grün sein.

## Screenshots neu erzeugen

Die Bilder werden öffentlich. Deshalb nie gegen eine Instanz mit echten Personen aufnehmen, auch nicht gegen `atrion.local`, sondern gegen einen eigenen Docker-Stack mit fiktiven Demodaten (Projekt `atrion-docs`, Port 8075, Datenbank `odoo_atrion_docs`). Ein Befehl macht alles, vom leeren Stack bis zu den Bildern in vier Sprachen:

```bash
pip install playwright pyyaml pillow   # einmal, in .venv; Chromium: playwright install chromium
scripts/aufnehmen.sh                                   # alles neu, in vier Sprachen
scripts/aufnehmen.sh --videos ../docs-videos           # dazu die Videos, die schon auf einer Seite stehen, in vier Sprachen
scripts/aufnehmen.sh --sprachen de mietpartei filtern  # nur einzelne Seiten
```

Der Stack nimmt den Code aus `core.atrion.ch` neben diesem Repo (`ATRION_CORE`) mit allen Addons von atrion und denselben Rollen wie die Produktion: Eingespielt wird als `odoo`, der Server läuft als `odoo_app` (`scripts/docs-stack.yml`). Geplante Aktionen laufen darin nicht. Andere Stacks bleiben unberührt; ist der Port belegt, setze `ATRION_PORT`.

`scripts/seed_docs_db.py` legt die Firma **Project atrion GmbH** an, meldet die Aufnahmen als **Max Mustermann** an und zeigt **Jutta Musterfrau** als Beispielperson, dazu einige weitere fiktive Personen mit `@example.ch`-Adressen, einen Kanal und eine Direktnachricht. Dazu kommen fiktive Verwaltungen, Teams mit Rollen, Kontakte, Parteien, Mandate in allen Status, Eigentümer mit Anteilen, Einstellungen und Dokumente.

Jeder Lauf ändert die Demodatenbank. Damit alle Läufe und alle Sprachen dieselben Daten zeigen, startet jeder Lauf vom selben gesicherten Stand. Einzeln geht es so:

```bash
python scripts/demo_db.py aufbauen        # nach jeder Änderung am Code oder am Seeder: alles neu, Stand sichern
python scripts/demo_db.py zuruecksetzen   # vor jedem Lauf und vor jeder Sprache
python scripts/capture_screenshots.py              # nur geänderte Funktionen
python scripts/capture_screenshots.py --all        # Full Run, zum Beispiel nach einem Odoo-Update
python scripts/capture_screenshots.py filtern      # eine Seite gezielt neu
python scripts/demo_db.py stoppen         # oder entfernen, mit allen Daten
```

Viewport 1440 × 900, Fullpage, de_CH, helles Design. Passwortfelder, QR-Codes und Geheimnisse werden maskiert. Die Demoperson heisst `admin`, ihr Passwort und die Schlüssel des Stacks würfelt jeder Rechner selbst (`scripts/geheimnisse.py`, Ablage `.cache/demo-geheimnisse.json`). Fehlt die Datei, hilft `demo_db.py aufbauen`.

Der Lauf klickt jede dokumentierte Funktion durch und prüft dabei die App gleich mit: Mit `BEFUNDE=/tmp/befunde.md` schreibt er Fehlermeldungen, JavaScript- und Serverfehler, nicht übersetzte Texte, die Anrede «Sie» und «ß» in eine Liste. Wie man die Liste und die Bilder auswertet, steht im Skill `.claude/skills/atrion-screenshots/SKILL.md`.

### Nur Geändertes neu aufnehmen

`docs/media.lock.json` hält je Funktion fest:

| Feld | Inhalt |
|---|---|
| `eingabe` | Hash aus den Aufnahmeschritten im Capture-Skript, den gemeinsamen Bausteinen, `seed_docs_db.py`, den installierten Odoo-Modulversionen und dem Seiteninhalt |
| `screenshots` | Hash jedes Screenshots |
| `video` | Videodatei, ihr Hash und die Eingabe, mit der es aufgenommen wurde |
| `vimeo` | Vimeo-ID und Hash der hochgeladenen Datei |

Ohne `--all` nimmt das Skript nur Funktionen neu auf, deren Eingabe sich geändert hat. Ein neuer Screenshot ersetzt den alten nur, wenn mehr als 0,3 % der Pixel sichtbar abweichen; Uhrzeiten wie «vor 3 Sekunden» erzeugen so keine Git-Änderungen. Ein einzelnes neues Wort liegt auch darunter, darum übernimmt ein Lauf mit `--all` jede Abweichung. Am Ende steht eine Zusammenfassung (neu, geändert, unverändert). Die CI prüft, dass `media.lock.json` zu den Screenshots und zum Register passt.

## Videos

Videos liegen nicht im Repo. `scripts/aufnehmen.sh --videos ../docs-videos` nimmt sie nach den Screenshots auf (Deutsch im Ordner selbst, die anderen Sprachen in `en`, `fr` und `it`), aber nur die, die schon auf einer Seite stehen; mit `--neue-videos` auch die Abläufe ohne Video. Einzeln und zum Hochladen:

```bash
pip install imageio-ffmpeg             # falls kein ffmpeg installiert ist
python scripts/capture_screenshots.py --videos ../docs-videos           # nur geänderte Abläufe
set -a; . ../local/setups/docs.env; set +a   # enthält VIMEO_TOKEN, nicht in Git
python scripts/upload_vimeo.py ../docs-videos --ordner-id 30840462   # ein Unterordner je Bereich
```

Das Capture-Skript nimmt jeden geänderten Ablauf als eigenes Video auf, Anlege-Abläufe werden dabei wirklich gespeichert (nur Demodaten) (1440 × 900, ruhiges Tempo; QR-Codes, Schlüssel und Codes sind ausgeblendet), wandelt ihn in MP4 (H.264, yuv420p, faststart) um und führt `videos.csv` (slug, Titel, Seite, Dauer, Datei).

`upload_vimeo.py` lädt nur Videos hoch, deren Datei sich gegenüber `media.lock.json` geändert hat. Bestehende ersetzt es als neue Version unter derselben Vimeo-ID, neue Funktionen bekommen ein neues Video, Videos zu entfernten Funktionen meldet es nur. Die Videos sind auf vimeo.com verborgen und nur auf docs.atrion.ch einbettbar (falls der Plan das nicht erlaubt: nicht gelistet). Danach trägt das Skript die ID in `register.yaml` und `media.lock.json` ein und bettet das Video auf der Seite nach den Schritten ein:

```html
<!-- video -->
<div class="atrion-video"><iframe src="https://player.vimeo.com/video/<ID>?dnt=1&title=0&byline=0&portrait=0" title="Video: <Titel>" allow="fullscreen; picture-in-picture" loading="lazy"></iframe></div>
<!-- /video -->
```

`dnt=1` verhindert Tracking-Cookies von Vimeo. Den Token (Personal Access Token von developer.vimeo.com/apps, Scopes public, private, create, edit, upload, video_files) nur über `VIMEO_TOKEN` übergeben und nie im Repository ablegen. Die CI verlangt für jede Vimeo-ID im Register die Einbettung auf der Seite.

## Schreibregeln

Die Doku ist für Kundinnen und Kunden: Verwaltungen, die atrion einrichten und bedienen. Was sie nicht brauchen, kommt nicht hinein (Dateipfade, Modellnamen, interne Regeln, Entwicklerdetails); technische Inhalte gehören unter `api/`, `mcp/` oder `entwickler/`.

Der Produktname heisst immer **atrion**, klein geschrieben, auch am Satzanfang, in Titeln und in Illustrationen (CI-Regel R13). Das gilt auch im Firmennamen: «Project atrion GmbH».

Deutsch (de_CH) ist die Leitsprache, ohne ß. Natürliche, ganze Sätze in der Du-Form, kurz und klar, Tabellen wo sie helfen. Für Abläufe, Status und Rollen eine Illustration statt Mermaid (Skill `atrion-illustration`).

Jede Seite hat im Frontmatter eine `description` mit 50 bis 160 Zeichen: Sie erscheint in Google und in Link-Vorschauen (Teams, LinkedIn, Slack). Ein bis zwei Sätze, was die Seite zeigt, mit dem Wort, nach dem man sucht. Titel, Vorschaubild (`assets/images/social.png`), Brotkrumen für Google und `robots.txt` kommen aus `overrides/main.html` und `docs/robots.txt`.

## CI und Veröffentlichung

Jeder Pull Request prüft Register, Pflichtabschnitte, Screenshots, Links und Navigation und baut die Website im Strict-Modus. `main` ist der Arbeitsstand: Pull Requests gehen nach `main`, die CI prüft und baut, veröffentlicht aber nicht. Veröffentlicht wird nur der Branch `production`:

```bash
git fetch origin && git push origin origin/main:production   # main live schalten
```

Jeder Push auf `production` baut und veröffentlicht auf GitHub Pages. Einstellungen dazu: *Pages → Source: GitHub Actions*, Custom domain `docs.atrion.ch`, und unter *Environments → github-pages → Deployment branches* muss `production` erlaubt sein.

Die CI schlägt fehl, wenn eine Seite im Register fehlt, eine Seite nicht im Register steht, ein Pflichtabschnitt fehlt, eine Benutzer- oder Einrichtungsseite keinen Screenshot hat, eine Modulseite kein gültiges Frontmatter hat oder eine Seite ihres Moduls nicht verlinkt, ein Link oder Bild ins Leere zeigt, eine Illustration die Regeln verletzt, eine Seite keine passende `description` hat oder der Produktname nicht klein geschrieben ist.

## Lizenz

Inhalte unter CC BY 4.0, Skripte unter MIT. Siehe [LICENSE](LICENSE).
