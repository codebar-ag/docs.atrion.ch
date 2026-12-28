---
description: "atrion API document_add_signed (POST /documents/{id}/add_signed): Fügt einem erzeugten Dokument den Scan des unterschriebenen Dokuments hinzu, mit derselben …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# document_add_signed

`POST /api/atrion/v1/documents/{id}/add_signed`

Fügt einem erzeugten Dokument den Scan des unterschriebenen Dokuments hinzu, mit derselben Referenz. Er wird zur aktuellen Fassung; die erzeugte Datei bleibt (document.download mit original).

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `document_add_signed` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `document.add_signed` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `content` | string | ja | Der Scan in Base64: ein PDF oder ein Bild. |
| `name` | string | ja | Dateiname des Scans mit Endung. |
