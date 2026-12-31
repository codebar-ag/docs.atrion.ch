---
description: "atrion API privacy_request_complete (POST /privacy_requests/{id}/complete): Schliesst ein Begehren ab, sobald die Antwort versandt ist."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_complete

`POST /api/atrion/v1/privacy_requests/{id}/complete`

Schliesst ein Begehren ab, sobald die Antwort versandt ist. Es braucht eine geprüfte Identität und je nach Art die dafür erstellte Auskunft (contact.data_report mit request) oder das Ergebnis: Eine Berichtigung oder Löschung nennt, was getan wurde; eine Löschung braucht den anonymisierten Kontakt oder einen erfassten Einwand gegen die Daten.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `privacy_request_complete` |
| Recht | atrion_privacy.group_person_export |
| Art | schreibend |
| Operation | `privacy_request.complete` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date |  | Tag, an dem die Antwort versandt wurde; Standard heute. |
| `result` | string |  | Bei einer Berichtigung oder Löschung: was getan wurde und was aus welchem Grund bleibt. |
| `sent_by` | string: `post`, `registered`, `email`, `portal`, `handed` | ja | Wie die Antwort versandt wurde. |
