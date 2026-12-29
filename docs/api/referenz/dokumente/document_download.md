---
description: "atrion API document_download (POST /documents/{id}/download): Gibt die Datei eines Dokuments zurück, die aktuelle Fassung oder die von atrion erzeugte, in …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_download

`POST /api/atrion/v1/documents/{id}/download`

Gibt die Datei eines Dokuments zurück, die aktuelle Fassung oder die von atrion erzeugte, in Base64. Es ist die abgelegte Datei, nie eine neue.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_download` |
| Recht | atrion User |
| Art | lesend |
| Operation | `document.download` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `original` | boolean |  | True: die Datei, wie atrion sie erzeugt hat, auch wenn ein unterschriebener Scan die aktuelle Fassung ist. |
