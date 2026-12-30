---
description: "atrion API quality_check_update (PATCH /quality_checks/{id}): Ändert Felder der Datenprüfung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_check_update

`PATCH /api/atrion/v1/quality_checks/{id}`

Ändert Felder der Datenprüfung. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `quality_check_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `quality_check.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `batch_size` | integer |  | Datensätze, die geprüft werden, bevor die Befunde gespeichert werden, 1 bis 1000; für Prüfungen, die ein Register online abfragen. |
| `enabled` | boolean |  | True: Sie läuft im Hintergrund in ihrem Intervall. |
| `interval` | string: `daily`, `weekly`, `monthly` |  | Intervall |
| `name` | string |  | Name |
| `purpose` | string |  | Wonach die Prüfung sucht. |
