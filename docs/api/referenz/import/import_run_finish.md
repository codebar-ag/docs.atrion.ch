---
description: "atrion API import_run_finish (POST /import_runs/{id}/finish): Schliesst einen laufenden Importlauf ab und speichert seinen Bericht: Zahlen je Art von Daten, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# import_run_finish

`POST /api/atrion/v1/import_runs/{id}/finish`

Schliesst einen laufenden Importlauf ab und speichert seinen Bericht: Zahlen je Art von Daten, keine Personendaten. Nur der Benutzer, der den Lauf gestartet hat, oder atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `import_run_finish` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `import_run.finish` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `report` | Objekt | ja | Nur Zahlen, je Art von Daten: {"contact": {"source": 1916, "created": 1900, "skipped": 10, "refused": 6}}. Namen in snake_case, Zahlen mindestens 0; nie Werte von Datensätzen. Feste Bedeutung: source (Datensätze im Altsystem), created, updated, skipped (bewusst ausgelassen), refused (von atrion abgelehnt), merged; weitere sind erlaubt. |
