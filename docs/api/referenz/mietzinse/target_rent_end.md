---
description: "atrion API target_rent_end (POST /target_rents/{id}/end): Beendet einen Soll-Mietzins ohne neuen, z. B. wenn die Eigentümerschaft das Objekt selbst nutzt."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# target_rent_end

`POST /api/atrion/v1/target_rents/{id}/end`

Beendet einen Soll-Mietzins ohne neuen, z. B. wenn die Eigentümerschaft das Objekt selbst nutzt. Ein neuer Soll-Mietzins beendet den offenen von selbst (target_rent.create).

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `target_rent_end` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `target_rent.end` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date_end` | date | ja | Letzter Tag des Soll-Mietzinses. |
