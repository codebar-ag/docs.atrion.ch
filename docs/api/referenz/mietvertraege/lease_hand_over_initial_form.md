---
description: "atrion API lease_hand_over_initial_form (POST /leases/{id}/hand_over_initial_form): Hält den Tag fest, an dem die Mietpartei das amtliche Formular erhielt, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_hand_over_initial_form

`POST /api/atrion/v1/leases/{id}/hand_over_initial_form`

Hält den Tag fest, an dem die Mietpartei das amtliche Formular erhielt, spätestens bei der Übernahme des Objekts. Das Formular muss beim Mietvertrag abgelegt sein.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_hand_over_initial_form` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease.hand_over_initial_form` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date | ja | Tag, an dem die Mietpartei das Formular erhalten hat: nicht in der Zukunft und nicht, bevor atrion es ausgefüllt hat. |
