---
description: "atrion API relation_end (POST /relations/{id}/end): Beendet eine Beziehung auf ein Datum, mit einem Grund."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_end

`POST /api/atrion/v1/relations/{id}/end`

Beendet eine Beziehung auf ein Datum, mit einem Grund. Die Beziehung bleibt im Verlauf.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `relation_end` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `relation.end` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_end` | date | ja | Letzter Tag der Beziehung. |
| `end_reason` | Wert: Id oder Code (`lifted`, `revoked`, `death`, `separation`, `other`) | ja | Warum sie endet: Id oder Code von atrion.master.relation.end.reason. |
