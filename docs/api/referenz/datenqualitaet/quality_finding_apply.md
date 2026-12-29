---
description: "atrion API quality_finding_apply (POST /quality_findings/{id}/apply): Übernimmt den Vorschlag eines Befunds, dessen next_step apply ist, über die Operation, …"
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
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
