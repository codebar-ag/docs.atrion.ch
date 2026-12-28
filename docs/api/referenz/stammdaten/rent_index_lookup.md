---
description: "atrion API rent_index_lookup (POST /op/rent_index.lookup): Die zwei Zahlen, auf denen ein Mietzins in der Schweiz beruht, für einen Tag: der gültige …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# rent_index_lookup

`POST /api/atrion/v1/op/rent_index.lookup`

Die zwei Zahlen, auf denen ein Mietzins in der Schweiz beruht, für einen Tag: der gültige Referenzzinssatz und der letzte publizierte Landesindex der Konsumentenpreise. Ändert nichts.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `rent_index_lookup` |
| Recht | atrion User |
| Art | lesend |
| Operation | `rent_index.lookup` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `base_month` | date |  | Indexbasis des Landesindex, um ihn mit einem früheren Wert auf dieser Basis zu vergleichen; ohne Angabe die Basis, auf der das BFS damals publizierte. |
| `date` | date | ja | Der Tag, der nachgeschlagen wird. |
