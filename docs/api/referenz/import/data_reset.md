---
description: "atrion API data_reset (POST /op/data.reset): Löscht vor dem Go-live alle Geschäftsdaten von atrion: Mitgliedschaften, Mandate mit ihrer Firma, Parteien, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# data_reset

`POST /api/atrion/v1/op/data.reset`

Löscht vor dem Go-live alle Geschäftsdaten von atrion: Mitgliedschaften, Mandate mit ihrer Firma, Parteien, Kontakte mit Adressen, Kommunikationen und Bankkonten sowie die Verwaltungen und Branchen, die der Import gebracht hat. Die Nummerierung beginnt von vorn. Benutzer, Einstellungen, API-Clients, Odoo-Kontakte und das Audit bleiben. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `data_reset` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `data.reset` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `database` | string | ja | Name der Datenbank, als Bestätigung, dass das richtige atrion gemeint ist. |
