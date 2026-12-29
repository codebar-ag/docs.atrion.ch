---
description: "atrion API zefix_search (POST /op/zefix.search): Sucht in ZEFIX, dem zentralen Firmenindex der Schweizer Handelsregister, nach Name oder UID."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# zefix_search

`POST /api/atrion/v1/op/zefix.search`

Sucht in ZEFIX, dem zentralen Firmenindex der Schweizer Handelsregister, nach Name oder UID. Verwendet den in atrion gesetzten Zugang; ändert nichts. Um ein Unternehmen aus einem Eintrag zu aktualisieren, contact.update_from_zefix verwenden.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `zefix_search` |
| Recht | atrion User |
| Art | lesend |
| Operation | `zefix.search` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `active_only` | boolean |  | Nur Einträge, die nicht gelöscht sind. |
| `query` | string | ja | Name (mindestens drei Zeichen, der Anfang des Namens) oder UID (CHE-123.456.789). |
