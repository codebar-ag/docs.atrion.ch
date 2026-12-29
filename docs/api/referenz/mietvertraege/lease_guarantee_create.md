---
description: "atrion API lease_guarantee_create (POST /lease_guarantees): Legt eine Bürgschaft eines Mietvertrags an."
---

<!-- Erzeugt von scripts/gen_api_referenz.py aus docs/api/openapi.json, bitte nicht von Hand ändern. -->

# lease_guarantee_create

`POST /api/atrion/v1/lease_guarantees`

Legt eine Bürgschaft eines Mietvertrags an. Mit dry_run wird nur geprüft, und alle Fehler kommen zurück.

| Eigenschaft | Wert |
|---|---|
| MCP-Werkzeug | `lease_guarantee_create` |
| Recht | atrion User |
| Art | schreibend |
| Operation | `lease_guarantee.create` Version 1 |

## Parameter

| Name | Ort | Pflicht | Beschreibung |
|---|---|---|---|
| `Idempotency-Key` | Kopfzeile |  | Derselbe Schlüssel mit derselben Eingabe innert 24 Stunden liefert die gespeicherte Antwort mit Idempotent-Replayed: true; eine andere Eingabe ergibt 409. Gespeichert werden erfolgreiche Antworten und Eingaben, die das Schema verletzen; nach jedem anderen Fehler, bei einem Probelauf und bei allem, was nur liest, läuft die Anfrage neu. 404, wenn du den Datensatz der gespeicherten Antwort nicht mehr sehen darfst. |
| `dry_run` | Abfrage |  | Nur prüfen: alles ausführen, nichts speichern, {valid, errors} mit allen Fehlern zurückgeben. |

## Eingabe

| Feld | Typ | Pflicht | Beschreibung |
|---|---|---|---|
| `amount` | number |  | Bis zu welchem Betrag in CHF; 0, wenn kein Betrag vereinbart ist. |
| `date_end` | date |  | Letzter Tag; null, solange offen. |
| `date_start` | date |  | Erster Tag; Standard der Beginn des Mietvertrags. |
| `end_reason` | Wert: Id oder Code (`agreed`, `lease_ended`, `replaced`, `released`, `death`, `other`) |  | Warum sie endet oder geendet hat: Id oder Code aus atrion.master.guarantee.end.reason; mit date_end ist der Standard agreed. |
| `guarantor` | object | ja | Wer bürgt: genau eines von party (eine bestehende über die Id oder die Daten einer neuen) und contact, der für seine eigene Partei steht. Weder die Mietpartei noch eines ihrer solidarisch haftenden Mitglieder. |
| `guarantor.contact` | object |  | Ein bestehender Kontakt (Id) oder die Daten eines neuen. |
| `guarantor.contact.allow_duplicate` | boolean |  | Auch anlegen, wenn ein Kontakt mit demselben Namen besteht. |
| `guarantor.contact.city` | string |  | Ort. |
| `guarantor.contact.first_name` | string |  | Vorname einer Person. |
| `guarantor.contact.gender` | Wert: Id oder Code (`male`, `female`, `other`) |  | Geschlecht einer Person: Id oder Code. |
| `guarantor.contact.house_number` | string |  | Hausnummer. |
| `guarantor.contact.id` | uuid |  | Id eines bestehenden Kontakts; weglassen, um einen anzulegen. |
| `guarantor.contact.is_company` | boolean |  | True für eine Firma. |
| `guarantor.contact.lang` | string |  | Korrespondenzsprache, z. B. de_CH. |
| `guarantor.contact.last_name` | string |  | Nachname einer Person. |
| `guarantor.contact.name` | string |  | Name einer Firma oder der volle Name einer Person. |
| `guarantor.contact.street` | string |  | Strasse. |
| `guarantor.contact.zip` | string |  | Postleitzahl. 4 Ziffern in der Schweiz und in Liechtenstein, sonst höchstens 10 Buchstaben und Ziffern, ohne Leerzeichen und Bindestriche gezählt. |
| `guarantor.party` | object |  | Eine bestehende Partei (Id) oder die Daten einer neuen. |
| `guarantor.party.allow_duplicate` | boolean |  | Auch anlegen, wenn eine Gemeinschaft mit denselben Mitgliedern besteht. |
| `guarantor.party.community_type` | Wert: Id oder Code (`couple`, `cohabitation`, `flatshare`, `heirs`, `co_ownership`, `condominium_owners`, `simple_partnership`, `other`) |  | Art einer neuen Gemeinschaft: Id oder Code. |
| `guarantor.party.contact` | Wert: Id oder Code |  | Für die Art Person oder Firma: der bestehende Kontakt. |
| `guarantor.party.date_start` | date oder null |  | Bei der Art Einzelperson oder Firma: der Tag, ab dem sie ihr eigenes Mitglied ist; null, auch der Standard: Niemand weiss es, es gilt für jeden Tag. |
| `guarantor.party.id` | uuid |  | Id einer bestehenden Partei; weglassen, um eine anzulegen. |
| `guarantor.party.lang` | string |  | Korrespondenzsprache, z. B. de_CH. |
| `guarantor.party.members` | Liste von object |  | Mitglieder einer neuen Gemeinschaft. |
| `guarantor.party.name` | string |  | Name; bei einer Gemeinschaft aus den Mitgliedern gebildet, wenn weggelassen. |
| `guarantor.party.type` | Wert: Id oder Code (`individual`, `company`, `community`) |  | Art einer neuen Partei: Id oder Code. |
| `import_internal_key` | string |  | Kennung des Datensatzes im Altsystem, z. B. Datenbank-ID oder UUID. |
| `import_reference` | string |  | Nummer, die im Altsystem sichtbar war. |
| `import_source` | string: `rimo_r5`, `immotop2`, `other` |  | Altsystem, aus dem dieser Datensatz importiert wurde. |
| `lease` | Wert: Id oder Code | ja | Mietvertrag: seine Id. |
| `note` | string |  | Hinweis. |
