---
description: "atrion API price_index_update (PATCH /price_indexes/{id}): Ändert Felder des Landesindex der Konsumentenpreise."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# price_index_update

`PATCH /api/atrion/v1/price_indexes/{id}`

Ändert Felder des Landesindex der Konsumentenpreise. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `price_index_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `price_index.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `base_month` | date |  | Indexbasis: der Monat mit dem Indexstand 100. Nur Werte auf derselben Basis lassen sich vergleichen. |
| `month` | date |  | Erster Tag des Monats. |
| `published_on` | date |  | Null gilt ab dem zweiten Monat nach dem Monat als veröffentlicht. |
| `value` | number |  | Totalindex des Bundesamts für Statistik (BFS). Ein hier geänderter Wert bleibt, was eine Aktualisierung auch bringt. |
