---
modul: l10n_ch_locality
version: 20.0.1.33.0
quelle: f191fce9
description: "Ortschaften und Gemeinden: amtliche Postleitzahlen, Gemeinden, Bezirke, Kantone und Strassen der Schweiz in atrion, laufend aktualisiert."
---

# Ortschaften und Gemeinden

Die amtlichen Postleitzahlen, Ortschaften, Gemeinden und Bezirke der Schweiz und von Liechtenstein, jeden Monat aktuell, dazu die 26 Kantone und auf Wunsch das Strassenverzeichnis der Post.

## Zweck

Die App lädt die offiziellen Verzeichnisse und hält sie aktuell:

| Verzeichnis | Quelle | Was darin steht |
|---|---|---|
| Postleitzahlen | swisstopo, amtliches Ortschaftenverzeichnis | Postleitzahl mit Zusatzziffer, Ortschaft, Kanton, Gemeinde, Sprache, Koordinaten und Gültigkeit |
| Gemeinden und Bezirke | Bundesamt für Statistik (BFS) | Gemeinden mit BFS-Nummer, Bezirk und Kanton, bei einer Fusion mit der Nachfolgegemeinde |
| Strassen und Hausnummern | Die Post, Strassenverzeichnis (für Geschäftskunden kostenlos, mit Zugang) | Strassen mit Postleitzahl, Ort und Kanton, ihre Hausnummern sowie Postfach- und Firmen-Postleitzahlen |

Bei jedem Kontakt mit einer Adresse in der Schweiz oder in Liechtenstein folgen Ort, Kanton und Gemeinde der Postleitzahl. Tippst du eine Postleitzahl ein, setzt atrion den Ort und den Kanton; gibt es zu einer Postleitzahl mehrere Ortschaften, wählst du den passenden Ort. Eine unbekannte Postleitzahl ergibt nur einen Hinweis, speichern kannst du trotzdem.

Nach jeder Aktualisierung gleicht atrion die Adressen aller bestehenden Kontakte ab: Ort, Kanton und Gemeinde werden ergänzt oder korrigiert, wenn sie nicht mehr zum Verzeichnis passen. Wie viele Kontakte korrigiert wurden, steht im Protokoll der Aktualisierung.

## Installation

Wird mit [atrion](../verwaltung/atrion.md) automatisch installiert, die Vorprüfung zählt die App zu den nötigen Modulen. Die App selbst hängt nicht von atrion ab und lässt sich auch in einer anderen Odoo-Datenbank nutzen.

Gleich nach der Installation lädt die App die Postleitzahlen und Gemeinden zum ersten Mal, danach einmal im Monat den neusten Stand. Dafür muss der Server `data.geo.admin.ch` und `www.agvchapp.bfs.admin.ch` erreichen; das richtet dein Hosting-Partner ein. Bis zum ersten Laden meldet die Vorprüfung eine Warnung. Das Strassenverzeichnis der Post lädt die App, sobald der Zugang der Post in den Einstellungen steht, danach alle zwei Wochen.

## Funktionen

| Funktion | Wo |
|---|---|
| Postleitzahlen ansehen und suchen, nach Postleitzahl, Ort, Gemeinde oder Kanton | **Stammdaten › Register › Postleitzahlen** |
| Gemeinden ansehen, mit Bezirk, Kanton, Ortschaften und Fusionen | **Stammdaten › Register › Gemeinden** |
| Bezirke ansehen | **Stammdaten › Register › Bezirke** |
| Die 26 Kantone ansehen, mit BFS-Nummer und Kürzel; ein Kanton öffnet sich mit seinen Gemeinden und Bezirken | **Stammdaten › Register › Kantone** |
| Strassen der Post ansehen und suchen, nach Name, Postleitzahl, Ort oder Kanton; eine Strasse öffnet sich mit ihren Hausnummern | **Stammdaten › Register › Strassen** |
| Protokoll der Aktualisierungen, Aktualisierung von Hand starten | **Schweizer Register › Quellen › Ortschaften und Gemeinden** |
| Ort, Kanton und Gemeinde aus der Postleitzahl | Adresse eines Kontakts in **Verwaltung › Kontakte › Kontakte** |

