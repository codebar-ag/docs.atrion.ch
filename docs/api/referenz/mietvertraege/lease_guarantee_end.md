---
description: "atrion API lease_guarantee_end (POST /lease_guarantees/{id}/end): Beendet eine Bürgschaft auf einen Tag, mit einem Grund."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_end

`POST /api/atrion/v1/lease_guarantees/{id}/end`

Beendet eine Bürgschaft auf einen Tag, mit einem Grund. Sie bleibt im Verlauf des Mietvertrags.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_guarantee_end` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease_guarantee.end` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_end` | date | ja | Letzter Tag der Bürgschaft. |
| `end_reason` | Wert: Id oder Code (`agreed`, `lease_ended`, `replaced`, `released`, `death`, `other`) | ja | Warum sie endet: Id oder Code, z. B. released oder lease_ended. |
