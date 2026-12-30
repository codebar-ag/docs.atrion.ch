---
description: "atrion API contact_move (POST /contacts/{id}/move): Zügelt einen Kontakt ab einem Datum an eine neue Hauptadresse."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_move

`POST /api/atrion/v1/contacts/{id}/move`

Zügelt einen Kontakt ab einem Datum an eine neue Hauptadresse. Die alte Hauptadresse bleibt als beendete Adresse; so bleibt der Verlauf erhalten.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_move` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `contact.move` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `canton` | Wert: Id oder Code |  | Kanton: Id oder Kürzel, z. B. ZH. |
| `care_of` | string |  | c/o. |
| `city` | string | ja | Ort. |
| `country` | Wert: Id oder Code |  | Land: seine Id oder sein ISO-3166-Code, z. B. CH; Standard CH. |
| `date` | date |  | Tag des Umzugs; Standard heute. Die alte Hauptadresse endet am Vortag. |
| `house_number` | string |  | Hausnummer. |
| `house_number_suffix` | string |  | Zusatz, zum Beispiel a. |
| `po_box` | string |  | Nummer des Postfachs. |
| `po_box_only` | boolean |  | True für ein Postfach ohne Nummer: Im Brief steht nur «Postfach». Mit einer Nummer in po_box zählt diese. |
| `street` | string |  | Strasse; sie darf nur bei einem Postfach fehlen. |
| `street2` | string |  | Zweite Adresszeile. |
| `zip` | string | ja | Postleitzahl. 4 Ziffern in der Schweiz und in Liechtenstein, sonst höchstens 10 Buchstaben und Ziffern, ohne Leerzeichen und Bindestriche gezählt. |
