---
description: "atrion API document_unlink (POST /documents/{id}/unlink): Entfernt Verknüpfungen eines Dokuments."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_unlink

`POST /api/atrion/v1/documents/{id}/unlink`

Entfernt Verknüpfungen eines Dokuments. Mindestens ein Datensatz bleibt, und einer seines Mandats; das Dokument selbst bleibt.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_unlink` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `document.unlink` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `links` | Liste von object | ja | Datensätze, zu denen das Dokument nicht mehr gehört. |
