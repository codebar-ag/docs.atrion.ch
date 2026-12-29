---
description: "atrion API property_vat_share (POST /properties/{id}/vat_share): Optierter Anteil einer Liegenschaft an einem Stichtag für die Vorsteuer, nach Fläche und …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# property_vat_share

`POST /api/atrion/v1/properties/{id}/vat_share`

Optierter Anteil einer Liegenschaft an einem Stichtag für die Vorsteuer, nach Fläche und nach Nettomiete. Gezählt werden die Mietverträge, die an diesem Tag laufen; leere Objekte sind nicht enthalten. Welcher der beiden Anteile gilt, entscheidet die Buchhaltung.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `property_vat_share` |
| Recht | atrion User |
| Art | lesend |
| Operation | `property.vat_share` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `at` | date |  | Stichtag; Standard heute. |
