---
description: "atrion API property_end (POST /properties/{id}/end): Beendet eine Liegenschaft im Entwurf oder aktiv an einem Tag, mit einem Grund: Ihre Belegung und ihr …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_end

`POST /api/atrion/v1/properties/{id}/end`

Beendet eine Liegenschaft im Entwurf oder aktiv an einem Tag, mit einem Grund: Ihre Belegung und ihr Eigentum enden am selben Tag. Danach archivieren. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `property_end` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `property.end` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date | ja | Letzter Tag der Verwaltung der Liegenschaft. |
| `reason` | string | ja | Warum es endet, z. B. Verkauf oder Abbruch. |
