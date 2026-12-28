---
description: "atrion API privacy_request_refuse (POST /privacy_requests/{id}/refuse): Lehnt ein offenes Begehren mit einem Grund ab, zum Beispiel ohne Nachweis der Identität."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# privacy_request_refuse

`POST /api/atrion/v1/privacy_requests/{id}/refuse`

Lehnt ein offenes Begehren mit einem Grund ab, zum Beispiel ohne Nachweis der Identität. Der Grund muss der Person mitgeteilt werden (Art. 26 DSG).

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `privacy_request_refuse` |
| Recht | atrion_privacy.group_person_export |
| Art | schreibend |
| Operation | `privacy_request.refuse` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `reason` | string | ja | Warum das Begehren abgelehnt wird. |
