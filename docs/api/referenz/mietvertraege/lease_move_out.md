---
description: "atrion API lease_move_out (POST /leases/{id}/move_out): Hält den Auszug aus einem gekündigten Mietvertrag fest: den Tag der Rückgabe und die neue Adresse, …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_move_out

`POST /api/atrion/v1/leases/{id}/move_out`

Hält den Auszug aus einem gekündigten Mietvertrag fest: den Tag der Rückgabe und die neue Adresse, gespeichert als Korrespondenzadresse mit ihrem ersten Tag bei den Kontakten der Mietpartei. Erneut angegeben, ersetzt es die zuvor erfasste Adresse.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_move_out` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease.move_out` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `id` | Pfad | ja | Id des Datensatzes. |
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `address_from` | date |  | Erster Tag der neuen Adresse; Standard der Tag der Rückgabe, sonst das Ende des Vertrags. |
| `contacts` | Liste von uuid |  | Kontakte der Mietpartei, zu denen die neue Adresse gehört; Standard alle. |
| `date_returned` | date |  | Tag der Rückgabe des Objekts, heute oder früher. |
| `new_address` | object |  | Wo die Mietpartei nach dem Auszug wohnt. |
| `new_address.canton` | Wert: Id oder Code |  | Kanton: Id oder Kürzel, z. B. ZH. |
| `new_address.care_of` | string |  | c/o. |
| `new_address.city` | string | ja | Ort. |
| `new_address.country` | Wert: Id oder Code |  | Land: seine Id oder sein ISO-3166-Code, z. B. CH; Standard CH. |
| `new_address.house_number` | string |  | Hausnummer. |
| `new_address.house_number_suffix` | string |  | Zusatz, zum Beispiel a. |
| `new_address.po_box` | string |  | Nummer des Postfachs. |
| `new_address.po_box_only` | boolean |  | True für ein Postfach ohne Nummer: Im Brief steht nur «Postfach». Mit einer Nummer in po_box zählt diese. |
| `new_address.street` | string |  | Strasse; sie darf nur bei einem Postfach fehlen. |
| `new_address.street2` | string |  | Zweite Adresszeile. |
| `new_address.zip` | string | ja | Postleitzahl. 4 Ziffern in der Schweiz und in Liechtenstein, sonst höchstens 10 Buchstaben und Ziffern, ohne Leerzeichen und Bindestriche gezählt. |
