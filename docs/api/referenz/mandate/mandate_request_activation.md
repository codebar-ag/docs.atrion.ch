---
description: "atrion API mandate_request_activation (POST /mandates/{id}/request_activation): Bittet die für seine Teams verantwortlichen Administratoren, sonst alle, ein …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_request_activation

`POST /api/atrion/v1/mandates/{id}/request_activation`

Bittet die für seine Teams verantwortlichen Administratoren, sonst alle, ein Mandat im Entwurf zu prüfen und zu aktivieren: je eine Aufgabe. Je Person nur eine offene Anfrage.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_request_activation` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `mandate.request_activation` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
