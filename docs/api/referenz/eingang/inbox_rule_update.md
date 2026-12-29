---
description: "atrion API inbox_rule_update (PATCH /inbox_rules/{id}): Ändert Felder der Regel des Eingangs."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# inbox_rule_update

`PATCH /api/atrion/v1/inbox_rules/{id}`

Ändert Felder der Regel des Eingangs. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `inbox_rule_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `inbox_rule.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `filing` | string: `check`, `auto` |  | check: immer eine Person legt ab; auto: atrion legt selbst ab, wenn alles eindeutig ist. |
| `task` | string |  | Was dann zu tun ist. |
| `task_user` | Wert: Id oder Code |  | Wer bei jedem abgelegten Dokument eine Aufgabe erhält. |
