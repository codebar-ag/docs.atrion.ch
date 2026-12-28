---
description: "atrion API unit_archive (POST /units/{id}/archive): Archiviert ein Objekt ab einem Tag mit einem Grund: Seine Belegung endet am Vortag, und sein Status ist …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# unit_archive

`POST /api/atrion/v1/units/{id}/archive`

Archiviert ein Objekt ab einem Tag mit einem Grund: Seine Belegung endet am Vortag, und sein Status ist beendet. Nichts wird gelöscht. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `unit_archive` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `unit.archive` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler läuft die Anfrage neu. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date |  | Erster Tag, an dem das Objekt nicht mehr besteht, heute oder früher; Standard heute. Seine Belegung endet am Vortag. |
| `reason` | string | ja | Warum, z. B. mit 12/102 zusammengelegt. |
| `successors` | Liste von uuid |  | Objekte derselben Liegenschaft, die es ersetzen: das Objekt, in das es zusammengelegt wurde, oder die Objekte, in die es aufgeteilt wurde. |
