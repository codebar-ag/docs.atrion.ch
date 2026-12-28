---
description: "atrion API management_unit_update (PATCH /management_units/{id}): Ändert Felder der Verwaltung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# management_unit_update

`PATCH /api/atrion/v1/management_units/{id}`

Ändert Felder der Verwaltung. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `management_unit_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `management_unit.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `address_contact` | Wert: Id oder Code |  | Adresse und Absender der Briefe dieser Verwaltung. |
| `code` | string |  | Fester technischer Schlüssel; fehlt er, bekommt die Verwaltung die nächste freie Nummer (Startwert in den Einstellungen). |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `letterhead_color` | string |  | Farbe des Namens und der Titel, z. B. #0B1F3A. |
| `letterhead_font` | string: `outfit`, `open_sans`, `roboto` |  | Schriftart |
| `letterhead_footer` | string |  | Unten auf jeder Seite; ohne Eingabe die Absenderzeile. |
| `letterhead_line_color` | string |  | Farbe der Linien in Tabellen und über der Fusszeile, z. B. #C3CFDB. |
| `letterhead_logo` | string |  | Die Bilddatei (PNG, JPEG oder SVG) in Base64; null entfernt das Logo. |
| `letterhead_place` | string |  | Vor dem Datum; ohne Eingabe der Ort der Verwaltung. |
| `letterhead_sender` | string |  | Die Zeilen oben rechts auf den Dokumenten; ohne Eingabe die Adresse der Verwaltung. |
| `letterhead_sender_line` | string |  | Eine Zeile über dem Empfänger im Adressfenster; ohne Eingabe Name und Adresse der Verwaltung. |
| `letterhead_window` | string: `right`, `left` |  | Seite des Fensters der Couverts; SN 010130 erlaubt beide. |
| `name` | string |  | Name |
| `sequence` | integer |  | Reihenfolge |
| `teams` | Liste von Wert: Id oder Code |  | Die Teams, die für diese Verwaltung arbeiten; ihre Mitglieder sehen ihre Mandate. |
