---
description: "atrion API property_end (POST /properties/{id}/end): Beendet eine Liegenschaft im Entwurf oder aktiv an einem Tag, mit einem Grund: Ihre Belegung und ihr …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_end

`POST /api/atrion/v1/properties/{id}/end`

Beendet eine Liegenschaft im Entwurf oder aktiv an einem Tag, mit einem Grund: Ihre Belegung und ihr Eigentum enden am selben Tag. Danach archivieren. Nur atrion Administrator.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `property_end` |
| Recht | atrion Administrator |
| Art | schreibend |
| Operation | `property.end` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden gibt die gespeicherte Antwort mit Idempotent-Replayed: true zurück; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler und bei einem Probelauf läuft die Anfrage neu. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_end` | date | ja | Letzter Tag der Verwaltung der Liegenschaft. |
| `reason` | string | ja | Warum es endet, z. B. Verkauf oder Abbruch. |
