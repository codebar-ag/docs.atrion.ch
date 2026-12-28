---
description: "atrion API bank_lookup_iban (POST /op/bank.lookup_iban): Findet die Bank einer Schweizer oder Liechtensteiner IBAN im Bankenstamm von SIX: den Eintrag ihrer …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# bank_lookup_iban

`POST /api/atrion/v1/op/bank.lookup_iban`

Findet die Bank einer Schweizer oder Liechtensteiner IBAN im Bankenstamm von SIX: den Eintrag ihrer IID, die Bank, deren Angaben gelten (die Nachfolgerin einer fusionierten Bank, die Inhaberin einer QR-IID), und einen Hinweis für QR-IBAN sowie fusionierte, ungültige und unbekannte Banken. Ändert nichts.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `bank_lookup_iban` |
| Recht | atrion User |
| Art | lesend |
| Operation | `bank.lookup_iban` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `iban` | string | ja | IBAN oder QR-IBAN, mit oder ohne Leerzeichen. |
