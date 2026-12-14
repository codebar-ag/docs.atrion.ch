---
description: "atrion API mandate_terminate (POST /mandates/{id}/terminate): Kündigt ein aktives Mandat: Es bleibt bis date_end aktiv."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_terminate

`POST /api/atrion/v1/mandates/{id}/terminate`

Kündigt ein aktives Mandat: Es bleibt bis date_end aktiv. Nur atrion Administrator und der Import.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_terminate` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `mandate.terminate` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. |
| `atrion-Import-Run` | Kopfzeile |  | Id eines laufenden Importlaufs (import_run.start) dieses Benutzers: Das Schreiben gehört zum Lauf (Audit, import_run.revert). Für den atrion Importer. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `termination_date` | date | ja | Tag, an dem gekündigt wurde. |
| `date_end` | date | ja | Letzter Tag der Verwaltung. |
| `termination_reason` | Wert: Id oder Code (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) | ja | Warum das Mandat endet: Id oder Code; unknown für importierte Altdaten. |
