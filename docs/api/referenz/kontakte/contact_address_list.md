---
description: "atrion API contact_address_list (POST /op/contact.address_list): Listet Mietparteien, Eigentümerschaften und Mitglieder mit dem Adressblock eines Briefs …"
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# contact_address_list

`POST /api/atrion/v1/op/contact.address_list`

Listet Mietparteien, Eigentümerschaften und Mitglieder mit dem Adressblock eines Briefs (Schweizerische Post) auf, als PDF oder CSV, für die Mandate, die der Benutzer sieht.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `contact_address_list` |
| Recht | atrion User |
| Art | lesend |
| Operation | `contact.address_list` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `date` | date |  | Tag, an dem Rollen und Adressen gelten; Standard heute. |
| `format` | string: `pdf`, `csv` |  | pdf oder csv mit Strichpunkten in UTF-8. |
| `mandate` | uuid |  | Nur dieses Mandat; Standard alle, die der Benutzer sieht. |
| `property` | uuid |  | Nur diese Liegenschaft. |
| `role` | string: `tenant`, `owner`, `member` |  | tenant, owner oder member: jedes Mitglied einer Gemeinschaft, die mietet oder Eigentum hat; Standard alle. |
