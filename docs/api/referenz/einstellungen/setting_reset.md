---
description: "atrion API setting_reset (POST /settings/{id}/reset): Setzt eine Einstellung auf den Standard zurück oder entfernt mit mandate den eigenen Wert dieses Mandats."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# setting_reset

`POST /api/atrion/v1/settings/{id}/reset`

Setzt eine Einstellung auf den Standard zurück oder entfernt mit mandate den eigenen Wert dieses Mandats. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `setting_reset` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `setting.reset` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `mandate` | uuid |  | Entfernt den eigenen Wert dieses Mandats; es gilt wieder der Wert der Instanz. |
