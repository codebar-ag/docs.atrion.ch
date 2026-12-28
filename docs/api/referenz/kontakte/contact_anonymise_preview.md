---
description: "atrion API contact_anonymise_preview (POST /contacts/{id}/anonymise_preview): Zeigt, was das Anonymisieren eines Kontakts leeren würde, was bleibt und …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_anonymise_preview

`POST /api/atrion/v1/contacts/{id}/anonymise_preview`

Zeigt, was das Anonymisieren eines Kontakts leeren würde, was bleibt und warum, und jeden Grund, der dagegen spricht (laufender Mietvertrag, Aufbewahrung eines Mandats). Ändert nichts.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_anonymise_preview` |
| Recht | atrion Administrator |
| Art | lesend |
| Operation | `contact.anonymise_preview` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |
