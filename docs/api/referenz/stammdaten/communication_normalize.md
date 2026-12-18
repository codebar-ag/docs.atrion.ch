---
description: "atrion API communication_normalize (POST /op/communication.normalize): Formatiert und prüft Telefonnummern und E-Mail-Adressen genau so, wie atrion sie beim …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# communication_normalize

`POST /api/atrion/v1/op/communication.normalize`

Formatiert und prüft Telefonnummern und E-Mail-Adressen genau so, wie atrion sie beim Speichern eines Kontakts ablegt: Nummern in E.164 nach dem Land, E-Mail-Adressen in Kleinbuchstaben. Ändert nichts.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `communication_normalize` |
| Recht | atrion User |
| Art | lesend |
| Operation | `communication.normalize` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `items` | Liste von object | ja | Die Werte, höchstens 500. |
