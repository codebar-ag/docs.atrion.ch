---
description: "atrion API price_index_create (POST /price_indexes): Legt einen Wert des Landesindex der Konsumentenpreise an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# price_index_create

`POST /api/atrion/v1/price_indexes`

Legt einen Wert des Landesindex der Konsumentenpreise an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `price_index_create` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `price_index.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `base_month` | date | ja | Indexbasis: der Monat mit dem Indexstand 100. Nur Werte auf derselben Basis lassen sich vergleichen. |
| `month` | date | ja | Erster Tag des Monats. |
| `published_on` | date |  | Null gilt ab dem zweiten Monat nach dem Monat als veröffentlicht. |
| `value` | number | ja | Totalindex des Bundesamts für Statistik (BFS). Ein hier geänderter Wert bleibt, was eine Aktualisierung auch bringt. |
