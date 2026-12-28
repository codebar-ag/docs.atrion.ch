---
description: "atrion API address_check (POST /op/address.check): Prüft Adressen gegen das Strassenverzeichnis der Post: PLZ, Strasse und Hausnummer, tolerant gegenüber …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# address_check

`POST /api/atrion/v1/op/address.check`

Prüft Adressen gegen das Strassenverzeichnis der Post: PLZ, Strasse und Hausnummer, tolerant gegenüber Abkürzungen (Str., St.), Akzenten und kleinen Tippfehlern, mit der Schreibweise der Post. Ändert nichts. Abgelehnt (rule-violation), solange das Strassenverzeichnis der Post nicht geladen ist.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `address_check` |
| Recht | atrion User |
| Art | lesend |
| Operation | `address.check` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `items` | Liste von object | ja | Die Adressen, höchstens 500. |
