---
description: "atrion API mandate_terminate (POST /mandates/{id}/terminate): Kündigt ein aktives Mandat: Es bleibt bis date_end aktiv."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_terminate

`POST /api/atrion/v1/mandates/{id}/terminate`

Kündigt ein aktives Mandat: Es bleibt bis date_end aktiv. Nur atrion Administrator.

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
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_end` | date | ja | Letzter Tag der Verwaltung. |
| `termination_date` | date | ja | Tag, an dem gekündigt wurde. |
| `termination_reason` | Wert: Id oder Code (`owner`, `manager`, `sale`, `dissolution`, `other`, `unknown`) | ja | Warum das Mandat endet: Id oder Code; unknown für importierte Altdaten. |
