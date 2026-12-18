---
modul: l10n_ch_locality
version: 20.0.1.14.0
quelle: 98b52c1
description: "Ortschaften und Gemeinden: amtliche Postleitzahlen, Gemeinden und Bezirke der Schweiz in atrion, monatlich aktualisiert, mit korrekten Adressen."
---

# Ortschaften und Gemeinden

Die amtlichen Postleitzahlen, Ortschaften, Gemeinden und Bezirke der Schweiz und von Liechtenstein, jeden Monat aktuell.

## Zweck

Die App lädt zwei offizielle Verzeichnisse und hält sie aktuell:

| Verzeichnis | Quelle | Was darin steht |
|---|---|---|
| Postleitzahlen | swisstopo, amtliches Ortschaftenverzeichnis | Postleitzahl mit Zusatzziffer, Ortschaft, Kanton, Gemeinde, Sprache, Koordinaten und Gültigkeit |
| Gemeinden und Bezirke | Bundesamt für Statistik (BFS) | Gemeinden mit BFS-Nummer, Bezirk und Kanton, bei einer Fusion mit der Nachfolgegemeinde |

Bei jedem Kontakt mit einer Adresse in der Schweiz oder in Liechtenstein folgen Ort, Kanton und Gemeinde der Postleitzahl. Tippst du eine Postleitzahl ein, setzt atrion den Ort und den Kanton; gibt es zu einer Postleitzahl mehrere Ortschaften, wählst du den passenden Ort. Eine unbekannte Postleitzahl ergibt nur einen Hinweis, speichern kannst du trotzdem.

Nach jeder Aktualisierung gleicht atrion die Adressen aller bestehenden Kontakte ab: Ort, Kanton und Gemeinde werden ergänzt oder korrigiert, wenn sie nicht mehr zum Verzeichnis passen. Wie viele Kontakte korrigiert wurden, steht im Protokoll der Aktualisierung.

## Installation

Wird mit [atrion](../verwaltung/atrion.md) automatisch installiert, die Vorprüfung zählt die App zu den nötigen Modulen. Die App selbst hängt nicht von atrion ab und lässt sich auch in einer anderen Odoo-Datenbank nutzen.

Die App bringt den aktuellen Stand der Verzeichnisse mit und lädt ihn bei der Installation: Eine neue oder zurückgesetzte Datenbank hat die Postleitzahlen und Gemeinden sofort, auch ohne Internet. Im Protokoll steht dieser Lauf mit dem Auslöser **Mitgeliefert**. Danach holt die Aktualisierung einmal im Monat den neusten Stand. Dafür muss der Server `data.geo.admin.ch` und `www.agvchapp.bfs.admin.ch` erreichen; das richtet dein Hosting-Partner ein. Geht das nicht, lädst du die Dateien selbst hoch (siehe Einstellungen).

## Funktionen

| Funktion | Wo |
|---|---|
| Postleitzahlen ansehen und suchen, nach Postleitzahl, Ort, Gemeinde oder Kanton | **Stammdaten › Register › Postleitzahlen** |
| Gemeinden ansehen, mit Bezirk, Kanton, Ortschaften und Fusionen | **Stammdaten › Register › Gemeinden** |
| Bezirke ansehen | **Stammdaten › Register › Bezirke** |
| Protokoll der Aktualisierungen, Aktualisierung von Hand starten, Datei hochladen | **Schweizer Register › Ortschaften und Gemeinden** |
| Ort, Kanton und Gemeinde aus der Postleitzahl | Adresse eines Kontakts in **Verwaltung › Kontakte › Kontakte** |

Die App **Schweizer Register** auf dem Startbildschirm sehen nur Administratoren der Einstellungen. atrion zeigt unter **Stammdaten › Register** nur die Listen; aktualisiert wird ausschliesslich in **Schweizer Register**.

Die Verzeichnisse sind nur zum Lesen da: Ändern kann sie nur die Aktualisierung. Verschwundene Einträge werden archiviert, nie gelöscht, damit alte Adressen ihren Bezug behalten. Angebundene Programme und KI-Assistenten lesen Postleitzahlen und Gemeinden über die [atrion API](../../api/referenz/stammdaten/index.md) und die [MCP-Werkzeuge](../../mcp/werkzeuge/stammdaten.md).

## Einstellungen

Unter **Einstellungen › Schweizer Register**, Block **Ortschaften und Gemeinden**:

| Einstellung | Bedeutung |
|---|---|
| **Automatisch aktualisieren** | Aktualisierung ein oder aus (Standard ein), täglich, wöchentlich oder monatlich (Standard monatlich), mit dem Tag der nächsten Aktualisierung |
| **Jetzt aktualisieren** | Startet die Aktualisierung sofort |
| **Aktualisierungen** | Das Protokoll aller Läufe mit neuen, geänderten und archivierten Einträgen, beim Strassenverzeichnis der Post auch mit den Strassen und Hausnummern |

Im Block **Strassenverzeichnis der Post** schaltest du die Aktualisierung der Strassen, Hausnummern und Postfach-Postleitzahlen der Post ein und trägst den technischen Benutzer und das Passwort ein, die du von der Post erhältst.

Für Server ohne Zugang zu den Quellen lädst du die Dateien von swisstopo und vom BFS in der App **Schweizer Register** selbst hoch.

Eine Aktualisierung bricht ab, ohne etwas zu ändern, wenn die neue Datei deutlich weniger Einträge enthält als die bisherige; so macht eine unvollständige Datei die Verzeichnisse nicht leer.

## Rechte

| Rolle | Darf |
|---|---|
| **atrion User** | Postleitzahlen, Gemeinden und Bezirke ansehen |
| **Administrator der Einstellungen** | zusätzlich in der App **Schweizer Register** das Protokoll der Aktualisierungen ansehen, eine Aktualisierung starten und Dateien hochladen, und die Einstellungen ändern |