Die App **Schweizer Register** auf dem Startbildschirm sehen nur Administratoren der Einstellungen. Sie hat zwei Menüs: **Quellen** mit den Aktualisierungen der **Ortschaften und Gemeinden**, des **Landesindexes** und des **Bankenstamms** und dem **Referenzzinssatz**, und **Einstellungen**. atrion zeigt unter **Stammdaten › Register** nur die Listen; aktualisiert wird ausschliesslich in **Schweizer Register**.

Jeden Kanton gibt es genau einmal. Sein Name erscheint in der Sprache der Person, die gerade arbeitet, und die Suche findet ihn in jeder Sprache, zum Beispiel mit «Genève» oder «Genf».

Die Verzeichnisse sind nur zum Lesen da: Ändern kann sie nur die Aktualisierung. Verschwundene Einträge werden archiviert, nie gelöscht, damit alte Adressen ihren Bezug behalten. Eine Gemeinde zeigt darum auch ihre archivierten Ortschaften und unter **Vorgänger** die Gemeinden, die in ihr aufgegangen sind. Einzig Strassen und Hausnummern der Post löscht atrion, und erst, wenn sie in zwei Dateien hintereinander fehlen. Angebundene Programme und KI-Assistenten lesen Postleitzahlen und Gemeinden über die [atrion API](../../api/referenz/stammdaten/index.md) und die [MCP-Werkzeuge](../../mcp/werkzeuge/stammdaten.md).

## Einstellungen

Unter **Einstellungen › Schweizer Register**, Block **Ortschaften und Gemeinden**:

| Einstellung | Bedeutung |
|---|---|
| **Automatisch aktualisieren** | Aktualisierung ein oder aus (Standard ein), täglich, wöchentlich oder monatlich (Standard monatlich), mit dem Tag der nächsten Aktualisierung |
| **Jetzt aktualisieren** | Startet die Aktualisierung sofort |
| **Aktualisierungen** | Das Protokoll aller Läufe, je Lauf mit den Zahlen **Neu**, **Geändert**, **Nicht mehr gültig** und **Unverändert**; beim Strassenverzeichnis der Post zählen Strassen und Hausnummern mit |
| **Kantonswappen anzeigen** | Zeigt in den Registern das Wappen neben dem Kanton (Standard aus). Das Gesetz schränkt den Gebrauch von Wappen ein; kläre ihn, bevor du sie einschaltest |

Im Block **Strassenverzeichnis der Post** schaltest du die Aktualisierung der Strassen, Hausnummern und Postfach-Postleitzahlen der Post ein und trägst den technischen Benutzer und das Passwort ein, die du von der Post erhältst. Ohne das Strassenverzeichnis prüft atrion keine Strassen und Hausnummern: Die [Datenprüfung](../datenqualitaet/index.md) **Postadressen** und die Adressprüfung über die API melden dann einen Fehler, statt jede Adresse als unbekannt zu melden.

Jede Änderung, die eine Aktualisierung an den Verzeichnissen macht, steht im [Audit](../administration/audit/audit_trail.md) mit dem Lauf, aus dem sie kommt.

Eine Aktualisierung bricht ab, ohne etwas zu ändern, wenn die neue Datei deutlich weniger Einträge enthält als die bisherige; so macht eine unvollständige Datei die Verzeichnisse nicht leer.

## Rechte

| Rolle | Darf |
|---|---|
| **atrion User** | Postleitzahlen, Gemeinden, Bezirke, Kantone und Strassen ansehen |
| **Administrator der Einstellungen** | zusätzlich in der App **Schweizer Register** das Protokoll der Aktualisierungen ansehen und eine Aktualisierung starten, und die Einstellungen ändern |
