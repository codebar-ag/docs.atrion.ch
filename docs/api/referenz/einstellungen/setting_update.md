---
description: "atrion API setting_update (PATCH /settings/{id}): Ändert Felder einer Einstellung."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# setting_update

`PATCH /api/atrion/v1/settings/{id}`

Ändert Felder einer Einstellung. Weggelassene Felder bleiben, wie sie sind.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `setting_update` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `setting.update` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `mandate` | uuid |  | Setzt den eigenen Wert dieses Mandats statt des Werts der Instanz. |
| `value` | Objekt | ja | Der neue Wert: true oder false, eine Zahl oder ein Text, je nach Typ der Einstellung. Ein leerer Text ist kein Wert: Es gilt der Standard. |
