---
description: "atrion API document_link (POST /documents/{id}/link): Verknüpft ein Dokument mit weiteren Datensätzen seines Mandats, z. B. die Hausordnung einer …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_link

`POST /api/atrion/v1/documents/{id}/link`

Verknüpft ein Dokument mit weiteren Datensätzen seines Mandats, z. B. die Hausordnung einer Liegenschaft mit einem Objekt. Die Datei wird nicht kopiert; ihre Dokumentart muss für die Datensätze erlaubt sein.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_link` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `document.link` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `links` | Liste von object | ja | Weitere Datensätze desselben Mandats. |
