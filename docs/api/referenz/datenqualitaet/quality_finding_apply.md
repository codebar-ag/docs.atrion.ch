---
description: "atrion API quality_finding_apply (POST /quality_findings/{id}/apply): Übernimmt den Vorschlag eines Befunds, dessen next_step apply ist."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# quality_finding_apply

`POST /api/atrion/v1/quality_findings/{id}/apply`

Übernimmt den Vorschlag eines Befunds, dessen next_step apply ist, über die Operation, die auch eine Person nähme (z. B. contact.update), und schliesst den Befund. Ein Befund, der eine Auswahl oder Handarbeit braucht, wird abgelehnt.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `quality_finding_apply` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `quality_finding.apply` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
