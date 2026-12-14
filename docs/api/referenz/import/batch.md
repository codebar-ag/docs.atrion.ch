---
description: "atrion API batch (POST /batch): Bis zu 500 Operationen ausführen"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# batch

`POST /api/atrion/v1/batch`

Die Einträge laufen der Reihe nach, jeder in einem eigenen Savepoint: Ein fehlgeschlagener Eintrag hält die anderen nicht auf. Ein Ergebnis je Eintrag. Eine Begrenzung der Anfragen zählt den Stapel einmal.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | nur REST |
| Recht | je nach Operation |
| Art | – |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `entries` | Liste von object | ja |  |
| `import_run` | integer |  | Id eines laufenden Importlaufs: Jeder Eintrag gehört dazu. Wie der Header atrion-Import-Run. |
