---
description: "atrion API kai_archive (POST /op/kai.archive): Archiviert ein Gespräch mit Kai, mit oder ohne Rückmeldung der Person."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# kai_archive

`POST /api/atrion/v1/op/kai.archive`

Archiviert ein Gespräch mit Kai, mit oder ohne Rückmeldung der Person. Die atrion Administratoren lesen die Rückmeldung im Audit.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `kai_archive` |
| Recht | atrion_kai.group_kai |
| Art | schreibend |
| Operation | `kai.archive` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `feedback` | string: `good`, `bad` |  | Ob das Gespräch geholfen hat. Nur was die Person gesagt hat, nie die eigene Einschätzung. |
| `feedback_text` | string |  | Was gut oder falsch war, in den Worten der Person; nur mit feedback. |
| `id` | uuid | ja | Id des Gesprächs. |
