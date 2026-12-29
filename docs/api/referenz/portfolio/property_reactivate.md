---
description: "atrion API property_reactivate (POST /properties/{id}/reactivate): Nimmt das Ende einer Liegenschaft zurück, die nicht archiviert ist, auch ein Ende in der …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_reactivate

`POST /api/atrion/v1/properties/{id}/reactivate`

Nimmt das Ende einer Liegenschaft zurück, die nicht archiviert ist, auch ein Ende in der Zukunft: Sie ist im Entwurf oder aktiv wie vorher, mit Eigentum, Belegung und Soll-Mietzinsen, und die übergebenen Mietverträge laufen weiter wie vorher. Sein Mandat muss aktiv sein. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `property_reactivate` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `property.reactivate` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
