---
description: "atrion API relation_correct (POST /relations/{id}/correct): Korrigiert Art oder Daten einer Beziehung nachträglich, mit einer Pflichtnotiz."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# relation_correct

`POST /api/atrion/v1/relations/{id}/correct`

Korrigiert Art oder Daten einer Beziehung nachträglich, mit einer Pflichtnotiz.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `relation_correct` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `relation.correct` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `correction_note` | string | ja | Warum die Daten korrigiert werden. |
| `date_end` | date oder null |  | Korrigiertes Ende; null lässt sie wieder laufen. |
| `date_start` | date |  | Korrigierter Beginn. |
| `end_reason` | Wert: Id oder Code (`lifted`, `revoked`, `death`, `separation`, `other`) oder null |  | Korrigierter Grund des Endes. |
| `relation_type` | Wert: Id oder Code (`deputy`, `guardian`, `parents`, `attorney`, `executor`, `spouse`, `registered_partner`, `life_partner`) |  | Korrigierte Art: Id oder Code von atrion.master.relation.type. |
