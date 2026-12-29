---
description: "atrion API privacy_request_verify_identity (POST /privacy_requests/{id}/verify_identity): Hält fest, wie die Identität der Person geprüft wurde."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_verify_identity

`POST /api/atrion/v1/privacy_requests/{id}/verify_identity`

Hält fest, wie die Identität der Person geprüft wurde. Erst dann wird die Auskunft für das Begehren erstellt und das Begehren abgeschlossen.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `privacy_request_verify_identity` |
| Recht | atrion_privacy.group_person_export |
| Art | schreibend |
| Operation | `privacy_request.verify_identity` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date |  | Tag der Prüfung; Standard heute. |
| `identity_check` | string: `id_document`, `known`, `callback`, `login`, `other` | ja | Wie die Identität geprüft wurde. |
