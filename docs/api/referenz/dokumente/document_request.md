---
description: "atrion API document_request (POST /op/document.request): Fordert ein fehlendes Dokument per E-Mail bei einem Kontakt an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_request

`POST /api/atrion/v1/op/document.request`

Fordert ein fehlendes Dokument per E-Mail bei einem Kontakt an. Der Kontakt lädt es über einen Link hoch; es wird dann mit seiner Art beim Datensatz abgelegt. atrion erinnert einmal vor Ablauf der Frist.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_request` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `document.request` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `contact` | uuid | ja | Kontakt, bei dem per E-Mail angefordert wird. |
| `days` | integer |  | Tage bis zur Frist; Standard 14. |
| `message` | string |  | Eine Notiz in der E-Mail; einfaches HTML bleibt erhalten. |
| `name` | string |  | Wie die E-Mail das Dokument nennt; ohne Angabe seine Dokumentart und der Datensatz. |
| `record` | object | ja | Das Mandat, die Liegenschaft oder das Objekt, dem das Dokument fehlt. |
| `record.id` | uuid | ja | Id des Datensatzes. |
| `record.type` | string: `mandate`, `property`, `building`, `unit`, `lease`, `party` | ja | Art des Datensatzes. |
| `type` | Wert: Id oder Code | ja | Dokumentart, eine aus document.missing. |
