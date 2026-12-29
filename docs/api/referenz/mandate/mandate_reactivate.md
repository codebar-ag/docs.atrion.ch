---
description: "atrion API mandate_reactivate (POST /mandates/{id}/reactivate): Nimmt eine Kündigung zurück oder macht ein archiviertes Mandat wieder aktiv."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# mandate_reactivate

`POST /api/atrion/v1/mandates/{id}/reactivate`

Nimmt eine Kündigung zurück oder macht ein archiviertes Mandat wieder aktiv. Die Liegenschaften, die mit ihm endeten (end_properties), kommen auch zurück, mit den abgegebenen Mietverträgen. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `mandate_reactivate` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `mandate.reactivate` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
